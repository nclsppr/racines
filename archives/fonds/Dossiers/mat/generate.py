from pars import rows
import re, json, os, datetime as dt
os.chdir(os.path.dirname(os.path.abspath(__file__)))
g='https://gw.geneanet.org/'
u=g+'straussjeanloui?lang=en&m=A&n=crouvoisier&p=liliane+marguerite&t=Z&v=16&birth=on&birth_place=on&marr=on&marr_date=on&marr_place=on&death=on&death_place=on&occu=on'
s={}
def src(n,t,url):s[n]={'title':t,'url':url}
src('L1','Témoignage de Nicolas • Lucien et Liliane, parents de Chantal','')
src('L2','Insee • Lucien Armand Leydinger, décès 2022, Sarreguemines n° 64','https://www.libramemoria.com/defunts/leydinger-lucien/a1163eee317042258b2cb49bb9e8e3e8')
src('L3','Geneanet • Jean-Louis Strauss, couple Leydinger et Crouvoisier',g+'straussjeanloui?lang=en&n=crouvoisier&p=liliane+marguerite')
src('L4','Geneanet • jetienne, couple Leydinger et Crouvoizier',g+'jetienne?lang=en&n=crouvoizier&p=liliane+marguerite')
src('L5','Geneanet • Nathalie Karamol, parents de Liliane Marguerite',g+'karanat57?lang=en&n=crouvoisier&p=liliane+marguerite')
src('L6','Insee • Décès de Joseph en 1981 et d’Élise en 1995 à Freyming-Merlebach','https://www.data.gouv.fr/fr/datasets/fichier-des-personnes-decedees/')
src('L7','Sarrebourg • Répertoire matricule, Joseph Jean Baptiste, vue 134','https://en.geneanet.org/archival-registers/view/297656/134?individu_filter=3898215')
src('L8','Geneanet • Élise Hubsch et mariage de Riedseltz, arbre Karamol',g+'karanat57?lang=en&n=hubsch&p=elise+elisabeth')
src('C1','Geneanet • Tableau de Jean-Louis Strauss, ascendance de Liliane',u)
src('C2','Geneanet • Tableau de jetienne, ascendance de Liliane',u.replace('straussjeanloui','jetienne').replace('crouvoisier','crouvoizier'))
src('C3','Geneanet • François Guerquin, ascendance de Joseph Crouvoisier',u.replace('liliane+marguerite','joseph').replace('straussjeanloui','chocoline').replace('v=16','v=10'))
def lineno(l):return int(l[0].replace(',',''))
def asdict(f):return {lineno(l):l for l in rows(f)}
raw=asdict('tables'); j=asdict('tjet');c=asdict('choc')
def eq(i,base):return i+(base-1)*2**(i.bit_length()-1)
def date(x):
 if not x:return ''
 for pre,z in [('before ','BEF '),('after ','AFT '),('about ','ABT '),('ABT ','ABT '),('v','ABT ')]:
  if x.startswith(pre):return z+date(x[len(pre):].replace(' Julien',''))
 if re.match(r'^\d{4}/\d{4}$',x):return 'BET '+x[:4]+' AND '+x[5:]
 if len(x)==4:return x
 if len(x)==7:return dt.datetime.strptime(x,'%m/%Y').strftime('%b %Y').upper()
 return dt.datetime.strptime(x,'%m/%d/%Y').strftime('%-d %b %Y').upper()
def city(x):
 return x.replace('Donnelay 57)','Donnelay (57)').replace('Vic / Seille','Vic-sur-Seille').replace('Vic sur Seille','Vic-sur-Seille').replace('Chäteau Salins','Château-Salins').replace('Freyming Merlebach','Freyming-Merlebach').replace('(Valais, Suisse)','Valais, Suisse').replace('Réchicourt le Chateau','Réchicourt-le-Château').replace(' (57)','').replace(', Moselle, France','').replace(' (67)',' (Bas-Rhin)').replace(' (54)',' (Meurthe-et-Moselle)').replace(' (31)',' (Haute-Garonne)')
def entry(l,key):
 n,x,bi,bp,sp,md,mp,de,dp,occ=l
 x=x.replace(',','').replace('Xxx','?').replace(' (Henry)','').replace(' (Peltre)','').replace(' (Madeleine)','').replace('Nnn ','? ').replace('X ','? ') if x.startswith(('X ','Nnn ')) else x.replace(',','').replace('Xxx','?').replace(' (Henry)','').replace(' (Peltre)','').replace(' (Madeleine)','')
 if x in ['? ?','Private person','? HINSELIN','? BONTOUX','? FONTAINE','? PIDOLOT','? PERISSE','? MICHEL','? Jeannette','? JEANMARIEN']: return
 given,sur=x.rsplit(' ',1)
 data=dict(given=given.replace('?',''),surname=sur.replace('?',''),birth=date(bi),bp=city(bp),death=date(de),dp=city(dp),note=occ.replace('Manoeuvre','Manœuvre').replace('du marie','du maire')+('.' if occ else ''),sources=[key])
 return data
