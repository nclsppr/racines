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
put(3,'Chantal','LEYDINGER','10 JUN 1960','','Creutzwald','','Nom d’usage Pieper. Nicolas identifie ses parents comme Lucien Leydinger et Liliane Crouvoisier.','ABF')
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
def normpl(x):
 return re.sub(r', [0-9]{5}', '',x).replace(', Meurthe-et-Moselle, France',' (Meurthe-et-Moselle)').replace('Juvrécourt','Juvrecourt').replace('Chateau-Salins','Château-Salins')
def ingest(folder):
 src.update(json.load(open(folder+'/new_sources.json')))
 for k,v in json.load(open(folder+'/new.json')).items():
  n=int(k);assert n not in d,n
  d[n]=v
  for x in ['bp','dp']:v[x]=normpl(v[x])
  if folder=='hubsch':v['hyp']=True
  if n>7:v['online']=True
 if os.path.isfile(folder+'/mar.json'):
  for k,(date,place,ref) in json.load(open(folder+'/mar.json')).items():mar[int(k)]=(date,normpl(place),ref)
for folder in ['mat','piepersarre','muller2','hubsch']:
 if os.path.isfile(folder+'/new.json'):ingest(folder)
for x,v in json.load(open('muller2/updates.json')).items():
 n=int(x);pr=d[n]['sources'];d[n].update(v);d[n]['sources']=pr+v['sources']
d[19]['sources'].append('M20');d[38]['sources'].append('M19')
d[3]['sources'].append('L1')
d[8]['sources'].append('P1')
d[7].update(given='Liliane',surname='CROUVOISIER',note='Nom de naissance confirmé par Nicolas. Deux arbres indiquent Liliane Marguerite, épouse de Lucien Leydinger. L’un écrit Crouvoizier. Nicolas se souvient de Sylvain, son frère cadet, décédé durant son enfance. Son identité reste à documenter.')
src['L1']['title']='Témoignage de Nicolas • Lucien, Liliane et son frère cadet Sylvain'
d[15]['note']+=' Le mariage est daté du 21 mai 1923 par plusieurs arbres, du 22 dans le relevé Kolb.'
d[6]['note']+=' La naissance de Merlebach, le 30 août 1936, est aussi à rechercher.'
d[7]['wedding_comment']='Le nom de Liliane est confirmé. Les parents proposés par les arbres publics restent à vérifier.'
d[235]['note']+=' Le couple Caps et Florentin apparaît aussi aux numéros 454 et 455.'
mar.update({8:('8 JAN 1852','','P1'),16:('19 JUL 1820','Sarrelouis (Saarlouis)','P2'),33:('17 APR 1787','Sarrelouis (Saarlouis)','P2'),18:('27 APR 1842','Saint-Avold','M7'),19:('3 APR 1845','Hestroff','M9'),36:('29 APR 1815','Saint-Avold','M11'),37:('22 JAN 1805','Betting-lès-Saint-Avold','M13'),38:('16 MAY 1820','Hestroff','M15'),39:('30 DEC 1816','Merlebach','M17')})
for k,p in d.items():
 for code in p['sources']:assert code in src,(k,code)
src['P4']['title']=src['P4']['title'].replace('de Angélique','d’Angélique')
src['M3']['title']=src['M3']['title'].replace('de Anne','d’Anne')
src.update(json.load(open('hubsch/extra_sources.json')))
for num,entry in json.load(open('hubsch/extra.json')).items():
 entry.update(hyp=True,online=True);d[int(num)]=entry
for n in (7228,7229,14456,14457):d.pop(n,None)
d[3614]['note']+=' Les parents proposés par jetienne sont écartés. Les dates feraient de Sébastien Simonin un père à environ douze ans.'
d[15]['sources'].extend(['H8','H10'])
src['H8']['url']=''
mar.update({15:('4 OCT 1879','Riedseltz (Bas-Rhin)','H1'),30:('10 JAN 1827','Riedseltz (Bas-Rhin)','H6'),61:('16 SEP 1805','Riedseltz (Bas-Rhin)','H7'),31:('23 JUL 1856','Altenstadt (Bas-Rhin)','H3'),62:('22 FEB 1816','Altenstadt (Bas-Rhin)','H3'),124:('30 JAN 1769','Altenstadt (Bas-Rhin)','H3')})
for n,p in d.items():
 if n in [116032,116033,116038,116039]:p['note']+=' Cette attribution du XVIᵉ siècle, proposée par Jean-Louis Strauss, reste fragile.'
 p['note']=p['note'].strip()
 if n==7:p['note']=p['note'].replace('décédé durant son enfance','décédé lorsque Nicolas était jeune')
 p['branch']=('grand-mère maternelle' if n>>max(0,n.bit_length()-3)==7 else 'grand-père maternel' if n==6 else 'grand-père paternel' if n>>max(0,n.bit_length()-3)==4 else 'grand-mère paternelle' if n==5 else '')
 for k in ('bp','dp'):
  if ', Bas-Rhin, France' in p[k]:p[k]=p[k].replace(', Bas-Rhin, France',' (Bas-Rhin)')

