from make3 import *
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.lib.utils import simpleSplit
from reportlab.lib.pagesizes import A4
for tag,f in zip(['R','I','S','B'],['noto/NotoSerif-Regular','noto/NotoSerif-Italic','open-sans/OpenSans-Regular','open-sans/OpenSans-Semibold']):
 fm.registerFont(TTFont(tag,'/usr/share/fonts/truetype/'+f+'.ttf'))
c=canvas.Canvas('../Album-Pieper-Leydinger-Walter.pdf',pagesize=A4)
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
head('Arbre de famille   •   Moselle','Les ascendants de Nicolas Pieper','Les quatre premières générations  /  Les cases beiges signalent les pistes et les personnes à identifier.',True)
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
card(402,397,183,68,'Lucien Armand Leydinger',['30 août 1936 • Merlebach','2 février 2022 • Sarreguemines'])
card(402,483,183,60,'Liliane Marguerite Crouvoisier',['Nom d’usage Leydinger'])
card(612,173,195,43,'Auguste Pieper',['1866, Sarrelouis – 1920, Merlebach'])
card(612,223,195,43,'Marguerite Muller',['1873, Merlebach – 1951'])
rule(585,290,612,290,gray);card(612,290,195,55,'Parents d’Yvette',['À rechercher • Forbach, acte 379'],2)
conn(585,612,397,360,409)
card(612,360,195,42,'Émile Pierre Leydinger',['Père de Lucien • Acte 64/2022'])
card(612,409,195,42,'Rose Walter',['Mère de Lucien • Acte 64/2022'])
conn(585,612,483,458,508)
card(612,458,195,43,'Joseph J.-B. Crouvoisier',['1896 – 1981 • Filiation à confirmer'],2)
card(612,508,195,43,'Élise Hubsch',['1898 – 1995 • Filiation à confirmer'],2)
txt(35,539,'Freyming-M. désigne Freyming-Merlebach. Gérard et Chantal s’y sont mariés le 21 juillet 1979 (J1).',8.8,'S',gray)
end()
head('Deux pistes anciennes','Du côté de Gérard et de Chantal','Les dates les plus anciennes proviennent d’arbres publiés. Ces deux parcours sont des hypothèses.')
for j,(n,branch) in enumerate([(16912,'Pieper, Michel et Bommersbach'),(116032,'Crouvoisier, Mercy et Hinzelin')]):
 x=35+268*j
 box(x,134,257,35,ink)
 txt(x+11,156,branch,11,'R',white)
 path=[]
 while n:path.append(n);n//=2
 for i,n in enumerate(path[::-1]):
  y=189+25*i;p=d[n]
  if i%2==0:box(x,y-14,257,23,sage)
  txt(x+5,y,i+1,8,'B',rust)
  txt(x+23,y,name(p) if n!=4 else 'Guillaume « Willy » Pieper',9,'B',mx=170)
  txt(x+249,y,p['born'][-4:] if p['born'][:1].isdigit() else p['born'] or '—',8.2,'S',rust,'r')
