from show import *
import datetime
links=dict(x.strip().split(' ') for file in ['more','more2','more3','more4'] for x in open(file) if x.strip())
links['c30']='https://gw.geneanet.org/cjoeckel?n=hubsch&p=laurent&oc=1'
links['kolb']=''
links['m15']='https://gw.geneanet.org/midal?n=hubsch&p=elise+elisabeth&oc=0'
def date(s):
 if not s:return ''
 if s.startswith('between'):return s.replace('between','BET').replace('and','AND')
 if s.startswith('about'):return 'ABT '+date(s[6:])
 if s.startswith('before'):return 'BEF '+date(s[7:])
 if s.startswith('after'):return 'AFT '+date(s[6:])
 if s.isdigit():return s
 if s.count('/')==2:return datetime.datetime.strptime(s,'%m/%d/%Y').strftime('%d %b %Y').lstrip('0').upper()
 print('BAD DATE',s);return ''
def place(v):
 if not v:return ''
 if v.startswith('Rechtenbach'):return 'Rechtenbach, Palatinat, Allemagne'
 return v.split(',')[0]+(', Moselle, France' if 'Moselle' in v else ', Bas-Rhin, France')
d={};src={}
def source(i,k,title):
 src['H'+str(i)]={'title':title,'url':links[k]}
source(1,'act30','Riedseltz • Mariages, table 1873–1882, relevé cfechting1, Geneanet, CC BY-NC-SA 2.0')
source(2,'s30','Geneanet • Laurent Hubsch, arbre scmwaltertran')
source(3,'Z31','Geneanet • Ascendance de Marguerite Stübel, arbre de Colette Joeckel')
source(4,'Z60','Geneanet • Ascendance de Michel Huebsch, arbre de Didier Ott')
source(5,'Z61','Geneanet • Ascendance de Marie Ève Kolb, arbre de Didier Ott')
source(6,'act60','Riedseltz • Mariages, 1827, relevé cfechting1, Geneanet, CC BY-NC-SA 2.0')
source(7,'act122','Riedseltz • Mariages, 1805, relevé cfechting1, Geneanet, CC BY-NC-SA 2.0')
source(8,'kolb','Kolb Family Genealogy • Descendance de Peter Kolb à Riedseltz')
source(9,'c30','Geneanet • Foyer Hübsch–Stübel, arbre de Colette Joeckel')
source(10,'m15','Geneanet • Parents d’Élise Hübsch, arbre de Michel Dalloz')
def put(n,g,f,bi,de,bp,dp,note,s):
 d[n]=dict(given=g,surname=f,birth=bi,death=de,bp=bp,dp=dp,note=note,sources=['H'+str(h) for h in s])
put(30,'Laurent','HÜBSCH','5 JUL 1844','8 MAR 1917',place('Riedseltz'),place('Riedseltz'),'Cultivateur. Aussi nommé Antoine Laurent ou Lorenz. Mariage avec Marguerite Stübel le 4 octobre 1879 à Riedseltz. La table confirme le mariage, les arbres proposent la filiation.',[1,2,8,9,10])
def loadchart(file,root,code,keep=None):
 for i,nm,b,bp,dd,dp in data(file):
  n=renum(int(i),root)
  if keep and n not in keep:continue
  if n in d:
   d[n]['sources'].append('H'+str(code));continue
  g,f=nm.rsplit(' ',1)
  if f=='N.N.':f=''
  put(n,g,f,date(b),date(dd),place(bp),place(dp),'',[code])
loadchart('Z31',31,3);loadchart('Z60',60,4);loadchart('Z61',61,5)
def note(n,txt,*ss):
 d[n]['note']=txt;d[n]['sources'].extend('H'+str(h) for h in ss)