D={};w={}
for a,k,b in [(raw,'C1',7),(j,'C2',7),(c,'C3',14)]:
 for i,r in a.items():
  n=eq(i,b)
  if n in [7,15] or (k=='C3' and i in (54,55)):continue
  p=entry(r,k)
  if not p:continue
  if n not in D:D[n]=p
  else:
   if k=='C3' and i in [12,13,14,15]:
    p['sources'].append('C1');D[n]=p
   else:
    D[n]['sources'].append(k)
    for field in ['birth','death','dp','bp','note']:
     if not D[n][field] and p[field] and not (k=='C2' and i==264 and field=='birth'):D[n][field]=p[field]
  if not i%2 and r[5] and i+1 in a and a[i+1][5]==r[5] and n//2 not in w:
   w[n//2]=(date(r[5]),city(r[6]),k)
def amend(i,**vals):D[eq(i,7)].update(vals)
amend(2,sources=['L6','L7','L3','C1','C2','C3'],note='Le registre matricule indexé à Sarrebourg le donne fils de Jean Baptiste Crouvoisier et Félicie Robert. Décès n° 10 à Freyming-Merlebach.')
amend(4,sources=['L7','C1','C2','C3'])
amend(5,sources=['L7','C1','C2','C3'])
amend(8,note='La date de naissance de 1830 est donnée par Strauss et Guerquin. Jetienne propose 1832 ou 1833. Mariage à Bourdonnay ou Donnelay selon les arbres.')
amend(9,note='Jetienne propose 1832. Strauss et Guerquin donnent le 11 mai 1831.')
amend(66,note='Lieu de naissance à vérifier. Jetienne donne Conthil et Strauss Guéblange-lès-Dieuze.')
amend(133,note='Jetienne propose les variantes Nikel et Miquel.')
amend(264,note='La naissance vers 1678 suggérée par jetienne est incompatible avec le mariage en 1684. Date écartée.')
amend(70,note='Guerquin propose Bisping pour la naissance et le 14 mars 1828 pour le décès. Les deux actes restent à vérifier.')
amend(71,note='Pour ce couple, les tableaux de Strauss et Guerquin divergent dans le détail des dates. Contrôler les actes.')
amend(2**0*39,note='Le père de Catherine Girard-Rousselot n’est pas indiqué dans le tableau de Strauss.')
D[15]=dict(given='Élise',surname='HUBSCH',birth='25 AUG 1898',death='5 JUN 1995',bp='Riedseltz (Bas-Rhin)',dp='Freyming-Merlebach',note='Aussi écrite Hübsch. Élisabeth dans certains arbres. L’Insee donne Élise Hubsch et le décès n° 190. Naissance à contrôler aux AD 67, 4 E 400/23, année 1898, page 13.',sources=['L6','L8','C1','C2'])
D[6]=dict(given='Lucien Armand',surname='LEYDINGER',birth='30 AUG 1936',bp='Merlebach',death='2 FEB 2022',dp='Sarreguemines',note='Nicolas a confirmé son identité. La copie intégrale de l’acte de décès n° 64 devrait nommer ses parents et, si elle y figure, son épouse.',sources=['L1','L2'])
D[7]=dict(given='Liliane',surname='',birth='',bp='',death='',dp='',note='Nom d’usage Leydinger. Deux arbres citent une Liliane Marguerite Crouvoisier ou Crouvoizier, épouse de Lucien Leydinger, sans donner de dates pour ce couple. Son identité reste à confirmer.',sources=['L1','L3','L4','L5'])
for n in list(sorted(D)):
 if n>15 and n//2 not in D:print('orphelin',n,D.pop(n));continue
 if n>7:D[n]['hyp']=True
for n in list(w):
 if not (n in D and 2*n in D and 2*n+1 in D):del w[n]
w[7]=['21 MAY 1923','Riedseltz (Bas-Rhin)','L8']
w[28]=['10 JAN 1860','','C1']
print('branche',len(D),'mariages',len(w))
for f,v in [('new',D),('new_sources',s),('mar',w)]:json.dump(v,open(f+'.json','w'),ensure_ascii=False,indent=2)
