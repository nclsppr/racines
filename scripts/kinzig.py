"""Les foyers des deux pistes badoises de Rose. Aucun numéro Sosa n’est attribué ici.

Les familles ont leurs propres preuves. Les identifications de Georg, d’Anna et de
ses éventuelles sœurs sont des rapprochements à vérifier. Les actes de Bade et les hypothèses tirées des relevés et arbres
distinguent les générations à confirmer. Les associations vers 26 et 27 restent conditionnelles.
"""
B = 'Berghaupten, Bade, Allemagne'
G = 'Gengenbach, Bade, Allemagne'
H = 'Haigerach, Bade, Allemagne'
M = 'Mittelbach, Bade, Allemagne'
N = 'Nordrach, Bade, Allemagne'
O = 'Ohlsbach, Bade, Allemagne'
R = 'Reichenbach, Bade, Allemagne'
S = 'Schwärzenbach, Bade, Allemagne'

# Conserver les deux actes des homonymes même lorsque leurs prénoms coïncident.
# Les deux premiers champs d’une fiche désignent la personne et la famille des parents.
people = [
    (969300,969302,False,'Theresia','SPÄTH','F',('6 AUG 1841',H),None,'','BWJ4 BGW2 BGW3 VWL1 RWG7 BGW1 BWJ3','Née huit jours avant la sœur de son mari, qui porte elle aussi le prénom Theresia. Le mariage à Berghaupten reprend sa date de naissance à Haigerach.'),
    (969301,969300,False,'Theresia','WALTER','F',('20 JUL 1859',B),None,'','VWL1 GWB14 BGW2 VWL5','Le 21 juillet à trois heures de l’après-midi, sa tante Franziska Späth et le mari de celle-ci, Georg Walter, la tiennent sur les fonts.'),
    (969302,969300,False,'Franziska','WALTER','F',('8 JUL 1863',B),('6 MAR 1956',G),'Cultivatrice','RWG7 RWG8 VWL3 VOG0 VOG1 VOG8 VOG9 VOG10 VOG11 VOG14 VWL10','À 89 ans, elle grimpe encore dans les arbres pour cueillir les cerises. L’été suivant, la presse raconte comment elle tient la ferme avec sa belle-fille Marie. La marge de son baptême renvoie au décès n° 18 de Gengenbach.'),
    (969303,969300,False,'Georg','WALTER','M',('27 APR 1869',B),None,'','BGW1 BGW2 RWG1 RWG2 RWG3 BLB16 BLB1 WUS2','Baptisé le 29 avril. Son parrain est un cultivateur du village du même nom. Le décès n° 18 de 1869 concerne Franz, âgé de 76 ans. Le lien avec le mineur de Merlebach, père présumé de Rose, reste à établir.'),
    (969304,969300,True,'Seraphine','WALTER','F',('10 MAR 1874',B),None,'','VWL8 VWL9 VWL2 VWL4 VWL5 VWL6 VOG14','Serafine dans le journal qui annonce ses 80 ans, Seraphina dans le relevé de baptême. En 1954, elle habite Brückenhäuser 28 à Gengenbach. Mariée à Valentin Lehmann, elle a un fils marié dans la ville. La filiation repose sur les filtres des deux index.'),
    (969305,969300,True,'Louise','WALTER','F',('1880',''),None,'','VWL7 VWL5','Une entrée de 1880 apparaît dans les baptêmes avec les noms des deux parents recherchés. Son lieu exact et sa filiation attendent la lecture du registre.'),
    (969306,969334,True,'Franz Xaver','VOLLMER','M',('1854',''),('1909',''),'Cultivateur et marchand de bois','VOG0 VOG1 VWL19 VWL3 VWL20 VWL21 VWL22 VWL35 VWL36 VWL32 VWL33','La presse le prénomme Franz. L’index du mariage donne Franz Xaver, né en 1854. Le baptême du 9 octobre à Gengenbach est probablement le sien. La date complète reste à vérifier avec l’acte de mariage.'),
    (969307,969301,False,'Franz Xaver','VOLLMER','M',None,('1925',''),'','VOG0 VOG1 VWL10 VWL11 VOG14 VWL28 VWL29','Fils unique de Franziska. Selon son portrait de 1953, Franz a succombé aux suites de la guerre. L’état civil publié à la mort de sa femme Marie donne aussi son second prénom, Xaver, comme celui de son père.'),
    (969308,None,False,'Marie','BRUDER','F',None,('28 SEP 1954',G),'Cultivatrice','VOG14 VOG15 VWL10 VWL11 VWL15 VWL17 VOG0','La belle-fille de Franziska Walter est morte à 65 ans, à dix-neuf heures. Le faire-part mentionne son fils Otto parmi les disparus. Dans les annonces paroissiales, Marie est aussi appelée Maria.'),
    (969309,969303,False,'Otto','VOLLMER','M',None,None,'Soldat','VOG15 VOG0 VWL12 VWL13 VWL14','Le 30 septembre 1954, l’avis de décès de sa mère Marie le donne disparu en Russie. Trois annonces d’offices pour un soldat disparu du même nom concordent. La famille avait perdu un autre garçon en bas âge.'),
    (969310,None,False,'Valentin','LEHMANN','M',None,None,'Affûteur de scies','VWL8 VWL9 VWL4','Le portrait publié pour les 80 ans de Serafine donne le 8 octobre 1899 pour date de leur mariage et cite un fils à Gengenbach.'),

    (969346,None,False,'Johann Paul','VOLLMER','M',None,None,'','VWL32 VWL33 VWL34 VWL37 VWL20 VWL36','Le premier mariage de 1853 à Gengenbach occupe deux pages. En octobre 1854, un Paul Vollmer et Anna Maria Suhm ont un fils, Franz Xaver.'),
    (969347,None,False,'Anna Maria','SUHM','F',None,None,'','VWL33 VWL32 VWL37 VWL20 VWL22','Elle figure en haut de la page 436. Un an et neuf mois après le mariage, son nom se retrouve au baptême de Franz Xaver. Le lien avec les Suhm de Haigerach reste inconnu.'),

    # Deux couples à Berghaupten, deux autres à Haigerach et Schwärzenbach.
    (969311,None,False,'Joseph','WALTER','M',None,None,'Cultivateur','BWJ10 BGE1 BGE5 BWJ11','Deux de ses fils se marient le même matin à Berghaupten, le 5 février 1821. On ignore s’il est aussi le veuf qui épouse Agnes Schmid en 1818.'),
    (969312,None,False,'Viktoria','GEPPERT','F',None,('BEF 5 FEB 1821',''),'','BWJ10 BGE1 BGE5 BGE7','Déjà décédée au mariage de ses fils Georg et Anton. Un témoin porte son nom de naissance, Franz Geppert. Le registre ne précise pas leur parenté.'),
    (969313,969304,False,'Georg','WALTER','M',None,None,'','BGE1 BGE5 BGE6 BWJ10','À 26 ans, il épouse une Franziska à Berghaupten. Son frère Anton se marie à la même heure.'),
    (969314,None,False,'Johannes','BRÜDERLE','M',None,('BEF 5 FEB 1821',''),'','BWJ10 BGE2 BGE8 BGE9','Père de Barbara et de Zözilia. Au mariage de Barbara en 1821, elle a déjà perdu ses deux parents.'),
    (969315,None,False,'Ursula','BILLIAN','F',None,('BEF 5 FEB 1821',''),'','BWJ10 BGE2 BGE8 BGE9','Le mariage de Zözilia nomme deux Ursula. La mère de la mariée est née Billian et celle du marié est née Walter.'),
    (969316,969305,False,'Zözilia','BRÜDERLE','F',None,None,'','BGE2 BGE3 BGE8 BWJ10','Son mariage du 16 juillet 1827 confirme les noms des parents de sa sœur Barbara.'),
    (969317,None,False,'Georg','EHRET','M',None,None,'','BGE2 BGE3 BGE8','Fils de Johannes Ehret et d’Ursula Walter. La parenté éventuelle de celle-ci avec Anton Walter reste à établir.'),
    (969318,969307,False,'Magnus','SPÄTH','M',None,None,'Cultivateur','BWJ12 BWJ4 BWJ9 RWG15 RWG16 RWG25 HGA1 HGA3 HGA5','Cultivateur à Haigerach puis à Berghaupten. Une dispense pour parenté au deuxième degré est mentionnée dans le mariage. Sa mère et sa femme s’appellent toutes deux Theresia Suhm.'),
    (969319,969308,False,'Theresia','SUHM','F',None,('8 APR 1864',B),'','RWG16 RWG17 BWJ12 GSU8 GSU1 HSF1 HGA1 HGA3 HGA5 BWJ9 BWJ4','Le registre lui donne 58 ans. Son père, Michael Suhm, est le cultivateur de Schwärzenbach qui épouse en secondes noces Kreszentia, sœur de Magnus.'),
    (969320,969342,True,'Michael','SPÄTH','M',('29 SEP 1773',''),('8 JAN 1850',H),'Cultivateur','WAI31 WSGQ4 WSGQ1 WSGQ2 RWG25 RWG26 BWJ12 HSF1 HSF3 HSF5 HSF8 HSF10 RWG22 SKG8 SKG9 SKG10 SKG80 SKG81 SKG43 SKG113','À Haigerach, sept de ses enfants apparaissent dans les registres de Gengenbach et de Nordrach. Veuf de Theresia Suhm, il se remarie avec Cäcilia Armbruster. Le remariage et le décès donnent le même jour de naissance. Le relevé du mariage de 1795 indique comme parents possibles Josephus Speth et Maria Anna Kauffeisen.'),
    (969321,969341,True,'Theresia','SUHM','F',None,('12 JAN 1837',H),'','RWG25 RWG26 BWJ12 HSF1 HSF3 HSF5 HSF8 HSF10 RWG22 SKG5 SKG6 SKG7 SKG15 SKG79 SKG73','Benoît Fichet donne le 13 octobre 1769 pour sa naissance, ce qui ferait 67 ans révolus à sa mort. Le mariage de 1795 renvoie à Georgius Suhm et à une Kaufeisen. Morte à 68 ans à trois heures et demie du matin. Le registre cite son mari Michael et un témoin nommé Magnus Späth, du même hameau.'),
    (969322,969341,True,'Michael','SUHM','M',('18 SEP 1784',''),('21 FEB 1851',S),'Cultivateur et Vogt à Reichenbach','GSU1 BWJ12 RWG16 HSF1 RWG22 SKG11 SKG12 SKG13 SKG17 SKG100 SKG112 WSGQ48 WSGQ49 WSGQ13 WSGQ15 WSGQ21 WSGQ17 WSGQ19 WSGQ10 WSGQ50','Parrain de Felix Späth en 1813. Devenu veuf, il épouse Kreszentia, sœur de son filleul. Les registres de leurs enfants donnent sa fonction de Vogt. En 1851, il est encore désigné comme le mari de Kreszentia. Le mariage de 1805 suggère les mêmes parents que pour Theresia, la mère de Magnus. Les prénoms proposés dans les arbres divergent.'),
    (969323,None,False,'Magdalena','BAYER','F',None,('21 JUN 1819',S),'','GSU1 GSU2 GSU8 BWJ12 GSU14 GSU15','Morte à 41 ans. La lecture Bayer vient du relevé de mariage de sa fille. Le manuscrit peut aussi se lire Breyer. Le mariage de 1805 avec Michael est une piste d’index.'),
    (969324,969302,False,'Franziska','SPÄTH','F',('2 JUN 1839',H),None,'','BWJ9 BGW3 BGW2 VWL1 RWG7 WAI23 HSF10','Elle porte le prénom de sa marraine, Franziska Wüßler. En 1859, elle épouse Georg Walter quelques semaines avant le mariage de sa sœur Theresia. Marraine de deux de ses nièces, elle donne son prénom à celle de 1863.'),
    (969325,None,False,'Georg','WALTER','M',None,None,'Cultivateur','BGW3 RWG5 RWG7 RWG10 VWL1 BGW1','Fils de Martin, époux de Franziska Späth. À distinguer du mineur Georg, époux de Karolina Biedermann. Le baptême de son neveu en 1869 ne précise pas si le parrain du même nom est bien lui.'),
    (969326,969309,False,'Caroline','WALTER','F',('5 NOV 1860',B),None,'','BLB31 BLB32 BGW2 BGW3','Sa tante Theresia Späth est sa marraine. Le curé l’identifie par le nom de Johann Walter, son mari.'),
    (969327,969309,False,'Carl Franz','WALTER','M',('28 JAN 1862',B),None,'','RWG10 RWG11 BGW2 BGW3','Au baptême de Carl Franz, sa marraine est la même que celle de Caroline et de Magnus.'),
    (969328,969309,False,'Magnus','WALTER','M',('22 SEP 1866',B),None,'','RWG5 RWG6 BGW2 BGW3','Né à treize heures, il porte le prénom de son grand-père maternel. Sa tante Theresia est sa marraine.'),
    (969329,969007,False,'Joseph','WALTER','M',('1822',B),('20 DEC 1843','Hagenbach, Zunsweier, Bade, Allemagne'),'Mineur','HAG1 HAG2 HAG3 HAG4 HAG5 HAG6 HAG7','Il meurt lors de l’explosion de grisou à la mine de Hagenbach. Son corps n’est remonté que le 22 février 1844. L’acte de sépulture lui donne 22 ans, le baptême en indique 21 révolus.'),
    (969330,969007,False,'Xaver','WALTER','M',('8 SEP 1833',B),None,'','GWB6 BWJ10 GWB1 BWJ1','Le registre de Berghaupten inscrit sa naissance au n° 16 entre celles de Franziska et de Johann.'),
    (969331,969007,False,'Theresia','WALTER','F',('15 AUG 1841',B),None,'','BWJ3 RWG9 BWJ1 BWJ4','Sœur de Johann et de Franziska. En novembre 1863, quelques mois après la naissance de sa nièce Franziska, elle a un fils, Sebastian.'),
    (969332,969310,False,'Sebastian','WALTER','M',('9 NOV 1863',B),None,'','RWG9 BWJ3','Le registre nomme sa mère et ses deux grands-parents maternels, Anton Walter et Barbara Brüderle, déjà morts.'),
    (969333,None,False,'Karolina','BIEDERMANN','F',('8 SEP 1824',B),('BEF 23 APR 1884',''),'','GWB8 GWB10 GWB11 GWB15','Fille de Martin. En 1884, le bulletin du diocèse mentionne le don de cent marks fait par son mari pour une messe à sa mémoire.'),
    (969334,969311,False,'Luise Wilhelmine','WALTER','F',('27 NOV 1847',B),None,'','GWB12 GWB8 GWB9','Le prénom est suivi en marge du nom Biedermann. Le curé y ajoute le mariage des parents et le nom Walter.'),
    (969335,969311,False,'Euphrosina','WALTER','F',('31 JAN 1859',B),None,'','GWB13 GWB14 GWB8 BGW3','Née à dix-huit heures trente, le soir même où un autre Georg Walter, fils de Martin, se marie à Berghaupten.'),

    # Frères et sœurs de Magnus Späth
    (969336,969307,False,'Felix','SPÄTH','M',('29 AUG 1813',H),('7 SEP 1813',H),'','RWG22 RWG23 RWG28 RWG29','Mort à neuf jours. Michael Suhm de Schwärzenbach, son parrain, est aussi témoin à son décès.'),
    (969337,969307,False,'Joseph','SPÄTH','M',None,('31 DEC 1818',H),'','HSF3 HSF4','Mort à 21 ans le dernier jour de l’année. Son inhumation a lieu le 2 janvier 1819.'),
    (969338,969307,False,'Kreszentia','SPÄTH','F',None,None,'','HSF1 HSF2 BWJ12 GSU1 WSGQ23 WSGQ15 WSGQ48','En 1820, elle épouse le veuf Michael Suhm. Lorsque la fille de Michael se marie en 1828 avec son frère Magnus, Kreszentia devient aussi sa belle-sœur.'),
    (969339,969307,False,'Jakobina','SPÄTH','F',None,None,'','HSF5 HSF6 HFI5 HFI6 WSGQ13 WSGQ15 WSGQ17 WSGQ19 HGA1 HGA3 HGA5','Comme celui de Magnus l’année suivante, son mariage mentionne une dispense de parenté du deuxième degré. Les grands-parents communs restent inconnus. Elle est marraine de trois enfants de Magnus, dont la petite Jakobina en 1835.'),
    (969340,None,False,'Theodor','BRÜDERLE','M',None,None,'','HSF5 HSF6','Fils d’Andreas Brüderle, il épouse Jakobina à dix heures du matin à Gengenbach.'),
    (969341,969307,False,'Benedict','SPÄTH','M',None,None,'Cultivateur','HSF7 HSF8 HSF9 HSF12','Les bans figurent à Gengenbach en juin 1831. La cérémonie se déroule le mois suivant à Nordrach.'),
    (969342,None,False,'Katharina','HIMBELE','F',None,None,'','HSF8 HSF9 HSF12','Le mariage est inscrit au n° 11 à Nordrach, page 49. Elle a un fils prénommé Benedikt en 1837.'),
    (969343,969307,False,'Michael','SPÄTH','M',None,None,'Cultivateur','HSF10 HSF11 HSF12','Comme son père, il est cultivateur à Haigerach. Le registre de Nordrach le nomme au baptême de son neveu.'),
    (969344,None,False,'Franziska','WÜSSLER','F',None,None,'','HSF10 HSF11 HSF12','Fille de Georg Wüßler de Mittelbach et épouse de Michael Späth. Son nom apparaît aussi au baptême de Benedikt à Nordrach.'),
    (969345,969314,False,'Benedikt','SPÄTH','M',('31 MAR 1837',N),None,'','HSF12 HSF13 HSF8','Né à une heure du matin et baptisé le lendemain. Il porte le prénom de son père.'),

    # Branche de la petite Anna. Le relevé de 1882 ne démontre pas son identité à Merlebach.
    (969350,969317,False,'Joseph','WÜSSLER','M',('22 OCT 1841',S),None,'Journalier','BAW15 BAW13 BAW14 KWA1 BLB27','Le mariage le donne originaire de Reichenbach. Son acte de naissance situe la maison de ses parents dans le vallon de Schwärzenbach.'),
    (969351,969318,False,'Maria Theresia','BRÜDERLE','F',('13 JUL 1848',B),None,'','BAW16 BAW13 AWZ1 AWZ4 BAW14 KWA1','Dans l’acte de naissance, elle porte deux prénoms. On retrouve le second, Theresia, au baptême de ses enfants. Sa sœur Karolina est marraine en 1868 puis en 1869.'),
    (969352,969316,False,'Theresia','WÜSSLER','F',('27 JUL 1868',B),('26 MAY 1869',B),'','BAW14 BLB27 BLB28','Elle meurt la veille de ses dix mois. À la page des décès, le texte la dit âgée de dix mois et la marge lui donne un an.'),
    (969353,969316,False,'Karolina','WÜSSLER','F',('12 NOV 1869',B),None,'','KWA1 KWA2 BAW13 KWA3','Née à onze heures du soir, elle tient son prénom de sa marraine Karolina Brüderle, épouse de Georg Geppert.'),
    (969354,969316,True,'Franziska','WÜSSLER','F',('1871',B),None,'','BAW3 BAW17 BAW1 LMW26 LMW28 LMW29','Les relevés des baptêmes la distinguent d’une Francisca de la même année. Reste à vérifier si elle est devenue la Françoise Wussler des relevés de Moselle.'),
    (969355,969316,True,'Joseph','WÜSSLER','M',('1875',B),None,'','BAW6 BAW17 BLB13 BLB14 BLB15','Les anniversaires du maître charron Josef Wußler indiquent une naissance le 17 juillet 1875. Un acte reste nécessaire pour savoir si le fils de Joseph a exercé ce métier.'),
    (969356,969316,True,'Euphrosina','WÜSSLER','F',('1876',B),None,'','BAW5 BAW17 WAI1','Le prénom apparaît déjà dans la génération précédente chez une sœur du père présumé, née en 1847.'),
    (969357,969316,True,'Luise','WÜSSLER','F',('1879',B),None,'','BAW9 BAW17 BAW1','Le relevé des baptêmes situe cette naissance entre Euphrosina et Andreas.'),
    (969358,969316,True,'Andreas','WÜSSLER','M',('1881',B),None,'','BAW4 BAW17 BAW15','Comme le père de Joseph, il porte le prénom Andreas. Son acte complet reste à lire.'),
    (969359,969316,True,'Anna','WÜSSLER','F',('1882',B),None,'','BAW1 BAW2 BAW12 BAW17 BAW13 BLB16 BLB3 WUS2','L’index des baptêmes de Berghaupten donne Josef Wüssler et Theresia Brüderle pour parents. Le relevé par les deux noms situe la naissance en 1882. Aucun acte ne démontre encore qu’elle est l’épouse du mineur Georg Walter.'),
    (969360,969316,True,'Theresia','WÜSSLER','F',('1885',B),None,'','BAW17 BAW14 BLB27','Un relevé de 1885 redonne le prénom de Theresia, porté par la fille du couple morte en 1869.'),
    (969361,969316,True,'Katharina','WÜSSLER','F',None,None,'','BAW8 BAW1','L’index suggère ce lien. La date de naissance et le rang dans la fratrie sont inconnus.'),

    (969362,969319,False,'Andreas','WÜSSLER','M',None,None,'Cultivateur','BGE4 BAW15 SWN5 WAI12 AWZ43 SWN17 PTR7 WAI31 PTR3','Cultivateur à Schwärzenbach, âgé de 26 ans à son mariage. Témoin à plusieurs mariages Armbruster entre 1837 et 1846.'),
    (969363,969320,False,'Maria Anna','ARMBRUSTER','F',None,None,'','BGE4 BAW15 SWN5 WAI12 SWN20 APR1 APR2 AWZ43','Son mariage de 1831 lui donne 22 ans. Les deux baptêmes de Peterstal en 1812 et 1816 ne concordent pas avec cet âge. Garder à part l’épouse de Jakob Späth, mariée en 1839.'),
    (969364,None,False,'Benedikt','WÜSSLER','M',None,('10 MAR 1858',S),'Cultivateur','BGE24 BGE25 BGE4 BGE22 BGE28 BGE29','Mort à 80 ans, veuf d’Anna Maria Späth. Le registre semble lui donner le statut de Leibgedinger. Il aurait bénéficié d’une prestation à vie.'),
    (969365,None,False,'Maria Anna','SPÄTH','F',None,('5 SEP 1823',''),'','BGE22 BGE23 BGE4 BGE24 AWZ37','Morte à 54 ans. Les deux prénoms se présentent dans les deux ordres, Maria Anna et Anna Maria. Les mariages de Magdalena et Andreas donnent le même ménage.'),
    (969366,969319,False,'Magdalena','WÜSSLER','F',None,None,'','AWZ37 AWZ38 BGE4 SWN5 SWN1 SWN15 WAI12','Âgée de 18 ans au mariage. Elle devient la marraine de plusieurs enfants de son frère Andreas, dont deux filles qui portent son prénom.'),
    (969367,None,False,'Johann Paul','BRAUN','M',None,None,'','AWZ37 AWZ38 WAI12','Il a 23 ans quand il épouse Magdalena en 1827. En janvier 1855, elle est nommée comme épouse de Paul Braun au baptême de Georg.'),
    (969368,None,False,'Johannes','ARMBRUSTER','M',None,None,'Cultivateur','BGE4 SWN20 WAI28 WAI29 KWA19 KWA20 PTR1','Son nom accompagne celui de Christina Boschert à la Rench puis à Mittelbach. Le veuf mort à Mittelbach le 29 mai 1850 à 70 ans pourrait être lui. L’acte ne nomme pas son épouse.'),
    (969369,None,False,'Christina','BOSCHERT','F',None,('3 JUL 1844',M),'','SWN20 SWN21 BGE4 SWN17 WAI31','À Mittelbach, son nom est écrit deux fois à l’acte de décès n° 92. L’index du mariage de son fils Joseph propose la variante Bossert.'),

    # Les enfants de Schwärzenbach et leurs proches d’Ohlsbach et de Mittelbach
    (969370,969317,False,'Franziska','WÜSSLER','F',('27 FEB 1832',S),('9 APR 1854',R),'','SWN5 SWN6 WAI14 WAI15','Née à dix-sept heures. La première enfant retrouvée d’Andreas et de Maria Anna meurt célibataire à 22 ans. Le curé écrit alors Franzisca.'),
    (969371,969317,False,'Maria Anna','WÜSSLER','F',('8 APR 1833',S),None,'','SWN7 SWN8','Elle porte les deux prénoms de sa mère. Joseph Armbruster et Magdalena Wüßler sont de nouveau parrain et marraine.'),
    (969372,969317,False,'Wilhelm','WÜSSLER','M',('8 MAY 1834',S),None,'','SWN9 SWN10 WAI16 WAI17 WAI18','En 1860, il épouse une jeune femme du même nom de famille, originaire d’Ohlsbach.'),
    (969373,969317,False,'Carolina','WÜSSLER','F',('15 JAN 1836',S),None,'','SWN11 SWN17','Quatrième enfant de la fratrie à avoir son oncle Joseph pour parrain et sa tante Magdalena pour marraine.'),
    (969374,969317,False,'Magdalena','WÜSSLER','F',('4 MAY 1839',S),('3 FEB 1842',S),'','SWN1 SWN2 BLB29 SWN15','Prénommée comme sa tante et marraine. À la naissance d’une autre Magdalena dans la famille, elle est morte depuis près de trois ans.'),
    (969375,969317,False,'Catharina','WÜSSLER','F',('22 OCT 1843',S),None,'','SWN12 SWN13 BAW15','Née le jour des deux ans de son frère Joseph. Johannes Armbruster représente le parrain au baptême.'),
    (969376,969317,False,'Magdalena','WÜSSLER','F',('2 FEB 1845',S),None,'','SWN15 SWN16 BLB29 AWZ37','À deux heures du matin, une seconde petite Magdalena naît dans la famille. Comme sa sœur avant elle, elle a pour marraine la sœur de son père.'),
    (969377,969317,False,'Euphrosina','WÜSSLER','F',('11 NOV 1847',S),None,'','WAI1 WAI2 WAI3','L’acte commence à la page 217 et les signatures se trouvent au début de la suivante.'),
    (969378,969317,False,'Johann Paul','WÜSSLER','M',None,None,'','WAI4 WAI5','Le 4 mars 1850 est la date du baptême. Sa naissance n’est pas datée sur cette fiche.'),
    (969379,969317,False,'Lorenz','WÜSSLER','M',('14 NOV 1851',S),('14 NOV 1851',S),'','WAI6 WAI7 WAI8 WAI9','Né à huit heures et demie du matin, il reçoit un baptême d’urgence à la naissance. Le curé porte sa mort à la page 529 du registre des décès.'),
    (969380,969317,False,'Jakobina','WÜSSLER','F',('27 MAY 1853',S),None,'','WAI10 WAI11 WAI14','Inscrite sous la forme Jacobina dans la table. Elle n’a pas encore un an quand sa sœur Franziska meurt.'),
    (969381,969317,False,'Georg','WÜSSLER','M',('3 JAN 1855',S),None,'','WAI12 WAI13 AWZ37','Dernier enfant retrouvé du couple. Sa tante Magdalena est encore sa marraine, près de vingt-trois ans après le baptême de Franziska.'),
    (969382,969323,False,'Theresia','WÜSSLER','F',('15 OCT 1837',O),None,'','WAI18 WAI19 WAI16 WAI20','Deux Theresia figurent sur la même double page. Les noms des parents et le village permettent de reconnaître celle qui épouse Wilhelm en 1860.'),
    (969383,None,False,'Augustin','WÜSSLER','M',None,None,'Maître cordonnier','SWN17 WAI20 WAI21 WAI18 WAI16','Âgé de 27 ans au mariage. Le jour des noces, Joseph Armbruster se marie aussi à Gengenbach.'),
    (969384,None,False,'Ursula','BAIER','F',None,None,'','SWN17 WAI20 WAI21 WAI18 WAI16','Le mariage lui donne 22 ans. En octobre de la même année, elle donne naissance à Theresia.'),
    (969385,969320,False,'Joseph','ARMBRUSTER','M',None,None,'Journalier puis cultivateur','SWN17 SWN18 SWN1 SWN12 BGE4 SWN5','Âgé de 26 ans à son mariage en 1837. Le parrain des huit premiers enfants retrouvés de Maria Anna est journalier en 1839, cultivateur en 1843.'),
    (969386,969320,False,'Anton','ARMBRUSTER','M',('18 JAN 1815','Peterstal, Bade, Allemagne'),None,'','PTR1 PTR2 PTR3 BGE4','Le mariage de septembre 1846 confirme le jour de sa naissance à Peterstal. Le jour de la cérémonie se lit tantôt 21, tantôt 24.'),
    (969387,None,False,'Kunegunde','SIEFERT','F',None,None,'','PTR3','Elle épouse Anton à Gengenbach en septembre 1846. Andreas Wüßler figure parmi les témoins.'),
    (969388,969320,False,'Georg','ARMBRUSTER','M',('28 FEB 1819',M),None,'Cultivateur','WAI28 WAI29 WAI30 WAI31 SWN20','Né à vingt-deux heures. Il épouse Catharina Wüßler quatre mois après la mort de sa mère.'),
    (969389,None,False,'Catharina','WÜSSLER','F',('19 OCT 1826',''),None,'','WAI31','Fille de Georg Wüßler et de Maria Anna Wüßler selon le mariage. Elle vient d’avoir 18 ans quand elle épouse Georg Armbruster.'),
    (969390,969320,False,'Theresia','ARMBRUSTER','F',('5 MAR 1821',M),None,'','PTR4 PTR5 PTR6 PTR7 PTR9','Theres dans la marge du baptême. La date de naissance est reprise dans l’acte de mariage. Le relevé lui attribue à tort l’année de son époux.'),
    (969391,None,False,'Valerius','HUBER','M',('1812',''),None,'Cultivateur','PTR7 PTR9 WAI4 WAI10 WAI12','Les registres citent Valerius Huber, cultivateur de Hinterohlsbach, comme parrain chez Andreas Wüßler et Maria Anna Armbruster.'),

    (969392,969323,False,'Joseph','WÜSSLER','M',('FEB 1839',O),None,'','WAI22 WAI23 WAI18','À Ohlsbach, le registre donne de nouveau Augustin Wüßler et Ursula Baier pour parents du petit Joseph, inscrit au n° 38.'),
    (969393,969323,False,'Helena','WÜSSLER','F',('4 MAY 1844',O),None,'','WAI24 WAI25 WAI18','Le même couple figure en 1844 à la naissance de la petite Helena, sœur cadette de Theresia.'),

    # Les deux foyers de Carl et la famille des parrains
    (969400,969325,True,'Carl','BRÜDERLE','M',None,('23 SEP 1852',B),'Journalier','AWZ4 AWZ5 AWZ6 AWZ1 AWZ7 AWZ10 AWZ3 BAW16 BAW13','Mort à 46 ans. Le mariage de 1832 le dit veuf. Le prénom, la profession et la succession des actes suggèrent qu’il est le marié de 1831. La filiation et le premier mariage restent à confirmer ensemble.'),
    (969401,969326,True,'Maria Anna','ZOPF','F',None,None,'','AWZ1 AWZ2 AWZ3 BAW16 AWZ4 AWZ13 AWZ14 AWZ23 AWZ29','Le nom est aussi écrit Zapf. Le mariage nomme Josef et Catharina. La lecture Kranz pour la mère repose sur la comparaison avec les baptêmes du village et le mariage de Franziska.'),
    (969402,None,False,'Josef','BRÜDERLE','M',None,('BEF 17 FEB 1841',''),'Bourgeois et journalier','AWZ7 AWZ15 AWZ17 AWZ3 WFB6','À la naissance de Johannes Evangelista, Josef signe au bas du registre. Le parrain de Franz Carl en 1841 est présenté comme fils du défunt Josef.'),
    (969403,None,False,'Maria Anna','ZAPF','F',None,('BEF 2 MAR 1863',''),'','AWZ15 AWZ17 AWZ7 WFB6','Mère de Johannes Evangelista et du charron Josef. Le même nom apparaît, moins lisible, dans le premier mariage de Carl.'),
    (969404,969325,False,'Johannes Evangelista','BRÜDERLE','M',('21 DEC 1810',B),('6 JAN 1811',B),'','AWZ15 AWZ16','Baptisé à seize heures. Le parrain Matthias Walter et le père Josef signent sur la même page.'),
    (969405,969325,False,'Josef','BRÜDERLE','M',None,('2 MAR 1863',G),'Ouvrier charron','WFB6 WFB7 AWZ17 AWZ18 AWZ3 WFB8','Mort célibataire à 62 ans. Le registre de Gengenbach donne le n° 21. Le curé de Berghaupten a recopié cet acte au n° 9a.'),
    (969406,None,False,'Josef','ZAPF','M',None,None,'Journalier','AWZ13 AWZ14 AWZ23 AWZ29 AWZ31 WFB4','Le décès d’un veuf du même nom à l’Oberthal en 1837 ne précise pas le nom de sa femme.'),
    (969407,None,False,'Katharina','KRANZ','F',None,('30 MAY 1831',B),'','AWZ31 AWZ32 AWZ13 AWZ14 AWZ23 AWZ29','Morte à 59 ans. Le mariage de Franziska confirme cinq ans plus tard que sa mère est déjà décédée.'),
    (969408,969326,False,'Bernardus','ZAPF','M',None,None,'','AWZ13 AWZ14','Le curé donne son nom en latin au baptême du 1ᵉʳ janvier 1810.'),
    (969409,969326,False,'Magdalena','ZAPF','F',('21 MAR 1815',B),None,'','AWZ14 WAI32 AWZ31','La fille de Josef inscrite au registre des décès du 23 septembre 1831, âgée de seize ans et demi, est très probablement cette enfant.'),
    (969410,969326,False,'Josef','ZAPF','M',None,('17 MAR 1827',B),'','AWZ23 AWZ24 AWZ13 AWZ14','Le curé inscrit sa mort à neuf heures du matin et son inhumation le surlendemain à la même heure. L’âge paraît être de 26 ans.'),
    (969411,969326,False,'Franziska','ZAPF','F',None,None,'','AWZ29 AWZ30 AWZ19 AWZ21 AWZ3 BAW16','Âgée de 26 ans au mariage. La marraine qu’on lit encore célibataire en 1835 est donnée quelques années plus tard comme épouse d’Andreas Wüßler.'),
    (969412,None,False,'Andreas','WÜSSLER','M',None,None,'Journalier','AWZ29 AWZ30 BAW16 BGE4','Journalier à Ohlsbach, âgé de 27 ans en 1836. À distinguer d’Andreas de Schwärzenbach, époux de Maria Anna Armbruster.'),
    (969413,None,False,'Maria Anna','BRÜDERLE','F',None,('24 MAR 1832',B),'','AWZ7 AWZ8 AWZ9 AWZ10 AWZ1','Le même nom de famille est inscrit pour les deux époux au mariage de 1831. Elle meurt à 23 ans, treize jours après la naissance de Josef.'),
    (969414,969327,True,'Josef','BRÜDERLE','M',('11 MAR 1832',B),('14 JUN 1832',B),'','AWZ9 AWZ10 AWZ11 AWZ7 AWZ1','Le petit Josef et sa mère meurent à moins de trois mois d’intervalle. À confirmer que le père est le veuf remarié en juillet 1832.'),
    (969415,969318,False,'Karl','BRÜDERLE','M',('28 JUL 1835',B),('6 MAR 1836',B),'','AWZ19 AWZ20','Comme son père il porte le prénom de Karl. Au baptême, les deux témoins sont encore célibataires.'),
    (969416,969318,False,'Carolina','BRÜDERLE','F',('11 APR 1837',B),None,'','AWZ21 AWZ22 KWA3 KWA4 KWA1 BAW14','Karolina au baptême et Carolina à son mariage. Elle est la marraine de deux filles de sa sœur Theresia.'),
    (969417,969318,False,'Franz Carl','BRÜDERLE','M',('16 FEB 1841',B),None,'','AWZ3 AWZ7 AWZ17 BAW16','Le texte de son baptême donne jusqu’aux noms des parents du parrain Josef Brüderle.'),
    (969418,969329,False,'Georg','GEPPERT','M',('MAY 1835',B),None,'','KWA6 KWA7 KWA3 KWA5','Le mariage désigne le fils de Josef et de Franziska Lienhard, né en mai. L’autre Georg, fils de Josef et de Katharina Walter, est né en avril.'),
    (969419,None,False,'Josef','GEPPERT','M',None,None,'Cultivateur','KWA6 KWA7 KWA3','Père de Georg, le mari de Carolina Brüderle. En 1835, la table écrit le nom Gebhard.'),
    (969420,None,False,'Franziska','LIENHARD','F',None,None,'','KWA6 KWA3','Son nom dans le mariage de 1857 distingue les deux Georg Geppert de 1835.'),
    (969421,969328,False,'Barbara','GEPPERT','F',('4 DEC 1857',B),None,'','KWA8 KWA9 KWA3','Le premier enfant retrouvé de Georg et Carolina est une fille inscrite sous le n° 35.'),
    (969422,969328,False,'Franz Carl','GEPPERT','M',('18 SEP 1860',B),None,'','KWA10 KWA11','Son acte de naissance commence au bas de la page 445 et se termine sur la page en face.'),
    (969423,969328,False,'Theodor','GEPPERT','M',('25 DEC 1863',B),None,'','KWA12 KWA13','Né le jour de Noël, deux ans et neuf mois avant son petit frère Gregor.'),
    (969424,969328,False,'Gregor','GEPPERT','M',('4 SEP 1866',B),('4 SEP 1866',B),'','KWA14 KWA15 KWA16 KWA17','Il ne vit que quelques minutes. Au pied de chaque acte, le curé a pris soin de noter la page de l’autre registre.'),
]


