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
 (960001,12,True,'Charles Jacques','LEYDINGER','M',('19 FEB 1906',ST),('6 DEC 1999','Creutzwald'),'','LY20 LY105 MV8 CB2 LY8 MID1 LY13','La table des naissances donne Karl Jakob au 19 février 1906, n° 5. Le fichier des décès porte le 6 décembre 1906, même jour et même mois que le décès en 1999, n° 155. L’acte de naissance permettra de lever cette divergence. Il épouse Emma Houllé le 10 avril 1931 à Merlebach, n° 23.'),
 (960002,12,True,'François Adam','LEYDINGER','M',('24 AUG 1908','Roncourt'),('9 FEB 1994','Haguenau'),'','LY22 MV9 LY55 LY58 LY8 MID1','Franz Adam dans la table de Roncourt, acte n° 15. Le relevé du mariage dans le Bas-Rhin désigne Jean et Marguerite Mohr comme parents. Décès n° 94.'),
 (960003,12,True,'Anne','LEYDINGER','F',('23 MAR 1910',ST),('20 SEP 2003','Saint-Avold'),'','LY20 MV10 CB1 LY8 MID1 EG10 LY1 FI34 FI35','Anna dans la table de Sainte-Marie. Le filtre sur le nom des deux parents fait ressortir un mariage en 1927 pour Anne née en 1910. Probablement celui du 21 septembre à Freyming, n° 62. Décès n° 316 à Saint-Avold.'),
 (960004,12,True,'Louis','LEYDINGER','M',('28 OCT 1911',ST),('4 MAY 1989',FM),'','LY20 MV11 CB1 LY8 MID1 LY14 EG9 LMP13 LMP14','Ludwig dans la table de Sainte-Marie. Le mariage n° 47 de Freyming est l’union probable de ce Louis avec Émilie Kaczmarek. Décès n° 142.'),
 (960005,12,True,'Erich','LEYDINGER','M',('13 JUN 1915',ST),('8 DEC 1944','Environs d’Aix-la-Chapelle, Allemagne'),'Militaire incorporé de force','LY84 DEF3 AE1 CB3 MV12 MV14','Nommé Erick dans la fiche de Mémoire des Hommes, qui précise son grade de soldat. Mort pour la France. Le dossier AC 21 P 226629 est conservé par le Service historique de la Défense. Décès transcrit à Puttelange-aux-Lacs.'),
 (960006,960004,True,'Sophie','PORTA','F',('16 NOV 1904','Morsbach'),('8 FEB 1976',FM),'','LY25 MV13 SPT1','Son nom et le mariage du 26 septembre 1927 figurent dans la marge de la naissance de Johann. Le fichier des décès donne le n° 59.'),
 (960007,960005,True,'Emma','RITCHEN','F',('1 JAN 1923',DP),('21 FEB 1953','Sarreguemines'),'','MV14 MV12','Le relevé cite la table de Puttelange, vue 464, et indique un remariage en 1951 avec Charles Videau.'),
 (960008,None,False,'Pierre','PORTA','M',('13 NOV 1880','Forbach'),('31 MAR 1954','Saint-Avold'),'','MV13 MV17','Père de Sophie selon Mickael Vogt.'),
 (960009,None,False,'Hélène','BARTHEL','F',('14 APR 1884','Morsbach'),None,'','MV13 MV18','Mère de Sophie selon le relevé de Morsbach.'),
 (960010,None,False,'Eugène','RITCHEN','M',('14 OCT 1896',DP),('23 APR 1972','Créhange'),'','MV14 MV15 EG4','Père proposé pour Emma. Le fichier des décès le nomme Eugène dit Pierre. Acte n° 24 de Créhange.'),
 (960011,None,False,'Emma','DRUI','F',('10 JAN 1892',DP),('18 JUN 1967',PL),'','MV14 MV16','La mère et la fille portent toutes deux le prénom Emma.'),
 (960012,None,False,'Mathilde','BOSSENMEYER','F',('10 SEP 1910',K),('12 JAN 1994',K),'','MV19 LY83 LY55 LY58 EG7 LMP18','La presse la cite parmi les médaillées de bronze en 1954. Le mariage est relevé à Oberdorf-Spachbach en 1931. La filiation de Mariette, née deux ans plus tôt, est une hypothèse.'),
 (960013,960003,True,'Mariette','LEYDINGER','F',('8 OCT 1929',K),('27 MAR 2026','Haguenau'),'','LY77 LY78 LY81 LY82 LY8 KAL1','Décès n° 299. Elle grandit en Lorraine dès l’âge de trois ans. Le portrait publié à ses 90 ans est accessible dans le récit. Ses parents sont proposés par un arbre et restent à confirmer.'),
 (960014,None,False,'Alexandre','KALETA','M',('6 FEB 1929',FM),('1 MAY 2001',K),'','LY79 LY80 LY81 EG5','Le mariage de Freyming donne le même numéro 33 pour les deux époux. Décès n° 9 du registre de Kaltenhouse.'),
 (960015,24,False,'Marie','LEIDINGER','F',('3 OCT 1874',SW),None,'','LF1 LY27 MV22','Inscrite sous le prénom Maria, née à quatre heures du matin et déclarée à neuf heures par Peter Leidinger, ouvrier aux forges. Sa mère est Margaretha Schmitt.'),
 (960016,24,False,'Jacques','LEIDINGER','M',('5 NOV 1876',SW),('16 AUG 1963','Moyeuvre-Grande'),'Ouvrier à Moyeuvre-Grande, probablement machiniste chez de Wendel','LF2 LY23 MV23 JFB3 JFB4 LMP15 LMP16','La fiche matricule n° 654 donne le prénom Marie à sa mère Schmitt, alors que le registre de naissance donne Marguerite. Le père déclare la naissance de Jacob, à une heure du matin. Le lieu et la date de son décès figurent en marge. Sa mère vit déjà à Moyeuvre-Grande en 1904.'),
 (960017,None,False,'Jean','HOFFMANN','M',('18 APR 1850','Auersmacher (Sarre)'),None,'Domestique','LF3 LF4 MV20 MV21','Johann Hoffmann habite Stiring-Wendel lorsqu’il y épouse Marguerite Schmitt, veuve de Pierre Leidinger. Le mariage le dit Dienstknecht.'),
 (960018,48,True,'Nicolas','LEIDINGER','M',('15 NOV 1849',F),None,'','MV24 MV26','Né l’année qui suit son frère Pierre.'),
 (960019,48,False,'Élisabeth','LEIDINGER','F',('27 SEP 1851',F),('25 DEC 1913','Beauraing, Belgique'),'','BEX4 BEX5 BEX6 BEX7 BEX12 MV24 MV27 BE1 BEX3','Née à une heure du matin le 27, déclarée le 28 septembre. Sa filiation est inscrite dans le registre de Falck. Le nom de la mère de Victor et Hélène est indexé Lindinger en Belgique. Le mariage est situé le 23 décembre 1873 à Sarreguemines et le décès le 25 décembre 1913 à Beauraing.'),
 (960020,48,False,'Anne','LEIDINGER','F',('5 JAN 1854',F),None,'','LF6 GA2 MV28','Née à huit heures du matin à Falck. Le registre de 1854 donne sa naissance sous le n° 1 et le décès de sa mère sous le n° 3.'),
 (960021,960040,False,'Catherine','DECKER','F',('25 DEC 1818',F),None,'','LF8 LF7 LF10 MV29','Le mariage du 12 mai 1856 nomme Jean Decker et Élisabeth Gaudron comme ses parents. En 1883, l’acte de décès de Pierre Leidinger la nomme comme épouse.'),
 (960022,960008,True,'Catherine','LEIDINGER','F',('1 MAR 1857',F),None,'','MV29 MV30','Première fille du second mariage de Pierre.'),
 (960023,960008,True,'Jean','LEIDINGER','M',('16 OCT 1858',F),None,'','MV29 MV31','Fils attribué à Pierre et Catherine Decker.'),
 (960024,960008,True,'Anne Catherine','LEIDINGER','F',('28 JAN 1862',F),None,'','MV29 MV32','À distinguer de Catherine, née en 1857.'),
 (960025,960086,False,'Léon','MANK','M',('25 JUL 1917','Freyming'),('18 APR 2002','Forbach'),'Boucher à Freyming en 1938','FI11 LY68 LY72 MKP1 MKP4 MKP12 MKP13','Fils de Jacques Mank et de Marie Mercier selon la table des naissances de Freyming. Époux d’Anne Walter en 1938. L’année de naissance figurant dans le relevé correspond à celle du défunt de Forbach, n° 185.'),
 (960026,None,False,'Louis','RINNER','M',None,None,'Mineur en 1932','LY42 LY43 FI9 MKP14','Le 2 juillet 1932, Sophie Walter et Louis Rinner figurent au même n° 33 à Merlebach. L’index renvoie à une Sophie née en 1913.'),
 (960027,None,False,'Emma','HOULLÉ','F',('20 JUL 1908',SW),('16 MAR 2000','Creutzwald'),'Commerçante à Creutzwald','LY13 LY71 FI12 FI13 EG1 LMP17','Elle tient Aux Gourmands au 118 rue de la Gare. Elle épouse Charles Jacques à Merlebach. À Creutzwald, le décès n° 37 porte son nom de naissance, sans accent dans le fichier de l’Insee.'),
 (960028,None,False,'Émilie','KACZMAREK','F',('28 OCT 1912','Brambauer, Allemagne'),('6 JUN 1998',FM),'','LY64 LY14 FI7 EG2 EG3 LMP13 LMP14','L’épouse de Louis et la défunte de Freyming portent le même nom. Brambauer figure dans le relevé de GénéaFrance. L’acte de décès n° 163 permettrait de vérifier le nom du conjoint.'),
 (960029,960012,True,'René Louis','LEYDINGER','M',('5 JUL 1937','Freyming'),('16 FEB 2017','Forbach'),'Correspondant du Républicain Lorrain à Guenviller, attribution probable','LY50 LY62 FI6 FI7 LY65 LY74','L’Insee donne le 16 février, l’avis le 17. L’inhumation est annoncée au cimetière de Guenviller. Le relevé par les deux parents le distingue d’Émile René, né à Merlebach en 1931.'),
 (960030,None,False,'Anne Marie','MARCHAIS','F',None,None,'','LY65','Compagne de René selon l’avis de Guenviller.'),
 (960031,960013,False,'Martine','PENNEQUIN','F',None,None,'','LY65','Fille de René. Pennequin est le nom employé dans l’avis où elle figure aux côtés de Denis. Son nom de naissance reste à vérifier.'),
 (960032,None,False,'Denis','PENNEQUIN','M',None,None,'','LY65','Denis figure aux côtés de Martine dans l’avis de René.'),
 (960033,None,False,'Guillaume','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960034,None,False,'Xavier','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960035,None,False,'Arnaud','','M',None,None,'','LY65','Petit-fils de René. L’avis donne son prénom.'),
 (960036,None,False,'Marie Rose','MOSER','F',None,None,'','LY15 LY16 MOS1 MOS2','Épouse d’un Pierre Jean Leydinger le 4 novembre 1949 à Freyming. Le rapprochement avec le garçon né le 1ᵉʳ novembre 1928 reste à vérifier dans le mariage n° 104. Une Marie-Rose Moser est née le 1ᵉʳ avril 1928 à Freyming et morte à Carling le 2 avril 2008. Il reste à identifier son époux dans l’acte de décès n° 11.'),
 (960037,None,False,'Marcel','LUCAS','M',None,None,'','BR19 BR2','Époux d’une Juliette Breyer le 26 avril 1946 à Merlebach. On cherche la date de naissance de la mariée dans l’acte n° 27.'),
 (960038,6,True,'Émile René','LEYDINGER','M',('16 DEC 1931','Merlebach'),('9 AUG 1982','L’Hôpital'),'','LY7 LMP3 LY8 LY63 MH10 R1','Le journal de janvier 1932 le nomme fils d’Émile Leydinger. La mère n’est pas nommée. Le rattachement au foyer d’Émile et Rose reste probable. Rien ne permet d’identifier le frère photographié en 1962.'),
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
 (920001,960037,'Époux possible','Épouse possible','BR19 BR2'),
]

