import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src={}
def s(k,t,u):src[k]=dict(title=t,url=u)
mail=''
a=mail+''
b=mail+''
s('A','Saint-Avold • Naissance n° 1239 de 1992, copie du 4 mars 2013',mail+'')
s('B','Famille • Mariage Pieper–Breyer, tableau du 15 décembre 2014',a)
s('C','Famille • Enfants Pieper et descendance Muller–Dorr, 15 décembre 2014',a)
s('D','Famille • Descendance Pieper–Muller et portraits, 21 décembre 2014',b)
s('E','Famille • Ancêtres Muller, liste du 5 avril 2013, transmise en 2014',a)
s('F','Le Républicain Lorrain • Avis de Gérard Pieper, 24 août 2016','https://www.libramemoria.com/defunts/pieper-gerard/81e67f6fbb2c4f71a8bb9e31945afec3')
for i,yr,act in [('G',2016,'Forbach n° 375'),('H',1988,'Freyming-Merlebach n° 301'),('I',1997,'Forbach n° 379')]:
 s(i,f'Insee • Fichier des décès de {yr}, {act}','https://www.data.gouv.fr/fr/datasets/fichier-des-personnes-decedees/')
d={}
def put(n,g,f,bi,de,bp,dp,note,sources):
 d[n]=dict(given=g,surname=f,birth=bi,death=de,bp=bp,dp=dp,note=note,sources=list(sources))
put(1,'Nicolas','PIEPER','10 SEP 1992','','Saint-Avold','','L’acte de naissance de 1992 nomme Gérard Léon Pieper et Chantal Leydinger comme parents.','AB')
put(2,'Gérard Léon','PIEPER','13 AUG 1959','23 AUG 2016','Merlebach','Forbach','La fiche Pieper–Breyer cite Gérard avec sa date de naissance, son épouse Chantal et leur fils Nicolas. Le fichier Insee renvoie à l’acte de décès n° 375.','ABFG')
put(3,'Chantal','LEYDINGER','10 JUN 1960','','Creutzwald','','Nom d’usage Pieper. Ses parents restent à identifier dans son acte de naissance avec filiation ou dans l’acte de mariage du couple.','ABF')
put(4,'Friederic Guillaume Nicolas','PIEPER','9 JAN 1914','25 OCT 1988','Merlebach','Freyming-Merlebach','Dit « Willy ». Les documents familiaux l’appellent Frédéric Guillaume ou Guillaume. Le fichier Insee indique FRIEDERIC GUILLAUME NICOLAS et renvoie à l’acte n° 301.','BCDH')
put(5,'Marguerite Yvette','BREYER','30 JAN 1928','16 OCT 1997','Freyming-Merlebach','Forbach','Appelée Yvette dans la famille. La commune de naissance suit le libellé de l’Insee, postérieur à la fusion de 1971. L’acte de décès n° 379 peut préciser ses parents.','BDI')
put(8,'Auguste','PIEPER','10 MAR 1866','3 JUN 1920','Sarrelouis (Saarlouis)','Merlebach','Plombier. Selon le tableau familial, en France depuis 1884, installé à Merlebach le 3 juin 1903. Son mariage de 1901 et sa naissance à Sarrelouis sont à rechercher.','CD')
put(9,'Marguerite','MULLER','JUL 1873','8 JAN 1951','Merlebach','','Le 20 juillet figure sur le portrait et les tableaux Pieper–Muller. Le tableau Muller–Dorr donne le 22. Le jour reste à vérifier dans le registre.','CDE')
def convert(k):
 return k-4*(2**(k.bit_length()-4))
for k,v in json.load(open('muller.json')).items():
 k=int(k)
 if k in [28410,28411]:continue
 n=convert(k)
 note=v['note']
 if '°' in note:note=note.replace('n°','n° d’origine')
 if k==7077:note='La liste la nomme deux fois. Ses parents sont notés Thilman Manck et Suzanne Christina, ailleurs Thiel Mänck et Christina. Il peut s’agir du même couple. Filiation incertaine.'
 if k==3540:note='La liste donne une naissance vers 1680, incompatible avec celle de son fils avant 1681. Date écartée, filiation à vérifier.'
 if k in [3540,889]:v['birth']=''
 if k==26:v.update(birth='9 AUG 1844',death='30 APR 1918')
 if k==27:
  v.update(birth='1845',death='1 SEP 1920');note='Aussi écrit Dor. La liste donne 1845. Le 21 juin 1873 du tableau familial est impossible pour une épouse mariée en 1872. Naissance à vérifier.'
 if k in [28308,28309]:note+=' La filiation passe par Marie Merchen Manck dont les parents restent à vérifier.'
 put(n,v['given'],v['surname'],v['birth'],v['death'],'','',note,'CE' if k in [26,27] else 'E')
 d[n]['original']=k