unions = [
    (969300,969006,969300,'10 MAR 1859',B,'BGW2 BWJ1 BWJ4'),
    (969301,969306,969302,'1886',None,'VOG0 VWL3 VWL19'),
    (969302,969318,969319,'12 MAY 1828',G,'BWJ12 RWG15 GSU8 RWG16'),
    (969303,969307,969308,None,None,'VWL10 VWL11 VOG14 VOG0'),
    (969304,969311,969312,None,None,'BWJ10 BGE1 BGE5'),
    (969305,969314,969315,None,None,'BWJ10 BGE2'),
    (969306,969317,969316,'16 JUL 1827',B,'BGE2 BGE3'),
    (969307,969320,969321,'1795',None,'SKG5 SKG7 SKG8 SKG9 SKG10 SKG79 SKG80 RWG22 HSF3 HSF1 HSF5 HSF8 HSF10 BWJ12 RWG25'),
    (969308,969322,969323,'1805',None,'GSU14 GSU15 SKG11 SKG12 SKG13 GSU1 BWJ12'),
    (969309,969325,969324,'31 JAN 1859',B,'BGW3 BWJ9'),
    (969310,None,969331,None,None,'RWG9'),
    (969311,969008,969333,'27 APR 1848',B,'GWB8 GWB9'),
    (969312,969322,969338,'9 OCT 1820',G,'HSF1 HSF2'),
    (969313,969340,969339,'30 APR 1827',G,'HSF5 HSF6'),
    (969314,969341,969342,'11 JUL 1831',N,'HSF7 HSF8 HSF9'),
    (969315,969343,969344,'6 MAY 1833',G,'HSF10 HSF11'),
    (969316,969350,969351,'19 AUG 1867',B,'BAW13 BAW15 BAW16'),
    (969317,969362,969363,'14 FEB 1831',G,'BGE4 BAW15'),
    (969318,969400,969401,'9 JUL 1832',B,'AWZ1 AWZ2 BAW16 AWZ4'),
    (969319,969364,969365,None,None,'BGE4 BGE22 BGE24 AWZ37'),
    (969320,969368,969369,None,None,'BGE4 SWN17 PTR3 WAI31 PTR7 SWN20'),
    (969321,969367,969366,'13 AUG 1827',G,'AWZ37 AWZ38'),
    (969322,969372,969382,'19 APR 1860',G,'WAI16 WAI17 WAI18 SWN9'),
    (969323,969383,969384,'10 JAN 1837',G,'SWN17 WAI20 WAI21'),
    (969324,969386,969387,'SEP 1846',G,'PTR3'),
    (969325,969402,969403,None,None,'AWZ15 AWZ17 WFB6'),
    (969326,969406,969407,None,None,'AWZ13 AWZ14 AWZ23 AWZ29 AWZ31'),
    (969327,969400,969413,'26 APR 1831',B,'AWZ7 AWZ8 AWZ10 AWZ1'),
    (969328,969418,969416,'13 AUG 1857',B,'KWA3 KWA4 AWZ21 KWA6'),
    (969329,969419,969420,None,None,'KWA6 KWA3'),
    (969330,969412,969411,'2 MAY 1836',G,'AWZ29 AWZ30'),
    (969331,969388,969389,'18 NOV 1844',G,'WAI31'),
    (969332,969391,969390,'6 SEP 1841',G,'PTR7 PTR4'),
    (969334,969346,969347,'10 JAN 1853',G,'VWL32 VWL33 VWL34 VWL37'),
    (969333,969310,969304,'8 OCT 1899',None,'VWL8 VWL9 VWL4'),
]

