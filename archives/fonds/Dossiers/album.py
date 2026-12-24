from make import *
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.lib.utils import simpleSplit
from reportlab.lib.pagesizes import A4
for tag,f in zip(['R','I','S','B'],['noto/NotoSerif-Regular','noto/NotoSerif-Italic','open-sans/OpenSans-Regular','open-sans/OpenSans-Semibold']):
 fm.registerFont(TTFont(tag,'/usr/share/fonts/truetype/'+f+'.ttf'))
c=canvas.Canvas('../Album-Pieper-Leydinger.pdf',pagesize=A4)
c.setTitle('Nicolas Pieper | Arbre et répertoire des ascendants')
ink='#163D34';rust='#964526';paper='#FBF8F0';sage='#E7EDE3';gray='#455C56';line='#C7CFC4';white='#FFFFFF'
W,H=A4
def box(x,y,w,h,clr):
 c.setFillColor(HexColor(clr));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def txt(x,y,t,z=10,f='S',col=ink,align='l',mx=0):
 t=str(t);c.setFillColor(HexColor(col))
 if mx:z=min(z,z*mx/max(.1,fm.stringWidth(t,f,z)))
 c.setFont(f,z)
 {'l':c.drawString,'c':c.drawCentredString,'r':c.drawRightString}[align](x,H-y,t)
def par(x,y,t,w,z=10,ld=15,f='S',col=gray):
 for l in simpleSplit(t,f,z,w):
  txt(x,y,l,z,f,col); y+=ld
 return y
def rule(x,y,u,v,col=line,w=.6):
 c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.line(x,H-y,u,H-v)
def dot(x,y,r,col):
 c.setFillColor(HexColor(col));c.circle(x,H-y,r,fill=1,stroke=0)
def url(x,y,t,u,z=9):
 w=fm.stringWidth(t,'B',z);txt(x,y,t,z,'B',rust);rule(x,y+2,x+w,y+2,rust,.45)
 c.linkURL(u,(x,H-y-5,x+w,H-y+z),relative=0,thickness=0)
def head(cat,title,sub,wide=False):
 global W,H
 W,H=A4[::-1] if wide else A4
 c.setPageSize((W,H));box(0,0,W,H,paper)
 txt(35,34,'PIEPER    /    LEYDINGER',9,'B',rust);txt(W-35,34,cat.upper(),8,'B',gray,'r')
 rule(35,45,W-35,45)
 txt(35,85,title,27,'R',ink,mx=W-70)
 txt(36,108,sub,10,'S',gray,mx=W-72)
 txt(35,H-22,'Nicolas Pieper     /     Archives familiales privées',8,'S',gray)
 txt(W-35,H-22,str(c.getPageNumber()).zfill(2),9,'B',ink,'r')
 rule(35,H-36,W-35,H-36)
 c.bookmarkPage('p'+str(c.getPageNumber()));c.addOutlineEntry(title,'p'+str(c.getPageNumber()))
def end():c.showPage()
def name(p):return (p['given']+' '+p['surname'].title()).strip()
head('Arbre de famille   •   Moselle','Les ascendants de Nicolas Pieper','Les quatre premières générations  /  Les liens au-delà des parents sont issus des tableaux familiaux de 2014.',True)
for x,t in [(36,'01    NICOLAS'),(216,'02    PARENTS'),(402,'03    GRANDS-PARENTS'),(612,'04    ARRIÈRE-GRANDS-PARENTS')]:txt(x,147,t,8,'B',rust)
def conn(x,u,y,a,b):
 mid=(x+u)/2;rule(x,y,mid,y,gray);rule(mid,a,mid,b,gray)
 for v in [a,b]:rule(mid,v,u,v,gray)
conn(187,216,339,238,440);conn(373,402,238,186,290);conn(373,402,440,397,483);conn(585,612,186,171,221)
def card(x,y,w,h,t,lines,alt=0):
 box(x,y-h/2,w,h,[sage,ink,'#F1EDE3'][alt]);box(x,y-h/2,2,h,[ink,rust,'#BEA78F'][alt])
 yy=y-len(lines)*7+5
 txt(x+10,yy,t,12,'R',white if alt==1 else ink,mx=w-19)
 for i,l in enumerate(lines):txt(x+10,yy+15+13*i,l,8.5,'S',white if alt==1 else gray,mx=w-19)