# Foyers à distinguer autour de Liliane. Le train cite un groupe, sans préciser les filiations.
R='Riedseltz (Bas-Rhin)'
H='Haguenau (Bas-Rhin)'
D='Dieuze'
PB='Petersbach (Bas-Rhin)'
people.extend([
 (960040,14,True,'Eugène Hubert','CROUVOISIER','M',('14 JUN 1905','Juvelize'),('15 AUG 1976',H),'Sergent-chef au 146ᵉ régiment d’infanterie en 1931','CF61 CF60 CJ9 CF4 CF29 CF30 CF31 CF32 CPR1 CPR2 CPR3 CPR4 CPR5 CPR6 CPR7','Eugen Hubert à Juvelize, n° 7. Le prénom Hubert est placé en premier dans l’arbre. De 1931 à 1935, les annonces des naissances d’Odette, André et Liliane Marie Adrienne le situent au 2 bis, rue Gaudrée à Metz. Le prénom Hubert, le grade de sous-officier et l’âge concordent avec la liste du train n° 55. Son décès porte le n° 465.'),
 (960041,960014,False,'Anne Cécile','BERINGER','F',('20 JAN 1906',R),('27 SEP 1996',H),'','CF60 CF61 CF34 CF35 CF32 CF29 CF33','Anna Cäcilia naît à vingt heures. Le lendemain, son père signe la déclaration n° 5. Le mariage n’est pas noté en marge. La table de Riedseltz lui donne le même numéro et la même date qu’à Eugène Hubert Crouvoisier. À Haguenau, son décès porte le n° 606.'),
 (960042,964038,False,'Odette Marie Suzanne','CROUVOISIER','F',('10 NOV 1931','Metz'),('10 OCT 2010','Dauendorf (Bas-Rhin)'),'','CF70 CF4 CF29 CPR1 CPR2 CIN2010','Deux journaux de Metz et la table du 12 novembre donnent Suzanne. Son père, Eugène, est sergent-chef au 146ᵉ régiment d’infanterie. Le fichier des décès écrit Zusane et situe la naissance le 10. Elle a neuf ans et onze jours au passage du train n° 55, comme pourrait l’avoir l’Odette du groupe de Dieuze. Le décès porte le n° 29.'),
 (960043,960015,False,'Aloïs','BERINGER','M',('15 MAY 1869',R),('26 APR 1944',R),'Cultivateur','CF38 CF34 CF37 CF41 CF44 CF45','Né à une heure du matin, déclaré à seize heures par Pierre, lui-même témoin de la naissance précédente. Aloys est dit Ackerer dans la naissance de sa fille en 1906. Le décès est donné par Eva Heimgärtner.'),
 (960044,960018,False,'Thérèse','JUD','F',('7 MAR 1873',R),('6 APR 1953',R),'','CF34 CF37 CF39 CF42 CF44 CF45','Theresia dans son acte de naissance n° 9, Therese dans celui de sa fille Anne. Née à dix heures, déclarée à dix-huit heures. La date de décès vient de la généalogie Heimgärtner.'),
 (960045,None,False,'Pierre','BERINGER','M',('18 DEC 1818',R),None,'Cultivateur','CF38 CF37 CF44','Déjà décédé au mariage de son fils en novembre 1893. À 50 ans, il signe l’acte de naissance de son fils Aloïs et celui du petit Michel Hummel. Sa date de naissance exacte vient du relevé familial.'),
 (960046,960016,True,'Madeleine','HUEBSCH','F',('6 FEB 1826',R),None,'','CF38 CF37 CF44','Le 15 mai 1869, l’acte de naissance d’Aloïs la donne épouse de Pierre Beringer et âgée de 43 ans. Le relevé familial cite également Joseph Martin, mort en 1855.'),
 (960047,None,False,'Jacques Conrad','HUEBSCH','M',('26 NOV 1788',R),None,'','CF37','Père de Madeleine selon le relevé Buckenmeyer. Un lien avec la famille d’Élise Hubsch reste à établir.'),
 (960048,None,False,'Marie Ève','BUCKENMEYER','F',('16 JUN 1795',R),('15 APR 1842',''),'','CF37','Dans la généalogie Buckenmeyer, son mariage avec Jacques Conrad date du 10 juillet 1817.'),
 (960049,7,True,'Roger Joseph','CROUVOISIER','M',('19 AUG 1924','Seltz (Bas-Rhin)'),('11 JUL 1997','Montauban'),'','CF63 L5 CF4','L’acte de naissance n° 21 à Seltz et le décès n° 530 à Montauban concordent sur la date. La table ne nomme pas les parents. Seltz et Riedseltz sont deux communes distinctes.'),
 (960050,7,True,'Marie-Thérèse Élisabeth','CROUVOISIER','F',('5 MAR 1931',D),('19 APR 2008','Cocheren'),'','L3 L4 L5 CF1 CF4 CF20 CPR8','La table des naissances semble porter le n° 12. Le Messin compte quatorze naissances au premier trimestre. Décès n° 10. Les prénoms, le lieu et l’année concordent avec le résultat de la recherche par parents.'),
 (960051,7,True,'François Laurent','CROUVOISIER','M',('17 NOV 1933',D),('19 DEC 1944','Freistroff (Froistroff dans Mémoire des Hommes)'),'','DEF1 CF2 CF6 CF7 CF8 L3 L5 CPR9 CPR10','La table de Dieuze date l’acte du 17 novembre. Le Messin félicite un garde républicain nommé Crouvoisier le 25 novembre et publie les prénoms de François Laurent le 6 décembre. Victime civile à onze ans, dossier AC 21 P 329660 à Caen. La référence n° 12/1953 à Bouzonville correspond au même nom et au même jour de décès. La filiation reste à vérifier. Aucun de ces relevés ne donne le prénom Sylvain.'),
 (960052,7,True,'Denise Antoinette','CROUVOISIER','F',('21 JAN 1935',D),('4 AUG 1999',FM),'','CF2 CF4 L3 L4 L5 CPR11 CIN1999','Le Lorrain publie le nom dans les naissances de janvier. La table de Dieuze donne le 22 janvier pour l’acte. Le fichier des décès situe la naissance la veille. Décès n° 206.'),
 (960053,7,True,'Bernard René','CROUVOISIER','M',('24 FEB 1936',D),('1 MAY 2025','Forbach'),'','CF2 CF4 CF5 L3 L4 L5','Décès n° 233. Les parents ne figurent pas dans l’avis familial.'),
 (960054,7,True,'Roland Alfred','CROUVOISIER','M',('12 JUL 1941',D),('1 JAN 2021','Thionville'),'','CF2 CF4 L3 L4 L5 CPR12','En septembre 1955, le journal de Freyming relate la chute d’un garçon nommé Roland Crouvoisier. L’identification reste à vérifier. La date de juillet 1941 est corrigée dans la table. Le fichier des décès donne le 12. Décès n° 11.'),
 (960055,7,True,'Jean Marie','CROUVOISIER','M',('4 SEP 1946','Creutzwald'),('15 MAY 2002',FM),'','CF3 CF4 L3 L4 L5','Naissance n° 162 à Creutzwald, décès n° 146 à Freyming-Merlebach.'),
 (960056,None,False,'Nicolas','KLING','M',('23 OCT 1741',PB),('3 JUN 1805',PB),'','PET2 PET11','Frère de Johannes dans le décès de 1798. Les dates proposées viennent de Marlyse Kauffmann.'),
 (960057,None,False,'Philippe','KLING','M',('1738',PB),('15 NOV 1811',PB),'Caporal d’artillerie en retraite','PET2 PET12','Frère de Johannes, cité avec Nicolas en 1798. Le grade et les dates sont ceux du relevé généalogique de Petersbach.'),
 (960058,None,False,'Marie Anne Catherine','KLING','F',('24 SEP 1780',PB),('9 JAN 1812',PB),'','PET3 PET4 PET15 PET18','Fille de Johannes Kling, charpentier, et de Madeleine Beitz, tous deux déjà décédés en 1804. Sa parenté avec Jean Nicolas reste à éclaircir.'),
 (960059,None,False,'Jean Nicolas','HARTMANN','M',('12 JUL 1778','Struth (Bas-Rhin)'),('10 SEP 1838',PB),'','PET3 PET4 PET15 PET18','Originaire de Struth. Prénoms identiques à ceux du marié de Siewiller, dont le nom de famille est Kling.')
])
unions.extend([
 (960014,960043,960044,'15 NOV 1893',R,'CF44 CF45 CF34 CF37 CF41 CF42'),
 (960015,960045,960046,None,None,'CF38 CF37'),
 (960016,960047,960048,'10 JUL 1817','','CF37'),
 (960017,960059,960058,'26 SEP 1804',PB,'PET3 PET4 PET15 PET18')
])
relations.extend([
 (960040,960089,'Même convoi possible','Même convoi possible','CF29 CF62'),
 (372,960056,'Frère','Frère','PET2'),
 (372,960057,'Frère','Frère','PET2'),
 (186,960058,'Sœur possible','Frère possible','PET3 PET4 SIE11 PET2')
])