relations = [
    (26,969303,'Identité possible','Identité possible','BGW1 BLB16 BLB1 WUS2'),
    (27,969359,'Identité possible','Identité possible','BAW1 BAW2 BLB16 BLB3 WUS2'),
]

# Ordre chronologique lorsque des enfants sont ajoutés à une fratrie déjà indexée.
order = {
    969007: [969329,969008,969000,969330,969006,969331],
    969317: [969370,969371,969372,969373,969374,969350,969375,969376,969377,969378,969379,969380,969381],
    969318: [969415,969416,969417,969351],
}

# Un acte de mariage mentionne parfois un décès sans en donner le jour.
# L’export cite séparément les événements pour ne pas déplacer la preuve.
birth_refs = {
    969302:['RWG7'], 969303:['BGW1'], 969304:['VWL8','VWL6'], 969306:['VWL19'],
    969329:['HAG1'], 969333:['GWB10'], 969352:['BAW14'], 969370:['SWN5'],
    969374:['SWN1'], 969379:['WAI6'], 969382:['WAI18'], 969404:['AWZ15'],
    969414:['AWZ9'], 969415:['AWZ19'], 969424:['KWA14'],
}
death_refs = {
    969302:['RWG7'], 969306:['VOG0'], 969307:['VOG0'], 969308:['VOG14','VWL10'],
    969319:['RWG16'], 969329:['HAG3','HAG5'], 969333:['GWB15'], 969336:['RWG28'],
    969352:['BLB27'], 969370:['WAI14'], 969374:['BLB29'], 969379:['WAI8'],
    969404:['AWZ16'], 969414:['AWZ11'], 969415:['AWZ20'], 969424:['KWA16'],
}
events = {
    969300:[('BAPM','7 AUG 1841',G,['BWJ4'])],
    969301:[('BAPM','21 JUL 1859',B,['VWL1'])],
    969302:[('RESI','8 JUL 1952',G,['VOG10','VOG11'])],
    969303:[('BAPM','29 APR 1869',B,['BGW1'])],
    969304:[('RESI','MAR 1954',G,['VWL8'])],
    969308:[('RESI','SEP 1954',G,['VOG14'])],
    969319:[('BURI','11 APR 1864',B,['RWG16'])],
    969323:[('BURI','23 JUN 1819',G,['GSU1'])],
    969328:[('BAPM','23 SEP 1866',B,['RWG5'])],
    969329:[('BURI','23 FEB 1844',B,['HAG3'])],
    969331:[('BAPM','16 AUG 1841',B,['BWJ3'])],
    969332:[('BAPM','10 NOV 1863',B,['RWG9'])],
    969333:[('BAPM','9 SEP 1824',B,['GWB10'])],
    969334:[('BAPM','28 NOV 1847',B,['GWB12'])],
    969335:[('BAPM','1 FEB 1859',B,['GWB13'])],
    969336:[('BAPM','29 AUG 1813',G,['RWG22']),('BURI','9 SEP 1813',G,['RWG28'])],
    969337:[('BURI','2 JAN 1819',G,['HSF3'])],
    969345:[('BAPM','1 APR 1837',N,['HSF12'])],
    969352:[('BAPM','28 JUL 1868',B,['BAW14']),('BURI','28 MAY 1869',B,['BLB27'])],
    969353:[('BAPM','13 NOV 1869',B,['KWA1'])],
    969364:[('BURI','13 MAR 1858',G,['BGE24'])],
    969365:[('BURI','7 SEP 1823',G,['BGE22'])],
    969369:[('BURI','5 JUL 1844',G,['SWN20'])],
    969370:[('BAPM','28 FEB 1832',G,['SWN5']),('BURI','11 APR 1854',G,['WAI14'])],
    969371:[('BAPM','8 APR 1833',G,['SWN7'])],
    969372:[('BAPM','8 MAY 1834',G,['SWN9'])],
    969373:[('BAPM','16 JAN 1836',G,['SWN11'])],
    969375:[('BAPM','22 OCT 1843',G,['SWN12'])],
    969374:[('BAPM','5 MAY 1839',G,['SWN1'])],
    969376:[('BAPM','2 FEB 1845',G,['SWN15'])],
    969378:[('BAPM','4 MAR 1850',G,['WAI4'])],
    969379:[('BAPM','14 NOV 1851',S,['WAI6'])],
    969380:[('BAPM','28 MAY 1853',G,['WAI10'])],
    969381:[('BAPM','4 JAN 1855',G,['WAI12'])],
    969386:[('BAPM','18 JAN 1815','Peterstal, Bade, Allemagne',['PTR1'])],
    969388:[('BAPM','1 MAR 1819',G,['WAI28','WAI29'])],
    969390:[('BAPM','5 MAR 1821',G,['PTR4'])],
    969400:[('BURI','25 SEP 1852',B,['AWZ4'])],
    969404:[('BAPM','21 DEC 1810',B,['AWZ15'])],
    969405:[('BURI','5 MAR 1863',G,['WFB6'])],
    969408:[('BAPM','1 JAN 1810',B,['AWZ13'])],
    969410:[('BURI','19 MAR 1827',B,['AWZ23'])],
    969415:[('BAPM','29 JUL 1835',B,['AWZ19'])],
    969416:[('BAPM','12 APR 1837',B,['AWZ21'])],
    969417:[('BAPM','17 FEB 1841',B,['AWZ3'])],
}

