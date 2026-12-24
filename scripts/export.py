"""Export the UTF-8 GEDCOM 5.5.1 and the CSV and Markdown source indexes."""
from collections import defaultdict
import csv
from datetime import datetime
from io import StringIO
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DEST = ROOT.parent / 'exports' / 'Racines-Pieper.ged'
CSV = DEST.with_name('sources.csv')
MARKDOWN = ROOT.parent / 'SOURCES.md'
js=(ROOT.parent/'public'/'data.js').read_text(encoding="utf-8")
data=json.JSONDecoder().raw_decode(js.removeprefix('const data='))[0]
ppl = {int(n):p for n,p in data['people'].items()}
src = data['sources']
# Marriage of the parents is recorded in the child's record in the local database.
marriage_refs = {
    1:['J1'], 2:['BR3','B'], 3:['L9'], 4:['D'], 6:['LY1','LY2'],
    7:['CJ1','CH1','L8','H8','CH8'], 8:['P1'], 9:['C'], 14:['CJ2','CJ3'],
    15:['CH9','CH10','H1'], 16:['P2'], 18:['M7'], 19:['M9'], 30:['H6'], 31:['CH12','H3'],
    33:['P2'], 36:['M11'], 37:['M13'], 38:['M15'], 39:['M17'],
    61:['H7'], 62:['H3'], 124:['H3'],
}
for s, cc in [('C1',(28,29,56,57,112,113,114,225,226,451,452,453,907,1809,1813,3628,14504,29028)),
              ('C2',(900,1800,3601,3603,7206,7207)),('C3',(58,59,116,117,911))]:
    marriage_refs.update({ch:[s] for ch in cc})
birth_refs = {1:['A'], 2:['A','G'], 3:['A'], 4:['PP1','H','B'], 5:['BR2','BR8','B'],
              6:['LY3','L9'], 14:['CJ1'], 15:['CH1'], 28:['CJ2'], 29:['CJ2'],
              30:['CH9'], 31:['CH11'], 62:['CH12'], 63:['CH13','CH12'], 126:['CH14'], 127:['CH15']}
death_refs = {2:['G','F'], 4:['H'], 5:['BR8','I'], 6:['L9','L2'], 14:['L6'], 15:['L6'],
              9:['PP6','PP7'], 28:['CJ7','C1'], 124:['CH12'], 125:['CH12'], 126:['CH14'], 127:['CH15']}