txt(36,633,'La piste de Sarre',13,'R')
par(36,655,'Le meunier Clässgen Bommersbach est situé près de Bous vers 1510 par les arbres P6, P8 et P9. Le registre de justice de Lisdorf-Ensdorf, cité indirectement, reste à contrôler. La lignée portant le nom Pieper s’arrête à Christian Pieper, père présumé de Joachim.',244,9.5,14)
txt(303,633,'La piste de Moselle',13,'R')
par(303,655,'Deux arbres donnent Joseph et Élise comme parents de Liliane. Ce premier lien conditionne la suite du parcours. Le tableau C1 propose aussi Demenge Rinier, né vers 1520. Les actes anciens correspondants restent à retrouver.',245,9.5,14)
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
par(49,737,'Les années à gauche sont celles des naissances. Un autre parcours vers Adam compte seize positions en passant par Suzanne Schmitt. Il rejoint le même couple et les mêmes ancêtres, sans ajouter de nouvelle personne.',495,9.5,14)
end()
head('Vérifications   /   pièces à rechercher','Les actes à retrouver','Les liens soulignés ouvrent les démarches ou les fonds d’archives correspondants.')
for i,(title,body,label,href) in enumerate([
('Émile Pierre Leydinger et Rose Walter','L’acte de décès de leur fils Lucien les nomme et les dit décédés. Pour préciser leurs dates et lieux de naissance, chercher la copie intégrale de la naissance de Lucien, le 30 août 1936 à Merlebach. Vérifier ensuite les registres de mariage du couple.','Freyming-Merlebach • Mairie','https://www.freyming-merlebach.fr/'),
('Les parents de Liliane Crouvoisier','Chercher son acte de naissance ou celui de son mariage avec Lucien. Les arbres L3, L4 et L5 donnent Joseph Crouvoisier et Élise Hubsch comme parents de Liliane. Le mariage de ces derniers est signalé à Riedseltz le 21 mai 1923, avec une variante au 22 mai.','Service Public • Acte de mariage','https://www.service-public.gouv.fr/particuliers/vosdroits/F1432'),
('Deux demandes distinctes à Forbach','Demander une copie intégrale pour Gérard Léon Pieper, décédé le 23 août 2016, acte 375, et une pour Marguerite Yvette Breyer, décédée le 16 octobre 1997, acte 379. La seconde pourrait identifier les deux parents d’Yvette. Ces actes sont gratuits et accessibles à tous.','Ville de Forbach • Choisir « Copie intégrale »','https://www.forbach.fr/fr/cnie-passeport-etat-civil-population/extrait-d-acte-de-deces_-fo.html'),
('Auguste Pieper et Marguerite Muller','Chercher leur mariage du 8 février 1901 dans les registres de Sarreguemines. Comparer les noms des parents et les dates de naissance. Pour Marguerite, deux jours sont indiqués en juillet 1873, le 20 et le 22.','Sarreguemines • Archives municipales','https://www.sarreguemines.fr/page/28-archives-municipales'),
('Les parents d’Auguste à Sarrelouis','Le Stadtarchiv de Saarlouis traite les naissances de plus de 110 ans. La date familiale est le 10 mars 1866. Demander la copie de l’acte avec les noms des parents et s’informer des frais éventuels avant commande.','Saarlouis • Stadtarchiv','https://www.saarlouis.de/leben-in-saarlouis/kultur/stadtarchiv/'),
('Pierre Muller et Marie Dorr','Vérifier le mariage du 18 octobre 1872 à Merlebach, aujourd’hui Freyming-Merlebach. La naissance de Marie indiquée en 1873 dans un tableau serait postérieure au mariage. Les relevés proposent le 21 juin 1845, à vérifier.','Moselle • Archives départementales','https://www.archives57.com/')]):
 y=148+i*109;txt(36,y,str(i+1).zfill(2),10,'B',rust);txt(65,y,title,13,'R')
 yy=par(65,y+18,body,485,9.3,13);assert yy<=y+76
 url(65,yy+3,label,href);rule(36,y+89,559,y+89)
end()
head('Sources   /   méthode','D’où viennent les filiations ?','Pour ouvrir les sources A à E, L9 et J1, il faut avoir accès à la messagerie de Nicolas.')
for i,(k,v) in enumerate(list(src.items())[:9]):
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
for t in ['Les 507 fiches comprennent Nicolas. Chaque numéro Sosa situe une personne dans l’arbre. Le père porte le double du numéro de son enfant et la mère le double plus un. Les colonnes Père et Mère renvoient directement aux fiches des parents connus.',
'Les renvois explicites de la liste sont regroupés. Simon Schmitt et Suzanne Gries ont ainsi deux filles dans l’arbre. Les mentions entièrement anonymes sont omises. Le tiret indique une donnée manquante.',
'Les fichiers de décès confirment les identités et les dates. Ils ne donnent pas la filiation. Les arbres en ligne peuvent reprendre des erreurs communes. Les filiations proposées sont à vérifier.']:
 y=par(50,y,t,493,9.35,13.3)+10