# Deux familles ont fait le trajet de Berghaupten au bassin houiller.
# Conserver séparément les actes badois et les personnes des relevés mosellans.
people.extend([
    (969430,None,False,'Adolphe','LEHMANN','M',None,('26 MAR 1925','Merlebach'),'Mineur','PXR1 PXR2 PXR3 PXR5 PXR7 PXR8 LMW6 LMW13 LMW30 LMF10','Adolf dans le journal de Bade. Il quitte Berghaupten en 1912, lorsque la mine du village ne donne plus de travail. Il périt avec son fils au puits Reumaux. L’âge donné dans le journal et un relevé de naissance orientent vers les années 1870. Aucun acte ne donne encore sa date de naissance exacte.'),
    (969431,None,False,'Françoise','WUSSLER','F',None,None,'','LMW6 LMW13 LMW29 LMF5 LMF6 LMF8 LMW1 LMW2 LMW3 LMW26 BAW3','Les mariages de ses enfants et le décès de Berthe livrent son nom. La Franziska Lehmann née Wußler dont le village de Berghaupten commémore la mort en février 1952 pourrait être cette mère de famille. On ignore encore si elle est la fille de Joseph Wüßler et de Theresia Brüderle baptisée en 1871.'),
    (969432,969335,True,'Berthe','LEHMANN','F',('1897','Allemagne'),('1966','Forbach'),'','LMW7 LMW13 LMW15 NMG26 KFM1 LMW24 LMF5 LY1 MFR19 LMF6 LMF7 LMF11 KFM11','Un baptême allemand donne Bertha. À Merlebach, Berthe épouse Nicolas Jacques Mank en 1918. La table de Freyming la cite de nouveau en 1930, cette fois avec François Mathis. Le relevé du décès la situe à Forbach et cite François comme ancien conjoint.'),
    (969433,969335,True,'Charles','LEHMANN','M',('1901','Allemagne'),('26 MAR 1925','Merlebach'),'Mineur','LMW6 LMW13 LMW19 LMW20 LY1 LMW18 PXR1 PXR2 PXR3 PXR4 PXR5 PXR6 PXR7 PXR16','Karl dans la presse germanophone. Marié à Élisabeth Catherine Zart en juin 1924, il a 23 ans quand la cage du puits Reumaux tombe. Le Lorrain mentionne un enfant, tout en prévenant que les renseignements familiaux datent de plusieurs mois. Le décès figure aussi dans la table de Freyming.'),
    (969434,969335,True,'Rose','LEHMANN','F',('1904','Allemagne'),None,'','LMW6 LMW13 LMW21 LMF8 LY13 LMW22','Elle épouse Jacques Loch à Merlebach en janvier 1925. Ses parents sont très probablement Adolphe Lehmann et Françoise Wussler. La Rose qui épouse Émile Leydinger en 1928 porte, elle, le nom de Walter.'),
    (969435,969335,True,'Frédéric','LEHMANN','M',('28 JUL 1912','Merlebach'),('29 JUL 1991','Pont-du-Casse, Lot-et-Garonne, France'),'','BMP18 LMW6 PXR15 LMW10 LMF9 PXR1','Inscrit sous le prénom Friedrich à Merlebach, l’année du départ des mineurs de Berghaupten. Il meurt dans le Lot-et-Garonne le lendemain de ses 79 ans. Acte n° 29.'),
    (969436,None,False,'Nicolas Jacques','MANK','M',('1893',''),None,'','KFM1 LMW15 LMW16 NMG1 NMG11 NMG27 NMG28 NMG13','Marié à Berthe Lehmann le 8 avril 1918 à Merlebach. Deux parents prénommés Nicolas et Catherine ressortent du relevé. Les mêmes prénoms et la même année de naissance reviennent à Freyming en 1921. Le nom de la mère ne concorde pas dans toutes les recherches.'),
    (969437,None,False,'François','MATHIS','M',('1898',''),None,'','MFR19 LMW25 LMF5 LMF7 LMF11','Marié à Berthe Lehmann à Freyming. Le relevé de la naissance de Jean Charles en 1922 ressort aussi avec son nom comme père.'),
    (969438,None,False,'Élisabeth Catherine','ZART','F',('1903','Allemagne'),None,'','LMW18 LMW20 LY1 PXR17 PXR6','La table la prénomme Élisabeth, le relevé ajoute Catherine. Entre le mariage du 2 juin 1924 et la mort de Charles à la mine, il s’écoule moins de dix mois.'),
    (969439,None,False,'Jacques','LOCH','M',('1900',''),None,'','LY13 LMW21 LMW22 LMF8','La date du 19 janvier 1925 se lit à la fois sur sa ligne et sur celle de Rose. Il reste à vérifier le numéro du mariage.'),
    (969440,969337,True,'Jean Charles','LEHMANN','M',('14 NOV 1922','Merlebach'),('14 DEC 1997','Saint-Avold'),'','KFM11 LMF11 LMF12 LMF14 LMF15 LMF5','Jean Charles porte le nom de sa mère dans la table de Merlebach et dans le fichier des décès. L’index de naissance cite François Mathis et Berthe Lehmann, mariés en 1930. La chronologie d’une éventuelle reconnaissance reste inconnue.'),
    (969441,969335,True,'Francisca','LEHMANN','F',('1899','Allemagne'),None,'','PXR11 PXR12 PXR13 LMW7','Un baptême de 1899 ressort avec Adolf et Francisca Wussler. Deux ans plus tôt, le baptême de Bertha donne la forme Franziska pour la mère. La commune et le lien entre les deux enfants restent à vérifier.'),
    (969442,None,False,'Luise','WUẞLER','F',None,None,'','LMW11 LMW12 BAW9','Citée comme épouse de Johann Göppert dans le registre des régimes matrimoniaux. Son nom et le lieu rappellent la Luise de 1879. Le journal ne donne ni son âge ni sa filiation.'),
    (969443,None,False,'Johann','GÖPPERT','M',None,None,'Ouvrier du chemin de fer','LMW11 LMW12','Le tribunal de Gengenbach le situe à Berghaupten en 1903. Avec Luise née Wußler, il choisit la communauté universelle par contrat du 23 juillet.'),
])
unions.extend([
    (969335,969430,969431,None,None,'LMW6 LMW13 LMF5 LMF6 LMF8 LMW7 PXR1'),
    (969336,969436,969432,'8 APR 1918','Merlebach','KFM1 LMW15 LMW16 NMG26'),
    (969337,969437,969432,'6 JAN 1930','Freyming','LY1 MFR19 LMF5 LMW25'),
    (969338,969433,969438,'2 JUN 1924','Freyming','LY1 LMW18 LMW19 LMW20'),
    (969339,969439,969434,'19 JAN 1925','Merlebach','LY13 LMW22 LMF8'),
    (969340,969443,969442,None,None,'LMW11 LMW12'),
])
relations.extend([
    (969354,969431,'Identité possible','Identité possible','BAW3 LMW1 LMW2 LMW6 LMW13 LMW26 LMW29'),
    (969357,969442,'Identité possible','Identité possible','BAW9 LMW11 LMW12'),
])
order[969335]=[969432,969441,969433,969434,969435]
birth_refs.update({
    969432:['LMW7','LMW15','LMF5'], 969433:['LMW19','LMW13'], 969434:['LMF8','LMW13'],
    969435:['BMP18','LMW10'], 969436:['LMW16','NMG27'], 969437:['LMW25'],
    969438:['PXR17'], 969439:['LMW22'], 969440:['KFM11','LMF11','LMF14'], 969441:['PXR12'],
})
death_refs.update({
    969430:['PXR3','PXR1','PXR5','PXR7'], 969432:['LMF6','LMF7'],
    969433:['PXR3','PXR4','PXR5','PXR6','PXR7'], 969435:['LMW10','LMF9'], 969440:['LMF14','LMF15'],
})