people.extend([
 (960060,None,False,'François','JUD','M',('17 OCT 1832',R),('26 FEB 1912',R),'Employé du chemin de fer','CF39 CF43 CF44','Franz dans la naissance de Thérèse en 1873, natif et habitant de Riedseltz, âgé de 40 ans. Eva Heimgärtner le dit poseur de voies et garde-barrière. Les dates viennent de son arbre.'),
 (960061,None,False,'Thérèse','GRIMM','F',('7 APR 1831',''),None,'','CF39 CF43 CF44','L’acte de sa fille la nomme Theresia et la dit âgée de 42 ans. Le nom de famille peut se lire Grim. La date proposée par l’arbre la placerait à un mois de ses 42 ans.')
])
unions.append((960018,960060,960061,'20 AUG 1857',R,'CF39 CF43'))

# Les Beringer de Riedseltz. Réserver les liens directs à ceux que la source énonce.
SJ='Saint-Jean-de-Bassel'
SB='Strasbourg (Bas-Rhin)'
WI='Wissembourg (Bas-Rhin)'
people.extend([
 (960062,960014,False,'Thérèse','BERINGER','F',('12 AUG 1894',R),('8 APR 1969',R),'','CF49 BER1 CF40 CF41','Theresia est née le 12 août, déclarée le 15. La marge donne son mariage avec Joseph Kopp. La généalogie de Riedseltz propose quatre filles dans son mariage avec Joseph Kopp.'),
 (960063,960014,False,'Odile','BERINGER','F',('9 DEC 1895',R),('14 MAR 1978',SJ),'Religieuse garde-malade','CF50 BER2 CF33 BER13 CF41','La marge de la naissance d’Odilia confirme son décès le 14 mars 1978. Odilia dans l’arbre. Le prénom, la date et le lieu de naissance correspondent à Odile, décédée à Saint-Jean-de-Bassel, acte n° 10.'),
 (960064,960014,False,'Aloïs','BERINGER','M',('12 OCT 1896',R),('4 APR 1914',R),'','CF51 BER3 CF41','Aloys dans l’acte n° 31. Il porte le prénom de son père. Le relevé propose un décès à 17 ans en avril 1914. Les circonstances restent inconnues.'),
 (960065,960014,False,'Marie Françoise','BERINGER','F',('20 SEP 1897',R),('2 FEB 1975',R),'','CF52 BER4 CF41 CF33 BER13','Maria Franziska dans l’acte n° 25. Son décès est inscrit en marge. Le fichier des décès confirme les dates, acte n° 2.'),
 (960066,960014,False,'Joseph','BERINGER','M',('17 SEP 1898',R),('27 APR 1918',R),'Militaire selon le relevé familial','CF53 BER5 CF41','Josef est déclaré le lendemain de sa naissance, le 18 septembre. Il serait mort à 19 ans. Aucun document militaire n’est joint à la fiche.'),
 (960067,960014,False,'Laurent','BERINGER','M',('14 OCT 1899',R),('4 DEC 1978',SB),'Père oblat selon le relevé familial','CF54 BER6 CF41 CF33 BER13 BER15 BER16','L’acte donne Lorenz, né à 19 h 30 et déclaré le 15 octobre. La mention marginale confirme le décès à Strasbourg. Lorent, acte de décès n° 4112. Le répertoire des Oblats donne une autre année pour un Laurent Beringer. Son identité reste à vérifier.'),
 (960068,960014,False,'Théodore','BERINGER','M',('2 MAR 1901',R),('13 MAR 1995',R),'','CF47 BER7 CF41 CF33 BER13 BER21','Né à trois heures du matin, déclaré le jour même. Un ajout donne son mariage à Ingolsheim avec Catherine Bogner en 1933. Décédé à 94 ans, acte n° 2. À distinguer du Théodore Aloyse de 1936.'),
 (960069,960014,False,'Charles','BERINGER','M',('7 APR 1902',R),('28 JAN 1983',R),'Exploitant agricole','CF55 BER8 CF41 CF33 BER13','Karl dans l’acte. Sa marge date le mariage du 14 mai 1934. L’inscription du greffe est de 1935. Les dates du relevé Heimgärtner concordent avec celles du fichier des décès, acte n° 1.'),
 (960070,960014,False,'Marie Monique','BERINGER','F',('2 JUL 1903',R),('9 NOV 1986',SJ),'Religieuse institutrice','CF56 BER9 CF41 CF33 BER13','Maria Monika est née à 18 heures et déclarée le 8 juillet. L’arbre dit Monique institutrice en Lorraine. Le fichier des décès nomme Marie Monique, acte n° 8.'),
 (960071,960014,False,'François Alphonse','BERINGER','M',('13 NOV 1904',R),('31 MAR 1995',WI),'Cultivateur','CF48 BER10 CF41 CF33 BER13','Né à dix-neuf heures. Le 16 novembre, son père déclare Franz Alphons, n° 38. Alphonse dans le relevé familial. Décès n° 68 à Wissembourg.'),
 (960072,960014,False,'Mathilde','BERINGER','F',('19 JUL 1907',R),('30 OCT 1992',H),'','BER11 CF41 CF33 BER13 CF46','Née à cinq heures du matin, fille d’Aloïs Beringer et de Thérèse Jud. Le décès à Haguenau n° 683 concorde avec le registre pour la naissance. L’arbre le situait à Bischwiller.'),
 (960073,960014,False,'Eugène','BERINGER','M',('14 FEB 1910',R),('17 NOV 1993',SB),'','CF57 BER12 CF41 CF33 BER13','Eugen dans l’acte n° 5. La date de naissance et le lieu de décès du relevé se retrouvent dans le fichier des décès. L’arbre signale une fille sans la nommer ici.'),
 (960074,None,False,'Aloyse','MULLER','M',None,None,'','CF46','Son mariage du 5 février 1937 apparaît en marge de la naissance de Mathilde. La graphie Mueller reste possible.'),
 (960075,960023,False,'André Joseph','KOPP','M',('21 AUG 1895',R),('7 NOV 1949',R),'Cultivateur selon le relevé familial','CF58 CF49 BER1 BER23','Andreas Josef à la naissance. La marge donne le mariage avec Thérèse Beringer et le décès du 7 novembre 1949. Le greffe inscrit le décès le 11 octobre 1950.'),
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
 (960084,None,False,'André','KOPP','M',None,None,'Cultivateur','CF58 BER23','Andreas dans la déclaration de naissance de son fils en août 1895.'),
 (960085,None,False,'Élisabeth','HÜBSCH','F',None,None,'','CF58 BER23','Mère d’André Joseph Kopp. Sa parenté éventuelle avec Madeleine Hübsch reste à établir.'),
 (960086,None,False,'Joseph Théodore','KOPP','M',None,None,'Cultivateur','CF59 BER24','Josef Theodor dans la déclaration de naissance de sa fille en mars 1910.'),
 (960087,None,False,'Catherine','KLEIN','F',None,None,'','CF59 BER24','Katharina dans l’acte de naissance de Maria Katharina en 1910.')
])
unions.extend([
 (960023,960084,960085,None,None,'CF58'),
 (960024,960086,960087,None,None,'CF59')
])
people.extend([
 (960088,187,True,'Jean Nicolas','GOSSÉ','M',('8 NOV 1779','Siewiller (Bas-Rhin)'),('19 JAN 1844','Siewiller (Bas-Rhin)'),'Journalier','SIE21 SIE20 SIE11 EP960088','Né à six heures du matin, baptisé le même jour. Le registre nomme Jean Gossé et Anne Élisabeth Bircker. La comparaison avec le baptême d’Anne Dorothée en 1783 suggère un frère aîné.'),
 (960089,None,False,'Monique Marie Thérèse','CROUVOISIER','F',None,None,'','CF62 CF29 CF60 CF61','La table de Riedseltz renvoie à l’acte n° 4 du 28 mars 1930. La fillette prénommée Monique dans le train n° 55 avait dix ans. Son identité et ses liens avec les six autres voyageurs restent à établir.')
])
unions.append((960025,960040,960041,'4 MAY 1929',R,'CF60 CF61'))
people.extend([
 (965077,14,True,'Eugène','CROUVOISIER','M',('17 OCT 1911','Juvelize'),('10 AUG 1995','Metz'),'','CJ9 DEF2 CF4 CIN1995 L3 L4','Naissance n° 7. Le dossier GR 16 P 151738 à Vincennes, classé sous les Forces françaises de l’intérieur, donne le 17 octobre 1911 à Juvelize. Le sergent-chef Eugène Hubert né en 1905 est un autre homme. Décès n° 1289. Le lien avec Joseph reste à confirmer.'),
 (965078,14,True,'Adèle','CROUVOISIER','F',('23 FEB 1917','Juvelize'),None,'','CJ10 L3 L4','La table porte son nom sous le n° 1. Sa place dans la fratrie de Joseph vient des arbres et reste à vérifier dans l’acte.'),
 (965079,None,False,'Adrien','HUMBERT','M',None,None,'','CJ4 CJ8','Mariage avec Marie Germaine Crouvoisier à Juvelize le 19 juin 1920, acte n° 1. Le 25 août 1922 correspond à l’ajout de la mention.'),
 (965080,None,False,'Suzanne Marie','ADAM','F',None,None,'','CJ5 CPR15','Domiciliée à Nancy, rue du Grand-Verger, lors de la publication des bans à Metz le 20 janvier 1925. Le mariage est inscrit en marge de la naissance de son époux Alphonse Edmond.'),
 (960132,964038,False,'André Gérard Hubert Charles','CROUVOISIER','M',None,None,'','CF69 CF29 CPR3 CPR4 CPR5','La table de Metz mentionne le 14 août 1933, n° 1550. Trois journaux de Metz donnent son père, le sergent-chef Eugène Crouvoisier, domicilié rue Gaudrée. L’âge correspond au garçon de sept ans inscrit dans le train n° 55.'),
 (960133,964038,False,'Liliane Marie Adrienne','CROUVOISIER','F',None,None,'','CF69 CF29 L9 CPR6 CPR7','La table de Metz donne le 23 mars 1935, n° 582. Son père est nommé Eugène Hubert dans deux journaux de Metz. Elle serait âgée de cinq ans le 21 novembre 1940. Les prénoms la distinguent de Liliane Marguerite, épouse de Lucien Leydinger.'),
 (960134,None,False,'Bernadette Marie-Thérèse','CROUVOISIER','F',None,None,'','CF2 CF29','Inscription du 6 octobre 1939 à Dieuze. Le prénom, la commune et l’âge concordent avec la plus jeune des sept personnes citées ensemble dans le train n° 55.')
])
relations.append((960040,960134,'Même convoi possible','Même convoi possible','CF2 CF29'))
# Les annonces de Metz donnent le père. La filiation maternelle reste à établir.
unions.extend([
 (964039,965079,900101,'19 JUN 1920','Juvelize','CJ4 CJ8'),
 (964040,900102,965080,'14 FEB 1925','Nancy','CJ5 CPR15')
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
 (960241,10,True,'Chrétien','BREYER','M',('14 APR 1905','Vaudreching'),None,'','BRV1 BRV2 BRV3 BR43 BR41 BR31 BRAD1 FI31 FI24 FI25 BRR14 BRR18','La naissance de Christian Breyer figure au n° 5 de la table de Wallerchen. Le nom de la mère et l’année des deux relevés de mariage concordent. Les mariages de Freyming le relient à Marie Catherine Knoepfly en 1927 puis à Anne Marie Adt en 1936. Son rattachement à la fratrie de Guillaume reste probable.'),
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
 (960280,None,False,'Anne Marie','ADT','F',None,None,'','BR31 BRAD1 BRR14 BRR18','Mariage n° 29 avec Chrétien Breyer le 15 juin 1936 à Freyming. Sa parenté avec Joséphine Marie Adt, épouse de Jean Kupper, reste inconnue.'),
 (960281,964006,True,'Zina','CAVALLINI','F',('4 NOV 1915','Modène, Italie'),('29 MAR 2004','Moyeuvre-Grande'),'','BR31 BRR3 BRR10 BRR11 BRR15 BRR27 BREI2004 CAV1 CAV2 CAV3 CAV16','Le journal la nomme Zina lors de l’annonce de son mariage avec Paul puis Dina lors de la sérénade. La table donne Zina. Le mariage ressort avec les prénoms Egisto et Marie pour les parents. La naissance en Italie en 1915 concorde avec le décès n° 66. Les dates précises et la filiation restent à confirmer par l’acte de mariage.'),
 (960282,None,False,'Elfriede Hildegarde','SCHMITT','F',None,('26 FEB 1938','Freyming'),'','BR31 BRR4 BRR12 BRR16 BRE5 BRR7','Première épouse de Philippe Breyer. Son décès n° 14 est inscrit sous Schmitt et sous Breyer.'),
 (960283,None,False,'Alphonsine Françoise','MARTINE','F',('8 MAR 1920','Petite-Rosselle'),('16 NOV 2011','Grostenquin'),'','BR31 BRR5 BRR13 BRR17 BREI2011 BRR25 BRR26','De Béning au mariage de 1938 avec Philippe. La famille la nomme Françoise Breyer née Martiné dans son faire-part de 2011. La messe était annoncée pour le 19 novembre à Hombourg-Haut, suivie de l’inhumation au cimetière de la Cité des Chênes.'),
 (960284,960072,True,'Mathilde','RAUSCHENBERGER','F',('27 APR 1929','Freyming'),('29 JUN 2015','Saint-Avold'),'','BRR20 BRR21 BREI2015 BRR28 BRR9 BR41 BR42 BRR32','Naissance n° 87 et décès n° 320. Son faire-part du 30 juin 2015 la nomme Mathilde Schwarz née Rauschenberger. Elle pourrait être l’un des deux enfants que le journal mentionne à la mort d’Aloyse.'),
 (960285,960072,True,'Paul','RAUSCHENBERGER','M',('3 JAN 1931','Freyming'),('4 APR 2003',FM),'','BRR20 BRR21 BREI2003 BRR29 BRR9 BR41 BR42','Naissance n° 3 et décès n° 102. Le même patronyme et la même commune de naissance que Mathilde orientent vers les enfants d’Aloyse et Catherine.'),
 (960286,None,False,'Jacques','SCHNEIDER','M',('1911',''),None,'Mineur à Merlebach','BR31 BRR4 BRR19 BRR22 BRR23 BRR24 BRR30 BRR31','Il pourrait s’agir de Jakob Schneider, né le 17 novembre 1911 à Merlebach, n° 174. Il épouse une Catherine Breyer à Freyming le 2 septembre 1935, n° 37. Le relevé du mariage avec le nom d’Aloyse Rauschenberger suggère que la mariée est sa veuve.'),
])
unions.extend([
 (964002,960241,960280,'15 JUN 1936','Freyming','BR31 BRAD1 BRR14 BRR18'),
 (964003,940004,960281,'29 DEC 1934','Freyming','BR31 BRR3 BRR10 BRR11 BRR15'),
 (964004,940005,960282,'8 FEB 1936','Freyming','BR31 BRR4 BRR12 BRR16'),
 (964005,940005,960283,'23 SEP 1938','Freyming','BR31 BRR5 BRR13 BRR17'),
])
relations.append((940003,960286,'Époux possible','Épouse possible','BR31 BRR4 BRR19 BRR22 BRR23 BRR24'))
# La fille probable de Philippe et d’Elfriede et la famille de Zina, épouse de Paul.
people.extend([
 (960287,964004,True,'Marie Anne','BREYER','F',('28 JAN 1938','Freyming'),('1 MAY 2012','Metz'),'','BRX3 BRX4 BRX5 BRX6 BRX7 BRR4 BRE5 BRR7','Marianne Wucher née Breyer dans le faire-part du 3 mai 2012. Le fichier des décès confirme l’âge, la date et la commune du décès n° 961. L’arbre de Philippe Breyer la rattache vraisemblablement à Philippe et Elfriede Hildegarde Schmitt.'),
 (960288,None,False,'Egisto','CAVALLINI','M',('1880',''),None,'','CAV1 CAV2 CAV3 CAV9 CAV15 CAV16 CAV18 CAV19 CAV20','Père probable de Zina. Son prénom revient pour trois mariages à Freyming. Les arbres de Caroline Maury et Perotin – Allbach donnent 1880 pour sa naissance. L’identité de la mère reste à établir.'),
 (960289,964006,True,'Alba Marie','CAVALLINI','F',('20 MAR 1911','Modène, Italie'),('3 OCT 2000','Biot'),'','CAV3 CAV4 CAV5 CAV6 CAV8 CAV15 CAV18 BRR27','Le mariage n° 9 est inscrit deux fois sur la même page, pour Charles et Alba Marie. Le décès à Biot porte le n° 43. Le prénom du père et sa naissance à Modène suggèrent une sœur de Zina.'),
 (960290,964006,True,'Charles Otello Mario','CAVALLINI','M',('1908','Italie'),None,'','CAV3 CAV7 CAV9 BRR3 CAV13 CAV19','Carlo dans l’arbre Perotin – Allbach. La table de Freyming inscrit son mariage au n° 18 le 29 mars 1933, juste au-dessus de celui de Zina. Egisto est le père probable des deux.'),
 (960291,None,False,'Charles Ferruccio','CARLI','M',('1902','Italie'),None,'','CAV5 CAV8 CAV15','Époux d’Alba Marie Cavallini. Le relevé emploie Ferruccio et l’arbre de Caroline Maury Ferrucio.'),
 (960292,964006,True,'Angeline','CAVALLINI','F',('26 AUG 1918','Modène, Italie'),('2 JUN 2015','Vence'),'','CAV3 CAV12 CAV14 BRR27','L’année de naissance et le décès dans les Alpes-Maritimes concordent avec l’arbre de Caroline Maury. Le décès n° 95 situe sa naissance à Modène. Sa parenté avec Alba Marie et Zina reste à vérifier.'),
 (960293,964006,True,'Albert','CAVALLINI','M',('1921','Italie'),None,'','CAV3','Dans l’arbre de Caroline Maury, la recherche avec Egisto pour prénom du père retrouve Albert, né en Italie en 1921 et mort en Meurthe-et-Moselle. La filiation demande confirmation.'),
 (960294,964008,True,'Iris Jeanne Marie','CAVALLINI','F',('5 DEC 1934','Freyming'),('13 JAN 2005','Vence'),'','CAV10 CAV11 CAV13 BRR27 CAV7','Naissance n° 177 et décès n° 9. On retrouve Iris dans l’arbre Perotin – Allbach en cherchant les enfants de Carlo Otello Mario Cavallini. Ce lien avec Charles reste à vérifier dans l’acte.')
])
unions.extend([
 (964006,960288,None,None,None,'CAV1 CAV2 CAV3 CAV6 CAV7 CAV14 CAV15 CAV16'),
 (964007,960291,960289,'4 FEB 1929','Freyming','CAV5 CAV8 CAV15'),
 (964008,960290,None,None,None,'CAV7 CAV10 CAV11 CAV13')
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
 (965039,335,False,'Anna Catharina','TRAUT','F',('BEF 1700',''),('BEF 27 MAR 1761',''),'','THAL522 THAL523 THAL132','À Neipel, le couple Naumann et Traut emprunte trente thalers à Michael Groß le 27 novembre 1732. Son nom est aussi écrit Traud.'),
 (965040,335,False,'Maria','TRAUT','F',('ABT 1700',''),('13 DEC 1772','Neipel (Sarre)'),'','THAL522 LIMB371','Le livre cite Maria et Johann Peter Thies. L’index de Limbach donne à une Anna Maria Traut mariée à un Johann Peter Thies une naissance vers 1689. L’année reste incertaine.'),
 (965041,None,False,'Michael','GROß','M',('ABT 1680',''),('BEF 1763','Lindscheid (Sarre)'),'Cultivateur','THAL131 THAL132 THAL522','Le 25 juin 1743, il reçoit 48 thalers pour sa part du moulin des Traut à Neipel. Le 6 mai 1763, le notariat de Schaumburg le dit déjà décédé.'),
 (965042,None,False,'Bernhard','HÜBSCHER','M',('ABT 1690',''),None,'Cultivateur','THAL523 THAL132','Gendre de Johann Traut. En 1730, il cède à Michael Groß et Gertrud Traut la jouissance de biens à Lindscheid en garantie d’une dette.'),
 (965043,None,False,'Nikolaus','DRESCH','M',('ABT 1690',''),None,'Cultivateur','THAL522 THAL132 THAL97','Également noté Tresch. Le 25 mai 1729, il achète une ferme de Lindscheid à son beau-frère Michael Groß pour quarante thalers.'),
 (965044,None,False,'Nikolaus','NAUMANN','M',None,None,'','THAL523 THAL132 LIMB371','Beau-frère de Michael Groß, cité à Neipel au partage de 1728. L’index de Limbach place son mariage avant 1706.'),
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
 (964024,965044,965039,'BEF 1706','','THAL522 THAL523 THAL132 LIMB371'),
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

import siewiller
people.extend(siewiller.people)
unions.extend(siewiller.unions)
relations.extend(siewiller.relations)

people.extend(beauraing.people)
unions.extend(beauraing.unions)
relations.extend(beauraing.relations)

# Les annonces de naissance donnent un père, mais laissent la mère à vérifier.
people.extend([
 (960255,6,True,'Hildegarde Émilie','LEYDINGER','F',('27 OCT 1937','Merlebach'),None,'','LY3 LMP5','Le journal écrit Hildegard Emilie et la dit fille du mineur Émile Leydinger. La mère reste à vérifier. Son nom d’épouse est inconnu.'),
 (960256,11,True,'Jean','KUPPER','M',('26 OCT 1908','Merlebach'),('25 OCT 1995',FM),'Employé de bureau en 1934','BMP18 BMP15 BMP20 BMP17 BMP14 BMP9 BMP10 LY14 KPF1 KPF2 KPF3','Johann à la naissance, n° 129. Époux de Joséphine Marie Adt. Le relevé du mariage retrouvé par le nom des deux parents fait de Jean le second fils probable de Nicolas Kupper et Anne Pfeiffer.'),
 (960257,None,False,'Joséphine Marie','ADT','F',('1906','Allemagne'),None,'Employée de maison à Merlebach','BMP14 BMP17 LY14 KPF1 KPF4','Épouse de Jean Kupper. L’année et le pays de naissance proviennent du relevé de mariage.'),
 (960258,None,False,'Robert','KUPPER','M',('16 JUL 1936','Freyming'),('2 DEC 2007','Fréjus'),'','BMP19 BMP1 BMP16','Fils d’un Jean Kupper selon la chronique des naissances de juillet 1936. La mère n’est pas donnée.'),
])
relations.extend([
 (960256,960258,'Fils possible','Père possible','BMP19 BMP1 BMP15'),
])

# Témoignage familial. Les noms d’usage sont indexés en plus des noms de naissance.
married_names={960242:'BREYER',960287:'WUCHER',960283:'BREYER',960284:'SCHWARZ',960260:'BROS',960261:'BON',960268:'LEYDINGER'}
people.extend([
 (960259,3,False,'Emmanuel','LEYDINGER','M',None,None,'','FAM2 FAM3 FAM5 LY4 LV1','Frère de Chantal, Patrick, Christiane et Murielle. Avec Carine Reif, son épouse, il a deux enfants, Jonathan et Laura.'),
 (960260,3,False,'Christiane','LEYDINGER','F',None,None,'','FAM2 FAM3 LY4 LV1','Christiane Bros, née Leydinger, est la sœur de Chantal, Patrick, Emmanuel et Murielle. Elle et André ont trois enfants, Céline, Marc et Luc.'),
 (960261,3,False,'Murielle','LEYDINGER','F',None,None,'','FAM2 FAM3 LY4 LV1','Murielle Bon, née Leydinger, est la sœur de Chantal, Patrick, Emmanuel et Christiane. Elle et Bernard ont une fille, Hélène.'),
])

# Trois foyers et six cousins de Nicolas. Les mariages ne sont pas datés.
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
 (960301,271,False,'Agnès','METZINGER','F',('1685',''),('1748', ''),'','MZ2 MZ1','Aînée des treize enfants. Elle épouse le sculpteur Nicolas Melling.'),
 (960302,271,False,'François Caspar','METZINGER','M',('1687',''),('1749', ''),'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960303,271,False,'Jean','METZINGER','M',('1689',''),('1746', ''),'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960304,271,False,'Jean Pierre','METZINGER','M',('1693',''),('1754', ''),'','MZ2 MZ1','Probablement le frère nommé Pierre qui reçoit la moitié de la maison en 1721.'),
 (960305,271,False,'Jean Nicolas','METZINGER','M',('1696',''),('1762', ''),'','MZ2 MZ1','Enfant de François Metzinger et de Marie Madeleine Gout selon l’arbre de Philippe Pillet.'),
 (960306,271,False,'Valentin','METZINGER','M',('19 APR 1699','Saint-Avold'),('MAR 1759', 'Ljubljana, Slovénie'),'Peintre','MZ2 MZ1 MZ4 MZ5','Peintre baroque établi à Ljubljana, où son nom apparaît en 1727. Mort le 12 ou le 22 mars 1759 selon les auteurs. Il n’a pas eu d’enfant.'),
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

# L’ajout marginal dans la table de Freyming nomme les deux parents de Léon Mank.
people.extend([
 (960273,None,False,'Jacques','MANK','M',None,('14 NOV 1948','Freyming'),'','MKP1 MKP2 MKP3 MKP5 MKP6','Jakob au mariage. Le faire-part indique 64 ans et associe les familles Mank et Walter aux obsèques du 17 novembre.'),
 (960274,None,False,'Marie','MERCIER','F',None,None,'','MKP1 MKP2 MKP3 MKP7','Maria lors de son mariage avec Jakob Mank en 1910. Décorée de la médaille de bronze de la Famille française en 1950.'),
])
unions.extend([
 (960085,960256,960257,'19 APR 1934','Freyming','LY14 KPF1 KPF3 KPF4 BMP17 BMP14'),
 (960086,960273,960274,'5 APR 1910','Freyming','MKP2 MKP3 MKP1'),
])

# Les critères de l’index orientent vers une fille de Georges Walter et Anne Wussler.
people.extend([
 (960275,13,True,'Louise','WALTER','F',('1905','Allemagne'),None,'','FLP1 FLP2 FLP4 FLP12 FLP17 FLP18 WUS11 WUS12 WUS13 WUS16 WUS2 BHU11 BHU2 BHU3 BHU4','Sœur aînée possible de Rose. Louise épouse Jacques Pierre Flaus à Forbach le 14 mai 1928. Les relevés orientent vers Berghaupten pour sa naissance et le secteur de Forbach pour un décès en 1956. Les filiations restent à vérifier dans les actes.'),
 (960276,None,False,'Jacques Pierre','FLAUS','M',('9 JUL 1904','Forbach'),('8 DEC 1972','Forbach'),'','FLP1 FLP2 FLP3 FLP4 FLP5 FLP11 FLP14 FLI1972 FLP9','Jakob Peter Flauss dans la table des naissances, n° 162. Le mariage avec Louise Walter est inscrit sous Flaus le 14 mai 1928. Le journal de 1937 désigne Jacques Flaus comme le père de Jacqueline Odile. Le fichier des décès ne retient que le prénom Jacques, acte n° 470.'),
 (960279,964001,True,'Emma Louise Marie','FLAUS','F',('24 SEP 1926','Metz'),('19 JUL 1973','Forbach'),'','EMF1 EMF2 EMF4 EMF5 FLI1973 FLP11 FLP1 FLP2','Inscrite à Metz sous Walter et Flaus deux ans avant le mariage de Louise et de Jacques Pierre. Le n° 1788 se lit à la lettre W et 788 à la lettre F. Le fichier des décès confirme la date et le lieu de naissance, décès n° 301 à Forbach. Sa filiation reste à vérifier.'),
 (960277,964001,True,'Robert Jacques','FLAUS','M',('29 JUL 1933','Forbach'),('27 MAR 1935','Forbach'),'','FLP6 FLP7 FLP8 FLP10 FLP15','Le décès n° 57 figure aussi dans le journal sous la graphie Flauss. La presse lui donne dix-huit mois, les tables presque vingt. Les noms de Jacques Pierre Flaus et Louise Walter permettent de retrouver son décès dans les relevés.'),
 (960278,964001,True,'Jacqueline Odile','FLAUS','F',('8 JUN 1937','Forbach'),('5 SEP 2018','Forbach'),'','FLP6 FLP9 FLP11 FLP10 FLP16 FLI2018','Le journal de juillet 1937 indique le prénom de son père, Jacques. Naissance n° 90 et décès n° 402 à Forbach. Le nom de Louise Walter pour sa mère reste à vérifier dans l’acte.'),
])
unions.append((964001,960276,960275,'14 MAY 1928','Forbach','FLP1 FLP2 FLP4 FLP5'))

# Fratries de Sarrelouis selon les fiches de Philippe Pillet.
people.extend([
 (960320, 33, False, 'Jacques', 'MICHEL', 'M', ('27 MAR 1791', 'Sarrelouis (Saarlouis)'), ('22 JUN 1857', 'Rosselange'), 'Forgeron', 'SAL29 SAL21', 'Frère de Suzanne Michel. Il se marie à Thionville en 1810 et s’établit à Rosselange. Il a vingt-deux ans à la mort de ses parents.'),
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
 (960361, 16, False, 'Gertrude', 'PIEPER', 'F', ('19 JUN 1830', 'Sarrelouis (Saarlouis)'), ('1 FEB 1903', 'Rosselange'), '', 'SAL28', 'Sœur de Guillaume Pieper et tante d’Auguste. À dix-sept ans, elle épouse son cousin germain Jacques Charles Michel.'),
 (960362, None, False, 'Charlotte Louise Nicole', 'GOUSSIER', 'F', ('3 JAN 1786', 'Valognes'), ('5 MAY 1860', 'Rosselange'), '', 'SAL31 SAL29', 'Fille de Pierre Marie Goussier, officier au régiment de la Reine, selon Philippe Pillet.'),
 (960363, 960087, False, 'Christophe', 'MICHEL', 'M', ('1819', ''), ('1849', ''), '', 'SAL29', ''),
 (960364, 960087, False, 'Jacques Charles', 'MICHEL', 'M', ('24 JUL 1821', 'Rosselange'), ('13 APR 1890', 'Rosselange'), 'Ouvrier aux forges', 'SAL30 SAL28', 'Neveu de Suzanne Michel. Il épouse à Sarrelouis sa cousine germaine Gertrude Pieper.'),
 (960365, 960087, False, 'Félix', 'MICHEL', 'M', ('1824', ''), None, '', 'SAL29', ''),
 (960366, 960087, False, 'Nicolas Joseph', 'MICHEL', 'M', None, ('1827', ''), '', 'SAL29', ''),
 (960367, 960087, False, 'Marie', 'MICHEL', 'F', None, ('1841', ''), '', 'SAL29', ''),
 (960368, 960088, False, 'Félix Auguste', 'MICHEL', 'M', ('26 DEC 1848', 'Rosselange'), ('17 JAN 1919', 'Rombas'), 'Forgeron', 'SAL32 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960369, 960088, False, 'Catherine Félicie', 'MICHEL', 'F', ('2 AUG 1851', 'Rosselange'), ('11 DEC 1890', 'Rosselange'), '', 'SAL35 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960370, 960088, False, 'Caroline Louise', 'MICHEL', 'F', ('19 NOV 1853', 'Rosselange'), ('16 NOV 1919', 'Rosselange'), '', 'SAL36 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960371, 960088, False, 'Hyacinthe', 'MICHEL', 'M', ('1855', ''), ('1861', ''), '', 'SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960372, 960088, False, 'Louis Charles', 'MICHEL', 'M', ('29 NOV 1857', 'Rosselange'), ('22 NOV 1915', 'Rosselange'), '', 'SAL37 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960373, 960088, False, 'Appoline', 'MICHEL', 'F', ('26 JAN 1860', 'Rosselange'), ('26 MAY 1940', 'Dieuze'), '', 'SAL33 SAL28', 'Elle porte le prénom de son arrière-grand-mère Apolline Kreutzer, morte à Sarrelouis en 1813.'),
 (960374, 960088, False, 'Joseph Hyacinthe', 'MICHEL', 'M', ('19 SEP 1862', 'Rosselange'), ('19 MAY 1937', 'Rosselange'), '', 'SAL38 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960375, 960088, False, 'François Charles', 'MICHEL', 'M', ('13 JAN 1865', 'Rosselange'), ('5 AUG 1920', 'Rosselange'), '', 'SAL39 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960376, 960088, False, 'Charles Louis', 'MICHEL', 'M', ('1869', ''), ('1875', ''), '', 'SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960377, 960088, False, 'Marie Caroline', 'MICHEL', 'F', ('12 SEP 1872', 'Rosselange'), None, '', 'SAL40 SAL28', 'Enfant de Jacques Charles Michel et de Gertrude Pieper selon Philippe Pillet.'),
 (960378, None, False, 'François', 'MANGENOT', 'M', ('1858', ''), ('1918', ''), '', 'SAL33 SAL34', ''),
 (960379, 960089, False, 'Ernest Constant', 'MANGENOT', 'M', ('1886', ''), ('1964', ''), '', 'SAL33', ''),
 (960380, 960089, False, 'François', 'MANGENOT', 'M', ('1888', ''), None, '', 'SAL33', ''),
 (960381, 960089, False, 'Ernestine Marie Louise', 'MANGENOT', 'F', ('1890', ''), ('1971', ''), '', 'SAL33', ''),
 (960382, 960089, False, 'Félix', 'MANGENOT', 'M', ('30 MAY 1895', 'Rosselange'), ('18 APR 1918', 'Ath, Belgique'), '', 'SAL34', 'Soldat de l’armée allemande, au dépôt de recrues de la 81e division d’infanterie. Il meurt à l’hôpital 668 d’Ath, à vingt-deux ans.'),
])
unions.extend([
 (960087,960320,960362,'7 MAY 1810','Thionville','SAL29 SAL31'),
 (960088,960364,960361,'8 APR 1848','Sarrelouis (Saarlouis)','SAL28 SAL30'),
 (960089,960378,960373,'14 SEP 1885','Rosselange','SAL33'),
])

# Falck, les Nessler, les Gaudron et les Engler.
people.extend([
 (960383, 96, False, 'Élisabeth', 'LEIDINGER', 'F', ('6 DEC 1817', 'Falck'), ('14 MAR 1832', 'Falck'), '', 'TE12 FK9 FK10 FK11', 'Reconnue par Pierre Kieffer ou Leydinger, puis au mariage de ses parents en 1818. Elle meurt à cinq heures, à 14 ans et 3 mois.'),
 (960384, 97, False, 'Catherine', 'GAUDRON', 'F', ('9 MAR 1802', 'Falck'), None, '', 'FK14 FK2', 'Née à trois heures du matin. Née le 18 ventôse an X, sept ans avant le mariage de ses parents.'),
 (960385, 97, False, 'Louise Élisabeth', 'GAUDRON', 'F', ('10 AUG 1807', 'Falck'), None, '', 'FK2', 'Née deux ans avant le mariage de ses parents.'),
 (960386, 193, False, 'Henry', 'NESSLER', 'M', ('ABT 1782', ''), ('16 FEB 1818', 'Falck'), 'Tisserand', 'FK8 FK9 FK6 FK7', 'Il déclare la mort de son père en 1807, puis celle de sa mère en 1810. Il meurt à 36 ans, dix jours avant le mariage de sa sœur Élisabeth. Son futur beau-frère Pierre Leydinger déclare le décès.'),
 (960387, 195, False, 'Catherine', 'ENGLER', 'F', ('27 FEB 1783', 'Falck'), None, '', 'FK3', 'Elle a 18 ans à la mort de ses deux parents.'),
 (960388, None, False, 'Jean', 'SCHLITTER', 'M', None, None, 'Ancien soldat du 85e régiment d’infanterie de ligne', 'FK3', ''),
 (960389, 387, False, 'Jean', 'GAUDRON', 'M', None, None, '', 'FK6 FK7', 'Il déclare la mort de son beau-frère en 1807, puis celle de sa sœur Catherine en 1810.'),
])
people.extend([
 (960390, 391, False, 'Angélique', 'ZIMMER', 'F', ('30 JUL 1745', 'Falck'), None, '', 'FK22 FK19', 'Anne Angélique au baptême. À 32 ans, elle est la marraine de sa nièce Angélique Engler, qui porte son prénom.'),
 (960391, 391, False, 'François', 'ZIMMER', 'M', ('ABT 1752', ''), None, 'Cordonnier', 'FK13 FK1 FK2', 'Il déclare la mort de sa sœur et de son beau-frère en 1801. En 1809, à 57 ans, il assiste au mariage de sa nièce Angélique.'),
 (960392, 389, False, 'Étienne', 'BORR', 'M', None, None, '', 'FK18', 'Parrain d’Étienne Gaudron en 1777. Encore mineur, il vit à Hargarten-aux-Mines.'),
 (960393, 388, False, 'Barbe', 'GAUDRON', 'F', None, None, '', 'FK18', 'Marraine d’Étienne en 1777. Elle signe en capitales BARBARA CAUDIRON.'),
 (960394, 390, False, 'Jean', 'ENGLER', 'M', None, None, 'Tisserand', 'FK17 FK18', 'Il signe comme témoin au mariage de son frère André en 1777.'),
])
unions.append((960090,960388,960387,'5 FEB 1810','Falck','FK3'))