end()
head('État des recherches','Les repères de la branche maternelle','L’acte de décès de Lucien indique les noms de ses deux parents et de son épouse.')
for i,(title,body) in enumerate([
('Lucien Armand Leydinger et Liliane Marguerite Crouvoisier','Lucien, mineur retraité, est mort le 2 février 2022 à Sarreguemines. L’acte n° 64 dressé le 3 février le dit fils d’Émile Pierre Leydinger et de Rose Walter, tous deux déjà décédés. Il confirme l’identité de son épouse. La copie certifiée du 8 février se trouve dans le courriel du 9 février 2022 (L9).'),
('Sylvain, frère cadet de Liliane','Nicolas se souvient du décès de Sylvain quand il était jeune. Ce prénom ne figure pas dans les fratries consultées. Il est conservé sur la fiche de Liliane sans l’attribuer à un autre frère ni lui supposer des parents.'),
('Joseph Jean Baptiste Crouvoisier','Le fichier Insee indique une naissance le 3 novembre 1896 à Juvelize et un décès le 8 janvier 1981 à Freyming-Merlebach, acte n° 10. L’index du répertoire matricule de Sarrebourg le rattache à Jean Baptiste Crouvoisier et à Félicie Robert.'),
('Élise Hubsch','L’Insee situe sa naissance à Riedseltz le 25 août 1898 et son décès à Freyming-Merlebach le 5 juin 1995, acte n° 190. L’arbre H10 cite les Archives du Bas-Rhin, 4 E 400/23, année 1898, page 13. Il reste à relire l’acte lui-même.'),
('Trois mariages à Riedseltz','Les relevés donnent Laurent Hübsch et Marguerite Stübel le 4 octobre 1879, Michel Huebsch et Marie Ève Kolb le 10 janvier 1827, Georges Kolb et Marguerite Heintz le 16 septembre 1805. Les actes des enfants permettront de vérifier les liens entre ces couples.'),
('Les limites des arbres en ligne','Le répertoire conserve les variantes de dates dans les fiches interactives. Il écarte les liens les plus fragiles, dont les parents proposés pour Nicolas Simonin en 1640. Les généalogies remontant au XVe siècle sans pièces intermédiaires restent des pistes extérieures au fichier.')]):
 y=148+i*108;txt(36,y,str(i+1).zfill(2),10,'B',rust);txt(65,y,title,13,'R')
 par(65,y+21,body,480,9.6,14);rule(36,y+87,559,y+87)
end()
other=list(src.items())[9:]
for pos in range(0,len(other),23):
 head('Sources complémentaires','Relevés et arbres publiés  /  '+str(pos//23+1),'Les références soulignées sont cliquables. Les codes figurent aussi dans le répertoire.')
 for i,(k,v) in enumerate(other[pos:pos+23]):
  y=148+i*28;txt(36,y,k,9,'B',ink);t=v['title'];z=min(9.4,482*9.4/fm.stringWidth(t,'B',9.4))
  if v['url']:url(65,y,t,v['url'],z)
  else:txt(65,y,t,z,'B',gray)
  rule(35,y+9,560,y+9)
 end()
def table(group,generations):
 head('Répertoire des ascendants',generations,'Un astérisque indique une filiation proposée en ligne. Les deux parents de Liliane restent à confirmer.')
 for x,t in [(36,'SOSA'),(79,'PERSONNE'),(245,'NAISSANCE'),(330,'DÉCÈS'),(413,'PÈRE'),(454,'MÈRE'),(497,'SOURCES')]:txt(x,139,t,7.8,'B',rust)
 rule(35,147,560,147)
 for j,n in enumerate(group):
  p=d[n];y=151+21*j
  if j%2==0:box(35,y,525,21,sage)
  for x,t,w in [(36,n,38),(79,name(p)+(' *' if p.get('online') else ''),162),(245,p['born'] or '—',81),(330,p['died'] or '—',78),(413,p['father'] or '—',36),(454,p['mother'] or '—',36),(497,' '.join(p['sources']),62)]:
   txt(x,y+14,t,9.1 if x==79 else 8.6,'B' if x in (36,79) else 'S',ink if x in (36,79) else gray,mx=w)
 txt(35,794,'Les dates, lieux, variantes de noms et réserves sur les filiations sont détaillés dans le fichier interactif.',8.5,'S',gray)
 end()
ids2=sorted(d)
for i in range(0,len(ids2),30):
 grp=ids2[i:i+30];lo=grp[0].bit_length();hi=grp[-1].bit_length()
 title='Génération '+str(lo) if lo==hi else 'Générations '+str(lo)+' à '+str(hi)
 table(grp,title+'   /   '+str(i//30+1).zfill(2))
c.save()