# Deux chemins vers la même famille. Les parents proposés par les relevés
# restent marqués comme hypothèses, y compris dans le GEDCOM.
people.extend([
    (969450,969343,True,'Georgius','SUHM','M',None,None,'','SKG1 SKG3 SKG4 SKG19 SKG20 SKG26 SKG73 SKG11 SKG7 SKG100 WSGQ5','Le relevé du mariage de 1760 donne Georgius. Joanes Georgius dans l’arbre de Benoît Fichet. Son épouse Anna Maria et lui pourraient être les grands-parents communs de Magnus Späth et de Theresia Suhm.'),
    (969451,969344,True,'Anna Maria','KAUFFEISEN','F',None,('9 OCT 1814',S),'','SKG2 SKG31 SKG32 SKG33 SKG71 SKG73 SKG82 SKG97 SKG98 SKG95 SKG100 SKG107 SKG110 WSGQ5','Le registre de Gengenbach appelle la veuve de Georg Suhm « M. Anna Kaufeisen ». Morte à trois heures de l’après-midi à 75 ans selon le curé. Michael Suhm figure en tête des témoins. Benoît Fichet propose 1737 pour sa naissance et le 18 février 1760 pour ses noces à Gengenbach. D’autres arbres lui attribuent le baptême de 1741. Seule l’année du mariage est recoupée par les relevés. Sa sœur présumée, Maria Anna, se serait mariée un an avant elle.'),
    (969452,969345,True,'Josephus','SPETH','M',None,None,'','SKG27 SKG29 SKG30 SKG43 SKG74 SKG8 SKG81 SKG92','La forme Speth figure dans les relevés de Gengenbach. La même famille pourrait apparaître sous les graphies Spath, Spaeth et Späth. Père possible du cultivateur Michael Späth de Haigerach.'),
    (969453,969344,True,'Maria Anna','KAUFFEISEN','F',None,None,'','SKG28 SKG29 SKG32 SKG33 SKG71 SKG74 SKG81 SKG93 SKG97 SKG98 SKG111','Épouse de Josephus Speth. L’arbre de Benoît Fichet associe cette Maria Anna au baptême de 1741 et au mariage du 19 février 1759. Le relevé recoupe l’année du mariage. Marianne Barth rattache à ce mariage la fille née en 1737. L’identification du baptême reste à vérifier.'),
    (969454,None,False,'Johannes','SUHM','M',None,None,'','SKG19 SKG20 SKG26 SKG22 SKG73 SKG85 SKG86','Joannis, dans la recherche sur le mariage de Georgius en 1760. Des arbres proposent un mariage en 1725 avec Anna Catharina Wussler. L’arbre de Benoît Fichet lui attribue les années 1703 à 1773. Le rapprochement reste à vérifier.'),
    (969455,None,False,'Catharina','WUSLER','F',None,None,'','SKG20 SKG21 SKG26 SKG22 SKG73 SKG85 SKG86','Le nom de la mère du marié de 1760 ressort sous Wusler avec un seul s. Deux arbres proposent Anna Catharina Wussler, née en 1707 et morte en 1757, à Schwärzenbach. On ignore encore si elle est apparentée aux Wüßler de la branche d’Anna.'),
    (969456,969346,True,'Laurentius','KAUFFEISEN','M',None,None,'','SKG34 SKG46 SKG47 SKG48 SKG49 SKG71 SKG28 SKG31 SKG94 SKG109','Laurenty dans l’arbre de Benoît Fichet, qui le fait vivre du 31 juillet 1697 au 27 novembre 1763. Le mariage de 1734 à Gengenbach concorde avec le prénom de Christina et les noms de ses deux parents. Les dates précises restent à contrôler.'),
    (969457,969347,True,'Christina','GEORGER','F',None,None,'','SKG34 SKG46 SKG28 SKG31 SKG71 SKG72 SKG75 SKG76 SKG77 SKG90 SKG93 SKG94 SKG95 SKG96 SKG104 SKG106 SKG107 SKG108','Christina Georger dans le relevé de son mariage de 1734. Le mariage de Maria Anna en 1759 répond à la forme Jerger. Celui d’Anna Maria en 1760 donne Goerger. Benoît Fichet la nomme Jorger et la fait vivre du 9 février 1713 au 14 octobre 1768. L’orthographe et les deux dates restent à vérifier sur les actes.'),
    (969458,None,False,'Jacobus','SPETH','M',None,None,'','SKG27 SKG43 SKG44 SKG45 SKG83 SKG92','Père possible de Josephus. Le mariage de son fils présumé en 1759 répond à la recherche sous Jacobi. Une union avec une Catharina apparaît dans la même paroisse en 1728.'),
    (969459,None,False,'Catharina','HERMANN','F',None,None,'','SKG43 SKG44 SKG45 SKG84 SKG92','Épouse possible de Jacobus Speth et mère présumée de Josephus. La recherche sur le mariage de Josephus en 1759 retrouve le nom Hermann proposé par Benoît Fichet, qui donne le 21 décembre 1773 pour son décès.'),
    (969460,None,False,'Albertus','KAUFFEISEN','M',None,None,'','SKG46 SKG47 SKG49 SKG51 SKG53 SKG69 SKG71 SKG97','Alberti dans les relevés du mariage de Laurentius. Un arbre propose une naissance en 1664, une union avec Catharina Oehler en 1689 et un décès le 30 janvier 1738. Ces dates demandent à être contrôlées.'),
    (969461,None,False,'Catharina','OEHLER','F',None,None,'','SKG46 SKG47 SKG48 SKG51 SKG54 SKG70 SKG71 SKG97 SKG99 SKG114 SKG115','La mère présumée de Laurentius apparaît sous la forme latine Catharinae Oehler. Benoît Fichet situe sa naissance vers 1665 à Nordrach et son décès au 3 avril 1729. Marianne Barth propose le 2 novembre 1671 pour sa naissance.'),
])
unions.extend([
    (969341,969450,969451,'1760',G,'SKG1 SKG2 SKG26 SKG31 SKG73 SKG100 WSGQ5'),
    (969342,969452,969453,'1759',G,'SKG27 SKG28 SKG29 SKG43 SKG74'),
    (969343,969454,969455,None,None,'SKG26 SKG22 SKG73 SKG85 SKG86'),
    (969344,969456,969457,'1734',G,'SKG34 SKG46 SKG47 SKG71 SKG72 SKG94 SKG109 SKG104'),
    (969345,969458,969459,None,None,'SKG43 SKG44 SKG45 SKG92 SKG83 SKG84'),
    (969346,969460,969461,None,None,'SKG46 SKG47 SKG48 SKG49 SKG69 SKG70 SKG97'),
])

