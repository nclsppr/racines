"""Crée une copie de diffusion du GEDCOM de Racines sans modifier la base.

Les liens familiaux restent visibles. Ce fichier réduit les données diffusées,
mais la place d'une personne dans la parenté peut permettre de la reconnaître.
"""
import re
from calendar import monthrange
from collections import Counter
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'exports' / 'Racines-Pieper.ged'
DEST = ROOT / 'dist' / 'Racines-partage.ged'
MASK = '1 NAME Vivant /Privé/'
HEADER = [
    '0 HEAD', '1 SOUR Racines', '1 SUBM @U1@', '1 GEDC', '2 VERS 5.5.1',
    '2 FORM LINEAGE-LINKED', '1 CHAR UTF-8', '1 LANG French',
    '0 @U1@ SUBM', '1 NAME Racines',
]
LINKS = {'INDI': {'FAMC', 'FAMS'}, 'FAM': {'HUSB', 'WIFE', 'CHIL'}}
EVENTS = {
    'INDI': {'BIRT', 'BAPM', 'CONF', 'DEAT', 'BURI', 'NATU', 'RESI', 'WILL', 'EVEN'},
    'FAM': {'MARR', 'MARB', 'MARC', 'ENGA', 'DIV', 'EVEN'},
}
TYPES = {
    'Communion solennelle', 'Médaille de bronze de la Famille française',
    'Option pour la nationalité française', 'Réintégration dans la nationalité française',
    'Reconnaissance et légitimation', 'Cité dans une liste de pertes de l’armée allemande',
    'Fin des obligations militaires', 'Mariage religieux', 'Capture par les Français',
    'Fête des mères en l’honneur des médaillées', 'Membre honoraire du Carnaval Club',
    'Nouvelle publication de la liste de bronze de la Famille française',
    'Immatriculation au camp de Natzweiler', 'Sauvetage au puits Reumaux',
    'Rapport sur les événements de 1796', 'Emprunt de trente thalers',
}
MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
DAY = r'(?:(?:[0-9]{1,2} )?[A-Z]{3} )?[0-9]{4}'
DATE = re.compile(rf'(?:(?:ABT |BEF |AFT )?{DAY}|BET {DAY} AND {DAY}|FROM {DAY}(?: TO {DAY})?)')
NAME = re.compile(r"/?[^\W\d_]+(?:[ '’./-]|[^\W\d_])*")
PLACE = re.compile(r"(?:[^\W\d_]|[ '’.,()-]|1?[0-9][eᵉ])+")
CITATION = re.compile(r'([12]) SOUR @S([A-Za-z0-9_]+)@')
POINTER = re.compile(r'1 (FAMC|FAMS|HUSB|WIFE|CHIL) @([IF][0-9]+)@')


def blocks(lines, level):
    """Sépare les enregistrements ou rubriques sans détacher leurs sous-lignes."""
    group = []
    for line in lines:
        if line.startswith(level + ' '):
            if group:
                yield group
            group = []
        elif not group:
            raise ValueError('Niveau GEDCOM inattendu')
        group.append(line)
    if group:
        yield group


def old_enough(value, today):
    # Une borne inférieure seule ne prouve aucune ancienneté. Marge de dix
    # ans pour les estimations. Une année partielle est comptée à son terme.
    if not DATE.fullmatch(value) or value.startswith(('AFT ', 'FROM ')):
        return False
    fields = value.split(' AND ')[-1].removeprefix('ABT ').removeprefix('BEF ').split()
    year = int(fields[-1])
    try:
        month = MONTHS.index(fields[-2]) + 1 if len(fields) >= 2 else 12
        day = int(fields[0]) if len(fields) == 3 else monthrange(year, month)[1]
        date(year, month, day)
    except ValueError:
        return False
    limit = today.year - (125 if value.startswith('ABT ') else 115)
    return (year, month, day) <= (limit, today.month, today.day)


def private(fields, today):
    if any(g[0].startswith('1 RESN') for g in fields):
        return True
    for group in fields:
        tag = group[0].split()[1]
        dates = [s[7:] for s in group[1:] if s.startswith('2 DATE ')]
        if tag in {'DEAT', 'BURI'} and (
            group[0].endswith(' Y') or any(DATE.fullmatch(d) for d in dates)
            or any(s.startswith('2 PLAC ') for s in group)
        ):
            return False
        if tag in {'BIRT', 'BAPM'} and any(old_enough(d, today) for d in dates):
            return False
    return True


def details(group, kind):
    """Seuls les champs structurés utiles sont recopiés, au niveau prévu."""
    first = group[0]
    tag = first.split()[1]
    if CITATION.fullmatch(first):
        return [first]
    if kind == 'INDI' and first in {'1 SEX M', '1 SEX F', '1 SEX U'}:
        return [first]
    if kind == 'INDI' and tag == 'NAME' and NAME.fullmatch(first[7:]):
        return [first] + [s for s in group[1:] if s in {
            '2 TYPE aka', '2 TYPE birth', '2 TYPE married'
        } or (s.startswith(('2 GIVN ', '2 SURN ', '2 NICK ')) and NAME.fullmatch(s[7:]))]
    if tag not in EVENTS[kind] or first not in {'1 ' + tag, '1 ' + tag + ' Y'}:
        return []
    # TYPE et OCCU peuvent contenir un commentaire, voire un nom de tiers.
    result = [first]
    if tag == 'EVEN':
        label = next((s[7:] for s in group if s.startswith('2 TYPE ') and s[7:] in TYPES), 'Événement')
        result.append('2 TYPE ' + label)
    for s in group[1:]:
        if (CITATION.fullmatch(s)
                or s.startswith('2 DATE ') and DATE.fullmatch(s[7:])
                or s.startswith('2 PLAC ') and PLACE.fullmatch(s[7:])):
            result.append(s)
    return result


