from pathlib import Path
x=Path('album.py').read_text().replace('from make import','from make2 import').replace('Album-Pieper-Leydinger.pdf','Album-actualise.pdf')
x=x.replace('Les quatre premières générations  /  Les liens au-delà des parents sont issus des tableaux familiaux de 2014.','Les quatre premières générations  /  Les cases beiges signalent les pistes et les personnes à identifier.')
x=x[:x.index('card(402,397')]+"""card(402,397,183,68,'Lucien Armand Leydinger',['30 août 1936 • Merlebach','2 février 2022 • Sarreguemines'])
card(402,483,183,60,'Liliane Crouvoisier',['Nom d’usage Leydinger'])
card(612,173,195,43,'Auguste Pieper',['1866, Sarrelouis – 1920, Merlebach'])
card(612,223,195,43,'Marguerite Muller',['1873, Merlebach – 1951'])
rule(585,290,612,290,gray);card(612,290,195,55,'Parents d’Yvette',['À rechercher • Forbach, acte 379'],2)
rule(585,397,612,397,gray);card(612,397,195,56,'Parents de Lucien',['À rechercher • Sarreguemines, acte 64'],2)
conn(585,612,483,458,508)
card(612,458,195,43,'Joseph J.-B. Crouvoisier',['1896 – 1981 • Filiation à confirmer'],2)
card(612,508,195,43,'Élise Hubsch',['1898 – 1995 • Filiation à confirmer'],2)
txt(35,539,'Freyming-M. désigne Freyming-Merlebach. Les grands-parents maternels ont été identifiés par Nicolas.',8.8,'S',gray)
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
"""+x[x.index("head('Un chemin"):]
x=x.replace('Le parcours le plus long compte seize positions','Un autre parcours vers Adam compte seize positions')
x=x.replace('Les deux parents de Chantal','Les parents de Lucien Leydinger')
x=x[:x.index('La copie intégrale de sa naissance')]+"""Demander la copie intégrale du décès de Lucien Armand Leydinger à Sarreguemines, le 2 février 2022, acte n° 64. Vérifier les parents et le nom de l’épouse. Recouper avec la naissance du 30 août 1936 à Merlebach.','Sarreguemines • État civil','https://www.sarreguemines.fr/page/32-actes-detat-civil'),
('Les parents de Liliane Crouvoisier','Chercher son acte de naissance ou celui de son mariage avec Lucien. Les arbres L3, L4 et L5 attribuent à Liliane Marguerite les parents Joseph Crouvoisier et Élise Hubsch. Le mariage de ces derniers est signalé à Riedseltz le 21 mai 1923, avec une variante au 22 mai.','Service Public • Acte de mariage','https://www.service-public.gouv.fr/particuliers/vosdroits/F1432'),
"""+x[x.index("('Deux demandes distinctes"):]
x=x.replace('pour Gérard','pour Gérard')
x=x.replace('enumerate(src.items())','enumerate(list(src.items())[:9])').replace('Les 146 fiches','Les 505 fiches').replace('Les deux colonnes de droite du répertoire','Les colonnes Père et Mère').replace('La liste donne 1845, année retenue provisoirement.','Les relevés proposent le 21 juin 1845, à vérifier.')
x=x.replace('Les documents familiaux viennent d’une même correspondance et peuvent reproduire les mêmes erreurs.', 'Les arbres en ligne peuvent reprendre des erreurs communes. Les filiations proposées sont à vérifier.')
x=x[:x.index('pages=[')]
Path('pdf2.py').write_text(x)