# Les trois enfants dont le prénom inclut Anna conservent leurs propres fiches.
# Les millésimes des seuls arbres restent en note, sans événement civil.
people.extend([
    (969462,969341,True,'Maria Anna Helena','SUHM','F',None,None,'','SKG17 SKG38 SKG73','L’arbre de Benoît Fichet la place en 1761, l’année qui suit le mariage présumé de ses parents.'),
    (969463,969341,True,'Maria Agatha','SUHM','F',None,None,'','SKG17 SKG38 SKG73','Dans l’arbre de Benoît Fichet, elle vient après Maria Anna Helena, en 1763. Les baptêmes des deux sœurs restent à retrouver.'),
    (969464,969341,False,'Lorenz','SUHM','M',None,('5 JAN 1824',S),'','WSGQ5 WSGQ6 WSGQ7 SKG17 SKG38 SKG73 SKG100','À son décès, le curé nomme son père Georg et sa mère M. Anna Kaufeisen. Il lui donne 60 ans. Laurentius dans l’arbre de Benoît Fichet, né selon lui le 26 juillet 1765. Cette date donnerait 58 ans révolus.'),
    (969465,969341,True,'Walburga','SUHM','F',('28 APR 1776',''),('25 APR 1847',O),'','WSGQ8 WSGQ9 SKG14 SKG17 SKG38 SKG39 SKG73','À Ohlsbach, le décès de la veuve de Martin Horn donne aussi sa date de naissance. Le mariage d’une Walburga ressort dans les relevés avec les critères Georgii et Kaufeisen. Ses parents restent à confirmer.'),
    (969466,969341,True,'Maria Magdalena','SUHM','F',None,None,'','SKG17 SKG38 SKG73','L’arbre de Benoît Fichet la place en 1778 après Walburga. Filiation et année à vérifier.'),
    (969467,969341,True,'Josephus Benedictus','SUHM','M',None,None,'','SKG17 SKG38 SKG73','L’arbre de Benoît Fichet le situe en 1781. Un autre enfant y porte le second prénom Benedictus trois ans plus tard.'),
    (969468,None,False,'Franciscus Benedictus','SUHM','M',None,None,'','WSGQ10 SKG112 WSGQ48 SKG17 SKG38 SKG73','Renvoi à une identification possible. Benoît Fichet donne à Franciscus Benedictus les mêmes jours de naissance et de décès que ceux de Michael Suhm. L’acte de décès nomme uniquement Michael. Les deux mentions ne sont plus comptées comme deux enfants de Georg et Anna.'),
    (969469,969341,True,'Catharina','SUHM','F',None,None,'','SKG14 SKG39 SKG17','Catharinam dans les relevés de mariages de la période 1780 à 1800. Elle répond aux critères Georgii et Kaufeisen mais manque dans la liste des huit enfants de l’arbre. Son appartenance à la fratrie est particulièrement incertaine.'),
    (969470,969344,True,'Marie Anna','KAUFFEISEN','F',None,None,'','SKG33 SKG71 SKG72','L’arbre de Benoît Fichet place cette enfant avant 1735. On ne la confond ni avec Anna Maria, épouse de Georgius Suhm, ni avec Maria Anna, épouse de Josephus Speth.'),
    (969471,969344,True,'Joannes Jacobus','KAUFFEISEN','M',None,None,'','SKG33 SKG71 SKG72','Le premier garçon signalé dans l’arbre, situé en 1735. Le baptême reste à lire.'),
    (969472,969344,True,'Joannes','KAUFFEISEN','M',None,None,'','SKG33 SKG71 SKG72','L’arbre de Benoît Fichet le place en 1739, entre les deux sœurs présumées qui se marieront en 1759 et 1760.'),
    (969473,969344,True,'Maria Catharina','KAUFFEISEN','F',None,None,'','SKG33 SKG71 SKG72','La plus jeune des six enfants proposés dans l’arbre de Benoît Fichet, située en 1743. Année et filiation à vérifier.'),
])
order[969344]=[969470,969471,969451,969472,969453,969473]


