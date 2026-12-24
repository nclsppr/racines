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
 (960001,12,True,'Charles Jacques','LEYDINGER','M',('6 DEC 1906',ST),('6 DEC 1999','Creutzwald'),'','LY20 MV8 CB2 LY8 MID1 LY13','Karl Jakob dans la table. À Merlebach, l’acte n° 23 du 10 avril 1931 le réunit à Emma Houllé. Décédé le jour de ses 93 ans, acte n° 155.'),
 (960002,12,True,'François Adam','LEYDINGER','M',('24 AUG 1908','Roncourt'),('9 FEB 1994','Haguenau'),'','LY22 MV9 LY55 LY58 LY8 MID1','Franz Adam dans la table de Roncourt, acte n° 15. Le relevé du mariage dans le Bas-Rhin désigne Jean et Marguerite Mohr comme parents. Décès n° 94.'),
 (960003,12,True,'Anne','LEYDINGER','F',('23 MAR 1910',ST),('20 SEP 2003','Saint-Avold'),'','LY20 MV10 CB1 LY8 MID1 EG10','Anna dans la table de Sainte-Marie. Décès n° 316 à Saint-Avold.'),
 (960004,12,True,'Louis','LEYDINGER','M',('28 OCT 1911',ST),('4 MAY 1989',FM),'','LY20 MV11 CB1 LY8 MID1 LY14 EG9','Ludwig dans la table de Sainte-Marie. Le mariage n° 47 de Freyming est l’union probable de ce Louis avec Émilie Kaczmarek. Décès n° 142.'),
 (960005,12,True,'Erich','LEYDINGER','M',('13 JUN 1915',ST),('8 DEC 1944','Environs d’Aix-la-Chapelle, Allemagne'),'Militaire incorporé de force','LY84 AE1 CB3 MV12 MV14','Aussi prénommé Erick. Mort pour la France. Le dossier AC 21 P 226629 est conservé par le Service historique de la Défense. Décès transcrit à Puttelange-aux-Lacs.'),
 (960006,960004,True,'Sophie','PORTA','F',('16 NOV 1904','Morsbach'),('8 FEB 1976',FM),'','LY25 MV13 SPT1','Son nom et le mariage du 26 septembre 1927 figurent dans la marge de la naissance de Johann. Le fichier des décès donne le n° 59.'),
 (960007,960005,True,'Emma','RITCHEN','F',('1 JAN 1923',DP),('21 FEB 1953','Sarreguemines'),'','MV14 MV12','Le relevé cite la table de Puttelange, vue 464, et indique un remariage en 1951 avec Charles Videau.'),
 (960008,None,False,'Pierre','PORTA','M',('13 NOV 1880','Forbach'),('31 MAR 1954','Saint-Avold'),'','MV13 MV17','Père de Sophie selon Mickael Vogt.'),
 (960009,None,False,'Hélène','BARTHEL','F',('14 APR 1884','Morsbach'),None,'','MV13 MV18','Mère de Sophie selon le relevé de Morsbach.'),
 (960010,None,False,'Eugène','RITCHEN','M',('14 OCT 1896',DP),('23 APR 1972','Créhange'),'','MV14 MV15 EG4','Père proposé pour Emma. Le fichier des décès le nomme Eugène dit Pierre. Acte n° 24 de Créhange.'),
 (960011,None,False,'Emma','DRUI','F',('10 JAN 1892',DP),('18 JUN 1967',PL),'','MV14 MV16','La mère et la fille portent toutes deux le prénom Emma.'),
 (960012,None,False,'Mathilde','BOSSENMEYER','F',('10 SEP 1910',K),('12 JAN 1994',K),'','MV19 LY83 LY55 LY58 EG7','Le mariage est relevé à Oberdorf-Spachbach en 1931. La filiation de Mariette, née deux ans plus tôt, est une hypothèse.'),
 (960013,960003,True,'Mariette','LEYDINGER','F',('8 OCT 1929',K),('27 MAR 2026','Haguenau'),'','LY77 LY78 LY81 LY82 LY8 KAL1','Décès n° 299. Elle grandit en Lorraine dès l’âge de trois ans. Le portrait publié à ses 90 ans est accessible dans le récit. Ses parents sont proposés par un arbre et restent à confirmer.'),
 (960014,None,False,'Alexandre','KALETA','M',('6 FEB 1929',FM),('1 MAY 2001',K),'','LY79 LY80 LY81 EG5','Le mariage de Freyming donne le même numéro 33 pour les deux époux. Décès n° 9 du registre de Kaltenhouse.'),
 (960015,24,True,'Marie','LEIDINGER','F',('3 OCT 1874',SW),None,'','MV22 MV1 MV20','Aînée de Jacques et de Jean selon le relevé de Stiring-Wendel.'),
 (960016,24,True,'Jacques','LEIDINGER','M',('5 NOV 1876',SW),('16 AUG 1963','Moyeuvre-Grande'),'','MV23 MV1 MV20','Sa mère Marguerite est déjà domiciliée à Moyeuvre-Grande en 1904.'),
 (960017,None,False,'Jean','HOFFMANN','M',('18 APR 1850','Auersmacher (Sarre)'),None,'','MV20 MV21','Second époux de Marguerite Schmitt selon la généalogie de Mickael Vogt.'),
 (960018,48,True,'Nicolas','LEIDINGER','M',('15 NOV 1849',F),None,'','MV24 MV26','Né l’année qui suit son frère Pierre.'),
 (960019,48,False,'Élisabeth','LEIDINGER','F',('27 SEP 1851',F),('25 DEC 1913','Beauraing, Belgique'),'','BEX4 BEX5 BEX6 BEX7 BEX12 MV24 MV27 BE1 BEX3','Née à une heure du matin le 27, déclarée le 28 septembre. Sa filiation est inscrite dans le registre de Falck. Le nom de la mère de Victor et Hélène est indexé Lindinger en Belgique. Le mariage est situé le 23 décembre 1873 à Sarreguemines et le décès le 25 décembre 1913 à Beauraing.'),
 (960020,48,True,'Anne','LEIDINGER','F',('5 JAN 1854',F),None,'','MV24 MV28 GA2','La date de naissance donnée par le relevé précède de dix-sept jours la mort de Marguerite Gaudron.'),
 (960021,None,False,'Catherine','DECKER','F',('25 DEC 1818',F),None,'','MV29 MV24','Seconde épouse de Pierre Leidinger selon le relevé de Falck.'),
 (960022,960008,True,'Catherine','LEIDINGER','F',('1 MAR 1857',F),None,'','MV29 MV30','Première fille du second mariage de Pierre.'),
 (960023,960008,True,'Jean','LEIDINGER','M',('16 OCT 1858',F),None,'','MV29 MV31','Fils attribué à Pierre et Catherine Decker.'),
 (960024,960008,True,'Anne Catherine','LEIDINGER','F',('28 JAN 1862',F),None,'','MV29 MV32','À distinguer de Catherine, née en 1857.'),
 (960025,None,False,'Léon','MANK','M',('25 JUL 1917','Freyming'),('18 APR 2002','Forbach'),'','FI11 LY68 LY72','Époux d’Anne Walter en 1938. L’année de naissance figurant dans le relevé correspond à celle du défunt de Forbach, n° 185.'),
 (960026,None,False,'Louis','RINNER','M',None,None,'','LY42 LY43 FI9','Le 2 juillet 1932, Sophie Walter et Louis Rinner figurent au même n° 33 à Merlebach. L’index renvoie à une Sophie née en 1913.'),
 (960027,None,False,'Emma','HOULLÉ','F',('20 JUL 1908',SW),('16 MAR 2000','Creutzwald'),'','LY13 LY71 FI12 FI13 EG1','Elle épouse Charles Jacques à Merlebach. À Creutzwald, le décès n° 37 porte son nom de naissance, sans accent dans le fichier de l’Insee.'),
 (960028,None,False,'Émilie','KACZMAREK','F',('28 OCT 1912','Brambauer, Allemagne'),('6 JUN 1998',FM),'','LY64 LY14 FI7 EG2 EG3','L’épouse de Louis et la défunte de Freyming portent le même nom. Brambauer figure dans le relevé de GénéaFrance. L’acte de décès n° 163 permettrait de vérifier le nom du conjoint.'),
 (960029,960012,True,'René Louis','LEYDINGER','M',('5 JUL 1937','Freyming'),('16 FEB 2017','Forbach'),'Correspondant du Républicain Lorrain à Guenviller, attribution probable','LY50 LY62 FI6 FI7 LY65 LY74','L’Insee donne le 16 février, l’avis le 17. L’inhumation est annoncée au cimetière de Guenviller. Le relevé par les deux parents le distingue d’Émile René, né à Merlebach en 1931.'),
 (960030,None,False,'Anne Marie','MARCHAIS','F',None,None,'','LY65','Compagne de René selon l’avis de Guenviller.'),
 (960031,960013,False,'Martine','PENNEQUIN','F',None,None,'','LY65','Fille de René. Pennequin est le nom employé dans l’avis où elle figure aux côtés de Denis. Son nom de naissance reste à vérifier.'),
 (960032,None,False,'Denis','PENNEQUIN','M',None,None,'','LY65','Denis figure aux côtés de Martine dans l’avis de René.'),
 (960033,None,False,'Guillaume','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960034,None,False,'Xavier','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960035,None,False,'Arnaud','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960036,None,False,'Marie Rose','MOSER','F',None,None,'','LY15 LY16','Épouse d’un Pierre Jean Leydinger le 4 novembre 1949 à Freyming. Le rapprochement avec le garçon né le 1ᵉʳ novembre 1928 reste à vérifier dans le mariage n° 104.'),
 (960037,None,False,'Marcel','LUCAS','M',None,None,'','BR19 BR2','Époux d’une Juliette Breyer le 26 avril 1946 à Merlebach. On cherche la date de naissance de la mariée dans l’acte n° 27.'),
 (960038,None,False,'Émile René','LEYDINGER','M',('16 DEC 1931','Merlebach'),('9 AUG 1982','L’Hôpital'),'','LY7 LY8 LY63 MH10 R1','Frère possible de Lucien. Rien ne dit encore si ses proches l’appelaient René, ni si c’est lui que le journal retrouve en avril 1962.'),
 (960039,93,False,'Marguerite','KLING','F',('27 JAN 1814','Siewiller (Bas-Rhin)'),None,'','SIE13 SIE14 SIE15 SIE11','Son père Nicolas, charpentier, la déclare à dix heures du matin, huit heures après sa naissance. L’acte n° 2 donne le prénom Dorothée et le nom Gosé pour sa mère.')
]
# Identifiant de famille, époux, épouse, date et lieu, références.
unions=[
 (960001,940010,960006,'26 SEP 1927','Schœneck','LY25 MV7 MV13'),
 (960002,960005,960007,'29 JUN 1942',PL,'MV12 MV14'),
 (960003,960002,960012,'25 SEP 1931','Oberdorf-Spachbach','LY55 LY58 MV9 MV19'),
 (960004,960008,960009,'26 JAN 1904','Morsbach','MV17 MV18'),
 (960005,960010,960011,'7 OCT 1919',PL,'MV15 MV16'),
 (960006,960014,960013,'28 APR 1950','Freyming','LY80 LY81'),
 (960007,960017,49,'7 JAN 1886',SW,'MV20 MV21'),
 (960008,96,960021,'12 MAY 1856',F,'MV24 MV29'),
 (960009,960025,940008,'27 SEP 1938','Merlebach','LY68 FI10 FI11'),
 (960010,960026,940006,'2 JUL 1932','Merlebach','LY42 LY43 FI9'),
 (960011,960001,960027,'10 APR 1931','Merlebach','LY13 LY71 FI12 FI13'),
 (960012,960004,960028,'30 OCT 1936','Freyming','LY14 LY64 FI7'),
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
 (920001,960037,'Époux possible','Épouse possible','BR19 BR2'),
 (6,960038,'Frère possible','Frère possible','MH10 LY7 LY63')
]

people.extend(beauraing.people)
unions.extend(beauraing.unions)
relations.extend(beauraing.relations)