mar={2:('27 AUG 1952','Merlebach','B'),4:('8 FEB 1901','Sarreguemines','D'),9:('18 OCT 1872','Merlebach','C')}
months='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
mm=dict(zip('JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split(),months))
mm.update(ABT='vers',BEF='avant',AFT='après')
def dt(x):return ' '.join(mm.get(y,y) for y in x.split()).replace('1 septembre 1920','1er septembre 1920')
for n,p in d.items():
 f,m=2*n,2*n+1
 if n==convert(3551):f,m=convert(3538),convert(3539)
 w=''
 if n in mar:
  date,place,_=mar[n];w=dt(date)+' à '+place
 p.update(id=n,generation=n.bit_length(),father=f if f in d else None,mother=m if m in d else None,child=n//2 or None,wedding=w,born=dt(p['birth']),died=dt(p['death']))
 if n>1:assert n//2 in d
assert all(v['father']!=v['id'] for v in d.values())
json.dump(dict(people=d,sources=src),open('data.json','w'),ensure_ascii=False)
print(len(d))
for n,p in d.items():
 if p['given']=='Adam' and p['surname']=='MANCK':
  while n:print(n,d[n]['given'],d[n]['surname']);n=n//2
from collections import Counter
print(Counter(n.bit_length() for n in d))
ids=[n for n,p in d.items() if p['father'] or p['mother']]
fs={n:[] for n in d}
groups={}
for n in ids:groups.setdefault((d[n]['father'],d[n]['mother']),[]).append(n)
for (x,y),kids in groups.items():
 for v in x,y:
  if v:fs[v].append(kids[0])
def pl(x):return x+(', Sarre, Allemagne' if 'Saarlouis' in x else ', Moselle, France')
from textwrap import wrap
def ged():
 g=['0 HEAD','1 SOUR AlbumFamille','2 NAME Arbre de Nicolas Pieper','1 SUBM @U1@','1 GEDC','2 VERS 5.5.1','2 FORM LINEAGE-LINKED','1 CHAR UTF-8','0 @U1@ SUBM','1 NAME Nicolas /Pieper/']
 def note(x,l=1):
  for i,line in enumerate(wrap(x,width=107)):
   g.append((f'{l} NOTE ' if not i else f'{l+1} CONT ')+line)
 for n,p in d.items():
  g.extend([f'0 @I{n}@ INDI','1 NAME '+(p['given']+' /'+p['surname']+'/').strip()])
  if p['given']:g.append('2 GIVN '+p['given'])
  if p['surname']:g.append('2 SURN '+p['surname'])
  if n==4:g.append('2 NICK Willy')
  g.append('1 SEX '+('M' if n==1 or n%2==0 else 'F'))
  for ev,date,place in [('BIRT',p['birth'],p['bp']),('DEAT',p['death'],p['dp'])]:
   if date:
    g.extend(['1 '+ev,'2 DATE '+date])
    if place:g.append('2 PLAC '+pl(place))
  if n in ids:g.append(f"1 FAMC @F{groups[p['father'],p['mother']][0]}@")
  for i in fs[n]:g.append(f'1 FAMS @F{i}@')
  if p['note']:note(p['note'])
  if 'original' in p:note(f"Liste Muller, numéro d’origine {p['original']}. Filiation familiale à vérifier par les actes.")
  for j in p['sources']:g.append('1 SOUR @S'+j+'@')
 for (x,y),kids in groups.items():
  k=kids[0]
  g.append(f'0 @F{k}@ FAM')
  if x:g.append(f'1 HUSB @I{x}@')
  if y:g.append(f'1 WIFE @I{y}@')
  for kid in kids:g.append(f'1 CHIL @I{kid}@')
  if k in mar:
   date,place,j=mar[k]
   g.extend(['1 MARR','2 DATE '+date,'2 PLAC '+pl(place),'2 SOUR @S'+j+'@'])
  elif k==1:g.extend(['1 MARR Y','2 SOUR @SA@'])
  if k==5029:note('Parents de Marie Merchen incertains. Voir la note individuelle.')
  j={1:'A',2:'B',4:'D',9:'C'}.get(k,'E')
  g.append('1 SOUR @S'+j+'@')
 for j,r in src.items():
  g.extend([f'0 @S{j}@ SOUR','1 TITL '+r['title']])
  if not r['url'].startswith('https://mail.'):note(r['url'])
  if j=='E':note('Compilation familiale, actes originaux non contrôlés. Les numéros du document diffèrent des numéros Sosa de Nicolas.')
 g.append('0 TRLR')
 assert max(len(l.encode()) for l in g)<250
 assert set(re.findall('@[A-Z0-9]+@',' '.join(g)))==set(re.findall('^0 (@[A-Z0-9]+@)','\n'.join(g),re.M))
 open('../Famille-Pieper-Leydinger.ged','w',encoding='utf-8',newline='\r\n').write('\n'.join(g)+'\n')
 print(len(groups))
ged()
