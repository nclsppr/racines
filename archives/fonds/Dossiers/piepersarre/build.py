import json
s={}
p={}
def source(i,desc,path):
 s['P'+str(i)]={'title':'Geneanet • '+desc,'url':'https://gw.geneanet.org/'+path}
source(1,'André Thomas, Auguste Pieper et ses ascendants','anthomas?lang=en&m=A&n=pieper&p=auguste&siblings=on&notes=on&t=T&v=6&image=on&marriage=on&full=on')
source(2,'Philippe Pillet, ascendance de Guillaume Pieper','pilou1964?lang=en&m=A&n=pieper&p=guillaume&siblings=on&notes=on&t=T&v=6&image=on&marriage=on&full=on')
for n,nom,li in [(3,'Charles Alexandre Michel','michel/charles+alexandre'),(4,'Angélique Augustin','augustin/angelique'),(5,'Margaretha Feibel','feibel/margaretha'),(6,'Bernhard Bommersbach','bommersbach/bernhard')]:
 source(n,'Philippe Pillet, ascendance de '+nom,'pilou1964?lang=en&m=A&t=T&v=6&n='+li.replace('/','&p=')+'&image=on&marriage=on&full=on')
sa='Sarrelouis (Saarlouis)'
data="""16|Guillaume|PIEPER|6 APR 1823|8 NOV 1881|12|Né à Sarrelouis. Mariage indiqué le 8 janvier 1852 avec Anna Maria Müller.
17|Anna Maria|MÜLLER|1825||12|Aussi prénommée Ana Maria. À distinguer de Marguerite Muller, sa belle-fille.
32|Johann Joachim Friderich Baltazar|PIEPER|1793|6 OCT 1873|12|Le 6 janvier chez Thomas et Pillet, le 6 juin chez lionelp78. Mariage à Sarrelouis le 19 juillet 1820.
33|Suzanne|MICHEL|29 MAR 1800|1872|12|Couturière. Décès le 3 janvier selon Pillet, le 3 février selon Thomas. Mois à vérifier.
34|Claudius|MÜLLER|||1|Maréchal-ferrant d’après André Thomas.
35|Catherine|EGLESS||16 FEB 1866|1
64|Christian|PIEPER|||2|Père présumé de Joachim selon Pillet. Chercher le mariage de 1820 à Sarrelouis.
65|Elisabeth|KÖHN|||2|Mère présumée de Joachim selon Pillet. Chercher le mariage de 1820 à Sarrelouis.
66|Antoine|MICHEL|24 APR 1762|31 DEC 1813|12|Cordonnier. Aussi prénommé Anton. Mariage à Sarrelouis le 17 avril 1787.
67|Apolline|KREUTZER|20 JUN 1766|21 DEC 1813|12|Aussi prénommée Appoline.
132|Charles Alexandre|MICHEL|1721|1813|23
133|Angélique|AUGUSTIN|1719|1803|24
134|Mathias|KREUTZER|1716|1773|12
135|Margaretha|FEIBEL|1723|1783|125|Marguerite chez André Thomas.
264|Jacob|MICHEL|1693|1775|23
265|Magareth|GUDENDORF|1695|1769|23|Graphie du prénom selon Pillet.
266|Jean Augustin|AUGUSTIN|1691|1750|24
267|Agnès|REUTER|1690|1762|24
268|Nikolaus|KREUTZER|ABT 1684|ABT 1739|12
269|Magdalena|PETITJEAN|1677|1762|12|Magdeleine Petit Jean selon Pillet.
270|Valentin|FEIBEL|||25
271|Marie Margaretha|METZINGER|1691||25
528|Paul Jacob|MICHEL|ABT 1659|1719|23
529|Margareth|HAAS||1736|23
530|Jean Georg|GUDENDORF|ABT 1657|1729|23
531|Anna Catherina|LEMMERSDORFF|ABT 1665|1740|23
532|Johannes Fiedrich|AUGUSTIN|1665|1729|24|Graphie des prénoms selon Pillet.
533|Angela|PAULUS|1669|1740|24
534|Nikolaus|REUTER|1653|1716|24
535|Angelina|BALTZER||1730|24
536|Franz|KREUTZER||1723|2
537|Dorothé|RUPP||1708|2
538|Firmin|PETIT JEAN|||2
539|Barbe|CHARPENTIER||1708|2
542|François|METZINGER|1658|1721|25
543|Marie Madeleine|GOUT|1671|1721|25
1056|Pierre|MICHEL|ABT 1627|1708|3
1057|Gertrude|BOMMERSBACH|ABT 1630||3|Lien avec Bernhard et Anna Entgen à vérifier.
1062|Jean|LEMMERSDORFF||1689|3
1063|Anna|BRAUN||1705|3
1064|Johannes Joacob|AUGUSTIN|1639|1700|4|Graphie des prénoms selon Pillet.
1065|Susanna||1643|1697|4|Nom de naissance inconnu.
1084|Nicolas|METZINGER||1675|5|Ascendance écartée pour incohérence chronologique. Homonymie possible avec la branche Muller.
1085|Marie Barbe Marguerite|BALLEVRE|1637||5
1086|Valentin|GOUT||1706|5
1087|Barbe Jeanne de Trèves|HOLLANT||1679|5
2114|Bernhard|BOMMERSBACH|ABT 1607|ABT 1664|36
2115|Anna Entgen|KREMER|||3
2170|Mathias|BALLEVRE||1657|5
2172|Jean|GOUT||1666|5|Autre graphie Gutt.
2173|Barbe|SPOREN|||5
4228|Conrad|BOMMERSBACH|1575|1618|36|Mariage indiqué en 1597. Hypothèse généalogique.
4229|Gertrud|SCHMIDT|1575|1629|36|Hypothèse généalogique à vérifier.
8456|Johann|BOMMERSBACH|1540|1606|6|Mariage indiqué en 1570. La localisation à Sarrelouis est anachronique.
8457|Susanna|ROHRER|1550|1599|6|Filiation et dates à vérifier.
16912|Clässgen|BOMMERSBACH|1510|1605|6|Piste non vérifiée. Le mariage est donné en 1534 à Sarrelouis, ville fondée en 1680. Localité historique incertaine.
16913|Maria Katharina|MÜLLER|1512||6|Piste non vérifiée. La naissance est localisée à Sarrelouis avant la fondation de la ville.
16914|Jacob|ROHRER|||6|Piste non vérifiée.
16915|Anna|BARBARA|||6|Barbara figure comme patronyme chez Pillet. À vérifier."""
for line in data.splitlines():
 a=line.split('|')
 n=int(a[0])
 p[n]=dict(given=a[1],surname=a[2],birth=a[3],death=a[4],bp=sa if n in [16,33,66,67] else '',dp=sa if n in [32,33,35,66,67] else '',sources=['P'+c for c in a[5]],note=a[6] if len(a)>6 else '')
 assert n//2==8 or n//2 in p