s('L9','Sarreguemines • Décès de Lucien Leydinger, acte 64/2022, copie intégrale du 8 février',mail+'')
s('J1','Document notarié familial • Mariage de Gérard et Chantal, mention du 21 juillet 1979',mail+'')
d[6]['note']='Mineur retraité. La copie intégrale de l’acte de décès n° 64, dressé le 3 février 2022, le dit fils d’Émile Pierre Leydinger et de Rose Walter, et époux de Liliane Marguerite Crouvoisier.'
d[7]['given']='Liliane Marguerite'
d[7]['note']='L’acte de décès de son mari Lucien confirme ses deux prénoms et l’orthographe Crouvoisier. Les parents proposés par les arbres restent à vérifier. Nicolas se souvient de Sylvain, son frère cadet, décédé lorsque Nicolas était jeune.'
d[3]['note']='Nom d’usage Pieper. Nicolas a identifié ses parents. La copie intégrale du décès de Lucien confirme le nom complet de son épouse.'
for k in (6,7):d[k]['sources'].insert(0,'L9')
for k in (2,3):d[k]['sources'].append('J1')
mar[1]=('21 JUL 1979','Freyming-Merlebach','J1')
put(12,'Émile Pierre','LEYDINGER','','','','','Père de Lucien Armand Leydinger. L’acte de décès de Lucien le dit déjà décédé. La date et le lieu sont inconnus.', ['L9'])
put(13,'Rose','WALTER','','','','','Mère de Lucien Armand Leydinger. L’acte de décès de Lucien la dit déjà décédée. La date et le lieu sont inconnus.', ['L9'])
for n in (12,13):d[n]['branch']='grand-père maternel'
s('T1','Geneanet • Stèle Leydinger et Walter, rue de France, attribution à vérifier','https://en.geneanet.org/cemetery/view/13870251/persons/')
s('T2','Ville de Freyming-Merlebach • Cimetière de Hochwald, rue de France','https://www.freyming-merlebach.fr/Votre-mairie/Vos-demarches/Etat-Civil-Population-Elections/Deces.html#cimetieres')
for num in (12,13):
 d[num]['sources'].extend(['T1','T2'])
 d[num]['note']+=' Une stèle à Hochwald associe Leydinger et Walter sans leurs prénoms. Attribution à vérifier dans le registre du cimetière.'
months='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
mm=dict(zip('JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split(),months))
mm.update(BET='entre',AND='et',ABT='vers',BEF='avant',AFT='après')
def dt(x):return ' '.join(mm.get(y,y) for y in x.split()).replace('1 septembre 1920','1er septembre 1920')
for n,p in d.items():
 f,m=2*n,2*n+1
 if n==convert(3551):f,m=convert(3538),convert(3539)
 if n==235:f,m=454,455
 w=''
 if n in mar:
  date,place,_=mar[n];w=dt(date)+(' à '+place if place else '')
  if _ not in p['sources']:p['sources'].append(_)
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
def pl(x):
 if 'Saarlouis' in x:return x+', Sarre, Allemagne'
 if 'Suisse' in x or 'Allemagne' in x or 'France' in x:return x
 if '(' in x:return x.replace(' (',', ').replace(')','')+', France'
 return x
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
  if n in [12,13] and not p['death']:g.extend(['1 DEAT Y','2 SOUR @SL9@'])
  if n in ids:g.append(f"1 FAMC @F{groups[p['father'],p['mother']][0]}@")
  for i in fs[n]:g.append(f'1 FAMS @F{i}@')
  if p.get('hyp'):note('Branche proposée de Liliane Crouvoisier. Le lien avec ses parents et les filiations suivantes restent à vérifier.')
  elif p.get('online'):note('Filiation proposée par un arbre en ligne. Contrôler les actes originaux.')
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
   g.extend(['1 MARR','2 DATE '+date]+(['2 PLAC '+pl(place)] if place else [])+['2 SOUR @S'+j+'@'])
  elif k==3:g.extend(['1 MARR Y','2 SOUR @SL9@'])
  if k==5029:note('Parents de Marie Merchen incertains. Voir la note individuelle.')
  if k==7:note('Parents de Liliane d’après les arbres Strauss et jetienne. Filiation à confirmer.')
  if k in [1,2,3,4,9]:refs={1:['A'],2:['B'],3:['L1'],4:['D'],9:['C']}[k]
  elif k==6:refs=['L9']
  elif k==7:refs=['L3','L4','L5']
  else:refs=list(dict.fromkeys(j for i in [x,y] if i for j in d[i]['sources'] if j not in ['L6','L2','L7']))
  for j in refs:g.append('1 SOUR @S'+j+'@')
 for j,r in src.items():
  g.extend([f'0 @S{j}@ SOUR','1 TITL '+r['title']])
  if r['url'] and not r['url'].startswith('https://mail.'):note(r['url'])
  if j=='E':note('Compilation familiale, actes originaux non contrôlés. Les numéros du document diffèrent des numéros Sosa de Nicolas.')
 g.append('0 TRLR')
 assert max(len(l.encode()) for l in g)<250
 assert set(re.findall('@[A-Z0-9]+@',' '.join(g)))==set(re.findall('^0 (@[A-Z0-9]+@)','\n'.join(g),re.M))
 open('../Pieper-Leydinger-Walter.ged','w',encoding='utf-8',newline='\r\n').write('\n'.join(g)+'\n')
 print(len(groups))
ged()