card(35,339,152,74,'Nicolas Pieper',['10 septembre 1992','Saint-Avold'],1)
card(216,238,157,86,'Gérard Léon Pieper',['13 août 1959 • Merlebach','23 août 2016 • Forbach'])
card(216,440,157,75,'Chantal Leydinger',['10 juin 1960 • Creutzwald','Nom d’usage Pieper'])
card(402,186,183,68,'Guillaume « Willy » Pieper',['9 janvier 1914 • Merlebach','25 octobre 1988 • Freyming-M.'])
card(402,290,183,74,'Marguerite Yvette Breyer',['30 janvier 1928 • Freyming-M.','16 octobre 1997 • Forbach'])
card(402,397,183,60,'Père de Chantal',['Identité à retrouver'],2)
card(402,483,183,60,'Mère de Chantal',['Nom de naissance à retrouver'],2)
card(612,173,195,43,'Auguste Pieper',['1866, Sarrelouis – 1920, Merlebach'])
card(612,223,195,43,'Marguerite Muller',['1873, Merlebach – 1951'])
rule(585,290,612,290,gray);card(612,290,195,55,'Parents d’Yvette',['À rechercher • Forbach, acte 379'],2)
txt(613,373,'POUR LES DEUX LIGNÉES',8,'B',rust)
par(613,393,'La copie intégrale du mariage de Gérard et Chantal devrait nommer leurs quatre parents. Le livret de famille peut déjà contenir ces noms.',184,9.5,15)
txt(35,539,'Freyming-M. désigne Freyming-Merlebach. Les communes de naissance reprennent les libellés des sources.',8.8,'S',gray)
end()
head('Un chemin dans l’arbre','De Saint-Avold à Adam Manck','Quinze générations sur ce parcours. Les derniers liens restent hypothétiques.')
path=[];n=20116
while n:path.append(n);n//=2
path.reverse()
rule(50,150,50,612,ink,1)
for j,n in enumerate(path):
 p=d[n];y=150+j*33
 if j==12:box(35,y-13,269,102,'#F4E6D9')
 if j>=12 and j!=14:rule(50,y,50,y+33,rust,1)
 dot(50,y,4,ink if j<12 else rust)
 txt(65,y+3,str(j+1).zfill(2),8,'B',gray)
 txt(87,y+3,name(p) if n!=4 else 'Guillaume « Willy » Pieper',10,'B',ink,mx=150)
 txt(293,y+3,p['born'][-4:] if p['born'] and ' ' in p['born'] and p['born'].split()[0].isdigit() else p['born'] or '—',8.5,'S',rust,'r')
for y,title,t in [(150,'Les noms changent','Le tableau nomme Victorine Manque et son père Jean Jacques Dor dans deux lignées distinctes du couple ancestral.'),(280,'Un couple apparaît deux fois','Simon Schmitt et Suzanne Gries apparaissent par deux filles, Marie-Madeleine et Suzanne. Le répertoire leur attribue une seule fiche chacun.'),(419,'Le lien à confirmer','Pour Marie Merchen Manck, la liste donne Thilman Manck et Suzanne Christina, puis Thiel Mänck et Christina. Les deux descriptions pourraient désigner le même couple.'),(562,'Autour de 1530','La liste rattache Adam Manck et Christina à Thilman. Aucune pièce d’époque consultée ne confirme cette filiation. La date de naissance d’Adam est une estimation.')]:
 if y==150:t='Victorine est nommée Manque. Son père Nicolas est inscrit sous la forme Manck. Il faut chercher les deux graphies dans les actes.'
 txt(326,y,title,13,'R',ink);par(326,y+22,t,230,9.6,15)
