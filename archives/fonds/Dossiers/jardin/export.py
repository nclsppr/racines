"""Private family export in UTF-8 GEDCOM 5.5.1. No network or embedded documents."""
from collections import defaultdict
from datetime import datetime
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DEST = ROOT.parent.parent / 'Racines-Pieper.ged'
def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

if (ROOT/'base.json').exists():
    data = load(ROOT/'base.json')
else:
    data = load(ROOT.parent/'data.json')
    more = load(ROOT.parent/'sarre2'/'ajouts.json')
    for section in ('people','sources'):
        data[section].update(more[section])
    data['people']['7']['wedding'] = '21 ou 22 mai 1923 à Riedseltz (Bas-Rhin)'
ppl = {int(n):p for n,p in data['people'].items()}
src = data['sources']
src.setdefault('FAM', {'title':'Témoignage familial de Nicolas Pieper sur ses trois sœurs, les coparents et leurs enfants.', 'url':''})
# Marriage of the parents is recorded in the child's record in the local database.
mar_source = {1:'J1',2:'B',3:'L9',4:'D',7:'L8',8:'P1',9:'C',15:'H1',16:'P2',18:'M7',
              19:'M9',30:'H6',31:'H3',33:'P2',36:'M11',37:'M13',38:'M15',39:'M17',
              61:'H7',62:'H3',124:'H3'}
for s, cc in [('C1',(14,28,29,56,57,112,113,114,225,226,451,452,453,907,1809,1813,3628,14504,29028)),
              ('C2',(900,1800,3601,3603,7206,7207)),('C3',(58,59,116,117,911))]:
    mar_source.update(dict.fromkeys(cc,s))

month = dict(zip("janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
                 "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()))
month.update(vers='ABT', avant='BEF', après='AFT', entre='BET', et='AND', **{'1er':'1'})
def datefr(value):
    if value=='21 ou 22 mai 1923':
        return 'BET 21 MAY 1923 AND 22 MAY 1923'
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
    for ev,field,loc in [('BIRT','birth','bp'),('DEAT','death','dp')]:
        refs={1:['A'],2:['A','G'] if ev=='BIRT' else ['G','F'],3:['A'],4:['H','B'],5:['I','B'],6:['L9','L2'],14:['L6'],15:['L6']}.get(n,[])
        if p[field] or p[loc]:event(ev,p[field],p[loc],refs)
        elif ev=='DEAT' and n in (12,13):event('DEAT',refs=['L9'])
    if n==2:
        raw('1 OCCU Installateur sanitaire')
        raw('2 DATE SEP 1992')
        cite(['A'],2)
    if n==6:
        raw('1 OCCU Mineur')
        cite(['L9'],2)
        if {'R1','R2'}<=src.keys():
            raw('1 EVEN')
            raw('2 TYPE Secours à la mine de Merlebach')
            raw('2 DATE APR 1962' if 'avril 1962' in p['note'] else '2 DATE 1962')
            raw('2 PLAC Merlebach')
            cite([k for k in ('R1','R2','R4') if k in src],2)
    if n in aschild:
        raw(f'1 FAMC @F{aschild[n]}@')
        if n in (7,4229,5029):raw('2 STAT challenged')
    for f in asspouse.get(n,[]):raw(f'1 FAMS @F{f}@')
    if n==1:
        raw('1 OCCU Ingénieur en informatique et manager')
        cite(['FAM'],2)
        for i,*_ in sisters:sibling(i,'Sœur')
        text_line(1,'NOTE','Nicolas a indiqué les prénoms de ses trois sœurs, sans préciser les parents de chacune.')
        if 'FAM' not in p['sources']:cite(['FAM'])
    if p.get('fragile'):text_line(1,'NOTE','Piste fragile. Cette ascendance dépend de Mayeten Breinings. La chronologie du mariage proposé est incohérente. Aucune filiation à ce niveau n’est considérée comme établie.')
    elif p.get('hyp'):text_line(1,'NOTE','Branche hypothétique de Liliane Crouvoisier. Le lien avec ses parents présumés et les filiations suivantes restent à vérifier.')
    elif p.get('online'):text_line(1,'NOTE','Filiation proposée par un arbre publié. Consulter les actes originaux pour la confirmer.')
    if p.get('note'):text_line(1,'NOTE',p['note'])
    if p.get('original'):text_line(1,'NOTE',f"Liste Muller, numéro d’origine {p['original']}. Filiation familiale à vérifier par les actes.")
    cite(p['sources'])

for i,sis,job,father,sname,kids in sisters:
    person(i,sis,sex='F')
    if job:
        text_line(1,'OCCU',job)
        cite(['FAM'],2)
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
    used=False
    for ch in kids:
        wed=ppl[ch].get('wedding','')
        if not wed:continue
        assert not used
        used=True
        when,_,where=wed.partition(' à ')
        if ch==7:when='21 ou 22 mai 1923'
        c=['L8','H8'] if ch==7 else ([mar_source[ch]] if ch in mar_source else ppl[ch]['sources'])
        event('MARR',datefr(when),where,c)
        if ch==7:text_line(2,'NOTE','Les arbres indiquent le 21 mai et la généalogie Kolb le 22 mai 1923. Acte à contrôler.')
    if key==3 and not used:event('MARR',refs=['L9'])
    if key==7:text_line(1,'NOTE','Filiation de Liliane avec Joseph Crouvoisier et Élise Hubsch à confirmer.')
    if key==5029:text_line(1,'NOTE','Parents de Marie Merchen Manck incertains.')
    if any(ppl[k].get('fragile') for k in [dad,mum,*kids] if k):
        text_line(1,'NOTE','Filiation incertaine dans la branche de Mayeten Breinings. Vérifier la chronologie et les actes.')
    refs={1:['A'],2:['B'],3:['L1'],4:['D'],6:['L9'],7:['L3','L4','L5'],9:['C']}.get(key)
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
for code,s in src.items():
    raw(f'0 @S{code}@ SOUR')
    text_line(1,'TITL',s['title'])
    if s.get('url','').startswith('https://mail.'):
        text_line(1,'NOTE','Pièce de correspondance familiale privée. Consulter la messagerie de Nicolas.')
    elif s.get('url'):text_line(1,'NOTE',s['url'])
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
assert len([i for i in records if i.startswith('@I')])==len(ppl)+11
DEST.write_bytes(('\r\n'.join(lines)+'\r\n').encode('utf-8'))
assert DEST.read_bytes().decode('utf8').splitlines()==lines
print(f'{DEST.name} · {len(ppl)} fiches d’ascendance, Nicolas compris, et 11 proches · {len(links)+3} familles · {len(src)} sources')
print('Fiches liées à Liliane',sum(bool(p.get('hyp')) for p in ppl.values()),'Liées à Mayeten',sum(bool(p.get('fragile')) for p in ppl.values()))