def filtered(lines, today):
    records, sources = {}, set()
    for block in blocks(lines, '0'):
        head = block[0]
        if head in {'0 HEAD', '0 TRLR'} or re.fullmatch(r'0 @U\d+@ SUBM', head):
            continue
        src = re.fullmatch(r'0 @S([A-Za-z0-9_]+)@ SOUR', head)
        if src:
            if src[1] in sources:
                raise ValueError('Code source en double')
            sources.add(src[1])
            continue
        record = re.fullmatch(r'0 @([IF]\d+)@ (INDI|FAM)', head)
        if not record or record[1] in records or record[1][0] != record[2][0]:
            raise ValueError('Identifiant GEDCOM inattendu ou répété')
        records[record[1]] = list(blocks(block[1:], '1'))

    hidden = {key for key, fields in records.items()
              if key.startswith('I') and private(fields, today)}
    restricted = set()
    counts = Counter()
    ids = {}
    for key, fields in records.items():
        counts[key[0]] += 1
        ids[key] = key[0] + str(counts[key[0]])
        if key.startswith('F'):
            spouses = [g[0].split()[-1].strip('@') for g in fields
                       if g[0].startswith(('1 HUSB ', '1 WIFE '))]
            if len(spouses) != 2 or hidden.intersection(spouses) or any(
                    g[0].startswith('1 RESN') for g in fields):
                restricted.add(key)

    out = HEADER.copy()
    for key, fields in records.items():
        kind = 'INDI' if key.startswith('I') else 'FAM'
        out.append(f'0 @{ids[key]}@ {kind}')
        if key in hidden:
            out.append(MASK)
        for group in fields:
            line = group[0]
            if line.split()[1] in LINKS[kind]:
                ptr = POINTER.fullmatch(line)
                if not ptr or ptr[2] not in ids or ptr[2][0] == key[0]:
                    raise ValueError(f'Lien de parenté incorrect dans {key}')
                out.append(f'1 {ptr[1]} @{ids[ptr[2]]}@')
                if ptr[1] == 'FAMC' and '2 STAT challenged' in group:
                    out.append('2 STAT challenged')
            elif key not in hidden and key not in restricted:
                out.extend(details(group, kind))

    used = {m[2] for line in out if (m := CITATION.fullmatch(line))}
    if not used <= sources:
        raise ValueError('Référence de source absente')
    for code in sorted(used):
        out.extend([f'0 @S{code}@ SOUR', f'1 TITL Racines • Voir le code {code} dans SOURCES.md'])
    out.append('0 TRLR')
    validate(out, {ids[k] for k in hidden | restricted})
    if out.count('2 STAT challenged') != lines.count('2 STAT challenged'):
        raise ValueError('Filiation contestée perdue')
    return out, (counts['I'], len(hidden), counts['F'], len(restricted), len(used))


def validate(lines, restricted):
    """Vérifie le résultat construit, y compris les liens dans les deux sens."""
    child, parent = Counter(), Counter()
    for block in blocks(lines[len(HEADER):-1], '0'):
        identifier, kind = block[0].split()[1:]
        if kind == 'SOUR':
            continue
        if kind == 'INDI' and not any(s.startswith('1 NAME ') for s in block):
            raise ValueError('Nom absent du fichier de partage')
        for s in block[1:]:
            ptr = POINTER.fullmatch(s)
            if ptr:
                if kind == 'INDI':
                    child[identifier, '@'+ptr[2]+'@', ptr[1] == 'FAMC'] += 1
                else:
                    parent['@'+ptr[2]+'@', identifier, ptr[1] == 'CHIL'] += 1
            elif identifier.strip('@') in restricted and s not in {MASK, '2 STAT challenged'}:
                raise ValueError('Détail résiduel dans une fiche masquée')
    if child != parent:
        raise ValueError('Lien de parenté non réciproque')
    allowed = {
        1: set().union(*LINKS.values(), *EVENTS.values(), {'SOUR', 'TITL', 'NAME', 'SEX'}),
        2: {'DATE', 'PLAC', 'SOUR', 'GIVN', 'SURN', 'NICK', 'TYPE', 'STAT'},
    }
    if any('://' in s or s.split()[1] not in allowed.get(int(s[0]), set())
           for s in lines[len(HEADER):] if not s.startswith('0 ')):
        raise ValueError('Champ interdit dans la copie')


if __name__ == '__main__':
    data, stats = filtered(SOURCE.read_text(encoding='utf-8-sig').splitlines(), date.today())
    DEST.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile(dir=DEST.parent, delete=False) as tmp:
        tmp.write(('\r\n'.join(data)+'\r\n').encode('utf-8'))
    Path(tmp.name).replace(DEST)
    print('%d personnes dont %d masquées • %d familles dont %d sans détails • %d sources' % stats)
