"""Prépare le contrôle chronologique local de l’ascendance avec family_tree_cli.py.

Chaque position Sosa est visitée, y compris les autres chemins vers un même ancêtre.
Les fiches privées n'ont ni noms ni dates dans le fichier de contrôle.
"""
import json
from datetime import date
from partage import SOURCE, blocks, private


def fact(groups, tag):
    """Le GEDCOM publié par Racines est ici la source dérivée de la date."""
    for group in groups:
        if group[0].split()[1] != tag:
            continue
        value = next((s[7:] for s in group if s.startswith('2 DATE ')), '')
        # Le contrôleur ne distingue pas les bornes des années de l’événement.
        if not value or value.startswith(('BEF ', 'AFT ', 'BET ', 'FROM ')):
            continue
        codes = [s.split()[-1][2:-1] for s in group if s.startswith('2 SOUR @S')]
        return dict(date=value, source=' '.join(codes), level='Published' if codes else 'Missing')
    return {}


def positions(lines, today):
    records = {b[0].split()[1]: list(blocks(b[1:], '1'))
               for b in blocks(lines, '0') if b[0].endswith((' INDI', ' FAM'))}

    def visit(key, number, path, challenged=False, marriage=None):
        if key in path:
            raise ValueError(f'Cycle dans l’ascendance de {key}')
        groups = records[key]
        hidden = private(groups, today)
        # Ici le booléen ne représente que l’absence de STAT challenged sur le lien.
        item = dict(ahnentafel=number, name=key, living=hidden, link_to_child_proven=not challenged)
        if not hidden:
            item.update(birth=fact(groups, 'BIRT'), death=fact(groups, 'DEAT'), marriage=marriage or {})
        yield item
        links = [g for g in groups if g[0].startswith('1 FAMC ')]
        if len(links) > 1:
            raise ValueError(f'Choisir la famille d’ascendance de {key}')
        if not links:
            return
        family = records[links[0][0].split()[-1]]
        parents = {g[0].split()[1]: g[0].split()[-1] for g in family
                   if g[0].startswith(('1 HUSB ', '1 WIFE '))}
        union = {}
        if (len(parents) == 2 and not any(g[0].startswith('1 RESN') for g in family)
                and not any(private(records[k], today) for k in parents.values())):
            union = fact(family, 'MARR')
        for side, tag in enumerate(('HUSB', 'WIFE')):
            if tag in parents:
                yield from visit(parents[tag], number*2+side, path | {key},
                                 '2 STAT challenged' in links[0], union)

    return list(visit('@I1@', 1, set()))


if __name__ == '__main__':
    people = positions(SOURCE.read_text(encoding='utf-8-sig').splitlines(), date.today())
    target = SOURCE.parents[1] / 'dist' / 'sosa.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(dict(title='Racines', people=people), indent=2), encoding='utf-8')
    print(f"{len(people)} positions Sosa pour {len({p['name'] for p in people})} fiches")