note(31,'Aussi nommée Margaritha ou Stubel. Mariage avec Laurent Hübsch le 4 octobre 1879 à Riedseltz.',1,9,10)
note(62,'Maçon. Mariage avec Catherine Apolonie Klein le 23 juillet 1856 à Altenstadt.')
note(124,'Maçon. Mariage avec Salomée Boehles le 22 février 1816 à Altenstadt.')
note(248,'Maçon. Mariage avec Anna Maria Riedinger le 30 janvier 1769 à Altenstadt.')
note(496,'Variante Stübel. Union avec Anne Marie Breis vers 1728.')
note(60,'Tisserand. Mariage avec Marie Ève Kolb le 10 janvier 1827 à Riedseltz. La généalogie Kolb donne le 4 décembre 1801 au lieu du 5 novembre. Naissance à vérifier.',2,6,8)
note(61,'Aussi nommée Maria Eva. La date de décès retenue concorde chez Ott et dans la généalogie Kolb. Une autre compilation indique 1890.',2,6,8)
note(122,'Dit « le moyen ».',7,8)
d[122]['given']='Georges'
note(123,'Mariée à Georges Kolb en 1805 à Riedseltz. Les arbres divergent sur son décès et sur les noms de ses parents. Filiation à vérifier.',7,8)
note(245,'La date du décès varie selon les compilations. Seule l’année est retenue.',8)
d[245]['death']='1794'
note(241,'L’année de naissance varie selon les arbres, 1732 chez Ott ou 1747 chez Greco. À vérifier.')
d[241]['birth']=''
note(481,'Aussi nommée Barbara Catherine Stopfer, selon les arbres.')
source(11,'Zs30','Geneanet • Ascendance de Laurent Hubsch, arbre scmwaltertran')
source(12,'Zad124','Geneanet • Ascendance de Georges Stubel, arbre adrian1')
source(13,'Zm124','Geneanet • Ascendance de Georges Stübel, arbre merckeric')
source(14,'Ze123','Geneanet • Ascendance de Marguerite Heintz, arbre efaust')
source(15,'Zs123','Geneanet • Ascendance de Marguerite Heintz, arbre swax')
source(16,'Nr60','Geneanet • Ascendance de Michel Huebsch, arbre de Robert Greco')
source(17,'g61','Geneanet • Marie Eve Kolb, arbre glustig')
source(18,'e249','Geneanet • Anne-Marie Riedinger, arbre eweiser')
source(19,'a125','Geneanet • Salomé Boehles, arbre adrian1')
loadchart('Zs30',30,11)
loadchart('Zad124',124,12)
loadchart('Zm124',124,13)
loadchart('Ze123',123,14,{123,246})
loadchart('Zs123',123,15,{123,246})
for k in (247,494,495):del d[k]
d[123]['death']='1834'
note(123,'Mariage le 16 septembre 1805 à Riedseltz. Décès donné le 13 février ou le 17 septembre 1834. Sa mère serait Marie Ève Müller ou Madeleine Kubler selon les arbres. Filiation maternelle laissée ouverte.')
note(246,'Naissance en 1758 ou 1759 selon les compilations. Le nom de la mère de Marguerite est incertain.')
d[246]['birth']=''
note(481,'Aussi nommée Barbara Catherine Stopfer. Décès donné en 1770 ou en 1788 selon les arbres.',16)
d[481]['death']=''
d[241]['sources']+=['H16']
d[61]['sources']+=['H17']
d[125]['sources']+=['H19']
note(249,'Aussi nommée Riedenger. Décès indiqué au 9 mars ou au 16 février 1805. Certaines sources donnent 1748 pour sa naissance.',18)
d[249]['death']='1805'
note(248,'Maçon. Mariage avec Anna Maria Riedinger le 30 janvier 1769 à Altenstadt. Origine incertaine, Preuschdorf ou Bernschdorf. Le décès à Philippsbourg est contesté par un relevé qui le situe en 1794 à Altenstadt.')
d[248]['bp']=d[248]['dp']=''
note(497,'Autre identité proposée dans deux arbres, Marie-Barbe Breissin née vers 1715. Prénoms et dates à vérifier sur pièces.')
d[497]['birth']=''
note(496,'Variante Simonis Stübel. Union vers 1728. L’identité de sa conjointe diverge selon les arbres.')
note(121,'Née en 1777 ou 1778 selon les arbres.')
note(122,'Dit « le moyen ». Mariage avec Marguerite Heintz le 16 septembre 1805 à Riedseltz.')
note(480,'Aussi nommé Augustinus ou Augustus.')
note(498,'Graphie Riedenger dans un autre arbre. Année de naissance estimée.')
note(499,'Graphie Weisshaar dans un autre arbre.')
d[996]['bp']='Bingen, Allemagne'
d[1999]['surname']=''
d[1999]['given']='Anne'
note(1999,'Prénoms incertains, Anne-Catherine ou Anne-Christine. Nom de famille inconnu.')
for n in [484,485,486,487,968,969,970,971]:
 if n in d and d[n]['birth']=='1724':d[n]['birth']='';note(n,'L’année 1724 donnée par l’arbre impliquerait un enfant à 15 ans. Naissance à vérifier.')
for n,r in sorted(d.items()):
 if n not in [30,31]:assert n//2 in d
 print(n,*r.values())
json.dump(d,open('new.json','w'),ensure_ascii=False,indent=2)
json.dump(src,open('new_sources.json','w'),ensure_ascii=False,indent=2)