for n in [16912,1084,1064,2170]:
 while n>8:print(n,p[n]['given'],p[n]['surname'],end=' > ');n=n//2
 print()
print(len(p))
for f,o in [('new.json',p),('new_sources.json',s)]:json.dump(o,open(f,'w'),ensure_ascii=False,indent=2)
source(7,'laureu, Joachim Pieper et Suzanne Michel','laureu?lang=en&n=pieper&p=joachim+friedrich+balthazar')
source(8,'detlef55, le meunier de Bommersbach','detlef55?lang=en&n=bommersbach&p=classgen')
source(9,'Jean Marc Ehly, Clässgen Bommersbach','jmehly?lang=en&n=bommersbach&p=classgen')
for n in [32,33,64,65]:p[n]['sources'].append('P7')
p[32]['note']='Naissance possiblement le 6 janvier à Lenzen (Elbe), Brandebourg, selon laureu. Autre date proposée le 6 juin. Marié le 19 juillet 1820 à Sarrelouis.'
p[16912].update(birth='ABT 1510',death='ABT 1605',note='Meunier à Bommersbach, près de Bous, selon plusieurs arbres. Rechercher le registre de justice de Lisdorf-Ensdorf. Dates et filiation incertaines.',sources=['P6','P8','P9'])
p[16913].update(birth='ABT 1512',note='Identité de l’épouse incertaine. Müller peut aussi désigner le métier de meunier. Les arbres varient sur le prénom et la date du mariage.',sources=['P6','P8','P9'])
for f,o in [('new.json',p),('new_sources.json',s)]:json.dump(o,open(f,'w'),ensure_ascii=False,indent=2)