people.extend([
    (969474,None,False,'Johannes Jacobus','GEORGER','M',None,None,'','SKG104 SKG101 SKG106 SKG75','Joannis Jacobi Georger dans la recherche sur le mariage de Christina en 1734. Jean Jacob Jorger dans l’arbre de Benoît Fichet, né le 25 mai 1676 selon lui. Le rapprochement avec l’époux de Suzanne Marxin reste à vérifier.'),
    (969475,None,False,'Susanna','MERX','F',None,None,'','SKG104 SKG105 SKG106 SKG103 SKG87','Le relevé de Gengenbach cite Susannae Merx comme mère en 1734. La fiche de Suzanne Marxin, née avant 1680 à Sonderbach et morte le 17 mars 1763 à Haiguerach selon Benoît Fichet, pourrait la concerner.'),
])
unions.append((969347,969474,969475,None,None,'SKG104 SKG105 SKG106 SKG75 SKG87'))
death_refs[969451]=['SKG100','SKG110']
events[969451]=[('BURI','11 OCT 1814',G,['SKG100'])]

# Deux familles de la vallée. Dans l’acte de décès de Lorenz, le curé
# nomme expressément les parents. Pour les deux Michael le lien reste indirect.
people.extend([
    (969476,None,False,'Cäcilia','ARMBRUSTER','F',None,None,'','WAI31 WSGQ4 WSGQ1','Déjà veuve, elle épouse Michael Späth le 2 décembre 1844 à Gengenbach. Son nom est repris dans l’acte de décès de Michael en janvier 1850. Le registre de mariage la dit née en 1798.'),
    (969477,None,False,'Martin','HORN','M',None,('BEF 25 APR 1847',''),'','WSGQ8 WSGQ9','Walburga Suhm est déjà sa veuve à sa mort à Ohlsbach.'),
    (969478,969312,False,'Georg','SUHM','M',('24 APR 1823',R),None,'Cultivateur','WSGQ13 WSGQ14 WSGQ23 WSGQ24','Le registre reprend sa date de naissance le jour de son mariage avec Cunegund Braun. Sa sœur Magdalena se marie juste après lui, sur la même page.'),
    (969479,969312,False,'M. Anna','SUHM','F',('28 MAY 1824',S),('13 JUN 1824',S),'','WSGQ15 WSGQ16 WSGQ21 WSGQ6','Baptisée le lendemain de sa naissance, elle meurt le 13 juin à six heures du matin, à seize jours. Le registre de décès précise la fonction de son père à Reichenbach.'),
    (969480,969312,False,'Joseph','SUHM','M',('3 MAY 1825',S),None,'','WSGQ17 WSGQ18','Josef dans la table. À son baptême le 4 mai, il a pour parrain Martin Bruder et pour marraine Jakobina Späth, de Haigerach.'),
    (969481,969312,False,'Magdalena','SUHM','F',('17 JUL 1826',R),None,'','WSGQ19 WSGQ20 WSGQ23 WSGQ24','Fille de Kreszentia Späth. Son père Michael avait perdu sa première épouse, elle aussi appelée Magdalena, sept ans avant la naissance de la petite fille. En 1847, Magnus Späth figure parmi ses témoins.'),
    (969482,969352,False,'Cunegund','BRAUN','F',('27 FEB 1823',''),None,'','WSGQ23 WSGQ24','L’acte du 28 janvier 1847 donne le jour de sa naissance. La table de l’année mentionne aussi une Magdalena Braun mariée à un Georg Suhm sur une autre page.'),
    (969483,969353,False,'Heinrich','WÜSSLER','M',('13 DEC 1821',S),None,'Cultivateur','WSGQ25 WSGQ26 WSGQ23 WSGQ24 BLB36 BLB37 WSGQ55','Le jour de naissance se lit plus facilement au mariage qu’au baptême. Georg Wüßler de Mittelbach est présent aux deux occasions. Heinrich épouse Magdalena Suhm le jour où Georg, le frère de Magdalena, épouse Cunegund Braun.'),
    (969484,None,False,'Johann','BRAUN','M',None,None,'Cultivateur','WSGQ23','Cultivateur d’Ohlsbach cité au mariage de sa fille Cunegund.'),
    (969485,None,False,'Franziska','HURST','F',None,None,'','WSGQ23','Son nom figure avec celui de Johann Braun au mariage de Cunegund, à Gengenbach en 1847.'),
    (969486,969354,False,'Jakob','WÜSSLER','M',None,('15 JUN 1867',S),'Cultivateur','BLB36 BLB37 BLB38 BLB39 BLB40 WSGQ25 WSGQ23 WSGQ30 WSGQ54 WSGQ55','Époux d’Anastasia, père de Heinrich. Le cultivateur du même nom qui déclare un vol de toile en 1826 habite le même hameau.'),
    (969487,969355,False,'Anastasia','MAILE','F',None,None,'','BLB36 BLB37 BLB38 WSGQ25 WSGQ23 WSGQ54 WSGQ55','Anastasia Maile dans le relevé de naissance de son fils Heinrich en 1821. Le nom est aussi lisible au mariage de Heinrich et au décès de Jakob en 1867.'),
    (969490,None,False,'Joseph','MAILE','M',None,None,'','BLB36 BLB37 WSGQ54','Père d’Anastasia selon son mariage à Gengenbach. Son nom est transcrit ici comme celui de sa fille dans le relevé de 1821.'),
    (969491,None,False,'Catharina','ARMBRUSTER','F',None,None,'','BLB36 BLB37','Mère d’Anastasia Maile. Le nom de famille est à lire sur la page qui suit le début de l’acte de mariage.'),
    (969488,None,False,'Heinrich','WÜSSLER','M',None,('5 SEP 1827',S),'Cultivateur','BLB37 WSGQ25 WSGQ60 WSGQ61 WSGQ58 WSGQ64','Père de Jakob d’après le mariage de 1821. Le fils de Jakob, né en décembre de la même année, porte aussi le prénom Heinrich.'),
    (969489,None,False,'Agatha','WÜSSLER','F',None,('5 MAR 1838',S),'','BLB37 WSGQ25 WSGQ58 WSGQ59 WSGQ60 WSGQ62 WSGQ63','Veuve de Heinrich, elle meurt à 75 ans. Jakob Wüßler est témoin. Il porte le nom de son fils. Une Agatha Wüßler, fille célibataire de Heinrich, est présente au baptême du petit-fils. Ce sont deux mentions à distinguer.'),
])
unions.extend([
    (969348,969320,969476,'2 DEC 1844',G,'WAI31 WSGQ4 WSGQ1 RWG25 RWG26'),
    (969349,969477,969465,None,None,'WSGQ8 WSGQ9'),
    (969350,969478,969482,'28 JAN 1847',G,'WSGQ23 WSGQ24 WSGQ13'),
    (969351,969483,969481,'28 JAN 1847',G,'WSGQ23 WSGQ24 WSGQ19 WSGQ25'),
    (969352,969484,969485,None,None,'WSGQ23'),
    (969353,969486,969487,'19 FEB 1821',G,'BLB36 BLB37 WSGQ25 WSGQ54 BLB38'),
    (969354,969488,969489,None,None,'BLB37 WSGQ60 WSGQ58'),
    (969355,969490,969491,None,None,'BLB37'),
])
relations.append((969468,969322,'Identité possible','Identité possible','WSGQ10 WSGQ12 WSGQ48 SKG112'))
birth_refs.update({
    969320:['WAI31','WSGQ1'], 969322:['WSGQ48'], 969465:['WSGQ8'],
    969478:['WSGQ13','WSGQ14','WSGQ23'], 969479:['WSGQ15','WSGQ16'],
    969480:['WSGQ17','WSGQ18'], 969481:['WSGQ19','WSGQ20','WSGQ23'],
    969482:['WSGQ23'], 969483:['WSGQ23','WSGQ25','WSGQ26'],
})
death_refs.update({
    969320:['WSGQ1','WSGQ2'], 969322:['WSGQ48','WSGQ49'], 969464:['WSGQ5','WSGQ6'],
    969488:['WSGQ60','WSGQ61'], 969489:['WSGQ58','WSGQ59'],
    969465:['WSGQ8'], 969477:['WSGQ8'], 969479:['WSGQ21','WSGQ6'], 969486:['BLB38','BLB39'],
})
events.update({
    969322:[('BURI','24 FEB 1851',G,['WSGQ48'])],
    969464:[('BURI','7 JAN 1824',G,['WSGQ5'])],
    969478:[('BAPM','25 APR 1823',G,['WSGQ13'])],
    969479:[('BAPM','29 MAY 1824',G,['WSGQ15']),('BURI','15 JUN 1824',G,['WSGQ21'])],
    969480:[('BAPM','4 MAY 1825',G,['WSGQ17'])],
    969481:[('BAPM','18 JUL 1826',G,['WSGQ19'])],
    969488:[('BURI','7 SEP 1827',G,['WSGQ60'])],
    969486:[('BURI','17 JUN 1867',G,['BLB38'])],
})