box(35,694,525,89,sage);txt(49,716,'Comment lire les générations',12,'R')
par(49,737,'Les années à gauche sont celles des naissances. Le parcours le plus long compte seize positions en passant par Suzanne Schmitt. Il rejoint le même couple et les mêmes ancêtres, sans ajouter de nouvelle personne.',495,9.5,14)
end()
head('Vérifications   /   pièces à rechercher','Les actes à retrouver','Les liens soulignés ouvrent les démarches ou les fonds d’archives correspondants.')
for i,(title,body,label,href) in enumerate([
('Les deux parents de Chantal','La copie intégrale de sa naissance, le 10 juin 1960 à Creutzwald, devrait les nommer. Si le formulaire exige les noms recherchés, commencer par le livret familial ou demander conseil au service d’état civil au 03 87 81 89 89. Un descendant peut justifier sa filiation avec sa propre copie intégrale.','Service Public • Naissance avec filiation','https://www.service-public.gouv.fr/particuliers/vosdroits/F1427'),
('Les quatre grands-parents de Nicolas','La copie intégrale du mariage de Gérard Pieper et Chantal Leydinger donne normalement les parents de chaque époux. Vérifier la commune et la date sur le livret avant toute demande. Les formulaires peuvent demander les noms de ces parents.','Service Public • Acte de mariage','https://www.service-public.gouv.fr/particuliers/vosdroits/F1432'),
('Deux demandes distinctes à Forbach','Demander une copie intégrale pour Gérard Léon Pieper, décédé le 23 août 2016, acte 375, et une pour Marguerite Yvette Breyer, décédée le 16 octobre 1997, acte 379. La seconde pourrait identifier les deux parents d’Yvette. Ces actes sont gratuits et accessibles à tous.','Ville de Forbach • Choisir « Copie intégrale »','https://www.forbach.fr/fr/cnie-passeport-etat-civil-population/extrait-d-acte-de-deces_-fo.html'),
('Auguste Pieper et Marguerite Muller','Chercher leur mariage du 8 février 1901 dans les registres de Sarreguemines. Comparer les noms des parents et les dates de naissance. Pour Marguerite, deux jours sont indiqués en juillet 1873, le 20 et le 22.','Sarreguemines • Archives municipales','https://www.sarreguemines.fr/page/28-archives-municipales'),
('Les parents d’Auguste à Sarrelouis','Le Stadtarchiv de Saarlouis traite les naissances de plus de 110 ans. La date familiale est le 10 mars 1866. Demander la copie de l’acte avec les noms des parents et s’informer des frais éventuels avant commande.','Saarlouis • Stadtarchiv','https://www.saarlouis.de/leben-in-saarlouis/kultur/stadtarchiv/'),
('Pierre Muller et Marie Dorr','Vérifier le mariage du 18 octobre 1872 à Merlebach, aujourd’hui Freyming-Merlebach. La naissance de Marie indiquée en 1873 dans un tableau serait postérieure au mariage. La liste donne 1845, année retenue provisoirement.','Moselle • Archives départementales','https://www.archives57.com/')]):
 y=148+i*109;txt(36,y,str(i+1).zfill(2),10,'B',rust);txt(65,y,title,13,'R')
 yy=par(65,y+18,body,485,9.3,13);assert yy<=y+76
 url(65,yy+3,label,href);rule(36,y+89,559,y+89)
end()
head('Sources   /   méthode','D’où viennent les filiations ?','Les liens des sources A à E nécessitent l’accès à la messagerie de Nicolas.')
for i,(k,v) in enumerate(src.items()):
 y=143+i*49;txt(36,y,k,11,'B',rust);url(61,y,v['title'],v['url'],9.6)
 txt(61,y+16,[
 'La copie intégrale identifie les parents de Nicolas et donne leurs dates et lieux de naissance.',
 'Gérard est cité parmi les enfants du couple marié le 27 août 1952 à Merlebach.',
 'Deux tableaux décrivent les enfants d’Auguste et Marguerite, puis ceux de Pierre et Marie.',
 'Le tableau du mariage du 8 février 1901 et les légendes des portraits précisent les dates.',
 'Les quatre pages énumèrent les ancêtres de Marguerite Muller. Les actes anciens restent à vérifier.',
 'Le texte cite Chantal, née Leydinger, et Nicolas. Il concorde avec le relevé de décès.',
 'Gérard Léon Pieper, né le 13 août 1959 à Merlebach, décédé le 23 août 2016.',
 'Friederic Guillaume Nicolas Pieper, né le 9 janvier 1914 à Merlebach, décédé le 25 octobre 1988.',
 'Marguerite Yvette Breyer, née le 30 janvier 1928, décédée le 16 octobre 1997.'
 ][i],8.8,'S',gray,mx=495)