month = dict(zip("janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
                 "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()))
month.update(vers='ABT', avant='BEF', après='AFT', entre='BET', et='AND', **{'1er':'1'})
def datefr(value):
    return ' '.join(month.get(w,w) for w in value.split())

def place(x):
    if x=='Sarrelouis (Saarlouis)':return 'Saarlouis, Sarre, Allemagne'
    if x.endswith(' (Sarre)'):return x[:-8]+', Sarre, Allemagne'
    if x.endswith((' (Bas-Rhin)',' (Meurthe-et-Moselle)',' (Haute-Garonne)')):
        return x[:-1].replace(' (',', ')+', France'
    return x

lines = []
def raw(line):
    assert '\n' not in line and '\r' not in line
    lines.append(line)
def text_line(level,tag,txt):
    # Split long single lines with CONC, preserving spaces and uninterrupted URLs.
    for i,para in enumerate(str(txt).strip().splitlines()):
        line = para.replace('@','@@')
        prefix = f'{level} {tag} ' if i==0 else f'{level+1} CONT '
        while len((prefix+line).encode()) > 244:
            j=min(len(line)-1,236)
            while len((prefix+line[:j]).encode())>244 or line[j-1].isspace() or line[j].isspace() or line[j-1]=='@':
                j-=1
            raw(prefix + line[:j])
            prefix = f'{level+1} CONC '
            line=line[j:]
        raw((prefix+line).rstrip())
def cite(codes,level=1):
    for ref in dict.fromkeys(codes):
        assert ref in src,ref
        raw(f'{level} SOUR @S{ref}@')
def event(tag,date='',location='',refs=()):
    if not date and not location:
        raw(f'1 {tag} Y')
    else:
        raw(f'1 {tag}')
        if date:raw(f'2 DATE {date}')
        if location:text_line(2,'PLAC',place(location))
    cite(refs,2)
def occupation(title,refs,date='',location=''):
    text_line(1,'OCCU',title)
    if date:raw(f'2 DATE {date}')
    if location:text_line(2,'PLAC',place(location))
    cite(refs,2)
def person(i,given,surname='',sex=None,private=True,nick=''):
    raw(f'0 @I{i}@ INDI')
    if private:raw('1 RESN privacy')
    text_line(1,'NAME',given+(' /'+surname+'/' if surname else ''))
    if given:text_line(2,'GIVN',given)
    if surname:text_line(2,'SURN',surname)
    if nick:text_line(2,'NICK',nick)
    if sex:raw('1 SEX '+sex)

# Link to the actual father/mother fields. Several couples appear on two paths.
links=defaultdict(list)
for n in sorted(ppl):
    t = tuple(int(ppl[n][f]) if ppl[n].get(f) is not None else None for f in ('father','mother'))
    if any(t):links[t].append(n)
aschild={}
asspouse=defaultdict(list)
for pair,kids in links.items():
    for k in kids:aschild[k]=kids[0]
    for parent in pair:
        if parent:
            assert parent in ppl
            asspouse[parent].append(kids[0])
def ancestry(n,seen):
    assert n not in seen, n
    yield n
    for role in ('father','mother'):
        parent=ppl[n][role]
        if parent:
            yield from ancestry(int(parent),seen|{n})
paths=list(ancestry(1,set()))
assert set(paths)==set(ppl)

# Only the children's given names and dates, exactly as provided. Sex and surname
# of each child are deliberately left unspecified. No marriage assumed.
sisters=[
  (900001,'Emilie','Aide à domicile','Lino','Lohez',
    [('Sohan','2 MAY 2014'),('Inès','3 OCT 2016'),('Mila','23 FEB 2020')]),
  (900011,'Elisabeth','Travaille à la caisse de retraites de Forbach','Jérôme','Bender',[('Nathan','26 NOV 2025')]),
  (900021,'Magali','Infirmière','Florian','Minaux',[('Maël','16 FEB 2025')])
]
# The four Juvelize birth records name the same parents. Only Joseph has
# a Sosa number. The three other children are linked to his family of origin.
crouvoisier = [
    (900101, 'Marie Hermine Germaine', 'F', '1 MAR 1898', 'CJ4', '31 JAN 1974', 'Dieuze', 8,
     'Inscrite Maria Hermina. La marge de son acte indique son mariage avec Adrien Humbert le 19 juin 1922 à Juvelize. Le fichier des décès ajoute le prénom Germaine.'),
    (900102, 'Alphonse Edmond', 'M', '19 JUN 1900', 'CJ5', '21 JUN 1984', 'Nancy', 1074,
     'Inscrit Alfons Edmund. Son acte de naissance mentionne son mariage avec Suzanne Marie Adam le 14 février 1925 à Nancy.'),
    (900103, 'Virginie Marguerite', 'F', '17 APR 1902', 'CJ6', '6 FEB 1989', 'Dieuze', 14,
     'Son père déclare sa naissance le 18 avril 1902.'),
]
assert aschild[14] == 14 and 14 in links[28,29]
def sibling(i,relation):
    raw(f'1 ASSO @I{i}@')
    raw(f'2 RELA {relation}')
    cite(['FAM'],2)
raw('0 HEAD')
raw('1 SOUR RacinesPieper')
raw('2 NAME Racines de Nicolas Pieper')
raw('1 SUBM @U1@')
raw('1 GEDC')
raw('2 VERS 5.5.1')
raw('2 FORM LINEAGE-LINKED')
raw('1 CHAR UTF-8')
raw('1 LANG French')
text_line(1,'NOTE','Fichier de travail contenant des données de personnes vivantes et des hypothèses non vérifiées. Respecter les restrictions de chaque fiche.')
raw('0 @U1@ SUBM')
raw('1 NAME Nicolas Pieper')
for n in sorted(ppl):
    p=ppl[n]
    person(n,p['given'],p['surname'],'M' if n==1 or n%2==0 else 'F',n in (1,3,7),'Willy' if n==4 else '')
    for ev,field,loc,refs in [('BIRT','birth','bp',birth_refs),('DEAT','death','dp',death_refs)]:
        if p[field] or p[loc]:event(ev,p[field],p[loc],refs.get(n,()))
        elif ev=='DEAT' and n in (12,13):event('DEAT',refs=['L9'])
    if n==2:occupation('Installateur sanitaire',['A'],'SEP 1992')
    if n==4:
        occupation('Plombier et commerçant',['P10'])
        text_line(2,'NOTE','Métier indiqué par André Thomas, à confirmer.')
    if n==5:
        raw('1 EVEN')
        raw('2 TYPE Communion solennelle')
        raw('2 DATE 9 JUN 1941')
        raw('2 PLAC Merlebach')
        cite(['D2','BR9'],2)
    if n==6:
        occupation('Mineur',['L9','R1'])
        raw('1 EVEN')
        raw('2 TYPE Sauvetage au puits Reumaux')
        raw('2 DATE 11 APR 1962')
        raw('2 PLAC Merlebach')
        cite(['R1','R2','R4'],2)
    if n==8:occupation('Plombier',['D'])
    if n==28:occupation('Domestique',['CJ2'],'21 JAN 1896','Donnelay')
    if n==30:occupation('Cultivateur',['CH1'],'26 AUG 1898','Riedseltz (Bas-Rhin)')
    if n==60:occupation('Tisserand',['CH9'])
    if n==62:
        occupation('Maçon',['CH12','CH11'])
        occupation('Maître maçon',['CH9'])
    if n==124:occupation('Maçon',['CH12'])
    if n==126:occupation('Tisserand',['CH13','CH14'],'','Riedseltz (Bas-Rhin)')
    if n in aschild:
        raw(f'1 FAMC @F{aschild[n]}@')
        if n in (7,4229,5029):raw('2 STAT challenged')
    for f in asspouse.get(n,[]):raw(f'1 FAMS @F{f}@')
    if n==1:
        occupation('Ingénieur en informatique et manager',['FAM'])
        for i,*_ in sisters:sibling(i,'Sœur')
        text_line(1,'NOTE','Nicolas a indiqué les prénoms de ses trois sœurs, sans préciser les parents de chacune.')
        if 'FAM' not in p['sources']:cite(['FAM'])
    if p.get('fragile'):text_line(1,'NOTE','Piste fragile. Cette ascendance dépend de Mayeten Breinings. La chronologie du mariage proposé est incohérente. Aucune filiation à ce niveau n’est considérée comme établie.')
    elif p.get('hyp'):text_line(1,'NOTE','Le rattachement de cette branche à Liliane Crouvoisier dépend de sa filiation, qui reste à confirmer.')
    elif p.get('online'):text_line(1,'NOTE','Filiation proposée par un arbre publié. Consulter les actes originaux pour la confirmer.')
    if p.get('note'):text_line(1,'NOTE',p['note'])
    if p.get('original'):text_line(1,'NOTE',f"Liste Muller, numéro d’origine {p['original']}. Filiation familiale à vérifier par les actes.")
    cite(p['sources'])

for i,given,sex,birth,source,death,town,number,note in crouvoisier:
    person(i,given,'CROUVOISIER',sex,private=False)
    event('BIRT',birth,'Juvelize',[source])
    event('DEAT',death,town,['CF4'])
    text_line(2,'NOTE',f'Acte de décès n° {number}.')
    raw('1 FAMC @F14@')
    text_line(1,'NOTE',note)
    cite([source,'CF4'])

# The margin repeats the father's name. The text names the child Joseph.
assert aschild[63] == 63 and 63 in links[126,127]
person(900104,'Joseph','KLEIN','M',private=False)
event('BIRT','18 MAR 1820','Riedseltz (Bas-Rhin)',['CH16'])
raw('1 FAMC @F63@')
text_line(1,'NOTE','Le corps de l’acte n° 12 le nomme Joseph. La marge donne Georges, prénom de son père. Une seule naissance a été retenue.')
cite(['CH16','CH17'])

for i,sis,job,father,sname,kids in sisters:
    person(i,sis,sex='F')
    if job:occupation(job,['FAM'])
    raw(f'1 FAMS @F{i}@')
    sibling(1,'Frère')
    text_line(1,'NOTE',f'{sis} est la sœur de Nicolas Pieper. Son nom de naissance et ses parents ne sont pas précisés.')
    cite(['FAM'])
    person(i+1,father,sname,'M')
    raw(f'1 FAMS @F{i}@')
    cite(['FAM'])
    for j,(name,date) in enumerate(kids,i+2):
        person(j,name)
        event('BIRT',date,refs=['FAM'])
        raw(f'1 FAMC @F{i}@')
        cite(['FAM'])

for (dad,mum),kids in links.items():
    key=kids[0]
    raw(f'0 @F{key}@ FAM')
    if key in (1,3,7):raw('1 RESN privacy')
    if dad:raw(f'1 HUSB @I{dad}@')
    if mum:raw(f'1 WIFE @I{mum}@')
    for ch in kids:raw(f'1 CHIL @I{ch}@')
    if key==63:raw('1 CHIL @I900104@')
    if key==14:
        for i,*_ in crouvoisier:raw(f'1 CHIL @I{i}@')
    used=False
    for ch in kids:
        wed=ppl[ch].get('wedding','')
        if not wed:continue
        assert not used
        used=True
        when,_,where=wed.partition(' à ')
        event('MARR',datefr(when),where,marriage_refs.get(ch,ppl[ch]['sources']))
        if ppl[ch].get('wedding_comment'):text_line(2,'NOTE',ppl[ch]['wedding_comment'])
    if key==3 and not used:event('MARR',refs=['L9'])
    if key==7:text_line(1,'NOTE','Filiation de Liliane avec Joseph Crouvoisier et Élise Hubsch à confirmer.')
    if key==5029:text_line(1,'NOTE','Parents de Marie Merchen Manck incertains.')
    if any(ppl[k].get('fragile') for k in [dad,mum,*kids] if k):
        text_line(1,'NOTE','Filiation incertaine dans la branche de Mayeten Breinings. Vérifier la chronologie et les actes.')
    refs={1:['A','J1'],2:['B','BR3'],3:['L1','L9'],4:['D'],6:['L9','LY1','LY2','LY3'],
          7:['L3','L4','L5','CJ1','CH1'],9:['C'],14:['CJ1','CJ2','CJ3','CJ4','CJ5','CJ6'],
          63:['CH12','CH13','CH16']}.get(key)
    if refs is None:refs=[s for k in [dad,mum] if k for s in ppl[k]['sources'] if s not in ('L6','L2','L7','T1','T2')]
    cite(refs)

for i,sis,job,father,sname,kids in sisters:
    raw(f'0 @F{i}@ FAM')
    raw('1 RESN privacy')
    raw(f'1 HUSB @I{i+1}@')
    raw(f'1 WIFE @I{i}@')
    for j in range(len(kids)):raw(f'1 CHIL @I{i+2+j}@')
    text_line(1,'NOTE','Coparents cités par Nicolas. Aucun renseignement sur un mariage.')
    cite(['FAM'])

def public_url(source):
    url=source.get('url') or ''
    return url if re.match(r'https?://(?!mail\.)',url,re.I) else ''

for code,s in src.items():
    raw(f'0 @S{code}@ SOUR')
    text_line(1,'TITL',s['title'])
    url=public_url(s)
    if url:
        text_line(1,'NOTE',url)
    elif s.get('url'):
        text_line(1,'NOTE','Pièce de correspondance familiale privée. Consulter la messagerie de Nicolas.')
    if code=='E':text_line(1,'NOTE','Compilation familiale. Les numéros d’origine diffèrent des numéros Sosa de Nicolas.')
raw('0 TRLR')

# Validate the actual serialized records, including reciprocal links and privacy.
records={}
last=0
for ln in lines:
    assert len(ln.encode('utf8'))<=248 and ln.rstrip()==ln,ln
    level=int(ln.split()[0])
    assert level<=last+1,ln
    last=level
    if ln.startswith('0 @'):
        ptr=ln.split()[1]
        assert ptr not in records
        records[ptr]=[]
    elif level and records:records[ptr].append(ln)
    if ln.startswith('2 DATE '):
        date=ln[7:]
        fields=re.split(' AND ',re.sub('^(ABT|BEF|AFT|BET) ','',date))
        for value in fields:
            fmt={1:'%Y',2:'%b %Y',3:'%d %b %Y'}[len(value.split())]
            datetime.strptime(value,fmt)
for ptr,props in records.items():
    for prop in props:
        ref=re.fullmatch(r'\d+ (\w+) (@\w+@)',prop)
        if not ref:continue
        tag,dst=ref.groups()
        assert dst in records,dst
        if tag in ('HUSB','WIFE','CHIL'):
            assert ('1 '+('FAMC' if tag=='CHIL' else 'FAMS')+' '+ptr) in records[dst],(ptr,dst)
        if tag=='FAMC':assert '1 CHIL '+ptr in records[dst]
        if tag=='FAMS':assert any('1 '+t+' '+ptr in records[dst] for t in ('HUSB','WIFE'))
for i,*_ in sisters:
    assert not any(t.startswith('1 FAMC') for t in records[f'@I{i}@'])
    assert not any(t.startswith('1 MARR') for t in records[f'@F{i}@'])
    assert '1 RESN privacy' in records[f'@F{i}@']
    assert f'1 ASSO @I{i}@' in records['@I1@'] and '1 ASSO @I1@' in records[f'@I{i}@']
for i,_,_,_,source,*_ in crouvoisier:
    child=records[f'@I{i}@']
    assert child.count('1 FAMC @F14@')==1 and records['@F14@'].count(f'1 CHIL @I{i}@')==1
    assert f'2 SOUR @S{source}@' in child and '2 SOUR @SCF4@' in child
    assert child.count('1 BIRT')==child.count('1 DEAT')==1
assert '2 STAT challenged' in records['@I7@']
for ch in (2,6,7,14,15,31):
    family=records[f'@F{ch}@']
    assert family.count('1 MARR')==1
    assert '2 DATE '+datefr(ppl[ch]['wedding'].partition(' à ')[0]) in family
    assert all(f'2 SOUR @S{code}@' in family for code in marriage_refs[ch])
assert records['@F63@'].count('1 CHIL @I900104@')==1
relatives=1+sum(2+len(kids) for *_,kids in sisters)+len(crouvoisier)
assert sum(i.startswith('@I') for i in records)==len(ppl)+relatives
assert sum(i.startswith('@F') for i in records)==len(links)+len(sisters)
assert {i for i in records if i.startswith('@S')}=={f'@S{code}@' for code in src}

# Keep both indexes in data.js order. Counts refer to distinct Sosa records,
# not to GEDCOM events or to relatives who have no number in the pedigree.
def source_indexes():
    by_code=defaultdict(list)
    for n,p in sorted(ppl.items()):
        for code in dict.fromkeys(p['sources']):
            by_code[code].append(n)
    table=[]
    buffer=StringIO(newline='')
    writer=csv.writer(buffer,delimiter=';')
    writer.writerow(['Code','Titre','Lien public','Nombre de fiches Sosa','Numéros Sosa'])
    for code,source in src.items():
        ids=by_code[code]
        title=source['title']
        url=public_url(source)
        writer.writerow([code,title,url,len(ids),', '.join(map(str,ids))])
        label=' '.join(title.splitlines()).replace('|',r'\|')
        if url:
            target=url.replace('|','%7C').replace(' ','%20').replace('(','%28').replace(')','%29')
            label=f'[{label}]({target})'
        table.append(f'| {code} | {label} | {len(ids)} |')
    # Replace only the rows of the source table. Preserve surrounding notes,
    # other tables and the document's line endings.
    doc=MARKDOWN.read_bytes().decode('utf-8')
    header=r'^\| Code \| Source \| Fiches liées \|\r?\n\| --- \| --- \| --- \|(\r?\n)'
    match=re.search(header,doc,re.MULTILINE)
    if match is None:
        raise ValueError(f'Table des sources introuvable dans {MARKDOWN}')
    newline=match.group(1)
    start=match.end()
    end=start
    while doc.startswith('|',end):
        boundary=doc.find('\n',end)
        end=len(doc) if boundary<0 else boundary+1
    body=newline.join(table)+newline
    markdown=doc[:start]+body+doc[end:]
    csv_text=buffer.getvalue()
    rows=list(csv.reader(StringIO(csv_text,newline=''),delimiter=';'))
    assert [row[0] for row in rows[1:]]==list(src)
    assert re.findall(r'^\| (\w+) \| ',body,re.MULTILINE)==list(src)
    return csv_text.encode('utf-8-sig'),markdown.encode('utf-8')

csv_bytes,markdown_bytes=source_indexes()
DEST.parent.mkdir(exist_ok=True)
DEST.write_bytes(('\r\n'.join(lines)+'\r\n').encode('utf-8'))
CSV.write_bytes(csv_bytes)
MARKDOWN.write_bytes(markdown_bytes)
assert DEST.read_bytes().decode('utf8').splitlines()==lines
assert CSV.read_bytes()==csv_bytes and MARKDOWN.read_bytes()==markdown_bytes
print(f'{DEST.name} · {len(ppl)} fiches d’ascendance, Nicolas compris, et {relatives} proches · {len(links)+len(sisters)} familles · {len(src)} sources')
print(f'{CSV.name} et {MARKDOWN.name} · {len(src)} sources')
print('Fiches liées à Liliane',sum(bool(p.get('hyp')) for p in ppl.values()),'Liées à Mayeten',sum(bool(p.get('fragile')) for p in ppl.values()))
