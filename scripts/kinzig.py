"""Les foyers des deux pistes badoises de Rose. Aucun numéro Sosa n’est attribué ici.

Les familles ont leurs propres preuves. Les identifications de Georg, d’Anna et de
ses éventuelles sœurs sont des rapprochements à vérifier. Les actes de Bade et les hypothèses tirées des relevés et arbres
distinguent les générations à confirmer. Les associations vers 26 et 27 restent conditionnelles.
"""
HO = 'Hinterohlsbach, Bade, Allemagne'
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
    (969303,969300,False,'Georg','WALTER','M',('27 APR 1869',B),None,'','BGW1 BGW2 RHG242 RHG138 RWG1 RWG2 RWG3 BLB16 BLB1 WUS2','Baptisé le 29 avril. Son parrain est un cultivateur du village du même nom. Le décès n° 18 de 1869 concerne Franz, âgé de 76 ans. Le lien avec le mineur de Merlebach, père présumé de Rose, reste à établir.'),
    (969304,969300,True,'Seraphine','WALTER','F',('10 MAR 1874',B),None,'Ouvrière à la fabrique de cigares de Gengenbach','VWL8 VWL9 VWL2 VWL4 VWL5 VWL6 VOG14 VWS1 VWS2 VWS3 WSM1 WSM2 VWS4 VWS5 VWS6 VWS7 VWS8 VWS9 VWS10 VWS11 VWS12 VWS13 VWS14 VWS15 VWS16 VWS17 VWS18 VWS19 VWS20 VWS21 VWS22 VWS23','Serafine dans le journal qui annonce ses 80 ans, Seraphina dans le relevé de baptême. En 1954, elle habite Brückenhäuser 28 à Gengenbach. Le 13 mars, elle fait publier ses remerciements pour les vœux et les cadeaux reçus. Le journal annonce ses 81 ans le 10 mars 1955. Mariée à Valentin Lehmann, elle a un fils marié dans la ville. La filiation repose sur les filtres des deux index. Elle entre à treize ans à la fabrique de cigares de Gengenbach. Son portrait d’anniversaire précise qu’elle y a travaillé pendant des décennies. À distinguer de Serafine Walter née Walter. Cette dernière apparaît dans les décès de mars 1954 de Berghaupten à 75 ans et demi, puis dans les offices du mois suivant. La date du 20 septembre 1878, déduite du journal de 1953, concerne son homonyme de Heiligenreute. Dans les originaux de 1950, 1951 et 1952, elle fête 76, 77 puis 78 ans le 10 mars. Le texte automatique du Kinzig-Bote se trompe sur l’âge en 1950 et sur le jour en 1951. Les annonces de deux journaux peuvent provenir d’une même liste.'),
    (969305,969300,True,'Louise','WALTER','F',('1880',''),None,'','VWL7 VWL5 RHG155 RHG156','Une entrée de 1880 apparaît dans les baptêmes avec les noms des deux parents recherchés. Son lieu exact et sa filiation attendent la lecture du registre.'),
    (969306,969334,True,'Franz Xaver','VOLLMER','M',('1854',''),('1909',''),'Cultivateur et marchand de bois','VOG0 VOG1 VWL19 VWL3 VWL20 VWL21 VWL22 VWL35 VWL36 VWL32 VWL33','La presse le prénomme Franz. L’index du mariage donne Franz Xaver, né en 1854. Le baptême du 9 octobre à Gengenbach est probablement le sien. La date complète reste à vérifier avec l’acte de mariage.'),
    (969307,969301,False,'Franz Xaver','VOLLMER','M',None,('1925',''),'','VOG0 VOG1 VWL10 VWL11 VOG14 VWL28 VWL29','Fils unique de Franziska. Selon son portrait de 1953, Franz a succombé aux suites de la guerre. L’état civil publié à la mort de sa femme Marie donne aussi son second prénom, Xaver, comme celui de son père.'),
    (969308,None,False,'Marie','BRUDER','F',None,('28 SEP 1954',G),'Cultivatrice','VOG14 VOG15 VWL10 VWL11 VWL15 VWL17 VOG0','La belle-fille de Franziska Walter est morte à 65 ans, à dix-neuf heures. Le faire-part mentionne son fils Otto parmi les disparus. Dans les annonces paroissiales, Marie est aussi appelée Maria.'),
    (969309,969303,False,'Otto','VOLLMER','M',None,None,'Soldat','VOG15 VOG0 VWL12 VWL13 VWL14','Le 30 septembre 1954, l’avis de décès de sa mère Marie le donne disparu en Russie. Trois annonces d’offices pour un soldat disparu du même nom concordent. La famille avait perdu un autre garçon en bas âge.'),
    (969310,969430,True,'Valentin','LEHMANN','M',None,None,'Affûteur de scies','VWL8 VWL9 VWL4 WSM3 WSM4 WSM5 WSM6 WSM7 WSM8 WSM9 WSM10 VWS24 VWS25 KLS14 KLS15 KLS1','Le portrait publié pour les 80 ans de Serafine donne le 8 octobre 1899 pour date de leur mariage et cite un fils à Gengenbach. Les rubriques d’anniversaires situent la naissance du Valentin Lehmann des Brückenhäuser le 7 janvier 1877. Le quartier est celui de Serafine. Il manque le nom de son épouse dans les annonces pour retenir cette date. Le baptême indexé en 1877 et le mariage de 1899 avec Seraphine Walter ressortent tous deux avec Karl comme prénom du père et Suhm comme nom de la mère. Les filtres ne donnent pas la date complète ni la transcription des actes. Le prénom de la mère concorde aussi, Caroline au baptême et Karoline au mariage. Le couple marié à Gengenbach en 1869 est donc proposé comme parents de Valentin. Il reste à vérifier la filiation sur les actes de 1877 et de 1899.'),

    (969346,None,False,'Johann Paul','VOLLMER','M',('10 JUL 1829','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','VWL32 VWL33 VWL34 VWL37 VWL20 VWL36 SVL2 RHG119','Le premier mariage de 1853 à Gengenbach occupe deux pages. En octobre 1854, un Paul Vollmer et Anna Maria Suhm ont un fils, Franz Xaver. La table de 1829 renvoie à la page 23. Le n° 111 distingue sa naissance, le 10 juillet, de son baptême, le 13.'),
    (969347,969435,False,'Anna Maria','SUHM','F',('29 MAR 1826','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','VWL33 VWL32 VWL37 VWL20 VWL22 SVL1 WSGQ20 SHT9 KLS10 KLS8','M. Anna à sa naissance, Maria Anna au mariage et Anna Maria dans le relevé. La date du 29 mars 1826, Benedict Suhm et Theresia Geiger permettent de la reconnaître. Elle est la cousine germaine de Karoline Suhm par leurs pères. Le lien avec les Suhm de Haigerach reste à établir.'),

    # Deux couples à Berghaupten, deux autres à Haigerach et Schwärzenbach.
    (969311,None,False,'Joseph','WALTER','M',None,None,'Cultivateur','BWJ10 BGE1 BGE5 BWJ11 RHG161 RHG162 RHG124 RHG176 RHG259 RHG266 AMW2','Deux de ses fils se marient le même matin à Berghaupten, le 5 février 1821. Franziska se marie en 1825, puis Maria Anna et Joseph le même jour en 1826. On ignore s’il est aussi le veuf qui épouse Agnes Schmid en 1818. Le remariage de Georg à Gengenbach en 1861 rappelle qu’il était citoyen et cultivateur à Berghaupten.'),
    (969312,None,False,'Viktoria','GEPPERT','F',None,('BEF 5 FEB 1821',''),'','BWJ10 BGE1 BGE5 BGE7 RHG161 RHG162 RHG124 RHG176 RHG259 RHG267 RHG268 AMW2','Déjà décédée au mariage de ses fils Georg et Anton. Un témoin porte son nom de naissance, Franz Geppert. Le registre ne précise pas leur parenté. Quarante ans après le premier mariage, le nom de la mère de Georg reparaît sous la forme Göppert.'),
    (969313,969304,False,'Georg','WALTER','M',('17 APR 1795',''),('26 MAY 1866',G),'Exploitant de la scierie municipale','BGE1 BGE5 BGE6 BWJ10 RHG77 RHG78 RHG79 HAG1 RHG105 RHG109 RHG111 RHG113 RHG115 RHG117 RHG120 RHG133 RHG259 RHG261 AMW1 AMW2 AMW3 AMW4 AMW5 AMW6 AMW7 AMW8 AMW11 AMW13 AMW285 AMW286','À 26 ans, il épouse Franziska Schirmeier à Berghaupten. Son frère Anton se marie à la même heure. Citoyen de Berghaupten, il prend à ferme la scierie de la ville de Gengenbach. Le baptême de Joannes Georgius indexé en 1795 concorde avec l’âge au mariage. Le registre de Zunsweier inscrit le scieur de Berghaupten comme créancier de 300 florins en décembre 1830. Veuf en décembre 1860, il épouse Ottilia Kälble le 18 juillet 1861. Ce second acte donne sa date de naissance et ses parents. Le jour se lit 17 par comparaison avec le mariage précédent. Il meurt à Gengenbach à 71 ans, à dix-sept heures trente.'),
    (969314,None,False,'Johannes','BRÜDERLE','M',None,('BEF 5 FEB 1821',''),'','BWJ10 BGE2 BGE8 BGE9','Père de Barbara et de Zözilia. Au mariage de Barbara en 1821, elle a déjà perdu ses deux parents.'),
    (969315,None,False,'Ursula','BILLIAN','F',None,('BEF 5 FEB 1821',''),'','BWJ10 BGE2 BGE8 BGE9 AMW156 AMW157 AMW222 AMW248 AMW249 AMW250','Le mariage de Zözilia nomme deux Ursula. La mère de la mariée est née Billian et celle du marié est née Walter. Un Michael Billian se retrouve à la fois dans les écritures de tutelle de 1820 et au mariage de Zözilia en 1827. Son degré de parenté avec Ursula est inconnu.'),
    (969316,969305,False,'Zözilia','BRÜDERLE','F',None,None,'','BGE2 BGE3 BGE8 BWJ10 AMW156 AMW157','Son mariage du 16 juillet 1827 confirme les noms des parents de sa sœur Barbara. Michael Billian figure au mariage. Le 10 août 1820, un tailleur du même nom se trouve en regard de Cäcilia Brüderle dans une inscription de tutelle. Rapprochement à vérifier.'),
    (969317,None,False,'Georg','EHRET','M',None,None,'','BGE2 BGE3 BGE8','Fils de Johannes Ehret et d’Ursula Walter. La parenté éventuelle de celle-ci avec Anton Walter reste à établir.'),
    (969318,969307,False,'Magnus','SPÄTH','M',None,None,'Cultivateur','BWJ12 BWJ4 BWJ9 RWG15 RWG16 RWG25 HGA1 HGA3 HGA5 WAP69 RHG102 RHG103 RHG93 RHG88 RHG87','Cultivateur à Haigerach puis à Berghaupten. Une dispense pour parenté au deuxième degré est mentionnée dans le mariage. Sa mère et sa femme s’appellent toutes deux Theresia Suhm. Le bulletin diocésain de 1886 signale son don de cent marks pour une messe anniversaire.'),
    (969319,969308,False,'Theresia','SUHM','F',None,('8 APR 1864',B),'','RWG16 RWG17 BWJ12 GSU8 GSU1 HSF1 HGA1 HGA3 HGA5 BWJ9 BWJ4 WAP69','Le registre lui donne 58 ans. Son père, Michael Suhm, est le cultivateur de Schwärzenbach qui épouse en secondes noces Kreszentia, sœur de Magnus.'),
    (969320,969342,True,'Michael','SPÄTH','M',('29 SEP 1773',''),('8 JAN 1850',H),'Cultivateur','WAI31 WSGQ4 WSGQ1 WSGQ2 RWG25 RWG26 BWJ12 RHG97 RHG98 RHG99 HSF1 HSF3 HSF5 HSF8 HSF10 RWG22 SKG8 SKG9 SKG10 SKG80 SKG81 SKG43 SKG113','À Haigerach, sept de ses enfants apparaissent dans les registres de Gengenbach et de Nordrach. Veuf de Theresia Suhm, il se remarie avec Cäcilia Armbruster. Le remariage et le décès donnent le même jour de naissance. Le relevé du mariage de 1795 indique comme parents possibles Josephus Speth et Maria Anna Kauffeisen.'),
    (969321,969341,True,'Theresia','SUHM','F',None,('12 JAN 1837',H),'','RWG25 RWG26 BWJ12 HSF1 HSF3 HSF5 HSF8 HSF10 RWG22 SKG5 SKG6 SKG7 SKG15 SKG79 SKG73','Benoît Fichet donne le 13 octobre 1769 pour sa naissance, ce qui ferait 67 ans révolus à sa mort. Le mariage de 1795 renvoie à Georgius Suhm et à une Kaufeisen. Morte à 68 ans à trois heures et demie du matin. Le registre cite son mari Michael et un témoin nommé Magnus Späth, du même hameau.'),
    (969322,969341,True,'Michael','SUHM','M',('18 SEP 1784',''),('21 FEB 1851',S),'Cultivateur et Vogt à Reichenbach','GSU1 BWJ12 RWG16 HSF1 RWG22 SKG11 SKG12 SKG13 SKG17 SKG100 SKG112 WSGQ48 WSGQ49 WSGQ13 WSGQ15 WSGQ21 WSGQ17 WSGQ19 GBSU4 GBSU1 GBSU3 WSGQ10 WSGQ50 RHG45 RHG49 RHG56 RHG41 RHG47','Parrain de Felix Späth en 1813. En 1814, le prêtre nomme Michael Suhm avec le titre de Bürgermeister. En 1823, au baptême de Magdalena Wöhle, le même nom est suivi de celui de Vogt. Devenu veuf, il épouse Kreszentia, sœur de son filleul. Les actes de 1823 à 1826 le disent Vogt à Reichenbach. Aux baptêmes de Martin en 1827, de Wilhelm en 1830 et de Michael en 1832, le prêtre le désigne comme cultivateur à Schwärzenbach. En 1851, il est encore désigné comme le mari de Kreszentia. Le mariage de 1805 suggère les mêmes parents que pour Theresia, la mère de Magnus. Les prénoms proposés dans les arbres divergent.'),
    (969323,969379,True,'Magdalena','BAYER','F',None,('21 JUN 1819',S),'','GSU1 GSU2 GSU8 BWJ12 GSU14 GSU15 RHG1 RHG2 RHG3 RHG23','Morte à 41 ans. La lecture Bayer vient du relevé de mariage de sa fille. Le manuscrit peut aussi se lire Breyer. Le relevé du mariage de 1805 répond aux noms Mathias Bayer et Anna Maria pour ses parents. La filiation reste à vérifier et le nom de sa mère est inconnu.'),
    (969324,969302,False,'Franziska','SPÄTH','F',('2 JUN 1839',H),None,'','BWJ9 BGW3 BGW2 VWL1 RWG7 WAI23 HSF10','Elle porte le prénom de sa marraine, Franziska Wüßler. En 1859, elle épouse Georg Walter quelques semaines avant le mariage de sa sœur Theresia. Marraine de deux de ses nièces, elle donne son prénom à celle de 1863.'),
    (969325,None,False,'Georg','WALTER','M',None,None,'Cultivateur','BGW3 RWG5 RWG7 RWG10 VWL1 BGW1 KWA6 WKG1 GWB4','Fils de Martin, époux de Franziska Späth. Le n° 13 du 8 juin 1835 donne les mêmes noms de parents que le mariage. Le jour indiqué au mariage est difficile à lire. Ce rapprochement reste à vérifier. À distinguer du mineur Georg, époux de Karolina Biedermann. Le baptême de son neveu en 1869 ne précise pas si le parrain du même nom est bien lui.'),
    (969326,969309,False,'Caroline','WALTER','F',('5 NOV 1860',B),None,'','BLB31 BLB32 BGW2 BGW3','Sa tante Theresia Späth est sa marraine. Le curé l’identifie par le nom de Johann Walter, son mari.'),
    (969327,969309,False,'Carl Franz','WALTER','M',('28 JAN 1862',B),None,'','RWG10 RWG11 BGW2 BGW3','Au baptême de Carl Franz, sa marraine est la même que celle de Caroline et de Magnus.'),
    (969328,969309,False,'Magnus','WALTER','M',('22 SEP 1866',B),None,'','RWG5 RWG6 BGW2 BGW3','Né à treize heures, il porte le prénom de son grand-père maternel. Sa tante Theresia est sa marraine.'),
    (969329,969007,False,'Joseph','WALTER','M',('4 SEP 1822',B),('20 DEC 1843','Hagenbach, Zunsweier, Bade, Allemagne'),'Mineur','HAG1 HAG2 HAG3 HAG4 HAG5 HAG6 HAG7 BGE1','Sa marraine Franziska est l’épouse de son oncle Georg Walter. Il meurt lors de l’explosion de grisou à la mine de Hagenbach. Son corps n’est remonté que le 22 février 1844. L’acte de sépulture lui donne 22 ans, le baptême en indique 21 révolus.'),
    (969330,969007,False,'Xaver','WALTER','M',('8 SEP 1833',B),None,'','GWB6 BWJ10 GWB1 BWJ1','Le registre de Berghaupten inscrit sa naissance au n° 16 entre celles de Franziska et de Johann.'),
    (969331,969007,False,'Theresia','WALTER','F',('15 AUG 1841',B),None,'','BWJ3 RWG9 BWJ1 BWJ4','Sœur de Johann et de Franziska. En novembre 1863, quelques mois après la naissance de sa nièce Franziska, elle a un fils, Sebastian.'),
    (969332,969310,False,'Sebastian','WALTER','M',('9 NOV 1863',B),None,'','RWG9 BWJ3','Le registre nomme sa mère et ses deux grands-parents maternels, Anton Walter et Barbara Brüderle, déjà morts.'),
    (969333,969378,False,'Karolina','BIEDERMANN','F',('8 SEP 1824',B),('BEF 23 APR 1884',''),'','GWB8 GWB10 GWB11 GWB15 WAP70 RHG216 RHG217','Fille de Martin Biedermann et de Catharina Armbruster. La naissance de Sophia en 1841 nomme ses parents et sa sœur Theresia. En 1884, le bulletin du diocèse mentionne le don de cent marks fait par son mari pour une messe à sa mémoire.'),
    (969334,969311,False,'Luise Wilhelmine','WALTER','F',('27 NOV 1847',B),None,'','GWB12 GWB8 GWB9','Le prénom est suivi en marge du nom Biedermann. Le curé y ajoute le mariage des parents et le nom Walter.'),
    (969335,969311,False,'Euphrosina','WALTER','F',('31 JAN 1859',B),None,'','GWB13 GWB14 GWB8 BGW3','Née à dix-huit heures trente, le soir même où un autre Georg Walter, fils de Martin, se marie à Berghaupten.'),

    # Frères et sœurs de Magnus Späth
    (969336,969307,False,'Felix','SPÄTH','M',('29 AUG 1813',H),('7 SEP 1813',H),'','RWG22 RWG23 RWG28 RWG29','Mort à neuf jours. Michael Suhm de Schwärzenbach, son parrain, est aussi témoin à son décès.'),
    (969337,969307,False,'Joseph','SPÄTH','M',None,('31 DEC 1818',H),'','HSF3 HSF4','Mort à 21 ans le dernier jour de l’année. Son inhumation a lieu le 2 janvier 1819.'),
    (969338,969307,False,'Kreszentia','SPÄTH','F',None,None,'','HSF1 HSF2 BWJ12 GSU1 WSGQ23 WSGQ15 WSGQ48 GBSU4 GBSU1 GBSU3','En 1820, elle épouse le veuf Michael Suhm. Lorsque la fille de Michael se marie en 1828 avec son frère Magnus, Kreszentia devient aussi sa belle-sœur. Sa sœur Jakobina est la marraine de ses fils Martin, Wilhelm et Michael.'),
    (969339,969307,False,'Jakobina','SPÄTH','F',None,None,'','HSF5 HSF6 HFI5 HFI6 WSGQ13 WSGQ15 WSGQ17 WSGQ19 GBSU4 GBSU1 GBSU3 HGA1 HGA3 HGA5 RHG10 RHG17','Comme celui de Magnus l’année suivante, son mariage mentionne une dispense de parenté du deuxième degré. Les grands-parents communs restent inconnus. Marraine des enfants de sa sœur Kreszentia, elle est désignée en 1825 par le nom de son père, puis en 1827, 1830 et 1832 par celui de son mari. Elle est aussi marraine de trois enfants de Magnus, dont la petite Jakobina en 1835.'),
    (969340,969383,False,'Theodor','BRÜDERLE','M',None,None,'','HSF5 HSF6 RHG10 RHG12 RHG43 RHG68','Fils d’Andreas Brüderle et d’Agatha Späth. Il épouse Jakobina à dix heures du matin à Gengenbach. Son nom apparaît en 1835 au décès de sa mère.'),
    (969341,969307,False,'Benedict','SPÄTH','M',None,None,'Cultivateur','HSF7 HSF8 HSF9 HSF12','Les bans figurent à Gengenbach en juin 1831. La cérémonie se déroule le mois suivant à Nordrach.'),
    (969342,None,False,'Katharina','HIMBELE','F',None,None,'','HSF8 HSF9 HSF12','Le mariage est inscrit au n° 11 à Nordrach, page 49. Elle a un fils prénommé Benedikt en 1837.'),
    (969343,969307,False,'Michael','SPÄTH','M',None,None,'Cultivateur','HSF10 HSF11 HSF12','Comme son père, il est cultivateur à Haigerach. Le registre de Nordrach le nomme au baptême de son neveu.'),
    (969344,969428,False,'Franziska','WÜSSLER','F',None,None,'','HSF10 HSF11 HSF12 MWU1 WHK68 WHK69 RWG23 RHG58 RHG59 MWU4','Fille de Georg Wüßler de Mittelbach et épouse de Michael Späth. Son nom apparaît aussi au baptême de Benedikt à Nordrach. Le mariage nomme ses deux parents. Leur fille née le 10 avril 1816 est la candidate la plus vraisemblable, mais elle aurait 17 ans et non les 20 de la mariée. Vérifier son décès avant de lui attribuer cette naissance.'),
    (969345,969314,False,'Benedikt','SPÄTH','M',('31 MAR 1837',N),None,'','HSF12 HSF13 HSF8','Né à une heure du matin et baptisé le lendemain. Il porte le prénom de son père.'),

    # Branche de la petite Anna. Le relevé de 1882 ne démontre pas son identité à Merlebach.
    (969350,969317,False,'Joseph','WÜSSLER','M',('22 OCT 1841',S),None,'Journalier','BAW15 BAW13 BAW14 KWA1 BLB27 WAP29','Le mariage le donne originaire de Reichenbach. Son acte de naissance situe la maison de ses parents dans le vallon de Schwärzenbach. Au mariage d’Andreas en 1866, le curé précise que le témoin Josef Wüßler est le frère du marié.'),
    (969351,969318,False,'Maria Theresia','BRÜDERLE','F',('13 JUL 1848',B),None,'','BAW16 BAW13 AWZ1 AWZ4 BAW14 KWA1','Dans l’acte de naissance, elle porte deux prénoms. On retrouve le second, Theresia, au baptême de ses enfants. Sa sœur Karolina est marraine en 1868 puis en 1869.'),
    (969352,969316,False,'Theresia','WÜSSLER','F',('27 JUL 1868',B),('26 MAY 1869',B),'','BAW14 BLB27 BLB28','Elle meurt la veille de ses dix mois. À la page des décès, le texte la dit âgée de dix mois et la marge lui donne un an.'),
    (969353,969316,False,'Karolina','WÜSSLER','F',('12 NOV 1869',B),None,'','KWA1 KWA2 BAW13 KWA3','Née à onze heures du soir, elle tient son prénom de sa marraine Karolina Brüderle, épouse de Georg Geppert.'),
    (969354,969316,True,'Franziska','WÜSSLER','F',('1871',B),None,'','BAW3 BAW17 BAW1 LMW26 LMW28 LMW29','Les relevés des baptêmes la distinguent d’une Francisca de la même année. Reste à vérifier si elle est devenue la Françoise Wussler des relevés de Moselle.'),
    (969355,969316,True,'Joseph','WÜSSLER','M',('1875',B),None,'','BAW6 BAW17 BLB13 BLB14 BLB15 RHG152 RHG138','Les anniversaires du maître charron Josef Wußler indiquent une naissance le 17 juillet 1875. Un acte reste nécessaire pour savoir si le fils de Joseph a exercé ce métier.'),
    (969356,969316,True,'Euphrosina','WÜSSLER','F',('1876',B),None,'','BAW5 BAW17 WAI1','Le prénom apparaît déjà dans la génération précédente chez une sœur du père présumé, née en 1847.'),
    (969357,969316,True,'Luise','WÜSSLER','F',('1879',B),None,'','BAW9 BAW17 BAW1','Le relevé des baptêmes situe cette naissance entre Euphrosina et Andreas.'),
    (969358,969316,True,'Andreas','WÜSSLER','M',('1881',B),None,'','BAW4 BAW17 BAW15 OWPOL OWA2 OWA3','Un policier d’Ohlsbach du même nom meurt à Offenburg en 1934. Les journaux ne donnent ni son âge ni ses parents. Vérifier séparément la naissance à Berghaupten et le décès à Offenburg avant de les identifier.'),
    (969359,969316,True,'Anna','WÜSSLER','F',('1882',B),None,'','BAW1 BAW2 BAW12 BAW17 BAW13 BLB16 BLB3 WUS2','L’index des baptêmes de Berghaupten donne Josef Wüssler et Theresia Brüderle pour parents. Le relevé par les deux noms situe la naissance en 1882. Aucun acte ne démontre encore qu’elle est l’épouse du mineur Georg Walter.'),
    (969360,969316,True,'Theresia','WÜSSLER','F',('1885',B),None,'','BAW17 BAW14 BLB27 FRD1 FRD2','Un relevé de 1885 redonne le prénom de Theresia, porté par la fille du couple morte en 1869. En mars 1914, elle aurait 28 ou 29 ans. La mère de Frieda Wußler à Merlebach se prénomme Therese. L’avis du greffe ne donne ni son âge ni sa commune d’origine.'),
    (969361,969316,True,'Katharina','WÜSSLER','F',None,None,'','BAW8 BAW1','L’index suggère ce lien. La date de naissance et le rang dans la fratrie sont inconnus.'),

    (969362,969319,False,'Andreas','WÜSSLER','M',None,None,'Cultivateur','BGE4 BAW15 SWN5 WAI12 AWZ43 SWN17 PTR7 WAI31 PTR3 WHK14 WHK36 WHK1','Cultivateur à Schwärzenbach, âgé de 26 ans à son mariage. Le parrain d’Helena Braun en 1830 porte son nom et celui de son père. Le relevé du baptême de 1806 concorde avec les parents mais laisse un écart sur l’âge. Témoin à plusieurs mariages Armbruster de 1837 à 1846.'),
    (969363,969320,False,'Maria Anna','ARMBRUSTER','F',None,None,'','BGE4 BAW15 SWN5 WAI12 SWN20 APR1 APR2 AWZ43','Son mariage de 1831 lui donne 22 ans. Les deux baptêmes de Peterstal en 1812 et 1816 ne concordent pas avec cet âge. Garder à part l’épouse de Jakob Späth, mariée en 1839.'),
    (969364,969356,True,'Benedikt','WÜSSLER','M',None,('10 MAR 1858',S),'Cultivateur','BGE24 BGE25 BGE4 BGE22 BGE28 BGE29 WHK14 WHK34 WHK35 WHK2 WHK3 WHK7 WHK61','Mort à 80 ans, veuf d’Anna Maria Späth. Le registre semble lui donner le statut de Leibgedinger, bénéficiaire d’une prestation à vie. Le baptême d’Ignatius Benedictus en 1779 conduirait à un âge inférieur. Les parents proposés reposent sur cette identification.'),
    (969365,969342,True,'Maria Anna','SPÄTH','F',None,('5 SEP 1823',''),'','BGE22 BGE23 BGE4 BGE24 AWZ37 WHK61 WHK62 WHK63 WHK64 WHK74 WHK36 WHK37 SKG8 SKG27 SKG28 WHK67','Morte à 54 ans. Les mariages de Magdalena et Andreas donnent le même ménage. Dans le relevé de mariage de 1802, les critères Josephi Spaeth et Mariae Annae Kaufeis… orientent vers le couple de 1759. Ce rapprochement et la parenté avec la mère de Paul Braun restent à établir.'),
    (969366,969319,False,'Magdalena','WÜSSLER','F',None,('6 JUN 1864',HO),'','AWZ37 AWZ38 BGE4 SWN5 SWN1 SWN15 WAI12 WHK14 WHK19 WHK20 WHK21 WHK23 WHK25 WHK26 WHK37 WHK43 WHK44 WHK92','Âgée de 18 ans au mariage. Marraine de plusieurs enfants de son frère Andreas, dont deux filles qui portent son prénom. En 1850, elle fait construire avec Paul la chapelle Maria Hilf de Hinterohlsbach. Le curé lui donne 55 ans à sa mort.'),
    (969367,969362,False,'Johann Paul','BRAUN','M',('20 JAN 1804',''),None,'Cultivateur','AWZ37 AWZ38 WAI12 WHK14 WHK17 WHK19 WHK21 WHK22 WHK23 WHK25 WHK27 WHK43 WHK92','Son acte de mariage de 1827 le prénomme Johann Paul. Le couple fait don de la chapelle de sa ferme en 1852. En 1865, le prêtre note dans l’acte de remariage sa date de naissance et le nom de sa première femme, Magdalena Wüßler.'),
    (969368,None,False,'Johannes','ARMBRUSTER','M',None,None,'Cultivateur','BGE4 SWN20 WAI28 WAI29 KWA19 KWA20 PTR1','Son nom accompagne celui de Christina Boschert à la Rench puis à Mittelbach. Le veuf mort à Mittelbach le 29 mai 1850 à 70 ans pourrait être lui. L’acte ne nomme pas son épouse.'),
    (969369,None,False,'Christina','BOSCHERT','F',None,('3 JUL 1844',M),'','SWN20 SWN21 BGE4 SWN17 WAI31','À Mittelbach, son nom est écrit deux fois à l’acte de décès n° 92. L’index du mariage de son fils Joseph propose la variante Bossert.'),

    # Les enfants de Schwärzenbach et leurs proches d’Ohlsbach et de Mittelbach
    (969370,969317,False,'Franziska','WÜSSLER','F',('27 FEB 1832',S),('9 APR 1854',R),'','SWN5 SWN6 WAI14 WAI15','Née à dix-sept heures. La première enfant retrouvée d’Andreas et de Maria Anna meurt célibataire à 22 ans. Le curé écrit alors Franzisca.'),
    (969371,969317,False,'Maria Anna','WÜSSLER','F',('8 APR 1833',S),None,'','SWN7 SWN8','Elle porte les deux prénoms de sa mère. Joseph Armbruster et Magdalena Wüßler sont de nouveau parrain et marraine.'),
    (969372,969317,False,'Wilhelm','WÜSSLER','M',('8 MAY 1834',S),None,'Vigneron','SWN9 SWN10 WAI16 WAI17 WAI18 RHG75 RHG76 WAP3 WAP5 WAP7 WAP21 WAP23 WAP24 WAP25 WAP26','Originaire de Schwärzenbach, Wilhelm épouse Theresia Wüßler en 1860. Les actes de leurs enfants le disent vigneron à Ohlsbach.'),
    (969373,969317,False,'Carolina','WÜSSLER','F',('15 JAN 1836',S),None,'','SWN11 SWN17','Quatrième enfant de la fratrie à avoir son oncle Joseph pour parrain et sa tante Magdalena pour marraine.'),
    (969374,969317,False,'Magdalena','WÜSSLER','F',('4 MAY 1839',S),('3 FEB 1842',S),'','SWN1 SWN2 BLB29 SWN15','Prénommée comme sa tante et marraine. À la naissance d’une autre Magdalena dans la famille, elle est morte depuis près de trois ans.'),
    (969375,969317,False,'Catharina','WÜSSLER','F',('22 OCT 1843',S),None,'','SWN12 SWN13 BAW15','Née le jour des deux ans de son frère Joseph. Johannes Armbruster représente le parrain au baptême.'),
    (969376,969317,False,'Magdalena','WÜSSLER','F',('2 FEB 1845',S),None,'','SWN15 SWN16 BLB29 AWZ37 WAP12 WAP13 WAP16 WAP17','Comme sa sœur homonyme, elle a pour marraine la sœur de son père. En 1868, elle épouse Joseph Duffner à Gengenbach. Ils habitent à Reichenbach.'),
    (969377,969317,False,'Euphrosina','WÜSSLER','F',('11 NOV 1847',S),None,'','WAI1 WAI2 WAI3 WAP9 WAP10 WAP11','Quatre jours après ses dix-huit ans, elle met au monde Katharina. La table des décès de 1865 donne le prénom de la mère à la place de celui de l’enfant.'),
    (969378,969317,False,'Johann Paul','WÜSSLER','M',('4 MAR 1850',S),None,'','WAI4 WAI5','Né le 4 mars à Schwärzenbach et baptisé le lendemain à deux heures et demie de l’après-midi. Son parrain est Valerius Huber et sa marraine Magdalena Wüßler, épouse de Paul Braun.'),
    (969379,969317,False,'Lorenz','WÜSSLER','M',('14 NOV 1851',S),('14 NOV 1851',S),'','WAI6 WAI7 WAI8 WAI9','Né à huit heures et demie du matin, il reçoit un baptême d’urgence à la naissance. Le curé porte sa mort à la page 529 du registre des décès.'),
    (969380,969317,False,'Jakobina','WÜSSLER','F',('27 MAY 1853',S),None,'','WAI10 WAI11 WAI14','Inscrite sous la forme Jacobina dans la table. Elle n’a pas encore un an quand sa sœur Franziska meurt.'),
    (969381,969317,False,'Georg','WÜSSLER','M',('3 JAN 1855',S),None,'','WAI12 WAI13 AWZ37','Dernier enfant retrouvé du couple. Sa tante Magdalena est encore sa marraine, près de vingt-trois ans après le baptême de Franziska.'),
    (969382,969323,False,'Theresia','WÜSSLER','F',('15 OCT 1837',O),None,'','WAI18 WAI16 WAI20 RHG75 WAP3 WAP5 WAP7 WAP21 WAP23 WAP24 WAP25 WAP26','Deux Theresia figurent sur la même double page. Les noms des parents et le village permettent de reconnaître celle qui épouse Wilhelm en 1860.'),
    (969383,969410,True,'Augustin','WÜSSLER','M',None,None,'Maître cordonnier','SWN17 WAI20 WAI21 WAI18 WAI16 AMW42 AMW43 AMW68 AMW70 AMW75 WHK72 AMW47 AMW53 JWO3 JWO7','Âgé de 27 ans au mariage. Le jour des noces, Joseph Armbruster se marie aussi à Gengenbach. Les noms des parents et le lieu suggèrent la famille du vigneron Michael Wüßler et de Theresia Bauer. La filiation reste à vérifier. Un Augustin Wüßler est parrain chez Andreas et Franziska en 1838 et 1839. Sa femme Ursula est marraine chez Joseph Wüßler en 1845 et 1846.'),
    (969384,None,False,'Ursula','BAIER','F',None,None,'','SWN17 WAI20 WAI21 WAI18 WAI16 JWO3 JWO7','Le mariage lui donne 22 ans. En octobre de la même année, elle donne naissance à Theresia. Elle est marraine de Wilhelm puis d’Elisabeth chez Joseph et Justina, en 1845 et 1846.'),
    (969385,969320,False,'Joseph','ARMBRUSTER','M',None,None,'Journalier puis cultivateur','SWN17 SWN18 SWN1 SWN12 BGE4 SWN5','Âgé de 26 ans à son mariage en 1837. Le parrain des neuf premiers enfants retrouvés de Maria Anna est journalier en 1839, cultivateur en 1843.'),
    (969386,969320,False,'Anton','ARMBRUSTER','M',('18 JAN 1815','Peterstal, Bade, Allemagne'),None,'','PTR1 PTR2 PTR3 BGE4','Le mariage de septembre 1846 confirme le jour de sa naissance à Peterstal. Le jour de la cérémonie se lit tantôt 21, tantôt 24.'),
    (969387,None,False,'Kunegunde','SIEFERT','F',None,None,'','PTR3','Elle épouse Anton à Gengenbach en septembre 1846. Andreas Wüßler figure parmi les témoins.'),
    (969388,969320,False,'Georg','ARMBRUSTER','M',('28 FEB 1819',M),None,'Cultivateur','WAI28 WAI29 WAI30 WAI31 SWN20','Né à vingt-deux heures. Il épouse Catharina Wüßler quatre mois après la mort de sa mère.'),
    (969389,None,False,'Catharina','WÜSSLER','F',('19 OCT 1826',''),None,'','WAI31','Fille de Georg Wüßler et de Maria Anna Wüßler selon le mariage. Elle vient d’avoir 18 ans quand elle épouse Georg Armbruster.'),
    (969390,969320,False,'Theresia','ARMBRUSTER','F',('5 MAR 1821',M),None,'','PTR4 PTR5 PTR6 PTR7 PTR9 RHG74','Theres dans la marge du baptême. La date de naissance est reprise dans l’acte de mariage. Le relevé lui attribue à tort l’année de son époux.'),
    (969391,None,False,'Valerius','HUBER','M',('1812',''),None,'Cultivateur','RHG74 PTR7 PTR9 WAI4 WAI10 WAI12','Les registres citent Valerius Huber, cultivateur de Hinterohlsbach, comme parrain chez Andreas Wüßler et Maria Anna Armbruster. Un bulletin de 1885 mentionne une fondation pour lui et sa femme.'),

    (969392,969323,False,'Joseph','WÜSSLER','M',('FEB 1839',O),None,'','WAI22 WAI23 WAI18','À Ohlsbach, le registre donne de nouveau Augustin Wüßler et Ursula Baier pour parents du petit Joseph, inscrit au n° 38.'),
    (969393,969323,False,'Helena','WÜSSLER','F',('4 MAY 1844',O),None,'','WAI24 WAI25 WAI18 WAP3 WAP5 WAP7 WAP21 WAP23 WAP24 WAP25 WAP26','Le même couple figure en 1844 à la naissance de la petite Helena, sœur cadette de Theresia. Née à sept heures du matin, elle est baptisée le lendemain à dix-sept heures.'),

    # Les deux foyers de Carl et la famille des parrains
    (969400,969325,True,'Carl','BRÜDERLE','M',None,('23 SEP 1852',B),'Journalier','AWZ4 AWZ5 AWZ6 RHG196 RHG201 AWZ1 AWZ7 AWZ10 AWZ3 BAW16 BAW13 AWZ33 AMW72 AMW158 AMW154 AMW163','Mort à 46 ans. Le mariage de 1832 le dit veuf. Le prénom, la profession et la succession des actes suggèrent qu’il est le marié de 1831. La filiation et le premier mariage restent à confirmer ensemble. Deux mentions de tutelle, en 1818 et 1821, au nom de Franz Karl Brüderle restent à identifier. Karl est aussi le prénom d’un voisin des terres Lienhard en 1852.'),
    (969401,969326,False,'Maria Anna','ZOPF','F',None,None,'','AWZ1 AWZ2 AWZ3 BAW16 RHG196 RHG201 AWZ4 AWZ13 AWZ14 AWZ23 AWZ29 AWZ33 AMW72 WHK72 AMW47 AMW60 AMW275 AMW276 AWZ31 AWZ32 RHG211 RHG161','Le nom est aussi écrit Zapf. Le nom de sa mère, Catharina Kranz, se lit à la fin de la ligne du mariage en 1832. Sur le feuillet suivant, le mariage de son frère Michael porte le même nom. L’autre Maria Anna Zapf, mariée en 1825 à Michael Brüderle, a pour parents Mathias et Maria Anna Ehret. À Ohlsbach, elle tient cinq filles d’Andreas Wüßler et de Franziska Zapf sur les fonts. Le curé l’identifie chaque fois par le nom de son mari à Berghaupten.'),
    (969402,None,False,'Franz Joseph','BRÜDERLE','M',None,('24 FEB 1814',B),'Bourgeois et journalier','RHG278 RHG238 AWZ7 AWZ15 AWZ17 AWZ3 WFB6 KZP8 KZP10','Son décès, six jours après celui de sa femme, donne ses deux prénoms. À la naissance de Johannes Evangelista, Josef signe au bas du registre. Le parrain de Franz Carl en 1841 est présenté comme fils du défunt Josef. Au baptême de Franz Michael, en septembre 1812, le curé le dit bourgeois et journalier.'),
    (969403,None,False,'Maria Anna','ZAPF','F',None,('18 FEB 1814',B),'','RHG278 RHG164 AWZ15 AWZ17 AWZ7 WFB6 KZP8 KZP10','Morte à 50 ans, inhumée le 20 février. Mère de Johannes Evangelista et du charron Josef. Le même nom apparaît, moins lisible, dans le premier mariage de Carl. Au baptême de Franz Michael en 1812, les deux mêmes parents apparaissent avec les mêmes parrain et marraine qu’en 1810.'),
    (969404,969325,False,'Johannes Evangelista','BRÜDERLE','M',('21 DEC 1810',B),('6 JAN 1811',B),'','AWZ15 AWZ16 KZP8','Baptisé à seize heures. Le parrain Matthias Walter et le père Josef signent sur la même page. En septembre 1812, Mathias Walter et Franziska Schappacher, épouse de Johann Armbruster, sont de nouveau parrain et marraine pour son frère Franz Michael.'),
    (969405,969325,False,'Josef','BRÜDERLE','M',None,('2 MAR 1863',G),'Ouvrier charron','WFB6 WFB7 AWZ17 AWZ18 AWZ3 WFB8','Mort célibataire à 62 ans. Le registre de Gengenbach donne le n° 21. Le curé de Berghaupten a recopié cet acte au n° 9a.'),
    (969406,None,False,'Josef','ZAPF','M',None,None,'Journalier','AWZ13 AWZ14 AWZ23 AWZ29 AWZ31 WFB4 AWZ1 AWZ2 RHG211 KZP2 KZP3 KZP6 KZP16','Le décès d’un veuf du même nom à l’Oberthal en 1837 ne précise pas le nom de sa femme. Le cultivateur homonyme mort en juillet 1824 était déjà veuf. Katharina est encore en vie cette année-là. Le décès de Philipp en janvier 1826 donne le nom des deux parents. En juin 1843, le curé de Gengenbach indique qu’il est déjà décédé au mariage de sa fille Catharina.'),
    (969407,None,False,'Katharina','KRANZ','F',None,('30 MAY 1831',B),'','AWZ31 AWZ32 AWZ13 AWZ14 AWZ23 AWZ29 AWZ1 AWZ2 RHG211 KZP6 KZP16','Morte à 59 ans. Le mariage de Franziska confirme cinq ans plus tard que sa mère est déjà décédée. Son nom se retrouve aussi aux mariages de Johannes, de Maria Anna et de Michael. Le nom de Katharina figure aussi au décès de Philipp, treize ans, en 1826. À Gengenbach en 1843, le prêtre écrit son prénom avec un C.'),
    (969408,969326,False,'Bernardus','ZAPF','M',('1 JAN 1810',B),None,'','AWZ13 AWZ14 KZP18','Après les noms de Joseph Zapf et de Katharina Kranz, le curé précise en latin que leur fils est né le jour même du baptême.'),
    (969409,969326,False,'Magdalena','ZAPF','F',('21 MAR 1815',B),None,'','AWZ14 WAI32 AWZ31','La fille de Josef inscrite au registre des décès du 23 septembre 1831, âgée de seize ans et demi, est très probablement cette enfant.'),
    (969410,969326,False,'Josef','ZAPF','M',None,('17 MAR 1827',B),'','AWZ23 AWZ24 AWZ13 AWZ14','Le curé inscrit sa mort à neuf heures du matin et son inhumation le surlendemain à la même heure. L’âge paraît être de 26 ans.'),
    (969411,969326,False,'Franziska','ZAPF','F',None,None,'','AWZ29 AWZ30 AWZ19 AWZ21 AWZ3 BAW16 WHK72 AMW47 AMW56 AMW60 AMW275 AMW276 AWZ33 AWZ1 AWZ2','Âgée de 26 ans au mariage. La marraine qu’on lit encore célibataire en 1835 est donnée quelques années plus tard comme épouse d’Andreas Wüßler. Son nom accompagne ceux de Theresia, Franziska, Carolina, Euphrosina, Justina et Veronica dans les registres d’Ohlsbach. En 1844 elle est la marraine de Franziska Brüderle. Les mariages de 1832 et de 1836 donnent les mêmes parents à Maria Anna et à Franziska.'),
    (969412,969410,True,'Andreas','WÜSSLER','M',None,None,'Journalier','AWZ29 AWZ30 BAW16 BGE4 AMW46 AMW68 AMW70 WHK72 AMW47 AMW56 AMW60','Journalier à Ohlsbach, âgé de 27 ans en 1836. À distinguer d’Andreas de Schwärzenbach, époux de Maria Anna Armbruster. Le mariage nomme Michael et Theresia. Le nom de la mère est difficile à lire. Le rattachement au foyer de Michael Wüßler et Theresia Bauer reste hypothétique.'),
    (969413,None,False,'Maria Anna','BRÜDERLE','F',None,('24 MAR 1832',B),'','AWZ7 AWZ8 AWZ9 AWZ10 AWZ1','Le même nom de famille est inscrit pour les deux époux au mariage de 1831. Elle meurt à 23 ans, treize jours après la naissance de Josef.'),
    (969414,969327,True,'Josef','BRÜDERLE','M',('11 MAR 1832',B),('14 JUN 1832',B),'','AWZ9 AWZ10 AWZ11 AWZ7 AWZ1','Le petit Josef et sa mère meurent à moins de trois mois d’intervalle. À confirmer que le père est le veuf remarié en juillet 1832.'),
    (969415,969318,False,'Karl','BRÜDERLE','M',('28 JUL 1835',B),('6 MAR 1836',B),'','AWZ19 AWZ20','Comme son père il porte le prénom de Karl. Au baptême, les deux témoins sont encore célibataires.'),
    (969416,969318,False,'Carolina','BRÜDERLE','F',('11 APR 1837',B),None,'','AWZ21 AWZ22 KWA3 KWA4 KWA1 BAW14 AMW36','Karolina au baptême et Carolina à son mariage. Elle est la marraine de deux filles de sa sœur Theresia. Un contrat de 1899 reprend les noms des deux époux. Les trois feuillets restent à lire pour établir s’il s’agit du même couple.'),
    (969417,969318,False,'Franz Carl','BRÜDERLE','M',('16 FEB 1841',B),None,'','AWZ3 AWZ7 AWZ17 BAW16 AMW164 AMW165 AMW166 AMW167','Le texte de son baptême donne jusqu’aux noms des parents du parrain Josef Brüderle. Un mineur célibataire de ces noms vend une armoire de noyer en août 1863. Un autre Franz Karl Brüderle est né en septembre 1840 au village. Le vendeur peut être l’un ou l’autre.'),
    (969418,969329,False,'Georg','GEPPERT','M',('MAY 1835',B),None,'','KWA6 KWA7 KWA3 KWA5 AMW36 WKG2','Le mariage désigne le fils de Josef et de Franziska Lienhard, né en mai. Le n° 12 de 1835 donne le 13 mai. Le mariage de 1857 semble porter le 12. Seul le mois est retenu. L’autre Georg, fils de Josef et de Katharina Walter, est né en avril. Le tribunal classe un contrat de mariage à ces deux noms en 1899, quarante-deux ans après les noces. Identification à vérifier.'),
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
    (969319,969364,969365,'1802',None,'BGE4 BGE22 BGE24 AWZ37 WHK61 WHK74 WHK36 WHK37'),
    (969320,969368,969369,None,None,'BGE4 SWN17 PTR3 WAI31 PTR7 SWN20'),
    (969321,969367,969366,'13 AUG 1827',G,'AWZ37 AWZ38'),
    (969322,969372,969382,'19 APR 1860',G,'WAI16 WAI17 WAI18 SWN9'),
    (969323,969383,969384,'10 JAN 1837',G,'SWN17 WAI20 WAI21'),
    (969324,969386,969387,'SEP 1846',G,'PTR3'),
    (969325,969402,969403,None,None,'AWZ15 KZP8 KZP10 AWZ17 WFB6'),
    (969326,969406,969407,None,None,'AWZ1 AWZ2 RHG211 KZP6 KZP16 AWZ13 AWZ14 AWZ23 AWZ29 AWZ31'),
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
    969317: [969370,969371,969372,969373,969527,969374,969350,969375,969376,969377,969378,969379,969380,969381],
    969318: [969656,969415,969416,969417,969351],
}

# Un acte de mariage mentionne parfois un décès sans en donner le jour.
# L’export cite séparément les événements pour ne pas déplacer la preuve.
birth_refs = {
    969302:['RWG7'], 969303:['BGW1'], 969304:['VWL8','VWL6','VWS3','VWS13','VWS16','VWS19','VWS21','VWS23'], 969306:['VWL19'],
    969329:['HAG1'], 969333:['GWB10'], 969352:['BAW14'], 969370:['SWN5'],
    969374:['SWN1'], 969378:['WAI4'], 969379:['WAI6'], 969382:['WAI18'], 969404:['AWZ15'],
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
    969304:[('RESI','MAR 1950',G,['VWS12','VWS20']),('RESI','MAR 1951',G,['VWS15']),('RESI','MAR 1952',G,['VWS18','VWS22']),('RESI','MAR 1954',G,['VWL8','VWS1']),('RESI','MAR 1955',G,['VWS3'])],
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
    969378:[('BAPM','5 MAR 1850',G,['WAI4'])],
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
    (969430,None,False,'Adolphe','LEHMANN','M',None,('26 MAR 1925','Merlebach'),'Mineur','PXR1 PXR2 PXR3 PXR5 PXR7 PXR8 PXR39 LMW6 LMW13 LMW30 LMF10 FRD2 FRD4 ABLH1 ABLH2','Adolf dans le journal de Bade. Il quitte Berghaupten en 1912, lorsque la mine du village ne donne plus de travail. Il périt avec son fils au puits Reumaux. La liste des dons publiée le 1ᵉʳ juillet 1925 prévoit 600 francs pour son foyer de Merlebach, ligne 23. Elle compte un enfant pour cette aide, sans donner son prénom. L’âge donné dans le journal et un relevé de naissance orientent vers les années 1870. Aucun acte ne donne encore sa date de naissance exacte. Un autre document donne une adresse à vérifier. En juin 1914, le mineur Adolph Lehmann, domicilié au 40 Langestr. à Merlebach, représente Frieda Wußler. Le nom de son épouse ne figure pas dans cet avis.'),
    (969431,None,False,'Françoise','WUSSLER','F',None,None,'','LMW6 LMW13 LMW29 LMF5 LMF6 LMF8 LMW1 LMW2 LMW3 LMW26 BAW3 FRD2 MIB2 PXR3 PXR39 MIB12 MIB13 ABLH3 ABLH4 ABLH5 ABLH6 ABLH7 ABLH8 ABLH9 ABLH10','Les mariages de ses enfants et le décès de Berthe livrent son nom. En 1925, la liste des secours aux veuves et aux orphelins porte les noms de son mari Adolphe et de son fils présumé Charles. Le nom de la personne qui a retiré chaque somme reste inconnu. La Franziska Lehmann née Wußler dont le village de Berghaupten commémore la mort en février 1952 pourrait être cette mère de famille. On ignore encore si elle est la fille de Joseph Wüßler et de Theresia Brüderle baptisée en 1871. En 1951 et 1952, aucun des cinq décès Lehmann relevés dans huit bureaux de Sarrebruck ne permet de la retrouver. Pour savoir si le tuteur de Frieda est son mari, il faudrait retrouver l’adresse du ménage Lehmann en 1914.'),
    (969432,969335,True,'Berthe','LEHMANN','F',('1897','Allemagne'),('1966','Forbach'),'','LMW7 LMW13 LMW15 NMG26 KFM1 LMW24 LMF5 LY1 MFR19 LMF6 LMF7 LMF11 KFM11','Un baptême allemand donne Bertha. À Merlebach, Berthe épouse Nicolas Jacques Mank en 1918. La table de Freyming la cite de nouveau en 1930, cette fois avec François Mathis. Le relevé du décès la situe à Forbach et cite François comme ancien conjoint.'),
    (969433,969335,True,'Charles','LEHMANN','M',('1901','Allemagne'),('26 MAR 1925','Merlebach'),'Mineur','LMW6 LMW13 LMW19 LMW20 LY1 LMW18 PXR1 PXR2 PXR3 PXR4 PXR5 PXR6 PXR7 PXR16 PXR39','Karl dans la presse germanophone. Marié à Élisabeth Catherine Zart en juin 1924, il a 23 ans quand la cage du puits Reumaux tombe. Le Lorrain mentionne un enfant, tout en prévenant que les renseignements familiaux datent de plusieurs mois. Le décès figure aussi dans la table de Freyming. La liste de juillet donne cette commune à la ligne 10 et prévoit 600 francs pour le foyer de Charles. Elle mentionne également un enfant.'),
    (969434,969335,True,'Rose','LEHMANN','F',('1904','Allemagne'),None,'','LMW6 LMW13 LMW21 LMF8 LY13 LMW22','Elle épouse Jacques Loch à Merlebach en janvier 1925. Ses parents sont très probablement Adolphe Lehmann et Françoise Wussler. La Rose qui épouse Émile Leydinger en 1928 porte, elle, le nom de Walter.'),
    (969435,969335,True,'Frédéric','LEHMANN','M',('28 JUL 1912','Merlebach'),('29 JUL 1991','Pont-du-Casse, Lot-et-Garonne, France'),'','BMP18 LMW6 PXR15 LMW10 LMF9 PXR1','Inscrit sous le prénom Friedrich à Merlebach, l’année du départ des mineurs de Berghaupten. Il meurt dans le Lot-et-Garonne le lendemain de ses 79 ans. Acte n° 29.'),
    (969436,None,False,'Nicolas Jacques','MANK','M',('1893',''),None,'','KFM1 LMW15 LMW16 NMG1 NMG11 NMG27 NMG28 NMG13','Marié à Berthe Lehmann le 8 avril 1918 à Merlebach. Deux parents prénommés Nicolas et Catherine ressortent du relevé. Les mêmes prénoms et la même année de naissance reviennent à Freyming en 1921. Le nom de la mère ne concorde pas dans toutes les recherches.'),
    (969437,None,False,'François','MATHIS','M',('1898',''),None,'','MFR19 LMW25 LMF5 LMF7 LMF11','Marié à Berthe Lehmann à Freyming. Le relevé de la naissance de Jean Charles en 1922 ressort aussi avec son nom comme père.'),
    (969438,None,False,'Élisabeth Catherine','ZART','F',('1903','Allemagne'),None,'','LMW18 LMW20 LY1 PXR17 PXR6','La table la prénomme Élisabeth, le relevé ajoute Catherine. Entre le mariage du 2 juin 1924 et la mort de Charles à la mine, il s’écoule moins de dix mois.'),
    (969439,None,False,'Jacques','LOCH','M',('1900',''),None,'','LY13 LMW21 LMW22 LMF8','La date du 19 janvier 1925 se lit à la fois sur sa ligne et sur celle de Rose. Il reste à vérifier le numéro du mariage.'),
    (969440,969337,True,'Jean Charles','LEHMANN','M',('14 NOV 1922','Merlebach'),('14 DEC 1997','Saint-Avold'),'','KFM11 LMF11 LMF12 LMF14 LMF15 LMF5','Jean Charles porte le nom de sa mère dans la table de Merlebach et dans le fichier des décès. L’index de naissance cite François Mathis et Berthe Lehmann, mariés en 1930. La chronologie d’une éventuelle reconnaissance reste inconnue.'),
    (969441,969335,True,'Francisca','LEHMANN','F',('1899','Allemagne'),None,'','PXR11 PXR12 PXR13 LMW7','Un baptême de 1899 ressort avec Adolf et Francisca Wussler. Deux ans plus tôt, le baptême de Bertha donne la forme Franziska pour la mère. La commune et le lien entre les deux enfants restent à vérifier.'),
    (969442,None,False,'Luise','WUẞLER','F',None,None,'','LMW11 LMW12 BAW9','Citée comme épouse de Johann Göppert dans le registre des régimes matrimoniaux. Son nom et le lieu rappellent la Luise de 1879. Le journal ne donne ni son âge ni sa filiation.'),
    (969443,None,False,'Johann','GÖPPERT','M',None,None,'Ouvrier du chemin de fer','LMW11 LMW12 RHG148 RHG154','Le tribunal de Gengenbach le situe à Berghaupten en 1903. Avec Luise née Wußler, il choisit la communauté universelle par contrat du 23 juillet.'),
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
    (969452,969345,True,'Josephus','SPETH','M',None,None,'','SKG27 SKG29 SKG30 SKG43 SKG74 SKG8 SKG81 SKG92 WHK67 WSGQ39 WHK61 WHK64 WHK74','La forme Speth figure dans les relevés de Gengenbach. La même famille pourrait apparaître sous les graphies Spath, Spaeth et Späth. Père proposé pour Michael Späth et les épouses de Lorenz Braun et de Benedikt Wüßler. Le nom du père dans le relevé de 1786 reste à vérifier.'),
    (969453,969344,True,'Maria Anna','KAUFFEISEN','F',None,None,'','SKG28 SKG29 SKG32 SKG33 SKG71 SKG74 SKG81 SKG93 SKG97 SKG98 SKG111 WHK67 WSGQ39 WHK61 WHK64 WHK74','Épouse de Josephus Speth. L’arbre de Benoît Fichet associe cette Maria Anna au baptême de 1741 et au mariage du 19 février 1759. Le relevé recoupe l’année du mariage. Marianne Barth rattache à ce mariage la fille née en 1737. L’identification du baptême reste à vérifier.'),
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
    (969465,969341,True,'Walburga','SUHM','F',('28 APR 1776',''),('25 APR 1847',O),'','WSGQ8 WSGQ9 WHK80 WHK81 SKG14 SKG17 SKG38 SKG39 SKG73','À Ohlsbach, le décès de la veuve de Martin Horn donne aussi sa date de naissance. Le mariage d’une Walburga ressort dans les relevés avec les critères Georgii et Kaufeisen. Ses parents restent à confirmer.'),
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
    (969477,None,False,'Martin','HORN','M',None,('BEF 25 APR 1847',''),'','WSGQ8 WSGQ9 WHK80 WHK81','Walburga Suhm est déjà sa veuve à sa mort à Ohlsbach.'),
    (969478,969312,False,'Georg','SUHM','M',('24 APR 1823',R),None,'Cultivateur','WSGQ13 WSGQ14 WSGQ23 WSGQ24','Le registre reprend sa date de naissance le jour de son mariage avec Cunegund Braun. Sa sœur Magdalena se marie juste après lui, sur la même page.'),
    (969479,969312,False,'M. Anna','SUHM','F',('28 MAY 1824',S),('13 JUN 1824',S),'','WSGQ15 WSGQ16 WSGQ21 WSGQ6','Baptisée le lendemain de sa naissance, elle meurt le 13 juin à six heures du matin, à seize jours. Le registre de décès précise la fonction de son père à Reichenbach.'),
    (969480,969312,False,'Joseph','SUHM','M',('3 MAY 1825',S),None,'','WSGQ17 WSGQ18','Josef dans la table. À son baptême le 4 mai, il a pour parrain Martin Bruder et pour marraine Jakobina Späth, de Haigerach.'),
    (969481,969312,False,'Magdalena','SUHM','F',('17 JUL 1826',R),None,'','WSGQ19 WSGQ20 WSGQ23 WSGQ24','Fille de Kreszentia Späth. Son père Michael avait perdu sa première épouse, elle aussi appelée Magdalena, sept ans avant la naissance de la petite fille. En 1847, Magnus Späth figure parmi ses témoins.'),
    (969482,969352,False,'Cunegund','BRAUN','F',('27 FEB 1823',HO),None,'','WHK85 WSGQ23 WSGQ24 WHK80','Le baptême la nomme Cunigunda. Au mariage de janvier 1847, elle est inscrite sous la forme Cunegund. Le jour de naissance et les noms de ses deux parents concordent.'),
    (969483,969353,False,'Heinrich','WÜSSLER','M',('13 DEC 1821',S),None,'Cultivateur','WSGQ25 WSGQ26 WSGQ23 WSGQ24 BLB36 BLB37 WSGQ55','Le jour de naissance se lit plus facilement au mariage qu’au baptême. Georg Wüßler de Mittelbach est présent aux deux occasions. Heinrich épouse Magdalena Suhm le jour où Georg, le frère de Magdalena, épouse Cunegund Braun.'),
    (969484,969362,False,'Johann','BRAUN','M',None,None,'Cultivateur','WSGQ23 WHK80 WHK82 WHK85 WHK90','Fils de Lorenz Braun et de Magdalena Späth. Son acte de mariage, au nom de Johannes, figure entre ceux de ses frères Andreas et Benedikt le 25 novembre 1822.'),
    (969485,None,False,'Franziska','HURST','F',None,None,'','WSGQ23 WHK80 WHK85 WHK90','Épouse de Johann Braun en novembre 1822. Les registres la nomment au baptême de sa fille en 1823, puis au mariage de celle-ci en 1847.'),
    (969486,969354,False,'Jakob','WÜSSLER','M',None,('15 JUN 1867',S),'Cultivateur','BLB36 BLB37 BLB38 BLB39 BLB40 WSGQ25 WSGQ23 WSGQ30 WSGQ54 WSGQ55 WHK68 WHK70 WHK46 WHK48 WHK50 SWN3 WHK54 MWU1 MWU3','Époux d’Anastasia, père de Heinrich. Le cultivateur du même nom qui déclare un vol de toile en 1826 habite le même hameau. Georg de Mittelbach, parrain chez Jakob, est probablement son beau-frère. La mariée de janvier 1815 et Jakob ont les mêmes noms de parents à Schwärzenbach.'),
    (969487,969355,False,'Anastasia','MAILE','F',None,None,'','BLB36 BLB37 BLB38 WSGQ25 WSGQ23 WSGQ54 WSGQ55 WHK46 WHK48 WHK50 SWN3 WHK54','Anastasia Maile dans le relevé de naissance de son fils Heinrich en 1821. Le nom est aussi lisible au mariage de Heinrich et au décès de Jakob en 1867.'),
    (969490,None,False,'Joseph','MAILE','M',None,None,'','BLB36 BLB37 WSGQ54','Père d’Anastasia selon son mariage à Gengenbach. Son nom est transcrit ici comme celui de sa fille dans le relevé de 1821.'),
    (969491,None,False,'Catharina','ARMBRUSTER','F',None,None,'','BLB36 BLB37','Mère d’Anastasia Maile. Le nom de famille est à lire sur la page qui suit le début de l’acte de mariage.'),
    (969488,969357,True,'Heinrich','WÜSSLER','M',None,('5 SEP 1827',S),'Cultivateur','BLB37 WSGQ25 WSGQ60 WSGQ61 WSGQ58 WSGQ64 WHK30 WHK11 WHK56 MWU1 MWU2','Père de Jakob, de Magdalena et de M. Agatha. L’âge au décès, 68 ans, cadre mal avec la naissance en 1761 proposée dans un arbre. La piste Mathias Wüßler et Susanna Bayer vient aussi du relevé de mariage de 1788. M. Anna porte les mêmes noms de parents à son mariage en 1815. Les pères des mariés sont donnés comme témoins.'),
    (969489,969356,True,'Agatha','WÜSSLER','F',None,('5 MAR 1838',S),'','BLB37 WSGQ25 WSGQ58 WSGQ59 WSGQ60 WSGQ62 WSGQ63 WHK29 WHK31 WHK7 WHK11 WHK56 MWU1 MWU2','Veuve de Heinrich, elle meurt à 75 ans. Jakob Wüßler est témoin. Une fille porte son prénom, M. Agatha, mariée en 1823. Les noms de parents proposés dans un arbre concordent avec les critères de recherche du mariage de 1788. Autre fille très probable, M. Anna, épouse de Georg de Mittelbach en 1815.'),
])
unions.extend([
    (969348,969320,969476,'2 DEC 1844',G,'WAI31 WSGQ4 WSGQ1 RWG25 RWG26'),
    (969349,969477,969465,None,None,'WSGQ8 WSGQ9'),
    (969350,969478,969482,'28 JAN 1847',G,'WSGQ23 WSGQ24 WSGQ13'),
    (969351,969483,969481,'28 JAN 1847',G,'WSGQ23 WSGQ24 WSGQ19 WSGQ25'),
    (969352,969484,969485,'25 NOV 1822',G,'WHK80 WHK82 WHK90 WHK85 WSGQ23'),
    (969353,969486,969487,'19 FEB 1821',G,'BLB36 BLB37 WSGQ25 WSGQ54 BLB38'),
    (969354,969488,969489,'1788',None,'BLB37 WSGQ60 WSGQ58 WHK29 WHK30'),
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


# Deux familles Wüßler liées par les parrainages de Schwärzenbach.
# En 1811, les parents de la mariée sont nommés. Le rapprochement avec
# Agatha et Benedikt s’appuie encore sur les relevés des XVIIIe et XIXe siècles.
PF = 'Pfaffenbach, Bade, Allemagne'
people.extend([
    (969492,None,False,'Michael','WÜSSLER','M',None,None,'Cultivateur','WHK7 WHK8 WHK32 WHK33 WHK4 WHK29 WHK34 WSGQ63','Cultivateur à Schwärzenbach. En 1811, il assiste au mariage de sa fille Anna Maria avec Georg Späth. Les relevés et les arbres suggèrent aussi les prénoms Joannes Michael, ainsi que deux autres enfants, Agatha et Benedikt.'),
    (969493,None,False,'Magdalena','OEHLER','F',None,None,'','WHK7 WHK8 WHK33 WHK32 WHK5 WHK29 WHK34 WHK35 WSGQ63','Le mariage de sa fille Anna Maria en 1811 donne le nom Oehler. Le nom de la mère au baptême de 1779 répond à la graphie Ohler. Le rapprochement avec la Maria Magdalena que Michel Bolam-Schwering fait venir de Pfaffenbach reste à vérifier.'),
    (969494,969391,True,'Mathias','WÜSSLER','M',None,None,'','RHG5 RHG6 RHG32 RHG8 WHK30 WSGQ64 BLB37 WSGQ60','Père possible de Heinrich, qui meurt en 1827 à Schwärzenbach. Le prénom Mathiae revient dans les relevés des mariages d’Andreas et de Heinrich en 1788. Le couple de 1747 est attesté dans l’index. L’ascendance proposée par Marianne Barth reste à vérifier.'),
    (969495,969381,True,'Susanna','BAYER','F',None,None,'','RHG5 RHG6 RHG31 RHG27 RHG25 RHG8 WHK30 WSGQ64 BLB37 WSGQ60','La notice de Heinrich la nomme Suzanna. La recherche du mariage de 1788 avec Susannae Bayer aboutit. Le baptême du fils et la filiation de Susanna restent à retrouver. Marianne Barth la dit née le 25 mars 1722 à Pfaffenbach.'),
    (969496,969356,False,'Anna Maria','WÜSSLER','F',None,('16 JAN 1835',M),'','WHK7 WHK8 WHK9 WHK10 WHK6','En 1811, son père Michael et son beau-père Philipp sont tous deux témoins. Elle meurt à Mittelbach à 58 ans. Le jour de naissance proposé en mars 1777 reste à contrôler.'),
    (969497,969358,False,'Georg','SPÄTH','M',None,None,'','WHK7 RHG45 RHG67 WHK8 WHK9 WHK13','De la famille de Philipp Späth à Mittelbach. Son épouse et sa mère portent le même nom de famille, Wüßler.'),
    (969498,None,False,'Philipp','SPÄTH','M',None,None,'Cultivateur','WHK7 RHG45 RHG67 WHK8 WHK13','À Mittelbach, père de Georg et témoin à son mariage le 29 avril 1811. Michael et Lorenz sont ses fils également.'),
    (969499,None,False,'Magdalena','WÜSSLER','F',None,('16 NOV 1817',''),'','WHK13 WHK12 WHK7 RHG45 RHG67','La femme de Philipp Späth meurt à 57 ans. Dans la même table figure une jeune fille du même nom, âgée de 18 ans.'),
    (969500,969354,False,'Magdalena','WÜSSLER','F',None,('30 SEP 1817',S),'','WHK11 WHK12 BLB37 WSGQ58 WSGQ60','Fille de Heinrich et d’Agatha. Son acte de décès lui donne 18 ans et identifie ses deux parents.'),
    (969501,969354,False,'M. Agatha','WÜSSLER','F',None,None,'','WHK56 WHK58 WHK59 WHK46 WHK54 WSGQ25 BLB37','Sœur de Jakob. Le 10 février 1823, elle épouse Alois de Pfaffenbach. Dès le mois de mars, une Agatha, femme d’Alois, figure au baptême de Franziska, fille de Jakob.'),
    (969502,969360,False,'Alois','FIEẞT','M',None,None,'Cultivateur','WHK56 WHK57 WHK59 WHK60 WHK54 WHK101','Cultivateur à Pfaffenbach. La lecture du nom reste à vérifier entre Fießt et ses variantes. Son prénom s’écrit aussi Aloisius.'),
    (969503,None,False,'Mathias','FIEẞT','M',None,None,'','WHK56 WHK57','Père d’Alois, déjà décédé lors des noces du 10 février 1823. Graphie du patronyme à vérifier.'),
    (969504,None,False,'Luitgard','WÜSSLER','F',None,None,'','WHK56 WHK57','Le mariage du 10 février 1823 la nomme comme mère du marié, Alois. Sa belle-fille M. Agatha porte aussi le nom Wüßler.'),
    (969505,969361,False,'Paul','FIEẞT','M',('25 JAN 1824',PF),None,'','WHK59 WHK60 WHK56','Né à neuf heures du matin, baptisé le même jour. Le registre donne le prénom de son père sous la forme Aloisius. L’orthographe du nom reste à préciser.'),
    (969506,969353,False,'Franziska','WÜSSLER','F',('10 MAR 1823',S),None,'','WHK46 WHK47 WHK56 WSGQ57','Le registre nomme Georg Wüßler de Mittelbach et Agatha Wüßler de Pfaffenbach à son baptême.'),
    (969507,969353,False,'Theresia','WÜSSLER','F',('20 AUG 1833',S),None,'','WHK48 SWN8 WSGQ57','Née à six heures du matin à Schwärzenbach. Le même jour, Georg et Agatha Wüßler figurent au baptême.'),
    (969508,969353,False,'Euphrosina','WÜSSLER','F',('10 MAR 1835',S),('10 MAR 1835',S),'','WHK50 WHK53 WHK52 WHK10 WHK51','La sage-femme la baptise à la maison. Le registre de décès lui donne un quart d’heure de vie. Une autre enfant du même nom était née à Mittelbach en février.'),
    (969509,969353,False,'Magdalena','WÜSSLER','F',('21 APR 1836',S),('20 MAY 1836',S),'','SWN3 SWN4 SWN19 WSGQ57','Baptisée le 22 avril, elle meurt le 20 mai. Dans le même hameau, les deux filles prénommées Magdalena nées en 1839 et 1845 sont les enfants d’Andreas et de Maria Anna.'),
    (969510,969353,False,'Carolina','WÜSSLER','F',('8 SEP 1838',S),None,'','WHK54 WAI19 WHK55','Première nommée dans l’acte des jumeaux. Le 9 septembre, les noms de ses parrain et marraine précèdent ceux des parrain et marraine de son frère Andreas.'),
    (969511,969353,False,'Andreas','WÜSSLER','M',('8 SEP 1838',S),None,'','WHK54 WAI19 WHK55 WHK56','Jumeau de Carolina. Georg Wüßler de Mittelbach est son parrain, Agatha Wüßler de Pfaffenbach sa marraine. Un autre Andreas figure trois pages plus loin.'),
    (969512,969363,True,'Lorenz','BRAUN','M',None,('1 JUL 1827',HO),'Cultivateur','WHK17 WHK18 WHK16 WHK84 WHK80 AWZ37 WHK23 WHK24 WHK38 WHK39','Père de Johann Paul. Veuf de Magdalena Späth, il meurt à 69 ans, six semaines avant les noces de son fils. Les noms de ses propres parents proviennent de l’étude de la chapelle et du relevé de 1786.'),
    (969513,969342,True,'Magdalena','SPÄTH','F',None,('23 APR 1825',HO),'','WHK16 WHK17 AWZ37 WHK23 WHK24 WHK39 WHK28 WHK67 WHK66 WSGQ39 WHK40','Épouse de Lorenz, morte à 63 ans. Kilian Derdau la fait venir de Haigerach. La filiation proposée par Astrid Kuckartz reste à vérifier. Un autre arbre situe son baptême à Bönnigheim. La dispense de son fils ne précise pas le lien avec Maria Anna Späth.'),
    (969514,None,False,'Lorenz','BRAUN','M',None,None,'','WHK23 WHK24 WHK38','Père possible du Lorenz Braun qui épouse Magdalena Späth en 1786. La famille de Hinterohlsbach donne le même prénom à deux générations.'),
    (969515,None,False,'Eva','MARX','F',None,None,'','WHK23 WHK24 WHK38','L’étude de la chapelle la donne comme mère de Lorenz Braun, marié en 1786. Le critère Evae Marx concorde avec le relevé.'),
    (969516,969321,False,'Helena','BRAUN','F',('18 MAY 1830',O),('21 APR 1832',HO),'','WHK14 WHK15 WHK23 BGE4 AWZ37 WHK92 WHK93 WHK78','Au baptême, le curé note le nom du père de son parrain. Andreas Wüßler est le fils célibataire de Benedikt. Helena meurt à Hinterohlsbach quelques semaines avant ses deux ans.'),
    (969517,None,False,'Katharina','NOCK','F',None,None,'','WHK21 WHK22 WHK23','Originaire d’Oberharmersbach. Dans l’acte de 1865, le prêtre écrit Nock dans la marge et dans le corps du texte. Le marié est veuf de Magdalena Wüßler.'),
])
unions.extend([
    (969356,969492,969493,'1760',G,'WHK32 WHK33 WHK7 WHK4 WHK5'),
    (969357,969494,969495,'1747',G,'RHG5 RHG6 RHG31 RHG32 WHK30 WSGQ64 RHG8'),
    (969358,969498,969499,None,None,'WHK7 WHK13'),
    (969359,969497,969496,'29 APR 1811',G,'WHK7 WHK8 WHK9'),
    (969360,969503,969504,None,None,'WHK56 WHK57'),
    (969361,969502,969501,'10 FEB 1823',G,'WHK56 WHK57 WHK58'),
    (969362,969512,969513,'16 JAN 1786',G,'WHK23 WHK24 WHK38 WHK39 WHK28 WHK67 WHK66 WSGQ39 WHK40 AWZ37'),
    (969363,969514,969515,None,None,'WHK23 WHK24 WHK38'),
    (969364,969367,969517,'27 MAY 1865',G,'WHK21 WHK22 WHK19'),
])
order[969353]=[969483,969506,969507,969508,969509,969510,969511]
order[969356]=[969489,969496,969364]
birth_refs.update({
    969367:['WHK21'], 969505:['WHK59','WHK60'], 969506:['WHK46','WHK47'],
    969507:['WHK48','SWN8'], 969508:['WHK50','WHK52'], 969509:['SWN3','SWN4'],
    969510:['WHK54','WAI19'], 969511:['WHK54','WAI19'], 969516:['WHK14','WHK15'],
})
death_refs.update({
    969366:['WHK19','WHK20'], 969496:['WHK9','WHK10'], 969499:['WHK13','WHK12'],
    969500:['WHK11','WHK12'], 969508:['WHK53','WHK10'], 969509:['SWN19'],
    969512:['WHK17','WHK18'], 969513:['WHK16'],
})
events.update({
    969366:[('BURI','9 JUN 1864',G,['WHK19'])],
    969499:[('BURI','17 NOV 1817',G,['WHK13'])],
    969500:[('BURI','2 OCT 1817',G,['WHK11'])],
    969505:[('BAPM','25 JAN 1824',G,['WHK59'])],
    969506:[('BAPM','10 MAR 1823',G,['WHK46'])],
    969507:[('BAPM','20 AUG 1833',G,['WHK48'])],
    969508:[('BAPM','10 MAR 1835',S,['WHK50']),('BURI','12 MAR 1835',G,['WHK53'])],
    969509:[('BAPM','22 APR 1836',G,['SWN3'])],
    969510:[('BAPM','9 SEP 1838',G,['WHK54'])],
    969511:[('BAPM','9 SEP 1838',G,['WHK54'])],
    969512:[('BURI','3 JUL 1827',G,['WHK18'])],
    969513:[('BURI','25 APR 1825',G,['WHK16'])],
})

# Frères de Paul mariés en 1822, dont le père de la mariée de janvier 1847.
people.extend([
    (969518,969362,False,'Valentin','BRAUN','M',None,None,'','WHK84 WHK82 WHK83 WHK88 WHK76','Le 22 janvier 1822, il épouse Katharina Lehmann. C’est le premier des quatre fils de Lorenz et de Magdalena Späth à se marier dans ce registre cette année-là.'),
    (969519,None,False,'Katharina','LEHMANN','F',None,None,'','WHK84 WHK83 WHK88','Le mariage avec Valentin Braun est le deuxième acte de l’année 1822. À la lettre L, la table renvoie à la première page.'),
    (969520,969362,False,'Andreas','BRAUN','M',None,None,'Maître charron','WHK80 WHK82 WHK91 WHK76','Le prêtre le dit Wagnermeister. Le 25 novembre 1822, il ouvre la série des trois mariages de frères à Gengenbach. Son épouse Euphrosina est veuve.'),
    (969521,None,False,'Euphrosina','FALK','F',None,None,'','WHK80 WHK82 WHK91 WHK103','Veuve lors de son mariage avec Andreas Braun en 1822. Les recherches au nom d’Andreas confirment la lecture Euphrosina Falk.'),
    (969522,969362,False,'Benedikt','BRAUN','M',None,('13 JAN 1861',O),'Maître cordonnier','WHK80 WHK81 WHK82 WHK89 WHK76 WHK94 WHK95 WHK96 WHK97 WHK98 WHK99','Dernier des trois mariages de frères du 25 novembre 1822. Au mariage, il est prénommé Benedikt. Les actes des enfants et les deux décès donnent Joseph. Même épouse, même village et même métier. Christopher Braun réunit ces prénoms sous la forme Joseph Benedikt.'),
    (969523,969349,False,'Theresia','HORN','F',None,('7 MAY 1861',O),'','WHK80 WHK81 WHK83 WHK89 WHK104 WSGQ8 WHK94 WHK95 WHK96 WHK97 WHK98','Son mariage de 1822 nomme Martin Horn et Walburga Suhm. À Ohlsbach, le registre la dit veuve de Joseph Braun et lui donne 62 ans. Son mari est mort en janvier de la même année.'),
])
unions.extend([
    (969365,969518,969519,'22 JAN 1822',G,'WHK84 WHK82 WHK83 WHK88'),
    (969366,969520,969521,'25 NOV 1822',G,'WHK80 WHK82 WHK91 WHK103'),
    (969367,969522,969523,'25 NOV 1822',G,'WHK80 WHK81 WHK82 WHK83 WHK89'),
])
birth_refs[969482]=['WHK85','WSGQ23']
events[969482]=[('BAPM','27 FEB 1823',G,['WHK85'])]

people.extend([
    (969524,969367,False,'Jakob','BRAUN','M',('10 JUL 1823',O),None,'','WHK96 WHK80 WHK94','Inscrit le lendemain de sa naissance à Ohlsbach. Son père, le maître cordonnier, est désigné ici par le prénom Joseph.'),
    (969525,969367,False,'Valentin','BRAUN','M',('9 FEB 1825',O),None,'','WHK97 WHK80 WHK94','Né et baptisé le même jour. Le registre mentionne son père Joseph Braun et sa mère Theresia Horn. Le frère du marié de 1822 porte déjà le prénom Valentin.'),
    (969526,969367,False,'Wendelin','BRAUN','M',('20 OCT 1838',O),None,'','WHK98 WHK80 WHK94 AWZ37','Paul Braun, cultivateur de Hinterohlsbach, le tient sur les fonts. Le mari de Magdalena Wüßler porte ce nom et habite ce hameau.'),
])
birth_refs.update({969524:['WHK96'],969525:['WHK97'],969526:['WHK98']})
death_refs.update({969516:['WHK92','WHK93'],969522:['WHK94','WHK99'],969523:['WHK95']})
events.update({
    969516:[('BAPM','18 MAY 1830',G,['WHK14']),('BURI','23 APR 1832',G,['WHK92'])],
    969522:[('BURI','15 JAN 1861',G,['WHK94'])],
    969523:[('BURI','9 MAY 1861',G,['WHK95'])],
    969524:[('BAPM','11 JUL 1823',G,['WHK96'])],
    969525:[('BAPM','9 FEB 1825',G,['WHK97'])],
    969526:[('BAPM','20 OCT 1838',G,['WHK98'])],
})

order[969342]=[969513,969365,969320]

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

# À Ohlsbach, le parrain et la marraine portent le même nom. Leurs parents
# sont nommés séparément dans le baptême de Johann Paul en 1863.
people.extend([
    (969527,969317,False,'Andreas','WÜSSLER','M',('8 OCT 1837',S),None,'Cultivateur','WAP29 WAP30 WAP24 WAP25 WAP26 WAP68 WAP1 HGA6 WAP3 WAP5 WAP7 BGE4 WAI16','Né à dix heures du soir, baptisé le 9 octobre. Son parrain est Joseph Armbruster de Mittelbach et sa marraine Magdalena Wüßler, épouse de Paul Braun. Devenu à son tour parrain à Ohlsbach, il est nommé avec ses deux parents en 1863. Il épouse Theresia Armbruster à Berghaupten en 1866. Son frère Josef est témoin.'),
    (969528,969322,False,'Karolina','WÜSSLER','F',('19 DEC 1861',O),None,'','WAP3 WAP4 WAI16 WAP1 WAI24','Née à deux heures de l’après-midi. Son baptême distingue Andreas, fils d’un cultivateur de Schwärzenbach, et Helena, fille d’un cordonnier d’Ohlsbach.'),
    (969529,969322,False,'Johann Paul','WÜSSLER','M',('1 JUN 1863',O),('26 OCT 1863',O),'','WAP5 WAP6 WAP22 WAP37 WAI16 WAI4','Né le 1ᵉʳ juin. L’acte, rédigé le 2 juin, nomme les parents de son parrain et de sa marraine. Un des frères de son père, né en 1850, s’appelle aussi Johann Paul. Le petit garçon meurt à Ohlsbach le 26 octobre.'),
    (969530,969322,False,'Caecilia','WÜSSLER','F',('4 NOV 1865',O),None,'','WAP7 WAP8 WAP3 WAP5 WAI16','Le prêtre donne Andreas et Helena pour frère et sœur de sa mère. Les deux baptêmes précédents distinguent les deux familles. Il pourrait s’agir d’une erreur ou d’un autre Andreas.'),
    (969531,969368,False,'Katharina','WÜSSLER','F',('15 NOV 1865',S),('15 NOV 1865',S),'','WAP9 WAP10 WAP11 WAI1','Fille d’Euphrosina, elle reçoit un baptême d’urgence et ne vit qu’une demi-heure. Les deux actes se renvoient l’un à l’autre et donnent les noms de ses grands-parents maternels. Son père n’est pas nommé.'),
    (969532,969369,False,'Joseph','DUFFNER','M',('6 NOV 1835',R),None,'Scieur','WAP14 WAP15 WAP12 WAP13 WAP16','Baptisé le 7 novembre. Son parrain s’appelle Michael Suhm et vient de Schwärzenbach. Le père et le fils exercent le même métier. Son mariage de 1868 donne le jour de sa naissance.'),
    (969533,None,False,'Joseph','DUFFNER','M',None,None,'Scieur','WAP14 WAP12','Père de Joseph, né en 1835 à Reichenbach. Son épouse est nommée au baptême puis au mariage de leur fils.'),
    (969534,None,False,'Veronika','HERZIG','F',None,None,'Scieur','WAP14 WAP12','Mère du scieur Joseph Duffner. On retrouve son nom à Gengenbach en novembre 1835 puis en juillet 1868.'),
    (969535,969370,False,'Joseph','DUFFNER','M',('19 NOV 1869',R),('19 NOV 1869',R),'','WAP16 WAP17 WAP19 WAP18 WAP12','La sage-femme Magdalena Suhm le baptise en urgence. Il porte le prénom de son père et de son grand-père paternel.'),
])
unions.extend([
    (969368,None,969377,None,None,'WAP9 WAP10'),
    (969369,969533,969534,None,None,'WAP14 WAP12'),
    (969370,969532,969376,'9 JUL 1868',G,'WAP12 WAP13 WAP20 WAP14 SWN15'),
])
birth_refs.update({
    969527:['WAP1'], 969528:['WAP3'], 969529:['WAP5'], 969530:['WAP7'],
    969531:['WAP9'], 969532:['WAP14','WAP12'], 969535:['WAP16'],
})
death_refs.update({969531:['WAP10'], 969535:['WAP17']})
events.update({
    969527:[('BAPM','9 OCT 1837',G,['WAP1'])],
    969528:[('BAPM','20 DEC 1861',O,['WAP3'])],
    969529:[('BAPM','2 JUN 1863',O,['WAP5'])],
    969530:[('BAPM','4 NOV 1865',O,['WAP7'])],
    969531:[('BAPM','15 NOV 1865',S,['WAP9']),('BURI','17 NOV 1865',G,['WAP10'])],
    969532:[('BAPM','7 NOV 1835',G,['WAP14'])],
    969535:[('BAPM','19 NOV 1869',R,['WAP16']),('BURI','21 NOV 1869',G,['WAP17'])],
})


people.extend([
    (969536,969322,False,'Joseph','WÜSSLER','M',('14 JAN 1861',O),None,'','WAP21 WAP4 WAP3 WAI16','Baptisé le 15 janvier à Ohlsbach. Andreas Wüßler et Helena Wüßler tiennent aussi sa sœur Karolina sur les fonts en décembre.'),
    (969537,969322,False,'Theresia','WÜSSLER','F',('19 SEP 1864',O),None,'','WAP38 WAP23 WAP1 WAP5 WAI16','Au baptême de Theresia, le parrain Andreas, encore célibataire, est dit fils d’Andreas Wüßler et de Maria Anna Armbruster.'),
    (969538,969322,False,'Francisca','WÜSSLER','F',('2 DEC 1866',O),None,'','WAP39 WAP24 WAP29 WAI16','Son parrain Andreas Wüßler est alors cultivateur à Berghaupten, où il s’est marié quatre mois auparavant.'),
    (969539,969322,False,'Karl','WÜSSLER','M',('8 DEC 1867',O),None,'','WAP40 WAP25 WAP24 WAI16','Baptisé le 9 décembre. Une nouvelle fois, le prêtre note Berghaupten comme résidence du parrain.'),
    (969540,969322,False,'Helena','WÜSSLER','F',('6 MAY 1869',O),None,'','WAP41 WAP26 WAI24 WAI16','Née à six heures et demie du matin, elle reçoit le prénom de sa marraine Helena Wüßler, fille d’Augustin.'),
    (969541,969374,False,'Theresia','ARMBRUSTER','F',('18 MAR 1823',B),None,'','WAP34 WAP35 WAP29 WAP30 WAP52 WAP55 WAP57 WAP68 BWF2 RHG218 RHG219','Le registre de Berghaupten donne le 18 mars pour sa naissance et son baptême. Ses deux mariages, en 1849 et en 1866, donnent le 15. Mère de Serafina en décembre 1847. Veuve de Joseph Sandhas, elle épouse Andreas Wüßler le 2 août 1866.'),
    (969542,969369,False,'Wilhelm','DUFFNER','M',('22 AUG 1839',R),None,'Vigneron','WAP27 WAP12 WAP28','À son mariage, ses témoins sont ses frères Joseph et Gottfried. Tous deux se marient à leur tour en 1868.'),
    (969543,None,False,'Waldburga','ROTHMANN','F',None,None,'','WAP27','Le mariage du 13 janvier 1868 donne Ohlsbach pour domicile du couple.'),
    (969544,969369,False,'Gottfried','DUFFNER','M',('12 JUL 1837',R),None,'','WAP28 WAP27 WAP12','En janvier 1868, il est le témoin de son frère Wilhelm. En octobre il épouse Magdalena Benz.'),
    (969545,None,False,'Magdalena','BENZ','F',None,None,'','WAP28 WAP12','Elle rejoint la famille Duffner trois mois après son homonyme Magdalena Wüßler. Le domicile du couple est Reichenbach.'),
])
unions.extend([
    (969371,969527,969541,'2 AUG 1866',B,'WAP29 WAP30 WAP1'),
    (969372,969542,969543,'13 JAN 1868',G,'WAP27'),
    (969373,969544,969545,'22 OCT 1868',G,'WAP28'),
])
order[969322]=[969536,969528,969529,969537,969530,969538,969539,969540]
order[969369]=[969532,969544,969542]
birth_refs.update({
    969536:['WAP21'],969537:['WAP23'],969538:['WAP24'],969539:['WAP25'],969540:['WAP26'],
    969541:['WAP34'],969542:['WAP27'],969544:['WAP28'],
})
death_refs[969529]=['WAP22']
events[969529].append(('BURI','28 OCT 1863',G,['WAP22']))
events.update({
    969536:[('BAPM','15 JAN 1861',O,['WAP21'])],
    969537:[('BAPM','19 SEP 1864',O,['WAP23'])],
    969538:[('BAPM','3 DEC 1866',O,['WAP24'])],
    969539:[('BAPM','9 DEC 1867',O,['WAP25'])],
    969540:[('BAPM','6 MAY 1869',O,['WAP26'])],
})

people.extend([
    (969546,969376,False,'Joseph','ARMBRUSTER','M',None,('8 APR 1860',B),'Cultivateur','WAP57 WAP58 WAP62 WAP64 WAP65 WAP34 WAP66 RHG69 RHG70 RHG73','Fils de Georg Armbruster et d’Agatha Lienhard. Les actes de ses enfants le disent cultivateur à Berghaupten. Il meurt à 64 ans. Sa femme et ses deux parents sont nommés au décès. À distinguer de Joseph Armbruster de Mittelbach.'),
    (969547,969377,False,'Klara','HARTER','F',None,('27 APR 1861',B),'','RHG71 RHG72 RHG21 RHG73 WAP57 WAP58 WAP62 WAP64 WAP65 WAP34 WAP52 WAP60','Son prénom s’écrit Clara le jour de son mariage et Klara dans les registres de ses enfants. Le mariage et les baptêmes aident à lire son nom dans celui de Theresia. L’acte de décès de 1861 cite Luitgard Faist. Le nom du père semble différent de celui du mariage de 1816.'),
    (969548,None,False,'Joseph Michael','SANDHAS','M',None,('10 DEC 1865',B),'Cultivateur','RHG218 RHG219 BWF2 WAP55 WAP56 WAP29 WAP54 WAP68','La table de son mariage avec Theresia Armbruster le nomme Michael, le corps de l’acte Joseph Michael. Il meurt à Berghaupten le 10 décembre 1865. On le retrouve dans le mariage de sa veuve en août 1866.'),
    (969558,None,False,'Georg','ARMBRUSTER','M',None,None,'Cultivateur','WAP57 WFB3','Déjà décédé au mariage de Joseph, le 29 mai 1816. Son épouse Agatha lui survit jusqu’en décembre 1818.'),
    (969559,None,False,'Agatha','LIENHARD','F',None,('24 DEC 1818',B),'','WFB3 WAP57 WAP66','Veuve de Georg Armbruster, elle meurt le jour du réveillon de Noël à midi. Le curé lui donne 65 ans et 11 mois. Les obsèques ont lieu le 26 décembre.'),
    (969560,None,False,'Georg','HARTER','M',None,None,'Cultivateur','WAP57 WAP60','Déjà décédé lorsque sa fille Clara se marie en mai 1816. Le registre de 1819 le nomme à nouveau au décès de sa veuve.'),
    (969561,None,False,'Luitgard','FAIST','F',None,('23 MAR 1819',B),'','WAP60 WAP61 WAP57 WAP67','Veuve de Georg Harter. Le registre lui donne 69 ans et précise que ses obsèques ont eu lieu le 25 mars. La table de 1819 la classe sous la lettre F.'),
    (969562,969374,False,'Maria Anna','ARMBRUSTER','F',('11 JUL 1816',B),('27 FEB 1818',B),'','WAP62 WFB2 WAP57','Née en juillet, quelques semaines après le mariage de Joseph et Clara. Le registre de 1818 la dit fille de Joseph Armbruster et de Klara Harter.'),
    (969563,969374,False,'Magdalena','ARMBRUSTER','F',('4 JUL 1817',B),None,'','WAP64 WAP57','Née à Berghaupten, une semaine avant le premier anniversaire de sa sœur Maria Anna.'),
    (969564,969374,False,'Georg','ARMBRUSTER','M',('JUN 1819',B),None,'','WAP65 WAP57','Les deux grands-pères nommés au mariage de ses parents s’appelaient aussi Georg.'),
])
unions.extend([
    (969374,969546,969547,'29 MAY 1816',B,'WAP57 WAP58'),
    (969375,969548,969541,'14 JUN 1849',B,'RHG218 RHG219 WAP55 WAP29'),
    (969376,969558,969559,None,None,'WAP57 WFB3'),
    (969377,969560,969561,None,None,'WAP57 WAP60'),
])
order[969374]=[969562,969563,969564,969541]
birth_refs.update({969562:['WAP62'],969563:['WAP64'],969564:['WAP65']})
death_refs.update({969548:['WAP55'],969559:['WFB3'],969561:['WAP60'],969562:['WFB2']})
events.update({
    969541:[('BAPM','18 MAR 1823',B,['WAP34'])],
    969559:[('BURI','26 DEC 1818',B,['WFB3'])],
    969561:[('BURI','25 MAR 1819',B,['WAP60'])],
})

# Relevés de baptême. Les noms des deux parents restent masqués dans les
# réponses aux filtres. Garder les filiations contestées jusque dans le GEDCOM.
people.extend([
    (969549,969370,True,'Josef','DUFFNER','M',('1870',''),None,'','WAP42 WAP32','Le relevé de baptême de 1870 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
    (969550,969370,True,'Karl','DUFFNER','M',('1872',''),None,'','WAP43 WAP32','Le relevé de baptême de 1872 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
    (969551,969370,True,'Magdalena','DUFNER','F',('1873',''),None,'','WAP44 WAP32','Le relevé de baptême de 1873 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
    (969552,969370,True,'Joseph','DUFNER','M',('1874',''),None,'','WAP45 WAP32','Le relevé de baptême de 1874 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
    (969553,969370,True,'Luise','DUFFNER','F',('1875',''),None,'','WAP46 WAP32','Le relevé de baptême de 1875 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
    (969554,969370,True,'Wilhelm Emil','DUFFNER','M',('1878',''),None,'','WAP47 WAP32 WAP50','Le relevé de baptême de 1878 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
    (969555,969370,True,'Amalia','DUFFNER','F',('1879',''),None,'','WAP48 WAP32 WAP50','Le relevé de baptême de 1879 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
    (969556,969370,True,'Josef','DUFFNER','M',('1881',''),None,'','WAP49 WAP32 WAP50 WAP31','Le relevé de baptême de 1881 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre. Un arbre donne le 30 juin à Reichenbach.'),
    (969557,969370,True,'Franziska','DUFFNER','F',('1883',''),None,'','WAP51 WAP32 WAP50','Le relevé de baptême de 1883 à Gengenbach ressort avec les critères de parents Jos* et Magdalena Wu*ler. La filiation reste à vérifier dans le registre.'),
])
order[969370]=[969535,969549,969550,969551,969552,969553,969554,969555,969556,969557]

people.extend([
    (969565,969390,False,'Martin','BIEDERMANN','M',None,('8 JUL 1860',B),'Mineur et cultivateur','GWB10 GWB8 WAP70 RHG69 RHG70 RHG84 WAP65','Cultivateur à la naissance de ses filles aînées et à son décès, mineur au mariage de Karolina avec Georg Walter. Il meurt à 77 ans. En 1862, le bulletin diocésain dit Catharine veuve de Martin Biedermann.'),
    (969566,None,False,'Catharina','ARMBRUSTER','F',None,None,'','GWB10 WAP70 RHG84 WAP65 RHG69','Le bulletin de 1862 la nomme Catharine. Elle fait un don de 36 florins pour une messe anniversaire à Berghaupten.'),
])
unions.append((969378,969565,969566,None,None,'GWB10 WAP70'))
death_refs[969565]=['WAP70']

# La filiation de Magdalena est une hypothèse issue du relevé de mariage.
# Le couple du mariage de 1771 et celui du décès de 1815 restent distincts.
people.extend([
    (969567,None,False,'Mathias','BAYER','M',None,None,'','RHG1 RHG2 RHG3 GSU15 GSU1','Le mariage de Magdalena Bayer et Michael Suhm en 1805 répond au critère latin Mathiae Bayer pour le père. Rien ne permet encore de lui attribuer le mariage de 1771.'),
    (969568,None,False,'Anna Maria','','F',None,None,'','RHG1 RHG2 RHG3 RHG4 RHG23','Le relevé du mariage de Magdalena en 1805 répond aux prénoms Annae Mariae pour sa mère. Son nom de naissance reste inconnu. Anna Maria Wüßler est la mère d’une autre Bayer, morte en 1815.'),
    (969569,969357,True,'Andreas','WÜSSLER','M',None,('11 AUG 1835',R),'','RHG8 RHG9 RHG34 RHG35 RHG36 RHG37 RHG38 WHK10 WHK30','Veuf de Theresia Gißler, inhumé le 14 août. Les relevés des deux mariages de 1788 donnent une piste pour le reconnaître comme frère de Heinrich.'),
    (969570,None,False,'Theresia','GIẞLER','F',None,('17 MAY 1824',R),'','RHG36 RHG37 RHG8 RHG35','Épouse d’Andreas Wüßler, elle est inhumée le 20 mai. Onze ans plus tard, le registre la nomme à nouveau au décès de son mari.'),
    (969571,969382,True,'Georg','BAYER','M',None,None,'','RHG27 RHG28 RHG29 RHG30 RHG31','D’après les arbres, il serait né le 25 avril 1694 à Sondersbach et serait le père de Susanna. Son baptême et le mariage de ses parents restent à contrôler.'),
    (969572,969347,True,'Anna Maria','JÖRGER','F',None,None,'','RHG25 RHG26 RHG31 SKG104 WSGQ46','Marianne Barth propose une naissance à Haigerach le 18 avril 1700 et un décès le 14 février 1744. La parenté avec Christina, épouse de Lorenz Kauffeisen, reste à vérifier.'),
    (969573,None,False,'Lorenz','BAYER','M',None,None,'','RHG28 RHG27 RHG29 RHG30','L’arbre de Marianne Barth propose pour sa naissance le 17 juin 1665 à Haigerach, pour sa mort le 31 octobre 1709 à Sondersbach. Ces dates attendent une vérification dans les registres.'),
    (969574,None,False,'Catharina','BRÜDERLE','F',None,None,'','RHG29 RHG30 RHG27','Les arbres de Marianne Barth et d’Astrid Kuckartz placent le mariage avec Lorenz Bayer au 24 avril 1689. Les deux généalogies peuvent s’appuyer sur une même source.'),
    (969575,None,False,'Andreas','BRÜDERLE','M',None,('2 JAN 1814',S),'Cultivateur','RHG43 RHG44 RHG45 RHG49 RHG65 RHG67 HSF5','Époux d’Agatha Späth à Schwärzenbach. Son nom figure au baptême d’une filleule de sa femme en 1810. Benedikt Wüßler et Joseph Jörger sont témoins à son décès.'),
    (969576,None,False,'Agatha','SPÄTH','F',None,('26 APR 1835',S),'','RHG43 RHG45 RHG46 RHG49 RHG52 RHG56 RHG65 RHG67 HSF5 RHG68 WHK10 RHG16 RHG17','Veuve d’Andreas Brüderle puis de Michael Späth, marraine avec Michael Suhm. Elle meurt à 75 ans à Schwärzenbach. Theodor Brüderle figure parmi les témoins. Ses parents restent inconnus.'),
    (969577,969358,False,'Michael','SPÄTH','M',None,('BEF 26 APR 1835',''),'Cultivateur','RHG45 RHG46 RHG11 RHG51 RHG67 RHG68 WHK7 WHK13','Fils de Philipp Späth et Magdalena Wüßler, de Mittelbach. À distinguer du mari de Theresia Suhm, à Haigerach. Le registre de 1835 dit sa femme Agatha veuve.'),
    (969578,969383,False,'Maria Magdalena','BRÜDERLE','F',None,None,'','RHG65 RHG66 RHG13 RHG43','Fille d’Andreas et d’Agatha Späth. À son mariage, le curé désigne son père comme témoin. Une autre fille d’Andreas Brüderle la précède au registre, avec un nom de mère différent.'),
    (969579,None,False,'Andreas','ARMBRUSTER','M',None,None,'','RHG65 RHG13','Époux de Maria Magdalena Brüderle. Le registre donne Mathias comme prénom de son père.'),
    (969580,969383,False,'Theres','BRÜDERLE','F',None,None,'','RHG67 RHG15 RHG45 RHG43 HSF5','Fille d’Andreas, elle épouse Lorenz Späth en 1817. Son mari et le second mari de sa mère sont frères.'),
    (969581,969358,False,'Lorenz','SPÄTH','M',None,None,'','RHG67 RHG14 WHK7 WHK13 RHG45','Fils de Philipp Späth et Magdalena Wüßler. Le prêtre mentionne une dispense de parenté lors de son mariage avec Theres Brüderle.'),
    (969582,969387,False,'Franziska','SCHIRMEIER','F',None,('28 DEC 1860',G),'','BGE1 BGE6 RHG77 RHG78 RHG79 RHG82 HAG1 AMW1 AMW2 AMW10','Âgée de 22 ans à son mariage. Le relevé écrit Schyrmeyer. Elle est la marraine de Joseph Walter, fils d’Anton et de Barbara Brüderle, en septembre 1822. Décédée à vingt heures à 61 ans, elle est inhumée le 31 décembre à dix heures. Le remariage de son veuf en juillet 1861 rappelle son nom.'),
    (969583,None,False,'Anton','SCHIRMEIER','M',None,None,'Maître tailleur','RHG82 WAP58 RHG83 BGE1 RHG78','Le 17 octobre 1816, le maître tailleur de Berghaupten épouse Justina Hilberer. Sa première épouse, Katharina Langenstein, est nommée dans cet acte et au mariage de leur fille.'),
    (969584,None,False,'Katharina','LANGENSTEIN','F',None,('7 APR 1814',B),'','NOB1 RHG164 NOB2 RHG82 BGE1 RHG78','Décédée à 46 ans, le jeudi 7 avril à 23 heures. Inhumée le dimanche de Pâques, à neuf heures. Le registre nomme son mari Anton Schirmeijer. Le remariage d’Anton et les noces de leur fille Franziska confirment son nom de naissance.'),
    (969585,None,False,'Justina','HILBERER','F',None,None,'','RHG82 WAP58 RHG83','Âgée de 29 ans à son mariage avec Anton, veuf de Katharina Langenstein. En mai 1821, elle donne naissance à Georg.'),
    (969586,969388,False,'Georg','SCHIRMEIER','M',('MAY 1821',B),None,'','RHG83 RHG82 BGE1','Demi-frère de Franziska. Il naît à Berghaupten trois mois après son mariage avec Georg Walter.'),
    (969587,None,False,'Michael','BIEDERMANN','M',None,('BEF 8 JUL 1860',''),'','RHG69 RHG70 BLB11 RHG236 RHG237','L’acte de décès de son fils Martin le dit déjà décédé. Il est le grand-père paternel de Karolina Biedermann.'),
    (969588,None,False,'Maria Anna','','F',None,('BEF 8 JUL 1860',''),'','RHG69 RHG70 BLB11 RHG237 RHG238','Mère de Martin Biedermann selon son décès à Berghaupten. Son nom après les prénoms est difficile à lire. Un décès de décembre 1814 oriente vers Faist, à confirmer.'),
    (969589,969378,False,'Magdalena','BIEDERMANN','F',('AUG 1817',B),None,'','RHG84 RHG85 WAP65','Fille de Martin et de Katharina Armbruster. Les mêmes parrain et marraine reviennent chez sa sœur Theresia en 1819.'),
    (969593,969378,False,'Theresia','BIEDERMANN','F',('10 JUN 1819',B),None,'','WAP65 RHG86 RHG84 GWB10','Née à sept heures du soir, sœur de Magdalena et de Karolina.'),
    (969594,None,False,'Mathias','WÜSSLER','M',None,None,'','RHG32 RHG5','Marianne Barth fait de cet homme le père de Mathias Wüßler, qui épouse Susanna Bayer en 1747. Le registre du baptême reste à lire.'),
    (969595,None,False,'Anna Catharina','SUHM','F',None,None,'','RHG32 RHG5','Mère proposée de Mathias Wüßler de Schwärzenbach. Aucun lien avec les Suhm de Haigerach ne peut être déduit de ce seul nom.'),
])
unions.extend([
    (969379,969567,969568,None,None,'RHG1 RHG2 GSU15'),
    (969380,969569,969570,'1788',None,'RHG8 RHG9 RHG34 RHG35 RHG36 RHG37'),
    (969381,969571,969572,None,None,'RHG25 RHG27 RHG31'),
    (969382,969573,969574,None,None,'RHG28 RHG29 RHG30'),
    (969383,969575,969576,None,None,'RHG43 RHG45 HSF5 RHG65 RHG67'),
    (969384,969577,969576,'17 OCT 1814',G,'RHG45 RHG46 RHG11'),
    (969385,969579,969578,'10 FEB 1812',G,'RHG65 RHG66 RHG13'),
    (969386,969581,969580,'28 JUL 1817',G,'RHG67 RHG14 RHG15'),
    (969387,969583,969584,None,None,'NOB1 RHG82 BGE1'),
    (969388,969583,969585,'17 OCT 1816',B,'RHG82 WAP58'),
    (969389,969313,969582,'5 FEB 1821',B,'BGE1 BGE6 RHG78 RHG79'),
    (969390,969587,969588,None,None,'RHG69 RHG70'),
    (969391,969594,969595,None,None,'RHG32'),
])
birth_refs.update({969586:['RHG83'],969589:['RHG84'],969593:['WAP65']})
death_refs.update({
    969546:['RHG69'],969547:['RHG71'],969565:['RHG69'],969569:['RHG37'],969570:['RHG36'],
    969575:['RHG43'],969576:['RHG68'],969577:['RHG68'],969584:['NOB1','RHG164'],969587:['RHG69'],969588:['RHG69'],
})
events.update({
    969329:[('BAPM','4 SEP 1822',B,['HAG1']),*events[969329]],
    969546:[('BURI','10 APR 1860',B,['RHG69'])],
    969547:[('BURI','30 APR 1861',B,['RHG71'])],
    969565:[('BURI','10 JUL 1860',B,['RHG69'])],
    969569:[('BURI','14 AUG 1835',G,['RHG37'])],
    969570:[('BURI','20 MAY 1824',G,['RHG36'])],
    969575:[('BURI','3 JAN 1814',G,['RHG43'])],
    969576:[('BURI','29 APR 1835',G,['RHG68'])],
})


# Les parrains et marraines de la scierie ne suffisent pas à eux seuls.
# Les filiations des cinq enfants Walter reposent sur leurs mariages.
people.extend([
    (969596,969389,False,'Joseph','WALTER','M',('22 OCT 1821',G),None,'','RHG105 WSGQ26 RHG107 RHG108 RHG81','Né à midi, baptisé à dix-huit heures. Un enfant de deux jours meurt à la scierie le 24 octobre. L’acte donne le nom de sa mère mais y appelle le père Joseph. Le rapprochement reste probable.'),
    (969597,969389,False,'Franziska','WALTER','F',('17 FEB 1823',G),('7 JUL 1828',G),'','RHG109 WHK47 RHG111 RHG112','Baptisée le 18 février. Morte à dix-huit heures à la scierie municipale, à cinq ans révolus. Le registre de décès la dit âgée de six ans et rattache son père à Berghaupten.'),
    (969598,969389,False,'Georg','WALTER','M',('21 NOV 1824',G),None,'','RHG113 RHG114 RHG105 RHG109','Baptisé le jour de sa naissance à dix-sept heures. Sa marraine Franziska Walter est aussi celle des deux aînés. Son cousin germain né en 1826 à Berghaupten devient mineur.'),
    (969599,969389,False,'Franz Carl','WALTER','M',('24 APR 1826',G),None,'','RHG115 RHG116 RHG124','Gertrud Brüderle, encore célibataire, est sa marraine à la scierie. En septembre, une femme de ce nom épouse son oncle Joseph Walter à Berghaupten.'),
    (969600,969389,False,'Franz Xaver','WALTER','M',('13 DEC 1829',G),None,'','RHG117 RHG118 RHG119 RHG124','Né à vingt-deux heures et baptisé le 14 à quinze heures et demie. Sa marraine est Gertrud Brüderle, femme de Joseph Walter à Berghaupten.'),
    (969601,969389,False,'Josef','WALTER','M',('9 APR 1839',G),None,'','RHG120 SWN2 RHG105 RHG107 RHG124','À la scierie, il reçoit à son tour le prénom de Joseph. Né à cinq heures, baptisé à quinze heures. Sa marraine Gertrud Brüderle avait déjà accompagné Franz Xaver en 1829.'),
    (969602,969304,False,'Joseph','WALTER','M',None,('28 NOV 1852',B),'Cultivateur','RHG124 RHG162 RHG259 RHG262 BGE1 BWJ10 RHG122 RHG128 RHG133 AWZ5 RHG166 RHG167 AMW34','Frère d’Anton, de Georg, de Franziska et de Maria Anna. Son mariage suit celui de Maria Anna à la même heure. Le curé le dit Hofbauer dans l’Obertal à son décès à 51 ans. Le prénom latin Josephus et l’année 1801 concordent avec ce décès. Un partage de Berghaupten porte son nom en 1852–1853. La notice ne détaille pas les héritiers.'),
    (969603,969392,False,'Gertrud','BRÜDERLE','F',None,('9 MAR 1853',B),'','RHG124 RHG161 RHG163 RHG115 RHG118 RHG120 RHG122 RHG167 RHG168 AWZ5 AMW35','Veuve de Joseph Walter. Chez son beau-frère Georg, les actes de baptême de 1829 et de 1839 la nomment comme marraine. Elle meurt dans l’Obertal à cinquante ans. Un dossier de succession de 1853 au nom de Gertrud Walter à Berghaupten correspond au lieu et à l’année de son décès.'),
    (969604,969304,False,'Franziska','WALTER','F',None,None,'','RHG186 RHG188 RHG259 RHG265 RHG161 RHG172 RHG183 RHG184 RHG105 RHG109 RHG113 RHG124 BGE1 BWJ10','Épouse de Joseph Brüderle. Dès janvier 1826 le ménage est à Schwärzenbach. Entre 1821 et 1824, une fille de Joseph Walter de Berghaupten qui porte son prénom est marraine à la scierie. Le baptême indexé au prénom de Francisca en 1806 reste à vérifier dans le registre.'),
    (969605,969392,False,'Joseph','BRÜDERLE','M',None,('30 JAN 1826',R),'Cultivateur','RHG161 RHG174 RHG163 RHG124 RHG183 RHG184 RHG186 RHG187 RHG188','Fils de Franz et de Magdalena Linhart. Sa sœur Gertrud épouse en 1826 le frère de sa femme, Joseph Walter. Il meurt à 25 ans, cinq jours après la naissance de sa fille Franziska.'),
    (969606,None,False,'Franz','BRÜDERLE','M',None,None,'Cultivateur','RHG163 RHG161 RHG124 RHG247 RHG248','Mari de Magdalena Linhart au décès de celle-ci en 1814. Un Franz Brüderle est témoin au mariage de leur fils Joseph en 1825.'),
    (969607,None,False,'Magdalena','LINHART','F',None,('21 JAN 1814',B),'','RHG163 RHG164 RHG161 RHG124','Épouse de Franz Brüderle. Morte à vingt et une heures, inhumée le 23 janvier à dix heures. Les témoins s’appellent Joseph Walter et Joseph Geppert.'),
    (969608,969304,False,'Maria Anna','WALTER','F',None,('31 JUL 1833',B),'','RHG162 RHG259 RHG264 RHG173 RHG197 RHG198 RHG124 RHG169 RHG178 RHG179 GWB6 RHG180','Mariée le même jour que son frère Joseph. Marianne à la naissance de sa fille. Le registre lui donne 37 ans à son décès, dix-neuf jours après la naissance de Georg. Le baptême indexé en 1803 sous Marianna ne correspond pas à cet âge.'),
    (969609,969400,False,'Johannes','BIEDERMANN','M',None,None,'Journalier','RHG162 RHG169 RHG178 GWB6 RHG180 RHG181 RHG192 RHG193 AWZ31 BGE3 RHG197 RHG202 RHG209 RHG223 RHG224','Mari de Maria Anna Walter, puis de Bernhardina Lienhard. En 1828, le prêtre lui donne le métier de journalier à la naissance de Marianne.'),
    (969610,969393,False,'Magdalena','WALTER','F',('8 JUL 1827',B),None,'','RHG122 RHG123 RHG124','Née à deux heures du matin, baptisée à dix heures. Le numéro 19 apparaît à deux reprises, la première ligne ayant été barrée.'),
    (969611,969393,False,'Franziska','WALTER','F',('11 JAN 1830',B),None,'','KWA18 RHG227 RHG229 RHG231 RHG233 KWA3 KWA4 RHG124 RHG175 GWB3 GWB4','Le premier acte de 1830 donne Gertrud Brüderle pour mère. Son mariage avec Michael Zapf rappelle sa date de naissance. Deux de ses homonymes sont nées en 1829. Sa cousine Franziska Brüderle la choisit plusieurs fois comme marraine.'),
    (969612,969393,False,'Georg','WALTER','M',('2 MAY 1832',B),None,'','AWZ9 RHG126 RHG124','Son père Joseph est cultivateur. Parmi ses cousins germains du même nom se trouvent Georg, né à la scierie en 1824, et le fils d’Anton, né en 1826.'),
    (969613,969393,False,'Franz','WALTER','M',('4 MAY 1834',B),None,'','RHG127 RHG136 RHG124','Né et baptisé à cinq heures du matin. Le registre cite Franz Brüderle parmi les témoins.'),
    (969614,969393,False,'Theresia','WALTER','F',('7 AUG 1838',B),None,'','RHG128 RHG129 RHG124','Baptisée dans l’après-midi de sa naissance. Franziska Schirmeier, épouse du scieur de Gengenbach, est citée dans le registre.'),
    (969615,969393,False,'Karolina','WALTER','F',('JAN 1842',B),None,'','RHG130 RHG131 RHG132 RHG124','Le début de sa naissance se lit en bas de page, ses parents et sa marraine sur la suivante. Franziska, femme de Georg le scieur, est nommée en son absence.'),
    (969616,969393,False,'Antonius','WALTER','M',('8 MAR 1848',B),None,'','RHG133 RHG134 RHG124','Baptisé le 9 mars. Son parrain Anton Walter est journalier. Sa marraine Franziska Schirmaier est l’épouse de Georg à Gengenbach.'),
    (969617,969397,False,'Michael','ZAPF','M',('18 SEP 1833',B),None,'Mineur','GWB6 RHG231 RHG233 GWB7 KWA3 KWA4 RHG175','Né à neuf heures du matin, dix jours après Xaver Walter. En 1857, il épouse une cousine germaine de Xaver, Franziska Walter.'),
    (969618,969326,False,'Michael','ZAPF','M',None,('28 MAY 1834',B),'Journalier','RHG180 RHG181 RHG269 RHG270 RHG127 GWB6 KWA3 AWZ31 AWZ1 AWZ2 KZP1','Fils de Josef Zapf et de Katharina Kranz. Sa femme Franziska Biedermann est nommée à la naissance et au mariage de leur fils. Il meurt en mai 1834, avant la naissance de sa fille Francisca. Un autre Michael Zapf, fils de Mathias, est parrain de Franziska Walter en 1817.'),
    (969619,969378,False,'Franziska','BIEDERMANN','F',None,('BEF 9 JUL 1857',''),'','RHG180 RHG181 RHG127 RHG269 GWB6 KWA3 GWB10 RHG69','Fille de Martin Biedermann et Katharina Armbruster. Son fils Michael épouse en 1857 une cousine du mari de sa sœur Karolina.'),
    (969620,969395,False,'Maria Anna','BIEDERMANN','F',('10 OCT 1828',B),('30 MAY 1831',B),'','RHG169 RHG170 RHG162 AWZ31 AWZ32','Le curé la nomme Marianne comme sa mère dans le corps du baptême. La table donne les prénoms Maria Anna.'),
    (969621,969395,False,'Georg','BIEDERMANN','M',('12 JUL 1833',B),None,'','GWB6 RHG182 RHG162 RHG178 RHG196','Né à six heures du matin, fils de Johannes et de Maria Anna Walter. Le registre de décès mentionne sa mère le 31 du même mois. Le décès d’un Georg de sept mois en avril 1834 présente un écart d’âge.'),
    (969622,None,False,'Bernhardina','LIENHARD','F',None,None,'','RHG180 RHG181 RHG178 RHG202 RHG209 RHG223 RHG224','Seconde épouse de Johannes Biedermann. Leur mariage a lieu en octobre 1833 à Berghaupten.'),
    (969623,969394,False,'Franziska','BRÜDERLE','F',('25 JAN 1826',S),None,'','RHG183 RHG184 RHG161 RHG185 RHG205 RHG206 RHG207 RHG213 RHG227','Née à dix-sept heures à Schwärzenbach, baptisée à Gengenbach le 26 à seize heures. On peut lire le même événement dans les deux paroisses. Elle épouse Georg Repple le 24 septembre 1846 à Berghaupten.'),
    (969624,None,False,'Josef','WUẞLER','M',None,None,'Charron','RHG152 RHG153 RHG138 RHG143 RHG144 BLB13 BLB14 BLB15 BAW6','Le contrat du 4 juillet 1907 le situe à Berghaupten. Le charron de Neuhausen figure dans l’annuaire de 1927. Le rattachement au fils de Joseph et Theresia né en 1875 reste à établir.'),
    (969625,None,False,'Franziska','GÖPPERT','F',None,None,'','RHG152 RHG153 RHG149 RHG150 RHG151 RHG147','Le contrat de 1907 la nomme aux côtés du charron. Les anniversaires de Neuhausen donnent la forme Geppert, à comparer avec Göppert.'),
])
unions.extend([
    (969392,969606,969607,None,None,'RHG163 RHG161 RHG124'),
    (969393,969602,969603,'18 SEP 1826',B,'RHG124 RHG162'),
    (969394,969605,969604,'24 NOV 1825',B,'RHG161 RHG172 RHG174'),
    (969395,969609,969608,'18 SEP 1826',B,'RHG162 RHG124 RHG173'),
    (969396,969617,969611,'9 JUL 1857',B,'KWA3 KWA4 RHG175'),
    (969397,969618,969619,'7 JAN 1833',B,'RHG180 RHG181 GWB6 KWA3'),
    (969398,969609,969622,'21 OCT 1833',B,'RHG180 RHG181'),
    (969399,969624,969625,None,None,'RHG152 RHG153'),
])
order[969389]=[969596,969597,969598,969599,969600,969601]
order[969393]=[969610,969611,969612,969613,969614,969615,969616]
birth_refs.update({
    969596:['RHG105'],969597:['RHG109'],969598:['RHG113'],969599:['RHG115'],969600:['RHG117','RHG118'],969601:['RHG120'],
    969610:['RHG122'],969611:['KWA18'],969612:['AWZ9'],969613:['RHG127'],969614:['RHG128'],969615:['RHG130','RHG131'],969616:['RHG133'],
    969617:['GWB6'],969620:['RHG169'],969621:['GWB6'],969623:['RHG183','RHG184'],
})
death_refs.update({
    969597:['RHG111'],969602:['AWZ5'],969603:['RHG167'],969607:['RHG163'],969608:['RHG178'],969618:['KWA3'],969619:['KWA3'],
})
events.update({
    969596:[('BAPM','22 OCT 1821',G,['RHG105'])],
    969597:[('BAPM','18 FEB 1823',G,['RHG109']),('BURI','10 JUL 1828',G,['RHG111'])],
    969598:[('BAPM','21 NOV 1824',G,['RHG113'])],
    969599:[('BAPM','24 APR 1826',G,['RHG115'])],
    969600:[('BAPM','14 DEC 1829',G,['RHG117','RHG118'])],
    969601:[('BAPM','9 APR 1839',G,['RHG120'])],
    969602:[('BURI','30 NOV 1852',B,['AWZ5'])],
    969603:[('BURI','11 MAR 1853',B,['RHG167'])],
    969607:[('BURI','23 JAN 1814',B,['RHG163'])],
    969610:[('BAPM','8 JUL 1827',B,['RHG122'])],
    969611:[('BAPM','12 JAN 1830',B,['KWA18'])],
    969613:[('BAPM','4 MAY 1834',B,['RHG127'])],
    969614:[('BAPM','7 AUG 1838',B,['RHG128'])],
    969616:[('BAPM','9 MAR 1848',B,['RHG133'])],
    969620:[('BAPM','12 OCT 1828',B,['RHG169'])],
    969623:[('BAPM','26 JAN 1826',G,['RHG183','RHG184'])],
})
relations.append((969355,969624,'Identité possible','Identité possible','BAW6 RHG152 RHG138 BLB13 BLB14 BLB15'))
people.extend([
    (969626,None,False,'Mathias','BIEDERMANN','M',None,('6 OCT 1833',B),'Journalier','RHG162 RHG180 RHG192 RHG178 RHG179','Père de Johannes. Il meurt veuf d’Ursula en octobre 1833. Le même mois, son fils, qui vient de perdre Maria Anna Walter, se remarie.'),
    (969627,None,False,'Ursula','RÖGGLE','F',None,('27 APR 1823',B),'','RHG192 RHG193 RHG178 RHG180 RHG162','Épouse de Mathias Biedermann. Le mariage de son fils en 1833 et les décès des deux époux éclairent le prénom difficile à lire en 1826.'),
    (969628,969394,False,'Katharina','BRÜDERLE','F',None,('21 APR 1826',B),'','RHG188 RHG189 GWB11 RHG191 RHG161 RHG186','Le décès la donne pour fille de Joseph Brüderle et de Franziska Walter. La petite Katharina Walter née le 12 août 1824 d’une Franziska célibataire pourrait être la même enfant. Le baptême ne nomme pas le père.'),
])
unions.extend([
    (969400,969626,969627,None,None,'RHG192 RHG178 RHG180 RHG162'),
])
death_refs.update({969605:['RHG186'],969620:['AWZ31'],969626:['RHG178'],969627:['RHG192'],969628:['RHG188']})
events.update({
    969605:[('BURI','2 FEB 1826',G,['RHG186'])],
    969584:[('BURI','10 APR 1814',B,['NOB1'])],
    969627:[('BURI','29 APR 1823',B,['RHG192'])],
    969628:[('BURI','24 APR 1826',B,['RHG188'])],
})
order[969394]=[969628,969623]
order[969378]=[969619,969589,969593,969333,969640]

# Deux cousines germaines, Franziska Brüderle et Franziska Walter.
# Les actes de 1854 et 1856 identifient la marraine par ses deux parents.
people.extend([
    (969629,969401,False,'Georg','REPPLE','M',('14 SEP 1827',B),None,'Cultivateur','RHG208 RHG123 RHG206 RHG207 RHG214 RHG215 BWF2 RHG230 RHG241','Né à vingt-trois heures, baptisé le 16 à dix heures. La date est reprise à son mariage avec Franziska Brüderle. On retrouve aussi la graphie Räpple.'),
    (969630,None,False,'Joseph','REPPLE','M',None,('30 NOV 1858',B),'','RHG208 RHG206 RHG230','Père de Georg. Les actes de décès de sa femme et de lui se suivent sur la même page, à une semaine d’intervalle.'),
    (969631,None,False,'Magdalena','','F',None,('23 NOV 1858',B),'','RHG208 RHG206 RHG230 RHG240 RHG241','Mère de Georg et épouse de Joseph. Son nom de naissance, qui semble commencer par un K, reste à déchiffrer.'),
    (969632,969402,False,'Leopold','REPPLE','M',('20 DEC 1847',B),None,'','BWF2 RHG212 RHG206 RHG227','Né à midi, baptisé le lendemain à dix heures. Karl Repple est son parrain, Franziska Walter sa marraine.'),
    (969633,969402,False,'Karolina','RÄPPLE','F',('1850',B),None,'','RHG225 RHG226 RHG239','Un ajout en marge et une ligne intercalée dans la table signalent sa naissance. On croit lire le 21 août. Le relevé retient la graphie Räpple.'),
    (969634,969402,False,'Theresia','REPPLE','F',('3 MAY 1854',B),None,'','RHG227 RHG228 RHG206','Baptisée le 4 mai. Le prêtre nomme les parents de sa marraine Franziska Walter, Joseph Walter et Gertrud Brüderle.'),
    (969635,969402,False,'Luise','REPPLE','F',('28 NOV 1856',B),('30 JUN 1859',B),'','RHG229 RHG227 RHG244 RHG245 RWG35','Son parrain et sa marraine sont ceux de sa sœur Theresia. Le texte du décès la dit morte à six heures du matin, à deux ans et demi.'),
    (969636,969402,False,'Marie Anna','REPPLE','F',('8 APR 1859',B),None,'','RHG231 GWB14 KWA3','Baptisée le 10 avril. Sa marraine Franziska Walter est désormais désignée par le nom et le métier de son mari Michael Zapf, mineur.'),
    (969637,969402,False,'Euphrosina','RÄPPLE','F',('11 OCT 1864',B),None,'','RHG233 RHG231 KWA3','Baptisée le 13 octobre. Le prêtre écrit Räpple et nomme à nouveau Franziska Walter, femme du mineur Michael Zapf.'),
    (969638,969402,False,'Gottfried','REPPLE','M',('21 OCT 1869',B),('23 DEC 1869',B),'','RHG234 RHG235 RHG233','Baptisé le 22 octobre. Il meurt à deux mois et est inhumé le jour de Noël.'),
    (969639,969395,False,'Joseph','BIEDERMANN','M',('25 FEB 1830',B),None,'','RHG197 RHG198 RHG169 RHG162','Né à onze heures et baptisé le 28 à dix heures. Il a le même parrain et la même marraine que sa sœur Maria Anna. La table l’appelle Josef.'),
    (969640,969378,False,'Georg','BIEDERMANN','M',('2 APR 1827',B),('DEC 1834',B),'','RHG122 RHG196 RHG201','Frère de Karolina. L’acte n° 38 donne ses deux parents et un âge de sept ans et huit mois. Un autre enfant du même nom est mort en avril.'),
    (969641,969398,False,'Georg','BIEDERMANN','M',('29 JUN 1836',B),None,'','RHG202 RHG203 RHG180 RHG196','Né à une heure et baptisé à six heures. Son père avait déjà donné ce prénom à un fils de Maria Anna Walter en 1833.'),
    (969642,969398,False,'Magdalena','BIEDERMANN','F',('16 DEC 1838',B),None,'','RHG209 RHG129 RHG202','Le curé donne au parrain Anton Walter le titre de conseiller municipal. La marraine est Genovefa Geppert, épouse de Xaver Armbruster.'),
    (969643,969398,False,'Philipp','BIEDERMANN','M',('1 MAY 1841',B),('30 AUG 1841',B),'','RHG223 RHG224 RHG209','Baptisé le jour de sa naissance. Son parrain Anton Walter, journalier, est aussi le premier témoin nommé à son inhumation le 1ᵉʳ septembre.'),
    (969644,969400,False,'Georg','BIEDERMANN','M',None,None,'','BGE3 RHG211 RHG162 RHG180','Fils de Mathias et de feue Ursula Röggle. Il épouse Catharina Zapf deux ans après le mariage de son frère Johannes.'),
    (969645,969404,False,'Catharina','ZAPF','F',None,None,'','BGE3 RHG211','Fille de Michael et de Marianne Geppert. Elle épouse Georg Biedermann à huit heures du matin le 5 mai 1828.'),
    (969646,None,False,'Michael','ZAPF','M',None,None,'','BGE3 RHG211 RHG271','Le mariage de Catharina en 1828 l’associe à Marianne Geppert. Il ne faut pas le confondre avec l’époux de Franziska Biedermann.'),
    (969647,None,False,'Marianne','GEPPERT','F',None,None,'','BGE3 RHG211','Mère de Catharina Zapf, mariée en 1828 à Berghaupten.'),
    (969648,969405,False,'Sophia','BIEDERMANN','F',('6 OCT 1841',B),None,'','RHG216 RHG217 GWB10 WAP65','Née à vingt heures et baptisée le lendemain à huit heures et demie. Le prêtre donne les parents de sa mère célibataire et nomme sa marraine Theresia Biedermann.'),
    (969649,969375,False,'Serafina','ARMBRUSTER','F',('17 DEC 1847',B),None,'','BWF2 RHG218 RHG219 WAP34','Fille de Theresia Armbruster, encore célibataire à sa naissance. La marge mentionne la reconnaissance par Joseph Sandhas. Ses parents se marient le 14 juin 1849.'),
])
unions.extend([
    (969401,969630,969631,None,None,'RHG208 RHG206 RHG230'),
    (969402,969629,969623,'24 SEP 1846',B,'RHG206 RHG207 RHG213 RHG215'),
    (969403,969644,969645,'5 MAY 1828',B,'BGE3 RHG211'),
    (969404,969646,969647,None,None,'BGE3'),
    (969405,None,969333,None,None,'RHG216 RHG217'),
])
order[969395]=[969620,969639,969621]
order[969398]=[969641,969642,969643]
order[969402]=[969632,969633,969634,969635,969636,969637,969638]
birth_refs.update({
    969629:['RHG208'],969632:['BWF2'],969633:['RHG225','RHG226','RHG239'],969634:['RHG227'],969635:['RHG229'],969636:['RHG231'],
    969637:['RHG233'],969638:['RHG234'],969639:['RHG197'],969640:['RHG122'],969641:['RHG202'],969642:['RHG209'],
    969643:['RHG223'],969648:['RHG216'],969649:['BWF2'],
})
death_refs.update({
    969630:['RHG230'],969631:['RHG230'],969635:['RHG244','RHG245'],969638:['RHG235'],969640:['RHG196'],969643:['RHG224'],
})
events.update({
    969629:[('BAPM','16 SEP 1827',B,['RHG208'])],
    969631:[('BURI','26 NOV 1858',B,['RHG230'])],
    969632:[('BAPM','21 DEC 1847',B,['BWF2'])],
    969634:[('BAPM','4 MAY 1854',B,['RHG227'])],
    969635:[('BAPM','30 NOV 1856',B,['RHG229']),('BURI','2 JUL 1859',B,['RHG244','RHG245'])],
    969636:[('BAPM','10 APR 1859',B,['RHG231'])],
    969637:[('BAPM','13 OCT 1864',B,['RHG233'])],
    969638:[('BAPM','22 OCT 1869',B,['RHG234']),('BURI','25 DEC 1869',B,['RHG235'])],
    969639:[('BAPM','28 FEB 1830',B,['RHG197'])],
    969640:[('BAPM','4 APR 1827',B,['RHG122'])],
    969641:[('BAPM','29 JUN 1836',B,['RHG202'])],
    969643:[('BAPM','1 MAY 1841',B,['RHG223']),('BURI','1 SEP 1841',B,['RHG224'])],
    969648:[('BAPM','7 OCT 1841',B,['RHG216'])],
    969649:[('BAPM','18 DEC 1847',B,['BWF2'])],
})

people.extend([
    (969650,969407,False,'Magdalena','HUBER','F',None,None,'','RHG247 RHG248 RHG85','Elle épouse Franz Brüderle, veuf de Magdalena Linhart. Elle est la mère de Katharina en 1815 et marraine de Martin Lienhard en 1817.'),
    (969651,969406,False,'Katharina','BRÜDERLE','F',('24 NOV 1815',B),None,'','RHG248 RHG249 RHG247','Née à huit heures. Son parrain est Johannes Brüderle. Sa marraine Katharina Armbruster est l’épouse de Martin Biedermann, lui aussi présent.'),
    (969652,None,False,'Mathias','HUBER','M',None,None,'Journalier','RHG247','Père de Magdalena, mariée en février 1815 à Berghaupten.'),
    (969653,None,False,'Barbara','','F',None,None,'','RHG247','Mère de Magdalena Huber. Son nom de naissance, peut-être Kranz, reste à vérifier.'),
])
unions.extend([
    (969406,969606,969650,'6 FEB 1815',B,'RHG247 RHG248'),
    (969407,969652,969653,None,None,'RHG247'),
])
birth_refs[969651]=['RHG248']
events[969651]=[('BAPM','24 NOV 1815',B,['RHG248'])]

# L’index des baptêmes fait apparaître un sixième prénom.
# Il ne permet pas de fixer la paroisse de Franciscus.
people.extend([
    (969654,969304,True,'Franciscus','WALTER','M',('1792',''),None,'','RHG260 RHG259 RHG266 RHG267 RWG3 RHG280','Le relevé allemand de baptême retourne ce prénom et 1792 avec les critères Josephi Walter et Victoria Geppert. Il pourrait être l’aîné de la fratrie de Berghaupten. Le registre d’origine reste à trouver.'),
    (969655,969397,False,'Francisca','ZAPF','F',('12 SEP 1834',B),None,'','RHG127 RHG269 RHG270 RHG180','Fille posthume de Michael Zapf et de Franziska Biedermann. La croix devant le nom de son père concorde avec le décès de mai.'),
    (969656,969318,False,'Magdalena','BRÜDERLE','F',None,('22 JUN 1834',B),'','RHG196 RHG201 AWZ1 BAW16','Fille de Karl Brüderle, journalier, et de Maria Anna Zopf. L’acte de décès intercalé au n° 25 ½ indique une demi-heure de vie.'),
])
birth_refs[969654]=['RHG260','RHG259']
birth_refs[969655]=['RHG127']
death_refs[969656]=['RHG196','RHG201']
events[969655]=[('BAPM','12 SEP 1834',B,['RHG127'])]
people.append((969657,969326,False,'Jakob','ZAPF','M',('19 JUN 1811',B),('5 JUL 1811',B),'','RHG274 RHG275 RHG276 RHG277','Né à huit heures du soir. Les actes de naissance et de décès nomment Joseph Zapf et Katharina Kranz. Le petit garçon meurt seize jours après sa naissance.'))
birth_refs[969657]=['RHG274']
death_refs[969657]=['RHG276']
events[969657]=[('BURI','7 JUL 1811',B,['RHG276'])]
death_refs.update({969402:['RHG278'],969403:['RHG278']})
events.update({
    969402:[('BURI','26 FEB 1814',B,['RHG278'])],
    969403:[('BURI','20 FEB 1814',B,['RHG278'])],
})

# Deuxième mariage du frère d’Anton et enfants de la famille de Biberach.
BIB='Biberach, Bade, Allemagne'
people.extend([
    (969658,969409,False,'Ottilia','KÄLBLE','F',('DEC 1808',''),None,'','AMW2 AMW3 AMW6 AMW12 AMW37 AMW38 AMW39','Fille de Michael et Margaretha de Biberach. Le jour de sa naissance paraît être le 14 mais le dernier chiffre est taché. Au mariage de 1861, ses parents sont déjà décédés. Un dossier de partage de 1881 au nom d’Ottilia Walter reste à vérifier.'),
    (969659,None,False,'Michael','KÄLBLE','M',None,('FEB 1832',BIB),'Journalier','AMW2 AMW14 AMW16 AMW18 AMW20 AMW22 AMW23 AMW24 AMW25','Citoyen de Biberach, mari de Margaretha Buchholz. Âgé d’environ 56 ans à son décès, à six heures et demie du soir. Le jour est surchargé dans l’acte n° 5.'),
    (969660,None,False,'Margaretha','BUCHHOLZ','F',None,('26 JUL 1850',BIB),'','AMW2 AMW14 AMW16 AMW18 AMW20 AMW21 AMW22 AMW23','Veuve de Michael Kälble. Elle meurt vers cinq heures et demie du soir à 76 ans. La famille se retrouve probablement dans le partage de Biberach ouvert en 1850.'),
    (969661,969409,False,'Magdalena','KÄLBLE','F',('16 JUL 1810',BIB),None,'','AMW14 AMW15','La ligne 26 du tableau des naissances de Biberach donne le nom de ses deux parents.'),
    (969662,969409,False,'Zezilia','KÄLBLE','F',('24 SEP 1813',BIB),None,'','AMW16 AMW17','Née à deux heures du matin, baptisée à onze heures. Sa marraine semble s’appeler elle aussi Zezilia.'),
    (969663,969409,False,'Xaver','KÄLBLE','M',('14 OCT 1815',BIB),None,'','AMW18 AMW19','Né à neuf heures, baptisé le lendemain à seize heures. Son parrain Johannes Kälble vient de Fußbach et sa marraine Zezilia Buchholz de Zell.'),
    (969664,969318,False,'Franziska','BRÜDERLE','F',('2 APR 1844',B),('3 NOV 1844',B),'','AWZ33 AWZ34 AMW72 HAG4 AWZ29','Le curé la baptise à deux heures de l’après-midi. Sa marraine, Franziska Zapf, est l’épouse d’Andreas Wüßler à Ohlsbach. La date de décès ajoutée près du baptême se retrouve dans l’acte n° 31. Elle meurt à six heures du matin, à sept mois.'),
    (969665,969330,False,'Theresia','WÜSSLER','F',('29 AUG 1838',O),None,'','WHK72 WAI19 AMW55','Le registre nomme Augustin Wüßler d’Ohlsbach et Maria Anna Zapf, épouse de Carl Brüderle à Berghaupten. La Theresia décédée en 1839 à la page 429 est une femme mariée.'),
    (969666,969330,False,'Franziska','WÜSSLER','F',('4 NOV 1839',O),('9 DEC 1839',O),'','AMW47 SWN2 AMW49 AMW50 AMW53 AMW54','Née à sept heures, baptisée à quinze heures et demie. Le parrain et la marraine de sa sœur Theresia reviennent pour elle. Augustin Wüßler est aussi témoin au décès, cinq semaines plus tard.'),
    (969667,969330,False,'Carolina','WÜSSLER','F',('17 SEP 1840',O),('17 SEP 1840',O),'','AMW56 AMW57 AMW58 AMW59','La sage-femme la baptise en urgence. Son père déclare sa naissance. L’enfant meurt aussitôt et est inhumée le 19 septembre.'),
    (969668,969330,False,'Euphrosina','WÜSSLER','F',('24 JAN 1842',O),('19 MAR 1842',O),'','AMW60 AMW61 AMW62 BLB30','Née à vingt et une heures. Sa marraine est Maria Anna Zapf, épouse de Karl Brüderle. Le parrain est Joseph Wüßler, vigneron à Ohlsbach. Le curé lui donne sept semaines en mars.'),
    (969669,None,False,'Michael','WÜSSLER','M',None,('BEF 15 FEB 1836',''),'Vigneron','AMW68 AMW70 AWZ29 SWN17 AMW45 AMW74 AMW307 RHG108 JWO1 JWO12','Le registre de Gengenbach le situe à Ohlsbach. Le mariage de Benedict le dit déjà décédé et l’acte de décès de Theresia le nomme comme époux. Le décès du 24 août 1821 à Ohlsbach ne nomme aucune épouse. Il demeure une piste. Le mariage de Joseph, en 1842, donne le nom de sa femme. Le veuf d’une Magdalena, mort en 1823, correspond à un autre foyer.'),
    (969670,None,False,'Theresia','BAUER','F',None,('2 AUG 1836',O),'','AMW68 AMW69 AMW70 AMW74 AMW42 AMW44 AMW45 JWO1 JWO11','Le curé la dit veuve de Michael Wüßler, vigneron à Ohlsbach. Morte à 64 ans et inhumée deux jours plus tard. Son patronyme se lit plus facilement dans le registre des décès que dans les mariages. Joseph Wüßler est le second témoin de son décès. L’acte ne précise pas le lien du témoin avec la défunte.'),
    (969671,969410,True,'Benedict','WÜSSLER','M',None,None,'Vigneron','AMW70 AWZ30 AMW68 AMW74 AMW197 AMW199 AMW201','Le mariage le dit fils de feu Michael et de Theresia. Le patronyme de sa mère est difficile à lire. Le décès de la veuve à Ohlsbach et le relevé du mariage appuient la lecture Bauer. La notice de succession couvre les années 1881 à 1911.'),
    (969672,969416,True,'Cäcilia','FICHT','F',('1810',O),('8 APR 1864',O),'','AMW70 AMW197 AMW199 AMW200 AMW202 AMW208 AMW224','Zezilia au mariage, Zäzilia dans le répertoire des partages. Elle meurt à 53 ans, épouse du vigneron Benedict Wüßler. Le nom Ficht est plus lisible au décès. Le rapprochement avec la fille de Martin, née probablement le 16 novembre 1810, reste à contrôler.'),
    (969673,969411,False,'Maria Anna','WÜSSLER','F',('8 JUN 1837',O),None,'','AMW197 HGA6 AMW70 AMW202','Née à Ohlsbach à dix heures du matin. Le registre cite Michael et Ursula Faller, épouse de Bernhard Ficht.'),
])
unions.extend([
    (969408,969313,969658,'18 JUL 1861',G,'AMW2 AMW3 AMW6'),
    (969409,969659,969660,None,None,'AMW2 AMW14 AMW16 AMW18 AMW20 AMW23'),
    (969410,969669,969670,None,None,'AMW68 AMW70 AMW74'),
    (969411,969671,969672,'15 FEB 1836',G,'AMW70 AWZ30 AMW197 AMW199'),
])
order[969318]=[969656,969415,969416,969417,969664,969351]
birth_refs.update({969313:['AMW2','AMW4','AMW5'],969658:['AMW2'],969661:['AMW14'],969662:['AMW16'],
                   969663:['AMW18'],969664:['AWZ33'],969665:['WHK72'],969666:['AMW47'],969667:['AMW56'],
                   969668:['AMW60'],969673:['AMW197']})
death_refs.update({969313:['AMW6'],969582:['AMW1'],969659:['AMW23'],969660:['AMW20'],969664:['AMW72'],
                   969666:['AMW53'],969667:['AMW58'],969668:['AMW62'],969669:['AMW70'],969670:['AMW68'],969672:['AMW199']})
events.update({
    969313:[('BURI','29 MAY 1866',G,['AMW6'])],969582:[('BURI','31 DEC 1860',G,['AMW1'])],
    969660:[('BURI','29 JUL 1850',BIB,['AMW20'])],969662:[('BAPM','24 SEP 1813',BIB,['AMW16'])],
    969663:[('BAPM','15 OCT 1815',BIB,['AMW18'])],
    969664:[('BAPM','2 APR 1844',B,['AWZ33']),('BURI','5 NOV 1844',B,['AMW72'])],
    969666:[('BAPM','4 NOV 1839',O,['AMW47']),('BURI','11 DEC 1839',O,['AMW53'])],
    969667:[('BAPM','17 SEP 1840',O,['AMW56']),('BURI','19 SEP 1840',O,['AMW58'])],
    969668:[('BAPM','25 JAN 1842',O,['AMW60']),('BURI','21 MAR 1842',O,['AMW62'])],
    969670:[('BURI','4 AUG 1836',O,['AMW68'])],969672:[('BURI','11 APR 1864',O,['AMW199'])],
})
relations.extend([
    (969664,969411,'Marraine','Filleule','AWZ33 AWZ29'),
    (969665,969401,'Marraine','Filleule','WHK72'),
    (969666,969401,'Marraine','Filleule','AMW47'),
    (969668,969401,'Marraine','Filleule','AMW60'),
    (969665,969383,'Parrain possible','Filleule possible','WHK72 SWN17'),
    (969666,969383,'Parrain possible','Filleule possible','AMW47 AMW53 SWN17'),
])
people.extend([
    (969674,969411,False,'Benedikt','WÜSSLER','M',('3 MAR 1841',O),None,'','AMW228 AMW197','Le fils du vigneron d’Ohlsbach reçoit le prénom de son père. Michael Ficht et Ursula Faller figurent au baptême. Une croix en marge ne suffit pas à dater un décès.'),
    (969675,None,False,'Martin','FICHT','M',None,None,'Vigneron','AMW208 AMW70 AMW224','Le registre des naissances de 1810 nomme Martin Ficht, vigneron d’Ohlsbach. Son prénom concorde avec le mariage de 1836.'),
    (969676,None,False,'Magdalena','LANG','F',None,None,'','AMW208 AMW224 AMW70','Le nom de la mère de Cäcilia paraît se lire Lang dans le tableau de 1810. Cette lecture reste à confirmer, notamment par le mariage des parents.'),
])
unions.append((969416,969675,969676,None,None,'AMW208 AMW224'))
birth_refs.update({969672:['AMW208'],969674:['AMW228']})
events[969674]=[('BAPM','4 MAR 1841',O,['AMW228'])]
people.extend([
    (969677,969330,False,'Justina','WÜSSLER','F',('16 MAY 1843',O),None,'','AMW275 AMW60','Joseph Wüßler, vigneron à Ohlsbach, et Maria Anna Zapf, femme de Karl Brüderle de Berghaupten, sont déjà cités au baptême d’Euphrosina.'),
    (969678,969330,False,'Veronica','WÜSSLER','F',('8 SEP 1844',O),None,'','AMW276 AMW275','Même couple de parrain et marraine que chez sa sœur Justina. Son père est le journalier Andreas Wüßler, sa mère Franziska Zapf.'),
    (969679,None,False,'Michael','BILLIAN','M',None,('30 OCT 1832',B),'Maître tailleur','AMW225 AMW260 AMW226 AWZ11 AMW262 AMW157 BGE2 AMW251 AMW252 AMW253','Veuf de Walburga Hilberer, il se remarie en novembre 1820. À son décès il est marié et âgé de 50 ans. Il porte le nom du témoin au mariage de Zözilia Brüderle et exerce le métier du débiteur de 1820. Une parenté avec Ursula Billian reste à démontrer.'),
    (969680,None,False,'Walburga','HILBERER','F',None,('1820',B),'','AMW260 AMW261 AMW225 AMW226','Épouse du tailleur Michael Bilian, mère de Maria Anna. Le remariage de son veuf le 6 novembre 1820 rappelle son nom.'),
    (969681,969417,False,'Maria Anna','BILIAN','F',None,None,'','AMW225 AMW259','Le premier baptême du registre de 1814 à Berghaupten donne le métier de son père. Johann Brüderle, bourgeois et journalier, est témoin. Il reste à l’identifier.'),
])
unions.append((969417,969679,969680,None,None,'AMW225 AMW260 AMW226'))
birth_refs.update({969677:['AMW275'],969678:['AMW276']})
death_refs.update({969679:['AWZ11'],969680:['AMW260']})
events[969681]=[('BAPM','JAN 1814',B,['AMW225'])]
relations.extend([
    (969677,969401,'Marraine','Filleule','AMW275'),
    (969678,969401,'Marraine','Filleule','AMW276'),
    (969316,969679,'Témoin possible','Mariée possible','BGE2 AMW157 AWZ11'),
])
people.append((969682,969411,False,'Jakob','WÜSSLER','M',('9 JUL 1839',O),('9 JUL 1839',O),'','AMW301 AMW302 AMW303 AMW304 AMW306','Né à neuf heures du soir, il est baptisé en urgence par la sage-femme et meurt le même soir. L’acte de décès permet de le distinguer du fils de Paul et de Christina, né le 22 juillet.'))
birth_refs[969682]=['AMW301']
death_refs[969682]=['AMW302']
events[969682]=[('BAPM','9 JUL 1839',O,['AMW301']),('BURI','12 JUL 1839',O,['AMW302'])]
order[969411]=[969673,969682,969674]
people.append((969683,969411,False,'Carolina','WÜSSLER','F',('9 JUL 1846',O),None,'','AMW309 AMW310 AMW305 AMW197 AMW228','La fille de Benedikt et de Cäcilia naît à Ohlsbach, le soir du 9 juillet, sept ans jour pour jour après son frère Jakob. Le lendemain, Michael Ficht et Ursula Faller sont présents à son baptême à Gengenbach.'))
birth_refs[969683]=['AMW309']
events[969683]=[('BAPM','10 JUL 1846',G,['AMW309'])]
events[969393]=[('BAPM','5 MAY 1844',O,['WAI24'])]
order[969411].append(969683)

# Ohlsbach. Noms des parents de Joseph au mariage de 1842.
people.extend([
    (969684,969410,False,'Joseph','WÜSSLER','M',('7 JAN 1799',''),('18 NOV 1861',O),'Vigneron','JWO1 JWO2 JWO3 JWO5 JWO7 AMW68 JWO15 JWO16 JWO17','Le mariage donne sa date de naissance et les noms de ses deux parents décédés. Un Andreas Wüßler, vigneron à Ohlsbach, assiste au mariage. Le lien avec le témoin du décès de Theresia en 1836 reste à vérifier. À sa mort en novembre 1861, le registre de Gengenbach donne son âge, 62 ans, son métier de vigneron à Ohlsbach et le nom de son épouse Justina Armbruster. Il est enterré le 21 novembre.'),
    (969685,969419,False,'Justina','ARMBRUSTER','F',('JUN 1805',''),None,'','JWO1 JWO3 JWO7 JWO14 JWO15 JWO17','Le jour de naissance porté au mariage semble être le 24. Le nom de son père se lit mieux que celui de sa mère. Les actes de Wilhelm et Elisabeth réunissent les noms des deux époux. En 1861, son nom se lit au décès de Joseph. Un partage ouvert à cette date aux noms des époux se poursuit jusqu’en 1903 selon le catalogue.'),
    (969686,None,False,'Jakob','ARMBRUSTER','M',None,None,'Vigneron','JWO1','Le mariage de sa fille Justina le situe à Ohlsbach. Le nom de la mère pourrait se lire Benz, à confirmer.'),
    (969687,969418,False,'Wilhelm','WÜSSLER','M',('27 SEP 1845',O),('30 OCT 1845',O),'','JWO3 SWN16 JWO5 JWO6 JWO14','Il est baptisé le jour de sa naissance. L’annotation en marge donne son décès du 30 octobre, confirmé par l’acte n° 128.'),
    (969688,969418,False,'Elisabeth','WÜSSLER','F',('16 NOV 1846',O),None,'','JWO7 JWO3 JWO14 JWO18','Son prénom est en partie couvert par un cachet. On lit Elisabetha dans l’index. Ursula Baier et le tisserand Andreas Harter sont à nouveau présents au baptême. Un dossier au nom d’Elisabetha Wußler d’Ohlsbach débute en 1903. La notice ne permet pas de reconnaître avec certitude la fille du couple.'),
    (969689,None,False,'Andreas','HARTER','M',None,None,'Tisserand','JWO3 JWO7','Le même nom accompagne celui d’Ursula Baier aux baptêmes des deux enfants de Joseph Wüßler et Justina Armbruster.')
])
unions.extend([
    (969418,969684,969685,'10 NOV 1842',G,'JWO1 JWO2'),
    (969419,969686,None,None,None,'JWO1')
])
birth_refs.update({969684:['JWO1'],969685:['JWO1'],969687:['JWO3'],969688:['JWO7']})
death_refs[969687]=['JWO5']
events[969687]=[('BAPM','27 SEP 1845',O,['JWO3'])]
events[969688]=[('BAPM','16 NOV 1846',O,['JWO7'])]
for child,source in [(969687,'JWO3'),(969688,'JWO7')]:
    relations.append((child,969384,'Marraine','Filleul' if child==969687 else 'Filleule',source))
    relations.append((child,969689,'Parrain','Filleul' if child==969687 else 'Filleule',source))
death_refs[969684]=['JWO15']
events[969684]=[('BURI','21 NOV 1861',O,['JWO15'])]

# L’avis du greffe, signé le 18 juin 1914, atteste la maternité et la tutelle.
# Les deux rapprochements avec Berghaupten ne créent aucune filiation supplémentaire.
people.extend([
    (969736,None,False,'Therese','WUẞLER','F',None,None,'','FRD1 FRD2 FRD3 BAW17','Le greffe de Forbach la nomme comme mère de Frieda, née à Merlebach. La ressemblance avec le prénom de Theresia, baptisée à Berghaupten en 1885, invite à chercher le nom des parents dans les deux communes.'),
    (969737,969424,False,'Frieda','WUẞLER','F',('1 MAR 1914','Merlebach'),None,'','FRD1 FRD2 FRD3 FRD8 FRD9','L’avis du greffe donne deux fois la date du 1ᵉʳ mars. Le mineur Adolph Lehmann représente Frieda comme tuteur. La table des naissances consultée ne permet pas de lui attribuer un numéro d’acte.'),
    (969738,None,False,'Adolph','LEHMANN','M',None,None,'Mineur','FRD1 FRD2 FRD4 PXR1 PXR3 LMW6','Tuteur de Frieda Wußler en juin 1914. Son domicile est au 40 Langestr. à Merlenbach, nom de Merlebach dans l’avis. Il pourrait s’agir du mari de Françoise Wussler, lui aussi mineur à Merlebach.'),
])
unions.append((969424,None,969736,None,None,'FRD1 FRD2'))
birth_refs[969737]=['FRD2','FRD1']
relations.extend([
    (969737,969738,'Tuteur','Pupille','FRD1 FRD2'),
    (969738,969430,'Identité possible','Identité possible','FRD2 PXR1 PXR3 LMW6'),
    (969736,969360,'Identité possible','Identité possible','FRD2 BAW17'),
])

# Berghaupten, L 10 n° 1615, mariage n° 4 de 1828, p. 2.
people.extend([
    (969739,969326,False,'Johannes','ZAPF','M',None,None,'','RHG211 BGE3 AWZ1 AWZ2 KZP13','Le 19 mai 1828 à huit heures, il épouse Maria Anna Dorner. L’acte le dit fils de Joseph Zapf et de Katharina Kranz. Martin et Joseph Zapf sont témoins. Le curé ne précise pas leur lien avec les mariés.'),
    (969740,969426,False,'Maria Anna','DORNER','F',None,None,'','RHG211','Épouse de Johannes Zapf. Le curé indique que ses deux parents sont déjà morts en mai 1828. Sa mère et son époux portent le nom de Zapf.'),
    (969741,None,False,'Johannes','DORNER','M',None,None,'','RHG211','Déjà décédé lors des noces de sa fille Maria Anna en 1828.'),
    (969742,None,False,'Theresia','ZAPF','F',None,None,'','RHG211','Mère de Maria Anna Dorner. Elle est déjà décédée le 19 mai 1828. Sa parenté éventuelle avec les autres Zapf de Berghaupten reste à établir.'),
])
unions.extend([
    (969425,969739,969740,'19 MAY 1828',B,'RHG211 BGE3'),
    (969426,969741,969742,None,None,'RHG211'),
])

people.extend([
    (969743,969326,False,'Philipp','ZAPF','M',('JUL 1812',B),('30 JAN 1826',B),'','KZP6 KZP7 KZP4 KZP5 KZP12','Philipp dans la table des naissances, Pilip dans le registre des décès. En juillet 1812, le jour de la naissance est difficile à lire. Il meurt à treize ans, le 30 janvier à vingt-trois heures. L’acte nomme ses parents Joseph Zapf et Katharina Kranz. Il est inhumé le 2 février à neuf heures.'),
    (969744,969325,False,'Franz Michael','BRÜDERLE','M',('SEP 1812',B),('5 OCT 1812',B),'','KZP8 KZP9 KZP10 KZP11 AWZ15','Deux prénoms à la naissance et un seul au décès. Le 16 septembre paraît le jour le plus probable. L’âge de quatorze jours inscrit au décès du petit Michael ne concorde pas exactement. Le curé l’inhume le 7 octobre.'),
])
birth_refs[969743]=['KZP4','KZP5','KZP12']
death_refs[969743]=['KZP6','KZP7']
events[969743]=[('BURI','2 FEB 1826',B,['KZP6'])]
birth_refs[969744]=['KZP8','KZP9']
death_refs[969744]=['KZP10','KZP11']
events[969744]=[('BAPM','SEP 1812',B,['KZP8']),('BURI','7 OCT 1812',B,['KZP10'])]

birth_refs[969408]=['AWZ13','KZP18']
people.extend([
    (969745,969326,False,'Catharina','ZAPF','F',('15 FEB 1796',''),None,'','KZP16 KZP17 AWZ31 AWZ29','Le mariage n° 18 donne sa date de naissance et nomme son père, Joseph Zapf, bourgeois et journalier à Berghaupten, ainsi que sa mère Catharina Kranz. Ils sont déjà morts en juin 1843.'),
    (969746,None,False,'Joseph','SUHM','M',('16 APR 1798',''),None,'','KZP16 KZP17 KZP19','Veuf à Oberdorf, il se remarie le 1ᵉʳ juin 1843 avec Catharina Zapf. Leurs dates de naissance se lisent dans le corps du mariage.'),
])
unions.append((969427,969746,969745,'1 JUN 1843',G,'KZP16 KZP17'))
birth_refs[969745]=['KZP16']
birth_refs[969746]=['KZP16']

# Les parents nommés dans le mariage de 1815 et les foyers des deux parrains.
people.extend([
    (969747,969354,False,'M. Anna','WÜSSLER','F',None,None,'','MWU1 MWU2 MWU3 HSF10 WHK68 WHK70 BLB37 WHK56 WHK11','Fille de Heinrich et Agatha de Schwärzenbach. Sœur très probable de Jakob, les deux actes citent les mêmes parents à six ans de distance. Marraine de Michael en juillet 1815 à distinguer de sa mère homonyme et de sa propre tante, épouse Späth.'),
    (969748,969429,False,'Georg','WÜSSLER','M',None,None,'Cultivateur à Mittelbach','MWU1 MWU2 MWU3 MWU5 HSF10 WHK68 WHK70 WHK46 WHK54','Georg et son épouse portent tous deux le nom Wüßler avant leurs noces. Un homme du même nom et du même hameau est parrain dans la famille de Jakob.'),
    (969749,None,False,'Mathias','WÜSSLER','M',None,None,'','MWU1 MWU5','Père de Georg, bourgeois de Mittelbach selon le mariage en 1815.'),
    (969750,None,False,'Catharina','HUBER','F',None,None,'','MWU1 MWU5','La lecture Huber au mariage de Georg est confortée par la recherche dans le relevé avec le prénom Katharina.'),
    (969751,969428,False,'Joseph','WÜSSLER','M',('FEB 1818',M),None,'','WHK70 WHK71 WHK68 MWU1','Acte n° 24. Jakob, fils de Heinrich, est parrain comme dans le baptême de Franziska en 1816.')
])
unions.extend([
    (969428,969748,969747,'30 JAN 1815',G,'MWU1 MWU2 MWU3'),
    (969429,969749,969750,None,None,'MWU1 MWU5')
])
birth_refs[969751]=['WHK70','WHK71']

# La filiation de Valentin reste conditionnelle. Les trois mariages sont documentés.
people.extend([
    (969752,969431,False,'Karl','LEHMANN','M',('18 JUL 1845',G),None,'Journalier','KLS1 KLS2 KLS4 SWN16 KLS5 KLS6 KLS7 KLS14 KLS15','Baptisé sous le nom de Carl Müller, fils de Magdalena. La marge donne son nouveau nom, Lehmann. Son mariage indique le 18 juillet 1845 et nomme ses deux parents. Un autre Carl Lehmann est baptisé en mai de la même année.'),
    (969753,969432,False,'Karoline','SUHM','F',('17 OCT 1835','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','KLS1 KLS3 KLS8 WHK52 KLS9 KLS10 KLS11 KLS14 KLS15 KLS16 KLS17 SHT1 SHT2 SHT9 SVL1 VWL33','Carolina au baptême, Caroline dans la table des mariages et Karoline dans l’acte de 1869. Le baptême et le mariage concordent sur sa naissance en 1835 et sur ses parents. Le relevé du mariage donne 1845 à tort. Le nom de Benedict Suhm revient au mariage de ses parents et aux baptêmes de Martin, de Valentin et de Carolina. Son père Valentin et celui de sa cousine M. Anna, Benedict, sont frères.'),
    (969754,None,False,'Ambros','LEHMANN','M',None,None,'Journalier','KLS6 KLS7 KLS4 KLS1','Il épouse Magdalena Müller le 3 juillet 1848. Son nom apparaît en marge du baptême de Carl, puis dans le mariage de son fils en 1869.'),
    (969755,None,False,'Magdalena','MÜLLER','F',None,None,'','KLS4 KLS6 KLS7 KLS1','En 1845, son fils Carl est inscrit sous son nom à elle. Trois ans plus tard, elle épouse Ambros Lehmann.'),
    (969756,969433,False,'Valentin','SUHM','M',None,None,'Journalier','KLS10 KLS11 KLS13 KLS8 KLS1 SHT1 SHT2 SHT3 SHT4','Époux de M. Eva Braig en 1829. Son prénom figure au baptême de Carolina en 1835 et au mariage de sa fille en 1869. L’acte de mariage le dit fils de Martin Suhm et de Magdalena Schönle. Le registre de 1829 lui donne un fils Martin et celui de 1833 un fils Valentin. Les dates de naissance du père et du fils ne doivent pas être confondues.'),
    (969757,969434,False,'Maria Eva','BRAIG','F',None,None,'','KLS10 KLS11 KLS12 KLS8 KLS1 SHT1 SHT2 SHT6 SHT7 SFA13 SFA15 SUG1 SUG4 SVL9 SVL3', 'La table des mariages de 1829 abrège son premier prénom en M. Le mariage de sa fille Karoline donne les deux prénoms de sa mère. La suite du mariage, en haut de la page 2, nomme son père Joseph Braig, déjà décédé. Le relevé donne A. Maria Himppele pour sa mère. Il reste à comparer ce nom au baptême de la mariée. En 1840 puis en 1842, M. Eva Braig, épouse de Valentin Suhm à Oberdorf, est marraine des deux fils de Benedict Suhm et de Theresia Geiger. Très probablement leur tante par alliance. Cinq baptêmes de 1831 à 1842 la désignent comme femme de Valentin. La marraine d’Helena en 1828 est encore célibataire. Le nom de son père défunt et le lieu concordent avec les noces de 1829.')
])
unions.extend([
    (969430,969752,969753,'20 MAY 1869',G,'KLS1 KLS2 KLS3'),
    (969431,969754,969755,'3 JUL 1848',G,'KLS6 KLS7'),
    (969432,969756,969757,'15 JAN 1829',G,'KLS10 KLS11 KLS12 KLS13')
])
birth_refs.update({969752:['KLS4','KLS1'],969753:['KLS8','KLS1']})
events.update({969752:[('BAPM','18 JUL 1845',G,['KLS4'])],969753:[('BAPM','18 OCT 1835',G,['KLS8'])]})

# Les parents de Valentin Suhm et de M. Eva Braig et deux autres enfants du couple.
people.extend([
    (969758,None,False,'Martin','SUHM','M',None,None,'','KLS10 SHT3 SHT4 SHT5 SHT8 SHT9','Père de Valentin au mariage de 1829. Le nom de son épouse et Oberdorf concordent avec le décès de Magdalena en 1823. À distinguer du petit Martin né en 1829. Les mariages de Joseph Alois en 1822 et de Benedict en 1824 nomment le même couple à Oberdorf.'),
    (969759,None,False,'Magdalena','SCHÖNLE','F',('ABT 1758',''),('25 OCT 1823','Oberdorf, Gengenbach, Bade, Allemagne'),'','SHT3 BGE23 KLS10 SHT4 SHT5 SHT8 SHT9','La table renvoie à la page 38. Le registre lui donne 65 ans et nomme son mari Martin Suhm. L’année de naissance est déduite de l’âge au décès. Il reste à retrouver le baptême. Les mariages de Joseph Alois en 1822 et de Benedict en 1824 nomment le même couple à Oberdorf.'),
    (969760,None,False,'Joseph','BRAIG','M',None,('BEF 15 JAN 1829',''),'','KLS11 KLS10 SHT6 SHT7','Au mariage de sa fille M. Eva, la mention seligen indique que Joseph est déjà décédé.'),
    (969761,None,False,'A. Maria','HIMPPELE','F',None,None,'','KLS11 KLS10 SHT6 SHT7','Mère de M. Eva Braig, citée à la page 2 du registre de 1829. L’index permet de proposer la lecture Himppele, encore à contrôler sur un second acte. On conserve l’initiale du premier prénom.'),
    (969762,969432,False,'Martin','SUHM','M',('27 SEP 1829','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SHT1 RHG119 KLS10 KLS11','Il porte le prénom de son grand-père paternel. Le registre place son baptême à cinq heures du soir le jour de sa naissance.'),
    (969763,969432,False,'Valentin','SUHM','M',('10 FEB 1833','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SHT2 HGA2 KLS10 KLS11','Il porte le prénom de son père. Le curé distingue sa naissance le 10 février du baptême le 11.')
])
unions.extend([
    (969433,969758,969759,None,None,'KLS10 SHT3 SHT4 SHT8 SHT9'),
    (969434,969760,969761,None,None,'KLS11 SHT6 SHT7')
])
birth_refs.update({969759:['SHT3','SHT5'],969762:['SHT1'],969763:['SHT2']})
death_refs.update({969759:['SHT3','BGE23'],969760:['KLS11']})
events.update({969762:[('BAPM','27 SEP 1829',G,['SHT1'])],969763:[('BAPM','11 FEB 1833',G,['SHT2'])]})

# Trois mariages donnent le même couple de parents à Oberdorf. Les témoins homonymes ne sont pas assimilés aux époux.
people.extend([
    (969764,969433,False,'Benedict','SUHM','M',None,None,'','SHT9 SHT8 KLS10 KLS11 SFA13 SFA15 SFA16 SVL1 VWL33 SVL3 SVL7 SVL9 SUG1 SUG2 SUG4 SUG5 SUG7', 'Frère de Joseph Alois et de Valentin. Le témoin et le parrain homonymes pourraient être cet oncle. À Oberdorf, son fils Benedict porte son prénom. Le petit Ciprian meurt à neuf jours en mai 1842. Sa fille M. Anna naît en 1826. Les noms des deux parents reparaissent à son mariage en 1853. En novembre 1828, à la naissance de sa fille Helena, il est journalier à Oberdorf. Le même métier figure au baptême de Johanna en mars 1836. Le baptême de Barbara en août 1838 cite à nouveau le couple à Oberdorf. Les huit baptêmes identifiés à Oberdorf de 1826 à 1842 comprennent aussi Carl et Theresia. Quatre de ces enfants sont morts avant leurs deux ans.'),
    (969765,969433,False,'Joseph Alois','SUHM','M',None,None,'Journalier à Oberdorf','SHT8 SHT9 KLS10 KLS11 SFA4 SFA5 SFA1 SFA9 SFA11 SFA12', 'Le 4 novembre 1822, Martin Suhm est témoin à son mariage. Le témoin de Benedict en 1824 est un Joseph Suhm d’Oberdorf. Le père de Joseph et d’Euphrosina est journalier à Oberdorf. Le curé le dit encore journalier à Oberdorf aux baptêmes de Bernhard et de Valentin. Le métier du père en 1831 demande une nouvelle lecture.'),
    (969766,969437,False,'Theres','GEIGER','F',None,None,'','SHT9 SHT10 SFA13 SFA15 SFA16 SVL1 VWL33 SVL3 SVL7 SVL9 SUG1 SUG2 SUG4 SUG5 SUG7', 'À son mariage, la famille Geiger est d’Ohlsbach. Le relevé aide à lire le nom de sa mère. Appelée Theresia dans les actes des deux garçons, elle est à Oberdorf en 1840 et en 1842. Le curé la nomme déjà au baptême de sa fille M. Anna en mars 1826. Le 3 novembre 1828, elle met au monde une autre fille, Helena, à cinq heures du matin. Le 23 mars 1836, elle a une fille prénommée Johanna. La marraine porte le nom de Geiger. Le baptême de Barbara en août 1838 cite à nouveau le couple à Oberdorf. Les huit baptêmes identifiés à Oberdorf de 1826 à 1842 comprennent aussi Carl et Theresia. Quatre de ces enfants sont morts avant leurs deux ans.'),
    (969767,969438,False,'M. Franziska','FAIST','F',None,None,'','SHT8 SFA1 SFA2 SFA3 SFA4 SFA5 SFA6 SFA7 SFA8 SFA9 SFA10 SFA11 SFA12', 'Fille de Joseph Faist et de A. Maria Schwarz, de Hüttersbach, au mariage de 1822. Les deux baptêmes de 1823 et 1825 confirment la lecture du nom, également écrit Faißt. Bernhard en 1827, Valentin en 1829 et Peter en 1831 restent à contrôler. La mère de Michael en 1822 paraît être Franziska Gissler. Elle et Joseph sont nommés aux baptêmes de Bernhard en 1827 et de Valentin en 1829. En 1831, pour lire son nom au baptême de Peter, il faut passer de la page 24 à la page 25.'),
    (969768,None,False,'Jakob','GEIGER','M',None,None,'','SHT9 SHT10','Père de Theres, mariée à Gengenbach en 1824.'),
    (969769,None,False,'Theres','LEHMANN','F',None,None,'','SHT9 SHT10','Mère de Theres Geiger. Aucune parenté établie avec les autres Lehmann du récit.')
])
unions.extend([
    (969435,969764,969766,'25 NOV 1824',G,'SHT9 SHT10 SVL1 VWL33 SFA13 SFA15 SFA16 SVL3 SVL7 SVL9'),
    (969436,969765,969767,'4 NOV 1822',G,'SHT8 SFA1 SFA2 SFA3 SFA4 SFA5 SFA9 SFA11 SFA12'),
    (969437,969768,969769,None,None,'SHT9 SHT10')
])

people.extend([
    (969770,None,False,'Joseph','FAIST','M',None,None,'','SHT8 SFA1 SFA3 SFA4 SFA5','Père de Franziska à Hüttersbach. Un Joseph Faißt du même lieu est présent au baptême de Joseph Suhm. Il reste à identifier le père de la marraine de 1825.'),
    (969771,None,False,'A. Maria','SCHWARZ','F',None,None,'','SHT8 SFA1 SFA2','Mère de Franziska Faist dans le mariage du 4 novembre 1822 à Gengenbach. Première initiale laissée telle quelle.'),
    (969772,969436,False,'Joseph','SUHM','M',('14 DEC 1823','Oberdorf, Bade, Allemagne'),None,'','SFA4 SFA6 SHT8','Baptisé le 15 décembre à Gengenbach, n° 150. Joseph Faißt de Hüttersbach figure dans l’acte.'),
    (969773,969436,False,'Euphrosina','SUHM','F',('18 MAY 1825','Oberdorf, Bade, Allemagne'),None,'','SFA5 WSGQ18 SFA6 SHT8 SFA9', 'Née à deux heures de l’après-midi. Au baptême, le lendemain, la marraine Euphrosina Faißt est dite fille de Joseph à Hüttersbach. Vérifier si elle est la sœur de Franziska. Au baptême de son petit frère Bernhard en 1827 on retrouve le nom de sa marraine.')
])
unions.append((969438,969770,969771,None,None,'SHT8 SFA1 SFA2 SFA3'))
birth_refs.update({969772:['SFA4'],969773:['SFA5','WSGQ18']})
events.update({969772:[('BAPM','15 DEC 1823',G,['SFA4'])],969773:[('BAPM','19 MAY 1825',G,['SFA5'])]})

# Oberdorf, deux cousins baptisés en septembre 1829, puis un autre Valentin en 1833.
people.extend([
    (969774,969436,False,'Bernhard','SUHM','M',('8 AUG 1827','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SFA9 SFA10 SFA5 SHT8 SVL6','Le n° 111 commence tout en bas de la page 30 et se termine en haut de la page 31. Euphrosina Faißt de Hüttersbach, célibataire et majeure, est citée au baptême. Écarter le décès n° 176 de 1842. Le fils de Joseph à Fußbach a trois ans alors que Bernhard d’Oberdorf en aurait quinze.'),
    (969775,969436,False,'Valentin','SUHM','M',('7 SEP 1829','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SFA11 RHG119 SHT8 SHT1 SHT2','Fils de Joseph et de Franziska. Né à sept heures, baptisé le même jour à dix-sept heures. Ne pas le confondre avec son cousin Valentin, fils de Valentin et de M. Eva Braig, né en 1833.')
])
birth_refs.update({969774:['SFA9','SFA10'],969775:['SFA11','RHG119']})
events.update({969774:[('BAPM','8 AUG 1827',G,['SFA9'])],969775:[('BAPM','7 SEP 1829',G,['SFA11'])]})

people.append((969776,969436,False,'Peter','SUHM','M',('29 JUN 1831','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SFA12 SFA11 SHT8','Baptisé le lendemain. Peter Faißt de Hüttersbach figure déjà au baptême de Valentin en 1829.'))
birth_refs[969776]=['SFA12']
events[969776]=[('BAPM','30 JUN 1831',G,['SFA12'])]

# Les deux frères d’Oberdorf. Les renvois dans les tables portent sur deux séries de numéros.
people.extend([
 (969777,969435,False,'Benedict','SUHM','M',('20 FEB 1840','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SFA13 SFA14 SHT9','Né à cinq heures du soir, baptisé le lendemain à trois heures de l’après-midi. Il porte le prénom de son père. Le curé cite M. Eva Braig, épouse de Valentin Suhm.'),
 (969778,969435,False,'Ciprian','SUHM','M',('20 MAY 1842','Oberdorf, Gengenbach, Bade, Allemagne'),('29 MAY 1842','Oberdorf, Gengenbach, Bade, Allemagne'),'','SFA15 AMW61 SFA16 BLB30 SHT9','Le registre passe de Ciprian à Cyprian. L’âge de neuf jours au décès et les noms des deux parents concordent. La marraine est très probablement la femme de son oncle Valentin.')
])
birth_refs.update({969777:['SFA13','SFA14'],969778:['SFA15','AMW61']})
death_refs[969778]=['SFA16','BLB30']
events[969777]=[('BAPM','21 FEB 1840',G,['SFA13'])]


# Dates du registre des naissances recoupées avec le mariage du 10 janvier 1853.
birth_refs.update({969346:['SVL2','RHG119','VWL32'],969347:['SVL1','WSGQ20','VWL33']})
events[969346]=[('BAPM','13 JUL 1829',G,['SVL2'])]
events[969347]=[('BAPM','29 MAR 1826',G,['SVL1'])]

people.append((969779,969435,False,'Helena','SUHM','F',('3 NOV 1828','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SVL3 SVL4 SHT9 SVL1 KLS10 KLS11', 'Née à cinq heures du matin, baptisée à quatre heures de l’après-midi. L’acte n° 162 nomme Benedict Suhm, journalier à Oberdorf, et Theresia Geiger. Ce sont aussi les parents de M. Anna, née en 1826. Le nom de la marraine encore célibataire et celui de son défunt père suggèrent la femme qui épousera Valentin Suhm 73 jours plus tard.'))
birth_refs[969779]=['SVL3']
events[969779]=[('BAPM','3 NOV 1828',G,['SVL3'])]

people.append((969780,969435,False,'Johanna','SUHM','F',('23 MAR 1836','Oberdorf, Gengenbach, Bade, Allemagne'),('23 APR 1836','Oberdorf, Gengenbach, Bade, Allemagne'),'','SVL7 SVL8 SHT9 SVL3 SVL1 SUG5 SUG6', 'Acte n° 63. Naissance vers dix heures du matin, baptême le jour même à cinq heures du soir. Les parents sont Benedict Suhm, journalier à Oberdorf, et Theresia Geiger. Le prénom de la marraine Geiger reste à déchiffrer. Elle meurt à une heure et demie du matin le 23 avril. L’acte indique quatre semaines. Il s’est écoulé trente et un jours. Inhumée le 25.'))
birth_refs[969780]=['SVL7']
events[969780]=[('BAPM','23 MAR 1836',G,['SVL7'])]

people.append((969781,969435,False,'Barbara','SUHM','F',('7 AUG 1838','Oberdorf, Gengenbach, Bade, Allemagne'),('1 MAY 1839','Oberdorf, Gengenbach, Bade, Allemagne'),'','SVL9 WAI19 SHT9 SVL1 SVL3 SVL7 SUG7 SUG8 KLS11', 'Baptisée le 8 août. L’acte n° 136 nomme Benedict Suhm, journalier à Oberdorf, et Theresia Geiger. Sur la même page, le père de Conrad Suhm porte un autre prénom. Sa marraine est la femme de Valentin Suhm. Barbara meurt à deux heures de l’après-midi le 1ᵉʳ mai 1839, à trois quarts d’an selon le curé. Inhumée le 3 mai.'))
birth_refs[969781]=['SVL9']
events[969781]=[('BAPM','8 AUG 1838',G,['SVL9'])]


people.extend([
 (969782,969435,False,'Carl','SUHM','M',('27 JUL 1831','Oberdorf, Gengenbach, Bade, Allemagne'),('15 AUG 1832','Oberdorf, Gengenbach, Bade, Allemagne'),'','SUG1 SUG2 SUG3 SHT9 KLS11','Le curé le baptise le jour de sa naissance. M. Eva, femme de Valentin Suhm, est sa marraine. Carl meurt à onze heures et demie du soir, 385 jours après sa naissance. Il est inhumé le 18 août.'),
 (969783,969435,False,'Theresia','SUHM','F',('1 JUL 1833','Oberdorf, Gengenbach, Bade, Allemagne'),None,'','SUG4 HGA2 SHT9 KLS11','Même prénom que sa mère. Née à trois heures du matin, baptisée à trois heures de l’après-midi. La marraine est la femme de Valentin Suhm.'),
])
birth_refs.update({969782:['SUG1'],969783:['SUG4']})
death_refs.update({969782:['SUG2','SUG3'],969780:['SUG5','SUG6'],969781:['SUG7','SUG8']})
events[969782]=[('BAPM','27 JUL 1831',G,['SUG1']),('BURI','18 AUG 1832',G,['SUG2'])]
events[969783]=[('BAPM','1 JUL 1833',G,['SUG4'])]
events[969780].append(('BURI','25 APR 1836',G,['SUG5']))
events[969781].append(('BURI','3 MAY 1839',G,['SUG7']))
order[969435]=[969347,969779,969782,969783,969780,969781,969777,969778]

# Trois fils du second mariage de Michael Suhm à Schwärzenbach.
people.extend([
    (975112,969312,False,'Martin','SUHM','M',('7 NOV 1827',S),None,'','GBSU4 SFA10 HSF1 HSF5 SHT1','Né le matin et baptisé à deux heures de l’après-midi. Le prêtre nomme ses parents Michael Suhm et Creszentia Späth. Sa marraine Jakobina Späth est mariée à Theodor Brüderle depuis six mois. Un autre Martin Suhm, né en 1829 à Oberdorf, est le fils de Valentin et de Maria Eva Braig.'),
    (975110,969312,False,'Wilhelm','SUHM','M',('31 MAY 1830',S),None,'','GBSU1 GBSU2 HSF1 HSF5','Né à huit heures du matin, baptisé le même jour. Le prêtre nomme ses parents Michael Suhm, cultivateur à Schwärzenbach, et Kreszentia Späth. La marraine Jakobina Späth est désignée par le nom de son mari, Theodor Brüderle.'),
    (975111,969312,False,'Michael','SUHM','M',('22 SEP 1832',S),None,'','GBSU3 SWN6 GBSU1 HSF1 HSF5','Né à cinq heures du soir, baptisé le lendemain. Dans le nom de la mère, on lit aussi Theresia avant Kreszentia Späth. Le mariage et le baptême de Wilhelm permettent de retenir Kreszentia. Le père Michael est cultivateur à Schwärzenbach. La marraine est de nouveau Jakobina Späth, épouse de Theodor Brüderle.'),
])
birth_refs.update({975112:['GBSU4','SFA10'],975110:['GBSU1','GBSU2'],975111:['GBSU3','SWN6']})
events[975112]=[('BAPM','7 NOV 1827',G,['GBSU4'])]
events[975110]=[('BAPM','31 MAY 1830',G,['GBSU1'])]
events[975111]=[('BAPM','23 SEP 1832',G,['GBSU3'])]