# Les aînés de Franziska et Theresia, dans les doubles de Gengenbach.
people.extend([
    (969590,969302,False,'Laurentius','SPÄTH','M',('1 AUG 1833',H),None,'','HGA1 HGA2 BWJ12 HSF5','Le curé écrit Laurentius dans le registre. La table de 1833 le nomme Lorenz et renvoie à la page 28 du même volume.'),
    (969591,969302,False,'Jakobina','SPÄTH','F',('14 APR 1835',H),None,'','HGA3 HGA4 BWJ12 HSF5','Née à huit heures du matin, elle est baptisée le soir même. Sa marraine, Jakobina Späth, épouse de Theodor Brüderle, est la sœur de son père.'),
    (969592,969302,False,'Magdalena','SPÄTH','F',('3 MAY 1837',H),None,'','HGA5 HGA6 BWJ12 HGA1 HGA3','Née à quatre heures du matin et baptisée à midi. Les noms de Michael Späth et de Jakobina Späth reviennent au bas de son acte comme aux baptêmes de Laurentius et de Jakobina.'),
])
order[969302]=[969590,969591,969592,969324,969300]
birth_refs.update({
    969590:['HGA1','HGA2'], 969591:['HGA3','HGA4'], 969592:['HGA5','HGA6'],
    969324:['BWJ9','WAI23'], 969300:['BWJ4','BGW2'],
})
events.update({
    969590:[('BAPM','1 AUG 1833',G,['HGA1'])],
    969591:[('BAPM','14 APR 1835',G,['HGA3'])],
    969592:[('BAPM','3 MAY 1837',G,['HGA5'])],
})

