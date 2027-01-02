"""Familles alliées aux Leydinger. Identifiants GEDCOM distincts des numéros Sosa."""
import beauraing

ST='Sainte-Marie-aux-Chênes'
FM='Freyming-Merlebach'
PL='Puttelange-aux-Lacs'
DP='Diefenbach-lès-Puttelange'
SW='Stiring-Wendel'
F='Falck'
K='Kaltenhouse'
# Pour les proches rattachés à une famille déjà présente, conserver son identifiant.
# Identifiant, famille des parents, lien à confirmer, prénom, nom, sexe, naissance, décès, métier, sources et commentaire.
people=[
 (972001,960011,False,'Gilbert Charles Émile','LEYDINGER','M',('26 AUG 1934','Merlebach'),('23 MAR 1935','Creutzwald'),'','CIV28G LY3 LY13 LY71','Il meurt à 9 h 15, trois jours avant ses sept mois. Son père Charles Jacques, ouvrier mineur, déclare le décès.'),
 (972002,13,False,'Odile','WALTER','F',('31 MAY 1924','Merlebach'),('4 SEP 2006','Stiring-Wendel'),'','CIV28O EV24','Veuve de Joseph Weissgerber. Le décès nomme Georges Walter et Anne Wussler. Sa parenté avec Rose et son identification parmi les évacués de Joussé restent à vérifier.'),
 (972003,None,False,'Joseph','WEISSGERBER','M',None,('BEF 4 SEP 2006',''),'','CIV28O','Odile Walter est dite veuve à son décès.'),
 (972004,960010,False,'Hildegarde Marianne','RINNER','F',('26 FEB 1937','Stiring-Wendel'),('19 JAN 2022','Freyming-Merlebach'),'','CIV28H SRW4','Le service d’état civil confirme les noms de Louis Rinner et de Sophie Walter. À distinguer d’Hildegarde Émilie Leydinger, née elle aussi en 1937.'),
 (972005,None,False,'Jean-Pierre','MOSER','M',None,None,'','CIV28M','Père de Marie Rose selon le service d’état civil de Carling.'),
 (972007,972008,False,'André Paul Émile','GRAFFARD','M',('19 FEB 1913','Houdan (Yvelines)'),None,'Charcutier en 1937','GEN37M GEN37X','Domicilié à Houdan avec ses parents, tous trois charcutiers. Le mariage parisien donne son lieu et son jour de naissance. Le contrat est passé le 19 mars 1937 chez Mᵉ Denize à Houdan.'),
 (972008,None,False,'Alexandre Émile','GRAFFARD','M',None,None,'Charcutier en 1937','GEN37M','Père d’André. Le mariage de son fils le donne domicilié à Houdan avec son épouse.'),
 (972009,None,False,'Désirée Juliette Georgette','ÉGASSE','F',None,None,'Charcutière en 1937','GEN37M','Mère d’André. Au mariage de son fils, la mention « charcutiers » désigne ensemble Désirée et Alexandre. Le témoin Georges Égasse porte le même nom. Son lien avec elle reste inconnu.'),
 (972006,None,False,'Rose Catherine','DIBO','F',None,None,'','CIV28M','Mère de Marie Rose selon le service d’état civil de Carling.'),
 (960001,12,True,'Charles Jacques','LEYDINGER','M',('19 FEB 1906',ST),('6 DEC 1999','Creutzwald'),'','LY20 LY105 MV8 CB2 LY8 MID1 LY13','La table des naissances donne Karl Jakob au 19 février 1906, n° 5. Le fichier des décès porte le 6 décembre 1906, même jour et même mois que le décès en 1999, n° 155. L’acte de naissance permettra de lever cette divergence. Il épouse Emma Houllé le 10 avril 1931 à Merlebach, n° 23.'),
 (960002,12,True,'François Adam','LEYDINGER','M',('24 AUG 1908','Roncourt'),('9 FEB 1994','Haguenau'),'','LY22 MV9 LY55 LY58 LY8 MID1 AMW104 AMW105 LY83 CIV29J','Franz Adam dans la table de Roncourt, acte n° 15. Le relevé du mariage dans le Bas-Rhin désigne Jean et Marguerite Mohr comme parents. Décès n° 94. En juin 1934 la presse nomme les frères François et Jean Leidinger à Merlebach. En juillet les âges publiés, 25 ans et 29 ans, concordent avec les leurs. Le journal ne donne pas les parents.'),
 (960003,12,True,'Anne','LEYDINGER','F',('23 MAR 1910',ST),('20 SEP 2003','Saint-Avold'),'','LY20 MV10 CB1 LY8 MID1 EG10 LY1 FI34 FI35','Anna dans la table de Sainte-Marie. Le filtre sur le nom des deux parents fait ressortir un mariage en 1927 pour Anne née en 1910. Probablement celui du 21 septembre à Freyming, n° 62. Décès n° 316 à Saint-Avold.'),
 (960004,12,True,'Louis','LEYDINGER','M',('28 OCT 1911',ST),('4 MAY 1989',FM),'','LY20 MV11 CB1 LY8 MID1 LY14 EG9 LMP13 LMP14','Ludwig dans la table de Sainte-Marie. Le mariage n° 47 de Freyming est l’union probable de ce Louis avec Émilie Kaczmarek. Décès n° 142.'),
 (960005,12,True,'Erich','LEYDINGER','M',('13 JUN 1915',ST),('8 DEC 1944','Environs d’Aix-la-Chapelle, Allemagne'),'Militaire incorporé de force','LY84 DEF3 AE1 CB3 MV12 MV14 EMV1 RO1 EXN5 EXN1','Le palmarès du concours de Noël mentionne un écolier nommé Erich Leidinger à Freyming en janvier 1925. Le garçon né en juin 1915 aurait alors neuf ans et demi. Un Erich Leidinger obtient le certificat d’études avec mention bien à Merlebach en juillet 1929. Il pourrait s’agir de lui. Nommé Erick dans la fiche de Mémoire des Hommes, qui précise son grade de soldat. Mort pour la France. Le dossier AC 21 P 226629 est conservé par le Service historique de la Défense. Décès transcrit à Puttelange-aux-Lacs.'),
 (960006,960004,True,'Sophie','PORTA','F',('16 NOV 1904','Morsbach'),('8 FEB 1976',FM),'','LY25 MV13 SPT1','Son nom et le mariage du 26 septembre 1927 figurent dans la marge de la naissance de Johann. Le fichier des décès donne le n° 59.'),
 (960007,960005,True,'Emma','RITCHEN','F',('1 JAN 1923',DP),('21 FEB 1953','Sarreguemines'),'','CIV28S MV14 MV12 EML2 EML3 EML4 EML22','Le relevé cite la table de Puttelange, vue 464, et indique un remariage en 1951 avec Charles Videau. À Sarralbe, le décès n° 20/2007 de Jean Marie Émile nomme Emma Ritchen et Erich Leydinger comme parents.'),
 (960008,None,False,'Pierre','PORTA','M',('13 NOV 1880','Forbach'),('31 MAR 1954','Saint-Avold'),'','MV13 MV17','Père de Sophie selon Mickael Vogt.'),
 (960009,None,False,'Hélène','BARTHEL','F',('14 APR 1884','Morsbach'),None,'','MV13 MV18','Mère de Sophie selon le relevé de Morsbach.'),
 (960010,None,False,'Eugène','RITCHEN','M',('14 OCT 1896',DP),('23 APR 1972','Créhange'),'','MV14 MV15 EG4','Père proposé pour Emma. Le fichier des décès le nomme Eugène dit Pierre. Acte n° 24 de Créhange.'),
 (960011,None,False,'Emma','DRUI','F',('10 JAN 1892',DP),('18 JUN 1967',PL),'','MV14 MV16','La mère et la fille portent toutes deux le prénom Emma.'),
 (960012,None,False,'Mathilde','BOSSENMEYER','F',('10 SEP 1910',K),('12 JAN 1994',K),'','MV19 LY83 LY55 LY58 EG7 LMP18 CIV29J','La presse la cite parmi les médaillées de bronze en 1954. Le mariage est relevé à Oberdorf-Spachbach en 1931. La filiation de Mariette, née deux ans plus tôt, est une hypothèse. Claude Ferber indique le report de ce mariage en marge de l’acte de naissance n° 15 de Kaltenhouse. La marge reste à relire.'),
 (960013,960003,True,'Mariette','LEYDINGER','F',('8 OCT 1929',K),('27 MAR 2026','Haguenau'),'','LY77 LY78 LY81 LY82 LY8 KAL1','Décès n° 299. Elle grandit en Lorraine dès l’âge de trois ans. Le portrait publié à ses 90 ans est accessible dans le récit. Ses parents sont proposés par un arbre et restent à confirmer.'),
 (960014,None,False,'Alexandre','KALETA','M',('6 FEB 1929',FM),('1 MAY 2001',K),'','LY79 LY80 LY81 EG5','Le mariage de Freyming donne le même numéro 33 pour les deux époux. Décès n° 9 du registre de Kaltenhouse.'),
 (960015,24,False,'Marie','LEIDINGER','F',('3 OCT 1874',SW),None,'','LF1 LY27 MV22','Inscrite sous le prénom Maria, née à quatre heures du matin et déclarée à neuf heures par Peter Leidinger, ouvrier aux forges. Sa mère est Margaretha Schmitt.'),
 (960016,24,False,'Jacques','LEIDINGER','M',('5 NOV 1876',SW),('16 AUG 1963','Moyeuvre-Grande'),'Ouvrier à Moyeuvre-Grande, probablement machiniste chez de Wendel','LF2 LY23 MV23 JFB3 JFB4 LMP15 LMP16 EMV3 MLE1 MLE2 MLE7 MLE6 MGS28 EMV39','Les relevés indiquent un mariage probable à Moyeuvre en 1911. L’état civil nomme Jakob Leidinger et Anne Steffen comme parents d’Anna en 1912. L’acte de mariage doit encore confirmer que le père est ce Jacques, né en 1876. Le Lorrain du 30 juillet 1939 cite un Jacques Leydinger à Moyeuvre pour ses quarante ans de service chez de Wendel. L’identité de cet ouvrier reste à confirmer. La fiche matricule n° 654 donne le prénom Marie à sa mère Schmitt, alors que le registre de naissance donne Marguerite. Le père déclare la naissance de Jacob, à une heure du matin. Le lieu et la date de son décès figurent en marge. Sa mère vit déjà à Moyeuvre-Grande en 1904. La seconde liste de la remise du 29 juillet 1939 reprend le nom de Jacques, sixième dans la rubrique des quarante ans à Moyeuvre. Le lien avec le machiniste né en 1876 est probable.'),
 (960017,None,False,'Jean','HOFFMANN','M',('18 APR 1850','Auersmacher (Sarre)'),None,'Domestique','LF3 LF4 MV20 MV21','Johann Hoffmann habite Stiring-Wendel lorsqu’il y épouse Marguerite Schmitt, veuve de Pierre Leidinger. Le mariage le dit Dienstknecht.'),
 (960018,48,True,'Nicolas','LEIDINGER','M',('15 NOV 1849',F),None,'','MV24 MV26','Né l’année qui suit son frère Pierre.'),
 (960019,48,False,'Élisabeth','LEIDINGER','F',('27 SEP 1851',F),('25 DEC 1913','Beauraing, Belgique'),'Ouvrière d’usine','BEX4 BEX5 BEX6 BEX7 BEX12 MV24 MV27 BE1 BEX3 BEX13 BEX14 BEX15 GA2','Née à une heure du matin le 27, déclarée le 28 septembre. Sa filiation est inscrite dans le registre de Falck. Le nom de la mère de Victor et Hélène est indexé Lindinger en Belgique. Le relevé belge situe son décès à Beauraing le 25 décembre 1913. À 22 ans, elle habite Sarreguemines et travaille en usine. Elle signe « Leidinger Elisabeth ». Le mariage n° 78 confirme son lieu et son jour de naissance et nomme son père Pierre, charpentier à Falck, et sa mère défunte Marguerite Gaudron.'),
 (960020,48,False,'Anne','LEIDINGER','F',('5 JAN 1854',F),None,'Servante','LF6 GA2 MV28 ANNL1 ANNL2 ANNL3 ANNL4 ANNL6', 'Née à huit heures du matin à Falck. Le registre de 1854 donne sa naissance sous le n° 1 et le décès de sa mère sous le n° 3. Dans son mariage à Sarreguemines, le lieu et la date de naissance concordent. Servante à vingt ans, elle épouse Johann Georg Schmitt à dix heures du matin. En marge, le rédacteur rappelle que son père consent en personne. Les enfants proposés à Éguelshardt restent à vérifier.'),
 (960021,960040,False,'Catherine','DECKER','F',('25 DEC 1818',F),None,'','LF8 LF7 LF10 MV29','Le mariage du 12 mai 1856 nomme Jean Decker et Élisabeth Gaudron comme ses parents. En 1883, l’acte de décès de Pierre Leidinger la nomme comme épouse.'),
 (960022,960008,True,'Catherine','LEIDINGER','F',('1 MAR 1857',F),None,'','MV29 MV30','Première fille du second mariage de Pierre.'),
 (960023,960008,True,'Jean','LEIDINGER','M',('16 OCT 1858',F),None,'','MV29 MV31','Fils attribué à Pierre et Catherine Decker.'),
 (960024,960008,True,'Anne Catherine','LEIDINGER','F',('28 JAN 1862',F),None,'','MV29 MV32 MLD1 MLD2 MLD3 MLD4 MLD6 MLD12 MLD13 MLD14 MLD15 MLD18 MLD24 MLD30 BFL1 BFL2 BFL3 BFL4 BFL5 BFL6 BFL7 BFL8 NYB2 NYB3 BFL13 BFL14', 'À distinguer de Catherine, née en 1857. À New York, la mère de Julius J. Bruhmuller est nommée Catherine Lidenger en 1938. Dans le journal de Malden du 8 avril 1941, on lit Ledinger pour le décès de son frère William. Cette Catherine a sa propre fiche. Le recensement de 1900 donne janvier et un âge de 38 ans. La fiche de Thomas Breu propose le 27 janvier 1862, sans identifier ses parents. Vogt donne le 28 pour Anne Catherine. Chercher à Falck les actes des deux jours et la filiation au mariage attribué au 4 septembre 1879. Le lien avec les Bruhmuller de Malden reste à établir. Un relevé de mariage de Falck en 1879 correspond aux prénoms des deux mariés et aux filtres Pierre Leidinger et Catherine Decker. Le relevé de 1892 est sans confirmation. Katharina Leidinger, épouse de Wilhelm Brühmüller à Moyeuvre en 1885 et 1886, reste une identification possible. Les naissances ne donnent pas les parents de Katharina.'),
 (960025,960086,False,'Léon','MANK','M',('25 JUL 1917','Freyming'),('18 APR 2002','Forbach'),'Boucher à Freyming en 1938','FI11 LY68 LY72 MKP1 MKP4 MKP12 MKP13','Fils de Jacques Mank et de Marie Mercier selon la table des naissances de Freyming. Époux d’Anne Walter en 1938. L’année de naissance figurant dans le relevé correspond à celle du défunt de Forbach, n° 185.'),
 (960026,None,False,'Louis','RINNER','M',('1905','Allemagne'),None,'Mineur en 1932','LY42 LY43 FI9 MKP14 WLC28 SRW1','Le 2 juillet 1932, Sophie Walter et Louis Rinner figurent au même n° 33 à Merlebach. L’index renvoie à une Sophie née en 1913. Le relevé du mariage donne pour Louis une naissance en Allemagne en 1905. Le nom de la commune reste masqué. Une annonce de recherche de décembre 1939 donne Stiring-Wendel comme provenance de Sophie Rinner née Walter.'),
 (960027,None,False,'Emma','HOULLÉ','F',('20 JUL 1908',SW),('16 MAR 2000','Creutzwald'),'Commerçante à Creutzwald','LY13 LY71 FI12 FI13 EG1 LMP17','Elle tient Aux Gourmands au 118 rue de la Gare. Elle épouse Charles Jacques à Merlebach. À Creutzwald, le décès n° 37 porte son nom de naissance, sans accent dans le fichier de l’Insee.'),
 (960028,None,False,'Émilie','KACZMAREK','F',('28 OCT 1912','Brambauer, Allemagne'),('6 JUN 1998',FM),'','LY64 LY14 FI7 EG2 EG3 LMP13 LMP14','L’épouse de Louis et la défunte de Freyming portent le même nom. Brambauer figure dans le relevé de GénéaFrance. L’acte de décès n° 163 permettrait de vérifier le nom du conjoint.'),
 (960029,960012,True,'René Louis','LEYDINGER','M',('5 JUL 1937','Freyming'),('16 FEB 2017','Forbach'),'Correspondant du Républicain Lorrain à Guenviller, attribution probable','LY50 LY62 FI6 FI7 LY65 LY74','L’Insee donne le 16 février, l’avis le 17. L’inhumation est annoncée au cimetière de Guenviller. Le relevé par les deux parents le distingue d’Émile René, né à Merlebach en 1931.'),
 (960030,None,False,'Anne Marie','MARCHAIS','F',None,None,'','LY65','Compagne de René selon l’avis de Guenviller.'),
 (960031,960013,False,'Martine','PENNEQUIN','F',None,None,'','LY65','Fille de René. Pennequin est le nom employé dans l’avis où elle figure aux côtés de Denis. Son nom de naissance reste à vérifier.'),
 (960032,None,False,'Denis','PENNEQUIN','M',None,None,'','LY65','Denis figure aux côtés de Martine dans l’avis de René.'),
 (960033,None,False,'Guillaume','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960034,None,False,'Xavier','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960035,None,False,'Arnaud','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960036,972005,False,'Marie Rose','MOSER','F',('1 APR 1928','Freyming'),('2 APR 2008','Carling'),'','CIV28M LY15 LY16 MOS1 MOS2','Veuve de Pierre Jean Leydinger, fille de Jean-Pierre Moser et de Rose Catherine Dibo. Le mariage n° 104 de 1949 à Freyming reste à comparer avec la naissance n° 248 de 1928 pour identifier son mari.'),
 (960037,None,False,'Marcel Eugène','LUCAS','M',None,('BEF 3 JUL 2008',''),'','CIV28J BR19 BR2','Époux de Juliette Breyer le 26 avril 1946 à Merlebach. Le décès de Juliette en 2008 donne les deux prénoms du mari.'),
 (960038,6,False,'Émile René','LEYDINGER','M',('16 DEC 1931','Merlebach'),('9 AUG 1982','L’Hôpital'),'Ouvrier de cokerie retraité','CIV28E LY7 LMP3 LY8 LY63 MH10 R1 LMF75A', 'Le décès n° 35 le dit célibataire et nomme Émile Leydinger et Rose Walter, déjà décédés. La presse de janvier 1932 nommait le père. Rien ne permet d’identifier le frère photographié en 1962. Dans le journal, il est dixième sur dix-neuf enfants. Le bilan annuel sur la même page annonce 232 naissances à Merlebach. Le n° 242 de la table est un numéro d’acte.'),
 (960039,93,False,'Marguerite','KLING','F',('27 JAN 1814','Siewiller (Bas-Rhin)'),None,'','SIE13 SIE14 SIE15 SIE11','Son père Nicolas, charpentier, la déclare à dix heures du matin, huit heures après sa naissance. L’acte n° 2 donne le prénom Dorothée et le nom Gosé pour sa mère.')
]
# Identifiant de famille, époux, épouse, date et lieu, références.
unions=[
 (972001,960037,920001,'26 APR 1946','Merlebach','BR19 CIV28J'),
 (972003,972003,972002,'','','CIV28O'),
 (972005,972005,972006,'','','CIV28M'),
 (972007,972007,965471,'1 APR 1937','Paris 19ᵉ','GEN37M GEN37X'),
 (972008,972008,972009,'','','GEN37M'),
 (972010,972010,965487,'23 APR 1940','Paris 19ᵉ','LEA40'),
 (972011,972011,972012,'','','LEA40'),
 (960001,940010,960006,'26 SEP 1927','Schœneck','LY25 MV7 MV13'),
 (960002,960005,960007,'29 JUN 1942',PL,'MV12 MV14'),
 (960003,960002,960012,'25 SEP 1931','Oberdorf-Spachbach','LY55 LY58 MV9 MV19'),
 (960004,960008,960009,'26 JAN 1904','Morsbach','MV17 MV18'),
 (960005,960010,960011,'7 OCT 1919',PL,'MV15 MV16'),
 (960006,960014,960013,'28 APR 1950','Freyming','LY80 LY81'),
 (960007,960017,49,'7 JAN 1886',SW,'LF3 LF4 MV20 MV21'),
 (960008,96,960021,'12 MAY 1856',F,'LF7 LF8 MV24 MV29'),
 (960009,960025,940008,'27 SEP 1938','Merlebach','LY68 FI10 FI11 MKP12 MKP13'),
 (960010,960026,940006,'2 JUL 1932','Merlebach','LY42 LY43 FI9 MKP14'),
 (960011,960001,960027,'10 APR 1931','Merlebach','LY13 LY71 FI12 FI13'),
 (960012,960004,960028,'30 OCT 1936','Freyming','LY14 LY64 FI7 LMP13 LMP14'),
 (960013,960029,None,None,None,'LY65')
]

# L’avis peut préciser un lien sans nommer les parents ou mentionner de mariage.
# Personnes A et B, rôle de B auprès de A et réciproquement, sources.
relations=[
 (960029,960030,'Compagne','Compagnon','LY65'),
 (960031,960032,'Cité avec elle','Citée avec lui','LY65'),
 (960029,960033,'Petit-fils','Grand-père','LY65'),
 (960029,960034,'Petit-fils','Grand-père','LY65'),
 (960029,960035,'Petit-fils','Grand-père','LY65'),
 (930003,960036,'Épouse possible','Époux possible','LY15 LY16 LY49'),
]

# Foyers à distinguer autour de Liliane. Le train cite un groupe, sans préciser les filiations.
R='Riedseltz (Bas-Rhin)'
H='Haguenau (Bas-Rhin)'
D='Dieuze'
PB='Petersbach (Bas-Rhin)'
people.extend([
 (960040,14,False,'Eugène Hubert','CROUVOISIER','M',('14 JUN 1905','Juvelize'),('15 AUG 1976',H),'Sergent-chef au 146ᵉ régiment d’infanterie en 1931, gendarme en 1947, à la retraite en 1976','HAG76 CJ1 CJ2 HAG96 CIN1976 CF61 CF60 CJ9 CF4 CF29 CF30 CF31 CF32 CPR1 CPR2 CPR3 CPR4 CPR5 CPR6 CPR7 JCR6 JCR7 JCR15 JCR17 JCR18 EJO2 EJO4', 'Eugen Hubert à Juvelize, n° 7. À Haguenau, son acte de décès n° 465 le dit fils de Jean-Baptiste Crouvoisier et de Félicie Robert, comme Joseph. Il le dit aussi « médaillé militaire » et « gendarme retraité ». De 1931 à 1935, les annonces des naissances d’Odette, André et Liliane Marie Adrienne le situent au 2 bis, rue Gaudrée à Metz. Le prénom Hubert, le grade de sous-officier et l’âge concordent avec la liste du train n° 55. Il meurt chez lui à vingt heures. Sa veuve, Anne Cécile Beringer, est encore domiciliée à cette adresse en 1996. Le tableau de concours de 1947 le nomme au huitième rang de la liste de la 6ᵉ légion « ter » de gendarmerie. Le décret du 11 juillet 1947 lui confère la Médaille militaire. Le Journal officiel des 18 et 19 août le nomme entre Preud’homme et Zerr avec 21 ans de services et une campagne. La date de remise reste inconnue. Le décret de 1949 concerne un adjudant-chef prénommé Eugène, avec seulement dix-neuf ans de services. À distinguer de la concession de 1947 au gendarme Eugène Hubert.'),
 (960041,960014,False,'Anne Cécile','BERINGER','F',('20 JAN 1906',R),('27 SEP 1996',H),'','CF34 HAG96 HAG76 CIN1996 CF60 CF61 CF35 CF32 CF29 CF33 JCR9','Anna Cäcilia naît à vingt heures. Le lendemain, son père signe la déclaration n° 5. Le mariage n’est pas noté en marge. La table de Riedseltz lui donne le même numéro et la même date qu’à Eugène Hubert Crouvoisier. À Haguenau, le n° 606 la dit fille d’Aloyse Beringer et de Thérèse Jud, veuve d’Eugène Hubert Crouvoisier. Elle y meurt le 27 septembre 1996 à 8 h 15, à 90 ans. L’acte est dressé le lendemain. Le nom de naissance, le nom marital, le prénom et la commune concordent avec la médaille de bronze de la Famille française publiée en janvier 1949 à Haguenau pour cinq enfants. Le second prénom manque.'),
 (960042,964038,False,'Odette Marie Suzanne','CROUVOISIER','F',('10 NOV 1931','Metz'),('10 OCT 2010','Dauendorf (Bas-Rhin)'),'','CF70 CF4 CF29 CPR1 CPR2 CIN2010','Deux journaux de Metz et la table du 12 novembre donnent Suzanne. Son père, Eugène, est sergent-chef au 146ᵉ régiment d’infanterie. Le fichier des décès écrit Zusane et situe la naissance le 10. Elle a neuf ans et onze jours au passage du train n° 55, comme pourrait l’avoir l’Odette du groupe de Dieuze. Le décès porte le n° 29.'),
 (960043,960015,False,'Aloïs','BERINGER','M',('15 MAY 1869',R),('26 APR 1944',R),'Cultivateur','CF38 CF34 CF37 CF41 CF44 CF45 RZT961 RZT639','Né à une heure du matin, déclaré à seize heures par Pierre, lui-même témoin de la naissance précédente. Aloys est dit Ackerer dans la naissance de sa fille en 1906. Le décès est donné par Eva Heimgärtner.'),
 (960044,960018,False,'Thérèse','JUD','F',('7 MAR 1873',R),('6 APR 1953',R),'','CF34 CF37 CF39 CF42 CF44 CF45 RZT961 RZT669','Theresia dans son acte de naissance n° 9, Therese dans celui de sa fille Anne. Née à dix heures, déclarée à dix-huit heures. La date de décès vient de la généalogie Heimgärtner.'),
 (960045,None,False,'Pierre','BERINGER','M',('DEC 1818',R),None,'Cultivateur','CF38 CF37 CF44 RZH29 RZT639','Déjà décédé au mariage de son fils en novembre 1893. À 50 ans, il signe l’acte de naissance de son fils Aloïs et celui du petit Michel Hummel. Le relevé Buckenmeyer le fait naître le 18 décembre 1818 et Eva Heimgärtner le 12. Pierre est inscrit Berringer dans le relevé de mariage du 16 avril 1857.'),
 (960046,960016,True,'Madeleine','HUEBSCH','F',('1826',R),None,'','CF38 CF37 CF44 RZH28 RZT612 RZT639','Le 15 mai 1869, l’acte de naissance d’Aloïs la donne épouse de Pierre Beringer et âgée de 43 ans. Le relevé Buckenmeyer la fait naître le 6 février 1826, Eva Heimgärtner le 2 juin. Les 43 ans déclarés en mai 1869 favorisent février. Au mariage de 1857, le relevé écrit Hübsh. Il faudrait vérifier si la mariée est veuve de Joseph Martin.'),
 (960047,967515,True,'Jacques Conrad','HUEBSCH','M',('26 NOV 1788',R),('27 JUL 1856',R),'','CF37 RZH26 RZT265','Le relevé donne Jacques au mariage de 1817. Eva Heimgärtner l’appelle Jakob Conrad et fournit la date de décès. Un lien avec la famille d’Élise Hubsch reste à établir.'),
 (960048,None,False,'Marie Ève','BUCKENMEYER','F',('16 JUN 1795',R),('15 APR 1842',R),'','CF37 RZH27 RZT265','Dans la généalogie Buckenmeyer, son mariage avec Jacques Conrad date du 10 juillet 1817.'),
 (960049,7,True,'Roger Joseph','CROUVOISIER','M',('19 AUG 1924','Seltz (Bas-Rhin)'),('11 JUL 1997','Montauban'),'','CF63 L5 CF4','L’acte de naissance n° 21 à Seltz et le décès n° 530 à Montauban concordent sur la date. La table ne nomme pas les parents. Seltz et Riedseltz sont deux communes distinctes.'),
 (960050,7,False,'Marie-Thérèse Élisabeth','CROUVOISIER','F',('5 MAR 1931',D),('19 APR 2008','Cocheren'),'','DIE31 L3 L4 L5 CF1 CF4 CF20 CPR8','Née à 7 h au quartier Boussat et déclarée par son père Joseph, garde républicain du peloton 91. Sa mère est Élise Hubsch. Le mariage est porté en marge à Nouméa le 19 août 1955. Décès à Cocheren, n° 10.'),
 (960051,7,False,'François Laurent','CROUVOISIER','M',('17 NOV 1933',D),('19 DEC 1944','Freistroff'),'','DIE33 DEF1 CF2 CF6 CF7 CF8 L3 L5 CPR9 CPR10 GRM1 LHP3 LHP4 CRE46', 'Né à 1 h 30 au quartier Boussat. L’acte n° 56 le dit fils de Joseph Jean Baptiste Crouvoisier, garde républicain, et d’Élise Hubsch. La marge donne Freistroff le 19 décembre 1944. Victime civile à onze ans, dossier AC 21 P 329660 à Caen. La table de Bouzonville renvoie au n° 12/1953. Jean-Marie est né après sa mort. Le décret de 1947 prévoit une exception pour les enfants morts pour la France. La notice de victime civile ne précise pas si François a reçu cette mention.'),
 (960052,7,True,'Denise Antoinette','CROUVOISIER','F',('21 JAN 1935',D),('4 AUG 1999',FM),'','CF2 CF4 L3 L4 L5 CPR11 CIN1999','Le Lorrain publie le nom dans les naissances de janvier. La table de Dieuze donne le 22 janvier pour l’acte. Le fichier des décès situe la naissance la veille. Décès n° 206.'),
 (960053,7,True,'Bernard René','CROUVOISIER','M',('24 FEB 1936',D),('1 MAY 2025','Forbach'),'','CF2 CF4 CF5 L3 L4 L5','Décès n° 233. L’avis familial nomme Bernadette Weber, son épouse, ses filles Linda et Corinne et son gendre Pasquale Pinelli. La bénédiction est annoncée pour le 6 mai à la chapelle du Pax de Forbach. Les parents de Bernard restent à confirmer.'),
 (960054,7,False,'Roland Alfred','CROUVOISIER','M',('12 JUL 1941',D),('1 JAN 2021','Thionville'),'','DIE41 CF2 CF4 L3 L4 L5 CPR12','À Duss, nom allemand de Dieuze, son père déclare sa naissance quatre jours après celle-ci. Le n° 12 donne Josef Johann Baptist Crouvoisier et Elise Hübsch. La ligne réservée au mariage des parents indique le 22 mai 1923 à Riedseltz. La marge confirme le décès à Thionville. On ignore s’il est le garçon cité dans le journal de Freyming en septembre 1955.'),
 (960055,7,False,'Jean Marie','CROUVOISIER','M',('4 SEP 1946','Creutzwald'),('15 MAY 2002',FM),'','CRE46 CRE02 CF3 CF4 L3 L4 L5','Naissance n° 162 à Creutzwald à 4 h 50. La sage-femme nomme Joseph Jean Baptiste Crouvoisier, garde, et Élise Hubsch, domiciliés à L’Hôpital. La mention marginale concorde avec le décès n° 146 à Freyming-Merlebach.'),
 (960056,None,False,'Nicolas','KLING','M',('23 OCT 1741',PB),('3 JUN 1805',PB),'','PET2 PET11','Frère de Johannes dans le décès de 1798. Les dates proposées viennent de Marlyse Kauffmann.'),
 (960057,None,False,'Philippe','KLING','M',('1738',PB),('15 NOV 1811',PB),'Caporal d’artillerie en retraite','PET2 PET12','Frère de Johannes, cité avec Nicolas en 1798. Le grade et les dates sont ceux du relevé généalogique de Petersbach.'),
 (960058,None,False,'Marie Anne Catherine','KLING','F',('24 SEP 1780',PB),('9 JAN 1812',PB),'','PET3 PET4 PET15 PET18','Fille de Johannes Kling, charpentier, et de Madeleine Beitz, tous deux déjà décédés en 1804. Sa parenté avec Jean Nicolas reste à éclaircir.'),
 (960059,None,False,'Jean Nicolas','HARTMANN','M',('12 JUL 1778','Struth (Bas-Rhin)'),('10 SEP 1838',PB),'','PET3 PET4 PET15 PET18','Originaire de Struth. Prénoms identiques à ceux du marié de Siewiller, dont le nom de famille est Kling.')
])
unions.extend([
 (960014,960043,960044,'15 NOV 1893',R,'CF44 CF45 CF34 CF37 CF41 CF42'),
 (960015,960045,960046,'16 APR 1857',R,'RZT639 CF38 CF37'),
 (960016,960047,960048,'10 JUL 1817',R,'RZT265 CF37 RZH26 RZH27'),
 (960017,960059,960058,'26 SEP 1804',PB,'PET3 PET4 PET15 PET18')
])
relations.extend([
 (960040,960089,'Même convoi possible','Même convoi possible','CF29 CF62'),
 (372,960056,'Frère','Frère','PET2'),
 (372,960057,'Frère','Frère','PET2'),
 (186,960058,'Sœur possible','Frère possible','PET3 PET4 SIE11 PET2')
])

people.extend([
 (960060,967514,True,'François','JUD','M',('17 OCT 1832',R),('26 FEB 1912',R),'Employé du chemin de fer','CF39 CF43 CF44 RZT669 RZT268 RZH31','Franz dans la naissance de Thérèse en 1873, natif et habitant de Riedseltz, âgé de 40 ans. Eva Heimgärtner le dit poseur de voies et garde-barrière. Son arbre mentionne le n° 45 de 1832 et situe le mariage au 20 août 1857. Le relevé de la table donne le 30 août.'),
 (960061,None,False,'Thérèse','GRIMM','F',('7 APR 1831',R),None,'Journalière selon Eva Heimgärtner','CF39 CF43 CF44 RZH30 RZT669','L’acte de sa fille la nomme Theresia et la dit âgée de 42 ans. Le nom de famille peut se lire Grim. Eva Heimgärtner cite l’acte n° 10 de 1831. La date proposée la placerait à un mois de ses 42 ans. Le décès reste à chercher à Ribeauvillé ou à Saint-Jean-de-Bassel.')
])
unions.append((960018,960060,960061,'AUG 1857',R,'CF39 CF43 RZT669'))

# Les Beringer de Riedseltz. Réserver les liens directs à ceux que la source énonce.
SJ='Saint-Jean-de-Bassel'
SB='Strasbourg (Bas-Rhin)'
WI='Wissembourg (Bas-Rhin)'
people.extend([
 (960062,960014,False,'Thérèse','BERINGER','F',('12 AUG 1894',R),('8 APR 1969',R),'','CF49 BER1 CF40 CF41','Theresia est née le 12 août, déclarée le 15. La marge donne son mariage avec Joseph Kopp. La généalogie de Riedseltz propose quatre filles dans son mariage avec Joseph Kopp.'),
 (960063,960014,False,'Odile','BERINGER','F',('9 DEC 1895',R),('14 MAR 1978',SJ),'Religieuse garde-malade selon le relevé familial','CF50 BER2 CF33 BER13 CF41','La marge de la naissance d’Odilia confirme son décès le 14 mars 1978. Odilia dans l’arbre. Le prénom, la date et le lieu de naissance correspondent à Odile, décédée à Saint-Jean-de-Bassel, acte n° 10.'),
 (960064,960014,False,'Aloïs','BERINGER','M',('12 OCT 1896',R),('4 APR 1914',R),'','CF51 BER3 CF41','Aloys dans l’acte n° 31. Il porte le prénom de son père. Le relevé propose un décès à 17 ans en avril 1914. Les circonstances restent inconnues.'),
 (960065,960014,False,'Marie Françoise','BERINGER','F',('20 SEP 1897',R),('2 FEB 1975',R),'','CF52 BER4 CF41 CF33 BER13','Maria Franziska dans l’acte n° 25. Son décès est inscrit en marge. Le fichier des décès confirme les dates, acte n° 2.'),
 (960066,960014,False,'Joseph','BERINGER','M',('17 SEP 1898',R),('27 APR 1918',R),'Militaire selon le relevé familial','CF53 BER5 CF41 VLW10 VLW11','Josef est déclaré le lendemain de sa naissance, le 18 septembre. Gravement blessé au début de 1918, il meurt à 19 ans. La liste de pertes du 30 octobre confirme son décès sans donner le lieu.'),
 (960067,960014,False,'Laurent','BERINGER','M',('14 OCT 1899',R),('4 DEC 1978',SB),'Prêtre oblat de Marie Immaculée','CF54 BER6 CF41 CF33 BER13 BER15 BER16 BER25 BER26 BER27 BER28 BER29 BER30 BER31 BER32 BER33 BER34','L’acte donne Lorenz, né à 19 h 30 et déclaré le 15 octobre. La mention marginale confirme le décès à Strasbourg. Lorent, acte de décès n° 4112. La transcription de la liste de 1925 semble décaler les colonnes d’une ligne. La mention Metz et 1900 reste à contrôler sur l’image. Le n° 3671 identifie dans le nécrologe le père Laurentius Béringer, né en 1899, ordonné en 1926, mort le 4 décembre 1978 à Strasbourg. L’année de naissance, le jour et le lieu du décès concordent avec l’état civil. Le voyage en Pologne reste probable. Le cimetière de Neunkirch signale Laurent Beringer, 1899–1978, à l’emplacement 2-073. Le père Béringer qui prêche à Einsiedeln en août 1934 dirige la revue Immaculata de Strasbourg. Il s’agit probablement de Laurent. Vérifier la direction de la revue cette année-là.'),
 (960068,960014,False,'Théodore','BERINGER','M',('2 MAR 1901',R),('13 MAR 1995',R),'','CF47 BER7 CF41 CF33 BER13 BER21','Né à trois heures du matin, déclaré le jour même. Un ajout donne son mariage à Ingolsheim avec Catherine Bogner en 1933. Décédé à 94 ans, acte n° 2. À distinguer du Théodore Aloyse de 1936.'),
 (960069,960014,False,'Charles','BERINGER','M',('7 APR 1902',R),('28 JAN 1983',R),'Exploitant agricole','CF55 BER8 CF41 CF33 BER13','Karl dans l’acte. Sa marge date le mariage du 14 mai 1934. L’inscription du greffe est de 1935. Les dates du relevé Heimgärtner concordent avec celles du fichier des décès, acte n° 1.'),
 (960070,960014,False,'Marie Monique','BERINGER','F',('2 JUL 1903',R),('9 NOV 1986',SJ),'Religieuse institutrice selon le relevé familial','CF56 BER9 CF41 CF33 BER13','Maria Monika est née à 18 heures et déclarée le 8 juillet. L’arbre dit Monique institutrice en Lorraine. Le fichier des décès nomme Marie Monique, acte n° 8.'),
 (960071,960014,False,'François Alphonse','BERINGER','M',('13 NOV 1904',R),('31 MAR 1995',WI),'Cultivateur','CF48 BER10 CF41 CF33 BER13','Né à dix-neuf heures. Le 16 novembre, son père déclare Franz Alphons, n° 38. Alphonse dans le relevé familial. Décès n° 68 à Wissembourg.'),
 (960072,960014,False,'Mathilde','BERINGER','F',('19 JUL 1907',R),('30 OCT 1992',H),'','BER11 CF41 CF33 BER13 CF46','Née à cinq heures du matin, fille d’Aloïs Beringer et de Thérèse Jud. Le décès à Haguenau n° 683 concorde avec le registre pour la naissance. L’arbre le situait à Bischwiller.'),
 (960073,960014,False,'Eugène','BERINGER','M',('14 FEB 1910',R),('17 NOV 1993',SB),'','CF57 BER12 CF41 CF33 BER13','Eugen dans l’acte n° 5. La date de naissance et le lieu de décès du relevé se retrouvent dans le fichier des décès. L’arbre signale une fille sans la nommer ici.'),
 (960074,None,False,'Aloyse','MULLER','M',None,None,'','CF46','Son mariage du 5 février 1937 apparaît en marge de la naissance de Mathilde. La graphie Mueller reste possible.'),
 (960075,960023,False,'André Joseph','KOPP','M',('21 AUG 1895',R),('7 NOV 1949',R),'Cultivateur selon le relevé familial','CF58 CF49 BER1 BER23 VLW12','Andreas Josef à la naissance. La marge donne le mariage avec Thérèse Beringer et le décès du 7 novembre 1949. Un Joseph Kopp de Riedseltz est légèrement blessé au printemps 1916. Ce pourrait être lui. Le greffe inscrit le décès le 11 octobre 1950.'),
 (960076,960020,True,'Thérèse Élise Marie','KOPP','F',('29 NOV 1924',R),('23 JUL 2004',R),'','CF64 BER1 BER20 BER22 BER23','Acte n° 19 en 1924. Le décès de 2004 ne donne que le premier prénom, avec la même date de naissance. Ses parents sont ceux proposés par la généalogie Heimgärtner.'),
 (960077,960020,True,'Marie','KOPP','F',None,None,'','CF64 BER1 BER23 BER22','Une Marie Madeleine Monique née le 17 juillet 1928, acte n° 13, meurt le 21 juillet 2021 à Wissembourg, acte n° 158. La table donne aussi Marie Élise le 3 mars 1926. Les deux actes restent à départager.'),
 (960078,960020,True,'Élise Marie Joséphine','KOPP','F',('19 JUN 1926',R),('18 NOV 2014',H),'','CF64 BER1 BER23 BER22','Naissance n° 20 et décès n° 738. L’identité de la fille du couple reste à vérifier par la filiation.'),
 (960079,960020,True,'Odile Catherine','KOPP','F',None,None,'','CF64 BER1 BER23','La table porte ce prénom composé pour l’acte n° 22 du 15 décembre 1931. Les parents n’y sont pas indiqués.'),
 (960080,960024,False,'Marie Catherine','KOPP','F',('27 MAR 1910',R),('5 OCT 1992',WI),'','CF59 CF55 BER8 BER22 BER19 BER24','Maria Katharina naît à 4 h 30. La déclaration date du lendemain. Le mariage est inscrit en marge chez les deux époux. Le décès n° 136 est enregistré à Wissembourg.'),
 (960081,960021,True,'Théodore Aloise François','BERINGER','M',None,None,'','BER8 BER24 CF33 CF65 BER19 BER17','L’arbre le donne fils de Charles et de Marie Catherine. Le relevé des décès de 2014 ne donne que les prénoms Théodore Aloyse. La correspondance n’est pas établie.'),
 (960082,None,False,'Thérèse Marie','KÜBLER','F',None,None,'','CF68 CF67 BER12','La table des mariages donne le n° 3 aux deux époux, le 25 mai 1942. Le nom s’y lit Kubler.')
])
unions.extend([
 (960019,960074,960072,'5 FEB 1937',R,'CF46'),
 (960020,960075,960062,'23 MAY 1921',R,'CF49 CF58 BER1 BER23'),
 (960021,960069,960080,'14 MAY 1934',R,'CF55 CF59 CF67 CF68 BER8 BER24')
])
unions.append((960026,960073,960082,'25 MAY 1942',R,'CF67 CF68 BER12'))

people.append((960083,None,False,'Catherine','BOGNER','F',('4 FEB 1909','Ingolsheim (Bas-Rhin)'),('4 FEB 1997',R),'','CF47 BER20 BER21','Le nom de l’épouse vient de la marge de 1901. Les lieux correspondent à ceux de Catherine Bogner née à Ingolsheim, morte à Riedseltz le jour de ses 88 ans, acte n° 6. Le rapprochement est à vérifier par le mariage.'))
unions.append((960022,960068,960083,'15 MAY 1933','Ingolsheim (Bas-Rhin)','CF47 BER21'))

people.extend([
 (960084,None,False,'André','KOPP','M',None,None,'Cultivateur','CF58 BER23 RZT1005','Andreas dans la déclaration de naissance de son fils en août 1895.'),
 (960085,None,False,'Élisabeth','HÜBSCH','F',None,None,'','CF58 BER23 RZT1005','Mère d’André Joseph Kopp. Sa parenté éventuelle avec Madeleine Hübsch reste à établir.'),
 (960086,None,False,'Joseph Théodore','KOPP','M',None,None,'Cultivateur','CF59 BER24','Josef Theodor dans la déclaration de naissance de sa fille en mars 1910.'),
 (960087,None,False,'Catherine','KLEIN','F',None,None,'','CF59 BER24','Katharina dans l’acte de naissance de Maria Katharina en 1910.')
])
unions.extend([
 (960023,960084,960085,'26 NOV 1894',R,'RZT1005 CF58'),
 (960024,960086,960087,None,None,'CF59')
])
people.extend([
 (960088,187,True,'Jean Nicolas','GOSSÉ','M',('8 NOV 1779','Siewiller (Bas-Rhin)'),('19 JAN 1844','Siewiller (Bas-Rhin)'),'Journalier','SIE21 SIE20 SIE11 EP960088','Né à six heures du matin, baptisé le même jour. Le registre nomme Jean Gossé et Anne Élisabeth Bircker. La comparaison avec le baptême d’Anne Dorothée en 1783 suggère un frère aîné.'),
 (960089,None,False,'Monique Marie Thérèse','CROUVOISIER','F',None,None,'','CF62 CF29 CF60 CF61','La table de Riedseltz renvoie à l’acte n° 4 du 28 mars 1930. La fillette prénommée Monique dans le train n° 55 avait dix ans. Son identité et ses liens avec les six autres voyageurs restent à établir.')
])
unions.append((960025,960040,960041,'4 MAY 1929',R,'CF60 CF61 HAG76 HAG96'))
people.extend([
 (965077,14,True,'Eugène','CROUVOISIER','M',('17 OCT 1911','Juvelize'),('10 AUG 1995','Metz'),'Résistant FFI. Probablement l’adjudant du groupe d’Auberive','CJ9 DEF2 FFI52M FFI52A APC22 CF4 CIN1995 L3 L4 EJO1 EJO2 EJO3 EJO4 JCR18 TSC21', 'Naissance n° 7. Le dossier GR 16 P 151738 et la liste du maquis Max et Vivay donnent le 17 octobre 1911. Du 30 août au 13 septembre 1944, ses services sont homologués. Au n° 1633 bis du registre d’Auberive, on croit lire Courvoisier Eugène. La période va du 28 août au 30 septembre. La date de naissance manque. L. Fontaine identifie l’adjudant à l’homme de Juvelize. Le sergent-chef Eugène Hubert né en 1905 est un autre homme. Décès n° 1289. Le lien avec Joseph reste à confirmer. En 1949, un adjudant-chef Eugène Crouvoisier reçoit la Médaille militaire après dix-neuf ans de services. Il pourrait s’agir de cet Eugène, mais le décret ne donne ni lieu ni date de naissance. Vérifier son état signalétique et des services. Le nom d’Eugène figure immédiatement avant ceux de Lucien et Marcel dans le répertoire de Vincennes. Sa ligne est la seule des trois avec une homologation FFI.'),
 (965078,14,True,'Adèle','CROUVOISIER','F',('23 FEB 1917','Juvelize'),None,'','CJ10 L3 L4','La table porte son nom sous le n° 1. Sa place dans la fratrie de Joseph vient des arbres et reste à vérifier dans l’acte.'),
 (965079,None,False,'Adrien','HUMBERT','M',None,None,'','CJ4 CJ8','Mariage avec Marie Germaine Crouvoisier à Juvelize le 19 juin 1920, acte n° 1. Le 25 août 1922 correspond à l’ajout de la mention.'),
 (965080,None,False,'Suzanne Marie','ADAM','F',None,None,'Employée de commerce à Nancy en 1925','CJ5 CPR15 PTD2 PTD3 CPR44 SAD44A SAD44B SAD44C SAD44D','Lors de la publication des bans à Metz et Nancy en janvier 1925, elle habite au 8 rue du Grand-Verger. Alphonse, gendarme à Metz, vivait auparavant à Juvelize. Le mariage est inscrit en marge de la naissance de son époux Alphonse Edmond. Une homonyme est née à Nancy le 16 novembre 1900 et morte à Metz le 11 décembre 1985, acte n° 2250. L’année et le département concordent avec un arbre qui cite son mari. Vérifier la naissance dans le mariage du 14 février 1925, Nancy, 3 E 328, avant de rattacher ces dates.'),
 (960132,964038,False,'André Gérard Hubert Charles','CROUVOISIER','M',None,None,'','CF69 CF29 CPR3 CPR4 CPR5','La table de Metz mentionne le 14 août 1933, n° 1550. Trois journaux de Metz donnent son père, le sergent-chef Eugène Crouvoisier, domicilié rue Gaudrée. L’âge correspond au garçon de sept ans inscrit dans le train n° 55.'),
 (960133,964038,False,'Liliane Marie Adrienne','CROUVOISIER','F',None,None,'','CF69 CF29 L9 CPR6 CPR7','La table de Metz donne le 23 mars 1935, n° 582. Son père est nommé Eugène Hubert dans deux journaux de Metz. Elle serait âgée de cinq ans le 21 novembre 1940. Les prénoms la distinguent de Liliane Marguerite, épouse de Lucien Leydinger.'),
 (960134,None,False,'Bernadette Marie-Thérèse','CROUVOISIER','F',None,None,'','CF2 CF29','Inscription du 6 octobre 1939 à Dieuze. Le prénom, la commune et l’âge concordent avec la plus jeune des sept personnes citées ensemble dans le train n° 55.')
])
relations.append((960040,960134,'Même convoi possible','Même convoi possible','CF2 CF29'))
# Les annonces de Metz donnent le père. La filiation maternelle reste à établir.
unions.extend([
 (964039,965079,900101,'19 JUN 1920','Juvelize','CJ4 CJ8'),
 (964040,900102,965080,'14 FEB 1925','Nancy','CJ5 CPR15 CPR44 PTD2 PTD3')
])
unions.append((964038,960040,None,None,None,'CPR1 CPR2 CPR3 CPR4 CPR5 CPR6 CPR7 CF69 CF70'))
people.extend([
 (960160,None,False,'Jean','DECKER','M',None,None,'Tisserand','LF8','Il habite Falck lorsque sa fille Catherine épouse le charpentier Pierre Leidinger.'),
 (960161,194,True,'Élisabeth','GAUDRON','F',('7 DEC 1786',''),('30 OCT 1837',F),'','LF8 FKG30','Le mariage de sa fille Catherine en 1856 indique sa date de décès. Un arbre en ligne en fait la sœur d’Étienne Gaudron. Les deux épouses de Pierre Leidinger seraient alors cousines germaines.')
])
unions.append((960040,960160,960161,None,None,'LF8'))
# Familles Breyer et Trunzler. Les identifications par rapprochement restent signalées.
people.extend([
 (960236,10,True,'Anne','BREYER','F',('1895',''),None,'','BR28 BR39 FI27 FI24 FI25 BR40','Elle épouse Jean Heinz à Freyming la veille du mariage de Guillaume à Merlebach. L’index avec le nom de mère Trunzler donne 1895. Sa filiation et le pays de naissance restent à lire dans l’acte.'),
 (960237,None,False,'Jean','HEINZ','M',None,None,'','BR39 BR28 BR40 FI27','Mariage n° 36 à Freyming en 1920. La table des naissances de 1921 nomme Jean et Anne auprès de leur fils Jacques Herbert.'),
 (960238,960071,False,'Jacques Herbert','HEINZ','M',('24 OCT 1921','Freyming'),None,'','BR40 FI28','La mention ajoutée en rouge au n° 197 donne les prénoms de ses parents et le nom de jeune fille de sa mère Anne Breyer.'),
 (960239,None,False,'Jean','MULLER','M',('1902','L’Hôpital'),None,'Mineur selon le relevé','BR44 BR45 FI29 FI30 LB1 LB2','Il épouse Joséphine Breyer le 19 février 1925 à Béning-lès-Saint-Avold, n° 2. Le relevé la nomme Anne. Le lien avec Josephina Maria née aux Pays-Bas est probable.'),
 (960240,None,False,'Aloyse','RAUSCHENBERGER','M',('1905','Allemagne'),('23 JUL 1933','Freyming'),'','BR41 BR42 FI32 BRR8 BRR9 BRR20','Le mariage n° 75 du 20 décembre 1928 nomme Catherine Breyer. Le journal de 1933 situe sa mort rue de la Montagne à 28 ans. Il laisse sa femme et deux enfants dont les prénoms restent à vérifier.'),
 (960241,10,True,'Chrétien','BREYER','M',('14 APR 1905','Vaudreching'),None,'','BRV1 BRV2 BRV3 BR43 BR41 BR31 BRAD1 FI31 FI24 FI25 BRR14 BRR18 BADT1', 'La naissance de Christian Breyer figure au n° 5 de la table de Wallerchen. Le nom de la mère et l’année des deux relevés de mariage concordent. Les mariages de Freyming le relient à Marie Catherine Knoepfly en 1927 puis à Anne Marie Adt en 1936. Son rattachement à la fratrie de Guillaume reste probable. Le « Carnet blanc » du 17 juin 1936 situe la cérémonie religieuse la veille à dix heures. Il écrit Chrétien Brayer et le dit du moulin de Freyming, sans préciser son métier. Le nom de la mariée, Anne Adt, et la date, au lendemain du mariage civil, permettent de reconnaître le couple.'),
 (960242,None,False,'Marie Catherine','KNOEPFLY','F',('1908',''),('20 MAR 1929','Freyming'),'','BR43 FI33 BRX1 BRX2','Épouse de Chrétien Breyer en 1927. Les tables de Freyming l’inscrivent sous Knoepfly et Breyer au décès n° 48. L’année de naissance vient de l’index du mariage.')
])
unions.extend([
 (960071,960237,960236,'1 JUN 1920','Freyming','BR28 BR39 FI27'),
 (960072,960240,940003,'20 DEC 1928','Freyming','BR41 BR42 FI31 FI32'),
 (960073,960241,960242,'24 SEP 1927','Freyming','BR43 FI31 FI33')
])
relations.append((940002,960239,'Époux probable','Épouse probable','BR44 BR45 FI29 FI30 LB1 NL1'))
# Mariages de Freyming et descendants de Catherine Breyer.
people.extend([
 (960280,None,False,'Anne Marie','ADT','F',None,None,'Employée chez la famille Hug','BR31 BRAD1 BRR14 BRR18 BADT1', 'La table de Freyming donne son mariage avec Chrétien Breyer le 15 juin 1936, n° 29. Le « Carnet blanc » du 17 juin situe la cérémonie religieuse le 16 à dix heures, à l’église paroissiale du Hochwald. Anne travaille depuis des années chez M. Hug, médecin-chef de l’hôpital du Hochwald. La famille Hug tient à fêter le mariage chez elle, en tout petit comité. Le journal ne détaille pas les tâches d’Anne. Sa parenté avec Joséphine Marie Adt, épouse de Jean Kupper, reste inconnue.'),
 (960281,964006,True,'Zina','CAVALLINI','F',('4 NOV 1915','Modène, Italie'),('29 MAR 2004','Moyeuvre-Grande'),'','BR31 BRR3 BRR10 BRR11 BRR15 BRR27 BREI2004 CAV1 CAV2 CAV3 CAV16 BJO7', 'Le journal la nomme Zina lors de l’annonce de son mariage avec Paul puis Dina lors de la sérénade. La table donne Zina. Le mariage ressort avec les prénoms Egisto et Marie pour les parents. La naissance en Italie en 1915 concorde avec le décès n° 66. La filiation reste à confirmer par l’acte de mariage. Le Journal officiel du 16 mai 1937 donne précisément le 4 novembre 1915 à Modène pour Zina, épouse de Paul, et publie leur naturalisation.'),
 (960282,None,False,'Elfriede Hildegarde','SCHMITT','F',None,('26 FEB 1938','Freyming'),'','BR31 BRR4 BRR12 BRR16 BRE5 BRR7','Première épouse de Philippe Breyer. Son décès n° 14 est inscrit sous Schmitt et sous Breyer.'),
 (960283,None,False,'Alphonsine Françoise','MARTINE','F',('8 MAR 1920','Petite-Rosselle'),('16 NOV 2011','Grostenquin'),'','BR31 BRR5 BRR13 BRR17 BREI2011 BRR25 BRR26','De Béning au mariage de 1938 avec Philippe. La famille la nomme Françoise Breyer née Martiné dans son faire-part de 2011. La messe était annoncée pour le 19 novembre à Hombourg-Haut, suivie de l’inhumation au cimetière de la Cité des Chênes.'),
 (960284,960072,True,'Mathilde','RAUSCHENBERGER','F',('27 APR 1929','Freyming'),('29 JUN 2015','Saint-Avold'),'','BRR20 BRR21 BREI2015 BRR28 BRR9 BR41 BR42 BRR32','Naissance n° 87 et décès n° 320. Son faire-part du 30 juin 2015 la nomme Mathilde Schwarz née Rauschenberger. Elle pourrait être l’un des deux enfants que le journal mentionne à la mort d’Aloyse.'),
 (960285,960072,True,'Paul','RAUSCHENBERGER','M',('3 JAN 1931','Freyming'),('4 APR 2003',FM),'','BRR20 BRR21 BREI2003 BRR29 BRR9 BR41 BR42','Naissance n° 3 et décès n° 102. Le même patronyme et la même commune de naissance que Mathilde orientent vers les enfants d’Aloyse et Catherine.'),
 (960286,None,False,'Jacques','SCHNEIDER','M',('17 NOV 1911','Merlebach'),None,'Mineur à Merlebach','BR31 BRR4 BRR19 BRR22 BRR23 BRR24 BRR30 BRR31 BJO3 BJO4 BJO5 BJO6 EVC416 EVC417', 'Le 10 septembre 1947, Jacques Schneider, mineur, et Catherine Breyer sont naturalisés français. Le décret confirme les deux dates de naissance, le domicile de Merlebach et le nom de trois enfants de Jacques. Le mariage n° 37 du 2 septembre 1935 à Freyming reste à lire pour identifier formellement la veuve d’Aloyse.'),
])
unions.extend([
 (964002,960241,960280,'15 JUN 1936','Freyming','BR31 BRAD1 BRR14 BRR18'),
 (964003,940004,960281,'29 DEC 1934','Freyming','BR31 BRR3 BRR10 BRR11 BRR15'),
 (964004,940005,960282,'8 FEB 1936','Freyming','BR31 BRR4 BRR12 BRR16'),
 (964005,940005,960283,'23 SEP 1938','Freyming','BR31 BRR5 BRR13 BRR17'),
])
unions.append((974642,960286,940003,'2 SEP 1935','Freyming','BR31 BRR4 BRR19 BRR24 BRR23 BJO3 BR37 BRR30'))
# La fille probable de Philippe et d’Elfriede et la famille de Zina, épouse de Paul.
people.extend([
 (960287,964004,True,'Marie Anne','BREYER','F',('28 JAN 1938','Freyming'),('1 MAY 2012','Metz'),'','BRX3 BRX4 BRX5 BRX6 BRX7 BRR4 BRE5 BRR7 YKM13','Marianne Wucher née Breyer dans le faire-part du 3 mai 2012. Le fichier des décès confirme l’âge, la date et la commune du décès n° 961. L’arbre de Philippe Breyer la rattache vraisemblablement à Philippe et Elfriede Hildegarde Schmitt. Le faire-part de 2012 cite Valérie, Marianne et quatre petits-enfants. Les obsèques sont annoncées à la Grange-aux-Bois le 4 mai, avant l’inhumation au cimetière de l’Est à Metz.'),
 (960288,None,False,'Egisto','CAVALLINI','M',('1880',''),None,'','CAV1 CAV2 CAV3 CAV9 CAV15 CAV16 CAV18 CAV19 CAV20','Père probable de Zina. Son prénom revient pour trois mariages à Freyming. Les arbres de Caroline Maury et Perotin – Allbach donnent 1880 pour sa naissance. L’identité de la mère reste à établir.'),
 (960289,964006,True,'Alba Marie','CAVALLINI','F',('20 MAR 1911','Modène, Italie'),('3 OCT 2000','Biot'),'','CAV3 CAV4 CAV5 CAV6 CAV8 CAV15 CAV18 BRR27','Le mariage n° 9 est inscrit deux fois sur la même page, pour Charles et Alba Marie. Le décès à Biot porte le n° 43. Le prénom du père et sa naissance à Modène suggèrent une sœur de Zina.'),
 (960290,964006,True,'Charles Otello Mario','CAVALLINI','M',('1908','Italie'),None,'','CAV3 CAV7 CAV9 BRR3 CAV13 CAV19 CAV22 CAV23 CAV24', 'Carlo dans l’arbre Perotin – Allbach. La table de Freyming inscrit son mariage au n° 18 le 29 mars 1933, juste au-dessus de celui de Zina. Egisto est le père probable des deux. Le relevé de 1933 donne le nom de sa femme, Ottelia Benetti. Les prénoms de ses parents correspondent aussi quand on cherche le mariage par le nom d’Ottelia.'),
 (960291,None,False,'Charles Ferruccio','CARLI','M',('1902','Italie'),None,'','CAV5 CAV8 CAV15','Époux d’Alba Marie Cavallini. Le relevé emploie Ferruccio et l’arbre de Caroline Maury Ferrucio.'),
 (960292,964006,True,'Angeline','CAVALLINI','F',('26 AUG 1918','Modène, Italie'),('2 JUN 2015','Vence'),'','CAV3 CAV12 CAV14 BRR27','L’année de naissance et le décès dans les Alpes-Maritimes concordent avec l’arbre de Caroline Maury. Le décès n° 95 situe sa naissance à Modène. Sa parenté avec Alba Marie et Zina reste à vérifier.'),
 (960293,964006,True,'Albert','CAVALLINI','M',('3 MAR 1921','Modène, Italie'),('15 AUG 1996','Pont-à-Mousson (Meurthe-et-Moselle)'),'','CAV3 CIN1996 CAV21', 'Le fichier des décès ne contient en 1996 qu’un Albert Cavallini sous ce prénom seul. Né à Modène le 3 mars 1921, il meurt à Pont-à-Mousson le 15 août 1996, acte n° 155. L’année, l’Italie et le département du décès concordent avec l’arbre de Caroline Maury. Il reste à vérifier dans l’acte si son père est bien Egisto.'),
 (960294,964008,True,'Iris Jeanne Marie','CAVALLINI','F',('5 DEC 1934','Freyming'),('13 JAN 2005','Vence'),'','CAV10 CAV11 CAV13 BRR27 CAV7 CAV22 CAV23 CAV25 VS05', 'Naissance n° 177 et décès n° 9. On retrouve Iris dans l’arbre Perotin – Allbach en cherchant les enfants de Carlo Otello Mario Cavallini. Ce lien avec Charles reste à vérifier dans l’acte. Le même arbre la retrouve si l’on ajoute Ottelia Benetti comme mère. La double inscription au fichier des décès renvoie au seul acte n° 9 à Vence. Il reste à vérifier les parents dans l’acte de naissance n° 177 de Freyming.')
])
unions.extend([
 (964006,960288,None,None,None,'CAV1 CAV2 CAV3 CAV6 CAV7 CAV14 CAV15 CAV16'),
 (964007,960291,960289,'4 FEB 1929','Freyming','CAV5 CAV8 CAV15'),
 (964008,960290,974967,'29 MAR 1933','Freyming','BRR3 CAV22 CAV23 CAV24 CAV25 CAV7 CAV10 CAV11 CAV13 CAV9')
])
# Les deux unions de Nikolaus Langenfeld et les couples de Limbach.
people.extend([
 (965001,82,True,'Anna','LANGENFELD','F',('20 FEB 1788','Rappweiler (Sarre)'),('4 MAR 1824','Mühlfeld'),'','LAGF1 LIMB235','Aînée des quatre enfants cités dans le relevé pour Nikolaus et Barbara. Les dates précises restent à vérifier.'),
 (965002,82,True,'Barbara','LANGENFELD','F',('26 MAY 1789','Rappweiler (Sarre)'),('2 DEC 1821','Rappweiler (Sarre)'),'','LAGF1 KONF112','Barbara est aussi le prénom de sa mère. Le relevé date sa mort de 1821, comme celle de son père.'),
 (965003,82,True,'Maria','LANGENFELD','F',('23 FEB 1801','Rappweiler (Sarre)'),('10 JUL 1854','Mettnich (Sarre)'),'','LAGF1 LIMB235','Sœur proposée pour Peter. Elle serait la tante de Maria Langenfeld, née en 1822 à Limbach.'),
 (965004,None,False,'Maria','OSWALD','F',('14 FEB 1778','Zwalbach (Sarre)'),('13 NOV 1830','Rappweiler (Sarre)'),'','LAGF1 LIMB269 KONF157 LIMB108','Fille de Johann Oswald et de Magdalena Lauer selon le relevé familial. L’index de Limbach la donne pour épouse de Peter Görgen puis de Nikolaus Langenfeld.'),
 (965005,964009,True,'Katharina','LANGENFELD','F',('3 OCT 1811','Rappweiler (Sarre)'),('5 MAR 1858','Limbach (Sarre)'),'','LAGF1 LIMB234 LIMB129 LIMB69','Demi-sœur possible de Peter. L’index de Limbach lui donne deux époux, Johann Willibrord Heck et Anton Busche.'),
 (965006,964009,True,'Johann','LANGENFELD','M',('1817','Rappweiler (Sarre)'),None,'','LAGF1 KONF112','Le relevé familial le rattache au second mariage de Nikolaus, avec Maria Oswald. Même prénom que son grand-père présumé.'),
 (965007,None,False,'Peter','GÖRGEN','M',('23 FEB 1771','Rappweiler (Sarre)'),('24 JAN 1809','Rappweiler (Sarre)'),'','LAGF1 LIMB108 LIMB269','Premier époux de Maria Oswald. Mariage en 1799 à Weierweiler selon le relevé familial.'),
 (965008,None,False,'Johann Willibrord','HECK','M',('1811','Limbach (Sarre)'),None,'','LIMB129 LIMB234','Premier époux de Katharina Langenfeld, en 1834. Le lien avec Eva Heck reste inconnu.'),
 (965009,None,False,'Anton','BUSCHE','M',('1806','Holz (Sarre)'),None,'','LIMB69 LIMB234','Après son mariage de 1829 avec Johannetta Dräger, il se remarie avec Katharina Langenfeld après 1846.'),
 (965010,None,False,'Johann','KLINKNER','M',('1754','Limbach (Sarre)'),None,'','LIMB207 LIMB54 THAL65','Premier époux d’Agnes Brill selon l’index de Limbach.'),
 (965011,None,False,'Johannetta','DRÄGER','F',('1810','Dirmingen (Sarre)'),None,'','LIMB69 LIMB79','Première épouse d’Anton Busche en 1829.'),
])
unions.extend([
 (964009,164,965004,'1811','Weierweiler (Sarre)','LAGF1 LIMB235 LIMB269 KONF113 KONF157'),
 (964010,965007,965004,'1799','Weierweiler (Sarre)','LAGF1 LIMB108 LIMB269'),
 (964011,965008,965005,'1834','','LIMB129 LIMB234'),
 (964012,965009,965005,'AFT 1846','','LIMB69 LIMB234'),
 (964013,965010,167,'7 FEB 1775','Limbach (Sarre)','LIMB54 LIMB207 THAL65'),
 (964014,965009,965011,'1829','','LIMB69 LIMB79')
])
# Thalexweiler. Numéros des foyers du recueil dans les notes et les références.
people.extend([
 (965012,964003,True,'Charles Chrétien','BREYER','M',('8 JUN 1936','Freyming'),None,'','BRX3 BRP11 BRP12 BR31 BRR3','Acte de naissance n° 86. Le Lorrain annonce un Charles, fils de Paul Breyer, dans son relevé de juin. Il faut encore vérifier l’identité du père et le nom de la mère.'),
 (965013,669,False,'Appolonia','METZEN','F',('ABT 1675','Lindscheid (Sarre)'),None,'','THAL281','Deuxième enfant du foyer 1640. Le recueil mentionne Michelbach.'),
 (965014,669,False,'Johannes','METZEN','M',('ABT 1682','Lindscheid (Sarre)'),None,'','THAL281','Cité en avril 1739 dans un acte de Schaumburg. Le recueil mentionne Michelbach et Püttlingen.'),
 (965015,669,False,'Maria','METZEN','F',('ABT 1685','Lindscheid (Sarre)'),('AFT 1739','Schiffweiler (Sarre)'),'','THAL281','Le recueil la retrouve dans le même contrat d’avril 1739 que son frère Johannes.'),
 (965016,669,False,'Johann Peter','METZEN','M',('ABT 1687','Lindscheid (Sarre)'),('AFT 1739','Püttlingen (Sarre)'),'','THAL281','Le 20 mars 1717, il donne sa part des biens Metzen en garantie de 51 thalers et 27 albus.'),
 (965017,334,False,'Peter','BRILL','M',('ABT 1705','Lindscheid (Sarre)'),None,'Menuisier','THAL64','Frère de Johann, il est cité dans les actes des 19 et 29 avril 1739. Le recueil renvoie à Limbach pour les autres enfants du couple.'),
 (965018,334,False,'Tillmann','BRILL','M',('1706','Lindscheid (Sarre)'),None,'','THAL64','Au baptême du 4 juin 1706, son parrain est Tillmann Hoffmann de Scheuern et sa marraine Barbara Herig de Lindscheid. Le partage paternel de 1739 le dit parti en Hongrie.'),
 (965019,334,False,'Barbara','BRILL','F',('ABT 1700','Lindscheid (Sarre)'),None,'','THAL64','Le recueil la place en quatrième position, mais sa naissance estimée est la plus ancienne du foyer 354.'),
 (965020,334,False,'Johann','BRILL','M',('ABT 1710','Lindscheid (Sarre)'),('BEF 1752',''),'Cultivateur','THAL64 THAL65 LIMB56','Le foyer 357 le distingue de son frère Johann, époux de Susanna Traut. Les deux hommes apparaissent dans le partage du 29 avril 1739.'),
 (965021,334,False,'Catharina','BRILL','F',('1712','Lindscheid (Sarre)'),None,'','THAL64','Au baptême du 10 octobre 1712, Matthias Mauer vient de Limbach et Catharina Scherer de Scheuern.'),
 (965022,334,False,'Nikolaus','BRILL','M',('1715','Lindscheid (Sarre)'),('BEF 1739',''),'','THAL64','Filleul de Nikolaus Groß de Dorf et de Susanna Scherer de Niederhofen. Il meurt avant le partage des biens de son père.'),
 (965023,334,False,'Michael','BRILL','M',('1718','Lindscheid (Sarre)'),('24 DEC 1783','Eppelborn (Sarre)'),'Maître tailleur, cultivateur et échevin de la juridiction foncière','THAL64 THAL65','Le livre renvoie à treize naissances à Eppelborn. Le 10 avril 1781, Michael vend les biens paternels de Lindscheid.'),
 (965024,334,False,'Susanna','BRILL','F',('1727','Lindscheid (Sarre)'),None,'','THAL64','Dernière enfant citée pour le couple Brill et Metzen. Johann Groß et Susanna Brill sont parrain et marraine.'),
 (965025,None,False,'Catharina','CLOSEN','F',('ABT 1705',''),None,'','THAL64','Fille de Johann Peter Closen, cultivateur, et d’Eva Koch à Limbach.'),
 (965026,None,False,'Johann','WILHELM','M',None,None,'','THAL64','Époux de Barbara Brill, sœur des deux Johann Brill.'),
 (965027,None,False,'Barbara','WILHELM','F',('1718','Lindscheid (Sarre)'),('9 NOV 1785','Lindscheid (Sarre)'),'','THAL65','Fille de Peter Wilhelm, cultivateur, et d’Elisabeth Allergen. Baptisée le 19 décembre 1718 à Thalexweiler.'),
 (965028,None,False,'Nikolaus','THEWES','M',None,None,'','THAL64','Le recueil propose aussi la graphie Dewes.'),
 (965029,None,False,'Maria Elisabeth','KLEIN','F',('ABT 1723','Eppelborn (Sarre)'),('24 NOV 1779','Eppelborn (Sarre)'),'','THAL65','Son mariage avec Michael Brill est daté de juin 1743 à Thalexweiler.'),
 (965030,964015,False,'Johann Joes','BRILL','M',('1725','Lindscheid (Sarre)'),('23 MAR 1799','Limbach (Sarre)'),'Cultivateur','THAL64 THAL65','Le recueil situe à Limbach les naissances de ses enfants avec Anna Kiefer.'),
 (965031,None,False,'Anna','KIEFER','F',('14 APR 1727','Limbach (Sarre)'),None,'','THAL65','Aussi notée Kiffer. Ses parents sont Matthias et Anna Maria Groß.'),
 (965032,964017,False,'Susanna','BRILL','F',('1742','Lindscheid (Sarre)'),None,'','THAL65','Baptisée le 10 octobre 1742. Elle épouse Matthias Klein d’Otzenhausen avant 1779.'),
 (965033,964017,False,'Peter','BRILL','M',('1744','Lindscheid (Sarre)'),('4 AUG 1814','Lindscheid (Sarre)'),'Cultivateur','THAL65','Baptisé le 10 octobre 1744, deux ans jour pour jour après sa sœur Susanna. Il épouse Eva Schu, puis Maria Hoffmann.'),
 (965034,335,False,'Michael','TRAUT','M',('2 NOV 1684','Neipel (Sarre)'),('AFT 27 MAR 1761','Lindscheid (Sarre)'),'','THAL522 THAL523 THAL132','Le 3 février 1736, il désigne comme héritier Michael Groß, son beau-frère, qui l’héberge depuis des années et à qui il doit 54 thalers. Il est encore cité le 27 mars 1761.'),
 (965035,335,False,'Gertrud','TRAUT','F',('ABT 1685','Neipel (Sarre)'),('BEF 25 FEB 1754',''),'','THAL522 THAL131 THAL132','À Lindscheid, elle et Michael Groß accueillent Catharina Metzen, sa mère, et Michael Traut, son frère.'),
 (965036,335,False,'Angelica','TRAUT','F',('17 DEC 1695','Neipel (Sarre)'),None,'','THAL522 THAL523','Ses attaches avec Henselhofen et Lindscheid sont relevées au foyer 2997.'),
 (965037,335,False,'Christina','TRAUT','F',('25 NOV 1697','Neipel (Sarre)'),None,'','THAL522 THAL132 THAL97','Son mari est l’un des quatre gendres cités au partage du 22 mars 1728.'),
 (965038,335,False,'Johanna','TRAUT','F',('20 JUL 1699','Neipel (Sarre)'),None,'Gouvernante au presbytère de Nunkirchen','THAL522 THAL523 THAL64 THAL132','Le 27 avril 1733, Nikolaus Brill reprend sa dette de onze thalers en échange de la jouissance de ses biens de Lindscheid.'),
 (965039,335,False,'Anna Catharina','TRAUT','F',('ABT 1686','Neipel (Sarre)'),('BEF 27 MAR 1761',''),'','THAL522 THAL523 THAL132 LIMB371 LIMB262','L’index de Limbach la situe vers 1686 à Neipel sous le nom d’Anna Katharina. Le livre de Thalexweiler (foyer 2996, enfant 6) indique seulement « avant 1700 ». Le mariage est donné avant 1706. Ces deux limites ne donnent aucun âge exact. Le 27 novembre 1732, le couple emprunte trente thalers à Michael Groß. Le relevé du notariat de Schaumburg (2/159–162) la nomme Anna Catharina Traud.'),
 (965040,335,False,'Maria','TRAUT','F',('ABT 1700',''),('13 DEC 1772','Neipel (Sarre)'),'','THAL522 LIMB371','Le livre cite Maria et Johann Peter Thies. L’index de Limbach donne à une Anna Maria Traut mariée à un Johann Peter Thies une naissance vers 1689. L’année reste incertaine.'),
 (965041,None,False,'Michael','GROß','M',('ABT 1680',''),('BEF 1763','Lindscheid (Sarre)'),'Cultivateur','THAL131 THAL132 THAL522','Le 25 juin 1743, il reçoit 48 thalers pour sa part du moulin des Traut à Neipel. Le 6 mai 1763, le notariat de Schaumburg le dit déjà décédé.'),
 (965042,None,False,'Bernhard','HÜBSCHER','M',('ABT 1690',''),None,'Cultivateur','THAL523 THAL132','Gendre de Johann Traut. En 1730, il cède à Michael Groß et Gertrud Traut la jouissance de biens à Lindscheid en garantie d’une dette.'),
 (965043,None,False,'Nikolaus','DRESCH','M',('ABT 1690',''),None,'Cultivateur','THAL522 THAL132 THAL97','Également noté Tresch. Le 25 mai 1729, il achète une ferme de Lindscheid à son beau-frère Michael Groß pour quarante thalers.'),
 (965044,None,False,'Nikolaus','NAUMANN','M',('ABT 1685',''),None,'','THAL523 THAL132 LIMB371 LIMB262','L’index de Limbach le situe vers 1685 dans les environs de Neipel (« Raum Neipel »). Beau-frère de Michael Groß, il est cité au partage du 22 mars 1728 dans le relevé du notariat de Schaumburg (1/986–989).'),
 (965045,None,False,'Johann Peter','THIES','M',None,None,'','THAL522 LIMB371','Le prénom et le nom du mari concordent dans les deux recueils. La date de naissance de son épouse reste incertaine.'),
 (965046,167,False,'Maria','BRILL','F',('1734','Lindscheid (Sarre)'),None,'','THAL65 THAL14','Parrain et marraine, Peter Brill et Maria Traut. Maria devient la seconde épouse de Matthias Andres à Limbach.'),
 (965047,167,False,'Johann Adam','BRILL','M',('1735','Lindscheid (Sarre)'),('22 DEC 1782','Lindscheid (Sarre)'),'','THAL65','Deux prêtres sont appelés à son chevet. Dans le registre, le curé Demerath précise qu’à son arrivée Johann était déjà mort.'),
 (965048,167,False,'Barbara','BRILL','F',('1737','Lindscheid (Sarre)'),('3 OCT 1809','Lindscheid (Sarre)'),'','THAL65 THAL112','Filleule de Nikolaus Thewes et de Barbara Wilhelm. Elle épouse un charron à Theley. Six baptêmes sont relevés à Thalexweiler de 1764 à 1781.'),
 (965049,167,False,'Matthias','BRILL','M',('1739','Lindscheid (Sarre)'),None,'','THAL65','Matthias Groß et Margaretha Johann le tiennent sur les fonts le 13 mars 1739.'),
 (965050,167,False,'Nikolaus','BRILL','M',('1741','Lindscheid (Sarre)'),None,'','THAL65 THAL66','Filleul de Nikolaus Brill et d’Elisabeth Traut. Son foyer avec Anna Maria Schivert est situé à Hirzweiler.'),
 (965051,167,False,'Michael','BRILL','M',('1744','Lindscheid (Sarre)'),('2 JAN 1819','Lindscheid (Sarre)'),'Cultivateur','THAL65 THAL66','Le chapelain de l’évêque célèbre son mariage. Sept baptêmes sont relevés chez le couple de 1772 à 1784.'),
 (965052,167,False,'Stephan','BRILL','M',('1747','Lindscheid (Sarre)'),None,'','THAL65','Au baptême du 27 février 1747, son parrain est Stephan Brill et sa marraine Johannetta Naumann.'),
 (965053,None,False,'Matthias','ANDRES','M',('ABT 1735','Limbach (Sarre)'),('19 DEC 1818','Limbach (Sarre)'),'','THAL14','Fils du cultivateur Michael Andres et de Barbara Closen ou Clos. Veuf d’Eva Kirsch, morte le 16 avril 1764.'),
 (965054,None,False,'Jacob','FRIES','M',('28 NOV 1736','Theley (Sarre)'),('11 DEC 1788','Lindscheid (Sarre)'),'Charron','THAL112','Fils de Jacob Fries et de Magdalena Scholl. Il apparaît dans le notariat de Schaumburg de 1781 à 1786.'),
 (965055,None,False,'Anna Maria','SCHIVERT','F',('29 SEP 1737','Thalexweiler (Sarre)'),None,'','THAL66','Fille de Johann Schivert, cultivateur et garde forestier, et de Barbara Philippi.'),
 (965056,None,False,'Anna Maria','BOMMER','F',('ABT 1750','Lindscheid (Sarre)'),('9 OCT 1817','Lindscheid (Sarre)'),'','THAL66','Fille de Nikolaus Albanus Bommer et d’Anna Maria Wendel, tous deux de Lindscheid.'),
 (965057,None,False,'Eva','SCHU','F',('20 APR 1747','Dörsdorf (Sarre)'),('19 AUG 1784','Lindscheid (Sarre)'),'','THAL65','Fille du cultivateur Johann Schu et de Maria Anna Perius ou Pergus.'),
 (965058,None,False,'Maria','HOFFMANN','F',('ABT 1760',''),None,'','THAL65','Originaire de Scheuern. Elle y épouse le veuf d’Eva Schu en janvier 1785.'),
 (965059,964021,False,'Nikolaus','GROß','M',('1709','Lindscheid (Sarre)'),None,'Cultivateur','THAL131 THAL132 THALH3 THALH1 THALH2','Le foyer 765 situe un départ en Hongrie vers 1765 avec sa seconde famille. Un autre relevé donne un décès à Dorf en 1766. Cette divergence reste à éclaircir.'),
 (965060,964021,False,'Matthias','GROß','M',('1715','Lindscheid (Sarre)'),None,'','THAL131 THAL132','Le recueil le donne parti en Hongrie avant 1790, d’après la liste de Sotzweiler.'),
 (965061,None,False,'Maria','SCHOMMER','F',('ABT 1710',''),('ABT 1740',''),'','THAL132','Première épouse de Nikolaus Groß. Leur fille Maria est née à Dorf le 31 mars 1734.'),
 (965062,None,False,'Barbara','METZEN','F',('ABT 1710','Lindscheid (Sarre)'),None,'','THAL131 THAL132','Le recueil donne aussi Mezen. Aucun lien établi avec les sœurs Elisabeth et Catharina Metzen.'),
 (965063,964023,False,'Elisabeth','DRESCH','F',('1720','Lindscheid (Sarre)'),None,'','THAL97','Parrain et marraine, Michael Groß et Elisabeth Brill de Lindscheid.'),
 (965064,964023,False,'Johann','DRESCH','M',('1722','Lindscheid (Sarre)'),None,'','THAL97','Parrain et marraine, Johannes Klosen de Dorf et Anna Catharina Andres de Neipel.'),
 (965065,964023,False,'Susanna','DRESCH','F',('1724','Lindscheid (Sarre)'),None,'','THAL97','Sa marraine s’appelle Susanna Traut, comme la sœur de sa mère. Son parrain est Emmericus Dresch.'),
 (965066,964023,False,'Maria','DRESCH','F',('1726','Lindscheid (Sarre)'),None,'','THAL97','Filleule de Bernard Hübscher et de Maria Groß.'),
])
unions.extend([
 (964015,965017,965025,'ABT 1725','Limbach (Sarre)','THAL64'),
 (964016,965026,965019,'BEF 1722','','THAL64'),
 (964017,965020,965027,'18 JAN 1742','Thalexweiler (Sarre)','THAL64 THAL65'),
 (964018,965028,965021,'1730','','THAL64'),
 (964019,965023,965029,'JUN 1743','Thalexweiler (Sarre)','THAL65'),
 (964020,965030,965031,'1746','Thalexweiler (Sarre)','THAL64 THAL65'),
 (964021,965041,965035,'ABT 1705','Thalexweiler (Sarre)','THAL522 THAL131 THAL132'),
 (964022,965042,965036,'21 NOV 1714','Saint-Wendel (Sarre)','THAL522 THAL523'),
 (964023,965043,965037,'BEF 1720','','THAL522 THAL97'),
 (964024,965044,965039,'BEF 1706','','THAL522 THAL523 THAL132 LIMB371 LIMB262'),
 (964025,965045,965040,'','','THAL522 LIMB371'),
 (964026,965053,965046,'ABT 1770','Limbach (Sarre)','THAL65 THAL14'),
 (964027,965054,965048,'3 FEB 1762','Theley (Sarre)','THAL65 THAL112'),
 (964028,965050,965055,'14 NOV 1780','Thalexweiler (Sarre)','THAL65 THAL66'),
 (964029,965051,965056,'24 JAN 1771','Thalexweiler (Sarre)','THAL65 THAL66'),
 (964030,965033,965057,'23 JAN 1770','Thalexweiler (Sarre)','THAL65'),
 (964031,965033,965058,'18 JAN 1785','Scheuern (Sarre)','THAL65'),
 (964032,965059,965061,'ABT 1734','Limbach (Sarre)','THAL131 THAL132'),
 (964033,965059,965062,'ABT 1740','','THAL131 THAL132'),
])
# Le recueil emploie le signe ~ pour les baptêmes.
baptisms_thalexweiler={
 965018:'4 JUN 1706',965021:'10 OCT 1712',965022:'4 FEB 1715',965023:'16 JUL 1718',965024:'25 JUL 1727',
 965027:'19 DEC 1718',965032:'10 OCT 1742',965033:'10 OCT 1744',965046:'5 MAY 1734',965047:'29 AUG 1735',
 965048:'28 OCT 1737',965049:'13 MAR 1739',965050:'7 NOV 1741',965051:'18 SEP 1744',965052:'27 FEB 1747',
 965059:'9 SEP 1709',965060:'9 AUG 1715',965063:'24 APR 1720',965064:'30 APR 1722',965065:'16 JUL 1724',965066:'15 JAN 1726'
}

# Deux sœurs de Marie Kupper, les premières naissances et les mariages de Merlebach.
people.extend([
 (965067,None,False,'Jacques','MULLER','M',('1891',''),None,'','KFM1 KFM2 KFM3 BR5','Jacob dans la table, Jacques dans le relevé. Son mariage du 9 février 1916 avec Élise Kupper porte le n° 1. Un autre Jacob Muller se marie en octobre.'),
 (965068,None,False,'Philippe','MUNDANJOHL','M',('1901','Allemagne'),None,'','KFM1 KFM9 KFM10 BR5','Le relevé situe sa naissance en Allemagne. Son mariage avec Marguerite Kupper porte le numéro 52 à Merlebach.'),
 (965069,964034,True,'Ambroise','MULLER','M',('23 OCT 1916','Merlebach'),('24 OCT 2001','Saint-Avold'),'','KFM4 KFM6 KFM7','Inscrit sous le prénom Ambrosius dans la table de Merlebach, n° 64. Son décès est enregistré le lendemain de ses 85 ans à Saint-Avold, n° 347.'),
 (965070,964034,True,'Marguerite','MULLER','F',('29 MAY 1918','Merlebach'),('5 SEP 1996','Vandœuvre-lès-Nancy (Meurthe-et-Moselle)'),'','KFM5 KFM6 KFM8','Acte de naissance n° 46. La date de naissance du fichier des décès la distingue d’une autre Marguerite Muller née en mars 1919.'),
 (965071,964034,True,'Élisabeth Anne','MULLER','F',('2 DEC 1919','Merlebach'),None,'','KFM5 KFM6','Naissance n° 98. La recherche par Jacques Muller et Élisabeth Kupper donne trois naissances. La filiation d’Élisabeth Anne reste à lire dans l’acte.'),
 (965072,964035,True,'Marguerite Julie','MUNDANJOHL','F',('19 MAR 1922','Merlebach'),('23 JUL 1992','Saint-Avold'),'','KFM11 KFM12 KFM13 KFM9','Née Kupper, n° 39 à Merlebach, elle est inscrite dans le fichier des décès sous le nom de Mundanjohl. La date de naissance est identique. Le mariage de ses parents présumés est postérieur de huit mois à sa naissance.'),
 (965073,964035,True,'Guillaume Auguste','MUNDANJOHL','M',('AUG 1929','Merlebach'),('13 SEP 1982','Saint-Avold'),'','KFM14 KFM15 MUN16','La table donne le 5 août, acte n° 160, et le fichier des décès le 6 août. Candidat pour ce foyer en raison du patronyme rare et de la commune. Aucune filiation n’est indiquée par ces deux sources.'),
 (965074,None,False,'Jean Joseph','FLUCK','M',None,None,'Monteur en 1938, attribution probable','MRGA MRGC MRGD MRGE MRGH FLU70 FLU71','La chronique des naissances de mai 1938 donne un monteur de ce nom pour père de Claude Ambroise Antoine. Le mariage le donne né en 1904, le décès en 1906. Un Jean Joseph né à Thannenkirch le 24 juin 1906 et mort à Forbach le 6 juin 1972 correspond aux noms des époux. Vérifier la marge de l’acte de naissance.'),
 (965076,964036,True,'Claude Ambroise Antoine','FLUCK','M',('6 MAY 1938','Merlebach'),('2 MAR 2017',FM),'','FLU71 FLU72 FLU73 MRGA MRGC','La chronique de mai nomme son père, le monteur Jean Joseph Fluck. Le mariage avec Marguerite Muller en novembre 1937 fait d’elle sa mère probable. Il reste à lire le nom des deux parents dans un acte.'),
 (965075,None,False,'Marianne','TOMCZAK','F',('16 OCT 1920','Allemagne'),('21 APR 2007','Sarralbe'),'','MRGB MRGF MRGG MRGI','Le relevé du décès la retrouve avec le nom d’Ambroise Muller. Son année de naissance et le lieu de décès concordent avec le fichier national.'),
])
unions.extend([
 (964036,965074,965070,'26 NOV 1937','Merlebach','MRGA MRGC MRGD KFM6'),
 (964037,965069,965075,'22 AUG 1942','Merlebach','MRGB MRGF MRGG'),

 (964034,965067,930011,'9 FEB 1916','Merlebach','BR5 KFM1 KFM2 KFM3'),
 (964035,965068,930012,'30 NOV 1922','Merlebach','BR5 KFM1 KFM9 KFM10'),
])

# Fratries de Völklingen et de Wehrden, d’après les livres de familles de la Sarre.
# Les dates de baptême sans mention de naissance restent dans un événement distinct.
VO='Völklingen (Sarre)'
WE='Wehrden (Sarre)'
SC='Schaffhausen (Sarre)'
HO='Hostenbach (Sarre)'
PU='Püttlingen (Sarre)'
VV='Vieille-Verrerie (Moselle)'
people.extend([
 (965081,337,False,'Margaretha','EBERHARD','F',('21 DEC 1723',VO),None,'','SFK158 KG31','Première naissance de la fratrie d’après Klein. Le baptême a lieu le jour même.'),
 (965082,337,False,'Maria Katharina','EBERHARD','F',('6 FEB 1725',VO),None,'','SFK158 KG31','Baptisée le 6 février 1725 à Völklingen.'),
 (965083,337,False,'Johann Conrad','EBERHARD','M',('18 JAN 1728',VO),('15 AUG 1762',VO),'','SFK158 SF3612','Konrad dans le relevé de Klein. Baptisé à Völklingen le jour de sa naissance.'),
 (965084,337,False,'Johann Georg','EBERHARD','M',('27 SEP 1733',VO),('12 APR 1796',VO),'','SFK158 SFK82 SF3671','Deux de ses fils ont épousé des femmes du nom de Mang à Völklingen, le même jour selon Grathwohl.'),
 (965085,337,False,'Anna Eva','EBERHARD','F',('24 MAY 1735',VO),('23 NOV 1803',VO),'','SFK82 SFK158 SF3673','Le mariage est donné au 8 février 1763 par Klein et au 2 août par Grathwohl. Les dates ont le jour et le mois inversés.'),
 (965086,337,False,'Anna Katharina','EBERHARD','F',('15 APR 1739',VO),None,'','SFK82 SFK158 SF3608 SF3610','Deux fils de Johannes Truntzler, puis cinq enfants de Johann Georg Köhler selon Grathwohl. Une Anna Elisabetha née le même jour dans cet arbre reste à identifier.'),
 (965087,337,False,'Johannes','EBERHARD','M',('11 DEC 1742',VO),None,'','SFK158','Dernier enfant du foyer cité au n° 1285 du livre des familles Karrenbauer.'),
 (965088,672,False,'Johannes','TRUNTZLER','M',('1 DEC 1723',WE),('28 AUG 1774',WE),'','SFK82 SF3618 TJ1344 TJ672','Baptisé à Völklingen le jour de sa naissance. Ses parents sont Johann Samuel Truntzler et Anna Sibylla Reichert. Il serait ainsi l’oncle de Johann Peter, époux de la sœur de sa femme.'),
 (965089,None,False,'Johann Georg','KÖHLER','M',('13 MAR 1756',WE),('27 MAR 1795',WE),'','SFK82 SF3674','Joes Georgius dans le relevé. Fils de Johann Valentin Köhler et d’Anna Katharina Löw, il épouse Anna Katharina Eberhard deux ans après la mort de son premier mari.'),
 (965090,964041,False,'Johannes','TRUNTZLER','M',('3 NOV 1771',WE),('26 JAN 1833',WE),'','SFK82 SF3618 SF3608','Né à Wehrden, il porte le même prénom que son père. Le relevé de Klein lui associe Elisabetha Meyer.'),
 (965091,964041,False,'Peter','TRUNTZLER','M',('24 APR 1774',WE),None,'','SFK82 SF3618 SF3608','Il a quatre mois lorsque son père meurt à Wehrden en août 1774.'),
 (965092,964042,False,'Anna Maria','KÖHLER','F',('26 OCT 1776',WE),('3 MAY 1848',HO),'','SFK82 SF3608 SF3674','Le livre des familles mentionne Michael Bonenberger à ses côtés.'),
 (965093,964042,False,'Georg','KÖHLER','M',('9 JAN 1778',WE),('13 MAY 1834',WE),'','SFK82 SF3608','Georges chez Klein. Il aurait épousé Catharina Nalbach le 9 août 1800 à Völklingen.'),
 (965094,964042,False,'Konrad','KÖHLER','M',('14 JUL 1779',WE),('5 JUN 1839',HO),'','SF3667 SF3674 SF3608','Né à Wehrden comme ses frères et sœurs. Le foyer de Katharina Untersteller figure dans la reconstitution de Grathwohl.'),
 (965095,964042,False,'Johann Peter','KOHLER','M',('6 DEC 1780',WE),('7 APR 1781',WE),'','SF3669 SF3674','Il meurt à quatre mois à Wehrden. Le patronyme est écrit sans tréma chez Grathwohl.'),
 (965096,964042,False,'Elisabeth','KOHLER','F',('6 MAY 1783',WE),None,'','SFK82 SF3608','Koeller chez Klein. Le livre relève son mariage avec Jakob Mang le 13 juin 1814.'),
 (965097,None,False,'Katharina','UNTERSTELLER','F',('22 APR 1782',HO),('7 NOV 1852',SC),'','SF3696 SF3667','Fille de Matthias Untersteller et d’Elisabeth Brustfeld selon Grathwohl.'),
 (965098,None,False,'Anna Katharina','ALBERT','F',('ABT 1742','Rittenhofen (Sarre)'),('10 JAN 1797',VO),'','SF3692 SF3671 SFK82','Le relevé de Klein hésite sur le second prénom. Grathwohl donne celui de Katharina et un baptême le 11 octobre 1742 à Köllerbach.'),
 (965099,None,False,'Johann','TREMPLER','M',('22 JAN 1736','Bliesransbach (Sarre)'),('25 NOV 1813',VO),'','SFK82 SF3695 SF3673','La date de naissance et le lieu de décès concordent chez Klein et Grathwohl. Le jour et le mois du mariage de 1763 restent à vérifier.'),
 (965100,674,False,'Maria Katharina','EBERHARD','F',None,None,'','SF3633 SF3600 SF3601','Le 23 octobre 1689 est la date de baptême. Le 6 avril 1710 elle épouse Kaspar Mühlmann à Völklingen.'),
 (965101,674,False,'Anna Gertrud','EBERHARD','F',None,None,'','SF3634 SF3600 SF3601','Baptisée le 20 janvier 1692. Son mariage avec Christopherus Hannes est situé en 1719.'),
 (965102,674,False,'Johann Georg','EBERHARD','M',None,None,'','SF3593 SF3600 SF3601','Baptisé en 1694. Il est l’oncle du Johann Georg né en 1733 et l’époux d’Anna Catharina Knopp.'),
 (965103,674,False,'Margarethe Elisabeth','EBERHARD','F',('6 JAN 1700',VO),('9 DEC 1767',VO),'','SFK157 SF3636 SF3680 SFP61','Margarethe chez Klein et Anna Margaretha dans l’index de Püttlingen. La naissance du 6 janvier et le décès du 9 décembre la distinguent de sa sœur de 1705.'),
 (965104,674,False,'Johann Kaspar','EBERHARD','M',None,None,'','SF3637 SF3600 SF3601','Le baptême est relevé le 22 janvier 1702 à Völklingen.'),
 (965105,674,False,'Margarethe Elisabeth','EBERHARD','F',('6 MAR 1705',VO),('19 NOV 1780',VO),'','SF3638 SF3682','Elle porte selon Grathwohl les mêmes prénoms que sa sœur aînée, née cinq ans plus tôt. Son époux y apparaît sous les noms de Bonnaire et Bonheur.'),
 (965106,674,False,'Johann Theobald','EBERHARD','M',None,None,'','SF3639 SF3600 SF3601','Le baptême est relevé à Völklingen le 20 novembre 1707.'),
 (965107,None,False,'Kaspar','MÜHLMANN','M',None,('6 APR 1760',VO),'','SF3681 SF3633','D’après Grathwohl, il meurt le jour du cinquantième anniversaire de ses noces.'),
 (965108,None,False,'Christopherus','HANNES','M',None,None,'','SF3634','Époux d’Anna Gertrud dans la généalogie de Grathwohl.'),
 (965109,None,False,'Anna Catharina','KNOPP','F',('10 JAN 1706',WE),('14 SEP 1781',WE),'','SF3683 SF3593','Fille de Paul Knopp et d’Anna Elisabeth. L’arbre relève quatre enfants dans le foyer.'),
 (965110,None,False,'Margaretha','HELLENBRECH','F',None,None,'','SF3684 SF3637','Fille de Theodor Hellenbrech et d’Anna Gertrud Kuppermüller. Son baptême a lieu le 28 octobre 1703.'),
 (965111,None,False,'Georg','BONNAIRE','M',('9 MAY 1700',WE),('8 APR 1760',VO),'','SF3682 SF3638','Également Bonheur. Ses parents sont nommés Claudius Bonheur et Katharina Gros chez Grathwohl.'),
])
unions.extend([
 (964041,965088,965086,'5 FEB 1771',VO,'SFK82 SF3618 SF3608'),
 (964042,965089,965086,'3 JAN 1776',VO,'SFK82 SF3674 SF3608'),
 (964043,965094,965097,None,None,'SF3667 SF3696'),
 (964044,965084,965098,'5 FEB 1765','Kölln (Sarre)','SF3671 SF3692 SFK82'),
 (964045,965099,965085,'1763',VO,'SFK82 SF3673 SF3695'),
 (964046,965107,965100,'6 APR 1710',VO,'SF3633 SF3681'),
 (964047,965108,965101,'1719','','SF3634'),
 (964048,965102,965109,None,None,'SF3593 SF3683'),
 (964049,965104,965110,None,None,'SF3637 SF3684'),
 (964050,965111,965105,None,None,'SF3638 SF3682'),
])
# De Püttlingen aux trois foyers du forgeron Valentin.
people.extend([
 (965112,1350,False,'Johannes','KARRENBAUER','M',None,('BEF 1716',PU),'','SFL14 SFL23 SFK155 SFP61 SF3594','Il habite Püttlingen en 1705 et donne sa part de terres en gage à son frère Valentin. Les estimations de naissance vont de 1652 à 1660.'),
 (965113,1350,True,'Philipp','KARRENBAUER','M',None,('1736',PU),'','SFL23 SFK155 SFK156 SFP62 SF3594','Klein propose Philipp comme quatrième héritier de Franz. Son identité demande confirmation. Sa naissance est placée vers 1654 ou 1662 suivant les généalogistes.'),
 (965114,None,False,'Susanna','WAGNER','F',('ABT 1645',VO),('SEP 1691',VO),'','SFK155 SFP61','La première épouse de Johannes est donnée comme fille de Nickel Wagner et de Gertrud.'),
 (965115,None,False,'Margaretha','SPEICHER','F',None,None,'','SFP61','L’index de Püttlingen la situe après Susanna Wagner et avant Margaretha Schwind.'),
 (965116,None,False,'Margaretha','SCHWIND','F',None,None,'','SFP61','Troisième épouse de Johann, fils présumé de Franz, d’après l’index de Püttlingen.'),
 (965117,None,False,'Margaretha','ALTMEYER','F',None,None,'','SFL23 SFK156 SFP62','Le mariage est situé avant 1675 dans l’index de Püttlingen et avant 1683 dans la liste de Klein. La première date cadre mal avec les âges proposés pour les époux.'),
 (965118,None,False,'Anna','ALTMEYER','F',('ABT 1670',''),None,'','SFP62 SFB194 SFK156 SF3590','Première épouse de Valentin. Le baptême de Gertrud en 1690 est relevé dans ce foyer.'),
 (965119,None,False,'Anna','BIEL','F',('ABT 1670',''),None,'','SFP62 SFB194 SFK156 SF3680','Deuxième épouse du forgeron. Les trois enfants que lui donne Klein naissent entre 1693 et 1698.'),
 (965120,964055,False,'Gertrud','KARRENBAUER','F',('20 MAR 1690',VO),None,'','SFK156 SFB193','Anna Gertrud dans l’index de Bous, qui indique un mariage avant 1717 avec Bartholomäus Rink.'),
 (965121,964056,False,'Margaretha','KARRENBAUER','F',('4 FEB 1693',VO),None,'','SFK156 SF3680','Baptisée le 4 février 1693, première des trois naissances placées dans le foyer d’Anna Biel.'),
 (965122,964056,True,'Johann Sebastian','KARRENBAUER','M',('21 SEP 1695',VO),None,'','SFK156 SFK157 SF3680 SF3590 SF3636','Klein et Grathwohl nomment sa mère Anna Biel. L’arbre de rzender indique Anna Altmeyer. Le décès est donné en 1767 ou avant cette année.'),
 (965123,964056,False,'Johann Georg','KARRENBAUER','M',('22 APR 1698',WE),None,'','SFK156 SFK157 SFP61 SF3680 SF3623','Prénommé Gregor chez Grathwohl, Georg dans le livre de Klein. Les relevés attribuent à deux demi-frères le même mariage avec Anna Elisabeth Klein et le même décès en 1786.'),
 (965124,675,False,'Johannes','KARRENBAUER','M',('8 NOV 1702',VO),('7 SEP 1760',''),'','SFK156 SFK158 SF3675 SFP61','Baptisé à Völklingen en 1702. Klein le fait mourir à Wehrden, Grathwohl à Völklingen. À distinguer de son frère Johannes Leonard, né en 1711.'),
 (965125,675,False,'Anna Barbara','KARRENBAUER','F',('4 NOV 1703',VO),('5 JUL 1761',''),'','SFK156 SFK159 SF3617','Mariée à St. Johann en 1723, elle est donnée comme mère d’Anna Apollonia Barth.'),
 (965126,675,False,'Maria Katharina','KARRENBAUER','F',('6 DEC 1705',VO),('DEC 1776',VO),'','SFK156 SFK159 SF3676','Klein situe son décès le 30 décembre, Grathwohl le 31. Elle épouse Johann Georg Stutz puis Dominik Quirin.'),
 (965127,675,False,'Anna Eva','KARRENBAUER','F',('15 JUN 1708',VO),('22 DEC 1757',VV),'','SFK156 SFK159 SF3677 SF3688 SFBE3','Son nom apparaît aussi sous les formes Carrenbauer et Kadebauer. Le lien avec la mère d’une enfant née à Sarrebruck en 1736 reste à vérifier.'),
 (965128,675,False,'Johannes Leonard','KARRENBAUER','M',('17 JUL 1711',VO),('25 MAR 1786',VO),'','SFK156 SFP61 SF3622 SFK159','Johann Leonhard dans l’index de Püttlingen, Johannes chez Klein. Le relevé n° 1291 lui associe Anna Elisabetha Kurtz.'),
 (965129,675,False,'Johann Georg','KARRENBAUER','M',('10 AUG 1713',VO),None,'','SFK156 SF3623 SFP61 SFK157','Son demi-frère né en 1698 est également nommé Johann Georg. Le mariage et le décès attribués à l’un puis à l’autre restent à contrôler.'),
 (965130,675,False,'Anna Margaretha','KARRENBAUER','F',('16 FEB 1716',VO),None,'','SFK156 SF3678 KG32','Grathwohl la fait mourir le 28 septembre 1771, le même jour que sa sœur Anna Katharina. La date n’est pas reprise ici sans le registre.'),
 (965131,675,False,'Johann Caspar','KARRENBAUER','M',('1 JAN 1719',VO),('29 DEC 1761','Roden (Sarre)'),'','SFK156 SF3679 SF3690','Baptisé le jour de l’an à Völklingen, il se retrouve à Roden dans la famille d’Anna Catharina Scheller.'),
 (965132,675,False,'Johann Valentin','KARRENBAUER','M',('2 FEB 1722','Gersweiler (Sarre)'),None,'','SFK156 SF3617','Dans le relevé de Klein, les neuf premières naissances du couple se situent à Völklingen et la sienne à Gersweiler.'),
 (965133,None,False,'Anna Elisabetha','TRUNTZLER','F',('AUG 1698',VO),('27 SEP 1778',VO),'','SFK158 SF3685 SF3711 SFP61 SFB235 SF3724','Le jour de naissance varie entre le 30 et le 31 août. Son père Johann Jacob et sa mère Angela pourraient appartenir à un autre foyer que celui de Johann Samuel.'),
 (965134,None,False,'Johann Anton','BARTH','M',('17 MAY 1692','Dudweiler (Sarre)'),('11 AUG 1770','Dudweiler (Sarre)'),'','SFK159 SFK156','Fils de Gerhard Barth et d’Ursula Margaretha Hänsel. Klein signale aussi les graphies Baard et Bardt.'),
 (965135,None,False,'Johann Georg','STUTZ','M',('17 FEB 1704',VO),None,'','SFK159 SF3676','Premier mari de Maria Katharina. Le relevé cite Martin et Elisabeth comme parents.'),
 (965136,None,False,'Dominik','QUIRIN','M',('1703',''),('25 FEB 1782',VO),'','SFK159 SF3676','Fils de Samuel Quirin et de Gertrud Poth. Un enfant de 1736 est associé au foyer formé en 1741. Sa filiation reste ouverte.'),
 (965137,None,False,'Johannes','BRUCHHELKER','M',None,('5 JUN 1751',VV),'','SFK159 SF3688 SFBE1 SFBE3','Appelé Jean Brockheiser dans les relevés de Forbach. Plusieurs enfants apparaissent sous les graphies Bruchhelker ou Brockheiser.'),
 (965138,None,False,'Anna Catharina','SCHELLER','F',('10 FEB 1726','Roden (Sarre)'),('7 FEB 1791','Roden (Sarre)'),'','SF3690 SF3679','Fille de Ludwig Scheller et d’Anna Johanna Welsch selon la généalogie de Grathwohl.'),
 (965139,964059,False,'Anna Apollonia','BARTH','F',('29 JUL 1736',''),('AFT 1807',''),'','SFK159','Aussi nommée Maria Apollonia. Le relevé de St. Johann indique deux mariages, avec Johann Valentin Leonhard en 1759 puis Johann Braun en 1764.'),
 (965140,964060,False,'Anna Margaretha','STUTZ','F',('6 NOV 1731',VO),None,'','SFK159 SF3676','Fille du premier mariage de Maria Katharina Karrenbauer.'),
 (965141,964061,False,'Joes Georgius','QUIRIN','M',('1 DEC 1741',VO),None,'','SFK159 SF3676','Né à Völklingen l’année du mariage de ses parents.'),
 (965142,964061,False,'Maria Katharina','QUIRIN','F',('31 JUL 1749',VO),('1826',''),'','SFK159 SF3676','Le livre de Klein indique un mariage à Völklingen le 9 février 1768 avec Johann Conrad Stutz.'),
])
unions.extend([
 (964051,965112,965114,'ABT 1680',PU,'SFP61 SFK155'),
 (964052,965112,965115,'AFT 1692','','SFP61'),
 (964053,965112,965116,'ABT 1700','','SFP61'),
 (964054,965113,965117,'BEF 1683','','SFL23 SFK156 SFP62'),
 (964055,1350,965118,'BEF 1690','','SFP62 SFB194 SFK156'),
 (964056,1350,965119,'ABT 1692','','SFP62 SFB194 SFK156'),
 (964057,965122,965103,'1721','','SF3636 SF3680 SFK157 SFP61'),
 (964058,965124,965133,'ABT 1725',VO,'SFP61 SF3675 SF3685 SFK158'),
 (964059,965134,965125,'1 JUN 1723','St. Johann (Sarre)','SFK156 SFK159'),
 (964060,965135,965126,'1731','','SFK159 SF3676'),
 (964061,965136,965126,'1741',VO,'SFK159 SF3676'),
 (964062,965137,965127,'BEF 1741','','SFP21 SFP60 SFBE3 SF3688 SF3677'),
 (964063,965131,965138,None,None,'SF3679 SF3690'),
])
# Deux unions Karrenbauer et Eberhard, puis une branche vers la Vieille-Verrerie.
people.extend([
 (965143,964057,False,'Anna','KARRENBAUER','F',('15 NOV 1722',VO),('4 MAY 1789',VO),'','SFK157 SF3680','Aînée du foyer. Dominik Thiel est nommé dans le livre de Klein.'),
 (965144,964057,False,'Margaretha','KARRENBAUER','F',('2 APR 1725',VO),None,'','SFK157 SF3680','Baptisée le 2 avril 1725 à Völklingen. Une autre Margaretha est relevée onze ans plus tard.'),
 (965145,964057,False,'Gertrud','KARRENBAUER','F',('16 MAR 1727',VO),('30 MAR 1794',''),'','SFK157 SF3680','Baptisée à Völklingen le jour de sa naissance.'),
 (965146,964057,False,'Johann Sebastian','KARRENBAUER','M',('26 AUG 1729',VO),None,'','SFK157 SF3680','Il reprend les deux prénoms de son père, né en 1695.'),
 (965147,964057,False,'Johann Peter','KARRENBAUER','M',('19 NOV 1730',VO),None,'','SFK157 SF3680 SFP61 SFDECK','L’index de Bous le donne marié avant 1759 à une Decker. Le livre évoque un second mariage avec Margaretha Rupp en 1772. Le millésime de baptême imprimé chez Klein paraît erroné.'),
 (965148,964057,False,'Catharina','KARRENBAUER','F',('17 DEC 1733',VO),('15 OCT 1773','Geislautern (Sarre)'),'','SFK157 SFK161 SF3680','Elle épouse Johann Wilhelm Hubig à Völklingen en février 1772.'),
 (965149,964057,False,'Margaretha','KARRENBAUER','F',('26 APR 1736',''),None,'','SFK157 SF3680','Baptisée à Völklingen en 1736. Le relevé lui associe Peter Schmidt.'),
 (965150,None,False,'Johann Wilhelm','HUBIG','M',('24 FEB 1747','Rockershausen (Sarre)'),None,'','SFK161 SFK157','Baptisé à Püttlingen, fils de Johann Valentin, également appelé Wendel, et d’Anna Margaretha Stalter.'),
 (965151,964058,False,'Margaretha Elisabetha','KARRENBAUER','F',('1 NOV 1727',WE),None,'','SFK158 SF3675 SF3685','Née à Wehrden et baptisée à Völklingen le même jour.'),
 (965152,964058,False,'Anna Eva','KARRENBAUER','F',('2 MAR 1731',WE),('27 MAR 1812',WE),'','SFK158 SFK161 SF3686','Le foyer qu’elle forme avec Johann Adam Sonnhalter est relevé à Wehrden. Elle porte les prénoms de sa tante partie en Moselle.'),
 (965153,964058,False,'Maria Katharina','KARRENBAUER','F',('7 OCT 1733',WE),None,'','SFK158 SF3686','La naissance est relevée à Wehrden et le baptême à Völklingen.'),
 (965154,964058,False,'Johannes','KARRENBAUER','M',('5 APR 1735',WE),None,'Maître tailleur de pierre','SFK158 SFK161 SF3686','Le n° 1304 du livre de Klein le dit Steinmetzmeister et place son mariage à Varsberg en Moselle le 23 janvier 1759. L’original du mariage reste à retrouver.'),
 (965155,964058,True,'Anna Katharina','KARRENBAUER','F',('15 JAN 1738',WE),None,'','SFK159 SF3686','Klein inscrit deux fois une fille de ces prénom, date et lieu, dans les foyers des deux frères Johannes. Grathwohl la rattache à l’aîné et à Anna Elisabetha Truntzler.'),
 (965156,964058,False,'Johann Georg','KARRENBAUER','M',('1740',WE),('10 NOV 1804',WE),'','SFK159 SFK161 SFK162 SF3686','Klein donne le 10 mars pour la naissance et le 10 juillet pour le baptême. Deux épouses sont citées, Anna Maria Fey et Anna Elisabetha Heyerbacher.'),
 (965157,None,False,'Maria','ZIMMERMANN','F',None,None,'','SFK161','Épouse du maître tailleur de pierre. L’année 1735 donnée dans le livre est une estimation.'),
 (965158,None,False,'Johann Adam','SONNHALTER','M',('ABT 1730',''),('23 JAN 1794',WE),'','SFK161','Le n° 1302 relève les enfants de son foyer à Wehrden de 1748 à 1771.'),
 (965159,None,False,'Anna Maria','FEY','F',('27 DEC 1742',WE),('5 JAN 1770',WE),'','SFK162','Fille de Georg Fey et d’Anna Maria Lux. Deux de ses enfants meurent en mars 1770, à une semaine d’intervalle.'),
 (965160,None,False,'Anna Elisabetha','HEYERBACHER','F',('26 JUN 1749',WE),None,'','SFK162','Fille de Johann Michel et d’Anna Catharina Klein. Elle épouse Johann Georg Karrenbauer en secondes noces de celui-ci.'),
 (965161,964067,False,'Jakob','KARRENBAUER','M',('16 MAY 1763',WE),('12 DEC 1810',WE),'','SFK162','Klein situe son mariage avec Elisabeth Maria Kneip à Völklingen le 14 septembre 1791.'),
 (965162,964067,False,'Elisabetha','KARRENBAUER','F',('30 NOV 1765',WE),('10 MAR 1770',WE),'','SFK162','Elle meurt à quatre ans à Wehrden.'),
 (965163,964067,False,'Johannes','KARRENBAUER','M',('3 OCT 1768',WE),('17 MAR 1770',WE),'','SFK162','Les décès de sa mère et de sa sœur précèdent le sien au début de 1770.'),
 (965164,964062,False,'Johann Georg','BRUCHHELKER','M',('23 APR 1741',VO),None,'','SF3703 SF3688 SFP21','Le nom de famille de ses sœurs nées en Moselle est écrit Brockheiser.'),
 (965165,964062,False,'Anne Marthe','BROCKHEISER','F',('3 MAY 1743',VV),None,'','SF3704 SF3688','Première naissance de ce foyer que Grathwohl situe à la Vieille-Verrerie.'),
 (965166,964062,False,'Madeleine','BROCKHEISER','F',('OCT 1746',VV),('11 FEB 1801','Petite-Rosselle'),'','SFG62 SFBE4 SF3705 SF3688','La revue Généalogie Lorraine indique le 17 octobre et les deux arbres le 14. Le décès du 22 pluviôse an IX correspond au 11 février 1801.'),
 (965167,964062,False,'Anne','BROCKHEISER','F',('14 NOV 1749',VV),None,'','SF3706 SF3688','Elle est née six ans après Anne Marthe, au même lieu.'),
 (965168,964069,True,'Marie Catherine','KARRENBAUER','F',None,('1772',VV),'','SFBE1 SFBE3 SF3702 SF3730','L’épouse de Jean Nicolas est citée comme fille des défunts Bruchheiser et Anna Eva Kadebauer. Une enfant homonyme née le 2 mai 1736 à St. Johann apparaît sous le nom de sa mère avec un autre père possible. Le lien avec cette naissance demeure ouvert. Le décès est donné le 19 mars ou le 19 mai 1772.'),
 (965169,None,False,'Jean Nicolas','BEYREND','M',None,('23 DEC 1811',VV),'','SF3730 SFBE1 SFBE2 SFBE3','Bairent dans une lecture du mariage, également Beyrent ou Beyrendt. Son père est Jean Pierre et sa mère Marguerite Reitz. Il serait né en 1733 ou en 1734.'),
 (965170,964070,False,'Jean Nicolas','BEYREND','M',('21 AUG 1760',VV),None,'','SF3737 SF3730 SFBE1','Premier enfant cité du couple, il porte les prénoms de son père.'),
 (965171,964070,False,'Michel','BEYREND','M',('12 NOV 1761',VV),('13 JUL 1786','Lorraine'),'','SF3738 SF3730 SFBE1','Le décès est situé en Lorraine, sans précision de commune.'),
 (965172,964070,False,'Jean','BEYREND','M',('29 NOV 1764',VV),('16 MAR 1815',''),'','SF3739 SF3730 SFBE1','Le nom est aussi écrit Beyrant chez ses descendants. La localisation du décès à Verrerie, dans la Meuse, reste à contrôler.'),
 (965173,964070,False,'Henri','BEYREND','M',('8 MAY 1767',VV),('23 APR 1793','Petite-Rosselle'),'','SF3740 SF3730 SFBE1','L’arbre situe le décès à Kleinrosseln, nom allemand de Petite-Rosselle.'),
 (965174,964070,False,'Elisabeth','BEYREND','F',('29 OCT 1769',VV),None,'','SF3741 SF3730 SFBE1','Son mariage avec Nicolas Becker est donné en 1789 à Forbach.'),
 (965175,None,False,'Jean Adam','FOLMER','M',('13 OCT 1749','Bliesransbach (Sarre)'),('12 SEP 1827','Petite-Rosselle'),'Tisserand','SFG62 SFBE4 SFBE5','Appelé Adam dans la revue Généalogie Lorraine. Il épouse Madeleine Brockheiser le 13 janvier 1778 à Forbach.'),
 (965176,964071,False,'Jean','FOLMER','M',('29 DEC 1778','Petite-Rosselle'),('16 MAR 1852','Petite-Rosselle'),'Tisserand','SFBE4 SFBE5','Il exerce le même métier que son père. Deux mariages à Petite-Rosselle sont signalés dans la généalogie de Schweikert.'),
 (965177,964071,False,'Jean Nicolas','FOLMER','M',('1781',''),('1850',''),'','SFBE4 SFBE5','Les arbres de Dahlem et de Schweikert concordent sur l’année de naissance.'),
 (965178,964071,False,'Apolline','FOLMER','F',('1786',''),('1869',''),'','SFBE4 SFBE5','Citée parmi les enfants du couple Folmer et Brockheiser.'),
 (965179,964071,True,'Louis','FOLMER','M',None,None,'','SFBE4','Le relevé de Dahlem indique son prénom sans dates.'),
 (965180,None,False,'Marguerite','HUBIG','F',('11 DEC 1774','Petite-Rosselle'),('30 MAR 1815','Petite-Rosselle'),'','SFBE5 SFBE6','Fille d’Andreas Hubig et de Marguerite Reichert, première épouse de Jean Folmer. Aucun rattachement aux Hubig de Völklingen n’est établi.'),
 (965181,None,False,'Suzanne','BREDINGER','F',('1793',''),None,'','SFBE5','Seconde épouse de Jean Folmer selon la généalogie de Schweikert.'),
 (965182,964072,False,'Jean','FOLMER','M',('1810',''),('1860',''),'','SFBE5','Issu de l’union de Jean Folmer et Marguerite Hubig.'),
 (965183,964073,False,'Martin','FOLMER','M',('1818',''),('1897',''),'','SFBE5','Fils de Suzanne Bredinger selon la généalogie de Schweikert.'),
])
unions.extend([
 (964064,965150,965148,'18 FEB 1772',VO,'SFK157 SFK161'),
 (964065,965154,965157,'23 JAN 1759','Varsberg','SFK161 SFK159'),
 (964066,965158,965152,None,None,'SFK161 SFK158'),
 (964067,965156,965159,'17 NOV 1761',VO,'SFK162'),
 (964068,965156,965160,'29 OCT 1771',VO,'SFK162'),
 (964069,None,965127,None,None,'SFBE3 SF3702 SFBE1'),
 (964070,965169,965168,'10 JAN 1758','Forbach','SFBE1 SFBE2 SFBE3 SF3702 SF3730'),
 (964071,965175,965166,'13 JAN 1778','Forbach','SFG62 SFBE4'),
 (964072,965176,965180,'29 JAN 1799','Petite-Rosselle','SFBE5'),
 (964073,965176,965181,'27 JUL 1818','Petite-Rosselle','SFBE5'),
])
# De la Vieille-Verrerie aux deux mariages de Völklingen du 26 septembre 1797.
PR='Petite-Rosselle'
WA='Wadgassen (Sarre)'
people.extend([
 (965184,None,False,'Anne Marguerite','SCHWARTZ','F',('1767',''),('9 JUN 1839',''),'','SF3739 SF3800','Le lieu indiqué en Meuse dans l’arbre est à contrôler. Les deux enfants cités sont associés à Petite-Rosselle.'),
 (965185,964074,False,'Adam','BEYRANT','M',('15 JUL 1790',VV),('29 DEC 1853',PR),'','SF3801 SF3739','Son nom se termine par un t dans la fiche de Grathwohl. Le mariage est situé à Ludweiler en Sarre.'),
 (965186,964074,False,'Margaretha','BEYREND','F',None,('22 JAN 1872',PR),'','SF3802 SF3739 SFGIR1','Marguerite chez Stracka. Les généalogistes situent sa naissance en 1794 ou 1795. Le décès est situé à Petite-Rosselle.'),
 (965187,None,False,'Anne Elisabeth','BARTHEL','F',('1766','Lorraine'),None,'','SF3803 SF3740','Épouse d’Henri Beyrend à la Vieille-Verrerie en 1789.'),
 (965188,None,False,'Nicolas','BECKER','M',None,None,'','SF3804 SF3741','Le mariage est situé à Forbach, la même année que celui d’Henri, frère de son épouse.'),
 (965189,964044,False,'Johannes Peter','EBERHARD','M',('16 JUN 1766',VO),None,'','SFK82 SFK83 SF3694 SF3671','Baptisé le lendemain de sa naissance. Il épouse Anna Maria Mang le même jour que son frère Johannes épouse Elisabeth Mang.'),
 (965190,964044,True,'Gertrud','EBERHARD','F',('17 DEC 1768',VO),None,'','SF3707 SF3708 SF3671','Même date de naissance qu’Anna Katharina chez Grathwohl. Le registre pourrait confirmer des jumelles ou préciser les prénoms d’une seule enfant.'),
 (965191,964044,True,'Anna Katharina','EBERHARD','F',('17 DEC 1768',VO),None,'','SF3708 SF3707 SF3671','Jumelle possible de Gertrud. La reconstitution distingue deux filles, à contrôler dans le registre.'),
 (965192,964044,False,'Johannes','EBERHARD','M',('23 JUN 1772',VO),None,'','SF3709 SF3712 SFB86 SFB283','Johann dans l’index de Bous, qui confirme le mariage de 1797 avec Elisabeth de Hostenbach.'),
 (965193,964044,False,'Georg Johann','EBERHARD','M',('18 NOV 1774',VO),('9 MAR 1827','Geislautern (Sarre)'),'Tisserand','SFK82 SFK83 SF3671','Le livre de Klein donne deux dates à Völklingen en juillet 1802. L’état civil est daté du 11, le mariage religieux du 13.'),
 (965194,964044,False,'Elisabeth','EBERHARD','F',('12 JUL 1777',VO),('2 MAY 1831',VO),'','SF3710 SF3671','Son mariage avec Johannes Gadjeli est situé à Völklingen.'),
 (965195,964044,False,'Eva','EBERHARD','F',('30 JUL 1780',VO),('12 DEC 1845',HO),'','SFK82 SFK83 SF3671','Épouse de Johann Wilhelm d’après le n° 690 du recueil.'),
 (965196,None,False,'Jakob','SCHULER','M',('1763','Diefflen (Sarre)'),('27 JAN 1854',VO),'','SF3731 SF3707','Époux de Gertrud Eberhard. Grathwohl mentionne aussi une union avec Margaretha Stutz le 14 janvier 1819.'),
 (965197,None,False,'Gertrud','DEUTSCH','F',('1 MAY 1776','Geislautern (Sarre)'),('19 JAN 1837','Geislautern (Sarre)'),'','SFK83','Trois enfants sont relevés à Geislautern, entre 1803 et 1815.'),
 (965198,None,False,'Johannes','GADJELI','M',('ABT 1766',''),('20 JUN 1840',VO),'','SF3732 SF3710','Le foyer d’Elisabeth et de Johannes est situé à Völklingen.'),
 (965199,None,False,'Johann','WILHELM','M',('1 DEC 1775',HO),('30 JUN 1840',HO),'','SFK83','Marié à Eva Eberhard à la fin de 1800 selon Klein.'),
 (965200,964078,False,'Michael','EBERHARD','M',('22 MAY 1803','Geislautern (Sarre)'),('20 OCT 1847',VO),'','SFK83','Le recueil lui associe Angelika Meyer.'),
 (965201,964078,False,'Johannes','EBERHARD','M',('3 AUG 1804','Geislautern (Sarre)'),('28 APR 1882',VO),'','SFK83','Époux de Gertrud Meyer le 15 février 1833 à Völklingen.'),
 (965202,964078,False,'Anna Maria','EBERHARD','F',('8 FEB 1815','Geislautern (Sarre)'),('15 JUN 1895','Geislautern (Sarre)'),'','SFK83','Klein relève son mariage avec Nikolaus Mind le 21 avril 1834 à Völklingen.'),
 (965203,338,False,'Joes Georgius','MANG','M',('26 FEB 1744',SC),('31 JAN 1807',HO),'','SF3733 SF3713 SFJAM','Frère de Matthias, le tailleur. Il se marie à Hostenbach en 1765 et y meurt en 1807.'),
 (965204,338,False,'Anna Maria','MANG','F',('28 OCT 1746',SC),None,'','SF3734 SF3713 SFJAM SFB283','Une Anna Maria Mang née en 1746 épouse Michael Klein en 1768 selon l’index de Bous. Une autre fille de Johannes, née en 1754, est appelée Anna ou Anna Maria.'),
 (965205,338,False,'Maria','MANG','F',('23 OCT 1749',SC),None,'','SF3736 SF3713 SFJAM','La dernière enfant citée par Jacobs dans le foyer d’Anna Fischer naît moins d’un an avant le remariage de son père.'),
 (965206,None,False,'Anna Maria','KIRCHER','F',None,None,'','SF3714 SF3713 SFK83 SFJAM','Originaire de Berweiler selon Grathwohl, fille de Johann Kircher et d’Anna Maria Foltzweiler. Le 13 octobre 1750, elle épouse Johannes Mang à Wadgassen.'),
 (965207,964081,False,'Johannes','MANG','M',('21 DEC 1752',SC),None,'','SF3716 SF3713 SFJAM','Demi-frère de Matthias, né du second mariage de Johannes.'),
 (965208,964081,False,'Anna Maria','MANG','F',('21 MAR 1754',SC),('10 NOV 1819',SC),'','SF3700 SF3713 SFK83 SFJAM SFJGE','Anna chez Jacobs. Fille d’Anna Maria Kircher, elle est donnée comme mère de dix enfants du premier mariage avec Johann Peter Kiefer. En 1797 elle épouse le frère aîné de Johannes Eberhard.'),
 (965209,None,False,'Johann Peter','KIEFER','M',('22 DEC 1746',HO),None,'','SF3715 SF3700','Fils de Johannes et de Margarethe Kiefer. Ses enfants naissent à Hostenbach.'),
 (965210,964076,False,'Georg','EBERHARD','M',('9 AUG 1800',HO),('29 OCT 1800',HO),'','SFK83 SF3701 SFJGE','Georg Joes Petrus dans le relevé de Jacobs. Il meurt à Hostenbach avant ses trois mois.'),
 (965211,964082,False,'Eva','KIEFER','F',('6 JAN 1774',HO),('27 NOV 1800',WA),'','SF3745 SF3700','Aînée du premier mariage d’Anna Maria. Elle meurt un mois après son demi-frère Georg.'),
 (965212,964082,False,'Peter','KIEFER','M',('21 AUG 1775',HO),('27 NOV 1775',HO),'','SF3746 SF3700','Son prénom sera repris en 1782.'),
 (965213,964082,False,'Johannes','KIEFER','M',('6 JUN 1777',HO),('16 FEB 1780',HO),'','SF3747 SF3700','Il meurt une semaine avant la naissance de Michael.'),
 (965214,964082,False,'Michael','KIEFER','M',('23 FEB 1780',HO),('1 AUG 1812',HO),'','SF3748 SF3700','Né à Hostenbach comme ses frères et sœurs.'),
 (965215,964082,False,'Peter','KIEFER','M',('14 AUG 1782',HO),('20 APR 1791',HO),'','SF3749 SF3700','Le second Peter est mort à huit ans.'),
 (965216,964082,False,'Katharina','KIEFER','F',('25 APR 1784',HO),('25 JAN 1785',HO),'','SF3750 SF3700','Elle meurt à neuf mois.'),
 (965217,964082,False,'Maria','KIEFER','F',('17 SEP 1785',HO),('6 NOV 1785',HO),'','SF3751 SF3700','Née en septembre, elle meurt le 6 novembre de la même année.'),
 (965218,964082,False,'Mathias','KIEFER','M',('23 OCT 1786',HO),('31 MAY 1839',SC),'','SF3752 SF3700','Il épouse Anna Katharina Bonenberger à Wadgassen en janvier 1819.'),
 (965219,964082,False,'Johannes','KIEFER','M',('13 APR 1789',HO),None,'','SF3753 SF3700','Il porte le prénom du garçon né en 1777 et mort en 1780.'),
 (965220,964082,False,'Anna','KIEFER','F',('6 OCT 1791',HO),None,'','SF3754 SF3700 SF3778','Elle épouse Nikolaus Mang. Le père de son mari et sa mère seraient demi-frère et demi-sœur.'),
 (965221,None,False,'Margarethe','WIRTZ','F',('30 MAY 1739',HO),('28 APR 1821',HO),'','SF3767 SF3733','Fille de Johannes Wirtz et d’Angela Frey selon Grathwohl.'),
 (965222,964083,False,'Nikolaus','MANG','M',('16 DEC 1780',HO),('13 JUN 1834',HO),'','SF3778 SF3733 SF3754','Il épouse Anna Kiefer à Wadgassen. Ils auraient un grand-père commun, Johannes Mang né en 1709.'),
 (965223,None,False,'Anna Katharina','BONENBERGER','F',('19 DEC 1793','Werbeln (Sarre)'),('13 AUG 1875',HO),'','SF3779 SF3752','Fille de Mathias Bonenberger et d’Anna Elisabeth Altmeyer.'),
])
unions.extend([
 (964074,965172,965184,None,None,'SF3739 SF3800'),
 (964075,965173,965187,'27 JAN 1789',VV,'SF3740 SF3803'),
 (964076,965189,965208,'26 SEP 1797',VO,'SF3694 SF3700 SFK83 SFJGE'),
 (964077,965196,965190,None,None,'SF3707 SF3731'),
 (964078,965193,965197,'11 JUL 1802',VO,'SFK83'),
 (964079,965198,965194,None,VO,'SF3710 SF3732'),
 (964080,965199,965195,'21 DEC 1800','','SFK83'),
 (964081,676,965206,'13 OCT 1750',WA,'SF3713 SF3714 SFJAM'),
 (964082,965209,965208,'9 FEB 1773',WA,'SF3715 SF3700'),
 (964083,965203,965221,'22 JAN 1765',HO,'SF3733 SF3767'),
 (964084,965222,965220,'21 JUL 1817',WA,'SF3754 SF3778'),
 (964085,965218,965223,'26 JAN 1819',WA,'SF3752 SF3779'),
 (964086,965188,965174,'1789','Forbach','SF3804 SF3741'),
])

# Les deux mariages de Völklingen et les branches de Hostenbach.
people.extend([
 (965224,676,True,'Margarethe','MANG','F',('28 JAN 1693',SC),('2 MAY 1763',HO),'','SF3771 SF3806 SF3807 SFB283','Son mariage avec Stephan Kiefer est relevé en 1712. La date de naissance proposée est antérieure au mariage de ses parents en février 1694.'),
 (965225,676,False,'Susanna','MANG','F',('1695',SC),('28 OCT 1763',SC),'','SF3773 SF3806 SF3807','Elle épouse Michael Huppert à Wadgassen en novembre 1718. Leurs décès sont relevés à moins de deux mois d’intervalle.'),
 (965226,676,False,'Katherine','MANG','F',None,None,'','SF3774 SF3806 SF3807 SFB283','Katharina dans l’index de Bous, qui estime sa naissance vers 1688. Grathwohl donne 1698. Son mariage avec Jacob Altmeyer est situé en février 1718.'),
 (965227,676,False,'Matthias','MANG','M',('28 MAY 1700',SC),None,'','SF3775 SF3806 SF3807','Le 28 mai figure aussi à la naissance de son frère Johannes, neuf ans plus tard.'),
 (965228,676,False,'Maria','MANG','F',('8 OCT 1701',SC),None,'','SF3776 SF3806 SF3807 SFB283','Le prénom Maria figure chez Grathwohl. L’index de Bous cite une Anna Mang née en 1701 à Schaffhausen. L’identité reste à vérifier.'),
 (965229,676,False,'Christopher','MANG','M',('24 FEB 1704',SC),None,'','SF3777 SF3806 SF3807','Son mariage avec Anna Margaretha Kurtz est relevé à Wadgassen en 1726.'),
 (965230,676,False,'Johannes Wilhelm','MANG','M',('SEP 1706',SC),('8 FEB 1764',SC),'','SF3759 SF3806 SF3807 SFB283 SFW2 SF3760','Joes Wilhelm dans l’index de Bous. Le tableau de Werbeln indique le 1ᵉʳ septembre, Grathwohl le 12. Tous deux indiquent le même jour de décès. Le lieu retenu suit le tableau familial, aucun départ pour l’Amérique n’est établi.'),
 (965231,676,False,'Martin','MANG','M',('12 NOV 1712',SC),None,'','SF3781 SF3806 SF3807','Dernier des neuf enfants recensés par Grathwohl pour Michael et Agnes.'),
 (965232,None,False,'Anna','SCHMIDT','F',('10 JAN 1690','Laning'),('9 JUN 1781','Werbeln (Sarre)'),'','SF3760 SFW2 SF3759 SFB393 SFB283','L’index de Bous donne une Anna Schmidt née en 1690 à Laningen, mariée en 1728 à Joes Wilhelm Mang. Le tableau de Werbeln situe sa naissance à Laning le 10 janvier et la relie à Andreas, né en 1737. Elle aurait eu 53 ans à la naissance de Michael et 57 à celle de Margarethe. Vérifier le nom de la mère aux baptêmes de 1743 et 1747 avant de confirmer ces liens.'),
 (965233,964087,False,'Johannes','MANG','M',('26 OCT 1729',SC),('2 MAR 1793',SC),'','SF3793 SF3759 SF3760 SFJAN','Il épouse Maria Reichrath le 18 novembre 1755 à Hostenbach.'),
 (965234,964087,False,'Anna','MANG','F',('15 DEC 1730',SC),('12 APR 1758',SC),'','SF3794 SF3759 SF3760 SFJAN','Elle épouse Johannes Georg Graule le 13 novembre 1754 à Wadgassen.'),
 (965235,964087,False,'Michael','MANG','M',('31 MAR 1733',SC),('31 MAR 1733',''),'','SF3795 SF3759 SF3760 SFJAN','Le relevé donne sa naissance et sa mort le même jour. Le prénom est réutilisé dix ans plus tard.'),
 (965236,964087,False,'Anna Marie','MANG','F',('15 OCT 1735',SC),None,'','SF3796 SF3759 SF3760 SFJAN','Elle épouse Peter Zang le 17 avril 1758 à Wadgassen, cinq jours après le décès de sa sœur Anna.'),
 (965237,964087,True,'Andreas','MANG','M',('1 DEC 1737',SC),('17 JAN 1785',''),'','SF3797 SF3759 SF3760 SFJAN SFW2','La famille de Werbeln et Jacobs retiennent 1737. La date de 1739 chez Grathwohl laisserait seulement 105 jours avant la naissance de Paul. Les deux relevés situent sa mort le même jour, à Hostenbach ou à Schaffhausen.'),
 (965238,964087,True,'Paul','MANG','M',('15 MAR 1740',SC),('28 AUG 1796',HO),'','SF3742 SF3759 SF3760 SFJAN SFB283','Le 27 juin 1769, il épouse Anna Maria Tabellion. Sa fille Elisabeth se marie en septembre 1797, treize mois après sa mort. Le nom de la mère de Paul reste à vérifier.'),
 (965239,964087,True,'Michael','MANG','M',('27 FEB 1743',SC),None,'','SF3798 SF3759 SF3760 SFJAN','Ce second Michael est né dix ans après le premier. La date donnée pour sa mère lui ferait 53 ans.'),
 (965240,964087,True,'Margarethe','MANG','F',('12 JUN 1747',SC),('27 JUN 1830',''),'','SF3799 SF3759 SF3760 SFJAN SFB283','L’index de Bous cite son mariage de 1769 avec Johannes Tabellion. La date donnée pour sa mère rend la filiation incertaine.'),
 (965241,None,False,'Anna Maria','TABELLION','F',('14 JAN 1743',HO),None,'','SF3761 SF3742 SFB283','C’est à Hostenbach, son village natal, qu’elle épouse Paul Mang.'),
 (965242,964088,False,'Maria','MANG','F',('7 JUL 1770',SC),('9 JAN 1833',SC),'','SF3762 SF3742 SF3761','Elle épouse Wilhelm Wirth le 16 septembre 1794 à Schaffhausen.'),
 (965243,964088,False,'Christopherus','MANG','M',('11 APR 1773',HO),('4 MAR 1793',SC),'','SF3763 SF3742 SF3761','Né à Hostenbach, il meurt un peu plus d’un mois avant son vingtième anniversaire.'),
 (965244,964088,False,'Konrad','MANG','M',('27 JUN 1777',HO),None,'','SF3765 SF3742 SF3761','Son mariage avec Susanna Bifet est situé en 1805.'),
 (965245,964088,False,'Elisabeth','MANG','F',('9 FEB 1780',HO),('17 NOV 1828',HO),'','SF3712 SF3742 SF3761 SFB283 SFJEL','Elle a 17 ans lors du mariage avec Johannes Eberhard. Le même jour, un autre couple Eberhard et Mang se marie à Völklingen.'),
 (965246,964088,False,'Johannes','MANG','M',('1784',HO),('18 NOV 1790',''),'','SF3766 SF3742 SF3761','Il est donné pour le dernier enfant de Paul et d’Anna Maria dans cette fratrie.'),
 (965247,964089,False,'Konrad','EBERHARD','M',('7 SEP 1799',HO),('6 AUG 1800',HO),'','SF3780 SF3709 SF3712 SFJEL','Mort à onze mois, trois jours avant la naissance de son cousin Georg à Hostenbach.'),
 (965248,964089,False,'Maria','EBERHARD','F',('26 DEC 1800',HO),('24 JUL 1870',''),'','SF3769 SF3709 SF3712 SFJEL','Elle naît à Hostenbach quatre mois après la mort de son frère Konrad.'),
 (965249,964089,False,'Johann','EBERHARD','M',('27 DEC 1804',HO),('1 APR 1859',HO),'','SF3770 SF3709 SF3712 SFJEL','Il épouse Maria Roth à Wadgassen en octobre 1828.'),
 (965250,None,False,'Jakob','GÖRGEN','M',('14 APR 1764','Lisdorf (Sarre)'),('21 NOV 1827',HO),'','SF3809 SF3745','Le mariage avec Eva Kiefer est relevé en 1795. Les dates attribuées au décès d’Eva et au mariage suivant ne sont distantes que de trois jours. Elles demandent vérification.'),
 (965251,None,False,'Michael','REICHRATH','M',('26 JUL 1789',HO),None,'','SF3811 SF3769','Le mariage avec Maria Eberhard est relevé le 18 février 1821.'),
 (965252,None,False,'Maria','ROTH','F',('25 JUN 1807',HO),('23 MAR 1865',HO),'','SF3813 SF3770','Comme Johann Eberhard, elle naît et meurt à Hostenbach.'),
 (965253,None,False,'Stephan','KIEFER','M',('14 SEP 1687',HO),('26 DEC 1755',HO),'','SF3815 SF3771','Fils de Peter Kiefer et d’Helena Heyn selon Grathwohl.'),
 (965254,None,False,'Michael','HUPPERT','M',None,('4 SEP 1763',SC),'','SF3817 SF3773','Le décès de Susanna Mang est relevé le 28 octobre de la même année.'),
 (965255,None,False,'Jacob','ALTMEYER','M',('ABT 1697','Bous (Sarre)'),None,'','SF3818 SF3774','Originaire de Bous selon Grathwohl. Son nom est aussi écrit Altmayer.'),
 (965256,None,False,'Anna Margaretha','KURTZ','F',None,None,'','SF3819 SF3777','Le mariage avec Christopher est relevé à Wadgassen en février 1726.'),
 (965257,964084,False,'Nikolaus','MANG','M',('18 OCT 1820',HO),None,'','SF3782 SF3778 SF3754','Il porte le prénom de son père et épouse Barbara Orth à Wadgassen en janvier 1845.'),
 (965258,964084,False,'Anna','MANG','F',('17 APR 1823',HO),('2 FEB 1892',HO),'','SF3786 SF3778 SF3754','Comme sa mère, elle se prénomme Anna. Elle épouse Johann Renkes en 1846.'),
 (965259,964084,False,'Matthias','MANG','M',('13 MAY 1825',HO),None,'','SF3788 SF3778 SF3754','Il est le troisième des six enfants relevés à Hostenbach.'),
 (965260,964084,False,'Maria','MANG','F',('15 FEB 1828',HO),None,'','SF3805 SF3778 SF3754','Deux sœurs sont appelées Maria. Le relevé rattache à l’aînée le mariage de juin 1860 avec Johann König.'),
 (965261,964084,False,'Michael','MANG','M',('22 DEC 1830',HO),None,'','SF3790 SF3778 SF3754','Il naît quatre jours avant Noël à Hostenbach.'),
 (965262,964084,False,'Maria','MANG','F',('4 SEP 1833',HO),None,'','SF3792 SF3778 SF3754','La plus jeune des deux Maria se marie en octobre 1854 avec Michael Remark, six ans avant son aînée.'),
 (965263,None,False,'Barbara','ORTH','F',('4 NOV 1817',HO),None,'','SF3847 SF3782','Comme son mari Nikolaus, elle est originaire de Hostenbach.'),
 (965264,None,False,'Johann','RENKES','M',('2 APR 1815',SC),('20 FEB 1882',''),'','SF3849 SF3786','Le relevé le donne pour fils d’Angelika Renckes de Schaffhausen.'),
 (965265,None,False,'Johann','KÖNIG','M',('14 FEB 1821','Monzel (Rhénanie-Palatinat)'),('28 JAN 1878',''),'','SF3851 SF3805','Né à Monzel, il épouse Maria Mang à Wadgassen après une union avec Barbara Wark.'),
 (965266,None,False,'Michael','REMARK','M',('27 JAN 1825','Differten (Sarre)'),('14 MAY 1883',''),'','SF3853 SF3792','Originaire de Differten, il épouse la plus jeune des sœurs Mang.'),
 (965267,964083,False,'Johannes','MANG','M',('10 NOV 1765',HO),('14 MAR 1836',HO),'','SF3831 SF3733 SF3767','Premier enfant cité du foyer de Joes Georgius et de Margarethe Wirtz. Son décès est relevé dans son village natal.'),
 (965268,964083,False,'Jakob','MANG','M',('9 JAN 1769',HO),('25 DEC 1838',SC),'','SF3833 SF3733 SF3767','Il épouse Anna Renckes en 1801, puis Elisabeth Koehler en 1814 selon Grathwohl. Deux filles du premier lit portent le prénom Elisabeth. La seconde pourrait être la mère d’Anna Maria Gärtner.'),
 (965269,964083,False,'Margarethe','MANG','F',('8 OCT 1770',HO),('22 AUG 1771',HO),'','SF3836 SF3733 SF3767','Elle meurt dans sa première année. Le même prénom est relevé en 1776.'),
 (965270,964083,False,'Elisabeth','MANG','F',('20 MAR 1772',HO),('10 DEC 1857',HO),'','SF3838 SF3733 SF3767','Elle épouse Johannes Tabellion à Wadgassen le 5 février 1803.'),
 (965271,964083,False,'Anna','MANG','F',('12 JAN 1774',HO),('28 JAN 1775',HO),'','SF3840 SF3733 SF3767','Elle meurt peu après son premier anniversaire.'),
 (965272,964083,True,'Margarethe','MANG','F',None,('11 MAR 1839',HO),'','SF3841 SF3733 SF3767 SFB283','Le mariage avec Jakob Reichrath en septembre 1812 est aussi cité dans l’index de Bous. Deux dates de naissance distantes de quatre jours sont proposées pour Matthias et elle en mai 1776. L’année reste à vérifier.'),
 (965273,964083,True,'Matthias','MANG','M',None,None,'','SF3843 SF3733 SF3767','Le relevé cite deux unions avec Katharina Renckes et Maria Katharina Schreiner. La date de naissance proposée est quatre jours après celle de Margarethe, pour les mêmes parents.'),
 (965274,964083,False,'Joes Petrus','MANG','M',('15 JUN 1778',HO),('25 SEP 1787',HO),'','SF3845 SF3733 SF3767','Il meurt à Hostenbach à neuf ans.'),
 (965275,None,False,'Marie Anne','BUCHLEITNER','F',('3 JUN 1797','Großrosseln (Sarre)'),('22 DEC 1864',PR),'','SF3821 SF3801','Née à Großrosseln, elle épouse Adam à Ludweiler et meurt à Petite-Rosselle.'),
 (965276,None,False,'Georg','GIRON','M',('7 NOV 1785','Moselle'),('4 MAR 1842','Moselle'),'Préposé à la surveillance de la frontière','SF3822 SFGIR1 SFGIR2 SF3802','Georges chez Stracka, Grenzaufseher chez Grathwohl. Les dates concordent, les lieux divergent. L’un donne Piblange pour les deux événements, l’autre Puttelange à la naissance et « Siblange » au décès.'),
 (965277,964102,False,'Apolline','GIRON','F',('10 SEP 1817','Rosbruck'),('19 SEP 1817','Rosbruck'),'','SF3829 SF3822 SF3802 SFGIR1 SFGIR2','Première naissance relevée après le mariage de 1816. Elle meurt à Rosbruck neuf jours plus tard.'),
 (965278,964102,False,'Catherine','GIRON','F',('10 NOV 1818','Carling'),None,'','SF3827 SF3822 SF3802 SFGIR1 SFGIR2','Le relevé propose un décès en Pennsylvanie sans date. Cette indication reste à vérifier.'),
 (965279,964102,False,'George','GIRON','M',('9 APR 1820','Schœneck'),('5 SEP 1897','Midway (Pennsylvanie, États-Unis)'),'','SF3830 SF3822 SF3802 SFGIR1 SFGIR2','La généalogie de Grathwohl situe son décès à Midway, dans le comté de Washington en Pennsylvanie. Le parcours américain reste à documenter.'),
 (965280,964102,False,'Johann','GIRON','M',('30 JAN 1822','Schœneck'),('9 FEB 1886',PR),'','SF3832 SF3822 SF3802 SFGIR1 SFGIR2','Prénommé Jean chez Stracka. Grathwohl mentionne deux épouses, Magdalena puis Elisabetha Fissene.'),
 (965281,964102,False,'Marie Anne','GIRON','F',('12 JUN 1824','Petite-Rosselle'),None,'','SF3834 SF3822 SF3802 SFGIR1 SFGIR2','Elle naît à Petite-Rosselle, commune du mariage de ses parents.'),
 (965282,964102,False,'Pierre','GIRON','M',('31 MAY 1829','Willerwald'),('6 MAR 1875',PR),'','SF3835 SF3822 SF3802 SFGIR1 SFGIR2','Né à Willerwald selon Grathwohl. Stracka retient également les années 1829 et 1875.'),
 (965283,964102,False,'Joseph','GIRON','M',('26 DEC 1832','Willerwald'),None,'','SF3837 SF3822 SF3802 SFGIR1 SFGIR2','Deuxième naissance de la fratrie relevée à Willerwald.'),
 (965284,964102,False,'Jacques','GIRON','M',('1 APR 1835','Petite-Rosselle'),('26 APR 1835','Petite-Rosselle'),'','SF3839 SF3822 SF3802 SFGIR1 SFGIR2','Le dernier enfant cité dans les deux arbres meurt à vingt-cinq jours.'),
 (965285,964045,True,'Catherine','TREMPLER','F',('30 OCT 1763',VO),('6 DEC 1806',VO),'','SF3842 SF3673 SF3695','Les naissances de Catherine et de Margaretha sont données le même jour. Le registre pourrait confirmer des jumelles ou préciser les prénoms.'),
 (965286,964045,True,'Margaretha','TREMPLER','F',('30 OCT 1763',VO),None,'','SF3844 SF3673 SF3695','Selon le relevé, elle épouse Dominik Thiel puis Anton Schmitt. La date de naissance est partagée avec Catherine.'),
 (965287,964045,False,'Anna Catharina','TREMPLER','F',('26 SEP 1765',VO),None,'','SF3846 SF3673 SF3695','La naissance est relevée à Völklingen deux ans après celles de Catherine et Margaretha.'),
 (965288,964045,False,'Sophia','TREMPLER','F',None,None,'','SF3848 SF3673 SF3695','Sa naissance n’est pas datée. Le mariage avec Peter Reuter est donné au 6 février 1787 à Völklingen.'),
 (965289,964045,False,'Michael','TREMPLER','M',('10 JAN 1768',VO),None,'','SF3850 SF3673 SF3695','Il est le seul garçon de cette fratrie dans le relevé de Grathwohl.'),
 (965290,964045,False,'Maria Catharina','TREMPLER','F',('21 OCT 1770',VO),None,'','SF3852 SF3673 SF3695','La date de décès du 20 décembre 1844 figure aussi pour sa sœur Anna Maria. L’attribution est incertaine.'),
 (965291,964045,False,'Anna Maria','TREMPLER','F',('20 JUN 1774',VO),None,'','SF3854 SF3673 SF3695','Le mariage avec Johann Georg Anton Schmitt est daté du 19 janvier 1796 à Völklingen. Le décès attribué aussi à sa sœur reste à vérifier.'),
 (965292,1344,False,'Johannes','TRUNTZLER','M',('26 APR 1682',WE),None,'','SF3717 SF3711 SFB235','Les frères et sœurs nés à Wehrden de 1682 à 1688 sont attribués à Anna Barbara Kurtz dans la généalogie de Grathwohl.'),
 (965293,1344,False,'Anna Katharina','TRUNZLER','F',('17 FEB 1684',WE),None,'','SF3718 SF3711 SFB235','Le baptême est relevé à Wadgassen le jour de la naissance. Le nom apparaît sans le second t. Son mariage avec Joes Schäfer est daté de 1703.'),
 (965294,1344,False,'Anna Gertrud','TRUNTZLER','F',('20 MAR 1686',WE),None,'','SF3720 SF3711 SFB235','Née à Wehrden, baptisée à Völklingen le même jour. Elle épouse Johann Paul Klein.'),
 (965295,1344,False,'Johannes Peter','TRUNTZLER','M',('4 OCT 1688',WE),('8 SEP 1761','Lisdorf (Sarre)'),'','SF3722 SF3711 SFB235','Le relevé de Grathwohl lui attribue deux mariages, le premier avec Katharina Neubecker, le second avec Johanna Magdalena Krump en 1742.'),
 (965296,None,False,'Johann Paul','KLEIN','M',('1 MAR 1683',WE),None,'','SF3743 SF3720','Fils de Valentin Klein et d’Anna Katharina selon Grathwohl.'),
 (965297,None,False,'Katharina','NEUBECKER','F',('BEF 1690','Lisdorf (Sarre)'),('5 DEC 1738','Sarre'),'','SF3744 SF3722','Fille de Peter Neubecker et d’Apollonia Linn selon Grathwohl.'),
 (965298,1387,False,'Catharina Elisabetha','LÜTZENBURGER','F',('1680',VO),('7 MAR 1730','Klarenthal (Sarre)'),'','SFK155 SF3624','Le mariage avec Hans Leonhard Huber est daté du 21 septembre 1698.'),
 (965299,1387,False,'Anna Margaretha','LÜTZENBURGER','F',('1684',''),('3 MAR 1728',VO),'','SFK155','Confirmée en 1697, elle épouse Theobald Wagner le 3 juillet 1703 à Völklingen.'),
 (965300,1387,False,'Anna Elisabetha','LÜTZENBURGER','F',('1687',VO),None,'','SFK155 VRG23','Le 7 novembre 1711, elle épouse Johann Nicolaus Gräser à Ottweiler. Klein distingue une autre Anna Elisabetha née en 1702. Le relevé des Reutler confirme les prénoms de l’épouse de Hans Niclaus. La filiation de celle-ci reste réservée.'),
 (965301,1387,False,'Gertrud','LÜTZENBURGER','F',('ABT 1689',''),('11 MAY 1756',VO),'','SFK155 SFB270','Elle se marie à Völklingen le 23 novembre 1714 avec Johann Matthias Klicker.'),
])
unions.extend([
 (964087,965230,965232,'12 OCT 1728',WA,'SF3759 SF3760 SFB283 SFB393 SFW2'),
 (964088,965238,965241,'27 JUN 1769',HO,'SF3742 SF3761 SFB283'),
 (964089,965192,965245,'26 SEP 1797',VO,'SF3709 SF3712 SFJEL SFB283 SFB86'),
 (964090,965250,965211,'1795',WA,'SF3809 SF3745'),
 (964091,965251,965248,'18 FEB 1821','','SF3811 SF3769'),
 (964092,965249,965252,'4 OCT 1828',WA,'SF3770 SF3813'),
 (964093,965253,965224,'25 SEP 1712',WA,'SF3815 SF3771 SFB283'),
 (964094,965254,965225,'22 NOV 1718',WA,'SF3817 SF3773'),
 (964095,965255,965226,'27 FEB 1718',WA,'SF3818 SF3774 SFB283'),
 (964096,965229,965256,'26 FEB 1726',WA,'SF3777 SF3819'),
 (964097,965257,965263,'10 JAN 1845',WA,'SF3782 SF3847'),
 (964098,965264,965258,'15 OCT 1846','','SF3849 SF3786'),
 (964099,965265,965260,'18 JUN 1860',WA,'SF3851 SF3805'),
 (964100,965266,965262,'18 OCT 1854','','SF3853 SF3792'),
 (964101,965185,965275,'9 MAY 1826','Ludweiler (Sarre)','SF3801 SF3821'),
 (964102,965276,965186,'21 NOV 1816',PR,'SF3822 SF3802 SFGIR1 SFGIR2'),
 (964103,965296,965294,'BEF 1712',WE,'SF3743 SF3720'),
 (964104,965295,965297,'2 FEB 1711','Sarrelouis (Sarre)','SF3722 SF3744'),
])

baptisms_voelklingen={
 965081:'21 DEC 1723',965082:'6 FEB 1725',965083:'18 JAN 1728',965086:'15 APR 1739',
 965088:'1 DEC 1723',965100:'23 OCT 1689',965101:'20 JAN 1692',965102:'21 AUG 1694',
 965104:'22 JAN 1702',965105:'6 MAR 1705',965106:'20 NOV 1707',965110:'28 OCT 1703',
 965120:'20 MAR 1690',965121:'4 FEB 1693',965123:'22 APR 1698',965124:'8 NOV 1702',
 965126:'6 DEC 1705',965127:'15 JUN 1708',965128:'17 JUL 1711',965129:'10 AUG 1713',
 965130:'16 FEB 1716',965131:'1 JAN 1719',965143:'15 NOV 1722',965144:'2 APR 1725',
 965145:'16 MAR 1727',965146:'26 AUG 1729',965148:'17 DEC 1733',965149:'26 APR 1736',
 965151:'1 NOV 1727',965152:'2 MAR 1731',965153:'7 OCT 1733',965154:'5 APR 1735',
 965160:'26 JUN 1749',965189:'17 JUN 1766',965193:'18 NOV 1774',965294:'20 MAR 1686'
}

# Du maître d’école de Berus aux foyers de Wadgassen et de Werbeln.
WB='Werbeln (Sarre)'
people.extend([
 (965302,None,False,'Margarethe','WOLF','F',('12 NOV 1739','Unterbronn'),('14 JUN 1786',SC),'','SF3927 SF3797 SFW2','Son mariage avec Andreas Mang figure dans le tableau de Werbeln.'),
 (965303,964105,False,'Nikolaus','MANG','M',('5 MAR 1764',HO),('FEB 1821',SC),'','SF3902 SF3797 SF3927 SFW2 SF3903','Le tableau de Werbeln situe sa mort au 13 février, la généalogie de Grathwohl au 12.'),
 (965304,None,False,'Katharina','KIEFER','F',('26 FEB 1770',SC),('16 MAY 1822',SC),'','SF3903 SF3902 SFW2','Elle épouse Nikolaus Mang à Wadgassen en octobre 1788.'),
 (965305,964106,False,'Peter','MANG','M',('15 APR 1807',SC),('17 NOV 1886',WA),'','SF3900 SF3902 SF3903 SFW2 SF3904','Né à Schaffhausen, il épouse Elisabeth Abel, de Werbeln. Trois de leurs fils sont enregistrés sous le prénom de Peter.'),
 (965306,964109,False,'Elisabeth','ABEL','F',('1805',WB),('26 DEC 1873',WB),'','SF3904 SF3942 SF3937 SF3900 SFW2','Elle appartient aux deux lignées Mang et Abel de Werbeln par sa mère Anna Margarethe et son père Johann.'),
 (965307,964107,False,'Peter','MANG','M',('9 AUG 1846',WB),None,'','SF3901 SF3900 SF3904 SFW2 SF3916 SFW1 SFW3','Sur la photographie publiée par Hermann Mang, il est assis entre sa fille Anna et son fils Johann. Le mariage à Ludweiler permet de le distinguer des deux autres Peter de la fratrie.'),
 (965308,None,False,'Anna','HAMM','F',('30 MAY 1850','Ludweiler (Sarre)'),None,'','SF3916 SF3901 SFW1 SFW3','Sur le portrait de famille, Anna Hamm est assise entre ses jumeaux Christoph et Anna Maria.'),
 (965309,964108,False,'Peter','MANG','M',('29 DEC 1872',WB),('2 OCT 1958',SC),'','SF3917 SF3901 SF3916 SFW1 SFW3 SF3962','Debout entre Nikolaus et Paul sur le portrait. Il habitait au 95 de la Ludweilerstraße, son frère Christoph au 97.'),
 (965310,964108,False,'Wilhelm','MANG','M',('26 AUG 1874',WA),('2 JAN 1952',''),'','SF3918 SF3901 SF3916 SFW1 SFW3','Tout à gauche au second rang de la photographie de famille, Wilhelm habitait au 59 de la Ludweilerstraße.'),
 (965311,964108,False,'Paul','MANG','M',('7 JAN 1876',WA),('1 OCT 1954',WA),'','SF3919 SF3901 SF3916 SFW1 SFW3 VLW7','À droite au dernier rang de la photographie. Hermann Mang indique qu’il s’est installé à Differten. Il serait le soldat légèrement blessé en 1915.'),
 (965312,964108,False,'Franz','MANG','M',('5 JAN 1878',WA),('16 JUN 1948',VO),'','SF3920 SF3901 SF3916 SFW1 SFW3 VLW9','Il figure entre Wilhelm et Nikolaus sur la photo de famille. Il est parti à Friedrichweiler selon Hermann Mang. Sergent, il est légèrement blessé en 1918, à quarante ans.'),
 (965313,964108,False,'Johann','MANG','M',('3 DEC 1879',WA),('ABT 1948','Merten'),'','SF3921 SF3901 SF3916 SFW1 SFW3','Assis à droite de la photographie, près de son père. Il a quitté Werbeln pour Merten selon Hermann Mang.'),
 (965314,964108,False,'Christoph','MANG','M',('22 DEC 1881',WA),('16 APR 1966',WA),'','SF3922 SF3901 SF3916 SFW1 SFW3 SF3923','Jumeau d’Anna Maria. Il est assis tout à gauche sur le portrait. Sa maison au 97 de la Ludweilerstraße était voisine de celle de son frère Peter.'),
 (965315,964108,False,'Anna Maria','MANG','F',('22 DEC 1881',WA),('3 APR 1962',WA),'','SF3923 SF3901 SF3916 SFW1 SFW3 SF3922','Anna sur la photographie, assise entre ses parents. Elle habitait dans l’ancienne auberge Robine, au 47 de la Ludweilerstraße.'),
 (965316,964108,False,'Katharina','MANG','F',('13 JAN 1887',WA),('18 JUL 1892',WA),'','SF3924 SF3901 SF3916 SFW1 SFW3','Elle a cinq ans à sa mort, trois mois après celle de son petit frère Adam.'),
 (965317,964108,False,'Nikolaus','MANG','M',('19 APR 1890',WA),('9 DEC 1970',PU),'','SF3925 SF3901 SF3916 SFW1 SFW3 VLW8','Au milieu du second rang du portrait. Hermann Mang le situe au 31 de la Ludweilerstraße. Il serait le soldat du 25ᵉ régiment légèrement blessé en 1916.'),
 (965318,964108,False,'Adam','MANG','M',('18 DEC 1891',WA),('10 APR 1892',WA),'','SF3926 SF3901 SF3916 SFW1 SFW3','Benjamin des dix enfants relevés. Il a moins de quatre mois lorsqu’il meurt en avril 1892.'),
 (965319,964107,False,'Peter','MANG','M',('3 MAY 1832',WB),None,'','SF3905 SF3900 SF3904 SFW2','Premier des trois fils prénommés Peter dans la généalogie. Le mariage avec Anna Hamm concerne le plus jeune, né en 1846.'),
 (965320,964107,False,'Anna Maria','MANG','F',('19 DEC 1833',WB),None,'','SF3906 SF3900 SF3904 SFW2 SF4073',''),
 (965321,964107,False,'Georg','MANG','M',('2 SEP 1836',WB),None,'','SF3907 SF3900 SF3904 SFW2','Le relevé donne le même jour de naissance à Georg et à son frère Peter.'),
 (965322,964107,False,'Peter','MANG','M',('2 SEP 1836',WB),('19 AUG 1897',HO),'','SF3908 SF3900 SF3904 SFW2 SF4074','Né le même jour que Georg, il est l’époux d’Elisabeth Tabellion. Les deux époux seraient petits-enfants de Johann Abel et d’Anna Margarethe Mang.'),
 (965323,964107,False,'Katherina','MANG','F',('2 SEP 1840',WB),('25 APR 1849',WB),'','SF3909 SF3900 SF3904 SFW2',''),
 (965324,964106,False,'Jakob','MANG','M',('3 MAR 1790',SC),None,'','SF3928 SF3902 SF3903 SFW2',''),
 (965325,964106,False,'Johann','MANG','M',('8 APR 1793',SC),('3 JAN 1801',SC),'','SF3929 SF3902 SF3903 SFW2',''),
 (965326,964106,False,'Nikolaus','MANG','M',('24 SEP 1797',SC),('28 NOV 1851',SC),'','SF3930 SF3902 SF3903 SFW2 SF3963',''),
 (965327,964105,False,'Maria','MANG','F',('7 FEB 1762',SC),('6 JUN 1794',HO),'','SF3931 SF3797 SF3927 SFW2','Son mariage avec Anton Wagener est relevé le 28 octobre 1788, une semaine après celui de son frère Nikolaus.'),
 (965328,964105,False,'Margarethe','MANG','F',('10 DEC 1765',SC),('1 MAR 1840',SC),'','SF3932 SF3797 SF3927 SFW2','Elle épouse Paul Schwander le 28 septembre 1790 selon la généalogie de Grathwohl.'),
 (965329,964105,False,'Johann Petrus','MANG','M',('12 FEB 1767',SC),('21 APR 1838','Güchenbach (Sarre)'),'','SF3933 SF3797 SF3927 SFW2',''),
 (965330,964105,False,'Johannetta','MANG','F',('13 SEP 1768',SC),('10 FEB 1770',''),'','SF3934 SF3797 SF3927 SFW2',''),
 (965331,964105,False,'Angelika','MANG','F',('3 JUN 1770',SC),('5 JUN 1846','Sarre'),'','SF3935 SF3797 SF3927 SFW2','Son mariage avec Michael Kiefer est relevé le 1ᵉʳ mai 1792.'),
 (965332,964105,False,'Johannes','MANG','M',('13 DEC 1772',SC),('18 FEB 1773',SC),'','SF3936 SF3797 SF3927 SFW2',''),
 (965333,169,False,'Anna Margarethe','MANG','F',('17 FEB 1773',SC),('8 DEC 1831',WB),'','SF3937 SF3940 KG33 SF3942','Sœur cadette d’Anna Maria, épouse du maître d’école Truntzler. Quatorze enfants sont recensés dans son foyer à Werbeln.'),
 (965334,None,False,'Johann','ABEL','M',('1762','Spurk'),('23 APR 1838',''),'','SF3942 SF3937','De 1794 à 1820, les naissances de ses enfants sont relevées à Werbeln.'),
 (965335,169,False,'Johannes','MANG','M',('19 MAR 1775',SC),('16 FEB 1782',''),'','SF3944 SF3940 KG33',''),
 (965336,169,False,'Maria Margarethe','MANG','F',('25 OCT 1777',SC),('2 MAR 1847',''),'','SF3945 SF3940 KG33 SF3974',''),
 (965337,169,False,'Peter','MANG','M',('15 MAR 1783',SC),('10 AUG 1856',''),'','SF3946 SF3940 KG33 SF3975 SF3976','Le même jour que sa sœur Anna Katharina, Peter se marie à Wadgassen. Veuf en juillet 1815, il se remarie en octobre.'),
 (965338,169,False,'Paul','MANG','M',('28 JAN 1786',SC),None,'','SF3947 SF3940 KG33',''),
 (965339,169,False,'Anna Katharina','MANG','F',('14 MAR 1789',SC),('2 JUL 1849',WE),'','SF3948 SF3940 KG33 SF3977','Le 31 mai 1814, son frère Peter se marie lui aussi à Wadgassen.'),
 (965340,964109,False,'Johann','ABEL','M',('26 AUG 1794',WB),None,'','SF3949 SF3942 SF3937 SF3950','Le 13 juillet 1870 est donné pour le décès de Johann et de son frère Peter. La date reste à vérifier dans les registres.'),
 (965341,964109,False,'Peter','ABEL','M',('1 JUL 1795',WB),None,'','SF3950 SF3942 SF3937 SF3978 SF3949','Le décès du 13 juillet 1870 est aussi attribué à son frère Johann. Son mariage de 1816 permet de les distinguer.'),
 (965342,964109,False,'Anna Maria','ABEL','F',('1797',WB),None,'','SF3951 SF3942 SF3937 SF3979',''),
 (965343,964109,False,'Margarethe','ABEL','F',('11 MAR 1799',WB),('13 JUN 1865','Geislautern (Sarre)'),'','SF3952 SF3942 SF3937 SF3980',''),
 (965344,964109,False,'Paul','ABEL','M',('10 NOV 1800',WB),('6 SEP 1868',SC),'','SF3953 SF3942 SF3937 SF3981',''),
 (965345,964109,False,'Georg','ABEL','M',('30 AUG 1802',WB),None,'','SF3954 SF3942 SF3937 SF3982',''),
 (965346,964109,False,'Anna Katharina','ABEL','F',('4 JAN 1807',WB),('25 JUN 1879',HO),'','SF3955 SF3942 SF3937 SF3983','Sa fille Elisabeth épouse en 1866 un fils de sa sœur Elisabeth Abel.'),
 (965347,964109,False,'Michael','ABEL','M',('20 APR 1809',WB),('2 AUG 1867',HO),'','SF3956 SF3942 SF3937 SF3984',''),
 (965348,964109,False,'Barbara','ABEL','F',('13 FEB 1811',WB),('16 OCT 1864',WB),'','SF3957 SF3942 SF3937 SF3985',''),
 (965349,964109,False,'Wendel','ABEL','M',('23 SEP 1812',WB),('31 OCT 1812',WB),'','SF3958 SF3942 SF3937','Né en septembre, il meurt le dernier jour d’octobre à Werbeln.'),
 (965350,964109,False,'Josef','ABEL','M',('16 AUG 1814',WB),('20 JUN 1894',SC),'','SF3959 SF3942 SF3937 SF3986',''),
 (965351,964109,False,'Johannes','ABEL','M',('27 MAY 1816',WB),('15 JUN 1816',WB),'','SF3960 SF3942 SF3937','Son décès est relevé dix-neuf jours après sa naissance.'),
 (965352,964109,False,'Johanna','ABEL','F',('3 DEC 1820',WB),None,'','SF3961 SF3942 SF3937 SF3987',''),
 (965353,None,False,'Johannetta','BURG','F',('14 OCT 1872','Differten (Sarre)'),None,'','SF3962 SF3917',''),
 (965354,None,False,'Anna','WIRTZ','F',('11 NOV 1799',SC),('3 MAY 1871',''),'','SF3963 SF3930',''),
 (965355,84,False,'Joes Peter','TRUNTZLER','M',('16 JUL 1793','Schwalbach (Sarre)'),None,'','SF3965 SF3964 SF3943','Premier des neuf enfants recensés de Johann Truntzler et d’Anna Maria Mang à Schwalbach puis Berus.'),
 (965356,84,False,'Maria','TRUNTZLER','F',('2 MAR 1795','Schwalbach (Sarre)'),('23 JUN 1863',SC),'','SF3966 SF3964 SF3943 SF4069',''),
 (965357,84,False,'Anna Margarete','TRUNTZLER','F',('28 NOV 1796','Schwalbach (Sarre)'),('6 JAN 1858',WB),'','SF3967 SF3964 SF3943 SF4070 SF3969 SF4072','Elle épouse Paul Ahr le 12 janvier 1819. Sa sœur Elisabeth épouse le demi-frère de Paul, sept ans plus tard jour pour jour.'),
 (965358,84,False,'Katharina','TRUNTZLER','F',('30 NOV 1798','Schwalbach (Sarre)'),('15 SEP 1882',''),'','SF3968 SF3964 SF3943 SF4071','Matthias Ahr, son mari, a pour parents Johann Jakob Ahr et Margaretha Renckes. Le mari de sa sœur Anna Margarete porte aussi le nom d’Ahr.'),
 (965359,84,False,'Elisabeth','TRUNTZLER','F',('19 AUG 1800','Schwalbach (Sarre)'),None,'','SF3969 SF3964 SF3943 SF4072 SF3967 SF4070 AVR1 AVR4 AVR6 AVR7 AVR8 AVF5 AVF8 AVS3','Son mariage avec Johann Fritz est relevé sept ans jour pour jour après celui de sa sœur Anna Margarete avec Paul Ahr. Schwalbach chez Grathwohl et Jacobs, Schaffhausen dans l’index des départs. La mère des trois mariés de Saint-Rémy est indexée sous Trouzler puis Trunzler. Vérifier son prénom et celui de son époux au registre. Le décès de son fils Philippe la nomme Elisa née Drunzler et la situe à Corbeil avec son mari.'),
 (965360,84,False,'Anna','TRUNTZLER','F',('7 SEP 1802','Schwalbach (Sarre)'),None,'','SF3970 SF3964 SF3943',''),
 (965361,84,False,'Johanna','TRUNTZLER','F',('18 JUL 1804','Berus (Sarre)'),None,'','SF3971 SF3964 SF3943','Elle est la première des enfants du maître d’école dont la naissance est relevée à Berus.'),
 (965362,84,False,'Paul','TRUNTZLER','M',('4 JUL 1806','Berus (Sarre)'),('4 JUL 1806',''),'','SF3972 SF3964 SF3943','La naissance et le décès sont relevés le même jour.'),
 (965363,None,False,'Peter','EISVOGEL','M',('17 OCT 1770',SC),('28 MAR 1833',SC),'','SF3974 SF3945',''),
 (965364,None,False,'Anna','RENCKES','F',('1795',SC),('8 JUL 1815',''),'','SF3975 SF3946',''),
 (965365,None,False,'Angelika','RENCKES','F',('9 DEC 1787',SC),('23 DEC 1841',SC),'','SF3976 SF3946',''),
 (965366,None,False,'Lorenz','NALBACH','M',('29 DEC 1791',WE),('10 MAY 1855',WE),'','SF3977 SF3948',''),
 (965367,None,False,'Barbara','REMARK','F',('4 MAY 1794','Friedrichweiler (Sarre)'),('21 JUL 1872',''),'','SF3978 SF3950',''),
 (965368,None,False,'Nikolaus','DECKER','M',('22 OCT 1794','Überherrn (Sarre)'),None,'','SF3979 SF3951',''),
 (965369,None,False,'Johann','MATHIEU','M',('20 JUN 1797','Geislautern (Sarre)'),('20 JUN 1865','Geislautern (Sarre)'),'','SF3980 SF3952',''),
 (965370,None,False,'Anna Maria','ZANG','F',('15 JAN 1802',SC),('11 SEP 1882',''),'','SF3981 SF3953',''),
 (965371,None,False,'Katharina','BOULLIER','F',('16 JAN 1811','Bisten'),('8 DEC 1863',''),'','SF3982 SF3954',''),
 (965372,None,False,'Nikolaus','TABELLION','M',('10 AUG 1805',HO),('21 JUL 1849',HO),'','SF3983 SF3955',''),
 (965373,None,False,'Katharina','FISCHER','F',('22 NOV 1811','Spurk'),('6 APR 1880',''),'','SF3984 SF3956',''),
 (965374,None,False,'Johann','FRITZ','M',('15 APR 1805','Differten (Sarre)'),('17 MAY 1841',''),'','SF3985 SF3957',''),
 (965375,None,False,'Angelika','QUIRIN','F',('15 NOV 1819',SC),('6 SEP 1898',''),'','SF3986 SF3959',''),
 (965376,None,False,'Karl Gottfried','KIRCHBERG','M',('8 APR 1811','Kupferberg'),('10 AUG 1849',SC),'','SF3987 SF3961',''),
 (965377,42,False,'Joseph','TRUNZLER','M',('11 OCT 1834',WA),('2 DEC 1835',''),'','SF4061 SF3973 KG16','Le prénom Joseph est repris en 1850. Le nom est écrit Trunzler dans ce relevé.'),
 (965378,42,False,'Margarethe','TRUNTZLER','F',('2 FEB 1839',WA),('15 JAN 1860',WA),'','SF4064 SF3973 KG16 SF4092','Elle meurt à vingt ans. Son fils Joseph Mathieu a quatre mois.'),
 (965379,42,False,'Wilhelm','TRUNTZLER','M',('12 MAY 1841',WA),None,'','SF4065 SF3973 KG16','Le prénom figure sous la forme Wilhhelm chez Grathwohl.'),
 (965380,42,False,'Elisabeth','TRUNTZLER','F',('22 OCT 1843',WA),('22 MAR 1919',''),'','SF4066 SF3973 KG16 SF4094','Sept enfants sont relevés à Wadgassen de 1865 à 1879 avec Karl Friedrich Fischer.'),
 (965381,42,False,'Joseph','TRUNTZLER','M',('25 JAN 1850',WA),('20 MAR 1852',''),'','SF4067 SF3973 KG16','Comme son frère aîné également appelé Joseph, il meurt dans la petite enfance.'),
 (965382,42,False,'Josephine','TRUNTZLER','F',('3 FEB 1854',WA),None,'','SF4068 SF3973 KG16','Dernière des sept naissances recensées à Wadgassen. Son frère aîné Joseph était né en 1834.'),
 (965383,None,False,'Wendelin','EISVOGEL','M',('15 FEB 1779',HO),('26 DEC 1859',SC),'','SF4069 SF3966',''),
 (965384,964132,False,'Paul','AHR','M',('31 OCT 1799',WB),('20 MAY 1870',''),'','SF4070 SF4102 SF4103 SF3967','Son père est mort en avril. Il naît en octobre de la même année et porte son prénom.'),
 (965385,None,False,'Matthias','AHR','M',('22 DEC 1801','Differten (Sarre)'),('1 FEB 1871',''),'','SF4071 SF3968',''),
 (965386,964133,False,'Johann','FRITZ','M',('11 MAR 1802',WB),None,'','SF4072 SF4104 SF4103 SF3969 AVR1 AVR2 AVR6 AVF1 AVF2 AVF6 AVS3','Fils d’Anna Danner et de Jakob Fritz. Il épouse la sœur de la femme de son demi-frère Paul Ahr. Jean en France, Johann ou Jakob selon les extraits allemands. L’index des départs réunit les deux prénoms. Le relevé du mariage de Philippe le dit journalier à Saint-Rémy. Le décès de son fils Philippe le nomme Johann et situe les parents défunts à Corbeil.'),
 (965387,None,False,'Paul','WOLF','M',('12 JUN 1831','Differten (Sarre)'),None,'','SF4073 SF3906',''),
 (965388,964121,False,'Elisabeth','TABELLION','F',('5 MAY 1841',HO),('27 SEP 1898',WA),'','SF4074 SF3983 SF3955 SF3908','Dans la reconstitution de Grathwohl, sa mère Anna Katharina Abel et sa belle-mère Elisabeth Abel sont sœurs.'),
 (965389,21,True,'Sophia','TRUNTZLER','F',('9 FEB 1862',VO),None,'','SF4082 KG9 KG10','La naissance à Völklingen précède de trente-deux jours le mariage de Paul et Margaretha, à Wadgassen. La filiation demande confirmation.'),
 (965390,21,False,'Johann','TRUNTZLER','M',('20 MAR 1863',WA),('1930',''),'','SF4084 KG9 KG10 SF4146','Parmi ses six enfants, Jakob meurt à Rheinhausen, Angela à Duisbourg et Mathilde à Bottrop.'),
 (965391,21,False,'Karl','TRUNTZLER','M',('9 JUL 1864',WA),('24 MAY 1939',VO),'','SF4087 KG9 KG10 SF4153','Son mariage avec Katharina Thiel est relevé à Wadgassen en août 1891.'),
 (965392,21,False,'Margarethe Mathilde','TRUNTZLER','F',('8 SEP 1865',WA),None,'','SF4088 KG9 KG10 SF4159','Le relevé compte seize entrées pour ses enfants. Le nom du père est écrit tantôt Thiery, tantôt Thiry.'),
 (965393,21,False,'Elisabeth','TRUNTZLER','F',('7 JUN 1869',WA),None,'','SF4089 KG9 KG10','Sa sœur cadette porte aussi le prénom d’Elisabeth, suivi de Karoline.'),
 (965394,21,False,'Elisabeth Karoline','TRUNTZLER','F',('18 NOV 1870',SC),('1 DEC 1871',''),'','SF4090 KG9 KG10','Elle a un peu plus d’un an lorsque son décès est relevé en décembre 1871.'),
 (965395,21,False,'Nikolaus','TRUNTZLER','M',('1 MAR 1872',SC),None,'','SF4091 KG9 KG10 SF4176','Né dix-huit jours après le décès de son père Paul. Il épouse Elisabeth Bogenschütz en 1899.'),
 (965396,None,False,'Johann','MATHIEU','M',('14 FEB 1831','Schœneck'),('29 JUN 1881',WA),'','SF4092 SF4064','Il survit trente jours à son fils Joseph. Les deux décès sont relevés à Wadgassen.'),
 (965397,964134,False,'Joseph','MATHIEU','M',('3 SEP 1859',WA),('30 MAY 1881',WA),'','SF4093 SF4092 SF4064','Sa mère meurt en janvier 1860. Son père meurt à Wadgassen un mois après lui, en juin 1881.'),
 (965398,None,False,'Karl Friedrich','FISCHER','M',('21 MAY 1838',HO),('26 JUL 1894',WA),'','SF4094 SF4066',''),
 (965399,964135,False,'Paul','FISCHER','M',('8 MAY 1865',WA),('15 APR 1943',WA),'','SF4095 SF4094 SF4066',''),
 (965400,964135,False,'Peter','FISCHER','M',('16 NOV 1866',WA),('1939','Trèves (Rhénanie-Palatinat)'),'','SF4096 SF4094 SF4066',''),
 (965401,964135,False,'Friedrich','FISCHER','M',('15 OCT 1869',WA),('17 JAN 1939',WA),'','SF4097 SF4094 SF4066',''),
 (965402,964135,False,'Margarethe','FISCHER','F',('1 MAY 1872',WA),None,'','SF4098 SF4094 SF4066',''),
 (965403,964135,False,'Barbara','FISCHER','F',('23 JAN 1874',WA),('9 DEC 1960',WA),'','SF4099 SF4094 SF4066',''),
 (965404,964135,False,'Anna','FISCHER','F',('14 SEP 1875',WA),('20 JUL 1878',WA),'','SF4100 SF4094 SF4066',''),
 (965405,964135,False,'Johann','FISCHER','M',('13 JUL 1879',WA),('28 MAR 1949','Gerbrunn (Bavière)'),'','SF4101 SF4094 SF4066',''),
 (965406,None,False,'Paul','AHR','M',('12 APR 1759',WB),('9 APR 1799',WB),'','SF4102 SF4103','Mort à Werbeln trois jours avant ses quarante ans. Son fils Paul naît plus de six mois après son décès.'),
 (965407,None,False,'Anna','DANNER','F',('2 DEC 1769',WB),('7 APR 1822',WB),'','SF4103 SF4102 SF4104 SF4181','Elle se marie trois fois à Wadgassen. Deux fils de ses deux premiers mariages épousent deux sœurs Truntzler.'),
 (965408,None,False,'Jakob','FRITZ','M',('ABT 1763',''),('21 JUL 1807',WB),'','SF4104 SF4103','Veuve de Paul Ahr depuis avril 1799, Anna Danner l’épouse en janvier 1800.'),
 (965409,964126,False,'Maria','EISVOGEL','F',('28 APR 1822',SC),('8 NOV 1896',SC),'','SF4106 SF4069 SF3966',''),
 (965410,964126,False,'Elisabeth','EISVOGEL','F',('22 MAR 1824',SC),None,'','SF4107 SF4069 SF3966',''),
 (965411,964131,False,'Elisabeth','MANG','F',('13 AUG 1867',HO),None,'','SF4108 SF3908 SF4074','Elle porte le prénom de sa mère Elisabeth Tabellion et de sa grand-mère paternelle Elisabeth Abel.'),
 (965412,None,False,'Margarethe','BURGARD','F',('30 MAR 1868',HO),('16 FEB 1952',HO),'','SF4146 SF4084',''),
 (965413,964136,False,'Johann','TRUNTZLER','M',('5 MAY 1889',WA),('20 AUG 1969',WA),'','SF4147 SF4084 SF4146',''),
 (965414,964136,False,'Jakob','TRUNTZLER','M',('19 SEP 1890',WA),('15 AUG 1964','Rheinhausen, Duisbourg (Allemagne)'),'','SF4148 SF4084 SF4146',''),
 (965415,964136,False,'Mathilde','TRUNTZLER','F',('1 MAR 1892',WA),('25 APR 1966','Bottrop (Allemagne)'),'','SF4149 SF4084 SF4146',''),
 (965416,964136,False,'Angela','TRUNTZLER','F',('3 NOV 1893',WA),('18 MAY 1955','Duisbourg (Allemagne)'),'','SF4150 SF4084 SF4146',''),
 (965417,964136,False,'Friedrich','TRUNTZLER','M',('11 OCT 1895',WA),('24 FEB 1958',WA),'','SF4151 SF4084 SF4146',''),
 (965418,964136,False,'Peter','TRUNTZLER','M',('19 DEC 1897',WA),('2 MAY 1976',VO),'','SF4152 SF4084 SF4146',''),
 (965419,None,False,'Katharina','THIEL','F',('21 NOV 1874',HO),('8 APR 1937',SC),'','SF4153 SF4087',''),
 (965420,964137,False,'Nikolaus','TRUNTZLER','M',('29 JUL 1892',WA),None,'','SF4154 SF4087 SF4153 VLW3 VLW4 VLW5','Soldat au 53ᵉ régiment d’infanterie allemand. Porté disparu en novembre 1914 près de Neuve-Chapelle, il a retrouvé la même compagnie en 1916.'),
 (965421,964137,False,'Peter','TRUNTZLER','M',('16 JAN 1894',WA),None,'','SF4155 SF4087 SF4153',''),
 (965422,964137,False,'Anna Katharina','TRUNTZLER','F',('26 JUL 1895',WA),('8 FEB 1976',VO),'','SF4156 SF4087 SF4153',''),
 (965423,964137,False,'Margarethe','TRUNTZLER','F',('16 MAY 1897',WA),('7 AUG 1962',VO),'','SF4157 SF4087 SF4153',''),
 (965424,964137,False,'Anna','TRUNTZLER','F',('29 NOV 1898',WA),('10 DEC 1959',VO),'','SF4158 SF4087 SF4153',''),
 (965425,None,False,'Johann','THIERY','M',('7 MAY 1859','Lisdorf (Sarre)'),('6 JUN 1939',WA),'','SF4159 SF4088','Son mariage est relevé à Völklingen, les deux premières naissances à Wehrden, puis la plupart des suivantes à Wadgassen.'),
 (965426,964138,False,'Johann','THIERY','M',('27 APR 1887',WE),('14 AUG 1956',SC),'','SF4160 SF4159 SF4088',''),
 (965427,964138,False,'August','THIERY','M',('2 APR 1888',WE),('15 JAN 1970',SC),'','SF4161 SF4159 SF4088 VLW15 VLW16','Il serait le réserviste de Wehrden légèrement blessé en 1914, puis en 1916, au 130ᵉ régiment de réserve.'),
 (965428,964138,False,'Georg','THIRY','M',('31 AUG 1889',WA),('26 DEC 1943',WA),'','SF4162 SF4159 SF4088','Sa naissance est la première de la fratrie située à Wadgassen dans le relevé.'),
 (965429,964138,False,'Mathilde','THIRY','F',('20 MAY 1891',WA),('4 MAR 1953','Gimbweiler (Rhénanie-Palatinat)'),'','SF4163 SF4159 SF4088',''),
 (965430,964138,False,'Nikolaus','THIRY','M',('4 OCT 1892',WA),('24 APR 1894',WA),'','SF4164 SF4159 SF4088','Le relevé attribue aussi son prénom à un autre enfant né en 1905.'),
 (965431,964138,False,'Michel','THIRY','M',('3 FEB 1894',WA),('18 NOV 1894',WA),'','SF4165 SF4159 SF4088',''),
 (965432,964138,False,'Johann Baptist','THIRY','M',('26 JUL 1895',WA),('19 AUG 1970',WA),'','SF4166 SF4159 SF4088 SF4169','L’entrée de Battis en 1898 pourrait désigner le même enfant. Les actes de naissance restent à consulter.'),
 (965433,964138,False,'Margarethe','THIRY','F',('27 SEP 1896',WA),('28 DEC 1979',VO),'','SF4167 SF4159 SF4088',''),
 (965434,964138,False,'Joseph','THIRY','M',('16 SEP 1897',WA),('25 FEB 1898',WA),'','SF4168 SF4159 SF4088',''),
 (965435,964138,True,'Battis','THIERY','M',('1898',''),None,'','SF4169 SF4159 SF4088 SF4166','Battis pourrait être une forme familière de Baptist. Le relevé propose deux entrées différentes, en 1895 et 1898. Possible double compte.'),
 (965436,964138,False,'Adam','THIRY','M',('11 JUL 1899',WA),None,'','SF4170 SF4159 SF4088',''),
 (965437,964138,False,'Elisabeth','THIERY','F',('20 JAN 1902',''),('1986',''),'','SF4171 SF4159 SF4088',''),
 (965438,964138,False,'Maria','THIERY','F',('5 JUL 1903',''),('SEP 1983',''),'','SF4172 SF4159 SF4088',''),
 (965439,964138,False,'Katharina','THIERY','F',('1904',''),None,'','SF4173 SF4159 SF4088',''),
 (965440,964138,False,'Nikolaus','THIERY','M',('1905',''),None,'','SF4174 SF4159 SF4088',''),
 (965441,964138,False,'Anna','THIERY','F',('1906',''),None,'','SF4175 SF4159 SF4088',''),
 (965442,None,False,'Elisabeth','BOGENSCHÜTZ','F',('29 MAR 1878',WA),('30 OCT 1935',WA),'','SF4176 SF4091',''),
 (965443,964139,False,'Johann','TRUNTZLER','M',('11 AUG 1899',WA),('23 APR 1976',VO),'','SF4177 SF4091 SF4176 VLW6','Son père Nikolaus est le frère cadet de Joséphine Sabine, la mère de Guillaume Breyer. Johann est porté disparu à dix-neuf ans, en 1918. La liste le fait naître un jour plus tard que l’état civil.'),
 (965444,964132,False,'Johannes','AHR','M',('7 OCT 1797',WB),None,'','SF4178 SF4102 SF4103',''),
 (965445,964133,False,'Georg','FRITZ','M',('12 SEP 1804',WB),('21 JUL 1805',WB),'','SF4179 SF4104 SF4103',''),
 (965446,964133,False,'Anna Maria','FRITZ','F',('8 MAY 1806',WB),('10 MAR 1809',WB),'','SF4180 SF4104 SF4103',''),
 (965447,None,False,'Johann Georg','SCHMIDT','M',('11 JAN 1763','Lisdorf (Sarre)'),('27 MAY 1836',WB),'','SF4181 SF4103',''),
 (965448,964140,False,'Nikolaus','SCHMIDT','M',('25 FEB 1810',WB),('5 SEP 1810',WB),'','SF4182 SF4181 SF4103',''),
 (965449,964140,False,'Johann','SCHMITT','M',('20 MAY 1812',WB),None,'','SF4183 SF4181 SF4103','Son nom est écrit Schmitt, celui de son père Schmidt. Il épouse Anna Maria Kiener à Lisdorf le 24 novembre 1835.'),
])
unions.extend([
 (964105,965237,965302,'21 APR 1761','','SF3797 SF3927 SFW2'),
 (964106,965303,965304,'21 OCT 1788',WA,'SF3902 SF3903 SFW2'),
 (964107,965305,965306,'5 FEB 1832',WA,'SF3900 SF3904 SFW2'),
 (964108,965307,965308,'30 MAR 1872','Ludweiler (Sarre)','SF3901 SF3916 SFW1 SFW3'),
 (964109,965334,965333,'21 OCT 1793',WA,'SF3942 SF3937'),
 (964110,965309,965353,'26 AUG 1899',WA,'SF3917 SF3962'),
 (964111,965326,965354,'27 JUL 1818',WA,'SF3930 SF3963'),
 (964112,965363,965336,'6 MAR 1798',WA,'SF3974 SF3945'),
 (964113,965337,965364,'31 MAY 1814',WA,'SF3946 SF3975'),
 (964114,965337,965365,'17 OCT 1815',WA,'SF3946 SF3976'),
 (964115,965366,965339,'31 MAY 1814',WA,'SF3977 SF3948'),
 (964116,965341,965367,'14 NOV 1816',WA,'SF3950 SF3978'),
 (964117,965368,965342,'26 JAN 1816',WA,'SF3979 SF3951'),
 (964118,965369,965343,'18 FEB 1830',WA,'SF3980 SF3952'),
 (964119,965344,965370,'28 JAN 1832',WA,'SF3953 SF3981'),
 (964120,965345,965371,'30 OCT 1829',WA,'SF3954 SF3982'),
 (964121,965372,965346,'30 JAN 1831','','SF3983 SF3955'),
 (964122,965347,965373,'15 OCT 1836',WA,'SF3956 SF3984'),
 (964123,965374,965348,'21 MAY 1839',WA,'SF3985 SF3957'),
 (964124,965350,965375,'1842',WB,'SF3959 SF3986'),
 (964125,965376,965352,'30 DEC 1839',WA,'SF3987 SF3961'),
 (964126,965383,965356,'15 FEB 1820',WA,'SF4069 SF3966'),
 (964127,965384,965357,'12 JAN 1819',WA,'SF4070 SF3967'),
 (964128,965385,965358,'24 JUN 1821',WA,'SF4071 SF3968'),
 (964129,965386,965359,'12 JAN 1826',WA,'SF4072 SF3969'),
 (964130,965387,965320,'7 FEB 1857',WB,'SF4073 SF3906'),
 (964131,965322,965388,'10 MAR 1866',HO,'SF3908 SF4074'),
 (964132,965406,965407,'23 JAN 1796',WA,'SF4102 SF4103'),
 (964133,965408,965407,'30 JAN 1800',WA,'SF4104 SF4103'),
 (964134,965396,965378,'10 NOV 1858','','SF4092 SF4064'),
 (964135,965398,965380,'23 NOV 1864',WA,'SF4094 SF4066'),
 (964136,965390,965412,'18 AUG 1888',WA,'SF4084 SF4146'),
 (964137,965391,965419,'22 AUG 1891',WA,'SF4087 SF4153'),
 (964138,965425,965392,'5 OCT 1886',VO,'SF4159 SF4088'),
 (964139,965395,965442,'7 JAN 1899',WA,'SF4091 SF4176'),
 (964140,965447,965407,'12 FEB 1809',WA,'SF4181 SF4103'),
])


# Donnelay et Juvelize. Les fratries proposées sont distinguées des filiations
# lisibles dans les actes de naissance de Moselle ou les mariages parisiens.
people.extend([
 (965450, 28, True, 'Hippolyte', 'CROUVOISIER', 'M', ('2 FEB 1858', 'Bourdonnay'), ('19 FEB 1930', 'Donnelay'), '', 'CJC1 GHC40 APC21 FTD4 FTD2 GLZ1 GLZ4', 'La naissance proposée précède le mariage des parents. Vérifier la filiation et une éventuelle légitimation en 1860. En 1926, la troisième liste des souscriptions de Donnelay mentionne un Hippolyte Crouvoisier pour 50 francs. L’acte de décès de Jules en 1943 situe la mort de son père à Dieuze. L’arbre propose Donnelay. Le lieu reste incertain.'),
 (965451,None,False,'Marie-Christine','PORGERONT','F',('3 AUG 1860', 'Ley'),None,'','GHC40 GHC40_36',''),
 (965452,964141,True,'Marie-Victorine','CROUVOISIER','F',('25 FEB 1888', 'Ley'),None,'','GHC40 GHC40_38','Le relevé signale un mariage avec Henri Pierron le 27 janvier 1913 à Donnelay.'),
 (965453,964141,True,'Jules Joseph','CROUVOISIER','M',('11 MAR 1890', 'Donnelay'),('21 FEB 1943', 'Glatz (Silésie)'),'Ancien douanier','GHC40 GHC40_39 APC19 APC20 KTC3 KTC11 KTC12 KTC13 KTC14 GLZ1 GLZ2 GLZ3 GLZ4 GLZ5 EVD1 EVD2 JCR5 EVD3 EVD4 EVD5 LIH1 LIH2 LIH3 LIH4','À Glatz, l’acte n° 87 donne Julius Joseph, ancien douanier, fils de Hipolit et de Maria née Porejeron. Le SHD et le filtre du relevé de mariage orientent vers Donnelay pour sa naissance, contre Diedenhofen/Metz dans l’acte allemand. Il mentionne le mariage avec Madeleine Schwartz à Zoufftgen en novembre 1920, n° 6. Les deux époux sont domiciliés à Wallisfurth. Jules meurt à onze heures à l’hôpital Scheibe de Glatz. Dossier de Caen AC 21 P 439 648. Le retour du corps à Thionville est annoncé en septembre 1951. La médaille de 1928 est une attribution probable. Le 11 octobre 1940, le Journal officiel publie une pension avec effet au 16 mars 1938 au nom de Jules Joseph Crouvoisier, préposé des douanes. Les deux prénoms et la profession concordent. Vérifier la naissance sur le dossier de pension. La liste du 16 juin 1928 donne pour J.-J. Crouvoisier le recrutement de Sarrebourg et le grade de soldat de réserve dans l’artillerie. La section de Thionville annonce la remise de la médaille à un J. Crouvoisier pour le 14 juillet. Les initiales seules ne suffisent pas à établir qu’il s’agit de Jules Joseph. Le réserviste Julius Grouvoisier de Donnelay porté prisonnier à Lihons en octobre 1914 pourrait être Jules Joseph. La liste ne donne ni âge ni filiation. Comparer les deux candidats de 1890 et 1894 avant attribution.'),
 (965454, 28, True, 'Louis', 'CROUVOISIER', 'M', ('26 JUL 1860', 'Donnelay'), None, 'Journalier', 'CJC1 CJ3 GHC41 CJ2 FTD2', 'À Juvelize, le 21 janvier 1896, le mariage de Jean-Baptiste et Marie-Félicie a pour témoin Ludwig Crouvoisier, journalier de 35 ans à Donnelay. Il signe Louis. L’âge, le métier et le village concordent avec ce frère proposé par hthomas. Le registre ne précise pas la parenté.'),
 (965455,None,False,'Marie Louise','CHAMANT','F',('8 DEC 1864', 'Donnelay'),None,'','GHC41 GHC41_36',''),
 (965456,964142,True,'Joseph Émile','CROUVOISIER','M',('12 FEB 1888', 'Donnelay'),('14 FEB 1888', 'Donnelay'),'','GHC41 GHC41_37',''),
 (965457,964142,True,'Louise Florestine','CROUVOISIER','F',('4 NOV 1889', 'Donnelay'),None,'','GHC41 GHC41_39',''),
 (965458,964142,True,'Jean-Baptiste Émile','CROUVOISIER','M',('21 SEP 1890', 'Donnelay'),None,'','GHC41 GHC41_40',''),
 (965459,964142,True,'André Jules','CROUVOISIER','M',('4 MAY 1894', 'Donnelay'),('28 JAN 1974', 'Saint-Dizier'),'Retraité des Douanes','GHC41 CF4 GHC41_41 CIN1974 LIH1 LIH2 LIH3 LIH5 STD1 CJF1 CJF2 DJB1 DJB2', 'Le décès n° 50, dressé le 29 janvier 1974, nomme ses parents Louis Crouvoisier et Marie Chamant. L’initiale A. du président de l’A. S. Falck en novembre 1937 est compatible avec son prénom. Il manque un document le situant à Falck. Le prénom Jules et la classe de 1914 justifient le contrôle de la vue 663 à Sarrebourg. Il n’avait que vingt ans lors des combats de Lihons. Un autre Jules de Donnelay avait vingt-quatre ans. La cote 1C-0031036/1, au nom de Jules Crouvoisier né le 4 mai 1894, le désigne très probablement. L’inventaire de 1938–1939 la classe avec le 7ᵉ bataillon de douaniers de Metz. La brigade reste à établir.'),
 (965460,964142,True,'Louis Nicolas','CROUVOISIER','M',('7 NOV 1901', 'Donnelay'),None,'','GHC41 GHC41_42 LIH8',' L’index de la classe 1921 à Sarrebourg indique un Louis. Vérifier son état civil à la vue 1162.'),
 (965461,964142,True,'Marie Louise Joséphine','CROUVOISIER','F',('15 MAY 1907', 'Donnelay'),('17 FEB 2008', 'Givors'),'','GHC41 CF4 GHC41_43 EG8 RHO7 RHO4','L’arbre indique Marie-Louise. À la même date et dans la même commune, le fichier des décès donne trois prénoms. Elle est morte à cent ans à Givors, acte n° 46. Le relevé de naissance de 1907 répond aux prénoms de Louis et de Marie et au nom Chamant. Le lieu de décès ne permet pas de dater son arrivée dans le Rhône.'),
 (965462, 28, True, 'François', 'CROUVOISIER', 'M', ('15 JAN 1862', 'Donnelay'), ('25 DEC 1933', 'Donnelay'), '', 'CJC1 GHC42 FTD2 CIV29P KJD4 KJD7 KJD11', ' Le relevé du mariage donne 1888 et la graphie Kissel. La date complète reste celle de l’arbre.'),
 (965463,974588,True,'Marie Louise','GISSEL','F',('1862','Leintrey (Meurthe-et-Moselle)'),None,'','CIV29P CIV29G GHC42 GHC42_36 KJD1 KJD2 KJD3 KJD4 KJD5 KJD6 KJD7 KJD8 KJD9 KJD10 KJD11 KJD12 KMC1 KMC2 KMC5 KMC8 LXR5 LXR2 LXR1 LXR4 LXR6 LXR9 LXR25', 'Au mariage de Paul Victor en 1928, puis à son décès en 1977, le nom de sa mère s’écrit Gissel. Les relevés donnent Kissel au mariage de François en 1888 et pour trois naissances à Donnelay. Les noms de Jean Michel Kissel et d’Adélaïde André reviennent à Leintrey et au mariage. Origine et filiation probables. Vérifier les originaux de 1862 et de 1888. Le relevé du décès ne suffit pas à en fixer la date. Joseph Alphonse, le mari de Marie Léonie Collard, pourrait être son frère. Rechercher la signature de leur père aux deux mariages. À Leintrey en 1872, la transcription donne Marie Louise Rissel, dix ans, entre Joséphine et Auguste dans la famille d’Adélaïde André. Les six âges concordent. Vérifier la première lettre du nom sur le registre.'),
 (965464,964143,True,'Marie-Adélaïde Victoire','CROUVOISIER','F',('28 MAR 1889', 'Donnelay'),None,'','GHC42 GHC42_38 KJD7 KJD8 KJD21', ' Le prénom usuel Sophie ne vient que d’un arbre. On ne peut identifier avec certitude la mère de Léa sur cette seule indication.'),
 (965465,964143,True,'Camille','CROUVOISIER','F',('12 AUG 1893', 'Donnelay'),None,'','GHC42 GHC42_39 KJD7 KJD9 KJD13 KJD14 KJD15', 'Le relevé lui attribue pour époux Émile Coiffier. Les relevés de la naissance de Fernand Firmin en 1914 appuient ce rapprochement. Date du mariage inconnue.'),
 (965466,964143,False,'Paul Victor','CROUVOISIER','M',('14 JUL 1899', 'Donnelay'),('10 MAR 1977', 'Vandœuvre-lès-Nancy'),'Retraité','CIV29P CIV29G GHC42 CF4 GHC42_40 CIN1977 JCR12 JCR13 LIH6 KJD7 KJD10', 'L’acte de décès n° 308 le dit fils de François Crouvoisier et de Marie Louise Gissel, époux d’Appoline Deprez et domicilié à Guéblange-lès-Dieuze. Mariage n° 4 dans ce village. Charles François, né en 1897, est son voisin de ligne dans le fichier de 1977. Candidat probable pour le tireur Paul Crouvoisier de Guéblange en juillet 1932. Son second prénom manque au classement provisoire. L’index des militaires de Sarrebourg signale un Paul pour la classe 1919, année correspondant à sa naissance. Vérifier la vue 682 avant de l’identifier. Le relevé de sa naissance ressort sous la graphie maternelle Kissel, ses actes de mariage et de décès donnent Gissel.'),
 (965949,None,False,'Appoline','DEPREZ','F',('12 OCT 1906','Guéblange-lès-Dieuze'),('22 MAR 1996','Dieuze'),'','CIN1996 CIV29G CIV29P CJA1 CJA2','Épouse de Paul Victor Crouvoisier. Un témoin du village la reconnaît parmi les onze élus d’avril 1953. Le journal donne le nom d’épouse et écrit le prénom Apolline. Identification très probable, à contrôler sur la liste électorale. Décès n° 21. À distinguer d’Apolline Léa née Crouvoisier à Juvelize en 1914.'),
 (965467, 28, True, 'Victor', 'CROUVOISIER', 'M', ('29 SEP 1863', 'Donnelay'), ('7 AUG 1950', 'Juvelize'), 'Journalier en 1900, ouvrier de saline en 1921, journalier en 1925', 'APC1 APC2 APC3 APC10 APC11 DGC48 CJC1 CJC2 CJC3 CJC4 CJC5 GHCV APC13 APC14 APC15 APC16 APC28 APC29 FTD2 VPT12 CIV29V LEA40', 'Au mariage d’Apolline Léa en avril 1940, il est retraité à Juvelize. Le mariage n° 1 du 29 octobre 1895 avec Appoline Demange précède de moins de trois mois celui de Jean-Baptiste et de Marie-Félicie. En 1921, il consent au mariage de sa fille Marie par acte authentique. En 1925, sa signature figure au mariage d’Eugénie à Paris. Son lien de frère avec Jean-Baptiste et son jour de naissance, identique à deux ans près, restent à vérifier.'),
 (965468,None,False,'Appoline','DEMANGE','F',('28 DEC 1871', 'Juvelize'),('14 AUG 1943', 'Muret (Haute-Garonne)'),'Ménagère en 1921, journalière en 1925','APC1 APC2 APC3 APC10 APC11 DGC49 CJC2 CJC3 CJC4 CJC5 GHC36 APC28 APC29 CIV29V LEA40','Elle signe Appoline à son mariage. Les actes parisiens des filles emploient Apolline. Lors du mariage d’Eugénie, elle signe de son nom de naissance, Demange. Deux relevés situent son décès à Muret après l’expulsion des familles de Juvelize. L’acte reste à vérifier.'),
 (965469,964144,False,'Marie','CROUVOISIER','F',('29 APR 1896', 'Juvelize'),('28 FEB 1981', 'Clamart'),'Ménagère en 1921, boulangère en 1937','APC1 GEN36 GEN37M DGC38 CJC4 CJC6 CF4 GHC38','Le 2 mai 1896, Victor déclare la naissance de Marie, fille d’Appoline Demange. À 25 ans, elle épouse Léon Joseph Genin, pâtissier, le 9 juillet 1921 à 11 h 15 dans le XIVᵉ arrondissement. La mention du Xᵉ dans un arbre est une erreur. Ses parents ont consenti par acte authentique. Marie, Léon et les deux témoins, un cuisinier décoré et Marius Genin, voyageur, indiquent tous le 20, rue Bénard. En 1937, le mariage de leur fille les dit boulangers, domiciliés au 148, avenue Jean-Jaurès. Décès n° 180.'),
 (965470,964155,False,'Léon Joseph','GENIN','M',('29 SEP 1893', 'Culoz (Ain)'),('10 SEP 1953', ''),'Pâtissier en 1921, boulanger en 1936 et 1937','APC1 APC2 GEN36 GEN37M LEA40 GHC38 GHC38_36 GCE1 GCE2 GCE3 GCE4', 'Fils de Joseph François Genin, charron, et de Marie Rey, ménagère. Le 9 mai 1925, un Léon Genin, pâtissier à Malakoff, est témoin au mariage de sa belle-sœur Constance. Le rapprochement est probable. En 1936, le recensement retrouve Léon, né dans l’Ain en 1893, boulanger dans le XIXᵉ arrondissement de Paris. En 1940, Léon Genin, boulanger à la même adresse, est témoin au mariage de sa belle-sœur Apolline Léa. À Ceyzérieu, où ses parents habitent encore en 1921, un Léon de sept ans figure en 1901 juste sous Marius, dix ans. Ce frère probable pourrait être le témoin de son mariage.'),
 (965471,964145,False,'Marie Amélie','GENIN','F',('18 JAN 1915', 'Juvelize'),('18 APR 2003', 'Dreux'),'Vendeuse en 1936, boulangère en 1937','GEN37M GEN36 GEN37X EG10 APC6 APC12 GHC38 GHC38_36 GHC38_37','Le fichier des décès confirme sa naissance à Juvelize et son décès à Dreux, n° 245. En 1936, elle figure très probablement chez ses parents comme vendeuse, sous les prénoms Marie Émilie. Le domicile, le couple parental, l’année et le département de naissance concordent. Le mariage n° 343 du 1ᵉʳ avril 1937 à Paris XIXᵉ confirme sa filiation et son mariage avec André Paul Émile Graffard. Marie Amélie signe Marie Genin. Elle et ses parents, tous trois dans la boulangerie, résident au 148, avenue Jean-Jaurès. Le XIVᵉ est l’arrondissement du mariage de ses parents en 1921.'),
 (965472,964144,False,'Constance','CROUVOISIER','F',('12 APR 1900', 'Juvelize'),('13 APR 1973', 'Houdan (Yvelines)'),'Domestique à Paris en 1925','APC2 APC4 DGC58 CJC5 CJC6 CF4 PCH3 PCH6 PCH2','Victor déclare le 13 avril 1900 que son épouse Appoline Demange a donné naissance à Constance la veille. À 25 ans, Constance réside rue du Vieux-Colombier. Son mariage suit celui d’Eugénie de cinq minutes. En marge, le jugement de divorce du tribunal civil de la Seine en juin 1936 est suivi de sa transcription le 4 février 1937. Elle meurt le lendemain de ses 73 ans, acte n° 31. En 1926, à Paris, passage Dareau, elle figure sous le nom de Chambourg. On lit 00 et Moselle. Le domicile de François est ensuite enregistré à Montrouge en janvier 1927, à la même adresse que celle des Pougetoux en 1926.'),
 (965473,964144,False,'Victor Marie Stanislas','CROUVOISIER','M',('10 MAR 1904','Juvelize'),('15 JUN 1983','Vandœuvre-lès-Nancy'),'Ouvrier de saline en 1933 selon Dominique Graffard','CIV29V DGC50 CJ9 CF4 GHC39 APC13 APC14 APC15 APC16 VPT12','Le décès n° 726 nomme ses parents Victor Crouvoisier et Appoline Demange, ainsi que son épouse Berthe Marie Léonard. La naissance du 10 mars 1904 concorde avec le n° 2 de Juvelize. Les dates du 10 avril 1904 et du 10 mai 1905 proposées par les arbres sont écartées. Il vivait à Donnelay.'),
 (965474,None,False,'Berthe Marie','LÉONARD','F',('1904', 'Donnelay'),None,'','CIV29V GHC39 GHC39_36','Le décès de Victor n° 726 la nomme Berthe Marie Léonard. Autre graphie du relevé, Léonnard.'),
 (965475, 28, True, 'Émile', 'CROUVOISIER', 'M', ('11 JUN 1869', 'Donnelay'), None, '', 'CJC1 GHC44 FTD2 DNE3 DNE4 RHO1 RHO11 RHO12', ' Charles, décédé dans le Rhône en 1977, a bien un père nommé Émile. Le nom de la mère ne concorde pas exactement. Le rattachement de Charles passe par l’identité encore proposée avec Paul François.'),
 (965476,None,False,'Anne-Marie Adèle','NICLAUS','F',('26 JUL 1873', 'Donnelay'),None,'','GHC44 GHC44_36 DNE3 DNE4 RHO1 RHO12','Autre graphie du relevé, Niclas. Le décès de Charles fait apparaître Maria Nicolas. La différence de prénoms et de nom reste à expliquer avant de conclure.'),
 (965477,964147,True,'Paul François','CROUVOISIER','M',('20 SEP 1897', 'Donnelay'),None,'','GHC44 GHC44_37 DNE3 DNE4 CIN1977 CIN1982 DNE5 CIN2022 DNE6 RHO1 RHO2 RHO3 RHO9 RHO10 RHO11 RHO12','L’arbre propose un mariage le 10 septembre 1919 à Donnelay avec Anne Claire Romac. Le relevé du mariage répond au prénom Paul. Pourtant, à la même date de naissance et dans le même village, l’Insee donne Charles François. Il meurt à Saint-Laurent-de-Chamousset en 1977, Anne Claire en 1982 et Claire Mathilde Crouvoisier en 2022. Cette concordance rend probable un seul homme sous deux prénoms. Le décès n° 8 nomme le père Émile mais donne Maria Nicolas pour la mère. Les trois actes de décès rapprochent le couple et sa fille sous le prénom Charles pour le père. En 1919 le relevé du mariage donne Paul. La naissance de 1897 et ses mentions marginales doivent départager les prénoms.'),
 (965478,964147,True,'Émile Paul','CROUVOISIER','M',('4 AUG 1904', 'Donnelay'),('3 FEB 1990', 'Donnelay'),'','GHC44 CF4 GHC44_38','Décès n° 1.'),
 (965479,28,True,'Marie-Clémentine','CROUVOISIER','F',('11 APR 1875','Donnelay'),('24 OCT 1961','Vic-sur-Seille'),'','CJC1 GHC45 FTD3 MRC1 MRC2 MRC3 MRC5 JCR3','Probablement la Marie Crouvoisier de Haraucourt-sur-Seille, veuve de Louis Mercy, citée en février 1936 pour la médaille de bronze de la Famille française. Six enfants selon les deux journaux. Le prénom Clémentine ne figure pas dans le palmarès. Le Journal officiel confirme le bronze, le veuvage, le lieu et les six enfants sous le seul prénom Marie.'),
 (965480,None,False,'Louis','MERCY','M',('25 MAR 1876','Haraucourt-sur-Seille'),None,'','GHC45 GHC45_36 MRC1 MRC2 MRC3','Probablement le Louis Mercy dont la veuve est citée en février 1936 à Haraucourt. Son décès reste à retrouver.'),
 (965481,964148,True,'Marguerite','MERCY','F',('6 DEC 1903','Haraucourt-sur-Seille'),('22 JUN 1984','Château-Salins'),'','GHC45 GHC45_37 CIN1984 MRC4 MRC6','Le fichier Insee donne le 6 décembre et Château-Salins, décès n° 35. L’arbre donne le 8 décembre et Vic-sur-Seille. Le nom, le village de naissance et le jour du décès concordent. Vérifier la filiation et le mariage proposé avec Paul dit Léon Clasquin.'),
 (965482,964144,False,'Eugénie','CROUVOISIER','F',('19 MAY 1901', 'Juvelize'),('20 APR 1974', 'Paris 14ᵉ'),'Domestique en 1925, concierge en 1931','APC2 APC3 APC7 CF4 DGC55 POU31 POU36 POU96 POU97 POU98 POU99 POU100 PCH1 PCH2','Née à Juvelize, acte n° 2, elle travaille à Paris et réside rue de Rennes. Victor et Apolline, journaliers à Juvelize, signent à son mariage. En 1931, Eugénie est concierge au 43, rue de la Tombe-Issoire. En 1936, le couple y réside encore. La case de sa profession est vide. L’acte de décès n° 1504 la dit épouse de Michel Pougetoux. Elle résidait à Fontenay-aux-Roses et meurt à Paris à 12 h 20. En 1926, à Montrouge, la liste donne à Eugénie une naissance en Corrèze en 1902. Son acte de naissance, son mariage et deux recensements parisiens concordent pour la Moselle en 1901. Leur fils Jean est présent sur les trois listes. Sa naissance à Paris en 1926 pourrait être celle de Jean Raymond le 3 mars. Vérifier les parents dans l’acte du VIᵉ. L’adresse du ménage à Montrouge figure sur la fiche de Michel dès 1923. En janvier 1927, le même numéro apparaît dans le dossier du mari de sa sœur Constance.'),
 (965483,964156,False,'Michel','POUGETOUX','M',('16 MAR 1898', 'Saint-Exupéry-les-Roches (Corrèze)'),('28 AUG 1978', 'Clamart'),'Employé d’autobus en 1925, machiniste en 1926','APC2 APC3 APC5 DGC55_37 POU31 POU36 GEN37M POU96 POU97 PCH1 PCH2 PCH5','Il vit à Montrouge à son mariage. En 1931 et en 1936, il habite avec Eugénie au 43, rue de la Tombe-Issoire à Paris. Même nom, même adresse et même secteur d’activité pour le témoin de Marie Amélie, sa nièce par alliance, en 1937. Identification très probable. Ses parents, Jean Baptiste Pougetoux et Marie Coudert, sont cultivateurs à Saint-Exupéry. L’acte de mariage et le fichier des décès donnent le seul prénom Michel et le 16 mars 1898. Décès n° 707. Machiniste à Montrouge en 1926, au 30 avenue de la République. Pour lire le foyer entier, il faut tourner la page. Eugénie et Jean, leur fils né en 1926, occupent les deux lignes suivantes. Tulle, classe 1918, matricule 1562. La fiche de cet ancien cultivateur devenu receveur indique le 30, avenue de la République à Montrouge le 13 septembre 1923, puis le 43, rue de la Tombe-Issoire à Paris le 27 septembre 1926. Il rejoint son corps le 29 août 1939.'),
 (965484,964157,False,'François','CHAMBOURG','M',('12 FEB 1901', 'Chamboulive (Corrèze)'),('27 APR 1973', 'Paris 14ᵉ'),'Employé de tramways en 1925, forain en 1973','APC2 APC4 PCH1 PCH2 PCH3 PCH4 PCH5','Fils de Pierre Chambourg et de Catherine Colin, cultivateurs à Seilhac en 1925. Le 27 avril 1973 à 14 h, François meurt à Paris, quatorze jours après son ancienne épouse Constance. L’acte de décès n° 1798 le dit divorcé. Tulle, classe 1921, matricule 600. Receveur de la STCRP. En 1926, la mention 01 désigne son année de naissance. Les 61 ans de l’index sont une erreur de lecture. En janvier 1927, le 30, avenue de la République à Montrouge figure sur sa fiche. Il rejoint son corps le 2 septembre 1939.'),
 (965485,964144,False,'Marie Lucie','CROUVOISIER','F',('24 NOV 1906','Juvelize'),('28 SEP 1963','Paris 14ᵉ'),'Sans profession en 1963','APD27 APD28 CJ9 DGC56 DGC48','Son acte de décès la dit fille de Victor Crouvoisier et d’Apolline Demange, épouse de Pierre Martinie, domiciliée à Verrières-le-Buisson. La table indique le 20 septembre. L’acte n° 4188 donne le 28 septembre à 16 h 30. L’arbre de Dominique Graffard attribue à Lucie un fils prénommé Lucien. Cette maternité reste à vérifier.'),
 (965486,964151,True,'Lucien','CROUVOISIER','M',('16 MAR 1926', 'Juvelize'),('15 FEB 1952', 'Kampot (Cambodge)'),'Garde à la 1ʳᵉ légion de marche de la garde républicaine','APC8 APC9 DGC56 DGC56_39 APC17 APC18 TSC21 TSC25', 'La légende de la photo de classe de 1937 à Juvelize situe un Lucien Crouvoisier au rang du haut, septième en comptant l’instituteur. Lucien aurait alors onze ans. Le service historique de la Défense donne le matricule 2871 et la mention « Mort pour la France ». Il meurt à l’hôpital de Kampot des suites de ses blessures. Le nom de sa mère provient de l’arbre de Dominique Graffard. Le mémorial des gendarmes signale trois décorations à titre posthume. Le dossier de Résistance GR 16 P 151739, au nom de Lucien Crouvoisier, n’indique dans l’index ni date ni commune de naissance. Aucune attribution au garde de Juvelize.'),
 (965487,964144,False,'Apolline Léa','CROUVOISIER','F',('9 JUL 1914','Juvelize'),('3 FEB 2000','Mallemort (Bouches-du-Rhône)'),'Boulangère en 1940, très probablement vendeuse en 1936','LEA40 GEN36 GEN37M APC1 PPI00 CF4 DGC52 DGC48','Le 23 avril 1940, le mariage n° 522 nomme ses parents Victor Crouvoisier et Apolline Demange, domiciliés à Juvelize. Elle épouse Livier Courteau. Elle réside au 148, avenue Jean-Jaurès, tout comme le témoin Léon Genin, son beau-frère. La vendeuse du même foyer en 1936, Léa, est née en Moselle en 1914. Sa nièce Marie Amélie a 193 jours de moins. Décès n° 4, vingt-trois jours avant celui de Livier. À distinguer d’Appoline Deprez, épouse de Paul Victor.'),
 (972010,972011,False,'Livier','COURTEAU','M',('23 FEB 1912','Marsal (Moselle)'),('26 FEB 2000','Mallemort (Bouches-du-Rhône)'),'Maréchal des logis aux armées en 1940','LEA40 LIV16 PPI00','Domicilié à Viterne, il se marie à Paris avec l’autorisation du conseil d’administration de son régiment. Le dossier GR 16 P 147743 porte son prénom, sa date et son lieu de naissance. L’inventaire indique une homologation au titre des Forces françaises de l’intérieur. Formation et période à vérifier. Décès n° 10.'),
 (972011,None,False,'Jules','COURTEAU','M',None,('BEF 23 APR 1940',''),'','LEA40','Père de Livier, décédé au moment du mariage de son fils.'),
 (972012,None,False,'Marie','MARC','F',None,('BEF 23 APR 1940',''),'','LEA40','Mère de Livier, décédée au moment du mariage de son fils.'),
 (965488,964144,True,'Magdeleine','CROUVOISIER','F',None,None,'','DGC53 DGC48 CJ9','L’arbre de Dominique Graffard cite Magdeleine. À Juvelize, une Victoire Magdalena naît le 7 septembre 1910, acte n° 4. La correspondance reste à vérifier avant toute attribution.'),
 (965489,None,False,'Bernadette','WEBER','F',None,None,'','CF5','L’avis de la famille la nomme comme épouse de Bernard. La notice publiée par Le Républicain lorrain précise son nom de naissance.'),
 (965490,964153,False,'Linda','','F',None,None,'','CF5','Fille de Bernard Crouvoisier, citée avec sa sœur Corinne dans l’avis de mai 2025. Son nom de naissance et le nom de sa mère ne sont pas précisés.'),
 (965491,964153,False,'Corinne','','F',None,None,'','CF5','L’avis de Bernard la cite comme sa fille, aux côtés de Pasquale Pinelli, son gendre. Son nom de naissance et le nom de sa mère ne sont pas précisés.'),
 (965492,None,False,'Pasquale','PINELLI','M',None,None,'','CF5','Nommé avec Corinne dans l’avis familial de mai 2025, en qualité de gendre de Bernard.'),
 (965493,None,False,'Joseph François','GENIN','M',None,None,'Charron','APC1 GCE1 GCE2 GCE3 GCE4 GCE5', 'Avec son épouse Marie Rey, il réside à Ceyzérieu dans l’Ain. Il consent au mariage de leur fils Léon par acte authentique. En 1901 on trouve à Ceyzérieu un charron de ce nom, prénommé Joseph, avec Marie Rey, Marius et Léon. Les transcriptions de son lieu de naissance divergent.'),
 (965494,None,False,'Marie','REY','F',None,None,'Ménagère','APC1 GCE1 GCE2 GCE3 GCE4 GCE6', 'Le 9 juillet 1921, elle est présente à Paris pour le mariage de son fils Léon Joseph Genin et de Marie Crouvoisier. La transcription de Ceyzérieu donne 33 ans à Marie Rey en 1901. Elle précède deux garçons inscrits comme fils, Marius et Léon.'),
 (965495,None,False,'Jean Baptiste','POUGETOUX','M',None,None,'Cultivateur','APC2','L’acte de mariage de Michel le situe à Saint-Exupéry en Corrèze avec Marie Coudert.'),
 (965496,None,False,'Marie','COUDERT','F',None,None,'Cultivatrice','APC2','Avec son mari Jean Baptiste Pougetoux, elle réside à Saint-Exupéry en Corrèze au mariage de son fils Michel.'),
 (965497,None,False,'Pierre','CHAMBOURG','M',None,None,'Cultivateur','APC2','Il réside à Seilhac en Corrèze et donne son consentement au mariage de François par acte authentique.'),
 (965498,None,False,'Catherine','COLIN','F',None,None,'Cultivatrice','APC2','Avec son mari Pierre Chambourg, elle réside à Seilhac en Corrèze en mai 1925.'),
])
unions.extend([
 (964141, 965450, 965451, '17 JAN 1888', 'Ley', 'GHC40 GHC40_36'),
 (964142, 965454, 965455, '8 NOV 1887', 'Donnelay', 'GHC41 GHC41_36'),
 (964312,965466,965949,'27 JUL 1928','Guéblange-lès-Dieuze','CIV29G'),
 (964143, 965462, 965463, '6 NOV 1888', 'Donnelay', 'GHC42 GHC42_36 KJD4 KJD5 KJD6 KJD7'),
 (964144, 965467, 965468, '29 OCT 1895', 'Juvelize', 'CJC2 CJC3 GHCV GHC36'),
 (964145, 965470, 965469, '9 JUL 1921', 'Paris 14ᵉ', 'APC1 DGC38 CJC4 GHC38 GHC38_36 GEN37M'),
 (964146, 965473, 965474, '24 APR 1933', 'Donnelay', 'GHC39 GHC39_36'),
 (964147, 965475, 965476, '19 FEB 1895', 'Ley', 'GHC44 GHC44_36'),
 (964148, 965480, 965479, '8 NOV 1898', 'Donnelay', 'GHC45 GHC45_36 MRC3'),
 (964149, 965483, 965482, '9 MAY 1925', 'Paris 6ᵉ', 'APC2 APC3'),
 (964150, 965484, 965472, '9 MAY 1925', 'Paris 6ᵉ', 'APC2 APC4'),
 (964151,None,965485,None,None,'DGC56 DGC56_39'),
 (964152,960053,965489,None,None,'CF5'),
 (964153,960053,None,None,None,'CF5'),
 (964154,965492,965491,None,None,'CF5'),
 (964155,965493,965494,None,None,'APC1'),
 (964156,965495,965496,None,None,'APC2'),
 (964157,965497,965498,None,None,'APC2')
])

people.extend([
 (965499,None,False,'Pierre','MARTINIE','M',None,None,'','APD27','L’acte de décès de Marie Lucie Crouvoisier, dressé à Paris le 1ᵉʳ octobre 1963, nomme Pierre Martinie comme son époux.'),
 (965500,964159,True,'André Marcel','CROUVOISIER','M',('8 OCT 1939','Thionville'),('24 JUN 2006','Basse-Ham'),'','APD29 APD30 APD31 CF4','Le Messin et Le Lorrain publient en octobre 1939 la naissance à Thionville du fils de Jules Joseph, retraité rue Stoll. L’index national donne la date de naissance et le décès à Basse-Ham, acte n° 15. Il reste à établir par l’acte de naissance que son père est bien le Jules Joseph né à Donnelay en 1890.')
])
unions.extend([
 (964158,965499,965485,None,None,'APD27'),
 (964159,965453,None,None,None,'APD29 APD30 APD31')
])

# Donnelay, Bezange-la-Petite et Toul. Lien à Germain et à Marguerite
# proposé d’après les arbres et les relevés. Les bans seuls ne datent pas une union.
people.extend([
 (965501, 56, True, 'Paul', 'CROUVOISIER', 'M', ('3 SEP 1835', 'Donnelay'), ('13 JAN 1873', 'Donnelay'), '', 'GTD8 GTD1 GTD2 FTD8 FTD9', 'Les relevés associatifs situent sa naissance en 1835. L’arbre hthomas lui attribue deux fils nés le même jour, Victor et Paul.'),
 (965502, None, False, 'Marie-Louise', 'VANIÈRE', 'F', ('28 SEP 1849', 'Réchicourt-la-Petite (Meurthe-et-Moselle)'), None, '', 'GTD9 GTD8 FTD9 TSC15 TSC10', 'Hthomas indique qu’après la mort de Paul en 1873, elle se remarie à Donnelay le 20 juin 1876 avec Adolphe Vamy. En 1921 à Toul une Marie Louise Vannière apparaît comme belle-mère dans le ménage de Marie Eugénie. La transcription donne 1841 et Toul, en désaccord avec l’arbre. Vérifier la feuille avant tout rapprochement.'),
 (965503, 56, True, 'Christine', 'CROUVOISIER', 'F', ('24 AUG 1837', 'Donnelay'), None, '', 'GTD20 GTD1 GTD2 FTD7 FTD11', 'Les relevés par Germain et Marguerite Mercy donnent Christine en 1837. L’arbre hthomas lui attribue deux filles, Catherine à Bourdonnay et Marie-Sidonie à Ley.'),
 (965504, None, False, 'Jean Baptiste', 'PIERRON', 'M', ('2 FEB 1842', 'Bourdonnay'), None, '', 'GTD21 GTD20 FTD11', 'Hthomas le dit fils de Jean Augustin Pierron et de Rosalie Décrion.'),
 (965505, 56, True, 'Jean-Pierre', 'CROUVOISIER', 'M', ('10 MAR 1840', 'Donnelay'), None, '', 'GTD3 GTD1 GTD2 FTD7 FTD10', 'Les relevés de son mariage citent un Jean Pierre né en 1840. La famille se retrouve à Bezange-la-Petite.'),
 (965506, None, False, 'Victoire', 'LAURENT', 'F', ('5 MAR 1839', 'Bezange-la-Petite'), None, '', 'GTD4 GTD3 FTD10', 'Hthomas la dit fille de Joseph Laurent et d’Anne Hanus.'),
 (965507, 56, True, 'Appoline Catherine', 'CROUVOISIER', 'F', ('29 FEB 1844', 'Donnelay'), ('18 OCT 1913', 'Foug (Meurthe-et-Moselle)'), 'Journalière selon Jean-Louis Strauss', 'GTD24 GTD1 GTD2 FTD7 VPT13 VPT14', 'Les relevés des naissances donnent l’année 1844. Hthomas et Jean-Louis Strauss précisent le 29 février. Strauss indique un second prénom, Catherine, et la situe à Foug à la fin de sa vie. Le décès reste à contrôler dans le registre.'),
 (965508, None, False, 'Dominique', 'PETITJEAN', 'M', ('8 OCT 1838', 'Guermange'), ('5 MAY 1901', 'Dieuze'), '', 'GTD25 GTD24', 'Le mariage de Mulcey et les dates proviennent de l’arbre hthomas, qui cite Jean-Louis Strauss.'),
 (965509, 964161, True, 'Catherine', 'PIERRON', 'F', ('25 FEB 1866', 'Bourdonnay'), ('2 APR 1866', 'Bourdonnay'), '', 'GTD22 GTD20 GTD21 FTD11', 'Une mention de décès et de naissance en 1866 apparaît parmi les relevés des enfants de Jean Baptiste Pierron et d’une Crouvoisier.'),
 (965510, 964161, True, 'Marie-Sidonie', 'PIERRON', 'F', ('20 SEP 1869', 'Ley'), None, '', 'GTD23 GTD20 GTD21 FTD11', 'Hthomas indique un mariage avec Joseph Léopold Romac et une fille Berthe née en 1900. L’acte reste à rechercher.'),
 (965511, 964162, True, 'Joseph', 'CROUVOISIER', 'M', ('3 AUG 1864', 'Bezange-la-Petite'), ('25 MAR 1865', 'Bezange-la-Petite'), '', 'GTD0 GTD3 GTD4 FTD10', 'Selon l’arbre hthomas, il meurt à Bezange-la-Petite à sept mois.'),
 (965512, 964162, True, 'Suzanne Marie Camille', 'CROUVOISIER', 'F', ('14 NOV 1865', 'Bezange-la-Petite'), None, '', 'GTD5 GTD3 GTD4 VPT15 VPT16 VPT17 VPT18 VPT19', 'Les trois prénoms figurent dans les relevés des naissances de ses enfants avec François Antoine. Leur mariage est donné à Dombasle-sur-Meurthe le 28 novembre 1885.'),
 (965513, 964162, True, 'Marie-Catherine Léontine', 'CROUVOISIER', 'F', ('5 AUG 1867', 'Bezange-la-Petite'), None, '', 'GTD6 GTD3 GTD4 FTD10', 'Un relevé de naissance sous ces trois prénoms et les noms de ses deux parents donne l’année 1867.'),
 (965514, 964162, True, 'Victoire', 'CROUVOISIER', 'F', ('1869', ''), None, '', 'GTD7 GTD3 GTD4 FTD10', 'Hthomas la donne mariée à Eugène Bouché à Dombasle-sur-Meurthe le 14 novembre 1894.'),
 (965515, 964160, True, 'Victor', 'CROUVOISIER', 'M', ('24 NOV 1870', 'Donnelay'), None, 'Jardinier à Lay-Saint-Christophe, probablement vigneron à Rosières en 1911', 'GTD10 GTD8 GTD9 FTD9 VPT2 VPT3 VPT4 TSC1 TSC2 TSC3 TSC4 LVC1 LVC2 LVC4 LVC5 LVC9 LVC10 LVC11 LVC12 LVC13 RSV5 RSV4 RSV2 RSV6 RSV7 RSV8 RSV9 RSV10 RSV18 RSV19', 'Le relevé de naissance sous les noms de Paul et de Vanière et l’index du mariage avec Louise Oberle donnent 1870. Le 24 novembre, également attribué à Paul, est la date proposée par l’arbre hthomas. La gémellité reste à vérifier dans les deux actes. En 1896, les noms de Victor et Paul, garçons jardiniers âgés de 25 ans, se suivent dans un ménage de Toul. L’âge commun renforce la piste des deux frères sans prouver leur gémellité. À Lay-Saint-Christophe, la transcription indique jardinier en 1901 et en 1906, avec l’hospice comme employeur. En 1911, le père de Pierre, Jeanne et Marie semble devenu vigneron chez Parisot à Rosières-aux-Salines. Distinguer le Victor de Dombasle, né en 1875. Pensionnaire probable de Jules Ber en 1921. Le jardinier de Rosières est transcrit Crouvoitier en 1931 puis Crouvoisier en 1936, aux côtés de Maria Ber. Une table des successions avec Marie Ber oriente vers un décès en 1938. Vérifier l’acte avant de retenir cette date.'),
 (965516, 974635, True, 'Louise', 'OBERLE', 'F', ('10 SEP 1879', 'Essey-lès-Nancy'), None, '', 'GTD11 GTD10 FTD12 LVC2 LVC5 LVC1 LVC3 LVC9 ESO1 ESO2 ESO3 ESO4 ESO5 ESO6 ESO11 ESO12 ESO13 ESO14 ESO15 ESO16 ESO17', 'L’arbre hthomas donne son mariage à Saint-Max. Les relevés d’état civil permettent de retrouver trois enfants du couple. À Lay-Saint-Christophe, la transcription du recensement de 1901 la donne âgée de vingt et un ans auprès de Victor et du petit Pierre. En 1906, on lit « Essey les Mancy » pour sa naissance en 1879. Vérifier Essey-lès-Nancy. Son absence du ménage transcrit à Rosières en 1911 ne dit rien du sort de Louise. En 1881, à Essey, une Louise de deux ans suit Joséphine, sept ans. La page précédente donne Joseph Oberlé, jardinier, et Catherine Wogel. Les relevés de naissance et de mariage concordent avec ces parents sous la graphie Vogel. Vérifier les actes. À Saint-Max en 1891, Louise, onze ans, suit sa sœur Joséphine. On la retrouve à seize ans en 1896. Le mot répété sur les trois lignes du foyer ne suffit pas à lui attribuer un métier.'),
 (965517, 964160, True, 'Paul', 'CROUVOISIER', 'M', ('24 NOV 1870', 'Donnelay'), None, 'Jardinier à Toul en 1898', 'GTD13 GTD8 GTD9 FTD9 FTD13 PTD4 FTD23 FTD24 VPT1 VPT5 VPT6 VPT7 TSC2 TSC1 TSC5 TSC6 TSC7 TSC8 TSC9', 'Le relevé de sa naissance indique 1870. Le 24 novembre, comme pour son frère Victor, vient de l’arbre hthomas. Le relevé du mariage avec Thiébaut permet de retrouver le nom de Vanière, sans préciser l’année de naissance de Paul. Les bans paraissent à Toul en janvier 1898. Son épouse est déjà veuve en mars 1924. À Toul, le recensement de 1901 désigne Paul comme jardinier patron avec sa femme Marie Eugénie Thiébaut, deux garçons et un jardinier domestique. Cinq ans auparavant, le garçon jardinier du même nom se trouvait juste après Victor.'),
 (965518, 964166, True, 'Marie Eugénie', 'THIÉBAUT', 'F', None, ('9 MAR 1924', 'Nancy'), 'Sans profession déclarée en 1898, maraîchère à Toul en 1924', 'GTD14 GTD13 PTD4 PTD5 PTD6 FTD13 FTD24 VPT5 VPT7 TSC6 TSC5 TSC10 TSC11 TSC12 TSC13 TSC14 TSC15', 'Son faire-part, paru à Nancy le 11 mars 1924, la nomme Eugénie et la dit maraîchère. La rubrique d’état civil précise Marie Eugénie, 48 ans, jardinière, veuve Crouvoisier, de Toul. Le service est annoncé pour le 13 mars à 11 h en l’église Saint-Evre de Toul. En 1901 la transcription la donne sans profession. En 1921 elle est jardinière en tête du ménage, avec quatre des enfants. Le millésime 1855 de cette transcription est incompatible avec les 25 ans du premier recensement et les 48 ans de 1924.'),
 (965519, 964164, True, 'Pierre Marie Joseph', 'CROUVOISIER', 'M', ('17 JUL 1900', 'Toul (Meurthe-et-Moselle)'), None, 'Ouvrier à Rosières-aux-Salines', 'GTD12 GTD10 GTD11 FTD12 VPT9 VPT10 VPT22 VPT24 LVC3 LVC6 LVC10 RSP10 RSP11 RSP1 RSP2 RSP3 RSP4 RSP5', 'Deux journaux de juillet 1900 annoncent sa naissance à Toul sous ses trois prénoms. On les retrouve dans le répertoire militaire de la classe 1920 à Nancy. Un acte de décès au seul prénom de Pierre est indexé à Paris. Son identité reste à établir. À Lay-Saint-Christophe, Pierre a huit mois en 1901. En 1906 puis en 1911 à Rosières-aux-Salines, la mention de Toul et de 1900 accompagne son prénom. Les relevés du mariage avec Georgette Julia Ber en 1922 retrouvent ses trois prénoms et répondent aux noms de Victor et Oberlé. À Rosières en 1931, Pierre est ouvrier. Son fils présumé, prénommé lui aussi Pierre, est né en 1925. Le décès de Besançon en 1978 concerne ce dernier.'),
 (965520, 964164, True, 'Jeanne Marie', 'CROUVOISIER', 'F', ('26 NOV 1901', 'Lay-Saint-Christophe (Meurthe-et-Moselle)'), ('6 AUG 1980', 'Albigny-sur-Saône (Rhône)'), '', 'FTD12 GTD10 GTD11 LVC7 LVC11 LVC4 LVC9 VS80 RSP12', 'Le fichier des décès donne Lay-Saint-Christophe et le 26 novembre 1901, puis Albigny-sur-Saône le 6 août 1980, acte n° 112. Les deux prénoms et l’année concordent avec le relevé de naissance sous les noms de Victor et Oberlé. L’acte reste à vérifier pour la filiation.'),
 (965521, 964164, True, 'Marie Louise Charlotte', 'CROUVOISIER', 'F', ('1903', 'Meurthe-et-Moselle'), None, '', 'FTD12 PTD12 GTD10 GTD11 LVC8 LVC12 LVC4 LVC9 RSP13 RSP8 RSP9 VS80', 'Le relevé de sa naissance apparaît sous le nom de Victor Crouvoisier et le patronyme maternel Oberle. Le 20 janvier 1924, le journal de Nancy publie les bans d’une jeune femme de ces trois prénoms, domiciliée à Rosières-aux-Salines, avec Nicolas Eugène Augustin Leloup, sapeur-pompier. Lieu de naissance probable au vu des deux transcriptions du ménage de Victor, « Lay st Julien » en 1906 puis « Lay s Chaitophe » en 1911. Chercher à Lay-Saint-Christophe, où résidait le couple en 1901 et en 1906. En 1931 à Nancy, Marie Louise, épouse de Nicolas Eugène Leloup, est née en 1903 à « Cay St Christophe » selon la transcription. La naissance de sa sœur probable Jeanne Marie renforce la lecture Lay-Saint-Christophe. Vérifier la naissance et le mariage.'),
 (965522, 964165, True, 'Georges Paul Benoît', 'CROUVOISIER', 'M', ('27 AUG 1899', 'Toul (Meurthe-et-Moselle)'), None, '', 'GTD15 GTD13 GTD14 FTD16 PTD4 PTD5 VPT8 VPT22 VPT23 TSC7 TSC5', 'La rubrique des naissances de Toul donne les trois prénoms Georges Paul Benoit en septembre 1899. L’index militaire de Toul pour la classe 1919 transcrit le troisième prénom « Benoist ». La graphie d’état civil reste à vérifier. L’avis de mars 1924 cite Georges en tête de la fratrie. Georges a dix-huit mois en 1901, suivi de René, quatre mois.'),
 (965523, 964165, True, 'René Armand', 'CROUVOISIER', 'M', ('17 NOV 1900', 'Toul (Meurthe-et-Moselle)'), ('3 DEC 1972', 'Chaumont (Haute-Marne)'), 'Télégraphiste à Nancy en 1925 et à Bar-le-Duc en 1931', 'GTD16 GTD13 GTD14 CF4 FTD13 FTD17 FTD18 PTD4 PTD8 PTD6 FTD21 VPT20 VPT22 VPT25 TSC8 TSC11 EG4 CXB1', 'La presse et les relevés donnent René Armand. Hthomas lit Arnaud et indique le 18 novembre. L’index national donne le 17 novembre pour René, né à Toul et mort à Chaumont, acte n° 345. Le rapprochement et le jour sont à vérifier. En avril 1925, ses bans avec Eugénie Hurel paraissent à Nancy. Le 17 novembre 1900 concorde avec l’âge de quatre mois au recensement de 1901 et avec la ligne 166 691 du fichier des décès de 1972. La transcription de 1921 donne 1906, à vérifier sur image. En 1931, René Armand est télégraphiste aux PTT à Bar-le-Duc. Le recenseur inscrit Toul et 1900 à côté de son nom.'),
 (965524, 964165, True, 'Marcel Louis', 'CROUVOISIER', 'M', ('29 FEB 1904', 'Toul (Meurthe-et-Moselle)'), None, 'Chauffeur d’automobile à Nancy en 1926', 'GTD17 GTD13 GTD14 FTD14 PTD4 PTD9 PTD11 TSC12 TSC16 TSC18 TSC19 TSC20 TSC21 TSC22 TSC23 TSC24', 'Ses bans de juin 1926 le disent chauffeur d’automobile, domicilié au 17 rue du Téméraire. Une annonce de 1925 à cette adresse mentionne déjà un conducteur d’automobile du même nom, sans prénom. Deux recensements à Nancy le donnent chauffeur. En 1931, Blanche est son épouse. Le dossier GR 16 P 151740 porte le prénom Marcel, Toul et le même 29 février 1904. Le répertoire indique deux homologations, RIF et DIR. Cette dernière rubrique réunit déportés et internés résistants. Le dossier est indispensable pour distinguer ces deux parcours.'),
 (965525, 964165, True, 'Georgette Marie Emélie', 'CROUVOISIER', 'F', ('13 MAY 1906', 'Toul (Meurthe-et-Moselle)'), ('13 JAN 1987', 'Lunéville'), 'Employée de commerce en 1926', 'GTD18 GTD13 GTD14 FTD13 PTD4 PTD10 CF4 FTD22 VPT11 TSC13 TSC17 TSC16', 'Les bans de juillet 1926 la disent employée de commerce, domiciliée à Toul et résidant à Nancy. Ils nomment André Sérier, menuisier à Toul. Le fichier des décès confirme le lieu et la date de naissance de Georgette, acte de décès n° 14. La transcription de 1921 donne bien une fille née en 1906 à Toul. Celle de 1926 place une Georgette de la même année juste après Marcel. Son lien avec lui y est douteux, à vérifier sur la feuille.'),
 (965526, 964165, True, 'Louis', 'CROUVOISIER', 'M', ('DEC 1907', 'Toul (Meurthe-et-Moselle)'), None, '', 'GTD19 FTD14 FTD15 PTD4 PTD5 PTD6 PTD7 TSC14 TSC20', 'L’état civil de Toul cite une naissance du 12 au 19 décembre 1907 au nom de Louis. Les faire-part de 1924 et 1926 le citent parmi les enfants. Un Léon né en 1907 sous les mêmes noms de parents apparaît aussi dans les relevés. Il faut le registre pour savoir si ce sont deux enfants ou deux lectures. En 1921 la transcription donne Louis, 1907, avec à la fois les indications homme et fille. En 1931 un Louis né à Toul est dit frère du chauffeur Marcel, menuisier chez Thirion, mais la lecture donne 1917. Ne pas lui attribuer ce métier sans vérifier les deux feuilles.'),
 (965527, None, False, 'Benoît', 'THIÉBAUT', 'M', None, None, '', 'PTD6 FTD24', 'Le relevé du mariage de Marie Eugénie sous les noms de Benoît et Richard concorde avec le faire-part de 1926, qui désigne sa mère sous le nom de veuve Benoît Thiébaut.'),
 (965528, None, False, 'Amélie', 'RICHARD', 'F', None, ('28 MAR 1926', 'Nancy'), '', 'PTD6 PTD4 FTD24', 'La rubrique d’état civil et le faire-part du même jour permettent de rapprocher Amélie Richard, veuve Thiébaut, 75 ans, et la veuve Benoît Thiébaut, née Richard, décédée à Nancy le 28 mars. Le 17 rue du Téméraire et les noms des enfants Crouvoisier relient les deux avis familiaux de 1924 et 1926.'),
 (965529, None, False, 'Eugénie Laurence Pauline', 'HUREL', 'F', ('19 DEC 1904', 'Toul (Meurthe-et-Moselle)'), ('6 MAY 1998', 'Châteauvillain (Haute-Marne)'), '', 'FTD21 FTD17 PTD8 ITD1 VPT20 CXB1', 'Les bans paraissent à Nancy le 24 avril 1925. La presse la dit domiciliée à Toul. Un relevé du mariage donne ses trois prénoms et l’année 1904. Le fichier des décès concorde, acte n° 7 à Châteauvillain. En 1931 à Bar-le-Duc, on lit Eugénie Laurence Hurel sur la ligne de l’épouse de René, entre le télégraphiste et Paulette Marie. Son année de naissance et le renvoi à Toul concordent.'),
 (965530, None, False, 'André', 'SÉRIER', 'M', ('1903', ''), None, 'Menuisier à Toul en 1926', 'FTD22 PTD10 ITD2', 'Ses bans avec Georgette Crouvoisier paraissent le 20 juillet 1926. Un André Sérier né le 9 mars 1903 à Peyrat-de-Bellac est mort à Badonviller le 25 mars 1984. Il faut vérifier son identité dans l’acte de mariage.'),
 (965591, None, False, 'François', 'ANTOINE', 'M', ('1861', 'Vieux-Moulin (Vosges)'), None, '', 'VPT15 VPT17 VPT18 VPT19', 'Le relevé du mariage donne 1861. Jean-Louis Strauss indique Vieux-Moulin, dans les Vosges, et nomme ses parents François Hydulphe Antoine et Marie Colin.'),
 (965592, 964194, True, 'Marguerite Marie Camille', 'ANTOINE', 'F', ('1886', 'Meurthe-et-Moselle'), None, '', 'VPT18 VPT16 VPT19', 'L’index des actes de Meurthe-et-Moselle et les relevés associatifs retrouvent cette naissance avec François Antoine et Suzanne Crouvoisier pour parents. Le jour et la commune restent à lire sur l’acte.'),
 (965593, 964194, True, 'Paul Victor', 'ANTOINE', 'M', ('1889', 'Meurthe-et-Moselle'), None, '', 'VPT18 VPT16 VPT19', 'L’index des actes de Meurthe-et-Moselle et les relevés associatifs retrouvent cette naissance avec François Antoine et Suzanne Crouvoisier pour parents. Le jour et la commune restent à lire sur l’acte.'),
 (965594, 964194, True, 'Léon', 'ANTOINE', 'M', ('1895', 'Meurthe-et-Moselle'), None, '', 'VPT18 VPT16 VPT19', 'L’index des actes de Meurthe-et-Moselle et les relevés associatifs retrouvent cette naissance avec François Antoine et Suzanne Crouvoisier pour parents. Le jour et la commune restent à lire sur l’acte.'),
 (965595, 964167, True, 'Paulette Marie Eugénie', 'CROUVOISIER', 'F', ('8 JUN 1926', 'Toul (Meurthe-et-Moselle)'), ('30 APR 2012', 'Chaumont (Haute-Marne)'), '', 'VPT21 CXB1 BRX5 CXB2', 'À Bar-le-Duc en 1931, le recenseur note Paulette Marie, née à Toul en 1926, fille du chef de ménage René Armand, juste après Eugénie Hurel. L’arbre de J. Strauss ajoute le prénom Eugénie. Le fichier des décès ne donne que Paulette. La naissance du 8 juin et le décès à Chaumont sont très probables, à confirmer sur les actes, notamment pour la filiation maternelle.'),
])
unions.extend([
 (964160, 965501, 965502, '25 APR 1870', 'Donnelay', 'GTD8 GTD9 FTD8'),
 (964161, 965504, 965503, '31 JAN 1865', 'Donnelay', 'GTD21 GTD20 FTD11'),
 (964162, 965505, 965506, '20 APR 1864', 'Bezange-la-Petite', 'GTD3 GTD4 FTD7'),
 (964163, 965508, 965507, '17 MAY 1870', 'Mulcey', 'GTD25 GTD24'),
 (964164, 965515, 965516, '5 AUG 1899', 'Saint-Max (Meurthe-et-Moselle)', 'GTD10 GTD11 FTD9 VPT3 VPT4'),
 (964165, 965517, 965518, '1898', 'Meurthe-et-Moselle', 'GTD13 GTD14 PTD4 FTD24 VPT5 VPT6 VPT7 TSC5 TSC6'),
 (964166, 965527, 965528, None, None, 'PTD6 FTD24'),
 (964167, 965523, 965529, '1925', 'Meurthe-et-Moselle', 'FTD17 FTD21 PTD8 PTD6 VPT20'),
 (964168, 965530, 965525, None, None, 'PTD10 FTD22'),
 (964194, 965591, 965512, '28 NOV 1885', 'Dombasle-sur-Meurthe (Meurthe-et-Moselle)', 'VPT15 VPT16 VPT17 VPT19'),
])

# Famille de Johann Rollar, époux de Maria Weis. Les numéros du livre
# de Thalexweiler sont cités dans les sources, hors numérotation Sosa.
people.extend([
 (965531, 964171, True, 'Johann', 'ROLLAR', 'M', ('16 SEP 1753', 'Kostenbach (Sarre)'), ('16 DEC 1824', 'Thalexweiler (Sarre)'), 'Cultivateur', 'TSR373 RSRT374', 'Roulard dans certaines mentions. Ses parents acquièrent une maison à Thalexweiler lorsqu’il a dix ans.'),
 (965532, 964173, True, 'Elisabeth', 'WAGNER', 'F', ('13 JUN 1767', 'Thalexweiler (Sarre)'), ('10 JAN 1840', 'Thalexweiler (Sarre)'), '', 'TSR373 RSRT374 TSR529', 'Le foyer 3029 la donne pour quatrième enfant du cultivateur Johann Wagner et d’Anna Maria Schweitzer.'),
 (965533, None, False, 'Peter Johann', 'BRUTSCHER', 'M', None, None, '', 'RSRT374', 'À Weiskirchen, le livre de Thalexweiler le nomme comme père d’Apollonia.'),
 (965534, None, False, 'Catharina', 'MUTH', 'F', None, None, '', 'RSRT374', 'Son nom apparaît au mariage de sa fille avec Nikolaus Rollar dans le livre de Thalexweiler.'),
 (965535, 964172, True, 'Theodor Dietrich', 'ROLLAR', 'M', ('ABT 1728', 'Wadrill (Sarre)'), ('27 AUG 1765', 'Thalexweiler (Sarre)'), 'Journalier à Kostenbach', 'TSR373', 'Le 25 février 1764, il achète pour 33 thalers une maison à Thalexweiler. Une seconde mention du 12 mars concerne les hypothèques. Le livre cite le notariat de Schaumburg, 21/124 et 12/111–114.'),
 (965536, None, False, 'Susanna', 'GIDEMS', 'F', ('ABT 1710', 'Oberlöstern (Sarre)'), ('29 SEP 1792', 'Thalexweiler (Sarre)'), '', 'TSR373', 'Le livre renvoie au foyer 1578 de Wadern pour son mariage. Ses dates de naissance et celles de son époux sont des estimations.'),
 (965537, None, False, 'Nikolaus', 'ROLLAR', 'M', None, None, '', 'TSR373', 'Le foyer 2150 ne donne pas le nom de la mère de Theodor Dietrich.'),
 (965538, 964174, True, 'Johann', 'WAGNER', 'M', ('12 JAN 1737', 'Thalexweiler (Sarre)'), ('27 MAR 1802', 'Thalexweiler (Sarre)'), 'Cultivateur', 'TSR529 TSR373', 'Un contrat du 30 juillet 1769 mentionne le couple, selon le livre de Thalexweiler qui renvoie au notariat de Schaumburg, 21/171–173.'),
 (965539, 964175, True, 'Anna Maria', 'SCHWEITZER', 'F', ('7 JUN 1737', 'Aschbach (Sarre)'), ('11 MAY 1809', 'Thalexweiler (Sarre)'), '', 'TSR529 TSR480', 'Dernière des neuf enfants recensés de Jacob Johann Georg et de Maria Kirsch. Dix enfants figurent à son tour dans son foyer.'),
 (965540, 964176, True, 'Peter', 'WAGNER', 'M', ('1711', ''), ('28 MAR 1785', 'Thalexweiler (Sarre)'), 'Cultivateur et échevin de la juridiction foncière', 'TSR528 TSR529', 'En 1767, le livre le signale comme échevin. Il donne pour épouse Anna Maria Schlichtig, de l’Eidenborn voisin.'),
 (965541, 964177, True, 'Anna Maria', 'SCHLICHTIG', 'F', ('15 NOV 1714', 'Eidenborn (Sarre)'), ('4 MAY 1788', 'Thalexweiler (Sarre)'), '', 'TSR529', 'Le foyer 3028 lui donne six fils. Le premier, Johann, est né en janvier 1737.'),
 (965542, 964178, True, 'Jacob Johann Georg', 'SCHWEITZER', 'M', ('ABT 1698', 'Aschbach (Sarre)'), ('3 MAY 1769', 'Aschbach (Sarre)'), 'Cultivateur', 'TSR480', 'Les neuf enfants du couple sont nés à Aschbach entre avril 1717 et juin 1737.'),
 (965543, 964179, True, 'Maria', 'KIRSCH', 'F', ('ABT 1692', 'Steinbach (Sarre)'), ('3 MAY 1770', 'Steinbach (Sarre)'), '', 'TSR194 TSR480', 'Le livre lui donne le même jour et le même mois de décès qu’à son époux, un an après lui.'),
 (965544, None, False, 'Nikolaus', 'WAGNER', 'M', ('ABT 1680', 'Obersalbach (Sarre)'), None, 'Forgeron à Thalexweiler', 'TSR528 TSR529', 'Quatre enfants sont nommés au foyer 3024. Le livre renvoie à celui de Reisweiler pour la suite.'),
 (965545, 964180, True, 'Apollonia', 'SCHMITT', 'F', ('ABT 1680', 'Hirtel (Sarre)'), None, '', 'TSR407 TSR528', 'Marraine à Thalexweiler le 20 mai 1713, selon la note du foyer 3024. Le livre écrit aussi Schmidt.'),
 (965546, None, False, 'Johann', 'SCHLICHTIG', 'M', None, None, '', 'TSR529', 'Père d’Anna Maria d’après la notice de son mariage avec Peter Wagner.'),
 (965547, None, False, 'Anna Margaretha', 'SCHÄFER', 'F', None, None, '', 'TSR529', 'Mère d’Anna Maria d’après le foyer 3028.'),
 (965548, 964181, True, 'Johann Adam', 'SCHWEITZER', 'M', ('ABT 1670', 'Steinbach (Sarre)'), ('BEF 1708', 'Aschbach (Sarre)'), 'Cultivateur', 'TSR479 TSR480', 'Après un premier mariage avec Anna Geidt ou Eyd, il épouse Egidia Schedler. Sa naissance estimée en 1670 laisserait à peine dix ans à ses parents. Leur âge et sa filiation doivent être vérifiés.'),
 (965549, 964182, True, 'Egidia', 'SCHEDLER', 'F', ('ABT 1670', 'Dörsdorf (Sarre)'), None, '', 'TSR386 TSR480', 'Le livre la donne pour seconde épouse de Johann Adam. En 1708 elle se remarie avec Nikolaus Coster.'),
 (965550, None, False, 'Jacob', 'KIRSCH', 'M', ('ABT 1660', ''), None, 'Cultivateur à Steinbach', 'TSR194 TSR480', 'Le foyer 1143 donne cinq enfants, parmi lesquels Maria. La mère n’est pas nommée.'),
 (965551, None, False, 'Peter', 'SCHMITT', 'M', ('ABT 1650', ''), ('22 APR 1712', 'Schellenbach (Sarre)'), 'Cultivateur et échevin de haute justice', 'TSR407 TSR409', 'La notice le dit aussi Meier et Zender. En 1708, il partage son toit avec son fils marié Matthias. Le nom de la mère des enfants ne figure pas dans cette notice.'),
 (965552, 964183, True, 'Peter', 'SCHWEITZER', 'M', None, ('AFT 1729', ''), 'Cultivateur, échevin et meunier à Aschbach', 'TSR479 TSR480 TSR409', 'Le livre propose une naissance vers 1660. Cet âge paraît incompatible avec la naissance estimée de son fils vers 1670. Une convention confie en 1716 le moulin à Michel Sause de Bouzonville pour quatorze ans.'),
 (965553, None, False, 'Maria', 'THEIS', 'F', None, ('AFT 1729', ''), '', 'TSR479 TSR480 TSR409', 'La date proposée vers 1660 cadre mal avec la naissance de Johann Adam. Le couple est mieux repérable en mai 1729 lors de la vente de terres à Aschbach.'),
 (965554, None, False, 'Johann Peter', 'SCHEDLER', 'M', ('ABT 1640', ''), None, 'Cultivateur à Dörsdorf', 'TSR386 TSR480', 'Le livre recense six enfants, dont Egidia et Angela, mariée à Michael Morsch.'),
 (965555, None, False, 'Elisabeth', 'SCHU', 'F', ('ABT 1640', ''), None, '', 'TSR386 TSR480', 'Mère d’Egidia à Dörsdorf dans le foyer 2232.'),
 (965556, None, False, 'Johann', 'SCHWEITZER', 'M', ('ABT 1640', ''), ('BEF 1700', ''), 'Cultivateur à Aschbach et à Steinbach', 'TSR479', 'Génération proposée par le livre des familles, à contrôler en raison des âges de Peter et de Johann Adam.'),
 (965557, 966102, True, 'Catharina', 'ROLLAR', 'F', ('1 AUG 1821', 'Thalexweiler (Sarre)'), ('17 MAR 1822', 'Thalexweiler (Sarre)'), '', 'RSRT374', ''),
 (965558, 966102, True, 'Maria', 'ROLLAR', 'F', ('6 JAN 1823', 'Thalexweiler (Sarre)'), ('24 NOV 1824', 'Thalexweiler (Sarre)'), '', 'RSRT374', 'Née la même année que Maria Weis, la future épouse de son frère Johann.'),
 (965559, 966102, True, 'Eva', 'ROLLAR', 'F', ('24 APR 1825', 'Thalexweiler (Sarre)'), ('9 APR 1826', 'Thalexweiler (Sarre)'), '', 'RSRT374', ''),
 (965560, 966102, True, 'Karl', 'ROLLAR', 'M', ('28 OCT 1826', 'Thalexweiler (Sarre)'), ('24 DEC 1858', 'Thalexweiler (Sarre)'), 'Journalier et mineur', 'RSRT374 TSR375', 'Il se marie en janvier et meurt en décembre de la même année.'),
 (965561, 966102, True, 'Peter', 'ROLLAR', 'M', ('14 MAR 1830', 'Thalexweiler (Sarre)'), ('22 JAN 1905', 'Schwarzenholz (Sarre)'), 'Tailleur et mineur', 'RSRT374', 'Le mariage de 1859 renvoie au foyer 697 du livre de Schwarzenholz, juste après celui de son frère Johann.'),
 (965562, 966102, True, 'Nikolaus', 'ROLLAR', 'M', ('27 APR 1834', 'Thalexweiler (Sarre)'), ('18 MAR 1842', 'Thalexweiler (Sarre)'), '', 'RSRT374', ''),
 (965563, None, False, 'Magdalena', 'GROSS', 'F', ('26 MAY 1834', 'Thalexweiler (Sarre)'), ('15 MAY 1911', 'Thalexweiler (Sarre)'), '', 'RSRT374 TSR375', 'Groß dans la notice. Fille de Johann Groß, maçon, et d’Elisabeth Hassel.'),
 (965564, None, False, 'Elisabeth', 'FRITZ', 'F', None, None, '', 'RSRT374', 'La note du foyer 2153 indique son mariage à Schwarzenholz le 5 novembre 1859.'),
 (965565, 964169, True, 'Maria', 'ROLLAR', 'F', ('5 JUN 1793', 'Thalexweiler (Sarre)'), ('27 FEB 1852', 'Thalexweiler (Sarre)'), '', 'TSR373 RSRT374', 'Mère de Gertraud et Maria. Le livre ne donne pas de père pour les deux enfants.'),
 (965566, 964169, True, 'Johann', 'ROLLAR', 'M', ('24 JUN 1795', 'Thalexweiler (Sarre)'), ('12 AUG 1851', 'Thalexweiler (Sarre)'), 'Aubergiste et cultivateur', 'RSRT374', 'Son mariage civil avec Anna Maria Pulch est célébré à Dirmingen.'),
 (965567, 964169, True, 'Joseph', 'ROLLAR', 'M', ('7 OCT 1797', 'Thalexweiler (Sarre)'), ('14 JUN 1800', 'Thalexweiler (Sarre)'), '', 'RSRT374', ''),
 (965568, 964169, True, 'Elisabeth', 'ROLLAR', 'F', ('19 FEB 1800', 'Thalexweiler (Sarre)'), ('21 FEB 1820', 'Thalexweiler (Sarre)'), '', 'RSRT374', ''),
 (965569, 964169, True, 'Peter', 'ROLLAR', 'M', ('14 MAR 1801', 'Thalexweiler (Sarre)'), ('3 DEC 1849', 'Thalexweiler (Sarre)'), 'Cultivateur', 'RSRT374', 'Le livre de Thalexweiler renvoie au foyer 971 d’Eppelborn à propos de son mariage.'),
 (965570, 964169, True, 'Catharina', 'ROLLAR', 'F', ('16 DEC 1803', 'Thalexweiler (Sarre)'), ('8 JAN 1807', 'Thalexweiler (Sarre)'), '', 'RSRT374', 'Jumelle de Johann.'),
 (965571, 964169, True, 'Johann', 'ROLLAR', 'M', ('16 DEC 1803', 'Thalexweiler (Sarre)'), None, '', 'RSRT374', 'Jumeau de Catharina. Son frère aîné, né en 1795, porte aussi le prénom Johann.'),
 (965572, 964169, True, 'Maria', 'ROLLAR', 'F', ('10 MAR 1806', 'Thalexweiler (Sarre)'), ('29 JAN 1824', 'Thalexweiler (Sarre)'), '', 'RSRT374', 'Son frère Johann épouse Anna Maria Pulch six jours avant sa mort.'),
 (965573, None, False, 'Anna Maria', 'PULCH', 'F', ('5 OCT 1800', 'Steinbach (Sarre)'), ('7 MAR 1863', 'Thalexweiler (Sarre)'), '', 'RSRT374', 'Fille de Peter Pulch, maçon, journalier et aubergiste, et de Margaretha Scherer.'),
 (965574, None, False, 'Angela', 'SCHÄFER', 'F', ('12 JUN 1803', 'Calmesweiler (Sarre)'), ('16 FEB 1851', 'Thalexweiler (Sarre)'), '', 'RSRT374', 'Le foyer 2155 cite ses parents Matthias Schäfer, cultivateur, et Catharina Horras.'),
 (965575, 964171, True, 'Magdalena', 'ROLLAR', 'F', ('4 MAR 1750', 'Kostenbach (Sarre)'), ('30 SEP 1822', 'Thalexweiler (Sarre)'), '', 'TSR373', ''),
 (965576, 964171, True, 'Gertrud', 'ROLLAR', 'F', ('ABT 1755', 'Kostenbach (Sarre)'), ('24 OCT 1808', 'Thalexweiler (Sarre)'), '', 'TSR373', ''),
 (965577, 964176, True, 'Michael', 'WAGNER', 'M', ('18 MAY 1708', 'Obersalbach (Sarre)'), None, 'Cultivateur', 'TSR528 TSR529', 'Le 5 mai 1733, le couple vend ses terres pour trente thalers avant de partir en Hongrie. Le livre cite le notariat de Schaumburg, 2/209.'),
 (965578, None, False, 'Johanna', 'SCHU', 'F', ('ABT 1711', 'Aschbach (Sarre)'), None, '', 'TSR529', 'Le livre de Thalexweiler mentionne avec elle deux enfants partis en Hongrie, Peter et Maria.'),
 (965579, 964188, True, 'Peter', 'WAGNER', 'M', ('7 JAN 1731', 'Thalexweiler (Sarre)'), None, '', 'TSR529', 'Le livre indique la Hongrie comme destination de la famille.'),
 (965580, 964188, True, 'Maria', 'WAGNER', 'F', ('20 OCT 1732', 'Thalexweiler (Sarre)'), None, '', 'TSR529', 'Elle n’avait que six mois quand ses parents ont vendu leurs terres.'),
 (965581, 964180, True, 'Johann Adam', 'SCHMITT', 'M', ('ABT 1685', 'Schellenbach (Sarre)'), ('BEF 7 JAN 1749', ''), 'Cultivateur et représentant de la communauté', 'TSR407 TSR409', 'En 1708, il est journalier et habite chez son beau-père. Le 9 mai 1729, il achète avec son frère Wilhelm des terres à Peter Schweitzer.'),
 (965582, 964181, True, 'Barbara', 'SCHWEITZER', 'F', ('ABT 1685', 'Steinbach (Sarre)'), ('BEF 26 APR 1741', ''), '', 'TSR479 TSR480 TSR409', 'En 1708, elle vit chez son père avec son époux et sa fille Angela.'),
 (965583, 964180, True, 'Wilhelm Guillaume', 'SCHMITT', 'M', ('ABT 1675', 'Schellenbach (Sarre)'), ('BEF 1749', 'Steinbach (Sarre)'), 'Cultivateur et Meier', 'TSR407 TSR409', 'En 1729, les deux frères achètent des biens puis une prairie à Aschbach. Le livre renvoie au notariat de Schaumburg, 2/4–6 et 2/22–24.'),
 (965584, 964190, True, 'Elisabeth', 'KIRSCH', 'F', ('ABT 1685', 'Steinbach (Sarre)'), None, '', 'TSR194 TSR409', 'Le livre la donne pour épouse de Wilhelm Schmitt à Thalexweiler en 1706.'),
 (965585, None, False, 'Matthias', 'KIRSCH', 'M', ('ABT 1665', ''), None, 'Cultivateur', 'TSR194', 'Dans le dénombrement de 1708, sa maison accueille aussi son gendre Wilhelm.'),
 (965586, None, False, 'Elisabeth', '', 'F', None, None, '', 'TSR194', 'Le livre de Thalexweiler ne précise pas son nom de naissance.'),
 (965587, 964189, True, 'Angela', 'SCHMITT', 'F', ('22 MAR 1708', 'Aschbach (Sarre)'), ('18 JUN 1784', 'Schellenbach (Sarre)'), '', 'TSR409 TSR196', 'Née à Aschbach, elle épouse Johann Kirsch à Thalexweiler.'),
 (965588, 964190, True, 'Johann', 'KIRSCH', 'M', ('30 JAN 1709', 'Steinbach (Sarre)'), ('AFT 14 SEP 1750', ''), 'Cultivateur', 'TSR194 TSR196', 'Le notariat de Schaumburg le cite comme prêteur, notamment pour un prêt de 18 thalers à la communauté en janvier 1742.'),
 (965589, 964181, True, 'Agnes', 'SCHWEITZER', 'F', ('ABT 1680', 'Steinbach (Sarre)'), None, '', 'TSR480 TSR194', 'Elle épouse Johann Kirsch à Thalexweiler vers 1700.'),
 (965590, None, False, 'Johann', 'KIRSCH', 'M', ('ABT 1660', 'Steinbach (Sarre)'), ('14 APR 1719', 'Steinbach (Sarre)'), 'Cultivateur, échevin et syndic paroissial', 'TSR194 TSR195', 'Le dénombrement de 1708 décrit les terres et le cheptel de son foyer à Steinbach.'),
])
unions.extend([
 (964169, 965531, 965532, '27 APR 1790', 'Thalexweiler (Sarre)', 'TSR373 RSRT374 TSR529'),
 (964170, 965533, 965534, None, None, 'RSRT374'),
 (964171, 965535, 965536, '9 FEB 1749', 'Wadern (Sarre)', 'TSR373'),
 (964172, 965537, None, None, None, 'TSR373'),
 (964173, 965538, 965539, 'ABT 1758', 'Thalexweiler (Sarre)', 'TSR529 TSR480'),
 (964174, 965540, 965541, '1736', None, 'TSR529'),
 (964175, 965542, 965543, '7 JUN 1716', 'Thalexweiler (Sarre)', 'TSR480'),
 (964176, 965544, 965545, 'BEF 1708', None, 'TSR528 TSR407'),
 (964177, 965546, 965547, None, None, 'TSR529'),
 (964178, 965548, 965549, 'ABT 1698', 'Thalexweiler (Sarre)', 'TSR480 TSR386'),
 (964179, 965550, None, None, None, 'TSR194 TSR480'),
 (964180, 965551, None, None, None, 'TSR407 TSR409'),
 (964181, 965552, 965553, 'ABT 1670', 'Thalexweiler (Sarre)', 'TSR479 TSR480'),
 (964182, 965554, 965555, 'ABT 1660', None, 'TSR386'),
 (964183, 965556, None, None, None, 'TSR479'),
 (964184, 965560, 965563, '23 JAN 1858', 'Eppelborn (Sarre)', 'RSRT374 TSR375'),
 (964185, 965561, 965564, '5 NOV 1859', 'Schwarzenholz (Sarre)', 'RSRT374'),
 (964186, 965566, 965573, '23 JAN 1824', 'Dirmingen (Sarre)', 'RSRT374'),
 (964187, 965569, 965574, '18 JAN 1827', 'Eppelborn (Sarre)', 'RSRT374'),
 (964188, 965577, 965578, '16 FEB 1730', 'Thalexweiler (Sarre)', 'TSR529'),
 (964189, 965581, 965582, '8 MAR 1707', 'Thalexweiler (Sarre)', 'TSR409'),
 (964190, 965585, 965586, 'ABT 1685', 'Thalexweiler (Sarre)', 'TSR194'),
 (964191, 965583, 965584, '10 JAN 1706', 'Thalexweiler (Sarre)', 'TSR194 TSR409'),
 (964192, 965588, 965587, '7 FEB 1730', 'Thalexweiler (Sarre)', 'TSR196 TSR409'),
 (964193, 965590, 965589, 'ABT 1700', 'Thalexweiler (Sarre)', 'TSR194 TSR195 TSR480'),
])

# Saulnois, familles Girard, Caquelet, Poste et Vary. La mère de Catherine Poste est incertaine.
people.extend([
 (965609, None, False, 'Jean Claude', 'MILOT', 'M', ('27 APR 1746', 'Azoudange'), None, '', 'SGR4 SGR6 SGR50 SGR51', 'Le relevé des AD57 confirme en 1814 un mariage sous les noms de Girard et Milot. Burckel propose deux unions antérieures avec Françoise Deschamps et Marguerite Thomas.'),
 (965610, None, False, 'Anne Marie', 'HUSSON', 'F', ('ABT 1756', 'Languimberg'), ('14 SEP 1828', 'Bourdonnay'), '', 'SGR7 SGR35 SGR60', 'Veuve de François Bonaly selon Michel Burckel. Le nom de Husson figure dans le relevé de 1784 avec celui de Nicolas Girard né en 1738.'),
 (965611, None, False, 'Bernard', 'CRAMPEL', 'M', ('ABT 1706', ''), None, '', 'SGR16 SGR36 SGR59', 'Michel Burckel lui donne Barbe Decrion pour première épouse. L’année 1762 se retrouve dans les relevés du mariage avec Catherine Gérard.'),
 (965612, 231, True, 'Charlotte', 'GIRARD', 'F', ('22 JUL 1760', 'Bourdonnay'), ('22 AUG 1783', 'Bourdonnay'), '', 'SGR7 SGR8 SGR37 SGR38 SGR61 SGR62', 'Le mariage avec Louis Marchal ressort dans les relevés en 1783 et donne 1760 pour sa naissance. Le décès à vingt-trois ans, en août, vient de Michel Burckel.'),
 (965613, None, False, 'Louis', 'MARCHAL', 'M', ('ABT 1762', ''), ('11 DEC 1840', 'Réchicourt-le-Château'), 'Manœuvre selon Michel Burckel', 'SGR37 SGR38 SGR61', 'Après la mort de Charlotte, Michel Burckel situe un remariage à Réchicourt-le-Château le 25 octobre 1785 avec Anne Gérard.'),
 (965614, 231, True, 'Agathe', 'GIRARD', 'F', ('ABT 1772', ''), ('31 MAY 1837', ''), '', 'SGR9 SGR10 SGR39 SGR40 SGR62 SGR72', 'Un relevé emploie la graphie Aganthe à la naissance en 1772. Le mariage est indexé au nom d’Agathe Girard avec les noms de Poisson et Caquelet. Chez Hubert Betting, le patronyme s’écrit Gérard.'),
 (965615, None, False, 'Joseph', 'POISSON', 'M', ('ABT 1770', ''), ('2 JUL 1817', ''), 'Tuilier selon Hubert Betting', 'SGR39 SGR40 SGR72', 'Père de François, Madeleine et Claude selon Hubert Betting. Le relevé du mariage de son épouse donne le nom de naissance de sa belle-mère, Caquelet.'),
 (965616, 231, True, 'Catherine', 'GÉRARD', 'F', ('7 JUL 1777', 'Bourdonnay'), ('4 MAY 1853', ''), '', 'SGR9 SGR10 SGR41 SGR42', 'Sœur présumée de Marguerite, elle porte le même prénom que sa nièce née en 1798. Hubert Betting écrit « Guenestroff » pour le lieu du décès. La commune reste à vérifier.'),
 (965617, None, False, 'Christophe', 'NOTIN', 'M', ('11 JUN 1758', ''), ('1 OCT 1842', ''), 'Berger selon Hubert Betting', 'SGR41 SGR42', 'Hubert Betting situe sa naissance à « Guenestroff ». La graphie de la commune reste à contrôler.'),
 (965618, 964205, True, 'François', 'POISSON', 'M', ('13 NOV 1798', 'Léning'), ('6 MAR 1860', 'Herbitzheim (Bas-Rhin)'), '', 'SGR39 SGR40 SGR43', 'Hubert Betting situe son mariage le 11 avril 1825 à Herbitzheim et son décès dans cette même commune.'),
 (965619, 964205, True, 'Madeleine', 'POISSON', 'F', ('ABT 1800', ''), ('20 FEB 1865', 'Herbitzheim (Bas-Rhin)'), '', 'SGR39 SGR40 SGR44', 'Hubert Betting lui attribue un fils, Pierre, né en 1838 et mort en 1908.'),
 (965620, 964205, True, 'Claude', 'POISSON', 'M', ('1 JAN 1807', 'Léning'), ('28 JUN 1885', 'Steinbach (Haut-Rhin)'), '', 'SGR39 SGR40 SGR45', 'Né à Léning d’après Hubert Betting, il se marie au Val-de-Guéblange le 9 août 1831. La commune de décès dans le Haut-Rhin reste à vérifier.'),
 (965621, 964206, True, 'Félicitée', 'NOTIN', 'F', ('23 OCT 1818', 'Kerprich-lès-Dieuze'), None, '', 'SGR41 SGR42 SGR46', 'Le mariage avec Clément Paulin est proposé au 11 octobre 1854. Le lien avec une Suzanne Paulin née quinze ans avant ce mariage reste à examiner.'),
 (965622, None, False, 'Marie Anne', 'LAIR', 'F', ('17 JUL 1782', 'Languimberg'), ('BEF 18 OCT 1864', ''), '', 'PST4 PST10 PST11 PST60', 'Michel Burckel situe ses noces avec Eustache à Lindre-Haute en juin 1809 et un second mariage à Assenoncourt en 1814. Sa première union ressort dans l’index de la Moselle.'),
 (965623, None, False, 'Joseph', 'GUERRE', 'M', ('30 JUN 1786', ''), ('BEF 18 OCT 1864', ''), '', 'PST10 PST11 PST12', 'Deuxième mari de Marie Anne Lair d’après Michel Burckel. Le décès de leur fille Rosalie fournit une date limite pour ceux des parents.'),
 (965624, 964208, True, 'Rosalie', 'GUERRE', 'F', ('18 JUL 1817', 'Bourdonnay'), ('18 OCT 1864', 'Maizières-lès-Vic'), '', 'PST10 PST11 PST12', 'Fille du second mariage de Marie Anne Lair selon Michel Burckel.'),
 (965625, None, False, 'Marie Françoise', 'DESCHER', 'F', ('ABT 1725', 'Vergaville'), ('4 DEC 1764', 'Vergaville'), '', 'PST6 PST54 PST55 PST61', 'Première épouse de Jean-Claude Poste selon Michel Burckel. Un relevé de son mariage de 1765 indique deux unions du marié.'),
 (965626, 964200, True, 'Catherine', 'POSTE', 'F', ('ABT 1759', ''), ('ABT 1802', ''), '', 'PST2 PST6 PST52 PST54 PST55 PST56 PST83', 'Burckel lui donne pour mère Marie Françoise Descher. Strauss rattache une Catherine, mariée à Pierre Bourgeois en 1791, à Marie-Anne Genin. Deux mariages successifs sont possibles. L’identité de la mariée de 1791 et le nom de sa mère restent à vérifier.'),
 (965627, None, False, 'François', 'LEGROS', 'M', ('ABT 1756', 'Vergaville'), ('BEF 1791', ''), '', 'PST55 PST56', 'Selon Michel Burckel, il est mort avant 1791. Le mariage et la naissance de Madeleine restent à contrôler.'),
 (965628, 964210, True, 'Madeleine', 'LEGROS', 'F', ('ABT 1787', ''), ('18 DEC 1839', 'Dieuze'), '', 'PST55 PST56 PST57', 'Burckel attribue à Madeleine un mariage à Vergaville le 9 mai 1802. L’âge déduit de l’année de naissance incertaine justifie de revoir le registre.'),
 (965629, None, False, 'Pierre', 'BOURGEOIS', 'M', None, None, '', 'PST52 PST53 PST83', 'Un mariage Poste et Bourgeois apparaît en Moselle en 1791. Strauss propose Pierre, né à Vergaville, fils de Jean Bourgeois et de Marie-Anne Louis.'),
 (965630, 114, True, 'François', 'POSTE', 'M', ('ABT 1798', 'Lindre-Haute'), ('24 NOV 1852', 'Azoudange'), '', 'PST1 PST2 PST3 PST4 PST5 PST13 PST14 PST59 PST64', 'Le relevé du mariage avec Grandidier situe sa naissance vers 1798, comme Jean-Louis Strauss. Burckel lui donne le 17 mars 1794, jour attribué à son frère Joseph chez Strauss. Les deux généalogistes retiennent les noces du 6 août 1823 à Languimberg.'),
 (965631, None, False, 'Catherine', 'GRANDIDIER', 'F', ('ABT 1794', 'Languimberg'), None, '', 'PST13 PST14 PST15 PST16 PST64 PST65', 'Fille de Marguerite Grandidier dans les deux arbres. Burckel estime sa naissance vers 1793 et Strauss en 1794.'),
 (965632, 964212, True, 'Anne Lucie', 'POSTE', 'F', ('13 DEC 1830', 'Azoudange'), None, '', 'PST14 PST16 PST17 PST18 PST65 PST86', 'Sa naissance figure dans les relevés de Moselle en 1830. Le mariage avec Charles Nicolas Gérard est daté du 11 février 1869 par Burckel, après les naissances de deux enfants que le couple aurait eus en 1861 et 1865.'),
 (965633, 964212, True, 'Joseph Félix', 'POSTE', 'M', ('1835', 'Moselle'), None, '', 'PST65', 'Le relevé de naissance en Moselle renvoie à François Poste et Catherine Grandidier. L’index signale également un décès dans le Calvados avec ces noms de parents. Le lieu et le jour restent à vérifier.'),
 (965634, None, False, 'Charles Nicolas', 'GÉRARD', 'M', ('23 NOV 1834', 'Hellocourt'), None, 'Journalier selon Michel Burckel', 'PST17 PST18 PST86', 'Fils présumé de Nicolas Gérard et Catherine Vendel. Des relevés font apparaître les prénoms de trois enfants associés à Charles Gérard et Anne Lucie Poste.'),
 (965635, 964213, True, 'Joseph Sébastien Auguste', 'GÉRARD', 'M', ('21 DEC 1861', 'Azoudange'), None, '', 'PST17 PST18 PST87 PST86', 'Auguste dans les relevés. Burckel donne trois prénoms et un mariage avec Adeline Antoine à Azoudange le 27 février 1892.'),
 (965636, 964213, True, 'Marie Lucie', 'GÉRARD', 'F', ('14 AUG 1865', 'Azoudange'), ('ABT 1930', 'Azoudange'), '', 'PST17 PST18 PST88 PST86', 'En 1890 à Lagarde, Burckel la donne pour épouse d’Augustin Émile Rayeur. La naissance précède le mariage proposé pour ses parents.'),
 (965637, 964213, True, 'Catherine Lucie', 'GÉRARD', 'F', ('30 SEP 1869', 'Azoudange'), ('ABT 1954', 'Azoudange'), '', 'PST17 PST18 PST89 PST86', 'Burckel mentionne un époux du nom de Boscheron. Son année de naissance paraît également dans les relevés avec les noms de ses deux parents.'),
 (965638, 964213, True, 'Marie Augustine', 'GÉRARD', 'F', ('4 SEP 1871', 'Azoudange'), ('AFT 1954', 'Azoudange'), '', 'PST17 PST18 PST90', 'Burckel mentionne une union avec un homme du nom de Gangloff. Son prénom à lui reste inconnu.'),
 (965639, 57, True, 'François', 'POSTE', 'M', ('ABT 1821', 'Gélucourt'), None, '', 'PST1 PST19 PST20 PST66 PST97', 'Strauss propose 1821, Burckel vers 1822. Le mariage avec Marie Goeury est indexé dans les registres de la Moselle en 1856.'),
 (965640, None, False, 'Marie', 'GOEURY', 'F', ('ABT 1817', 'Moussey'), None, '', 'PST19 PST20 PST21 PST22 PST66 PST97', 'Le nom est écrit Goeury dans les relevés et chez Strauss, Guery chez Burckel. Tous deux lui donnent pour parents Nicolas et Marguerite Sauteur.'),
 (965641, 964214, True, 'Marie', 'POSTE', 'F', ('ABT 1849', ''), None, '', 'PST20 PST22 PST23 PST24 PST67 PST95', 'Le mariage avec François Meyer figure au nom de Marie Poste, née vers 1849, avec le nom de Goeury pour mère. Cette année précède de sept ans les noces proposées pour les parents. Sa filiation doit être vérifiée dans les actes.'),
 (965642, None, False, 'François', 'MEYER', 'M', ('ABT 1848', ''), None, '', 'PST23 PST24 PST67 PST95', 'Le relevé du mariage donne 1869. Burckel indique le 13 juillet à Moussey et nomme les parents de François, Pierre Meyer et Catherine Sermonet.'),
 (965643, 57, True, 'Marie-Rose', 'POSTE', 'F', ('1833', ''), None, '', 'PST1 PST25 PST26 PST68 PST69 PST96', 'L’index des AD57 et les relevés donnent un mariage avec Humbert en 1859. Le relevé du mariage sous les noms de Joseph et de Girard indique une naissance en 1833. Strauss propose le 2 novembre 1823. Les deux années restent à confronter au registre.'),
 (965644, None, False, 'François', 'HUMBERT', 'M', ('30 JAN 1835', ''), None, '', 'PST25 PST26 PST68 PST69 PST96', 'D’après Strauss, ses parents Sébastien Humbert et Élisabeth Lhuillier étaient tous deux morts en 1854. Le mariage de François avec Marie-Rose est indexé en Moselle en 1859.'),
 (965645, 964216, True, 'Joseph Nicolas', 'HUMBERT', 'M', ('1861', 'Moselle'), None, '', 'PST25 PST26 PST70', 'Le prénom et le millésime apparaissent dans un arbre Filae sous les noms de François Humbert et Rose Poste. Le rapprochement avec le couple de Gélucourt reste à établir par l’état civil.'),
 (965646, 964216, True, 'Marie Thérèse', 'HUMBERT', 'F', ('1866', 'Moselle'), None, '', 'PST25 PST26 PST70', 'Le prénom et le millésime apparaissent dans un arbre Filae sous les noms de François Humbert et Rose Poste. Le rapprochement avec le couple de Gélucourt reste à établir par l’état civil.'),
 (965647, 964216, True, 'Auguste', 'HUMBERT', 'M', ('1874', 'Moselle'), None, '', 'PST25 PST26 PST70', 'Le prénom et le millésime apparaissent dans un arbre Filae sous les noms de François Humbert et Rose Poste. Le rapprochement avec le couple de Gélucourt reste à établir par l’état civil.'),
 (965648, 57, True, 'Jean', 'POSTE', 'M', ('ABT 1824', ''), ('BEF 17 FEB 1890', ''), '', 'PST1 PST27 PST28 PST29 PST30 PST71 PST98', 'Le relevé du mariage avec Madeleine Bientz propose une naissance vers 1824, comme les arbres de Burckel et Strauss. Le premier indique que Jean était déjà décédé lors des noces de Charles en février 1890.'),
 (965649, None, False, 'Madeleine', 'BIENTZ', 'F', ('ABT 1825', 'Assenoncourt'), None, '', 'PST27 PST28 PST29 PST30 PST71 PST98', 'Le mariage est indexé en 1855. Selon les arbres, la mère de Madeleine s’appelle Françoise Richard ou Richet. Burckel donne trois prénoms au père, Jean Claude Bruno.'),
 (965650, 964217, True, 'Victor', 'POSTE', 'M', ('1860', ''), None, '', 'PST71 PST73', 'Année et filiation d’après l’arbre d’Aurélie Rollet dans Filae. L’acte reste à rechercher.'),
 (965651, 964217, True, 'Charles', 'POSTE', 'M', ('8 MAR 1864', ''), None, '', 'PST28 PST30 PST31 PST32 PST72', 'Burckel le donne pour fils de Jean Poste et de Madeleine Bientz. L’union avec Victorine Kereanoff se retrouve dans les relevés de Moselle.'),
 (965652, None, False, 'Victorine', 'KEREANOFF', 'F', ('13 DEC 1867', 'Assenoncourt'), None, '', 'PST31 PST32 PST72', 'D’après Michel Burckel, elle est fille de Christophe Kereanoff et Françoise Rosalie Stempheur. À Assenoncourt, elle se serait mariée dans son village natal.'),
 (965653, 57, True, 'Agathe', 'POSTE', 'F', ('23 MAR 1826', ''), None, '', 'PST1 PST33 PST34 PST74 PST100', 'Son mariage de 1859 avec Louis Fremy ressort dans les relevés avec 1826 pour naissance. Strauss donne le 23 mars.'),
 (965654, None, False, 'Louis', 'FREMY', 'M', ('1813', 'Desseling'), None, '', 'PST33 PST34 PST35 PST74 PST76 PST100', 'Sa première épouse, Sophie Humbert, est originaire de Juvelize. Il se remarie à Gélucourt avec Agathe Poste selon Strauss. Les deux mariages ressortent dans les relevés de Moselle.'),
 (965655, None, False, 'Sophie', 'HUMBERT', 'F', ('ABT 1809', 'Juvelize'), ('8 JUL 1858', ''), '', 'PST34 PST35 PST76 PST84 PST92 PST93', 'La première épouse de Louis Fremy est donnée comme fille de Nicolas Humbert et de Marguerite Caps. Il reste à établir un éventuel lien avec les autres Caps de Juvelize.'),
 (965656, 964219, True, 'Marie Marguerite', 'FREMY', 'F', ('1859', ''), None, '', 'PST33 PST34 PST75', 'L’arbre de Damien.L642 la donne à Louis Fremy et Agathe Poste. Le rattachement doit être contrôlé.'),
 (965657, 964219, True, 'Louis Émile', 'FREMY', 'M', ('1865', 'Moselle'), None, '', 'PST33 PST34 PST75', 'La naissance en 1865 figure dans les relevés de Moselle avec Louis Fremy et Agathe Poste pour parents.'),
 (965658, 57, True, 'Anne', 'POSTE', 'F', ('1 NOV 1828', ''), None, '', 'PST1 PST36 PST37 PST77 PST78 PST99', 'Le mariage de 1860 avec Jean-Baptiste Lhote est indexé dans les actes de Moselle. Les relevés donnent 1828 pour sa naissance, Strauss le 1er novembre.'),
 (965659, None, False, 'Jean-Baptiste', 'LHOTE', 'M', ('5 FEB 1811', 'Foulcrey'), None, '', 'PST36 PST37 PST77 PST78 PST99', 'D’après Strauss, il était le fils de François Lhote et d’Élisabeth Piant. Il avait connu une première union avec Marguerite Henry, décédée en 1854.'),
 (965660, 964221, True, 'François', 'LHOTE', 'M', ('1861', 'Moselle'), None, '', 'PST36 PST37 PST77 PST79', 'Le prénom et l’année apparaissent dans les relevés de naissance avec une mère nommée Anne Poste. Le rattachement au foyer de 1860 doit être vérifié.'),
 (965661, 964221, True, 'Joseph', 'LHOTE', 'M', ('1862', 'Moselle'), None, '', 'PST36 PST37 PST77 PST79 PST80', 'Le prénom et l’année apparaissent dans les relevés de naissance avec une mère nommée Anne Poste. Le rattachement au foyer de 1860 doit être vérifié. Un décès en Meurthe-et-Moselle porte aussi les noms de Jean Lhote et de Poste.'),
 (965662, 964221, True, 'Alphonse', 'LHOTE', 'M', ('1865', 'Moselle'), None, '', 'PST36 PST37 PST77 PST79', 'Le prénom et l’année apparaissent dans les relevés de naissance avec une mère nommée Anne Poste. Le rattachement au foyer de 1860 doit être vérifié.'),
 (965663, 229, True, 'Catherine', 'VARY', 'F', ('18 JUL 1761', 'Guébling'), ('22 FEB 1811', ''), '', 'PST5 PST38 PST39 PST40 PST81', 'Sœur présumée de Marie. Le relevé du mariage avec Augustin Breton, sous le nom de Cuny pour sa mère, cite deux conjoints.'),
 (965664, None, False, 'Augustin', 'BRETON', 'M', ('5 JUN 1750', 'Lindre-Basse'), ('15 JAN 1801', ''), '', 'PST38 PST39 PST41 PST81', 'D’après Burckel, fils d’André Breton et de Marguerite Colin. Le mariage est proposé à Lindre-Basse, son village natal.'),
 (965665, None, False, 'François', 'HINZELIN', 'M', ('20 MAR 1778', 'Fonteny'), None, '', 'PST38 PST40', 'Michel Burckel lui attribue un second mariage à Lindre-Haute en juillet 1811, quelques mois après la mort de Catherine Vary.'),
 (965666, 964222, True, 'Catherine', 'BRETON', 'F', ('21 JAN 1795', ''), None, '', 'PST38 PST39 PST41', 'Elle porterait le même prénom que sa mère et sa grand-mère maternelle, Catherine Cuny.'),
 (965667, None, False, 'François', 'BRICKLER', 'M', ('1 JUN 1789', ''), None, '', 'PST41 PST42', 'Michel Burckel le présente comme fils d’Antoine Brickler et d’Élisabeth Stocky. Lors du mariage en 1816, les parents de chaque époux seraient déjà décédés.'),
 (965668, 229, True, 'Jean Claude', 'VARY', 'M', None, ('18 JAN 1814', ''), '', 'PST5 PST43 PST44 PST82', 'Frère présumé de Marie Vary. Burckel situe son mariage à Lindre-Basse et indique pour le couple des origines à Lindre-Haute et Gélucourt. Les noms de quatre enfants ressortent dans les relevés.'),
 (965669, None, False, 'Anne Madeleine', 'JACQUES', 'F', None, ('1 JAN 1814', ''), '', 'PST43 PST44 PST82', 'Les relevés des mariages d’André, Marie Rose, Jean et François Vary donnent le nom de Jacques pour leur mère. Burckel situe la mort des parents à dix-sept jours d’intervalle en janvier 1814.'),
 (965670, 964225, True, 'André', 'VARY', 'M', ('ABT 1794', ''), None, '', 'PST43 PST44 PST45 PST82', 'Burckel le situe à Blanche-Église lors de son mariage puis de la naissance de son fils Alcide.'),
 (965671, 964225, True, 'Marie Rose', 'VARY', 'F', ('ABT 1797', ''), None, '', 'PST43 PST44 PST82', 'Un relevé de mariage et l’arbre de Jean-Louis Strauss la donnent née vers 1797. Les noms des deux parents concordent avec ceux du foyer de Lindre-Basse.'),
 (965672, 964225, True, 'Jean', 'VARY', 'M', ('22 OCT 1798', ''), ('9 APR 1854', 'Assenoncourt'), '', 'PST43 PST44 PST46 PST82', 'Il se serait marié à Assenoncourt en 1832, où son décès est proposé en 1854. Le mariage et le décès sont indexés avec le nom de Jacques pour sa mère.'),
 (965673, 964225, True, 'François', 'VARY', 'M', ('ABT 1805', ''), None, '', 'PST43 PST44 PST47 PST82', 'Le relevé du mariage le situe vers 1805. Burckel attribue à François deux unions, avec Marie Humbert puis Catherine Guerbeur.'),
 (965674, None, False, 'Thérèse', 'ADMANT', 'F', ('ABT 1794', ''), ('12 SEP 1870', 'Blanche-Église'), '', 'PST45 PST48 PST91 PST94', 'Le nom d’Admant ressort avec celui d’André Vary dans le relevé de naissance d’Alcide en 1829.'),
 (965675, 964226, True, 'Alcide', 'VARY', 'M', ('8 MAY 1829', 'Blanche-Église'), None, '', 'PST45 PST48 PST91 PST94', 'Un relevé de naissance donne Alcide en 1829. Michel Burckel indique le 8 mai et un mariage avec Marie Bientz le 8 juin 1864 à Bisping.'),
 (965676, None, False, 'Françoise', 'MARTIN', 'F', ('2 FEB 1805', ''), None, '', 'PST46 PST49', 'Après la mort de Jean, Burckel la donne à nouveau mariée à Assenoncourt le 11 septembre 1856.'),
 (965677, None, False, 'Marie', 'HUMBERT', 'F', None, ('BEF 2 FEB 1864', ''), '', 'PST47 PST50', 'Première épouse de François selon Michel Burckel. Il donne Lindre-Haute et Gélucourt pour origines au couple.'),
 (965678, None, False, 'Catherine', 'GUERBEUR', 'F', ('ABT 1819', ''), None, '', 'PST47 PST51', 'Le patronyme de son père est écrit Guerber dans la même généalogie. Le rapprochement avec un enfant né en 1854 demande une vérification.'),
])
unions.extend([
 (964200, 456, None, None, None, 'PST6 PST52 PST54 PST55 PST83'),
 (964201, 965609, 231, '7 JUN 1814', 'Gélucourt', 'SGR4 SGR6 SGR50 SGR51'),
 (964202, 462, 965610, '2 NOV 1784', 'Bourdonnay', 'SGR7 SGR35 SGR60'),
 (964203, 965611, 927, '15 JUN 1762', 'Bourdonnay', 'SGR16 SGR36 SGR59'),
 (964204, 965613, 965612, '7 JUL 1783', 'Bourdonnay', 'SGR37 SGR38 SGR61'),
 (964205, 965615, 965614, '3 JAN 1795', 'Dieuze', 'SGR39 SGR40 SGR72'),
 (964206, 965617, 965616, '16 FEB 1801', 'Mulcey', 'SGR41 SGR42'),
 (964207, 228, 965622, '6 JUN 1809', 'Lindre-Haute', 'PST4 PST10 PST60'),
 (964208, 965623, 965622, '9 JUN 1814', 'Assenoncourt', 'PST10 PST11'),
 (964209, 456, 965625, 'BEF 1759', None, 'PST6 PST54 PST55'),
 (964210, 965627, 965626, '19 AUG 1783', 'Baronville', 'PST55 PST56'),
 (964211, 965629, 965626, '8 FEB 1791', 'Moyenvic', 'PST52 PST53 PST83'),
 (964212, 965630, 965631, '6 AUG 1823', 'Languimberg', 'PST13 PST14 PST15 PST16 PST64'),
 (964213, 965634, 965632, '11 FEB 1869', 'Azoudange', 'PST17 PST18'),
 (964214, 965639, 965640, '3 JUN 1856', 'Moussey', 'PST19 PST20 PST21 PST22 PST66 PST97'),
 (964215, 965642, 965641, '13 JUL 1869', 'Moussey', 'PST23 PST24 PST67 PST95'),
 (964216, 965644, 965643, '11 JAN 1859', 'Gélucourt', 'PST25 PST26 PST68 PST69 PST96'),
 (964217, 965648, 965649, '11 JAN 1855', 'Tarquimpol', 'PST27 PST28 PST29 PST30 PST71 PST98'),
 (964218, 965651, 965652, '17 FEB 1890', 'Assenoncourt', 'PST31 PST32 PST72'),
 (964219, 965654, 965653, '22 FEB 1859', 'Gélucourt', 'PST33 PST34 PST74 PST100'),
 (964220, 965654, 965655, '24 JUL 1838', 'Juvelize', 'PST34 PST35 PST76 PST84'),
 (964221, 965659, 965658, '4 SEP 1860', 'Gélucourt', 'PST36 PST37 PST77 PST78 PST99'),
 (964222, 965664, 965663, '4 FEB 1788', 'Lindre-Basse', 'PST38 PST39 PST81'),
 (964223, 965665, 965663, '1 FEB 1803', 'Lindre-Haute', 'PST38 PST40'),
 (964224, 965667, 965666, '30 APR 1816', 'Lindre-Haute', 'PST41 PST42'),
 (964225, 965668, 965669, '17 JUL 1793', 'Lindre-Basse', 'PST43 PST44 PST82'),
 (964226, 965670, 965674, '28 APR 1823', 'Blanche-Église', 'PST45 PST48'),
 (964227, 965672, 965676, '10 JAN 1832', 'Assenoncourt', 'PST46 PST49'),
 (964228, 965673, 965677, None, None, 'PST47 PST50'),
 (964229, 965673, 965678, '2 FEB 1864', 'Tarquimpol', 'PST47 PST51'),
])

# Puttelange et Gries. Les deux rattachements proposés à la fratrie d’Émile restent à vérifier.
people.extend([
 (965679,960002,False,'Jean Marie Émile','LEYDINGER','M',('11 DEC 1944','Diefenbach (Puttelange-aux-Lacs)'),('21 FEB 2007','Sarralbe'),'Conducteur d’engins','CIV28S EML1 EML2 EML3 EML4 EML5 EML7 DEF3','Le décès n° 20 nomme Erich Leydinger et Emma Ritchen. Jean naît à Diefenbach trois jours après la mort de son père.'),
 (965680, 960002, True, 'Eugène', 'LEYDINGER', 'M', ('21 DEC 1941', 'Puttelange-aux-Lacs'), ('21 DEC 2022', 'Puttelange-aux-Lacs'), '', 'EML7 EML8 EML9 EML23 MV12 MV14', 'L’arbre de Micka67 le rattache à Erick Leydinger et Emma Ritchen. Eugène naît avant leur mariage. Son avis de décès nomme Lucienne Fritz, son épouse. L’acte n° 69 de Puttelange permettrait de vérifier sa filiation. Son avis et celui du Carnaval Club rappellent ses obsèques à la chapelle de Diefenbach-lès-Puttelange et ses cinquante ans comme membre honoraire. La filiation de ses propres enfants est lue d’après l’ordre des noms du faire-part.'),
 (965681, None, False, 'Lucienne', 'FRITZ', 'F', None, None, '', 'EML9', 'L’avis du 23 décembre 2022 la nomme comme épouse d’Eugène Leydinger.'),
 (965682, None, False, 'Charles', 'VIDEAU', 'M', None, None, '', 'MV14 EML10 EML22', 'Deux arbres proposent un second mariage d’Emma Ritchen avec Charles Videau en 1951. Le relevé du mariage reste à retrouver.'),
 (965683,960003,False,'Jean Charles','LEYDINGER','M',('4 SEP 1932','Kaltenhouse'),('20 AUG 2015','Gœrsdorf'),'Ouvrier à la retraite','CIV29J EML11 EML12 LY8 EML13 EML14 EML15','L’acte de Gœrsdorf n° 20 nomme ses parents François Adam Leydinger et Mathilde Bossenmeyer et son épouse Marguerite Blaes. Le décès a eu lieu le 20 août 2015 à 21 h 50. Le 21, jour indiqué par l’avis familial pour le décès, est celui de la déclaration. L’année 1957 reste à vérifier pour le mariage.'),
 (965684, None, False, 'Marguerite', 'BLAES', 'F', ('8 APR 1933', 'Provins (Seine-et-Marne)'), ('17 MAY 2022', 'Haguenau'), '', 'CIV28D EML24 EML25 EML26 EML27 EML28 EML29 EML30 CIV29J', 'La paroisse écrit Bleez. Le décès de Marguerite Blaes, n° 410 à Haguenau, concorde avec le jour de son anniversaire relevé à Gries et la date de décès paroissiale. L’acte de décès de leur fils Adrien en 2022 nomme Marguerite Blaes et Jean Charles Leydinger.'),
 (965685,964232,False,'Adrien Robert','LEYDINGER','M',('15 FEB 1958','Creutzwald-la-Croix'),('5 APR 2022','Contamine-sur-Arve (Haute-Savoie)'),'Retraité','CIV28D EML31 EML32 EML28','Le décès n° 188 nomme Jean Charles Leydinger et Marguerite Blaes. Il confirme l’orthographe Blaes.'),
 (965686, 964232, True, 'Béatrice Annelyse', 'LEYDINGER', 'F', ('18 APR 1959', 'Creutzwald'), ('30 JUN 2013', 'Rodez (Aveyron)'), '', 'EML31 EML33 LY8', 'Le fichier de l’Insee écrit Annelyse et donne Rodez, acte n° 441. Un arbre écrit Annelise. Les deux arbres proposent une Béatrice née en 1959, avec des lieux de décès qui divergent. La filiation reste à vérifier.'),
 (965687, 964232, True, 'Angèle Liliane', 'LEYDINGER', 'F', ('7 JUL 1960', 'Freyming-Merlebach'), ('23 APR 2015', 'Metz-Tessy (Haute-Savoie)'), '', 'EML31 EML34 EML28', 'Dans la recherche par les parents Jean Charles Leydinger et Marguerite Blaes, l’arbre de Micka67 indique les deux prénoms et l’année 1960. Le décès n° 314 à Metz-Tessy permettrait de vérifier la filiation.'),
])
unions.extend([
 (964230, 965680, 965681, None, None, 'EML9'),
 (964231, 965682, 960007, '1951', 'Puttelange-aux-Lacs', 'MV14 EML10 EML22'),
 (964232, 965683, 965684, '1957', None, 'EML28 EML29 EML30 EML24 EML25'),
])

# L’avis cite ensemble les enfants et leurs conjoints. La mère n’est pas précisée.
unions.append((964233,965680,None,None,None,'EML9'))
people.append((965694,964233,False,'Sébastien','LEYDINGER','M',None,None,'','EML9','Son nom figure parmi les enfants et leurs conjoints dans l’avis d’Eugène.'))
for i,prenom,compagnon,nom in [(965688,'Patricia','Jean-Luc','NEUMANN'),(965690,'Erika','Jean-Paul','SINGER'),(965692,'Kathia','Eric','RODEWALD')]:
    people.append((i,964233,True,prenom,nom,'F',None,None,'','EML9','Probablement la fille d’Eugène. Le faire-part réunit les enfants et leurs conjoints sous une même rubrique. Seul le nom du couple y est indiqué.'))
    people.append((i+1,None,False,compagnon,nom,'M',None,None,'','EML9','Cité avec '+prenom+' dans l’avis de la famille d’Eugène Leydinger.'))
    relations.append((i,i+1,'Conjoint cité','Conjointe citée','EML9'))
for i,prenom in enumerate(('Timothé','Kenjy','Candice','Wendy'),965695):
    people.append((i,None,False,prenom,'','U',None,None,'','EML9','Le faire-part nomme les quatre arrière-petits-enfants d’Eugène sans préciser leurs noms de famille ni leurs parents.'))
    relations.append((965680,i,'Arrière-petits-enfants','Arrière-grand-père','EML9'))


# Autour du restaurateur de Saint-Avold et de Julie Kupper.
people.extend([
 (965699,930005,True,'Jacques Albert','ALBRECHT','M',('23 JUL 1942','Saint-Avold'),('30 JUL 2019','Saint-Malo (Ille-et-Vilaine)'),'Adjudant-chef des sapeurs-pompiers professionnels','YKM33 YKM34 YKM35 YKM36 YKM37 YKM38 YKM32','Ses collègues saluent plus de quarante ans de service à Saint-Avold. Les prénoms de Luciana et de leurs deux fils dans le faire-part concordent avec la généalogie de Jean-Jacques. L’acte n° 785 de Saint-Malo permettrait de contrôler sa filiation.'),
 (965700,None,False,'Luciana','DELLA PIETRA','F',None,None,'','YKM33 YKM34 YKM35 YKM36','Le faire-part nomme Luciana Albrecht, épouse de Jacques. Le nom de naissance vient de l’arbre de Jean-Jacques.'),
 (965701,964234,False,'Jean-Jacques','ALBRECHT','M',None,None,'','YKM34 YKM35 YKM36 YKM33','L’avis de 2019 le nomme avec Fabrice. Son arbre décrit les métiers de son grand-père Jacques et ses deux mariages.'),
 (965702,964234,False,'Fabrice Albino Norbert','ALBRECHT','M',None,None,'','YKM35 YKM34 YKM36 YKM33','Les trois prénoms sont ceux de la fiche de son frère. Le faire-part de 2019 ne donne que Fabrice.'),
 (965703,None,False,'Sandrine Marie-Noëlle','RAPP','F',None,None,'','YKM34 YKM36 YKM44','Le faire-part nomme Sandrine. Les autres prénoms et son nom de famille figurent dans l’arbre de Jean-Jacques.'),
 (965704,None,False,'Claire','','F',None,None,'','YKM34 YKM35 YKM36','Le faire-part cite les fils Jean-Jacques et Fabrice, puis leurs épouses Sandrine et Claire. Le lien avec Fabrice est déduit de cet ordre et du nom de la femme de Jean-Jacques.'),
 (965705,964235,True,'Rafael Henri Jacques','ALBRECHT','M',None,None,'','YKM34 YKM36 YKM44','Petit-enfant de Jacques dans le faire-part. L’arbre de Jean-Jacques permet de le situer parmi ses enfants.'),
 (965706,964235,True,'Faustine Marie-Pia Luciana','ALBRECHT','F',None,None,'','YKM34 YKM36 YKM44','Petite-fille de Jacques dans le faire-part. Jean-Jacques la mentionne parmi ses enfants.'),
 (965710,None,False,'Jacques','ALBRECHT','M',('10 MAR 1844','Guerting'),('26 OCT 1917','Guerting'),'Cultivateur, journalier puis employé ferroviaire selon Édouard Jacobs','YKM39 YKM31 YKM41 YKM42','Père probable du restaurateur de Saint-Avold. Les annonces de novembre 1937 désignent Marie Anne Thiel comme veuve de Jacques Albrecht.'),
 (965711,964237,True,'Marie Anne','THIEL','F',('19 DEC 1863','Varsberg'),('9 NOV 1937','Merlebach'),'Journalière selon Édouard Jacobs','KUX19 KUX20 KUX66 KUX67 YKM41 YKM42 YKM43 YKM31 YKM39','Les deux journaux donnent les prénoms Marie-Anne et Anne-Marie. La chronique en allemand la présente comme la mère de l’aubergiste Albrecht de Saint-Avold. La table de Merlebach réunit ses deux noms, Thiel et Albrecht, au n° 76 du 9 novembre 1937. Ce mardi correspond au jour indiqué dans la presse pour sa mort à l’hospice Sainte-Élisabeth.'),
 (965712,964238,True,'Auguste','ALBRECHT','M',('8 JUL 1887','Varsberg'),('28 APR 1898','Guerting'),'','YKM39 YKM40 YKM31 KUX68 KUX69','Les recherches par les noms de Jacques Albrecht et de Marie Anne Thiel retrouvent une naissance en 1887 et un décès en 1898. Auguste est né sept ans avant le mariage. Les actes permettraient de vérifier le lien paternel et une éventuelle reconnaissance.'),
 (965713,None,False,'Mathieu','THIEL','M',None,None,'','YKM43','Père proposé pour Marie Anne Thiel, née à Varsberg en décembre 1863.'),
 (965714,None,False,'Marie Thérèse','RIHM','F',None,None,'','YKM43','Mère proposée pour Marie Anne Thiel par Édouard Jacobs.'),
 (965715,None,False,'Sophie','BECKER','F',None,None,'','YKM31','Une première union du restaurateur de Saint-Avold est donnée à Cologne le 28 juin 1922. Le registre reste à retrouver.'),
 (965716,None,False,'Catherine','BAUER','F',None,None,'','YKM39','D’après Édouard Jacobs, elle aurait épousé Jacques Albrecht à Guerting en 1871, avant le mariage de celui-ci avec Marie Anne Thiel.')
])
for i,prenom in enumerate(('Pierre-Malo','Chloé','Pol-Louis'),965707):
    people.append((i,None,False,prenom,'','U',None,None,'','YKM36','Le faire-part nomme les cinq petits-enfants de Jacques sans préciser leurs parents.'))
    relations.append((965699,i,'Petits-enfants','Grand-père','YKM36'))
relations.extend([
 (965702,965704,'Épouse possible','Époux possible','YKM34 YKM36'),
 (965710,965716,'Première épouse possible','Époux possible','YKM39'),
 (930020,965715,'Première épouse possible','Époux possible','YKM31')
])
unions.extend([
 (964234,965699,965700,None,None,'YKM36 YKM34 YKM35'),
 (964235,965701,965703,None,None,'YKM34 YKM36'),
 (964236,965710,965711,'30 JUL 1894','Varsberg','KUX67 YKM39 YKM43 YKM31 YKM41 YKM42'),
 (964237,965713,965714,None,None,'YKM43'),
 (964238,None,965711,None,None,'YKM40 YKM43')
])

# Les enfants possibles d’André Kupper et Suzanne Vachs après Nicolas (famille 22).
# Les noms des parents et conjoints saisis dans les recherches Filae restent masqués.
people.extend([
 (965717,22,True,'André','KUPPER','M',('1874',''),None,'','KUX10','En cherchant les enfants d’André Kupper et de Suzanne Vachs, on retrouve un décès au nom d’André, né en 1874. Le lien avec le couple reste à vérifier dans l’acte.'),
 (965718,22,True,'Pierre','KUPPER','M',('1875',''),('27 NOV 1947','Merlebach'),'','KUX11 KUX16 KUX28 KUX29 KUX30 KUX31 KUX27 KUX89 KUX80', 'Le relevé du décès de 1947 est le seul à réunir les noms proposés pour ses parents et son épouse Suzanne Hector. Le mariage de 1907 se retrouve par les deux époux seuls. La table de Merlebach donne le décès n° 96. La filiation reste à confirmer, car un autre Pierre, né en 1863, est aussi rattaché à André et Suzanne Vachs. Le compte rendu de la fête du 27 mai 1934 emploie son prénom pour désigner la médaillée née Hector. Deux listes donnent à celle-ci son propre prénom, Suzanne.'),
 (965719,22,True,'Élisabeth','KUPPER','F',('1877',''),('1953',''),'','KUX12 KUX17 KUX50 KUX51','Les recherches par André Kupper et Suzanne Vachs retrouvent une Élisabeth née en 1877. Avec les prénoms Jean Pierre pour son mari, on retrouve un mariage en 1907 et un décès en 1953. Les actes permettraient de vérifier cette filiation et de connaître le nom de famille de l’époux.'),
 (965720,22,True,'Barbe','KUPPER','F',('1878',''),None,'','KUX13','Le relevé de décès retrouvé par les noms d’André Kupper et de Suzanne Vachs donne 1878 comme année de naissance de Barbe. Sa filiation reste à confirmer.'),
 # La famille 930006 réunit déjà Pierre, né en 1863, et Madeleine Becker.
 (965721,930006,True,'Anne','KUPPER','F',('1908',''),None,'','KUX15 KUX49 KUX48 KUX14','Une naissance de 1908 au prénom d’Anne se retrouve avec Pierre Kupper et Madeleine Becker comme parents, y compris en cherchant les deux prénoms Madeleine Hélène. L’acte reste à lire pour confirmer cette filiation.'),
 (965722,None,False,'Suzanne','HECTOR','F',('1874',''),('7 JUL 1951','Merlebach'),'','KUX29 KUX28 KUX30 KUX31 KUX32 KUX33 KUX27 KUX80 KUX34 KUX87 KUX88 KUX89', 'En 1934, Le Messin compte six enfants chez Pierre Kupper et Suzanne, inscrite sous le nom de Hecktor parmi les mères décorées de la médaille de bronze de la Famille française. Son décès figure deux fois dans la table de Merlebach, sous Hector et sous Kupper, au même n° 88. Le 27 mai à 11 h 30, les écoliers récitent des poèmes et chantent dans la salle des séances de la mairie de Merlebach. Le compte rendu du 30 mai donne à la dernière des trois médaillées de bronze le nom de son mari, Pierre Kupper, puis son nom de naissance, Hector, et le nombre de ses enfants, six.'),
 (965723,None,False,'Jean Pierre','','M',None,None,'','KUX17 KUX50 KUX51','Époux possible d’Élisabeth Kupper. Les recherches sur le mariage de 1907 et le décès de 1953 aboutissent avec ces deux prénoms pour le conjoint. Les résultats publics ne donnent pas son nom de famille.'),
])

# Les six enfants proposés pour le foyer de Pierre Kupper et Suzanne Hector.
# Les dates complètes du fichier des décès reposent sur le rapprochement des prénoms et années.
people.extend([
 (965724,964239,True,'Amélie','KUPPER','F',('12 MAY 1908','Hoste'),('11 NOV 1986',FM),'','KUX34 KUX41 KUX42 KUX43 KUX44 KUX40','Les bans paraissent le 21 août 1929. Deux jours plus tard, la table de Merlebach inscrit Amélie et Casimir Léon Sworacki sous le n° 31. Le relevé du mariage suggère une fille de Pierre Kupper et de Suzanne Hector. L’année 1908 concorde avec celle de la défunte de Freyming-Merlebach, acte n° 367. Ce rapprochement reste à vérifier.'),
 (965725,964239,True,'Eugène','KUPPER','M',('16 SEP 1909','Loupershouse'),('30 MAR 1981',FM),'','KUX34 KUX45 KUX46 KUX40','Le mariage n° 46 avec Catherine Walczak se retrouve en cherchant Pierre Kupper et une mère du nom de Hector. Le prénom et l’année de naissance concordent avec ceux du défunt de Freyming-Merlebach, acte n° 123. Les actes permettraient de confirmer la filiation et l’identité du défunt.'),
 (965726,964239,True,'Nicolas','KUPPER','M',('25 DEC 1910','Merlebach'),('27 MAR 1975',FM),'Mineur à Merlebach en 1933','KUX5 KUX6 KUX7 KUX34 KUX35 KUX40 KP11 KUX79','Les bans du 11 novembre 1933 donnent son métier. Le mariage n° 57 avec Marie Hedwige Momper est relevé pour un Nicolas né en 1910. Sa filiation avec Pierre Kupper et Suzanne Hector reste à confirmer. En juillet 1939, il signe une annonce à la cité Cuvelette et nomme son épouse. L’année de naissance concorde avec celle du défunt de Freyming-Merlebach, acte n° 111.'),
 (965727,964239,True,'Aloyse','KUPPER','M',('1 MAY 1912','Loupershouse'),('14 NOV 1986','Metz'),'','KUX34 KUX40','La recherche par Pierre Kupper et Suzanne Hector donne un Aloyse né en 1912. Le fichier des décès porte la forme Aloys pour le défunt de Metz, acte n° 2049. L’identité et la filiation restent à vérifier.'),
 (965728,964239,True,'Auguste','KUPPER','M',('1914',''),None,'','KUX34','En cherchant les enfants de Pierre Kupper et de Suzanne Hector, on retrouve un Auguste né en 1914. Sa filiation reste à vérifier dans les registres.'),
 (965729,964239,True,'Étienne','KUPPER','M',('14 DEC 1916','Merlebach'),('11 MAR 1989','Saint-Avold'),'','KUX34 KUX40','La recherche par les noms de Pierre Kupper et de Suzanne Hector retrouve un Étienne né en 1916. L’année concorde avec celle du défunt de Saint-Avold, acte n° 115. La filiation et le rapprochement restent à confirmer.'),
])

people.extend([
 (965730,None,False,'Casimir Léon','SWORACKI','M',None,None,'Mineur en 1929','KUX42 KUX43 KUX44','La publication des bans avec Amélie Kupper donne son métier. Les deux époux figurent dans la table de Merlebach le 23 août 1929, sous le n° 31.'),
 (965731,None,False,'Marie Hedwige','MOMPER','F',('10 SEP 1917','Merlebach'),('18 DEC 2015',FM),'','KUX5 KUX6 KUX36 KUX37 KUX38 KUX79','Marie Hedwig dans la table des naissances de Merlebach et dans le fichier des décès. Les bans de 1933 la disent de Freyming. En juillet 1939, son époux Nicolas Kupper la nomme Hedwig, née Momper. Elle meurt le jour du 82ᵉ anniversaire de leur mariage, acte n° 207.'),
 (965732,None,False,'Catherine','WALCZAK','F',None,None,'','KUX45 KUX46 KUX54','Le mariage de Catherine et d’Eugène Kupper porte le n° 46 à Merlebach. Un relevé de décès suggère que leur fils, né en 1938, portait le prénom de son père.'),
 (965733,964241,True,'Romain','SWORACKI','M',('11 JUL 1928','Merlebach'),('24 OCT 2014','Forbach'),'','KUX52 KUX53 KUX43 KUX44','Le relevé de décès retrouvé avec Casimir Sworacki et Amélie Kupper comme parents donne 1928 pour année de naissance. Le défunt de Forbach, acte n° 359, est né à Merlebach avant leur mariage. Son acte de naissance permettrait de vérifier sa filiation.'),
 (965734,964242,True,'Marcel Nicolas','KUPPER','M',('28 SEP 1936','Merlebach'),('16 JUN 2018','Forbach'),'','KUX8 KUX9 KUX39','La table des naissances donne Marcel au n° 138. Le fichier des décès donne les deux prénoms et la même date de naissance, acte n° 281 à Forbach. Le relevé retrouvé par les noms de Nicolas Kupper et de Marie Hedwige Momper suggère une filiation à confirmer.'),
 (965735,964243,True,'Eugène','KUPPER','M',('13 MAY 1938','Merlebach'),('14 JUN 2010','Sarreguemines'),'','KUX54 KUX40','Un décès d’Eugène, né en 1938, se retrouve en cherchant Eugène Kupper et Catherine Walczak comme parents. L’année correspond à celle du défunt de Sarreguemines, acte n° 244. Sa filiation reste à vérifier.'),
])
unions.extend([
 (964239,965718,965722,'1907',None,'KUX28 KUX29 KUX30 KUX27'),
 (964240,965723,965719,'1907',None,'KUX50 KUX51 KUX17'),
 (964241,965730,965724,'23 AUG 1929','Merlebach','KUX43 KUX44 KUX42 KUX41'),
 (964242,965726,965731,'18 DEC 1933','Merlebach','KUX6 KUX5 KUX35 KUX36'),
 (964243,965725,965732,'31 OCT 1934','Merlebach','KUX46 KUX45'),
])


# Deux fils du ménage de Wehrden. Seule la branche de Johann Peter mène vers Joséphine.
# Le décret de 1923 établit le lien de Georges à Pierre Émile. Le nom de la mère vient du relevé de Burg.
BOUS_TR='Bous (Sarre)'
DIFF_TR='Differten (Sarre)'
FRW_TR='Friedrichweiler (Sarre)'
people.extend([
 (965736,336,True,'Nikolaus','TRUNTZLER','M',('13 JUL 1738',WE),('20 APR 1782',BOUS_TR),'','JGT2 JGT1 JGT3 TJ672','Dans le relevé de Kurt Grathwohl, Nikolaus et Johann Peter, l’ancêtre présumé de Joséphine, sont deux des huit enfants du couple de Wehrden. La parenté avec la branche de Bous reste à confirmer dans les registres.'),
 (965737,None,False,'Katharina','AUGUSTIN','F',('2 MAY 1748',BOUS_TR),('3 AUG 1786',BOUS_TR),'','JGT3 JGT2 JGT4','Son mariage et son décès sont situés à Bous. L’arbre de Kurt Grathwohl donne pour parents Joes Georg Augustin et Margaretha Wilhelm.'),
 (965738,964244,True,'Georg','TRUNTZLER','M',('24 SEP 1774',BOUS_TR),('9 DEC 1815',DIFF_TR),'','JGT4 JGT2 JGT3 JGT5','Le relevé place sa naissance à Bous, son mariage à Wadgassen et la naissance de son fils Johann à Differten.'),
 (965739,None,False,'Katharina','HAHN','F',('1 MAY 1771',DIFF_TR),('11 JAN 1844',DIFF_TR),'','JGT5 JGT4 JGT6','L’arbre de Kurt Grathwohl donne la même localité pour sa naissance et son décès, à soixante-douze ans. Il y situe aussi la naissance de son fils Johann.'),
 (965740,964245,True,'Johann','TRUNTZLER','M',('18 FEB 1802',DIFF_TR),('24 AUG 1880',''),'','JGT6 JGT4 JGT5 JTR4','Peter Burg écrit Johann Trunzler et donne Johanna Bersal pour mère de leur fils Nikolaus, mineur à Differten. Les dates de Johann viennent de l’arbre de Grathwohl.'),
 (965741,None,False,'Johanna','BERSAL','F',('28 MAR 1815',DIFF_TR),('25 MAR 1887',''),'','JGT7 JGT6 JTR4','Johanna figure sous son nom de naissance dans la notice de sa belle-fille Anna Maria Lorson. Le relevé de Grathwohl situe son décès trois jours avant ses 72 ans.'),
 (965742,964246,True,'Nikolaus','TRUNZLER','M',('14 JUN 1846',DIFF_TR),None,'Mineur','JTR4 JGT8 JGT9 JTR11 JTR9','À Differten, le relevé de Friedrichweiler le dit mineur. On retrouve en Moselle trois naissances en cherchant Nicolas Trunzler et Anne Marie Lorsong. L’année de naissance approximative du père, 1846, concorde.'),
 (965743,974339,True,'Anna Maria','LORSON','F',('28 JUN 1844',FRW_TR),('17 NOV 1917',''),'','JTR4 JTR32 JGT9 JGT8 JTR11','Fille de Peter Lorson et de Barbara Lorson selon Peter Burg. Les recherches à Petite-Rosselle donnent à la mère des trois filles la forme Anne Marie Lorsong, avec un g final.'),
 (965744,964247,True,'Georges','TRUNZLER','M',('10 JAN 1882',FRW_TR),None,'Mineur, ancien soldat de la Légion étrangère','JTR2 JTR1 JTR3 JTR4 JGT10 JGT8 JTR7 JTR15 JTR16 JTR20','À Jœuf, Georges est naturalisé le 20 février 1923. La feuille le nomme « Geroges », rectifié en Georges dans le répertoire. Elle donne aussi la date et le lieu de naissance de son fils Pierre Émile. Les deux dates coïncident avec celles de Georg et de Peter Emil chez Peter Burg, qui indique le métier de mineur et le nom de sa femme. Le décret ne nomme ni ses parents ni son épouse. En avril, la publication des bans d’un machiniste du même nom et de Catherine Julienne Reuland à Jœuf ouvre une piste. Il manque le mariage pour les identifier.'),
 (965745,964253,True,'Victorine','KREBS','F',('9 JAN 1888','Créhange'),None,'Domestique','JTR4 JTR10 JTR12 JTR8 JTR7','Viktorina dans le relevé de Friedrichweiler, domestique à Saint-Avold. La recherche par Jean Michel Krebs et Anne Lauer à Créhange retrouve une naissance en 1888. La date complète vient du relevé sarrois. Un arbre mentionne aussi un divorce, sans date vérifiée.'),
 (965746,964248,True,'Nikolaus','TRUNZLER','M',('7 FEB 1910',''),None,'','JTR4 JTR2','Le relevé de Friedrichweiler le place avant Peter Emil. Seul ce dernier apparaît sur la feuille de 1923. L’absence de Nikolaus dans le décret ne renseigne pas sur son sort.'),
 (965747,964248,True,'Pierre Émile','TRUNZLER','M',('13 MAR 1911',FRW_TR),None,'','JTR2 JTR3 JTR4 JTR17 JTR18 JTR19','Le décret de 1923 établit qu’il est le fils de Georges. Le lien avec Victorine Krebs repose sur le relevé de Peter Burg. Sous le prénom Peter Emil, celui-ci indique un mariage le 19 août 1933 à Jœuf, puis un divorce le 30 octobre 1946 devant le tribunal de Briey. L’épouse reste à identifier. On ignore si l’Émile Trunzler de onze ans dont parle le journal de juillet 1922 est le fils de Georges.'),
 (965748,964247,True,'Nikolaus','TRUNZLER','M',('19 NOV 1870',DIFF_TR),('1926',''),'','JTR4 JGT8','Il porte le prénom de son père. Le relevé de Friedrichweiler donne son mariage avec Maria Baltus en octobre 1895.'),
 (965749,None,False,'Maria','BALTUS','F',('5 DEC 1867',FRW_TR),('1937',''),'','JTR4 JTR33 JTR45 JTR44 JTR35 JTR37','Probablement la veuve Maria Trunzler au n° 67 à Friedrichweiler en 1927. Le nom du mineur inscrit au même numéro est aussi celui de son gendre Albert Louis selon le relevé de Peter Burg.'),
 (965750,964247,True,'Barbara','TRUNZLER','F',('24 MAR 1872',DIFF_TR),('6 JUN 1872',''),'','JTR4 JGT8','Le relevé sarrois mentionne deux petites filles du même prénom dans la famille. Celle-ci meurt à deux mois.'),
 (965751,964247,True,'Maria','TRUNZLER','F',('16 APR 1873',''),('6 APR 1874',''),'','JTR4 JGT8','Elle meurt dix jours avant son premier anniversaire selon Peter Burg. Une autre Maria naît en 1877.'),
 (965752,964247,True,'Georg','TRUNTZLER','M',('10 JAN 1875',WA),('10 JUN 1876',WA),'','JGT11 JGT8 JGT10 JTR4','Kurt Grathwohl distingue deux Georg nés le 10 janvier, à sept ans d’écart. Le premier, mort à dix-sept mois, manque dans la liste des huit enfants de Peter Burg. Son existence reste à vérifier sur l’acte.'),
 (965753,964247,True,'Marie','TRUNZLER','F',('15 JAN 1877','Petite-Rosselle'),('22 MAR 1935',FRW_TR),'','JTR11 JTR9 JTR4 JTR5','La recherche par les deux parents donne une Marie en 1877. Peter Burg situe la naissance de Maria à Saint-Charles-Haut, sur le territoire de Petite-Rosselle. Il précise que son mari était bûcheron.'),
 (965754,None,False,'Johann','LORSON','M',('14 MAR 1869',FRW_TR),('16 DEC 1958',FRW_TR),'Bûcheron','JTR4','Le relevé nomme Wilhelm Lorson et Anna Maria Ahr comme parents, tout comme pour Johann Peter Lorson, mari de Barbe.'),
 (965755,964247,True,'Barbe','TRUNZLER','F',('7 AUG 1879','Petite-Rosselle'),('9 AUG 1972',''),'','JTR11 JTR9 JTR4 JTR5','Barbara dans le relevé sarrois, née à Saint-Charles. Le relevé mosellan retrouve Barbe et Élisabeth la même année. Les deux actes restent à comparer.'),
 (965756,None,False,'Johann Peter','LORSON','M',('16 FEB 1877',''),('2 SEP 1938',''),'Mineur et ouvrier forestier','JTR4','Il serait le frère cadet de Johann Lorson. Peter Burg donne les mêmes parents aux deux époux des sœurs Trunzler.'),
 (965757,964247,True,'Élisabeth','TRUNZLER','F',('1879','Petite-Rosselle'),('20 APR 1881',''),'','JTR11 JTR9 JGT12 JTR4 JTR5','1879 dans les résultats de la recherche par les deux parents et chez Grathwohl. Peter Burg donne 1880 pour la naissance et le 20 avril 1881 pour le décès. Le rapprochement et l’année restent à vérifier.'),
 (965758,964247,True,'Anna Maria','TRUNZLER','F',('1 FEB 1884',FRW_TR),('APR 1959',''),'','JTR4 JTR32 JTR46 JTR36 JGT8','Le même relevé donne le 25 avril 1959 chez les Trunzler et le 5 chez les Remark. Date de naissance, parents et mariage concordent. La veuve Anna Remark du n° 68 en 1927 pourrait être elle. Vérifier le registre des décès.'),
 (965759,974342,True,'Johann','REMARK','M',('20 JUL 1880',''),('20 APR 1911',FRW_TR),'Mineur','JTR4 JTR32','Le relevé le dit fils de Peter Remark et Anna Burg. Il meurt cinquante-quatre jours après Johann Josef, le dernier des trois enfants de son ménage.'),
 (965760,None,False,'Jean Michel','KREBS','M',('ABT 1846',''),None,'','JTR12 JTR10 JTR4','Johann Michel dans le relevé de Friedrichweiler. L’année approchée vient du résultat de la recherche par Anne Lauer à Créhange en 1888.'),
 (965761,None,False,'Anne','LAUER','F',None,None,'','JTR10 JTR4 JTR12','Peter Burg donne Anna Lauer pour mère de Viktorina. On retrouve Victorine en cherchant les deux parents sous leurs prénoms français.'),
])
unions.extend([
 (964244,965736,965737,'15 FEB 1768',BOUS_TR,'JGT2 JGT3 JGT4'),
 (964245,965738,965739,'13 JUL 1794',WA,'JGT4 JGT5 JGT6'),
 (964246,965740,965741,'28 FEB 1840',None,'JGT6 JGT7 JTR4'),
 (964247,965742,965743,'28 APR 1870',WA,'JTR4 JGT8 JGT9 JTR11'),
 (964248,965744,965745,'20 FEB 1909',None,'JTR4 JTR7'),
 (964249,965748,965749,'24 OCT 1895',None,'JTR4'),
 (964250,965754,965753,'7 FEB 1907',None,'JTR4'),
 (964251,965756,965755,'10 OCT 1907',None,'JTR4'),
 (964252,965759,965758,'19 FEB 1906',None,'JTR4'),
 (964253,965760,965761,None,None,'JTR4 JTR10 JTR12'),
])



# Moyeuvre-Grande. Le faire-part de 2012 donne les liens maternels.
MOY_GRANDE='Moyeuvre-Grande'
people.extend([
 (965762,None,False,'Anne','STEFFEN','F',None,None,'','MGS28 MLE1 MLE2 MLE4 MLE6 MLE25','L’état civil de Moyeuvre-Grande nomme Anne Steffen et Jakob Leidinger comme parents d’Anna en 1912. Il reste à comparer ce couple au mariage de 1911 et aux autres naissances.'),
 (965763,964254,True,'Anna','LEIDINGER','F',('22 JUL 1912',MOY_GRANDE),None,'','MGS28 LY115 MLE2 MLE24','L’état civil confirme les parents du n° 183, Jakob (Jacques) Leidinger et Anne Steffen. Le rattachement au Jacques de Stiring-Wendel attend la comparaison avec le mariage des parents. La date de la table et la piste du décès en 1926 restent à contrôler sur les actes.'),
 (965764,964254,True,'Claire','LEIDINGER','F',('1914',MOY_GRANDE),('1915',MOY_GRANDE),'','MLE2 MLE3','Les relevés de Moyeuvre donnent la naissance de Claire en 1914 et un décès en 1915 avec les mêmes prénoms de parents dans la recherche.'),
 (965765,964254,True,'Otto Charles','LEIDINGER','M',('1915',MOY_GRANDE),('1915',MOY_GRANDE),'','MLE2 MLE3','La naissance et le décès apparaissent dans le relevé de 1915. La durée de sa vie reste à lire dans les actes.'),
 (965766,964254,True,'Edmond','LEIDINGER','M',('9 NOV 1917',MOY_GRANDE),('9 DEC 1976','Metz'),'Manœuvre en 1938','MLE17 MLE4 MLE2 MLE5 MLE6 MLE10 MLE11 MLE12 MLE8','Au moment de son mariage, il habite au n° 77 de la cité Saint-Robert. Son acte de décès à Metz porte le n° 2173. Les recherches sur son mariage et sa naissance concordent pour les prénoms de ses parents.'),
 (965767,964255,True,'Édouard Pierre','LEIDINGER','M',('20 NOV 1925',MOY_GRANDE),('10 FEB 1976','Briey'),'','MLE7 MLE26 MLE17','Le Messin donne le prénom de son père, Jacques. L’identité de ce dernier avec le frère de Jean reste à vérifier. Le journal ne donne pas le nom de la mère. Décès n° 37 à Briey.'),
 (965768,None,False,'Marcelle Marie','REIFER','F',('10 OCT 1921',MOY_GRANDE),('10 NOV 2012','Briey'),'','MLE19 MLE16 MLE15 MLE12 MLE10','Au n° 93 de la cité Saint-Robert en 1938. Médaille de bronze de la Famille française pour cinq enfants, annoncée en avril 1953. L’avis familial de novembre 2012 cite cinq enfants, des petits-enfants et des arrière-petits-enfants. Décès n° 345.'),
 (965769,964257,False,'Irène Jeannine','LEIDINGER','F',('9 FEB 1939',MOY_GRANDE),('25 JUL 2019','Thionville'),'','MLE16 MLE13 MLE20 MLE27','L’avis de Marcelle nomme Irène et son époux Tertuliano. La naissance d’Irène Jeannine est annoncée au n° 93 de la cité Saint-Robert. Acte du 10 février 1939, le lendemain de sa naissance. Décès n° 723.'),
 (965770,None,False,'Tertuliano','MASSALONGO','M',('23 DEC 1934','Vestenanova (Italie)'),('10 JUL 2018',MOY_GRANDE),'','MLE16 MLE22 MLE21','Époux d’Irène Leidinger dans le faire-part de sa belle-mère en 2012. Le fichier des décès indique Vestenanova en Italie pour sa naissance. Décès n° 119.'),
 (965771,964257,False,'Gisèle','LEIDINGER','F',None,None,'','MLE16','Fille de Marcelle Reifer, épouse d’André Titotto selon l’avis familial de 2012.'),
 (965772,None,False,'André','TITOTTO','M',None,None,'','MLE16','Époux de Gisèle Leidinger, cité dans le faire-part de Marcelle.'),
 (965773,964257,False,'Simone','LEIDINGER','F',None,None,'','MLE16','Fille de Marcelle Reifer, épouse de Richard Abbondanza selon l’avis familial de 2012.'),
 (965774,None,False,'Richard','ABBONDANZA','M',None,None,'','MLE16','Époux de Simone Leidinger, cité dans le faire-part de Marcelle.'),
 (965775,964257,False,'Raymond','LEIDINGER','M',None,None,'','MLE16 MLE27','Fils de Marcelle, époux de Joëlle selon l’avis familial de 2012. L’entrée Raymond Pierre Alfred, acte du 12 février 1941, reste à comparer avec cet avis.'),
 (965776,None,False,'Joëlle','','F',None,None,'','MLE16','Épouse de Raymond Leidinger. Son nom de naissance n’est pas indiqué dans l’avis de Marcelle.'),
 (965777,964257,False,'Alain','LEIDINGER','M',None,None,'','MLE16','Fils de Marcelle, époux de Nadine selon l’avis familial de 2012.'),
 (965778,None,False,'Nadine','','F',None,None,'','MLE16','Épouse d’Alain Leidinger. Son nom de naissance n’est pas indiqué dans l’avis de Marcelle.')
])
unions.extend([
 (964254,960016,965762,'1911',MOY_GRANDE,'MLE1 MLE2 MLE6'),
 (964255,960016,None,None,None,'MLE7 MLE17 MLE26'),
 (964256,965766,965768,'DEC 1938',MOY_GRANDE,'MLE12 MLE10 MLE11 MLE4 MLE9'),
 (964257,None,965768,None,None,'MLE16 MLE15 MLE13'),
 (964258,965770,965769,None,None,'MLE16'),
 (964259,965772,965771,None,None,'MLE16'),
 (964260,965774,965773,None,None,'MLE16'),
 (964261,965775,965776,None,None,'MLE16'),
 (964262,965777,965778,None,None,'MLE16')
])



# La feuille 7 du décret de décembre 1927 nomme aussi Gauthier (920003).
people.extend([
 (965779,None,False,'Nicolas','HEWENER','M',('9 APR 1890','Weiskirchen (Allemagne)'),None,'Mineur à Freyming','HWM2 HWM1 HWM3 HWM4 HWM5 VLW21 VLW22 ICR10 ICR11 ICR12','Le décret du 13 décembre 1927 situe sa naissance à Weiskirchen et son domicile à Freyming. Dossier 38999 X 27. Soldat au 165ᵉ régiment allemand, il est prisonnier des Britanniques à l’automne 1916. Le 26 août 1918, il passe au camp de Dorchester, en Angleterre.'),
 (965780,None,False,'Marie','KARRENBAUER','F',('8 MAY 1894','Altenkessel (Allemagne)'),None,'','HWM2 HWM1 HWM3 HWM4 HWM5 HWB1 HWB2','Née à Altenkessel, elle vit à Freyming avec Nicolas Hewener. En 1930, Le Messin, Le Lorrain et le Metzer freies Journal la nomment parmi les mères décorées pour cinq enfants. Les trois annonces portent sur la même médaille.'),
 (965781,964263,False,'Marie Anne','HEWENER','F',('17 FEB 1911','Freyming'),('7 FEB 1988','Saint-Avold'),'','HWM2 HWM4 HWM9','Première des cinq personnes inscrites comme enfants mineurs du couple en 1927. Son frère Laurent est mort dix jours avant elle, également à Saint-Avold. Acte de décès n° 60.'),
 (965782,964263,False,'Elfriede Marie','HEWENER','F',('15 AUG 1912','Freyming'),('31 MAR 1985','Freyming-Merlebach'),'','HWM2 HWM4 HWM10','Inscrite en deuxième position parmi les enfants dans le décret de 1927. Acte de décès n° 117.'),
 (965783,964263,False,'Laurent Jean','HEWENER','M',('3 JUN 1914','Freyming'),('28 JAN 1988','Saint-Avold'),'','HWM2 HWM4 HWM11','Troisième enfant cité dans le décret de 1927, entre Elfriede et Gauthier. Acte de décès n° 45.'),
 (965784,964263,False,'Marthe Jeanne Catherine','HEWENER','F',('24 JUN 1923','Freyming'),('14 FEB 1999','Metz'),'','HWM2 HWM4 HWM12','Dernière enfant citée dans le décret, après Gauthier. Elle avait quatre ans en décembre 1927. Acte de décès n° 331.')
])
unions.extend([
 (964263,965779,965780,None,None,'HWM2 HWM4 HWM5')
])


import siewiller
people.extend(siewiller.people)
unions.extend(siewiller.unions)
relations.extend(siewiller.relations)

people.extend(beauraing.people)
unions.extend(beauraing.unions)
relations.extend(beauraing.relations)

# Les annonces de naissance donnent un père, mais laissent la mère à vérifier.
people.extend([
 (960255,6,True,'Hildegarde Émilie','LEYDINGER','F',('27 OCT 1937','Merlebach'),None,'','LY3 LMP5 LMF75E', 'Le journal écrit Hildegard Emilie et la dit fille du mineur Émile Leydinger. La mère reste à vérifier. Son nom d’épouse est inconnu. Elle est douzième sur quatorze enfants dans la liste d’octobre 1937. Son père est le septième des huit mineurs cités.'),
 (960256,11,True,'Jean','KUPPER','M',('26 OCT 1908','Merlebach'),('25 OCT 1995',FM),'Employé de bureau en 1934','KUX3 KUX4 KUX18 KUX24 KUX25 KUX26 YKM3 YKM4 YKM5 RFB1 BMP18 BMP15 BMP20 BMP17 BMP14 BMP9 BMP10 LY14 KPF1 KPF2 KPF3 FKU3 BMP6 FKU14 FKU15 BADT2', 'Johann à la naissance, n° 129. Époux de Joséphine Marie Adt. Le relevé du mariage retrouvé par le nom des deux parents fait de Jean le second fils probable de Nicolas Kupper et Anne Pfeiffer. En 1934, le secrétaire de l’Œuvre des vieux militaires au 12 rue de Forbach porte le même nom. Ce sera l’adresse du faire-part d’Anne en 1937. Un Jean Kupper est aussi secrétaire des colombophiles de Merlebach. Son âge manque pour l’identifier avec certitude. Les 19 et 20 février 1937, deux comités citent un secrétaire nommé Jean Kupper. Son identification reste à établir. En octobre, deux journaux donnent le secrétariat de l’amicale de l’Est mosellan à J. Kupper, de Merlebach. L’initiale laisse ouverte la question de l’identité. Dans le palmarès du vol de Dijon publié le 18 juin 1936, le dixième prix revient à un Kupper de Merlebach. Le prénom manque. Un classement avec les prénoms aiderait à identifier le lauréat.'),
 (960257,None,False,'Joséphine Marie','ADT','F',('1906','Allemagne'),None,'Employée de maison à Merlebach','BMP14 BMP17 LY14 KPF1 KPF4','Épouse de Jean Kupper. L’année et le pays de naissance proviennent du relevé de mariage.'),
 (960258,None,False,'Robert','KUPPER','M',('16 JUL 1936','Freyming'),('2 DEC 2007','Fréjus'),'','BMP19 BMP1 BMP16','Fils d’un Jean Kupper selon la chronique des naissances de juillet 1936. La mère n’est pas donnée.'),
])
relations.extend([
 (960256,960258,'Fils possible','Père possible','BMP19 BMP1 BMP15'),
])

# Témoignage familial. Les noms d’usage sont indexés en plus des noms de naissance.
married_names={965949:'CROUVOISIER',960242:'BREYER',960287:'WUCHER',960283:'BREYER',960284:'SCHWARZ',960260:'BROS',960261:'BON',960268:'LEYDINGER'}
people.extend([
 (960259,3,False,'Emmanuel','LEYDINGER','M',None,None,'','FAM2 FAM3 FAM5 LY4 LV1','Frère de Chantal, Patrick, Christiane et Murielle. Avec Carine Reif, son épouse, il a deux enfants, Jonathan et Laura.'),
 (960260,3,False,'Christiane','LEYDINGER','F',None,None,'','FAM2 FAM3 LY4 LV1','Christiane Bros, née Leydinger, est la sœur de Chantal, Patrick, Emmanuel et Murielle. Elle et André ont trois enfants, Céline, Marc et Luc.'),
 (960261,3,False,'Murielle','LEYDINGER','F',None,None,'','FAM2 FAM3 LY4 LV1','Murielle Bon, née Leydinger, est la sœur de Chantal, Patrick, Emmanuel et Christiane. Elle et Bernard ont une fille, Hélène.'),
])


# Les avis de 2012 et 2026 identifient les filles et les autres enfants
# de Robert. Aucun parent intermédiaire n’est donné aux petits-enfants.
people.extend([
 (965596,964195,False,'Valérie','WUCHER','F',None,None,'Cogérante de la SCI Princesse Colombe en 2017','BRX6 YKM13 YKM15 YKM16','L’avis de Marianne Breyer la cite avec son mari François. Son nom de naissance apparaît dans l’annonce de la société. Robert est son père probable.'),
 (965597,None,False,'François','ZIEGER','M',None,None,'Cogérant de la SCI Princesse Colombe en 2017','BRX6 YKM15 YKM16','Il figure aux côtés de son épouse Valérie dans l’avis familial de mai 2012 et dans une annonce légale en juin 2017.'),
 (965598,964195,False,'Marianne','WUCHER','F',None,None,'','BRX6 YKM13','Elle porte le prénom usuel de sa mère. Son nom de naissance et celui de son époux figurent dans le faire-part de 2012. Le lien avec Robert reste probable.'),
 (965599,None,False,'Jean-Philippe','GRIETTE','M',None,None,'','BRX6','Nommé avec Marianne Wucher, son épouse, dans l’avis de décès de sa belle-mère en 2012.'),
 (965600,None,False,'Robert Arthur','WUCHER','M',('16 JUN 1938','Merlebach'),('10 MAR 2026','Bouzonville'),'','YKM13 WUC26 YKM14 BRX6','Décès n° 15. La famille annonce la cérémonie du 13 mars à Sainte-Croix de Bouzonville. Elle nomme Valérie et Marianne en tête des enfants et évoque une Marianne décédée en 2012. Le rapprochement avec les filles de Marie Anne Breyer est probable.'),
 (965601,None,False,'Anne-Marie','KAUFMANN','F',None,None,'','YKM13','Épouse de Robert Wucher au moment de son décès. La mère de ses enfants n’est pas précisée.'),
 (965602,964199,False,'Cindy','','U',None,None,'','YKM13','Le faire-part de mars 2026 cite Cindy parmi les enfants de Robert. Le nom de naissance et la mère ne sont pas précisés.'),
 (965603,964199,False,'Philippe','','U',None,None,'','YKM13','Le faire-part de mars 2026 cite Philippe parmi les enfants de Robert. Le nom de naissance et la mère ne sont pas précisés.'),
 (965604,964199,True,'Alain Robert','WUCHER','M',('14 FEB 1957','Freyming-Merlebach'),('17 JAN 2007','Nancy'),'','YKM13 YKM14 YKM22','Sur les trois décès au nom de Wucher dans le fichier de 2007, un seul porte le prénom Alain. En 2026, la famille de Robert cite un fils prénommé Alain décédé en 2007. L’identification avec Alain Robert, mort à Nancy à 49 ans, reste à contrôler dans l’acte n° 114.'),
])
for i,prenom in enumerate(('Marnie','Johnny','Clara','Carole'),965605):
    people.append((i,None,False,prenom,'','U',None,None,'','BRX6','Le faire-part de Marianne Breyer donne quatre prénoms de petits-enfants, sans nom de famille ni indication des parents.'))
    relations.append((960287,i,'Petits-enfants','Grand-mère','BRX6'))
unions.extend([
 (964195,None,960287,None,None,'BRX6'),
 (964196,965597,965596,None,None,'BRX6 YKM15'),
 (964197,965599,965598,None,None,'BRX6'),
 (964198,965600,965601,None,None,'YKM13'),
 (964199,965600,None,None,None,'YKM13')
])
for i in (965596,965598):
    relations.append((965600,i,'Fille possible','Père possible','BRX6 YKM13'))
married_names.update({965596:'ZIEGER',965598:'GRIETTE',965601:'WUCHER'})


# Trois foyers et six cousins de Nicolas. Les mariages ne sont pas datés.
married_names[965700]='ALBRECHT'
married_names[960263]='POPIELA-BROS'
people.extend([
 (960262,None,False,'André','BROS','M',None,None,'','FAM3','Époux de Christiane Leydinger et père de Céline, Marc et Luc.'),
 (960263,960081,False,'Céline','BROS','F',None,None,'Infirmière, identification probable','FAM3 FAM4 CEL1 CEL2','Céline Popiela-Bros est la fille de Christiane Leydinger et d’André Bros. Elle est la sœur de Marc et Luc et la mère d’Alexis et de Clémence.'),
 (960264,960081,False,'Marc','BROS','M',None,None,'','FAM3','Fils de Christiane Leydinger et d’André Bros. Frère de Céline et de Luc.'),
 (960265,960081,False,'Luc','BROS','M',None,None,'','FAM3','Fils de Christiane Leydinger et d’André Bros. Frère de Céline et de Marc.'),
 (960266,None,False,'Bernard','BON','M',None,None,'','FAM3','Époux de Murielle Leydinger et père d’Hélène.'),
 (960267,960082,False,'Hélène','BON','F',None,None,'','FAM3','Fille unique de Murielle Leydinger et de Bernard Bon.'),
 (960268,None,False,'Carine','REIF','F',None,None,'','FAM3 FAM5','Carine Leydinger, née Reif, est l’épouse d’Emmanuel et la mère de Jonathan et Laura.'),
 (960269,960083,False,'Jonathan','LEYDINGER','M',None,None,'','FAM3 FAM5','Fils d’Emmanuel Leydinger et de Carine Reif. Frère de Laura.'),
 (960270,960083,False,'Laura','LEYDINGER','F',None,None,'','FAM3 FAM5','Fille d’Emmanuel Leydinger et de Carine Reif. Sœur de Jonathan.'),
])
unions.extend([
 (960081,960262,960260,None,None,'FAM3'),
 (960082,960266,960261,None,None,'FAM3'),
 (960083,960259,960268,None,None,'FAM3 FAM5'),
])

# Seule la mère est identifiée dans le témoignage.
people.extend([
 (960271,960084,False,'Alexis','','U',None,None,'','FAM4','Enfant de Céline Popiela-Bros. Christiane Leydinger et André Bros sont ses grands-parents maternels.'),
 (960272,960084,False,'Clémence','','F',None,None,'','FAM4','Fille de Céline Popiela-Bros. Christiane Leydinger et André Bros sont ses grands-parents maternels.'),
])
unions.append((960084,None,960263,None,None,'FAM4'))

# Frères et sœurs de Marie Marguerite Metzinger, puis de sa mère, selon Philippe Pillet.
people.extend([
 (960301,271,False,'Agnès','METZINGER','F',('1685',''),('1748', ''),'','MZ2 MZ1 MZ16 MZ24 MZ25','Aînée des treize enfants. Elle épouse Nicolas Melling en 1707. Une étude parue dans Badische Heimat leur attribue huit enfants. Selon Izidor Cankar, son frère Valentin désigne deux de ses enfants, Jean et Marie, comme héritiers en mars 1759.'),
 (960302,271,False,'François Caspar','METZINGER','M',('1687',''),('1749', ''),'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960303,271,False,'Jean','METZINGER','M',('1689',''),('1746', ''),'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960304,271,False,'Jean Pierre','METZINGER','M',('1693',''),('1754', ''),'','MZ2 MZ1','Probablement le frère nommé Pierre qui reçoit la moitié de la maison en 1721.'),
 (960305,271,False,'Jean Nicolas','METZINGER','M',('1696',''),('26 JUN 1762','Sarrelouis (Saarlouis)'),'Tourneur selon barbaras','MZ2 MZ1 MZF4','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet. La fiche de barbaras donne le baptême le 4 avril 1696 à Saint-Avold, les noces avec Anne Marie Salomé le 10 février 1721 à Sarrelouis et la sépulture aux Augustins le 27 juin 1762. Un Valentin Feipel est témoin au mariage. Consulter les registres pour confirmer ces précisions.'),
 (960306,271,False,'Valentin','METZINGER','M',('19 APR 1699','Saint-Avold'),('12 MAR 1759', 'Ljubljana, Slovénie'),'Peintre','MZARS1 MZ14 MZ16 MZ1 MZ2 MZ4 MZ6 MZ17 MZ15 MZ18 MZ19 MZ20 MZ22 MZ23 MZ24','Baptisé avec son jumeau Jean-Philippe le jour de Pâques 1699. En 1727, il apparaît à Ljubljana. Le 9 mars 1759, il signe un testament en faveur de Jean et Marie Melling, enfants de sa sœur. Leurs noms succèdent au sien pour une maison et un jardin de Ljubljana. Izidor Cankar et la Galerie nationale identifient cette sœur à Agnès. Le registre de Saint-Nicolas le dit « pictor egregius », peintre éminent. Sous la graphie Menzinger, on lit le 12 mars, et non le 22 indiqué par la notice lorraine. Le répertoire de Ljubljana classe son testament à Menzinger, série I, boîte 10, fascicule 13, M 91. Sa parenté avec Marie Marguerite repose sur l’arbre de Philippe Pillet.'),
 (960307,271,False,'Jean-Philippe','METZINGER','M',('19 APR 1699','Saint-Avold'),None,'','MZ2 MZ1','Jumeau du peintre Valentin, baptisé le même jour.'),
 (960308,271,False,'Marie Barbe','METZINGER','F',('1701',''),None,'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960309,271,False,'Marie','METZINGER','F',('1704',''),('1722', ''),'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960310,271,False,'Charlotte','METZINGER','F',('1707',''),None,'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960311,271,False,'Henri','METZINGER','M',('1709',''),('1728', ''),'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960312,271,False,'Apolline','METZINGER','F',('1714',''),None,'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960313,543,False,'Marie Anne','GOUT','F',('1666',''),None,'','MZ3','Fille de l’échevin Valentin Gout selon l’arbre de Philippe Pillet.'),
 (960314,543,False,'Anne Barbe','GOUT','F',('1668',''),None,'','MZ3','Fille de l’échevin Valentin Gout selon l’arbre de Philippe Pillet.'),
 (960315,543,False,'Suzanne','GOUT','F',('1673',''),None,'','MZ3','Fille de l’échevin Valentin Gout selon l’arbre de Philippe Pillet.'),
 (960316,543,False,'Anne Elisabeth','GOUT','F',('1676',''),None,'','MZ3','Fille de l’échevin Valentin Gout selon l’arbre de Philippe Pillet.')
])

# Les mariages de Schalbach donnent les deux parents. Le prénom du baptisé
# de 1685 est explicite, contrairement à ceux des trois autres actes de Weyer.
people.extend([
 (960471,1475,True,'Grégoire','UNTEREINER','M',None,None,'','WYP13 WYP14 WYP16','Grégoire Onderainer, fils de Matthieu et d’Anne Marie Krum lors de son mariage en 1702. Anne Marguerite est dite sa veuve en avril 1711. Son rattachement à la famille des autres Untereiner reste proposé.'),
 (960463,1472,True,'Jean Pierre','PFEIFFER','M',None,None,'','WYP2 WYP11 WYP5','Joannes Petrus, baptisé le 29 avril 1685. L’acte nomme Hanns Adam Pfeiffer et Magdalena de Veckersviller. L’identité de Magdalena avec Madeleine Lehmann est probable. Conserver cette entrée séparée de Mathias et du Pierre marié en 1708 jusqu’à découverte d’un acte reliant leurs prénoms.'),
 (960464,1472,False,'Christienne','PFEIFFER','F',None,None,'','WYP6 WYP5 WYP3','Le 10 janvier 1708, elle épouse Michel Henrich. L’acte nomme les mêmes parents que pour Matthieu. Le baptême de 1687 ne donne Anna Christina que pour marraine.'),
 (960465,None,False,'Michel','HENRICH','M',None,None,'','WYP6','Le curé le dit jeune garçon, originaire d’Alsace.'),
 (960466,1472,False,'Pierre','PFEIFFER','M',None,None,'','WYP7 WYP5 WYP2','Fils de Jean Adam et de Magdelaine Leyman au mariage du 17 avril 1708. Il pourrait être le Jean Pierre baptisé en 1685. Son acte de mariage ne donne ni âge ni second prénom.'),
 (960467,None,False,'Catherine','SCHIRMAN','F',None,None,'','WYP7 WYP10','Fille de Pierre Schirman selon son mariage. Une Catherine Schirman est marraine de Jean Adam Pfeiffer en 1713. Son époux n’est pas nommé au baptême.'),
 (960468,736,False,'Anne Élisabeth','PFEIFFER','F',('28 JUL 1708',''),None,'','WYP8 WYP5','Née la veille du baptême. Ses parents habitent Veckersviller. Sa marraine, Anne Élisabeth Bürger de Weyer, lui donne ses deux prénoms. Le curé précise qu’elle ne sait pas écrire.'),
 (960469,736,False,'Mathieu','PFEIFFER','M',('7 DEC 1710',''),None,'','WYP9 WYP5','Né et baptisé le 7 décembre, il porte le prénom de son père. Le curé le dit fils de Mathieu et de Christienne, habitants de Veckersviller.'),
 (960470,736,False,'Jean Adam','PFEIFFER','M',('12 APR 1713',''),None,'','WYP10 WYP5','Né la veille de son baptême, d’après la lecture de la marge pâlie. Il porte les deux prénoms de son grand-père paternel. Le parrain et la marraine portent le nom de Schirman.'),
])
unions.extend([
 (960471,960471,1479,'7 FEB 1702','Veckersviller','WYP13'),
 (960464,960465,960464,'10 JAN 1708','Schalbach','WYP6'),
 (960466,960466,960467,'17 APR 1708','Schalbach','WYP7'),
])

# Les deux héritiers sont nommés dans le testament. Le prénom de leur mère
# provient des études biographiques. Garder leur filiation à vérifier.
people.extend([
 (960460,None,False,'Nicolas','MELLING','M',None,None,'Menuisier et sculpteur sur bois','MZ1 MZ16 MZ24 MZ25','Originaire de Sierck. Il épouse Agnès Metzinger en 1707. Leurs fils Christophe et Joseph sont cités parmi les huit enfants du couple dans Badische Heimat.'),
 (960461,960460,True,'Jean','MELLING','M',None,None,'','MZ19 MZ20 MZ16 MZ24 MZ25 MZ26','Janez dans le catalogue de Ljubljana. Le 9 mars 1759, leur oncle Valentin désigne Jean et Marie comme héritiers à parts égales. Les études le donnent pour fils d’Agnès et de Nicolas. Le mariage de Jean-Baptiste, fils de feu Nicolas, à Ljubljana en 1761 pourrait être le sien. La mère du marié n’est pas nommée.'),
 (960462,960460,True,'Marie','MELLING','F',None,None,'','MZARS1 MZARS3 MZ19 MZ20 MZ16 MZ24 MZ25 MZ30','Marija dans le catalogue de Ljubljana. Le testament la nomme avec Jean, tous deux enfants d’une sœur du peintre que Cankar identifie à Agnès. En janvier 1769, une Maria Melingin est marraine deux fois le même jour. Le registre ne dit pas si c’est elle. L’identité de la testatrice Maria Melling du 6 décembre 1799 à Ljubljana reste également à vérifier (SI AS 308, I, M 157).'),
])
unions.append((960460,960460,960301,'1707','Saint-Avold','MZ16 MZ25'))

# La parenté proposée avec les Pieper passe par les Metzinger de Saint-Avold.
# Pour les noces de 1759 le jour, le mois et le lieu divergent selon les études.
people.extend([
 (960474,960460,True,'Joseph','MELLING','M',('27 DEC 1724','Saint-Avold'),('23 DEC 1796','Strasbourg'),'Peintre de cour et maître de dessin','MZ7 MZ25 MZ34 MZ39 MZ40 MZ41 MZ42 MZ35 MZ45 MZ46 MZ47 MZ48','Fils du menuisier Nicolas. Une étude de sa famille donne pour mère Agnès Metzinger. La biographie allemande écrit Metzingen sans indiquer de prénom. Le lien aux Pieper reste à vérifier. En 1776, il écrit de Strasbourg à la margrave de Bade pour lui expliquer pourquoi il a ouvert une école. Il peint sa fille Marie-Louise au pastel. Son neveu et élève Antoine Ignace, fils de Christophe selon Richard Melling, travaille pour Hatice Sultan à Constantinople. Frédéric Hitzel a publié une transcription de plusieurs billets de la princesse.'),
 (960475,None,False,'Josepha','LENGELACHER','F',None,None,'','MZ7 MZ34 MZ42','Fille du sculpteur Ignace Lengelacher, épouse de Joseph Melling. Les sources s’accordent sur 1759. L’une indique le 6 février à Daxlanden, une autre le 6 août à Flaxlanden. L’acte de mariage reste à retrouver.'),
 (960476,960474,False,'Marie-Louise','MELLING','F',('16 OCT 1762','Karlsruhe (Allemagne)'),('23 FEB 1799',''),'Peintre et religieuse cistercienne','MZ34 MZ35 MZ36 MZ37 MZ38','Marie Luise dans les études allemandes. Élève de son père, elle entre en 1786 à l’abbaye de Lichtenthal et prend le nom de sœur Rosa. Elle peint deux grandes scènes au parloir. Son rapport de 1796 est cité à propos des négociations des religieuses pour préserver l’abbaye du pillage. Le lien avec les Pieper par les Metzinger reste hypothétique.'),
 (960477,960474,False,'Joseph Ignace','MELLING','M',('1764','Karlsruhe (Allemagne)'),('5 DEC 1817',''),'Peintre et professeur de dessin','MZ34 MZ43','Formé en Italie, il seconde son père à Strasbourg. À Rastatt, il enseigne aussi trois langues, l’italien, le français et l’anglais. Il quitte l’enseignement en 1814.')
])
unions.append((960474,960474,960475,'1759',None,'MZ7 MZ34 MZ42'))

# L’ajout marginal dans la table de Freyming nomme les deux parents de Léon Mank.
people.extend([
 (960273,964268,True,'Jacques','MANK','M',('1884','Allemagne'),('14 NOV 1948','Freyming'),'','MKP1 MKP2 MKP3 MKP5 MKP6 HWM5 HWM6 HWM7 HWM8 HWM13 MFR33 MFR34 MFR36 MFR47 MFR48 NMG3 NMG6 NMG5','Jakob au mariage. La carte des relevés de naissance indique Naßweiler. Son père aurait le même prénom et sa mère s’appellerait Barbe. Les listes de mars 1938 citent un Jacques Mank, ouvrier piqueur chez Sarre-et-Moselle à Freyming. L’identité de cet ouvrier avec le père de Léon reste à vérifier. Le faire-part indique 64 ans et associe les familles Mank et Walter aux obsèques du 17 novembre.'),
 (960274,964269,True,'Marie','MERCIER','F',('31 AUG 1888','Freyming'),('23 FEB 1967','Freyming'),'Servante','MKP1 MKP2 MKP3 MKP7 HWM5 MFR1 MFR37 MFR49 MFR50 MFR51 MFR54 MFR55 MFR56 MFR57','Maria lors de son mariage avec Jakob Mank en 1910. Les dates précises et la profession viennent de la généalogie d’Édouard Jacobs. L’année de naissance concorde avec le relevé de mariage. Le nom de naissance de sa mère reste à confirmer. Citée en 1930 avec sept enfants, puis à nouveau en 1950 dans les listes de la médaille de bronze de la Famille française.'),
])
unions.extend([
 (960085,960256,960257,'19 APR 1934','Freyming','LY14 KPF1 KPF3 KPF4 BMP17 BMP14'),
 (960086,960273,960274,'5 APR 1910','Freyming','MKP2 MKP3 MKP1'),
])



# Crouvoisier et Kintzig. Le foyer d’André Marcel reste distinct car seule la presse nomme son père.
people.extend([
 (965807,None,False,'Madeleine','SCHWARTZ','F',('1897',''),None,'','KTC11 KTC12 KTC13 KTC7 KTC8 KTC0 GLZ1 GLZ4','L’acte de Glatz du 22 février 1943 nomme Magdalena née Schwartz, épouse de Julius Joseph Crouvoisier, domiciliée à Wallisfurth. Il renvoie au mariage de Zoufftgen, n° 6 de novembre 1920. Elle serait la mère de Germaine Marie.'),
 (965808,964274,True,'Germaine Marie','CROUVOISIER','F',('10 AUG 1922','Carling'),('12 OCT 2001','Thionville'),'','KTC17 KTC5 KTC6 KTC7 KTC8 KTC10 KTC1 KTC0 KTC11 KTC12','Le relevé du mariage donne Hermine Marie, née en 1922. Le journal de 1953 et le fichier des décès donnent Germaine. La concordance avec la mariée de Thionville est probable. Décès n° 883. Les actes de 1922 et de 1941 doivent préciser son état civil et sa filiation.'),
 (965809,None,False,'Paul','KINTZIG','M',('16 JAN 1913','Apach'),('14 SEP 1984','Thionville'),'','KTC18 KTC5 KTC6 KTC8 KTC10 KTC0 KTC1','Les dates précises sont celles du Paul Kintzig de l’Insee, décès n° 712. Le relevé du mariage concorde pour le prénom et l’année de naissance. Le faire-part de 1946 le nomme comme père de Marcel.'),
 (965810,964275,True,'Paulette','KINTZIG','F',None,None,'','KTC0 KTC1 KTC10','Sœur de Marcel dans le faire-part de 1946. Il indique le seul prénom de Paulette et désigne les parents sous le nom de Paul Kintzig. L’identité de la mère reste à contrôler.'),
 (965811,964275,True,'Marcel','KINTZIG','M',None,('25 DEC 1946',''),'','KTC0 KTC1 KTC10','Mort à sept mois. Le journal nomme ses parents sous la forme M. et Mme Paul Kintzig. Le prénom de la mère est déduit du mariage et de la liste de 1953. La cérémonie est annoncée à Thionville, sans indication certaine du lieu du décès.')
])
unions.extend([
 (964274,965453,965807,'NOV 1920','Zoufftgen','KTC11 KTC12 KTC13 GLZ1 GLZ4'),
 (964275,965809,965808,'1941','Thionville','KTC5 KTC6 KTC7 KTC8 KTC10 KTC1')
])

# Freyming. Seule la ligne de Léon nomme directement ses parents.
people.extend([
 (965785,960086,True,'Jean Pierre','MANK','M',('17 JAN 1911','Freyming'),('2 SEP 1986','Forbach'),'','BMP20 MFR4 MFR6 MFR16 MFR31 MFR32 MFR41','Johann Peter dans la table, n° 10. Les prénoms de ses parents viennent du relevé. Le n° 11 du même jour fait de Marie Marguerite sa jumelle probable. L’index du décès, n° 353, cite Marie Joséphine Schwartz comme ex-conjointe.'),
 (965786,960086,True,'Marie Marguerite','MANK','F',('17 JAN 1911','Freyming'),None,'','BMP20 MFR6 MFR16 MFR19 MFR20 MFR21 MFR22 MFR23 MFR24','Maria Margareta, n° 11. Jumelle probable de Jean Pierre. Épouse de Gauthier Nicolas Ohlmann en 1931. Un décès au même nom figure le 18 mars 1932 à Freyming, n° 37. Le veuvage mentionné en 1938 renforce cette piste.'),
 (965787,960086,True,'Marie Élisabeth','MANK','F',('9 MAR 1912','Freyming'),None,'','BMP20 MFR16 MFR17','Dans la table, la ligne de Maria Elisabeth est intercalée entre les deux naissances de janvier 1911. Les relevés la rattachent à Jacques Mank et à Marie Mercier.'),
 (965788,960086,True,'Aloise','MANK','U',('5 MAR 1914','Freyming'),None,'','MKP1 MFR9 MFR10 MFR17','N° 59. Les recherches par le père et la mère font ressortir une naissance en 1914. Le prénom de l’enfant reste masqué. C’est la filiation la plus incertaine des sept.'),
 (965789,960086,True,'Nicolas Ferdinand','MANK','M',('5 MAR 1916','Freyming'),None,'','MKP1 MFR16 MFR17 MFR42','N° 29. Dans la table, le 5 mars revient deux fois de suite, en 1916 pour Nicolas Ferdinand et en 1914 pour Aloise. Les parents de Nicolas Ferdinand ressortent de l’index.'),
 (965790,960086,True,'Catherine','MANK','F',('25 APR 1920','Nassweiler (Allemagne)'),('9 JUL 2008','Béning-lès-Saint-Avold'),'','MFR13 MFR14 MFR29 MFR30 BRR5 BRR4 MKP6','La Catherine du relevé de mariage est née en Allemagne en 1920. Elle paraît correspondre à celle de l’Insee née à Nassweiler et décédée à Béning-lès-Saint-Avold, n° 6. Les noms de Jacques et de Mercier ressortent de la recherche avec Schouller.'),
 (965791,None,False,'Gauthier Nicolas','OHLMANN','M',('1911','Allemagne'),None,'','MFR19 MFR20 MFR22 MFR24 MFR25 MFR26 MFR38 MFR43','Époux de Marie Marguerite Mank en 1931, puis de Frieda Panter en 1938. L’Insee donne un Gauthier Nicolas dit Walter, né le 30 juin 1911 à Baltersweiler et mort le 19 juillet 2000 à Freyming-Merlebach. L’année et les prénoms concordent.'),
 (965792,None,False,'Frieda','PANTER','F',('1910','Allemagne'),None,'','MFR25 MFR26 MFR38 MFR39','À l’annonce de ses noces avec Gauthier Ohlmann, le journal la dit de Creutzwald. Le lieu de naissance précis reste à lire dans l’acte du 9 avril 1938.'),
 (965793,None,False,'Joseph','SCHOULLER','M',('1914','Moselle'),None,'','BRR4 BRR5 MFR29 MFR30 MFR40 MFR44 MKP6','Époux de Catherine Mank. Le Joseph né le 15 novembre 1914 à Woustviller et mort à Béning-lès-Saint-Avold le 22 mai 1986, n° 10, est un candidat. La ville du décès est également celle de Catherine en 2008.'),
 (965794,None,False,'Marie Joséphine','SCHWARTZ','F',None,None,'','MFR32 MFR31 MFR41','Citée comme ex-conjointe au décès de Jean Pierre Mank à Forbach en 1986. Les dates de leur union et de sa fin ne sont pas établies.')
])
unions.extend([
 (964264,965791,965786,'10 SEP 1931','Freyming','MFR19 MFR20 MFR21 MFR22'),
 (964265,965791,965792,'9 APR 1938','Freyming','MFR26 MFR25 MFR38 MFR39 MFR24'),
 (964266,965793,965790,'20 DEC 1940','Freyming','BRR4 BRR5 MFR29 MFR30 MFR40'),
 (964267,965785,965794,None,None,'MFR31 MFR32 MFR41')
])


# Lien par alliance. Les ascendants publiés par Édouard Jacobs restent à établir sur les actes.
_MFR_L='Lauterbach, Sarre, Allemagne'
_MFR_U='Ludweiler, Sarre, Allemagne'
people.extend([
 (965795,None,False,'Jacques','MANK','M',('ABT 1849',''),None,'','MFR47 MFR48 MKP2 NMG4 NMG38 NMG6','Père probable du marié de 1910. Le relevé du mariage contient un Jacques comme époux et un Jacques dans le rôle du père.'),
 (965796,None,False,'Barbe','','F',None,None,'','MFR47 MFR48 NMG5 NMG36 NMG37','Le prénom ressort des recherches sur le rôle du père et sur la mère du marié. Nom de naissance à vérifier.'),
 (965797,964270,True,'Pierre','MERCIER','M',('11 JAN 1864','Freyming'),('19 SEP 1937','Freyming'),'Forgeron, machiniste','MFR56 MFR54 MFR49 MFR58 MFR59','Le relevé familial cité par Édouard Jacobs donne onze enfants avec Maria Rouget. Il situe sa naissance neuf mois avant le mariage des parents, à vérifier sur l’acte de 1864.'),
 (965798,964271,True,'Maria','ROUGET','F',('29 NOV 1865',_MFR_L),None,'','MFR57 MFR54 MFR56 MFR49 MFR50 MFR51 MFR60 MFR61','Aussi transcrite Rouge. Ses prénoms et son nom proviennent du relevé familial de Lauterbach. L’index du mariage de Marie en 1910 retrouve le prénom Marie, sans confirmer les graphies Rouget ou Rouge.'),
 (965799,None,False,'Georges','MERCIER','M',('2 DEC 1820','Creutzwald'),('7 JUL 1889','Freyming'),'Jardinier','MFR58 MFR59 MFR56','D’après la généalogie d’Édouard Jacobs, fils de Joseph Mercier et de Marie Anne Renn.'),
 (965800,None,False,'Anne Élisabeth','SCHWARTZ','F',('16 APR 1836','Freyming'),('24 NOV 1918','Freyming'),'','MFR59 MFR58 MFR56','Fille de Joseph Schwartz et d’Anne Marie Penerat selon le relevé de Freyming cité par Édouard Jacobs.'),
 (965801,964272,True,'Josef','ROUGET','M',('8 JAN 1835',_MFR_L),('31 DEC 1874',_MFR_L),'Mineur à Lauterbach','MFR60 MFR61 MFR62','Le relevé de Lauterbach donne aussi la forme Rouge. Le mariage de Ludweiler apparaît à la famille 384 de la descendance de Hanß Festor.'),
 (965802,964273,True,'Barbara','KERNER','F',('14 MAR 1834',_MFR_L),('12 JAN 1909',_MFR_L),'','MFR61 MFR60 MFR62','Les deux généalogies donnent les mêmes parents, les mêmes dates de naissance, de mariage et de décès.'),
 (965803,None,False,'Michel','ROUGET','M',('26 JAN 1805','Merlebach'),('16 APR 1867',_MFR_L),'','MFR62 MFR60','La généalogie des Festor donne aussi la graphie Ruge et situe sa naissance à Merlenbach.'),
 (965804,None,False,'Catharina','BECKER','F',('20 SEP 1806',_MFR_L),('24 MAR 1867',_MFR_L),'','MFR62 MFR60','Mère de Josef d’après la famille 384. Le décès de Michel suit le sien de vingt-trois jours.'),
 (965805,None,False,'Michel','KERNER','M',('2 APR 1806',_MFR_L),('15 AUG 1873',_MFR_L),'','MFR62 MFR61','Père de Barbara selon le relevé familial. La généalogie des Festor lui attribue vingt-deux enfants de trois unions, nombre à vérifier dans les registres de Lauterbach.'),
 (965806,None,False,'Catharina','FESTOR','F',('17 MAY 1809',_MFR_L),('1 NOV 1843',_MFR_L),'','MFR62 MFR61','Selon les dates du relevé, sa fille Barbara avait neuf ans à son décès.')
])
unions.extend([
 (964268,965795,965796,None,None,'MFR47 MFR48'),
 (964269,965797,965798,'9 NOV 1887',_MFR_U,'MFR56 MFR57 MFR54'),
 (964270,965799,965800,'11 OCT 1864','Freyming','MFR58 MFR59'),
 (964271,965801,965802,'18 DEC 1861',_MFR_U,'MFR60 MFR61 MFR62'),
 (964272,965803,965804,None,None,'MFR62 MFR60'),
 (964273,965805,965806,None,None,'MFR62 MFR61')
])


# Les critères de l’index orientent vers une fille de Georges Walter et Anne Wussler.
people.extend([
 (960275,13,True,'Louise','WALTER','F',('1905','Allemagne'),('1956','Moselle'),'','WLC1 WLC2 WLC3 WLC4 WLC5 WLC25 FLP1 FLP2 FLP4 FLP12 FLP17 FLP18 WUS11 WUS12 WUS13 WUS16 WUS2 BHU11 BHU2 BHU3 BHU4','Sœur aînée possible de Rose. Louise épouse Jacques Pierre Flaus à Forbach le 14 mai 1928. Sous les noms des deux parents et du mari, le relevé de décès en Moselle renvoie à 1956. Berghaupten pour la naissance et Forbach pour le décès sont les premières communes à vérifier. Les filiations restent à vérifier dans les actes.'),
 (960276,None,False,'Jacques Pierre','FLAUS','M',('9 JUL 1904','Forbach'),('8 DEC 1972','Forbach'),'','FLP1 FLP2 FLP3 FLP4 FLP5 FLP11 FLP14 FLI1972 FLP9 FLP19','Jakob Peter Flauss dans la table des naissances, n° 162. Le mariage avec Louise Walter est inscrit sous Flaus le 14 mai 1928. La presse le dit invalide en 1933 et en 1937. En 1937, le journal le nomme comme père de Jacqueline Odile. Le fichier des décès ne retient que le prénom Jacques, acte n° 470.'),
 (960279,964001,True,'Emma Louise Marie','FLAUS','F',('24 SEP 1926','Metz'),('19 JUL 1973','Forbach'),'','EMF1 EMF2 LY69 EMF4 EMF5 FLI1973 FLP11 FLP1 FLP2','La table des naissances de Metz la donne sous Walter, n° 1788, et sous Flaus, n° 788. La reconnaissance n° 39 du 11 février 1928 à Merlebach, au nom d’Emma Louise Mare Walter, pourrait la concerner. Le décès n° 301 à Forbach confirme la date et le lieu de naissance. Sa filiation reste à vérifier.'),
 (960277,964001,True,'Robert Jacques','FLAUS','M',('29 JUL 1933','Forbach'),('27 MAR 1935','Forbach'),'','FLP6 FLP7 FLP8 FLP10 FLP15','Le décès n° 57 figure aussi dans le journal sous la graphie Flauss. La presse lui donne dix-huit mois, les tables presque vingt. Les noms de Jacques Pierre Flaus et Louise Walter permettent de retrouver son décès dans les relevés.'),
 (960278,964001,True,'Jacqueline Odile','FLAUS','F',('8 JUN 1937','Forbach'),('5 SEP 2018','Forbach'),'','FLP6 FLP9 FLP11 FLP10 FLP16 FLI2018','Le journal de juillet 1937 indique le prénom de son père, Jacques. Naissance n° 90 et décès n° 402 à Forbach. Le nom de Louise Walter pour sa mère reste à vérifier dans l’acte.'),
])
unions.append((964001,960276,960275,'14 MAY 1928','Forbach','FLP1 FLP2 FLP4 FLP5'))

# Fratries de Sarrelouis selon les fiches de Philippe Pillet.
people.extend([
 (960320, 33, False, 'Jacques', 'MICHEL', 'M', ('27 MAR 1791', 'Sarrelouis (Saarlouis)'), ('22 JUN 1857', 'Rosselange'), 'Forgeron', 'SAL29 SAL21 PLG4', 'Le décès de Jacques Charles en 1890 nomme son père Jacques Michel. Frère de Suzanne Michel selon les arbres. Il se marie à Thionville en 1810 et s’établit à Rosselange. Il a vingt-deux ans à la mort de ses parents.'),
 (960321, 66, False, 'Jacques', 'MICHEL', 'M', ('1750', ''), None, '', 'SAL1', 'Enfant de Charles Alexandre Michel et d’Angélique Augustin selon Philippe Pillet.'),
 (960322, 66, False, 'Catharina', 'MICHEL', 'F', ('1760', ''), None, '', 'SAL1', 'Enfant de Charles Alexandre Michel et d’Angélique Augustin selon Philippe Pillet.'),
 (960323, 66, False, 'Magdalena', 'MICHEL', 'F', ('ABT 1766', ''), ('26 NOV 1831', ''), '', 'SAL1', 'Fille de Charles Alexandre Michel selon Philippe Pillet. Sa mère aurait eu environ quarante-sept ans à sa naissance. L’année est à vérifier.'),
 (960324, 67, False, 'Marie Madeleine', 'KREUTZER', 'F', ('1743', ''), None, '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960325, 67, False, 'Joseph', 'KREUTZER', 'M', ('1744', ''), ('1745', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960326, 67, False, 'Barbe', 'KREUTZER', 'F', ('1746', ''), ('1805', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960327, 67, False, 'Marguerite', 'KREUTZER', 'F', ('1747', ''), None, '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960328, 67, False, 'Georges', 'KREUTZER', 'M', ('1749', ''), None, '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960329, 67, False, 'Charlotte', 'KREUTZER', 'F', ('1750', ''), ('1787', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960330, 67, False, 'Barthélémy', 'KREUTZER', 'M', ('1753', ''), ('1757', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960331, 67, False, 'Marie Caroline', 'KREUTZER', 'F', ('1754', ''), ('1754', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960332, 67, False, 'Pierre', 'KREUTZER', 'M', ('1755', ''), None, '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960333, 67, False, 'Elisabeth', 'KREUTZER', 'F', ('1757', ''), ('1761', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960334, 67, False, 'Catherine', 'KREUTZER', 'F', ('1758', ''), ('1758', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960335, 67, False, 'Anne Marie', 'KREUTZER', 'F', ('1759', ''), None, '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960336, 67, False, 'Claude', 'KREUTZER', 'M', ('1761', ''), ('1761', ''), '', 'SAL21 MZ12', 'Enfant de Mathias Kreutzer et de Marguerite Feibel selon Philippe Pillet.'),
 (960337, 67, False, 'Claude', 'KREUTZER', 'M', ('1762', ''), ('1814', ''), '', 'SAL21 MZ12', 'Il porte le prénom d’un frère mort l’année précédente.'),
 (960338, 132, False, 'Marguerite', 'MICHEL', 'F', ('1715', ''), ('1736', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960339, 132, False, 'Jean', 'MICHEL', 'M', ('1717', ''), ('1717', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960340, 132, False, 'Jean Jacques', 'MICHEL', 'M', ('1723', ''), ('1750', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960341, 132, False, 'Laurent', 'MICHEL', 'M', ('1724', ''), ('1729', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960342, 132, False, 'Barthélémy', 'MICHEL', 'M', ('1726', ''), ('1803', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960343, 132, False, 'Barbe', 'MICHEL', 'F', ('1729', ''), ('1730', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960344, 132, False, 'Catherine', 'MICHEL', 'F', ('1731', ''), ('1803', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960345, 132, False, 'Angélique', 'MICHEL', 'F', ('1733', ''), ('1734', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960346, 132, False, 'Christophe', 'MICHEL', 'M', ('1737', ''), ('1738', ''), '', 'SAL3', 'Enfant de Jacob Michel et de Magareth Gudendorf selon Philippe Pillet.'),
 (960347, 134, False, 'Jean Jacques', 'KREUTZER', 'M', ('1709', ''), ('1759', ''), '', 'SAL6', 'Enfant de Nicolas Kreutzer et de Magdeleine Petit Jean selon Philippe Pillet.'),
 (960348, 134, False, 'Marie', 'KREUTZER', 'F', ('1711', ''), None, '', 'SAL6', 'Enfant de Nicolas Kreutzer et de Magdeleine Petit Jean selon Philippe Pillet.'),
 (960349, 134, False, 'Marguerite', 'KREUTZER', 'F', ('1714', ''), ('1722', ''), '', 'SAL6', 'Enfant de Nicolas Kreutzer et de Magdeleine Petit Jean selon Philippe Pillet.'),
 (960350, 134, False, 'Barbe', 'KREUTZER', 'F', ('ABT 1720', ''), ('1771', ''), '', 'SAL6', 'Enfant de Nicolas Kreutzer et de Magdeleine Petit Jean selon Philippe Pillet.'),
 (960351, 264, False, 'Anna Maria', 'MICHEL', 'F', ('1684', ''), None, '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960352, 264, False, 'Peter', 'MICHEL', 'M', ('1687', ''), ('1763', ''), '', 'SAL8', 'L’arbre de Philippe Pillet contient aussi un Petrus né la même année. Il s’agit peut-être du même enfant.'),
 (960353, 264, False, 'Jean Philipp', 'MICHEL', 'M', ('1689', ''), ('1692', ''), '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960354, 264, False, 'Dorothée', 'MICHEL', 'F', ('1691', ''), None, '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960355, 264, False, 'Jean', 'MICHEL', 'M', ('1695', ''), None, '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960356, 264, False, 'Jean Guillaume', 'MICHEL', 'M', ('1697', ''), None, '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960357, 264, False, 'Sebastien', 'MICHEL', 'M', ('1699', ''), None, '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960358, 264, False, 'Anne Marie', 'MICHEL', 'F', ('1701', ''), ('1705', ''), '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960359, 264, False, 'Dieudonnée Antoinette', 'MICHEL', 'F', ('1704', ''), ('1762', ''), '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
 (960360, 264, False, 'Marie Catherine', 'MICHEL', 'F', ('1706', ''), ('1709', ''), '', 'SAL8', 'Enfant de Paul Jacob Michel et de Margareth Haas selon Philippe Pillet.'),
])

# Gertrude Pieper et les Michel de Rosselange.
people.extend([
 (960361, 16, True, 'Gertrude', 'PIEPER', 'F', ('19 JUN 1830', 'Sarrelouis (Saarlouis)'), ('1 FEB 1903', 'Rosselange'), '', 'SAL28 PLG2 PLG3 PLG4 PLG5 CGPM53 PLG6 RMK3 RMK4 RMI3 RMI5 RMI6 RAX1 RAX3 RAX5 PLM3 PLM4 PLM5', 'Gertrud, veuve de Jakob Karl Michel, meurt le 1er février 1903 chez le déclarant Ludovic Artisson. Née à Sarrelouis, fille de Johann Pieper et de Nanette Michel. L’âge de 73 ans diffère d’un an du calcul pour le 19 juin 1830, date proposée par les arbres. La place de sœur de Guillaume est probable. Confronter les deux naissances et son mariage présumé du 8 avril 1848. Le nom est transcrit Piefer à la table de 1882 et Pieper en 1903 et 1919.'),
 (960362, 968301, True, 'Charlotte Louise Nicole', 'GOUSSIER', 'F', ('3 JAN 1786', 'Valognes'), ('1860', 'Rosselange'), '', 'SAL31 SAL29 PLG4 GOU18 GOU19 GOU20 GOU1 GOB1785 GOB1786', 'Louise Charlotte Nicole dans le décès de son fils. Roger Ladrat renvoie au baptême de Valognes et au mariage du 7 mai 1810 à Thionville. Pour son décès à Rosselange, laureu indique le 5 février 1860, Pillet et sichel57 le 5 mai. Les deux dates restent à vérifier. Le régiment d’un M. Goussiez est bien donné à Valognes dans les éditions de 1785 et 1786. Cette concordance géographique laisse à contrôler les parents dans le baptême.'),
 (960363, 960087, False, 'Christophe', 'MICHEL', 'M', ('1819', ''), ('1849', ''), '', 'SAL29', ''),
 (960364, 960087, False, 'Jacques Charles', 'MICHEL', 'M', ('24 JUL 1821', 'Rosselange'), ('13 APR 1890', 'Rosselange'), 'Ouvrier aux forges', 'SAL30 SAL28 PLG4 PLG5 ROS61 RMK3 RMK4 RMI3', 'Son fils Louis déclare le décès. L’acte n° 9 du 15 avril 1890 le dit né à Rosselange et mort le 13 à 20 h. Il nomme Gertrude Pieper, son épouse, Jacques Michel et Louise Charlotte Nicole Goussier, ses parents décédés. Pour le 24 juillet 1821, laureu indique Boulange, Philippe Pillet Rosselange. L’acte de décès donne 69 ans, contre 68 si cette date de naissance est exacte. Sans profession à son décès, il est dit ouvrier aux forges dans celui de sa fille. Dans l’acte de décès de Félix en 1919, son père est désigné comme Jacques Michel, contremaître.'),
 (960365, 960087, False, 'Félix', 'MICHEL', 'M', ('1824', ''), None, '', 'SAL29', ''),
 (960366, 960087, False, 'Nicolas Joseph', 'MICHEL', 'M', None, ('1827', ''), '', 'SAL29', ''),
 (960367, 960087, False, 'Marie', 'MICHEL', 'F', None, ('1841', ''), '', 'SAL29', ''),
 (960368, 960088, False, 'Félix Auguste', 'MICHEL', 'M', ('26 DEC 1848', 'Rosselange'), ('17 JAN 1919', 'Rombas'), 'Ouvrier des forges', 'SAL32 SAL28 RMK3 RMK1 RMK4 RMI3 RMI4 RMI5', 'Félix dans les actes de 1906 et 1919. Le prénom supplémentaire Auguste vient de Philippe Pillet. La table de 1882 indique sa date de naissance et ses parents, avec la variante Piefer. Ouvrier des forges en 1906, pensionné à son décès à 19 h le 17 janvier 1919. Le lendemain, Lucien Kieffer le déclare fils de Jacques Michel et Gertrude Pieper.'),
 (960369, 960088, False, 'Catherine Félicie', 'MICHEL', 'F', ('2 AUG 1851', 'Rosselange'), ('11 DEC 1890', 'Rosselange'), '', 'SAL35 SAL28 PLG5', 'L’acte n° 35 la dit née à Rosselange, célibataire, fille de feu Jacques Charles Michel et de Gertrude Pieper, encore en vie. Son frère Louis Michel déclare le 12 décembre 1890 le décès de la veille à 18 h. Elle avait 39 ans.'),
 (960370, 960088, True, 'Caroline Louise', 'MICHEL', 'F', ('19 NOV 1853', 'Rosselange'), ('16 NOV 1919', 'Rosselange'), '', 'SAL36 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960371, 960088, True, 'Hyacinthe', 'MICHEL', 'M', ('23 NOV 1855', 'Rosselange'), ('3 JUN 1861', 'Rosselange'), '', 'SAL28 ROS49 ROS59', 'Hyacinthe chez laureu et Hyancinthe chez Philippe Pillet. Les deux arbres le donnent pour fils de Jacques Charles Michel et Gertrude Pieper. Actes à vérifier.'),
 (960372, 960088, True, 'Louis Charles', 'MICHEL', 'M', ('29 NOV 1857', 'Rosselange'), ('22 NOV 1915', 'Rosselange'), '', 'SAL37 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960373, 960088, True, 'Appoline', 'MICHEL', 'F', ('26 JAN 1860', 'Rosselange'), ('26 MAY 1940', 'Dieuze'), '', 'SAL33 SAL28 MGR1 MGR2 MGR3 MGR4', 'Elle porte le prénom de son arrière-grand-mère Apolline Kreutzer, morte à Sarrelouis en 1813. Les relevés de Rosselange donnent Apolline à la naissance sous les noms de ses deux parents en 1860, puis Appoline au mariage en 1885. Quatre naissances la citent comme mère sous la graphie Apolline. Vérifier les prénoms et les dates sur les actes.'),
 (960374, 960088, True, 'Joseph Hyacinthe', 'MICHEL', 'M', ('19 SEP 1862', 'Rosselange'), ('19 MAY 1937', 'Rosselange'), '', 'SAL38 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960375, 960088, True, 'François Charles', 'MICHEL', 'M', ('13 JAN 1865', 'Rosselange'), ('5 AUG 1920', 'Rosselange'), '', 'SAL39 SAL28 ROS62 ROS40 RMK2 RMI6', 'Deux arbres situent son mariage avec Marie Marguerite Jacquin à Rombas le 2 mai 1892. Confirmer sa filiation et celle de ses quatre enfants à partir des actes. À 41 ans, un Franz Michel de Rosselange signe Michel François au mariage de Maria en 1906. C’est un âge compatible avec celui de son oncle présumé.'),
 (960376, 960088, True, 'Charles Louis', 'MICHEL', 'M', ('10 NOV 1869', 'Rosselange'), ('DEC 1875', 'Rosselange'), '', 'SAL28 ROS50 ROS60', 'À distinguer de Louis Charles, né en 1857. Philippe Pillet donne un décès le 8 décembre 1875 et laureu le 28. Chercher les deux jours à Rosselange.'),
 (960377, 960088, True, 'Marie Caroline', 'MICHEL', 'F', ('12 SEP 1872', 'Rosselange'), None, '', 'SAL40 SAL28 RAX3 RAX4 RAX5 RAX1 RMI6', 'Les relevés du mariage de 1893 concordent sur ses parents et sur le nom de Joseph Ludovic Artisson. Vérifier les dates sur les actes.'),
 (960378, None, False, 'François', 'MANGENOT', 'M', ('17 NOV 1858', 'Rosselange'), ('27 JUN 1918', 'Rosselange'), '', 'SAL33 SAL34 ROS48 MGR2 MGR3 MGR4', 'Époux présumé d’Appoline Michel. Dates données par Philippe Pillet. Le relevé du mariage de 1885 ressort avec les noms des deux conjoints. Quatre mentions de la mère sont indexées parmi les naissances à Rosselange de 1886 à 1904.'),
 (960379, 960089, True, 'Ernest Constant', 'MANGENOT', 'M', ('31 AUG 1886', 'Rosselange'), ('25 DEC 1964', 'Fameck'), 'Menuisier', 'SAL33 ROS45 MGR3 MGR7 MGR8 MGR12', 'Selon Philippe Pillet, mariage à Fameck le 28 novembre 1911 avec Marie Anne Schwenck. Actes à vérifier. Le relevé du mariage de 1911 donne Ernest Constant né en 1886. À Thionville, un Ernest Mangenot est indexé dans la classe 1906. Comparer les parents et la naissance sur la fiche avant de lui attribuer un parcours.'),
 (960380, 960089, True, 'François', 'MANGENOT', 'M', ('23 MAR 1888', 'Rosselange'), None, '', 'SAL33 ROS47 VLW13 VLW14 MGR6 MGR10 MGR11 MGR13', 'Mariage proposé à Fontoy le 2 février 1914 avec Pauline Julienne Donnen. Un Franz Mangenot de Rosselange, dragon au 13ᵉ régiment, est porté disparu en décembre 1914, puis de retour à la troupe en octobre 1916. C’est probablement lui. Les relevés rapprochent le mariage de 1914 de la naissance en 1888. À Thionville, comparer les parents avec ceux du François Mangenot de la classe 1908. François Louis figure dans la classe suivante.'),
 (960381, 960089, True, 'Ernestine Marie Louise', 'MANGENOT', 'F', ('21 SEP 1890', 'Rosselange'), ('13 MAY 1971', 'Dieuze'), '', 'SAL33 ROS46 MGR3 ABJ1 ABJ3', 'Philippe Pillet la dit mariée à Rosselange le 25 juillet 1911 avec Marie Louis René About. Le décès reste à contrôler dans le registre de Dieuze. Le relevé de 1890 donne les trois prénoms. Au décès de René About-Bour, né à Dieuze, sa mère est Ernestine Mangenot. Au décès de Marie-Louise Marguerite, elle est Marie-Louise Mangenot, veuve de Louis About à Dieuze. Le mariage de 1911 et les naissances de 1912 et 1916 permettraient de vérifier cette identité.'),
 (960382, 960089, True, 'Félix', 'MANGENOT', 'M', ('30 MAY 1895', 'Rosselange'), ('18 APR 1918', 'Ath, Belgique'), '', 'SAL34 MGR5 MGR4', 'Filiation, dates et service militaire proposés par Philippe Pillet. Le décès à l’hôpital n° 668 d’Ath reste à vérifier dans le registre de 1918, puis à rapprocher de la naissance de Rosselange. Le relevé de naissance sous les noms de François Mangenot et d’Apolline Michel conforte le lieu et l’année 1895. Aucun renseignement sur Ath dans ce relevé.'),
])
unions.extend([
 (960087,960320,960362,'7 MAY 1810','Thionville','SAL29 SAL31 GOU18'),
 (960088,960364,960361,'8 APR 1848','Sarrelouis (Saarlouis)','SAL28 SAL30 RMK3 RMK4 RMI5 RMI6 RAX1'),
 (960089,960378,960373,'14 SEP 1885','Rosselange','SAL33 MGR2'),
])

# Falck, les Nessler, les Gaudron et les Engler.
people.extend([
 (960383, 96, False, 'Élisabeth', 'LEIDINGER', 'F', ('6 DEC 1817', 'Falck'), ('14 MAR 1832', 'Falck'), '', 'TE12 FK9 FK10 FK11', 'Reconnue par Pierre Kieffer ou Leydinger, puis au mariage de ses parents en 1818. Elle meurt à cinq heures, à 14 ans et 3 mois.'),
 (960384, 97, False, 'Catherine', 'GAUDRON', 'F', ('9 MAR 1802', 'Falck'), None, '', 'FK14 FK2', 'Née à trois heures du matin. Née le 18 ventôse an X, sept ans avant le mariage de ses parents.'),
 (960385, 97, False, 'Louise Élisabeth', 'GAUDRON', 'F', ('10 AUG 1807', 'Falck'), None, '', 'FK2', 'Née deux ans avant le mariage de ses parents.'),
 (960386, 193, False, 'Henry', 'NESSLER', 'M', ('ABT 1782', ''), ('16 FEB 1818', 'Falck'), 'Tisserand', 'FK8 FK9 FK6 FK7', 'Il déclare la mort de son père en 1807, puis celle de sa mère en 1810. Il meurt à 36 ans, dix jours avant le mariage de sa sœur Élisabeth. Son futur beau-frère Pierre Leydinger déclare le décès.'),
 (960387, 195, False, 'Catherine', 'ENGLER', 'F', ('27 FEB 1783', 'Falck'), None, '', 'FK3', 'Elle a 18 ans à la mort de ses deux parents.'),
 (960388, None, False, 'Jean', 'SCHLITTER', 'M', None, None, 'Ancien soldat du 85e régiment d’infanterie de ligne', 'FK3', ''),
 (960389, 387, False, 'Jean', 'GAUDRON', 'M', ('10 OCT 1757', 'Falck'), None, '', 'FK6 FK7 FK100', 'Il naît quatre mois avant la mort de son père. Son parrain est Jean Welter, le mari de sa tante Catherine. Il déclare la mort de son beau-frère en 1807, puis celle de sa sœur Catherine en 1810.'),
])
people.extend([
 (960390, 391, False, 'Angélique', 'ZIMMER', 'F', ('30 JUL 1745', 'Falck'), None, '', 'FK22 FK19', 'Anne Angélique au baptême. À 32 ans, elle est la marraine de sa nièce Angélique Engler, qui porte son prénom.'),
 (960391, 391, False, 'François', 'ZIMMER', 'M', ('29 JAN 1751', 'Falck'), None, 'Cordonnier', 'FK13 FK1 FK2 FK90 FK70', 'Il a un an quand son père meurt. Il signe l’acte de décès de sa mère en 1786. Il déclare la mort de sa sœur et de son beau-frère en 1801. En 1809, il assiste au mariage de sa nièce Angélique.'),
 (960457, 960091, False, 'Marie Anne', 'BORR', 'F', ('31 OCT 1757', 'Hargarten-aux-Mines'), None, '', 'HAR7 FK65 HAR3 FK15', 'Le curé la nomme Maria Anna. Elle est née et baptisée le 31 octobre 1757. Sa mère est Angélique Gaudron. Sa demi-sœur Anne Marie, fille de Marie Berviller, a alors sept ans.'),
 (960392, 389, False, 'Étienne', 'BORR', 'M', None, None, '', 'FK18', 'Parrain d’Étienne Gaudron en 1777. Encore mineur, il vit à Hargarten-aux-Mines.'),
 (960393, 388, False, 'Barbe', 'GAUDRON', 'F', ('3 MAY 1743', 'Falck'), None, '', 'FK18 FK83', 'Anne Barbe à la naissance. Elle naît un 3 mai, comme son frère Christophe deux ans plus tôt. Marraine de son neveu Étienne en 1777, elle signe en capitales BARBARA CAUDIRON.'),
 (960394, 390, False, 'Jean', 'ENGLER', 'M', None, None, 'Tisserand', 'FK17 FK18', 'Il signe comme témoin au mariage de son frère André en 1777.'),
])
unions.append((960090,960388,960387,'5 FEB 1810','Falck','FK3'))

# Falck avant 1760, les Gaudron, les Zimmer et les Sackstetter.
people.extend([
 (960395, 774, False, 'Philippe', 'GAUDRON', 'M', ('1723', 'Hargarten-aux-Mines'), ('3 JUN 1733', 'Falck'), '', 'HAR30 FK80', 'Ses parents vivent à Falck, mais il est baptisé à Hargarten, le 22 février 1723. Il meurt à dix ans, cinq mois après son père.'),
 (960396, 774, False, 'Hubert', 'GAUDRON', 'M', ('1725', 'Falck'), None, '', 'FK109', 'Baptisé le 16 octobre 1725. Son parrain est Hubert Zimmer.'),
 (960397, 774, False, 'Angélique', 'GAUDRON', 'F', ('NOV 1727', 'Falck'), None, '', 'FK65 FK45 HAR7', 'Majeure en 1756, elle épouse Pierre Borr, laboureur à Hargarten et veuf. Leur fille Marie Anne y naît le 31 octobre 1757. Elle est très probablement la fille baptisée sans prénom le 25 novembre 1727. Sa marraine s’appelle Anne Angélique.'),
 (960398, 774, False, 'Catherine', 'GAUDRON', 'F', ('BEF DEC 1728', ''), None, '', 'FK62 FK63 FK64 FK111 FK97', 'Majeure en 1753, elle est présente à la mort de sa mère. Elle épouse Jean Welter, du moulin à huile de Falck, le même jour que sa sœur Anne Catherine. Veuve deux ans plus tard, elle met au monde sa fille Barbe en mai 1758.'),
 (960399, 774, False, 'Anne Catherine', 'GAUDRON', 'F', ('14 SEP 1730', 'Falck'), None, '', 'FK77 FK64 FK16', 'Elle épouse Jean Burger, de Hargarten, le même jour que sa sœur Catherine. En 1774, un Jean Burger de Hargarten est témoin au mariage de sa nièce.'),
 (960400, 774, False, 'Marie Anne', 'GAUDRON', 'F', ('18 JAN 1733', 'Falck'), None, '', 'FK49 FK84 FK96', 'Née onze jours après la mort de son père. Elle fait sa première communion en 1747. Marraine de sa nièce Marie Anne Welter en 1756, elle trace une croix dans un cercle.'),
 (960401, 387, False, 'Georges', 'GAUDRON', 'M', ('24 AUG 1747', 'Falck'), ('1 MAR 1751', 'Falck'), '', 'FK85 FK91', 'Jean Georges à la naissance. Sa marraine est Catherine Wagner, la sœur de sa mère. Elle vient de Porcelette et vit alors à Sarrelouis.'),
 (960402, 387, False, 'Nicolas', 'GAUDRON', 'M', ('5 AUG 1754', 'Falck'), None, '', 'FK95', 'Son parrain est Nicolas Wagner.'),
 (960403, 388, False, 'Anne Barbe', 'GAUDRON', 'F', ('MAY 1729', 'Falck'), ('SEP 1730', 'Falck'), '', 'FK47 FK77', 'Elle meurt à seize mois.'),
 (960404, 388, False, 'Marie', 'GAUDRON', 'F', ('29 JAN 1731', 'Falck'), ('17 APR 1743', 'Falck'), '', 'FK78 FK83', 'Elle meurt à douze ans, seize jours avant la naissance de sa sœur Barbe.'),
 (960405, 388, False, 'Jean Nicolas', 'GAUDRON', 'M', ('27 JUN 1732', 'Falck'), None, '', 'FK79 FK55 FK84', 'Les actes l’appellent Nicolas. En 1746, il est l’un des onze parrains de la nouvelle cloche. Il fait sa première communion l’année suivante.'),
 (960406, 388, False, 'Susanne', 'GAUDRON', 'F', ('31 MAR 1737', 'Falck'), None, '', 'FK107 FK84', 'Elle fait sa première communion à dix ans, en 1747.'),
 (960407, 388, False, 'Sébastien', 'GAUDRON', 'M', ('5 MAY 1739', 'Falck'), None, 'Journalier', 'FK108 FK69', 'Il est présent à la mort de sa mère en 1785.'),
 (960408, 391, False, 'Mathias', 'ZIMMER', 'M', ('12 FEB 1747', 'Falck'), ('1 OCT 1748', 'Falck'), '', 'FK56 FK86', 'Il porte le prénom de son parrain, Mathias Gaudron. Il meurt à un an et demi.'),
 (960409, 391, False, 'Marguerite', 'ZIMMER', 'F', ('15 JAN 1749', 'Falck'), None, '', 'FK87', 'Son parrain est Nicolas Zimmer, sans doute son oncle.'),
 (960410, 776, False, 'Élisabeth', 'GAUDRON', 'F', ('1687', 'Falck'), ('16 MAY 1760', 'Falck'), '', 'FK27 FK106 FK99', 'Baptisée le 1er janvier 1687, elle est la première enfant connue du couple. Veuve de Pierre Aur, elle meurt vers six heures du soir. L’acte lui donne près de 77 ans, elle en a 73.'),
 (960411, 776, False, 'François', 'GAUDRON', 'M', ('1688', 'Falck'), None, '', 'FK101 FK36', 'Baptisé le 6 août 1688. Il sait écrire et signe « françois Gaudiron ». En 1709, il est le parrain d’Anne Élisabeth Bastong, qui épousera plus tard son frère Jean Henry.'),
 (960412, 776, False, 'Mathias', 'GAUDRON', 'M', ('1690', 'Falck'), ('16 NOV 1753', 'Falck'), 'Tisserand, syndic et échevin d’église', 'FK102 FK55 FK94', 'Baptisé le 10 juillet 1690. Son neveu Mathias est appelé « le jeune » pour les distinguer. Mari d’Anne Barbe Ruck, il sait écrire. Il est enterré dans la nouvelle église avec une permission spéciale. L’acte lui donne environ 60 ans, il en a 63.'),
 (960413, 776, False, 'Benoît', 'GAUDRON', 'M', ('1692', 'Falck'), ('14 OCT 1751', 'Falck'), 'Garde forestier', 'FK103 FK92', 'Baptisé le 28 mars 1692, il porte le prénom de son parrain, Benoît Sackstetter, venu de Bavière.'),
 (960414, 776, False, 'Anne Catherine', 'GAUDRON', 'F', ('1708', 'Falck'), ('10 FEB 1758', 'Falck'), '', 'FK35 FK67 FK72', 'Baptisée le 2 novembre 1708. Femme d’Hubert Schneider. Elle meurt sept jours après sa fille Marie Madeleine, âgée de dix ans, pendant l’hiver meurtrier de 1758.'),
 (960415, 782, False, 'Marie Barbe', 'ZIMMER', 'F', ('1709', 'Falck'), ('6 JAN 1743', 'Falck'), '', 'FK35 FK51 FK53 FK82', 'Baptisée le 28 mars 1709. C’est le premier acte de Falck qui nomme sa mère, Élisabeth Reinert. Elle épouse Nicolas Jager en 1740, puis de nouveau en secret l’année suivante. L’acte de décès lui donne environ 31 ans, elle en a 33.'),
 (960416, 782, False, 'Gaspard', 'ZIMMER', 'M', ('1711', 'Falck'), None, 'Tisserand de lin', 'FK105 FK60', 'Baptisé Jean Gaspard le 19 avril 1711. Il est présent à la mort de son frère François en 1752.'),
 (960417, 782, False, 'Nicolas', 'ZIMMER', 'M', ('1718', 'Falck'), None, 'Tisserand de lin', 'FK39 FK88 FK60', 'Baptisé le 1er mars 1718. Il épouse Catherine Scheiber le 25 novembre 1749. L’acte nomme ses parents, Adam Zimmer et Élisabeth Reinert.'),
 (960418, 782, False, 'Théobald', 'ZIMMER', 'M', ('BEF JUN 1728', ''), None, '', 'FK54 FK93', 'Parrain de sa nièce Catherine en 1743. En 1753, un acte le dit fils majeur de feu Adam.'),
 (960419, 782, False, 'Jean', 'ZIMMER', 'M', ('23 AUG 1729', 'Falck'), None, '', 'FK48', 'Dernier enfant connu d’Adam Zimmer et d’Élisabeth Reinert.'),
 (960420, 1549, False, 'Benoît', 'SACKSTETTER', 'M', ('1688', 'Falck'), ('13 FEB 1760', 'Falck'), 'Charpentier', 'FK75 FK106 FK38 FK98', 'Baptisé le 14 octobre 1688, il porte le prénom de son oncle et parrain. Il meurt vers sept heures du soir. Son fils Jean, charpentier comme lui, signe l’acte.'),
 (960421, 960097, False, 'Jean', 'SACKSTETTER', 'M', ('1716', 'Falck'), None, 'Charpentier', 'FK38 FK63 FK89', 'Baptisé le 25 mars 1716. Filleul de Catherine Sackstetter, la sœur de son père. En 1753, il assiste à l’enterrement de cette tante et signe l’acte. Ces deux actes prouvent que Catherine est la fille de Jacob.'),
 (960422, None, False, 'Catherine', 'HEMERSTROFFER', 'F', None, ('FEB 1734', 'Falck'), '', 'FK106 FK44', 'L’acte porte la date du 15 février 1734.'),
 (960423, 1549, False, 'Philippe', 'SACKSTETTER', 'M', ('1683', 'Falck'), ('BEF FEB 1727', ''), '', 'FK75 FK106 FK45', 'Baptisé le 25 mars 1683. Il épouse Marie Bastong à la Toussaint 1710. En février 1727, elle est déjà remariée avec Georges Grotz.'),
 (960424, None, False, 'Marie', 'BASTONG', 'F', ('ABT 1694', ''), None, 'Sage-femme', 'FK106 FK73 FK93', 'Veuve de Philippe Sackstetter, puis de Georges Grotz. Le 30 novembre 1744, les femmes de Falck l’élisent sage-femme. Elle a environ 50 ans. Elle porte le même nom que Nicolas Bastong, sans lien prouvé.'),
 (960425, 1564, False, 'Angélique', 'ZIMMER', 'F', ('1692', 'Falck'), ('12 APR 1758', 'Falck'), '', 'FK104 FK97', 'Baptisée le 5 août 1692. Veuve de Claude Schmitt, charretier et maréchal-ferrant. Elle est la dernière des dix-sept morts de l’hiver 1758.'),
 (960426, 1564, False, 'Anne Catherine', 'ZIMMER', 'F', ('1698', 'Falck'), None, '', 'FK75 FK46', 'Baptisée le 31 janvier 1698. Elle épouse Pierre Aur, de Dalem, le 11 février 1721. L’acte nomme ses parents, Georges Zimmer et Anne Catherine Brem.'),
 (960427, 1553, False, 'Adam', 'ZIMMER', 'M', ('BEF 1670', ''), None, '', 'FK30 FK31 FK29 FK27', 'Témoin d’un mariage dès 1678, puis parrain de son neveu Adam en 1683. Il épouse Maria Weis le 11 juillet 1688 et trace sa marque au bas de l’acte.'),
 (960428, None, False, 'Maria', 'WEIS', 'F', ('BEF 1675', ''), None, '', 'FK30 FK31', 'Fille de Nicolas Weis, de Rémering. Au moins sept de ses enfants sont baptisés à Falck entre 1689 et 1702.'),
 (960429, None, False, 'Michel', 'AUR', 'M', ('ABT 1725', ''), None, 'Journalier', 'FK59 FK69', 'Fils de Georges Aur, de Hargarten. Il a environ 25 ans à son mariage, sa femme en a 40. En 1785, il signe M AVER en capitales.'),
 (960430, None, False, 'Nicolas', 'ROTH', 'M', ('ABT 1665', ''), ('15 DEC 1745', 'Falck'), '', 'FK51 FK55', 'De Sarrelouis, installé à Dalem depuis des années. Il meurt à environ 80 ans selon l’acte.'),
 (960431, None, False, 'Jean', 'WELTER', 'M', ('ABT 1725', ''), ('25 MAR 1758', 'Falck'), 'Meunier et huilier', 'FK64 FK111 FK97', 'Il travaille au moulin à huile de Falck. Il meurt à environ 33 ans, six semaines avant la naissance de sa fille Barbe.'),
 (960432, 960094, False, 'Marie Anne', 'WELTER', 'F', ('18 DEC 1756', 'Falck'), None, '', 'FK96', 'Née au moulin à huile. Sa marraine est sa tante Marie Anne Gaudron.'),
 (960433, 960094, False, 'Barbe', 'WELTER', 'F', ('9 MAY 1758', 'Falck'), None, '', 'FK97', 'Née six semaines après la mort de son père.'),
 (960434, None, False, 'Jean', 'BURGER', 'M', ('BEF 1740', ''), None, '', 'FK64', 'De Hargarten, fils de feu Paul et de Catherine Brem.'),
 (960435, None, False, 'Nicolas', 'JAGER', 'M', ('BEF 1720', ''), None, 'Manœuvre', 'FK51 FK53 FK82', 'Déjà veuf quand il épouse Barbe Zimmer en 1740.'),
 (960436, 960096, False, 'Catherine', 'JAGER', 'F', ('19 NOV 1740', 'Falck'), None, '', 'FK81 FK53', 'Née neuf mois après le premier mariage de ses parents. Elle est légitimée quand ce mariage est refait, en février 1741.'),
 (960437, 771, False, 'Jean Nicolas', 'SACKSTETTER', 'M', ('AFT JUL 1725', ''), None, 'Maréchal-ferrant', 'FK116 FK112 TE21 TE22', 'Encore mineur en juillet 1750. En 1754, il est le parrain de son neveu Jean Nicolas Possert. Il est présent à la mort de sa sœur Marguerite en 1785.'),
 (960438, 771, False, 'Gaspard', 'SACKSTETTER', 'M', ('ABT 1738', ''), None, 'Laboureur', 'FK113 TE28 TE4', 'Il fait sa première communion en 1751, le même jour que sa sœur Anne. Il est présent à l’enterrement de sa mère en 1764.'),
 (960439, 771, False, 'Marie', 'SACKSTETTER', 'F', ('8 MAR 1733', 'Falck'), None, '', 'FK49 FK84', 'Elle fait sa première communion en 1747.'),
 (960440, 771, False, 'Anne', 'SACKSTETTER', 'F', ('1737', 'Falck'), None, '', 'TE31 FK113 TE19', 'Très probablement la fille baptisée sans prénom le 22 février 1737. Elle fait sa première communion en 1751. En octobre 1757, elle est la marraine de sa nièce Anne Possert.'),
 (960441, 771, False, 'Jean', 'SACKSTETTER', 'M', ('AFT JAN 1721', ''), None, '', 'FK68', 'Il vit à Théding en 1759, quand son père meurt à Falck.'),
 (960442, 771, False, 'Anne Élisabeth', 'SACKSTETTER', 'F', ('BEF JUN 1727', ''), None, '', 'FK55 FK114', 'L’une des vingt-deux marraines de la cloche en 1746. Elle est majeure en 1752.'),
])
unions.extend([
 (960091,778,960397,'4 MAY 1756','Falck','FK65'),
 (960092,960429,777,'13 JAN 1750','Falck','FK59'),
 (960093,960430,1555,'7 JAN 1740','Falck','FK51'),
 (960094,960431,960398,'24 FEB 1756','Falck','FK64'),
 (960095,960434,960399,'24 FEB 1756','Falck','FK64'),
 (960096,960435,960415,'18 FEB 1740','Falck','FK51 FK53'),
 (960097,960420,960422,'17 JAN 1714','Falck','FK106'),
 (960098,960423,960424,'NOV 1710','Falck','FK106'),
 (960099,960427,960428,'11 JUL 1688','Falck','FK31 FK30'),
])


# Riedseltz. Les tables donnent les époux, les arbres proposent les filiations.
people.extend([
 (967001,120,True,'Michel','HÜBSCH','M',('9 AUG 1769',R),('20 APR 1833',R),'Cultivateur, identification probable','CH19 RZH1 RZH37','Le frère de Pierre proposé par scmwaltertran aurait 57 ans au mariage de 1827. C’est l’âge de Michel le Vieux, oncle du marié.'),
 (967002,None,False,'Ève','KOLB','F',('1769',R),('30 JUN 1815',R),'','RZH19 RZH1 RZH18','Mère du Michel marié en 1825 selon scmwaltertran. Une autre Kolb, Marie Ève, épouse en 1827 le Michel né en 1801.'),
 (967003,967501,True,'Michel','HÜBSCH','M',('11 JUL 1800',R),('11 MAR 1860',R),'','RZT361 H8 RZH18','Époux de Marguerite Kübler. Sa naissance en juillet 1800 le distingue du tisserand marié en 1827. Leurs pères seraient frères.'),
 (967004,None,False,'Marguerite','KÜBLER','F',('2 FEB 1795',R),('29 JAN 1848',R),'','RZT361 H8 RZH18','Le relevé donne le 9 mai 1825 pour son mariage. Ses dates de naissance et de décès viennent de la généalogie Kolb.'),
 (967005,None,False,'Catherine','STECKMEYER','F',('17 JAN 1790',R),('30 OCT 1834',R),'','RZT264 RZH17 RZH37','Le relevé de 1814 confirme les noms des époux. Vérifier si Pierre Hubsch est veuf de Madeleine Frison.'),
 (967006,967503,True,'Jacques','HÜBSCH','M',('16 AUG 1815',R),None,'','RZH14 RZH17','Premier enfant attribué au couple Hübsch et Steckmeyer.'),
 (967007,967503,True,'Catherine','HÜBSCH','F',('1 JUN 1817',R),('22 NOV 1819',R),'','RZH15 RZH17','Décédée à deux ans selon scmwaltertran. Une autre Catherine est proposée en 1821.'),
 (967008,967503,True,'Catherine','HÜBSCH','F',('6 APR 1821',R),None,'','RZH16 RZH17','Deuxième Catherine attribuée au même couple. Les deux actes de naissance restent à lire.'),
 (967009,967503,True,'Odile','HÜBSCH','F',('11 OCT 1828',R),None,'','RZH11 RZT581 RZH17','Les noms des époux et la date du mariage concordent dans la table relevée et dans l’arbre.'),
 (967010,None,False,'Charles','HEINTZ','M',None,None,'','RZT581 RZH11','Marié à Odile Hübsch le 27 août 1850. Le relevé ne nomme pas ses parents.'),
 (967011,60,True,'Balthasar','HÜBSCH','M',('9 JUL 1800',R),('10 APR 1883',R),'','RZH6 RZT364 RZH37','Balthazard au relevé de son mariage avec Élisabeth Siegfried.'),
 (967012,None,False,'Élisabeth','SIEGFRIED','F',('3 JUL 1808',R),('30 MAR 1886',R),'','RZH21 RZT364','Lisabeth dans l’arbre de scmwaltertran. Son mariage du 5 mai 1828 est relevé sous le prénom Elisabeth.'),
 (967013,60,True,'Jean','HÜBSCH','M',('26 JUN 1803',R),None,'','RZH7 RZT468 RZH37','L’arbre lui attribue le mariage du 12 décembre 1833 avec Anne Marie Lux.'),
 (967014,None,False,'Anne Marie','LUX','F',('1806',''),('1852',''),'','RZT468 RZH7','Le relevé confirme les noms des époux. Les années de naissance et de décès viennent de scmwaltertran.'),
 (967015,60,True,'Madeleine','HÜBSCH','F',('10 JUL 1805',R),None,'','RZH8 RZH37 RZT375','Madelaine dans le relevé de 1829. Son frère présumé Pierre aurait épousé la sœur de son mari.'),
 (967016,60,True,'Pierre','HÜBSCH','M',('2 NOV 1807',R),None,'','RZH9 RZH37 RZT470','Époux d’Anne Marie Kolb. Les deux noces des familles Kolb et Hübsch sont espacées de près de huit ans.'),
 (967017,967508,True,'Jacques','KOLB','M',('25 MAY 1804',R),None,'','RZH20 RZH23 RZT375','Fils présumé de Jacques Kolb et de Joséphine Jung. À distinguer de l’instituteur, fils de Marguerite Heintz.'),
 (967018,967508,True,'Anne Marie','KOLB','F',('10 AUG 1809',R),None,'','RZH22 RZH23 RZT470','Son mariage du 10 janvier 1837 tombe dix ans jour pour jour après celui de Michel Hübsch et de Marie Ève Kolb.'),
 (967019,None,False,'Jacques','KOLB','M',None,('17 JAN 1835',R),'','RZH23 RZT163','L’arbre lui donne deux enfants, Jacques et Anne Marie. Le relevé du 20 pluviôse an XI nomme les époux.'),
 (967020,None,False,'Joséphine','JUNG','F',('1779',''),None,'','RZH24 RZT163','Le prénom est Josepha dans le relevé du mariage de 1803. La date de naissance vient de scmwaltertran.'),
 (967021,30,True,'Marguerite','HÜBSCH','F',('31 MAR 1828',R),('30 OCT 1875',R),'','H8 RZH3 RZT540','Épouse de François Joseph Becker selon le relevé. Deux généalogies la rattachent à Michel et Marie Ève.'),
 (967022,None,False,'François Joseph','BECKER','M',('1811',''),('1856',''),'','RZT540 RZH3 H8','Mariage le 29 mai 1852. Années de naissance et de décès proposées par scmwaltertran.'),
 (967023,30,True,'Marie Ève','HÜBSCH','F',('10 FEB 1830',R),('18 FEB 1908',R),'','H8 RZH4 RZT699','Épouse de Joseph Stephan. Les deux généalogies donnent les mêmes dates de naissance et de décès.'),
 (967024,None,False,'Joseph','STEPHAN','M',('1829',''),None,'','RZT699 RZH4 H8','Mariage le 28 mai 1858. Son année de naissance vient de scmwaltertran.'),
 (967025,30,True,'Jean','HÜBSCH','M',('31 JAN 1835',R),('22 JUN 1915',R),'','H8 RZH5 RZT758','Époux de Catherine Wendecker. La date de décès vient de la généalogie Kolb.'),
 (967026,None,False,'Catherine','WENDECKER','F',('1839',''),None,'','RZT758 RZH5 H8','Mariage le 5 avril 1866. Son année de naissance vient de scmwaltertran.'),
 (967027,30,True,'Jacques','HÜBSCH','M',('31 AUG 1839',R),('16 OCT 1912',R),'','H8 RZH35 RZT760','Marié à Thérèse Diebold le 2 octobre 1872. La généalogie Kolb donne la date de décès.'),
 (967028,None,False,'Thérèse','DIEBOLD','F',('1851',''),None,'','RZT760 RZH35 H8','Le relevé et les deux généalogies concordent sur la date du mariage.'),
 (967029,63,False,'Anne Marie','KLEIN','F',('11 MAY 1809',R),None,'','CH29 CH28 CH14 CH15 RZT560','Née et déclarée le 11 mai 1809 à Riedseltz, elle est nommée Anne Marie dans son acte de naissance comme à son mariage. Le relevé inverse les prénoms. Ses parents sont Georges Klein et Marie Anne Siegfried.'),
 (967030,967520,False,'François Charles','FIX','M',('22 JAN 1810','Aschbach (Bas-Rhin)'),None,'Tisserand','CH30 CH28 CH14 CH15 RZT560','Né à une heure du matin, il est déclaré à dix heures par son père. Le mariage à Riedseltz le donne âgé de 33 ans, fils de Valentin Fix et de Catherine Schneider. Il déclare les décès de ses beaux-parents en 1845 et 1849, sous le prénom de Charles.'),
 (967031,None,False,'Joseph','MARTIN','M',('23 JAN 1806',R),('9 JUN 1855',''),'','RZT612 CF37','Époux de Madelaine Hübsch en 1849. La généalogie Buckenmeyer le dit second mari, alors que le mariage avec Pierre Berringer date de 1857. Vérifier si les deux épouses sont la même femme.'),
 (967032,None,False,'Michel','JUD','M',('3 JUL 1788',R),('17 JAN 1834','Altenstadt (Bas-Rhin)'),'Laboureur selon Eva Heimgärtner','RZT268 RZH31 CF43','Eva Heimgärtner situe le décès à Altenstadt et sa transcription à Riedseltz. Le mariage est relevé à Riedseltz le 15 janvier 1819.'),
 (967033,None,False,'Marguerite','STEPHAN','F',('10 NOV 1797',R),('12 DEC 1860',R),'Journalière selon Eva Heimgärtner','RZT268 RZH32 CF43','Eva Heimgärtner distingue la publication des bans le 3 janvier des noces du 15 janvier 1819.'),
 (967034,960018,True,'Rosine','JUD','F',('26 APR 1856',R),None,'','RZH34 RZH30 CF43 RZT669','Née Grimm selon Eva Heimgärtner. Sa note de famille rapporte une reconnaissance par François Jud et Thérèse Grimm au mariage de 1857. L’acte reste à lire.'),
 (967035,None,False,'Balthasar','HÜBSCH','M',None,None,'','RZH26 RZH28','Père de Jacques Conrad selon Eva Heimgärtner. Le relevé du mariage de 1817 ne précise pas les parents.'),
 (967036,None,False,'Élisabeth','SCHREINER','F',None,None,'','RZH26 RZH28','Mère de Jacques Conrad selon Eva Heimgärtner.'),
 (967037,960016,True,'Marguerite','HÜBSCH','F',('30 MAY 1819',R),None,'','CF37 RZT421','La généalogie Buckenmeyer la donne pour sœur de Madeleine. Le relevé confirme le mariage du 27 novembre 1842.'),
 (967038,None,False,'Joseph','BAUER','M',('ABT 1813',''),('15 DEC 1864',''),'','CF37 RZT421','Époux de Marguerite Hübsch. La généalogie Buckenmeyer situe sa naissance vers 1813.'),
 (967039,960016,True,'Ève','HÜBSCH','F',('25 SEP 1823',R),None,'','CF37 RZT558','Sœur présumée de Madeleine. Le mariage avec Jacques Fath apparaît dans le relevé de la table décennale.'),
 (967040,None,False,'Jacques','FATH','M',('9 MAY 1828',R),None,'','CF37 RZT558','Mariage du 27 novembre 1850. La naissance est donnée par la généalogie Buckenmeyer.'),
 (967041,15,True,'Joseph','HÜBSCH','M',('17 MAY 1880',R),('16 MAY 1960','Hœrdt (Bas-Rhin)'),'','CH2 H8 HPA6 HPA7 HPA8 HPA9 HPA10', 'Les deux généalogies proposent les mêmes dates. Un relevé de mariage de Moselle en 1910 répond aux noms de ses parents et de Marie Monique Schaub. Le couple aurait donné les deux prénoms de la mère à sa fille en 1911. L’acte de mariage doit encore confirmer le 10 juin à Hagondange.'),
 (967042,15,False,'Anne Marie','HÜBSCH','F',('18 MAR 1882',R),('21 JAN 1973',H),'Retraitée','HAG73 CH1 CH9 CH3 H8 RZH25 RZH73','L’acte n° 70 la nomme Hubsch, fille de Laurent Hubsch et de Marguerite Stubel, veuve de Michel Burckhardt. Domiciliée à Batzendorf, elle meurt à Haguenau à 3 h 25, à 90 ans. Les généalogies proposent le 10 septembre 1912 pour le mariage. Il reste à en lire l’acte.'),
 (967053,None,False,'Michel','BURCKHARDT','M',None,('BEF 21 JAN 1973',''),'','HAG73 RZH25 H8','Anne Marie est déjà veuve à son décès à Haguenau. Le registre écrit Burckhardt, avec ck et dt. La date et le lieu de son décès restent inconnus.'),
 (967043,15,True,'Marguerite','HÜBSCH','F',('MAY 1884',R),('26 JAN 1960',''),'','CH4 H8','Le 8 mai pour la généalogie Kolb, le 11 pour Colette Joeckel, qui donne aussi le décès.'),
 (967044,15,True,'Jacques','HÜBSCH','M',('10 MAR 1890',R),None,'','CH6 H8','Les deux arbres donnent cette date. Une autre naissance sous le même prénom est proposée en 1895.'),
 (967045,15,True,'Marie Catherine','HÜBSCH','F',('AUG 1891',R),('3 MAY 1954','Saint-Ouen'),'','CH7 H8','Née le 3 ou le 13 août selon les arbres. Ils proposent tous deux le 16 février 1914 pour le mariage avec Guillaume Höschler. Le décès vient de la généalogie Kolb.'),
 (967046,15,False,'Laurent','HÜBSCH','M',('1 APR 1894',R),('23 DEC 1970','Crosne (Essonne)'),'Garde républicain','H8 HPA1 HPA2 HPA3 HPA4 HPA5 CH1 CH9', 'Le 29 mai 1923 à 11 h 40, il épouse Alice Germaine Marie Hamel à Paris. Même village et mêmes parents qu’Élise, mariée une semaine avant lui. Un Laurent Hubsch du Bas-Rhin figure en 1920 parmi les nouveaux cavaliers de la Garde. C’est très probablement lui. En 1926, Alice et Laurent habitent au 52, rue de Malte. Le décès à Crosne vient de la généalogie Kolb. Il faudrait l’état des services du garde pour vérifier s’il devient éclusier à Commercy en 1937.'),
 (967047,15,True,'Jacques','HÜBSCH','M',('21 OCT 1895',R),None,'','H8','Seule la généalogie Kolb le cite sous cette date parmi les sources consultées. La naissance et celle de 1890 restent à vérifier séparément.'),
 (967048,61,True,'Jacques','KOLB','M',('ABT 1806',R),None,'Instituteur à Schœnenbourg en 1834','CH20 H8','L’acte de décès de Marguerite Heintz nomme son fils de 27 ans. Le rattachement à Georges Kolb est proposé par la généalogie Kolb. Aucun rapprochement avec le marié de 1829.'),
 (967049,127,True,'Jacques','SIEGFRIED','M',('ABT 1789',''),None,'Journalier en 1809','CH18 CH15 CH27 RZT195','Âgé de vingt ans lorsqu’il épouse Marguerite Lux. Le mariage mentionne ses parents Jacques et Élisabeth Borst, probablement les mêmes que ceux de Marie Anne.'),
 (967050,None,False,'Marguerite','LUX','F',None,None,'','CH18 RZT195','Épouse de Jacques Siegfried le 28 juillet 1809 à Riedseltz.'),
 (967051,None,False,'Valentin','FIX','M',None,None,'Tisserand puis cultivateur','CH30 CH28','À Aschbach, Valentin est tisserand, âgé de 29 ans, quand il signe la naissance de son fils en 1810. Il est cultivateur au mariage de 1843.'),
 (967052,None,False,'Catherine','SCHNEIDER','F',None,None,'','CH30 CH28','Mère de François Charles Fix, domiciliée à Aschbach au mariage de son fils.'),
])
unions.extend([
 (967501,967001,967002,None,None,'RZH1 RZH19 RZH18'),
 (967502,967003,967004,'9 MAY 1825',R,'RZT361 H8 RZH18'),
 (967503,120,967005,'27 JAN 1814',R,'RZT264 RZH17 RZH37'),
 (967504,967010,967009,'27 AUG 1850',R,'RZT581 RZH11'),
 (967505,967011,967012,'5 MAY 1828',R,'RZT364 RZH6 RZH21'),
 (967506,967013,967014,'12 DEC 1833',R,'RZT468 RZH7'),
 (967507,967017,967015,'18 FEB 1829',R,'RZT375 RZH8 RZH20'),
 (967508,967019,967020,'9 FEB 1803',R,'RZT163 RZH23 RZH24'),
 (967509,967016,967018,'10 JAN 1837',R,'RZT470 RZH9 RZH22'),
 (967510,967022,967021,'29 MAY 1852',R,'RZT540 RZH3 H8'),
 (967511,967024,967023,'28 MAY 1858',R,'RZT699 RZH4 H8'),
 (967512,967025,967026,'5 APR 1866',R,'RZT758 RZH5 H8'),
 (967513,967027,967028,'2 OCT 1872',R,'RZT760 RZH35 H8'),
 (967514,967032,967033,'15 JAN 1819',R,'RZT268 RZH31 RZH32'),
 (967515,967035,967036,None,None,'RZH26 RZH28'),
 (967516,967038,967037,'27 NOV 1842',R,'RZT421 CF37'),
 (967517,967040,967039,'27 NOV 1850',R,'RZT558 CF37'),
 (967518,967049,967050,'28 JUL 1809',R,'CH18 RZT195'),
 (967519,967030,967029,'29 JAN 1843',R,'CH28 RZT560'),
 (967520,967051,967052,None,None,'CH30 CH28'),
 (967521,967053,967042,None,None,'HAG73')
])
relations.append((120,967005,'Union possible','Union possible','RZT264 RZH17 RZH37'))
relations.append((960046,967031,'Époux possible','Épouse possible','RZT612 RZT639 CF37'))


# Foyers 2153, 2156 et 3121 de Thalexweiler et rapprochements avec l’index de Bous.
people.extend([
 (966001, 102, True, 'Maria', 'WEIS', 'F', ('27 MAR 1823', 'Ensdorf (Sarre)'), ('28 JAN 1894', 'Schwarzenholz (Sarre)'), '', 'RSRT374 RSRT544 RSRMARIA1823 SW11 TWE2 SWG30030 SWG30035 SWG18542 KBT155 KBT405', 'Le livre de Thalexweiler écrit Weiß. Il nomme Johann Peter et Maria Josephine Jager comme parents. Le rattachement de son frère présumé Peter à ce foyer reste à vérifier. Maria Katharina chez Schober. Deux dates et deux paroisses sont proposées pour la cérémonie religieuse. La date civile concorde.'),
 (966002, 966102, False, 'Johann', 'ROLLAR', 'M', ('26 DEC 1819', 'Thalexweiler (Sarre)'), ('20 MAY 1893', 'Schwarzenholz (Sarre)'), 'Tuilier et journalier', 'RSRT374 RSRROLLAR TWE3 SWG30030 SWG30035 SWG18542 KBT155 KBT405', 'Rollar ou Rollard. Le foyer 2156 distingue le mariage civil à Eppelborn le 12 janvier 1844 du mariage religieux à Hülzweiler le 24 février. Pour la seconde cérémonie, Schober propose le 18 janvier à Thalexweiler. Comparer les deux registres Kb 6 avant de choisir.'),
 (966003, 964169, True, 'Nikolaus', 'ROLLAR', 'M', ('25 MAY 1791', 'Thalexweiler (Sarre)'), ('15 JAN 1854', 'Thalexweiler (Sarre)'), 'Cultivateur et journalier', 'RSRT374 RSRROLLAR TSR373', 'Le foyer 2153 le dit fils de Johann Rollar et Elisabeth Wagner. Sept enfants y figurent.'),
 (966004, 964170, True, 'Apollonia', 'BRUTSCHER', 'F', ('ABT 1797', 'Weiskirchen (Sarre)'), ('2 DEC 1864', 'Thalexweiler (Sarre)'), 'Domestique', 'RSRT374 RSRROLLAR', 'La cérémonie religieuse a lieu le 7 janvier 1819 à Thalexweiler. Elle serait la fille de Peter Johann Brutscher et Catharina Muth.'),
 (966005,205,True,'Anna Maria','JÄGER','F',('1 NOV 1795','Blieskastel (Sarre)'),('13 SEP 1868','Schwalbach (Sarre)'),'','RSRANNA1795 RSRB183 RSRB129 RSRB124 RSR410 RSR411 SW11','Sœur proposée pour Anna Maria Josefine, épouse de Weis. L’index de Bous mentionne aussi une seconde union en 1834 avec Mathias Gärtner.'),
 (966006,None,False,'Johann Georg','GEBER','M',('21 APR 1782','Derlen (Sarre)'),('2 NOV 1827','Griesborn (Sarre)'),'','RSRGEBER RSRANNA1795 RSRB129 RSRB183','Le même index situe son premier mariage avec Katharina Rupp en 1809 et le second avec Anna Maria Jager en 1826.'),
 (966007,102,True,'Elisabeth','WEIS','F',('1821',''),None,'','RSRELI1821 RSRB503 RSRB55 SW11 SWG8848 SWG29887','L’index de Bous indique Thalexweiler, la généalogie de go2sellef Schwarzenholz. Les deux donnent Sebastian Bommersbach pour époux. La naissance proposée précède de quatre ans le mariage de ses parents présumés. Vérifier la filiation dans son acte de mariage. Schober propose le 29 avril à Schwarzenholz et un mariage au village le 7 août 1841, dix jours après la date de Saarwellingen.'),
 (966008,None,False,'Sebastian','BOMMERSBACH','M',('1803','Schwarzenholz (Sarre)'),('10 NOV 1861','Gravelotte'),'','RSRBOMMER RSRB55 RSRB503 RSRELI1821 SWG6776 SWG8848','Le relevé de go2sellef donne d’abord Katharina Folz puis Elisabeth Weis pour épouses. Le jour et l’année de naissance concordent entre les relevés. Le mois hésite entre janvier et octobre. Schober le dit menuisier.')
])
unions.extend([
 (966101,966002,966001,'12 JAN 1844','Eppelborn (Sarre)','RSRT374 RSRROLLAR RSRMARIA1823'),
 (966102,966003,966004,'31 DEC 1818','Eppelborn (Sarre)','RSRT374'),
 (966103,966006,966005,'23 MAY 1826','Bous (Sarre)','RSRGEBER RSRANNA1795 RSRB129 RSRB183'),
 (966104,966008,966007,'28 JUL 1841','Saarwellingen (Sarre)','RSRBOMMER RSRELI1821 RSRB55 RSRB503')
])

# La famille de Willy Pieper. Les rattachements tirés des arbres restent à vérifier.
people.extend([
    (902101, 18, True, 'Madeleine', 'MULLER', 'F', ('21 NOV 1842', 'Saint-Avold'), ('23 SEP 1843', 'Saint-Avold'), '', 'PMH12 M7', 'Madeleine serait morte en septembre 1843, onze mois avant la naissance de son frère présumé Pierre.'),
    (902102, 18, True, 'Jean', 'MULLER', 'M', ('26 APR 1846', 'Saint-Avold'), ('12 NOV 1846', 'Saint-Avold'), '', 'PMH13 M7', 'Le relevé de Saint-Avold lui donne six mois à son décès.'),
    (902103, 902102, True, 'Marie Anne', 'NOUSSE', 'F', ('15 JUL 1815', 'Loupershouse'), None, '', 'PMH4 PMH5 PMH6 PMH7 PMH8 MD11', 'Seconde épouse de François Muller, veuf de Catherine Foltz. Jacobs indique le 1er avril 1878 à Merlebach pour son décès. Gengro reprend pour le décès la date et le lieu des noces de 1850. Le registre de Merlebach reste à vérifier.'),
    (902104, None, False, 'Jean', 'NOUSSE', 'M', ('19 APR 1757', 'Guebenhouse'), ('21 MAR 1833', 'Loupershouse'), 'Manœuvre et charretier', 'PMH7 PMH9 PMH10', 'Veuf d’Anne Marie Becker au mariage avec Anne Portha en octobre 1814.'),
    (902105, None, False, 'Anne', 'PORTHA', 'F', ('19 DEC 1779', 'Loupershouse'), ('25 FEB 1860', 'Folkling'), '', 'PMH7 PMH9 PMH11', 'Le relevé du mariage emploie la graphie Portha. La filiation de Marie Anne reste à vérifier.'),
    (902106, 36, True, 'Magdeleine', 'MULLER', 'F', ('22 JUL 1818', 'Saint-Avold'), ('18 SEP 1898', 'Henrichemont, Cher, France'), '', 'PMH14 PMH15 PMH16 M11', 'La transcription de la naissance nomme Pierre, cloutier, et Catherine Mathieu. Les parents auraient donné leur consentement au mariage devant un notaire de Saint-Avold le 18 avril 1843.'),
    (902107, 36, True, 'Bernard', 'MULLER', 'M', ('29 OCT 1820', 'Saint-Avold'), ('24 AUG 1898', 'Paris 20ᵉ'), 'Cloutier, puis journalier', 'PMT2 PMT1 PMT3 PMH17 PMH18 M11 PMT4 PMT8 PMT9 PMT12 PMT17 PMT22', 'À Paris, il est journalier en 1891 et en 1898. Son acte de décès le dit né à Saint-Avold, fils de Pierre Muller et de Catherine Mathieu, veuf de Marguerite. Le nom de celle-ci semble écrit Pratz. Mort le 24 août à une heure du soir, déclaré le 25. La date de naissance exacte vient des arbres. Homme de peine en 1885 et 1889. Au décès de son épouse en janvier 1891, il est dit sans profession. Le 8 septembre 1890, le grand-père d’Albert Émile, 70 ans, signe au 26 rue Duris. Le 20 février 1893, le décès de sa fille Marguerite le situe boulevard de Ménilmontant. Les 75 ans indiqués dépassent de près de trois ans l’âge qu’implique la naissance proposée en octobre 1820.'),
    (902108, 36, True, 'Marguerite', 'MULLER', 'F', ('4 SEP 1822', 'Saint-Avold'), None, '', 'PMH21 M11', 'Épouse présumée de Jean Besier. Une autre Marguerite naît dans la famille six ans après elle.'),
    (902109, 36, True, 'Gaspard', 'MULLER', 'M', ('25 SEP 1824', 'Saint-Avold'), ('11 JUL 1871', 'Saint-Avold'), '', 'PMH23 M11', 'Les deux arbres le placent entre Marguerite et Marie Anne.'),
    (902110, 36, True, 'Marie Anne', 'MULLER', 'F', ('18 AUG 1826', 'Saint-Avold'), ('23 APR 1893', 'Henrichemont, Cher, France'), '', 'PMH24 PMH25 M11', 'Maria Anne chez Roland Berthe. Elle aurait rejoint sa sœur Magdeleine à Henrichemont.'),
    (902111, 36, True, 'Marguerite', 'MULLER', 'F', ('4 NOV 1828', 'Saint-Avold'), ('31 OCT 1831', 'Saint-Avold'), '', 'PMH27 M11', 'La plus jeune des deux Marguerite serait morte avant ses trois ans.'),
    (902112, None, False, 'Étienne Félix', 'GUENIN', 'M', ('21 OCT 1816', 'Henrichemont, Cher, France'), ('17 NOV 1882', 'Henrichemont, Cher, France'), 'Voiturier', 'PMH14 PMH15 PMH16', 'Félix dans les recensements cités par Roland Berthe.'),
    (902113, None, False, 'Marguerite', 'PRINTZ', 'F', ('17 NOV 1834', 'Saint-Avold'), ('31 JAN 1891', 'Paris 20ᵉ'), 'Journalière', 'PMT4 PMT5 PMT6 PMT8 PMT9 PMT1 PMT2 PMT3 PMH19 PMH20 PMT22', 'Nommée Prince en 1885, Printz en 1889. Les deux mariages donnent le même époux et la même adresse. L’acte 435 confirme le décès de Marguerite Prince à 56 ans, au 4 rue de la Chine. Elle habite 41 rue des Amandiers avec Bernard. Son père se prénomme Jacques et sa mère Marguerite. Le nom de cette dernière reste à contrôler. La date de naissance exacte vient des arbres. Le décès de sa fille en 1893 donne encore le nom de Printz.'),
    (902114, None, False, 'Jean', 'BESIER', 'M', ('15 JUN 1827', 'Saint-Avold'), ('25 JUL 1870', 'Saint-Avold'), 'Maçon', 'PMH21 PMH22', 'Le nom est aussi écrit Bezier. La descendance varie d’un relevé à l’autre.'),
    (902115, None, False, 'Étienne', 'VIALLARD', 'M', ('23 OCT 1822', 'Saint-Clément, Allier, France'), ('17 JAN 1879', 'Henrichemont, Cher, France'), '', 'PMH24 PMH25 PMH26', 'Également écrit Vialard.'),
    (902116, 38, True, 'Pierre Louis', 'DOR', 'M', ('25 AUG 1823', 'Hestroff'), None, '', 'PMH28 PMH29 PMH36', 'L’index de mariage n° 1381416 associe Pierre Louis Dor à Marguerite Osbild et cite Jean Dor et Anne Kieffer comme parents. Le jour de naissance vient de l’arbre de bejoke.'),
    (902117, 38, True, 'Jean Jacques', 'DOR', 'M', ('8 OCT 1830', 'Hestroff'), None, '', 'PMH28 PMH30 PMH33 PMH34 PMH36', 'Sa déclaration d’option du 26 avril 1872 à Verdun donne le 8 octobre. L’arbre de bejoke donne le 7. Barbe Gusse le nomme comme mari. La filiation, absente des options, reste à vérifier.'),
    (902118, 38, True, 'Jean Pierre', 'DOR', 'M', ('4 MAR 1833', 'Hestroff'), None, '', 'PMH28 PMH31 PMH36', 'L’index des naissances n° 7085987 réunit Jean Pierre Dor et le couple Dor et Kieffer. La date vient de bejoke.'),
    (902119, 38, True, 'François', 'DOR', 'M', ('1 APR 1835', 'Hestroff'), None, 'Cocher à Paris en 1872', 'PMH28 PMH32 PMH35 PMH36', 'Le 1er juillet 1872, il déclare dans le 9ᵉ arrondissement de Paris habiter au 13 rue Duperré. Son option confirme le jour et le lieu de naissance donnés par bejoke.'),
    (902120, None, False, 'Barbe', 'GUSSE', 'F', ('1835', 'Metz'), None, '', 'PMH34 PMH33', 'Le 26 avril 1872 à Verdun, Barbe déclare être née à Metz. La fiche semble porter le 5 février, l’index donne le 5 mars. La naissance reste à vérifier. Son mari Jean Jacques Dor l’assiste et signe aussi sa déclaration.'),
    (902121, 8, True, 'Ludwig', 'PIEPER', 'M', ('12 FEB 1856', 'Sarrelouis (Saarlouis)'), ('12 JAN 1938', 'Sarrelouis (Saarlouis)'), 'Commerçant', 'PMH45 PMH46 PMH48 PLU1 PLU2 PLU3 PLU4 PLU8 PLU9 PLU10 PLU11 PLU12 PLU13 PLU14 PLU15 PLU16 PLU17 PLU18 PLU20 PLU21 PLU22 PLU23 PLU24 PLU25 PLU26 PLU27 PLU28 PLU29 PLU30 PLU37 PLU38 PLU52 PLU67 PADR1 PADR2 PADR3 PADR5', 'La maison Pieper situe en 1885 la fondation du commerce par Ludwig et son épouse Johanna. Le fonds Schleiden à Sarrebruck décrit huit vues du magasin de Sarrelouis. Sur la neuvième notice, celle d’un groupe vers 1920, personne n’est identifié. Le tribunal de Sarrelouis inscrit la maison Ludwig Pieper sous le n° A 396 le 21 août 1911 et nomme son propriétaire Ludwig, commerçant. L’annuaire de 1911 donne un Louis Pieper au 2 Schlächterstraße. En 1927, le commerçant Ludwig Pieper du 4 General-Wildstraße est très probablement le fondateur, vu le point de départ des obsèques. Il existe aussi un Ludwig le jeune, associé en 1920. À Dillingen, le relevé d’un bail de 1925 nomme la firme Ludwig Pieper et Eugen Levy. En 1927, l’annuaire inscrit au 59 Stummstraße Eugen Levy et un commerce de linge au nom de Franz Pieper. Il reste à comparer les inscriptions des deux entreprises au registre du commerce. À Noël 1935 et 1936, le chausseur Hecker situe sa boutique en face de la maison Pieper. En janvier 1938, Johanna Pieper née Fuhrmann annonce la mort de son mari à la suite d’un accident. Le cortège est annoncé au départ du 4 General-Wildstraße. Le personnel du magasin rend hommage à son fondateur. Le Ludwig du paquebot Bremen en 1936 est un autre homme. Il a 36 ans et nomme son épouse Meta. La chambre de commerce de la Sarre présente Hans Pieper, dirigeant à partir de 1969, comme le petit-fils du fondateur, sans préciser la génération intermédiaire. La fraternité avec Auguste proposée par sichel57 reste à établir.'),
    (902122, None, False, 'Johanna', 'FUHRMANN', 'F', ('1861', ''), None, '', 'PMH46 PMH47 PLU9 PLU10 PLU11 PLU13 PLU30', 'Une habitante de Sarrelouis se souvenait du petit poêle à charbon autour duquel Johanna et Ludwig se réchauffaient au marché. Florian Russi rapporte son récit. L’arbre de sichel57 la donne pour épouse de Ludwig en 1882. Elle signe l’avis de décès de Ludwig publié le 14 janvier 1938 sous le nom de Johanna Pieper née Fuhrmann. La date du mariage reste à vérifier.'),
    (974280, None, False, 'Hans', 'PIEPER', 'M', ('31 OCT 1929', ''), ('MAR 2019', ''), 'Dirigeant du grand magasin Ludwig Pieper', 'PLU52 PLU53 PLU9 PLU54', 'Le lien avec Willy reste hypothétique. La chambre de commerce de la Sarre dit Hans petit-fils du fondateur de 1885. Elle ne nomme pas ses parents. Après des études d’économie, il entre dans la maison en 1957 et en prend seul la direction en 1969. Vice-président de la chambre de 1977 à 1993, il reçoit la croix du Mérite de première classe de la République fédérale d’Allemagne et la médaille d’honneur de la chambre. La revue de la chambre date sa mort du 13 mars 2019. Saarland Biografien, qui cite cette revue, donne le 12.'),
    (902123, 73, True, 'Anne Élisabeth', 'MATHIEU', 'F', ('3 JAN 1775', 'Saint-Avold'), None, '', 'PMH51 PMH38 PMH39', 'Filiation proposée par la reconstitution de Saint-Avold citée par Édouard Jacobs.'),
    (902124, 73, True, 'Apolline', 'MATHIEU', 'F', ('10 JAN 1777', 'Saint-Avold'), ('19 MAR 1814', 'Saint-Avold'), '', 'PMH52 PMH38 PMH39', 'Filiation proposée par la reconstitution de Saint-Avold citée par Édouard Jacobs.'),
    (902125, 73, True, 'Christian', 'MATHIEU', 'M', ('9 MAR 1779', 'Saint-Avold'), ('3 FEB 1788', 'Saint-Avold'), '', 'PMH53 PMH38 PMH39', 'Filiation proposée par la reconstitution de Saint-Avold citée par Édouard Jacobs.'),
    (902126, 73, True, 'Joseph', 'MATHIEU', 'M', ('30 JUN 1781', 'Saint-Avold'), None, '', 'PMH54 PMH38 PMH39', 'Filiation proposée par la reconstitution de Saint-Avold citée par Édouard Jacobs.'),
    (902127, 73, True, 'Anne Marie', 'MATHIEU', 'F', ('31 AUG 1783', 'Saint-Avold'), ('30 JUL 1784', 'Saint-Avold'), '', 'PMH55 PMH38 PMH39', 'Filiation proposée par la reconstitution de Saint-Avold citée par Édouard Jacobs.'),
    (902128, 73, True, 'Jean Philippe', 'MATHIEU', 'M', ('4 JUN 1785', 'Saint-Avold'), ('2 JUL 1788', 'Saint-Avold'), '', 'PMH56 PMH38 PMH39', 'Filiation proposée par la reconstitution de Saint-Avold citée par Édouard Jacobs.'),
    (902129, 902103, True, 'Marie Anne Isabelle', 'GUENIN', 'F', ('22 FEB 1848', 'Henrichemont, Cher, France'), None, '', 'PMH57 PMH14 PMH16', 'Maria dans le relevé du recensement de 1856.'),
    (902130, 902103, True, 'Catherine Émilienne', 'GUENIN', 'F', ('12 FEB 1850', 'Henrichemont, Cher, France'), ('5 MAR 1916', 'Henrichemont, Cher, France'), '', 'PMH58 PMH14 PMH16', 'Émilienne dans le relevé du recensement de 1856.'),
    (902131, 902103, True, 'Pauline', 'GUENIN', 'F', ('22 JUN 1852', 'Henrichemont, Cher, France'), None, 'Chemisière', 'PMH59 PMH14 PMH16', 'Pauline figure dans le relevé du recensement de 1856.'),
    (902132, 902103, True, 'Madeleine Armanda', 'GUENIN', 'F', ('18 NOV 1854', 'Henrichemont, Cher, France'), ('28 NOV 1858', 'Henrichemont, Cher, France'), '', 'PMH60 PMH14 PMH16', 'Amanda dans le relevé du recensement de 1856.'),
    (902133, 902103, True, 'Étienne Athanase Désiré', 'GUENIN', 'M', ('29 DEC 1857', 'Henrichemont, Cher, France'), ('28 OCT 1894', 'Henrichemont, Cher, France'), 'Tonnelier', 'PMH61 PMH14 PMH16', 'Le prénom Athanase est aussi transcrit Anasthase.'),
    (902134, 902103, True, 'Félicité Rosalie', 'GUENIN', 'F', ('24 FEB 1860', 'Henrichemont, Cher, France'), ('9 JUL 1935', 'Henrichemont, Cher, France'), '', 'PMH62 PMH14 PMH16', 'Rose dans le relevé du recensement de 1861.'),
    (902135, 902104, False, 'Marguerite', 'MULLER', 'F', ('3 APR 1857', 'Saint-Avold'), ('18 FEB 1893', 'Paris 20ᵉ'), 'Journalière et vernisseuse', 'PMT9 PMT10 PMT15 PMT11 PMT12 PMT13 PMT14 PMH63 PMH17 PMH18 PMT17 PMT18 PMT19 PMT22 PMT23 PMT24 PMT25 PMT26 PMT27 PMT34 PMT36', 'La date de naissance au mariage l’identifie à l’aînée des deux Marguerite. Elle signe en 1889, en présence de ses parents. Journalière en 1885, 1887, 1889 et 1891, vernisseuse en 1888 et 1890. Le mariage nomme Jean, Herminie et Émilie Marie Marguerite. En 1890 son père Bernard déclare la mort d’Albert Émile. Au décès du premier Albert, la famille habite 10 impasse du Montferrat. Elle meurt chez elle, au 26 rue Duris, le 18 février 1893 à huit heures et demie du soir. Jean Baptiste déclare le décès le 20. La table la donne sous Hector et sous Muller, chaque fois au n° 677. La veuve de Pierre Muller de 1901 est une autre femme. Le second mariage de son veuf à Vacon confirme le 18 février 1893 à Paris.'),
    (902136, 902104, True, 'Bernard', 'MULLER', 'M', ('18 DEC 1858', 'Saint-Avold'), ('23 DEC 1891', 'Paris 20ᵉ'), 'Vernisseur', 'PMT1 PMT2 PMT3 PMH64 PMH17 PMH50 PMT4 PMT7', 'Vernisseur de 33 ans, né à Saint-Avold. Il habite rue des Amandiers, comme son père Bernard, journalier. Sa mère Marguerite est déjà morte. Son décès au 4 rue de la Chine le 23 décembre à sept heures du soir est déclaré le 24. Sa date de naissance précise vient des généalogies. L’acte de décès de sa mère donne aussi le 41 rue des Amandiers.'),
    (902137, 902104, False, 'Pierre', 'MULLER', 'M', ('11 APR 1861', 'Saint-Avold'), None, 'Vernisseur', 'PMT8 PMT16 PMT9 PMH65 PMH17 PMH18', 'En 1885, il habite avec ses parents au 6 rue des Amandiers. Le mariage nomme sa mère Marguerite Prince et, parmi les témoins, Pierre Printz, fossoyeur. Le mot qui suit « oncle de » paraît désigner l’épouse. Le patronyme du témoin ne suffit pas à le rattacher à la mère du marié. Le divorce figure en marge.'),
    (902138, 902104, True, 'Anne', 'MULLER', 'F', ('20 MAY 1863', 'Saint-Avold'), None, '', 'PMH66 PMH17 PMH18', 'Enfant attribué à Bernard Muller et Marguerite Printz par les arbres consultés.'),
    (902139, 902104, True, 'Jean', 'MULLER', 'M', ('6 JUL 1865', 'Saint-Avold'), None, '', 'PMH67 PMH17 PMH18 PMT9 PMT11', 'Enfant attribué à Bernard Muller et Marguerite Printz par les arbres consultés. Le frère de la mariée en 1889, Jean, découpeur au 6 rue des Amandiers, est dit âgé de 24 ans. Le témoin de 1888 est dit âgé de 23 ans. Chaque fois, un an de plus que selon la naissance proposée. Rapprochement à contrôler.'),
    (902140, 902104, True, 'Marie Anne', 'MULLER', 'F', ('24 MAR 1867', 'Saint-Avold'), ('12 JAN 1871', 'Saint-Avold'), '', 'PMH68 PMH17 PMH18', 'Enfant attribué à Bernard Muller et Marguerite Printz par les arbres consultés.'),
    (902141, 902104, True, 'Henry', 'MULLER', 'M', ('13 JAN 1870', 'Saint-Avold'), ('30 NOV 1870', 'Saint-Avold'), '', 'PMH69 PMH17 PMH18', 'Enfant attribué à Bernard Muller et Marguerite Printz par les arbres consultés.'),
    (902142, 902104, True, 'Marie', 'MULLER', 'F', ('23 JAN 1873', 'Saint-Avold'), ('23 JAN 1873', 'Saint-Avold'), '', 'PMH70 PMH17 PMH18', 'Selon Jacobs, cette première Marie naît et meurt le même jour.'),
    (902143, 902104, True, 'Marguerite', 'MULLER', 'F', ('13 JAN 1874', 'Saint-Avold'), None, '', 'PMH71 PMH17 PMH18', 'La seconde Marguerite de la fratrie.'),
    (902144, 902104, True, 'Marie', 'MULLER', 'F', ('10 JUN 1876', 'Saint-Avold'), ('16 AUG 1879', 'Saint-Avold'), '', 'PMH72 PMH17 PMH18', 'Seconde Marie, trois ans après celle de 1873.'),
])
unions.extend([
    (902101, 36, 902103, '7 JAN 1850', 'Loupershouse', 'PMH4 PMH5 PMH6 M7'),
    (902102, 902104, 902105, '3 OCT 1814', 'Loupershouse', 'PMH9 PMH10 PMH11'),
    (902103, 902112, 902106, '2 MAY 1843', 'Henrichemont, Cher, France', 'PMH14 PMH15 PMH16'),
    (902104, 902107, 902113, '27 JAN 1857', 'Saint-Avold', 'PMH17 PMH18 PMH19'),
    (902105, 902114, 902108, '15 NOV 1854', 'Saint-Avold', 'PMH21 PMH22'),
    (902106, 902115, 902110, '23 FEB 1856', 'Henrichemont, Cher, France', 'PMH24 PMH25 PMH26'),
    (902107, 902117, 902120, 'BEF 27 APR 1872', '', 'PMH33 PMH34'),
    (902108, 902121, 902122, '1882', '', 'PMH46 PMH47'),
])
# L’hommage de la chambre de commerce ne précise pas le parent intermédiaire.
relations.append((902121,974280,'Petit-fils','Grand-père','PLU52 PLU9'))

# Schwarzenholz, les foyers Weis et Maas, puis le mariage Mohr à Paris en 1934.
people.extend([
    (966020, 51, True, 'Elisabeth', 'WEIS', 'F', ('23 OCT 1854', 'Schwarzenholz (Sarre)'), ('19 APR 1856', 'Schwarzenholz (Sarre)'), '', 'TWZ966020 WZ102 WZ103', 'Première enfant attribuée à Peter Weis et Anna Maria Leinenbach, morte avant son deuxième anniversaire.'),
    (966021, 51, True, 'Peter', 'WEIS', 'M', ('14 FEB 1857', 'Schwarzenholz (Sarre)'), ('18 MAY 1913', 'Schwarzenholz (Sarre)'), 'Mineur', 'TWZ966021 WZ102 WZ103', 'Époux présumé d’Anna Maria Schneider. Son frère Johann serait né le même jour, dix ans après lui.'),
    (966022, 51, True, 'Barbara', 'WEIS', 'F', ('17 MAR 1861', 'Schwarzenholz (Sarre)'), ('6 DEC 1918', 'Püttlingen (Sarre)'), '', 'TWZ966022 WZ102 WZ103', 'Le relevé renvoie au foyer 1223 de Gauer pour son union avec Peter Maas. Les enfants y portent deux noms de famille.'),
    (966023, 51, True, 'Heinrich', 'WEIS', 'M', ('29 JAN 1864', 'Schwarzenholz (Sarre)'), ('15 JAN 1887', 'Altenkessel (Sarre)'), 'Mineur', 'TWZ966023 WZ102 WZ103', 'D’après le relevé de Falk, il meurt sept mois après son mariage à Altenkessel.'),
    (966024, 51, True, 'Johann', 'WEIS', 'M', ('14 FEB 1867', 'Schwarzenholz (Sarre)'), ('3 JUN 1921', 'Schwarzenholz (Sarre)'), 'Mineur', 'TWZ966024 WZ102 WZ103', 'Le Johann Weis marié à Anna Klein est né seize ans après le premier Johann, mort en bas âge.'),
    (966025, 966113, True, 'Katharina', 'ZIEGLER', 'F', ('2 DEC 1815', 'Falscheid (Sarre)'), ('13 DEC 1853', 'Kölln (Sarre)'), '', 'TWZ966025 WZ102', 'Première épouse présumée de Peter Weis. Le relevé la fait mourir en décembre 1853, deux mois avant les secondes noces de Peter.'),
    (966026, 966111, True, 'Margaretha', 'WEIS', 'F', ('9 MAR 1849', 'Schwarzenholz (Sarre)'), None, '', 'TWZ966026 WZ102 TWZ966025', 'Fille attribuée au premier mariage de Peter Weis avec Katharina Ziegler.'),
    (966027, 966111, True, 'Johann', 'WEIS', 'M', ('5 JUN 1851', 'Schwarzenholz (Sarre)'), ('10 SEP 1851', 'Schwarzenholz (Sarre)'), '', 'TWZ966027 WZ102 TWZ966025', 'Fils attribué à Katharina Ziegler, mort à trois mois.'),
    (966028, 966112, True, 'Anna Maria', 'LEINENBACH', 'F', ('17 OCT 1845', 'Schwarzenholz (Sarre)'), ('12 MAY 1848', 'Schwarzenholz (Sarre)'), '', 'TWZ966028 WZ103 AM1845 AM1810', 'Falk la donne pour fille d’Anna Maria Leinenbach, future épouse de Peter Weis. Un autre relevé la rattache à l’homonyme née le 15 mars 1810, fille de Johann Leinenbach et Barbara Schmitt. Vérifier la naissance de 1845.'),
    (966029, None, False, 'Anna Maria', 'SCHNEIDER', 'F', ('15 AUG 1858', 'Schwarzenholz (Sarre)'), ('11 MAR 1921', 'Schwarzenholz (Sarre)'), '', 'TWZ966029', 'Le foyer 2110 de Gauer est cité pour son union avec Peter Weis.'),
    (966030, None, False, 'Peter', 'MAAS', 'M', ('21 AUG 1860', 'Sprengen (Sarre)'), ('12 DEC 1909', 'Püttlingen (Sarre)'), 'Mineur', 'TWZ966030', 'Le relevé propose un mariage à Schwarzenholz en 1883 et une installation à Püttlingen dans les années 1890.'),
    (966031, None, False, 'Antonie', 'BARTOSCH', 'F', ('27 JUN 1868', 'Petite-Rosselle'), ('1941', 'Saarwellingen (Sarre)'), '', 'TWZ966031 TWZP60 TWZP7 SWG36075', 'Le relevé la marie à Heinrich Weis en 1886. L’index signale une Antonia Bartosch née la même année à Petite-Rosselle, épouse de Johann Alt en 1889. Pour les identifier, vérifier le veuvage dans ce second acte. Rechercher également sous Bartusch, graphie relevée pour la femme de Johann Alt. Le mariage de 1889 pourrait préciser le veuvage.'),
    (966032, None, False, 'Anna', 'KLEIN', 'F', ('29 MAR 1871', 'Schwarzenholz (Sarre)'), ('13 NOV 1949', 'Schwarzenholz (Sarre)'), '', 'TWZ966032', 'Falk donne pour surnom « klein Änn ». Le couple avec Johann Weis est renvoyé au foyer 2111 de Gauer.'),
    (966033, None, False, 'Johann', 'ZIEGLER', 'M', ('23 APR 1777', 'Eiweiler (Sarre)'), ('27 DEC 1833', 'Schwarzenholz (Sarre)'), 'Cordonnier', 'TWZ966033', 'Père présumé de Katharina. Le relevé cite les familles 970 chez Sauer et 2319 chez Gauer.'),
    (966034, None, False, 'Margaretha', 'PREDIGER', 'F', ('6 JUN 1782', 'Reisweiler (Sarre)'), ('9 NOV 1854', 'Schwarzenholz (Sarre)'), '', 'TWZ966034', 'Le relevé cite les livres des familles de Schwarzenholz et de Lebach pour le couple Ziegler et Prediger.'),
    (966035, 966115, True, 'Barbara', 'MAAS', 'F', ('4 JAN 1881', 'Schwarzenholz (Sarre)'), ('11 FEB 1962', 'Sarrebruck (Sarre)'), '', 'TWZ966035 TWZ966022 TWZ966030', 'Née avant les noces de 1883. Le relevé indique une légitimation par Peter Maas, à vérifier dans le registre.'),
    (966036, 966115, True, 'Mathias', 'WEISS', 'M', ('22 JAN 1883', 'Schwarzenholz (Sarre)'), ('5 MAR 1972', 'Völklingen (Sarre)'), '', 'TWZ966036 TWZ966022 TWZ966030', 'Né dix mois avant les noces. Falk maintient le nom Weiss et signale une légitimation par Peter Maas.'),
    (966037, 966115, True, 'Katharina', 'MAAS', 'F', ('28 AUG 1884', 'Schwarzenholz (Sarre)'), ('16 JUL 1955', 'Sarrebruck (Sarre)'), '', 'TWZ966037 TWZ966022 TWZ966030', 'Première naissance proposée après le mariage de novembre 1883.'),
    (966038, 966115, True, 'Maria', 'MAAS', 'F', ('24 FEB 1886', 'Schwarzenholz (Sarre)'), ('22 APR 1886', 'Schwarzenholz (Sarre)'), '', 'TWZ966038 TWZ966022 TWZ966030', 'La première Maria serait morte avant d’avoir deux mois.'),
    (966039, 966115, True, 'Anna Maria', 'MAAS', 'F', ('22 APR 1887', 'Schwarzenholz (Sarre)'), ('2 APR 1888', 'Sprengen (Sarre)'), '', 'TWZ966039 TWZ966022 TWZ966030', 'La naissance et le décès situent le passage de la famille de Schwarzenholz à Sprengen.'),
    (966040, 966115, True, 'Anna', 'MAAS', 'F', ('30 DEC 1888', 'Sprengen (Sarre)'), ('7 MAR 1961', 'Eschweiler (Allemagne)'), '', 'TWZ966040 TWZ966022 TWZ966030', 'Née à Sprengen en décembre, après le décès d’Anna Maria en avril.'),
    (966041, 966115, True, 'Johann', 'MAAS', 'M', ('12 JUN 1891', 'Sprengen (Sarre)'), None, '', 'TWZ966041 TWZ966022 TWZ966030', 'Le relevé situe ses noces avec Katharina Breuer à Püttlingen le 1ᵉʳ juillet 1912.'),
    (966042, 966115, True, 'Georg', 'MAAS', 'M', ('24 APR 1893', 'Sprengen (Sarre)'), ('8 MAY 1897', 'Püttlingen (Sarre)'), '', 'TWZ966042 TWZ966022 TWZ966030', 'Aîné des deux Georg. Le relevé le fait mourir à quatre ans.'),
    (966043, 966115, True, 'Ludwig', 'MAAS', 'M', ('11 APR 1895', 'Püttlingen (Sarre)'), ('18 SEP 1895', 'Püttlingen (Sarre)'), '', 'TWZ966043 TWZ966022 TWZ966030', 'Première naissance signalée à Püttlingen dans cette fratrie.'),
    (966044, 966115, True, 'Maria', 'MAAS', 'F', ('2 MAR 1897', 'Püttlingen (Sarre)'), ('20 NOV 1916', ''), '', 'TWZ966044 TWZ966022 TWZ966030', 'La seconde Maria est donnée célibataire au décès.'),
    (966045, 966115, True, 'Peter', 'WEISS', 'M', ('29 DEC 1898', 'Püttlingen (Sarre)'), None, 'Employé administratif', 'TWZ966045 TWZ966022 TWZ966030', 'Falk emploie la graphie Weiss pour ce fils de Peter Maas. Vérifier le nom à la naissance.'),
    (966046, 966115, True, 'Georg', 'WEISS', 'M', ('8 MAY 1900', 'Püttlingen (Sarre)'), ('15 JUN 1900', 'Püttlingen (Sarre)'), '', 'TWZ966046 TWZ966022 TWZ966030', 'Le second Georg porte le nom Weiss dans le relevé.'),
    (966047, 966115, True, 'Elisabeth', 'WEISS', 'F', ('28 MAY 1902', 'Püttlingen (Sarre)'), ('16 FEB 1984', 'Sarrelouis (Saarlouis)'), '', 'TWZ966047 TWZ966022 TWZ966030', 'Dernière des treize naissances proposées au foyer Maas et Weis.'),
    (966048, 25, True, 'Anne', 'MOHR', 'F', None, None, '', 'MZMPARIS MZM1891 KBJAKOBJ', 'Mère d’Anne Barbe, domiciliée à Sainte-Marie-aux-Chênes en 1934. Il pourrait s’agir d’Anna Mohr, née le 9 mai 1891 à Schwarzenholz selon Lecoeuvre. L’acte de Paris ne nomme pas les grands-parents de la mariée.'),
    (966049, 966118, False, 'Anne Barbe', 'MOHR', 'F', ('21 DEC 1914', 'Sarrebruck (Sarre)'), ('4 SEP 2003', 'Paris 15ᵉ, France'), '', 'MZMPARIS EG10 MZM2003 MMX1 MMX2 MMX3 MMX4', 'À Sainte-Marie-aux-Chênes, une reconnaissance porte le nom d’Anne Barbe Mohr le 7 juin 1934, neuf jours avant ce mariage. L’identité de la personne reconnue reste à vérifier. La mariée réside à Paris en 1934 et reste domiciliée en Moselle. Sa mère Anne consent par acte authentique. L’acte ne nomme pas le père. Décès parisien n° 2364.'),
    (966050, 966120, False, 'Georges Henri', 'POIRIER', 'M', ('20 AUG 1908', 'Champlitte, Haute-Saône, France'), ('29 APR 1991', 'Châtillon-sur-Seine, Côte-d’Or, France'), 'Électricien', 'MZMPARIS MZM1934 MZM1991', 'Le mariage de 1934 indique les prénoms de ses parents. La mention marginale signale le divorce.'),
    (966051, None, False, 'Louis Émile', 'POIRIER', 'M', None, ('BEF 16 JUN 1934', ''), '', 'MZMPARIS', 'L’acte de mariage de Georges Henri le dit déjà décédé le 16 juin 1934.'),
    (966052, None, False, 'Louise Odile', 'MONTENOT', 'F', None, None, '', 'MZMPARIS', 'Veuve de Louis Émile Poirier et domiciliée à Beaune en juin 1934.'),
])

# Schwarzenholz, les foyers Weis et Maas, puis le mariage Mohr à Paris en 1934.
unions.extend([
    (966111, 102, 966025, '19 SEP 1848', 'Schwarzenholz (Sarre)', 'WZ102 TWZ966025'),
    (966112, None, 103, None, None, 'WZ103 TWZ966028'),
    (966113, 966033, 966034, '4 FEB 1800', 'Saarwellingen (Sarre)', 'TWZ966033 TWZ966034'),
    (966114, 966021, 966029, '19 NOV 1881', 'Schwarzenholz (Sarre)', 'TWZ966021 TWZ966029'),
    (966115, 966030, 966022, '27 NOV 1883', 'Schwarzenholz (Sarre)', 'TWZ966022 TWZ966030'),
    (966116, 966023, 966031, '15 JUN 1886', 'Altenkessel (Sarre)', 'TWZ966023 TWZ966031'),
    (966117, 966024, 966032, '21 NOV 1891', 'Schwarzenholz (Sarre)', 'TWZ966024 TWZ966032'),
    (966118, None, 966048, None, None, 'MZMPARIS'),
    (966119, 966050, 966049, '16 JUN 1934', 'Paris 15ᵉ, France', 'MZMPARIS'),
    (966120, 966051, 966052, None, None, 'MZMPARIS'),
])

# Les familles Michel de Rosselange et de Rombas.
people.extend([
    (968001, 974586, False, 'Anne Marie Marguerite Augustine', 'SCHMIT', 'F', ('20 DEC 1852', 'Rombas'), ('30 JAN 1929', 'Metz'), '', 'ROS1 SAL32 RMK4 RMI1 RMI2 RMK1 RMK3', 'Anne Marie Marguerite Schmitt dans la table de 1882. Le relevé de naissance de Rombas réunit les quatre prénoms sous la forme Schmit. Augustine Schmitt au mariage de sa fille en 1906 et au décès de son mari en 1919. Le décès à Metz reste à vérifier.'),
    (968002, 968101, False, 'Maria Julie Valérie', 'MICHEL', 'F', ('27 AUG 1884', 'Rombas'), ('23 JAN 1945', 'Ravensbrück, Allemagne'), '', 'ROS2 SAL32 ROS1 ROS63 ROS65 ROS72 ROS68 ROS69 ROS70 RMK1 RMK2 RMK3', 'Marie Kieffer née Michel dans l’arrêté, Maria Julie Valérie chez Philippe Pillet. Le Service historique de la Défense et le Journal officiel concordent sur le 27 août 1884 et le 23 janvier 1945. Les variantes du 25 août et du 23 mars sont écartées. Au mariage, Maria Michel est fille de Félix et d’Augustine Schmitt. Son lieu et sa date de naissance permettent de la distinguer de l’enfant de 1889.'),
    (968003, 968101, True, 'Marie Félicie', 'MICHEL', 'F', ('20 APR 1886', 'Rombas'), ('13 MAY 1927', 'Audun-le-Tiche'), '', 'ROS3 SAL32 ROS1', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968004, 968101, True, 'Marie Julie Valérie', 'MICHEL', 'F', ('17 OCT 1889', 'Rombas'), ('26 MAR 1892', 'Rombas'), '', 'ROS4 SAL32 ROS1', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968005, 968101, True, 'Valérie', 'MICHEL', 'F', ('21 DEC 1892', 'Rombas'), None, '', 'ROS5 SAL32 ROS1', 'Pillet donne une naissance en décembre 1892 puis un mariage avec Henri Jacquin le 25 janvier 1921 à Metz. À confirmer.'),
    (968006, 974585, False, 'Stanislas Lucien', 'KIEFFER', 'M', ('15 APR 1882', 'Metz'), ('13 FEB 1945', 'Dachau, Allemagne'), 'Fonctionnaire de justice (Justizoberinspektor)', 'ROS6 ROS2 ROS64 ROS65 ROS72 ROS66 ROS67 ROS73 ROS74 ROS75 RMK1 RMK2 RMK3 RMI9', 'Stanislas au Service historique de la Défense, Stanislas Lucien dans le Journal officiel. Le Livre-Mémorial donne Lucien, matricule 7078 le 22 janvier 1944 à Natzweiler, avec les mêmes dates de naissance et de décès. Stanislaus Luzian, greffier à Rombas au mariage de 1906. Il signe Lucien Kieffer. Le mémorial de Dachau donne Luzian, né et domicilié à Metz, Justizoberinspektor. La date de naissance, le lieu et la date du décès concordent avec le dossier de Caen. Ne pas confondre avec Lucien né en 1908 à Saint-Avold. En 1919, le déclarant du décès de Félix est probablement son gendre.'),
    (968007, 968102, True, 'Marcel Mathias Augustin', 'KIEFFER', 'M', ('7 NOV 1907', 'Château-Salins'), ('1 DEC 1987', 'Nice'), '', 'ROS7 ROS2 ROS6 ROS55 ROS69 ROS70', 'Décès à Nice n° 5549. La filiation vient de Philippe Pillet.'),
    (968008, 968102, True, 'Robert Marie Louis', 'KIEFFER', 'M', ('5 MAY 1909', 'Rombas'), ('17 JAN 1967', 'Metz'), '', 'ROS8 ROS2 ROS6 ROS69 ROS70', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968009, None, False, 'Laurent Conrad', 'EFFLING', 'M', ('11 JUL 1867', 'Eselborn, Luxembourg'), ('3 MAY 1936', 'Metz'), 'Hôtelier', 'ROS9 ROS3', 'Philippe Pillet situe un premier mariage avec Marie Malassé en 1892.'),
    (968010, 968103, True, 'Raymond Lucien Nicolas Joseph', 'EFFLING', 'M', ('16 JAN 1917', 'Rombas'), ('17 AUG 1993', 'Épinal'), 'Pâtissier, confiseur et cafetier', 'ROS10 ROS3 ROS9 ROS57', 'Décès à Épinal n° 574. La filiation vient de Philippe Pillet.'),
    (968011, None, False, 'Jean Pierre Léandre', 'GURY', 'M', ('29 JUL 1856', 'Rosselange'), ('16 SEP 1905', 'Rosselange'), '', 'ROS11 SAL36', 'Union indiquée par Philippe Pillet, à confirmer.'),
    (968012, 968104, True, 'Jules', 'GURY', 'M', ('15 MAR 1879', 'Rosselange'), ('26 AUG 1957', 'Moyeuvre-Grande'), '', 'ROS12 SAL36 ROS11', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968013, None, False, 'Marie Anne Augustine', 'SOUCHIER', 'F', ('14 JUL 1863', 'Rosselange'), None, '', 'ROS13 SAL37', 'Union indiquée par Philippe Pillet, à confirmer.'),
    (968014, 968105, True, 'Pauline', 'MICHEL', 'F', ('13 JUN 1885', 'Rosselange'), ('24 APR 1970', 'Rosselange'), '', 'ROS14 SAL37 ROS13', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968015, 968105, True, 'Jules', 'MICHEL', 'M', ('14 JAN 1887', 'Rosselange'), ('5 JUN 1948', 'Rosselange'), '', 'ROS15 SAL37 ROS13', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968016, 968105, True, 'Caroline', 'MICHEL', 'F', ('22 JAN 1889', 'Rosselange'), ('29 JUN 1959', 'Metz'), '', 'ROS16 SAL37 ROS13', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968017, 968105, True, 'Félix', 'MICHEL', 'M', ('21 NOV 1894', 'Rosselange'), ('3 JAN 1895', 'Rosselange'), '', 'ROS17 SAL37 ROS13', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968018, 968105, True, 'Charles', 'MICHEL', 'M', ('9 JUN 1900', 'Rosselange'), ('9 JUL 1953', 'Joeuf'), '', 'ROS18 SAL37 ROS13', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968019, None, False, 'Catherine', 'BRIESTIEL', 'F', ('17 FEB 1897', 'Rombas'), ('6 OCT 1975', 'Brumath'), '', 'ROS19 ROS15 ROS71', 'Briestiel dans le fichier Insee, décès n° 189 à Brumath. Philippe Pillet écrit Bristiel et la dit épouse de Jules Michel. Les dates et les lieux de naissance et de décès concordent.'),
    (968020, None, False, 'Marie Marguerite', 'JACQUIN', 'F', ('29 AUG 1870', 'Rombas'), None, '', 'ROS20 SAL39 ROS40', 'Laureu hésite entre 1957 et 1958 pour son décès. Date à vérifier.'),
    (968021, 968106, True, 'Jules Lucien', 'MICHEL', 'M', ('5 NOV 1893', 'Rosselange'), ('20 JUL 1905', 'Rosselange'), '', 'ROS21 SAL39 ROS20 ROS41', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier.'),
    (968022, 968106, True, 'Eugénie', 'MICHEL', 'F', ('7 JAN 1898', 'Rosselange'), ('2 MAY 1984', 'Moyeuvre-Grande'), '', 'ROS22 SAL39 ROS20 ROS42 ROS54', 'Décès n° 51 à Moyeuvre-Grande. Filiation attribuée par deux arbres.'),
    (968023, 968106, True, 'Ernest', 'MICHEL', 'M', ('15 DEC 1899', 'Rosselange'), ('14 MAR 1976', 'Marly'), '', 'ROS23 SAL39 ROS20 ROS43 ROS51 ROS53 VLW20 ICR7 ICR8 ICR9', 'Commis de magasin, il est pris à Cambrai par les Britanniques le 27 septembre 1918. La personne à prévenir est Franz Michel, à Rosselange, ce qui va dans le sens de la filiation proposée. L’armée allemande le dit encore disparu le 21 janvier 1919. Décès à Marly n° 10. Les deux pages de la table du mariage n° 1 de Riche ne donnent pas les parents.'),
    (968024, 968106, True, 'Marie Émilienne', 'MICHEL', 'F', ('27 JAN 1902', 'Rosselange'), ('3 JUN 1931', 'Rosselange'), 'Religieuse', 'ROS24 SAL39 ROS20 ROS44', 'Deux arbres la disent religieuse et fille de François Charles Michel et Marie Marguerite Jacquin.'),
    (968025, None, False, 'Marie Thérèse Caroline', 'GRUNWALD', 'F', None, None, '', 'ROS25 ROS43 ROS51 ROS52 ROS54', 'Marie Thérèse Caroline sur la table de mariage de Riche. Pour le 22 août 1899 à Riche et le 19 avril 1984 à Metz, dates avancées par laureu, l’Insee donne Marie Henriette Rosaline Grunwald, décès n° 748. Il faut comparer les actes avant de retenir ces dates.'),
    (968026, None, False, 'Marie Anne', 'SCHWENCK', 'F', ('3 JUL 1888', 'Fameck'), ('8 APR 1961', 'Fameck'), '', 'ROS26 ROS45 MGR7 MGR8 MGR9', 'Union indiquée par Philippe Pillet, à confirmer. La recherche du mariage en 1911 fait apparaître Marie Marie Schwenck. Le second prénom Anne reste à contrôler sur l’original, ainsi que sur la naissance de François Paul.'),
    (968027, 968108, True, 'François Paul', 'MANGENOT', 'M', ('4 FEB 1915', 'Fameck'), ('12 OCT 1988', 'Melun'), '', 'ROS27 ROS45 ROS26 ROS56 MGR9', 'Décès à Melun n° 320. La filiation vient de l’arbre de Philippe Pillet. Le relevé de naissance en 1915 ressort avec le nom de ses deux parents présumés. Le prénom de la mère reste à contrôler.'),
    (968028, None, False, 'Marie Louis René', 'ABOUT', 'M', ('4 APR 1882', 'Conthil'), ('10 JAN 1925', 'Dieuze'), 'Quincaillier', 'ROS28 ROS46 ABJ1 ABJ3', 'Union indiquée par Philippe Pillet, à confirmer. Les décès de René et de Marie-Louise Marguerite donnent Louis About pour père, déjà mort en 1954. Le mariage de Rosselange reste à lire pour vérifier les prénoms complets.'),
    (968029, None, False, 'Pauline Julienne', 'DONNEN', 'F', ('21 APR 1894', 'Fontoy'), ('26 NOV 1973', 'Villerupt'), '', 'ROS29 ROS47 ROS58 MGR10 MGR11', 'Insee, décès n° 70 à Villerupt le 26 novembre 1973. Philippe Pillet donne le 23. Le prénom double et l’année 1894 figurent dans le relevé du mariage de 1914 avec Mangenot.'),
    (968030, None, False, 'Joseph Ludovic', 'ARTISSON', 'M', ('14 JUN 1868', 'Rosselange'), ('15 DEC 1948', 'Rosselange'), '', 'ROS30 SAL40 RAX1 RAX3 RAX4', 'En 1903, l’ouvrier des forges qui signe Artisson Ludovic déclare la mort de Gertrud Pieper dans son logement. Probablement le mari de Marie Caroline Michel, nommé Joseph Ludovic dans le relevé de 1893. Comparer leurs signatures.'),
    (968031, 968111, True, 'Alfred', 'ARTISSON', 'M', ('14 FEB 1895', 'Rosselange'), ('28 SEP 1963', 'Rosselange'), 'Ouvrier aux forges', 'ROS31 SAL40 ROS30 VLW23 VLW17 VLW24 VLW18 VLW19 ICR4 ICR5 ICR6 ICR23 RAX6 RAX3 RAX4', 'Filiation proposée par Philippe Pillet. Les actes restent à vérifier. Le 251ᵉ régiment de réserve le signale légèrement blessé en 1915, puis disparu en avril 1916. Venu de Russie, il arrive à Saint-Rambert en septembre sous le nom d’Artissen. La liste prussienne du 14 mars 1917 date sa captivité du 21 mars 1916, avec la réserve « A. N. », information étrangère non confirmée par la troupe. Le CICR relie les listes P 13806 et P 23019 malgré les variantes du nom et du régiment. La naissance de 1895 est aussi indexée sous les noms de Joseph Ludovic Artisson et Marie Caroline Michel. Les actes originaux restent à lire.'),
    (968032, 968112, True, 'Marie Marguerite', 'MICHEL', 'F', ('29 APR 1924', 'Rosselange'), ('1 OCT 1998', 'Schweighouse-sur-Moder'), '', 'ROS32 ROS15 ROS19 PPI99', 'Le fichier Insee de 1999, ligne 8 106, donne le 1ᵉʳ octobre 1998, acte n° 34. Les deux prénoms, la date et la commune de naissance concordent. Le relevé familial donnait 1988. Les parents proposés par Philippe Pillet restent à vérifier.'),
])
unions.extend([
    (968101, 960368, 968001, '7 AUG 1882', 'Rombas', 'SAL32 ROS1 RMK4 RMI2 RMI3 RMK1 RMK3'),
    (968102, 968006, 968002, '31 JUL 1906', 'Rombas', 'ROS2 ROS6 RMK1 RMK2'),
    (968103, 968009, 968003, '16 AUG 1914', 'Rombas', 'ROS3 ROS9'),
    (968104, 968011, 960370, '', '', 'SAL36 ROS11'),
    (968105, 960372, 968013, '18 SEP 1882', 'Rosselange', 'SAL37 ROS13'),
    (968106, 960375, 968020, '2 MAY 1892', 'Rombas', 'SAL39 ROS20 ROS40'),
    (968107, 968023, 968025, '6 APR 1926', 'Riche', 'ROS51 ROS52'),
    (968108, 960379, 968026, '28 NOV 1911', 'Fameck', 'ROS45 ROS26 MGR7 MGR8'),
    (968109, 968028, 960381, '25 JUL 1911', 'Rosselange', 'ROS46 ROS28'),
    (968110, 960380, 968029, '2 FEB 1914', 'Fontoy', 'ROS47 ROS29 MGR10 MGR11'),
    (968111, 968030, 960377, '16 OCT 1893', 'Rosselange', 'SAL40 ROS30 RAX3 RAX4 RAX5'),
    (968112, 968015, 968019, '28 JUL 1919', 'Rosselange', 'ROS15 ROS19'),
])

# Les Goussier et les Hentz, de Valognes à Thionville et à Paris.
people.extend([
    (968201, 968302, True, 'Pierre Marie', 'GOUSSIER', 'M', ('21 NOV 1735', 'Châlons-en-Champagne (Marne)'), ('1 MAR 1789', 'Valognes'), 'Probablement quartier-maître trésorier au régiment de la Reine', 'GOU1 GOU21 GOU22 GOU23 GOU18 GOU2 GOB1 GOB1778 GOB1780 GOB1783 GOB1785 GOB1786 GOB1789 GOB1934 CHAL2 CHAL3 CHAL5 CHAL1 CHAL4', 'Le registre de Saint-Alpin donne le 21 novembre 1735 à la fois pour la naissance et le baptême. Pierre Goussier est parrain et Marianne Charlier marraine. Le relevé du mariage du quartier-maître à Thionville cite Charles Goussier et Anne Jeanne Lemoine, quand le baptême dit Jeanne. Vérifier l’identité sur ce mariage et le décès proposé à Valognes. Les annuaires ne précisent pas le prénom.'),
    (968202, 968303, True, 'Anne Marie', 'HENTZ', 'F', ('6 AUG 1760', 'Thionville'), ('19 JAN 1821', 'Thionville'), '', 'GOU1 GOU4 GOU24 GOU25 GOU2 GOU41 GOU43 GOU51 GOU44 GOU45 GOU37 GOU38 GOU39 GOU40 GOB1 GOB1783 GOB1786', 'Anne à Paris et à Metz. Le relevé de Thionville et la lecture de son acte de naissance lors du mariage à Metz concordent sur le 6 août, contre le 10 chez sichel57. Sa mère est appelée Boeyer dans le relevé, Bayer aux mariages. À Paris, la table la dit veuve de Pierre Marie Goussier. Elle épouse Louis François Demorlant le 3 mars 1794, divorce le 24 mars 1795 et se remarie à Metz le 27 janvier 1797 avec Jean Baptiste Vincent Cyprien Poinsignon. Le gobelet daté de 1784 porte les prénoms dans l’ordre Marie Anne. Le nom de son époux, Goussiez, et le régiment permettent de rapprocher les deux verres de ce couple.'),
    (968203, 968301, True, 'Louis Charles', 'GOUSSIER', 'M', ('20 AUG 1784', 'Reims (Marne)'), ('7 JUN 1849', 'Le Bourget (Seine-Saint-Denis)'), 'Clerc d’avoué selon sichel57', 'GOU26 GOU27 GOB1783 GOB1785', 'Frère proposé de Charlotte. Selon sichel57, son père, alors en garnison à Valognes, était absent du baptême à Reims. Dans un exemplaire de 1783, le lieu de garnison est corrigé à la main. Le nom de Valognes est imprimé en 1785. Il faut encore lire le baptême pour savoir où était son père le jour même.'),
    (968204, 968301, True, 'Reine Françoise', 'GOUSSIER', 'F', None, ('19 AUG 1789', 'Thionville'), '', 'GOU2 GOU1', 'Cinq mois au décès selon le relevé. Les parents portent les noms du couple marié en 1783. Le père présumé était mort en mars. Ni date exacte ni lieu de naissance déduits de cet âge.'),
    (968205, 968304, True, 'Charles', 'GOUSSIER', 'M', ('ABT 1712', ''), ('19 MAR 1780', 'Reims (Marne)'), 'Maître teinturier', 'GOU1 GOU28 GOU35 CHAL1 CHAL2 CHAL4', 'De la paroisse Saint-Alpin en 1735. Maître teinturier au baptême de son second fils connu en 1736. Son père est déjà défunt lors du mariage à Saint-Sulpice. Décès proposé à Reims à confirmer.'),
    (968206, 968305, True, 'Anne Jeanne', 'LEMOINE', 'F', ('ABT 1712', ''), ('11 JUL 1756', 'Reims (Marne)'), '', 'GOU1 GOU29 GOU36 CHAL1 CHAL2 CHAL4 CHAL5', 'Jeanne Lemoine au mariage de 1735. Elle signe Jeanne Lemoyne. Le prénom Anne du relevé de Thionville et la date de décès proposée à Reims restent à vérifier.'),
    (968207, 968306, True, 'Nicolas', 'HENTZ', 'M', ('5 AUG 1725', 'Thionville'), ('22 MAR 1792', 'Thionville'), '', 'GOU1 GOU3 GOU30 GOU32', 'Le marié de 1759 est fils de Nicolas et Anne Marie Vonner. Les dates de naissance et de décès viennent de Philippe Pillet. Le père des enfants de Marie Schlinker porte aussi le nom de Nicolas Hentz.'),
    (968208, 968307, True, 'Christine', 'BAYER', 'F', None, None, '', 'GOU1 GOU3 GOU31 GOU4 GOU9 GOU11 GOU14', 'Bayer dans les mariages de 1759 et 1783. Les rapprochements avec Boeyer, Beyer et Beier dans les registres des enfants demandent confirmation.'),
    (968209, 968303, True, 'Mathias', 'HENTZ', 'M', ('26 JUN 1761', 'Thionville'), ('7 FEB 1764', 'Thionville'), '', 'GOU5 GOU6', 'Les prénoms des parents, le patronyme et l’âge concordent. Le relevé de naissance indique le sexe féminin et celui du décès le sexe masculin. La fiche suit provisoirement le décès.'),
    (968210, 968303, True, 'Jean François Cuny', 'HENTZ', 'M', ('4 OCT 1762', 'Thionville'), ('10 JAN 1764', 'Thionville'), '', 'GOU7 GOU8', 'Le décès donne quatorze mois. La date de naissance relevée donnerait quinze mois révolus. Les prénoms de l’enfant et des parents concordent.'),
    (968211, 968303, True, 'Christine', 'HENTS', 'F', ('5 DEC 1765', 'Thionville'), ('14 APR 1781', 'Thionville'), '', 'GOU9 GOU10', 'Hents à la naissance, Hentz au décès à quinze ans. Les deux relevés nomment la mère Christine Beyer.'),
    (968212, 968303, True, 'Françoise', 'HENS', 'F', ('6 JAN 1767', 'Thionville'), None, '', 'GOU11', 'La mère est appelée Christine Beier dans ce relevé. L’appartenance au foyer de Christine Bayer reste à vérifier.'),
    (968213, 968303, True, 'Nicolas Joseph', 'HENS', 'M', ('17 JAN 1768', 'Thionville'), ('25 MAR 1768', 'Thionville'), '', 'GOU12 GOU13', 'Les deux relevés nomment Nicolas Hens et Christine Bayer. L’enfant est âgé de deux mois au décès.'),
    (968214, 968303, True, 'Nicolas', 'HENTZ', 'M', ('12 DEC 1772', 'Thionville'), ('18 MAR 1778', 'Thionville'), '', 'GOU14 GOU15 GOU16', 'Christine Boeyer à la naissance, Christine Beyer au décès à cinq ans. Le Nicolas du 26 mai 1773 a pour mère Marie Schlinker.'),
    (968215, None, False, 'Charles', 'GOUSSIER', 'M', None, ('BEF 14 FEB 1735', ''), 'Maître teinturier', 'GOU28 GOU35 CHAL1', 'Feu Charles Goussier, maître teinturier, au mariage de son fils à Saint-Sulpice.'),
    (968216, None, False, 'Jeanne', 'CORDIER', 'F', None, None, '', 'GOU28 GOU35 CHAL1', 'Mère de Charles d’après le mariage de 1735 à Saint-Sulpice.'),
    (968217, None, False, 'Pierre', 'LEMOINE', 'M', None, ('BEF 14 FEB 1735', ''), 'Tanneur selon Philippe Pillet', 'GOU29 GOU33 GOU36 CHAL1', 'Le 14 février 1735, le prêtre dit que le père de la mariée est déjà mort. La date du 13 janvier 1740 proposée dans un arbre est incompatible avec cette mention. Contrôler aussi le mariage proposé en 1710.'),
    (968218, None, False, 'Marie Anne', 'CHARLIER', 'F', None, ('29 JAN 1742', 'Châlons-en-Champagne (Marne)'), '', 'GOU29 GOU34 GOU36 GOU23 CHAL1 CHAL2', 'Nommée au mariage de sa fille en 1735. Marianne Charlier est marraine de Pierre Marie, sans mention de parenté. Vérifier les dates proposées à Châlons.'),
    (968219, None, False, 'Nicolas Joseph', 'HENTZ', 'M', None, None, '', 'GOU3 GOU17 GOU32', 'Nicolas Joseph dans le relevé de 1729. Le relevé de 1759 ne donne que Nicolas, avec la même épouse.'),
    (968220, None, False, 'Anne Marie', 'VONNER', 'F', None, None, '', 'GOU3 GOU17 GOU32', 'Citée avec Nicolas Joseph Hentz en 1729, avec Nicolas Hentz en 1759.'),
    (968221, 968306, True, 'Jean', 'HENTZ', 'M', None, ('4 MAR 1729', 'Thionville'), '', 'GOU17 GOU3', 'Âgé de huit ans au décès, fils de Nicolas Joseph Hentz et d’Anne Marie Vonner. Frère possible du marié de 1759.'),
    (968222, None, False, 'François', 'BAYER', 'M', None, None, '', 'GOU3 GOU31', 'Père de Christine selon le relevé de son mariage en 1759.'),
    (968223, None, False, 'Anne', 'SALES', 'F', None, None, '', 'GOU3 GOU31', 'Mère de Christine selon le relevé de son mariage en 1759.'),
    (968224, 968310, False, 'Louis François', 'DEMORLANT', 'M', None, None, '', 'GOU46 GOU47 GOU50 GOU52 GOU51 GOU38 GOU39 GOU48 GOU49', 'La table des époux à Paris nomme Jean Pierre et Élisabeth Debonnay. À Souilly, le 11 juin 1771, naît François Louis, fils de Jean Pierre de Morlan et d’Élisabeth de Bonnay. Les prénoms sont inversés. Le rapprochement reste à vérifier.'),
    (968225, 968311, False, 'Jean Baptiste Vincent Cyprien', 'POINSIGNON', 'M', ('16 SEP 1760', 'Metz'), ('4 SEP 1827', 'Thionville'), 'Conservateur des hypothèques à Thionville', 'GOU37 GOU38 GOU39 GOU40 GOU53 GOU42', 'L’acte de Metz cite sa naissance, son métier et son frère Pierre Ernest. Roger Ladrat précise la paroisse Saint-Georges. La date de décès est proposée par deux arbres.'),
    (968226, None, False, 'Jean Pierre', 'DEMORLANT', 'M', None, None, '', 'GOU46 GOU47 GOU50 GOU52', 'Père de Louis François dans la table des époux de Paris. À comparer avec Jean Pierre de Morlan à Souilly.'),
    (968227, None, False, 'Élisabeth', 'DEBONNAY', 'F', None, None, '', 'GOU46 GOU47 GOU50 GOU52', 'Mère de Louis François dans la table des époux de Paris. À comparer avec Élisabeth de Bonnay à Souilly.'),
    (968228, 968309, False, 'Ferdinand Ernest', 'POINSIGNON', 'M', ('22 OCT 1803', 'Thionville'), ('28 NOV 1858', 'Saint-Denis-du-Sig, Algérie'), '', 'GOU54 GOU55 GOU38', 'Le décès n° 186 le dit âgé de 55 ans, né à Thionville, fils de Jean Baptiste Ciprien Vincent Poinsignon et de Marie Anne Hentz, tous deux décédés. Le jour de naissance vient de Roger Ladrat.'),
    (968229, None, False, 'Vincent', 'POINSIGNON', 'M', ('25 MAR 1726', 'Metz'), ('22 JUL 1798', 'Metz'), '', 'GOU38 GOU56 GOU57', 'Le mariage de son fils en 1797 le dit rentier à Metz. Roger Ladrat renvoie à Saint-Livier pour le baptême du 28 mars 1726. Dates à contrôler.'),
    (968230, None, False, 'Marguerite', 'LHUILLIER', 'F', ('ABT 1725', ''), ('BEF 27 JAN 1797', ''), '', 'GOU38 GOU56 GOU57', 'L’acte de mariage de son fils la dit déjà décédée. Roger Ladrat la nomme Lhuillier et estime sa naissance vers 1725.'),
    (968231, 968311, True, 'Pierre Ernest', 'POINSIGNON', 'M', ('23 FEB 1762', 'Metz'), ('7 FEB 1825', 'Gorze'), '', 'GOU38 GOU53 GOU58', 'Frère et témoin du marié à Metz le 27 janvier 1797, âgé de 34 ans. La filiation complète et les dates proposées par Roger Ladrat restent à vérifier.'),
])
unions.extend([
    (968301, 968201, 968202, '27 AUG 1783', 'Thionville', 'GOU1'),
    (968302, 968205, 968206, '14 FEB 1735', 'Châlons-en-Champagne (Marne)', 'GOU28 GOU29 GOU35 GOU36 CHAL1 CHAL2 CHAL4 CHAL5'),
    (968303, 968207, 968208, '21 AUG 1759', 'Thionville', 'GOU3'),
    (968304, 968215, 968216, None, None, 'GOU28 GOU35 CHAL1'),
    (968305, 968217, 968218, '4 FEB 1710', 'Châlons-en-Champagne (Marne)', 'GOU33 GOU34 CHAL1'),
    (968306, 968219, 968220, '23 NOV 1717', 'Thionville', 'GOU32'),
    (968307, 968222, 968223, None, None, 'GOU3 GOU31'),
    (968308, 968224, 968202, '3 MAR 1794', 'Paris', 'GOU51 GOU50 GOU52 GOU44 GOU46'),
    (968309, 968225, 968202, '27 JAN 1797', 'Metz', 'GOU37 GOU38 GOU39 GOU40'),
    (968310, 968226, 968227, None, None, 'GOU46 GOU50 GOU52'),
    (968311, 968229, 968230, '19 JUL 1757', 'Metz', 'GOU56 GOU57'),
])

# Müller, Bürtin, Wirig, Kupper et Hübsch, le lot du 25 décembre 2026.
people.extend([
    (968401, None, False, 'Anne Elisabeth', 'SCHULER', 'F', None, None, '', 'P15', 'Première épouse de Claude Alexandre Müller en 1803 selon Hans-Martin Rupp, qui ne donne ni ses dates ni le lieu du mariage.'),
    (968402, 170, True, 'Anna', 'BÜRTIN', 'F', ('ABT 1790', ''), ('23 JAN 1832', 'Sarrebruck (Sarre)'), '', 'KLB1 KLB2', 'Morte à Sankt Johann, alors ville voisine de Sarrebruck, selon Rudolf Klein. L’année de naissance est une estimation.'),
    (968403, None, False, 'Laurent', 'HAEN', 'M', None, None, '', 'KLB1 KLB2', 'Son lien de parenté avec Barbara Haen, la femme de son beau-frère Joseph, reste à chercher.'),
    (968404, 968502, True, 'Bartholomeus', 'HAEN', 'M', ('24 AUG 1819', 'Wadgassen (Sarre)'), None, 'Cultivateur', 'KLB2 KLB1', 'Ackerer, cultivateur, chez Rudolf Klein.'),
    (968405, None, False, 'Margarethe', 'ZANG', 'F', None, None, '', 'KLB2', 'Épouse de Bartholomeus Haen selon Rudolf Klein.'),
    (968406, 85, True, 'Helena', 'BÜRTIN', 'F', ('23 MAR 1803', 'Wadgassen (Sarre)'), ('14 APR 1835', 'Wadgassen (Sarre)'), '', 'KLB1 KLB2', 'Elle meurt à 32 ans, neuf ans après son mariage. Rudolf Klein lui donne un fils, prénommé Peter comme son père.'),
    (968407, None, False, 'Peter', 'ABEL', 'M', None, None, '', 'KLB1', 'Un Peter Abel, né à Werbeln en 1795, s’est marié en 1816. Rien ne dit s’il s’agit du même homme.'),
    (968408, 91, True, 'Marguerite', 'WIRIG', 'F', ('18 OCT 1812', 'Seingbouse'), ('6 NOV 1869', 'Hombourg-Haut'), '', 'WRN1 WGN1 WGN22 WGN23', 'Engelbert Steinbach lui donne les mêmes parents qu’à Suzanne, le meunier Balthasar Wirig et Suzanne Bonhomme. Elle perd son père avant l’âge de deux ans. Un relevé du mariage retrouve l’année 1812 et le nom Bonhomme pour sa mère. La filiation avec Balthasar reste à confirmer.'),
    (968409, None, False, 'Pierre', 'NIESER', 'M', ('9 APR 1804', 'Hombourg-Haut'), ('18 DEC 1876', 'Hombourg-Haut'), '', 'WRN1 WGN1 WGN21 WGN22', 'Époux de Marguerite Wirig selon Engelbert Steinbach. Né de Georges Nieser et Anne Marie Kieffer selon Steinbach. Les relevés des deux mariages concordent sur les parents et l’année de naissance. Les actes sont à vérifier.'),
    (968410, 968506, True, 'Pierre', 'NIESER', 'M', ('20 DEC 1843', 'Hombourg-Haut'), None, '', 'WRN1 WGN5 WGN26', 'Steinbach donne le 20 décembre 1843. Les relevés du mariage avec Marie Kessler en 1870 affichent 1844, possiblement calculé d’après l’âge. Contrôler la naissance.'),
    (968411, 968506, True, 'Marguerite', 'NIESER', 'F', ('15 FEB 1846', 'Hombourg-Haut'), None, '', 'WRN1 WGN6 WGN7 WGN27', 'Elle aurait épousé Joseph Keff, ouvrier métallurgiste, à Hombourg-Haut en 1872. Les relevés confortent l’année du mariage.'),
    (968412, 968506, True, 'Catherine', 'NIESER', 'F', ('12 SEP 1848', 'Hombourg-Haut'), ('27 JUN 1849', 'Hombourg-Haut'), '', 'WRN1 WGN8 WGN28', 'Le relevé du décès donne une enfant née en 1848 de Pierre Nieser et d’une mère Wirig. Jours à confirmer.'),
    (968413, 968506, True, 'Anne', 'NIESER', 'F', ('14 AUG 1850', 'Hombourg-Haut'), ('5 JUL 1923', 'Stiring-Wendel'), '', 'WRN1 WGN9 WGN10 WGN29 WGN31', 'Le relevé de mariage retrouve ses parents et Pierre Gorges en 1874. Celui du décès cite le même conjoint en 1923. Jours et lieux à vérifier sur les actes.'),
    (968414, 968506, True, 'François', 'NIESER', 'M', ('19 FEB 1852', 'Hombourg-Haut'), None, '', 'WRN1 WGN4 WGN25', 'Sa mère est une Wirig dans le relevé de 1852. Un autre François, fils de Pierre Nieser et d’Anne Marie Faber, était né en 1839.'),
    (968415, None, False, 'Frédéric', 'BOUR', 'M', None, None, '', 'OR3 WRN2', 'Friedrich Bour ou Bur chez Albert Buchheit.'),
    (968416, 968505, True, 'Christine', 'BOUR', 'F', ('30 APR 1824', ''), None, '', 'WRN2', ''),
    (968417, 967501, True, 'Madelaine', 'HÜBSCH', 'F', ('22 APR 1803', 'Riedseltz (Bas-Rhin)'), ('19 AUG 1867', ''), '', 'SMR1 SHB1 SHB2 SHB3 SHB4 SHB12 ANN16 ANN17 ANN8 SHB27', 'Son mariage la dit fille de Michel Hübsch et d’Ève Kolb. Si ce sont bien l’oncle et la tante du tisserand Michel, elle est sa cousine germaine. À distinguer de Madeleine, née en 1805, qui épouse Jacques Kolb. À Sheldon, le foyer 49 donne Magdalena Hibsch et la date du 23 avril 1803. La sépulture de Magdalena, épouse de Nicolas Brauner, la dit morte le 19 août à 64 ans. La pierre donne l’année 1867. Inhumée le 21 à Sainte-Cécile de Sheldon. Le lieu du décès reste inconnu. La Magdalene du foyer 469 à Sheldon pourrait être la même femme, avec une graphie du nom proche de Brown. Les âges des parents concordent mal. Foyer probable du 27 juillet 1860 à Sheldon, habitation 632. Une Magdalen de 57 ans figure à la ligne 30. Le prénom Magdalena et une forme de son nom de naissance se lisent au baptême de son cadet Nicolas le 3 octobre 1844.'),
    (968418, None, False, 'Nicolas', 'BRAUNER', 'M', ('28 NOV 1803', 'Riedseltz (Bas-Rhin)'), ('JUL 1883', 'Sheldon, État de New York'), '', 'SMR1 SMR2 FB35A FB35B SHB1 SHB2 SHB7 SHB12 SHB15 ANN16 ANN17 ANN8 FNY1 FNY2 FNY6 SHB27', 'Fils de Nicolas Brauner et de Madelaine Heintz. Un Nicolas Brauner figure sur le manifeste du Franklin à New York le 12 mai 1835. Le village d’origine manque et l’âge du petit Ferdinand pose question. Le recensement paroissial de Sheldon donne le 4 décembre 1803 pour Nicolaus. L’annotation sur l’émigration paraît datée du 28 mai 1835. Sa signification reste à établir. Le foyer 469 du recensement fédéral de Sheldon en 1850 réunit probablement ce couple et six de ses enfants. Le nom ressemble à Brown et les âges des parents posent question. Le 30 juillet 1883 donné par Ott-Masson reste à vérifier. L’index de New York donne le 29 à Sheldon pour Nicholas Browner, n° 12509. Un fils porte le même prénom. Contrôler l’âge et la parenté sur l’acte. Foyer probable du 27 juillet 1860 à Sheldon, habitation 632. Nicholas, 57 ans, est cultivateur à la ligne 29. En 1870, un Nicholas Brauner de 67 ans, né en France, ferme la liste du ménage Fountain. En 1880, à 77 ans, Nicholas Browner est expressément désigné comme père d’Elizabeth. L’année 1803 reste approximative à la lecture des seuls âges. Le 3 octobre 1844, le registre donne son prénom Nicolaus à son fils. Les parents sont dits de Sheldon.'),
    (968419, 968507, True, 'Ferdinand', 'BRAUNER', 'M', ('ABT 1829', 'Riedseltz (Bas-Rhin)'), ('17 SEP 1833', 'Riedseltz (Bas-Rhin)'), '', 'SMR1', 'Le relevé imprime « 18 avril 182 », sans le dernier chiffre. L’année 1829 convient entre le mariage de 1828 et la naissance de Marguerite en 1830.'),
    (968420, 968507, False, 'Marguerite', 'BRAUNER', 'F', ('21 SEP 1830', 'Riedseltz (Bas-Rhin)'), None, '', 'SMR1 SMR2 FB35B SHB2 SHB7', 'Sur le Franklin, une passagère de quatre ans et demi pourrait être cette enfant. Le manifeste ne précise pas les filiations. La première des sept lignes des enfants à Sheldon donne Margaretha et le 21 septembre 1830. Les deux relevés concordent.'),
    (968421, 968507, False, 'Madelaine', 'BRAUNER', 'F', ('23 OCT 1832', 'Riedseltz (Bas-Rhin)'), None, '', 'SMR1 SMR2 FB35B SHB2 SHB7 SHB12', 'Sur le Franklin, une passagère de deux ans pourrait être cette enfant. Le manifeste ne précise pas les filiations. La deuxième ligne à Sheldon et le relevé Ott-Masson donnent le 20 octobre 1832, trois jours avant la date retenue par Smith. À contrôler à Riedseltz. Une seconde Magdalene précède Ferdinand au foyer 469 de Sheldon en 1850. Le lien avec les chefs de famille reste implicite.'),
    (968422, 968507, False, 'Ferdinand', 'BRAUNER', 'M', ('19 JUL 1834', 'Riedseltz (Bas-Rhin)'), None, '', 'SMR1 SMR2 FB35B SHB2 SHB7 SHB12 SHB24 SHB25', 'Il porte le prénom de son frère mort dix mois plus tôt. Le 12 mai 1835, il aurait neuf mois révolus. Le Ferdinand du Franklin est donné pour six mois. Identification incertaine. Le 17 juillet 1834 de Sheldon et du relevé Ott-Masson diffère du 19 juillet relevé par Smith. Cette date lui donnerait aussi neuf mois révolus sur le bateau. Un Ferdinand de 16 ans figure entre la seconde Magdalene et le garçon de 14 ans au foyer 469, à Sheldon en 1850. Le lieu de naissance paraît reprendre Germany. Un Ferdinand Browner et un Martin Browner figurent sur une même page de la liste de Sheldon. Les âges paraissent différents. Aucun engagement de Ferdinand ne se déduit de cette liste.'),
    (968423, 968507, False, 'Martin', 'BRAUNER', 'M', ('ABT 1836', ''), None, '', 'SHB1 SHB2 SHB5 SHB7 SHB8 SHB12 SHB13 SHB18 SHB19 SHB20 SHB24 SHB25 SHB26 HUD13 HUD20 HUD21 ANN1 ANN2 ANN3 ANN5 ANN8 ANN16 ANN17 ANN8', 'Quatrième ligne du foyer 49. On lit le nom de Neumann et Williamsville. Le 23 mai proposé par Ott-Masson précéderait l’arrivée du prêtre. Il faut distinguer naissance et baptême. Le garçon de 14 ans du foyer 469 à Sheldon en 1850 pourrait être Martin. Le prénom est difficile à lire. La colonne 11 indique qu’il est allé à l’école dans l’année. Le soldat Martin Browner de Sheldon est probablement ce garçon. Il est né à Williamsville en juin 1836 selon le registre militaire, fils de Nicholas et de Mary, nom de famille incertain. Écart avec la date du relevé et le prénom de Madeleine. Le soldat est mort de ses blessures le 13 août 1864 à Annapolis. Tant que les parents ne sont pas établis, ce décès reste une hypothèse pour Martin Brauner. Sheldon lui attribue 70 jours de captivité. Le nom manque dans la liste des prisonniers établie par Hudnut. La pierre C 964 mentionne la compagnie M du 8ᵉ régiment d’artillerie de New York, où servait le soldat Browner. La parenté du soldat avec ce foyer reste à établir, indépendamment de la tombe. Foyer probable du 27 juillet 1860 à Sheldon, habitation 632. Son prénom, pâle en 1850, se lit bien à la ligne 31. Martin a 24 ans et les initiales F. L. indiquent probablement un travail agricole.'),
    (968424, 968507, False, 'Élisabeth', 'BRAUNER', 'F', ('ABT 1838', ''), None, '', 'SHB1 SHB2 SHB5 SHB7 SHB8 SHB12 SHB13 SHB16 SHB17 ANN16 ANN17 ANN8 FNY1 FNY2 FNY3 FNY4 FNY5 FNY6 FNY7 FNY9', 'Elisabetha, cinquième ligne du foyer 49. Les signes de répétition semblent renvoyer à Neumann et à Williamsville comme pour Martin. Le relevé propose le 4 mars. Baptême à rechercher. Une Elizabeth de 12 ans figure au foyer 469, à Sheldon en 1850. La colonne 11 indique qu’elle est allée à l’école dans l’année. Le rapprochement est probable. Ott-Masson donne John Fontaine pour époux. Une Elizabeth Fontaine meurt à Sheldon le 24 mai 1930, jour indiqué par cet arbre, n° 33922. Le nom de jeune fille manque à l’index. Le décès de 1930 reste à confirmer par la filiation. Foyer probable du 27 juillet 1860 à Sheldon, habitation 632. À la ligne 32, Elizabeth a 22 ans. Domestic indique un travail domestique rémunéré. La cohabitation de 1870 et le mot « Father » en 1880 rendent l’identification avec Elizabeth du ménage Fountain très probable. Le recenseur lui donne 30 puis 40 ans, deux ans de moins qu’attendu. En 1880, sept enfants sont inscrits sous son nom, suivis de son père Nicholas Browner, 77 ans. La filiation de chacun des enfants du côté paternel reste à vérifier. À Strykersville, un relevé de sépulture mentionne Elizabeth Fontaine, 1838–1930. Une piste à vérifier auprès de Saint Marys, le relevé ne donne ni ses parents ni son nom de naissance.'),
    (968425, 968507, False, 'Marie Françoise', 'BRAUNER', 'F', ('ABT 1840', ''), None, '', 'SHB1 SHB2 SHB7 SHB10 SHB12 SHB13 ANN16 ANN17 ANN8 SHB28', 'Maria Francisca, sixième ligne du foyer 49, avec la mention de Sheldon. Le jour et le mois restent à contrôler. La paroisse Sainte-Cécile ne sera fondée qu’en 1848. Frances, 10 ans, au foyer 469, à Sheldon en 1850, est probablement la même enfant. La colonne 11 indique qu’elle est allée à l’école dans l’année. Foyer probable du 27 juillet 1860 à Sheldon, habitation 632. Le prénom de la ligne 33 est pâle. La jeune femme a 20 ans et le signe de répétition semble reprendre le travail domestique rémunéré d’Elizabeth. Le nom après la date ressemble à Bax ou Pax. Un Alexander Pax est alors curé à Buffalo. C’est une piste pour retrouver le baptême.'),
    (968426, 968507, False, 'Nicolas', 'BRAUNER', 'M', ('15 SEP 1844', ''), None, '', 'SHB1 SHB2 SHB10 SHB12 SHB15 ANN16 ANN17 ANN8 SHB27 SHB8', 'Le registre distingue le 15 septembre 1844, naissance, du 3 octobre, baptême. Son père Nicolaus et sa mère Magdalena sont de Sheldon. La septième ligne de la famille 49 semble donner le 15 octobre, date qui emprunterait le jour à la naissance et le mois au baptême. Le garçon de la maison 469 en 1850 a six ans selon le recenseur. Nicolas en avait encore cinq. En juillet 1860, la dernière ligne du foyer 632 paraît donner 17 ans. Nicolas en avait 15. Il faut aussi le distinguer de son père et de son grand-père homonymes pour le décès de juillet 1883.'),
])
unions.extend([
    (968501, 34, 968401, '1803', '', 'P15'),
    (968502, 968403, 968402, '1815', 'Sarrebruck (Sarre)', 'KLB1'),
    (968503, 968404, 968405, None, None, 'KLB2'),
    (968504, 968407, 968406, '20 NOV 1825', 'Wadgassen (Sarre)', 'KLB1'),
    (968505, 968415, 940016, '16 AUG 1814', 'Ormersviller', 'OR3 WRN2'),
    (968506, 968409, 968408, '12 MAY 1843', 'Hombourg-Haut', 'WRN1 WGN1 WGN22 WGN23'),
    (968507, 968418, 968417, '10 JUL 1828', 'Riedseltz (Bas-Rhin)', 'SMR1 SHB1 SHB7'),
])

# Les Walter de Berghaupten. Le lien avec Rose reste à vérifier.
people.extend([
    (969004, 969304, False, 'Anton','WALTER','M', ('31 JAN 1799',''), ('20 JAN 1859','Berghaupten, Bade, Allemagne'), 'Journalier','RWG30 RWG34 RWG35 BWJ10 BWJ1 RHG259 RHG263 AMW153 AMW154 AMW155 AMW162 AMW163','Le 5 février 1821, au mariage avec Barbara Brüderle, le curé lui donne 21 ans. Lorsqu’il se remarie avec Magdalena Haberer en 1851, le registre précise sa date de naissance. Anton avait donc déjà 22 ans à son premier mariage. Le 25 mars 1822, le registre des garanties de Berghaupten associe Anton Walter, journalier, à Barbara Brüderle pour 150 florins. Le même jour un Anton Walter est créancier du tailleur Johann Benz pour 50 florins. Les motifs ne sont pas précisés.'),
    (969005, 969305, False, 'Barbara','BRÜDERLE','F', None, ('4 APR 1849','Heiligenreute, Berghaupten, Bade, Allemagne'), '','RWG38 RWG39 BWJ10 BGE2 AMW153 AMW154 AMW156 AMW157','Fille de Johannes Brüderle et d’Ursula Billian. Elle meurt à 47 ans. À la page 363, son acte porte le n° 13, alors que la table indique le n° 12. Le 13 juillet 1820 figure une tutelle au nom de Barbara Brüderle. Le 25 mars 1822, une Barbara de ce nom est créancière d’Anton Walter pour 150 florins à Berghaupten. Le registre ne précise pas le lien entre eux.'),
    (969008, 969007, False, 'Georg', 'WALTER', 'M', ('16 FEB 1826', 'Berghaupten, Bade, Allemagne'), None, 'Mineur', 'GWB1 GWB2 GWB8 GWB9 BWF1 BWF3', 'Le 27 avril 1848, il épouse Karolina Biedermann. Le mariage le dit mineur, « Bergmann ». Un Georg Walter est parrain de Bernhard en 1847 et un Georg Walter est témoin au baptême de Luise en 1851. Ces actes ne précisent pas si le frère de Franziska tient ce rôle.'),
    (969000, 969007, False, 'Franziska', 'WALTER', 'F', ('14 JUL 1829', 'Berghaupten, Bade, Allemagne'), None, '', 'GWB3 GWB5 GWB4 BWF1 BWF3', 'Le registre de 1829 compte deux Franziska Walter. La fille d’Anton Walter et de Barbara Brüderle naît en juillet. Les actes de ses enfants Bernhard et Luise donnent à nouveau les noms de ses deux parents.'),
    (969006, 969007, False, 'Johann Evangelist', 'WALTER', 'M', ('11 NOV 1837', 'Berghaupten, Bade, Allemagne'), None, 'Journalier', 'BWJ1 BWJ2 BGW2 BGW1 RWG7 BLB17 WUS2', 'Le 10 mars 1859, Johann épouse Theresia Späth à Berghaupten. Leur fils Georg naît le 27 avril 1869. Il reste à établir si ce fils est le mineur qui a épousé Anna Wüßler et le père de Rose Walter.'),
    (969001, 969003, False, 'Bernhard', 'WALTER', 'M', ('13 SEP 1847', 'Berghaupten, Bade, Allemagne'), None, '', 'BWF1 BWF2', 'Le registre nomme sa mère Franziska Walter et ses grands-parents maternels, Anton Walter et Barbara Brüderle. Georg Walter, journalier célibataire, est son parrain. L’acte ne nomme aucun père.'),
    (969002, 969003, False, 'Luise', 'WALTER', 'F', ('30 JAN 1851', 'Berghaupten, Bade, Allemagne'), None, '', 'BWF3 BWF4', 'Née à trois heures du matin, elle reçoit le baptême à trois heures de l’après-midi. L’acte nomme sa mère Franziska Walter et ses grands-parents maternels. Georg Walter figure parmi les témoins. Aucun père n’est indiqué.'),
])
unions.extend([
    (969007, 969004, 969005, '5 FEB 1821', 'Berghaupten, Bade, Allemagne', 'BWJ10 BWJ11'),
    (969003, None, 969000, None, None, 'BWF1 BWF3'),
])
relations.extend([
    (13, 969006, 'Grand-père paternel possible', 'Petite-fille possible', 'WUS2 BLB17 BLB1 BGW1 BGW2'),
])

# Les deux bonnes pistes de Berghaupten ont des numéros indépendants des Sosa.
import kinzig
people.extend(kinzig.people)
unions.extend(kinzig.unions)
relations.extend(kinzig.relations)

# Deux couples Nicolas Manck et Catherine Bour, à distinguer par les générations.
# Les enfants rattachés par les seuls relevés restent signalés comme hypothèses.
people.extend([
 (965812,39,True,'Pierre','MANCK','M',('1816',''),('1816',''),'','NMG14 NMG15 MD15','Le relevé familial signale un enfant né et mort l’année du mariage de Nicolas et Catherine.'),
 (965813,39,True,'Nicolas','MANCK','M',('1817',''),None,'','NMG14 MD15','Né selon la reconstitution familiale un an après Pierre. À distinguer de son père et de son neveu, également prénommés Nicolas.'),
 (965814,39,True,'Anne Marie','MANCK','F',('1818',''),None,'','NMG14 NMG23 NMG15','Sa naissance ressort avec les noms de Nicolas Manck et de Catherine Bour. La grand-mère paternelle porte les mêmes prénoms.'),
 (965815,39,True,'Charles Joseph','MANCK','M',('1824',''),('1889','Merlebach'),'','NMG14 NMG15 NMG16 NMG17 NMG29 NMG30 MD7','Charles Joseph au mariage, Charles au décès. Les deux relevés le rattachent aux parents de Victorine. Un arbre lui attribue douze enfants avec Catherine Bobitsch.'),
 (965816,39,True,'Arnold','MANCK','M',('1826',''),('1826',''),'','NMG14','La courte vie d’Arnold n’est connue ici que par l’arbre d’Édouard Jacobs.'),
 (965817,39,True,'Simon','MANCK','M',None,None,'','MD14 NMG34','En 1862, Simon est cité comme fils de Catherine Bour lors de la déclaration de son décès avec Nicolas. Sa propre naissance manque encore. Charles a eu un fils de même prénom, mort en 1859.'),
 (965818,None,False,'Catherine','BOBITSCH','F',('ABT 1830',''),('1893',''),'','NMG14 NMG16 NMG30 NMG31','Le mariage de 1854 suggère une naissance vers 1831, le décès de 1893 vers 1830. Les enfants sont répertoriés sous le nom de Manck.'),
 (965819,964276,True,'Nicolas','MANCK','M',('22 JUN 1855','Merlebach'),None,'','NMG9 NMG14 NMG18 NMG19 NMG20 NMG21 NMG32','Premier enfant relevé du couple Manck et Bobitsch. Sa femme et sa grand-mère paternelle s’appellent toutes deux Catherine Bour.'),
 (965820,964276,True,'Victoire','MANCK','F',('1856',''),('1856',''),'','NMG14 NMG18','L’année de son décès vient du relevé familial.'),
 (965821,964276,True,'Simon','MANCK','M',('1857',''),('1859',''),'','NMG14 NMG18 NMG34','L’index des décès de 1859 confirme le prénom des parents et le nom de Catherine Bobitsch.'),
 (965822,964276,True,'Enfant sans prénom','MANCK','U',('1860',''),('1860',''),'','NMG14 NMG18','Une naissance sans prénom apparaît en 1860. Le sexe de cet enfant mort-né n’est pas indiqué dans les sources consultées.'),
 (965823,964276,True,'Élisabeth','MANCK','F',('17 MAY 1861','Merlebach'),None,'','NMG14 NMG18','Sa notice cite le livre des familles de Merlebach de Gérard et Solange Wack et permet de retrouver les deux générations précédentes.'),
 (965824,964276,True,'Suzanne','MANCK','F',('1863',''),('1865',''),'','NMG14 NMG18 NMG22','Les prénoms des deux parents et le nom Bobitsch ressortent à sa naissance et à son décès.'),
 (965825,964276,True,'Auguste','MANCK','M',('1865',''),('1870',''),'','NMG14 NMG22','Les deux relevés concordent sur une naissance en 1865.'),
 (965826,964276,True,'Pierre','MANCK','M',('1867',''),('1868',''),'','NMG14 NMG22','Le relevé du décès permet d’estimer sa naissance en 1867.'),
 (965827,964276,True,'Jean','MANCK','M',('1869',''),('1869',''),'','NMG14 NMG22','Né et mort en 1869 selon le relevé familial.'),
 (965828,964276,True,'Benoît','MANCK','M',('1870',''),('1870',''),'','NMG14 NMG22','Les recherches au nom de la mère retrouvent Benoît à la naissance et au décès.'),
 (965829,964276,True,'Catherine','MANCK','F',('1873',''),('1873',''),'','NMG14 NMG22','Elle porte le prénom de sa mère. Les relevés retrouvent les deux événements en Moselle.'),
 (965830,964276,True,'Marie','MANCK','F',('1876',''),None,'','NMG14 NMG33','Dernière enfant retrouvée de Charles et Catherine, vingt et un ans après Nicolas.'),
 (965831,None,False,'Catherine','BOUR','F',('1865',''),None,'','NMG9 NMG20 NMG21 NMG32','Épouse de Nicolas Manck à Guenviller en 1892. L’année 1865 ressort au mariage. Elle porte le même nom que la grand-mère de Nicolas, morte en 1862.'),
 (965832,964277,True,'Nicolas Jacques','MANCK','M',('1893','Guenviller'),None,'','NMG7 NMG8 NMG10 NMG12 NMG13 NMG27 NMG28 NMG11','La carte du relevé de naissance pointe vers Guenviller. Le mariage de 1921 ressort avec le nom Bour. Celui de 1918 avec Berthe Lehmann concorde sur les prénoms et l’année mais le nom Bour reste à vérifier. Les deux fiches restent distinctes.'),
 (965833,964277,True,'Nicolas','MANCK','M',('1897',''),None,'','NMG10 NMG24','Le relevé d’Alain Bour distingue deux fils prénommés Nicolas à quatre ans d’intervalle. La date de décès du second est masquée.'),
 (965834,964277,True,'Marie Joséphine','MANCK','F',('1899',''),None,'','NMG10 NMG25','Deux mentions sous les noms de ses parents concordent sur l’année de naissance.'),
])
unions.extend([
 (964276,965815,965818,'1854','Merlebach','NMG16 NMG29 NMG30 NMG14'),
 (964277,965819,965831,'6 DEC 1892','Guenviller','NMG9 NMG20 NMG21 NMG32'),
])
relations.append((965832,969436,'Identité possible','Identité possible','NMG27 NMG28 NMG11 KFM1 NMG13'))

# Les Mank de Naßweiler, rattachés par le mariage de Jacques et Marie Mercier.
people.extend([
 (965835,964268,True,'Georges','MANK','M',('1881','Allemagne'),None,'','NMG37 NMG6 NMG5','Premier garçon retrouvé dans la série des naissances avec les prénoms Jacques et Barbe.'),
 (965836,964268,True,'Frédéric','MANK','M',('1882','Allemagne'),None,'','NMG37 NMG6 NMG5','Les relevés citent sa naissance et son décès. L’année exacte du décès reste à préciser.'),
 (965837,964268,True,'Jean','MANK','M',('1886','Allemagne'),None,'','NMG36 NMG6 NMG5','Sa naissance présumée suit celle de Jacques de deux ans.'),
 (965838,964268,True,'Pierre','MANK','M',('1887','Allemagne'),None,'','NMG35 NMG36 NMG6','Deux relevés ressortent sous ces prénoms en 1887. Ils sont comptés ici pour une seule naissance.'),
 (965839,964268,True,'Alfred','MANK','M',('1889','Allemagne'),None,'','NMG36 NMG39 NMG6','Un décès sous les mêmes noms ressort aussi de la recherche entre 1890 et 1903.'),
 (965840,964268,True,'Guillaume','MANK','M',('1891','Allemagne'),None,'','NMG36 NMG39 NMG6','Les résultats de naissance et de décès reprennent la même année de naissance. Il reste à en lire les actes.'),
])
kinzig.order[964268]=[965835,965836,960273,965837,965838,965839,965840]

# Umhausen. Le premier foyer est un rapprochement entre deux séries de baptêmes.
UMH='Umhausen, Tyrol (Autriche)'
people.extend([
 (965841,None,False,'Anna','FRISCHMANN','F',None,None,'','SFT33 SFT37 SFT40 SFT46 SFT235 SF3855','Quatre baptêmes l’associent à Philipp Mang. Deux décès au nom d’Anna Frischmann sont inscrits le 18 avril, à un an d’intervalle. Aucun ne donne le nom du mari.'),
 (965842,964278,True,'Christian','MANG','M',('6 DEC 1614',UMH),None,'','SFT33 SF3855','Le prêtre précise que la naissance a eu lieu le jour même du baptême. Le lien du père avec le veuf de 1631 reste à vérifier.'),
 (965843,964278,True,'Apolonia','MANG','F',None,None,'','SFT37 SFT238','Le baptême est en septembre 1616. Le jour pourrait se lire 29. Les deux filles que le prêtre évoque en 1635 restent anonymes.'),
 (965844,964278,True,'Bartholomäus','MANG','M',None,None,'','SFT40','Son prénom tient sur deux lignes du tableau des baptêmes. La date semble être le 22 août. Une surcharge touche le jour.'),
 (965845,964278,True,'Georg','MANG','M',None,None,'','SFT46 SFT71','La mère de ce Georg est Anna Frischmann. Un autre Georg est baptisé en 1643, fils d’Elisabeth Santer.'),
 (965846,2704,False,'Barbara','MANG','F',None,None,'','SFT55 SFT205 SFT238 SFT73','Baptisée l’année suivant le mariage de ses parents. Le prénom paraît une seconde fois en 1644. Le registre ne nomme aucune des deux filles de Philipp Mang mortes en 1635.'),
 (965847,2704,False,'Jacob','MANG','M',None,None,'','SFT61 SFT64 SFT215 SFT237 SFT238 SFT98 SFT101 SFT103 SFT107 SFT111 SFT121 SFT60 SFT68','Le premier des deux baptêmes au nom de Jacobus. Aucun décès de Jacob fils de Philipp n’a été identifié entre les deux baptêmes aux vues 237 et 238. Les six baptêmes du couple Mang et Perger, d’Erhardus en septembre 1663 à Gertrudis en mars 1674, restent à part. Hans Finkh est inscrit comme parrain. Le mari de Catharina Perger, en janvier 1662, est dit fils de feu Philipp. Le baptême auquel le rattacher reste inconnu. Le parrain, Hans Finkh, porte aussi le nom relevé au baptême de Marcus.'),
 (965848,2704,False,'Jacob','MANG','M',None,None,'','SFT64 SFT61 SFT215 SFT237 SFT238 SFT98 SFT101 SFT103 SFT107 SFT111 SFT121 SFT68 SFT239 FAR3','Nouvelle inscription au nom de Jacobus en 1637 avec les mêmes parents et le même nom de parrain. Aucun décès de Jacob fils de Philipp n’a été identifié entre les deux baptêmes aux vues 237 et 238. Les six baptêmes du couple Mang et Perger, d’Erhardus en septembre 1663 à Gertrudis en mars 1674, restent à part. Le mari de Catharina Perger, en janvier 1662, est dit fils de feu Philipp. Le baptême auquel le rattacher reste inconnu. Le lieu qui suit les noms des parents ressemble à Farst. Le nom de Hans Finkh revient.'),
 (974281,2704,True,'Barbara','MANG','F',None,None,'','SFT73 SFT55 SFT238','Première inscription à droite, vue 73. On lit Barb., Philipp Mang et, semble-t-il, Elsa Santerin. Le 11 est visible, le mois manque. Ce deuxième baptême ne permet pas de dater le décès de Barbara baptisée en 1632.'),
 (965849,2704,False,'Georg','MANG','M',None,None,'','SFT71 SFT46','Sous le millésime 1643, la première des deux inscriptions du 22 février nomme Georgius, fils de Philipp et d’Elisabeth.'),
])
unions.append((964278,5408,965841,None,None,'SFT33 SFT37 SFT40 SFT46 SFT205 SF3855'))
tyrol_baptisms={
 965842:('6 DEC 1614','SFT33'),965843:('SEP 1616','SFT37'),965844:('AUG 1622','SFT40'),
 965845:('19 APR 1627','SFT46'),965846:('30 AUG 1632','SFT55'),965847:('10 JUL 1635','SFT61'),
 965848:('14 FEB 1637','SFT64'),965849:('22 FEB 1643','SFT71'),974281:('1644','SFT73')
}

# Les deux doubles noces de 1740 et 1774 à Völklingen, d’après les relevés de Rudolf Klein.
people.extend([
 (965850,693,True,'Johann Leonhard','HUBIG','M',('29 JUN 1715',VO),('20 FEB 1757',VO),'','SF12 SF13 SF27','Il épouse Anna Margaretha le jour où sa sœur Anna Elisabeth se marie avec le frère de celle-ci. Le livre donne le métier sous la forme Scheidermeister, à vérifier.'),
 (965851,691,True,'Anna Margaretha','KURTZ','F',('12 JUL 1716',VO),('14 MAR 1780',VO),'','SF12 SF27 SF15','Sœur de Johann Sebastian. Le 24 février 1740, elle épouse Johann Leonhard Hubig. Sa fille porte les mêmes prénoms.'),
 (965852,964279,True,'Anna Margaretha','HUBIG','F',('15 JAN 1741',VO),None,'','SF12 SRX9','Elle est baptisée sous les prénoms de sa mère. Le relevé du mariage avec Conrad Dönig nomme les deux parents.'),
 (965853,964281,True,'Conrad','DÖNIG','M',('11 SEP 1738',VO),None,'','SRX9','Il épouse Anna Margaretha Hubig à Völklingen en février 1763.'),
 (965854,None,False,'Johann Conrad','DÖNIG','M',('6 NOV 1708',VO),('6 AUG 1781',VO),'','SRX9','Père de Conrad dans la notice du mariage de 1763.'),
 (965855,None,False,'Anna Dorothea','FRANZ','F',('25 JAN 1702',VO),('4 MAR 1774',''),'','SRX9','Mère de Conrad dans le livre de familles Karrenbauer.'),
 (965856,346,True,'Anna Elisabeth','KURTZ','F',('25 JAN 1741',VO),('2 FEB 1741',VO),'','SF13','Baptisée dix jours après sa cousine Anna Margaretha Hubig. Elle porte les prénoms de sa mère.'),
 (965857,346,True,'Maria Catharina','KURTZ','F',('4 AUG 1742',VO),('7 MAR 1746',VO),'','SF13','Deuxième enfant de Johann Sebastian et d’Anna Elisabeth dans le livre Karrenbauer.'),
 (965858,346,True,'Johann Peter','KURTZ','M',('28 OCT 1746',VO),('6 NOV 1746',VO),'','SF13','Baptisé deux jours après sa naissance en octobre 1746.'),
 (965859,346,True,'Anna Dorothea','KURTZ','F',('15 JAN 1752',VO),('13 MAR 1820','Malstatt (Sarre)'),'','SF13 SRX5 SRX7 SRX8','En 1774 elle épouse Johann Andreas Rupprecht, frère de la mariée du même jour. Le relevé de ses enfants la fait mourir à Malstatt.'),
 (965860,346,True,'Anna Margaretha','KURTZ','F',('22 NOV 1757',VO),('11 APR 1804','Niedersalbach (Sarre)'),'','SF13','Morte à Niedersalbach. Le livre Karrenbauer associe son nom à celui de Jakob Gross.'),
 (965861,346,True,'Catharina Margaretha','KURTZ','F',('28 SEP 1761',VO),('8 DEC 1838',VO),'','SF13 SF5 SF6 KG1 KG4 KG25','La tante de la Catharina née en 1777. Certains relevés lui attribuent le mariage de 1797 avec Johann Georg Forster. L’âge à la dernière naissance rend cette lecture difficile.'),
 (965862,347,True,'Johann Andreas','RUPPRECHT','M',('2 JUL 1749',VO),('9 APR 1808',VO),'','SRX5 SRX7 SRX8 SF13','Le frère de Catharina Margaretha épouse Anna Dorothea Kurtz le 5 avril 1774. La notice 2701 permet de retrouver leur foyer.'),
 (965863,173,True,'Johann Georg','KURTZ','M',('19 FEB 1775',VO),('17 MAR 1776',VO),'','SRX6','Baptisé le 21 février 1775 et inhumé le 19 mars 1776. Sa sœur Catharina naît en décembre 1777.'),
 (965864,None,False,'Jakob','GROSS','M',None,None,'','SF13','Son nom accompagne celui d’Anna Margaretha dans le livre Karrenbauer. Aucune date de mariage n’est relevée ici.'),
])
unions.extend([
 (964279,965850,965851,'24 FEB 1740',VO,'SF12 SF27'),
 (964280,965853,965852,'15 FEB 1763',VO,'SRX9'),
 (964281,965854,965855,None,None,'SRX9'),
 (964282,965862,965859,'5 APR 1774',VO,'SF13 SRX5 SRX7 SRX8'),
 (964283,965864,965860,None,None,'SF13'),
])
baptisms_voelklingen.update({
 965852:'15 JAN 1741',965853:'11 SEP 1738',965856:'25 JAN 1741',965857:'4 AUG 1742',
 965858:'30 OCT 1746',965859:'18 JAN 1752',965861:'4 OCT 1761',965862:'5 JUL 1749',965863:'21 FEB 1775'
})


# Foyers 2701 à 2706 du livre Reppert. Les dates restent à vérifier dans les registres de la Sarre.
people.extend([
 (965865,964282,True,'Johann Andreas','RUPPRECHT','M',('14 OCT 1782',VO),None,'Cultivateur','SRX7 SRX8','Il porte les prénoms de son père. Le relevé du mariage de 1815 le donne cultivateur.'),
 (965866,964282,True,'','RUPPRECHT','M',('3 JUN 1785',VO),None,'','SRX7','Un garçon figure à cette date, sans prénom dans la notice 2701.'),
 (965867,964282,True,'Johann Sebastian','RUPPRECHT','M',('10 SEP 1786',VO),('22 JAN 1856',VO),'Cultivateur, épicier et journalier','SRX7 SRX8','Klein lui attribue trois métiers et la même date de naissance qu’à Johann Georg Friedrich. Son mariage avec Anna Margaretha Schäfer est relevé en 1827.'),
 (965868,964282,True,'Johann Georg Friedrich','RUPPRECHT','M',('10 SEP 1786',VO),('27 APR 1861',VO),'','SRX7 SRX8','Né le même jour que Johann Sebastian selon le relevé. Deux de ses filles épousent successivement Georg Weber.'),
 (965869,964282,True,'Maria Catharina','RUPPRECHT','F',('8 MAY 1791',VO),('8 MAY 1822',VO),'','SRX7','La notice familiale place le baptême en juillet et le mariage avec Johann Nickel Groß en novembre 1814.'),
 (965870,964282,True,'Maria Margarethe','RUPPRECHT','F',('4 FEB 1796',VO),('5 FEB 1796',VO),'','SRX7','Baptisée le 5 février, jour de son décès selon le livre Reppert.'),
 (965871,None,False,'Maria Catharina Magdalena','LUDT','F',('21 JUN 1772',''),('10 JAN 1844',''),'','SRX8','Baptisée à Malstatt le 25 juin 1772, fille de Christian Heinrich Ludt et d’Anna Katharina Barthel selon Klein.'),
 (965872,964285,True,'Anna Margaretha','SCHÄFER','F',('26 AUG 1802','Niedersalbach (Sarre)'),('10 FEB 1884',VO),'','SRX8','Baptisée le 1ᵉʳ septembre à Kölln. Mariée en 1827 à Johann Sebastian Rupprecht.'),
 (965873,None,False,'Konrad','SCHÄFER','M',('16 MAR 1772','Neuhaus (Sarre)'),('12 APR 1857',''),'','SRX8','Père d’Anna Margaretha dans la notice 2704.'),
 (965874,None,False,'Katharina Elisabeth','GROSS','F',('10 AUG 1781','Bietschied (Sarre)'),('11 MAY 1853',''),'','SRX8','Mère d’Anna Margaretha dans la notice 2704.'),
 (965875,964287,True,'Katharina Margaretha','REUTLER','F',('30 MAY 1789',VO),('28 JAN 1852',VO),'','SRX8 VRG45 VRG46','La notice 2705 énumère sept enfants de son mariage avec Johann Georg Friedrich. Le livre Reutler, n° 770, donne les parents des deux mariés du 10 octobre 1815.'),
 (965876,971733,True,'Johann Sebastian','REUTLER','M',('29 APR 1758',VO),('20 MAR 1821',VO),'','SRX8 VRG25 VRG43 VRG45 VRG46','Père de Katharina Margaretha selon le relevé du mariage de 1815. Le mariage du 10 mai 1787 est cité dans les livres Reutler et Franz. Le n° 742 nomme ses parents.'),
 (965877,None,False,'Anna Katharina Elisabetha','FRANZ','F',('29 SEP 1757','Geislautern (Sarre)'),('31 OCT 1810',''),'','SRX8 VRG45 VRG46 VRG47','Le livre Reppert signale sa confirmation en 1772 à Völklingen. Son fils Johann Sebastian, cultivateur et tisserand, se marie en décembre 1810, à peine plus d’un mois après sa mort.'),
 (965878,None,False,'Johann Nickel','GROSS','M',None,None,'','SRX7','Johann Nickel Groß dans la notice 2701, marié à Maria Catharina en 1814.'),
 (965879,964286,True,'Friedrich Sebastian','RUPPRECHT','M',('10 NOV 1827',VO),('11 NOV 1827',VO),'','SRX8','Baptisé le jour de sa naissance, mort le lendemain.'),
 (965880,964286,True,'Johann Friedrich','RUPPRECHT','M',('10 DEC 1829','Sellerbach (Sarre)'),('10 APR 1871',VO),'','SRX8','Né à Sellerbach, baptisé six jours plus tard à Völklingen où le livre relève son mariage avec Louisa Katharina Forster.'),
 (965881,964286,True,'Peter Andreas','RUPPRECHT','M',('22 APR 1831',VO),('12 OCT 1900',VO),'','SRX8','Mariage avec Margaretha Magdalena Kunkel en juin 1856.'),
 (965882,964286,True,'Jakob Sebastian','RUPPRECHT','M',('15 SEP 1833',VO),('23 DEC 1833',VO),'','SRX8','Baptisé le 19 septembre 1833.'),
 (965883,964286,True,'Jakob','RUPPRECHT','M',('11 MAY 1835',VO),('11 FEB 1838',VO),'','SRX8','Le prénom est imprimé Jokob dans le livre Reppert.'),
 (965884,None,False,'Louisa Katharina','FORSTER','F',None,None,'','SRX8 RUG1','Au 15 juin 1854, Schlimm rattache la femme de Johann Rupprecht aux Forster et Huppert. Il hésite entre des naissances en 1830 et en 1834. Attendre la filiation et l’âge du mariage avant de la relier à Margaretha.'),
 (965885,None,False,'Margaretha Magdalena','KUNKEL','F',None,None,'','SRX8','Épouse de Peter Andreas dans le relevé du mariage de 1856.'),
 (965886,964288,True,'Katharina Margaretha','RUPPRECHT','F',('21 JUL 1816',VO),('25 SEP 1852',VO),'','SRX8','Les trois premières naissances de son foyer sont à Bous, les suivantes à Völklingen. Après son décès, son mari épouse sa sœur Sophie.'),
 (965887,964288,True,'Georg Friedrich','RUPPRECHT','M',('1 AUG 1819',VO),('9 JUN 1865',VO),'','SRX8','Le livre lui donne la même date de décès qu’à son frère Johann Sebastian. Une vérification des deux actes est nécessaire.'),
 (965888,964288,True,'Johann Sebastian','RUPPRECHT','M',('24 DEC 1821',VO),('9 JUN 1865',VO),'','SRX8','Le même jour de décès est donné à Georg Friedrich. Les deux dates sont à contrôler.'),
 (965889,964288,True,'Peter Sebastian','RUPPRECHT','M',('6 DEC 1823',VO),('16 SEP 1866',VO),'','SRX8','Le mariage avec Dorothea Keck est relevé en novembre 1855.'),
 (965890,964288,True,'Georg Jakob','RUPPRECHT','M',('5 NOV 1826',VO),('27 FEB 1895',VO),'','SRX8','Il se marie huit jours après son frère Georg Friedrich en février 1853.'),
 (965891,964288,True,'Sophie Margarethe','RUPPRECHT','F',('12 FEB 1830',VO),('5 MAY 1871',VO),'','SRX8','Le 21 décembre 1854 elle épouse Georg Weber, veuf de sa sœur Katharina Margaretha.'),
 (965892,964288,True,'Christian Peter','RUPPRECHT','M',('14 NOV 1832',VO),('7 JAN 1834',VO),'','SRX8','Dernier enfant de la liste de la notice 2705.'),
 (965893,964292,True,'Georg','WEBER','M',('18 APR 1816','Wadgassen (Sarre)'),('19 SEP 1882',VO),'','SRX8','Son nom renvoie à la fois aux notices 2706 et 2711. Il a épousé successivement deux sœurs Rupprecht.'),
 (965894,None,False,'Christian','WEBER','M',None,None,'','SRX8','Père de Georg, de Wadgassen, dans la notice 2706.'),
 (965895,None,False,'Magdalena Scholastika','HUBER','F',None,('31 AUG 1851',VO),'','SRX8','Mère de Georg Weber. Son année de naissance est estimée dans le livre.'),
 (965896,None,False,'Maria Katharina','BLUMANN','F',None,None,'','SRX8','Mariée à Georg Friedrich Rupprecht le 9 février 1853.'),
 (965897,None,False,'Dorothea','KECK','F',None,None,'','SRX8','Mariée à Peter Sebastian Rupprecht en 1855.'),
 (965898,None,False,'Margarethe','HAUSKNECHT','F',None,None,'','SRX8','Mariée à Georg Jakob Rupprecht le 17 février 1853.'),
])
unions.extend([
 (964284,965865,965871,'19 JAN 1815',VO,'SRX7 SRX8'),
 (964285,965873,965874,None,None,'SRX8'),
 (964286,965867,965872,'22 FEB 1827',VO,'SRX7 SRX8'),
 (964287,965876,965877,'10 MAY 1787',VO,'VRG45 VRG25 VRG43 SRX8'),
 (964288,965868,965875,'10 OCT 1815',VO,'SRX7 SRX8 VRG46'),
 (964289,965878,965869,'10 NOV 1814',VO,'SRX7'),
 (964290,965880,965884,'15 JUN 1854',VO,'SRX8'),
 (964291,965881,965885,'19 JUN 1856',VO,'SRX8'),
 (964292,965894,965895,None,None,'SRX8'),
 (964293,965893,965886,'17 OCT 1839',VO,'SRX8'),
 (964294,965893,965891,'21 DEC 1854',VO,'SRX8'),
 (964295,965887,965896,'9 FEB 1853',VO,'SRX8'),
 (964296,965889,965897,'13 NOV 1855',VO,'SRX8'),
 (964297,965890,965898,'17 FEB 1853',VO,'SRX8'),
])
baptisms_voelklingen.update({
 965865:'20 OCT 1782',965867:'14 SEP 1786',965869:'15 JUL 1791',965870:'5 FEB 1796',
 965875:'2 JUN 1789',965879:'10 NOV 1827',965880:'16 DEC 1829',965881:'24 APR 1831',
 965882:'19 SEP 1833',965883:'17 MAY 1835'
})


# Hamann et Schmitt. Familles proposées à Seingbouse, Béning et Hombourg-Haut.
people.extend([
    (969100, None, False, 'Marie', 'SCHWARTZ', 'F', ('ABT 1675', 'Seingbouse'), ('29 DEC 1703', 'Seingbouse'), '', 'GHM13 GHM14', 'Première épouse de Jean Pierre Hamann selon la reconstitution de Seingbouse. Le décès y est cité sous B079a/1707.1.'),
    (969101, None, False, 'Anne Barbe', 'EDERT', 'F', ('ABT 1687', 'Cocheren'), ('29 NOV 1758', 'Seingbouse'), '', 'GHM13 GHM16', 'Troisième épouse proposée de Jean Pierre Hamann. Sa fiche la dit fille de Thomas Eder et Suzanne Muller et renvoie à B079a/780 pour son décès.'),
    (969102, None, False, 'Merchen', 'COPP', 'F', None, ('BEF 1633', ''), '', 'GHM1 GHM2', 'Première épouse d’Ebert Schmitt selon l’index de Bous. Merchen Manck, sa seconde épouse, porte le même prénom.'),
    (969103, 638, True, 'Nicolas', 'HAMANN', 'M', ('ABT 1671', 'Seingbouse'), None, '', 'GHM19 GHM64', 'Frère présumé de Jean Pierre. La fiche de mariage renvoie à B079a/794.2.'),
    (969104, None, False, 'Anne', 'GEORG', 'F', ('ABT 1672', ''), None, '', 'GHM65 GHM64', 'Habitante de Betting selon la notice de son mariage avec Nicolas Hamann.'),
    (969105, 638, True, 'Didier', 'HAMANN', 'M', ('25 JAN 1677', 'Seingbouse'), None, '', 'GHM19 GHM66', 'La reconstitution indique un baptême le jour de la naissance, B026a/S3. Elle donne deux références pour le même jour de mariage, B079a/794.5 et B026a/S178.'),
    (969106, None, False, 'Anne Catherine', 'GEORG', 'F', ('ABT 1683', ''), None, '', 'GHM67 GHM66', 'Domiciliée à Betting selon la fiche. La naissance est estimée en raison d’une lacune dans les registres.'),
    (969107, 638, True, 'Madeleine', 'HAMANN', 'F', ('ABT 1683', 'Seingbouse'), ('25 DEC 1759', 'Seingbouse'), '', 'GHM19 GHM68', 'Fille proposée de Pierre Hamann et Anne Becker. Le mariage est cité sous B026a/S181.'),
    (969108, None, False, 'Nicolas', 'BASTIN', 'M', ('ABT 1680', 'Morhange'), None, '', 'GHM69 GHM68', 'Aussi écrit Bastien dans la notice de son mariage avec Madeleine Hamann.'),
    (969109, 638, True, 'Anne Marguerite', 'HAMANN', 'F', ('16 FEB 1685', 'Seingbouse'), None, '', 'GHM19 GHM70', 'La fiche cite B026a/S4 pour le baptême du 16 février et B026a/S179 pour le mariage, dont le jour reste inconnu.'),
    (969110, None, False, 'Clément', 'BASTIAN', 'M', ('ABT 1680', 'Gaubiving'), None, '', 'GHM71 GHM70', 'La notice le situe à Gaubiving et propose une union avec Anne Marguerite Hamann à Seingbouse.'),
    (969111, 638, True, 'Jean Adam', 'HAMANN', 'M', ('4 DEC 1686', 'Seingbouse'), None, '', 'GHM19 GHM44', 'Le baptême est cité sous B026a/S6. Le même jour est attribué à Jean Pierre dans un autre arbre.'),
    (969112, 638, True, 'Michel', 'HAMANN', 'M', ('28 DEC 1687', 'Seingbouse'), None, '', 'GHM19 GHM72', 'Baptême cité sous B026a/S7. Un autre Michel est proposé dans la même famille en 1690.'),
    (969113, 638, True, 'Michel', 'HAMANN', 'M', ('5 OCT 1690', 'Seingbouse'), ('9 MAR 1760', 'Seingbouse'), 'Journalier', 'GHM19 GHM73', 'La fiche cite B026a/S11 pour le baptême. Le mariage avec Marie Kopp est attribué à ce Michel dans la base.'),
    (969114, None, False, 'Marie', 'KOPP', 'F', ('ABT 1679', 'Seingbouse'), ('15 JUN 1759', 'Seingbouse'), '', 'GHM74 GHM73', 'Fille de Pierre Kopp et Marie Scherer selon la fiche de la base 51420.'),
])
unions.extend([
    (969120, 638, 969100, '7 FEB 1696', 'Béning-lès-Saint-Avold', 'GHM13 GHM14'),
    (969121, 638, 969101, '29 JUN 1712', 'Béning-lès-Saint-Avold', 'GHM13 GHM16 GHM59'),
    (969122, 969103, 969104, '23 NOV 1694', 'Béning-lès-Saint-Avold', 'GHM64 GHM65'),
    (969123, 969105, 969106, '29 JAN 1704', 'Béning-lès-Saint-Avold', 'GHM66 GHM67'),
    (969124, 969108, 969107, '11 FEB 1710', 'Seingbouse', 'GHM68 GHM69'),
    (969125, 969110, 969109, 'SEP 1705', 'Seingbouse', 'GHM70 GHM71'),
    (969126, 969113, 969114, '12 JAN 1712', 'Béning-lès-Saint-Avold', 'GHM73 GHM74'),
    (969127, 5028, 969102, None, '', 'GHM1 GHM2'),
])

# Augustin de Diefflen. Les dates de baptême viennent des reconstitutions de Nalbach.
people.extend([
    (969200, 266, True, 'Maria', 'AUGUSTIN', 'F', None, ('18 MAR 1698', 'Nalbach (Sarre)'), '', 'NAB1 NAC1 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. Les deux entrées donnent le 1ᵉʳ février comme jour du baptême.'),
    (969201, 266, True, 'Johann Peter', 'AUGUSTIN', 'M', None, ('18 MAR 1737', 'Diefflen (Sarre)'), '', 'NAB2 NAC2 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. À distinguer de Peter, baptisé en 1705. Pour son mariage, les arbres divergent entre 1724 et 1721. Cette dernière année apparaît aussi chez Johann Jakob.'),
    (969202, 266, True, 'Johann Jakob', 'AUGUSTIN', 'M', None, ('16 SEP 1764', 'Nalbach (Sarre)'), '', 'NAB3 NAC3 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. Aussi écrit Johann Jacob. Contrôler l’identité du marié du 4 novembre 1721 à Nalbach.'),
    (969203, 266, True, 'Wilhelm', 'AUGUSTIN', 'M', None, None, '', 'NAB4 NAC4 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. Son baptême précéderait de deux jours la mort de son grand-père à Diefflen.'),
    (969204, 266, True, 'Adam', 'AUGUSTIN', 'M', None, ('29 MAR 1759', 'Diefflen (Sarre)'), '', 'NAB5 NAC5 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. La première fiche lui attribue deux mariages à Nalbach, en 1739 et 1747.'),
    (969205, 266, True, 'Margaretha', 'AUGUSTIN', 'F', None, ('22 NOV 1772', 'Piesbach (Sarre)'), '', 'NAB6 NAC6 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. Le 18 février 1703 dans la base 67044, le 18 mars dans la base 20862. Les deux dates sont proposées pour le baptême à Nalbach.'),
    (969206, 266, True, 'Peter', 'AUGUSTIN', 'M', None, ('28 OCT 1761', 'Nalbach (Sarre)'), '', 'NAB7 NAC7 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. À distinguer de Johann Peter, baptisé en 1696.'),
    (969207, 266, True, 'Nikolaus', 'AUGUSTIN', 'M', None, None, '', 'NAB8 NAC8 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. Une seule des deux fiches le donne mort le jour du baptême.'),
    (969208, 266, True, 'Anna', 'AUGUSTIN', 'F', None, ('11 JAN 1779', 'Diefflen (Sarre)'), '', 'NAB9 NAC9 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. Un mariage est proposé à Nalbach en janvier 1734.'),
    (969209, 266, True, 'Johann Friedrich', 'AUGUSTIN', 'M', None, ('20 NOV 1715', 'Diefflen (Sarre)'), '', 'NAB10 NAC10 PAU12 PAU14', 'Filiation et dates proposées dans deux arbres. Il porte les prénoms de son père. Les deux arbres situent sa mort le lendemain du baptême proposé.'),
    (969210, 532, True, 'Paul', 'AUGUSTIN', 'M', None, ('30 JUL 1721', 'Nalbach (Sarre)'), '', 'PAU19 PAU16 PAU17 PAU18', 'Époux proposé d’Helena Strunck. Deux arbres le relient à Johann Jakob et Susanna.'),
    (969211, 532, True, 'Johann Jakob', 'AUGUSTIN', 'M', None, None, '', 'PAU20 PAU16 PAU17', 'Le fils aurait vécu à Rehlingen avec Maria Katharina Speder. Son père porte les mêmes prénoms.'),
])

# Une première union possible d’Anna Catherina Lemmersdorff à Sarrelouis.
people.extend([
    (969212, 969216, True, 'Pierre', 'LALIBERTÉ', 'M', (None, 'Boulay-Moselle'), ('27 JAN 1691', 'Roden (Sarre)'), '', 'PAU22 PAU21 PAU24 PAU25', 'La Liberté dans la base 20862. Le décès à Roden et l’inhumation à Lisdorf restent à vérifier, de même que l’identité de l’épouse.'),
    (969213, 969217, True, 'Christophe', 'LALIBERTÉ', 'M', None, None, '', 'PAU23 PAU22 PAU21', 'Baptême proposé après le décès du père. À contrôler à Saint-Louis de Sarrelouis.'),
    (969214, None, False, 'Pasquin', 'LALIBERTÉ', 'M', None, None, '', 'PAU24 PAU22', 'La même généalogie propose Boulay pour le père et pour le fils.'),
    (969215, None, False, 'Eva', 'SPIDELER', 'F', None, ('18 SEP 1690', 'Sarrelouis (Saarlouis)'), '', 'PAU25 PAU22', 'Spedelerine et Spittel sont aussi proposés. Une inhumation à Lisdorf reste à vérifier.'),
])
unions.extend([
    (969216, 969214, 969215, None, None, 'PAU24 PAU25 PAU22'),
    (969217, 969212, 531, '9 JAN 1691', 'Sarrelouis (Saarlouis)', 'PAU21 PAU22'),
])

# Les verriers de la Forêt-Noire et les Walter de Verrerie-Sophie, le lot du 26 décembre 2026.
people.extend([
    (971001, 392, True, 'Aegidius', 'SCHMID', 'M', ('2 NOV 1750', 'Bubenbach (Forêt-Noire)'), None, '', 'VSO15 VSO13 DHM1', 'Fils aîné. Il a neuf ans quand il quitte Bubenbach avec son père, en mai 1760.'),
    (971002, None, False, 'Françoise', 'MULLER', 'F', None, None, '', 'VSO16 VSO1', 'Première épouse d’Eugène. Le couple achète un moulin à Merlebach le 19 octobre 1776.'),
    (971003, None, False, 'Marguerite', 'ANDRÉ', 'F', None, ('27 JAN 1796', ''), '', 'VSO16', 'Deuxième épouse d’Eugène. Le tableau date sa mort du 7 pluviôse an IV.'),
    (971004, 971201, True, 'Joseph', 'SCHMITT', 'M', ('11 APR 1776', ''), ('22 MAR 1815', ''), '', 'VSO16', ''),
    (971005, 971201, True, 'Mathias', 'SCHMITT', 'M', ('12 MAR 1778', ''), None, '', 'VSO16', ''),
    (971006, 971201, True, 'Charles', 'SCHMITT', 'M', ('30 MAY 1780', ''), ('11 DEC 1845', ''), '', 'VSO16', 'L’aîné des deux Charles, à distinguer de son demi-frère né en 1798.'),
    (971007, None, False, 'Catherine', 'BECKER', 'F', None, None, '', 'VSO16', ''),
    (971008, None, False, 'Marie-Catherine', 'JANTZER', 'F', None, None, '', 'VSO16', ''),
    (971009, 196, True, 'Angélique', 'SCHMITT', 'F', ('13 FEB 1801', ''), ('8 FEB 1826', ''), '', 'VSO16', 'Fille du troisième mariage d’Eugène. Elle meurt trois mois avant son père.'),
    (971014, None, False, 'Antoinette', 'DÉLINOT', 'F', ('5 DEC 1742', 'Forbach'), ('SEP 1802', 'Schoeneck'), '', 'VSO15 VSO21 DHM1 LVR1', 'Seconde épouse de Martin. Les sources hésitent entre le 20 et le 29 septembre pour son décès. Un arbre lui donne pour parents Charles Délinot et Anne Catherine Briam.'),
    (971015, 971205, True, 'Catherine', 'SCHMID', 'F', ('10 JUN 1766', ''), ('3 JAN 1770', ''), '', 'VSO15', ''),
    (971016, 971205, True, 'Anne-Marie', 'SCHMID', 'F', ('2 NOV 1767', ''), ('17 JAN 1770', ''), '', 'VSO15', 'Elle meurt deux semaines après sa sœur Catherine.'),
    (971017, 971205, True, 'Barbara', 'SCHMID', 'F', ('8 APR 1769', ''), None, '', 'VSO15', ''),
    (971018, 971205, True, 'François Joseph', 'SCHMID', 'M', ('10 FEB 1771', ''), None, '', 'VSO15 DHM1', ''),
    (971019, 971205, True, 'Martin', 'SCHMID', 'M', ('9 SEP 1777', 'Holtzheim'), None, 'Lieutenant', 'VSO15 VSO12 VSO21', 'Il écrit de Paris en décembre 1800 aux autorités de Bräunlingen pour retrouver la trace de son père. Il vit ensuite de sa rente militaire à Schoeneck.'),
    (971020, 971205, True, 'Catherine', 'SCHMID', 'F', ('25 AUG 1780', 'Schankweiler (Eifel)'), ('1848', ''), '', 'VSO15 VSO21 LVR1', 'Elle porte le prénom de la sœur morte en 1770.'),
    (971021, 971205, True, 'Marianne', 'SCHMID', 'F', None, None, '', 'VSO15 VSO21', 'Née à Echternach, au Luxembourg, selon le tableau.'),
    (971022, 971205, True, 'Suzanne', 'SCHMID', 'F', ('1 FEB 1787', ''), None, '', 'VSO15 VSO21', ''),
    (971023, None, False, 'Élisabeth', 'HOUSELSTEIN', 'F', ('12 JUN 1774', 'Schoeneck'), None, '', 'VSO21', ''),
    (971024, 971206, True, 'Joseph', 'SCHMID', 'M', ('1804', ''), ('16 AUG 1822', 'Verrerie-Sophie'), '', 'VSO21', ''),
    (971025, None, False, 'Joseph', 'RING', 'M', (None, 'Bischmisheim (Sarre)'), None, 'Trafiquant', 'VSO21', ''),
    (971026, None, False, 'Henry', 'SAHNER', 'M', None, None, '', 'VSO21', ''),
    (971027, None, False, 'Antoine', 'RASPILLER', 'M', ('18 FEB 1778', 'Soldatenthal'), ('25 JUN 1817', 'Schoeneck'), '', 'VSO21', 'Fils de Jean-Baptiste, directeur de la verrerie de Schoeneck. Par sa grand-mère Reine Schmid, il descend de Samuel, comme son épouse.'),
    (971028, 971209, True, 'Anne-Marie', 'RASPILLER', 'F', ('1811', ''), ('1812', ''), '', 'VSO21', ''),
    (971029, 971209, True, 'Joséphine', 'RASPILLER', 'F', ('1813', ''), None, '', 'VSO21', ''),
    (971030, 971209, True, 'Élisabeth', 'RASPILLER', 'F', ('1817', ''), None, '', 'VSO21', ''),
    (971036, 784, True, 'Marie', 'SCHMID', 'F', ('1708', ''), None, '', 'DHM2', ''),
    (971037, 784, True, 'Madeleine', 'SCHMID', 'F', ('1713', ''), None, '', 'DHM2', ''),
    (971038, 784, True, 'Laurent', 'SCHMID', 'M', ('1723', ''), ('1762', ''), '', 'DHM2 VSO4', 'Il achète avec Martin un cinquième de la verrerie en 1759.'),
    (971039, 784, True, 'Thomas', 'SCHMID', 'M', ('1725', ''), None, '', 'DHM2', ''),
    (971040, 784, True, 'Catherine', 'SCHMID', 'F', ('1734', ''), ('1779', ''), '', 'DHM2', ''),
    (971041, 784, True, 'Véronique', 'SCHMID', 'F', None, None, '', 'VSO19 VSO4', 'Sœur de Martin et de Laurent selon Christian Schmitt.'),
    (971042, None, False, 'Gaspard', 'ROMBACH', 'M', None, None, 'Barbier et chirurgien, puis verrier', 'VSO4 VSO19', 'Copropriétaire de la verrerie. Il est déclaré insolvable le 13 mai 1769.'),
    (971044, 1568, True, 'Anne', 'SCHMID', 'F', ('1684', ''), None, '', 'DHM2', ''),
    (971045, 1568, True, 'Christian', 'SCHMID', 'M', ('1688', ''), None, '', 'DHM2', ''),
    (971046, 1568, True, 'Thomas', 'SCHMID', 'M', ('1689', ''), None, '', 'DHM2', ''),
    (971047, 1568, True, 'Samuel', 'SCHMID', 'M', ('1693', ''), None, '', 'DHM2', ''),
    (971048, 1568, True, 'Jacques', 'SCHMID', 'M', ('1697', ''), None, '', 'DHM2', ''),
    (971049, 3136, True, 'Mathias', 'SCHMID', 'M', ('1654', ''), ('1722', ''), '', 'DHM3', ''),
    (971050, 3136, True, 'Agnès', 'SCHMID', 'F', ('1656', ''), None, '', 'DHM3', ''),
    (971051, 3136, True, 'Samuel', 'SCHMID', 'M', ('1658', ''), ('1733', ''), '', 'DHM3', ''),
    (971052, 3136, True, 'Thomas', 'SCHMID', 'M', ('ABT 1659', ''), ('1706', ''), '', 'DHM3 VSO21', 'Par sa fille Reine, il est l’aïeul des Raspiller de Schoeneck.'),
    (971053, 3136, True, 'Catherine', 'SCHMID', 'F', ('1662', ''), None, '', 'DHM3', ''),
    (971054, 3136, True, 'Andreas', 'SCHMID', 'M', ('1664', ''), None, '', 'DHM3', ''),
    (971055, 3136, True, 'Michael', 'SCHMID', 'M', ('1665', ''), None, '', 'DHM3', ''),
    (971056, 3136, True, 'Eva', 'SCHMID', 'F', ('1667', ''), None, '', 'DHM3', ''),
    (971057, 3136, True, 'Ursula', 'SCHMID', 'F', ('1668', ''), None, '', 'DHM3', ''),
    (971058, None, False, 'Elisabeth', 'LACHENMANN', 'F', None, None, '', 'ROT1 DHM3', 'Première épouse de Samuel, originaire de la Forêt-Noire selon Alexander Roth. Les arbres écrivent aussi Lachmann et Bachmann.'),
    (971060, 971211, True, 'Urs', 'SCHMID', 'M', ('1636', ''), ('ABT 1680', ''), '', 'DHM3', ''),
    (971061, 971211, True, 'Melchior', 'SCHMID', 'M', ('1639', ''), ('1703', ''), '', 'DHM3', 'Maître verrier. Les arbres situent son décès à la verrerie de La Caborde, à Fessevillers, dans le Doubs.'),
    (971062, 971211, True, 'Balthasar', 'SCHMID', 'M', ('1640', ''), ('1709', ''), '', 'DHM3', ''),
    (971063, 971211, True, 'Ursula', 'SCHMID', 'F', ('1642', ''), None, '', 'DHM3', ''),
    (971064, 971211, True, 'Verena', 'SCHMID', 'F', ('1645', ''), ('1664', ''), '', 'DHM3', ''),
    (971065, 971211, True, 'Peter', 'SCHMID', 'M', ('1646', ''), None, '', 'DHM3', ''),
    (971066, 971211, True, 'Eva', 'SCHMID', 'F', ('1648', ''), None, '', 'DHM3', ''),
    (971067, 971211, True, 'Peter', 'SCHMID', 'M', ('1649', ''), None, '', 'DHM3', ''),
    (971068, 971211, True, 'Elisabeth', 'SCHMID', 'F', ('1651', ''), None, '', 'DHM3', ''),
    (971069, None, False, 'Cunégonde', 'LEYEN', 'F', None, None, '', 'LCT1', ''),
    (971071, 6272, True, 'Peter', 'SCHMID', 'M', ('ABT 1605', 'Gänsbrunnen (Suisse)'), None, '', 'ROT1', 'En 1622, avec son oncle Heinrich Christen, il demande la libération de son père. Il épouse Maria Härin à Saint-Blaise le 17 septembre 1628.'),
    (971072, 6272, True, 'Margaretha', 'SCHMID', 'F', ('ABT 1606', 'Gänsbrunnen (Suisse)'), None, '', 'ROT1', 'Alexander Roth n’exclut pas qu’elle soit la fille de Wolfgang.'),
    (971073, None, False, 'Michael', 'SIGWART', 'M', None, None, 'Verrier', 'ROT1', ''),
    (971074, 6272, True, 'Anna', 'SCHMID', 'F', ('24 JAN 1614', 'Gänsbrunnen (Suisse)'), None, '', 'ROT1', ''),
    (971075, 6272, True, 'Urs', 'SCHMID', 'M', ('27 DEC 1616', 'Gänsbrunnen (Suisse)'), None, '', 'ROT1', ''),
    (971076, 6272, True, 'Peter', 'SCHMID', 'M', ('16 MAY 1625', 'Saint-Blaise (Forêt-Noire)'), ('18 MAY 1625', 'Saint-Blaise (Forêt-Noire)'), '', 'ROT1', 'Il vit deux jours.'),
    (971078, 12544, True, 'Simon', 'SCHMID', 'M', ('ABT 1565', 'Gänsbrunnen (Suisse)'), None, 'Verrier', 'ROT1', 'Il est père à Saint-Blaise en 1607.'),
    (971079, 12544, True, 'Melchior', 'SCHMID', 'M', ('ABT 1567', 'Gänsbrunnen (Suisse)'), ('28 FEB 1616', 'Saint-Blaise (Forêt-Noire)'), 'Verrier', 'ROT1', 'Mort à l’ancienne verrerie du Blasiwald.'),
    (971080, 12544, True, 'Wolfgang', 'SCHMID', 'M', ('ABT 1572', 'Gänsbrunnen (Suisse)'), None, 'Maître verrier', 'ROT1', 'Il signe avec Peter le contrat de 1622 à Saint-Blaise. Il est encore parrain en 1651.'),
    (971081, 12544, True, 'Ursula', 'SCHMID', 'F', None, None, '', 'ROT1', 'Marraine en 1616, elle est dite « de la Schafmatt ».'),
    (971082, 12545, True, 'Elisabeth', 'CHRISTEN', 'F', None, None, '', 'ROT1', 'Anabaptiste. Peter l’aide à fuir en 1622. Elle est reprise et emprisonnée.'),
    (971083, None, False, 'Jakob', 'KOHLER', 'M', None, None, '', 'ROT1', 'Le curé le désigne comme anabaptiste en 1598.'),
    (971084, 12545, True, 'Heinrich', 'CHRISTEN', 'M', None, None, '', 'ROT1', 'Il plaide pour Peter devant le Conseil de Soleure en 1622.'),
    (971085, None, False, 'Claudine', 'BORDI', 'F', None, None, '', 'ROT1', ''),
    (971088, 1569, True, 'Joseph', 'SIEGWART', 'M', ('1692', ''), ('1783', ''), 'Verrier', 'SGW2 SGW1 DHS1', 'En 1723, il quitte la Forêt-Noire avec ses deux frères pour ouvrir une verrerie dans l’Entlebuch, en Suisse.'),
    (971089, 1569, True, 'Pierre', 'SIEGWART', 'M', ('1695', ''), None, 'Verrier', 'SGW2 SGW1 DHS1', 'En 1723, il quitte la Forêt-Noire avec ses deux frères pour ouvrir une verrerie dans l’Entlebuch, en Suisse.'),
    (971090, 1569, True, 'Michel', 'SIEGWART', 'M', ('1697', ''), None, 'Verrier', 'SGW2 SGW1 DHS1', 'En 1723, il quitte la Forêt-Noire avec ses deux frères pour ouvrir une verrerie dans l’Entlebuch, en Suisse.'),
    (971091, 199, False, 'Marie Anne', 'WALTER', 'F', None, ('9 SEP 1815', 'Verrerie-Sophie'), '', 'SMF1', 'Le mariage de son fils Pierre nomme ses parents, avec les dates de décès de Jean Adam Walter et d’Élisabeth Schmitt.'),
    (971092, 199, True, 'André', 'WALTER', 'M', ('ABT 1790', ''), None, '', 'SMF1', 'Témoin au mariage de Pierre Marx en 1829. L’acte lui donne 39 ans et le dit oncle du marié.'),
    (971093, None, False, 'Jean', 'MARX', 'M', None, ('18 JAN 1823', 'Verrerie-Sophie'), '', 'SMF1', ''),
    (971094, 971216, False, 'Pierre', 'MARX', 'M', ('26 JUN 1807', 'Verrerie-Sophie'), None, '', 'SMF1', 'Il débarque à New York en juin 1833 avec son épouse. La liste du navire écrit Marca.'),
    (971095, None, False, 'Marie Madeleine', 'SCHMITT', 'F', ('24 FEB 1808', ''), None, '', 'SMF1', 'Fille de Pierre Schmitt et de Christine Becker. Trois de ses sœurs voyagent sur le même navire.'),
    (971096, 971217, False, 'Joseph', 'MARX', 'M', ('13 MAR 1830', ''), None, '', 'SMF1', ''),
    (971097, 971217, False, 'Christine', 'MARX', 'F', ('29 JUN 1831', ''), None, '', 'SMF1', ''),
])
unions.extend([
    (971201, 392, 971002, '11 MAR 1775', None, 'VSO16'),
    (971202, 392, 971003, '5 SEP 1786', 'Folkling', 'VSO16'),
    (971203, 971004, 971007, '19 NOV 1811', None, 'VSO16'),
    (971204, 971006, 971008, '30 MAR 1807', None, 'VSO16'),
    (971205, 784, 971014, '28 MAY 1765', 'Forbach', 'DHM1 LVR1 LCT1'),
    (971206, 971019, 971023, None, None, 'VSO21'),
    (971207, 971025, 971020, '8 AUG 1802', None, 'VSO21'),
    (971208, 971026, 971021, None, None, 'VSO21'),
    (971209, 971027, 971022, '8 NOV 1809', 'Schoeneck', 'VSO21'),
    (971210, 971042, 971041, None, None, 'VSO19'),
    (971211, 6272, 971058, 'ABT 1635', None, 'ROT1'),
    (971212, 971061, 971069, None, None, 'LCT1'),
    (971213, 971073, 971072, '3 JUN 1627', 'Saint-Blaise (Forêt-Noire)', 'ROT1'),
    (971214, 971083, 971082, None, None, 'ROT1'),
    (971215, 971084, 971085, None, None, 'ROT1'),
    (971216, 971093, 971091, None, None, 'SMF1'),
    (971217, 971094, 971095, '26 NOV 1829', 'Forbach', 'SMF1'),
])

# Les deux filles de Pierre Borr sont issues de deux unions distinctes.
relations.append((389,960457,'Demi-sœur','Demi-sœur','HAR3 HAR7 FK65 FK15'))

# Mariaposching, au bord du Danube. La famille des deux frères Sackstetter de Falck.
MPO = 'Mariaposching, Bavière (Allemagne)'
baptisms_mariaposching = {960443: '28 JUN 1652', 960444: '23 JUL 1658', 960445: '15 NOV 1661'}
people.extend([
 (960443, 3084, False, 'Pierre', 'SAGSTETTER', 'M', ('1652', MPO), None, 'Pêcheur', 'FK122 FK134 FK135', 'Frère de Benoît et de Jacob. Il reste au Moos et devient pêcheur comme son père.'),
 (960444, 3084, False, 'Jean', 'SAGSTETTER', 'M', ('1658', MPO), None, '', 'FK123', 'Frère de Benoît et de Jacob. Mathias Fischer, tailleur à Loham, est le parrain des quatre frères baptisés entre 1652 et 1661.'),
 (960445, 3084, False, 'André', 'SAGSTETTER', 'M', ('1661', MPO), None, '', 'FK124', 'Dernier enfant connu de Georges et de Marie. Il porte le prénom de son grand-père.'),
 (960446, None, False, 'Affra', 'SIEBAUR', 'F', None, None, '', 'FK134 FK135', 'Fille de Mathias Siebaur, paysan à Zeitldorf, et de Magdalena.'),
 (960447, 960100, False, 'Maria', 'SAGSTETTER', 'F', ('ABT JAN 1686', MPO), ('APR 1686', MPO), '', 'FK135', 'Fille de Pierre et d’Affra. Elle est enterrée à douze semaines.'),
 (960448, 6168, False, 'Christoph', 'SAGSTETTER', 'M', None, None, 'Journalier', 'FK136 FK143 FK144', 'Frère de Georges. Il vit à Hundldorf. Après la mort d’Elisabeth le 10 mai 1668, il se remarie en février 1669 avec Maria, elle aussi veuve. Parmi les témoins figure un Jerg Sagstetter du Moos, probablement son frère.'),
 (960449, 12336, False, 'Catharina', 'SAGSTETTER', 'F', None, ('1634', MPO), '', 'FK131', 'Sœur d’Andreas. Elle n’est pas mariée. Elle est dans la même liste des morts de 1634 que son frère.'),
 (960450, 6169, True, 'Urban', 'KAISER', 'M', None, None, '', 'FK137', 'Fils de Caspar Kaiser. Son mariage du 6 janvier 1640 avec Anna, fille de Bartholomäus Strasser, meunier à Weibing, ne nomme pas sa mère.'),
 (960451, 6169, False, 'Anna', 'KAISER', 'F', None, None, '', 'FK126', 'Sœur de Marie. Le 3 novembre 1642, elle épouse un veuf de Berg prénommé Christoph.'),
 (960452, 6169, False, 'Matthias', 'KAISER', 'M', None, None, '', 'FK138', 'Frère de Marie. Il se marie à la fin de 1644 avec Margaretha, de la paroisse de Schwarzach.'),
 (960453, 12337, False, 'Maria', 'STICH', 'F', None, None, '', 'FK142', 'Sœur d’Ursula. Le 18 janvier 1615, elle épouse Mathias Khain, de Loham.'),
 (960455, None, False, 'Elisabeth', '', 'F', None, ('10 MAY 1668', MPO), '', 'FK136 FK143', 'Femme de Christoph Sagstetter, journalier à Hundldorf.'),
 (960456, None, False, 'Maria', '', 'F', None, None, '', 'FK144', 'Veuve lors de son mariage avec Christoph Sagstetter. Son nom de naissance reste à établir.'),
 (960454, None, False, 'Georg', 'FALCKH', 'M', None, ('BEF AUG 1615', MPO), '', 'FK130 FK129', 'Premier mari d’Ursula Stich. Il vit au Moos.'),
])
unions.extend([
 (960100, 960443, 960446, '18 NOV 1677', MPO, 'FK134'),
 (960101, 960454, 12337, '15 JUL 1608', MPO, 'FK130'),
 (960102, 960448, 960455, '23 NOV 1644', MPO, 'FK136'),
 (960103, 960448, 960456, '14 FEB 1669', MPO, 'FK144'),
])

# Les deux registres situent le père au Moos. Sa femme n'est pas
# nommée dans le mariage d'Eva. La laisser à identifier dans ce foyer.
people.extend([
 (960472,960472,True,'Eva','SAGSTETTER','F',None,None,'','FK146 FK147 FK145 FK127 FK122 FK121 FK123 FK124','Le 24 juillet 1667 à Neuhausen, Eva est dite fille de Georg Sagstetter, pêcheur au Moos. Le métier, le lieu et la présence du tailleur de Loham comme témoin désignent très probablement le père des garçons de Mariaposching. Aucun des deux actes ne donne le nom de sa mère.'),
 (960473, None, False, 'Georg', 'PREÜHERR', 'M', None, None, 'Cordonnier', 'FK146 FK145 FK147', 'Cordonnier, comme son père Michael, déjà mort. Il épouse Eva à Neuhausen le 24 juillet 1667. Le nom se lit Preüherr dans les deux registres. Sa famille vit dans le district de Hengersberg, sans doute à Lalling.'),
])
unions.extend([
 (960472,6168,None,None,None,'FK146 FK145 FK127'),
 (960473,960473,960472,'24 JUL 1667','Neuhausen, district de Deggendorf, Bavière (Allemagne)','FK146 FK147 FK145'),
])

# Les deux décès et la marraine de Marie Gertrude à Eschwiller.
people.extend([
 (960317, 189, False, 'Pierre', 'MEYER', 'M', None, ('JUL 1789', 'Eschwiller (Bas-Rhin)'), '', 'ESC12 ESC10', 'Fils de Laurent Meyer et de Gertrude Gossé, Pierre a neuf ans selon sa sépulture. La date du décès se lit probablement le 23 juillet.'),
 (960318, 189, False, 'Jeanne', 'MEYER', 'F', None, ('JUL 1789', 'Eschwiller (Bas-Rhin)'), '', 'ESC12 ESC10', 'Le curé la donne pour fille de Laurent Meyer et Gertrude Gossé, âgée de trois ans et six mois. Le jour du décès paraît corrigé en 28 juillet.'),
 (960319, 189, True, 'Christine', 'MEYER', 'F', None, None, '', 'ESC10', 'Le 4 août 1792, Christine est la marraine de Marie Gertrude Meyer. Le curé la dit sœur célibataire de la baptisée. Les parents de Christine ne sont pas répétés dans cet acte.'),
])

# Le remariage nomme le premier mari d’Elisabeth. Aucun lien déduit des seuls homonymes.
people.append((965899,None,False,'Abraham','SCHÖPF','M',None,('27 JAN 1665',UMH),'','SFT212 SFT246','Veuf au mariage de 1655, il est inscrit Schöpff. Son décès précède de cinq jours celui d’Elisabeth Santer. Le décès du 29 janvier est celui de Georg Schöpf.'))
unions.append((964298,965899,5409,'14 JAN 1655',UMH,'SFT212'))

# Tyrol. Un baptême documente le sacrement, sans fournir un jour de naissance.
SEE='See, Tyrol (Autriche)'
GRINS='Grins, Tyrol (Autriche)'
people.extend([
 (965900,2946,False,'Anna','PIRCHER','F',None,None,'','TYS2 TYS3 TYS1','Le 25 septembre 1642 le prêtre nomme Elias et son épouse Maria. L’emplacement réservé à la marraine est resté blanc.'),
 (965901,2946,False,'Christina','PIRCHER','F',None,None,'','TYS4 TYS1','Baptisée le jour de Noël. Comme elle, sa marraine, épouse de Matthäus Zangerle, porte le prénom Christina.'),
 (965902,2946,False,'Matthäus','PIRCHER','M',None,None,'','TYS5 TYS6 TYS1 TYS7 EP2946','À See, son parrain s’appelle lui aussi Matthäus. Le registre ne dit rien du sort du garçon après son baptême. L’identification au charpentier de Weyer reste à prouver.'),
 (965903,2946,False,'Jacob','PIRCHER','M',None,None,'','TYS7 TYS1 TYS99 TYS101','Fils d’Elias et de Maria Zalfin. Le jour du baptême semble être le 10 juillet. Le marié de mai 1692 est un autre Jacob, fils de Christian.'),
 (965904,2946,False,'Andreas','PIRCHER','M',None,None,'','TYS16 TYS19 TYS15 TYS42 TYS43 TYS46 TYS95','Le 7 janvier 1664, le curé de See le dit fils légitime d’Elias et de Maria Zalfin. À Grins, quatre baptêmes entre 1667 et 1675 situent son foyer à Pians.'),
 (965905,2946,True,'Simon','PIRCHER','M',None,None,'','TYS18 TYS20 TYS15 TYS21 TYS22','Le mariage le dit fils légitime d’Elias Pircher. Sa mère n’y est pas nommée. Son rattachement au foyer d’Elias et Maria reste donc proposé. Les baptêmes de ses enfants situent la famille à Glittstein puis à Rauth.'),
 (965906,964301,False,'Maria','SPANER','F',None,None,'','TYS16 TYS17 TYS19 TYS43 TYS108 TYS109 TYS110','Inscrite Spanerin au mariage et à plusieurs baptêmes. Son père Christian est nommé en 1664. Une Maria, fille de Christian, a été baptisée à Grins en septembre 1643. L’identification reste à vérifier.'),
 (965907,964302,False,'Maria','WAIBL','F',None,None,'','TYS18 TYS20 TYS21 TYS22 TYS23','Fille de feu Michael Waibl, du ressort de Kappl. Elle apparaît aussi sous la forme Waiblin à See.'),
 (965908,None,False,'Christian','SPANER','M',None,None,'','TYS16 TYS17 TYS19 TYS108','Père de Maria au mariage de See. Le baptême de septembre 1643 à Grins pourrait concerner cette famille de Pians.'),
 (965909,None,False,'Michael','WAIBL','M',None,('BEF 27 NOV 1664',''),'','TYS18 TYS20','Il est déjà décédé lorsque sa fille Maria épouse Simon Pircher à See.'),
 (965910,964300,False,'Bernardus','PIRCHER','M',None,None,'','TYS21 TYS23','À Glittstein, son parrain Christophorus est meunier. Rien ne permet encore de lui attribuer la sépulture d’un fils sans prénom en 1668.'),
 (965911,964300,False,'Ursula','PIRCHER','F',None,None,'','TYS22 TYS48','Le curé situe ses parents à Rauth et cite la meunière Helena comme marraine.'),
 (965912,964300,False,'Sebastian','PIRCHER','M',None,None,'','TYS24 TYS47 TYS102 TYS103','Georgius le tient sur les fonts. Le marié de 1694 est fils de Simon et de Maria. Le nom de la mère étant peu lisible, le rapprochement avec cet enfant de 1670 reste probable.'),
 (965913,964300,False,'Sabina','PIRCHER','F',None,None,'','TYS25','Baptisée en octobre 1672, probablement le 24. Sa marraine se nomme Maria Zangerlin.'),
 (965914,964300,False,'Martin','PIRCHER','M',None,None,'','TYS26','Le parrain porte le prénom Georgius comme celui de Sebastian cinq ans plus tôt.'),
 (965915,964299,False,'Thomas','PIRCHER','M',None,None,'','TYS42 TYS41 TYS49','Le registre de Grins nomme un autre Thomas de Pians comme parrain.'),
 (965916,964299,False,'Magnus','PIRCHER','M',None,None,'','TYS43 TYS44 TYS41','Son parrain se prénomme Thomas. Le curé indique que tous sont de Pians.'),
 (965917,964299,False,'Andreas','PIRCHER','M',None,None,'','TYS46 TYS94','Prénommé comme son père, il a pour parrain Joannes, de Pians.'),
 (965918,964299,False,'Franciscus','PIRCHER','M',None,None,'','TYS95 TYS94','Fils d’Andreas et Maria Spanerin. Comme en 1673, le parrain se nomme Joannes et vient de Pians.'),
 (965919,None,False,'Matthäus','ZANGERLE','M',None,None,'','TYS31 TYS32 TYS33 TYS12 TYS30 TYS34','Père de quatre enfants avec Christina. Un Matthäus Zangerle meurt à See en 1684. L’acte ne nomme pas son épouse.'),
 (965920,None,False,'Christina','CRISMERIN','F',None,('30 MAY 1675',SEE),'','TYS30 TYS4 TYS33 TYS12','Le curé la nomme comme épouse de Matthäus Zangerle dans le registre des décès. Une Christina, épouse d’un homme de ce nom, avait tenu Christina Pircher sur les fonts en 1643.'),
 (965921,964303,False,'Joannes','ZANGERLE','M',None,None,'','TYS31','Le couple Zangerle et Crismerin figure dès 1637 dans les premières pages du livre de baptêmes.'),
 (965922,964303,False,'Christophorus','ZANGERLE','M',None,None,'','TYS32','Baptisé à See en 1641, dans la même paroisse que les enfants d’Elias.'),
 (965923,964303,False,'Georgius','ZANGERLE','M',None,None,'','TYS33','Baptisé cinq mois après le Noël où une Christina Zangerle apparaît comme marraine chez les Pircher.'),
 (965924,964303,False,'Balthasar','ZANGERLE','M',None,None,'','TYS12','Baptisé le jour de l’Épiphanie, il porte le nom de l’un des Rois mages.'),
 (965925,None,False,'Maria','PFUNDIN','F',None,None,'','TYS47 TYS102 TYS103','La lecture du nom de la mariée de 1694 s’appuie sur les baptêmes de ses enfants Jacobus et Caecilia.'),
 (965926,964305,True,'Jacobus','PIRCHER','M',None,None,'','TYS102 TYS47','Fils de Sebastian Pircher et Maria Pfundin. Le lien du père avec le petit Sebastian baptisé en 1670 reste à confirmer. Le parrain est Jacob Pircher.'),
 (965927,964305,True,'Caecilia','PIRCHER','F',None,None,'','TYS103 TYS47','Veronica Baldaufin est sa marraine. La filiation de l’enfant est explicite, l’identification de son père au baptisé de 1670 reste à confirmer.'),
 (965928,964306,False,'Jacob','PIRCHER','M',None,None,'','TYS99 TYS100 TYS101 TYS15','Au mariage, son nom semble commencer par un B. Les parents, Christian Pircher et Eva Stangerin, sont aussi nommés au baptême de 1666. Il se distingue du Jacob d’Elias et de Maria.'),
 (965929,None,False,'Veronica','BALDAUFIN','F',None,None,'','TYS99 TYS100 TYS103 TYS104','Elle épouse Jacob à See en mai 1692. Une femme de son nom est la marraine de Caecilia Pircher en 1697.'),
 (965930,964307,False,'Sebastian','PIRCHER','M',None,None,'','TYS104','Fils de Jacob et de Veronica. Son parrain porte lui aussi le nom de Sebastian Pircher.'),
 (965931,None,False,'Christian','PIRCHER','M',None,None,'','TYS101 TYS99 TYS28 TYS29','Le baptême puis le mariage de son fils Jacob donnent le prénom du père et le nom de la mère, Eva Stangerin.'),
 (965932,None,False,'Eva','STANGERIN','F',None,None,'','TYS101 TYS99 TYS28 TYS29','On lit aussi Stangerlin. Les mêmes noms parentaux se retrouvent aux mariages de Simon et d’Andreas.'),
 (965933,964306,False,'Simon','PIRCHER','M',None,None,'','TYS28','C’est l’époux d’Anna Stark et le fils de Christian et d’Eva. Un autre Simon, fils d’Elias, épouse Maria Waibl.'),
 (965934,None,False,'Anna','STARK','F',None,None,'','TYS28','Épouse de Simon Pircher. Les parents du marié sont Christian et Eva.'),
 (965935,964306,False,'Andreas','PIRCHER','M',None,None,'','TYS29','Ce fils de Christian et d’Eva est distinct de l’époux de Maria Spaner.'),
])
unions.extend([
 (964299,965904,965906,'7 JAN 1664',SEE,'TYS16 TYS17 TYS19'),
 (964300,965905,965907,'27 NOV 1664',SEE,'TYS18 TYS20'),
 (964301,965908,None,None,None,'TYS16 TYS19'),
 (964302,965909,None,None,None,'TYS18 TYS20'),
 (964303,965919,965920,None,None,'TYS31 TYS32 TYS33 TYS12 TYS30'),
 (964305,965912,965925,'29 APR 1694',SEE,'TYS47 TYS102 TYS103'),
 (964306,965931,965932,None,None,'TYS101 TYS99 TYS28 TYS29'),
 (964307,965928,965929,'20 MAY 1692',SEE,'TYS99 TYS100'),
 (964308,965933,965934,None,None,'TYS28')
])
relations.extend([
 (965902,2946,'Identité possible','Identité possible','TYS5 TYS6 EP2946'),
 (965901,965920,'Marraine possible','Filleule possible','TYS4 TYS30'),
 (965902,965919,'Parrain possible','Filleul possible','TYS5 TYS30'),
 (965903,965919,'Parrain possible','Filleul possible','TYS7 TYS30'),
 (965926,965928,'Parrain possible','Filleul possible','TYS102 TYS99'),
 (965927,965929,'Marraine possible','Filleule possible','TYS103 TYS99'),
 (965930,965912,'Parrain possible','Filleul possible','TYS104 TYS47')
])
see_events={
 965900:('25 SEP 1642',SEE,'TYS2 TYS3'),965901:('25 DEC 1643',SEE,'TYS4'),
 965902:('10 SEP 1645',SEE,'TYS5 TYS6'),965903:('JUL 1648',SEE,'TYS7'),
 965910:('17 AUG 1665',SEE,'TYS21'),965911:('17 OCT 1667',SEE,'TYS22'),
 965912:('30 OCT 1670',SEE,'TYS24'),965913:('OCT 1672',SEE,'TYS25'),965914:('29 OCT 1675',SEE,'TYS26'),
 965915:('18 DEC 1667',GRINS,'TYS42'),965916:('4 SEP 1669',GRINS,'TYS43 TYS44'),
 965917:('29 NOV 1673',GRINS,'TYS46'),965918:('29 JAN 1675',GRINS,'TYS95'),
 965921:('AUG 1637',SEE,'TYS31'),965922:('1641',SEE,'TYS32'),965923:('25 MAY 1644',SEE,'TYS33'),965924:('6 JAN 1647',SEE,'TYS12'),
 965926:('6 JUL 1695',SEE,'TYS102'),965927:('24 OCT 1697',SEE,'TYS103'),
 965928:('17 JUL 1666',SEE,'TYS101'),965930:('12 JAN 1699',SEE,'TYS104')
}

# Deux filiations concurrentes pour Henri et deux mariages possibles de Jean Jacques.
people.extend([
 (965936,None,False,'Marie','FRIEDRICH','F',None,None,'','TYS52 TYS53 TYS54 TYS58 TYS59 TYS82 SBK4', 'Le 20 mai 1674 à Bouquenom, Maria Friedrich, de Siewiller, épouse un Tyrolien dont le nom se lit Vitus Bürger. Le témoin Henri Friedrich porte le même nom qu’elle. Son lien avec lui, l’identité de Vitus avec Veit Bircker et la maternité d’Henri Bircker restent à établir.'),
 (965937,1500,True,'Matheus','BIRCKER','M',None,None,'','TYS76 TYS77 TYS78 TYS56 TYS57','Les relevés de 1684 donnent Matheus ou Mathaeus, fils de Veit ou Veil et d’Agnès. L’arbre OTT-MASSON situe son baptême à Weyer le 13 avril. La commune et le nom de famille d’Agnès sont à vérifier. Il ne faut pas le confondre avec le charpentier adulte à cette époque.'),
 (965938,750,True,'Jean Jacques','BIRCKER','M',None,None,'','TYS83 TYS84 TYS55 TYS85 TYS87 BIR62', 'Le 25 janvier 1729 à Siewiller, Jean Jacques, fils d’Henri Bircker et de Catherine Buchholzer, épouse Marguerite Wagner. Il signe à gauche. Son père laisse une marque en boucle. On cherche encore si Jean Jacques se remarie en 1741 avec Marie Catherine Baumgarten.'),
 (965939,974614,False,'Anne Marguerite','WAGNER','F',None,None,'','TYS84 TYS83 TYS55 BIR62 BIR75 BIR76', 'Fille de Jean Georges Wagner et d’Anne Marie Bleichner. Au mariage du 25 janvier 1729, on croit lire Maria Margaretha Wagnerin. La forme Anne Marguerite, fréquente dans les relevés, reste ici un nom de recherche. Pour trancher, il faudrait confronter le baptême et les actes de ses enfants. Une petite croix figure à la place de sa signature.'),
])
unions.extend([
 (964304,3000,965936,'20 MAY 1674','Bouquenom, Sarre-Union (Bas-Rhin)','TYS52 TYS53 TYS59 SBK4'),
 (964309,965938,965939,'25 JAN 1729','Siewiller (Bas-Rhin)','BIR62 TYS83 TYS84')
])
relations.extend([
 (1500,965936,'Mère possible','Fils possible','TYS54 TYS58 TYS82'),
 (965938,750,'Identité possible','Identité possible','TYS55 TYS83 TYS87 TYS88')
])
see_events[965937]=('1684','Bas-Rhin','TYS76 TYS77')

# L’épouse d’Andreas cite Christian. Le nom de la mère ne vient que des baptêmes.
people.extend([
 (965940,None,False,'Agatha','','F',None,None,'','TYS108 TYS114','Deux baptêmes à Grins mentionnent ce prénom à côté de Christian de Pians. Le nom de naissance de la mère reste à déchiffrer.'),
 (965941,964310,True,'Maria','SPANER','F',None,None,'','TYS108 TYS109 TYS110 TYS113 TYS16','Fille de Christian Spanner et Agatha à Pians. La même marraine paraît en 1646. Cette enfant pourrait devenir l’épouse d’Andreas Pircher vingt ans plus tard.'),
 (965942,964310,True,'Apollonia','SPANER','F',None,None,'','TYS114 TYS108','Fille de Christian et d’Agatha à Pians, elle a pour marraine Maria Spissin. L’identification du père avec celui de l’épouse de 1664 reste proposée.'),
 (965943,964311,True,'Apollonia','SPANER','F',None,None,'','TYS115 TYS118 TYS119','En novembre 1650, la première partie du prénom paraît se lire Apollonia. Le père Christian est dit junior. Le prénom abrégé de la mère semble être Elisabeth, par comparaison avec les baptêmes de 1652 et 1654.'),
])
unions.append((964310,965908,965940,None,None,'TYS108 TYS114'))
relations.append((965941,965906,'Identité possible','Identité possible','TYS108 TYS16 TYS114'))
see_events.update({965941:('SEP 1643',GRINS,'TYS108 TYS109'),965942:('9 FEB 1646',GRINS,'TYS114'),965943:('NOV 1650',GRINS,'TYS115')})

people.extend([
 (965944,None,False,'Christian','SPANER','M',None,None,'','TYS115 TYS118 TYS119 TYS120','Père de Francisca Romana et de Claudia à Pians. Le couple de Christian et Elisabeth est distinct de celui de Christian et Agatha. On ne sait si le père est le même homme.'),
 (965945,None,False,'Elisabeth','','F',None,None,'','TYS118 TYS119 TYS115 TYS120','Le prénom se lit plus facilement en 1652 et 1654 qu’en 1650 et 1658. Nom de famille non établi.'),
 (965946,964311,False,'Francisca Romana','SPANER','F',None,None,'','TYS118','À Pians, le curé nomme pour marraine Maria Spissin.'),
 (965947,964311,False,'Claudia','SPANER','F',None,None,'','TYS119','Le curé donne les mêmes noms de parents et de marraine qu’en février 1652.'),
 (965948,964311,True,'Caspar','SPANER','M',None,None,'','TYS120 TYS115','Le prénom de sa mère est abrégé. Le curé mentionne la localité de Pians.'),
])
unions.append((964311,965944,965945,None,None,'TYS118 TYS119 TYS115 TYS120'))
relations.append((965944,965908,'Identité possible','Identité possible','TYS16 TYS108 TYS115 TYS118'))
see_events.update({965946:('FEB 1652',GRINS,'TYS118'),965947:('DEC 1654',GRINS,'TYS119'),965948:('JAN 1658',GRINS,'TYS120')})

# Téterchen. Les dates de baptême restent séparées des dates de naissance.
TET='Téterchen'
people.extend([
    (969700,1537,False,'Anne','CRAUSER','F',None,None,'','AMW190 TE11','Le curé donne les prénoms des jumelles dans cet ordre, Anne puis Jeanne. Les parents sont André Crauser et Madeleine Bonnel.'),
    (969701,1537,False,'Jeanne','CRAUSER','F',None,None,'','AMW190 TE11','La seconde des jumelles citées au baptême du 27 octobre 1702 à Téterchen. L’ordre de naissance est inconnu.'),
    (969702,1537,False,'Suzanne','CRAUSER','F',None,None,'','AMW191 TE11','Son baptême du 21 mars 1704 donne à nouveau André Crauser et Madeleine Bonnel comme parents.'),
    (969703,1537,False,'Simon','CRAUSER','M',None,None,'','AMW192 TE8','Baptisé le 10 décembre 1705. Un Simon Crauser, maître tailleur d’habits et échevin d’église, meurt le 5 avril 1755. Le décès ne cite pas les parents et lui donne un âge approximatif.'),
    (969704,769,True,'Marie','SCHNEIDER','F',None,None,'','AMW168 AMW169 AMW175 TE1','Le 1ᵉʳ juin 1715, l’acte donne Pierre Schneider et Marie Eblinger ou Eblenger. Le prénom Anne manque. Le rapprochement avec la famille de Marguerite reste probable.'),
    (969705,769,True,'Étienne','SCHNEIDER','M',None,None,'Laboureur','TE9 AMW219 AMW169 TE1 AMW173 AMW174','Stephanus au baptême de 1719. L’acte nomme Pierre Schneider et Anne Marie. Le rapprochement avec Étienne, époux d’Anne Welter, s’appuie sur le parrainage de 1745 et sur le relevé d’Annie Korzen.'),
    (969706,None,False,'Anne','WELTER','F',None,None,'','TE1 AMW173','Mère de Simon Schneider. Son fils naît et reçoit le baptême le lendemain des noces de Simon Leidinger et de Marguerite Schneider.'),
    (969707,969412,False,'Simon','SCHNEIDER','M',('10 FEB 1745',TET),None,'','TE1 AMW174','Le curé inscrit son baptême juste sous le mariage de son parrain Simon Leidinger. Pour la marraine, on lit vraisemblablement Barbe Eblinger.'),
    (969708,769,True,'François','SCHNEIDER','M',None,None,'Manœuvre','TE4 AMW176 AMW209','À Falck, en 1787, François est expressément l’oncle maternel de Pierre Leidinger. Le relevé d’Annie Korzen propose 1732 et 1790 pour sa naissance et son décès. Reste à vérifier le couple de parents et le parrain de 1750.'),
 (969709, 768, False, 'Suzanne', 'LEIDINGER', 'F', ('1720', 'Téterchen'), None, '', 'TE46 AMW185 AMW186 AMW187 AMW188', 'Baptisée à Téterchen le 21 février 1720, fille de Pierre et d’Élisabeth Crauser. Son parrain est Jean Girlinger, sa marraine Suzanne Crauser. Elle est très probablement la mère de Simon Bettinger, baptisé en novembre 1741, dont Simon Leidinger est le parrain.'),
    (969710,None,False,'Nicolas','BETTINGER','M',None,None,'','AMW185 AMW186','Le baptême de Simon le nomme avec Suzanne Leidinger. Le mariage proposé au 31 janvier 1741 reste à vérifier.'),
    (969711,969413,False,'Simon','BETTINGER','M',None,None,'','AMW185 AMW189','Baptisé en novembre 1741. Le jour pourrait être le 23, mais une marque recouvre le chiffre. Le parrain Simon Leidinger signe l’acte.'),
    (969712,1539,False,'Jean','EBLINGER','M',None,('BEF 27 JAN 1750',''),'','TE5 AMW193 AMW203 AMW170','Le registre donne expressément Jean Adam Eblinger et Barbe Mayer comme père et mère du marié. La parenté avec Anne Marie reste hypothétique.'),
    (969713,None,False,'Anne Marie','VERSIO','F',None,None,'','TE5 AMW193 AMW170 AMW216 AMW215','Épouse de Jean Eblinger, puis mère de Jacques dans le même registre. Le nom paraît écrit Verseaux ou Verteaux en 1717, puis Versio en 1750 et 1754.'),
    (969714,969414,False,'Jacques','EBLINGER','M',None,None,'','AMW193 TE5 AMW214','L’acte de baptême porte la mention de la Nativité. Le jour chiffré ressemble à un 15. Seul le mois est retenu. Sa marraine, Anne Marie Eblinger, appose sa marque au bas de l’acte.'),
    (969715,384,True,'Anne','LEIDINGER','F',None,None,'','AMW182 AMW172','Annie Korzen indique le 6 décembre 1746 et attribue cette enfant au couple de 1745. Baptême et filiation à vérifier.'),
    (969716,384,True,'Jean Pierre','LEIDINGER','M',None,None,'','AMW183 AMW172','Selon Annie Korzen, il aurait vécu du 17 au 28 août 1748. Ces dates restent à contrôler. À distinguer de Pierre, baptisé en 1750.'),
    (969717,384,True,'François','LEIDINGER','M',None,None,'','AMW184 AMW172','Le relevé d’Annie Korzen propose le 24 mars 1752 pour sa naissance à Téterchen. La filiation reste à vérifier au registre.'),
    (969718,769,True,'Mathieu','SCHNEIDER','M',None,None,'','AMW177 AMW172 AMW178 AMW179','Dans le relevé d’Annie Korzen, Mathieu et Marguerite portent la même date du 7 mars 1725. Le registre lacunaire ne permet pas de confirmer une naissance gémellaire.'),
])
unions.extend([
    (969412,969705,969706,None,None,'TE1 AMW173'),
    (969413,969710,969709,None,None,'AMW185 AMW186'),
    (969414,969712,969713,'21 JAN 1717',TET,'TE5 AMW193'),
])
relations.extend([
    (969707,768,'Parrain','Filleul','TE1'),
    (969711,768,'Parrain','Filleul','AMW185'),
    (969714,1539,'Marraine possible','Filleul possible','AMW193 AMW203'),
])
teterchen_events={
    969700:[('BAPM','27 OCT 1702',TET,['AMW190'])],969701:[('BAPM','27 OCT 1702',TET,['AMW190'])],
    969702:[('BAPM','21 MAR 1704',TET,['AMW191'])],969703:[('BAPM','10 DEC 1705',TET,['AMW192'])],
    969704:[('BAPM','1 JUN 1715',TET,['AMW168'])],969705:[('BAPM','24 OCT 1719',TET,['AMW169'])],
    969707:[('BAPM','10 FEB 1745',TET,['TE1'])],969711:[('BAPM','NOV 1741',TET,['AMW185'])],
    969714:[('BAPM','DEC 1717',TET,['AMW193'])],
}
people.extend([
    (969719,969414,False,'Barbe','EBLINGER','F',None,None,'','AMW170 TE2 AMW216','Lorsqu’elle épouse Jean Houver, elle est dite fille de feu Jean Eblinger et d’Anne Marie Versio. Les fiançailles ont eu lieu le 25 janvier 1750, deux jours avant la cérémonie.'),
    (969720,969414,False,'Anne Marguerite','EBLINGER','F',None,None,'','AMW216 AMW170 TE2','Fille majeure d’Anne Marie Versio, veuve de Jean Eblinger. Elle fait sa marque comme marraine de la fille de Barbe en juin 1754.'),
    (969721,None,False,'Jean','HOUVER','M',None,None,'Manœuvre','AMW170 TE2 AMW216','Le curé donne au marié le prénom de son père défunt. L’orthographe du nom varie. Le baptême de sa fille en 1754 précise le métier de Jean.'),
    (969722,969415,False,'Anne Marguerite','HOUVER','F',('21 JUN 1754',TET),None,'','AMW216 AMW170','Née à vingt heures et demie et baptisée le lendemain. Sa marraine porte le même prénom.'),
    (969723,969412,False,'Catherine','SCHNEIDER','F',('25 NOV 1754',TET),None,'','TE9 TE1','Baptisée le jour de sa naissance. Le père est laboureur, la mère appelée Anne Velter et le parrain Christophe Velter est de Rémering.'),
    (969724,969412,False,'Anne','SCHNEIDER','F',None,('8 FEB 1755',TET),'','AMW219 TE1','Morte à trois ans, fille d’Étienne Schneider et d’Anne Welter.'),
])
unions.append((969415,969721,969719,'27 JAN 1750',TET,'AMW170 TE2 AMW216'))
relations.append((969722,969720,'Marraine','Filleule','AMW216'))
teterchen_events.update({969722:[('BAPM','22 JUN 1754',TET,['AMW216'])],969723:[('BAPM','25 NOV 1754',TET,['TE9'])]})
kinzig.order[969412]=[969707,969724,969723]

# Les fiches de Völklingen recoupent les fratries Kurtz, Lützenburger et Rupprecht.
import voelklingen
people.extend(voelklingen.people)
unions.extend(voelklingen.unions)
relations.extend(voelklingen.relations)

# Holling et Ottonville. Le mariage et les décès ont leurs preuves propres.
# Les parents proposés par les arbres restent à vérifier à chaque génération.
HOL='Holling (Moselle)'
OTT='Ottonville (Moselle)'
people.extend([
    (969725,1536,True,'André','LEIDINGER','M',None,('16 OCT 1745',HOL),'','HEL12 AMW195 TE10 HEL10 HEL11','Le curé de Holling consigne son décès puis celui de sa femme Suzanne onze jours plus tard. Monique Miniconi en fait un fils d’Albert et de Catherine. Le parrain de 1718 porte son nom et vient du même village. Les deux rapprochements restent à vérifier.'),
    (969726,None,False,'Suzanne','BARÉ','F',('ABT 1695',''),('27 OCT 1745',HOL),'','HEL12 HEL11','Susanne Baré dans le registre. Le curé la dit épouse d’André Leidinger, âgée d’environ cinquante ans. Il précise qu’elle repose à côté de son époux. L’année de naissance est déduite de cet âge.'),
    (969727,3078,True,'Philippe','EBLINGER','M',('ABT 1665',''),None,'','HEL13 HEL14 HEL1 HEL17','Frère possible de Jean Adam et d’Anne Barbe. La date de mariage donnée par Hubert Betting correspond aussi à celle qu’il attribue au décès de Georges.'),
    (969728,None,False,'Anne Françoise','WEISS','F',('ABT 1670',''),None,'','HEL14 HEL13 HEL16','Antoine Weiss et Suzanne Guir sont les parents proposés par Hubert Betting. Le mariage avec Philippe reste à lire à Ottonville.'),
    (969729,969421,True,'Nicolas','EBLINGER','M',('2 NOV 1695',OTT),('5 OCT 1762',OTT),'','HEL16 HEL13 HEL14','D’après Hubert Betting, il se marie à Denting et revient à Ottonville en fin de vie. Ses deux actes à Ottonville restent à vérifier.'),
    (969730,None,False,'Catherine','VEBER','F',('1703',''),None,'','HEL16','Épouse proposée de Nicolas. Son année de naissance figure sur la fiche du mari.'),
    (969731,969422,True,'Marguerite','EBLINGER','F',('1737',''),('1775',''),'','HEL16','La fiche de Nicolas lui attribue une fille, Marguerite. Les deux années proviennent de cet arbre.'),
    (969732,3078,True,'Anne Barbe','EBLINGER','F',('ABT 1668',OTT),('9 JUL 1739',OTT),'','HEL15 HEL1 HEL2 HEL17','Sœur proposée de Philippe et Jean Adam. Le décès à Ottonville est à rechercher dans les registres de 1739.'),
    (969733,None,False,'Nicolas','DORR','M',('ABT 1664',''),('1738',''),'','HEL15','Époux proposé d’Anne Barbe Eblinger. Le mariage est estimé vers 1689 dans l’arbre.'),
    (969734,969423,True,'Suzanne Catherine','DORR','F',('ABT 1696',''),('1721',''),'','HEL15','Aînée des deux filles attribuées à Nicolas et Anne Barbe par Hubert Betting.'),
    (969735,969423,True,'Anne Barbe','DORR','F',('ABT 1698',''),('1774',''),'','HEL15','Elle porte les prénoms de sa mère présumée, Anne Barbe Eblinger. Les années viennent de la même fiche.')
])
unions.extend([
    (969420,969725,969726,None,None,'HEL12'),
    (969421,969727,969728,'29 JAN 1693',OTT,'HEL13 HEL14 HEL17'),
    (969422,969729,969730,'5 AUG 1727','Denting (Moselle)','HEL16'),
    (969423,969733,969732,'ABT 1689',None,'HEL15')
])
relations.append((940013,969725,'Parrain possible','Filleule possible','TE10 HEL12 AMW195'))

# Téterchen, Hargarten et Brettnach : les Berviller, les Borr, les Meyer et les Sackstetter, lus en décembre 2026.
people.extend([
 (960480, 779, False, 'Pierre', 'BERVILLER', 'M', ('1718', 'Hargarten-aux-Mines'), None, '', 'HAR20 HAR32', 'Baptisé le 20 novembre 1718. Son parrain est Pierre Meyer, très probablement le frère de sa mère. En juillet 1737, il est parrain à son tour.'),
 (960481, 779, False, 'Catherine', 'BERVILLER', 'F', ('1723', 'Hargarten-aux-Mines'), None, '', 'HAR21', 'Baptisée le 2 juin 1723. Son parrain, Mathias Ritter, et sa marraine, Catherine Schmitt, viennent de Téterchen.'),
 (960482, 779, False, 'Jacques', 'BERVILLER', 'M', ('1725', 'Hargarten-aux-Mines'), None, '', 'HAR22', 'Baptisé le 24 octobre 1725. Une tache couvre le mois, qui reste probable. Son parrain est Jacob Schütz, le mari de Catherine Meyer.'),
 (960483, 779, False, 'Anne Marie Madeleine', 'BERVILLER', 'F', ('1728', 'Hargarten-aux-Mines'), None, '', 'HAR23', 'Baptisée le 21 mars 1728. Son parrain est Mathias Meyer.'),
 (960484, 779, False, 'Henri', 'BERVILLER', 'M', ('1730', 'Hargarten-aux-Mines'), None, '', 'HAR24 HAR31', 'Baptisé le 8 septembre 1730. En juin 1765, il est parrain à Hargarten et il signe.'),
 (960485, 779, False, 'Enfant sans prénom', 'BERVILLER', 'F', ('15 FEB 1734', 'Hargarten-aux-Mines'), None, '', 'HAR25', 'Née et baptisée le même jour. Le curé oublie d’écrire son prénom, comme en 1721 pour une autre fille du couple.'),
 (960486, 779, False, 'Jean', 'BERVILLER', 'M', ('5 JUN 1736', 'Hargarten-aux-Mines'), None, '', 'HAR26', 'Né et baptisé le même jour.'),
 (960487, 779, False, 'Jean Léopold', 'BERVILLER', 'M', ('1 JUL 1738', 'Hargarten-aux-Mines'), None, '', 'HAR14 HAR12', 'Baptisé le lendemain de sa naissance. Son père est alors maire du village. Son parrain est le frère du curé de Dalem, sa marraine la sœur du curé de Hargarten. Avec Anne Madeleine Cognard, il a un fils, Paquin, né le 7 novembre 1765. Il signe « leopold berwiller ».'),
 (960488, 1558, False, 'Barbe', 'BERVILLER', 'F', ('1694', 'Téterchen'), None, '', 'TE39 TE42', 'Baptisée le 24 mai 1694. Elle épouse Christophe Adam à Téterchen le 19 mai 1722. Son père trace sa marque au bas de l’acte.'),
 (960489, 1558, False, 'Marguerite', 'BERVILLER', 'F', ('1696', 'Téterchen'), None, '', 'TE40 TE42', 'Baptisée à la fin de mars 1696. Elle épouse Jacques Becker à Téterchen en février 1724.'),
 (960490, None, False, 'Barbe', 'BOUGION', 'F', None, ('AFT 31 MAR 1748', ''), '', 'TE57 TE43 TE45', 'Seconde femme de Jean Berviller. Les curés écrivent aussi Bucher et Boujenon. En mars 1748, elle témoigne pour son fils Nicolas et trace une croix.'),
 (960491, 960104, False, 'Jean Christophe', 'BERVILLER', 'M', ('1706', 'Téterchen'), None, '', 'TE57', 'Baptisé le 18 avril 1706.'),
 (960492, 960104, False, 'Nicolas', 'BERVILLER', 'M', ('1708', 'Téterchen'), None, '', 'TE58', 'Baptisé le 18 mars 1708.'),
 (960493, 960104, False, 'Marie', 'BERVILLER', 'F', ('1712', 'Téterchen'), None, '', 'TE55', 'Baptisée le 6 décembre 1712.'),
 (960494, 960104, False, 'Anne Catherine', 'BERVILLER', 'F', ('1714', 'Téterchen'), None, '', 'TE59', 'Baptisée le 22 mai 1714. Son parrain, Nicolas Liff, et sa marraine, Anne Catherine Liff, portent le nom de la première femme de son père.'),
 (960495, 960104, False, 'Jeannette', 'BERVILLER', 'F', ('1719', 'Téterchen'), None, '', 'TE60', 'Baptisée le 30 novembre 1719.'),
 (960496, 960104, False, 'Joseph', 'BERVILLER', 'M', ('1721', 'Téterchen'), None, '', 'TE61', 'Baptisé le 12 mars 1721.'),
 (960497, 960104, False, 'Jean Nicolas', 'BERVILLER', 'M', ('1723', 'Téterchen'), None, 'Tailleur d’habits et soldat', 'TE43 TE44 TE45', 'Baptisé le 10 mars 1723. Le curé écrit « antohny meyer » pour son père. En mars 1748, Nicolas est soldat au « Regiment de Lamarque ». Il demande son acte de baptême, mais le nouveau curé ne le trouve pas. Son parrain, sa mère et deux échevins d’église viennent alors témoigner.'),
 (960498, 3116, False, 'Jean Pierre', 'BERVILLER', 'M', ('1657', 'Brettnach'), ('18 JUL 1739', 'Brettnach'), '', 'VAU5 VAU1 VAU2 VAU6', 'Très probablement l’enfant baptisé en mars 1657, sans nom de famille dans le registre recopié. En 1698 et en 1699, il trace une croix au bas des actes de décès de ses parents. À sa mort, le curé le dit presque octogénaire.'),
 (960499, 3116, False, 'Jacques', 'BERVILLER', 'M', ('1667', 'Brettnach'), None, '', 'VAU4 TE38', 'Baptisé le 26 juillet 1667. C’est très probablement le parrain de son neveu Jacques en 1689, « de Bretnach ».'),
 (960500, 3116, True, 'Matthieu', 'BERVILLER', 'M', ('1668', 'Brettnach'), None, '', 'VAU4', 'Baptisé le 6 septembre 1668. Le curé nomme ses parents « Nicolaij altmeyer » et Anna Catharina. C’est sans doute le même couple.'),
 (960501, 3116, True, 'Claude', 'BERVILLER', 'M', None, ('9 MAR 1720', 'Brettnach'), '', 'VAU1 VAU7', 'Il trace sa marque au bas de l’acte de décès de Nicolas en 1698, à côté des deux fils. L’acte ne dit pas clairement s’il en est un aussi.'),
 (960502, 778, False, 'Philippe', 'BORR', 'M', ('1701', 'Téterchen'), None, '', 'TE50', 'Baptisé en 1701, entre le 24 mars et le 17 juillet.'),
 (960503, 778, False, 'Jean', 'BORR', 'M', ('1702', 'Téterchen'), None, '', 'TE51', 'Baptisé le 28 juin 1702. Son parrain, Jean Muller, vient de Boulay.'),
 (960504, 778, False, 'Pierre', 'BORR', 'M', ('1704', 'Téterchen'), None, '', 'TE52', 'Baptisé le 3 juin 1704. Il est probablement mort enfant, car un autre Pierre est baptisé en 1715.'),
 (960505, 778, False, 'Jacques', 'BORR', 'M', ('1706', 'Téterchen'), None, 'Laboureur', 'HAR27 TE53 TE47 HAR14', 'Il épouse Anne Marie Sackstetter à Hargarten le 23 juillet 1736. L’acte nomme ses parents. Son baptême est probablement celui du 7 septembre 1706 : la mère est Anne Theobald, mais le curé écrit « Nicolao muller » pour le père.'),
 (960506, 778, False, 'Suzanne', 'BORR', 'F', ('1708', 'Téterchen'), None, '', 'TE54', 'Baptisée le 28 octobre 1708.'),
 (960507, 778, False, 'Anne Françoise', 'BORR', 'F', ('1712', 'Téterchen'), None, '', 'TE55', 'Baptisée le 12 juin 1712. Son parrain, Christophe Theobald, vient de Berviller.'),
 (960508, None, False, 'David', 'LAUTERHAUSER', 'M', None, ('ABT 1699', 'Téterchen'), '', 'TE41 TE40 TE49', 'Premier mari d’Anne Theobald. Il est enterré à Téterchen en 1698 ou 1699.'),
 (960509, 960105, False, 'Barbe', 'LAUTERHAUSER', 'F', ('1696', 'Téterchen'), None, '', 'TE40 TE49', 'Baptisée le 10 avril 1696. Elle épouse Antoine Meyer à Téterchen le 12 novembre 1720 et signe son nom.'),
 (960510, 960105, False, 'Élisabeth', 'LAUTERHAUSER', 'F', ('1698', 'Téterchen'), None, '', 'TE56', 'Baptisée le 7 juin 1698.'),
 (960511, 1559, False, 'Christian', 'MEYER', 'M', ('1692', 'Hargarten-aux-Mines'), None, '', 'HAR18 TE48', 'Baptisé le 19 janvier 1692. Il épouse Suzanne Meyer à Téterchen le 9 novembre 1717. L’acte nomme ses parents, déjà morts, et son oncle Christian Schmitt.'),
 (960512, 1559, False, 'Pierre', 'MEYER', 'M', ('1696', 'Hargarten-aux-Mines'), None, 'Échevin d’église', 'HAR19 HAR20 HAR14', 'Baptisé le 25 mai 1696. En 1718, il est le parrain de Pierre Berviller et signe « Petter Meijer ». Sa femme s’appelle Jeanne Gille.'),
 (960513, 3119, False, 'Christian', 'SCHMITT', 'M', None, None, '', 'HAR15 HAR10 TE48', 'Frère d’Élisabeth Schmitt. Il épouse Anne Barbe Robert le 19 janvier 1693. Il est le premier témoin du mariage d’Élisabeth Meyer en juin 1717, puis de celui de Christian Meyer en novembre, où le curé le dit oncle.'),
 (960514, 3119, False, 'Pierre', 'SCHMITT', 'M', None, None, '', 'HAR15 HAR19', 'Il épouse Suzanne Bernard le 7 octobre 1690. Il est très probablement le parrain de Pierre Meyer en 1696.'),
 (960515, None, False, 'Susanne', 'JAGER', 'F', None, None, '', 'HAR15', 'De Guerting. Seconde femme de Nicolas Meyer.'),
 (960516, 1542, False, 'Anne', 'SACKSTETTER', 'F', ('1677', 'Falck'), None, '', 'FK151 FK154', 'Baptisée le 28 janvier 1677. Elle épouse Henri Schlitter, de Ham, vers la Chandeleur de 1696.'),
 (960517, 1542, False, 'Jean Jacques', 'SACKSTETTER', 'M', ('1679', 'Falck'), ('31 JAN 1722', 'Hargarten-aux-Mines'), '', 'FK150 HAR28 HAR29', 'Baptisé le 8 octobre 1679. Il vit à Hargarten avec Susanne Arl. Il y meurt à 42 ans.'),
 (960518, 1542, False, 'Mathias', 'SACKSTETTER', 'M', ('1686', 'Falck'), None, '', 'FK151 HAR29', 'Baptisé le 7 novembre 1686. En 1731, il est témoin au mariage de sa nièce Élisabeth à Hargarten. Sa marque est une croix dans un cercle.'),
 (960519, 1542, False, 'Jean Gaspard', 'SACKSTETTER', 'M', ('1690', 'Falck'), ('BEF 5 JUN 1755', ''), '', 'FK102 FK115', 'Baptisé le 17 avril 1690. Il est le mari de Lucie Brandt, morte veuve en 1755.'),
 (960520, 1542, False, 'Nicolas', 'SACKSTETTER', 'M', ('1695', 'Falck'), None, '', 'FK152', 'Baptisé le 3 avril 1695.'),
 (960521, 1542, False, 'Bernard', 'SACKSTETTER', 'M', ('1697', 'Falck'), None, '', 'FK153', 'Baptisé le 6 décembre 1697.'),
 (960522, 1542, False, 'Élisabeth', 'SACKSTETTER', 'F', None, None, '', 'FK151', 'Baptisée à Falck un 29 septembre, dans les années 1680. Le dernier chiffre de l’année est illisible.'),
 (960523, None, False, 'Susanne', 'ARL', 'F', None, None, '', 'HAR29 HAR27', 'Femme de Jean Jacques Sackstetter. Ils vivent à Hargarten.'),
 (960524, 960107, False, 'Élisabeth', 'SACKSTETTER', 'F', ('1710', 'Hargarten-aux-Mines'), None, '', 'HAR33 HAR29', 'Baptisée le 2 octobre 1710. Elle épouse Michel Haas le 30 octobre 1731. Ses oncles Mathias et François assistent au mariage.'),
 (960525, 960107, False, 'Anne Marie', 'SACKSTETTER', 'F', ('1718', 'Hargarten-aux-Mines'), None, '', 'HAR20 HAR27 HAR14', 'Baptisée le 13 février 1718. Elle épouse Jacques Borr le 23 juillet 1736.'),
 (960526, None, False, 'Joannes', 'PAMER', 'M', None, None, 'Paysan', 'FK149', 'Troisième mari d’Ursula Stich. Il est veuf et vit à Aichen, dans la paroisse de Waltendorf.'),
])
unions.extend([
 (960104, 3116, 960490, 'BEF 18 APR 1706', '', 'TE57 TE43 TE45'),
 (960105, 960508, 1557, 'BEF 10 APR 1696', '', 'TE40 TE41 TE49'),
 (960106, 3118, 960515, '14 SEP 1697', 'Hargarten-aux-Mines', 'HAR15'),
 (960107, 960517, 960523, 'BEF 1710', '', 'HAR33 HAR29'),
 (960108, 960505, 960525, '23 JUL 1736', 'Hargarten-aux-Mines', 'HAR27'),
 (960109, 960526, 12337, '18 FEB 1635', 'Mariaposching, Bavière (Allemagne)', 'FK149'),
])

# Göttelborn, Illingen et Limbach. Les liens reposent sur des relevés.
people.extend([
    (974001, None, False, 'Johannetta', 'HERMANN', 'F', ('1726', 'Niedersalbach (Sarre)'), None, '', 'LIMB130 LIMB141', 'L’index la donne comme seconde épouse du Peter Heck né en 1725 à Nunkirchen. Le mariage est situé en 1754.'),
    (974002, 83, True, 'Johann', 'HECK', 'M', ('1787', 'Limbach (Sarre)'), None, '', 'LIMB129 HVS8 HVS3', 'Frère possible d’Eva, né en 1787. Chercher son baptême autour du 24 mai. L’index ne donne pas les parents.'),
    (974003, 83, True, 'Michael', 'HECK', 'M', ('1789', 'Limbach (Sarre)'), None, '', 'LIMB130 HVS8 HVS3', 'Frère possible d’Eva, né en 1789. Chercher son baptême autour du 2 juin. Plusieurs Michael figurent dans l’index.'),
    (974004, 41, True, 'Katharina', 'LANGENFELD', 'F', ('18 OCT 1820', 'Limbach (Sarre)'), ('7 MAR 1857', 'Holz (Sarre)'), '', 'YIL1 YIL4 LIMB234 LIMB352', 'Sœur possible de Maria. Le livre d’Illingen la donne pour fille de Peter et Eva. Distinguer sa tante possible de Rappweiler, née en 1811 et morte à Limbach en 1858.'),
    (974005, 41, True, 'Anna Maria', 'LANGENFELD', 'F', ('9 MAR 1830', 'Limbach (Sarre)'), None, '', 'YIL1 YIL5 YIL6 LIMB234 LIMB123', 'Sœur possible de Maria. Au mariage H/10/1855, la note du relevé cite Langfeld. Distinguer Anna Maria née en 1833 et mariée à Christian Scheidhauer en 1850.'),
    (974006, None, False, 'Peter', 'SCHWINDLING', 'M', ('29 JAN 1816', 'Kaisen, Uchtelfangen (Sarre)'), None, '', 'YIL22 LIMB352', 'Époux de Katharina en septembre 1838. Aucun lien déduit avec Margarethe Schwindling.'),
    (974007, None, False, 'Martin', 'BREYER', 'M', ('ABT 1774', 'Spiesen (Sarre)'), ('21 JAN 1848', 'Holz (Sarre)'), '', 'YIL16 YIL15 DSB6', 'Aussi appelé Dreyer. Père proposé d’Elisabeth Breier. Aucun rattachement de Nikolaus Breyer à ce couple.'),
    (974008, None, False, 'Johannette', 'SIEBER', 'F', ('1773', 'Spiesen (Sarre)'), ('26 FEB 1815', 'Saint-Ingbert (Sarre)'), '', 'YIL17 YIL15 DSB6', 'La date de décès rejoint celle donnée pour Johanetta Sieffert ou Seiffert. Vérifier la graphie au décès de sa fille présumée, Illingen T/119/1867.'),
    (974009, 974103, True, 'Elisabeth', 'BREIER', 'F', ('10 FEB 1797', 'Schiffweiler (Sarre)'), ('3 AUG 1867', 'Göttelborn (Sarre)'), '', 'YIL15 YIL16 YIL17', 'Le livre cite la naissance d’après le mariage de 1824 et les parents d’après le décès de 1867. Les dates donnent 70 ans au décès, contre 73 dans la note.'),
    (974010, None, False, 'Ludwig', 'HACKENSPIEL', 'M', ('12 DEC 1797', 'Saint-Jean, Sarrebruck (Sarre)'), ('27 DEC 1873', 'Göttelborn (Sarre)'), '', 'YIL18 YIL15', 'Les dates du relevé donnent 76 ans au décès, la fiche rapporte aussi 79 ans.'),
    (974011, 974104, True, 'Joseph', 'HACKENSPIEL', 'M', ('1 FEB 1830', 'Holz (Sarre)'), None, 'Mineur', 'YIL19 YIL6 LIMB123 YIL15', 'Hackspiel dans la note du mariage H/10/1855. Les dates donnent 25 ans ce jour-là, contre 24 dans le relevé.'),
    (974012, 974105, True, 'Elisabeth', 'HACKENSPIEL', 'F', ('16 FEB 1857', 'Göttelborn (Sarre)'), None, '', 'YIL6 YIL12', 'Naissance donnée sous le n° 42 de 1857 à Illingen. Épouse de Matthias Herrmann en 1880 puis de Karl Nied en 1885. Belle-mère d’Anna Maria Nied.'),
    (974013, 974105, True, 'Margaretha', 'HACKENSPIEL', 'F', ('1 FEB 1860', 'Göttelborn (Sarre)'), ('1936', 'Sarrebruck (Sarre)'), '', 'YIL6 YIL13 YIL8', 'Illingen G/34/1860 et Sarrebruck T/1531/1936 selon le relevé. Elle épouse Anton. Sa sœur Maria épouse Martin, frère d’Anton.'),
    (974014, 974105, True, 'Maria', 'HACKENSPIEL', 'F', ('3 SEP 1863', 'Göttelborn (Sarre)'), None, '', 'YIL6 YIL14 YIL9', 'Naissance donnée sous le n° 222 de 1863 à Illingen. Le relevé la distingue de Margaretha et d’Elisabeth.'),
    (974015, None, False, 'Peter', 'BREIER', 'M', None, None, 'Maître bûcheron', 'YIL7 YIL25', 'Père d’Anton et de Martin selon le foyer 1440. Dates inconnues. Son nom ne démontre aucun lien avec les Breyer.'),
    (974016, None, False, 'Margarethe', 'SCHWINDLING', 'F', None, None, '', 'YIL7 YIL26', 'Mère d’Anton et de Martin selon le foyer 1440. Aucun lien établi avec Peter Schwindling de Kaisen.'),
    (974017, 974106, True, 'Anton', 'BREIER', 'M', ('24 APR 1857', 'Holz (Sarre)'), None, 'Journalier', 'YIL7 YIL8 YIL23', 'Le relevé donne un mariage à Illingen le 28 octobre 1881. Le couple a deux fils prénommés Joseph.'),
    (974018, 974106, True, 'Martin', 'BREIER', 'M', ('12 MAY 1862', 'Neuhaus'), None, 'Journalier', 'YIL7 YIL9 YIL24', 'Époux de Maria Hackenspiel. Distinguer le Martin Breyer mort en 1848 à Holz.'),
    (974019, None, False, 'Karl', 'NIED', 'M', ('30 APR 1843', 'Weitersborn'), ('11 AUG 1898', 'Landsweiler, Schiffweiler (Sarre)'), '', 'YIL20 YIL10', 'Père d’Anna Maria. Il se remarie avec Elisabeth Hackenspiel en 1885.'),
    (974020, None, False, 'Katharina', 'BRABENDER', 'F', None, ('10 NOV 1884', 'Landsweiler, Schiffweiler (Sarre)'), '', 'YIL21 YIL10', 'Mère d’Anna Maria selon le relevé. Elle meurt avant le remariage de Karl avec Elisabeth Hackenspiel.'),
    (974021, 974109, True, 'Anna Maria', 'NIED', 'F', ('1 JAN 1880', 'Landsweiler, Schiffweiler (Sarre)'), None, '', 'YIL10 YIL20 YIL21', 'Sa mère est Katharina Brabender. Son père épouse Elisabeth Hackenspiel en 1885. Anna Maria épouse un neveu de cette dernière en 1903.'),
    (974022, 974107, True, 'Joseph', 'BREIER', 'M', ('14 AUG 1882', 'Göttelborn (Sarre)'), ('BEF 5 NOV 1924', ''), 'Mineur', 'YIL8 YIL11', 'Le relevé donne Göttelborn sans autre précision. Le Joseph qui épouse Anna Maria Nied en 1903 est celui de 1882. Il est déjà mort lors du remariage de son épouse le 5 novembre 1924.'),
    (974023, 974107, True, 'Anna Maria', 'BREIER', 'F', ('27 MAY 1885', 'Göttelborn (Sarre)'), None, '', 'YIL8', 'Le relevé précise Hackenspielhaus à Göttelborn.'),
    (974024, 974107, True, 'Margarethe', 'BREIER', 'F', ('6 APR 1887', 'Göttelborn (Sarre)'), None, '', 'YIL8', 'Le relevé précise Hackenspielhaus à Göttelborn.'),
    (974025, 974107, True, 'Joseph', 'BREIER', 'M', ('29 MAY 1891', 'Göttelborn (Sarre)'), None, '', 'YIL8', 'Le relevé précise Hackenspielhaus à Göttelborn. Sa date le distingue de son frère du même prénom, né en 1882.'),
    (974026, 974107, True, 'Katharina', 'BREIER', 'F', ('12 JUL 1894', 'Göttelborn (Sarre)'), None, '', 'YIL8', 'Le relevé précise Hackenspielhaus à Göttelborn.'),
    (974027, 974108, True, 'Maria', 'BREIER', 'F', ('6 JUL 1890', 'Göttelborn (Sarre)'), None, '', 'YIL9', 'Le relevé précise Hackenspielhaus à Göttelborn.'),
    (974028, 974108, True, 'Elisabeth', 'BREIER', 'F', ('23 OCT 1892', 'Göttelborn (Sarre)'), None, '', 'YIL9', 'Le relevé donne Göttelborn sans autre précision.'),
])
unions.extend([
    (974101, 332, 974001, '1754', '', 'LIMB130 LIMB141'),
    (974102, 974006, 974004, '7 SEP 1838', 'Heusweiler (Sarre)', 'YIL4 YIL22 LIMB352'),
    (974103, 974007, 974008, '', '', 'YIL16 YIL17 YIL15'),
    (974104, 974010, 974009, '1 FEB 1824', 'Sellerbach (Sarre)', 'YIL15 YIL18'),
    (974105, 974011, 974005, '20 FEB 1855', 'Heusweiler (Sarre)', 'YIL6 LIMB123 LIMB234'),
    (974106, 974015, 974016, '', '', 'YIL7 YIL25 YIL26'),
    (974107, 974017, 974013, '28 OCT 1881', 'Illingen (Sarre)', 'YIL8 YIL13 YIL23'),
    (974108, 974018, 974014, '24 JAN 1887', 'Illingen (Sarre)', 'YIL9 YIL14 YIL24'),
    (974109, 974019, 974020, '8 JUN 1869', 'Landsweiler-Reden (Sarre)', 'YIL20 YIL21'),
    (974110, 974019, 974012, '3 FEB 1885', 'Landsweiler, Schiffweiler (Sarre)', 'YIL12 YIL20 YIL10'),
    (974111, 974022, 974021, '31 DEC 1903', 'Illingen (Sarre)', 'YIL10 YIL11 YIL8'),
])

# Völklingen et Friedrichweiler. Les liens proposés dans les compilations
# restent signalés comme hypothèses, y compris les fratries collatérales.
people.extend([
 (974200,43,True,'Sabine Katharina','FORSTER','F',('16 APR 1843',VO),('20 JAN 1916','Obervölklingen (Sarre)'),'','RUGS1 RUGS2 RUG1 RUG4 RUG7 RUGA9','Sœur possible de Margaretha Karolina. Son fils Christian raconte son départ à quinze ans pour Sarrebruck, puis les vêtements qu’elle cousait pour tous les siens.'),
 (974201,None,False,'Karl Peter','RUG','M',('27 JUL 1839',VO),('23 MAR 1900',VO),'','RUGS1 RUG1 RUG5 RUGA9','Époux de Sabine. Leur fils Christian a laissé un récit de la vie de ses parents.'),
 (974202,974300,False,'Christian Wilhelm','RUG','M',('4 FEB 1874',VO),('8 MAR 1949',''),'Chaudronnier, maître forgeron','RUGS1 RUG1 RUG4 RUG5 RUG12 RUG13 RUGA4 RUG9 RUG10 RUG04 RUG26 RUG27','Christian raconte les visites à sa grand-mère. Sa marraine serait Margaretha Karolina Forster, épouse de Paul Trunzler. Le récit sur la panne à Gerhard et la notice sur son intervention à Victoria pourraient décrire deux épisodes distincts. Son fils se souvient de l’atelier et des modèles réduits. À Engelfangen, l’annuaire de 1927 donne son métier, Maschinensteiger.'),
 (974203,None,False,'Karoline Sophie','DIENER','F',('8 APR 1877','Bischmisheim (Sarre)'),('9 JUN 1933','Kölln (Sarre)'),'','RUGS1 RUG1 RUGA4 RUG12 RUG9 RUG10','Karl rapporte que sa mère aidait Christian le soir en calcul et en orthographe. À Luisenthal, elle aidait aussi son mari à tenir les pièces dans l’atelier.'),
 (974204,974301,False,'Karl Ludwig','RUG','M',('5 OCT 1901',''),('19 JUN 1985','Püttlingen (Sarre)'),'Pasteur et historien','RUGA4 RUGS1 RUGP RUGA3 RUGA7 RUGA9 RUG4 RUG5 RUG13 RUGC RUG9 RUG10 RUG26 RUG27','Né à Obervölklingen selon les archives évangéliques et Schlimm, à Püttlingen selon la ville. Il a dessiné la chambre de son arrière-grand-mère et conservé dans ses souvenirs la voix de son père. Citoyen d’honneur de Püttlingen le 11 décembre 1981. Candidat en théologie à l’automne 1926, à la même adresse que Christian. Dans ses souvenirs, il décrit la grande roue fabriquée par son père.'),
 (974205,964249,True,'Johann','TRUNZLER','M',('28 MAR 1901',''),('20 JAN 1956',''),'','JTR34 JTR33 JTR30 JTR48 JTR61 JTR32','Le relevé le donne pour fils de Nikolaus et Maria Baltus. Dans l’index du récit de Pierre Lorson il est le beau-frère de l’auteur. Le Johann de la Neustraße en 1953 n’est pas identifié avec certitude. Une veuve Margareta Trunzler figure au 3 en 1964, ce qui concorde avec le décès de Johann en 1956. Un second couple Johann et Margaretha reste à écarter.'),
 (974206,None,False,'Margarethe','LORSON','F',('1902',''),('1995',''),'','JTR29 JTR30 JTR28 JTR34 JTR48 JTR61 JTR32','Margareta chez Peter Burg, Marguerite dans les souvenirs de son frère Pierre. Au printemps 1945 ils se retrouvent à Friedrichweiler, où elle lui présente ses quatre enfants. La veuve du n° 3 en 1964 pourrait être Margarethe. Au même numéro en 1953, on lit Johann Trunzler. Un autre Johann avait épousé Margaretha Kiefer. Un registre de population permettrait de vérifier le nom de naissance de la veuve.'),
 (974207,964249,True,'Barbara','TRUNZLER','F',('15 JUN 1899',''),('22 APR 1977',''),'','JTR33 JTR44 JTR45 JTR47 JTR35 JTR37 JTR60','Sœur probable de Johann. Elle a vingt-trois jours quand meurt son frère aîné, selon le relevé. Son mari et son fils portent le nom d’Albert Louis. L’annuaire de 1953 donne deux mineurs de ce nom au 5 de la Neustraße, sans citer Barbara. En 1964, deux lignes identiques reprennent le nom et le métier des deux Albert à la même adresse, sans distinguer le père du fils.'),
 (974208,964252,True,'Maria','REMARK','F',('17 DEC 1906',''),None,'','JTR4','Aînée du foyer Remark et Trunzler selon la notice R1.6.5.9.4.8 de Friedrichweiler.'),
 (974209,964252,True,'Elisabetha','REMARK','F',('15 SEP 1908',''),None,'','JTR4','Deuxième des trois enfants dans le relevé de Friedrichweiler.'),
 (974282,964249,True,'Nikolaus','TRUNZLER','M',('8 JAN 1896',''),('8 JUL 1899',''),'','JTR33','Le premier enfant du relevé meurt à trois ans et demi, vingt-trois jours après la naissance de Barbara.'),
 (974283,964249,True,'Maria','TRUNZLER','F',('25 SEP 1902',''),('12 MAR 1958',''),'','JTR33','Le relevé distingue Maria, mariée en février 1924, de la dernière enfant du couple, Maria Agnes.'),
 (974284,None,False,'Johann Joseph','LORSON','M',('15 SEP 1898',''),('7 NOV 1978',''),'','JTR33','Époux de Maria Trunzler, fils de Johann Lorson et de Margarethe Reinstädtler d’après Peter Burg.'),
 (974285,964249,True,'Joseph Nikolaus','TRUNZLER','M',('24 DEC 1907',''),None,'','JTR33 JTR34','Le relevé donne son entrée à l’école le 1ᵉʳ avril 1914 et sa sortie le 31 mars 1922.'),
 (974286,964249,True,'Nikolaus','TRUNZLER','M',('30 MAR 1905',''),None,'','JTR33 JTR48','Le prénom du premier enfant réapparaît en 1905. Mariage indiqué à Bisten en 1930. L’annuaire de 1953 ne donne pas l’âge du Nikolaus de la Neustraße.'),
 (974287,964249,True,'Anna','TRUNZLER','F',('27 OCT 1906',''),None,'','JTR33','Sixième enfant dans le relevé. Sa tante Anna Maria, épouse Remark, est née en 1884.'),
 (974288,964249,True,'Viktor','TRUNZLER','M',('17 OCT 1909',''),None,'','JTR33 JTR34 JTR48','Entrée à l’école le 1ᵉʳ avril 1916 selon le relevé. Le serrurier de mine de 1953 porte le même nom. L’annuaire ne cite pas les parents.'),
 (974289,964249,True,'Maria Agnes','TRUNZLER','F',('15 OCT 1913',''),None,'','JTR33','La neuvième enfant de la liste est donnée pour épouse de Friedrich Theodor Bersin en 1936.'),
 (974210,964252,True,'Johann Josef','REMARK','M',('23 MAR 1910',''),('25 FEB 1911',''),'','JTR4','Le plus jeune des trois enfants du foyer Remark et Trunzler. Son père meurt moins de deux mois plus tard selon le même relevé.'),
])
unions.extend([
 (974300,974201,974200,'8 AUG 1867',VO,'RUG1 RUG5 RUGA9'),
 (974301,974202,974203,'29 NOV 1900','Bischmisheim (Sarre)','RUG1 RUGA4'),
 (974302,974205,974206,None,None,'JTR34 JTR30 JTR29'),
 (974334,974284,974283,'5 FEB 1924',None,'JTR33'),
])

# Friedrichweiler. Filiations proposées par les foyers de Peter Burg.
# La marque du contrat de 1768 ne suffit pas à identifier la veuve.
people.extend([
 (974400,974345,True,'Clemens','LORSON','M',('1695',''),('30 SEP 1760',FRW_TR),'','JTR50 JTR54','Clément chez Nicolas Motte, qui lui attribue la première maison du village en 1726. Quatre enfants du foyer sont situés dans la forêt avant cette date.'),
 (974401,None,False,'Anna Maria','REMARQUE','F',('1698',''),('19 DEC 1763',FRW_TR),'','JTR50','Fille de Johannes Remark et de Maria Georgia Bourbon selon Peter Burg. Le relevé fait naître ses quatre premiers enfants dans la forêt.'),
 (974402,974335,True,'Johannes Nikolaus','LORSON','M',('OCT 1725',''),('27 DEC 1763',FRW_TR),'','JTR50 JTR51','Son parrain et sa marraine sont eux aussi indiqués dans la forêt. Le relevé donne le 15 octobre dans le foyer des parents et le 16 dans le sien.'),
 (974403,None,False,'Barbara','DREYSTADT','F',('4 APR 1722',DIFF_TR),('31 DEC 1781',FRW_TR),'','JTR50 JTR51 JTR54 JTR55','Dreystat chez Peter Burg, Dreistadt dans le contrat de 1768. La veuve de Johannes Nikolaus pourrait être la femme qui a fait une croix, mais le nom de son époux manque.'),
 (974404,974336,True,'Johannes Martin','LORSON','M',('18 APR 1756',DIFF_TR),('3 NOV 1820',FRW_TR),'Cultivateur','JTR51 JTR52 JTR53','Le mari de Margarethe Zang serait le septième enfant. Le forgeron de Differten, son aîné de six ans, porte les mêmes prénoms.'),
 (974405,None,False,'Margarethe','ZANG','F',('24 AUG 1755',SC),('23 DEC 1825',FRW_TR),'','JTR52','Fille de Peter Zang et Anna Renckes, citée comme mère de Jakob au foyer L1.4.7.'),
 (974406,974337,True,'Jakob','LORSON','M',('9 FEB 1792',FRW_TR),('21 NOV 1841',FRW_TR),'Cultivateur','JTR52 JTR53 JTR32','Jakob est associé à Anna Maria Remarque au mariage du 28 décembre 1815. Cet acte permettrait de comparer les noms des deux couples de parents.'),
 (974407,974340,True,'Anna Maria','REMARQUE','F',None,None,'','JTR52 JTR53 JTR32','Même mariage et mêmes parents, mais le relevé hésite entre Überherrn le 22 septembre 1791 et Friedrichweiler en 1792. Les deux indications sont à contrôler.'),
 (974408,974338,True,'Peter','LORSON','M',('13 NOV 1817',FRW_TR),('23 DEC 1879',''),'Cultivateur, mineur','JTR32 JTR53','Fils de Jakob et d’Anna Maria Remark. Les deux époux de 1843 portent le même nom de famille.'),
 (974409,None,False,'Barbara','LORSON','F',('7 APR 1817',FRW_TR),('12 JUL 1878',''),'','JTR32 JTR53','Fille de Nikolaus Lorson et d’Elisabeth Renkes. Une mention de départ aux États-Unis reste à vérifier.'),
 (974410,None,False,'Johannes','REMARK','M',('21 FEB 1761',FRW_TR),('11 MAR 1841',FRW_TR),'','JTR52','Peter Burg le dit fils de Johannes Michael Remark et de Katharina Zipp. Les deux époux de 1906 pourraient descendre de lui.'),
 (974411,None,False,'Anna Elisabeth','FETICK','F',('22 AUG 1770','Überherrn (Sarre)'),('15 JAN 1827',FRW_TR),'','JTR52 JTR53','Le nom de la mère s’écrit aussi Fetique au mariage de sa fille avec Jakob Lorson.'),
 (974412,974340,True,'Bernhard','REMARK','M',('10 SEP 1803',FRW_TR),('11 SEP 1842',''),'','JTR52 JTR53','Neuvième enfant du foyer R1.6.5. Le relevé place son décès le lendemain de ses trente-neuf ans.'),
 (974413,None,False,'Katharina','RENKES','F',('29 DEC 1807',SC),None,'','JTR53 JTR32','Le relevé donne Bernhard Remark pour premier mari et Paul Ahr pour second.'),
 (974414,974341,True,'Peter','REMARK','M',('26 FEB 1836',FRW_TR),None,'','JTR32 JTR53','Le foyer R1.6.5.9.4 le dit fils de Bernhard Remark et de Katharina Renkes.'),
 (974415,None,False,'Anna','BURG','F',('19 OCT 1836',FRW_TR),('12 MAR 1907',''),'','JTR32','Fille de Michel Burg et de Margarethe Dreystadt. Le relevé lui donne Johann pour huitième enfant.'),
 (974416,974336,True,'Johannes Martin','LORSON','M',('17 APR 1750',FRW_TR),('25 OCT 1819',DIFF_TR),'Forgeron','JTR51 JTR52','Jumeau de Maria selon le relevé. Il épouse Anna Katharina Müller en 1779. Son frère homonyme se marie en 1784.'),
 (974417,None,False,'Anna Katharina','MÜLLER','F',('1755',''),None,'','JTR51 JTR52','Le foyer L1.4.3 la distingue de Margarethe Zang, épouse de l’autre Johannes Martin.'),
 (974420,None,False,'Angelika','KLEIN','F',('10 JUN 1747',HO),('21 MAR 1816',FRW_TR),'','JTR52 JTR51 JTR54','Le décès de Bernhard Lorson en janvier 1789 et le remariage d’Angelika avec Jean Mohr en 1792 en font une candidate pour la veuve Bernard Lourson du cahier de doléances. La liste omet son prénom et son nom de naissance.'),
 (974421,974345,True,'Bernhard','LORSON','M',('9 FEB 1704','Avril'),None,'','JTR50','Frère de Clément et parrain de son neveu Bernhardinus en 1728. Le relevé situe son décès à Felsberg sans en donner l’année.'),
 (974422,None,False,'Gaspard','LORSON','M',('2 FEB 1661','Mettet (Belgique)'),('12 OCT 1720','Avril'),'','JTR50','Caspar ou Gaspard dans le relevé de Peter Burg. Père présumé de Clément et de Bernhard, né à Avril en 1704.'),
 (974423,None,False,'Marie','LHUILIER','F',('ABT 1666',''),None,'','JTR50','Fille de Jean Lhuilier et d’Anne Barbier selon le relevé. La date de mars 1720 suit le nom de sa mère et reste à vérifier.'),
 (974419,974336,True,'Bernhard','LORSON','M',('29 NOV 1748',''),('21 JAN 1789',FRW_TR),'','JTR51 JTR52','Le neveu du Bernhard né en 1728. Son parrain est appelé Bernhard Lorsong dans le relevé. À son mariage avec Angelika Klein le 15 mai 1769, le relevé cite un témoin nommé Caspar Louis.'),
 (974418,974335,True,'Bernhardinus','LORSON','M',('15 JUN 1728',FRW_TR),('15 SEP 1796',FRW_TR),'','JTR50 JTR51 JTR54 JTR57 JTR58','Le premier des enfants de Clément et d’Anna Maria situé à Friedrichweiler. En février 1762 il a trente-trois ans et son neveu homonyme treize. Entre les deux, l’âge favorise l’oncle. Le parrain de ce dernier est aussi un Bernhard Lorson. La croix de 1768 reste à identifier.'),
])
unions.extend([
 (974335,974400,974401,'29 AUG 1719',None,'JTR50'),
 (974336,974402,974403,'21 FEB 1746',None,'JTR50 JTR51'),
 (974337,974404,974405,'9 NOV 1784',None,'JTR51 JTR52'),
 (974338,974406,974407,'28 DEC 1815',None,'JTR52 JTR53'),
 (974339,974408,974409,'20 NOV 1843',None,'JTR32 JTR53'),
 (974340,974410,974411,'10 NOV 1789','Bisten (Sarre)','JTR52'),
 (974341,974412,974413,'25 FEB 1829',None,'JTR52 JTR53'),
 (974342,974414,974415,'14 JAN 1863',None,'JTR32'),
 (974343,974416,974417,'9 NOV 1779',None,'JTR51 JTR52'),
 (974344,974419,974420,'15 MAY 1769',None,'JTR51 JTR52'),
 (974345,974422,974423,None,None,'JTR50'),
])

# Schwarzenholz. Le lien avec les Mang reste à confirmer dans le mariage de 1827.
people.extend([
 (974424, None, False, 'Anna', 'RENCKES', 'F', ('1774', ''), ('1814', ''), '', 'SF3833 MANGJA SWG27991', 'Renkes chez Schober. Deux filles du couple portent successivement le prénom Elisabeth.'),
 (974425, 974346, True, 'Elisabeth', 'MANG', 'F', ('14 FEB 1806', 'Schaffhausen (Sarre)'), ('12 MAY 1894', 'Schwarzenholz (Sarre)'), 'Domestique', 'SWG27991 SFB283 RSRB124 SF3833 MANGJA', 'Une première Elisabeth est morte en 1805. Le répertoire de Bous donne à celle qui épouse Josef Gärtner l’année 1806 et le lieu de Schaffhausen. Le mariage de 1827 reste à lire pour confirmer les parents.'),
 (974426, None, False, 'Josef', 'GÄRTNER', 'M', ('15 MAR 1800', 'Gerlfangen (Sarre)'), ('17 FEB 1882', 'Schwarzenholz (Sarre)'), 'Cultivateur', 'SWG27990 RSRB124 SFB283 MANGJA', 'Joseph chez Jacobs, avec une naissance en 1801. Schober et le répertoire de Bous indiquent 1800.'),
 (974427, 974347, True, 'Anna Maria', 'GÄRTNER', 'F', ('2 JUL 1830', 'Wadgassen (Sarre)'), ('29 JAN 1901', 'Schwarzenholz (Sarre)'), 'Sage-femme', 'SWG28327 SM1858 SWG27991 SWG28326', 'Probablement la sage-femme de Schwarzenholz qui déclare Jacob Mohr à Saarwellingen le 5 juin 1858. Le nom au bas de l’acte semble se lire Gärtner. Il faudrait une autre signature ou une nomination pour le vérifier. Schober rapporte les surnoms Hebams et Hewams pour sa descendance.'),
 (974428, 974354, True, 'Konrad', 'PETER', 'M', ('18 JUL 1827', 'Schwarzenholz (Sarre)'), ('11 AUG 1894', 'Schwarzenholz (Sarre)'), 'Mineur', 'SWG28326 SWG28327 SWG28720', 'Une seconde date suit le mariage du 17 juillet 1856. Le relevé indique le 26 juillet à Schwarzenholz.'),
 (974429, 974348, True, 'Elisabeth', 'PETER', 'F', ('2 NOV 1857', 'Schwarzenholz (Sarre)'), ('25 MAY 1906', 'Schwarzenholz (Sarre)'), '', 'SWG29638 SWG28327 SWG29637', 'Elle aurait eu sept mois et un jour à la naissance de Jacob Mohr. Son mariage avec Johann Wolf est suivi d’une cérémonie à Schwarzenholz le 1er février 1877 selon Schober.'),
 (974430, 974355, True, 'Johann', 'WOLF', 'M', ('27 JUL 1851', 'Schwarzenholz (Sarre)'), ('19 MAR 1918', 'Schwarzenholz (Sarre)'), 'Mineur et journalier', 'SWG29637 SWG29617 SWG29638', 'Frère probable de Johann Peter, l’époux de Margaretha Löw.'),
 (974431, 974348, True, 'Maria', 'PETER', 'F', ('28 NOV 1861', 'Schwarzenholz (Sarre)'), ('7 DEC 1933', 'Schwarzenholz (Sarre)'), '', 'SWG28135 SWG28327 SWG28134', 'Le relevé la donne pour seconde fille du mineur Konrad Peter et de la sage-femme Anna Maria Gärtner.'),
 (974432, None, False, 'Theodor', 'NEU', 'M', ('26 JUN 1855', 'Schwarzenholz (Sarre)'), ('7 JUN 1928', 'Schwarzenholz (Sarre)'), 'Mineur', 'SWG28134 SWG28135 SHZF', 'Il aurait 41 ans en septembre 1896. Le pompier Theodor Neu de la ligne 29 est né en 1875, vingt ans après lui.'),
 (974433, 974349, True, 'Aloys', 'WOLF', 'M', ('27 AUG 1891', 'Schwarzenholz (Sarre)'), ('26 NOV 1952', 'Schwarzenholz (Sarre)'), 'Mineur', 'SWG29635 SWG29638 SWG28502', 'Fils présumé d’Elisabeth Peter et Johann Wolf. Le relevé fait de Paulina, mariée en 1950, sa fille.'),
 (974434, None, False, 'Katharina', 'MAAS', 'F', ('23 SEP 1895', 'Schwarzenholz (Sarre)'), ('9 NOV 1971', 'Schwarzenholz (Sarre)'), '', 'SWG29636 SWG29635 SWG28502', 'Mère présumée de Paulina Wolf, photographiée le jour de ses noces.'),
 (974435, 974351, True, 'Paulina', 'WOLF', 'F', ('21 OCT 1927', 'Schwarzenholz (Sarre)'), ('20 OCT 1986', 'Schwarzenholz (Sarre)'), '', 'SWG28502 SHZ1758 SWG29635', 'La photographie municipale du 17 octobre 1950 donne les deux noms et le même jour que le relevé. Paulina allait avoir 23 ans quatre jours plus tard.'),
 (974436, None, False, 'Josef', 'NEU', 'M', ('31 AUG 1927', 'Schwarzenholz (Sarre)'), ('25 DEC 1994', 'Püttlingen (Sarre)'), 'Mineur', 'SWG28501 SHZN SHZ1758 SWG28502', 'La chronique municipale donne Josef Neu comme responsable de la localité de Schwarzenholz du 10 juillet 1984 au 24 août 1989. Le relevé attribue cette fonction au mari de Paulina.'),
 (974437, 974350, True, 'Franziska', 'NEU', 'F', ('11 JUL 1902', 'Schwarzenholz (Sarre)'), ('18 MAY 1958', 'Heidelberg (Allemagne)'), '', 'SWG28337 SHZ1728 SWG28135', 'La commune attribue au couple une maison avec boulangerie. Le cliché, daté approximativement de 1920, est antérieur à leur mariage.'),
 (974438, 974357, True, 'Peter', 'LAUER', 'M', ('18 SEP 1893', 'Schwarzenholz (Sarre)'), ('25 DEC 1967', 'Sarrelouis (Sarre)'), 'Mineur', 'SWG28338 SHZ1728 SWG28337 SHZL27 SHZL53 SWG28547', 'Le relevé le dit mineur. À l’adresse de la boulangerie que la commune associe à Peter Lauer et Franziska Neu, les annuaires placent un Peter Lauer en 1927 et un maître boulanger de ce nom en 1953. Vérifier la profession et le domicile du marié de 1938.'),
 (974439, None, False, 'Johann Konrad', 'PETER', 'M', ('29 NOV 1787', 'Wolfsgarten, Kölln (Sarre)'), ('17 NOV 1865', 'Schwarzenholz (Sarre)'), 'Cultivateur et journalier', 'SWG28720 SWG28721', 'Le relevé place Peter et Konrad au deuxième et au troisième rang des enfants du couple.'),
 (974440, None, False, 'Anna Katharina Romy', 'WEISGERBER', 'F', ('17 JUL 1796', 'Schwarzenholz (Sarre)'), ('4 JUN 1852', 'Schwarzenholz (Sarre)'), '', 'SWG28721 SWG28720', 'Mère présumée du pompier Peter Peter et de Konrad, tous deux mineurs.'),
 (974441, 974354, True, 'Peter', 'PETER', 'M', ('4 APR 1825', 'Schwarzenholz (Sarre)'), ('4 MAY 1900', 'Schwarzenholz (Sarre)'), 'Mineur', 'SWG30106 SWG28720 SHZF', 'Le n° 9 des volontaires actifs du 1er septembre 1896 est un mineur du même nom et des mêmes années de vie. Il aurait alors 71 ans. Schober le dit aussi membre fondateur de l’association des mineurs en 1851.'),
 (974442, None, False, 'Mathias', 'WOLF', 'M', ('23 APR 1821', 'Schwarzenholz (Sarre)'), ('26 JAN 1883', 'Schwarzenholz (Sarre)'), 'Mineur et maçon', 'SWG29617 SWG29627 SWG29618', 'Le relevé lui donne pour frère Peter Wolf, marié à Katharina Mohr le 25 janvier 1862.'),
 (974443, None, False, 'Anna Maria', 'THEOBALD', 'F', ('9 FEB 1819', 'Schwarzenholz (Sarre)'), ('26 JUN 1900', 'Schwarzenholz (Sarre)'), '', 'SWG29618 SWG29617', 'Donnée pour mère de Johann et de Johann Peter Wolf.'),
 (974444, 974355, True, 'Johann Peter', 'WOLF', 'M', ('5 MAY 1861', 'Schwarzenholz (Sarre)'), None, 'Épicier', 'SWG27977 SWG29617 SHZ1828 SHZ1829 SHZF SHZW SHZW27', 'Le marié de 1885 est surnommé Feexen Pitt dans la photothèque. Elle situe sa mort en 1934 comme GEDBAS et la liste annotée des pompiers pour le mineur n° 19. Schober propose le 15 mars 1931. Décès laissé ouvert en attendant l’acte. Il existe deux Johann Peter Wolf, mineurs retraités, dans l’annuaire de 1927.'),
 (974445, None, False, 'Margaretha', 'LÖW', 'F', ('2 DEC 1862', 'Sprengen (Sarre)'), ('29 MAR 1931', 'Schwarzenholz (Sarre)'), '', 'SWG27978 SHZ1828 SHZ1829', 'La commune conserve deux photographies associées aux époux, leurs noces de 1885 et le magasin.'),
 (974446, 974346, True, 'Elisabeth', 'MANG', 'F', ('1802', ''), ('1805', ''), '', 'SF3833 MANGJA', 'La première des deux Elisabeth mentionnées par Grathwohl et Jacobs.'),
 (974447, 974346, True, 'Margarethe', 'MANG', 'F', ('1804', ''), ('1805', ''), '', 'SF3833 MANGJA', 'Les deux premières filles citées par les relevés meurent en 1805.'),
 (974448, None, False, 'Johann', 'LAUER', 'M', ('12 DEC 1858', 'Schwarzenholz (Sarre)'), ('2 MAR 1948', 'Schwarzenholz (Sarre)'), 'Mineur et cultivateur', 'SWG28547 SHZL27 SWG28338', 'Père présumé de Peter. L’annuaire de 1927 donne un cultivateur de ce nom au 6 Dorfstraße, à la même adresse que la boulangerie de Peter Lauer.'),
 (974449, None, False, 'Katharina', 'KELKEL', 'F', ('30 SEP 1865', 'Schwarzenholz (Sarre)'), ('15 JAN 1932', 'Schwarzenholz (Sarre)'), '', 'SWG28548 SWG28547 SWG28338', 'Le relevé donne une cérémonie à Schwarzenholz le 7 novembre 1885 après le mariage à Saarwellingen.'),
])
unions.extend([
 (974346, 965268, 974424, '24 OCT 1801', 'Wadgassen (Sarre)', 'SF3833 MANGJA'),
 (974347, 974426, 974425, '31 MAY 1827', 'Wadgassen (Sarre)', 'SWG27991 SWG27990 RSRB124 SFB283'),
 (974348, 974428, 974427, '17 JUL 1856', 'Saarwellingen (Sarre)', 'SWG28327 SWG28326'),
 (974349, 974430, 974429, '20 JAN 1877', 'Saarwellingen (Sarre)', 'SWG29638 SWG29637'),
 (974350, 974432, 974431, '24 OCT 1882', 'Saarwellingen (Sarre)', 'SWG28135 SWG28134'),
 (974351, 974433, 974434, '26 SEP 1917', 'Saarwellingen (Sarre)', 'SWG29635 SWG29636'),
 (974352, 974436, 974435, '17 OCT 1950', 'Schwarzenholz (Sarre)', 'SWG28502 SWG28501 SHZ1758'),
 (974353, 974438, 974437, '21 JUL 1938', 'Saarwellingen (Sarre)', 'SWG28337 SWG28338'),
 (974354, 974439, 974440, '19 JAN 1818', 'Saarwellingen (Sarre)', 'SWG28720 SWG28721'),
 (974355, 974442, 974443, '26 JAN 1844', None, 'SWG29617 SWG29618'),
 (974356, 974444, 974445, '26 OCT 1885', 'Saarwellingen (Sarre)', 'SWG27977 SWG27978 SHZ1828'),
 (974357, 974448, 974449, '31 OCT 1885', 'Saarwellingen (Sarre)', 'SWG28547 SWG28548'),
])

# Bisping. Distinguer les témoins de 1740 et le foyer proposé en 1715.
people.extend([
 (974450, None, False, 'Louise', 'CAPS', 'F', None, None, '', 'BIS1', 'Marraine de Christophe à Bisping. Le curé la nomme Louise dans l’acte. La fin de la signature est moins nette.'),
 (974451, 974358, False, 'Christophe', 'BAILLY', 'M', None, None, '', 'BIS1', 'Parrain de Christophe Caps. Bally dans le texte, Bailly à la signature. Seul son père André est nommé.'),
 (974452, None, False, 'André', 'BAILLY', 'M', None, None, 'Laboureur', 'BIS1', 'Père de Christophe Bally, le parrain. L’acte ne précise ni le nom de sa femme ni sa présence au baptême.'),
 (974453, 454, True, 'Joseph', 'CAPS', 'M', ('2 JUN 1724', 'Domnom-lès-Dieuze'), ('25 JUL 1787', 'Bourdonnay'), 'Tisserand', 'BIS6 BIS8', 'Le relevé situe le décès à sept heures et la sépulture au lendemain. Vérifier la vue 211/312 de Bourdonnay.'),
 (974454, 454, True, 'Marie', 'CAPS', 'F', ('1726', ''), None, '', 'BIS6', 'Sœur proposée de Christophe.'),
 (974455, 454, True, 'Jean', 'CAPS', 'M', ('1728', ''), None, '', 'BIS6', 'Première des deux mentions de Jean dans la fratrie. Chercher une sépulture avant 1746.'),
 (974456, 454, True, 'Hubert', 'CAPS', 'M', ('1730', ''), None, '', 'BIS6', 'Frère proposé de Christophe.'),
 (974457, 454, True, 'Anne', 'CAPS', 'F', ('1733', ''), None, '', 'BIS6', 'Sœur proposée de Christophe.'),
 (974458, 454, True, 'André', 'CAPS', 'M', ('1735', ''), ('1820', ''), '', 'BIS6', 'Frère proposé de Christophe.'),
 (974459, 454, True, 'Marie Élisabeth', 'CAPS', 'F', ('13 OCT 1738', 'Bisping'), ('6 JUN 1762', 'Bisping'), '', 'BIS6', 'Anciennes vues 46/83, 69/101 et 93/101 pour la naissance, le mariage et le décès. Le relevé rattache un enfant Perle au couple Lapeire. À contrôler.'),
 (974460, 454, True, 'Jean Pierre', 'CAPS', 'M', ('1743', ''), ('1818', ''), '', 'BIS6', 'Frère proposé de Christophe.'),
 (974461, 454, True, 'Jean', 'CAPS', 'M', ('1746', ''), ('1815', ''), '', 'BIS6', 'Un autre Jean est signalé en 1728. Comparer les baptêmes.'),
 (974462, 454, True, 'Françoise', 'CAPS', 'F', ('1750', ''), None, '', 'BIS6', 'Dernière enfant proposée du couple.'),
 (974463, None, False, 'Jean Philippe', 'LAPEIRE', 'M', ('1734', ''), None, '', 'BIS6', 'Mariage à vérifier dans le registre de Bisping.'),
 (974464, None, False, 'Lucie', 'LECRIVAIN', 'F', None, None, '', 'BIS8', 'Mariage proposé à Donnelay en février 1759.'),
 (974465, None, False, 'Louise', 'CAPS', 'F', ('NOV 1692', ''), ('12 DEC 1776', ''), '', 'BIS6 BIS9 BIS10 BIS13', 'Cappelot dans un relevé de mariage. Les arbres donnent le 6 ou le 9 novembre. Le mariage proposé pour ses parents est postérieur à sa naissance. Comparer sa signature à celle de la marraine de 1740.'),
 (974466, None, False, 'André', 'BAILLY', 'M', None, None, '', 'BIS9 BIS10', 'Époux proposé de Louise Caps à Domnom-lès-Dieuze. Le père du parrain de 1740 porte le même nom.'),
 (974467, 974359, True, 'Christophe', 'BAILLY', 'M', ('ABT 1722', ''), None, '', 'BIS11 BIS12', 'Une recherche avec les noms des deux parents fait ressortir un mariage. Filiation masquée dans le résultat. Écarter pour l’instant Jean Christophe, donné pour fils de Jean Pierre et Catherine Dietsch.'),
 (974468, 227, True, 'Jean Christophe', 'CAPS', 'M', ('4 MAR 1772', ''), ('18 APR 1828', ''), '', 'BIS14 BIS16 BIS18', 'À distinguer de son père présumé, Christophe, dont le décès est situé en mars 1828.'),
 (974469, None, False, 'Marie Anne', 'GUBELMAN', 'F', ('9 JUN 1780', 'Blanche-Église'), ('7 JAN 1828', 'Blanche-Église'), '', 'BIS18', 'Le relevé donne un mariage en janvier 1802.'),
 (974470, 227, True, 'Thècle', 'CAPS', 'F', ('4 MAR 1774', ''), ('3 APR 1845', 'Juvelize'), '', 'BIS15', 'Le relevé donne le même jour et le même mois de naissance que pour Jean Christophe, deux ans plus tôt. Vérifier les baptêmes.'),
 (974471, None, False, 'François', 'BARCHAT', 'M', None, None, '', 'BIS15', 'Époux proposé de Thècle. Le lien éventuel avec Anne Barchat reste à établir.'),
 (974472, 227, True, 'Nicolas Sébastien', 'CAPS', 'M', ('20 JAN 1776', ''), ('26 MAR 1848', 'Juvelize'), '', 'BIS17', 'Filiation à vérifier au mariage avec Marie Thérèse Dessey.'),
 (974473, None, False, 'Marie Thérèse', 'DESSEY', 'F', None, None, '', 'BIS17', 'Épouse proposée de Nicolas Sébastien Caps.'),
 (974474, 113, True, 'Joseph', 'MERCY', 'M', ('17 FEB 1797', 'Donnelay'), ('24 MAY 1863', 'Donnelay'), 'Tailleur', 'BIS21', 'Le relevé le fait frère de Marguerite et donne un mariage avec Barbe Caromel à Salonnes le 3 juin 1821.'),
 (974475, None, False, 'Barbe', 'CAROMEL', 'F', None, None, '', 'BIS21', 'Épouse proposée de Joseph Mercy.'),
])
unions.extend([
 (974358, 974452, None, None, None, 'BIS1'),
 (974359, 974466, 974465, '5 FEB 1715', 'Domnom-lès-Dieuze', 'BIS9 BIS10'),
 (974360, 974453, 974464, '6 FEB 1759', 'Donnelay', 'BIS8'),
 (974361, 974463, 974459, '11 JAN 1757', 'Bisping', 'BIS6'),
 (974362, 974468, 974469, '11 JAN 1802', None, 'BIS16 BIS18'),
 (974363, 974471, 974470, '7 FEB 1797', None, 'BIS15'),
 (974364, 974472, 974473, '22 OCT 1801', None, 'BIS17'),
 (974365, 974474, 974475, '3 JUN 1821', 'Salonnes', 'BIS21'),
])
relations.extend([
 (974450, 454, 'Filleul', 'Marraine', 'BIS1'),
 (974451, 454, 'Filleul', 'Parrain', 'BIS1'),
 (974465, 974450, 'Identité possible', 'Identité possible', 'BIS1 BIS9 BIS10'),
 (974466, 974452, 'Identité possible', 'Identité possible', 'BIS1 BIS9'),
 (974467, 974451, 'Identité possible', 'Identité possible', 'BIS1 BIS11'),
 (974465, 908, 'Frère possible', 'Sœur possible', 'BIS6 BIS10 BIS13'),
])

# Les Foltz de Betting et les familles des sœurs de Willy. Le premier mariage de Jean Jules reste distinct.
people.extend([
 (974476, 37, True, 'Anne', 'FOLTZ', 'F', ('1805', ''), None, '', 'BTF11', 'Naissance signalée en 1805 avec les critères Jean Foltz et Davalion à Betting. Vérifier le registre.'),
 (974477, 37, True, 'Jean Nicolas', 'FOLTZ', 'M', ('1806', ''), None, '', 'BTF11', 'Ne pas confondre avec Nicolas, signalé en 1812.'),
 (974478, 37, True, 'Catherine', 'FOLTZ', 'F', ('1810', ''), None, '', 'BTF6 BTF7 BTF18', 'Épouse possible de Nicolas Muller. La Catherine de 1808 pourrait être sa sœur. Comparer les deux actes de naissance et les deux mariages.'),
 (974479, 37, True, 'Anne Marie', 'FOLTZ', 'F', ('1811', ''), None, '', 'BTF11', 'Filiation à vérifier au registre. L’index signale une naissance en 1811.'),
 (974480, 37, True, 'Nicolas', 'FOLTZ', 'M', ('1812', ''), ('1812', ''), '', 'BTF11 BTF12', 'Deux mentions sous les mêmes filtres, naissance et décès en 1812. Un seul enfant compté ici sous réserve du contrôle des actes.'),
 (974481, 37, True, 'Suzanne', 'FOLTZ', 'F', ('1814', ''), None, '', 'BTF11 BTF13', 'Un mot suit le prénom dans l’index. Il faut relire l’acte avant d’en tirer une conclusion sur son métier ou son nom.'),
 (974482, None, False, 'Nicolas', 'MULLER', 'M', ('1812', ''), None, '', 'BTF7 BTF8', 'Un mariage ressort avec le filtre Catherine Foltz. Aucune parenté établie avec François Muller.'),
 (974483, None, False, 'Jean Jacques', 'KREUZ', 'M', ('1900', 'Allemagne'), None, '', 'PJE6 PJE5 PJE19 D RKX1', 'Jacob dans la famille. Le décès de Madeleine donne Jean Jacques Kreuz pour père. Son année et son pays de naissance viennent du relevé de mariage et restent à préciser.'),
 (974484, 974367, False, 'Madeleine Charlotte', 'KREUZ', 'F', ('18 FEB 1927', 'Merlebach'), ('20 DEC 2011', 'Sarralbe'), '', 'PJE7 BREI2011 PJE18 C D RKX1', 'Madeleine dans la famille. L’acte de Sarralbe la dit fille de Jean Jacques Kreuz et de Pauline Marie Pieper et veuve de Pierre Louis Consolini.'),
 (974485, None, False, 'Jean Jules', 'MENEGHETTI', 'M', ('ABT 1910', ''), None, '', 'PJE1 PJE2 PJE3 PJE4 PJE19 D WRF2 WRF3 WRF4 WRF5 WRF8', 'Jean Jules dans W06 et Hans dans W12. Le relevé d’un autre mariage donne un Jean Jules né en Allemagne en 1910. Cette identification, celle de l’apprenti et celle du marchand de radios restent à vérifier séparément.'),
 (974486, 974369, True, 'Liliane Brigitte Jeanne', 'MENEGHETTI', 'F', ('26 OCT 1936', 'Merlebach'), ('17 SEP 2002', 'Cocheren'), '', 'PJE4 CRE02 C D', 'Le tableau familial situe Liliane parmi les enfants du premier mariage de Jean Jules. Dates identiques dans le fichier des décès. Cocheren n° 44.'),
 (974487, 974369, True, 'Jean Jacques Alexandre', 'MENEGHETTI', 'M', ('24 JUN 1939', 'Merlebach'), ('18 MAR 2002', 'Freyming-Merlebach'), '', 'CRE02 C D', 'Jeannot dans la famille. Le jour de naissance et l’année du décès concordent avec le fichier Insee, acte n° 88. Son père reste à vérifier dans l’acte.'),
 (974488, None, False, 'Charles', 'BECHTEL', 'M', ('1894', 'Bas-Rhin'), None, '', 'PSG5 PJE8 PJE9 PJE16 PJE17 PJE19 D VS73', 'Karl pour la famille, Charles dans la mention de mariage de Maria. L’année 1894 vient d’un arbre qui le dit mort dans les Vosges. Un Charles né le 5 novembre 1894 à Mothern meurt le 27 février 1973 à Boulay-Moselle, n° 16. Vérifier la naissance de l’époux dans l’acte du 21 août 1921 avant de lui attribuer ce décès.'),
])
unions.extend([
 (974366, 974482, 974478, None, None, 'BTF7 BTF8 BTF18'),
 (974367, 974483, 901004, None, None, 'PJE5 PJE6 PJE19 D RKX1'),
 (974368, 974485, 901006, None, None, 'PJE1 PJE2 PJE19 D'),
 (974369, 974485, None, None, None, 'PJE4 C D'),
 (974370, 974488, 901001, '21 AUG 1921', 'Mothern (Bas-Rhin)', 'PSG5'),
])

# Les enfants d’Elisabeth Truntzler, de Werbeln aux bords de l’Avre.
people.extend([
 (974489, 964129, True, 'Johann', 'FRITZ', 'M', ('1826', ''), ('1827', ''), '', 'AVR6 AVR7', 'Premier Johann de la fratrie d’après deux arbres qui peuvent s’appuyer sur la même compilation.'),
 (974490, 964129, True, 'Philippe', 'FRITZ', 'M', ('30 DEC 1827', 'Werbeln (Sarre)'), ('20 AUG 1888', 'Sarreguemines (Moselle)'), 'Horloger', 'AVS3 AVS7 AVS1 AVS4 AVS5 AVR1 AVR2 AVR6 AVR7 AVF2 AVF3 AVF5 AVF11 AVE8', 'Philipp dans les relevés allemands. Werbeln dans les extraits, Differten dans l’index. Le mariage avec Ève Bolay à Saint-Rémy est à comparer à celui de sa sœur le même jour. Le décès situe sa naissance à Werbeln mais donne apparemment 59 ans, un an de moins que ne le voudrait la date du relevé. Son épouse et ses parents concordent. Le 3 février 1887, Philippe Fritz, horloger à Sarreguemines, assiste comme oncle aux noces d’Héloïse Prudence Fritz à Saint-Germain-sur-Avre.'),
 (974491, 964129, True, 'Élisabeth', 'FRITZ', 'F', ('24 JUL 1829', 'Werbeln (Sarre)'), None, 'Journalière', 'AVR1 AVR2 AVR6 AVR7 AVF1 AVF4 AVF12 AVF25 CBL1 CBL3 CBL4 CBL14 CBL18 CBL19 CBL20 CBL21 CBL22', 'Le relevé de Werbeln et l’arbre Jacobs indiquent le même jour. En France, les résultats donnent entre autres 1826 et vers 1830. Retrouver l’âge sur son mariage avec Mathias Bolay. Les transcriptions de Corbeil donnent successivement Fritr, Frritz, Fritz et Foitz. En 1886, elle est journalière auprès de Mathias. En 1891, la femme qui semble être sa veuve est à la tête du ménage. Vérifier sur l’image.'),
 (974492, 964129, True, 'Peter', 'FRITZ', 'M', ('6 APR 1831', 'Werbeln (Sarre)'), ('15 FEB 1832', 'Werbeln (Sarre)'), '', 'AVR6 AVR7', 'Son arbre permet de retrouver les deux Johann et les deux mariés de 1848.'),
 (974493, 964129, True, 'Margarethe', 'FRITZ', 'F', ('1833', ''), None, '', 'AVR6 AVR7', 'Aucune installation en France établie.'),
 (974494, 964129, True, 'Jean', 'FRITZ', 'M', ('28 JUL 1834', 'Werbeln (Sarre)'), None, 'Horloger puis journalier', 'AVS2 AVR1 AVR2 AVR6 AVR7 AVF6 AVF7 AVF8 AVF16 AVF18 AVF19 AVE2 AVE3 AVE4 AVE7 AVE8 AVE9 AVP9 AVP10 AVP11 AVC2 AVC3 CBL9 CBL10 CBL11', 'Johann dans la liste des enfants de Werbeln. Le mariage de 1854 le distingue de son frère du même prénom mort en 1827. Chercher son ménage dans la liste nominative de Saint-Rémy en 1872. Le témoin homonyme à Saint-Germain-sur-Avre en 1884 est une piste. En 1891 et 1896, le mari d’Amélie est bien horloger à Saint-Germain-sur-Avre. Le rapprochement avec le témoin de 1884 est très probable malgré un an d’écart. Une demande de naturalisation est signalée en 1891. Le recenseur le compte parmi les Français en 1901. Rechercher la décision. Le métier et la résidence dans l’Eure sont établis dès 1883. En 1887, Philippe est nommé oncle de sa fille Héloïse. En avril 1884, Jean Fritz, horloger de la rue de France, présente à la mairie le fils de Rose. Sa signature figure sous l’acte n° 5. En 1907, l’horloger est veuf et habite Saint-Rémy-sur-Avre. Sa petite-fille Cécile a son domicile chez lui. Il consent à son mariage au Mesnil. La transcription de Corbeil en 1866 donne 31 ans et « horloyer », lu horloger. Les lignes suivantes nomment Amélie, Jean et Rose. Vérifier la page originale.'),
 (974495, 964129, True, 'Michael', 'FRITZ', 'M', ('1836', ''), ('1836', ''), '', 'AVR6 AVR7', 'Les deux arbres donnent la même année à la naissance et au décès.'),
 (974496, 964129, True, 'Georg', 'FRITZ', 'M', ('1838', ''), None, '', 'AVR6 AVR7', 'Ne pas confondre avec Georg, fils de Jakob Fritz et d’Anna Danner.'),
 (974497, 964129, True, 'Nikolaus', 'FRITZ', 'M', ('1843', ''), None, '', 'AVR6 AVR7', 'Dernier des neuf enfants énumérés dans ces arbres.'),
 (974498, None, False, 'Paul', 'BOLAY', 'M', ('BEF 1825', ''), None, '', 'AVS5 AVR1 AVF3 AVF4', 'Boley à Werbeln. Père présumé d’Ève et Mathias. Le relevé le dit journalier à Saint-Rémy. La limite de naissance découle de celle de sa fille. Paul Boley, domicilié en dernier lieu à Corbeil selon le décès de sa fille.'),
 (974499, None, False, 'Marguerite', 'DALEM', 'F', ('BEF 1825', ''), None, '', 'AVS5 AVR1 AVF3 AVF4 AVF10', 'Margaretha Dahlem dans le relevé de Werbeln. Le critère Dalem permet de retrouver les deux mariages français. La limite de naissance découle de celle de sa fille. Dernier domicile à Saint-Rémy selon le décès d’Ève.'),
 (974500, 974371, True, 'Ève', 'BOLAY', 'F', ('11 JUN 1824', 'Werbeln (Sarre)'), ('4 JAN 1905', 'Sarreguemines (Moselle)'), '', 'AVS5 AVS9 AVS1 AVS3 AVS4 AVR1 AVR3 AVF2 AVF3 AVF11', 'Eva Boley dans le relevé allemand. À distinguer d’Élisabeth Fritz qui épouserait son frère le même jour. Le décès, déclaré le 5, précise ses deux parents et donne Werbeln pour lieu de naissance. Son âge de 80 ans et six mois concorde avec le relevé.'),
 (974501, 974371, True, 'Mathias', 'BOLAY', 'M', ('24 OCT 1826', 'Werbeln (Sarre)'), None, 'Journalier puis horloger à vérifier', 'AVR1 AVR3 AVF1 AVF4 AVF12 CBL13 CBL14 CBL17 CBL18 CBL21', 'Époux présumé d’Élisabeth Fritz. Le serrurier Mathias Boley né en 1805, qui épouse Marie Louise Félicitée Wender en 1860, appartient à un autre foyer. À Corbeil en 1872 la transcription donne journalier et en 1886 horloger. Le métier reste à vérifier sur l’image. À rechercher, un décès entre 1886 et 1891.'),
 (974502, 974389, True, 'Virginie Amélie', 'LÉGER', 'F', ('8 MAY 1832', 'Bois-le-Roi (Eure)'), ('BEF 22 JUN 1907', ''), '', 'AVR1 AVR5 AVF6 AVF7 AVF17 AVF20 AVF27 AVE1 AVE2 AVE3 AVE4 AVE5 AVE6 AVE7 AVE8 AVC2 CBL9 CBL10 CBL11 AVP11', 'Fille de Joseph et de Marie Anne Radegonde selon son acte de naissance. Rechercher aussi Amélie tout court. Distinguer Virginie Antoinette Léger dans le recensement. Le registre de Bois-le-Roi donne le patronyme Brétignière. À Saint-Germain-sur-Avre en 1891, elle est recensée sous le prénom d’Amélie avec Jean Fritz, son mari. Aux deux mariages de ses filles, Amélie déclare ne pas savoir signer. Elle est déjà décédée au mariage de sa petite-fille en juin 1907. Lieu et jour à retrouver. En 1866, la transcription de Corbeil donne Amélie, 34 ans, avec son mari Jean Fritz et deux enfants, Jean et Rose.'),
 (974503, 974372, True, 'Jean', 'FRITZ', 'M', ('5 JUN 1848', 'Saint-Rémy-sur-Avre (Eure-et-Loir)'), ('25 APR 1892', 'Sarreguemines (Moselle)'), 'Horloger', 'AVS1 AVS2 AVS4 AVS6 AVS8 AVF11 AVR2', 'Dans le relevé français, le critère Philippe pour père et Ève Bolay pour mère le distingue du Jean né en 1834. Johann à Sarreguemines. Le mariage et le décès donnent le même métier, la même épouse, les deux parents et le lieu de naissance.'),
 (974504, 974373, True, 'Philippe', 'BOLAY', 'M', ('1850', 'Saint-Rémy-sur-Avre (Eure-et-Loir)'), ('5 MAY 1850', 'Saint-Rémy-sur-Avre (Eure-et-Loir)'), '', 'AVR1 AVF12 AVF13 AVF28', 'Bolaÿ à la naissance et Bolay au décès. Le relevé allemand le dit âgé de huit jours.'),
 (974505, 974373, True, 'Mathias', 'BOLAY', 'M', ('21 DEC 1851', 'Saint-Rémy-sur-Avre (Eure-et-Loir)'), ('1852', 'Saint-Rémy-sur-Avre (Eure-et-Loir)'), '', 'AVR1 AVF12 AVF14 AVF15 AVF29', 'Le décès d’un enfant du même nom est indexé en 1852 avec les mêmes parents. Rapprochement probable à vérifier sur l’acte.'),
 (974506, 974373, True, 'Geneviève Élisabeth', 'BOLAY', 'F', ('1855', 'Corbeil (Essonne)'), None, 'Couturière', 'AVF24 AVF25 AVF29 CBL3 CBL7 CBL15 CBL18 CBL19 CBL20 CBL21 CBL22 CBL23 CBL24', 'Geneviève Élisabeth à cinq ans en 1861, probablement Elisa à seize ans en 1872 et Élisabeth à trente ans en 1886. En 1891 les deux prénoms sont inversés et l’âge transcrit de 85 ans est impossible. En 1906 Geneviève, née en 1855 à Corbeil, est couturière à son compte chez son fils Armand. Contrôler les filiations sur les naissances de 1855 et 1878.'),
 (974507, 974373, True, 'Mathias', 'BOLAY', 'M', ('1860', 'Essonne, commune à vérifier'), None, '', 'AVF24 AVF25 AVF29 CBL1 CBL3 CBL4', 'Transcrit à un an en 1861 à Corbeil, juste après Geneviève Élisabeth. Naissance à vérifier à Corbeil et à Essonnes. Le premier Mathias, né en 1851, serait mort en 1852.'),
 (974508, 974374, False, 'Rose', 'FRITZ', 'F', ('2 FEB 1865', 'Corbeil (Essonne)'), None, 'Domestique puis journalière', 'AVE7 AVF16 AVF21 AVF22 AVP9 AVP10 AVP11 AVP12 AVC7 AVC8 AVC9 AVC11 CBL9 CBL10 CBL11', 'À dix-huit ans, elle épouse Pierre Maurice Hervé. Ses parents sont présents. On reconnaît sa signature en bas de la page de droite. À dix-neuf ans, elle accouche chez son père à Saint-Germain-sur-Avre. Deux recensements à contrôler sur image. En 1866 à Corbeil, la transcription donne à Rose quinze mois et la qualifie de fils. À Saint-Rémy en 1906, elle indique 1863 au lieu de 1865. Au décès de Georges Étienne à Provins en 1918, Rose Fritz et Pierre Maurice Hervé sont tous deux dits journaliers à Saint-Rémy-sur-Avre. La ligne précédente, celle de Jean, trois ans, porte la même mention de fils.'),
 (974509, 974374, False, 'Héloïse Prudence', 'FRITZ', 'F', ('7 DEC 1868', 'Corbeil (Essonne)'), ('1 AUG 1902', 'Le Mesnil-sur-l’Estrée (Eure)'), 'Ouvrière d’imprimerie puis brocheuse', 'AVE8 AVE9 AVF16 AVF21 AVF23 AVP1 AVP2 AVP3 AVP5 AVP6 AVP7 AVP13 AVC2', 'Elle épouse Jean Émile Lesueur en présence de ses parents. Le dernier témoin, Philippe Fritz, est dit oncle de la mariée. Elle signe Fritz Héloïse. Au Mesnil-sur-l’Estrée, l’acte de naissance de Cécile Jeanne précise le métier de sa mère en 1891. Le recenseur la dit brocheuse en 1896. À son décès à domicile à 33 ans, le garde champêtre et l’instituteur la disent sans profession particulière. L’acte rappelle son jour de naissance, ses parents et son mari. Son décès est rappelé au mariage de sa fille.'),
 (974510, 974374, False, 'Étienne Victor', 'FRITZ', 'M', ('26 DEC 1872', 'Saint-Rémy-sur-Avre (Eure-et-Loir)'), None, 'Typographe et imprimeur', 'AVE2 AVE10 AVE11 AVE8 AVF18 AVF19 AVF20 AVE12 AVE13 AVM1 AVF31', 'Le matricule 337 donne les prénoms, les parents et le métier du fils de Jean et Amélie, recensé en 1891. Son beau-frère Jean Émile Lesueur était déjà typographe en 1887. Appelé le 13 novembre 1894. En 1919, Étienne se retire au Mans. Les bans des 22 et 29 décembre 1895 annoncent son mariage avec Alexandrine Augustine Oursel, tisseuse de Saint-Rémy. Il fête ses 23 ans entre les deux publications. L’index oriente vers 1896. Le jour et le lieu des noces restent à vérifier. Le 12 mai 1897, Étienne présente son fils Marcel à la mairie de Mayenne. Il se déclare imprimeur et habite au Pavé Morin. Alexandrine est expressément désignée comme son épouse.'),
 (974511, 974386, True, 'Marie', 'MÜLLER', 'F', ('8 NOV 1857', 'Puttelange-aux-Lacs (Moselle)'), ('15 MAY 1913', 'Sarreguemines (Moselle)'), 'Commerçante', 'AVS1 AVS2 AVS4 AVS6 AVS15 AVS16 AVS17 AVS18 AVS22 AVS23 AVS24 AVS25 AVS26 AVS27 AVS28 AVS29 AVS31 AVS33 AVS38 AVS39', 'Les deux mariages donnent le même jour de naissance et les mêmes parents. En 1893, la veuve de Johann Fritz tient un commerce. Elle épouse Adam Merker, lui aussi horloger. Les deux dernières naissances donnent Maria Luise au lieu de Marie. Vérifier ce second prénom à Puttelange. En 1913, Adam déclare le décès de sa femme, veuve de Johann Fritz et fille du boulanger Michel Müller et de Barbe Houvig. Le second prénom revient en 1925 au mariage de Paula. Le filtre sur Michel Muller et Barbe Huvig fait ressortir les naissances de Marie en 1857 et Marguerite en 1859. Leur lien de sœurs est très probable.'),
])
unions.extend([
 (974371, 974498, 974499, None, None, 'AVR1 AVF3 AVF4'),
 (974372, 974490, 974500, '26 APR 1848', 'Saint-Rémy-sur-Avre (Eure-et-Loir)', 'AVR1 AVR2 AVR3 AVF2 AVF3'),
 (974373, 974501, 974491, '26 APR 1848', 'Saint-Rémy-sur-Avre (Eure-et-Loir)', 'AVR1 AVR2 AVR3 AVF1 AVF4'),
 (974374, 974494, 974502, '23 DEC 1854', 'Saint-Rémy-sur-Avre (Eure-et-Loir)', 'AVR1 AVR5 AVF6 AVF7 AVF8 AVE7 AVE8 AVE2'),
 (974375, 974503, 974511, '22 SEP 1884', 'Sarreguemines (Moselle)', 'AVS1 AVS2 AVS6 AVS4'),
])

# Familles Rollar et Bruhmuller. Pistes documentées séparément des lignées directes.
people.extend([
 (974512,966101,True,'Karl','ROLLAR','M',('14 JUL 1844','Schwarzenholz (Sarre)'),('1 FEB 1910','Schwarzenholz (Sarre)'),'Pâtre selon Schober, probablement mineur retraité sur le rôle de 1896','SWG30035 SWG30030 SHZMAN SHZF KBT382','Carl dans le rôle des pompiers, premier porte-lance. La liste imprimée donne les années 1844 et 1910. Rattachement probable à la famille de Maria Weis. Son oncle Karl est mort en 1858.'),
 (974513,None,False,'Katharina','KOCKLER','F',('7 JUL 1843','Schwarzenholz (Sarre)'),('25 APR 1910','Schwarzenholz (Sarre)'),'','SWG30036 SWG30035 SWG30033 KBT382','Deux dates de mariage chez Schober, le 6 février 1869 à Saarwellingen puis le 10 à Schwarzenholz. Selon ce relevé, elle survit 83 jours à Karl.'),
 (974514,974376,True,'Jacob Hermann','ROLLAR','M',('11 AUG 1881','Schwarzenholz (Sarre)'),('25 MAR 1955','Saarwellingen (Sarre)'),'Mineur','SWG30033 SWG30035 SWG30036','Les trois fiches de la même généalogie donnent ses parents. Le mariage avec Gertrud Weisgerber est à contrôler à Saarwellingen le 4 juin 1904.'),
 (974515,966101,True,'Apollonia','ROLLAR','F',('13 FEB 1850','Thalexweiler (Sarre)'),None,'','SWG18542 SWG30030','Sœur de Karl selon Schober. Chercher son mariage avec Mathias Jenal à Saarwellingen le 4 décembre 1875 pour vérifier les prénoms de sa mère.'),
 (974516,None,False,'Charles','CURE','M',('ABT 1899','New Jersey, États-Unis'),None,'Affûteur d’outils','MLD1 MLD18 MLD32 MLD41 MLD71 JMS3 CTN1 CTN2 MSO3', 'Gendre de Catherine au recensement de janvier 1920. Vingt ans, puis 51 en 1950. Il se prénomme Charles J. sur cette dernière feuille. L’index du journal signale un cinquantième anniversaire de mariage en novembre 1969. Le rapprochement suggère de chercher le mariage en 1919 sans en fixer le jour. En 1950, ligne 14, Charles est affûteur d’outils chez un fabricant de radios et de radars. Quarante heures sont inscrites pour la semaine de référence. L’entreprise n’est pas nommée. Un Charles Cure de Malden figure dans un répertoire avec une naissance le 2 mars 1899 et un décès en janvier 1982. Les deux âges sont compatibles. Le mariage devrait donner les parents à rechercher. Sur Russell Street en avril 1940, le mari de Catherine a 41 ans et vient du New Jersey.'),
 (974582,974401,True,'Leon Herbert','PARKER','M',('DEC 1883','Québec, Canada'),('1958',''),'Cultivateur','MLD72 MLD77 MLD76','Le fils de dix-sept ans en 1901 et le chef de la famille suivante en 1911 sont nés en décembre 1883. Le second se prénomme Leon H. Le relevé du cimetière donne Leon Herbert. En 1911, son épouse Pearl est née en 1887 selon la feuille. Le relevé indique 1877 pour Nora Pearl MacKenzie. Le mariage est nécessaire pour trancher.'),
 (974579,None,False,'Orville H.','PARKER','M',('1848','Québec, Canada'),('1927',''),'Cultivateur','MLD72 MLD73 MLD74 MLD75 MLD76 MLD77','Le recensement de Hatley donne le 1ᵉʳ juin 1848 et 52 ans. La seconde initiale se lit mal. Le relevé du cimetière donne Orville H., époux de Betsey Bowen. En 1901 Ethel est inscrite comme sa fille. En 1911, O. H. Parker est né en juin 1848 et a pour épouse Betsey A.'),
 (974580,None,False,'Betsey A.','BOWEN','F',('1850','Québec, Canada'),('1937',''),'','MLD72 MLD75 MLD76 MLD77','L’épouse d’Orville a 50 ans en 1901. Les années et le nom de naissance sont ceux du relevé de United Church Cemetery à Hatley. Il reste à vérifier par les baptêmes sa maternité envers Ethel et Mabel. Le recensement de 1911 donne septembre 1850.'),
 (974581,974401,True,'Mabelle Doris','PARKER','F',('15 APR 1892','Québec, Canada'),('9 FEB 1975',''),'','MLD72 MLD74 MLD76 MLD77','Mabel au recensement de 1901, huit ans au 31 mars et dix mois d’école. Le relevé de Hatley donne la même date de naissance à Mabelle Doris, épouse de Harold McClary. La filiation du recensement est donnée par rapport au chef du ménage. Mabel D., née en avril 1892, figure encore sous sa sœur Ethel F. en 1911.'),
 (974517,974401,True,'Ethel Florence','PARKER','F',('5 JAN 1889','Québec, Canada'),('26 MAR 1975',''),'','MLD11 MLD39 MLD49 MLD50 MLD72 MLD73 MLD74 MLD75 MLD76 MLD77 MLD79 MLD80 MLD81','De Hatley selon la notice de John. Les deux dates viennent du relevé de Saint James, où Ethel figure avec ses deux époux. À distinguer de sa fille Ethel. Ni le lieu ni la date des mariages ne sont établis. À Hatley, le ménage 35 du recensement de 1901 donne le même jour de naissance et la dit fille d’Orville. La maternité de Betsey est probable. Il faudrait lire le baptême. En 1911, Ethel F. a 22 ans et vit encore avec ses parents présumés et sa sœur Mabel D. La mention méthodiste en 1911 oriente la recherche du mariage vers Hatley. Le microfilm de Coaticook présente une lacune en 1913.'),
])
unions.extend([
 (974376,974512,974513,'6 FEB 1869','Saarwellingen (Sarre)','SWG30035 SWG30036'),
 (974377,974516,974270,None,None,'MLD1 MLD17 MLD18 MLD32'),
 (974401,974579,974580,None,None,'MLD72 MLD75 MLD76 MLD77'),
 (974378,974265,974517,None,None,'MLD11 MLD39 MLD49')
])

# Noms et années relevés sous les deux parents. Ne pas doubler une naissance
# lorsqu’un mariage ou un décès mentionne l’enfant une seconde fois.
people.extend([
 (974518,59,True,'Marie Virginie','GUÉPRATTE','F',('1848','Meurthe-et-Moselle'),None,'','MNC16 MNC17 MNC2','Absente du foyer 604. Naissance et baptême indexés sous les deux parents. Chercher à Vaucourt.'),
 (974519,None,False,'Jean Joseph','BARBIER','M',None,None,'','MNC2 MNC18 MNC19 MNC20','Époux de Marie Joséphine Guépratte selon le foyer 604 et le relevé de mariage. Les enfants sont à vérifier à Moncourt.'),
 (974529,None,False,'Jean Claude','HURON','M',None,None,'','JRF2 JRF14 JRF17','Premier époux de Jeanne Friche selon le foyer 588 de Juvrecourt, avec renvoi au foyer 802.'),
 (974530,None,False,'Christophe','BENEDIC','M',None,None,'','JRF2 JRF15','Second époux de Jeanne Friche selon le foyer 588, avec renvoi au foyer 124. Une fille Anne est indexée pour ce couple en 1803.'),
 (974531,974380,True,'François','HURON','M',('1784','Moselle'),None,'','JRF14 JRF2','Naissance et mention dans un relevé de décès sous les mêmes parents. Une seule fiche en attendant les actes.'),
 (974532,974380,True,'Jean Louis','HURON','M',('1786',''),None,'','JRF14 JRF2','Année tirée du relevé de son mariage en Meurthe-et-Moselle, origine à vérifier.'),
 (974533,974380,True,'Joseph','HURON','M',('1788','Moselle'),None,'','JRF14 JRF2','Naissance indexée avec les noms de Jean Claude Huron et Jeanne Friche.'),
 (974534,974380,True,'Barbe','HURON','F',('1790','Meurthe-et-Moselle'),None,'','JRF14 JRF2','Naissance indexée en Meurthe-et-Moselle. La commune reste à établir.'),
 (974535,974380,True,'Fille sans prénom','HURON','F',('1791','Moselle'),('1791','Moselle'),'','JRF14 JRF2','Le relevé signale une enfant mort-née sous les noms de Jean Claude Huron et Jeanne Friche.'),
 (974536,974381,True,'Anne','BENEDIC','F',('1803','Moselle'),None,'','JRF15 JRF2','Naissance proposée par le relevé au nom de Christophe Benedic et Jeanne Friche. Vérifier l’acte du second mariage de Jeanne.'),
 (974537,974383,False,'Marie Célina','CAMUS','F',('28 JUL 1869','Vandeléville (Meurthe-et-Moselle)'),None,'Probablement dentellière à Vandeléville en 1886','BCN3 BCN5 BCN8 BCN10 BCN14 MNC22 MNC21 MNC26 BCN13 BCM1 BCM2 BCM3 BCM4 BCM13 BCM5 BCM14 BCM15 BCM6 BCM7 VDC3 VDC1 VDC2 VDC4 VDC5 VDC8 VDC9 VDC19','Réintégrée dans la nationalité française le 4 septembre 1898 à la même date que la naturalisation de son mari. Le relevé du baptême à Vandeléville recoupe les prénoms et la date du décret. L’inventaire écrit Vaudeléville. Le mariage n° 23 confirme sa naissance et ses parents. Elle signe Célina Camus. Sept recensements du couple à Bar-le-Duc de 1901 à 1936. En 1911, un neveu habite chez eux. En 1886, les trois sœurs sont inscrites à la suite comme dentelières dans la transcription du recensement de Vandeléville. Celle de 1891 suggère la bonneterie, mais se trompe sur l’âge. Relire le manuscrit avant de conclure à un changement de métier.'),
])
for ident,g,sex,year in [
 (974520,'Charles Mansuy','M','1871'),(974521,'Edmond Joseph','M','1872'),
 (974522,'Marie Aline Justine','F','1875'),(974523,'Joseph Théophile','M','1877'),
 (974524,'Enfant sans prénom','U','1879'),(974525,'Émile','M','1880'),
 (974526,'Victor Edmond','M','1884'),(974527,'Eugène Joseph','M','1890'),
 (974528,'Marie Joséphine Anne','F','1894')
]:
    birth=(year,'Moselle')
    death=None
    refs='MNC19 MNC25' if year<='1880' else 'MNC20 MNC24'
    note='Naissance indexée en Moselle sous les noms de Jean Joseph Barbier et Marie Joséphine Guépratte. Chercher le registre de Moncourt.'
    if ident==974520:
        birth=('26 FEB 1871','Moncourt')
        refs+=' MNC21 MNC22 MNC23 MNC26 BCN1 BCN2 BCN4 BCN6 BCN7 BCN9 BCN13 BCM1 BCM2 BCM3 BCM4 BCM13 BCM5 BCM14 BCM15 BCM6 BCM7'
        note='Mécanicien, admis à domicile en 1896, naturalisé le jour où Marie Célina Camus est réintégrée en 1898. Les deux décrets le font naître à Moncourt le 26 février 1871. Le mariage n° 23 confirme cette date et le nom de ses parents, Jean Joseph Barbier et Marie Joséphine Guépratte, tous deux domiciliés à Moncourt. À Bar-le-Duc on le retrouve chez Durenne de 1901 à 1911 puis chez Dyckhoff en 1921, 1926 et 1931.'
    if ident in (974524,974527):
        note+=' Le décès figure également dans les relevés. Sa date reste à établir.'
    if ident==974528:
        refs+=' VS80'
        birth=('5 APR 1894','Moncourt')
        death=('14 SEP 1980','Dieuze')
        note='Nom, trois prénoms et année concordent avec le relevé de naissance. Le fichier Insee indique les dates et le décès n° 70 à Dieuze. Il ne donne pas les parents.'
    people.append((ident,974379,ident!=974520,g,'BARBIER',sex,birth,death,'Mécanicien' if ident==974520 else '',refs,note))
unions.extend([
 (974379,974519,974251,None,None,'MNC2 MNC18'),
 (974380,974529,974233,None,None,'JRF2 JRF17'),
 (974381,974530,974233,None,None,'JRF2 JRF15'),
 (974382,974520,974537,'21 FEB 1898','Bar-le-Duc','BCM1 BCM2 MNC21 MNC22 BCN13')
])

# Foyer Camus et Thomas. L’index ne donne à Auguste que le baptême.
people.extend([
 (974538,974384,True,'François Pierre','CAMUS','M',('10 JUL 1833','Fécocourt (Meurthe-et-Moselle)'),('21 DEC 1896','Vandeléville (Meurthe-et-Moselle)'),'Manœuvre à Vandeléville, selon le relevé de 1886','BCN17 BCN18 BCN14 BCM1 VDC4 VDC10','Naissance donnée par le relevé de son mariage à Vandeléville le 7 janvier 1862. Décès indiqué dans le mariage de sa fille Marie Célina, qui mentionne la production de son acte de décès. Le recensement transcrit à Vandeléville le donne comme manœuvre en 1886. En 1896 son épouse est inscrite comme manœuvrière.'),
 (974539,974385,True,'Marie Rose Félicienne','THOMAS','F',('8 MAR 1836','Vandeléville (Meurthe-et-Moselle)'),None,'Manœuvrière à Vandeléville selon le relevé de 1896','BCN16 BCN18 BCN17 BCN14 BCM1 BCM10 BCM9 VDC5 VDC10 VDC11 VDC6 VDC22','Le relevé du mariage donne la même date et les mêmes parents que celui du baptême. Elle assiste au mariage de sa fille et signe Félicienne Thomas. En 1911, Félicienne veuve Camus, née en 1836 à Vandeléville, habite chez son gendre présumé Lucien Bichet. Félicienne Thomas, née en 1836, est aussi recensée comme chef de ménage à Vandeléville en 1906. La Félicienne Camus du même âge inscrite à Bar-le-Duc comme épouse de Lucien cette année-là pourrait résulter d’une confusion entre mère et fille.'),
 (974540,974383,True,'Marie Félicie','CAMUS','F',('8 JUN 1862','Vandeléville (Meurthe-et-Moselle)'),None,'Dentellière selon les relevés de 1886 et 1891','BCN14 BCM1 BCM8 BCM9 BCM10 VDC17 VDC1 VDC6 VDC7 VDC22 VDC23','Baptisée le 9 juin selon le relevé. Très probablement la Marie Camus que le recenseur de 1911 dit née en 1863 à Vandeléville et épouse de Lucien Bichet, témoin au mariage de Célina. Sa mère vit avec eux. Le relevé du mariage retrouvé par les deux familles donne Marie Félicie, née en 1862. L’original reste à vérifier. La transcription de 1886 donne le même métier aux trois sœurs. Elle lit 14 ans pour Marie, qui en a vraisemblablement 24. En 1891, Marie Camus, 28 ans, dentellière, vit avec le sabotier Lucien Bichet à Vandeléville.'),
 (974541,974383,True,'Marie Adèle','CAMUS','F',('21 FEB 1864','Vandeléville (Meurthe-et-Moselle)'),None,'Dentellière selon le relevé de 1886','BCN14 BCM1 BCM11 BCM12 BCM13 BCM19 VDC18 VDC2 VDC13 VDC24 VDC25 EBL1','Baptisée le jour même selon le relevé. L’âge et les prénoms de la femme de Charles Joseph Legrand en 1901 concordent. En 1898 cet homme est désigné comme beau-frère de Célina. Vérifier les parents à leur mariage. Le 22 juillet 1915, l’acte de décès de Marc Auguste nomme sa mère, déjà décédée, sous le seul prénom de Marie. L’acte de naissance de Marc permettrait de contrôler le second prénom. En 1886 à Vandeléville, la transcription la donne dentellière. Le recensement de 1891 place Adèle auprès de Joseph et de deux fils. En 1906, celui de Bar-le-Duc inscrit Louise Adèle, née en 1863, avec les mêmes trois hommes. La naissance d’Émile Lucien est indexée pour Charles Joseph Legrand et Marie Adèle Camus.'),
 (974542,974383,True,'Auguste Eugène','CAMUS','M',None,None,'','BCN15','Le 12 mars 1866 est le jour du baptême. La date de naissance reste à retrouver.'),
 (974543,None,False,'Pierre Antoine','CAMUS','M',None,None,'','BCN17','Père de François Pierre selon le relevé de son mariage.'),
 (974544,None,False,'Marie Thérèse','POULET','F',None,None,'','BCN17','Mère de François Pierre selon le relevé de son mariage.'),
 (974545,None,False,'Pierre Joseph','THOMAS','M',None,None,'','BCN16 BCN18','Père de Marie Rose Félicienne selon les relevés de 1836 et 1862.'),
 (974546,None,False,'Anne Claire','PERRIN','F',None,None,'','BCN16 BCN18','Mère de Marie Rose Félicienne selon les relevés de 1836 et 1862.'),
])
unions.extend([
 (974383,974538,974539,'7 JAN 1862','Vandeléville (Meurthe-et-Moselle)','BCN17 BCN18'),
 (974384,974543,974544,None,None,'BCN17'),
 (974385,974545,974546,None,None,'BCN16 BCN18')
])

# Les deux sœurs Müller et les parents de Virginie Amélie Léger.
people.extend([
 (974547, None, False, 'Michel', 'MÜLLER', 'M', None, ('BEF 22 SEP 1884', 'Puttelange-aux-Lacs (Moselle)'), 'Boulanger', 'AVS1 AVS15 AVS18 AVS38 AVS41 AVS44', 'Michael en 1884, Michel en 1893. Au décès de Marguerite, deux métiers sont indiqués, Bäcker und Wirt, boulanger et aubergiste. À vérifier sur les registres, un mariage à Holving en 1855 et un décès à Puttelange en 1869 pour un Michel Muller né en 1816.'),
 (974548, None, False, 'Barbe', 'HOUVIG', 'F', None, ('BEF 22 SEP 1884', 'Puttelange-aux-Lacs (Moselle)'), '', 'AVS1 AVS15 AVS18 AVS21 AVS38 AVS41 AVS42 AVS43 AVS44', 'Barbara dans les trois actes. Le v de Houvig peut se lire r. Le relevé du décès retrouvé sous Houvig soutient cette lecture. Contrôler à Puttelange. Sous la graphie Huvig, les relevés conduisent à Holving en 1826 et à Puttelange en 1879. Jean Huvig et Élisabeth Weber seraient ses parents. Le mariage de 1855 doit encore le confirmer.'),
 (974549, 974386, True, 'Marguerite', 'MÜLLER', 'F', ('ABT 1859', 'Puttelange-aux-Lacs (Moselle)'), ('26 JAN 1919', 'Sarreguemines (Moselle)'), 'Rentière', 'AVS18 AVS19 AVS20 AVS13 AVS21 AVS15 AVS38 AVS39 AVS40', 'Margaretha dans la rectification du décès de Ferdinand, Margareta dans son propre acte. Veuve du sculpteur, elle meurt à trois heures du matin, à 60 ans. Les noms des deux parents et le lieu de naissance concordent avec ceux de Marie. Rechercher les deux naissances pour confirmer leur parenté. Les index font remonter sa naissance en 1859 et son mariage avec Ferdinand en 1882. Les deux recherches sur cette union renvoient au même événement.'),
 (974550, None, False, 'Ferdinand', 'LAROCHE', 'M', ('1856', 'Kédange-sur-Canner (Moselle)'), ('26 APR 1912', 'Sarreguemines (Moselle)'), 'Sculpteur', 'AVS13 AVS14 AVS18 AVS10 AVS2 AVS4 AVS11 AVS39 AVS40', 'Ferdinand Julien dans le bulletin de Kédange, fils de Pierre et d’Anne Jung. Très probablement le témoin de 1884 et le déclarant de 1892. La rectification de mai 1912 donne le prénom de son épouse. Un mariage à Puttelange en 1882 ressort des recherches aux noms des deux époux. Vérifier l’original.'),
 (974551, None, False, 'Adam', 'MERKER', 'M', ('FEB 1868', 'Unter-Mengelbach (Hesse)'), None, 'Horloger', 'AVS15 AVS16 AVS17 AVS27 AVS31 AVS32 AVS33', 'Fils de Georg Merker et Margaretha Wolf. Il signe après son mariage avec la veuve de l’horloger Johann Fritz. Son nom dans la table des décès de 1913 renvoie à celui de sa femme. Le 21 mai 1918, il signe au mariage de sa fille aînée, puis en 1925 il est toujours cité comme horloger.'),
 (974552, None, False, 'Joseph', 'LÉGER', 'M', ('ABT 1797', ''), None, 'Bûcheron puis journalier', 'AVE1 AVE5 AVE6', 'Deux Joseph Léger se présentent à la mairie en 1818, puis en 1832. Le fils a vingt ans et dix mois lors des noces et 35 ans quand il déclare Virginie Amélie.'),
 (974553, None, False, 'Marie Anne Radegonde', 'BRÉTIGNIÈRE', 'F', ('ABT 1797', ''), None, '', 'AVE1 AVE5 AVE6 AVR1', 'Marianne dans le mariage probable de 1818. La mère de la mariée porte le prénom Radegonde. Marie Anne Radegonde en 1832. Le relevé du mariage de sa fille à Saint-Rémy déforme le patronyme.'),
 (974554, 974388, False, 'Marie Stéphanie', 'MERKER', 'F', ('25 JAN 1894', 'Sarreguemines (Moselle)'), None, '', 'AVS22 AVS15 AVS30 AVS31 AVS32 MYT2 MYT3 MYT5 MYT6 MYT7 MYT8 MYT9 MYU3 MYU5 MYU6 MYU7 MFX1 MFX2 MFX3 MFX4 MFX5 MFX6 MFX7 MFF1 MFF2 MFF3 MFF8 MFF9', 'Le 1er février, l’horloger déclare sa fille née le 25 janvier à deux heures du matin. Maria Stefanie dans l’acte de mariage, le 21 mai 1918. Elle signe « Maria Maykemper geborene Merker ». Son père est témoin. À Détroit, deux fiches du 12 septembre 1937 donnent Saargemünd et le 25 janvier 1894. La première nomme sa belle-mère à Bad Kreuznach, à la même adresse que la mère de Heinrich. Le couple de 1950 à Eau Claire lui correspond très probablement. Maria S. y a 57 ans au lieu des 56 attendus. Dans l’index américain Flexoline, le numéro attribué à Maria Maykemper dans la résolution du 12 juin 1951 conduit à Maria Merker, année 1894, enregistrée dans le comté de Cook comme Johann H. Maykemper. Les deux noms recoupent la signature du mariage. La résolution approuve la suspension de leur expulsion. La suite du séjour reste à documenter.'),
 (974555, 974388, False, 'Anne Victorine', 'MERKER', 'F', ('21 FEB 1895', 'Sarreguemines (Moselle)'), ('24 JAN 1973', 'Strasbourg (Bas-Rhin)'), '', 'AVS23 AVS15 VS73', 'Anna Victorine dans le registre. Sa naissance, son mariage à Strasbourg en 1920 et son décès en 1973 figurent sur une seule page. Pourrait être Anna Merker, qui déclare le décès de Marguerite Müller en 1919. La déclarante ne donne ni âge ni filiation.'),
 (974556, 974388, False, 'Marguerite Joséphine', 'MERKER', 'F', ('2 APR 1896', 'Sarreguemines (Moselle)'), ('25 APR 1992', 'Sarreguemines (Moselle)'), '', 'AVS24 AVS15 MLE18', 'Margaretha Josephine. Décès lu dans la marge de l’acte de naissance. L’Insee confirme ses dates et son décès à 96 ans, acte n° 166.'),
 (974557, 974388, True, 'Barbe Madeleine Paula', 'MERKER', 'F', ('3 AUG 1897', 'Sarreguemines (Moselle)'), ('15 AUG 1993', 'Sarreguemines (Moselle)'), '', 'AVS25 AVS15 AVS33 AVS35 AVS36 ROS57', 'Barbara Magdalena Paula. Sa naissance et son décès sont inscrits sur la même feuille. Le père donne deux prénoms à son épouse, Maria Luise. Le registre du mariage donne Paula, elle signe « Pauline Bund née Merker ». L’Insee confirme ses trois prénoms et son décès à 96 ans, acte n° 306.'),
 (974558, 974388, True, 'Georges Alfred', 'MERKER', 'M', ('21 AUG 1900', 'Sarreguemines (Moselle)'), ('21 JAN 1988', 'Strasbourg (Bas-Rhin)'), '', 'AVS26 AVS15 PPI88', 'Georg Alfred. Comme pour Barbe, l’horloger appelle sa femme Maria Luise. Mention en marge du mariage à Strasbourg en 1923 et du décès en 1988.'),
])
unions.extend([
 (974386, 974547, 974548, None, None, 'AVS1 AVS15 AVS18'),
 (974387, 974550, 974549, None, None, 'AVS13 AVS18 AVS19 AVS20'),
 (974388, 974551, 974511, '29 JUL 1893', 'Sarreguemines (Moselle)', 'AVS15 AVS16 AVS17'),
 (974389, 974552, 974553, '24 JAN 1818', 'Bois-le-Roi (Eure)', 'AVE5 AVE6 AVE1'),
])

people.extend([
 (974559,None,False,'Pierre Maurice','HERVÉ','M',('18 JUL 1853','Eure-et-Loir'),None,'Domestique puis journalier','AVE7 AVP9 AVP12 AVC3 AVC7 AVC11','Domicilié à Dreux à son mariage avec Rose Fritz. En 1884, l’acte de naissance de son fils le dit domestique comme Rose. Revoir la désignation de son métier en 1883. Le charretier Maurice Hervé de Saint-Rémy, témoin au mariage de Cécile en 1907, a 53 ans, âge attendu. Parent de la mariée selon le registre, très probablement son oncle par alliance. Le recensement transcrit donne 1859 et Germauville. Conserver 1853 d’après le mariage. En 1918, le décès de Georges donne ses deux parents journaliers.'),
 (974560,None,False,'Jean Émile','LESUEUR','M',('27 MAR 1860','Le Plessis, Vert-en-Drouais (Eure-et-Loir)'),('15 AUG 1905','Le Mesnil-sur-l’Estrée (Eure)'),'Ouvrier typographe','AVE8 AVE9 AVP1 AVP2 AVP3 AVP5 AVP6 AVC2 AVC4 AVC5 AVC6 AVC20 AVC21 AVC22','Il a 26 ans lors de son mariage avec Héloïse Prudence Fritz. Il signe Émile Lesueur à la naissance de Cécile Jeanne. En 1901, le recenseur inverse les prénoms du père. Dans la colonne de l’employeur, un signe de répétition reprend Didot et Cie, écrit juste au-dessus. Veuf puis remarié à Alexandrine Eugénie Ledoigt. Il meurt à treize heures au Mesnil. Son frère Gaston Désiré, maçon, et son beau-frère Arsène Gustave Maillard, jardinier, sont les déclarants. En juillet 1903, son frère et son beau-frère signent déjà comme témoins de son remariage.'),
])
unions.extend([
 (974390,974559,974508,'10 JUL 1883','Saint-Germain-sur-Avre (Eure)','AVE7'),
 (974391,974560,974509,'3 FEB 1887','Saint-Germain-sur-Avre (Eure)','AVE8 AVE9'),
])

# Deux ménages au même numéro à Revere. Le journal précise la parenté entre les étages.
people.extend([
 (974561,None,False,'Anna','CHISHOLM','F',('ABT 1886','Pictou, Nouvelle-Écosse (Canada)'),None,'','MLD16 MLD20 NYB3 NYB5 MTU1 MLD112', 'En 1910, Anna a 24 ans. Daniel Chisholm est donné comme beau-frère du chef de famille. La notice de son mari en 1959 précise son nom de naissance. L’épouse est appelée Anna B. dans la requête de son mari en 1915. Elle est née à Pictou, en Nouvelle-Écosse, selon cette pièce. Au 17 Cottage en 1940, c’est l’épouse qui répond, d’après la croix entourée. Son âge, 51 ans, est inférieur de trois ans à celui attendu d’après 1910. Le lieu de naissance est le Canada anglophone.'),
 (974562,974392,False,'Harold B.','BRUHMULLER','M',('19 AUG 1909','Malden, Massachusetts, États-Unis'),('BEF 10 MAY 1983','Derry, New Hampshire, États-Unis'),'Responsable des travaux de peinture dans un arsenal de la marine','MLD16 MLD20 MLD47 MLD48 MLD54 NYB3 MTU2 MTU4 MLD112', 'Nourrisson en 1910, quarante ans en 1950. L’adresse de Malden concorde avec celle du fils d’August cité en 1959 et celle de l’index de la bibliothèque. Son décès est annoncé le 9 mai 1983. Son père donne le 19 août 1909 à Malden dans la requête du 29 septembre 1915. Peintre dans un arsenal de la marine dès 1940. La feuille de Malden donne 31 ans, contre 30 d’après la date de naissance fournie par son père. Même n° 11 de Byron Street et même épouse en 1950.'),
 (974577,974392,True,'Janet Anne','BRUHMULLER','F',('27 MAY 1913','Malden, Massachusetts, États-Unis'),None,'Secrétaire dans les assurances en 1940','MLD20 MLD65 MLD66 MLD69 MLD56 MLD57 MLD58 MLD16 MLD70 NYB3 MTU1 MTU4 MTU5 MTU6 MLD112', 'En 1959, le journal donne à August une fille, Janet Hoffman, au 202 Broadway. En 1950, on y lit Janet, 37 ans, épouse de Henry A. Hoffman. La joueuse de basket de Malden, surnommée Jan dans la promotion 1931-A, porte son prénom et son nom de naissance. Le rapprochement est très probable. Le mariage et la naissance permettraient de vérifier le second prénom et la filiation maternelle avec Anna Chisholm. Le relevé de l’arbre Tazer-Myers donne le 27 mai 1913 et le 7 février 2000. Elle aurait donc eu 36 ans en avril 1950, un de moins que sur la feuille. La requête signée par August en 1915 confirme le jour et le lieu de naissance de sa fille Janet. Cette pièce ne donne pas son deuxième prénom. La date de décès proposée reste à vérifier. En 1940, au 17 Cottage à Malden, la fille de 26 ans d’August est secrétaire dans les assurances, 42 heures la semaine du 24 au 30 mars. L’index lit Janet G. Bruckmiller et une confiserie. L’initiale reste incertaine. Les codes 236 et 80 permettent de contrôler le métier et le secteur.'),
 (974578,None,False,'Henry A.','HOFFMAN','M',('ABT 1907','Massachusetts, États-Unis'),None,'Commerçant dans un bazar','MLD65 MLD66 MLD67 MLD69 MLD34 MLD20','En 1950, à Malden, le mari de Janet a 43 ans. Le recenseur a noté 84 heures pour la semaine précédente, puis merchant et variety store. L’adresse de Janet concorde avec celle de la fille d’August en 1959.'),
 (974563,974392,False,'Joseph D.','BRUHMULLER','M',('ABT 1917','Massachusetts, États-Unis'),('BEF 1 JUN 2012',''),'Tôlier dans une usine de chauffage et de ventilation','MLD20 MLD43 MLD44 MLD59 MLD60 MLD61 MLD62 MLD63 MLD64 MTU1 MTU4 MLD112', 'Joseph a 33 ans à Revere en 1950. L’adresse concorde avec celle du fils d’August en 1959. La notice de Kenneth, qui le donne déjà décédé, nomme aussi Delphine. En 1935, son initiale D. et le domicile de son père au 17 Cottage Street permettent de reconnaître le Joe du lycée de Malden. En 1936, un second portrait écrit, sans photo, donne encore Joe, Browne et la même adresse. Une seule fiche conservée. Le naufrage au large de Revere et le livre prêté à Joe en 1935 sont une fiction des élèves. En 1940 il est déjà au 17 Cottage avec ses parents et sa sœur Janet. La mention de l’isolation des maisons et le code V9 renvoient à la construction. Le recenseur a noté quarante heures.'),
 (974564,974394,False,'Delphine','PATENAUDE','F',('ABT 1915','Massachusetts, États-Unis'),('BEF 30 NOV 2010',''),'Employée au comptoir d’un kiosque de plage','MLD43 MLD44 MLD55 MTU3 MLD112', 'Le 10 avril 1940, Delphine L., 25 ans, est déclarée fille de Joseph H. Patenaude, qui répond lui-même. Le recensement indique son emploi au comptoir d’un kiosque de plage. Le bilan de 1939 donne seize semaines travaillées et 90 dollars, tous employeurs confondus. En avril, elle cherche du travail. Le recensement ne précise pas le lien avec Clara C., épouse de Joseph. En 1950, Delphine habite la même maison que son père. L’avis de Robert en 2010 et celui de Kenneth en 2012 confirment les liens.'),
 (974568,974394,False,'Robert J.','PATENAUDE','M',('ABT 1935','Massachusetts, États-Unis'),('30 NOV 2010',''),'Ancien agent de patrouille de la MDC','MLD43 MLD55 MTU3', 'Le fils de Joseph a quinze ans en 1950. La notice de Robert J. Patenaude père, 75 ans, ancien habitant de Revere, cite Delphine Bruhmuller parmi ses sœurs. En 1940, il a cinq ans. Il est inscrit comme fils du chef du ménage à la ligne 27, cinq lignes sous sa sœur Delphine.'),
 (974565,974393,False,'Kenneth Joseph','BRUHMULLER','M',('ABT 1945','Massachusetts, États-Unis'),('1 JUN 2012','Phoenix, Arizona, États-Unis'),'Conducteur d’autocar et instructeur bénévole au musée des tramways','MLD43 MLD44 MLD45 MLD46 MLD51','Kenneth, cinq ans à Revere en 1950. Son grand-père Joseph Patenaude lui a transmis sa passion des tramways. Ne pas le confondre avec son fils homonyme, également cité en 2012.'),
 (974566,None,False,'Joseph','PATENAUDE','M',('ABT 1890','Canada'),None,'Conducteur de tramway à Revere','MLD43 MLD44 MLD52 MLD53 MTU3 MLD112', 'L’agent du recensement lui donne 60 ans et le place au-dessus des Bruhmuller. Le journal nomme le grand-père de Kenneth et précise son métier. La feuille de 1940 indique le lien de père à fille. En 1940, Joseph H., cinquante ans, répond au recenseur. Le foyer compte huit personnes, dont six enfants. Le métier de conducteur de tramway figure sur sa ligne, avec 48 heures de travail pour la semaine du 24 au 30 mars.'),
 (974567,None,False,'Charles Gerald Harvey','WHITCOMB','M',('1887',''),('1968',''),'','MLD49 MLD50','Les entrées Parker et Whitcomb se répondent dans le même relevé du cimetière de Hatley.'),
])
unions.extend([
 (974392,974264,974561,None,None,'MLD16 MLD20 NYB3'),
 (974400,974578,974577,None,None,'MLD65 MLD20'),
 (974393,974563,974564,None,None,'MLD43 MLD44'),
 (974394,974566,None,None,None,'MLD43 MLD44 MLD55 MTU3'),
 (974395,974567,974517,None,None,'MLD49 MLD50'),
])

# Les deux beaux-frères figurent au mariage de Célina. Vérifier les unions
# par les actes avant de lever les réserves sur les deux sœurs.
people.extend([
 (974569,None,False,'Charles Joseph','LEGRAND','M',('1865','Vandeléville (Meurthe-et-Moselle)'),None,'Chauffeur chez Durenne','BCM1 BCM11 BCM12 BCM19 VDC12 VDC21 VDC24 VDC25 VDC26 EBL1 EBL6 EBL7 EBL8 EBL9 EBL11 DUB1 DUB2 DUB3 DUB4 DUB5 DUB6 DUB7 DUB8 DUB9 DUB10 DUB11','Le témoin de 1898, 32 ans, est beau-frère de Célina. En 1901, même nom, même métier, 35 ans. Son épouse est inscrite Marie Adèle Camus. L’acte de décès de son fils Marc Auguste le nomme en toutes lettres avec feue Marie Camus. Le 19 juin 1865 correspond au baptême d’un Charles Joseph à Vandeléville. Joseph, cordonnier en 1891, paraît être le père de ce même foyer. En 1906, Charles Joseph est toujours chauffeur chez Durenne. En 1911 à Foug, un Charles Legrand de 1865 est pensionnaire avec un Émile de 1890. Le lieu de naissance commun et les deux années concordent. Écarter le Charles né à Paris. En 1921, le recensement de Foug donne à Charles Joseph Legrand la même année et le même village de naissance. Son épouse est transcrite Aline Hortense Legrand, puis Alice Hortense Dubiard en 1926. L’acte de naissance de Maurice Marcel Dubiard à Montereau donne les prénoms Hortense Aline et cite en marge le mariage à Foug avec Charles Joseph Legrand. Les époux y reconnaissent et légitiment Maurice. Le rapprochement avec le père de Marc et d’Émile est probable. Vérifier si l’acte de mariage de Foug le dit veuf de Marie Camus. À Montereau en 1911, Aline Galimard et son fils Raymond sont recensés ensemble. Leurs années de naissance et leur commune, Michery, correspondent au mariage de 1892.'),
 (974570,None,False,'Jean Baptiste Lucien','BICHET','M',('ABT 1861','Vandeléville (Meurthe-et-Moselle)'),None,'Sabotier à Vandeléville, manœuvre puis fondeur chez Durenne','BCM1 BCM8 BCM9 BCM10 VDC16 VDC20 VDC6 VDC7 VDC22 VDC23','Beau-frère de Célina et témoin à son mariage, 37 ans. La liste de 1906 donne 1861 et celle de 1911 donne 1860. Marie Camus et Félicienne, sa belle-mère, sont toutes deux présentes en 1911. Le relevé donne un baptême au 7 janvier 1861, sans jour de naissance. En 1881 comme en 1891, Lucien est inscrit sabotier dans les transcriptions de Vandeléville. Son épouse Marie est dentellière en 1891.'),
 (974571,974396,False,'Marc Auguste','LEGRAND','M',('11 FEB 1888','Vandeléville (Meurthe-et-Moselle)'),('20 JUL 1915','Châlons-sur-Marne'),'Commis de greffe civil en 1901, comptable en 1911','BCM16 BCM17 BCM18 BCM13 BCM11 BCM12 BCM1 BCM19 BCM20 BCM21 BCM22 VDC14 EBL1 EBL13','Auguste en 1896, Marie Auguste en 1901, Marc Auguste chez son oncle et sa tante en 1911 et dans le registre militaire. Le recrutement le donne fils de Charles Joseph et de feue Marie Camus, prénom suivant abrégé. La fiche Mort pour la France porte Marcel et Vaudeville. Les deux matricules, les dates et la 6ᵉ section d’infirmiers concordent. L’acte de décès n° 2588 rétablit Marc Auguste et Vandeléville. Célibataire et domicilié à Bar-le-Duc, il meurt le 20 juillet 1915 à 17 h à l’hôpital Saint-Étienne. La mention Mort pour la France figure en marge. En 1901, à treize ans, il est inscrit comme commis de greffe civil, n° 2483. Le nom de son employeur correspond très probablement au greffier Charles Victor Henry Caillotelle, domicilié rue Voltaire. À Vandeléville en 1891, un Auguste de trois ans figure juste au-dessus d’Émile. À Bar-le-Duc en 1906, le manuscrit donne Marc Auguste et les contributions directes en abrégé, alors que la transcription lit Marie Auguste Ledrand.'),
 (974572,974396,True,'Émile Lucien','LEGRAND','M',('1890','Vandeléville (Meurthe-et-Moselle)'),None,'Clerc d’huissier chez Driesbach en 1906','BCM11 BCM12 VDC15 VDC24 EBL1 EBL2 EBL5 EBL6 EBL7 EBL14','Émile dans le ménage Legrand en 1896, Émile Lucien, dix ans, en 1901. L’index des naissances de 1890 répond aux prénoms des deux parents. L’acte reste à lire. Le 1 R 1415 de Toul le situe en 1890 à Vandeléville, classe 1910, matricule 87. À Bar-le-Duc en 1906, la ligne 6975 inverse ses prénoms. Le nom de son patron correspond très probablement à l’huissier Henry Joseph Driesbach de la rue du Bourg. À Foug en 1911, Émile, ajusteur, et Charles, perceur, sont très probablement le fils et son père, tous deux pensionnaires chez Ernest Mangin.'),
])
unions.extend([
 (974396,974569,974541,None,None,'BCM1 BCM11 BCM12 BCM19 VDC12 VDC13 VDC24 VDC25 EBL1'),
 (974397,974570,974540,None,None,'BCM1 BCM8 BCM9 BCM10 VDC6 VDC7 VDC22 VDC23'),
])

# Les bans donnent les parents d’Alexandrine. L’acte de Mayenne nomme les deux époux.
people.extend([
 (974573,974399,False,'Alexandrine Augustine','OURSEL','F',('ABT 1874',''),None,'Tisseuse puis brodeuse','AVE13 AVM1 AVF30 AVF31','Tisseuse de 21 ans, elle habite avec son père à Saint-Rémy-sur-Avre en décembre 1895. Sa mère est déjà morte. En mai 1897, la naissance de Marcel la donne brodeuse de 22 ans à Mayenne, au Pavé Morin. Les deux âges concordent avec 1874, année donnée par l’index.'),
 (974574,974398,False,'Marcel Étienne','FRITZ','M',('11 MAY 1897','Mayenne (Mayenne)'),('18 OCT 1948','Lanvallay (Côtes-d’Armor)'),'','AVM1 AVM2 AVM3 AVM4 AVM6 TFD6 TFD7', 'Né au Pavé Morin le 11 mai à 21 h 30. Son père le présente le lendemain à 11 h 30. En marge, mariage le 6 mai 1924 au Mans et décès le 18 octobre 1948 à Lanvallay, alors dans les Côtes-du-Nord. La même date et le nom de Marcel en marge de la naissance de Juliette Renée Antoinette Théfenne à Fougères identifient son épouse. Piste à Dinan. Le 7 octobre 1939, un chef cuisinier nommé Marcel Fritz cherche une place. Il a le même âge que le mari de Juliette, 42 ans. En 1931, un cuisinier Marcel Fritz né en 1897 et son épouse Juliette née à Fougères en 1906 sont recensés ensemble à Dinan. L’index donne Marfenne au lieu de Mayenne. Vérifier le 25 rue de Brest pour identifier l’annonceur de 1939.'),
 (974575,None,False,'Louis Félix','OURSEL','M',None,None,'Journalier','AVE13','En décembre 1895, sa fille Alexandrine, tisseuse, habite avec lui à Saint-Rémy-sur-Avre. Les deux publications donnent les deux prénoms du père.'),
 (974576,None,False,'Amélie Antoinette','MALLET','F',None,('BEF 22 DEC 1895',''),'','AVE13 AVF30 AVF32','Les deux publications de décembre 1895 la disent décédée. La seconde permet de lire son nom sans la marque qui couvre une partie de la première.')
])
unions.extend([
 (974398,974510,974573,None,None,'AVE12 AVE13 AVM1 AVF31'),
 (974399,974575,974576,None,None,'AVE13')
])

# Les enfants nommés au mariage de 1889 et les actes de naissance de Paris.
people.extend([
 (974583,974408,False,'Jean Baptiste','HECTOR','M',('10 SEP 1859','Farschviller (Moselle)'),None,'Découpeur, journalier puis manœuvre','PMT9 PMT15 PMT11 PMT12 PMT13 PMT17 PMT18 PMT19 PMT22 PMT34 PMT35 PMT36 PMT37 PMT38 PMT39 PMT40 PMT41 PMT42 PMT43 PMT29 PMT30','Le mariage le dit journalier. Les naissances de 1887, 1888, 1890 et 1891 le disent découpeur. Le consentement de son père Mathias, cultivateur, est reçu par un notaire à Puttelange. En juillet 1891, il signe avec Nicolas Hector, oncle du petit Armand. Les parents sont alors dits journaliers. Il déclare le décès d’Albert Ernest Alexandre le 3 juillet 1887 dans le 19ᵉ arrondissement. Né à trois heures du matin, déclaré à onze heures. En 1893 il déclare le décès de Marguerite au 26 rue Duris. Le 23 mai 1896 à Vacon, son père est présent. Les annexes donnent son extrait de naissance et l’acte de décès de sa mère avec sa traduction. Manœuvre à Void, il déclare Lucien Marcel en 1901.'),
 (974584,974402,False,'Jean','HECTOR','M',('30 DEC 1879','Saint-Avold'),None,'','PMT9 PMT28 PMT32 PMT33','Le mariage le donne inscrit à Saint-Avold comme fils de Marguerite Muller. Premier des trois enfants reconnus et légitimés le 20 avril 1889. Sa naissance reste à lire. Un candidat convaincant à Void en 1931 est préparateur en pharmacie, né en 1879 à Saint-Avold, époux de Léontine Mailfert. La transcription de Briey en 1926 donne 1859. Vérifier la filiation au mariage du couple avant de réunir les foyers.'),
 (974585,974402,False,'Herminie','HECTOR','F',('26 FEB 1885','Paris 20ᵉ'),None,'','PMT10 PMT9 PMT14','Née Herminie Muller à une heure du matin au 6 rue des Amandiers. La sage-femme du numéro 8 déclare la naissance le lendemain. Mention de légitimation en marge le 21 avril 1889.'),
 (974586,974402,False,'Albert Ernest Alexandre','HECTOR','M',('30 MAY 1887','Paris 20ᵉ'),('2 JUL 1887','Paris 19ᵉ'),'','PMT15 PMT14 PMT9 PMT19 PMT20 PMT21','Né à onze heures du soir au 21 rue Duris. Reconnu le 1er juin par son père. Le mariage ne le cite pas parmi les trois enfants. À distinguer d’Albert Émile Jean Baptiste né en 1890. Son père signe l’acte qui donne les trois prénoms et la date du décès au 10 impasse du Montferrat, 33 jours après sa naissance.'),
 (974587,974402,False,'Émilie Marie Marguerite','HECTOR','F',('27 MAY 1888','Paris 20ᵉ'),('24 JUL 1970','Vaucouleurs (Meuse)'),'','PMT11 PMT9 PMT14 PMT28 PMT29 PMT30 PMT34','Née au 21 rue Duris à onze heures du soir, reconnue par son père le lendemain. Le mariage des parents et le décès figurent en marge. Le témoin Jean Muller est découpeur au 6 rue des Amandiers. La sœur de Lucien, recensée à Void en 1931, est très probablement elle. Les prénoms usuels, les années et lieux de naissance et le remariage du père concordent. Le registre ne précise pas le jour de naissance d’Émilie.'),
 (974588,974402,False,'Albert Émile Jean Baptiste','HECTOR','M',('19 JUN 1890','Paris 20ᵉ'),('7 SEP 1890','Paris 20ᵉ'),'','PMT12 PMT14 PMT17','Né à une heure du matin au 26 rue Duris. Son père le déclare le 21 juin. Son grand-père Bernard Muller, journalier de 70 ans à cette adresse, déclare le 8 septembre la mort de la veille.'),
 (974589,974402,False,'Armand Ernest Christophe','HECTOR','M',('26 JUN 1891','Paris 20ᵉ'),('17 JUL 1891','Paris 20ᵉ'),'','PMT13 PMT14 PMT18','Au 26 rue Duris. La table indique le 27 juin. L’acte commence le 28 et précise que la naissance remonte au 26. Mort à trois semaines, la veille de la déclaration de son père et de son oncle Nicolas Hector.'),
 (974590,None,False,'Adèle Angéline','LECLERE','F',('18 FEB 1868','Paris 10ᵉ'),None,'Blanchisseuse','PMT16 PMT8','Comme sa mère Rosalie, elle est blanchisseuse. Fille de Jean, ouvrier en paillassons. Mariée quatre jours avant ses dix-sept ans. Divorce mentionné en marge du mariage. Sa naissance porte en marge un autre mariage en 1913.'),
])
unions.extend([
 (974402,974583,902135,'20 APR 1889','Paris 20ᵉ','PMT9 PMT10 PMT11'),
 (974403,902137,974590,'14 FEB 1885','Paris 20ᵉ','PMT8')
])

# Les mariages des filles Merker et les deux unions de Juliette Théfenne.
people.extend([
 (974740,None,False,'Bernhard Friedrich Michael','MAYKEMPER','M',None,None,'Commerçant','AVS31','Père du technicien Johann Heinrich Friedrich. Les trois prénoms sont lus sur le mariage de son fils, à contrôler dans l’acte de naissance de 1896. Le mot Kaufmann est suivi du nom de la mère. Rien ne permet encore de lui attribuer les commerces des annuaires.'),
 (974741,None,False,'Maria Jakobine','','F',None,None,'','AVS31 MYT7 MYT8 AVK8 AVK12','Mère de Johann Heinrich Friedrich. Son nom de naissance pourrait se lire Fels. Vérifier la première lettre dans l’acte de naissance de son fils à Kreuznach le 7 janvier 1896. Les deux fiches de Détroit indiquent pour la mère de Heinrich et la belle-mère de Maria le 39 de la Salinenstraße à Bad Kreuznach en 1937. Son prénom manque. Deux Maria sont inscrites dans l’annuaire de 1943.'),
 (974591,974540,False,'Johann Heinrich Friedrich','MAYKEMPER','M',('7 JAN 1896','Kreuznach (Allemagne)'),None,'Technicien · Ingénieur','AVS30 AVS31 AVS32 MYT1 MYT2 MYT3 MYT4 MYT5 MYT6 MYT7 MYT8 MYT9 MYU1 MYA1 MYA2 MYA3 MYA4 MYA5 MYA6 MYA7 MYU2 MYU3 MYU4 MYU8 MYU5 MYU6 MYU7 MYB1 MYB2 MYB3 MYB4 MYB5 MYB6 MYB7 MFX1 MFX2 MFX3 MFX4 MFX5 MFX6 MFX7 MFF1 MFF2 MFF3 MFF4 MFF5 MFF6 MFF7 MFF8 MFF9 MFF10 MFF11 MFF12 MFF13 MFF14 MFF15 MFF16 MFF17 MFF18', 'Domicilié à Kreuznach au mariage de 1918. Date et lieu de naissance d’après le mariage. À Détroit en 1937 avec Maria, il est ingénieur. Sa mère vit au 39 de la Salinenstraße. Très probablement le Johann Heinrich Maykemper de Francfort dont parle Flugsport en 1927. Vérifier par le registre domiciliaire. Les brevets américains ne donnent ni date ni lieu de naissance. Henry F. et Maria S. à Eau Claire en 1950 sont un rapprochement très probable. L’index new-yorkais des déclarations d’intention ne prouve aucune naturalisation. Dans les annuaires de Francfort, le bureau d’aviation de 1923 et le 322 Marbachweg en 1936 recoupent les adresses des listes de voyageurs. Un Maykemper de Francfort figure parmi les inscrits au tour aérien de 1925, sans départ établi. Le numéro de John Henry dans la résolution de 1951 renvoie à Johann H. Maykemper né en 1896, enregistré dans le comté de Cook. Au n° 83 d’une première liste de 1925, un Maykemper de Francfort engage un B.A.G. E. 2 à moteur Blackburne. Ne pas l’identifier à la voiture de 1926. Le reportage de Flight à Berlin conforte l’absence au départ du n° 607. La cause en est inconnue.'),
 (974592,None,False,'Charles','BUND','M',('16 NOV 1887','Sarreguemines (Moselle)'),('9 AUG 1985','Sarreguemines (Moselle)'),'Mécanicien','AVS33 AVS34 AVS36 AVS37 AVS35 RMB1','Déclaré Karl le 17 novembre par Joseph Bund. Sa naissance porte en marge son mariage avec Barbe Madeleine Paula Merker et son décès. Il signe Charles au mariage. Le fichier Insee de 1985 ne donne aucun décès correspondant. Le 9 août repose sur la mention en marge. Charles Jacob Bund, né à Zinswiller en 1891 et mort à Strasbourg, est un homonyme.'),
 (974730,974570,False,'Louis Gustave','THÉFENNE','M',('4 MAR 1878','Chemazé (Mayenne)'),None,'Comptable','AVM4 AVT1 AVT2 AVM7 CHMZ1 CHMZ2 CHMZ3 CHMZ4 CHMZ5 CHMZ8 GAT1 GAT2 TEIL2 GAT20 GAT21 TFD12 TFD13 TFD14', 'Il présente ses trois enfants à Fougères et signe les trois actes. Il a 28 ans en décembre 1906, 37 en mai 1915 et 38 en avril 1917. Naissance le 4 mars à 19 h 30, déclaration le 5. La table donne le 24 mars, en désaccord avec l’acte et la suite des numéros. Deux mariages en marge, à Dinan le 11 août 1903 puis à Fougères le 11 août 1925. La publication du 1ᵉʳ août 1925 nomme Marie Lappert, débitante à Fougères. L’acte de mariage doit encore confirmer ses prénoms et sa filiation. Très probablement le petit Louis de huit ans chez ses parents à Teillé en 1886 et celui de treize ans à Dinan en 1891. Le relevé du mariage de 1903 donne son lieu de naissance et ses parents.'),
 (974731,974581,False,'Louisa Victorine Marie','PLANCHETTE','F',('31 JAN 1883','Dinan (Côtes-d’Armor)'),None,'Couturière','AVM4 AVT1 AVT2 AVM7 CHMZ1 CHMZ6 CHMZ9 GAT2 GAT3 GAT10 GAT11 GAT18 GAT19 TFD13 TFD14 TFD15 TFD16', 'Louisa en 1906 et 1917, Louise en 1915. L’acte de Juliette la dit sans profession. Elle est couturière dans les actes d’Odette et de Raymond. Les âges de 23, 32 et 34 ans situent sa naissance à la fin de 1882 ou au début de 1883. La marge de la naissance de son époux donne Dinan et le 11 août 1903. Le relevé de naissance et celui du mariage de 1903 donnent les deux mêmes parents. Le 31 janvier 1883 concorde avec les trois âges à Fougères. L’année 1882 de la transcription de 1921 est en désaccord. Relire l’acte de naissance. L’index du recensement de Fougères en 1906 donne 1883. Une Louisa Planchette née vers 1883 apparaît dans les tables de successions de la Sarthe, recherche au Mans en 1922. Une piste dans la presse associe aussi son nom à Théfenne cette année-là. Contrôler la table et l’acte avant d’en déduire une date de décès.'),
 (974732,974530,False,'Odette Simonne','THÉFENNE','F',('11 MAY 1915','Fougères (Ille-et-Vilaine)'),('15 DEC 2008','Bohars (Finistère)'),'','AVT1 AVT3 AVT4 CHMZ11','Née à cinq heures du matin au 30 rue de Sévigné. Son père la présente à seize heures. Le 20 mai 1933, neuf jours après ses dix-huit ans, elle épouse André Baron à Dinan. La mention en marge donne la date, le journal le domicile des époux. Au Mans en 1921 selon l’index du recensement, sur la page qui suit celle de Juliette.'),
 (974733,974530,False,'Raymond Paul Roger Louis','THÉFENNE','M',('21 APR 1917','Fougères (Ille-et-Vilaine)'),('9 JAN 1973','Montauban (Ille-et-Vilaine)'),'','AVT2 AVT5 CHMZ12','Né à trois heures du matin au 30 rue de Sévigné. Son père le présente à dix heures. La mention en marge de l’acte de naissance et le fichier des décès donnent le 9 janvier 1973 à Montauban, aujourd’hui Montauban-de-Bretagne. Au Mans en 1921 selon l’index du recensement, à la suite de sa sœur Odette.'),
 (974593,974530,False,'Juliette Renée Antoinette','THÉFENNE','F',('12 DEC 1906','Fougères (Ille-et-Vilaine)'),('28 JUN 1982','Rennes (Ille-et-Vilaine)'),'','AVM4 AVM1 AVM5 CIN1982 AVM7 AVT1 AVT2 CHMZ1 CHMZ7 CHMZ10 TFD6 TFD7', 'Née à dix heures et déclarée à seize heures par son père, comptable. Les mentions en marge de trois naissances confirment les mariages avec Marcel Fritz puis André Piron. Renée dans les actes, Reine dans le fichier de l’Insee. Les dates et les lieux de naissance et de décès coïncident. À Dinan en août 1903, le journal annonce le mariage de Louis Théfenne, employé de commerce à Fougères, et Louise Planchette. Le 11 août 1903 et le nom de Planchette figurent en marge de la naissance de son père à Chemazé. Sa sœur Odette et son frère Raymond sont nés eux aussi à Fougères. Leur mère Louisa Victorine Marie Planchette est appelée Louise sur l’acte d’Odette. Recensements probables à Fougères en 1911 et au Mans en 1921. L’index du Mans donne Thébenne pour Juliette et sa mère. Le même prénom, la même année et le même lieu de naissance figurent au recensement de Dinan en 1931 pour Juliette, épouse du cuisinier Marcel Fritz.'),
 (974594,None,False,'André Pierre','PIRON','M',('17 MAR 1922','Médréac (Ille-et-Vilaine)'),('19 JAN 1990','Rennes (Ille-et-Vilaine)'),'','AVM5 AVM4 PPI90','La mention du mariage avec Juliette Renée Antoinette Théfenne figure en marge de son acte de naissance, dressé le 18 mars.'),
])
unions.extend([
 (974540,974740,974741,None,None,'AVS31'),
 (974404,974591,974554,'21 MAY 1918','Sarreguemines (Moselle)','AVS31 AVS32 AVS30'),
 (974405,974592,974557,'30 SEP 1925','Sarreguemines (Moselle)','AVS33 AVS36 AVS34 AVS35'),
 (974530,974730,974731,'11 AUG 1903','Dinan (Côtes-d’Armor)','GAT2 CHMZ1 AVM7'),
 (974406,974574,974593,'6 MAY 1924','Le Mans (Sarthe)','AVM1 AVM4'),
 (974407,974594,974593,'9 JUN 1950','Rennes (Ille-et-Vilaine)','AVM4 AVM5'),
])

# Deux Elisabeth possibles. Seul l’acte de 1831 attribue des parents à l’enfant.
people.extend([
 (974220,974320,False,'Elisabeth','MOHR','F',('16 MAY 1831','Schwarzenholz (Sarre)'),None,'','SM1831','Née à neuf heures du matin, déclarée à quinze heures par son père. Elle aurait eu 27 ans et 18 jours à la naissance de Jacob, dont la mère est dite âgée de 26 ans. Identité possible, à vérifier.'),
 (974221,None,False,'Peter','MOHR','M',None,None,'Cultivateur','SM1831','Père et déclarant d’Elisabeth, domicilié à Schwarzenholz. Il signe le 16 mai 1831. Le rapprochement avec le Peter né en 1794 reste à vérifier.'),
 (974222,None,False,'Barbara','WOLF','F',None,None,'','SM1831','Épouse de Peter Mohr et mère d’Elisabeth. Le registre de 1831 lui donne 25 ans et la domicilie à Schwarzenholz. Lecture probable du patronyme Wolf.'),
])
unions.append((974320,974221,974222,None,None,'SM1831'))
relations.append((101,974220,'Identité possible','Identité possible','SM1831 SM1858 SM18821'))

# Juvrecourt. Le foyer 588 compte aussi Elisabeth (225), déjà dans l’ascendance.
JUVREC='Juvrecourt (Meurthe-et-Moselle)'
for ident,g,sex,b,d in [
 (974230,'Christophe Alexis','M','27 JAN 1755',None),
 (974231,'Pierre','M','27 APR 1756','18 AUG 1756'),
 (974232,'Anne Marie','F','12 NOV 1757',None),
 (974233,'Jeanne','F','30 NOV 1759','29 AUG 1817'),
 (974234,'François','M','2 MAY 1762',None),
 (974235,'Jean Louis','M','15 SEP 1764',None),
 (974236,'Catherine','F','18 NOV 1768',None),
 (974237,'Nicolas','M','27 NOV 1770','24 OCT 1777'),
 (974238,'Césaire','M','10 SEP 1773','13 AUG 1777'),
 (974239,'Joseph','M','SEP 1775','28 JAN 1776'),
 (974240,'Marguerite','F','17 MAY 1777','2 JAN 1778'),
]:
    info={
        974233:'Le foyer 588 indique 1759, puis deux unions, avec Jean Claude Huron et Christophe Benedic. Des arbres placent sa naissance en 1762. Les index de naissance et de baptême appuient 1759, sans établir à eux seuls que cette fille a vécu jusqu’en 1817.',
        974236:'Le foyer 588 cite Joseph Royer, renvoi au n° 1374.',
        974239:'Le foyer 588 porte le 7 septembre, le relevé Strauss le 8. Vérifier naissance et baptême avant de retenir un jour.',
    }.get(ident,'Fratrie d’Elisabeth Friche selon le foyer 588. Vérifier dans le registre paroissial de Juvrecourt.')
    codes='JRF2 JRF10'+{974233:' JRF12 JRF13 JRF14 JRF15 JRF17',974239:' JRF11'}.get(ident,'')
    death=(d,'Bezange-la-Petite' if ident==974233 else JUVREC) if d else None
    people.append((ident,225,True,g,'FRICHE',sex,(b,JUVREC),death,'',codes,info))

# Moncourt. Les deux Nicolas font l’objet de lignes distinctes. Ne pas ajouter Christienne une seconde fois.
for ident,g,sex,b,info in [
 (974241,'Nicolas','M','18 FEB 1698','Première des deux mentions de Nicolas, sous la date du 18 février 1698.'),
 (974242,'Nicolas','M','25 OCT 1702','Seconde mention de Nicolas. Le relevé ne dit pas ce qu’est devenu le premier enfant de ce prénom.'),
 (974243,'Thomas','M','2 NOV 1703','Même date que Georges. Vérifier les baptêmes avant de parler de jumeaux.'),
 (974244,'Georges','M','2 NOV 1703','Même date que Thomas. La gémellité reste à établir.'),
 (974245,'Marguerite','F','ABT 1707','Foyer 39, épouse de Joseph Antoine, n° 17. Hubert Betting propose vers 1709 et écrit Loubelle pour la mère.'),
 (974246,'Étienne','M','13 JUL 1709','Le foyer 39 le place après Marguerite et avant Anne.'),
 (974247,'Anne','F','22 DEC 1710','Foyer 39, épouse de Joseph Breton, n° 224. Le relevé Strauss la situe en 1711.'),
 (974248,'Barthélémy','M','ABT 1713','Seul des dix enfants pour lequel le foyer 39 indique une date de décès sur la page consultée.'),
 (974249,'Pierre','M','6 APR 1715','Le foyer 39 le dit époux de Barbe Janin et renvoie au n° 41.'),
]:
    where='Moncourt' if not b.startswith('ABT') else ''
    codes='MNC1'+{974243:' MNC10',974244:' MNC10',974245:' MNC4',974247:' MNC3'}.get(ident,'')
    people.append((ident,935,True,g,'BAGARD',sex,(b,where),('10 DEC 1726','Moncourt') if ident==974248 else None,'',codes,info))
people.extend([
 (974250,59,True,'Augustine','GUÉPRATTE','F',('ABT 1845',''),None,'','MNC2 MNC16 MNC17','Deuxième fille du foyer 604, renvoi au n° 605. Marie Justine, indexée en 1844, pourrait être une autre fille ou la même sous un autre prénom. Chercher le devenir des deux avant de les compter séparément.'),
 (974251,59,True,'Marie Joséphine','GUÉPRATTE','F',('23 DEC 1849','Vaucourt (Meurthe-et-Moselle)'),None,'','MNC2 MNC16 MNC17 MNC18 MNC19 MNC20','Le foyer 604 la donne pour épouse de Jean Joseph Barbier, n° 100. Vérifier la naissance dans le registre de Vaucourt. La recherche par les deux parents retrouve aussi le mariage en Moselle. Les neuf enfants proposés restent à contrôler.'),
 (974252,59,True,'Joseph','GUÉPRATTE','M',('MAR 1837','Meurthe-et-Moselle'),None,'','MNC5 MNC6 MNC2 MNC12 MNC13 MNC14','Frère probable de Marie Sophie. Deux notices du même auteur donnent le 8 mars à Vaucourt. La carte des résultats en 1837 avec les deux parents pointe vers Emberménil, lieu de travail des parents en 1836. Vérifier les deux registres et le mariage de Xanrey avant de préciser le jour et la commune.'),
 (974253,None,False,'Joseph','ANTOINE','M',None,None,'','MNC1 MNC4','Le foyer 39 nomme le mari de Marguerite. La date de mariage vient du relevé d’Hubert Betting.'),
 (974254,None,False,'Joseph','BRETON','M',None,None,'','MNC1 MNC3','Le foyer 39 nomme le mari d’Anne. Le jour du mariage est donné par Jean Louis Strauss.'),
 (974255,None,False,'Rosalie','DEVOGE','F',None,None,'','MNC5 MNC6 MNC14','Épouse proposée de Joseph Guépratte dans deux notices du même auteur. Le mariage ressort en 1863 avec les noms des deux parents de Joseph.'),
])
unions.extend([
 (974330,974253,974245,'30 JAN 1731','Moncourt','MNC4'),
 (974331,974254,974247,'12 JAN 1732','Moncourt','MNC3'),
 (974332,974252,974255,'24 NOV 1863','Xanrey','MNC5 MNC6 MNC14'),
])

# Malden. La famille américaine reste séparée de la fille née à Falck.
MALDEN_MA='Malden, Massachusetts, États-Unis'
MANHATTAN_NY='Manhattan, New York, États-Unis'
people.extend([
 (974260,None,False,'Catherine','LIDENGER','F',None,('16 JAN 1925','Massachusetts, États-Unis'),'','MLD30 MLD18 MLD14 MLD1 MLD6 MLD4 MLD12 MLD15 MLD32 MLD33 MLD40 BFL1 BFL3 BFL4 BFL5 BFL6 BFL7 BFL8 BFL9 NYB2 NYB3 MLD27 BFL13 BFL14', 'Lidenger dans le certificat du fils Julius, Ledinger dans la presse au décès de William N. Le journal situe sa mort à l’hôpital de Melrose, les avis la situent à Malden. L’identité avec Anne Catherine Leidinger de Falck reste à établir. La colonne de naissance donne l’Allemagne en 1900 et 1910, puis la France en 1920. On lit aussi France pour la mère de Catherine Cure en 1950. Aucune de ces indications ne précise la commune. En 1910 elle déclare onze enfants, dont neuf en vie. Deux décès précoces dans les relevés lorrains rendraient ce compte possible, le cas de Frédéric en 1892 reste sans confirmation. Katharina Leidinger apparaît dans deux naissances en Moselle en 1885 et 1886. Pour identifier les deux femmes, il manque une pièce américaine donnant la commune ou les parents.'),
 (974261,None,False,'William','BRUHMULLER','M',None,('JUN 1913','Massachusetts, États-Unis'),'','MLD30 MLD7 MLD8 MLD9 MLD14 MLD15 MLD1 MLD32 BFL1 BFL10 BFL11 BFL12 NYB2 BFL13 BFL14', 'Le journal annonce son décès à Roxbury et son inhumation à Holy Cross. Son fils Julius rentre de Saratoga. En 1920 le père de Catherine Cure est inscrit comme né dans le Michigan, en désaccord avec l’Allemagne en 1910 et en 1950. Le prénom et l’âge concordent avec Guillaume de Falck. Le relevé de Moyeuvre donne Guillaume Jean Philippe. Le départ familial reste une hypothèse. Dans les deux actes de naissance de Moyeuvre, le mineur signe Wilhelm Brühmüller. Son identité avec William reste à établir.'),
 (974262,974333,False,'Julius J.','BRUHMULLER','M',('BET 1887 AND 1888','Michigan, États-Unis'),('21 NOV 1938',MANHATTAN_NY),'','MLD30 MLD14 MLD15 MLD17 MLD10 MLD8 NYB3 YCK1 YCK2 YCK3 YCK4', 'Le recensement de 1900 donne octobre 1887. Le certificat de Manhattan donne le 23 octobre 1888 et nomme William et Catherine Lidenger. À Malden, le journal lui donne 51 ans. Bijoutier en 1910, puis directeur du Royal Victoria à Nassau. Son frère William N. organise les obsèques. Un Julius J. Bruhmuller de Malden, steward, témoigne dans la demande de naturalisation de son frère présumé August en 1915. Un Julius J. Bruhmuller dirige le Yountakah Country Club en 1926. L’annuaire de 1927 donne Julia J. au même poste. En 1928, il signale le départ de Julius pour Buffalo. Le nom et le métier concordent avec le directeur d’hôtel. Vérifier la jonction par une notice de Buffalo ou de Nassau.'),
 (974263,974333,False,'William N.','BRUHMULLER','M',('1891','Michigan, États-Unis'),('7 APR 1941','Boston, Massachusetts, États-Unis'),'','MLD14 MLD15 MLD17 MLD18 MLD30 MLD1 MLD89 MLD90 MLD91 MLD111 MLD112 MLD113 FWB1 FWB2', 'Le journal du 8 avril 1941 le dit né à Au Sable et mort la veille à Boston. Ancien soldat du 3ᵉ régiment provisoire à Camp Hancock, il a été conducteur de tramway puis vendeur de combustible. Au verso du certificat de Julius en 1938, William N. est désigné comme son frère, au 198 Broadway à Malden. En 1920, entre Anna et Frances, le vendeur de la ligne 22 a 28 ans. Son avis de décès distingue son fils William N. Jr et un petit-fils William N. III. Au 72 Commonwealth Avenue, William se déclare concierge de pension en avril 1940. L’adresse de Boston et la naissance au Michigan concordent avec le journal de 1941. L’âge diffère d’environ un an. Le journal de 1914 appelle le père de Francis William « Wm H ». L’arbre partagé propose William Nicholas. Vérifier le mariage de Boston du 1er octobre 1911 et l’acte de décès de l’enfant.'),
 (974264,974333,False,'August Joseph','BRUHMULLER','M',('2 FEB 1884','Lorraine, alors allemande'),('22 MAR 1959','Malden, Massachusetts, États-Unis'),'Contremaître à l’arsenal de Charlestown','MLD14 MLD16 MLD17 MLD19 MLD20 MLD43 MLD47 MLD60 MLD65 NYB1 NYB2 NYB3 NYB4 NYB5 BFL5 MLD25 MLD26 MLD27 MTU1 MTU4 MLD112', 'Augustus dans le journal de 1944. Son guide pour la découpe des bouchons de bois est décrit par le Malden Evening News. Février 1884 selon le recensement de 1900. Le journal du lundi 23 mars 1959 situe la mort au dimanche précédent, soit le 22 par déduction. Parmi ses enfants, Harold et Joseph sont identifiables en 1950 par le nom et les deux domiciles indiqués en 1959. L’avis nomme également une fille, Janet Hoffman, au 202 Broadway. Cette adresse concorde avec le recensement de 1950, où elle a 37 ans. Né le 2 février 1884 selon ses déclarations de 1913 et 1915. Le lieu transcrit Lotheringer renvoie vraisemblablement à la Lorraine. Sa dernière résidence avant la traversée semble se lire Moyeuvre Grand. Un relevé de Falck donne un Auguste en 1884. La commune de naissance reste à prouver. Naturalisé à Boston le 21 février 1916. Le navire et le jour déclarés ne concordent pas parfaitement avec le manifeste du Westernland. Le 11 avril 1940 à Malden, on retrouve au 17 Cottage un August J. de 56 ans, né en Lorraine, qui travaille le bois dans un arsenal de la marine. Il a fait quarante heures la semaine du 24 au 30 mars.'),
 (974265,974333,False,'John','BRUHMULLER','M',('NOV 1880','Alsace-Lorraine'),('1 DEC 1941','Coaticook (Québec), Canada'),'Directeur d’une fabrique de tuyaux d’incendie','MLD6 MLD10 MLD11 MLD17 MLD23 MLD35 MLD36 MLD39 MLD82 MLD83 MLD84 MLD85 MLD86 MLD87 MLD88 BFL3 MLD27 NYB2 BQE1 BQE2 BQE3', 'La nécrologie de Sherbrooke le présente comme directeur d’une fabrique de tuyaux d’incendie à Coaticook. Novembre 1880 en Alsace-Lorraine selon le journal. Son emploi et ses liens familiaux sont documentés, la date d’installation à Coaticook reste à établir. Dans les annuaires textiles, la maison de Malden renvoie à Montréal en 1913 et 1914, puis à Coaticook en 1915. Ces notices décrivent la fabrique sans nommer son directeur local. Jean à Falck en 1880 et Johann, six ans, sur le Westernland en 1886 sont deux pistes concordantes. Son lieu exact de naissance manque. En 1941 ses fils John et Edwin K. sont nommés. Les rapprochements proposés avec deux hommes de Stanstead restent à établir par les parents.'),
 (974266,974333,False,'Jacob','BRUHMULLER','M',None,None,'','MLD14 MLD15 MLD6 MLD17 MLD18 MLD31 BFL7 MLD27 NYB2 BFL14 TGS1 TGS2 TGS3', 'Jacob dans les recensements de Malden. Les avis de la famille citent un frère Frank J. à Auburn, dans le Maine. Un ancien soldat Frank Jacob Bruhmuller est inhumé dans cet État à Togus. Aucun acte consulté ne relie les trois noms avec certitude. Le 22 juin 1886 à Moyeuvre naît un Jacob Brühmüller, fils de Wilhelm et Katharina Leidinger. Il aurait 23 ans en avril 1910 comme celui de Malden. Le recensement de 1900 indique en revanche juin 1885. Il faut un acte américain donnant date et filiation. Les avis donnent Frank J. à Auburn. La stèle de Frank Jacob à Togus porte justement la date du 22 juin 1886. Mais le registre des soldats le fait naître dans le Michigan. La filiation serait décisive.'),
 (974267,974333,False,'Josephine','BRUHMULLER','F',('APR 1893','Michigan, États-Unis'),None,'','MLD14 MLD15 MLD1 MLD17 MLD89 MLD90 MLD91 MLD18 MLD20 JMS1 JMS4 JMS5 JMS6 MLD112 MLD32 MSO4 MSO5 MLD33', 'Écolière en 1900, repasseuse en 1920. Le journal de 1938 la nomme Josephine Masters. À la ligne 20, Josephine repasse des cravates. Trois lignes plus bas, Frances est contremaîtresse dans la même branche. Le recenseur ne nomme aucune entreprise. L’avis de 1941 l’appelle Mrs Frank Masters. En 1959 on lit Nasrus. La carte du 31 août 1967 associe Mrs Frank A. Masters à Josephine Bruhmiller. L’identification est très probable grâce aux trois autres sœurs. La carte date l’annonce, sans donner le jour du décès. En 1900, la ligne 18 indique avril 1893 et le Michigan. En 1940, Josephine Masters, épouse de Frank, est dite née au Massachusetts. En 1950, une veuve du même nom est née au Michigan. Elle habite Salem Street et travaille comme vendeuse en boulangerie. Le rapprochement avec les deux recensements reste probable. Le recensement des Masters indique une première année de secondaire achevée en 1940 et une douzième année en 1950. Les deux déclarations ne suffisent pas à établir une reprise des études.'),
 (974268,974333,False,'Mary','BRUHMULLER','F',('MAY 1896','Massachusetts, États-Unis'),None,'','MLD14 MLD15 MLD17 MLD18 MLD20 MSO2 MSO4 MSO6 MSO7 MSO8', 'Mary Casey dans l’article sur Julius. La date de décès de son homonyme de 1960 ne lui est pas attribuée. Le registre de 1900 indique mai 1896. À treize ans en avril 1910 puis quarante-trois en avril 1940, les âges concordent. Au 90 Mountain Avenue, Mary E. Casey en 1938 et Mme Daniel Casey en 1941 encadrent le ménage de Daniel et Mary en 1940. On lit H-1 pour Mary. En 1959, la famille la situe à Melrose. Le couple de 1950 reste à identifier.'),
 (974269,974333,False,'Anna','BRUHMULLER','F',('SEP 1899','Massachusetts, États-Unis'),None,'Employée à la tenue des comptes','MLD14 MLD1 MLD17 MLD18 MLD21 MLD89 MLD90 MLD91 VNT1 VNT2 VNT3 MLD20 MLD15 MSO1 MSO4 MLD112', 'En 1920, elle tient les comptes d’un bureau, ligne 21, code 988. Le prénom Anna dans la presse de 1938 fait place à celui de Roger, son mari, à la même adresse en 1941. En 1950, on les retrouve au 70 Cedar Street, adresse confirmée en 1959. La notice de Roger en 1972 donne le nom de jeune fille d’Anna. Née en septembre 1899 selon le relevé de juin 1900. En 1940, à quarante ans, Anna B. donne les réponses du ménage. Sa ligne indique H-2, deuxième année du secondaire achevée.'),
 (974270,974333,False,'Catherine','BRUHMULLER','F',('BET 1904 AND 1905','Massachusetts, États-Unis'),None,'','MLD15 MLD1 MLD17 MLD18 MLD32 MLD33 MLD34 MLD40 MLD41 MLD42 MLD71 JMS5 CTN1 CTN2 MSO3 MSO4', 'Âgée de cinq ans en 1910 et de quinze en janvier 1920. Le journal de 1938 la nomme Catherine Cure. À distinguer de sa mère. Catherine et Charles Cure sont inscrits comme fille et gendre chez sa mère en 1920. En 1950, à Malden, elle a 45 ans et Charles 51. Ligne 15, douzième année déclarée achevée selon les colonnes 26 et 27. La fiche C_14023 annonce les noces d’or de M. et Mme Charles J. Cure en novembre 1969. Le texte de l’article manque et la fiche ne nomme pas l’épouse. Les suppléments du recensement de 1950 situent en Allemagne la naissance du père et en France celle de la mère, comme pour Josephine M. Masters, sur la feuille suivante. Un répertoire donne pour Catherine Cure de Malden le 26 janvier 1905 et mars 1982. Avec cette naissance, elle aurait eu quatorze ans au 1er janvier 1920. Vérifier 1904 et 1905 à l’état civil. En avril 1940, elle a 35 ans, nouvel indice pour janvier 1905. La colonne 14 indique huit années achevées. En 1950 la réponse est différente. Aucun diplôme établi.'),
])
unions.append((974333,974261,974260,None,None,'MLD14 MLD15 MLD6 MLD30'))
relations.append((960024,974260,'Identité possible','Identité possible','MLD30 MLD18 MLD14 MLD24 MV29 BFL1 BFL2 NYB2 BFL8'))

people.extend([
 (974595, None, False, 'Mathias', 'HECTOR', 'M', None, None, 'Laboureur et cultivateur', 'PMT41 PMT39 PMT40 PMT9 PMT34 PMT35', 'Il déclare la naissance de son fils à Farschviller en 1859 et le décès de son épouse en 1883. En 1889, il consent au mariage de son fils par acte notarié. En 1896 il est présent à Vacon.'),
 (974596, 974411, False, 'Marguerite', 'WERNET', 'F', ('', 'Farschviller (Moselle)'), ('4 NOV 1883', 'Farschviller (Moselle)'), '', 'PMT39 PMT40 PMT41 PMT34', 'Margaretha dans la copie allemande, Marguerite dans sa traduction. Morte à 55 ans à sept heures du soir, déclarée le 5 novembre par Mathias Hector.'),
 (974597, 974410, False, 'Amélie Eugénie', 'GARNIER', 'F', ('26 MAY 1864', 'Vacon (Meuse)'), None, '', 'PMT34 PMT35 PMT36 PMT42 PMT43 PMT29 PMT30 PMTV1 PMTV2 PMTV3 PMTV4 PMTV11 PMTV12 PMTV13 PMTV15', 'Elle signe à Vacon trois jours avant ses 32 ans. Les deux publications à Void sont des dimanches. Son frère Louis est témoin, son père et sa mère sont présents. Née à sept heures du soir, présentée le lendemain à sept heures du matin. En 1864 comme en 1896, l’écluse porte le numéro 11. Sa sœur Marie Eugénie est née en 1866. Elle reconnaît Marie Marguerite le 17 septembre 1892, 59 jours après la naissance. À la naissance son prénom se lit Emélie. La reconnaissance porte Amélie. Aucun père de l’enfant n’est nommé dans ces deux actes.'),
 (974598, 974573, False, 'Victor Céleste', 'GARNIER', 'M', ('8 JUN 1829','Horville (Meuse)'), ('BEF 29 MAY 1910',''), 'Sabotier puis éclusier', 'PMT34 PMT36 PMT35 PMTV1 PMTV3 PMTV16 PMTV11 PMTV12 PMTV13 PMTV15 PMTV17 PMTV18 PMTV19 PMTV25 PMTV26 PMTV27 PMTV29 PMTV31 HLG1 HLG2 HLG3 HLG4 HLG9 HLG17 HLG19 HLG20', 'À l’écluse n° 11 de Vacon avec Victoire Marguerite en mai 1896. Le frère de la mariée, Louis Garnier, est éclusier à Mauvages. Les actes de naissance de ses filles le disent déjà éclusier en 1864 et en 1866. En 1864 le maire précise le n° 11 du canal de la Marne au Rhin. En 1861, à Mauvages, le père de Louis Isidore est encore sabotier. En 1892, il déclare la naissance de sa petite-fille Marie Marguerite puis assiste à la reconnaissance. À Mauvages, les actes le disent sabotier dès juin 1856 et de nouveau en mai 1859. Né à Horville le 8 juin 1829 selon le mariage de 1849. Sabotier à vingt ans. Il est encore éclusier à 71 ans lorsqu’il déclare le décès de Victoire en 1901. Au décès de leur fils Paul en mai 1910, Victor est déjà mort. Sa date de décès reste à trouver. La naissance est confirmée à Horville le 8 juin 1829 à six heures du matin. En 1850, il déclare sa fille Marie Emélie avec Jean Baptiste Millet, probablement son beau-frère. Son nom suit celui de sa sœur aînée, Magdelaine Ursule, dans la table décennale. Le mariage de ses parents en 1826 permet de le relier à Félicité, sa demi-sœur.'),
 (974599, 974574, False, 'Victoire Marguerite', 'SALME', 'F', ('21 SEP 1825','Luméville-en-Ornois (Meuse)'), ('16 MAR 1901','Vacon (Meuse)'), 'Manouvrière', 'PMT34 PMT35 PMT36 PMTV1 PMTV3 PMTV16 PMTV11 PMTV13 PMTV14 PMTV15 PMTV17 PMTV18 PMTV19 PMTV22 PMTV23 PMTV24 PMTV25 PMTV26 PMTV27 PMTV28 PMTV31 HLG3 HLG4 HLG5', 'Domiciliée à l’écluse n° 11. Présente et consentante à Vacon au mariage de sa fille Amélie Eugénie le 23 mai 1896. Les deux naissances de Vacon la donnent âgée de 38 ans en mai 1864 et de 41 ans en novembre 1866. Isidore Salme, garde-pont à Houdelaincourt, est nommé oncle maternel de Louis Isidore dans le mariage du 23 janvier 1892. Les actes de Marie Augustine en 1856 et Paul Victor en 1859 portent à cinq le nombre de ses enfants identifiés. Née Marguerite Victoire le 21 septembre 1825 selon la naissance et le mariage. Elle signe Victoire Salme le 5 novembre 1849. Le décès de 1901 donne Victoire Marguerite et inverse les chiffres du jour de naissance, le 12 au lieu du 21. Le 16 mars 1850 à vingt heures, elle donne naissance à Marie Emélie à Luméville. Elle meurt le même jour du calendrier, 51 ans plus tard.'),
 (974600, None, False, 'Antoine', 'WERNET', 'M', None, None, '', 'PMT39 PMT40', 'Père de Marguerite, déjà mort à la déclaration du 5 novembre 1883. Anton dans le texte allemand, Antoine dans la traduction.'),
 (974601, None, False, 'Marie Catherine', 'THIL', 'F', None, None, '', 'PMT39 PMT40', 'Déjà décédée en novembre 1883. La copie allemande paraît porter Thil. Dans la traduction française, l’initiale ressemble à un C. Vérifier au mariage avec Antoine Wernet.'),
 (974602, 974409, False, 'Lucien Marcel', 'HECTOR', 'M', ('14 MAR 1901', 'Void (Meuse)'), ('1 OCT 1982', 'Void-Vacon (Meuse)'), 'Cultivateur', 'PMT29 PMT30 PMT31 PMT28 PMT34 PMT44 PMTV6 PMTV7', 'Né à huit heures du matin, déclaré à quatre heures de l’après-midi. En 1931, au 15 rue Notre-Dame à Void, il vit avec Émilie, donnée pour sa sœur. Ils ont très probablement le même père. Mention de décès en marge, confirmée par le fichier Insee. En 1936 au même numéro, le ménage continue sur la page suivante. Le recenseur inscrit son épouse Andrée Dérobe, puis leur fille. La date de mariage reste à chercher.'),
 (974603, 974410, False, 'Louis Isidore', 'GARNIER', 'M', ('5 NOV 1861', 'Mauvages (Meuse)'), None, 'Manœuvre puis éclusier', 'PMTV16 PMTV13 PMTV14 PMTV11 PMTV12 PMTV15 PMTV5 PMT35 PMT34 PMTV29', 'Naissance à 23 h 45 le 5, déclaration le 6 à midi. Le mariage de janvier 1892 donne la même date et les mêmes parents. En septembre, l’acte de reconnaissance de sa nièce le nomme en toutes lettres et le dit frère d’Amélie. Encore manœuvre à Vacon en 1892, il est éclusier à Mauvages au mariage de sa sœur en 1896. Manœuvre à Vacon lors de la déclaration de naissance de Nathalie le 9 janvier 1893.'),
 (974604, 974409, False, 'Jean André', 'HECTOR', 'M', ('9 MAR 1897', 'Void (Meuse)'), ('29 MAR 1918', 'Courtemanche (Somme)'), 'Soldat au 65ᵉ bataillon de chasseurs à pied', 'PMT45 PMT46 PMT51 PMT52 PMT44 PMTJ1 PMTJ2 PMTJ3 PMTJ4 PMTJ5 PMTJ6 PMTJ7', 'Né au 33 rue Chambon. Mort pour la France au sud de Courtemanche, vingt jours après son 21ᵉ anniversaire. Classe 1917, matricule 723 dans le registre de la Meuse. Jugement à Saint-Mihiel le 14 décembre 1921, transcrit à Void le 19. Le 29 mars 1918, son bataillon reçoit l’ordre de prendre la voie ferrée entre le point 65 et le moulin. Le journal rapporte que 225 des 648 chasseurs engagés sont revenus. Il ne précise pas les circonstances individuelles de sa mort. La citation à l’ordre de l’armée concerne le bataillon. Cultivateur à Void, fils de Jean Baptiste Hector et d’Amélie Eugénie Garnier. Le numéro 728 lu sur la fiche des morts pour la France correspond à Lucien André Lebrun au registre. La fiche 723 porte le 29 mars pour la disparition. La citation à l’ordre de la brigade n° 33 du 14 avril 1918 indique le 30 mars. Elle le présente comme mitrailleur d’élite. Croix de guerre avec étoile de bronze selon la fiche. Elle signale un transfert le 8 mai 1920 au cimetière militaire français de Montdidier, tombe n° 874 à cette date.'),
 (974605, 974409, False, 'Marie Amélie', 'HECTOR', 'F', ('6 APR 1898', 'Void (Meuse)'), None, '', 'PMT47 PMT48 PMT53 PMT44 PMTV9 PMTV10', 'Née au 11 rue Chambon. Les deux actes de naissance donnent son mariage à Laneuville-au-Rupt le jour de ses 28 ans. Les prénoms de son mari sont inversés en marge du sien. À Laneuville, les deux recensements de l’enfance de son mari le nomment Charles.'),
 (974606, 974409, False, 'Lucie Marie', 'HECTOR', 'F', ('3 SEP 1899', 'Void (Meuse)'), ('16 JUN 1900', 'Void (Meuse)'), '', 'PMT49 PMT50 PMT44', 'Née et décédée au 7 rue Chambon. Le 16 juin, elle meurt à trois heures de l’après-midi. Son père déclare le décès deux heures plus tard.'),
 (974690, None, False, 'Andrée', 'DÉROBE', 'F', ('18 SEP 1912', 'Villeroy-sur-Méholle (Meuse)'), ('14 SEP 1990', 'Void-Vacon (Meuse)'), '', 'PMTV6 PMTV7 PMTV8', 'En 1936, Andrée Dérobe est l’épouse de Lucien Hector au 15 rue Notre-Dame. Le prénom, le nom, l’année de naissance et Villeroy concordent avec la défunte de Void-Vacon, acte n° 28 de 1990. Le mariage reste à retrouver.'),
 (974691, 974410, False, 'Marie Eugénie', 'GARNIER', 'F', ('21 NOV 1866', 'Vacon (Meuse)'), None, 'Couturière', 'PMTV3 PMTV4 PMTV5 PMTV15 PMT35', 'Née à deux heures du matin et présentée à midi. Le mariage du 28 mai 1892 donne sa date de naissance et ses deux parents. Sa sœur Amélie Eugénie se marie quatre ans plus tard en présence de Joseph Nicolas Joly, le mari de Marie Eugénie.'),
 (974607, None, False, 'Joseph Charles', 'MOUROT', 'M', ('14 MAR 1898', 'Laneuville-au-Rupt (Meuse)'), ('2 NOV 1981', 'Commercy (Meuse)'), '', 'PMT53 PMT54 PMT47 PMT55 PMTV9 PMTV10', 'Fils de Félix Onésime Mourot et Marie Blandine Martin. Charles Joseph sur la mention de mariage à Void, Joseph Charles dans son acte de naissance. Même épouse, date et commune. Les deux mentions de mariage peuvent provenir du même avis. Les recensements de Laneuville-au-Rupt donnent Charles, trois ans en 1901, puis Charles, né en 1898 à Laneuville, en 1911. Chez Onésime Mourot et Blandine Martin, les trois prénoms usuels correspondent aux deuxièmes prénoms de l’acte de naissance.'),
])

unions.extend([
 (974408, 974595, 974596, None, None, 'PMT41 PMT34 PMT39 PMT40'),
 (974409, 974583, 974597, '23 MAY 1896', 'Vacon (Meuse)', 'PMT34 PMT35 PMT36 PMT42 PMT43'),
 (974410, 974598, 974599, '5 NOV 1849', 'Luméville-en-Ornois (Meuse)', 'PMT34 PMT36 PMTV17 PMTV18 PMTV16 PMTV1 PMTV3 PMTV13 PMTV15 PMTV25 PMTV26 PMTV24 PMTV27 HLG3'),
 (974411, 974600, 974601, None, None, 'PMT39 PMT40'),
 (974460, 974602, 974690, None, None, 'PMTV6 PMTV7'),
 (974412, 974607, 974605, '6 APR 1926', 'Laneuville-au-Rupt (Meuse)', 'PMT47 PMT53'),
])

people.extend([
 (974608, 974390, False, 'Maurice René', 'HERVÉ', 'M', ('5 APR 1884', 'Saint-Germain-sur-Avre (Eure)'), None, '', 'AVP9 AVP10 AVE7 AVC18', 'Né à neuf heures du soir chez Jean Fritz, horloger, dans le hameau de la rue de France. Ses parents sont domestiques à Dreux. Le 7 avril est la date de la déclaration. Un relevé de décès dans la commune voisine renvoie à la naissance de 1884. Il faut vérifier la date de décès sur la pièce originale.'),
 (974609, 974391, False, 'Cécile Jeanne', 'LESUEUR', 'F', ('15 JUN 1891', 'Le Mesnil-sur-l’Estrée (Eure)'), None, 'Brocheuse · Couturière', 'AVP5 AVP6 AVP4 AVP2 AVP3 AVE8 AVC1 AVC2 AVC3 AVC4 AVC5 AVC23 AVC24 AVC26 AVC31', 'Née à midi et demi. Son père déclare sa naissance à seize heures. Jeanne Cécile en 1896, Cécile Jeanne en 1901. En marge de l’acte, un mariage au Mesnil le 22 juin 1907, une semaine après ses seize ans. Le 22 juin 1907, elle signe Cécile Lesueur. Brocheuse comme l’était sa mère en 1896. Elle habite au Mesnil et son domicile est chez son grand-père Jean Fritz à Saint-Rémy-sur-Avre. Sa grand-mère paternelle a consenti à son mariage le jour de ses seize ans. Brocheuse à la naissance de Maurice en 1908, puis couturière à son compte à Muzy en 1911. L’acte de décès de son fils René la dit décédée avant juillet 1975.'),
])

# Les Melling de Karlsruhe et Paris. La parenté avec Willy dépend toujours du baptême de Marie Marguerite Metzinger.
people.extend([
 (974701,960460,True,'Christophe','MELLING','M',('8 SEP 1716','Saint-Avold'),('18 MAY 1778','Karlsruhe (Allemagne)'),'Sculpteur de cour','MZ25 MZ34 MZ46 MEL1','Christoph en allemand. Fils de Nicolas Melling et d’Agnès Metzinger, frère de Joseph. Sculpteur à la cour de Bade en 1749.'),
 (974702,974471,False,'Antoine Ignace','MELLING','M',('1763','Karlsruhe (Allemagne)'),('21 JUN 1831','Paris, ancien 11ᵉ'),'Peintre paysagiste','MZ46 MZ34 MZ47 MEL2 MEL3 MEL5 MEL6 MEL7 MEL19','Fils de Christophe et neveu de Joseph. Le jour de sa naissance varie selon les notices. Le 22 juin 1831, son cousin Joseph Antoine Cervini déclare le décès survenu la veille à neuf heures du soir au 5 rue de Condé. Ce témoignage prime sur les dates du 25 août et du 15 septembre publiées ailleurs.'),
 (974703,None,False,'Françoise Louise','COLOMBO','F',None,('BEF 27 APR 1876',''),'','MEL2 MEL3 MEL5 MEL8','Mère d’Adélaïde Melling. Elle assiste au mariage de sa fille en 1819. Le décès de celle-ci inverse ses prénoms.'),
 (974704,974472,False,'Adélaïde','MELLING','F',('8 DEC 1799','Constantinople (Empire ottoman)'),('27 APR 1876','Paris 7ᵉ'),'Aquarelliste','MEL2 MEL3 MEL4 MEL8 MEL10 MEL19 MEL20 MEL21 MZ46','Adèle Clerget dans les catalogues. Son mariage indique le baptême du 22 décembre 1799. Elle prête serment avec les témoins pour préciser les noms de ses parents. En 1876, elle est rentière, veuve d’Olivier Clerget, au 5 rue du Pré-aux-Clercs. Son neveu est l’un des déclarants.'),
 (974705,None,False,'Olivier Thrasibule','CLERGET','M',('4 SEP 1794','Paris'),('BEF 27 APR 1876',''),'Employé','MEL2 MEL4 MEL8 MEL10','Le mariage donne le 18 fructidor an II. Fils de Louis Alexandre Claude Clerget, directeur des douanes, et de Marie Louise Delondre. Le second prénom se lit aussi Thrasybule.'),
 (974706,None,False,'Alexandre Émile','BÉGUYER DE CHANCOURTOIS','M',('2 JAN 1820','Paris, ancien 11ᵉ'),('14 NOV 1886','Paris 7ᵉ'),'Ingénieur des mines','MEL8 MEL9 MEL11 MEL12 MEL13 MEL14 MEL15 MEL16 MEL17 MEL18 MEL22','Fils de Louis Aimé César et d’Amélie Louise Clerget. Le fichier parisien et le dossier de la Légion d’honneur donnent le 2 janvier, les Annales des Mines le 20. Neveu déclaré d’Adélaïde Melling en 1876. La fraternité probable entre sa mère et Olivier Clerget reste à établir par les parents du mariage de 1813.'),
])
unions.extend([
 (974471,974701,None,None,None,'MZ46 MZ34'),
 (974472,974702,974703,None,None,'MEL2 MEL3 MEL8'),
 (974473,974705,974704,'29 DEC 1819','Paris, ancien 11ᵉ','MEL2 MEL3 MEL4 MEL10'),
])
relations.append((974704,974706,'Neveu','Tante','MEL8'))

# Les petits-enfants de Jean Fritz. La transcription de 1906 reste à comparer au registre.
people.extend([
 (974710,974390,False,'Georges Étienne','HERVÉ','M',('5 JUN 1891','Saint-Rémy-sur-Avre (Eure-et-Loir)'),('17 SEP 1918','Provins (Seine-et-Marne)'),'Bourrelier','AVC9 AVC11 AVC14 AVC15 AVC18 AVP12','Apprenti bourrelier selon la transcription du recensement de 1906. Célibataire, brigadier au 6ᵉ régiment de dragons, peloton hors rang. Mort pour la France à l’hôpital complémentaire n° 3, à dix heures et demie du matin. Le n° 542 est son matricule de recrutement à Dreux. Le corps a son propre numéro. La fiche militaire donne deux indications sur sa mort dont le lien reste à établir.'),
 (974711,974390,True,'Georgette','HERVÉ','F',('1889','Saint-Rémy-sur-Avre (Eure-et-Loir)'),None,'Couturière','AVC8 AVC7 AVC9 AVP12','La transcription de 1906 la donne fille du chef de ménage, avec la mention patron. Son rattachement à Rose, épouse du chef, est proposé. Vérifier sur le recensement puis dans les naissances de Saint-Rémy en 1889.'),
 (974712,974511,False,'Auguste Octave','CROSNIER','M',('3 NOV 1882','Saint-Lubin-des-Joncherets (Eure-et-Loir)'),None,'Ouvrier menuisier','AVC1 AVC2 AVC3 AVP6 AVC23 AVC24 AVC26 AVC27 AVC28 AVC29 AVC31','Ouvrier menuisier de vingt-quatre ans au mariage. Ses deux parents sont alors décédés. Il signe Crosnier Auguste. Menuisier à Muzy en 1911. Matricule 408 de la classe 1902 à Évreux. Blessé le 10 octobre 1914 à Villers-Franqueux. La fiche militaire donne les mêmes parents que le mariage. Déjà décédé en juillet 1975.'),
 (974713,None,False,'Auguste Dominique','CROSNIER','M',None,('4 MAR 1896','Le Mesnil-sur-l’Estrée (Eure)'),'','AVC1','Date et lieu du décès rappelés au mariage de son fils en 1907.'),
 (974714,None,False,'Louise Eugénie','LAVIGNE','F',('19 DEC 1850','Saint-Lubin-des-Joncherets (Eure-et-Loir)'),('23 JUN 1903','Le Mesnil-sur-l’Estrée (Eure)'),'','AVC1 AVC6 AVC19','La table de décès donne Louise Eugénie, le mariage de son fils Eugénie Louise. Le lieu et le jour concordent. Le décès donne la naissance à Saint-Lubin-des-Joncherets. Elle est veuve d’Auguste Dominique Crosnier.'),
])
unions.extend([
 (974510,974712,974609,'22 JUN 1907','Le Mesnil-sur-l’Estrée (Eure)','AVC1 AVC2 AVC3 AVP6'),
 (974511,974713,974714,None,None,'AVC1'),
])

people.append((974715,None,False,'Alexandrine Eugénie','LEDOIGT','F',('20 DEC 1860','Chaignes (Eure)'),None,'Ouvrière d’imprimerie','AVC20 AVC21 AVC22 AVC4 AVC5','Déjà deux fois veuve à son mariage avec Jean Émile Lesueur. Elle déclare ne pas savoir signer. Les époux ont fait établir un contrat le 22 juillet 1903 à Illiers-l’Évêque.'))
unions.append((974512,974560,974715,'25 JUL 1903','Le Mesnil-sur-l’Estrée (Eure)','AVC20 AVC21 AVC22 AVC6'))

# Les trois William N. du Malden Evening News. Les actes des deux plus jeunes sont à retrouver.
people.extend([
 (974750,None,False,'Frances','','F',('ABT 1891','Massachusetts, États-Unis'),None,'Contremaîtresse dans un atelier de cravates','MLD1 MLD89 MLD90 MLD91 MLD92 FWB1 FWB2 FWB3 FWB4 FWB6 MLD111', 'Belle-fille de Catherine, 28 ans en janvier 1920. Entre les deux William, la même main a écrit Frances à la ligne 23 et Fore-lady dans la colonne du métier. Le journal de 1914 nomme Frances Wall, mère de Francis William. L’arbre partagé propose Frances G. Whall, née le 13 juillet 1891 à East Boston, mariée à William Nicholas Bruhmuller le 1er octobre 1911 à Boston, puis à Harry E. Anderson. L’index de Providence donne ce dernier nom en regard de Frances G. Bruhmuller le 17 août 1927. Vérifier les parents et le précédent mariage dans le volume 33, page 135, avant de réunir les deux femmes.'),
 (974751,974550,True,'William N. Jr','BRUHMULLER','M',('27 AUG 1914','Massachusetts, États-Unis'),('13 OCT 1974',''),'','MLD1 MLD89 MLD18 MLD93 MLD94 MLD95 MLD96 MLD97 MLD92 BVA1 FWB1 FWB2', 'Le journal de 1941 donne le fils et le petit-fils de William N. Le garçon de cinq ans qui suit Frances en 1920 est très probablement ce fils. Un soldat du même nom est inscrit à Boston le 2 novembre 1942. Ni sa femme ni ses parents ne sont nommés sur cette fiche. L’arbre partagé propose une naissance le 27 août 1914 à Boston et un décès le 13 octobre 1974 à Medford. Le BIRLS donne les 27 août 1914 et 13 octobre 1974. L’entrée du 2 novembre 1942 correspond à la fiche de Boston. Fin du service actif le 7 décembre 1945. Les lieux précis et la filiation restent à vérifier par l’état civil. L’arbre lui donne un frère aîné, Francis William. Le décès rapporté par le journal tombe 58 jours après la naissance de William. Vérifier leurs actes de naissance.'),
 (974752,974551,True,'William N. III','BRUHMULLER','M',('10 AUG 1935',MALDEN_MA),('23 SEP 2016','Atlanta, Géorgie, États-Unis'),'Nageur de combat et maître-chien dans la marine américaine','MLD98 MLD99 MLD101 MLD18 MLD92 MLD100 MLD102 MLD103 MLD104 MLD105 MLD107 MLD108 MLD109 BVA1', 'Bill est très probablement le petit-fils nommé dans le journal de Malden en 1941. Le lieu de naissance, le nom avec son initiale et le suffixe III concordent. Vérifier la filiation sur l’acte de naissance. Le lien de son arrière-grand-mère présumée, Catherine de Malden, avec les Leidinger de Falck reste une autre question. Dans le BIRLS, le marin est entré dans la Navy le 12 janvier 1953 et a quitté le service actif le 16 mars 1978. La date de décès du 27 septembre 2016 diffère de celle publiée dans l’avis et reprise par les plongeurs. Nous retenons le 23 en attendant l’acte.'),
])
unions.extend([
 (974550,974263,974750,None,None,'MLD1 MLD89 MLD18 MLD92 FWB1 FWB2'),
 (974551,974751,None,None,None,'MLD18 MLD98 MLD101 MLD92'),
])

# Vacon. Seule la filiation maternelle de Marie Marguerite est documentée.
people.extend([
 (974760,974560,False,'Marie Marguerite','GARNIER','F',('20 JUL 1892','Vacon (Meuse)'),('24 JUL 1955','Yerres (Seine-et-Oise, aujourd’hui Essonne)'),'','PMTV11 PMTV12 PMT34 PMT35','Née à 11 h 30. Son grand-père Victor Céleste déclare la naissance à 16 h. Sa mère la reconnaît le 17 septembre en présence de Victor et de Louis Isidore. Aucun père nommé. Le mariage de sa mère en 1896 ne mentionne pas de légitimation. Décès d’après la mention marginale.'),
 (974761,None,False,'Marie Joséphine Lucienne','THIÉBAUT','F',('28 MAR 1870','Clermont-en-Argonne (Meuse)'),None,'','PMTV13 PMTV14 PMTV5 PMTV29', 'Fille de Pierre Nicolas Thiébaut, propriétaire, et de Marie Thiébaut. Tous deux assistent au mariage à Vacon. Jules Evrard, marchand de fromages, est témoin et ami de l’épouse. Mère de Nathalie Céleste Suzanne le 9 janvier 1893 à Vacon.'),
 (974762,None,False,'Joseph Nicolas','JOLY','M',('7 FEB 1861','Uriménil (Vosges)'),None,'Charron puis manœuvre','PMTV15 PMTV5 PMT35','Fils de Joseph Joly et de Justine Bedel. Il habite Uriménil au mariage en 1892. Quatre ans plus tard, il est témoin au mariage de sa belle-sœur Amélie et habite Void.'),
])
unions.extend([
 (974560,None,974597,None,None,'PMTV11 PMTV12'),
 (974561,974603,974761,'23 JAN 1892','Vacon (Meuse)','PMTV13 PMTV14 PMTV5'),
 (974562,974762,974691,'28 MAY 1892','Vacon (Meuse)','PMTV15 PMTV5'),
])

people.extend([
 (974763,974410,False,'Marie Augustine','GARNIER','F',('7 JUN 1856','Mauvages (Meuse)'),None,'','PMTV17 PMTV19','Née à neuf heures du matin, déclarée à midi. Le nom de la petite fille termine la page de gauche dans la table décennale.'),
 (974764,974410,False,'Paul Victor','GARNIER','M',('11 MAY 1859','Mauvages (Meuse)'),('28 MAY 1910','Paris 20ᵉ'),'Gardien de la paix puis journalier','PMTV18 PMTV19 PMTV31 PMTV32 PMTV36 PMT3 PMTV37 PMTV38 PMTV39 PMTV40 PMTV41 JGA1 JGA7', 'Né à deux heures de l’après-midi, rue sous l’Église, déclaré trois heures après. Un menuisier et un bourrelier, tous deux amis du père, sont témoins. Gardien de la paix avenue Ledru-Rollin en 1889, journalier en 1910. L’acte de décès nomme ses parents et donne sa date de naissance exacte à Mauvages. Il meurt à Tenon le 28 mai à 19 heures. Son épouse Rose Aubray est concierge. Quatre naissances de 1891 à 1901 situent le ménage rue des Gobelins, au 9 puis au 12 puis au 15. Émile meurt au n° 12 en juillet 1894. Le renvoi 230-2284 au mariage de Georges identifie le registre de son décès. Un mariage Garnier et Aubray en 1888 est à vérifier en Seine-Saint-Denis.'),
])

# Deux fils Crosnier rétablis par les actes. Le Paul de 1911 reste à expliquer.
people.extend([
 (974770,974510,False,'Maurice Octave','CROSNIER','M',('24 OCT 1908','Muzy (Eure)'),('11 APR 1997','Dreux (Eure-et-Loir)'),'','AVC23 AVC24 AVC25 AVC26 AVC30','Né à L’Estrée à 19 h. Son père le présente le lendemain. Dans le ménage 142 en 1911, le fils né en 1908 à Muzy est appelé Paul. Maurice est le seul Crosnier de la table des naissances de cette année. L’identité de Paul reste à vérifier dans un autre recensement.'),
 (974771,974510,False,'René Marcel','CROSNIER','M',('15 FEB 1919','Dreux (Eure-et-Loir)'),('15 JUL 1975','Paris 10ᵉ'),'Retraité de la police','AVC31','La date et le lieu de naissance ainsi que les deux parents sont indiqués dans l’acte de décès dressé le 16 juillet 1975.'),
 (974772,974579,False,'Louis Marie','THÉFENNE','M',('ABT 1849','La Prénessaye (Côtes-d’Armor)'),None,'Garde-barrière puis chef d’équipe','CHMZ1 GAT1 GAT2 GAT4 GAT5 GAT6 GAT8 TEIL1 TEIL2 TEIL3 TEIL4 TEIL5 GAT20 GAT21 TFD17 TFD18 TFD19 TFD20 TFD21', 'Teffaine au relevé des noces de 1873. Garde-barrière à Chemazé en 1878, chef d’équipe à Teillé en 1886. Le deuxième mariage probable à Dinan donne à nouveau Laurent et Jeanne Vrot comme parents. En 1891, la transcription donne deux Louis dans le même ménage, de 42 et 13 ans. En 1906, le Louis Marie Théfenne de Saint-Brandan, 57 ans, a quatre filles au foyer et une sœur. Trois prénoms et les âges concordent avec la famille de Dinan. Vérifier la feuille originale.'),
 (974773,974580,False,'Jeanne Marie','COURTEL','F',('ABT 1852','La Prénessaye (Côtes-d’Armor)'),('2 MAR 1887','Teillé (Loire-Atlantique)'),'Garde-barrière','CHMZ1 GAT1 GAT2 GAT9 TEIL1 TEIL2 TEIL3 TEIL4 TEIL5 TEIL6', 'Courtel au mariage de La Prénessaye et dans les actes de Teillé, Courtelle à la naissance de son fils Louis et dans le relevé de son mariage de 1903. Garde-barrière à La Vallée. Le 2 mars 1887 elle meurt à dix-sept heures. Le décès nomme ses parents, François Courtel et Perrine Labrosse, Périne Labrousse dans les relevés des mariages.'),
])
unions.append((974570,974772,974773,'26 NOV 1873','La Prénessaye (Côtes-d’Armor)','GAT1 CHMZ1 TEIL4'))

# Deux prénoms à Donnelay. Les deux notices ne valent pas deux naissances certaines.
CHAMOUSSET='Saint-Laurent-de-Chamousset (Rhône)'
people.extend([
 (974780,None,False,'Charles François','CROUVOISIER','M',('20 SEP 1897','Donnelay'),('1 MAR 1977',CHAMOUSSET),'','CIN1977 RHO1 RHO2 RHO3 RHO11 RHO12 DNE3 DNE4 RHO9','Le fichier des décès donne Charles François Crouvoisier. Le relevé du n° 8 porte Charles Crouvisier, fils d’Émile Crouvoisier et de Maria Nicolas, époux de Claire Romac. Au décès de son épouse et de sa fille, il est nommé Charles Crouvoisier. Même date de naissance que Paul François de Donnelay. Identité probable, à contrôler sur la naissance et le mariage. Aucun lien démontré avec la décoration de 1933.'),
 (974781,974571,False,'Anne Claire','ROMAC','F',('26 JUL 1895','Donnelay'),('30 JUN 1982',CHAMOUSSET),'','CIN1982 RHO1 RHO2 RHO3 RHO8 RHO9 RHO10 DNE4 RHO13','Veuve de Charles Crouvoisier, fille de Joseph Romac et d’Hortense François, décès n° 17. Claire au décès de son mari, Clara à celui de sa fille. Le relevé de mariage avec Paul en 1919 répond aux noms de ses deux parents. En novembre 1940, elle aurait 45 ans. Sa présence dans le train n° 34 reste à établir.'),
 (974782,974572,False,'Claire Mathilde','CROUVOISIER','F',('19 APR 1922','Donnelay'),('23 APR 2022',CHAMOUSSET),'','CIN2022 DNE6 RHO3 RHO6 DNE5 RHO10 RHO13','Veuve Poncet, fille de Charles Crouvoisier et de Clara Romac selon le décès n° 21. Le relevé de naissance répond aux filtres Paul et Anne Romac. Elle aurait eu 18 ans en novembre 1940. Le seul nom de Claire Crouvoisier sur une liste de voyageurs ne permet pas de l’identifier. Elle a vécu quatre jours au-delà de son centième anniversaire.'),
 (974783,None,False,'Joseph','ROMAC','M',None,None,'','RHO2 RHO8 RHO9','Père d’Anne Claire selon le décès de sa fille, née à Donnelay en 1895. Le relevé du mariage de 1919 concorde sur son prénom.'),
 (974784,None,False,'Hortense','FRANÇOIS','F',None,None,'','RHO2 RHO8 RHO9','Mère d’Anne Claire Romac. Son nom et son prénom permettent de retrouver les relevés de naissance et de mariage de sa fille.')
])
unions.extend([
 (974571,974783,974784,None,None,'RHO2 RHO8 RHO9'),
 (974572,974780,974781,None,None,'RHO1 RHO2 RHO3')
])
relations.append((965477,974780,'Identité possible','Identité possible','CIN1977 RHO1 RHO2 RHO3 DNE3 DNE4 RHO9 RHO10 RHO11'))

people.append((974785,968302,False,'Jean Charles Simon','GOUSSIER','M',('8 DEC 1736','Châlons-en-Champagne (Marne)'),None,'','CHAL4 CHAL5 CHAL1 CHAL2','Baptisé à Saint-Alpin le 9 décembre. Une tache masque une partie des prénoms, lisibles en marge. Son parrain Simon Goussier est dit son oncle.'))

people.extend([
 (974786,974609,False,'Joseph','GARNIER','M',('6 MAR 1782','Badonvilliers (Meuse)'),None,'Garde forestier, coquetier puis manouvrier','PMTV25 PMTV26 HLG1 HLG2 HLG3 HLG9 HLG10 HLG12 HLG13 HLG14 HLG15 HLG17 HLG20 HLG21 HLG22 HLG23 HLG24 HLG25 HLG26 HLG27 HLG28 HLG29 HLG31 HLG34 HLG39 HLG40 HLG41', 'Sa première femme, Marie Anne Pesey, meurt le 27 août 1825 à Luméville. Le 29 mars 1826, le garde forestier se remarie à Dainville avec Magdelaine Courtois. L’extrait lu à ce mariage renvoie au 6 mars 1782. À Badonvilliers, le registre confirme la naissance et le baptême ce jour-là. Cela donne 44 ans au lieu des 45 annoncés en 1826, et bien 37 à la déclaration de Félicité en 1819. Père de Marie et de Félicité, puis de Magdelaine Ursule et de Victor Céleste. Cultivateur à Badonvilliers en 1819, garde forestier à Luméville puis à Horville, coquetier en 1844 et 1847, manouvrier au mariage de Victor en 1849. Son père et sa mère, Jean Hubert Garnier et Catherine Caboret, sont nommés au baptême. La marraine porte le même nom que la mère. Les publications du mariage de Marie le disent déjà garde forestier en 1823. Le 11 mars 1823, il signe au mariage de Marie. L’acte distingue son poste à Luméville du domicile à Badonvilliers. Lors de ses premières noces, à dix-sept ans, son père donne son consentement. La lecture du 7 mars dans cet acte est en conflit avec le registre du baptême et le second mariage. On retient le 6. Son frère Jean Baptiste a été baptisé le 31 mars 1774 à Badonvilliers, onze jours avant Marie Pezet, sœur de sa future épouse. Manœuvre quand il déclare la mort de son père en 1801. Tissier en janvier 1809, il signe deux actes de décès consécutifs, comme père de Marie Anne puis comme fils de Catherine Caboret.'),
 (974787,974594,False,'Madelaine','COURTOIS','F',('20 FEB 1790','Dainville-aux-Forges (Meuse)'),('10 MAR 1847','Luméville-en-Ornois (Meuse)'),'','PMTV25 PMTV26 HLG1 HLG2 HLG6 HLG17 HLG20 HLG21 HLG22', 'Sa naissance et son baptême à Dainville sont du 20 février 1790. À son mariage, le 29 mars 1826, on lit la même date et les mêmes parents. Son père Nicolas, son frère Pierre et son cousin Nicolas Henry sont présents. Elle déclare ne pas savoir signer. Sa fille Magdelaine Ursule porte son prénom et celui de sa propre mère, Ursule Parmentier. Le décès à Luméville, le 10 mars 1847 à trois heures du matin, est aussi cité au mariage de son fils Victor.'),
 (974788,None,False,'Nicolas','SALME','M',None,None,'Cloutier','PMTV22 PMTV25 PMTV26 PMTV27','Il déclare la naissance de Marguerite Victoire en 1825 et signe au mariage en 1849.'),
 (974789,None,False,'Jeanne','BUSSY','F',None,None,'Cloutière','PMTV22 PMTV25 PMTV26 PMTV27','Âgée de 28 ans à la naissance de sa fille en 1825. Au mariage de 1849, le mot cloutiers s’applique aux deux parents. Elle signe Jeanne Bussy.'),
 (974790,None,False,'Rose','AUBRAY','F',('ABT 1864',''),None,'Concierge','PMTV32 PMTV31 PMTV36 PMTV37 PMTV38 PMTV39 PMTV40 PMTV41 PMTV42 JGA1 JGA7 JGM5 JGM6 JGM7', 'Elle a 25 ans en juin 1889, à la naissance de sa fille, et 46 au décès de Paul en mai 1910. Sans profession en 1889, elle est concierge en 1910, au 3 rue des Mûriers à Paris. Quatre naissances de 1891 à 1901 situent le ménage rue des Gobelins, au 9 puis au 12 puis au 15. Émile meurt au n° 12 en juillet 1894. En août 1916, veuve et toujours concierge à la même adresse, elle signe au mariage d’Alice. Dans le 20ᵉ, elle signe sous Alice en 1916, puis sous Georges en 1920. Elle est encore concierge au 3 rue des Mûriers. Le mariage avec Paul ressort dans les relevés de 1888 en Seine-Saint-Denis. Commune à identifier. En 1926, Rose Garnier, concierge, est dans le même immeuble que Georges mais dans un autre ménage. En 1931, on y lit Rosalie, veuve née en 1864. En 1936 Rose figure comme mère chez Georges et Jeanne. L’année et Paris concordent.'),
 (974791,974575,False,'Marie Amélie Eugénie','GARNIER','F',('11 JUN 1889','Paris 12ᵉ'),None,'','PMTV32 PMTV33 PMTV34 PMTV36','Née à vingt heures au 30 avenue Ledru-Rollin. Déclarée par son père le 13 juin. La table annuelle ne donne que ses deux premiers prénoms.'),
 (974792,974561,False,'Nathalie Céleste Suzanne','GARNIER','F',('9 JAN 1893','Vacon (Meuse)'),('18 JUL 1971','Chauny (Aisne)'),'','PMTV29 PMTV30 PFD11 PMTV13','Née à cinq heures du matin. Son grand-père Victor figure comme témoin. La mention marginale de Chauny et le fichier de 1971 concordent.')
])
unions.extend([
 (974573,974786,974787,'29 MAR 1826','Dainville-aux-Forges (Meuse)','HLG20 HLG21 HLG22'),
 (974574,974788,974789,None,None,'PMTV22 PMTV25 PMTV26'),
 (974575,974764,974790,None,None,'PMTV32 PMTV31 JGA7 JGA1')
])

people.extend([
 (974793,974575,False,'Eugène Paul Louis','GARNIER','M',('10 FEB 1891','Paris 13ᵉ'),None,'','PMTV37 PMTV36','Né à vingt-deux heures au 9 rue des Gobelins. Le 13 février, son père et les deux témoins sont tous trois gardiens de la paix.'),
 (974794,974575,False,'Émile','GARNIER','M',('3 DEC 1892','Paris 14ᵉ'),('25 JUL 1894','Paris 13ᵉ'),'','PMTV38 PMTV41 PMTV36','Né à quatre heures du matin, faubourg Saint-Jacques. L’acte du 5 porte « le trois courant ». Mort à une heure du matin au 12 rue des Gobelins, à près de vingt mois. Son père déclare le décès avec un mégissier de la même maison.'),
 (974795,974575,False,'Alice Sarah','GARNIER','F',('19 NOV 1896','Paris 14ᵉ'),None,'','PMTV39 PMTV36 PMTV42', 'Née à deux heures du matin au 123 boulevard de Port-Royal. La marge signale son mariage avec Alexandre Ribemont le 12 août 1916 à Paris 20ᵉ. Lors de son mariage, elle habite avec sa mère au 3 rue des Mûriers. Le jugement de divorce du 29 mars 1933 est transcrit le 2 septembre suivant.'),
 (974796,974575,False,'Georges Joseph','GARNIER','M',('29 MAR 1901','Paris 14ᵉ'),('13 SEP 1947','Bagnolet (Seine-Saint-Denis)'),'Mouleur puis concierge','PMTV40 PMTV36 JGA1 JGA2 JGA3 PMTV31 JGM4 JGM5 JGM6 JGM7', 'Né à onze heures et demie du matin au 123 boulevard de Port-Royal. La mention en marge donne son décès à Bagnolet en 1947. À son mariage, il est mouleur et habite au 3 rue des Mûriers. Les renvois 230-2284 et 281-2140 conduisent aux décès de son père et de la mère de Jeanne. Au 3 rue des Mûriers, le recensement de 1926 et celui de 1931 permettent de relire « mouleur » dans le mariage de 1920. En 1936 il est concierge au 7 rue Vidal-de-la-Blache, profession et adresse du témoin de Madeleine deux ans plus tôt.')
])

people.append((974797,None,False,'Alexandre','RIBEMONT','M',('1 JAN 1890','Paris 10ᵉ'),None,'Machiniste','PMTV42 JGA1','Un témoin du mariage de Georges en 1920 porte son nom, exerce son métier de machiniste et réside à la même adresse que la famille Garnier. Le mariage le dit fils de Benoît Joseph Ribemont, journalier, et d’Adélaïde Uhl. Il habite avec eux rue des Lyanes. Le divorce du 29 mars 1933 est inscrit en marge.'))
unions.append((974576,974797,974795,'12 AUG 1916','Paris 20ᵉ','PMTV42 PMTV39'))

people.extend([
 (974798,None,False,'Wilhelm','BRÜHMÜLLER','M',None,None,'Ouvrier mineur','BFL13 BFL14 BFL1 BFL10 MLD14','Il déclare ses deux fils à Gross-Moyeuvre. Les deux actes portent sa signature. Guillaume de Falck et William de Malden restent deux rapprochements à vérifier.'),
 (974799,None,False,'Katharina','LEIDINGER','F',None,None,'','BFL13 BFL14 BFL1 MV29 MLD14 MLD15','Ses deux fils naissent chez elle à Gross-Moyeuvre. Les deux actes la disent sans profession. La filiation de Katharina ne figure dans aucun des deux actes. Les liens avec Falck et Malden sont hypothétiques.'),
 (974800,974577,False,'Johann Wilhelm','BRÜHMÜLLER','M',('4 MAR 1885','Moyeuvre-Grande (Moselle)'),None,'','BFL13 BFL6 MLD27','Né à six heures et demie du matin, déclaré le lendemain. Jean Guillaume dans le relevé. Décès possible la même année, acte à retrouver. Il est trop jeune pour être le Johann de six ans du Westernland.'),
 (974801,974577,False,'Jacob','BRÜHMÜLLER','M',('22 JUN 1886','Moyeuvre-Grande (Moselle)'),None,'','BFL14 BFL7 MLD27 MLD14 MLD15 TGS2 TGS3', 'Né à une heure du matin. Jacques dans le relevé, Jacob dans le texte et en marge. L’âge convient au nourrisson du Westernland. Le Jacob de Malden est donné né un an plus tôt en 1900. Ne compter qu’une seule naissance en Moselle. Le 22 juin 1886 est aussi la date gravée à Togus pour Frank Jacob Bruhmuller. Le registre militaire du Maine lui donne une autre origine, Ausable dans le Michigan. Comparer les indications portées sur sa carte de recensement militaire.')
])
unions.append((974577,974798,974799,None,None,'BFL13 BFL14'))
relations.extend([
 (960024,974799,'Identité possible','Identité possible','BFL1 BFL13 BFL14 MV29'),
 (974260,974799,'Identité possible','Identité possible','BFL13 BFL14 MLD14 MLD15 MLD30'),
 (974261,974798,'Identité possible','Identité possible','BFL13 BFL14 MLD14 MLD15'),
 (974266,974801,'Identité possible','Identité possible','BFL14 MLD14 MLD15 MLD27')
])

people.extend([
 (974802,974374,True,'Jean','FRITZ','M',('ABT 1863',''),None,'','CBL11 CBL9 CBL10 AVP11 AVF16','Trois ans au recensement de Corbeil de 1866, entre Amélie et Rose. Il pourrait être le Jean né en 1862 du relevé de Saint-Rémy-sur-Avre. Vérifier le lieu et la date sur acte.'),
 (974803,974578,True,'Armand','BOLAY','M',('1878','Corbeil (Essonne)'),None,'Commis','CBL20 CBL19 CBL21 CBL23 CBL24','Probablement le petit-fils de huit ans en 1886. En 1906 Armand est chef de ménage, commis chez M. Pasquet. Sa mère Geneviève habite avec lui. À vérifier sur la naissance.')
])
unions.append((974578,None,974506,None,None,'CBL23 CBL24 CBL19 CBL20'))

people.extend([
 (974804,974570,True,'Marie Louise','THÉFENNE','F',('ABT 1875',''),None,'','TEIL2 TFD2 TFD8 TFD9', 'Onze ans en 1886 à La Vallée. Le recensement donne le lien de fille, sans date de naissance exacte. Jeanne, seize ans à Dinan en 1891, pourrait être la même enfant. Les recherches avec les noms des parents font ressortir Jeanne Louise Marie Théfenne, née en 1874 dans le Morbihan et peut-être décédée en 1893 dans les Côtes-du-Nord. Comparer les actes à Saint-Gérand et Dinan avant de trancher.'),
 (974805,974570,True,'François','THÉFENNE','M',('ABT 1876',''),None,'','TEIL2 TFD3', 'Dix ans à La Vallée, recensé entre Marie Louise et Louis. Cinq ans après, un Jean de quinze ans figure entre Jeanne et Louis à Dinan. Même rang et même génération, mais il manque un acte qui relie les deux prénoms.'),
 (974806,974570,True,'Célimène','THÉFENNE','F',('ABT 1882',''),None,'','TEIL2 TFD4 TFD10 TFD18 TFD17 TFD19', 'Quatre ans. Dernière ligne du hameau de La Vallée en 1886. Vérifier la graphie du prénom sur la naissance. Le prénom lu sous réserve à Teillé est conforté par la naissance indexée en Sarthe de Célimène Désirée, fille probable de Louis Marie Théfenne et Jeanne Marie Courtel. Chercher à Saint-Rémy-de-Sillé en 1882. À Dinan, l’index automatique lit Célinene, huit ans en 1891. En 1906, à Saint-Brandan, la transcription donne Célinine, vingt-trois ans, entre Louis Marie et Yvonne. Même écart d’âge que quinze ans plus tôt à Dinan.'),
 (974807,974570,False,'Léontine Marie','THÉFENNE','F',('ABT 1883','Sarthe'),('26 SEP 1885','Teillé (Loire-Atlantique)'),'','TEIL1 TFD11', 'Morte à trois heures de l’après-midi à La Vallée à vingt-deux mois. Le lieu de naissance se lit Saint-Rémy-de-Sillé-le-Guillaume. La recherche à Saint-Rémy-de-Sillé donne une Léontine Marie en 1883, avec la variante Coutel pour sa mère. Vérifier la commune et la graphie dans le registre.'),
 (974808,974570,False,'Constant Jean Louis','THÉFENNE','M',('12 DEC 1886','Teillé (Loire-Atlantique)'),('20 APR 1887','Teillé (Loire-Atlantique)'),'','TEIL3 TEIL4 TEIL5 TEIL6','Né à trois heures du matin, déclaré à seize heures par son père. Mort à quatre mois à La Vallée, sept semaines après sa mère. Deux voisins déclarent le décès.'),
 (974809,None,False,'Laurent','THÉFENNE','M',('ABT 1810','Plémet (Côtes-d’Armor)'),('9 APR 1895','La Prénessaye (Côtes-d’Armor)'),'','GAT5 GAT6 GAT1 GAT4','Teffaine au mariage et Théfenne au décès, même épouse et mêmes parents dans les relevés. Fils de Joseph Joachim et de Jeanne Gegouic. La naissance reste à préciser.'),
 (974810,None,False,'Jeanne','VROT','F',('11 FEB 1816','La Prénessaye (Côtes-d’Armor)'),('13 AUG 1898','La Prénessaye (Côtes-d’Armor)'),'','GAT7 GAT5 GAT8 GAT1 GAT4','Fille de Simon et de Noëlle Gapaillart ou Gapaillard. Les relevés du mariage et du décès donnent le même époux sous deux graphies.'),
 (974811,None,False,'François','COURTEL','M',('ABT 1816',''),None,'','GAT9 GAT1 TEIL4','Vingt-sept ans en février 1843. Selon le relevé fils de François Courtel et Jeanne Lebas. Le décès de sa fille nomme aussi son épouse.'),
 (974812,None,False,'Périne','LABROUSSE','F',('ABT 1821',''),None,'','GAT9 GAT1 TEIL4','Fille de Mathurin et de Julienne Guillemot dans le relevé de La Prénessaye. La graphie de Teillé, au décès de Jeanne, est Perrine Labrosse.'),
 (974813,974583,True,'Pierre Mathurin','PLANCHETTE','M',('ABT 1835','Calorguen (Côtes-d’Armor)'),None,'','GAT10 GAT3 GAT11 GAT2 GAT12 GAT13 GAT18 GAT19','Quarante ans en 1875. Le relevé du mariage le dit originaire de Calorguen. Un enfant sans prénom en 1877 et une Eugénie Françoise née avant le mariage restent à vérifier à Lanvallay.'),
 (974814,974584,True,'Françoise Yvonne','RENAULT','F',('ABT 1846','Aucaleuc (Côtes-d’Armor)'),None,'','GAT10 GAT3 GAT11 GAT2 GAT14 GAT15 GAT18 GAT19','Vingt-neuf ans au mariage de Lanvallay. Les relevés de naissance de Jules et de Louisa donnent les deux prénoms de leur mère.'),
 (974815,974581,False,'Jules Francis Marie','PLANCHETTE','M',('22 APR 1880','Dinan (Côtes-d’Armor)'),None,'','GAT11 GAT3','Le relevé de sa naissance donne les mêmes parents que celui de Louisa, trois ans plus tard.'),
 (974816,None,False,'Anne Marie Angélique','MORIN','F',('ABT 1853','Le Fœil (Côtes-d’Armor)'),None,'','GAT4 GAT16 GAT17 GAT20 GAT21 TFD1 TFD5', 'Fille de Jean Pierre Morin et Marie Joseph Tocque selon le relevé de Dinan. Une naissance au nom d’Yvonne Jeanne Marie le 29 décembre 1890 reste à contrôler, le champ du sexe est discordant. L’index du recensement indique une Anne Morin de trente-huit ans et une petite Yvonne de trois mois dans le même ménage. Il donne le sexe féminin à l’enfant.'),
 (974817,974582,True,'Angélique Marie Joseph','THÉFENNE','F',('26 AUG 1892','Dinan (Côtes-d’Armor)'),None,'','GAT17 GAT4 TFD20 TFD19 TFD17', 'Le relevé de sa naissance réunit les deux noms des mariés de 1889. À Saint-Brandan en 1906, Angélique, treize ans, figure juste après Yvonne dans le foyer de Louis Marie. Vérifier les lieux de naissance sur la feuille de ménage.'),
 (974818,None,False,'Mathurin Raoul François','PLANCHETTE','M',('ABT 1796','Calorguen (Côtes-d’Armor)'),('30 JUN 1870','Lanvallay (Côtes-d’Armor)'),'','GAT12 GAT13 GAT10','Fils de Joseph et de Françoise Revault. Le relevé du décès ne donne que le premier prénom, avec les mêmes parents et la même épouse.'),
 (974819,None,False,'Marguerite','JACQUES','F',('ABT 1810','Calorguen (Côtes-d’Armor)'),None,'','GAT12 GAT13 GAT10','Le relevé du mariage la dit âgée de dix-sept ans et fille de Jean Jacques et de Marie Frin.'),
 (974820,None,False,'François','RENAULT','M',('ABT 1823','Aucaleuc (Côtes-d’Armor)'),('20 FEB 1865','Aucaleuc (Côtes-d’Armor)'),'','GAT14 GAT15 GAT10','Fils de François et Isabelle Lefort ou Le Fort. Quarante-deux ans au décès, le relevé donne les mêmes parents et la même épouse.'),
 (974821,None,False,'Françoise','CHEVALIER','F',('ABT 1815','Trébédan (Côtes-d’Armor)'),None,'','GAT14 GAT15 GAT10','Trente ans au mariage à Aucaleuc selon le relevé. Fille de Jean Chevalier et Françoise Durand.')
])
unions.extend([
 (974579,974809,974810,'12 OCT 1840','La Prénessaye (Côtes-d’Armor)','GAT5 GAT6 GAT8'),
 (974580,974811,974812,'20 FEB 1843','La Prénessaye (Côtes-d’Armor)','GAT9 GAT1 TEIL4'),
 (974581,974813,974814,'14 APR 1875','Lanvallay (Côtes-d’Armor)','GAT10 GAT3 GAT11'),
 (974582,974772,974816,'9 FEB 1889','Dinan (Côtes-d’Armor)','GAT4 GAT17 GAT20 GAT21'),
 (974583,974818,974819,'23 OCT 1827','Calorguen (Côtes-d’Armor)','GAT12 GAT13 GAT10'),
 (974584,974820,974821,'30 APR 1845','Aucaleuc (Côtes-d’Armor)','GAT14 GAT15 GAT10')
])

# La pierre et le registre militaire s’accordent sur le soldat. Son identité avec les deux Jacob reste à démontrer.
people.append((974822,None,False,'Frank Jacob','BRUHMULLER','M',('22 JUN 1886',''),('1 JUL 1955',''),'Soldat dans l’armée américaine','TGS1 TGS2 TGS3 TGS6 MLD31 BFL14 MLD14 MLD15 MLD17 MLD18 TGS4 TGS5','Francis J. à l’entrée du registre, Frank J. à sa démobilisation, Frank Jacob à Togus. Même unité et même date de naissance. En 1918 il réside à Lewiston. La notice publiée en 1929 donne Ausable, Michigan. Un Jacob Brühmüller est né ce jour-là à Moyeuvre. Ni les parents du soldat ni son lieu de décès ne sont établis. La sépulture est à Togus, section U, n° 5028.'))
relations.extend([
 (974822,974801,'Identité possible','Identité possible','BFL14 TGS2 TGS3'),
 (974822,974266,'Identité possible','Identité possible','MLD14 MLD15 MLD17 MLD18 TGS1 TGS2 TGS3')
])


people.extend([
 (974823,None,False,'Mathias','KIEFFER','M',None,None,'Chef d’atelier','RMK1 RMI10 RMI11','Domicilié à Metz au mariage de son fils. Le mariage indexé en 1877 à Metz reste à vérifier.'),
 (974824,None,False,'Margaretha','STAAR','F',None,None,'','RMK1 RMI10 RMI11','Mère de Stanislaus Luzian, à Metz en 1906. Marguerite dans un relevé de mariage de 1877.'),
 (974825,None,False,'Jean','SCHMITT','M',None,None,'','RMK4 RMI2 RMI12 RMI13','Père de la mariée dans la table de 1882. Comparer avec le mariage Schmit et Royer relevé à Rombas en 1848.'),
 (974826,None,False,'Anne Marie','ROYER','F',None,None,'','RMK4 RMI2 RMI12 RMI13','Mère d’Anne Marie Marguerite Schmitt. La mariée de Rombas en 1848 est indexée Marie. Il faut vérifier son identité.')
])
unions.extend([
 (974585,974823,974824,None,None,'RMK1'),
 (974586,974825,974826,None,None,'RMK4 RMI2')
])

people.append((974827,None,False,'Pierre Louis','CONSOLINI','M',None,None,'','RKX1','Époux de Madeleine Charlotte Kreuz. Elle est déjà veuve le 20 décembre 2011.'))
unions.append((974587,974827,974484,None,None,'RKX1'))

# Séparer le soldat identifié par la commune et l’enfant du foyer Brauner.
people.extend([
 (974828,None,False,'Martin','BROWNER','M',('JUN 1836','Williamsville (New York, États-Unis)'),('13 AUG 1864','Annapolis (Maryland, États-Unis)'),'Cultivateur, soldat de la compagnie M du 8ᵉ régiment d’artillerie de New York','SHB18 SHB19 SHB20 HUD13 HUD20 HUD21 ANN1 ANN2 ANN3 ANN5 ANN6 ANN7 ANN8 ANN16', 'Le registre de Sheldon donne Nicholas et Mary, une naissance en juin 1836 et un décès le 13 août 1864. Les états de New York concordent sur le décès. La stèle au nom de Martin Brownie, section C, tombe 964, donne la même unité mais le 14 août. Identification très probable. Le rapprochement avec le fils de Madelaine Hübsch et les 70 jours de captivité demandent deux vérifications distinctes. Le prénom et le métier sont compatibles avec ceux du jeune homme recensé à Sheldon en 1860.')
])
relations.append((974828,968423,'Identité possible','Identité possible','SHB2 SHB12 SHB18 SHB19 SHB20 ANN8'))

# Relevés de Leintrey et de Donnelay. Les actes tardifs de Paul Victor donnent Gissel.
people.extend([
 (974829,None,False,'Jean Michel','KISSEL','M',('ABT 1830',''),None,'','KJD1 KJD2 KJD4 KJD6 KMC1 KMC2 KMC22 KMC3 KMC4 KMC5 LXR1 LXR2 LXR9 LXR10 LXR14 LXR18 LXR24', 'Père probable de Marie Louise, au vu des relevés de Leintrey en 1862 et de Donnelay en 1888. Mariage probable à Vého en 1858. Les relevés suggèrent six enfants jusqu’en 1869. Vérifier les naissances sur les registres de Vého et de Leintrey. Dans les transcriptions de Xures, Jean Michel, puis Michel, est berger en 1881, 1886 et 1891. Le nom passe de Kissel à Rissel. Adélaïde et les enfants permettent de suivre le ménage. Relire les pages manuscrites.'),
 (974830,None,False,'Adélaïde','ANDRÉ','F',('ABT 1830',''),None,'','KJD1 KJD3 KJD4 KJD5 KMC1 KMC2 KMC22 KMC3 KMC4 KMC5 LXR1 LXR2 LXR9 LXR10 LXR15 LXR19 LXR24', 'Mère probable de Marie Louise, au vu des relevés de Leintrey en 1862 et de Donnelay en 1888. Mariage probable à Vého en 1858. Les relevés suggèrent six enfants jusqu’en 1869. Vérifier les naissances sur les registres de Vého et de Leintrey. En cherchant à son nom, on retrouve à Leintrey en 1872 les six enfants attendus sous le nom de Rissel. À Xures en 1881, trois enfants portent encore ce nom dans la transcription, tandis que le père est indexé Kissel. La mention « berger » se répète sur les cinq lignes, sans permettre de lui attribuer un métier.'),
 (974831,None,False,'Émile','COIFFIER','M',None,None,'','KJD13 KJD14 KJD15 GHC42_39','Le prénom du père de Fernand est compatible avec celui du mari de Camille dans l’arbre. Vérifier la naissance de 1914.'),
 (974832,974589,True,'Fernand Firmin','COIFFIER','M',('3 FEB 1914','Donnelay'),('7 NOV 1994','Dieuze'),'','BREI1994 KJD13 KJD14 KJD15','Décès n° 66. Les mentions de l’enfant, de la mère et du père renvoient à une même naissance. Filiation probable.'),
 (974833,974590,True,'Léa','CROUVOISIER','F',('5 FEB 1914','Donnelay'),('23 NOV 1998','Dieuze'),'','CIN1999 KJD16 KJD17 KJD18 LEA40','Décès n° 61 enregistré dans le fichier de 1999. À distinguer d’Apolline Léa, née à Juvelize le 9 juillet 1914.'),
 (974834,None,False,'Sophie','CROUVOISIER','F',None,None,'','KJD16 KJD17 KJD18 KJD19 KJD20 KJD21','Mère possible de trois filles à Donnelay. Un arbre appelle Marie Adélaïde Victoire « dite Sophie ». Vérifier le nom complet et l’âge de la mère dans les actes avant de réunir ces deux identités.'),
 (974835,974590,True,'Sophie Louise','CROUVOISIER','F',('1916','Donnelay'),None,'','KJD16 KJD17 KJD19','Le relevé donne une naissance en 1916. Une entrée de décès semble concerner cette même enfant, sans date visible.'),
 (974836,974590,True,'Yvonne Marguerite','CROUVOISIER','F',('25 JAN 1924','Donnelay'),('25 FEB 2000','Dieuze'),'','PPI00 KJD16 KJD17 KJD20','Décès n° 14. Le relevé de mariage fait ressortir une mère prénommée Sophie. Filiation à vérifier.')
])
unions.extend([
 (974588,974829,974830,'1858','Vého (Meurthe-et-Moselle)','KJD1 KJD2 KJD3 KJD4 KJD5 KJD6 KMC1 KMC2 KMC22 LXR24'),
 (974589,974831,965465,None,None,'KJD13 KJD14 KJD15 GHC42_39'),
 (974590,None,974834,None,None,'KJD16 KJD17 KJD18 KJD19 KJD20')
])
relations.append((974834,965464,'Identité possible','Identité possible','KJD8 KJD16 KJD17 KJD21'))

# Paris XXe. Les renvois du mariage de Georges et Jeanne conduisent à deux actes distincts.
people.extend([
 (974837,None,False,'Oscar','GAVÉRIAUX','M',None,('BEF 7 AUG 1915',''),'Tisseur','JGA2 JGA3 JGA1 JVR4 JVR1 JGM1 JGM3 JGM4', 'Il signe à la naissance de Jeanne en 1896 et à celle de son fils Oscar en 1901. Il a alors respectivement 27 et 32 ans. Eugénie est dite veuve à son remariage le 7 août 1915. Tisseur en juin 1899, il déclare la naissance de Madeleine. Jean Gavériaux, tisseur rue des Panoyaux, est témoin. Le lien de ce dernier avec Oscar reste à établir.'),
 (974838,974610,False,'Eugénie Adolphine','RICHEZ','F',('23 FEB 1877','Bohain (Aisne)'),('20 MAY 1920','Paris 20ᵉ'),'Ourdisseuse, tisseuse puis passementière','JGA3 JGA2 JGA1 JGA5 JVR1 JVR2 JVR3 JVR4 JGM1 JGM3 JGM4 JVR39 JVR40 JVR31', 'Les actes de mariage et de décès se lisent tous deux « vingt trois » pour le jour de sa naissance à Bohain. Rue Moret en 1896, rue des Partants en 1901, elle se remarie le 7 août 1915 avec Julien Jouve. Les deux époux donnent le 43 rue des Panoyaux. Elle y meurt à quatre heures du matin. Jeanne donne cette adresse 86 jours plus tard. En 1899, elle figure comme ménagère à la naissance de Madeleine. Le 7 janvier 1909, une Eugénie Richez de trente et un ans, déjà passementière, signe aux noces de Marie Antoinette Jouve, avec Julien. Tout indique qu’il s’agit des futurs époux.'),
 (974839,974591,False,'Jeanne','GAVÉRIAUX','F',('21 OCT 1896','Paris 11ᵉ'),('1 NOV 1980','Quimper (Finistère)'),'Brunisseuse','JGA2 JGA1 JGA3 VS80 JGA6 JGA8 JVR4 JVR1 JGM1 JGM3 JGM4 JGM5 JGM6 JGM7', 'Née à quinze heures, avenue Parmentier. L’acte de naissance n° 4643 renvoie au mariage du 14 août 1920 et au décès à Quimper. Le fichier national donne le même jour et le même arrondissement de naissance. Le Georges Gavériaux né en 1902 dans le 20ᵉ a d’autres parents. En 1901, son père déclare son frère Oscar. À son mariage, le témoin Julien Jouve est très probablement le second mari de sa mère. Au 3 rue des Mûriers avec Georges en 1926 et en 1931. Au 7 rue Vidal-de-la-Blache, le recensement de 1936 répète le métier de concierge par un signe de renvoi. Madeleine, sa sœur, était elle aussi brunisseuse à son premier mariage.'),
 (974840, 974611, False, 'Julien', 'JOUVE', 'M', ('7 MAY 1878', 'Paris 11ᵉ'), ('13 JAN 1926', 'Paris 20ᵉ'), 'Teinturier, limonadier puis manœuvre', 'JGA3 JGA1 JVR3 JVR1 JVR2 JVR9 JVR31 JVR32 JVR33 JVR39 JVR40 JMO5 PECN1', 'À sa naissance, son père précise ne pas savoir signer. Julien signe à son mariage avec Eugénie Richez, le 7 août 1915. Un témoin du mariage de Jeanne en 1920 porte le même nom, exerce le même métier et habite la même rue. Les signatures se ressemblent. Il s’agit très probablement de lui. Le 2 mars 1907, un témoin du mariage de son frère Jean Paul Alphonse se nomme Julien Jouve, étireur au 26 rue Duris. Le témoin se voit donner 29 ans deux mois avant son anniversaire. À la classe 1898, Julien est teinturier. Le matricule 3671 donne le 26 rue Duris puis le 43 rue des Panoyaux. Sa campagne contre l’Allemagne est décomptée du 4 août 1914 au 30 janvier 1919. À son décès à huit heures quarante, il est manœuvre et veuf d’Eugénie Adolphine Richez. Son acte n° 175, dressé le 14 janvier, concorde avec le matricule et la table. Sa sœur Marie Antoinette se marie en janvier 1909. Julien, limonadier, signe au-dessous d’Eugénie Richez. Il donne la même adresse qu’elle, 3 rue Élisa-Borey, déjà inscrite dans son registre militaire le 17 février 1908. Le 26 novembre 1906, teinturier, il déclare avec Paul le décès de leur beau-frère Édouard Joseph Morel. Ils donnent tous deux le 26 rue Duris. Le 15 décembre 1913, il signe de nouveau avec Paul, cette fois au décès de leur mère. Limonadier, il habite au 43 rue des Panoyaux.'),
])
unions.extend([
 (974591,974837,974838,None,None,'JGA2 JGA3 JGA1 JVR4 JVR1 JGM1 JGM3 JGM4'),
 (974592,974840,974838,'7 AUG 1915','Paris 20ᵉ','JGA3 JVR1 JVR2 JVR3'),
 (974593,974796,974839,'14 AUG 1920','Paris 20ᵉ','JGA1 JGA2')
])

# Luméville. Le second mariage de Joseph à Dainville identifie sa première épouse.
people.extend([
 (974841,974410,False,'Marie Emélie','GARNIER','F',('16 MAR 1850','Luméville-en-Ornois (Meuse)'),None,'','HLG3 HLG4 HLG5 PMTV27','Née à vingt heures et déclarée le lendemain. Acte n° 2 sur cinq naissances de l’année. Son nom aux deux tables ne désigne qu’une enfant. Rien n’indique si elle vit encore au décès de sa mère.'),
 (974842,974624,False,'Marie Anne','PESEY','F',('4 NOV 1775','Badonvilliers (Meuse)'),('27 AUG 1825','Luméville-en-Ornois (Meuse)'),'','HLG8 HLG9 HLG13 HLG14 HLG15 HLG16 HLG20 HLG24 HLG25 HLG26 HLG27 HLG28 HLG29 HLG30 HLG31 HLG34 HLG35 HLG37 HLG38 HLG39', 'Marie Anne à la naissance de Félicité, Marianne au remariage de Joseph. Son nom se lit Pesey dans les tables de Luméville, Peset ou Pezet dans les actes de mariage. Le garde forestier déclare son décès rue de l’Église le 27 août 1825. À Dainville, il est à nouveau question du 27 août 1825 et de sa première femme. Les bans de 1823 nomment Marie Anne Pezet comme mère de Marie Garnier. Nicolas Pezet, qui signe au mariage de Marie Garnier en 1823, y est dit oncle de la mariée. En 1826, un témoin du même nom est beau-frère de Joseph Garnier. Au baptême, elle porte les mêmes prénoms que sa mère et sa marraine. Le 21 décembre 1799 à Demange-aux-Eaux, Marianne Pezet épouse Joseph Garnier. L’acte rappelle son jour de naissance et ses parents. Le baptême du 4 novembre 1775 figure deux fois dans le registre numérisé, aux vues 18 et 26. Sa sœur Marie a été baptisée le 11 avril 1774. Le 3 janvier 1809, elle met au monde une fille qui reçoit les mêmes prénoms qu’elle. Son âge dans cet acte, vingt-neuf ans, diffère de celui que donne son baptême, trente-trois ans.'),
 (974843,974595,False,'Marie Félicité','GARNIER','F',('1 JUL 1819','Badonvilliers (Meuse)'),None,'Lingère','HLG7 HLG8 HLG9 HLG10 PMTV24 HLG2 HLG13 HLG14 HLG15 HLG16 HLG20 HLG24 HLG25', 'Déclarée par son père à Badonvilliers le 2 juillet 1819, le lendemain de sa naissance. Elle signe avec lui au mariage du 23 juillet 1844. Cet acte et celui du remariage de Joseph à Dainville renvoient tous deux au décès de sa mère le 27 août 1825. Victor Céleste et Magdelaine Ursule sont ses demi-frère et demi-sœur. Sa sœur Marie se marie en 1823, quand Félicité a trois ans.'),
 (974844,None,False,'Jean Baptiste','MILLET','M',None,None,'Scieur de long','HLG9 HLG10 PMTV24 HLG2 HLG3 HLG20', 'Il épouse Marie Félicité Garnier, le 23 juillet 1844 à dix heures. Un homonyme figure sous une autre date dans la table. Gendre par alliance de Magdelaine Courtois en 1847 et probablement témoin à la naissance de Marie Emélie. Le remariage de Joseph explique le lien par alliance. Félicité est née de son premier mariage.'),
 (974845,None,False,'Nicolas','COURTOIS','M',None,None,'Cultivateur','HLG6 HLG2 HLG20', 'Nicolas le jeune au baptême de Magdelaine le 20 février 1790. Cultivateur, présent au mariage de sa fille en 1826 avec Pierre, le frère de la mariée.'),
 (974846,None,False,'Ursule','PARMENTIER','F',None,None,'','HLG6 HLG2 HLG20', 'Son nom figure au baptême de sa fille Magdelaine le 20 février 1790 puis au mariage de celle-ci en 1826. Sa petite-fille née à Horville en 1827 porte le prénom d’Ursule en second.')
])
unions.extend([
 (974594,974845,974846,None,None,'HLG6 HLG20'),
 (974595,974786,974842,'21 DEC 1799','Demange-aux-Eaux (Meuse)','HLG9 HLG8 HLG2 HLG13 HLG14 HLG15 HLG16 HLG20 HLG27 HLG28 HLG29 HLG31 HLG39 HLG40'),
 (974596,974844,974843,'23 JUL 1844','Luméville-en-Ornois (Meuse)','HLG9 HLG10 HLG8 PMTV24')
])

people.extend([
 (974847,974573,False,'Magdelaine Ursule','GARNIER','F',('11 MAY 1827','Horville (Meuse)'),None,'','HLG17 HLG18 HLG19 HLG1 HLG20 HLG6', 'Sa naissance est déclarée le 12 mai. Le père, garde forestier, précise que sa fille est née la veille à neuf heures du soir. Les tables donnent le jour de l’acte. Sa mère s’appelle Magdelaine, sa grand-mère maternelle Ursule.')
])

# Deux branches proposées d’Yvette. Les notices d’un même auteur ne sont pas indépendantes.
people.extend([
 (974848,971721,True,'Maria Catharina','RÖDER','F',('15 APR 1795','Geislautern (Sarre)'),('16 MAR 1814','Geislautern (Sarre)'),'','KGE1 KGE5','Selon la notice 411 de Klein, elle meurt à dix-huit ans, cinquante jours après sa mère. Les actes restent à lire. Cause inconnue.'),
 (974849,971721,True,'Marie Louise','RÖDER','F',('21 SEP 1788','Geislautern (Sarre)'),('4 JAN 1858','Ludweiler (Sarre)'),'','KGE1 KGE2 KGE10 KGE11 KGE12','La notice 905 la relie à Peter Fuchs. Le mariage proposé le 5 février 1811 tomberait le même mardi 5 février que la noce de ses parents en 1788. Contrôler la variante Anna Luisa Cleß pour la mère.'),
 (974850,None,False,'Peter','FUCHS','M',('10 AUG 1790','Berschweiler'),None,'','KGE2 KGE10 KGE11','Fils de Maria Magdalena Fuchs selon Klein. Un arbre le dit mineur et journalier. Les métiers et la date du mariage restent à confirmer.'),
 (974851,974597,True,'Sophie Louise Madelaine','FUCHS','F',('5 DEC 1811','Geislautern (Sarre)'),('11 FEB 1877',''),'','KGE2','Klein lui donne Johann Georg Simon pour époux le 18 novembre 1830.'),
 (974852,974597,True,'Sebastian Friedrich','FUCHS','M',('31 MAR 1813','Geislautern (Sarre)'),None,'','KGE2','Klein le fait épouser Susanna Margaretha Gräser le 7 novembre 1833.'),
 (974853,974597,True,'Peter','FUCHS','M',('1 DEC 1814','Fürstenhausen (Sarre)'),('19 SEP 1863','Ludweiler (Sarre)'),'','KGE2 KGE12','Selon Klein, il porte le prénom de son père. Le nom de sa grand-mère maternelle diffère selon les généalogies.'),
 (974854,974597,True,'Sophie Karoline','FUCHS','F',('7 OCT 1816','Geislautern (Sarre)'),None,'','KGE2','La notice 905 signale son mariage avec Daniel Krebs le 14 avril 1841 à Ludweiler.'),
 (974855,None,False,'Anne Marie','FABER','F',None,None,'','WGN2 WGN1 WGN21 WGN24','Le relevé du mariage de 1826 concorde avec le patronyme de la première épouse de Pierre Nieser. Les cinq enfants figurent dans le même arbre.'),
 (974856,974598,True,'Ève','NIESER','F',('9 FEB 1827',''),None,'','WGN2 WGN1','Première naissance rapportée pour Anne Marie Faber.'),
 (974857,974598,True,'Anne Marie','NIESER','F',('22 SEP 1829',''),None,'','WGN2 WGN1','L’arbre lui donne les deux prénoms de sa mère.'),
 (974858,974598,True,'Guillaume','NIESER','M',('20 JUL 1833',''),None,'','WGN2 WGN1','Naissance proposée par Engelbert Steinbach.'),
 (974859,974598,True,'Mathias','NIESER','M',('1 SEP 1836',''),None,'','WGN2 WGN1','Naissance proposée par Engelbert Steinbach.'),
 (974860,974598,True,'François','NIESER','M',('6 NOV 1839','Hombourg-Haut'),('7 JUN 1848','Hombourg-Haut'),'','WGN3 WGN24 WGN2','Un fils de Pierre Nieser et d’une mère Faber apparaît dans les relevés. Selon Steinbach, il meurt à huit ans. Ne pas le confondre avec le fils de Marguerite Wirig né en 1852.'),
 (974861,None,False,'Pierre','GORGES','M',('6 JAN 1852','Bouzonville'),('6 JUL 1927','Stiring-Wendel'),'Berger, journalier','WGN10 WGN30 WGN32 WGN9','Fils de Jacques Gorges et Marie Anne Boulogne selon Steinbach. Les relevés du mariage et du décès indiquent 1852. Une mention de 56 ans en 1927 est incompatible avec cette naissance. Vérifier les actes avant de retenir un âge.'),
 (974862,974599,True,'Auguste','GORGES','M',('20 JUN 1875','Condé-Northen'),('5 APR 1957',''),'Mineur','WGN11 WGN10','Premier des sept enfants cités par Steinbach.'),
 (974863,974599,True,'Marie','GORGES','F',('18 JAN 1877','Hombourg-Haut'),None,'','WGN12 WGN10','Steinbach la fait naître dans la commune où sa mère se serait mariée en 1874.'),
 (974864,974599,True,'Georges Jean','GORGES','M',('31 OCT 1878','Bionville-sur-Nied'),('15 MAR 1954','Petite-Rosselle'),'Mineur','WGN13 WGN10','L’arbre donne le même métier à Auguste, Georges Jean et Nicolas.'),
 (974865,974599,True,'Nicolas','GORGES','M',('13 APR 1882','Fouligny'),('18 NOV 1951','Stiring-Wendel'),'Mineur','WGN14 WGN10 WGN34','Le relevé du décès concorde sur l’année de naissance et les parents. Il aurait épousé Catherine Klein à Forbach en 1907.'),
 (974866,974599,True,'Victor','GORGES','M',('27 MAR 1886','Fouligny'),('17 NOV 1953',''),'','WGN15 WGN10','Deuxième naissance à Fouligny dans la liste des enfants du couple.'),
 (974867,974599,True,'Eugénie','GORGES','F',('2 NOV 1887','Fouligny'),None,'','WGN16 WGN33 WGN10','Un relevé du mariage avec Brechbuhl en 1917 donne 1887 et les parents attendus. La date précise reste fragile, un rapprochement automatique figure dans la généalogie.'),
 (974868,974599,True,'Adélaïde','GORGES','F',('2 NOV 1887','Fouligny'),('17 SEP 1964','Freyming-Merlebach'),'','WGN17 WGN10','Même naissance proposée que pour Eugénie. Un seul auteur pour les deux fiches. Vérifier si deux déclarations concernent bien deux filles. Lieu du décès sous le nom actuel de la commune.'),
 (974869,None,False,'Catherine','KLEIN','F',('24 MAY 1886','Karlsbrunn (Sarre)'),None,'','WGN14 WGN18 WGN20 WGN35 WGN36', 'Steinbach cite le livre de Karlsbrunn, n° 292.1, pour sa naissance. Il la donne pour fille de Michel Klein et Magdalena Blaser et épouse de Nicolas Gorges. Le décès proposé le 15 octobre 1971 à Stiring-Wendel n’a pas été retrouvé dans le fichier annuel de l’Insee. Contrôler l’acte. Ne pas la confondre avec l’épouse de Joseph Théodore Kopp à Riedseltz.'),
 (974870,974600,True,'Catherine','GORGES','F',('25 NOV 1912','Stiring-Wendel'),('1 APR 1917','Stiring-Wendel'),'','WGN18 WGN14 WGN19','Le même arbre mentionne aussi une entrée Nicolas au 25 novembre 1912. Vérifier le nombre de naissances avant de compter un second enfant.'),
 (974871,974600,True,'Nicolas','GORGES','M',('14 OCT 1916','Stiring-Wendel'),('19 NOV 1994','Forbach'),'','BREI1994 WGN20 WGN14','Le fichier Insee de 1994 indique les deux dates et les deux communes, acte de décès n° 437. Les parents sont proposés par Steinbach. Le fichier ne tranche rien sur la naissance signalée en 1912.'),
 (974872,None,False,'Joseph','KEFF','M',('7 JUN 1844','Hombourg-Haut'),None,'Ouvrier métallurgiste','WGN7 WGN6 WGN27','Fils de Joseph Keff et Ève Hoerner selon Steinbach. Le relevé du mariage conforte le rapprochement avec Marguerite Nieser en 1872.')
])
unions.extend([
 (974597,974850,974849,None,None,'KGE2 KGE10 KGE11 KGE12 KGE5'),
 (974598,968409,974855,'1826',None,'WGN21 WGN1 WGN2'),
 (974599,974861,968413,'9 SEP 1874','Hombourg-Haut','WGN9 WGN10 WGN29 WGN30'),
 (974600,974865,974869,'23 JUL 1907','Forbach','WGN14 WGN35'),
 (974601,974872,968411,'27 JUN 1872','Hombourg-Haut','WGN6 WGN7 WGN27')
])

# Anne, sœur d’Élisabeth et de Pierre Leidinger. Mariage lu en entier, enfants proposés par les relevés.
people.extend([
 (974873,974603,False,'Johann Georg','SCHMITT','M',('19 OCT 1850','Éguelshardt (Moselle)'),None,'Journalier','ANNL1 ANNL2 ANNL3 ANNL5 ANNL6 ANNL7', 'L’acte de mariage le domicilie à Sarreguemines. On lit Tagner pour le marié et son père, et Egelshardt pour le village d’origine. La date de naissance le situe à moins d’un mois de ses vingt-quatre ans. Au mariage, l’officier énumère les extraits de décès des six ascendants du marié, ses deux parents et ses quatre grands-parents. S’y ajoute celui de la mère d’Anne. Le père de celle-ci est présent.'),
 (974874,974619,False,'Johann Georg','SCHMITT','M',None,('BEF 21 SEP 1874','Éguelshardt (Moselle)'),'Journalier','ANNL1 ANNL5 ANNL7', 'Le mariage le désigne comme Johann Georg Schmitt senior, journalier à Éguelshardt, fils de Georg Schmitt et d’Elisabetha. L’extrait de son décès semble donner le 14 juin 1872. La date reste à contrôler dans le registre d’Éguelshardt.'),
 (974875,974620,False,'Magdalena','DILLMANN','F',None,('BEF 21 SEP 1874','Éguelshardt (Moselle)'),'','ANNL1 ANNL5 ANNL8', 'Dans le mariage de son fils, on croit lire Magdalena dite Regina Dillmann. L’officier cite le décès de ses deux parents, Nicolaus et Elisabetha. La date de son propre décès paraît être le 14 mars 1862 à Éguelshardt. L’acte local reste à retrouver.'),
 (974876,974602,True,'Marie','SCHMITT','F',('1875','Éguelshardt (Moselle)'),None,'','ANNL6 ANNL1 ANNL9', 'Une autre Marie est signalée en 1881. Le relevé de décès ne permet pas de choisir entre les deux. Le décès ressort en limitant la recherche à 1883. Les deux naissances sont antérieures.'),
 (974877,974602,True,'Anne','SCHMITT','F',('1877','Éguelshardt (Moselle)'),None,'','ANNL6 ANNL1','Le relevé sous les noms des deux parents fait apparaître une fille qui porterait le prénom de sa mère.'),
 (974878,974602,True,'Georges','SCHMITT','M',('1879','Éguelshardt (Moselle)'),None,'','ANNL6 ANNL1','Année et filiation proposées à partir de la recherche par parents. Acte à contrôler.'),
 (974879,974602,True,'Marie','SCHMITT','F',('1881','Éguelshardt (Moselle)'),None,'','ANNL6 ANNL1 ANNL9', 'Seconde naissance sous le prénom Marie. Il faut relever les deux actes, de 1875 et de 1881, avant de rattacher un décès. Le décès ressort en limitant la recherche à 1883. Les deux naissances sont antérieures.'),
 (974880,974602,True,'Joséphine','SCHMITT','F',('1883','Éguelshardt (Moselle)'),None,'','ANNL6 ANNL1 ANNL12 ANNL11', 'Naissance proposée par le relevé associatif sous les noms du couple. Un décès en 1904 sous les mêmes filtres de parents indique une naissance vers 1883. Il faut vérifier l’acte.'),
 (974881,974602,True,'Jean Baptiste','SCHMITT','M',('1884','Éguelshardt (Moselle)'),None,'','ANNL6 ANNL1 ANNL12 ANNL10', 'Le relevé situe une naissance en 1884 et un décès en 1885. Si les deux actes concernent cet enfant, il avait moins de deux ans.')
])
unions.extend([
 (974602,974873,960020,'21 SEP 1874','Sarreguemines (Moselle)','ANNL1 ANNL2 ANNL3 ANNL4'),
 (974603,974874,974875,None,None,'ANNL1 ANNL5')
])

people.append((974882,None,False,'Roger Alfred','VINT','M',('1897','Wakefield, Massachusetts, États-Unis'),('MAY 1972','Malden, Massachusetts, États-Unis'),'Secrétaire','MLD21 VNT1 VNT2 VNT3 VNT9 VNT10 VNT11 VNT4 VNT5 VNT6 VNT7 VNT8 MLD33 MLD17 MLD18 MLD20 MSO1 MSO4','Époux d’Anna Bruhmuller. En 1940, Anna indique pour Roger quatre années de secondaire achevées et 45 heures de secrétariat à la Grande Loge dans la semaine du 24 au 30 mars. Le recensement donne son métier et la Grande Loge pour employeur. Le rapport de Wakefield donne Alfred Roger le 5 avril 1897, prénoms inversés. Le jour et la filiation restent à confirmer. Le journal du lundi 22 mai 1972 le dit mort le dimanche, vraisemblablement le 21. Le 14 juin est la date de la séance qui lui rend hommage.'))
unions.append((974604,974882,974269,None,None,'MLD21 VNT1 VNT2 MLD17 MLD18 MLD20 MSO1'))

people.extend([
 (974883, None, False, 'John D. A.', 'FONTAINE', 'M', ('ABT 1834', 'France'), None, 'Tonnelier et cultivateur', 'FNY1 FNY4 FNY5 FNY2 FNY6 SHB17', 'Conjoint très probable d’Élisabeth. Le recenseur écrit Fountain en 1870. Même commune, prénom et deux initiales dans l’annuaire sous Fontaine. Les cinquante acres peuvent être loués. Retrouver l’acte de mariage et le décès.'),
])

people.extend([
 (974884, 974606, False, 'John', 'FONTAINE', 'M', ('ABT 1863', 'État de New York'), None, '', 'FNY1 FNY2 FNY6', 'Sept ans en 1870. En 1880, la correction au crayon semble donner dix-sept ans. Enfant du foyer d’Elizabeth Fountain. Père à vérifier.'),
 (974885, 974606, True, 'Jennie', 'FONTAINE', 'F', ('ABT 1865', 'État de New York'), None, '', 'FNY1 FNY2 FNY6', 'Lecture incertaine en tête de la page 47 de 1870. En 1880, la fille de quinze ans porte un prénom plus long. À comparer au baptême. Enfant du foyer d’Elizabeth Fountain. Père à vérifier.'),
 (974886, 974606, True, 'Louisa', 'FONTAINE', 'F', ('ABT 1867', 'État de New York'), None, '', 'FNY1 FNY2 FNY6', 'Trois ans en 1870. La fille de treize ans sur la ligne 9 de 1880 semble inscrite sous une variante de ce prénom. La colonne 21 porte une marque de fréquentation scolaire dans l’année. Enfant du foyer d’Elizabeth Fountain. Père à vérifier.'),
 (974887, 974606, False, 'Barbara', 'FONTAINE', 'F', ('1870', 'État de New York'), None, '', 'FNY1 FNY2 FNY6 FNY8', 'Quatre mois sur la page 47 de 1870 puis dix ans à la ligne 10 de 1880. La colonne 21 porte une marque de fréquentation scolaire dans l’année. Enfant du foyer d’Elizabeth Fountain. Père à vérifier. En colonne 13 on croit lire Jan’y pour janvier. Une autre Barbara, née dans l’Ohio, apparaît à la page précédente. Le mois de naissance reste à vérifier.'),
 (974888, 974606, False, 'Mary', 'FONTAINE', 'F', ('ABT 1872', 'État de New York'), None, '', 'FNY6', 'Huit ans à la ligne 11. La colonne 21 porte une marque de fréquentation scolaire dans l’année. Enfant du foyer d’Elizabeth Fountain. Père à vérifier.'),
 (974889, 974606, False, 'Julie', 'FONTAINE', 'F', ('ABT 1875', 'État de New York'), None, '', 'FNY6', 'Cinq ans à la ligne 12. Lecture du prénom à contrôler dans le registre paroissial. La colonne 21 porte une marque de fréquentation scolaire dans l’année. Enfant du foyer d’Elizabeth Fountain. Père à vérifier.'),
 (974890, 974606, False, 'Edward', 'FONTAINE', 'M', ('ABT 1879', 'État de New York'), None, '', 'FNY6', 'Un an à la ligne 13, juste au-dessus du grand-père. Enfant du foyer d’Elizabeth Fountain. Père à vérifier.'),
])

unions.extend([
 (974605, 974883, 968424, None, None, 'FNY1 FNY2 FNY4 FNY6 SHB17'),
 (974606, None, 968424, None, None, 'FNY6 FNY1 FNY2'),
])

people.extend([
 (974891, 974588, True, 'Jean Joseph Édouard', 'KISSEL', 'M', ('1858', ''), None, '', 'KMC3 KMC6 KMC7 KMC1 LXR3 LXR2 LXR27', 'Rechercher la naissance à Vého puis à Leintrey. Ne pas le confondre avec Joseph Édouard de 1859 dont le mariage avec Reeb ressort avec une mère Adrian. Le fils aîné transcrit Edouard Rissel a quatorze ans en 1872 à Leintrey. Son âge concorde avec le relevé de 1858.'),
 (974892, 974588, True, 'Marie Joséphine', 'KISSEL', 'F', ('1860', ''), None, '', 'KMC3 KMC1 LXR4 LXR2 LXR11 LXR10 LXR25', 'Naissance signalée en 1860, filiation à vérifier à Leintrey. Plusieurs entrées de relevé peuvent correspondre au même événement. Probablement la Joséphine Rissel de douze ans à Leintrey en 1872, puis de vingt et un ans à Xures en 1881, chaque fois à la suite d’Adélaïde André.'),
 (974893, 974588, True, 'Auguste', 'KISSEL', 'M', ('1864', ''), None, '', 'KMC4 KMC1 LXR6 LXR2 LXR25', 'Un seul garçon retenu pour les mentions de 1864. Chercher son acte à Leintrey. Le recensement de Leintrey de 1872 propose un Auguste de huit ans juste après Marie Louise, sous le nom transcrit Rissel.'),
 (974894, 974588, True, 'Joseph Alphonse', 'KISSEL', 'M', ('1867', 'Leintrey (Meurthe-et-Moselle)'), ('1927', 'Moncourt (Moselle)'), '', 'KMC5 KMC8 KMC9 KMC10 KMC11 KMC12 KMC20 LXR7 LXR12 LXR16 LXR21 LXR26', 'Même année de naissance et mêmes parents recherchés à la naissance, au mariage et au décès. Prénom abrégé en Joseph. L’arbre propose les 8 mars 1867 et 23 avril 1927. Vérifier les jours sur actes. Joseph a cinq ans à Leintrey, quatorze puis dix-neuf à Xures dans les transcriptions au nom de Rissel. Le matricule 589 de Nancy, classe 1887, rend ses deux prénoms et la graphie Kissel. Vérifier les parents sur la fiche.'),
 (974895, 974588, True, 'Prosper', 'KISSEL', 'M', ('1869', 'Leintrey (Meurthe-et-Moselle)'), None, '', 'KMC5 KMC1 LXR8 LXR13 LXR17 LXR20 LXR22 LXR23 LXR26', 'Dernier enfant trouvé dans les relevés de cette série. Vérifier l’acte à Leintrey. Probablement le Prosper transcrit Rissel de 1872 à 1891 auprès d’Adélaïde André. Le répertoire militaire de Nancy donne Kissel, né à Leintrey en 1869, matricule 532. Distinguer celui que le recensement de 1931 à Heillecourt fait naître à Moncourt en 1896.'),
 (974896, None, False, 'Marie Léonie', 'COLLARD', 'F', ('1869', ''), None, '', 'KMC8 KMC9 KMC11 KMC12 KMC13 KMC14 KMC15 KMC18 KMC20', 'Deux l au mariage, un seul dans les relevés de Moncourt. L’année de naissance et le lieu des noces restent à confirmer. Vérifier la signature sur le mariage de 1900.'),
 (974897, 974607, True, 'Édouard Joseph', 'KISSEL', 'M', ('1903', 'Moncourt (Moselle)'), None, '', 'KMC12 KMC14 KMC15 KMC16', 'Colard à la naissance présumée, Collard au mariage avec Henry. Vérifier les prénoms et les lieux sur actes.'),
 (974898, 974607, True, 'Joséphine Emma', 'KISSEL', 'F', ('5 DEC 1904', 'Moncourt (Moselle)'), ('25 MAY 1991', 'Vic-sur-Seille (Moselle)'), '', 'PFD10 KMC12 KMC13 KMC20', 'Décès n° 15, ligne 258 727 du fichier de 1991. Les lieux et dates sont établis par le fichier, les parents viennent du relevé et de l’arbre.'),
 (974899, 974607, True, 'Marie Sophie Henriette', 'KISSEL', 'F', ('1906', ''), None, '', 'KMC12 KMC17 KMC18 KMC19', 'Naissance signalée en 1906. La date de son décès reste masquée dans le relevé. Rechercher à Moncourt le jour de la naissance et les parents avant de conclure à des jumeaux.'),
 (974900, 974607, True, 'Émile Auguste', 'KISSEL', 'M', ('5 MAY 1906', 'Moncourt (Moselle)'), ('16 AUG 1993', 'Dieuze'), '', 'ROS57 KMC12 KMC17 KMC18 KMC19 MCT3 MCT4 MXJ1 MXJ2', 'Décès n° 65, ligne 379 403 du fichier de 1993. Père et mère à contrôler sur la naissance du 5 mai. Aucune gémellité établie. Le Lorrain du 8 avril 1934 nomme un agriculteur de Moncourt avec Jeanne Lucie Jacquet. Un relevé de mariage correspond aux mêmes prénoms et aux parents de Jeanne. Le jour des noces reste à établir. Le filtre de 1937 fait ressortir le mariage dans les deux sens. Vérifier les registres de Moncourt en 1937 puis en 1934, année du journal. Ni la commune ni le jour ne sont acquis.'),
 (974901, None, False, 'Marie Léonie Odile', 'HENRY', 'F', ('4 OCT 1909', 'Lagarde (Moselle)'), ('5 APR 1981', 'Vandœuvre-lès-Nancy'), '', 'KMC21 KMC16 KMC15', 'Le fichier national donne les trois prénoms, les dates et le décès n° 428. L’épouse d’Édouard Joseph Kissel a les mêmes prénoms et la même année de naissance. L’identité reste à confirmer sur le mariage.'),
])

unions.extend([
 (974607, 974894, 974896, '1900', 'Laneuveville-aux-Bois (Meurthe-et-Moselle)', 'KMC8 KMC9 KMC20'),
 (974608, 974897, 974901, None, None, 'KMC15 KMC16'),
])

people.extend([
 (974902, None, False, 'Jean Hubert', 'GARNIER', 'M', None, ('31 JAN 1801', 'Badonvilliers (Meuse)'), '', 'HLG23 HLG28 HLG29 HLG34 HLG38 HLG40 HLG41 HLG42', 'Nommé avec Catherine Caboret au baptême de leur fils Joseph à Badonvilliers. En 1799 à Demange-aux-Eaux, il est présent au mariage de son fils Joseph, dix-sept ans, et donne son consentement. Les deux parents sont nommés au baptême de Jean Baptiste, le 31 mars 1774, huit ans avant celui de Joseph. Son fils Joseph déclare sa mort le 12 pluviôse an IX. Le décès a eu lieu la veille à onze heures du matin. Catherine est dite veuve à son propre décès en 1809.'),
 (974903, None, False, 'Catherine', 'CABORET', 'F', None, ('27 JAN 1809', 'Badonvilliers (Meuse)'), '', 'HLG23 HLG28 HLG34 HLG38 HLG40 HLG41', 'Épouse de Jean Hubert Garnier. La marraine qui signe le baptême de Joseph est son homonyme. L’acte de mariage de Joseph et Marianne à Demange-aux-Eaux confirme le nom de la mère du marié. Les deux parents sont nommés au baptême de Jean Baptiste, le 31 mars 1774, huit ans avant celui de Joseph. Le 27 janvier 1809, à dix heures du soir, elle meurt à soixante-douze ans chez son fils Joseph, qui la déclare le lendemain. Juste au-dessus, il déclarait la mort de sa petite fille de huit jours.'),
 (974904, 974591, False, 'Oscar', 'GAVÉRIAUX', 'M', ('7 OCT 1901', 'Paris 20ᵉ'), ('4 NOV 1971', 'Paris 13ᵉ'), '', 'JVR4 JVR5 JGA2', 'Né à neuf heures du soir au 19 rue des Partants. Son père, également nommé Oscar, le déclare trois jours plus tard. Deux mariages et le décès figurent en marge. Le 16 novembre est la date de la mention.'),
 (974905, None, False, 'Eugène', 'RICHEZ', 'M', None, ('BEF 7 AUG 1915', ''), '', 'JVR1 JGA3', 'Déjà décédé au second mariage de sa fille Eugénie.'),
 (974906, None, False, 'Julia', 'PRÉAT', 'F', None, ('BEF 7 AUG 1915', ''), '', 'JVR1 JGA3', 'Le remariage et le décès de sa fille Eugénie donnent son nom.'),
 (974907, None, False, 'Jean', 'JOUVE', 'M', None, ('13 MAY 1896', 'Paris 20ᵉ'), 'Rémouleur', 'JVR3 JVR1 JVR8 JVR12 JVR9 JVR13 JVR31 JVR33 JVR34 JVR35 JVR36 JVR37 JVR38 JVR39 JMO1', 'Le 9 mai 1878 il déclare la naissance de son fils Julien. L’acte lui donne soixante-dix ans. Il dit ne pas savoir signer. Deux ans plus tard, la déclaration de naissance de Jean Paul Alphonse lui donne encore 70 ans. Les deux actes portent la même adresse. En 1896 son fils Jean, rémouleur comme lui, déclare son décès au 26 rue Duris. Né à Condat dans le Cantal selon cet acte, il aurait alors 79 ans. Il était veuf de Jeanne Bernard avant son mariage avec Anne Parent. Le n° 1639 est rappelé au mariage de Jean Paul Alphonse. Le matricule de Julien donne Jean Louis pour le père. Au mariage Jouve et Parent repéré sous les filtres Condat et 1863, le marié est indexé comme né en 1816. Cette année est compatible avec le décès de 1896. Vérifier le veuvage de Jeanne Bernard et le prénom Louis avant de fixer sa naissance. Trois déclarations du 20ᵉ, en 1864, 1868 et 1870, donnent Condat pour lieu du mariage. Les âges indiqués sont respectivement de 47, 54 et 58 ans pour Jean et de 24, 28 et 30 ans pour Anne. Le premier acte donne le métier de repasseur, les deux suivants celui d’émouleur. Ces trois âges conduiraient à trois années de naissance différentes. Le lieu du mariage est désormais établi, son année reste à confirmer. Le 15 décembre 1888, les deux parents, présents au mariage de leur fille Marie Antoinette, habitent au 16 passage Ménilmontant.'),
 (974908, 975210, False, 'Anne', 'PARENT', 'F', ('13 AUG 1839', 'Saint-Amandin (Cantal)'), ('14 DEC 1913', 'Paris 11ᵉ'), 'Blanchisseuse', 'JVR3 JVR1 JVR8 JVR9 JVR12 JVR13 JVR31 JVR33 JVR34 JVR35 JVR36 JVR37 JVR38 JVR39 JMO1 PECN1 PECN2 PECN10', 'Les actes de 1864, 1868 et 1870 situent son mariage avec Jean Jouve à Condat. Un index le place en 1863, à vérifier. Au 16 passage Ménilmontant en 1888, elle vit en 1907 au 26 rue Duris avec Jean Paul Alphonse. Veuve et blanchisseuse, elle assiste à son mariage et déclare ne pas savoir signer. Elle meurt le 14 décembre 1913 à 14 h au 21 passage Ménilmontant. Ses fils Julien et Paul signent le lendemain. L’acte la dit née le 13 août 1839 à Saint-Amandin de Jean Baptiste Parent et de Marie Bernard. Elle aurait donc eu 38 ans à la naissance de Julien en 1878, au lieu des 36 indiqués. Les 41 ans de septembre 1880 concordent. L’index de naissance donne 1839. Date et filiation à recouper dans le Cantal.'),
])

unions.extend([
 (974609, 974902, 974903, None, None, 'HLG23 HLG28 HLG29 HLG38 HLG40 HLG41'),
 (974610, 974905, 974906, None, None, 'JVR1 JGA3'),
 (974611, 974907, 974908, None, 'Condat (Cantal)', 'JVR3 JVR1 JVR9 JVR12 JVR34 JVR35 JVR36 JVR37 JVR38'),
])

people.extend([
 (974909, 974595, False, 'Marie', 'GARNIER', 'F', ('18 APR 1801', 'Badonvilliers (Meuse)'), None, '', 'HLG24 HLG25 HLG20 HLG13 HLG26 HLG31 HLG32', 'Le vingt-huit germinal an IX à deux heures de l’après-midi, soit le 18 avril 1801. Son père la déclare le lendemain. Cette indication directe corrige la lecture incertaine du jour dans le mariage. Quand Marie signe le 11 mars 1823, il lui reste trente-huit jours avant ses vingt-deux ans.'),
 (974910, 974613, False, 'Claude François', 'AURY', 'M', ('23 OCT 1799', 'Montigny-lès-Vaucouleurs (Meuse)'), None, '', 'HLG24 HLG25 HLG20 HLG21 HLG26 HLG33', 'Le mariage indique une naissance le premier brumaire an VIII à Montigny-lès-Vaucouleurs. Les deux actes de 1823 et 1826 concordent sur le prénom, le lieu et la parenté. La forme Ory figure dans le remariage de son beau-père. À sa naissance, le second prénom est ajouté entre les lignes. Le 1ᵉʳ brumaire an VIII est confirmé.'),
 (974911, None, False, 'François', 'AURY', 'M', None, None, 'Cabaretier puis manœuvre', 'HLG24 HLG33', 'Les deux publications de mars 1823 le disent père de Claude François. À la naissance de son fils, François a 36 ans et tient un cabaret à Montigny.'),
 (974912, None, False, 'Élisabeth', 'GÉRARD', 'F', None, ('BEF 2 MAR 1823', ''), '', 'HLG24 HLG33', 'Déjà décédée à la première publication du mariage de son fils. L’acte de naissance de Claude François lui donne trente-quatre ans.'),
 (974913, 974611, False, 'Jean Paul Alphonse', 'JOUVE', 'M', ('8 SEP 1880', 'Paris 11ᵉ'), ('7 JUN 1916', 'Vaux-Chapitre (Meuse)'), 'Maroquinier', 'JVR8 JVR3 JVR9 JVR13 JVR15 JVR16 JVR17 JVR18 JVR26 JVR27 JVR28 JVR39 JVR40 JMO5 PECN1', 'Né au 16 passage de Ménilmontant, comme son frère Julien. Le registre de recrutement a été indexé sous « Jena ». Le 2 mars 1907, il épouse Gabrielle Émilie Thomas. Il déclare Jeanne Henriette en 1908. Soldat du 320ᵉ régiment d’infanterie, mort pour la France à Vaux-Chapitre. En 1918, une rectification rétablit le 11ᵉ arrondissement de naissance, le nom de sa femme et le 56 rue des Panoyaux. Sa fiche militaire précise comment son corps a été identifié et transféré à Douaumont. Le Paul Jouve de vingt-huit ans qui signe chez sa sœur en janvier 1909 est très probablement Jean Paul Alphonse. Âge et métier de maroquinier concordent. Le 26 novembre 1906, Paul Jouve, employé de 26 ans, signe avec Julien la déclaration du décès de leur beau-frère Édouard Joseph Morel. L’âge, la parenté et le domicile au 26 rue Duris rendent l’identification très probable. Le 15 décembre 1913, Paul, employé de 33 ans, signe avec Julien au décès de leur mère. L’adresse du 56 rue des Panoyaux conforte cette identification.'),
])

unions.extend([
 (974612, 974910, 974909, '11 MAR 1823', 'Badonvilliers (Meuse)', 'HLG25 HLG24 HLG26'),
 (974613, 974911, 974912, None, None, 'HLG24 HLG26 HLG33'),
])

people.extend([
 (974914, None, False, 'Jean Georges', 'WAGNER', 'M', None, None, '', 'BIR62 BIR75', 'Père de la mariée à Siewiller le 25 janvier 1729. Dans le bas de la page, une croix est désignée comme la marque du père de l’épouse.'),
 (974915, None, False, 'Anne Marie', 'BLEICHNER', 'F', None, None, '', 'BIR62 BIR75', 'Nommée auprès de Jean Georges Wagner au mariage de leur fille en 1729. La parenté avec les Bleichner du mariage de 1748 reste à établir.'),
 (974916, 974615, False, 'Marie Marguerite', 'BIRCKER', 'F', None, None, '', 'BIR73 BIR78 BIR74', 'Au bas de son mariage à Siewiller, le 20 février 1748, sa marque se lit M M B. Une dispense au quatrième degré des deux côtés est datée du 29 janvier. Son lien avec les Bircker de la branche d’Yvette reste à établir.'),
 (974917, None, False, 'Mathias', 'BIRCKER', 'M', None, None, '', 'BIR73 BIR78 BIR62', 'Père de Marie Marguerite au mariage de 1748. Sa marque ressemble à celle de Mathias Bircker, témoin en 1729. On ignore si les deux marques viennent de la même main.'),
 (974918, None, False, 'Marguerite', 'UNTEREINER', 'F', None, None, '', 'BIR73 BIR78', 'Nommée avec Mathias Bircker au mariage de leur fille Marie Marguerite, le 20 février 1748 à Siewiller.'),
 (974919, 974616, False, 'Jean', 'BLEICHNER', 'M', None, None, '', 'BIR73 BIR79 BIR74', 'À Siewiller en 1748, Jean et son père portent le même nom. Sous la dispense, deux mentions permettent de distinguer la signature du marié de celle du père.'),
 (974920, None, False, 'Jean', 'BLEICHNER', 'M', None, None, '', 'BIR73 BIR79', 'Le père de Jean accompagne son fils à son mariage le 20 février 1748. Sous le nom du fils on lit la mention latine pater sponsi auprès de celui du père.'),
 (974921, None, False, 'Marie Odile', 'JUNG', 'F', None, None, '', 'BIR73 BIR79', 'Le mariage de son fils Jean donne en latin les prénoms Maria Ottilia.'),
 (974922, 974626, False, 'Jean Mathias', 'BIRCKER', 'M', None, None, '', 'BIR66 BIR77 BIR80 BIR83', 'Fils de Philippe Bircker et de Madeleine, probablement Sinz, tous deux morts avant la noce du 28 janvier 1738. Jean Mathias signe. Un Ecker figure à la place du père de l’époux. Reste à préciser son lien avec la famille. Le marié n’est identifié ni au témoin de 1729 ni au père de 1748.'),
 (974923, 974627, False, 'Jeanne', 'MULLER', 'F', None, None, '', 'BIR66 BIR77 BIR81', 'À son mariage le 28 janvier 1738, le prêtre la nomme Johanna et mentionne la paroisse de Schalbach. Une croix accompagne la mention de la mariée. Ses parents sont Michel Muller et Marguerite, dont le nom se lit probablement Walter, de Schalbach. Le père de Jeanne laisse aussi une marque dans son propre cadre.'),
])

unions.extend([
 (974614, 974914, 974915, None, None, 'BIR62 BIR75'),
 (974615, 974917, 974918, None, None, 'BIR73 BIR78'),
 (974616, 974920, 974921, None, None, 'BIR73 BIR79'),
 (974617, 974919, 974916, '20 FEB 1748', 'Siewiller (Bas-Rhin)', 'BIR73 BIR78 BIR79'),
 (974618, 974922, 974923, '28 JAN 1738', 'Siewiller (Bas-Rhin)', 'BIR66 BIR77'),
])

relations.extend([
 (965938, 974917, 'Témoin possible', 'Marié de 1729 possible', 'BIR62 BIR73'),
 (974917, 974922, 'Signature à comparer', 'Marque à comparer', 'BIR73 BIR66'),
])

people.extend([
 (974924, None, False, 'Georg', 'SCHMITT', 'M', None, ('JAN 1836', 'Éguelshardt (Moselle)'), '', 'ANNL1', 'Grand-père paternel du marié de 1874. Le renvoi à son décès se lit probablement le 9 janvier 1836. Jour à vérifier sur l’acte.'),
 (974925, None, False, 'Elisabetha', '', 'F', None, ('JAN 1826', 'Éguelshardt (Moselle)'), '', 'ANNL1', 'Grand-mère paternelle de Johann Georg. Le nom semble commencer par Eng et finir par ger. Le 22 janvier 1826 est une piste pour retrouver son décès à Éguelshardt et préciser son nom.'),
 (974926, None, False, 'Nicolaus', 'DILLMANN', 'M', None, ('JAN 1848', 'Stockbronn, Bitche (Moselle)'), '', 'ANNL1 ANNL8', 'Grand-père maternel du marié de 1874. Le décès est situé à Stockbronn, commune de Bitche. La lecture du 22 janvier 1848 reste à vérifier. Le Jean Nicolas d’un arbre est une piste.'),
 (974927, None, False, 'Elisabetha', '', 'F', None, ('JAN 1835', 'Waldeck, Éguelshardt (Moselle)'), '', 'ANNL1 ANNL8', 'Grand-mère maternelle du marié de 1874. Le nom ressemble à Dumser. Thumser est une piste à vérifier. L’officier cite Waldeck et poursuit dans la marge pour préciser la commune. Le jour pourrait être le 30 janvier.'),
 (974928, None, False, 'Frank A.', 'MASTERS', 'M', None, None, '', 'MLD18 JMS1 JMS2 JMS4 JMS5', 'Époux très probable de Josephine Bruhmuller, appelée Mrs Frank Masters dans le journal en 1941. L’index donne l’initiale A. en 1967. La carte voisine concerne un Frank A. Masters en 1948, sans nom de conjointe. Aucune date de décès retenue. À Malden, le recensement de 1940 donne à Frank Masters 66 ans et pour épouse Josephine, 47 ans. L’initiale du mari n’y figure pas. Le veuvage relevé en 1950 est compatible avec l’annonce de 1948.'),
])

unions.extend([
 (974619, 974924, 974925, None, None, 'ANNL1'),
 (974620, 974926, 974927, None, None, 'ANNL1'),
])

relations.extend([
 (974267, 974928, 'Époux possible', 'Épouse possible', 'MLD17 MLD18 MLD20 JMS1 JMS4 JMS5'),
])

people.extend([
 (974929, None, False, 'Blanche Augustine', 'PRÉVEREZ', 'F', ('14 MAR 1904', 'Passy-Grigny (Marne)'), ('3 JUN 1972', 'Ajaccio (Corse)'), '', 'EG4 PTD9 TSC18 TSC19', 'Très probablement la Blanche des bans de Marcel Crouvoisier à Nancy, en 1926. En 1931, la femme du chauffeur est prénommée Blanche et dite née en 1904 à Passy-Grigny. Le fichier national donne à Blanche Augustine Preverez cette même commune et le décès n° 309 à Ajaccio. Vérifier le mariage.'),
 (974930, None, False, 'Joseph Victor Auguste', 'JACQUET', 'M', ('15 DEC 1880', 'Ley (Moselle)'), ('1958', ''), '', 'MCT1 MCT2 MCT5 MCT6 RHO14', 'Appelé Émile par son petit-fils, qui situe sa mort en 1958. Selon son récit, il quitte Moncourt en août 1914 et retrouve sa femme et leurs deux filles en 1919. La durée de sa captivité est inconnue. Expulsé en 1940, il retrouve le Limousin avec les siens.'),
 (974931, None, False, 'Marie Eugénie', 'VAIMBOIS', 'F', ('30 JUL 1882', 'Trondes (Meurthe-et-Moselle)'), None, '', 'MCT1 MCT2 MCT5 MCT6 RHO14', 'Son petit-fils se rappelle les cartes de Corrèze qu’elle avait gardées, dont une à bordure ajourée. Il situe son mariage à Moncourt le 15 janvier 1907 et le séjour du couple à Bonnac-la-Côte entre novembre 1940 et octobre 1945.'),
 (974932, 974621, True, 'Marie Émilienne', 'JACQUET', 'F', ('15 NOV 1907', 'Ley (Moselle)'), ('21 OCT 1998', 'Dieuze (Moselle)'), '', 'MCT1 MCT2 MCT5 MCT7 RHO14', 'Le récit de son fils donne les prénoms de ses parents et de sa sœur. Le fichier national confirme le jour et le lieu de sa naissance. Décès n° 54 à Dieuze.'),
 (974933, 974621, True, 'Jeanne Lucie', 'JACQUET', 'F', ('18 OCT 1911', 'Moncourt (Moselle)'), None, '', 'MCT1 MCT3 MCT4 MCT5 RHO14 MXJ1 MXJ2', 'Son neveu situe sa naissance à Moncourt. Très probablement l’épouse d’Émile Auguste Kissel. L’index du train n° 34 mentionne une Jeanne Kissel. Il manque son âge ou son nom de naissance pour la reconnaître. Le filtre de 1937 fait ressortir le mariage dans les deux sens. Vérifier les registres de Moncourt en 1937 puis en 1934, année du journal. Ni la commune ni le jour ne sont acquis.'),
])

unions.extend([
 (974621, 974930, 974931, '15 JAN 1907', 'Moncourt (Moselle)', 'MCT1 MCT5 MCT6'),
])

relations.extend([
 (965524, 974929, 'Épouse possible', 'Époux possible', 'PTD9 TSC18 TSC19 EG4'),
 (974900, 974933, 'Épouse possible', 'Époux possible', 'MCT1 MCT3 MCT4 MXJ1 MXJ2'),
])

people.extend([
 (974934, 974623, False, 'Gabrielle Émilie', 'THOMAS', 'F', ('27 APR 1883', 'Paris 11ᵉ'), ('2 OCT 1950', 'Paris 20ᵉ'), 'Blanchisseuse puis employée des PTT', 'JVR10 JVR11 JVR9 JVR15 JVR1 JVR17 JVR18 JVR19 JVR20 JVR21 JVR14 JMO12', 'Le 30 avril est le jour de la déclaration. Le 2 mars 1907, elle épouse Jean Paul Alphonse Jouve. Très probablement la blanchisseuse Émilie Jouve qui signe aux noces de Julien en 1915. La rectification de 1918 et trois recensements la relient au 56 rue des Panoyaux. Elle y meurt à soixante-sept ans. Une Émilie Jouve, employée de 35 ans domiciliée 56 rue des Panoyaux, témoigne au mariage d’Yvonne Morel en mars 1919. Le prénom usuel, le nom marital, l’âge et l’adresse rendent l’identification probable.'),
 (974935, 974622, False, 'Jeanne Henriette', 'JOUVE', 'F', ('12 JAN 1908', 'Paris 20ᵉ'), ('14 FEB 2002', 'Lannion (Côtes-d’Armor)'), 'Comptable', 'JVR15 JVR17 JVR19 JVR20 JVR21 JVR25 JVR29 JMO13', 'Née à onze heures du matin au 53 rue des Panoyaux. Elle a huit ans quand son père meurt devant Verdun. L’adoption par la Nation du 12 avril 1918 est portée en marge de la naissance. À vingt-trois ans on la trouve comptable au 56, avec sa mère. Son décès est inscrit à Lannion sous le n° 92. À cinquante et un ans, elle épouse René Désiré Duprey dans le 20ᵉ arrondissement de Paris. Les deux actes de naissance donnent le même jour de mariage, le 21 décembre 1959. La Jeannette Jouve qui signe en 1936 au mariage d’Yvonne Morel a la même adresse et figure comme employée. C’est vraisemblablement sa cousine. Vérifier la signature.'),
 (974936, None, False, 'Édouard Armand Antoine', 'THOMAS', 'M', None, ('BEF 2 MAR 1907', ''), 'Tourneur en cuivre', 'JVR10 JVR9 JVR14', 'En avril 1883, à trente-quatre ans, il déclare la naissance de sa fille Gabrielle Émilie.'),
 (974937, None, False, 'Gabrielle', 'ROBINEAU', 'F', None, ('BEF 2 MAR 1907', 'Paris 20ᵉ'), '', 'JVR10 JVR9 JVR14', 'Elle a vingt-deux ans à la naissance de sa fille. Le mariage de 1907 mentionne son décès dans le 20ᵉ.'),
 (974938, 974640, False, 'Éloy', 'PEZET', 'M', None, None, 'Propriétaire', 'HLG30 HLG28 HLG29 HLG34 HLG35 HLG36 HLG37 HLG38 HLG44', 'Au mariage de sa fille en décembre 1799 à Demange-aux-Eaux, il signe au bas de l’acte. Le 11 avril 1774, le couple fait baptiser Marie, l’aînée de Marie Anne. Les deux fiancés signent leur promesse et le mariage du 21 janvier 1772. Le curé rapporte une dispense d’affinité accordée le 15. Nicolas naît le 16 novembre. Très probablement le parrain de Claude Pezet en novembre 1767 à Badonvilliers. Le nom de la marraine et les signatures concordent avec ceux du mariage de 1772. Le baptême ne donne pas les parents des signataires.'),
 (974939, 974641, False, 'Marie Anne', 'ÉTIENNE', 'F', None, ('BEF 21 DEC 1799', ''), '', 'HLG30 HLG28 HLG29 HLG34 HLG35 HLG36 HLG37 HLG38 HLG44', 'La mère de Marie Anne Pezet porte les mêmes prénoms que sa fille. Elle est déjà décédée au mariage de celle-ci en 1799. Le 11 avril 1774, le couple fait baptiser Marie, l’aînée de Marie Anne. Les deux fiancés signent leur promesse et le mariage du 21 janvier 1772. Le curé rapporte une dispense d’affinité accordée le 15. Nicolas naît le 16 novembre. En novembre 1767, une Marie Anne Étienne signe comme marraine de Claude Pezet à Badonvilliers. Le nom du parrain, Éloy Pezet, et les deux signatures suggèrent le couple de 1772. La filiation de la marraine reste à vérifier.'),
 (974940, None, False, 'Albert Michel Joseph', 'BABILON', 'M', ('1 FEB 1907', 'Merlebach'), ('29 NOV 1973', 'Freyming-Merlebach'), '', 'VS73 PJB4 PJB5 PJB6 PJB7 PJB1 PPM39 PPI21A', 'Le relevé de naissance sous Babillon et les trois prénoms conduisent très probablement au frère de Madeleine Catherine, épouse Pieper. Il partage ses deux premiers prénoms avec Albert Michel Auguste Pieper. Vérifier les parents sur les actes de naissance de 1904 et de 1907 à Merlebach.'),
])

unions.extend([
 (974622, 974913, 974934, '2 MAR 1907', 'Paris 20ᵉ', 'JVR9 JVR8 JVR10 JVR15 JVR18'),
 (974623, 974936, 974937, None, None, 'JVR10 JVR9 JVR14'),
 (974624, 974938, 974939, '21 JAN 1772', 'Badonvilliers (Meuse)', 'HLG30 HLG28 HLG29 HLG36 HLG37 HLG38'),
])

relations.extend([
 (901007, 974940, 'Frère probable', 'Sœur probable', 'PJB4 PJB5 PJB1 VS73 PPM39'),
])

people.extend([
 (974941, None, False, 'René Désiré', 'DUPREY', 'M', ('2 SEP 1922', 'Paris 6ᵉ'), ('18 FEB 1990', 'Trégrom (Côtes-d’Armor)'), '', 'JVR29 JVR15 JVR30', 'Déclaré le 3 septembre, il est né la veille à deux heures et demie du matin. En marge, on lit le mariage à Paris avec Jeanne Henriette Jouve, le 21 décembre 1959. La date de décès et la commune concordent avec le fichier de l’Insee.'),
])

unions.extend([
 (974625, 974941, 974935, '21 DEC 1959', 'Paris 20ᵉ', 'JVR15 JVR29'),
])

people.extend([
 (974942, None, False, 'Philippe', 'BIRCKER', 'M', None, ('BEF 28 JAN 1738', ''), '', 'BIR66 BIR80', 'Le 28 janvier 1738 à Siewiller, le prêtre le dit déjà décédé au mariage de son fils Jean Mathias.'),
 (974943, None, False, 'Madeleine', 'SINZ', 'F', None, ('BEF 28 JAN 1738', ''), '', 'BIR66 BIR80 BIR83 TYS60', 'La mère de Jean Mathias est déjà morte en 1738. Son nom paraît se lire Sintz, Sinz dans le relevé. On cherche si elle a aussi épousé un Ecker. Le profil qui la fait mourir en 1725 demande vérification.'),
 (974944, None, False, 'Michel', 'MULLER', 'M', None, None, '', 'BIR66 BIR81', 'De Schalbach. En 1738, le curé inscrit sa marque près de celle de sa fille Jeanne et précise qu’il est le père de la mariée.'),
 (974945, None, False, 'Marguerite', 'WALTHER', 'F', None, None, '', 'BIR66 BIR81', 'Mère de Jeanne Muller. Le nom de la mère s’étend sur deux lignes au mariage de 1738. On lit probablement Walter, Walther dans le relevé.'),
 (974946, None, False, 'Jean Mathias', 'ECKER', 'M', None, None, '', 'BIR66 BIR82 BIR83', 'Lors des noces de 1738, un Ecker tient la place du père de Jean Mathias Bircker. Le début de son nom est en partie dans la reliure et sa marque recouvre les prénoms. La lecture Jean Mathias reste probable.'),
 (974947, None, False, 'Jean Jacques', 'BLEICHNER', 'M', None, None, '', 'BIR73', 'À Siewiller en 1748, Hans Jacob signe sous les deux Jean. Le prêtre l’appelle « frater patris sponsi », frère du père du marié.'),
 (974948, 1478, True, 'Anne Marie', 'SCHIRMANN', 'F', None, None, '', 'WYP21 WYP17 WYP14', 'Le 8 décembre 1695, le prêtre écrit Anna Maria pour l’enfant puis pour sa marraine, Anna Maria Untereiner. Le nom de famille de sa mère ne figure pas dans cet acte.'),
 (974949, 1478, True, 'Brigitte', 'SCHIRMANN', 'F', None, None, '', 'WYP22 WYP14', 'Fille de Frédéric et d’Élisabeth de Veckersviller. La marraine, Marguerite Pfeiffer, porte le même nom que la future épouse de George. Rien ne dit encore si les deux mentions désignent la même femme.'),
 (974950, 974628, False, 'Bastienne', 'KINDICH', 'F', None, None, '', 'WYP24 WYP25 WYP26 WYP27 WYP28 WYP29 WYP30 WYP35 WYP37 WYP38 WYP39 WYP40 WYP41 WYP42 WYP43 WYP44', 'En 1704, à son mariage avec Fridrich, l’acte nomme sa mère Charlotte, veuve. Marie Ève et Étienne sont aussi dits enfants de ce couple à leurs mariages. On lit Kundig à la sépulture d’une Sebastiana le 1ᵉʳ juin 1733. Son époux n’y est pas nommé. Le mariage de Marie Barbe donne un repère certain. Le 17 janvier 1741, la mère et le père de la mariée sont déjà morts.'),
 (974951, None, False, 'Charlotte', 'RATIN', 'F', None, None, '', 'WYP24', 'Le 4 novembre 1704, sa fille Bastienne épouse le veuf d’Élisabeth Thibault. Le prêtre inscrit le nom de Charlotte avec la mention de son veuvage.'),
 (974952, 974629, False, 'Marie Ève', 'SCHIRMANN', 'F', None, None, '', 'WYP28 WYP24', 'Elle épouse Conrad Mih en 1726. Sous l’acte, la croix de la mariée et celle de Frédéric, son père, ont chacune leur cadre. Sa mère est appelée Sebastiana Kindig.'),
 (974953, None, False, 'Conrad', 'MIH', 'M', None, None, '', 'WYP28', 'Le 4 juin 1726 à Veckersviller, il épouse Marie Ève. L’acte le dit fils de feu Jean Mih et d’Ursule Manegold, de la paroisse de Rahling.'),
 (974954, 974629, False, 'Étienne', 'SCHIRMANN', 'M', ('6 NOV 1706', 'Veckersviller'), ('BEF 6 FEB 1779', ''), 'Manœuvre', 'WYP25 WYP29 WYP24 VKS2 VKS1 VKS6 VKS15 VKS16 VKS18 VKS19', 'Baptisé le lendemain de sa naissance, il porte le prénom du parrain. À son mariage avec Christine Gall en 1733, ses parents sont encore nommés, Frédéric et Sébastienne. Le baptême d’Anne Madeleine rappelle le jour de son mariage. Lors des noces de Nicolas en 1763 et d’Anne Marie en 1765, Étienne laisse une marque. En 1779, la sépulture de sa fille Anne Christine le dit défunt et manœuvre.'),
 (974955, 975009, False, 'Christine', 'GALL', 'F', ('27 FEB 1712', ''), ('26 APR 1764', 'Veckersviller'), '', 'WYP29 VKS17 VKS16 VKS2 VKS1 VKS18', 'Lors de sa bénédiction nuptiale à Veckersviller, le 14 avril 1733, le curé inscrit Christina Gall. Une croix accompagne la mention de la mariée. Baptisée le 28 février 1712 à Schalbach, née la veille selon l’acte. Le baptême et le mariage donnent les mêmes parents. L’âge d’environ 53 ans au décès dépasse de moins d’un an ses 52 ans révolus. Elle est inhumée le 27 avril 1764. Au mariage de sa fille Anne Marie l’année suivante, elle est bien dite défunte.'),
 (974956, 974629, False, 'George Jacques', 'SCHIRMANN', 'M', ('23 JUL 1708', 'Veckersviller'), None, '', 'WYP26 WYP24', 'Né la veille de son baptême du 24 juillet 1708. L’acte cite un George de Siewiller comme parrain et une Marie Madeleine comme marraine.'),
 (974957, 974629, False, 'Anne Marie', 'SCHIRMANN', 'F', ('11 APR 1711', 'Veckersviller'), None, '', 'WYP27 WYP24 WYP14', 'Baptisée le 12 avril 1711, fille de Fridrich et de Bastienne Kindich. Le prêtre donne aussi les prénoms Anne Marie à la marraine. Le même mois, George, fils de Fridrich et d’Élisabeth Thibault, se marie.'),
])

unions.extend([
 (974626, 974942, 974943, None, None, 'BIR66 BIR80'),
 (974627, 974944, 974945, None, None, 'BIR66 BIR81'),
 (974628, None, 974951, None, None, 'WYP24'),
 (974629, 2956, 974950, '4 NOV 1704', 'Veckersviller', 'WYP24 WYP25 WYP26 WYP27 WYP28 WYP29 WYP37 WYP38 WYP40 WYP41 WYP42 WYP43 WYP44'),
 (974630, 974953, 974952, '4 JUN 1726', 'Veckersviller', 'WYP28'),
 (974631, 974954, 974955, '14 APR 1733', 'Veckersviller', 'WYP29 VKS2'),
])

relations.extend([
 (974946, 974922, 'À la place du père', 'Marié de 1738', 'BIR66'),
 (974947, 974920, 'Frère', 'Frère', 'BIR73'),
 (974947, 974919, 'Oncle paternel', 'Neveu', 'BIR73'),
 (974949, 1479, 'Filleule possible', 'Marraine possible', 'WYP22 WYP14'),
])

# Les dates des baptêmes de Weyer ne donnent pas les jours de naissance.
baptismes_schirmann={
 974948:('8 DEC 1695','Weyer (Bas-Rhin)','WYP21'),
 974949:('9 JUL 1697','Weyer (Bas-Rhin)','WYP22'),
 974954:('7 NOV 1706','Schalbach','WYP25'),
 974956:('24 JUL 1708','Schalbach','WYP26'),
 974957:('12 APR 1711','Schalbach','WYP27'),
}

people.extend([
 (974958, 974609, False, 'Jean Baptiste', 'GARNIER', 'M', ('31 MAR 1774', 'Badonvilliers (Meuse)'), None, '', 'HLG34 HLG23 HLG28', 'Né et baptisé le même jour. Le curé nomme son père Jean Hubert Garnier et sa mère Catherine Caboret. Le parrain est Jean Garnier. La marraine, Magdeleine Garnier, déclare ne pas savoir signer.'),
 (974959, 974624, False, 'Marie', 'PEZET', 'F', ('11 APR 1774', 'Badonvilliers (Meuse)'), None, '', 'HLG34 HLG30 HLG35 HLG31', 'Fille d’Éloy Pezet et de Marie Anne Étienne, baptisée le jour de sa naissance. Joseph Pezet et Marie Étienne signent comme parrain et marraine. Peut-être la témoin de Mauvages à la naissance de Marie Garnier en 1801. Un an d’écart, aucun lien explicite. Rechercher un mariage ou une sépulture pour la distinguer des homonymes.'),
])

people.extend([
 (974960, 974629, False, 'Anne Marguerite', 'SCHIRMANN', 'F', None, None, '', 'WYP37 WYP46 WYP27 WYP14 WYP16 VKS25 VKS9 VKS16', 'À Schalbach, le 13 novembre 1712, la marraine Anne Marguerite Pifer donne ses deux prénoms à l’enfant. William Gann la fait naître le 12. La deuxième ligne semble plutôt indiquer une naissance le jour même du baptême. Seul le jour du baptême est retenu. Jean Georges Portmann est donné comme son mari en juin 1733. Un Hans Jerg Portman signe en 1749 au baptême de Catherine et en 1764 à la sépulture de Christine Gall. Aucun de ces deux actes ne lui donne de femme. Vérifier la signature du marié et sa filiation à Hommarting et Veckersviller.'),
 (974961, 974629, False, 'Marie Barbe', 'SCHIRMANN', 'F', ('17 MAR 1716', 'Veckersviller'), None, '', 'WYP38 WYP39 WYP43 WYP44 WYP45 WYP24', 'Née le 17 mars 1716 et baptisée le 19. La marraine Anne Barbe Gall fait une marque sous l’acte. Le nom des deux parents permet de reconnaître très probablement la future épouse de Jean Hinsberger. L’année 1717 donnée par un arbre est en désaccord avec le registre. À son mariage, la marque de la mariée est une courbe qui se termine par une boucle.'),
 (974962, 974629, False, 'Jean Adam', 'SCHIRMANN', 'M', ('26 JAN 1718', 'Veckersviller'), None, '', 'WYP40 WYP41', 'Le curé donne le 26 janvier pour la naissance. Le parrain s’appelle aussi Jean Adam. En bas, trois marques entourées, dont celle du père. Le texte visible ne donne pas de date distincte pour le baptême.'),
 (974963, 974629, False, 'Jean Jacques', 'SCHIRMANN', 'M', ('5 JUN 1722', 'Veckersviller'), ('BEF 4 AUG 1725', ''), '', 'WYP41 WYP42 VKS1', 'Le 7 juin 1722, deux jours après sa naissance, Jean Jacques est baptisé en présence de son parrain et de sa marraine de Siewiller. Le registre de Veckersviller donne sa sépulture le 3 août 1725, à environ trois ans. Le texte mentionne le juge, mais la fin de plusieurs lignes manque sur l’image. Son neveu homonyme, né en mai 1753, est le fils de son frère Étienne.'),
 (974964, 974633, False, 'Jean', 'HINSBERGER', 'M', None, None, '', 'WYP43 WYP44', 'Fils de Pierre Hinsberger et d’Élisabeth Marchal. Le 17 janvier 1741, l’acte de ses noces avec Marie Barbe mentionne une dispense de consanguinité. Une croix se trouve dans l’ovale du marié.'),
 (974965, None, False, 'Pierre', 'HINSBERGER', 'M', None, None, '', 'WYP44', 'Père de Jean, nommé avec Élisabeth Marchal au mariage de leur fils à Veckersviller en 1741.'),
 (974966, None, False, 'Élisabeth', 'MARCHAL', 'F', None, None, '', 'WYP44', 'Le mariage de son fils Jean avec Marie Barbe Schirman donne son nom et celui de Pierre Hinsberger. La dispense laisse à trouver de quel côté passe la parenté des deux époux.'),
])

unions.extend([
 (974632, 974964, 974961, '17 JAN 1741', 'Veckersviller', 'WYP43 WYP44'),
 (974633, 974965, 974966, None, None, 'WYP44'),
])

relations.extend([
 (974960, 1479, 'Filleule possible', 'Marraine possible', 'WYP37 WYP14 WYP16'),
])

baptismes_schirmann.update({
 974960:('13 NOV 1712','Schalbach','WYP37'),
 974961:('19 MAR 1716','Veckersviller','WYP38'),
 974963:('7 JUN 1722','Veckersviller','WYP41'),
})

people.extend([
 (974967, 974643, True, 'Ottelia', 'BENETTI', 'F', ('5 APR 1914', 'Pressana, Italie'), ('16 OCT 2004', 'Pont-à-Mousson (Meurthe-et-Moselle)'), '', 'CAV22 CAV23 BRR3 BREI2004 CAV24 CAV25 VEB1 VEB2 VEB3', 'Ottelia Benetti figure avec Charles Cavallini dans le relevé de leur mariage de 1933. Son prénom, l’année de naissance et le nom du mari dans l’arbre Perotin – Allbach permettent de proposer un rapprochement avec la défunte de Pont-à-Mousson, acte n° 200. Les lieux et dates exactes de naissance et de décès dépendent de cette identification. La naissance d’Iris en 1934 reste à vérifier dans l’acte n° 177. Les critères de recherche des relevés des mariages de 1933 et 1937 rapprochent Ottelia et Gustave. Leur mère serait Jeanne Camon.'),
])

people.extend([
 (974968, 974550, True, 'Francis William', 'BRUHMULLER', 'M', ('25 MAY 1912', ''), ('24 OCT 1914', ''), '', 'FWB1 FWB2 MLD92 MLD1 MLD18', 'Le journal du lundi 26 octobre 1914 annonce sa mort de la diphtérie le samedi à l’hôpital, ses obsèques le dimanche au 12 Silver Street et son inhumation à Holy Cross. Il nomme Frances Wall et Wm H. La date de naissance vient de l’arbre partagé, qui donne Whall et William Nicholas. L’âge annoncé de deux ans et cinq mois est à un jour près celui qu’on en déduit. Vérifier la filiation dans les actes, notamment l’initiale du père.'),
])

people.extend([
 (974969, None, False, 'Georgette Julia', 'BER', 'F', ('1904', ''), None, '', 'RSP11 RSP10 RSP2 RSP1 RSP6 RSP7', 'Georgette Ber à Rosières en 1931. Les relevés du mariage de 1922 lui donnent le second prénom Julia. Une Georgette née en 1904 vit à Rosières en 1911 et en 1921 auprès de Louise. Les trois lieux de naissance transcrits diffèrent. Comparer les noms des parents sur l’acte de mariage.'),
 (974970, 974634, True, 'Georgina', 'CROUVOISIER', 'F', ('19 JAN 1923', 'Rosières-aux-Salines (Meurthe-et-Moselle)'), ('9 JUN 2003', 'Dole (Jura)'), '', 'EG10 RSP3 RSP1 RSP2 RSP10', 'Georgina Cronvoisier dans la transcription de 1931, fille du chef de ménage. L’année et le prénom concordent, mais le lieu transcrit est « Mont de l’Arche ». Le fichier des décès indique Rosières-aux-Salines. Vérifier la filiation sur la naissance du 19 janvier. Décès n° 263 à Dole.'),
 (974971, 974634, True, 'Pierre', 'CROUVOISIER', 'M', ('7 MAY 1925', 'Rosières-aux-Salines (Meurthe-et-Moselle)'), ('25 APR 1978', 'Besançon (Doubs)'), '', 'PFD12 RSP4 RSP1 RSP2 RSP10', 'Le fils de la ligne 15 porte le prénom du père. Dans la transcription, son nom est Cronvoisier. Rosières et 1925 concordent avec le fichier des décès. Ne pas le confondre avec le Pierre né à Toul en 1900. Décès n° 629 à Besançon.'),
 (974972, 974634, True, 'Mauricette Louise', 'CROUVOISIER', 'F', ('10 JUN 1929', 'Rosières-aux-Salines (Meurthe-et-Moselle)'), ('7 OCT 2004', 'Besançon (Doubs)'), '', 'BREI2004 RSP5 RSP1 RSP2 RSP10', 'Dans la transcription de Rosières, Mauricette Cronvoisier, née en 1929, est inscrite juste après le petit Pierre. L’Insee donne aussi le prénom Louise. Décès n° 1412 à Besançon. Vérifier les parents sur l’acte de naissance.'),
 (974973, None, False, 'Joseph', 'OBERLÉ', 'M', ('ABT 1842', ''), None, 'Jardinier', 'ESO1 ESO2 ESO3 ESO4 ESO5 ESO6 ESO7 ESO8 ESO9 ESO11 ESO12 ESO13 ESO14 ESO15 ESO16 ESO17 ESO21', 'À Essey-lès-Nancy en 1881, il a 39 ans et la transcription indique jardinier. Le nom de ses filles est sur la page suivante. Le rapprochement avec le père de la mariée de Saint-Max repose sur les relevés. De 1876 à 1896, les âges concordent à un an près. À Saint-Max en 1891, son nom est transcrit Oberbé. Les filles sont inscrites sous Oberlé. Le relevé du mariage donne 1842 et le Bas-Rhin. Vérifier sur l’original, la transcription de 1876 le dit né sur place.'),
 (974974, None, False, 'Catherine', 'VOGEL', 'F', ('ABT 1845', ''), None, '', 'ESO2 ESO1 ESO3 ESO4 ESO5 ESO6 ESO7 ESO9 ESO12 ESO16 ESO18 ESO19 ESO20 ESO21 ESO22', 'Catherine Wogel dans la transcription de 1881, âgée de 37 ans. La recherche avec Vogel retrouve les relevés des deux filles. Le mot jardinier se répète devant plusieurs membres du ménage, y compris une enfant. Son activité personnelle reste incertaine. Les âges de 1876, 1891 et 1896 s’accordent mieux avec 1845, année du relevé de mariage. Le recensement de 1906 à Saint-Max donne une Catherine Vogel, née en 1845, jardinière à son compte. Son lieu de naissance évoque Kaysersberg, où une enfant du même nom est née le 14 juillet. Relire le mariage avant de lui attribuer cette naissance.'),
 (974975, 974635, True, 'Joséphine', 'OBERLÉ', 'F', ('1874', 'Meurthe-et-Moselle'), None, '', 'ESO7 ESO3 ESO4 ESO2 ESO1 ESO8 ESO9 ESO10 ESO13 ESO14', 'Sept ans en 1881, inscrite au début de la page 7-1 avant Louise. Un relevé de naissance en 1874 répond aux noms de Joseph Oberlé et Catherine Vogel. Vérifier le lieu précis et l’acte. Deux ans en 1876 à Essey et dix-sept ans en 1891 à Saint-Max, où sa sœur Louise la suit. La naissance transcrite en Vendée en 1876 contredit le relevé lorrain.'),
 (974976, 974636, True, 'Maria', 'BER', 'F', ('1880', 'Rosières-aux-Salines (Meurthe-et-Moselle)'), None, '', 'RSV17 RSV13 RSV14 RSV15 RSV16 RSV12 RSV1 RSV2 RSV4 RSV5 RSV7 RSV6 RSV9 RSV10 RSV18 RSV19', 'Fille probable de Jules Ber et de Françoise Henry. En 1901, Maria Ber, vingt ans, est journalière auprès de Joseph Martin. En 1921, la fille de Jules née en 1880 s’appelle Marie Martin. Renée Martin, née en 1920, permet de rapprocher cette femme de Maria Ber, épouse de Victor en 1936. Vérifier ses unions avant de réunir ces mentions avec certitude.'),
 (974977, None, False, 'Jules', 'BER', 'M', ('1848', 'Rosières-aux-Salines (Meurthe-et-Moselle)'), None, '', 'RSV14 RSV15 RSV13 RSV16 RSV1 RSV2 RSV5 RSV17', 'En 1881, le chef de ménage a 33 ans et travaille à la journée. En 1921, un Jules Ber né à Rosières en 1848 héberge comme pensionnaire un journalier prénommé Victor. Vérifier le lien avec le ménage de 1881.'),
 (974978, None, False, 'Françoise', 'HENRY', 'F', ('ABT 1851', ''), None, '', 'RSV15 RSV14 RSV13 RSV16 RSV17', 'Âgée de trente ans dans la transcription du recensement de 1881. La petite Maria a un an. Dix ans plus tard, Françoise et Jules sont à nouveau cités auprès de leur fille.'),
 (974979, None, False, 'Nicolas Eugène Augustin', 'LELOUP', 'M', ('1900', ''), None, 'Sapeur-pompier', 'PTD12 RSP8 RSP9', 'Les bans de Nancy en janvier 1924 donnent ses trois prénoms et son métier. En 1931, Nicolas Eugène Leloup a pour épouse Marie Louise, née en 1903. Le lieu de naissance transcrit pour lui, « Barisey au Fain », reste à vérifier. Il faut retrouver leur mariage.'),
])

unions.extend([
 (974634, 965519, 974969, '1922', None, 'RSP10 RSP11 RSP1 RSP2'),
 (974635, 974973, 974974, None, None, 'ESO1 ESO2 ESO3 ESO4 ESO5 ESO6 ESO7'),
 (974636, 974977, 974978, None, None, 'RSV13 RSV14 RSV15 RSV16 RSV17'),
])

relations.extend([
 (965515, 974976, 'Épouse possible', 'Époux possible', 'RSV5 RSV6 RSV7 RSV8 RSV9 RSV10 RSV18 RSV19'),
 (965521, 974979, 'Époux possible', 'Épouse possible', 'PTD12 RSP8 RSP9 RSP13'),
])

people.extend([
 (974980, 974611, False, 'Guillaume Jean', 'JOUVE', 'M', ('29 MAR 1864', 'Paris 20ᵉ'), None, '', 'JVR36 JVR44 JVR45 JVR12', 'Né à sept heures. Le rémouleur Jean, fils du défunt, a trente-deux ans en mai 1896. Guillaume Jean aurait cet âge. Dans la même table, le Jean du lendemain est le fils de Marie Jouve. Le prénom usuel de Guillaume reste à vérifier.'),
 (974981, 974611, False, 'Antoine Jules', 'JOUVE', 'M', ('11 AUG 1868', 'Paris 20ᵉ'), None, '', 'JVR37 JVR46 JVR36', 'Né à sept heures, déclaré à quatre heures du soir. Pierre Roux, émouleur à Pantin, signe à côté du second témoin. En 1864, un émouleur de ce nom, quatre ans plus jeune, avait signé pour Guillaume Jean.'),
 (974982, 974611, False, 'Marie Antoinette', 'JOUVE', 'F', ('16 OCT 1870', 'Paris 20ᵉ'), ('25 OCT 1932', 'Paris 19ᵉ'), 'Plumassière et marchande de vins', 'JVR38 JVR47 JVR39 JVR40 JVR1 JVR41 JVR42 JVR43 JMO1 JMO5 JMO6 JMO7 JMO8 JMO9 JMO10 JMO12 JMO13 PECN3 PECN4 PECN5', 'À dix-huit ans, Marie Antoinette est déjà plumassière quand elle épouse Édouard Joseph Morel le 15 décembre 1888. Le métier revient dans les cinq naissances de 1889 à 1901. Elle perd Marcelle à six jours. Veuve en 1906, elle se remarie en 1909 avec Eugène Beauchet. L’âge, le nom Beauchet, le commerce du vin et la rue Mélingue la désignent très probablement comme première témoin de son frère Julien en 1915. Marchande de vins au 19 en 1919, elle assiste aux noces de sa fille Yvonne avec Eugène pour témoin. En 1931, on croit lire à nouveau « plumassière ». Le mot est très net sur son acte de décès, qui nomme ses deux époux. Elle meurt au 29 de la même rue le 25 octobre 1932 à 8 h 30. Yvonne donne ce numéro en 1936.'),
 (974983, None, False, 'Eugène', 'BEAUCHET', 'M', ('23 SEP 1861', 'Châteaurenard (Loiret)'), None, 'Marchand de vins', 'JVR39 JVR41 JVR42 JVR43 JMO12', 'Veuf lors du mariage du 7 janvier 1909. Au 19 rue Mélingue en 1926 et en 1931, le département de naissance du marchand de vins est le Loiret. Son épouse est inscrite sous le prénom de Marie. Le 29 mars 1919, il est témoin au mariage d’Yvonne Morel, fille de Marie Antoinette. Tous trois donnent le 19 rue Mélingue.'),
 (974984, 974591, False, 'Madeleine', 'GAVÉRIAUX', 'F', ('6 JUN 1899', 'Paris 20ᵉ'), ('8 DEC 1969', 'Amélie-les-Bains-Palalda (Pyrénées-Orientales)'), 'Brunisseuse puis découpeuse', 'JGM1 JGM2 JGM3 JGM4 JGM8 JGA1 JVR4', 'Née à quinze heures au 7 rue de Tlemcen. Les deux mariages confirment le 6 juin, trois jours avant la déclaration. En 1922 elle est brunisseuse, comme Jeanne en 1920. En 1926 les époux sont toujours au 43 bis rue de Belleville. La profession de Madeleine est laissée en blanc. Son divorce est prononcé en 1932. En 1934 elle est découpeuse au 14 rue des Mûriers. Les deux unions et son décès figurent en marge de la naissance.'),
 (974985, None, False, 'Eugène', 'JACOB', 'M', ('29 DEC 1896', 'Paris 19ᵉ'), None, 'Inspecteur de police', 'JGM3 JGM8 JGM1 JGM4', 'Inspecteur de police à son mariage en 1922. À la même adresse en 1926, on lit « e. comptable » pour un Eugène Jacob né à Paris en 1896. Ce rapprochement ne suffit pas à affirmer une reconversion. Divorce du 14 novembre 1932, transcrit le 28 avril suivant.'),
 (974986, None, False, 'Lucien', 'EBERHARD', 'M', ('26 JAN 1904', 'Saint-Quentin (Aisne)'), None, 'Adjudant', 'JGM4 JGM1 JGM9 JGM10', 'Le 4 août 1934, il épouse Madeleine Gavériaux à Paris. Son acte de mariage mentionne la troisième escadrille des formations aériennes d’Afrique occidentale, son domicile à Gao et l’autorisation de son commandant. Il s’agit probablement de l’adjudant Lucien Eberhard que le Journal officiel du 10 février 1938 inscrit au tableau d’avancement de l’armée de l’air. Il porte le n° 18 parmi les mécaniciens d’avion brevetés du personnel non navigant. Le numéro des 7 et 8 mars publie sa nomination au grade d’adjudant-chef avec prise de rang au 1ᵉʳ janvier 1938. Le nom, le prénom, le grade et l’armée concordent. Les listes ne donnent ni date de naissance ni matricule. Son état de services permettrait de vérifier cette promotion.'),
 (974987, 974609, False, 'Pierre', 'GARNIER', 'M', ('5 SEP 1772', 'Badonvilliers (Meuse)'), None, '', 'HLG38 HLG34 HLG23', 'Né et baptisé le même jour. Pierre Simon est son parrain. En face, le dernier acte est celui de Nicolas Pezet. Leurs cadets se marieront en 1799.'),
 (974988, 974624, False, 'Nicolas', 'PEZET', 'M', ('16 NOV 1772', 'Badonvilliers (Meuse)'), None, '', 'HLG38 HLG37 HLG30 HLG31 HLG26 HLG20', 'Parrain Nicolas Étienne. À la déclaration de naissance de sa nièce Marie en avril 1801, il aurait vingt-huit ans, comme le témoin. Le baptême établit la fratrie. L’identité de l’oncle puis du beau-frère en 1823 et 1826 reste à vérifier. Les âges déclarés sont inférieurs d’un an aux âges calculés.'),
 (974989, 974595, False, 'Marie Anne', 'GARNIER', 'F', ('3 JAN 1809', 'Badonvilliers (Meuse)'), ('11 JAN 1809', 'Badonvilliers (Meuse)'), '', 'HLG39 HLG40', 'Née à quatre heures du matin, prénommée comme sa mère. Son père déclare sa naissance et, huit jours plus tard, sa mort. Les deux témoins portent les mêmes noms aux deux actes. Sa sœur Marie est née en 1801.'),
 (974990, None, False, 'Claude', 'PEZET', 'M', None, ('BEF 21 JAN 1772', ''), '', 'HLG37', 'Père d’Éloy, déjà décédé au mariage de son fils à Badonvilliers.'),
 (974991, None, False, 'Anne', 'VARNIER', 'F', None, ('BEF 21 JAN 1772', ''), '', 'HLG37', 'Mère d’Éloy, déjà décédée à son mariage. La première lettre du nom Varnier appelle une autre lecture, si possible sur le baptême de son fils.'),
 (974992, None, False, 'Nicolas', 'ÉTIENNE', 'M', None, None, '', 'HLG37 HLG38', 'Père de Marie Anne. Un Nicolas Étienne est aussi parrain au baptême du fils du couple en novembre 1772.'),
 (974993, None, False, 'Marie', 'SIMON', 'F', None, None, '', 'HLG37', 'Mère de Marie Anne Étienne dans l’acte de mariage du 21 janvier 1772.'),
])

unions.extend([
 (974637, 974983, 974982, '7 JAN 1909', 'Paris 11ᵉ', 'JVR39 JVR38 JVR40'),
 (974638, 974985, 974984, '7 JAN 1922', 'Paris 19ᵉ', 'JGM3 JGM1 JGM4'),
 (974639, 974986, 974984, '4 AUG 1934', 'Paris 20ᵉ', 'JGM4 JGM1'),
 (974640, 974990, 974991, None, None, 'HLG37'),
 (974641, 974992, 974993, None, None, 'HLG37'),
])

people.extend([
 (974994, 974642, True, 'Claire Marguerite', 'SCHNEIDER', 'F', ('23 MAY 1936', 'Freyming'), ('9 JUN 2021', 'Freyming-Merlebach'), '', 'BJO3 YKM29 BR31', 'Première des trois mentions. Le décret de 1947 donne le père, Jacques. Le nom de la mère, probablement Catherine Breyer, reste à contrôler dans un acte de filiation.'),
 (974995, 974642, True, 'Jacques Pierre', 'SCHNEIDER', 'M', ('29 JUN 1938', 'Freyming'), ('30 JUL 2018', 'Schirmeck (Bas-Rhin)'), '', 'BJO3 YKM27 BR31', 'Jacques Pierre est le deuxième enfant cité auprès du mineur Jacques Schneider. La mère serait Catherine Breyer. Contrôle possible dans le décès n° 65 à Schirmeck.'),
 (974996, 974642, True, 'Élisabeth', 'SCHNEIDER', 'F', ('2 MAY 1940', 'Civray (Vienne)'), ('8 AUG 2003', 'Freyming-Merlebach'), '', 'BJO3 BREI2003 BR31 EVC416 EVC417', 'Troisième enfant cité auprès de Jacques Schneider, née à Civray pendant la guerre. Catherine Breyer est la mère probable. La naissance ne permet pas de fixer la commune d’hébergement du foyer.'),
 (974997, None, False, 'Augustin', 'BENETTI', 'M', None, None, '', 'VEB1 VEB2 VEB3 VEB4 VEB5 VEB6', 'Augustini dans les critères du mariage de 1933, Augustin en 1937. Agostino dans une généalogie qui propose 1876 à Montecchio Maggiore. La notice militaire d’un homonyme inscrit dans cette commune ne donne ni ses parents ni le jour de sa naissance.'),
 (974998, None, False, 'Jeanne', 'CAMON', 'F', None, None, '', 'VEB1 VEB2 VEB3', 'Nom retrouvé dans les recherches sur les deux mariages de Moselle. Le prénom Giovanna Maria et les noces à Montagnana en 1911 restent à vérifier en Italie.'),
 (974999, 974643, True, 'Gustave', 'BENETTI', 'M', ('29 APR 1908', 'Montagnana, Italie'), ('29 SEP 2001', 'Freyming-Merlebach'), '', 'VEB2 EG5 VEB1 VEB3', 'Frère probable d’Ottelia. L’année du relevé de mariage correspond à la naissance indiquée par l’Insee. Montagnana en 1908 précède les noces proposées pour les parents en 1911.'),
 (975000, None, False, 'Berthe Anne', 'LUTTER', 'F', ('9 JUL 1914', 'Rémelfing'), ('2 SEP 2007', 'Freyming-Merlebach'), '', 'VEB2 YKM22 VEB3', 'Le relevé du mariage de 1937 donne Berthe Lutter. Rapprochement probable avec le décès de Berthe Anne à Freyming-Merlebach, n° 252. Vérifier la date de naissance sur le mariage.'),
])

unions.extend([
 (974643, 974997, 974998, None, None, 'VEB1 VEB2 VEB3'),
])

relations.extend([
 (974999, 975000, 'Épouse possible', 'Époux possible', 'VEB2 VEB3 EG5 YKM22'),
])

people.extend([
 (975003, None, False, 'Daniel', 'CASEY', 'M', ('ABT 1892', 'Massachusetts, États-Unis'), None, 'Chauffeur', 'MSO2 MLD17 MLD18 MSO6 MSO7', 'En avril 1940, Daniel Casey, 48 ans, conduit pour une entreprise de charbon. Son épouse Mary est très probablement Mary Bruhmuller. À distinguer du courtier de Pleasant Street mort en 1955, marié à Mary Sheehan. Retrouver le mariage avant de retenir un deuxième prénom.'),
])

relations.extend([
 (974268, 975003, 'Époux possible', 'Épouse possible', 'MLD17 MSO2 MLD18'),
])

people.extend([
 (975004, 975003, False, 'Alice Germaine Marie', 'HAMEL', 'F', ('29 NOV 1902', 'Brecé (Mayenne)'), ('28 MAR 1965', 'Malesherbes (Loiret)'), 'Femme de chambre', 'HPA1 HPA2 HPA3', 'Née à six heures du matin. En 1923, elle réside rue de la Cerisaie à Paris. Sa mère consent au mariage par acte authentique. Elle signe Hamel au côté de Laurent. Dans son acte de naissance, le mariage est inscrit à gauche et le décès en marge de la suite, sur la page de droite.'),
 (975005, None, False, 'Joseph Pascal', 'HAMEL', 'M', None, ('BEF 29 MAY 1923', ''), 'Cultivateur', 'HPA2 HPA1', 'Il présente sa fille Alice à la mairie de Brecé le lendemain de sa naissance. L’acte de mariage de sa fille le dit décédé.'),
 (975006, None, False, 'Marie Louise', 'LETOURNEUX', 'F', None, None, 'Cultivatrice', 'HPA2 HPA1', 'Cultivatrice en 1902 et toujours en 1923. Veuve, domiciliée à Brecé, elle consent par acte authentique au mariage de sa fille à Paris.'),
 (975007, None, False, 'Marie Monique', 'SCHAUB', 'F', ('1880', 'Bas-Rhin'), None, '', 'HPA7 HPA6 HPA8 HPA10 CH2 H8', 'Un relevé donne son mariage avec Joseph Hubsch en Moselle en 1910. Le jour et la commune sont à contrôler. Une petite fille prénommée elle aussi Marie Monique apparaît l’année suivante dans les relevés.'),
 (975008, 975004, True, 'Marie Monique', 'HÜBSCH', 'F', ('21 APR 1911', 'Hagondange (Moselle)'), ('29 JUN 2003', 'Strasbourg (Bas-Rhin)'), '', 'HPA8 HPA9 HPA10 EG10', 'Les deux prénoms de sa mère probable, Marie Monique Schaub. Le fichier des décès la nomme Hubsch, décès n° 1969. Le relevé de naissance en Moselle concorde sur les prénoms et l’année. Vérifier la filiation sur l’acte de Hagondange.'),
])

unions.extend([
 (975002, 967046, 975004, '29 MAY 1923', 'Paris 4ᵉ', 'HPA1 HPA2'),
 (975003, 975005, 975006, None, None, 'HPA2 HPA1'),
 (975004, 967041, 975007, '1910', 'Moselle', 'HPA6 HPA7'),
])

people.extend([
 (975009, 964155, True, 'Marius', 'GENIN', 'M', ('1890', 'Ain'), None, 'Serrurier en 1906', 'GCE1 GCE2 GCE3 GCE4 GCE5 GCE6 GCE7 GCE8 GCE9 APC1', 'Très probablement le frère aîné de Léon. En 1906 le lieu de naissance est transcrit « Virieu le G ». Un Marius Lucien répond aux noms de Joseph et de Rey. Rechercher la naissance à Virieu-le-Grand et les domiciles sur la fiche de Belley. Le témoin du mariage de Léon à Paris en 1921 est voyageur. Son identité reste à établir.'),
])

people.extend([
 (975210, None, False, 'Jean Baptiste', 'PARENT', 'M', None, ('BEF 15 DEC 1913', ''), '', 'PECN1', 'Père d’Anne selon son acte de décès. Le 15 décembre 1913, les fils d’Anne indiquent que les deux époux sont décédés.'),
 (975211, None, False, 'Marie', 'BERNARD', 'F', None, ('BEF 15 DEC 1913', ''), '', 'PECN1', 'Mère d’Anne selon son acte de décès. Le 15 décembre 1913, les fils d’Anne indiquent que les deux époux sont décédés.'),
 (975212, None, False, 'Joseph', 'BATTLOGG', 'M', None, None, '', 'PECN7 PECN8', 'Le décès de Joséphine à Paris en 1900 nomme son père. Le XIᵉ recopie cet acte du XIIᵉ. Filiation à vérifier à Belfort.'),
 (975010, 975006, False, 'Édouard Joseph', 'MOREL', 'M', ('15 OCT 1861', 'Belfort'), ('25 NOV 1906', 'Paris 11ᵉ'), 'Homme de peine puis employé', 'JMO1 JMO2 JMO3 JMO4 JMO5 JVR39 JMO6 JMO7 JMO8 JMO9 JMO10 PECN5', 'À son mariage, il habite comme Marie Antoinette au 16 passage Ménilmontant. Il meurt à dix heures au 21, où vivait sa mère en 1888. Le remariage de sa veuve donne le 25 septembre 1906. La table et la déclaration du 26 novembre signée par deux beaux-frères établissent le 25 novembre. L’épouse, les parents, Belfort et les âges concordent. En août 1889, il signe la naissance puis le décès de sa fille Marcelle avec l’imprimeur Auguste Moulin.'),
 (975011, None, False, 'Jean Baptiste Édouard', 'MOREL', 'M', None, None, 'Journalier', 'JMO1 JMO5 PECN7 PECN8 PECN11', 'À Lens en décembre 1888, il consent au mariage de son fils devant notaire. Il est encore en vie selon le décès du fils en 1906. Les deux actes parisiens relatifs au décès de Joséphine en 1900 donnent Jean Baptiste Edmond. Édouard est retenu d’après le mariage et le décès de leur fils. À Belfort, le relevé de la table des mariages donne aussi Édouard au 12 mai 1859. L’acte reste à lire.'),
 (975012, 975211, True, 'Joséphine', 'BATTLOGG', 'F', ('ABT 1840', 'Belfort'), ('8 FEB 1900', 'Paris 12ᵉ'), 'Journalière', 'JMO1 JMO5 PECN7 PECN8 PECN9 PECN11', 'Le relevé des mariages de Belfort donne le 12 mai 1859 pour son union avec Jean Baptiste Édouard Morel. Elle demeure au 21 passage Ménilmontant et assiste aux noces de son fils en 1888. En 1900, elle habite au 18 du même passage. Elle meurt le 8 février à 23 h au 184 rue du Faubourg-Saint-Antoine. L’acte du 9 la dit née à Belfort, âgée de 60 ans et fille de Joseph. Les déclarants ignorent le nom de sa mère. Le dernier prénom du mari se lit Edmond au lieu d’Édouard. Le patronyme rare, les deux premiers prénoms du mari, Belfort et le passage Ménilmontant rendent le rapprochement très probable. Le XIᵉ transcrit le décès le 26 mai. Vérifier la filiation et la graphie du nom à Belfort.'),
 (975013, 975005, False, 'Marcelle', 'MOREL', 'F', ('21 AUG 1889', 'Paris 11ᵉ'), ('27 AUG 1889', 'Paris 11ᵉ'), '', 'JMO6 JMO1 JMO11 PECN5 PECN6', 'Née au 25 passage Ménilmontant, fille de Marie Antoinette Jouve et d’Édouard Joseph Morel. Écarter la Marcelle née le 19 mai dans le même arrondissement, fille de Marie Morel. Marcelle meurt le 27 août 1889 à 20 h au domicile de ses parents, à six jours. Le 28, son père et Auguste Moulin, imprimeur au 84 rue de la Roquette, signent comme ils l’avaient fait le 23 pour sa naissance.'),
 (975014, 975005, False, 'Marcel', 'MOREL', 'M', ('21 JAN 1891', 'Paris 11ᵉ'), None, '', 'JMO7 JMO1', 'Déclaré le 24 janvier, trois jours après sa naissance au 25 passage Ménilmontant. Sa mère est plumassière.'),
 (975015, 975005, False, 'Fernand', 'MOREL', 'M', ('29 AUG 1892', 'Paris 11ᵉ'), None, '', 'JMO8 JMO1', 'Né au 18 passage Ménilmontant. À la naissance de Marcel en janvier 1891, le couple était au 25.'),
 (975016, 975005, False, 'Germaine', 'MOREL', 'F', ('4 SEP 1898', 'Paris 11ᵉ'), None, '', 'JMO9 JMO1', 'Née à sept heures du matin au 18 passage Ménilmontant et déclarée le 6 septembre.'),
 (975017, 975005, False, 'Yvonne', 'MOREL', 'F', ('30 JAN 1901', 'Paris 11ᵉ'), ('15 AUG 1989', 'Avallon (Yonne)'), 'Employée de banque puis mécanicienne', 'JMO10 JMO12 JMO13 JMO1 JMO15 PECN3', 'Née au 18 passage Ménilmontant. En 1919 elle vit avec sa mère au 19 rue Mélingue. Le divorce de 1932 figure en marge. En 1936 elle habite au 29 de la même rue, où sa mère est morte en 1932. Le décès à Avallon est inscrit en marge de la naissance. Le fichier des décès confirme le 15 août 1989 et donne le numéro 160.'),
 (975018, None, False, 'Félix', 'FRELUPT', 'M', ('18 MAY 1895', 'Saint-Mandé (Seine)'), ('10 NOV 1973', 'Longjumeau (Essonne)'), 'Employé de banque', 'JMO12 JMO13 JMO10 JMO14', 'Félix dans son mariage de 1919 comme dans la mention portée en marge de la naissance d’Yvonne et dans le fichier des décès. La date et le lieu de naissance concordent. Le remariage d’Yvonne en 1936 le nomme Olivier Félix. L’origine de cet autre prénom reste à vérifier.'),
 (975019, None, False, 'Julien Auguste Irénée', 'BEAUVILAIN', 'M', ('27 DEC 1907', 'Caudry (Nord)'), None, 'Comptable', 'JMO13', 'Au 29 rue Mélingue, comme Yvonne. Le divorce prononcé à Marseille en 1947 figure en marge du mariage.'),
])

unions.extend([
 (975005, 975010, 974982, '15 DEC 1888', 'Paris 11ᵉ', 'JMO1 JMO2'),
 (975006, 975011, 975012, None, None, 'JMO1 JMO5 PECN7 PECN8 PECN11'),
 (975210, 975210, 975211, None, None, 'PECN1'),
 (975211, 975212, None, None, None, 'PECN7 PECN8'),
 (975007, 975018, 975017, '29 MAR 1919', 'Paris 19ᵉ', 'JMO12 JMO13'),
 (975008, 975019, 975017, '22 MAY 1936', 'Paris 19ᵉ', 'JMO13'),
])

people.extend([
 (975020, 968109, True, 'René Marie Louis', 'ABOUT-BOUR', 'M', ('26 APR 1912', 'Dieuze (Moselle)'), ('2 SEP 1974', 'Chalon-sur-Saône (Saône-et-Loire)'), 'Maroquinier', 'ABJ1 ABJ2 ABJ3 ROS28 ROS46', 'L’acte 643 nomme Louis About et Ernestine Mangenot comme parents et Jean Nicolas Bour comme père adoptif. Il ne date pas l’adoption. L’identification au couple de Rosselange reste probable. Vérifier leurs prénoms complets et les mentions marginales à Dieuze.'),
 (975021, 968109, True, 'Marie-Louise Marguerite', 'ABOUT-BOUR', 'F', ('26 MAR 1916', 'Dieuze (Moselle)'), ('10 NOV 1954', 'Paris 12ᵉ'), 'Assistante sociale', 'ABJ3 ABJ4 ABJ1 ROS28 ROS46', 'Morte célibataire à 38 ans à Paris. L’acte nomme Louis About, décédé, et Marie-Louise Mangenot, sa veuve à Dieuze. L’identification au couple de Rosselange et la parenté avec René sont probables. Son propre acte ne dit rien d’une adoption.'),
 (975022, None, False, 'Jean Nicolas', 'BOUR', 'M', None, None, '', 'ABJ1', 'Nommé comme père adoptif de René Marie Louis About-Bour dans le décès n° 643 de 1974. La date de l’adoption est à rechercher dans les mentions de la naissance à Dieuze.'),
])

relations.extend([
 (975020, 975022, 'Père adoptif', 'Fils adoptif', 'ABJ1'),
])

people.extend([
 (975023, 974631, False, 'Anne Madeleine', 'SCHIRMANN', 'F', None, ('20 OCT 1744', 'Veckersviller'), '', 'VKS2 VKS3 WYP29', 'Baptisée le 5 août 1733. Le curé rappelle le mariage de ses parents le 14 avril. Elle porte les prénoms de sa marraine Anne Madeleine Schwartz. Elle meurt vers onze ans et est enterrée le lendemain.'),
 (975024, 974631, False, 'Marie Barbe', 'SCHIRMANN', 'F', None, None, '', 'VKS4', 'Baptisée le 13 juillet. L’année 1735 vient du classement de la reproduction, dont le bord droit est coupé. La marraine est Barbara Schirman.'),
 (975025, 974631, False, 'Anne Christine', 'SCHIRMANN', 'F', None, ('5 FEB 1779', 'Veckersviller'), '', 'VKS5 VKS6 VKS18', 'Baptisée le 19 mai 1739. Elle meurt à dix-sept heures, à 39 ans. À sa sépulture le lendemain, deux beaux-frères sont présents, Pierre Untereiner et Henry Frey. Le premier est le mari de sa sœur Anne Marie. Le registre ne nomme pas l’épouse du second.'),
 (975026, 974631, False, 'Anne Marie', 'SCHIRMANN', 'F', ('10 OCT 1742', 'Veckersviller'), None, '', 'VKS7 VKS18 VKS19 VKS6', 'Baptisée le 11 octobre. La marraine signe Christina Walter. Anne Marie épouse en 1765 Pierre Untereiner, dont la mère s’appelle aussi Christine Walter. Il faut encore distinguer une éventuelle homonyme. La mariée et son père laissent chacun une croix.'),
 (975027, 974631, False, 'Étienne', 'SCHIRMANN', 'M', ('23 DEC 1745', 'Veckersviller'), None, '', 'VKS8 VKS18 VKS19', 'Il porte le même prénom que son père et son parrain. Le frère Étienne signe au mariage d’Anne Marie en 1765. L’enfant de 1745 aurait alors dix-neuf ans.'),
 (975028, 974631, False, 'Catherine', 'SCHIRMANN', 'F', ('2 FEB 1749', 'Veckersviller'), None, '', 'VKS9 VKS16 VKS24', 'Née à une heure du matin et baptisée à dix heures et demie. Le parrain signe Hans Jerg Portman. L’attribution du décès de 1759 ou d’un mariage en 1770 à cette Catherine demande les actes correspondants.'),
 (975029, 974631, False, 'Jean Adam', 'SCHIRMANN', 'M', ('25 DEC 1750', 'Veckersviller'), ('10 NOV 1751', 'Veckersviller'), '', 'VKS10 VKS11', 'Né et baptisé le jour de Noël. L’acte de décès lui donne dix mois. Son père laisse une marque dans un cadre.'),
 (975030, 974631, False, 'Jean Jacques', 'SCHIRMANN', 'M', ('3 MAY 1753', 'Veckersviller'), None, '', 'VKS1 WYP42', 'La sage-femme le baptise en urgence en présence de Barbara Gall et de Suzanne Muller. Les cérémonies sont complétées le lendemain avec Jacques Schirman et Catherine Kirchner. On ignore ce qui lui est arrivé ensuite. Son oncle homonyme était mort en 1725.'),
 (975031, 974631, False, 'Sébastien', 'SCHIRMANN', 'M', ('31 AUG 1756', 'Veckersviller'), None, '', 'VKS12 VKS13', 'Né et baptisé le même jour. Le curé distingue les trois marques de son père, de Sébastien Portman et de Barbara Schirman.'),
 (975032, 974631, False, 'Nicolas', 'SCHIRMANN', 'M', None, None, '', 'VKS14 VKS15', 'Au mariage du 25 janvier 1763, le curé nomme ses parents Étienne Schirman et Christine Gall. Les deux pères apposent leur marque. Son rang de naissance reste inconnu.'),
 (975033, None, False, 'Guillaume', 'GALL', 'M', None, None, '', 'VKS17 WYP29', 'Gal au baptême de Christine en 1712. Les deux parents sont à nouveau cités aux noces de leur fille en 1733.'),
 (975034, None, False, 'Marie Barbe', 'KELLER', 'F', None, None, '', 'VKS17 WYP29', 'Au baptême de Christine à Schalbach, le couple est dit de Veckersviller. Son prénom est abrégé en Barbe dans le mariage de sa fille.'),
 (975035, 975011, False, 'Pierre', 'UNTEREINER', 'M', None, None, 'Ouvrier puis manœuvre', 'VKS18 VKS19 VKS20 VKS6', 'Le Jean Pierre baptisé le 1ᵉʳ août 1734 a les mêmes parents que le marié de 1765. Le rapprochement est probable. En 1779, Pierre signe Peter aux obsèques de sa belle-sœur Anne Christine.'),
 (975036, None, False, 'Jean Jacques', 'UNTEREINER', 'M', None, ('BEF 13 JAN 1767', ''), 'Cultivateur', 'VKS21 VKS20 VKS18 VKS22', 'Cultivateur de Veckersviller à son mariage à Lutzelbourg. Le baptême de 1734 précise l’aîné. Il est déjà mort aux noces de son fils Jean Jacques.'),
 (975037, None, False, 'Marie Christine', 'WALTER', 'F', None, None, '', 'VKS21 VKS20 VKS18 VKS22 VKS7', 'Elle signe à Lutzelbourg en 1731. Les mariages de ses fils Pierre et Jean Jacques la nomment Christine. La marraine de la future épouse de Pierre signe Christina Walter en 1742. Même nom et même village, mais son mari n’est pas nommé au baptême. Comparer les signatures.'),
 (975038, 975013, False, 'Marie Catherine', 'SCHWARTZ', 'F', None, None, '', 'VKS14 VKS15', 'Elle laisse une marque à côté des signatures et des marques de leurs pères aux noces avec Nicolas.'),
 (975039, None, False, 'Pierre', 'SCHWARTZ', 'M', None, None, '', 'VKS15', 'Présent aux noces de Marie Catherine, il appose sa marque comme le père de Nicolas.'),
 (975040, None, False, 'Christine', 'SCHMIT', 'F', None, None, '', 'VKS15', 'Le mariage de sa fille Marie Catherine la nomme avec Pierre Schwartz.'),
 (975041, 975011, False, 'Jean Jacques', 'UNTEREINER', 'M', None, None, '', 'VKS22 VEC20', 'Sa mère Christine Walter consent à son mariage en 1767. Distinct du soldat marié en 1750, fils de Jean Mathias Untereiner et d’Anne Madeleine Schwartz.'),
 (975042, 975015, False, 'Anne Barbe', 'SCHIRMANN', 'F', ('1 NOV 1740', 'Veckersviller'), None, '', 'VKS23 VKS22', 'Baptisée le 2 novembre. Son mariage la nomme Barbe, avec les mêmes parents, Georges Schirman et Suzanne Muller. Les deux mères donnent leur consentement.'),
 (975043, None, False, 'Georges', 'SCHIRMANN', 'M', None, ('BEF 13 JAN 1767', ''), 'Manœuvre', 'VKS23 VKS22 VEC27 VEC26', 'Époux de Suzanne Muller et père de Barbe. Déjà mort au mariage de sa fille. Comparer avec le décès de mars 1757. À distinguer du mari de Marguerite Pfeiffer, mort en janvier de la même année.'),
 (975044, None, False, 'Suzanne', 'MULLER', 'F', None, None, '', 'VKS23 VKS22 VEC27 VKS1', 'Mère de Barbe. Elle consent au mariage de sa fille en 1767. Une femme de même nom assiste au baptême de Jean Jacques en 1753, sans mention de son mari. L’identité de la témoin reste à établir.'),
])

unions.extend([
 (975009, 975033, 975034, None, None, 'VKS17 WYP29'),
 (975010, 975035, 975026, '9 JUL 1765', 'Veckersviller', 'VKS18 VKS19'),
 (975011, 975036, 975037, '17 SEP 1731', 'Lutzelbourg', 'VKS21 VKS18 VKS22'),
 (975012, 975032, 975038, '25 JAN 1763', 'Veckersviller', 'VKS14 VKS15'),
 (975013, 975039, 975040, None, None, 'VKS15'),
 (975014, 975041, 975042, '13 JAN 1767', 'Veckersviller', 'VKS22'),
 (975015, 975043, 975044, None, None, 'VKS23 VKS22'),
])

baptismes_schirmann.update({974955: ('28 FEB 1712', 'Schalbach', 'VKS17'), 975023: ('5 AUG 1733', 'Veckersviller', 'VKS2'), 975024: ('13 JUL 1735', 'Veckersviller', 'VKS4'), 975025: ('19 MAY 1739', 'Veckersviller', 'VKS5'), 975026: ('11 OCT 1742', 'Veckersviller', 'VKS7'), 975027: ('23 DEC 1745', 'Veckersviller', 'VKS8'), 975028: ('2 FEB 1749', 'Veckersviller', 'VKS9'), 975029: ('25 DEC 1750', 'Veckersviller', 'VKS10'), 975030: ('3 MAY 1753', 'Veckersviller', 'VKS1'), 975031: ('31 AUG 1756', 'Veckersviller', 'VKS12'), 975042: ('2 NOV 1740', 'Veckersviller', 'VKS23')})

people.extend([
 (975045, 974582, True, 'Yvonne Jeanne Marie', 'THÉFENNE', 'F', ('29 DEC 1890', 'Dinan (Côtes-d’Armor)'), None, '', 'GAT16 TFD5 TFD1 GAT20 GAT4 TFD19 TFD17 TFD20', 'Filiation probable. À Dinan, le relevé de naissance réunit les noms des époux de 1889 mais indique le sexe masculin. Le recensement de 1891 donne Yvonne, trois mois, de sexe féminin, dans le ménage de Louis Théfenne et Anne Morin. Choix provisoire à vérifier sur l’acte de naissance et la liste originale. Au recensement de 1906 à Saint-Brandan, la même configuration familiale et les âges renforcent le rapprochement. L’index donne Yvonne, quinze ans, fille de Louis Marie.'),
])

unions.extend([
 (975016, 970008, 970022, None, None, 'BE4 RVP4 RVP5 RVP21 RVP22 RVP24'),
])

people.extend([
 (975046, 975016, True, 'Albert André', 'DEFESCHE', 'M', ('27 JAN 1924', 'Revin (Ardennes)'), ('25 DEC 2015', 'Belgique'), '', 'PPI16 RVP30 RVP8 RVP9 RVP6 RVP4 RVP5', 'En 1936 à Revin, Albert Defesche, né à Revin en 1924, est recensé avec Renée Metz. Le fichier des décès confirme cette année et cette commune. À Rocroi en 1926, la transcription indique 1923 et Reims. Comparer les deux feuilles et la naissance avant de conclure sur ses parents.'),
 (975047, 975016, True, 'René Ernest', 'DEFESCHE', 'M', ('1923', 'Ardennes (France)'), ('1923', 'Ardennes (France)'), '', 'RVP21 RVP22', 'Index de décès des Ardennes filtré en 1923 avec Joseph Defesche et Renée Marie Metz pour parents. Le nom de l’enfant et son année de naissance apparaissent. La consultation de l’acte doit encore préciser les dates et la commune.'),
])

people.extend([
 (975048, 970039, True, 'Auguste Jules', 'BLIN', 'M', ('1876', 'Ardennes (France)'), None, '', 'RVP31 RVP20 RVP12 RVP10 RVP11', 'L’index des naissances de 1876 recoupe celui du mariage des parents. En 1881 à Revin, un Auguste de six ans figure sous Nicolas et Marie. L’âge reste à contrôler.'),
 (975049, 970039, True, 'Émile Gustave', 'BLIN', 'M', ('1879', 'Ardennes (France)'), None, '', 'RVP32 RVP20 RVP13 RVP10 RVP11', 'Gustave de trois ans, à la ligne 13 du dénombrement de Revin, pourrait être cet enfant de 1879.'),
 (975050, 970039, True, 'Angèle Anna', 'BLIN', 'F', ('1885', 'Ardennes (France)'), ('BET 1886 AND 1890', 'Ardennes (France)'), '', 'RVP33 RVP34 RVP19', 'Les index de naissance et de décès avec les mêmes noms de parents donnent 1885 et environ 1885 pour la naissance. Le décès est repéré par intervalle. Contrôler les actes et le décès du père avant de préciser leur chronologie.'),
])