box(35,585,525,198,sage)
txt(50,611,'Lire le répertoire',14,'R')
y=634
for t in ['Les 146 fiches comprennent Nicolas. Chaque numéro Sosa situe une personne dans l’arbre. Le père porte le double du numéro de son enfant et la mère le double plus un. Les deux colonnes de droite du répertoire renvoient directement aux fiches des parents connus.',
'Les renvois explicites de la liste sont regroupés. Simon Schmitt et Suzanne Gries ont ainsi deux filles dans l’arbre. Les mentions entièrement anonymes sont omises. Le tiret indique une donnée manquante.',
'Les fichiers de décès confirment les identités et les dates. Ils ne donnent pas la filiation. Les documents familiaux viennent d’une même correspondance et peuvent reproduire les mêmes erreurs.']:
 y=par(50,y,t,493,9.35,13.3)+10
end()
pages=[(1,6),(7,8),(9,9),(10,10),(11,11),(12,12),(13,13),(14,15)]
for low,high in pages:
 ids2=[n for n in sorted(d) if low<=n.bit_length()<=high]
 title=f'Génération {low}' if low==high else f'Générations {low} à {high}'
 head('Répertoire des ascendants',title,'Les numéros « Père » et « Mère » renvoient à leur fiche. Les lettres indiquent les sources de la page 4.')
 y=137
 for x,t in [(36,'SOSA'),(79,'PERSONNE'),(259,'NAISSANCE'),(348,'DÉCÈS'),(433,'PÈRE'),(475,'MÈRE'),(519,'SOURCE')]:txt(x,y,t,7.8,'B',rust)
 rule(35,145,560,145)
 show=low!=11 and low!=12
 gen=0;y=151
 for i,n in enumerate(ids2):
  p=d[n]
  if high!=low and gen!=n.bit_length():
   gen=n.bit_length();box(35,y,525,18,ink);txt(40,y+12,'GÉNÉRATION  '+str(gen),8,'B',white);y+=20
  h=20 if not show else (33 if low!=1 else 37)
  if i%2==0:box(35,y,525,h,sage)
  for x,t,w in [(36,n,40),(79,name(p),173),(259,p['born'] or '—',84),(348,p['died'] or '—',81),(433,p['father'] or '—',39),(475,p['mother'] or '—',39),(519,''.join(p['sources']),39)]:
   txt(x,y+13,t,9.2 if x==79 else 8.6,'B' if x in (36,79) else 'S',ink if x in (36,79) else gray,mx=w)
  if show and p['note']:txt(79,y+25,p['note'],7.8,'S',gray,mx=475)
  y+=h
 assert y<800,(y,low)
 if low==9:
  txt(35,550,'Des métiers de génération en génération',15,'R')
  par(35,578,'La liste familiale décrit les deux Muller, Pierre (1789) et son fils François (1816), comme cloutiers. Le fils de François, également nommé Pierre (1844), aurait été garde champêtre. L’autre branche mène à Nicolas Manck (1792) et à son grand-père Nicolas (1746), tous deux charpentiers.',515,10,16)
 if low==14:
  txt(35,632,'Deux homonymes à distinguer',14,'R')
  par(35,657,'La liste présente deux Diedrich Schmitt, le père « der Alt » et le fils « der Jung ». Le premier aurait été maître armurier et maire de Hombourg en 1604 et 1605. Le second est cité avec la date de 1592, sans précision sur la nature de cet événement.',510,10,16)
 if low in [11,12]:txt(35,789,'Les variantes de noms, les métiers et les réserves sur les dates figurent dans les fiches interactives.',8.6,'S',gray)
 end()
c.save()
