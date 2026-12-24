import re,html,json
def parse(src):
 data=open(src).read().split('list-style-type:',1)
 stack=[int(src[1:])]
 out={}
 for line in ('list-style-type:'+data[1]).splitlines():
  if line=='</li>':
   stack.pop()
   if len(stack)==1 and stack[0]*2+1 in out:break
  elif 'list-style-type:' in line:
   n=stack[-1]*2+int('circle' in line)
   stack.append(n)
   name=html.unescape(line.split('">')[-1].split('</')[0])
   match=re.search(r'<a [^>]+>(.*?)</a>',line)
   if not match:print(line); continue
   name=html.unescape(match[1])
   dates=re.search(r'<bdo[^>]*>(.*?)</bdo>',line)
   dt=dates[1] if dates else ''
   assert n not in out
   out[n]=name,dt
 return out
def dump(file,data):json.dump(data,open(file,'w'),ensure_ascii=False,indent=2)
def gd(text):
 if not text:return ''
 return ('BEF ' if text.startswith('/') else 'AFT ' if text.endswith('/') else 'ABT ' if 'ca' in text else '')+text.replace('/','').replace('ca ','')
urls=json.load(open('urls.json'))
sources={}
out={}
def source(i,f,t):sources['M'+str(i)]=dict(title='Geneanet • '+t,url=urls[f])
for k,ss,p in [(74,1,'Jean Foltz, arbre de Jacques Joubert'),(76,2,'Jean Dor, arbre de Martine Copeland'),(77,3,'Anne Kieffer, arbre de Martine Copeland')]:
 src='L'+str(k)
 source(ss,src,'Ascendants de '+p)
 for n,(name,date) in parse(src).items():
  if name in ['? ?','X BRAUN']:continue
  nom=name.split()[-1]
  assert nom.isupper(),nom
  pren=name.rsplit(' ',1)[0]
  if date.startswith('†'):date='-'+date[1:]
  bi,_,de=date.partition('-')
  out[n]=dict(given=pren,surname=nom if nom!='NN' else '',birth=gd(bi),death=gd(de),bp='',dp='',note='Filiation proposée par un arbre en ligne. À vérifier sur acte.',sources=['M'+str(ss)])
  if nom=='NN':out[n]['note']='Nom de naissance inconnu. Filiation à vérifier sur acte.'
print(len(out));dump('new.json',out)
updates={}
def upd(n,f,title,birth,death,bp,dp,note):
 i=4+len(updates)
 source(i,f,title+(' • E. Jacobs' if f.isdigit() else ' • M. Copeland'))
 updates[n]=dict(birth=birth,death=death,bp=bp,dp=dp,note=note,sources=['M'+str(i)])
upd(9,'9','Marguerite Muller','20 JUL 1873','8 JAN 1951','Merlebach','Merlebach','Le 20 juillet concorde avec le relevé de Jacobs et les tableaux Pieper–Muller. Une fiche familiale indique le 22.')
upd(18,'18','Pierre Muller','9 AUG 1844','30 APR 1918','Saint-Avold','Merlebach','Garde champêtre selon la famille. Cloutier et mineur de fond selon Jacobs.')
upd(19,'19','Marie Dorr','21 JUN 1845','1 SEP 1920','Merlebach','Merlebach','Le 21 juin 1845 concorde avec les relevés Jacobs et mic0417. Le tableau familial comporte une erreur d’année. Acte à contrôler.')
upd(36,'36','François Muller','29 MAR 1816','9 OCT 1888','Saint-Avold','Merlebach','Cloutier.')
upd(37,'37','Catherine Foltz','8 DEC 1806','10 OCT 1849','Betting-lès-Saint-Avold','Saint-Avold','Jacobs donne 1806, contre 1808 dans la liste familiale. À vérifier dans le registre de Betting.')
upd(38,'38','Jacob Dorr','14 JAN 1826','27 FEB 1895','Hestroff','Merlebach','Maçon. Aussi Jacob Dorr. La famille le dit né en 1825, les arbres Jacobs et bejoke indiquent 1826.')
upd(39,'39','Victorine Manck','12 APR 1821','26 JAN 1889','Apach','Merlebach','Aussi Manck et Victoire. Jacobs donne 1821, contre 1823 dans la liste familiale. Vérifier à Apach.')
upd(72,'72','Pierre Muller','11 MAY 1789','31 JUL 1860','Morsbach','Saint-Avold','Cloutier. Les sources divergent sur le nom de sa mère. Vérifier son mariage à Saint-Avold le 29 avril 1815.')
upd(73,'73','Catherine Mathieu','4 NOV 1787','16 MAR 1862','Saint-Avold','Saint-Avold','')
upd(74,'74','Jean Foltz','22 NOV 1778','26 FEB 1827','Betting-lès-Saint-Avold','Betting-lès-Saint-Avold','Maçon. Joubert donne le même jour et lieu de naissance. Filiation à confirmer par le mariage de 1805.')
upd(75,'75','Catherine Tavaillon','ABT 1769','4 AUG 1843','Henriville','Betting-lès-Saint-Avold','Aussi Davailon.')
upd(76,'76b','Jean Dor','27 FEB 1787','26 JAN 1837','Freistroff','Hestroff','Tisserand. Aussi Dorr ou Dohr.')
upd(77,'77b','Anne Kieffer','15 JAN 1802','26 JAN 1865','Hestroff','Hestroff','Aussi Anna Kieffer.')
upd(78,'78','Nicolas Manck','9 OCT 1792','9 MAY 1880','Merlebach','Merlebach','Charpentier. Père non renseigné. Même date de naissance que son épouse selon Jacobs, à contrôler.')
source(18,'L72','Parents de Pierre Muller selon rberthe')
updates[145]=dict(note='La famille indique Élisabeth Muller. L’arbre rberthe nomme Marguerite Wielf. Identification incertaine.',sources=['M18'])
updates[74]['sources'].append('M1')
updates[76]['sources'].append('M2')
updates[77]['sources'].append('M3')
dump('updates.json',updates);dump('new_sources.json',sources)
for n in sorted(out):print(n,out[n]['given'],out[n]['surname'],out[n]['birth'],out[n]['death'])
