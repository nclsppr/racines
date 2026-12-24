'use strict';
// Les collatéraux et les rapprochements n'entrent jamais dans le calcul des Sosa.
// Chaque passage renvoie aux sources qui le justifient, y compris les désaccords.
const dossiers = {
  yvette: {
    title: 'Yvette et Micheline',
    subtitle: 'Deux camarades à Sainte-Barbe, puis une tante et sa nièce.',
    ids: [5, 4, 2, 8, 9], image: 7,
    sections: [
      ['Merlebach, le 30 janvier 1928',
       'La table des naissances de Merlebach inscrit Marguerite Ivette Breyer à la ligne qui suit Juliette Breyer. Le numéro 24 permet de retrouver son acte. Le fichier des décès reprend les mêmes jour, mois et année avec un Y et le nom de Freyming-Merlebach, adopté après la fusion de 1971.',
       ['BR2','BR8','BR1']],
      ['Deux filles de 1928',
       'Sur la photo de classe de l’école Sainte-Barbe, la famille a reconnu Yvette Breyer et Micheline Pieper. Elles ont moins de deux mois d’écart. Elles se retrouvent sur le cliché de la communion solennelle du 9 juin 1941 à Merlebach. Yvette a treize ans. La photo de classe, elle, ne porte pas de date connue.',
       ['D2','BR9','PP4'], [7,8]],
      ['L’école dans la cité',
       'La construction de la cité Sainte-Barbe commence en 1905. Pour retrouver le quartier des deux écolières, on peut comparer les vues de Sainte-Barbe et du Hochwald réunies par les Houillères. Seule la vue du Hochwald est datée, vers 1920. À Image’Est, une photographie de Daniel Delboy déposée par Dominique Moneret montre l’école Sainte-Barbe entre 1920 et 1930, avant la scolarité des deux amies.',
       ['MIN1','MIN4']],
      ['Comment Yvette est devenue la tante de Micheline',
       'Auguste Pieper et Marguerite Muller ont notamment deux fils, Auguste et Guillaume, dit Willy. Le premier épouse Madeleine Babilon le 9 mai 1927 à Merlebach. Leur fille Micheline est donc la nièce de Willy. Le 27 août 1952, Yvette épouse Willy et devient la tante par alliance de sa camarade. La table de Merlebach réunit « Pieper Frédéric » et « Breyer Yvette » sous le numéro 80.',
       ['D','BR9','BR3','B','PP2','PP3']],
      ['Le portrait de 1952',
       'Dans le tableau familial, le portrait du couple est monté sur un carton gaufré. Willy porte une boutonnière. Yvette est en voile, derrière son bouquet. La fiche date le mariage du 27 août 1952 à Merlebach. Le jour exact de la prise de vue reste inconnu.',
       ['B','BR3'],[10]],
      ['Chez Willy et Yvette',
       'Le tableau familial recense quatre enfants, deux filles et deux garçons. Gérard, le dernier, est le père de Nicolas. Son avis de décès de 2016 mentionne bien un frère et plusieurs sœurs. Une autre photographie montre Willy devant son magasin avec Maria, sa sœur. Albert, le frère de Micheline, a fait son apprentissage chez son oncle.',
       ['B','F','BR9','W07'],[11]],
      ['Une entreprise au nom d’Yvette',
       'Le 25 octobre 1988, Willy meurt à Freyming-Merlebach. Dès le lendemain, le registre Sirene date la création d’une entreprise individuelle au nom d’Yvette Marguerite Pieper née Breyer. Elle a soixante ans. La fiche donne la même adresse professionnelle que celle de Guillaume Pieper, rue de Forbach. Son activité déclarée est la couverture des toits. L’entreprise ferme le 31 mars 1993, après plus de quatre ans. Les dates et l’adresse suggèrent une continuité. Le registre ne dit pas si Yvette a repris l’entreprise de Willy ni quelles tâches elle assurait elle-même.',
       ['H','ENT1','ENT2','ENT6']],
      ['À Forbach, le 16 octobre 1997',
       'Yvette a 69 ans à son décès, près de neuf ans après celui de Willy. Trois actes peuvent désormais être comparés pour retrouver ses parents, la naissance n° 24 et le mariage n° 80 de Merlebach, puis le décès n° 379 de Forbach.',
       ['H','I','BR2','BR3']]
    ], letters: [8,1,0]
  },
  breyer: {
    title: 'Les Breyer de Merlebach',
    subtitle: 'Pourquoi la piste Breyer–Kupper prend le dessus, et comment distinguer les homonymes.',
    ids: [5], research: true,
    sections: [
      ['Guillaume et Marie, les parents probables',
       'Le fichier des décès de 1997 et l’index de MyHeritage orientent vers Guillaume Breyer et Marie Kupper. Ils figurent désormais en hachures dans l’arbre. La filiation attend confirmation dans le texte d’un acte d’Yvette. Le couple de Jacques et Marie est conservé ici pour comparaison.',
       ['BR2','BR3','MH1','MH8','MH9','BR26']],
      ['Guillaume Breyer et Marie Kupper',
       'À Merlebach, les entrées Breyer et Kupper renvoient toutes deux au mariage n° 39 du 2 juin 1920. Il s’agit du même événement classé aux deux noms. Le mariage précède la naissance d’Yvette de près de huit ans. Il faudra comparer les époux aux parents inscrits dans l’acte de 1928.',
       ['BR4','BR5','BR11','BR13']],
      ['Marie Kupper et les signatures de 1894',
       'Maria Kupper naît à Merlebach le 14 mai 1899. Le 15, Nikolaus Kupper déclare sa fille et nomme son épouse Anna Pfeiffer. Le mariage de ce couple, le 12 avril 1894, présente Nikolaus comme mineur, né à Merlebach le 15 novembre 1871. Anna Katharina, née à Siewiller le 6 août 1872, signe Pfeiffer. La marge de la naissance de Maria donne son décès à Freyming-Merlebach le 4 juin 1971. On retrouve sa date de naissance dans la notice des Archives nationales au nom de Marie Breyer née Kupper. Son dossier porte le même numéro que celui de Guillaume.',
       ['BR12','BR14','BR15','BR13','KP1','AN5','AN6']],
      ['Jacques Breyer, serrurier et aubergiste',
       'D’après l’arbre breyer1955, Jacques, aussi appelé Jakob Breyer, aurait exercé ces deux métiers. Né à Emmersweiler en Sarre le 19 janvier 1900, il épouse Marie Müller à Ludweiler le 18 février 1924, comme l’indique la marge de la naissance de son épouse. L’arbre le fait mourir le 4 novembre 1958 dans l’actuelle commune de Freyming-Merlebach. Aucune pièce ne rattache ce couple à Yvette.',
       ['BR20','BR10','BR18']],
      ['Deux entrées au nom de Marie Breyer',
       'La naissance n° 51 du 3 avril 1921 et le décès n° 74 du 9 septembre 1947 figurent dans deux tables de Merlebach. Le décès est aussi indexé à Muller, sous le même numéro et à la même date. La marge de la naissance de Maria Müller du 24 mai 1897 donne ce décès et nomme son mari, Jacques Breyer. L’enfant de 1921 est donc une autre personne. Marie Kupper, elle, est décédée en 1971.',
       ['BR20','BR16','BR17','PP6','BR18','BR12']],
      ['Juliette Breyer',
       'À la page où figure Yvette, la table de Merlebach donne le 9 novembre 1924 et le n° 157. L’index des décès permet de la suivre jusqu’à Creutzwald, le 3 juillet 2008, acte n° 90. Le décret concernant Guillaume Breyer la nomme comme sa fille avec la même date de naissance. Elle serait donc une sœur aînée d’Yvette si la filiation de celle-ci est confirmée.',
       ['BR2','BR7','AN1','AN5']],
      ['Une première Marie en 1921',
       'En cherchant les enfants de Guillaume Breyer et Marie Kupper dans les relevés associatifs de Filae, une Marie née en 1921 ressort en Moselle. À Merlebach, la table contient précisément une Marie Breyer le 3 avril 1921, n° 51. L’aperçu ne donne pas les noms complets de ses parents. Le décret de 1927 ne nomme que Juliette. Il reste à identifier Marie dans le registre.',
       ['BR16','FI3','AN1']],
      ['Une Juliette au mariage de 1946',
       'Le 26 avril 1946, Marcel Lucas épouse Juliette Breyer à Merlebach, acte n° 27. Il faut relever la naissance de l’épouse dans le corps du mariage pour la comparer à celle de 1924. Ce mariage pourrait alors fournir les noms des deux parents de Juliette. Les tables de Merlebach mentionnent ensuite Marcel Lucas à la naissance en mars 1947 et au décès en juillet. S’agit-il du même Marcel ? L’acte de décès n° 60 devrait donner son âge. Une Jocelyne Lucas naît en 1949. Les tables ne nomment aucun des parents de ces enfants.',
       ['BR19','BR2','BR34','BR35','BR36']],
      ['Catherine Irène Breyer',
       'La table de Merlebach inscrit Catherine le 10 janvier 1935, n° 4. Le fichier des décès donne les deux prénoms, la même date de naissance et un décès le 13 avril 2010 à Forbach, n° 144. Comparer les noms des parents dans ces deux actes aux parents qui figureront dans l’acte de naissance d’Yvette.',
       ['BR6','BR7']]
    ], letters: [8,0]
  },
  chantal: {
    title: 'Patrick et la fratrie de Chantal',
    subtitle: 'À Freyming puis à Cocheren, deux générations de Leydinger apparaissent dans la presse.',
    ids: [3,6,7,2],
    sections: [
      ['Patrick Jean Pierre Leydinger',
       'Né le 2 mai 1959 à Freyming-Merlebach selon le fichier des décès, Patrick meurt à Fos-sur-Mer le 26 novembre 2019, à 60 ans. L’acte porte le n° 113. L’avis nomme son épouse, Kalidja, et annonce une messe du souvenir à Belle-Roche, à Cocheren, le 7 décembre à 18 heures.',
       ['LY4','LY5']],
      ['Un frère et plusieurs sœurs',
       'L’avis désigne M. et Mme Lucien Leydinger comme parents de Patrick. Il mentionne aussi son frère, ses sœurs et leurs familles, sans donner leurs prénoms. Patrick est probablement un frère de Chantal. Il reste à comparer les noms des deux parents dans son acte de décès à Fos-sur-Mer avec ceux de Chantal.',
       ['LY4','L1','L9']],
      ['Une famille de mineurs',
       'En avril 1962, le journal situe Lucien à Freyming et le dit déjà père de trois enfants. Lorsqu’il remonte après le sauvetage, un cliché le montre auprès de son propre frère, lui aussi mineur. Ce frère de Lucien appartient à la génération au-dessus de Patrick. La légende ne donne pas son prénom.',
       ['R1','R2','MIN3'],[9]],
      ['Apprendre le métier au fond',
       'Les Houillères racontent comment les apprentis s’exerçaient à Cuvelette. Dans la « mine-image », des galeries reconstituées permettaient d’apprendre le boisage et le roulage. La brochure situe la première descente à seize ans et les postes en quartier-école à dix-sept ans. Elle montre les apprentis et le siège de Merlebach autour de 1960. Le parcours de formation personnel de Lucien reste à documenter.',
       ['MIN2','MIN5']],
      ['Chantal et Gérard',
       'Chantal Leydinger et Gérard Pieper se marient à Freyming-Merlebach le 21 juillet 1979. Le tableau Pieper–Breyer, le document notarié et l’avis publié en 2016 relient les deux branches de la famille de Nicolas.',
       ['J1','B','F','A']]
    ], letters: [13]
  },
  walter: {
    title: 'Émile Pierre et Rose',
    subtitle: 'Deux lignes à Freyming permettent de retrouver leur mariage. Une stèle offre une autre piste.',
    ids: [6,12,13,3],
    sections: [
      ['Le mariage du 22 août 1928',
       'À Freyming, la table des mariages renvoie au n° 50 pour Émile Pierre Leydinger à la lettre L et pour Rose Walter à la lettre W. La date et le numéro sont identiques. Leur fils Lucien naît huit ans plus tard dans la commune voisine de Merlebach, le 30 août 1936, acte n° 116. Le décès de Lucien nomme ses deux parents.',
       ['LY1','LY2','LY3','L9']],
      ['Irène et Gauthier à Freyming',
       'Dans le registre des mariages, la table réunit Irène Leydinger et Gauthier Frédéric Jean Hewener le 18 avril 1947 sous le numéro 37. Gauthier est né à Freyming le 24 avril 1922. Il meurt le 16 février 1984, Irène le 16 février 2015. L’avis du Républicain Lorrain nomme leur branche familiale à la génération suivante, Évelyne Hewener et son époux André Thisse. La cérémonie est annoncée le 20 février à Hochwald.',
       ['LY39','LY40','LY41','LY45','LY46']],
      ['Le frère de Lucien',
       'Le journal montre les retrouvailles des deux frères en 1962. À Merlebach, on retrouve notamment Émile René Leydinger, enregistré le 16 décembre 1931 sous le n° 242, décédé à L’Hôpital le 9 août 1982, acte n° 35. Ce prénom et ce lieu ne suffisent pas à reconnaître le frère sur la photo. Émile René ne doit pas non plus être confondu avec Émile Pierre, le père de Lucien.',
       ['R1','LY7','LY8']],
      ['Une autre naissance à comparer',
       'Anne figure dans la même table que Lucien, le 15 avril 1933, n° 79. L’index des décès donne Anne Rose Leydinger, née ce jour à Merlebach et décédée à Forbach le 16 février 2025, n° 101. Un avis de décès donne son nom d’usage, Anne Rose Pister née Leydinger. Sa parenté reste à établir.',
       ['LY3','LY8','LY9']],
      ['Hélène et les autres foyers Leydinger',
       'La table qui recense Lucien mentionne aussi Hélène au 29 mars 1935, n° 38. Un décès au même nom figure le 4 novembre, n° 58. Plusieurs foyers sont contemporains. Charles Jacques Leydinger se marie en 1931 à Merlebach, Louis en 1936 à Freyming. En 1949 à Freyming, Pierre Jean Leydinger épouse Marie Rose Moser. Ces couples ne doivent pas être confondus avec Émile Pierre et Rose Walter.',
       ['LY3','LY12','LY13','LY14','LY15','LY16']],
      ['La stèle de Hochwald',
       'Sur la même pierre, rue de France, on lit Leydinger, Walter, Jérôme Pawlak et Herbert Pawlak. Herbert Pierre Pawlak, né à Merlebach le 18 octobre 1941, est mort à Saint-Avold le 29 janvier 2023. Son avis nomme son épouse, Elfriede née Leydinger, et la paroisse de Hochwald. La pierre ne précise ni les prénoms du couple Leydinger–Walter ni les liens entre les défunts. Seul un contrôle du registre d’inhumation permettra de préciser qui y repose.',
       ['T1','T2','LY6','LY10','LY11']],
      ['Herbert et son petit-fils Jérôme',
       'Dans le bulletin de la communauté de paroisses Sainte-Barbe-du-Warndt, une intention de messe à Hochwald le samedi 11 octobre 2025 à 18 heures associe Herbert Pawlak à son petit-fils Jérôme. Le bulletin donne le prénom et la parenté. On lit le nom de famille de Jérôme sur la stèle.',
       ['LY33','T1','LY6']],
      ['Trois naissances en 1944',
       'Dans la table de Merlebach, Elfriede Leydinger figure au 15 février, acte n° 39, Charles au 3 juin, n° 123, et Henri au 18 juin, n° 128. Il reste à comparer la date de naissance de l’épouse d’Herbert à la première de ces entrées. Le registre aiderait aussi à distinguer les foyers Leydinger.',
       ['LY17','LY6']],
      ['À Creutzwald, d’autres prénoms à distinguer',
       'Les tables donnent Gerda Marguerite Rose le 17 février 1942, Helmuth François Charles le 22 mars 1943 et Éléonore Rose le 15 mai 1950. Les prénoms Rose et Charles se retrouvent à plusieurs endroits. L’arbre de Chantal Bausmayer range les deux premières dans le foyer de François Adam Leydinger et Mathilde Bossenmeyer. Elles ne concernent donc pas la fratrie de Lucien. Éléonore Rose reste à situer.',['LY47','LY48','CB2']],
      ['Une médaille pour Rose en 1938',
       'En août 1938, Rose figure sur la liste des médaillées de bronze de la Famille française. Le Journal officiel donne six enfants au foyer Leydinger–Walter de Merlebach. L’arbre d’Eric Thisse présente Irène Hewener née Leydinger comme sœur de Lucien. Son année de naissance et son décès permettent de retrouver trois noms successifs. Les actes à comparer sont détaillés dans le dossier sur les origines de Lucien.',
       ['JO3','JO4','JO5','JO6','JO7','JO8','MH2','MH3','LY38','LY8']]
    ], letters: [12,17,2,1]
  },
  liliane: {
    title: 'Autour de Liliane Crouvoisier',
    subtitle: 'Neuf noms à comparer de Seltz à Creutzwald, et le souvenir de Sylvain.',
    ids: [7,3,14,15], research: true,
    warning:'Les actes de Joseph et Élise confirment leur union. Leur lien avec Liliane et les enfants que les généalogistes leur attribuent reste à établir. La liste de 1940 évoque un autre foyer possible.',
    paths:[
      ['Deux Liliane à distinguer',[[10,'Le train du 21 novembre 1940'],[11,'Hubert et Anne'],[12,'Les Beringer de Riedseltz'],[13,'Une enfant de neuf ans'],[14,'Les signatures de Pierre'],[15,'Les parents de Thérèse']]],
      ['Autour de Joseph et Élise',[[0,'Les filiations proposées'],[9,'Le souvenir de Nicolas'],[1,'Seltz'],[2,'Dieuze en 1931'],[3,'La transcription de Bouzonville'],[4,'Janvier 1935'],[5,'Février 1936'],[6,'Juillet 1941'],[7,'Creutzwald'],[8,'Paul et Françoise']]]
    ],
    sections: [
      ['Une fratrie proposée par trois arbres',
       'Les arbres de Strauss, jetienne et Karamol proposent dix enfants, Liliane comprise, pour Joseph et Élise. Les deux premiers nomment Lucien comme conjoint. Les dates ci-dessous concernent des personnes retrouvées sous ces noms. L’identité de leurs parents, et donc leur lien avec Liliane, doit être vérifiée pour chacune.',
       ['L3','L4','L5','CF21','CF22','CF23','CF24','CF25','CF26','CF27','CF28','CF29','CF30','CF31','CF32','CF33']],
      ['Roger Joseph Crouvoisier',
       'Né à Seltz le 19 août 1924, décédé à Montauban le 11 juillet 1997, n° 530. Seltz et Riedseltz, lieu du mariage de Joseph et Élise, sont deux communes distinctes du Bas-Rhin.',
       ['L5','CF4']],
      ['Marie-Thérèse Élisabeth Crouvoisier',
       'Sa naissance du 5 mars 1931 figure dans la table de Dieuze. Le fichier des décès renvoie au 19 avril 2008 à Cocheren, acte n° 10. En recherchant le décès avec Joseph Jean Baptiste Crouvoisier et Élise Hubsch comme parents, les relevés associatifs retrouvent une Marie Thérèse Elisabeth née en Moselle en 1931. Les noms restent masqués dans l’aperçu. Il faut relire l’acte de Cocheren.',
       ['CF1','CF4','CF20']],
      ['François Laurent Crouvoisier',
       'La table de Dieuze porte ces deux prénoms au 17 novembre 1933, date de l’acte. L’index de Mémoire des Hommes donne un François Laurent né à Dieuze en 1933 et mort en 1944 à « Froistroff ». Pour Freistroff, la table de guerre renvoie à Bouzonville. On y retrouve François Crouvoisier au 19 décembre 1944 sous le n° 12/1953. La transcription doit encore confirmer son identité et sa filiation. Aucun document ne le nomme Sylvain.',
       ['CF2','CF8','CF6','CF7','L3','L5']],
      ['Denise Antoinette Crouvoisier',
       'Le fichier des décès situe sa naissance à Dieuze le 21 janvier 1935. La table donne le 22 dans la colonne des actes, un décalage possible entre naissance et déclaration. Décès à Freyming-Merlebach le 4 août 1999, n° 206.',
       ['CF2','CF4']],
      ['Bernard René Crouvoisier',
       'Né à Dieuze le 24 février 1936, il meurt le 1er mai 2025 à Forbach, à 89 ans, acte n° 233. Sa notice et la table de Dieuze concordent. L’avis de sa famille ne nomme pas ses parents.',
       ['CF2','CF4','CF5']],
      ['Roland Alfred Crouvoisier',
       'La date de juillet 1941 porte une correction manuscrite dans la table de Dieuze. L’Insee donne le 12 juillet 1941 et le décès du 1er janvier 2021 à Thionville, n° 11.',
       ['CF2','CF4']],
      ['Jean-Marie Crouvoisier',
       'La table de Creutzwald porte Jean Marie au 4 septembre 1946, n° 162. Le décès à Freyming-Merlebach est enregistré le 15 mai 2002 sous le n° 146.',
       ['CF3','CF4']],
      ['Paul Pierre et Françoise Marie Crouvoisier',
       'Un arbre de Filae réunit aussi dix enfants autour du couple. Le prénom Sylvain reste introuvable dans les tables consultées à Dieuze, Creutzwald, Freyming et Merlebach. Les trois arbres citent Paul Pierre. Strauss et jetienne donnent Françoise Marie, Karamol inverse les deux prénoms en Marie Françoise. Il faut vérifier cette identité avant de compter une personne de plus. Bernadette Marie-Thérèse, également inscrite à Dieuze en 1939, reste à part.',
       ['L3','L4','L5','CF2']],
      ['Sylvain, le frère cadet dont parle Nicolas',
       'D’après Nicolas, Liliane avait un frère cadet prénommé Sylvain, mort enfant. Aucun des neuf noms proposés par les arbres ne reprend ce prénom. Une image mortuaire, un livret de famille ou un faire-part pourrait donner le nom sous lequel chercher.',
       ['L1','L3','L4','L5','CF22','CF23','CF24','CF25','CF26','CF27','CF28']],
      ['Sept Crouvoisier dans le train n° 55','Le 21 novembre 1940, un train arrivé de Lorraine est dirigé vers le Tarn-et-Garonne. Sur la feuille de droite, à la vue 44, le nom Crouvoisier est écrit en toutes lettres une fois. Six lignes de guillemets le reprennent. Le groupe vient de Dieuze. On lit Hubert, 35 ans, sous-officier, Anne, 34 ans, Monique, 10 ans, André, 7 ans, Odette, 9 ans, Liliane, 5 ans, puis Bernadette, 1 an. Aucun lien familial ne figure dans les colonnes. Rien ne permet encore de dire que cette Liliane est celle qui épousera Lucien.',['CF29','CF2','L9']],
      ['Les âges d’Hubert et d’Anne','Le jour du convoi, Eugène Hubert Crouvoisier, né à Juvelize le 14 juin 1905, a bien 35 ans. Anne Cécile Beringer, née à Riedseltz le 20 janvier 1906, en a 34. On les retrouve à Haguenau par leurs décès, lui en 1976, elle en 1996. Si Hubert est bien le frère de Joseph et si les cinq enfants sont les siens, les deux foyers seraient cousins. Ni le nom de naissance d’Anne ni le deuxième prénom de Liliane ne figurent sur la liste.',['CF29','CF4','CJ9','CF30','CF31','CF32','CF33','CF34','CF35']],
      ['À vingt heures à Riedseltz','Le 21 janvier 1906, Aloys Beringer, cultivateur, déclare que sa femme Thérèse Jud a donné naissance la veille à huit heures du soir à Anna Cäcilia. Il signe l’acte n° 5. La marge ne donne aucun mariage. L’acte de naissance d’Aloïs nomme à son tour Pierre Beringer et Madeleine Hübsch. La même commune et le même nom de famille nous ramènent à Élise Hubsch, l’épouse de Joseph. Aucun ancêtre commun aux deux femmes n’est encore établi.',['CF34','CF36','CF37','CF38','CH1','CJ1']],
      ['L’âge d’Odette','Odette Marie Zusane Crouvoisier est née à Metz le 10 novembre 1931 selon le fichier des décès. Onze jours après son neuvième anniversaire, une Odette de neuf ans figure parmi les Crouvoisier du train n° 55. La première meurt à Dauendorf, dans le Bas-Rhin, le 10 octobre 2010. Son acte de décès, n° 29, permettrait de vérifier les noms de ses parents. Le prénom et l’âge concordent, mais la liste du convoi ne donne ni lieu ni jour de naissance.',['CF4','CF29']],
      ['Pierre Beringer signe deux fois sur la même page','Sur la page de gauche, Pierre est d’abord témoin de la naissance de Michel Hummel. Dans l’acte suivant, le n° 18, il déclare son propre fils. Aloïs est né le 15 mai 1869 à une heure du matin. Il est seize heures lorsque Pierre, cultivateur de 50 ans, se présente à la mairie. Il signe avec Maurice Lustig, cultivateur de 28 ans, et Joseph Stumpf, instituteur adjoint de 21 ans. Madeleine Hübsch, la mère, a 43 ans.',['CF38','CF34','CF37']],
      ['La fille du cheminot','Le 7 mars 1873 à Riedseltz, François Jud et Thérèse Grimm donnent à leur fille le prénom de sa mère. Le père travaille au chemin de fer. D’après Eva Heimgärtner, il a posé des voies et tenu un passage à niveau. En 1906, sa fille Thérèse est à son tour la mère d’Anne Beringer. Son mariage du 15 novembre 1893 avec Aloïs Beringer nous apprend que Pierre, le père du marié, est déjà décédé. Après les deux époux, Jakob Kolb et Joseph Stephan, cultivateurs de Riedseltz, signent comme témoins. Le mariage des parents de Thérèse, le 20 août 1857, reste à contrôler.',['CF39','CF34','CF40','CF41','CF42','CF43','CF44','CF45']]
    ], letters: [14]
  },
  juvelize: {
    title: 'De Juvelize à Riedseltz',
    subtitle: 'Deux signatures, deux naissances à la même heure et des dates de mariage qui divergent.',
    ids: [7,14,15,28,29,30,31,56,57,58,59],
    sections: [
      ['Une noce à Geistkirch',
       'Le 21 janvier 1896, à Juvelize, alors appelée Geistkirch, le registre allemand réunit Johann Baptist Crouvoisier et Marie Félicie Robert. Lui est domestique à Donnelay. Le texte donne Franz Crouvoisier et Viktoria Poste pour ses parents, Alphonse Robert et Marie Sophie Guepratte pour ceux de la mariée. Sur le feuillet suivant, les époux signent Jean Baptiste Crouvoisier et Marie Félicie Robert.',
       ['CJ2','CJ3']],
      ['Les deux pères et le témoin de Donnelay',
       'Au mariage de 1896, les pères des époux ont le même métier. François Crouvoisier est journalier à Donnelay, Alphonse Robert à Juvelize. Un témoin de 35 ans, lui aussi journalier à Donnelay, porte le nom de Ludwig Crouvoisier. Au bas de la page, on lit Louis Crouvoisier. Le registre ne précise pas son lien avec Jean-Baptiste.',
       ['CJ2','CJ3','LEX1']],
      ['La mère de la mariée sous deux noms',
       'En 1917, le même acte de décès apparaît deux fois dans la table de Juvelize. À gauche, on lit Guépratte Marie Sophie. À droite, Robert Marie Sophie. Les deux lignes renvoient au n° 4 du 20 avril. Les noms recoupent ceux du mariage de Marie Félicie. Une autre entrée, Alfons Robert, renvoie au décès n° 2 du 22 mars 1911. Le texte de cet acte permettrait de vérifier s’il s’agit de son père.',
       ['CJ2','CJ10','CJ11']],
      ['Deux heures du matin, à deux ans d’intervalle',
       'Joseph Jean-Baptiste, dont les deux derniers prénoms sont écrits Johann Baptist, naît le 3 novembre 1896 à Juvelize. Son père déclare sa naissance le jour même. À Riedseltz, Elisabeth Hübsch naît le 25 août 1898 à la même heure. Son père Lorenz, cultivateur, se présente le lendemain. Il nomme son épouse Margaretha Stübel. Les actes permettent de reconnaître Laurent et Marguerite sous leurs prénoms allemands.',
       ['CJ1','CH1']],
      ['Quand Joseph et Élise se sont-ils mariés ?',
       'La mention en marge de la naissance de Joseph, ajoutée le 27 octobre 1923, donne le 22 mai 1923 à Riedseltz. Sur celle d’Elisabeth, on lit le 3 novembre 1923, alors que la mention est datée du 7 juin de cette année. Le 3 novembre est aussi l’anniversaire de Joseph. D’autres relevés proposent le 21 mai et Colette Joeckel le 9 novembre. Le 22 mai est retenu provisoirement en attendant le registre des mariages.',
       ['CJ1','CH1','L8','H8','CH8']],
      ['Le lien à confirmer',
       'Ces deux actes établissent le couple et ses deux filiations. Aucun ne donne la liste de ses enfants. L’acte de naissance de Liliane ou son mariage avec Lucien permettrait de contrôler le rattachement de toute cette branche.',
       ['L9','L3','L4','L5']]
    ], letters: [6,14]
  }
};

dossiers.crouvoisier = {
  title: 'Les enfants Crouvoisier et Robert',
  subtitle: 'À Juvelize, les actes distinguent plusieurs familles du même nom.',
  ids: [14,28,29,56,58,59],
  sections: [
    ['Le foyer de Jean-Baptiste et Marie-Félicie',
     'Les déclarations de naissance de Joseph, Maria Hermina, Alfons Edmund et Virginie Marguerite nomment toutes les quatre Johann Baptist Crouvoisier et Félicie Robert. On peut ainsi établir cette fratrie, même si le lien de Joseph avec Liliane reste à vérifier.',
     ['CJ1','CJ4','CJ5','CJ6']],
    ['Un père, quatre façons de signer',
     'À son mariage, Jean-Baptiste est domestique à Donnelay. Dès la naissance de Joseph en novembre 1896, il est journalier à Juvelize. Les quatre déclarations portent le mot allemand Tagner. Les copies du registre transcrivent sa signature sous quatre formes. On lit « J. B. Crouvoisier » en 1896, « Crouvoisier Jean Baptiste » en 1898, « Crouvoisier Jean-Baptiste » en 1900 et « Jean Baptiste Crouvoisier » en 1902.',
     ['CJ2','CJ1','CJ4','CJ5','CJ6','LEX1']],
    ['Marie Hermine Germaine Crouvoisier',
     'Inscrite Maria Hermina, née le 1er mars 1898 à Juvelize et déclarée le lendemain. Le 19 juin 1920, elle épouse Adrien Humbert à Juvelize. La table des mariages la nomme Marie Germaine Crouvoisier, acte n° 1. Le 25 août 1922 est la date d’ajout de la mention au registre des naissances. Le fichier des décès la retrouve à Dieuze le 31 janvier 1974, acte n° 8.',
     ['CJ4','CJ8','CF4']],
    ['Alphonse Edmond Crouvoisier',
     'Né le 19 juin 1900 sous les prénoms Alfons Edmund. Une mention en marge donne son mariage avec Suzanne Marie Adam, à Nancy le 14 février 1925. Le fichier des décès le retrouve à Nancy le 21 juin 1984, deux jours après ses 84 ans, acte n° 1074.',
     ['CJ5','CF4']],
    ['Virginie Marguerite Crouvoisier',
     'Née le 17 avril 1902 à Juvelize, déclarée le lendemain sous le n° 2. Le fichier des décès la retrouve à Dieuze le 6 février 1989, acte n° 14. Les arbres donnent aussi Marguerite Virginie. Cette inversion ne justifie pas de compter deux sœurs.',
     ['CJ6','CF4','L3','L4']],
    ['En mai 1949 à Mulcey',
     'La table de Mulcey place l’acte de décès de Jean-Baptiste au 29 mai. Des arbres proposent le 31 mai. Le mois seul a été conservé dans la fiche de leur père en attendant le texte de l’acte.',
     ['CJ7','C1','C2']],
    ['Deux Eugène, deux actes n° 7',
     'Les arbres proposent Hubert Eugène et Eugène. À Juvelize, les tables donnent bien deux naissances. À six ans d’intervalle, elles portent toutes les deux le numéro 7. Eugène Hubert naît le 14 juin 1905 et meurt à Haguenau le 15 août 1976, acte n° 465. Eugène naît le 17 octobre 1911 et meurt à Metz le 10 août 1995, acte n° 1289. Il reste à lire les noms des parents de chacun.',
     ['CJ9','CF4','L3','L4']],
    ['Adèle, première naissance inscrite en 1917',
     'Le 23 février 1917, la table de Juvelize porte Adèle Crouvoisier au numéro 1. Des arbres la donnent pour sœur de Joseph. Comme pour les deux Eugène, la table ne donne aucune filiation.',
     ['CJ10','L3','L4']]
  ], letters: [15]
};

dossiers.hubsch = {
  title: 'La famille Hübsch à Riedseltz',
  subtitle: 'Deux enfants portent le prénom d’Élisabeth. Les actes de 1886, 1897 et 1898 nomment les mêmes parents.',
  ids: [15,30,31], research: true,
  sections: [
    ['Élisabeth, appelée Élise',
     'L’acte de 1898 identifie ses deux parents. Colette Joeckel attribue six autres enfants au couple à Riedseltz. Une autre généalogie, celle des Kolb, recense aussi Laurent, un second Jacques et une première Élisabeth. Les deux arbres divergent sur plusieurs dates.',
     ['CH1','H9','H8','CH26']],
    ['Joseph Hübsch et Anne Marie Hübsch',
     'Joseph serait né le 17 mai 1880. L’arbre le marie à Marie Monique Schaub à Hagondange le 10 juin 1910 et situe son décès le 16 mai 1960 à Hœrdt. Pour Anne Marie, il propose une naissance en 1882, un mariage avec Michel Burckardt à Riedseltz en 1912 et un décès à Haguenau en 1973.',
     ['CH2','CH3']],
    ['Marguerite et Alphonse Hübsch',
     'Joeckel donne pour Marguerite les dates du 11 mai 1884 et du 26 janvier 1960. Pour Alphonse, le 18 décembre 1886 proposé par son arbre ne concorde pas avec le registre. L’acte n° 12 situe la naissance d’Alfons le 14 avril 1886 à 8 h 30 chez ses parents, Lorenz Hübsch, cultivateur, et Margaretha Stübel. En marge, on lit son mariage avec Catherine Heisser à Riedseltz le 6 janvier 1925 et son décès à Wissembourg en février 1957.',
     ['CH25','CH4','CH5','H8','CH23','CH24']],
    ['Deux filles prénommées Élisabeth',
     'Le 1ᵉʳ mai 1897, Lorenz déclare à Riedseltz une fille née fin avril à 18 h 30. Il signe « Lorenz Hübsch ». Seize mois plus tard, il revient pour une autre Élisabeth, née le 25 août 1898. Mêmes parents, mais deux actes bien distincts, le n° 14 de 1897 et le n° 25 de 1898. Le premier ne précise pas ce qu’est devenue l’aînée.',
     ['CH26','CH1','H8']],
    ['Laurent et un second Jacques',
     'La généalogie Kolb propose un Laurent le 1ᵉʳ avril 1894 et un Jacques le 21 octobre 1895. La présence d’un autre Jacques en 1890 demande de vérifier les deux naissances avant de conclure à une nouvelle réutilisation d’un prénom.',
     ['H8','CH6']],
    ['Jacques et Marie Catherine Hübsch',
     'L’arbre situe la naissance de Jacques le 10 mars 1890 et celle de Marie Catherine le 3 août 1891. Il donne pour cette dernière un mariage avec Guillaume Höschler le 16 février 1914 à Neunkirch-lès-Sarreguemines.',
     ['CH6','CH7']]
  ], letters: []
};

dossiers.altenstadt = {
  title: 'Tisserands et maçons en Alsace',
  subtitle: 'Dans les registres de Riedseltz et d’Altenstadt, les métiers se retrouvent d’une génération à la suivante.',
  ids: [30,31,60,61,62,63,120,121,122,123,124,125,126,127,244,245,246,247,252,253,254,255],
  sections: [
    ['Le nom que les déclarants ignoraient',
     'En 1834, le fils de Marguerite Heintz et son voisin ignorent le nom de sa mère. Le mariage de Marguerite et Georges Kolb, célébré le 29 fructidor an XIII, soit le 16 septembre 1805, le conserve. À côté de Michel Heintz, cultivateur, le registre allemand mentionne la défunte Maria Eva née Müllerin. C’est la forme féminisée de Müller. Ce document départage les deux noms proposés par les arbres. Les deux époux signent d’une croix.',
     ['CH21','CH20','H14','H15']],
    ['Un instituteur à Schœnenbourg',
     'Le 13 février 1834 à sept heures, Marguerite Heintz meurt dans la maison n° 139 à Riedseltz. Une heure plus tard, Jacques Kolb, son fils, fait la déclaration en compagnie d’un voisin commerçant. Jacques, 27 ans, est instituteur à Schœnenbourg. Le registre confirme le 13 février, plutôt que le 17 septembre repris dans une compilation.',
     ['CH20','H7','H11']],
    ['Le parrain instituteur et les deux oncles',
     'À quatre heures de l’après-midi le 10 janvier 1827, Michel Hübsch, tisserand, épouse Marie Ève Kolb à Riedseltz. Deux oncles sont témoins, Michel Hübsch le Vieux, cultivateur de 57 ans, et Pierre Kolb le moyen, cultivateur de 37 ans. François Braun, instituteur de 65 ans et parrain de Marie Ève, les accompagne. Les époux signent. Georges Kolb, le père de la mariée, trace une croix. L’acte donne le 5 novembre 1801 pour la naissance de Michel.',
     ['CH19','H6','H8']],
    ['La veuve qui signe en 1809',
     'Au mariage de Jacques Siegfried, journalier de vingt ans, et de Marguerite Lux à Riedseltz le 28 juillet 1809, Élisabeth Borst, veuve de Jacques Siegfried, est présente et signe. Le même couple apparaît au décès de Marie Anne Siegfried en 1849. Il est donc très probable que le journalier était son frère.',
     ['CH18','CH15','CH22']],
    ['La noce de Laurent et Marguerite',
     'Le 4 octobre 1879, Lorenz Hübsch, cultivateur de 35 ans, épouse Margaretha Stübel, âgée de 20 ans. Tous deux sont nés à Riedseltz. Le père du marié, Michael Hübsch, était tisserand. Celui de la mariée, Johann Stübel, est désigné comme maître maçon. Les deux mères s’appellent Maria Eva Kolb et Catharina Klein. Elisabeth, leur petite-fille, naît en 1898.',
     ['CH9','CH10','CH1']],
    ['Le maçon et les deux témoins',
     'À midi le 26 janvier 1859, Jean Stübel signe à Riedseltz la déclaration de naissance de sa fille Marguerite, née deux heures plus tôt. Les témoins sont Isaac Bollack, commerçant de 42 ans, et Martin Ohmann, cultivateur de 22 ans. Le jour inscrit sur l’acte, le 26, corrige le 25 de certains arbres. Les âges de Jean et de Catherine, 39 et 31 ans, sont incompatibles avec leurs dates de naissance dans le mariage de 1856.',
     ['CH11','CH12','H3']],
    ['D’un mariage à l’autre',
     'À Altenstadt le 23 juillet 1856 à dix-neuf heures, Jean Stübel, veuf d’Élisabeth Denis depuis le 23 avril 1855, épouse sans contrat Catherine Apolonie Klein. Il a 39 ans, elle en a 33. Leurs quatre parents sont déjà décédés. Le registre précise les dates pour chacun. Georges Stübel, maçon comme son fils, est mort le 19 janvier 1833 et Salomée Boehles le 16 janvier 1854, tous deux à Altenstadt.',
     ['CH12']],
    ['Un enfant, deux prénoms',
     'Dans la maison n° 163 de Riedseltz, le 18 mars 1820 à dix-neuf heures, naît le frère aîné de Catherine Apolonie Klein. Georges Klein, tisserand de 37 ans, déclare son fils le lendemain à huit heures. Le texte le nomme Joseph, tandis que la marge reprend Georges, le prénom du père. L’âge du fils qui déclare le décès de Marie Anne en 1849 est compatible avec cette naissance.',
     ['CH16','CH17','CH15']],
    ['Le père qui signe Georg',
     'Le 16 février 1823 à huit heures, Georges Klein, tisserand, déclare que son épouse Marie Anne Siegfried a donné naissance la veille à onze heures du soir à Catherine Appolonie. Il signe Georg Klein. L’un des témoins, Michel Stephan, 45 ans, est bedeau. Le prénom Appolonie perdra un p dans l’acte de mariage de 1856.',
     ['CH13','CH12']],
    ['Deux déclarations à huit heures du matin',
     'Georges Klein meurt à Riedseltz le 11 janvier 1845 à une heure du matin. Son gendre et un garde champêtre se présentent à huit heures. Le 31 octobre 1849 à la même heure, deux tisserands, le fils et le gendre de Marie Anne Siegfried, déclarent son décès survenu la veille à vingt-deux heures. Les actes nomment les parents de Georges, Georges Pierre Klein et Sara, et ceux de Marie Anne, Jacques Siegfried et Élisabeth. Le mariage de 1809 conforte la lecture Borst pour Élisabeth. Le patronyme de Sara reste à vérifier.',
     ['CH14','CH15','CH12','CH18']]
  ], letters: []
};

dossiers.pieper = {
  title: 'Les frères et sœurs de Willy',
  subtitle: 'Les sept enfants d’Auguste Pieper et de Marguerite Muller, entre 1901 et 1917.',
  ids: [4,5,8,9],
  sections: [
    ['Maria et le magasin',
     'Marie Marguerite, dite Maria, née à Sarreguemines le 10 décembre 1901 et mariée à Karl Bechtel, est l’aînée. Sur la photo de la devanture, la légende la situe aux côtés de son frère Willy. Les auvents sont déployés et les tables chargées de marchandises s’alignent sur le trottoir. Au premier plan, on distingue des bassines empilées.',
     ['C','D','BR9']],
    ['Deux frères nés le même jour',
     'Le tableau familial mentionne deux garçons le 23 janvier 1903. À Sarrelouis, Auguste a un jumeau mort-né. La famille l’appelle Frédéric tout en précisant que le prénom n’avait pas été donné à la naissance. Ce dernier et le futur mari d’Yvette, né en 1914, sont donc deux enfants différents. Le mariage de 1927 donne les prénoms complets de l’aîné survivant, Pierre Auguste.',
     ['C','D','PP1','PP2','PP8']],
    ['Auguste et Madeleine',
     'Le 9 mai 1927 à Merlebach, Pierre Auguste Pieper épouse Madeleine Catherine Babilon. Leurs deux noms renvoient à l’acte n° 19. Le tableau familial indique qu’ils ont deux enfants, Micheline et Albert. Tous deux sont nés un 18 mars, à cinq ans d’intervalle. La table de 1928 inscrit Micheline Catherine Madeleine Augustine sous le n° 66. Leur père meurt à Freyming-Merlebach le 7 juillet 1990, acte n° 204.',
     ['PP2','PP3','PP4','BR9','PP8','PP9']],
    ['De la cour d’école aux deux mariages',
     'Micheline, la camarade d’Yvette, épouse Adrien Thomas le 21 mai 1948 à Merlebach, au lendemain des 24 ans d’Adrien. Leur mariage porte le n° 49. Quatre ans plus tard, Yvette entre à son tour dans la famille en épousant Willy. Micheline s’éteint à Freyming-Merlebach le 6 mai 2026 à 98 ans, acte n° 87. Sa famille rappelle le souvenir d’Adrien, mort en 1999, et de leur fils Michel, décédé à trois ans.',
     ['PP5','BR9','BR3','PP8','PP12']],
    ['Les deux Paula',
     'Les surnoms permettent de distinguer deux sœurs. Pauline Marie, appelée Paula, épouse Jacob Kreuz. Le relevé du décès la fait naître le 9 octobre 1905 et mourir le 5 octobre 1997, acte n° 296. Le tableau familial place sa naissance le 7 octobre. La benjamine, Paula Jeanne, dite Jeanne ou Jeannelé, naît le 22 septembre 1917 et meurt le 16 février 2006, acte n° 61.',
     ['C','D','PP8']],
    ['Paula, Élise, Willy et Jeanne',
     'Après les jumeaux viennent Paula en 1905, Joséphine Élisabeth, dite Élise, en 1907, Willy en 1914 et Jeanne en 1917. Paula épouse Jacob Kreuz. Le tableau précise que les deux enfants cités auprès de Jeanne sont issus du premier mariage de son mari, Hans Meneghetti. La table de 1914 inscrit Willy sous les prénoms Friedrich Wilhelm, suivis d’un troisième prénom abrégé, le 9 janvier, n° 4.',
     ['C','D','PP1']],
    ['Un décès, deux noms',
     'Marguerite, la mère des sept enfants, meurt à Merlebach le 8 janvier 1951. Les entrées Muller et Pieper conduisent toutes les deux à l’acte n° 9. On retrouve le même mode de classement à la ligne de Marie Muller, inscrite également à Breyer.',
     ['D','PP6','PP7','BR17']]
  ], letters: [3,5]
};

dossiers.atelier = {
  title: 'Les Pieper, de l’atelier à la vigne',
  subtitle: 'Un apprentissage chez Willy, une entreprise au nom d’Yvette et le souvenir d’un client de Schœneck.',
  ids: [5,4,2,8,9],
  sections: [
    ['Auguste, plombier venu de Sarrelouis',
     'Dans la chronique de famille, Auguste est en France depuis 1884. Il épouse Marguerite Muller en 1901 à Sarreguemines. Son installation à Merlebach est datée du 3 juin 1903, dix-sept ans jour pour jour avant sa mort. Le même document le dit plombier.',
     ['C','D']],
    ['Le magasin de Willy',
     'Sur les tréteaux s’alignent des cafetières à long bec et des casseroles. Des louches et des écumoires pendent près de la vitrine. Sous les deux stores, la légende familiale situe Willy et sa sœur Maria. Une affiche de l’association des commerçants annonce la Grande Quinzaine Commerciale de Merlebach, du 20 août au 3 septembre. Le millésime est illisible. Le nombre 1904 et les initiales P. M. se trouvent sur les linteaux de la façade. Ils ne datent pas la photo.',
     ['W07','BR9'],[11]],
    ['Un terrain, deux rues',
     'Nicolas se souvient du terrain familial du 10 rue Saint-Exupéry, à Merlebach. Le terrain est traversant et le magasin de Willy se trouve tout au bout. Ce souvenir explique comment les deux adresses se rejoignent dans l’histoire familiale. Le répertoire Sirene donne le 11 rue de Forbach comme adresse professionnelle de Guillaume Pieper, puis d’Yvette Breyer.',
     ['MAG','ENT2','ENT1']],
    ['La rue de Forbach sur une carte postale',
     'Une carte de la Compagnie des arts photomécaniques montre les devantures et les arbres de la rue de Forbach. Quelqu’un a écrit « Juillet 1950 » au dos. Cette inscription ne date ni la prise de vue ni la Quinzaine commerciale. On peut comparer les façades à la photo de Willy et de Maria, sans avoir encore identifié le magasin sur la carte.',
     ['MAG2','W07']],
    ['Un apprenti dans la famille',
     'Un communiant revient sur plusieurs photos du montage de Willy. Il s’agit d’Albert, le frère de Micheline. La légende raconte qu’il a fait son apprentissage professionnel chez son oncle. Des années plus tard on retrouve les deux hommes à la tête de deux entreprises de couverture et de plomberie dans la même commune.',
     ['W07','W11','ENT2','ENT3','ENT7'],[18,19]],
    ['Rue de Forbach et rue Pasteur',
     'Guillaume Pieper, rue de Forbach, et Albert Pieper, rue Pasteur, ont chacun une entreprise individuelle sous le code 55.72, couverture et plomberie. Le répertoire couvre les années 1959 à 1988 pour Guillaume et 1958 à 1991 pour Albert. Pour les anciennes inscriptions datées du 25 décembre, on ne retient ici que l’année.',
     ['ENT2','ENT3','ENT7','P10']],
    ['La grande entreprise de Willy',
     'Nicolas se souvient d’une très grande entreprise de couvreurs, avec un magasin. Dans le répertoire Sirene, elle n’a pas de nom commercial. Elle est inscrite sous « Guillaume Pieper », le prénom officiel de Willy, avec le numéro 655 972 875. Certains annuaires affichent donc seulement « Pieper » et la date du 25 décembre 1988. Cette date est celle de la fermeture, deux mois après la mort de Willy, le 25 octobre 1988. L’année d’ouverture enregistrée est 1959. Le répertoire ne donne aucun effectif. La taille de la maison reste à documenter, par exemple avec des factures, des publicités ou le registre des métiers.',
     ['ENT2','ENT7','MAG3']],
    ['Le tournant de 1988',
     'Rue de Forbach, Sirene inscrit Yvette Pieper née Breyer dès le 26 octobre 1988 sous le numéro 349 922 526. L’activité de son entreprise, la couverture par éléments, est enregistrée jusqu’au 31 mars 1993. En septembre 1992, son fils Gérard est dit installateur sanitaire dans l’acte de naissance de Nicolas. Cet acte ne précise pas qui l’emploie.',
     ['ENT1','ENT2','ENT6','A']],
    ['Marie-Jeanne à la tête de l’entreprise',
     'Marie-Jeanne, née le 21 août 1953, est l’aînée des quatre enfants de Willy et Yvette. Nicolas raconte qu’elle a dirigé l’entreprise après la mort de son père. Il se souvient d’une grande maison de couvreurs, avec le magasin à Merlebach. Le registre Sirene inscrit l’activité au nom d’Yvette, du 26 octobre 1988 au 31 mars 1993, et ne dit pas qui la conduit au quotidien. Les deux informations peuvent donc aller ensemble. Aucun document retrouvé ne nomme encore Marie-Jeanne dans ce rôle.',
     ['MAG3','B','ENT1']],
    ['La Société Pieper Associés',
     'Six mois après la fermeture de l’entreprise au nom d’Yvette, le 1ᵉʳ octobre 1993, le répertoire Sirene enregistre la Société Pieper Associés au 10 rue Saint-Exupéry. C’est l’adresse du terrain familial, au bout duquel Nicolas situe le magasin de Willy. Cette SARL est classée dans les travaux de couverture. Sa dissolution est publiée le 2 octobre 2011. La radiation suit le 1ᵉʳ juillet 2012.',
     ['ENT8','BOD1','BOD2','MAG','B'],[11]],
    ['Retrouver les portraits',
     'Le Républicain Lorrain a publié un portrait d’Albert et un de Monique avec leurs avis de décès. Un autre portrait illustre la nécrologie de Micheline. Les trois portraits sont consultables sur le site du journal.',
     ['PP9','PP10','PP12']],
    ['Le zinc et le champagne',
     'En mai 2021, après le décès d’Albert, un couple de Schœneck se rappelle qu’il avait réalisé la zinguerie de leur maison. Les deux clients évoquent aussi le champagne que produisait son épouse. L’indice mène à Moussy, dans la Marne. On y retrouve une activité de culture de la vigne au nom de Monique Suzanne Pieper née Houdart dès 1991, puis une activité viticole au nom de Jean-Marc Pieper en décembre 1998.',
     ['PP9','PP10','ENT4','ENT5','PP13','ENT6']],
    ['Des enfants entre la Marne et la Moselle',
     'Albert Michel Auguste Pieper, né à Merlebach le 18 mars 1933, et Monique Suzanne Houdart, née à Moussy le 26 décembre de la même année, ont une fille et deux fils. Jean-Marc et Thierry naissent à Épernay en 1958 et 1960. Thierry meurt à Lunéville en 1982, à 22 ans. Jean-Marc décède à Moussy le 10 mars 2021, moins de deux mois avant son père. Albert s’éteint le 3 mai à Sarreguemines. Monique meurt à Forbach le 3 janvier 2024. Sa famille lui rend hommage à l’église de la Nativité de Merlebach.',
     ['PP8','PP9','PP10','PP11','BR9']]
  ], letters: []
};

dossiers.muller = {
  title: 'Les quatorze enfants Muller',
  subtitle: 'Un enfant reconnu au mariage, un père cloutier puis mineur et deux jumeaux nés à douze heures d’intervalle.',
  ids: [9,18,19,36,37,38,39,72,73,76,77,78,79,157],
  sections: [
    ['Pourquoi la table appelle Marie « Jacques »',
     'Le 21 juin 1845 à neuf heures, Victorine Manque donne naissance à un enfant. À dix heures, son mari Jacques Dor, maçon de vingt ans, se présente à la mairie. Dans la table de 1845, on chercherait Marie en vain. Le registre a inscrit un garçon prénommé Jacques. Le tribunal de Sarreguemines ordonne en septembre 1872 de remplacer « masculin » par « féminin » et « Jacques » par « Marie ». La correction est portée en marge le 16 octobre, deux jours avant le mariage de Marie. Elle occupe aussi une place à part dans le registre de 1872, au numéro 34. La table annuelle conserve le premier prénom.',
     ['MD12','MD13','MD17','MD2']],
    ['Le premier enfant de Marie',
     'Le 23 mars 1869 à midi, une sage-femme se présente à la mairie de Merlebach. À cinq heures ce matin-là, Marie Dor, 23 ans, a mis au monde un garçon, Nicolas. Le corps de l’acte ne nomme que la mère. Pour connaître le père, il faut suivre le renvoi écrit en allemand dans la marge, trois ans et demi plus tard.',
     ['MD1','C']],
    ['Deux cloutiers et un maçon à la noce',
     'Le 18 octobre 1872, Peter Müller et Marie Dor se marient à Merlebach. Ils reconnaissent et légitiment Nicolas. Marie signe « Marie Dorr », avec deux r. Pierre, né à Saint-Avold, est cloutier comme son père François. Sa mère Catherine Foltz est déjà décédée. Du côté de Marie, le registre nomme Jacques Dor, maçon, et Victoire Manque. Le tableau familial énumère quatorze enfants, de Nicolas à Henri.',
     ['MD2','MD1','C'],[23]],
    ['Marguerite naît à onze heures du soir',
     'Les fiches de famille hésitent entre le 20 et le 22 juillet 1873. Le père de Marguerite se présente à la mairie le 21 à onze heures du matin. Douze heures plus tôt, le 20 à 23 h, Marie a donné naissance à Margaretha. Dans la marge, une autre main a inscrit le décès de Marguerite le 8 janvier 1951. Les tables de cette année-là la classent sous deux noms, Muller et Pieper.',
     ['MD3','C','D','PP6','PP7'],[1]],
    ['De Suzanne à Mathias',
     'Le tableau donne Élisabeth Jacquemot pour épouse de Nicolas et Auguste Pieper pour mari de Marguerite. Il nomme ensuite Suzanne, née le 19 octobre 1874, Georges le 11 janvier 1876, Louis le 4 juin 1877, Anne le 24 mars 1879 et Mathias le 12 décembre 1880. La famille cite Catherine Gradoux comme épouse de Louis et Eugène Blasius comme mari d’Anne. Ces dates et unions restent à vérifier dans les actes.',
     ['C','D']],
    ['Les deux déclarations de novembre 1882',
     'Le tableau présente Marie et Étienne comme des jumeaux nés le 3 novembre. Pierre, désormais mineur, déclare leurs deux décès. Marie meurt le 9 à trois heures du matin. L’acte lui donne sept jours. Stephan, le prénom allemand d’Étienne, meurt le 20 à 14 h 30, à seize jours. La famille avait retenu le 19. Les âges ne permettent pas de fixer un jour de naissance commun sans les deux actes de naissance.',
     ['MD4','MD5','C','LEX2']],
    ['Trois autres enfants',
     'Anne Marie, née le 23 février 1884, est morte à douze ans le 25 novembre 1896, selon la famille. Le même document indique le 21 juillet 1886 pour la naissance de Pierre et le 1er septembre 1888 pour celle de Victorine. Le 15 septembre à trois heures de l’après-midi, Victorine meurt à quatorze jours. Son père déclare son décès.',
     ['C','MD10']],
    ['Trois générations de cloutiers',
     'À la page suivante des décès, on trouve François, grand-père de Victorine. Il meurt le 9 octobre 1888 à deux heures de l’après-midi, à 72 ans. Son acte le donne pour fils de Pierre Muller et de Catherine Mathieu. Les deux hommes sont dits cloutiers. Avec le père de Victorine, cela fait trois générations du même métier, de Pierre à François, puis de François à Pierre.',
     ['MD11','MD2','MD3','LEX2']],
    ['Deux anniversaires pour les derniers jumeaux',
     'Sur la page de gauche, Élisabeth naît le 10 novembre 1890 à neuf heures du soir. À droite, son frère Heinrich, appelé Henri dans la famille, naît le 11 à neuf heures du matin. Douze heures les séparent, de part et d’autre de minuit. Le 11, Pierre Müller, toujours mineur, déclare les deux enfants. Le tableau familial situe la mort d’Henri au 7 avril 1911, à vingt ans.',
     ['MD6','C']],
    ['Quatre arrière-grands-parents de Marguerite dans deux actes',
     'En janvier 1889, le maçon Johann Jakob Dorr déclare le décès de sa femme, née à Apach. L’acte nomme les parents de celle-ci, Nicolas Manck et Catherine Bour. Six ans plus tard, la mort du maçon est inscrite dans la marge du registre, le 14 mars 1895, sur avis du parquet de Sarreguemines. Jakob est mort le 27 février entre 9 h et 14 h. L’acte ne donne aucune cause. Il nomme ses parents, le tisserand de lin Jean Dor et Anna Kiefer, tous deux établis à Hestroff à la fin de leur vie.',
     ['MD7','MD8']],
    ['De la charpente aux douanes',
     'Le 31 décembre 1816 à deux heures de l’après-midi, Nicolas Manck et Catherine Bour se marient à Merlebach. Tous deux ont 24 ans. Catherine est née de l’autre côté de la frontière, à Nasswiller, aujourd’hui Naßweiler en Sarre. Nicolas est alors charpentier. Quand Catherine meurt chez elle le 20 octobre 1862 à treize heures, il est pensionnaire des douanes. À dix-sept heures, il vient déclarer le décès avec leur fils Simon, cordonnier de 32 ans. Le registre de 1889 donne l’ancien métier de Nicolas en allemand, Grenzaufseher, garde-frontière.',
     ['MD15','MD16','MD14','MD7','LEX2','GEO1']],
    ['Chez le maçon, en mai 1880',
     'Au matin du 9 mai, à cinq heures et demie, Nicolas Manck meurt chez Johann Dor, le maçon qui déclare son décès le lendemain. Nicolas est alors pensionné et veuf de Catherine Bour. Le registre donne le nom de sa mère, Anne-Marie Manck. Il laisse celui de son père en suspens.',
     ['MD9','MD7']]
  ], letters: [5]
};

dossiers.famille={
 title:'Les enfants de Willy et Yvette', subtitle:'Quatre enfants et les foyers des familles Pieper, Mager et Leydinger.',
 ids:[5,4,2,3,1],side:'father',letters:[],
 sections:[
 ['Le portrait des mariés','Le 27 août 1952, Willy et Yvette se marient à Merlebach. Leur portrait de mariage est inséré dans le tableau de descendance. Il montre les mariés, le bouquet et la boutonnière de Willy. Une autre photo réunit Willy et sa sœur devant le magasin.',['B','BR3','BR9'],[10,11]],
 ['Les quatre enfants','Dans le tableau de 2014, Marie-Jeanne, née le 21 août 1953, est l’aînée. Henri naît le 21 octobre 1955, Marie-Claire le 25 septembre 1956 et Gérard le 13 août 1959. Pour Marie-Jeanne et Henri, l’absence d’autres noms dans cette source ne permet pas de conclure sur leur descendance.',['B','C']],
 ['Le foyer Mager–Pieper','Le 12 octobre 1974, Marie-Claire Pieper épouse Charles Mager, né le 12 juillet 1951. Les documents les placent à Merlebach et nomment trois enfants, Fabrice, né le 14 août 1976, Angèle, née le 10 avril 1979 et Sandrine, née le 24 novembre 1980. Ce sont les cousins germains de Nicolas du côté de Gérard.',['W01','B'],[12]],
 ['Les enfants d’Angèle et de Sandrine','Le tableau de 2014 associe Étienne et Élodie au couple Angèle et Jean-Luc Gossé. Il nomme aussi Léo auprès d’Angèle et Cédric. Ève et Rose y sont indiquées comme les filles de Sandrine et Fabrice Pierrard. Le document décrit la famille à la date de sa rédaction.',['W01','B']],
 ['Le foyer Pieper–Leydinger','Gérard et Chantal se marient le 21 juillet 1979. Sous leurs noms, le document familial réunit Nicolas, Elisabeth, Emilie et Magali. Le tableau de décembre 2014 indique déjà Sohan. Les informations recueillies ensuite sur les enfants de la fratrie figurent dans l’onglet Les quatre enfants.',['B','J1','FAM']]
 ]};
dossiers.memoire={
 title:'Autour de Micheline et Albert',subtitle:'Les descendants Pieper–Babilon, les légendes de Monique et un album de communions.',ids:[4,5,8,9],side:'father',letters:[],
 sections:[
 ['Le mariage des parents de Micheline','Le 9 mai 1927, Pierre Auguste et Madeleine se marient. Le portrait figure dans deux fichiers. Le groupe de mariage se retrouve aussi dans le montage de Willy. Trois tirages différents ont été conservés.',['BR9','PP2','PP3','W15'],[13,14,15]],
 ['Micheline et Adrien Thomas','Adrien est né le 20 mai 1924 et s’est éteint le 30 décembre 1999. De leur mariage descendent Monique, née le 28 août 1949, Michel, né le 11 décembre 1953 et mort à trois ans, André dit Dédé, né le 6 janvier 1955, et Alain, né le 23 avril 1963. Monique est la fille de la camarade de classe d’Yvette. C’est elle qui a transmis les tableaux à Nicolas.',['W04','PP5','PP12'],[16]],
 ['Les générations suivantes','Le tableau Thomas–Pieper donne Amandine et Sébastien auprès d’André et Marie-Anne Hector. Il indique Margaux et Tiphaine sous Amandine, Florian sous Sébastien, et Nicolas auprès d’Alain et Nathalie Allmang. L’avis de 2026 cite également Estelle parmi les arrière-petits-enfants de Micheline sans préciser son foyer.',['W04','PP12']],
 ['La communion d’Albert','Le dossier contient cinq photographies. Trois sont reprises dans le montage de Willy. Celui-ci donne aussi les noms de Marie-Antoinette et Raymond Friderich, cousins du côté de Madeleine.',['BR9','W11'],[17,18,19,20,21]],
 ['Les enfants d’Albert et Monique Houdart','Les deux avis familiaux et les tableaux se recoupent sur Jean-Marc, Thierry et Isabelle. Le tableau associe Mathieu et Pauline à Jean-Marc, Élodie et Samantha à Isabelle. L’avis de Monique de 2024 donne aussi les prénoms de ses arrière-petits-fils Raphaël et Louis. Ceux-ci restent à situer dans la génération suivante.',['W02','PP9','PP10']],
 ['Ce que Monique gardait en mémoire','Dans son courrier de 2014, Monique se souvient d’une visite à Sarrelouis avec son frère, près de vingt ans auparavant. On leur avait parlé d’une origine néerlandaise des Pieper. Elle précise elle-même qu’elle n’avait pas trouvé les actes pour établir cette jonction. Le souvenir est conservé ici comme une piste.',['REC1']]
 ]};

// Les parcours partent d’un foyer identifié, indépendamment de la numérotation Sosa.
// Chaque numéro renvoie au passage qui expose le lien et donne les pièces consultées.
dossiers.originesbreyer={
 title:'Sur les traces d’Yvette Breyer',
 subtitle:'Guillaume Breyer et Marie Kupper sont les parents les plus probables. Les actes remontent aux familles de Siersthal, Merlebach et Seingbouse. Par les ascendants de Joséphine, trois chemins mènent à une piste en Saxe, jusqu’à seize générations possibles en comptant Yvette.',
 ids:[5,10,11,22,23,44,45,46,47,90,91,92,93,182,183,184,185,186,187,372,373,374,375,744,745,366,367],side:'father',research:true,letters:[8,1,0,18,19,16],
 warning:'Filiation probable. Les '+people.filter(p=>p.breyer).length+' fiches qui dépendent de ce lien sont hachurées dans l’arbre. Les générations les plus anciennes proviennent d’arbres à vérifier.',
 paths:[
  ['La piste de Marie Kupper',[[0,'Merlebach · 1928'],[7,'Parents probables d’Yvette'],[8,'Parents de Marie'],[9,'Parents de Nicolas'],[10,'Parents de Suzanne Vachs'],[11,'Parents de Suzanne Wirig'],[12,'Parents de Suzanne Bonhomme']]],
  ['Trois fratries à Merlebach',[[23,'Marie, son frère et ses sœurs'],[24,'Julie Kupper et Jacques Albrecht'],[25,'Les aînés de Nicolas'],[26,'Les quatre Vachs']]],
  ['Guillaume, Marie et leurs enfants',[[18,'5 janvier 1927 · Deux décrets'],[19,'Juliette et Marie'],[20,'À Hamborn · La naissance de Guillaume']]],
  ['Les Pfeiffer de Siewiller',[[8,'Le mariage de 1894'],[21,'Nicolas Pfeiffer, tailleur de pierre'],[22,'Ses parents possibles'],[29,'Catherine, née en 1818'],[30,'Le mariage de 1808'],[31,'Marguerite, sa sœur'],[32,'Le charpentier de Petersbach']]],
  ['Les Kling de Petersbach',[[33,'Les deux frères du charpentier'],[34,'Les parents de Johannes'],[35,'Les deux actes à comparer'],[36,'La piste Beitz à Neuwiller']]],
  ['Autre couple · Jacques Breyer et Marie Müller',[[1,'Ludweiler · 1924'],[2,'Parents de Jacques'],[3,'Grands-parents de Jacques']]],
  ['La famille de Marie Müller',[[1,'Merlebach · 1897'],[4,'Parents de Marie'],[5,'Parents de Johann'],[6,'Parents de Marguerite Kieffer'],[16,'Parents de Nicolas Kieffer']]],
  ['Du côté de Marie Pierret',[[4,'Merlebach · 1884'],[13,'Parents de Marie Pierret'],[14,'Parents de Pierre Pierret']]],
  ['Les Muller de Gaubiving',[[5,'Merlebach · 1842'],[15,'Parents de Nicolas Müller']]],
  ['Les parents probables de Guillaume',[[20,'Hamborn · 1897'],[27,'Holz, Wadgassen et Freyming'],[28,'Frères et sœurs dans cette hypothèse']]],

 ],
 sections:[
 ['Ce que l’on sait d’Yvette','Elle s’appelle Marguerite Ivette dans la table des naissances de Merlebach du 30 janvier 1928. La table de son mariage avec Frédéric Pieper ne retient qu’Yvette. Pour passer à la génération de ses parents, il faut lire la naissance n° 24, le mariage n° 80 de 1952 ou le décès n° 379 de Forbach en 1997. La seule entrée Breyer du fichier national des décès de 1997 porte ses deux prénoms. Les recherches sur Guillaume Breyer et Marie Kupper dans l’index français de MyHeritage renvoient chacune à un enfant né en 1928 et mort en 1997. Ces deux résultats peuvent provenir du même acte. Le nom de l’enfant reste masqué dans l’aperçu.',['BR2','BR3','BR26','MH8','MH9','MH1','B'],[10]],
 ['Jacques Breyer et Marie Müller','Le nom de Jacques apparaît dans la marge du registre de 1897. À côté de la naissance de Maria Müller, le 24 mai à Merlebach, un ajout donne son mariage avec Jacques Breyer, le 18 février 1924 à Ludweiler, en Sarre. Une autre main y a inscrit le décès de Marie à Merlebach le 9 septembre 1947. La table classe ce même décès sous deux noms, Breyer et Muller. La naissance de 1897 permet de distinguer Marie de son homonyme née en 1921.',['BR20','BR17','PP6','BR16']],
 ['Johann Breyer et Maria Magdalena Freitag','Les arbres nomment le mari de Marie tantôt Jacques, tantôt Jakob. Ils situent sa naissance le 19 janvier 1900 à Emmersweiler et sa mort le 4 novembre 1958. Le premier lui attribue les métiers de serrurier et d’aubergiste. Il donne pour parents Johann Breyer (1869–1910) et Maria Magdalena Freitag (1873–1948). Le second appelle le père Johann Fixit et le fait naître en 1871. Le registre de naissance d’Emmersweiler permettrait de départager ces versions.',['BR10','BR23','GNF']],
 ['Les Breyer, Bourger, Freitag et Gondolf','L’arbre breyer1955 fait de Johann le fils de Jean Breyer (1839–1893) et Madeleine Bourger (1845–1912). Pour Maria Magdalena, il propose Jakob Freitag (1831–1873) et Barbara Magdalena Gondolf (1835–1903). Les relevés R0052 et R0053 permettent de comparer les graphies. Ces dates restent celles des arbres.',['GNF','BR10','BR23']],
 ['Johann Müller et Marie Pierret','Le père de Maria, Johann Müller, est mineur. À Merlebach, les entrées Müller et Pierret de la table des mariages renvoient au même n° 4 du 24 septembre 1884. L’acte donne Jean né le 14 novembre 1857 à Merlebach et Marie née le 16 juin 1865 à Ernestviller. Au bas de la page suivante, ils signent en français « Muller Jean » et « Pierret Marie ».',['BR20','BR21','BR24','BR25','MP1','MP2','LEX2']],
 ['Nicolas Müller et Marguerite Kieffer','Le 7 septembre 1888, le mineur Johann Müller déclare le décès à son domicile de Margaretha Kieffer, 72 ans, veuve de Nikolaus Müller, maçon. Le mariage de 1884 confirme que ce sont les parents de Johann. Édouard Jacobs situe leur mariage à Merlebach le 15 février 1842. Sur la page d’en face, on retrouve la petite Victorine Müller, sœur de Marguerite, la mère de Willy. La proximité de ces actes ne prouve aucun lien entre les deux foyers.',['BR22','BR24','MP1','MP3','MP4','MD10']],
 ['Nicolas Kieffer et Anne Marie Esse','Le décès de Margaretha nomme ses parents, Nikolaus Kieffer, lui aussi maçon, et Anna Maria Esse. D’après Édouard Jacobs, Nicolas aurait vécu de 1786 à 1853 et Anne Marie d’environ 1784 à 1838. Il donne de l’autre côté Guillaume Muller (1768–1818) et Catherine Haag (1780–1856) pour parents au maçon Nicolas Müller.',['BR22','MP3','MP4']],
 ['Guillaume Breyer et Marie Kupper','Merlebach, le 2 juin 1920. À la lettre B, le marié est Guillaume Breyer. À la lettre K, la mariée s’appelle Marie Kupper. Ils ont en commun la date et le numéro 39. Les Archives nationales donnent la naissance de Guillaume le 22 août 1897 à Hamborn, en Allemagne. Les deux arbres consultés ont bien la même date. La naissance du 14 mai 1899 permet de remonter du côté de Marie. Le Journal officiel du 17 janvier 1927 la cite déjà comme épouse Breyer à Merlebach. Pour Guillaume, le répertoire des familles allemandes de MyHeritage indique un décès en 1940, sans lieu lisible dans l’aperçu.',['BR4','BR5','AN1','AN2','BR11','BR13','GNF','BR12','MH8','MH9','BR27']],
 ['Nicolas Kupper et Anne Catherine Pfeiffer','Le 15 mai 1899, Nikolaus Kupper déclare sa fille Maria, née la veille de son épouse Anna Pfeiffer. Le couple s’est marié à Merlebach le 12 avril 1894. Le mineur y est né le 15 novembre 1871. La mère vient de Siewiller, dans le Bas-Rhin. Dans le registre de ce village, son père Nicolas Pfeiffer, tailleur de pierre de 33 ans, déclare à 15 heures la naissance de sa fille à 10 heures. Sa femme Margaretha Reeb a 25 ans. L’acte n° 8 donne le 6 août 1872. L’arbre en ligne indique le 16.',['BR12','BR14','BR15','KP1','KP2','KP3']],
 ['André Kupper et Suzanne Vachs','Né à Siersthal le 5 janvier 1834, André a perdu ses parents à sept ans. Lorsqu’il épouse Suzanne Vachs le 12 mai 1859 à Merlebach, il ignore le nom de ses grands-parents. Le mariage de ses parents en 1831 permet aujourd’hui de les identifier. André est alors terrassier, Suzanne journalière. Les dates de leurs décès en 1891 et 1899 viennent du relevé Jacobs.',['KA1', 'KA2', 'KA3', 'KA7', 'KA8', 'BR14', 'KP4', 'KP5']],
 ['Nicolas Vachs et Suzanne Wirig','À Merlebach, le mariage du 2 mars 1840 donne le nom des parents du journalier Nicolas, né à Großrosseln le 1ᵉʳ avril 1816. Georges et Anne Marie assistent à son mariage. Le 18 mars 1811, jour de naissance de Suzanne Wirig, se lit à la fois dans sa naissance à Seingbouse et dans son mariage. Le registre de 1859 donne le décès de Nicolas le 27 décembre 1844. Leur fille Suzanne a alors trois ans.',['VA1', 'VA2', 'WR1', 'WR2', 'KA1', 'KP6', 'KP7']],
 ['Balthasar Wirig et Suzanne Bonhomme','Le 5 février 1805, le meunier Balthasar épouse la servante Suzanne Bonhomme. Ils travaillent au même moulin de Seingbouse. Déjà charpentier à la mort de son père Matthias en 1800, Balthasar exerce de nouveau ce métier en 1811. Il meurt le 5 février 1814. Le mariage de leur fille situe le décès de Suzanne à Merlebach le 24 février 1825.',['WR7', 'WR3', 'WR4', 'WR1', 'WR6', 'WR5', 'VA2']],
 ['Jean Gaspard Bonhomme et Anne Élisabeth Muller','Dans le mariage de Suzanne en 1805, ses parents sont Gaspard Bonhomme et Anne Élisabeth Miller. Le décès de Gaspard Bonhom, le 3 novembre 1803, confirme la date du relevé Jacobs. L’âge inscrit et le prénom de l’épouse invitent à lire les deux actes ensemble. Le mariage de Jean Étienne Bonhome et d’Anne Élisabeth Walster, ses parents présumés, a été retrouvé à Forbach.',['WR3', 'WR4', 'WR8', 'KP9', 'BG42']],
 ['Pierre Pierret et Anne Barthel','En 1884, lorsque Marie Pierret épouse Johann Müller, ses parents sont déjà morts. L’acte cite Pierre, maçon, et Anne Barthel, domiciliés en dernier lieu à Ernestviller. L’arbre cdrevici donne à Anne le prénom composé Anne Marie et situe leur mariage à Ernestviller le 23 février 1852. Il place la mort de Pierre le 4 décembre 1874 et celle de sa femme le 25 juin 1876.',['BR24','MP7','MP8']],
 ['Antoine Pierret et Élisabeth Brucker','D’après le même arbre, Antoine, né le 29 juillet 1782 à Ernestviller, épouse le 28 septembre 1812 Élisabeth, née le 2 mars 1789 à Richeling. Du côté d’Anne Marie, il cite Pierre Barthel (1799–1875) et Anne Marie Filliat (1783–1863). Ces filiations attendent confirmation dans les actes.',['MP7','MP8','MP9','MP10']],
 ['Guillaume Muller et Catherine Haag','L’arbre d’Édouard Jacobs situe la naissance de Guillaume à Gaubiving le 4 janvier 1768. Ce charpentier aurait épousé Catherine Haag à Merlebach le 5 août 1806. Catherine y serait née le 17 mars 1780, de Nicolas Haag l’Aîné et d’Anne Élisabeth Lang.',['MP4','MP5','MP6']],
 ['Jean Jacques Kieffer et Ève Schmitt','Selon le relevé Jacobs, le maçon Nicolas Kieffer, fils de Jean Jacques (1748–1828) et d’Ève Schmitt (1750–1812), épouse Anne Marie Esse à Merlebach le 14 mai 1811. Elle serait la fille de Joseph Esse et Catherine Schilling.',['MP11','MP12','BR22']],
 ['Une fiche au nom complet d’Yvette','Dans l’index français de l’état civil de MyHeritage, une notice Marguerite Yvette Breyer associe les années 1928 et 1997 et comporte les rubriques père et mère. Leur contenu est masqué dans l’aperçu. Une deuxième mention concerne un fils né en 1959 et mort en 2016, les années de Gérard. En demandant les Breyer dont la mère s’appelle Marie Kupper, la première réponse porte le nom de Marguerite Yvette, avec les deux mêmes années. Pour valider le lien, il reste à lire les deux noms ensemble sur la fiche complète ou dans un acte.',['MH13','MH1','B','G','MH8','MH9','BR26','FI4','FI5']],
 ['Deux décrets pour un même foyer','Le 5 janvier 1927, Guillaume Breyer, mineur domicilié à Merlebach, figure dans un décret de naturalisations en Alsace-Lorraine. Le même jour, Marie Breyer née Kupper figure dans un décret de réintégrations. Les deux décisions sont à des endroits différents du registre BB/34/458, documents 11 et 8. Les inventaires renvoient exactement au même dossier, le n° 15270 X 26, cote BB/11/9444. Yvette naîtra l’année suivante.',['AN1','AN2','AN3','AN4','AN5','AN6','AN7']],
 ['Juliette, nommée avec son père','Le relevé des Archives nationales donne à Guillaume une fille, Juliette, née le 9 novembre 1924. À Merlebach, sa ligne précède celle d’Yvette dans la table alphabétique. Juliette porte le n° 157. Elle a trois ans lorsque naît Yvette. Une autre enfant, Marie, née en 1921, ressort dans une recherche par le nom des deux époux. C’est une piste encore distincte.',['AN1','AN5','BR2','FI3','BR16']],
 ['De Hamborn à Merlebach','Sur la rive droite du Rhin, Hamborn appartient aujourd’hui à Duisbourg. Le 22 août 1897, date de naissance de Guillaume, le quartier avait déjà son propre bureau d’état civil. Aux archives de Duisbourg, les registres et leurs index annuels constituent le fonds 315. Les pièces complémentaires sont classées dans le fonds 316. Il faut y chercher Guillaume sous les prénoms Guillaume et Wilhelm pour retrouver ses parents.',['AN1','DU1','DU2','DU3']],
 ['Nicolas Pfeiffer, le seul candidat de la table','Le 6 août 1872 à Siewiller, le tailleur de pierre Nicolas Pfeiffer se dit natif du village et âgé de 33 ans. Dans la table de 1833 à 1842, un seul Nicolas Pfeiffer apparaît. Son acte de naissance n° 22 le fait naître le 26 octobre 1839 à cinq heures du soir. Il aurait donc eu 32 ans et neuf mois à la naissance d’Anne Catherine. Pour trancher, il faut son mariage avec Marguerite Reeb. Il n’apparaît pas dans la table de Siewiller de 1863 à 1872.',['KP1','SIE1','SIE2','SIE4','SIE5','SIE6']],
 ['Georges Pfeiffer et Catherine Kling','Le 1ᵉʳ février 1837 à Siewiller, le maçon Georges Pfeiffer épouse Catherine Kling. Georges est né le 21 décembre 1809 à Weckerswiller, dans la Meurthe de l’époque. Son père Jean y travaille à la journée. Sa mère Catherine Schneider y est morte, selon la lecture du mariage, le 9 août 1817. La mariée a également perdu un parent. Sa mère Dorothée assiste aux noces. Le nom de son père, Nicolas Kling, et la date de son décès permettent de retrouver sa famille à Siewiller. Pour relier ce couple à Yvette, il reste notamment à vérifier que son fils Nicolas est bien le tailleur de pierre de 1872.',['SIE3','SIE2','SIE7','SIE8','SIE10','KP1']],
 ['Paul, Élisabeth, Marie, Marguerite et Julie Kupper','Marie, née en mai 1899, serait la troisième des cinq enfants que le relevé d’Édouard Jacobs attribue à Nicolas Kupper et Anne Catherine Pfeiffer. Paul serait né le 6 février 1895, Élisabeth le 12 décembre 1896, Marguerite le 20 décembre 1901 et Julie le 8 septembre 1905. Paul meurt selon cet arbre en janvier 1943 à Merlebach. Pendant l’évacuation, un Paul Kupper apparaît à Saint-Romain dans la Vienne. Il reste à comparer son âge et son foyer avec ceux du frère de Marie.',['BR12','BR14','KP12','KP13','KP14','KP15','EV8']],
 ['Julie et Jacques à Saint-Avold','La dernière des cinq enfants aurait épousé Jacques Albrecht à Saint-Avold le 4 août 1937. Jacobs indique pour Jacques un baptême à Guerting le 7 juillet 1895 et un décès à Saint-Avold le 9 mai 1968. L’Insee confirme la date et la commune de naissance de Julie ainsi que son décès à Saint-Avold le 21 septembre 1989, acte n° 357. Si la filiation d’Yvette est confirmée, Julie serait sa tante maternelle.',['KP10','KP15','KP16','MH13']],
 ['Pierre, Suzanne et Marie, avant Nicolas','Selon le relevé de Merlebach repris par Édouard Jacobs, André Kupper et Suzanne Vachs perdent deux petites filles en mars 1870. Marie, âgée de huit mois, meurt le 1ᵉʳ et Suzanne, deux ans, le 27. Nicolas, futur mineur, naît en novembre de l’année suivante. Son aîné Pierre, né en avril 1863, est dit pâtre et journalier. À 43 ans, le 24 avril 1906, il aurait épousé Madeleine Becker à Merlebach. Les deux Marie Kupper, celle de 1869 et celle de 1899, appartiennent à deux générations différentes.',['KP4','KP5','KP17','KP18','KP19','KP20','BR12','BR14']],
 ['Quatre naissances chez les Vachs','Suzanne est née chez ses parents le 8 janvier 1841 à trois heures du matin. Le relevé Jacobs donne Élisabeth le 6 février 1842, morte le lendemain, puis Catherine le 11 mars 1843. Le 13 décembre 1844 à huit heures du soir, un garçon naît chez Nicolas Vachs et Suzanne Wirig. Le père choisit le prénom de Pierre. Le 27 décembre à neuf heures du matin, deux semaines après la naissance de son fils, Nicolas meurt à 28 ans. Le registre de Merlebach nomme ses parents Georges et Anne Marie, domiciliés à Großrosseln.',['VA4','VA3','KP21','KP22','VA5','VA6','VA7','KA1']],
 ['Chrétien Breyer et Joséphine Sabine Trunzler','Deux recherches dans les mariages de 1920 désignent ce couple comme parents probables de Guillaume, époux de Marie Kupper. À Falck en 1903, l’acte de naissance de Karl Johann, leur fils, indique que Christian est mineur et que le nom de jeune fille de Joséphine Sabine est Trunzler. En 1907, on retrouve les deux parents aux Pays-Bas sous les noms de Breijer et Trunzler.',['FI21','FI22','FI23','BR29','NL1','LB1','LB2']],
 ['Les enfants de Christian et Joséphine','Dans la généalogie de Luca Breyer, on retrouve Mathilde et deux Johann dans les années 1880 à Wadgassen. Une confusion entre deux enfants masque la naissance de Karl Johann à Falck en 1903. L’acte n° 9 du registre de Falck distingue les deux garçons. Pour Anne, les relevés renvoient à 1895 et 1907. Les naissances de Catherine en 1909, de Paul en 1911 et de Philippe en 1915 conduisent ensuite à Freyming.',['LB1','LB2','BR29','BR30','FI26','FI24','NL1']],
 ["Catherine est née le 8 novembre 1818", "La première lecture du mariage de Catherine la faisait naître en 1817. En novembre de cette année-là, à Siewiller, la Catherine du registre s’appelle Meyer. La table décennale renvoie au 8 novembre 1818 pour Catherine Kling. En bas à droite de la vue 6, l’acte n° 16 donne l’heure de sa naissance, dix heures du matin. Nicolas Kling, charpentier, déclare sa fille. Le prénom manuscrit de la mère est difficile à lire, mais le nom Gosé se retrouve à la naissance de Marguerite. Au mariage de Catherine, le prénom Dorothée est lisible.", ["SIE9", "SIE14", "SIE8", "SIE13", "SIE3"]],
 ["Deux instituteurs, un tonnelier et un cultivateur", "Le 15 mai 1808, ces quatre hommes sont les témoins de Jean Nicolas Kling et de Dorothée Gossé à Siewiller. Le maire a publié les bans les deux dimanches précédents, les 1ᵉʳ et 8 mai. Jean Nicolas, charpentier à Petersbach, porte les deux prénoms de son père décédé. La mère du marié, Madeleine, est dite présente. Une autre pièce de Petersbach soulève un doute sur cette mention. Dorothée a 25 ans. Elle est la fille de Jean Gossé et d’Élisabeth, tous deux domiciliés à Siewiller. Le nom de la mère de Dorothée pourrait se lire Brücker.", ["SIE11", "SIE12", "SIE17", "SIE18"]],
 ["Deux heures du matin chez les Kling", "Le 27 janvier 1814, à deux heures du matin, une fille naît à Siewiller. À dix heures, le charpentier Nicolas Kling la déclare sous le prénom de Marguerite. L’acte donne à sa mère le nom de Dorothée Gosé. Quatre ans plus tard, le même métier et le même nom reviennent pour Catherine. Attention à la ligne suivante de l’index de 1814. Anne Marie est la fille d’André Klopp et de Marie Mohr. Son père est manœuvre.", ["SIE13", "SIE11", "SIE8", "SIE15", "SIE16"]],
 ["Catherine a quatre mois quand son père meurt", "Nicolas Kling meurt à Siewiller le 31 mars 1819. Ses deux déclarants sont cordonniers. Ils donnent à ce charpentier de quarante ans une commune de naissance, Petersbach, celle où il vivait à son mariage. Le nom écrit à l’emplacement du père est rayé. Dix-huit ans plus tard, quand Catherine se marie, le maire reprend exactement la date du décès et qualifie Nicolas de journalier. Le métier de charpentier figure dans quatre pièces de son vivant ou du jour de sa mort.", ["SIE10", "SIE11", "SIE13", "SIE8", "SIE3", "SIE19"]],
 ["Le charpentier et ses deux frères", "Le 30 messidor de l’an VI, soit le 18 juillet 1798, Johannes Kling meurt chez lui à Petersbach, entre une et deux heures de l’après-midi. Il a environ 55 ans. L’acte rédigé en allemand précise son métier, Zimmermann, charpentier. Deux frères viennent déclarer le décès, Nicolas et Philippe. Dans la table, la date distingue cette ligne des autres Kling. Dix ans plus tard, le maire de Siewiller inscrit cette même date dans le mariage d’un autre charpentier, Jean Nicolas, pour le décès de son père. Le maire appelle ce dernier Jean Nicolas, la commune de Petersbach l’appelle Johannes.", ["SIE11", "PET1", "PET2", "PET8"]],
 ["Le meunier de Petersbach", "La table des décès donne à Johannes un père prénommé Nicolas et une mère dont le nom se lit Uhlin. Dans la généalogie de Marlyse Kauffmann, le meunier Nicolas Kling, mort en 1775, a notamment trois fils, Philippe en 1738, Nicolas en 1741 et Jean en 1744. Les trois prénoms se retrouvent dans le décès de 1798. Philippe aurait été caporal d’artillerie avant de prendre sa retraite. L’arbre donne Anne Élisabeth Uhli pour mère de Philippe et de Nicolas et laisse en blanc le nom de celle de Jean. On conserve ici le seul nom de famille lu dans la table.", ["PET1", "PET2", "PET9", "PET10", "PET11", "PET12", "PET13"]],
 ["Madeleine était-elle encore en vie en 1808 ?", "Le 26 septembre 1804, Marie Anne Catherine Kling, née à Petersbach, épouse Jean Nicolas Hartmann, de Struth. La filiation de la mariée se lit à cheval sur deux vues. La première nomme feu Johannes Kling. La seconde précise son métier de charpentier et nomme la défunte Madeleine Beitz. Or, en 1808, une Madeleine dont le nom semble aussi se lire Beitz est donnée présente et consentante au mariage de Jean Nicolas Kling. Il reste à départager un homonyme et une erreur de rédaction. Le baptême de Jean Nicolas n’a pas été retrouvé dans la série protestante consultée. Pour les catholiques, l’inventaire renvoie à La Petite-Pierre, Tieffenbach et Weyer.", ["PET3", "PET4", "SIE11", "PET5", "PET6", "PET7", "PET15", "PET18"]],
 ["Le mariage à rechercher à Neuwiller", "Deux relevés situent à Neuwiller-lès-Saverne le mariage de Jean Kling et Marie Madeleine Beitz le 30 août 1774. Marlyse Kauffmann dit la mariée née le 6 novembre 1743 de Martin Beitz, agriculteur, et de Sophie Bronner. La naissance d’une fille à Petersbach en 1780 est compatible avec cette union. Pour remonter d’une génération du côté de Jean Nicolas, il faudra encore vérifier le décès de Madeleine et retrouver la naissance de son fils présumé.", ["PET9", "PET14", "PET15", "PET16", "PET17", "PET18", "PET3", "PET4", "SIE11"]]
 ]};

dossiers.originesleydinger={
 title:'Sur les traces de Lucien Leydinger',
 subtitle:'Ses parents sont Émile Pierre Leydinger et Rose Walter. Les mariages de Freyming et de Merlebach donnent une piste pour chacun de ses quatre grands-parents.',
 warning:'Deux filiations restent à vérifier dans le mariage du 22 août 1928. Pour Émile, les indices désignent Jean Leydinger et Marguerite Mohr. Pour Rose, ils indiquent Georges Walter et Anne, dont le nom de naissance reste incertain.',
 ids:[6,12,13,24,25,26,27,3,48,49,50,51,102,103,204,205,206,207,412,413,415,96,97,98,99,196,197,198,199,392,393,394,395,396,397,398,399,784,192,193,194,195,384,385,1540,1541,1542,1543,3084,3085,768,769,770,771,1536,1537,1538,1539,3072,3073,3074,3075],side:'mother',research:true,letters:[12,17,1,2,16,10],
 paths:[['Le foyer de Lucien',[[0,'Merlebach · 1936'],[1,'Parents de Lucien'],[17,'Les parents probables d’Émile'],[40,'Les sept enfants de Marguerite'],[18,'Le contrôle des deux communes'],[15,'Naissance d’Émile Pierre à retrouver']]],
        ['Autour de Rose Walter',[[10,'La médaille de Rose'],[11,'Sœur probable de Lucien'],[14,'La famille d’Irène'],[12,'Sœur et mère possibles de Rose'],[13,'Désaccord sur le prénom du père']]],
        ['Les charpentiers de Falck · lien probable avec Émile',[[2,'Sainte-Marie-aux-Chênes · 1904'],[3,'Parents de Johann'],[4,'Parents du marié de 1904'],[5,'Parents de Pierre, né en 1848'],[46,'La naissance de Marguerite'],[47,'Deux fratries à Falck'],[6,'Parents de Pierre, né en 1819'],[9,'Parents du charpentier de Falck'],[16,'Téterchen · 1787 et 1792']]],
        ['De Marguerite Mohr à la Sarre',[[41,'Jean à Stiring'],[42,'Margareta à Püttlingen'],[43,'Les Mohr et Weis'],[44,'Les parents possibles d’Anna'],[45,'Les artisans de Saarwellingen']]],
        ['La lignée Schmitt et les Mohr',[[30,'Marguerite en 1854'],[25,'Verrerie-Sophie'],[26,'Les parents des mariés'],[27,'Élisabeth Bodo'],[28,'Pflugscheid'],[29,'Les registres paroissiaux'],[34,'Les signatures']]],
        ['Autour de Verrerie-Sophie',[[31,'Le mariage de 1822'],[32,'Le mariage de 1823'],[33,'Catherine et Louise'],[35,'Les deux Charles'],[36,'La commune de 1857'],[37,'La signature de Martin'],[38,'Le nom Bodot'],[39,'Deux veuvages'],[48,'Louise et ses parents'],[49,'Les trois mariages d’Eugène']]],
        ['Avant Falck',[[19,'Kieffer ou Leydinger'],[20,'Anne Possert'],[21,'Simon et Marguerite'],[22,'Deux baptêmes'],[23,'Le mariage de 1718'],[24,'Les Sacksteder de Falck']]]],
 sections:[
 ['Lucien Armand Leydinger','L’acte de décès de 2022 identifie Lucien, mineur retraité, né le 30 août 1936 à Merlebach, son épouse Liliane Marguerite Crouvoisier et ses parents Émile Pierre Leydinger et Rose Walter. La table de Merlebach renvoie à la naissance n° 116.',['L9','LY3']],
 ['Émile Pierre Leydinger et Rose Walter','Le mariage n° 50 de Freyming est inscrit deux fois à la date du 22 août 1928. La table indique les époux, sans citer leurs parents. Les recherches croisées sur Jean Leydinger et Marguerite Mohr désignent ce couple comme parents probables d’Émile. Pour Rose, le relevé Filae situe sa naissance en Allemagne en 1908. La recherche par Georges Walter et Anne fait ressortir le mariage. Les deux parents présumés sont signalés dans l’arbre. Leur identité complète reste à vérifier dans le texte du mariage.',['LY1', 'LY2', 'L9', 'FI18', 'FI19', 'FI20', 'LY73', 'FI8', 'FI14', 'FI16', 'FI17']],
 ['Johann Leydinger, né en 1904','Pourquoi examiner cette famille ? Un Johann Leydinger est né le 9 août 1904 à Sainte-Marie-aux-Chênes et mort le 24 juillet 1962 à Freyming. Son acte de naissance n° 52, déclaré le 10 août, porte aussi un mariage à Schœneck en septembre 1927. C’est un autre homme que le mari de Rose. Si Jean et Marguerite sont bien les parents d’Émile, les deux hommes sont frères.',['LY25','LY20','LY1','GNF']],
 ['Johann Leydinger et Margareta Mohr','Le 2 janvier 1904 à Sainte-Marie-aux-Chênes, l’acte n° 1 réunit le mineur Johann Leydinger et Margareta Mohr, domestique. Elle est née à Püttlingen le 29 septembre 1883. Ses parents sont Jakob Mohr, mineur, et Anna Weis, domiciliés à Pflugscheid. Les deux époux signent. En août, on les retrouve à la naissance de leur fils Johann.',['LY23','LY24','LY25']],
 ['Peter Leidinger et Margaretha Schmitt','À Stiring-Wendel, le 6 juin 1879, le charpentier Peter déclare la naissance de Johann, né le matin à sept heures. Le père signe Leidinger avec un i. Au mariage de 1904, le fils signe Leydinger avec un y. Même date de naissance, mêmes parents. Peter est alors décédé et Margaretha vit à Moyeuvre-Grande. Le mariage des parents le 12 février 1874 indique que Peter est né à Falck le 22 juillet 1848. Margaretha est la fille de Carl Schmitt et de Catharina Arnould.',['LY26','LY23','LY27','LY28']],
 ['Pierre Leidinger et Marguerite Gaudron','Le registre de Falck nomme le nouveau-né Pierre, prénom que le mariage en allemand traduit par Peter. À sa naissance le 22 juillet 1848, ses parents ont chacun 28 ans. Son père est charpentier. Ses parents se sont mariés dans la commune le 6 mars. Marguerite, repasseuse née le 18 mars 1820, est fille d’Étienne Gaudron, tisserand, et d’Angélique Engler, déjà décédée.',['LY29','LY30','LY31','GA1','GA2']],
 ['Pierre Leidinger et Élisabeth Nesler','Le père du petit Pierre de 1848 s’appelle lui aussi Pierre. Sa naissance à Falck, le 3 novembre 1819 à trois heures de l’après-midi, est déclarée le lendemain. Son père, un autre Pierre, est charpentier et a 26 ans. Ne sachant pas écrire, il fait une marque. Le mariage de 1848 donne le nom de sa mère, Élisabeth Nesler, également écrit Nesseler dans les relevés. La date de naissance qu’on y lit, le 4 décembre, diverge de l’acte de 1819.',['LY32','LY30','FL1','FL2']],
 ['Un prénom manque à l’appel','Les tables de Sainte-Marie-aux-Chênes donnent Johann en 1904, Karl Jakob en 1906, Anna en 1910 et Ludwig en 1911. À Roncourt on trouve Franz Adam en 1908. Les relevés de Sainte-Marie entre 1893 et 1912 n’ont pas livré d’Emil Peter. La table ne permet ni d’attribuer tous ces enfants au même couple ni d’y ajouter Émile.',['LY20','LY21','LY22']],
 ['Le frère mineur de Lucien','Le journal montre un frère de Lucien lors du sauvetage d’avril 1962. Pour retrouver son prénom, deux fonds de Saint-Avold pourraient compléter la légende de la photographie. La cote 1351 CAITM concerne les accidents collectifs et les grèves de 1948 à 1983. Les cotes 2228 à 2237 rassemblent les revues de presse des Houillères de 1957 à 2006. La présence d’un dossier sur cet accident reste à vérifier.',['R1','R5','R6']],
 ['Pierre Leidinger et Anne Possert','Sur quatre générations, les actes font apparaître quatre Pierre et le métier de charpentier. Une sépulture mentionne aussi le travail de la laine. Celui qui signe d’une marque en 1819 avait épousé Élisabeth Nesseler à Falck le 26 février 1818. La table écrit Leydinger. Il meurt chez lui à cinq heures du matin le 23 novembre 1871, à 79 ans. Son fils Pierre déclare le décès. Le défunt, veuf, est né à Téterchen. Ses parents sont Pierre Leidinger, lui-même charpentier dans ce village, et Anne Possert.',['LY34','LY35','LY32','LY36','LY37','LY30','LY27']],
 ['La médaille de Rose et ses six enfants','Le 28 juillet 1938, un décret attribue à Rose Walter la médaille de bronze de la Famille française. Son nom figure à la page 9512 du Journal officiel du 10 août 1938, dans la colonne de gauche, entre les familles Levy et Limbach. Elle y est désignée sous le nom de son époux Émile Leydinger à Merlebach, avec six enfants. Lucien allait avoir deux ans. Ce décompte ne donne ni les prénoms des enfants ni l’effectif final de la fratrie.',['JO3','JO4','JO5','JO6','JO7','JO8','MH2','MH4','JO1','JO2','LY3']],
 ['Irène Walter, Leydinger et Hewener','Le 1ᵉʳ juin 1926, à Merlebach, la table porte Irène Walter, n° 74. Juste dessous, les mêmes noms et date sont repris avec le n° 110 et la mention « Rec ». Une Irène Leydinger née le même jour au même endroit meurt à Forbach le 16 février 2015, n° 86. Entre ces deux dates, le 18 avril 1947 à Freyming, les entrées Irène Leydinger et Gauthier Frédéric Jean Hewener renvoient au même mariage n° 37. Gauthier et Irène meurent tous deux un 16 février, à trente et un ans d’intervalle, en 1984 et 2015. L’arbre d’Eric Thisse nomme Irène Hewener née Leydinger comme sœur de Lucien. L’index français associe aussi à Rose Walter un enfant né en 1926 et mort en 2015. L’ensemble rend cette parenté probable. Il faut vérifier dans les actes la reconnaissance et le passage du nom Walter à Leydinger.',['LY38','LY39','LY40','LY41','LY45','LY8','MH3','MH4','MH7','LY1']],
 ['Sophie Walter et la piste Bruder','Dans l’arbre d’Eric Thisse, les fiches de Sophie et de Rose se répondent. Chacune cite l’autre comme sœur et donne une mère née Bruder. La fiche de Rose lui attribue sept enfants, dont Irène. Ces notices viennent d’un seul contributeur. À Merlebach, une Sophie Walter épouse Louis Rinner le 2 juillet 1932, acte n° 33. Pour vérifier qu’il s’agit de la sœur de Rose, il faut comparer les parents des mariées. Le mariage de 1928 est la pièce à lire pour savoir si Bruder est bien le nom de la mère de Rose.',['MH4','MH5','MH3','LY2','LY42','LY43']],
 ['Émile Pierre ou Gilbert Charles Émile ?','L’arbre Thisse présente Gilbert Charles Émile Leydinger, né vers 1907 et mort en 1935, comme père d’Irène, fils d’une Mohr et frère de François Adam Leydinger. La naissance d’un Franz Adam est indexée à Roncourt en 1908. Dans le mariage de 1928 et le décès de Lucien, le prénom du mari de Rose est Émile Pierre. La table des décès de Creutzwald donne Gilbert Charles Émile le 23 mars 1935, acte n° 18. Plus de dix-sept mois séparent ce décès de la naissance de Lucien, ce qui exclut cette paternité. Il faut donc distinguer les deux hommes. La piste Mohr explique pourquoi on examine le foyer de Sainte-Marie-aux-Chênes.',['LY44','MH6','MH4','LY22','LY23','LY1','L9','LY3']],
 ['Irène, Évelyne et André Thisse','La recherche Filae avec Émile Pierre Leydinger et Rose Walter comme parents fait ressortir un seul décès, celui d’Irène, née en 1926. Une recherche par son conjoint Gauthier Hewener conduit à la même notice. L’avis de 2015 nomme sa fille Évelyne Hewener et son gendre André Thisse, ainsi qu’un frère et plusieurs sœurs sans les prénommer. Le nom Thisse est aussi celui du contributeur de l’arbre. On ne connaît pas son lien exact avec eux. Le relevé de Filae peut être celui qu’indexe MyHeritage. La copie du décès d’Irène permettrait de vérifier les noms des deux parents en toutes lettres.',['FI1','FI2','FI5','LY46','LY45','MH3','MH7']],
 ['Émile aurait-il porté le nom de Mohr ?','La table de Sainte-Marie-aux-Chênes de 1893 à 1902 ne donne aucun Mohr. Celle de 1903 à 1912 mentionne Heinrich en 1910 et Erna Johanna en 1911. Aucun Emil Peter. Le mariage du 2 janvier 1904 ne mentionne pas de légitimation et la place prévue pour une déclaration est barrée. Ces documents ne soutiennent donc pas une naissance sous le nom de Mohr dans cette commune. Ils ne donnent pas davantage le lieu de naissance d’Émile.',['SM3','SM1','SM2','LY23','LY22','LY56','CB1']],
 ['Avant Falck, les Leidinger de Téterchen','À Falck, le 16 janvier 1787, Pierre Leidinger, 36 ans, fileur de laine à Téterchen et veuf d’Anne Petit, épouse Anne Possert, 29 ans. Il signe Peter Leidinger. Elle fait une croix. François Schneider, manœuvre à Téterchen, est l’oncle maternel de l’époux. Jean Nicolas Possert, frère de la mariée, est tisserand et son oncle Gaspard Sackstetter est laboureur. Leur fille Anne Marie naît le 11 septembre 1789 à Téterchen. Cette fois, le père est dit journalier. Il signe à nouveau Peter Leidinger. Pierre meurt le 18 février 1792. Sa sépulture confirme le métier de fileur, alors que le décès de son fils en 1871 le dit charpentier.',['TE4','TE3','TE16','TE25','TE26','LY36','GR1']],
 ['Jean Leydinger et Marguerite Mohr, les parents d’Émile ?','Dans les mariages de 1928, une recherche sur Jean Leydinger avec Marguerite Mohr pour conjointe renvoie un père. En inversant les deux noms, Marguerite figure comme mère. La carte situe cet unique résultat à Freyming-Merlebach. Le nom de l’enfant marié reste masqué. C’est la comparaison avec les deux tables décennales qui oriente vers Émile Pierre. Si l’acte le confirme, les quatre Pierre de Falck et de Téterchen figurent parmi les ancêtres de Lucien.',['FI18','FI19','FI20','LY1','LY73','LY23','LY26','LY30','LY36']],
 ['Un mariage dans deux tables à comparer','En 1928, Freyming et Merlebach tiennent chacune leurs registres. Pour les années 1923 à 1932, à la lettre L, Freyming donne Anne Leydinger en 1927 puis Émile Pierre le 22 août 1928, n° 50. À Merlebach, Charles Jacques Leydinger se marie en 1931. Dans ces deux tables, seul Émile correspond à l’année recherchée. La seconde entrée de l’acte n° 50 donne Rose Walter. Le texte de cet acte reste la pièce décisive.',['LY1','LY2','LY73','FI20']],
 ['Kieffer ou Leydinger','Le 15 janvier 1793, Anne Possert, veuve de Pierre, se remarie à Téterchen avec un autre fileur de laine, Jean Kieffer. En 1817, un charpentier de 25 ans reconnaît à Falck une fille prénommée Élisabeth, née d’Élisabeth Nesseler. Le registre le nomme trois fois Pierre Kieffer ou Leydinger. La table n’a gardé que Kieffer. En juillet 1830, Anne meurt chez son fils Pierre Leidinger à Falck. Le décès la désigne précisément comme veuve de Jean Kieffer. La naissance de Pierre reste à retrouver pour comprendre à quel moment les deux noms ont été employés.',['TE16','TE12','TE13','TE17','TE18','LY34','LY36']],
 ['La fille d’un mineur de Falck','Anne naît le 13 octobre 1757 vers dix heures du soir et reçoit le baptême le lendemain. Actes et années font varier les noms de ses parents. Gaspard Posser ou Possert est manœuvre en 1757 et cité comme mineur en 1787. Marguerite est appelée Sacksteder ou Sackstetter. La seconde union d’Anne donne la date de naissance exacte. Les voisins qui déclarent son décès en 1830 lui donnent 75 ans. Elle en avait 72. Le mariage de ses parents le 12 novembre 1754 mène à Gaspard Bosert et Anne Marie Robert de Forviller, puis à François Sackstetter et Gertrude Altmeyer de Falck. Le 12 mars 1785, la veuve du mineur meurt à deux heures de l’après-midi. Son frère et son fils se prénomment tous deux Jean Nicolas. Le premier, Sackstetter, est maréchal-ferrant. Le second, Possert, est tisserand.',['TE19','TE4','TE16','TE17','TE21','TE22','TE23','TE24']],
 ['La signature de Simon, cordonnier','Le 9 février 1745, Simon Leidinger épouse Marguerite Schneider. Le 2 février 1750, un Pierre naît vers dix heures du matin et reçoit le baptême le même jour. Le père, Simon, est cordonnier. La mère est appelée Magdelaine Schneider. En octobre 1754, pour le baptême de la petite Marguerite, le père signe de nouveau et la mère est appelée Marguerite. La signature, le métier et la présence de l’oncle Schneider en 1787 rendent le lien plausible. La différence de prénom reste signalée.',['TE1','TE2','TE9','TE4','TE8']],
 ['Deux registres pour un baptême','Le 30 novembre 1718, le registre de Téterchen donne une fille à Pierre Leidinger et Élisabeth Crauser. Elle s’appelle Anne Marguerite. Pour Simon, deux exemplaires du baptême renvoient à février 1721, le 16 selon la lecture du double. À sa mort le 26 mars 1755, on lui donne 36 ans. Le baptême suggère 34 ans. Il est enterré le lendemain.',['TE6','TE7','TE10','TE8']],
 ['Deux couples au mariage de 1718','Le 8 février 1718 à Téterchen, Pierre, fils d’Albert Leidinger et Catherine Pop, épouse Élisabeth, fille d’André Crauser et Madeleine Bonnel. Au baptême d’Élisabeth, le 23 janvier 1701, le parrain est Étienne Linday et la marraine Élisabeth Gillet. Le nom de sa mère est aussi transcrit Bonnert. La mention d’un Albertus Leidinger au bas du mariage invite à suspendre la date de décès proposée en 1707. Elle peut aussi désigner un homonyme.',['TE5','TE11','TE15','TE20','CB1']],
 ['Deux sœurs pour un seul décès','François Sacksteder et Gertrude Altmaier se marient à Falck le 22 janvier 1721. L’acte ne nomme pas leurs parents. Un François, fils de Benoît et Catherine, avait reçu le baptême au village le 14 septembre 1692. Il pourrait s’agir du marié. Le mariage de 1754 donne bien François et Gertrude pour parents de Marguerite. Mais laquelle de leurs filles est-elle ? Édouard Jacobs associe le même décès du 12 mars 1785 à Marguerite, née en 1724, et à Anne Marguerite, née en 1737. On garde le nom de l’épouse de Gaspard sans lui attribuer l’un des deux baptêmes. Gertrude meurt veuve le 19 août 1764. Gaspard Sacksteder assiste à son enterrement le lendemain.',['TE27','TE29','TE21','TE22','TE34','TE35','TE31','TE28','TE30','TE32','TE33']],
 ["De Verrerie-Sophie aux forges de Stiring", "Le 3 février 1852 à Forbach, Charles Schmitt et Catherine Arnoul se marient. Lui a 28 ans et travaille à la journée, elle en a 26. Tous deux viennent de Verrerie-Sophie, alors rattaché à Forbach. Le registre des naissances y situe Charles à une heure du matin le 11 avril 1823. Le mariage donne le 15 mars 1825 pour Catherine. En 1866, les voisins qui viennent déclarer le décès de Charles le connaissent comme leur compagnon de travail aux forges. Le nom de ce couple revient au mariage de Marguerite Schmitt avec Peter Leidinger en 1874.", ["SC1", "SC2", "SC3", "SC4", "SC5", "SC6", "LY27", "LY28", "SC7", "SC8"]],
 ["Les parents des mariés de 1852", "Les mariés ont perdu chacun un parent. Du côté de Charles, sa mère Élisabeth Bodo est présente. Son père Charles, manœuvre à la naissance de son fils, est dit cordonnier dans le mariage. Du côté de Catherine, son père Guillaume est manœuvre. Sa mère Louise Walter est morte le 27 mai 1846 selon l’acte. Le nom Walter revient bien plus tard avec Rose. À ce jour, aucun acte ne relie ces deux femmes.", ["SC1", "SC2", "SC3", "SC4"]],
 ["Élisabeth ou Catherine Bodo", "Le 17 octobre 1866 à trois heures du matin, Charles meurt chez lui à 43 ans. Les deux voisins qui déclarent sa mort donnent à la fois le bon prénom de son épouse et le nom de famille de sa mère. Mais ils appellent cette dernière Catherine. À son mariage, sa mère était là, sous le prénom d’Élisabeth, déjà donné à sa naissance. C’est celui que retient l’arbre.", ["SC5", "SC1", "SC2", "SC3", "SC4"]],
 ["Les Mohr à Pflugscheid", "Le 2 janvier 1904, lorsque Margareta Mohr se marie à Sainte-Marie-aux-Chênes, son père Jakob et sa mère Anna Weis habitent Pflugscheid. Le hameau dépend alors de Güchenbach. En 1927, à la rubrique de cette commune, on lit « Mohr Jakob, pens. Bergmann, Kurzestr. 2. ». C’est un ancien mineur. Le métier et le lieu concordent, mais l’annuaire ne cite ni épouse ni fille. Un autre Jakob Mohr, né en 1874 et marié à Maria Dörr, n’avait que neuf ans à la naissance de Margareta.", ["LY23", "LY24", "MO2", "MO1", "MO5"]],
 ["Les registres paroissiaux des Mohr", "Le mariage situe la naissance de Margareta à Püttlingen le 29 septembre 1883. Le registre des baptêmes de Saint-Sébastien, Kb 8, couvre cette année. Pour ses parents, on peut chercher à Saint-Joseph de Riegelsberg-Güchenbach, dans le registre Kb 6 des décès de 1887 à 1945. Si les parents vivaient déjà à Pflugscheid en 1883, il faut aussi consulter la paroisse de Köllerbach, dont relevait le hameau. Les inventaires donnent les cotes. Il reste à y retrouver la famille.", ["LY23", "MO2", "MO3", "MO4", "MO6"]],
 ["Marguerite, dix heures du soir à Verrerie-Sophie", "Le vendredi 17 mars 1854 à trois heures de l’après-midi, Charles Schmitt vient à Forbach déclarer sa fille Marguerite. Catherine Arnoul a accouché la veille à dix heures du soir, chez eux à Verrerie-Sophie. Charles est journalier. À la fin de l’acte, il déclare ne pas savoir signer. Vingt ans plus tard, les noms et la date se retrouvent dans le mariage avec Peter Leidinger, à Stiring-Wendel.", ["SC9", "LY27", "LY28", "SC1", "SC6"]],
 ["Deux marques en octobre 1822", "Eugène Schmitt, manœuvre, vient au mariage de son fils Charles à Forbach. Le jeune homme est né à Verrerie-Sophie le 27 mai 1798. Ses deux parents portent le même nom, Schmitt. Anne Élisabeth Bodot est née le 10 décembre 1800 à Saint-Jean, à Sarrebruck. Son père Christophe travaille à Verrerie-Sophie. Au bas de l’acte du 9 octobre 1822, les deux époux font leur marque.", ["SC10", "SC11", "SC3", "SC4"]],
 ["De Folkling à Verrerie-Sophie", "Le 2 septembre 1823, Guillaume Arnould épouse Louise Walter, veuve d’Antoine Zimmer. Elle a 38 ans et lui 22. Guillaume a perdu ses parents à un mois d’intervalle en 1814. Sa mère Anne Barbier est morte le 7 janvier, son père Jean Guillaume le 6 février. À Folkling, ce sont les mêmes deux amis qui déclarent les deux décès, à trente jours d’intervalle. Le garçon n’avait pas encore treize ans. Les parents de Louise, Jean Adam Walter et Élisabeth Schmitt, sont eux aussi décédés avant la noce.", ["SC12", "SC13", "SC16", "SC20", "SC21", "SC22"]],
 ["Le garde champêtre et le journalier", "La naissance de Catherine à six heures du matin le 15 mars 1825 nous ramène à la maison de Guillaume et Louise, à Verrerie-Sophie. Vingt et un ans plus tard, le 28 mai 1846, Guillaume se rend à la mairie avec Pierre Klein, garde champêtre. Louise est morte la veille à dix heures et demie du soir. Les noms de ses deux parents figurent encore dans l’acte.", ["SC14", "SC15", "SC16", "SC12", "SC13"]],
 ["Un instituteur et un mineur pour témoins", "À Sainte-Marie-aux-Chênes en janvier 1904, Margareta et Johann habitent déjà la même commune. Les deux témoins sont Karl Berdin, instituteur de 26 ans, et Peter Karl Melchior, mineur de 40 ans. Lui signe en inversant ses prénoms. La jeune femme signe « Margareta Leydinger geb. Mohr », en réunissant son nom d’épouse et son nom de naissance.", ["LY23", "LY24"]],
 ["Deux fils prénommés Charles", "Christian Schmitt raconte que deux fils d’Eugène ont porté le prénom Charles. L’un vendait du verre sur les routes. L’autre, fils de Marguerite Schmitt, est le cordonnier né en 1798 que l’on retrouve à la fois dans son propre mariage et dans celui de son fils. Au décès du cordonnier, le 6 août 1828, ses amis lui donnent 33 ans. Les dates de son mariage conduisent à trente ans. Le récit rapporte aussi qu’Eugène a acquis un moulin à Merlebach en 1776. Il reste à retrouver le contrat pour savoir ce qu’il en a fait.", ["SC10", "SC11", "SC1", "SC18", "SC19", "VSO1", "VSO2"]],
 ["Un village entre deux communes", "Le 3 juin 1857, une loi détache Verrerie-Sophie et Styring de Forbach pour former Stiring-Wendel. La nouvelle commune compte 1 884 habitants, dont 770 à Verrerie-Sophie. Six des seize sièges du premier conseil reviennent à cette section. Marguerite a trois ans. Sa naissance se lit à Forbach, son mariage à Stiring-Wendel. Le changement de registre ne prouve aucun déménagement.", ["SC6", "SC17", "SC9", "LY27"]],
 ["Une signature de maître verrier", "Dans l’avant-propos de son livre, Christian Schmitt raconte la surprise qui a lancé son enquête. Au bas de l’acte de naissance d’Eugène, une signature se détache de toutes les autres par son ampleur. C’est celle de Martin Schmid, son père selon l’auteur. En 1759, Martin fait partie des verriers de Bubenbach réunis à Forbach pour reprendre la verrerie. Son rattachement à Eugène reste à vérifier dans le registre.", ["VSO6", "VSO4", "VSO1", "SC10", "SC18"]],
 ["Bodo, Bodeau ou Bodot", "Le 26 novembre 1839, Élisabeth, veuve de Charles Schmitt, se remarie à Forbach avec le journalier Nicolas Barthélémy. En bas de la page, une rectification donne Bodot comme véritable nom. L’acte indique aussi que son père Christophe était pâtre et qu’il est mort à Verrerie-Sophie le 22 mars 1829. Sa mère Marguerite Schoenherr y est morte six semaines plus tard, le 3 mai.", ["SC26", "SC27", "SC10", "SC18", "SC19"]],
 ["Deux veuvages et un dernier mois", "En septembre 1866, Élisabeth a perdu ses deux maris. Son décès à Stiring, le 18 à dix heures trois quarts du matin, est enregistré sous le n° 217. Le 17 octobre suivant, le même registre reçoit le décès de son fils Charles. La comparaison éclaire la succession des noms Bodot, Schmitt et Barthélémy dans la famille.", ["SC28", "SC29", "SC26", "SC27", "SC5"]],
 ["Sept enfants à Freyming", "Le 4 mai 1949, le Journal officiel donne la médaille de bronze à une mère de sept enfants de Freyming. Cherche la deuxième colonne de la page 198 F. F., entre Leguil et Lemaire. On y lit Leidinger avec un i et, à côté, le nom de naissance de Marguerite Mohr. Six enfants de Jean et Marguerite sont identifiés dans les relevés. Émile est un candidat pour le septième. Aucune liste de prénoms ne figure sur cette page. Onze ans plus tôt, Rose Walter avait reçu la même distinction à Merlebach, avec six enfants.", ["JO9", "JO10", "JO11", "MV1", "MV2", "LY23", "JO3", "FI18", "FI19"]],
 ["Un i à la naissance et un y au mariage", "Le 6 juin 1879, le père de Johann signe Leidinger à Stiring-Wendel. En 1904, à Sainte-Marie-aux-Chênes, le fils signe Leydinger. La date de naissance du marié est la même, tout comme les noms de ses parents. Dans la marge du n° 79, on lit le jour du décès, le vingt juin. Mickael Vogt donne le 20 juin 1957. La mention est bien plus difficile à lire pour l’année et le lieu.", ["LY26", "LY23", "LY52", "MV1"]],
 ["Les deux dates de Margareta", "Deux dates circulent pour Margareta Mohr. Dans l’arbre de Mickael Vogt on lit le 21 septembre 1883. Dans son mariage, le jour est écrit en toutes lettres en allemand, « neun und zwanzig », soit vingt-neuf. C’est donc le 29 septembre qui figure sur la fiche. La naissance reste à chercher à Püttlingen, en Sarre.", ["LY23", "MV2", "MO3"]],
 ["De Schwarzenholz à Pflugscheid", "Au début de 1904, le mineur Jakob Mohr et Anna Weis habitent Pflugscheid. Selon Mickael Vogt, tous deux viennent de Schwarzenholz. Lui serait né en juin 1858, elle en août 1859. Leur mariage serait à chercher le 18 janvier 1882 à Saarwellingen. L’arbre donne aussi deux dates pour vérifier leur présence à Pflugscheid au soir de leur vie, le 28 avril 1933 pour Anna et le 14 octobre 1937 pour Jakob.", ["LY23", "MV2", "MV3", "MV4", "MO1", "MO4"]],
 ["Peter Weis et Anna Maria Leinenbach", "La mère de Marguerite serait la fille de Peter Weis et d’Anna Maria Leinenbach. Un mineur et son épouse de ces noms apparaissent dans plusieurs relevés de Schwarzenholz. Les uns donnent le mariage le 23 février 1854 à Saarwellingen, les autres le 27 à Schwarzenholz. Il pourrait s’agir des cérémonies civile et religieuse. La naissance d’Anna en 1859 doit encore relier cette famille à celle du mariage de 1904.", ["MV4", "MV5", "MV6", "SW1", "SW2", "SW3", "SW4", "SW5", "SW8", "SW9"]],
 ["Un tailleur, puis un cordonnier", "Le tailleur Johann Leinenbach serait venu de Schwarzenholz à Saarwellingen, où il épouse Elisabeth Becker en 1780. Leur fils Peter, né en 1796, devient cordonnier. Son épouse et sa belle-mère s’appellent toutes deux Anna Maria Spad. Les généalogies rattachent la cadette à Brotdorf, puis à Schwarzenholz. Les dates, les métiers et ces liens de parenté viennent des relevés.", ["SW6", "SW7", "SW12", "SW13", "SW14", "SW15", "SW16"]],
 ["À Falck, deux actes corrigent une lecture", "Le 19 mars 1820, Étienne Gaudron déclare la naissance de Marguerite, survenue la veille à quatre heures de l’après-midi. En 1854, Pierre Leidinger, le mari de Marguerite, revient à la mairie avec un voisin. Le registre de décès donne le même couple de parents, Étienne Gaudron et Angélique Engler. Ces deux actes corrigent notre première lecture du mariage de 1848. L’âge attribué à Étienne, en revanche, varie trop pour en déduire une année de naissance.", ["GA1", "GA2", "LY30", "LY31", "MV25"]],
 ["Les deux familles du charpentier", "La première épouse de Pierre Leidinger, Marguerite Gaudron, meurt le 22 janvier 1854. Le relevé de Mickael Vogt lui attribue quatre enfants, Pierre, Nicolas, Élisabeth et Anne. La dernière serait née dix-sept jours avant le décès de sa mère. Le même relevé donne ensuite un mariage avec Catherine Decker le 12 mai 1856 et trois autres enfants, Catherine, Jean et Anne Catherine.", ["GA2", "LY29", "MV24", "MV25", "MV26", "MV27", "MV28", "MV29", "MV30", "MV31", "MV32"]],
 ["Louise Walter à huit heures du matin", "Le 10 juin 1785 à Verrerie-Sophie, le journalier Adam Walter et Élisabeth Schmitt ont une fille. Le lendemain, le prêtre inscrit son baptême sous le prénom de Louise. On retrouve ses parents dans deux déclarations de décès. Jean Adam meurt le 30 juin 1813 à quatre heures du matin. Le 5 février 1814, à onze heures du soir, sa veuve meurt à son tour. Rien ne relie encore cette famille Walter à celle de Rose.", ["SC30", "SC31", "SC32", "SC12", "SC16"]],
 ["Eguenet Schmitt, veuf en troisièmes noces", "Au n° 115 de Forbach, le prénom d’Eugène est écrit Eguenet. Le manœuvre est mort à Verrerie-Sophie le 31 mai 1826, à une heure de l’après-midi. La déclaration, le lendemain, lui donne 66 ans. Marguerite Schmitt était sa troisième épouse. Trois ans plus tard, le même registre reçoit le décès de Christophe Bodeau, le père d’Élisabeth qui a épousé Charles, fils d’Eugène.", ["SC33", "SC34", "SC35", "SC10", "SC11", "VSO6"]]
 ]};

dossiers.bonhomme={
 title:'Les verriers de Creutzwald et les familles de Merlebach',
 subtitle:'De Suzanne Bonhomme à deux foyers situés vers 1590. En suivant sa mère, on retrouve aussi les meuniers de Ditschwiller.',
 side:'father', research:true, letters:[],
 warning:'Le lien d’Yvette avec Guillaume Breyer et Marie Kupper reste à établir. Pour les générations anciennes, plusieurs arbres peuvent reprendre le même relevé. Les dates, les métiers et les parentés sont à contrôler sur les actes.',
 ids:[183,366,367,732,733,734,735,1464,1465,1466,1467,1468,1469,2928,2929,2930,2931,2936,2937,5856,5857,5858,5859,5862],
 paths:[
  ['De Merlebach à Creutzwald',[[0,'Génération 6 depuis Yvette'],[1,'7 · Parents de Suzanne'],[2,'8 · Parents de Jean Gaspard'],[3,'9 · Parents de Jean Étienne'],[4,'10 · Parents de François'],[5,'11 · Parents de Didier et d’Ève']]],
  ['Du côté de Marie Delesse',[[3,'Merlebach · 1682'],[6,'L’aubergiste de Merlebach'],[7,'Avant 1620 · Dates à vérifier']]],
  ['Les Muller et les moulins',[[1,'Anne Élisabeth Muller'],[8,'Nicolas et Anne Élisabeth Mohr'],[9,'Les meuniers de Ditschwiller'],[10,'Un couple déjà dans la famille ?']]],
  ['La Sarre',[[2,'Anne Élisabeth Walster'],[11,'Les Wahlster à Großrosseln']]]
 ],
 sections:[
 ['Trois Suzanne de mère en fille','À partir de Marie Kupper, la piste passe par son père Nicolas, sa grand-mère Suzanne Vachs, puis Suzanne Wirig et Suzanne Bonhomme. La première naît le 8 janvier 1841, la deuxième le 18 mars 1811. La troisième est servante à Seingbouse lorsqu’elle épouse le meunier Balthasar Wirig le 5 février 1805. Leur fille n’a que deux ans quand elle perd son père.',['BR12', 'BR14', 'KA1', 'VA1', 'VA2', 'WR1', 'WR3', 'WR5']],
 ['Bonhomme ou Guthmann ?','Le 5 février 1765 à Merlebach, Anne Élisabeth Muller épouse Jean Gaspard Bonhomme selon Édouard Jacobs. L’arbre Schweikert donne le même mariage, le même décès le 3 novembre 1803 et un fils Nicolas aux mêmes dates, mais appelle le marié Gaspard Guthmann. Jacobs le décrit comme laboureur et manœuvre. Il recense douze enfants dans ce premier foyer. Suzanne, la dernière, aurait trois ans à la mort de sa mère le 6 janvier 1787. En mai, selon Jacobs, son père se remarie avec Anne Marie Weber. Leur fille Barbe est donc une demi-sœur de Suzanne dans cet arbre.',['BG1','BG2','BG3','BG4','BG40','KP9']],
 ['Jean Étienne Bonhomme et Anne Élisabeth Walster','Après trois publications de bans, le registre latin de Forbach réunit Jean Étienne Bonhome de Merlebach et Anne Élisabeth Walster de Großrosseln en 1725. Lui signe en allemand et elle fait une marque. Le jour 25 est lisible. Le mois est abrégé et la date du 25 septembre suit Schweikert. Il ne donne pas les parents. Le remariage en 1747 rapporté par Jacobs reste difficile à concilier avec le décès de la première épouse en 1758 chez Schweikert.',['BG42', 'BG5', 'BG6', 'BG7', 'BG8', 'BG41']],
 ['François Bonhomme et Marie Delesse','Deux relevés situent leur mariage au 13 novembre 1682 à Merlebach. François, appelé Frantz, aurait d’abord épousé Marie Noël. Les deux généalogistes lui attribuent une charge d’échevin à l’église. Édouard Jacobs le dit cultivateur et Edel Melin le dit aussi maire en 1682. Les deux s’accordent sur le décès de Marie le 12 mai 1723 et celui de François le 19 février suivant. Leurs années de naissance divergent.',['BG13','BG14','BG35','BG36','BG5']],
 ['Didier, maître verrier de Creutzwald','Les noms de Didier Bonhomme, Dietrich Gutmann et Didier Bonnum désignent, dans les généalogies consultées, le même verrier né à Creutzwald le 3 février 1620. Il aurait épousé Ève Pierre, aussi appelée Stein, vers 1644. Les deux arbres lui attribuent les fonctions de sergent, d’échevin de justice et de maire. Ils donnent le 28 juin 1706 pour sa mort à Ham-sous-Varsberg. Pour Ève, l’un indique ce même jour à Creutzwald et l’autre le 26 juin 1708. Il reste à chercher les deux sépultures.',['BG15','BG16','BG32','BG34']],
 ['Deux Anne dont le nom manque','À la onzième génération en comptant Yvette, les deux arbres nomment François Bonhomme et Anne comme parents de Didier, Georges Pierre et une autre Anne comme parents d’Ève. François et Georges seraient nés vers 1590. Edel Melin donne aussi le métier de maître verrier à François. Les noms de naissance des deux femmes restent inconnus. Leurs fiches distinctes permettent de conserver chaque filiation sans confondre les deux Anne.',['BG15','BG16','BG32','BG33','BG34','BG37']],
 ['Une auberge et la mairie à Merlebach','Dans les deux arbres, le père de Marie Delesse est Étienne, dit Steffen, aubergiste, maître échevin et maire de Merlebach, mort le 23 janvier 1690. Sa femme se prénomme Marie Anne chez Jacobs, Jeanne chez Melin. Les deux donnent Jolivaux comme nom de naissance et le 13 septembre 1694 pour son décès. Ils lui attribuent le même père, Étienne Jolivaux.',['BG14','BG17','BG18','BG21','BG36','BG38','BG39']],
 ['Symon Delesse et Alison Babillon','Les généalogies donnent ce couple pour parents de l’aubergiste. Elles situent sa naissance entre 1600 et 1615. Chez Jacobs, le mariage de ses parents est daté du 15 décembre 1619. Le décalage appelle une vérification. La naissance de Symon placée à Merlebach dès 1580 pose une autre question car Antoine Rougé situe les débuts du village vers 1590. L’historien retrouve un Jean Babillon en 1621 lors de la vente de terrains pour financer une église. Aucun lien avec Alison n’est établi.',['BG17','BG19','BG20','BG38','BG41']],
 ['Nicolas Muller et Anne Élisabeth Mohr','Les parents d’Anne Élisabeth Muller se seraient mariés à Béning-lès-Saint-Avold le 12 février 1737. Le père est donné comme journalier ou comme meunier, né en 1717 ou 1718. Le lieu de naissance de son épouse varie entre Betting et Béning. Dans un arbre, elle serait fille de Sébastien Mohr et de Barbara Büsser. Les dates proposées donneraient environ 55 ans à Barbara à la naissance de cette enfant. La filiation demande une vérification dans les registres.',['BG2','BG4','BG9','BG10','BG11','BG12','BG30','BG31']],
 ['Le moulin de Ditschwiller','Dans l’arbre Schweikert, le métier de meunier réunit trois générations. Jean Pierre Muller, né vers 1647 à Hombourg-Haut, aurait épousé Anne Catherine Kloeckner, originaire de Rosbruck. Leur fils Barthélémy aurait épousé Anne Marie Hamann le 23 janvier 1702 à Seingbouse. Le relevé rattache Barthélémy et son fils Nicolas au moulin de Ditschwiller, à Cocheren. Les décès d’Anne Marie et de Barthélémy sont situés à Béning, en 1752 et 1765.',['BG11','BG24','BG25','BG26','BG27']],
 ['Une piste commune à Willy et à Yvette','Dans la liste familiale de Willy, Pierre Hamann, laboureur et maire de Seingbouse, et Anne Catherine Becker sont les parents de Jean Pierre Hamann. Dans la piste d’Yvette, un Pierre Hammen, également laboureur et mort en 1717 à Seingbouse, et Anne Catherine Becker sont les parents d’Anne Marie. Les deux généalogies nomment Adam Becker et Marguerite Michel pour parents d’Anne Catherine. Les années de naissance divergent. Si les baptêmes confirment qu’Anne Marie et Jean Pierre sont frère et sœur, les deux branches se rejoindraient. Les fiches restent distinctes en attendant.',['E','BG25','BG28','BG29']],
 ['Johann Mathias Wahlster et Anna Margaretha Maquiné','Pour la mère de Jean Gaspard, les relevés passent de Walster à Wahlster. L’arbre Schweikert donne comme parents Johann Mathias, né vers 1670 à Schwalbach et mort le 23 avril 1730 à Großrosseln, et Anna Margaretha, née vers 1675. Son nom apparaît sous deux formes, Maquiné et Mackiné. À Forbach, le registre donne Anna Elisabetha née le 21 janvier 1707 et baptisée le 23. Le père est Mathias Walster, cultivateur, et la mère Anne Marguerite Maquine. Le couple demeure à Großrosseln. Anne Élisabeth Braun, de Forbach, est la marraine. Le prénom Johann vient du relevé.',['BG43','BG6','BG8','BG22','BG23']],
 ['Une verrerie avant le village','Merlebach a lui aussi commencé par le verre. Dans sa monographie de 1957, Joseph Rohr place à l’origine du village une verrerie en activité en 1530. Le lieu-dit Glasdell en garderait la trace. En 1590, il ne reste qu’une ferme appelée Glashutte, agrandie au début du siècle suivant, puis une chapelle en 1629. Ce récit éclaire le décor des familles de Merlebach. Il ne relie pas les Bonhomme de Creutzwald à cette première verrerie, plus ancienne qu’eux.',['RO1']]
 ]};

dossiers.fratries={
 title:'Les frères et sœurs de Lucien et de Rose',
 subtitle:'Un mariage à Freyming, un décret qui compte six enfants et les avis publiés par quatre familles, jusqu’en 2025.',
 warning:'L’acte de décès de Lucien nomme Émile Pierre Leydinger et Rose Walter. Les deux fratries proposées par Eric Thisse restent à vérifier, personne par personne.',
 ids:[6,12,13,3,7],side:'mother',research:true,letters:[24,12,20,17,21,22,23,13,2],
 paths:[
  ['Chez Émile et Rose',[[0,'Les sept enfants proposés'],[1,'Pierre Jean · 1928'],[2,'Les deux René'],[3,'Les trois noms d’épouse']]],
  ['Du côté de Rose',[[4,'Les sept Walter'],[5,'Rose et Sophie, deux mariages']]],
  ['Les générations récentes',[[6,'Irène et Gauthier Hewener'],[7,'Anne et Robert Pister'],[17,'Le portrait d’Alain'],[8,'Elfriede et Herbert Pawlak'],[19,'La famille d’Angélique'],[9,'Patrick et Kalidja']]],
  ['Vérifier la piste Mohr',[[10,'Gilbert · 1934 ou 1907 ?'],[11,'Les enfants de Jean et Marguerite'],[12,'La fiche du mineur'],[13,'Le décès du charpentier'],[18,'Mariette à Kaltenhouse'],[20,'Johann et Sophie'],[23,'Charles Jacques et Emma'],[24,'Louis et Émilie'],[25,'Les petits-fils de René'],[26,'Deux naissances à vérifier'],[21,'Erich et Emma'],[22,'La famille de Jean à Stiring'],[14,'Les archives militaires'],[15,'Les quatre décès'],[16,'Alfred Walter']]]
 ],
 sections:[
 ['Six enfants en 1938, sept dans l’arbre','Dans le Journal officiel de 1938, Rose Walter, épouse d’Émile Leydinger à Merlebach, reçoit la médaille de bronze de la Famille française pour six enfants. L’arbre d’Eric Thisse réunit Irène, Pierre, René, Lucien et trois femmes nées Leydinger, connues sous les noms de Carreau, Pawlak et Pister. Une naissance plus tardive pourrait expliquer le septième enfant. Le décret ne donne aucun prénom.',['JO3','JO4','MH10','L9']],
 ['Pierre Jean Leydinger, le 1ᵉʳ novembre 1928','Soixante et onze jours après le mariage d’Émile et Rose, la table de Freyming inscrit Pierre Jean Leydinger au n° 248. À la recherche d’un fils de Rose Walter, l’index français sur MyHeritage fait ressortir un Pierre Jean né en 1928. L’arbre Thisse cite un Pierre, sans date. À Freyming, un Pierre Jean Leydinger épouse Marie Rose Moser le 4 novembre 1949, acte n° 104. Si le marié est bien le nouveau-né de 1928, il venait d’avoir 21 ans depuis trois jours. Ces deux actes permettraient de vérifier ses parents.',['LY1','LY2','LY49','MH14','MH4','MH10','LY15','LY16']],
 ['Qui retrouve Lucien à sa sortie de la mine ?','Le journal montre un frère mineur de Lucien en avril 1962, sans le prénommer. En plus de Pierre, l’arbre donne un frère appelé René. À Merlebach, Émile René Leydinger figure au 16 décembre 1931, n° 242. Il meurt à L’Hôpital le 9 août 1982. À Freyming, René Louis Leydinger apparaît le 5 juillet 1937. Il meurt à Forbach le 16 février 2017, acte n° 98. Un relevé Filae ressort en indiquant pour parents Louis Leydinger et Émilie Kaczmarek, mariés à Freyming le 30 octobre 1936. René Louis appartient donc vraisemblablement à un autre foyer. L’avis de Guenviller donne le 17 février pour son décès, un jour après la date de l’Insee. En 2014, un René Leydinger était le correspondant du Républicain Lorrain à Guenviller. Le prénom usuel d’Émile René reste à vérifier.',['R1','MH10','LY7','LY50','LY8','LY62','LY63','FI6','FI7','LY64','LY14','LY65','LY74'],[9]],
 ['Carreau, Pawlak et Pister','Les prénoms de ces trois femmes sont privés dans l’arbre. Les avis de leurs époux donnent deux correspondances possibles, Elfriede Leydinger et Anne Leydinger. Pour Carreau, le prénom manque toujours. On ne peut pas attribuer à cette sœur une naissance d’après le seul calendrier. Les inscriptions de René Louis à Freyming le 5 juillet 1937 et d’Hildegarde à Merlebach le 27 octobre suivant ne sont séparées que de 114 jours.',['MH10','LY6','LY51','LY3','LY50']],
 ['Rose et les six autres Walter','Dans l’arbre Thisse, les notices d’Hélène, Jean, Emma, Alfred, Anne et Sophie Walter désignent Rose Leydinger née Walter comme sœur. Celle de Rose renvoie à Sophie et à cinq autres frères et sœurs. Les parents apparaissent sous les noms Walter et Bruder, sans prénoms visibles. Ces sept notices ont le même auteur. Pour tester cette piste, on peut comparer les noms des parents dans les mariages des enfants.',['MH11','MH4','MH5']],
 ['Deux mariages à quatre ans d’intervalle','Le 22 août 1928 à Freyming, le mariage n° 50 réunit Rose Walter et Émile Pierre Leydinger. Le 2 juillet 1932 à Merlebach, le mariage n° 33 réunit Sophie Walter et Louis Rinner. Une Sophie Walter inscrite à Merlebach le 19 avril 1913, n° 54, aurait alors dix-neuf ans. Pour le mariage, le jour est surchargé à la lettre W et se lit plus facilement à la lettre R. La recherche par Georges et Anne fait ressortir les deux unions. Si le même couple est nommé dans les deux actes, on pourra remonter avec les lieux de naissance, les domiciles et les éventuelles mentions de décès.',['LY1','LY2','LY42','LY43','LY66','MH11','FI17']],
 ['Quatre générations autour d’Irène','Irène Hewener née Leydinger meurt en 2015, le 16 février comme son époux Gauthier, mort trente et un ans plus tôt. L’avis nomme leur entourage à trois générations. Pour Irène, il cite sa fille Évelyne Hewener et son gendre André Thisse, puis Eric et Hélène, Régis et Magalie à la ligne des petits-enfants, et enfin Noémie, son arrière-petite-fille. La rédaction ne précise ni les couples de parents à chaque génération, ni le nom de famille de Noémie. Le registre des entreprises réunit Évelyne, née Hewener, et André comme cogérants de la SCI ATE. Le mois et l’année de naissance d’Évelyne concordent avec la ligne Évelyne Jacqueline Anne Hewener dans la table de Freyming, acte n° 7 de 1949.',['LY75','LY76','LY46','LY41','LY45','LY39','LY40','FI1']],
 ['Anne Rose Leydinger et Robert Pister','Anne est inscrite le 15 avril 1933 à Merlebach, n° 79. L’index des décès et l’avis de 2025 la retrouvent sous les prénoms Anne Rose et le nom d’épouse Pister. Robert Joseph Pister, né le 25 juin 1929 à Freyming, est mort à Stiring-Wendel le 16 avril 2017. Le fils que son avis évoque sans le nommer est Alain Robert Pister, né à Metz le 8 mars 1958, mort à Spicheren le 4 janvier 2016. L’avis d’Alain nomme ses parents Robert et Anne, son épouse Claudine Wolf et ses enfants Sandra et Yannick. Sandra Pister, accompagnée de Marc, et Yannick Pister figurent à la génération des petits-enfants. Anne est morte à Forbach le 16 février 2025. Son acte n° 101 permettrait de vérifier si elle est la sœur de Lucien.',['LY3','LY8','LY9','LY51','LY59','LY60','MH10','PI1','PI2']],
 ['Elfriede Leydinger et Herbert Pawlak','Herbert Pierre Pawlak naît à Merlebach le 18 octobre 1941 et meurt à Saint-Avold le 29 janvier 2023. Son avis cite Elfriede, née Leydinger, ses fils Fabrice et Hervé, sa belle-fille Angélique et ses petits-enfants Lukas et Amélie. En octobre 2025, la paroisse de Hochwald associe Herbert à un autre petit-fils, Jérôme. Leurs deux noms côtoient Leydinger et Walter sur la stèle. À Merlebach, le 15 février 1944, une Elfriede Leydinger est inscrite au n° 39. Si c’est bien l’épouse d’Herbert et la sœur de Lucien, cette naissance serait postérieure au décompte de 1938.',['LY11','LY10','LY6','LY33','T1','T2','LY17','MH10','JO3']],
 ['De Cocheren à Fos-sur-Mer','Patrick Jean Pierre Leydinger est né le 2 mai 1959. À sa mort le 26 novembre 2019 à Fos-sur-Mer, l’avis nomme Kalidja, son épouse, et désigne ses parents comme Monsieur et Madame Lucien Leydinger. Il cite aussi un frère, des sœurs et les enfants des neveux et nièces. La famille annonce une messe le 7 décembre à 18 heures à Belle-Roche. La piste d’un frère de Chantal est solide. Le prénom de la mère reste à contrôler dans l’acte de décès n° 113.',['LY4','LY5','LY61','L1','L9']],
 ['Quel âge avait Gilbert Leydinger ?','L’arbre Thisse présente Gilbert Charles Émile, né vers 1907, comme le père d’Irène. À Creutzwald, son nom complet figure dans la table des décès au 23 mars 1935, n° 18, dix-sept mois avant la naissance de Lucien. À Merlebach, un Gilbert Leydinger figure le 26 août 1934 au n° 129. Un enfant de cet âge aurait eu près de sept mois en mars 1935. L’acte de décès doit permettre de choisir entre un adulte, ce nourrisson ou un autre homonyme. Le père de Lucien s’appelle Émile Pierre.',['MH6','MH12','LY44','LY3','L9','LY1']],
 ['Les enfants de Jean Leydinger et de Marguerite Mohr','L’arbre de Mickael Vogt réunit Jean, Charles Jacques, François Adam, Anne, Louis et Erick, avec un septième nom masqué. Plusieurs prénoms se retrouvent en allemand dans les tables de Sainte-Marie-aux-Chênes et de Roncourt. Le relevé de Bouly78 donne François Adam comme fils de Jean et de Marguerite Mohr et situe son mariage avec Mathilde Bossenmeyer le 25 septembre 1931 à Oberdorf-Spachbach, dans le Bas-Rhin. La recherche par couple dans les mariages de 1928 donne un indice supplémentaire en faveur du rattachement d’Émile Pierre à cette famille.',['MH12','LY20','LY21','LY22','LY23','LY25','LY55','LY56','LY58','FI18','FI19','LY73']],
 ['Jean, mineur aux yeux bleus','La fiche militaire n° 538 de la classe 1899 donne Jean Leidinger, né le 6 juin 1879 à Stiring-Wendel, mineur domicilié à Sainte-Marie-aux-Chênes. Il mesure 1,67 m, a les cheveux blonds et les yeux bleus. Ses parents sont Pierre et Marguerite Schmidt. La date de naissance et le domicile relient la fiche au Johann qui épouse Margareta Mohr en 1904. Le registre de naissance et la fiche militaire écrivent Leidinger avec un i, le marié signe avec un y.',['LY52','LY26','LY23','LY24','LY56']],
 ['Un décès déclaré par Margaretha Schmitt','Jean n’a pas encore trois ans lorsque son père Peter Leidinger, charpentier né à Falck, meurt à son domicile de Stiring-Wendel. Sa femme Margaretha née Schmitt déclare qu’il est mort à cinq heures et demie du matin le 6 avril 1882. L’acte n° 33 donne les parents du défunt, Peter Leidinger et Margaretha Gaudron. La table confirme le mois d’avril. Le relevé de Bouly78 situe ce décès un mois trop tôt, le 6 mars.',['LY53','LY54','LY57','LY26','LY27','LY29']],
 ['Erick Leydinger, incorporé de force','Le plus jeune fils connu de Jean Leydinger et Marguerite Mohr naît le 13 juin 1915 à Sainte-Marie-aux-Chênes. L’Alsace et la Moselle sont annexées de fait en 1940. Erick est incorporé dans l’armée allemande et meurt le 8 décembre 1944 aux environs d’Aix-la-Chapelle. Il est reconnu mort pour la France et son décès est transcrit à Puttelange-aux-Lacs. L’arbre de Chantal Bausmayer et une liste établie d’après le Service historique de la Défense donnent les mêmes éléments. Si Émile Pierre était le fils de Jean et Marguerite, Erick serait un oncle de Lucien. Ce lien n’est pas démontré. Le Service historique de la Défense conserve sous le prénom Erich un dossier individuel coté AC 21 P 226629. L’inventaire est en ligne. Le dossier reste à consulter.',['LY84','CB3','AE1','CB1']],
 ['Que sont devenus les enfants de Jean et Marguerite ?','Le fichier des décès de l’Insee confirme quatre personnes de l’arbre Bausmayer. Charles Jacques, né le 6 décembre 1906 à Sainte-Marie-aux-Chênes, meurt à Creutzwald le jour de ses 93 ans, acte n° 155. François Adam, né le 24 août 1908 à Roncourt, meurt à Haguenau le 9 février 1994, n° 94. Anne, née le 23 mars 1910, meurt à Saint-Avold le 20 septembre 2003, n° 316. Louis, né le 28 octobre 1911, meurt à Freyming-Merlebach le 4 mai 1989, n° 142. Charles Jacques et Louis portent les noms des mariés de Merlebach en 1931 et de Freyming en 1936. Émile Pierre n’apparaît ni dans cet arbre ni dans le fichier, qui commence en 1970. Il faut aussi envisager un décès antérieur à 1970 ou une autre graphie du nom.',['CB1','CB2','MID1','LY13','LY14']],
 ['Alfred Walter, un frère possible de Rose','L’arbre Thisse cite un Alfred parmi les frères de Rose Walter, sans date. L’Insee connaît un Alfred Georges Walter né le 26 mai 1921 à Merlebach et mort le 7 décembre 2008 à Freyming-Merlebach, acte n° 361. Le prénom et la commune concordent, mais Walter est un nom courant dans le bassin houiller. Une copie intégrale de son décès donnerait les noms de ses parents. Une mère née Bruder rendrait la piste solide. Rose n’apparaît pas dans ce fichier sous son nom de naissance.',['MH11','MID1','LY66']],
 ['Alain Pister, vingt-sept ans au conseil municipal','À droite de la deuxième page de son bulletin, la commune de Spicheren a placé un portrait d’Alain Pister. Élu pour la première fois en 1989, il siège au conseil jusqu’à sa mort en janvier 2016. En 2008, il est élu dès le premier tour avec 215 voix dans sa section. Pendant six ans, la commune lui confie les travaux. Son nom figure en cinquième position sur la liste Spicheren ensemble en 2014. Les deux avis du 7 janvier 2016, l’un de ses proches, l’autre de la municipalité, racontent les deux côtés de sa vie.',['PI3','PI1','PI2','PI4','PI5','LY51']],
 ["Les premières années de Mariette", "Née à Kaltenhouse le 8 octobre 1929, Mariette Leydinger y vit jusqu’à trois ans avant de partir en Lorraine avec ses parents. À Freyming, les tables du 28 avril 1950 donnent le même acte n° 33 pour Mariette et Alexandre Kaleta. Le journal de 2019 publie son portrait à 90 ans. Elle meurt à Haguenau le 27 mars 2026. La recherche par François Adam Leydinger et Mathilde Bossenmeyer retrouve une Mariette née en 1929 dans le Bas-Rhin. Si la filiation se vérifie, il faudra expliquer sa naissance deux ans avant le mariage des parents proposés. On ne la rattache pas à la fratrie de Lucien.", ["LY77", "LY78", "LY79", "LY80", "LY81", "LY82", "LY83", "LY55", "LY8"]],
 ["Angélique et Hervé, des deux côtés de la famille", "L’avis d’Herbert Pawlak nomme son fils Hervé et sa belle-fille Angélique. Ceux de Robert Ajdnik en 2018 et de Sylviane Olczak en 2020 citent Angélique Pawlak née Ajdnik et son époux Hervé. Robert est né à Merlebach en 1937, Sylviane à Blaye-les-Mines dans le Tarn en 1941. Le nom de cette dernière est écrit Olszak en 2018. L’avis de 2020 et le fichier des décès donnent Olczak. On retrouve les prénoms Amélie et Lukas dans l’entourage des deux familles. Les avis ne suffisent pas à établir leur filiation individuelle.", ["LY6", "PA1", "PA2", "PA3", "PA4"]],
 ["Une épouse dans la marge", "Le 10 août 1904, le mineur Johann Leydinger déclare un fils né la veille, prénommé comme lui. Au bord de la page, une autre main a inscrit le mariage de ce garçon à Schœneck, le 26 septembre 1927. La mariée s’appelle Sophie Porta. Née le 16 novembre 1904 à Morsbach, Sophie meurt le 8 février 1976. Son décès est le n° 59 de Freyming-Merlebach.", ["LY25", "MV7", "MV13", "SPT1"]],
 ["Erich et Emma à Puttelange", "Le mariage d’Erich Leydinger et d’Emma Ritchen est signalé le 29 juin 1942 à Puttelange. Le relevé renvoie à la vue 464 de la table décennale. Deux ans plus tard, Erich meurt près d’Aix-la-Chapelle. Selon le même arbre, Emma se remarie en 1951 et meurt en 1953 à Sarreguemines. Elle a tout juste 30 ans.", ["MV12", "MV14", "MV15", "MV16", "LY84", "AE1"]],
 ["Marie, Jacques et Jean à Stiring", "Entre le mariage de Pierre et Marguerite en 1874 et le décès du charpentier en 1882, les relevés citent trois enfants. Marie serait née le 3 octobre 1874 et Jacques le 5 novembre 1876. Le 6 juin 1879 vient Johann, que les actes français appelleront Jean. Une seconde union de sa mère Marguerite avec Jean Hoffmann est signalée à Stiring en janvier 1886. Le mariage de Johann en 1904 situe sa mère à Moyeuvre-Grande, où l’arbre place aussi la mort de Jacques en 1963.", ["LY27", "LY26", "LY53", "LY23", "MV20", "MV21", "MV22", "MV23"]],
 ["Emma Houllé et Charles Jacques à Creutzwald", "Le 10 avril 1931, à Merlebach, le numéro 23 apparaît à deux endroits dans la table des mariages. On lit Emma Houllé à la lettre H et Charles Jacques Leydinger à la lettre L. Deux recherches en inversant les conjoints retrouvent le couple. Leurs noms se côtoient encore à Creutzwald, dans deux registres consécutifs. Charles Jacques meurt le 6 décembre 1999, le jour de ses 93 ans. Une Emma Houllé, née à Stiring-Wendel le 20 juillet 1908, y meurt le 16 mars suivant.", ["LY13", "LY71", "FI12", "FI13", "LY8", "EG1"]],
 ["Deux 28 octobre, à un an d’intervalle", "Louis Leydinger est né le 28 octobre 1911 à Sainte-Marie-aux-Chênes. Une Émilie Kaczmarek est née le 28 octobre 1912 à Brambauer, en Allemagne. Deux jours après ce double anniversaire, le 30 octobre 1936, Louis Leydinger et Émilie Kaczmarek s’épousent à Freyming. La table donne le n° 47. Les décès à Freyming-Merlebach, en 1989 pour Louis et en 1998 pour Émilie, concordent avec ce rapprochement. Le texte du mariage permettrait de vérifier les lieux de naissance. C’est en cherchant ces deux parents ensemble que l’on retrouve René Louis dans les relevés associatifs.", ["LY20", "LY8", "MID1", "EG2", "EG3", "LY14", "LY64", "FI6", "FI7", "LY50"]],
 ["La famille de René à Guenviller", "En 2014, les lecteurs du Républicain Lorrain pouvaient faire passer une nouvelle de Guenviller par un correspondant du village, René Leydinger. Trois ans plus tard, l’avis publié pour un René du même village annonce des obsèques à l’église le lundi 20 février. Anne Marie Marchais est sa compagne. Sa fille Martine figure avec Denis sous le nom de Pennequin. Suivent trois petits-fils, Guillaume, Xavier et Arnaud. L’avis les relie à leur grand-père sans préciser de qui ils sont les fils. Le lieu de décès, Forbach, et l’âge, 79 ans, correspondent à René Louis. L’Insee date le décès du 16 février et la famille du 17.", ["LY65", "LY74", "LY62", "LY50"]],
 ["De Schœneck à Kaltenhouse, deux naissances à vérifier", "À Schœneck, où Jean Leydinger et Sophie Porta se marient en 1927, Marie Hélène Jeanette Leydinger naît le jour de l’an 1931. Plus tard, Étienne Alexandre Jean Kaleta naît le 18 septembre 1950 à Freyming-Merlebach, quelques mois après les noces d’Alexandre Kaleta et de Mariette Leydinger à Freyming. Comme Alexandre, Étienne meurt à Kaltenhouse. L’avis de Mariette réunit les familles Kaleta et Scheidt sur quatre générations, sans nommer ses enfants. Pour retrouver les parents de Marie Hélène et d’Étienne, deux actes de décès peuvent aider, le n° 276 du 19 août 2001 à Saint-Avold et le n° 11 de 2002 à Kaltenhouse.", ["LY25", "MV13", "EG5", "EG6", "LY8", "LY80", "LY81", "LY78", "KAL2", "LY79"]]
 ]};

dossiers.siersthal={
 title:'Les Kupper, les Metz et les familles du pays de Bitche',
 subtitle:'Un orphelin qui ignore le nom de ses grands-parents, deux Gaspard Kupper, trois Suzanne et un moulin à Seingbouse.',
 warning:'La filiation d’Yvette avec Guillaume Breyer et Marie Kupper reste à confirmer. Les actes permettent de remonter plusieurs branches de Marie. Plus loin, les pistes des arbres publiés sont signalées à chaque étape.',
 side:'father',research:true,letters:[8,19],ids:[712,713,714,715,1428,1429,1426,1427,11386,1444,1445,1446,1447,1452,1453,1448,1449,1450,1451,1454,1455,360,361,362,363,720,721,722,723,724,725,726,727,1432,1433,1434,1435,2864,2865,2866,716,717,718,719,44, 45, 90, 91, 182, 183, 88, 89, 176, 177, 178, 179, 180, 181, 352, 353, 354, 355, 356, 357, 358, 359, 364, 365, 704, 705, 706, 707, 708, 709, 710, 711, 1412, 1413, 1414, 1415, 1416, 1417, 1418, 1419, 1420, 1421, 1422, 1423, 2832, 2833, 2834, 2835, 2836, 2837, 2838, 2839, 2840, 2841, 2842, 2843, 2844, 2845, 2846, 2847, 5668, 5670, 5672, 5673, 5676, 5677, 5678, 5679, 5692, 5693, 5694, 5695, 11352, 11353, 11354, 11355, 22704, 22705, 22706, 22707, 22708, 22710],
 paths:[
 ['À partir de Marie Kupper',[[0,'Trois générations à Merlebach'],[1,'Les parents d’André'],[2,'Les deux Gaspard'],[21,'Une mère et sa fille'],[22,'Les parents de Catherine Rimlinger'],[3,'Les parents de Catherine Metz'],[20,'Lambach et Siersthal']]],
 ['Du pays de Bitche à l’Alsace',[[23,'Siersthal · 1835'],[24,'Heimsbrunn · 1702'],[25,'Lucerne · 1692']]],
 ['De Suzanne à sa grand-mère',[[4,'Les Vax de Großrosseln'],[5,'La naissance de Suzanne Wirig'],[6,'Le moulin de Seingbouse'],[7,'Matthias et Anne Marie'],[8,'Le père de la servante']]],
 ['Sur les deux rives de la Rosselle',[[31,'Le mariage Wachs et Lore'],[32,'Le vacher de Saint-Jean'],[33,'Quatre grands-parents'],[34,'Les Lohre et les Piette'],[35,'Deux Michel'],[36,'Les autres enfants'],[37,'Deux paires de jumeaux'],[38,'Les Loré'],[39,'Farébersviller']]],
 ['Les Metz et les Wecker',[[41,'De Lambach à Rohrbach'],[51,'Madeleine à Oberbronn'],[42,'Anne Élisabeth'],[43,'Jean Frédéric'],[44,'Deux branches Wecker'],[45,'Les Rohr et Lihnen']]],
 ['Autour de la frontière',[[46,'Les Piette'],[47,'La famille de Spiesen'],[48,'Forbach en 1698']]],
 ['La famille de Gaspard Kupper',[[2,'Génération 6 depuis Yvette'],[9,'7 · Les parents du tailleur de pierres'],[10,'8 et 9 · Les bergers et leurs familles']]],
 ['La famille de Cécile Huth',[[11,'7 · À Volmunster'],[12,'8 · Les Huth et Houlard'],[13,'9 et 10 · Un soldat et un cloutier'],[14,'Les Persem de Volmunster'],[40,'Agnès Wecker'],[49,'Les deux belles-mères'],[50,'Le moulin de Hottviller'],[15,'La piste suisse en suspens']]],
 ['Les Meyer, une piste jusqu’à la treizième génération',[[16,'9 et 10 · D’Eschviller à Epping'],[17,'11 · Georges Meyer et Catherine Brücker'],[26,'Six baptêmes'],[28,'Le mariage d’Apolline'],[27,'Deux deuils'],[29,'Nicolas, maçon'],[30,'Le testament'],[18,'12 · Les familles de Hanviller'],[19,'13 · Deux meuniers à rechercher']]]
 ],
 sections:[
 ['Le mariage d’André et de Suzanne','Pour Marie Kupper, fille du mineur Nicolas, le mariage de ses parents en 1894 donne les noms de ses grands-parents paternels. À Merlebach, le 12 mai 1859 à huit heures, l’acte n° 36 réunit André Kupper, terrassier de 25 ans domicilié à Siersthal, et Suzanne Vachs, journalière de 18 ans. La mère de Suzanne est présente. Toutes deux déclarent ne savoir signer. Parmi les témoins, trois cloutiers de Merlebach, Jean Nicolas Bonhomme, Jacques Delesse et Mathias Koch, côtoient un mineur venu de Großrosseln en Prusse.',['BR12','BR14','KA1','KA2']],
 ['André et les grands-parents inconnus','Le 6 janvier 1834 à huit heures, Gaspard Kupper déclare à Siersthal que Catherine Metz, son épouse, a mis au monde André la veille à onze heures du soir. Catherine meurt en juin 1837 quand André a trois ans. Le 19 janvier 1841, deux semaines après son septième anniversaire, il perd son père. Le jour de son mariage, il déclare sous serment ignorer l’identité de ses grands-parents. C’est en retrouvant le mariage de ses propres parents que l’on peut aujourd’hui les nommer.',['KA3','KA4','KA5','KA1','KA7']],
 ['Deux Gaspard à Ormersviller','À Siersthal, le 25 avril 1831 à quatorze heures, le journalier Gaspard Kupper épouse Catherine Metz. Tous deux déclarent ne pas savoir signer. Né le 17 nivôse an XI, soit le 7 janvier 1803, Gaspard est fils d’un autre Gaspard, tailleur de pierres, et de Cécile Houth. Son père meurt à Ormersviller le 16 thermidor an XI, soit le 4 août 1803, quand l’enfant a moins de sept mois. Sa mère y meurt le 26 novembre 1828. Ces dates concordent avec celles de Jean Gaspard Kupper et de Marie Cécile Huth dans l’arbre d’Hubert Betting.',['OR1','OR2','OR3','OR4','KA7','KA8','KA6','HB176','HB177']],
 ['Catherine Metz, née deux jours avant la déclaration','Le registre de Siersthal commence l’acte le 23 pluviôse an XII. Il indique que Catherine est née le 21 à onze heures du soir, le 11 février 1804. Son père Martin Metz est laboureur, sa mère s’appelle Catherine Rimlinger. Martin meurt le 5 mars 1825. Sa veuve donne son consentement au mariage de sa fille en 1831. Six ans plus tard, le cousin germain André Metz, cultivateur, déclare que Catherine est morte le 29 juin 1837 à onze heures du soir. Gaspard se remarie le 8 janvier 1838.',['KM1','KM2','KA7','KA5','KA6']],
 ['Georges, Anne Marie et leur fils Nicolas','Le 2 mars 1840 à Merlebach, Nicolas, journalier né le 1ᵉʳ avril 1816 à Großrosseln, épouse Suzanne Wirig. L’acte écrit le nom du marié Vax. Le relevé de Merlebach emploie Vachs. Ses parents, Georges, journalier, et Anne Marie, sont venus de Großrosseln pour consentir à son mariage. Leurs marques figurent au bas de l’acte. La comparaison avec l’index de Gersweiler suggère de lire Lohre ou Lhore pour la mère. Les âges qu’on lui donne à Merlebach la feraient naître plusieurs années avant 1787, l’année des relevés sarrois.',['WX1','WX9','WX13','VA7','VA1','VA2','KP6','KA1']],
 ['Le 18 mars à Seingbouse','L’arbre d’Édouard Jacobs donne le 18 septembre 1811. Au début de l’année, bien avant cette date, le registre rapporte la naissance de Suzanne Wirig le 18 mars vers midi. Son père Balthazar, charpentier, la présente le même jour. Il signe l’acte avec l’instituteur et le cabaretier. Le mariage de Suzanne en 1840 confirme le mois de mars. À son tour, elle donne son prénom à sa fille née le 8 janvier 1841.',['WR1','WR2','VA2','VA3','KA1','KP7']],
 ['Les deux employés du moulin','Le 16 pluviôse an XIII, le 5 février 1805, Balthasar Wirig et Suzanne Bonhomme se marient à Seingbouse. Le moulin où ils travaillent se trouve à environ un quart de lieue du village. Lui est meunier, elle est servante. Deux cousins du marié et deux amis de la mariée témoignent. Balthasar signe et Suzanne trace une croix. Neuf ans jour pour jour après leurs noces, Balthasar, à nouveau charpentier, meurt au moulin vers dix heures du soir. Leur fille Suzanne a deux ans.',['WR3','WR4','WR1','WR6','WR5']],
 ['Un métier de père en fils','Le 13 germinal an VIII, à quatre heures de l’après-midi, Balthasar Wirig, charpentier de vingt ans, se présente avec le voisin Joseph Caqué à Freyming. Son père Matthias est mort la veille, le 2 avril 1800, à une heure du matin. Le registre lui donne 76 ans et nomme son épouse Anne Marie Weber. La table sur la page de droite écrit Virig et donne le même métier de charpentier. La date de cet acte diffère de celle reprise cinq ans plus tard au mariage de Balthasar.',['WR7','WR3','WR5']],
 ['Le décès de Gaspard Bonhom','À Merlebach, Gaspard Bonhom meurt à quatre heures du matin le 11 brumaire an XII, le 3 novembre 1803. Ce cultivateur est dit âgé de 55 ans. Son fils Jean Étienne fait sa marque et son ami Antoine Philippe signe. La femme nommée au décès est Anne Marie Weber. Dans le mariage de Suzanne, sa mère est Anne Élisabeth Miller, morte en janvier 1787. La seconde union proposée dans les relevés aide à comprendre ces deux noms. Le 4 janvier du mariage de Suzanne et le 6 janvier de l’arbre Jacobs restent à départager.',['WR8','WR3','WR4','BG1','BG2','BG40']],
 ['Obergailbach ou Niedergailbach ?','Le décès de 1803 nomme Jean comme père et laisse le nom de la mère en blanc. Gaspard a cinquante ans selon la déclaration. Le lieu de naissance semble se lire Obergailbach. Chez Hubert Betting, le tailleur de pierres est appelé Jean Gaspard Kupper et qualifié de maçon. Il serait né à Niedergailbach le 13 octobre 1756. Ses parents, Jean Kupper et Madeleine Segetzer, se seraient mariés à Siersthal le 24 août 1751. Jean, porcher né à Eppenbrunn, serait mort en mars 1772 à Eschviller. Madeleine aurait survécu à son mari vingt-cinq ans. Il faut vérifier dans les registres la filiation du marié de 1751.',['OR2','KA7','HB176','HB352','HB353']],
 ['Les bergers d’Eppenbrunn et d’Enchenberg','Le relevé Betting, qui renvoie à Guillaume Leichtnam, remonte du porcher Jean Kupper à Jean Adam Kupper, porcher et berger mort à Eppenbrunn en 1766, et à Marie Barbe Kemper. Du côté de Madeleine, Jean Georges Segetzer, berger, et Marie Barbe Fierling se seraient mariés à Bitche le 28 novembre 1724. Les deux couples précédents seraient Jean Jacques Segetzer et Barbe Muller, puis Léonard Fierling et Barbe Barth, ces derniers du Bas-Rhin.',['HB352','HB353','HB704','HB705','HB706','HB707','HB1412','HB1413','HB1414','HB1415']],
 ['Cécile Houth ou Huth','Née à Ormersviller le 29 novembre 1767, Marie Cécile Huth porte les prénoms de sa marraine, une jeune fille d’Epping. Le lendemain, son père Jean Georges Huth, laboureur, et son parrain Jean Klein signent le registre. Sa marraine fait une croix. Cécile a six ans lorsque sa mère Anne Élisabeth Persem meurt, selon le relevé de janvier 1774. Au mariage de son fils en 1831, le nom apparaît sous la forme Houth. Son décès lui donne 62 ans. Le baptême montre qu’elle allait en avoir 61 trois jours plus tard.',['VH2','OR4','KA7','KA6','HB177','HB354','HB355']],
 ['Deux décès à vingt-trois jours d’intervalle','Au mariage de Jean Georges Huth et Anne Élisabeth Persem, les époux ont tous deux 23 ans et ont déjà perdu leurs quatre parents. Le prêtre inscrit les fiançailles le 8 novembre 1763 puis écrit « le même jour huit octobre ». Les bans des 16, 23 et 30 octobre font retenir le 8 novembre. Michel Huth, oncle et tuteur du marié, et Nicolas Huth, son frère tailleur à Volmunster, sont présents. Le père de Jean Georges, Nicolas Huth, était laboureur à Epping. Le 8 mars 1734, à Volmunster, il épouse Marie Madeleine, dont le nom varie de Huller au mariage à Hular au baptême de Jean Georges le 5 juillet 1740. Le mariage cite les quatre parents d’Epping, Jean Michel Huth et Marie Catherine Leibham, Nicolas Hullard et Marie Élisabeth Meyer. Le relevé donne ensuite deux dates rapprochées pour leurs décès, le 10 mars 1762 pour elle et le 2 avril pour lui. Les deux familles auraient vécu à Epping. Les causes des décès sont inconnues.',['VH1','VH3','VH5','HB354','HB708','HB709']],
 ['Le soldat de Bitche et le cloutier','Jean Michel Huth et Marie Catherine Leibham se marient à Volmunster le 23 novembre 1706. Le prêtre nomme les pères, Georges Huth, déjà mort, et Jean Nicolas Leibham. Les mères sont appelées Catherine et Anne Marie. Le 22 mai 1710, on retrouve le couple au baptême de Nicolas, n° 646. Pour le marié, le relevé remonte à Georges Huth, soldat à la forteresse de Bitche, et Catherine Schneider. Pour la mariée, il propose Jean Nicolas Leibham, cloutier, et Anne Marie Schwartz. Deux autres prénoms apparaissent à la génération au-dessus, Gaspard Leibham et Jean Georges Schwartz. Les noms de leurs épouses manquent.',['VH10','VH7','HB1416','HB1417','HB2832','HB2833','HB2834','HB2835','HB5668','HB5670']],
 ['Jacques Persem, Botzung ou Berson ?','À ses noces, Anne Élisabeth est accompagnée de deux oncles, Jean Schwartz, maçon, et Pierre Wendel, laboureur. L’acte donne pour parents Nicolas Persem, laboureur, et Odile Klein. Le baptême du 3 mai 1740 précise le prénom de sa mère, Anne Odile. Au mariage du 12 février 1737, Nicolas est fils de Jacques Persem et Catherine Thomas, Odile est fille de Jean Pierre Klein et Agnès Wecker. Hubert Betting donne aussi à Nicolas le métier de cordonnier. Le mariage du 8 novembre 1706 désigne Jacques, de Wittersheim, fils de feu Henri et d’Anne. Son nom se lit Bersom ou Berson. Le père de Catherine se nomme Jean Georges Thomas, sa mère Madeleine Sigel. Le baptême de leur fils Nicolas suit celui de Nicolas Huth. La lecture du latin donne probablement le 9 juin 1710. Le 19 juin proposé par Betting semble inclure dans le jour un mot qui termine l’année.',['VH7','VH11','VH1','VH4','VH6','HB355','HB710','HB711','HB1420','HB1421','BK1']],
 ['Pourquoi la piste suisse reste séparée','Le mariage de 1706 dit le père de Jacques décédé. Or le fondeur Henri Botzung auquel certains arbres le rattachent serait mort en 1712. Deux notices Heinrich donnent le même jour de décès, le 27 mars 1721, à deux femmes dont les maris sont appelés Henri Persem et Henry Botzung. L’une des pistes remonte à Jonas Heinrich et Élisabeth Staub, mariés en 1637, puis à Urs Staub et Élisabeth Gerber en 1604. Le lieu du mariage de 1637 varie selon les relevés. Le lien avec les familles du canton de Berne n’est pas établi.',['VH11','BK1','BK2','BK3','BK4','BK5','HB2841','HB5675','HB5682','HB5683','HB11366','HB11367']],
 ['Marie Madeleine Houlard et la branche Meyer','Deux Marie Madeleine se suivent dans le registre. Celle du 10 mai 1714 est fille de Thomas et Marguerite. La nôtre est baptisée le 17 mai, n° 831. Elle est fille de Nicolas Hullard et de Marie Élisabeth Meyer. Un an jour pour jour avant ce baptême, le couple se marie à Volmunster. L’acte n° 1154 donne le 17 mai 1713, ce qui corrige le millésime de 1712 chez Betting. Le marié est fils de Jean et de Marie. La mariée est fille de feu Jean Adam et d’une autre Marie. La signature Joannes Hullard figure au bas de l’acte. La sépulture d’Élisabeth Mayer le 23 décembre 1737 à Volmunster la dit âgée de 50 ans et nomme son mari Nicolas Hullar. Son baptême, le dernier du cahier d’Eschviller, figure au 25 novembre 1688. Le parrain se nomme Antoine Mayer. Le nom de la mère ne va pas au-delà du prénom Marie. Les patronymes Berton et Mist restent à vérifier.',['VH16','VH14','VH12','VH8','VH9','VH13','HB709','HB1418','HB1419','HB2836','HB2837','HB2838','HB2839']],
 ['Le mariage de Bitche en 1660','Le 27 octobre 1660, le prêtre de Bitche marie Georges Meyer, d’Eschviller, à Catherine Brücker, de Hanviller. Il donne le prénom du père de Catherine, Nicolas. Il ne dit rien des parents de Georges. Deux généalogies font de ces époux les parents de Jean Adam Meyer et proposent pour son épouse Marie Mist, fille du laboureur Claude Mist et de Marie Kirchner ou Kirschner. Le mariage de 1660 laisse ces filiations ouvertes.',['BT1','GWBT1','GWBT2','GWBT3','HB2838','HB2839','HB5676','HB5677','HB5678','HB5679']],
 ['Un tailleur d’habits et un maçon','Le père de Georges serait Nicolas Frédéric Meyer, tailleur d’habits, marié à Appoline Stich à Volmunster le 27 novembre 1637. Le père de Catherine est Nicolas Brücker. La mention de son métier de maçon se lit dans le registre de 1676. Les relevés proposent Marguerite Lespingier pour épouse et situent sa famille au Tyrol. La mort du beau-père présumé de Nicolas, placée au même jour que celle du maçon, demande une autre preuve.',['BT1','BT8','DBT1','HB5676','HB5677','HB11352','HB11353','HB11354','HB11355','HB22710']],
 ['Deux meuniers au début du XVIIᵉ siècle','En comptant Yvette comme première génération, cette piste arrive à la treizième. Chez Betting, le meunier Jean Meyer, dit Stroh Hans, aurait épousé Eva Meyer à Bouxwiller le 7 mai 1612. Le second meunier, Alexandre Huber, aurait épousé Ève Stich à Achen le 6 novembre 1615. Leur fille présumée Appoline porte le nom de sa mère. Les longévités proposées pour les deux époux, 97 et 98 ans, justifient aussi un retour aux actes. Ces deux ménages constituent des pistes de recherche.',['HB11352','HB11353','HB22704','HB22705','HB22706','HB22707']],
 ['Les deux Martin Metz de Lambach','À Siersthal le 28 avril 1803, le veuf de Barbe Martiné épouse Catherine Rimlinger. Il s’appelle Martin Metz, comme son père. Le mariage le dit né le 10 septembre 1755 à Lambach, de Martin Metz et Élisabeth Wecker. Catherine est née le 10 mars 1772 à Siersthal. Son père Frédéric Rimlinger est déjà mort. Sa mère est Anne Haffner. La filiation donnée par l’acte oblige à distinguer cette Catherine de celle que des arbres rattachent à Bining.',['KM3','KM4','KM1','KM2','KA7']],
 ['Deux croix au bas de l’acte','Le 8 janvier 1803, le tailleur de pierres Gaspard Kupper vient déclarer son fils, né la veille à quatre heures de l’après-midi. Il appose sa marque. Onze ans plus tard, le 16 août 1814, sa fille Catherine, âgée de 24 ans, épouse à Ormersviller le manœuvre Frédéric Bour, veuf, domicilié à Epping. Cécile Huth, sa mère, est là pour donner son consentement. Les deux femmes font chacune une croix. En 1828, Frédéric déclare la mort de sa belle-mère, chez elle, le 26 novembre à huit heures du matin.',['OR1','OR2','OR3','OR4']],
 ['Une autre branche à Siersthal','Le couple nommé au mariage de Catherine en 1803 figure dans une généalogie de son frère présumé Conrad Frédéric. Elle place le mariage de Jean Frédéric Rimlinger et Anne Haffner au 16 novembre 1762. Les grands-parents de Catherine seraient Vincent Rimlinger et Anne Élisabeth Wurtz, puis Nicolas Haffner et Barbe Philippe. Le 9 floréal an XIII, Conrad et son cousin Jean déclarent la mort d’Anne, veuve de Frédéric, à Siersthal. Elle est morte la veille, le 28 avril 1805, à huit heures du soir. La présence de Conrad renforce le rapprochement.',['KM3','RM3','RM1','RM2']],
 ['Catherine, veuve de Martin','Le 26 août 1835 à midi, Catherine Rimlinger meurt à Siersthal. Ses voisins André Metz et Nicolas Weibel la disent fille de Jean Rimlinger et Anne Haffner. Au mariage de 1803, le père est Frédéric. Les deux prénoms se retrouvent dans le relevé du couple Jean Frédéric et Anne. Le décès donne à Catherine 74 ans. Elle en aurait 63 d’après le mariage ou 68 d’après la date du 7 septembre 1766 proposée par Gérard Birg. Le microfilm 626 071 des registres paroissiaux de Siersthal permettrait de vérifier ces deux pistes.',['RM4','KM3','RM1','RM3','RM5','RM10']],
 ['De Siersthal à Heimsbrunn','Les généalogies de Siersthal donnent pour parents à Jean Frédéric Vincent Rimlinger et Anne Élisabeth Wurtz. Leur union est située le 15 février 1735. Le 17 août 1702 à Heimsbrunn, en Alsace, on baptise un Vincentius, fils de Nicolas Rimelin et Maria Meyer. L’origine et les noms concordent avec les relevés. Il faut encore contrôler le mariage de 1735 pour s’assurer que le garçon d’Alsace est bien le marié de Siersthal.',['RM1','RM6','RM7','RM8','RM9','RM5']],
 ['Une dispense obtenue à Lucerne','Le 26 février 1692 à Heimsbrunn, le mariage de Nicolas Rimelin et de Maria Meyerin donne les prénoms des deux pères. Celui de Nicolas est Jean Thiébaut. Celui de Maria, Jean Meyer, est juré du lieu. Le curé mentionne une dispense de consanguinité au quatrième degré obtenue à Lucerne. On retrouve les époux au baptême d’Anna Maria en octobre 1698, puis de Vincent en 1702. Dans le registre précédent, un Nicolas baptisé en 1667 a lui aussi pour père Jean Thiébaut. Sa mère s’appelle Madeleine. Le 4 février 1663, un mariage unit un Jean Thiébaut de Heimsbrunn à une Madeleine de Galfingue. Le nom de famille dans cette ligne ne suffit pas pour leur attribuer ce mariage.',['RM14','RM15','RM9','RM16','RM17','RM18']],
 ["Six baptêmes à Bitche", "Dans le registre de Bitche, six baptêmes jalonnent la vie du couple. Christine est baptisée le 18 décembre 1661, Catherine le 22 décembre 1664, Anne le 9 octobre 1667 et Marguerite le 28 octobre 1670. Suivent Nicolas le 22 avril 1675 puis Apolline le 7 juin 1678. On cherche encore le baptême de Jean Adam, placé dans cette famille par deux généalogistes.", ["BT1", "BT2", "BT3", "BT4", "BT9", "BT10", "BT11", "DBT4", "GWBT1", "HB2838"]],
 ["Deux deuils à Hanviller", "À la fin de novembre 1707, Thomas, artisan du bois à Hanviller, meurt à environ 33 ans et laisse trois enfants. Le 3 décembre, sa belle-mère Catherine Brücker, âgée d’environ 65 ans, meurt à son tour. Deux jours plus tard, on l’enterre à Schorbach. Le curé prend la peine de préciser qu’elle repose auprès de Thomas. Pour retrouver les deux familles, il suffit de tourner la page.", ["BT5", "BT6"]],
 ["Cinq ans jour pour jour", "Le 27 novembre 1702, le père d’Apolline Meyer assiste à son mariage à Bitche. Thomas Andres, artisan du bois, est originaire d’Eisenburg, dans le diocèse d’Augsbourg. Ses deux frères font le déplacement, Georges depuis Ormersviller et Joseph depuis Epping. Une main a ajouté dans la marge la date du décès de Thomas, le 27 novembre 1707. Elle tombe cinq ans jour pour jour après la noce. Le registre de décès confirme la date. Le mariage fixe aussi le prénom d’Apolline et le nom de ses deux parents.", ["BT7", "BT5", "BT6", "GWBT4"]],
 ["Un maçon au mois de Hornung", "Dans le registre de Bitche, le curé écrit « 22. Hornung » pour le jour où meurt le maçon Nicolas Brücker à Hanviller. Hornung est un ancien nom allemand du mois de février. La date se lit donc 22 février 1676. Le 27 octobre 1660, le prêtre avait déjà donné ce prénom au père de Catherine. Pour placer le berceau de la famille au Tyrol, il faudra un autre document.", ["BT8", "BT12", "BT1", "DBT1", "GWBT5"]],
 ["De l’acte à la reconstitution de famille", "René Messmer, dans sa reconstitution des familles de Bitche, est cité à propos de Marguerite Lespingier. Une notice signale un testament en 1685. Un testament ne date pas la mort de la personne. Pour Nicolas Frédéric Meyer, les arbres divergent de plus de vingt ans sur la date du décès. Ces dates ne figurent plus comme certaines dans la chronologie.", ["DBT1", "DBT2", "HB11355", "HB11352", "GWBT6", "GWBT7", "DBT3"]],
 ["De Vax à Wachs, de Thoré à Lore", "À Merlebach, le nom de la mère de Nicolas nous avait d’abord semblé commencer par un T. Dans l’index de Gersweiler, le mariage n° 7 de 1813 réunit Johann Georg Wachs et Anna Marie Lore. Jean Jacques Albrecht leur attribue un fils Nicolas Wax. Sa naissance, son mariage avec Suzanne Wirig et sa mort concordent avec les actes de Merlebach. La filiation est probable. Il reste à lire le baptême de Nicolas en 1816 à Großrosseln, dans le registre Kb 2 ou dans la seconde série Kb 9.", ["VA1", "VA2", "VA7", "WX1", "WX2", "WX3", "WX13", "WX14", "WX15", "WX6"]],
 ["Le vacher de Saint-Jean", "En remontant de Johann Georg à son père Johann, on trouve un vacher. La table catholique du quartier Saint-Jean de Sarrebruck, au n° 8097, distingue la naissance du fils le 12 juin 1786 et son baptême le 15 juin. Le renvoi mène au registre 11, page 247, n° 831. Elle donne les prénoms de Johann et de Susanna Denis. L’enfant vient d’avoir trois ans lorsque sa mère meurt le 11 juillet 1789. La même page signale le remariage du père le 8 février 1791.", ["WX5", "WX10", "WX24", "WX25", "WX26"]],
 ["Quatre noms sur deux lignes", "À la page précédente, au n° 8085, le mariage d’octobre 1770 donne les parents des deux époux. Côté Wachs, on lit Johann Nikolaus et Gertrud. Du côté de Susanna, Peter et Catharina Linck. Le nom Denis prend la forme Dené. Le jour du mariage est le 23 dans cette table et le 22 dans le livre de familles cité par Kurt Grathwohl. L’arbre conserve le mois. Le garçon né le 23 octobre 1748 au n° 8088 semble porter d’autres prénoms que Johann. Sa date de naissance n’est donc pas reprise pour le vacher.", ["WX4", "WX5", "WX25", "WX26", "WX27", "WX28"]],
 ["D’une rive de la Rosselle à l’autre", "À Großrosseln, le relevé de Jean Jacques Albrecht donne à Anna Maria deux parents mariés en 1780, Michael Lohre et Suzanna Piot ou Piette. Par Michael, on rejoint le couple Lohre et Zimmer. Par Suzanna, on passe à Petite-Rosselle, où Jean Nicolas Piette aurait épousé Catherine Becker en janvier 1753. Ces deux ménages restent à contrôler.", ["WX14", "WX16", "WX17", "WX18", "WX19", "WX20", "WX21"]],
 ["Un autre Michel Lohre", "Dans le registre de Merlebach, le 15 novembre 1841, le charpentier Michel Lohre assiste au mariage de son fils Jean avec Catherine Kamp. Il habite alors Merlebach. Or le Michael que les arbres donnent comme père d’Anna Maria serait mort en 1807. Le nom et le voisinage ne suffisent donc pas à réunir ces deux familles.", ["WX7", "WX8", "WX16"]],
 ["Les autres enfants de Großrosseln", "Elisabeth et Johann Wachs auraient épousé Nikolaus puis Barbara Kessler en 1849 et 1850 à Ludweiler. Un troisième enfant, Jean Baptiste, aurait épousé Suzanne Decker à Petite-Rosselle en avril 1850. Leurs parents présumés sont encore en vie à ces dates. Chacun de ces mariages pourrait éclairer la parenté de Nicolas, mort en 1844.", ["WX9", "WX10", "WX11", "WX12", "WX22", "WX23", "VA7"]],
 ["Treize enfants, dont deux paires de jumeaux", "Raymond Starck rapporte que Johannes Lohre et Anna Margarethe Zimmer ont eu neuf garçons et quatre filles. Leurs généalogistes s’accordent sur le mariage du 1ᵉʳ février 1740. Le jour de naissance et le jour du décès de la mariée divergent. On retient seulement 1710 et 1781. Son père aurait été Peter Zimmer, sa mère Anna Maria Loth.", ["WX18", "WX19", "WX29", "WX33"]],
 ["Les Loré à Saint-Jean", "À Sarrebruck, les tables de Saint-Jean donnent à Johann Carl Loré et Anna Christina Schmitt une fille, Anna Barbara, baptisée en avril 1724, puis un fils, Heinrich Carl, baptisé en août 1728. En mars 1774, Anna Christina est veuve. La difficulté consiste à rattacher au couple le Johannes de Großrosseln, car deux garçons portent des prénoms proches.", ["WX31", "WX32", "WX29", "WX30"]],
 ["Du côté de Farébersviller", "Catherine Becker, qui aurait épousé Jean Nicolas Piette en janvier 1753, serait fille de Jacob Becker et de Barbe Bauer. Le relevé attribue à la mère et à la fille une naissance à Farébersviller et un décès à Petite-Rosselle. Le nom de la mère et la chronologie sont encore à vérifier dans les registres.", ["WX20", "WX21", "WX34", "WX35"]],
 ["Deux Agnès Wecker à distinguer", "Le 12 mars 1741 à Ormersviller, Agnès Wecker meurt en laissant son mari Jean Pierre Klein. Le curé de Volmunster inscrit la sépulture au n° 4398. C’est le même couple qui apparaît quatre ans plus tôt au mariage d’Odile. La défunte aurait 70 ans. L’enfant baptisée à Rohrbach en septembre 1676 en aurait 64. Son rattachement à Mathias et Reine reste donc à vérifier. Le décès de 1761, lui, concerne l’épouse de Jean Keller.", ["RW27", "VH6", "VH15", "RW1", "RW2", "RW21"]],
 ["De Lambach à Rohrbach", "Le mariage de 1803 relie Martin, le laboureur de Lambach, au couple Martin Metz et Élisabeth Wecker. Les relevés placent leur mariage le 5 février 1742 à Siersthal. Du côté du marié, ils proposent un journalier, Jean Henri Metz, et Madeleine Didenhoffer, née à Uhrwiller. Pour leur fils Martin, le prénom et la date du mariage concordent. Les arbres donnent à son propre fils une naissance en mai 1753, alors que le mariage de 1803 dit septembre 1755.", ["KM3", "KM4", "RW10", "RW11", "RW12", "RW13", "RW14", "RW15", "RW9"]],
 ["La marraine de la petite Wecker", "À Rohrbach, Anne Élisabeth naît le 15 janvier 1716. Le lendemain, sa marraine Anne Élisabeth Rohr lui donne ses deux prénoms. Le registre nomme le père, Frédéric Wecker, et la mère, Christine. Le nom Krum et le mariage de 1715 viennent des généalogistes. La page des mariages consultée pour 1715 ne contient pas cette union. Le lien avec l’épouse de Martin Metz est plausible, sans être démontré.", ["RW3", "RW8", "RW14", "RW15", "RW16", "RW10"]],
 ["Jean Frédéric, fils de Jean et de Catherine", "Le baptême du 12 février 1688 donne le prénom de la mère de Jean Frédéric. Pour son nom de famille, les généalogistes divergent. Schaming retient Rohr. Un relevé du Groupement des cercles généalogiques de Moselle cité par Dominique Braun Courtot donne Eschenbrenner. Il y a plusieurs Jean Wecker dans la paroisse. Jusqu’à ce qu’un acte les distingue, la fiche porte seulement le prénom Catherine.", ["RW4", "RW5", "RW6", "RW16", "RW17", "RW20"]],
 ["Deux branches Wecker, un seul Mathias ?", "Une reconstitution donne pour parents à Jean le cultivateur et receveur des deniers Mathias Wecker et Ève Jeanne Muller. Les mêmes noms figurent dans la branche présumée d’Agnès. Or le décès du 12 janvier 1733 ne nomme aucun proche de Mathias. Le mariage proposé pour le couple est postérieur à plusieurs naissances attribuées à leur foyer. Les deux branches restent séparées.", ["RW1", "RW2", "RW7", "RW17", "RW18", "HB2846", "HB2847", "HB5692", "HB5693"]],
 ["Les familles Rohr et Lihnen", "Une Catherine Rohr meurt le 4 décembre 1738, épouse de Jean Wecker. Schaming propose pour parents Sébastien Rohr et Angélique Lihnen et, une génération plus tôt, Henri Rohr et Marguerite, Jean Lihnen et Anne Liegdorf. On conserve ici les noms pour que la piste puisse être reprise. La sépulture de 1738 ne suffit pas à faire de cette Catherine la mère de Jean Frédéric.", ["RW5", "RW19", "RW20"]],
 ["La date qui change de colonne", "Une date de 1743 semblait rendre impossible la filiation de Jean Nicolas Piette, né en 1732. Dans un autre arbre, le 12 mai 1743 est la mort de son père Michel, tisserand à Vieille-Verrerie. Jean Nicolas aurait été scieur de long. Sa naissance est placée tantôt en janvier, tantôt en décembre. Les deux relevés proposent le même jour pour ses noces avec Catherine Becker, le 16 janvier 1753. Ils divergent entre Forbach et Petite-Rosselle.", ["WX20", "WX21", "WX36", "WX37", "WX38", "WX39"]],
 ["De Spiesen à Saint-Jean", "En octobre 1770, la table de Saint-Jean cite Peter et Catharina Linck et fait apparaître Spiesen. Une généalogie leur donne les noms de Peter Denne et Maria Katharina Linck. Elle fait de Peter un laboureur venu de Züsch. Son père serait Anton Denne, sa mère Beatrix Henry. Pour l’épouse de Peter, le même arbre propose Albert Linck et Anna Katharina Strauss. Ces générations restent à vérifier.", ["WX4", "WX40", "WX41", "WX42", "WX43", "WX44", "WX45", "WX46", "WX47", "WX48"]],
 ["Un mariage à Forbach en 1698", "Le livre de familles de Bous et la généalogie de Raymond Starck relient Anna Maria Loth à Peter Zimmer. Tous deux indiquent 1698 pour leur mariage. Starck le situe à Forbach le 22 octobre. L’index permet de retrouver les deux époux séparément, à la lettre L et à la lettre Z.", ["WX49", "WX50", "WX51", "WX52", "WX19", "WX33"]],
 ["Les deux belles-mères de 1737", "Au mariage de Nicolas Persem et d’Odile Klein, les deux mères s’appellent Catherine Thomas et Agnès Wecker. Six ans après Agnès, le 19 juin 1747, Catherine meurt à son tour à Ormersviller. Le prêtre écrit Thomes. Elle a environ 70 ans et son mari Jacques est déjà mort. Les deux femmes sont inhumées à Volmunster.", ["VH6", "RW27", "RW28", "VH11"]],
 ["La part de moulin des Wecker", "À Hottviller, une vente du 25 juin 1689 rapportée par les généalogistes relie trois Wecker, Mathis, Jean Jacques et Anne, à un moulin hérité de leur grand-père Adam Muller. On retrouve le nom de ce meunier dès 1609. Des travaux sont signalés à Neunkirchen et à Weiskirch, puis des achats de bois pour Hottviller. Deux arbres se réfèrent au même livre de Joël Beck. La vente elle-même permettrait de contrôler le passage par Ève Jeanne Muller, dite Grauenvogel.", ["RW23", "RW24", "RW25", "RW26", "HB5693"]],
 ["Le baptême de Marie Madeleine", "Sur le feuillet 52, au bas de la page de gauche, le prêtre Joannes Gilson inscrit Marie Madeleine le 12 mai 1692. Les parents se prénomment Jean et Catherine. La forme Diedehever de l’acte devient Diedenhoffer ou Didenhoffer dans les arbres. Uhrwiller dépend de la paroisse d’Oberbronn, mais l’acte ne précise pas où vit le couple. Pour relier cette enfant à la famille Metz de Lambach, les relevés indiquent deux mariages à Siersthal, en 1713 avec Jean Henri Metz et en 1744 avec Jacques Obringer.", ["OBR1", "OBR2", "OBR3", "RW13"]]
 ]};

dossiers.sarre={
 title:'Les Breyer, de la Sarre au Limbourg',
 subtitle:'À Falck, le mineur Christian Breyer signe la naissance de Karl Johann. À Heerlen, le nom de famille devient Breijer. À Merlebach, le mariage de Guillaume met sur la piste de ses parents.',
 warning:'Deux liens restent à vérifier. Guillaume Breyer et Marie Kupper sont les parents probables d’Yvette. Les relevés du mariage de Guillaume désignent Chrétien Breyer et Joséphine Sabine Trunzler. Les actes de leurs autres enfants confirment l’existence du couple.',
 ids:[5,10,11,...people.filter(p=>p.saar).map(p=>p.id)],side:'father',research:true,letters:[8,18,19,26],
 paths:[
  ['De Guillaume à ses parents',[[0,'Les deux recherches de 1920'],[1,'La signature du mineur'],[2,'Les deux Anne'],[3,'Heerlen, 1907'],[4,'Les enfants de Freyming']]],
  ['Les grands-parents de Guillaume',[[5,'Les Breyer de Holz'],[6,'Paul et Margaretha'],[7,'Les frères Forster'],[8,'Völklingen et Güchenbach']]],
  ['La branche de Joséphine Sabine',[[9,'Le charpentier et le maître d’école'],[10,'Six couples de la famille Trunzler'],[11,'Les Mang de Schaffhausen'],[18,'Fischer et Kirch'],[21,'Les Bürtin et les Haen'],[22,'Trois enfants à Wadgassen'],[23,'Everhard et Burg']]],
  ['Les familles de Völklingen',[[12,'Le tisserand de Beeden'],[13,'Une double noce en 1740'],[14,'Trois chemins vers Anna'],[20,'La tante et la nièce'],[17,'Les Huppert à Güchenbach'],[24,'Les Kläs de Kölln']]],
  ['L’histoire des verriers',[[15,'La verrerie de 1662'],[16,'La piste saxonne vers 1482'],[19,'Les registres à consulter']]]
 ],
 sections:[
 ['Les parents de Guillaume Breyer','À Merlebach, le 2 juin 1920, Guillaume Breyer épouse Marie Kupper. Dans les relevés associatifs de Filae, une recherche avec Chrétien Breyer comme père et Joséphine Sabine Trunzler comme mère retrouve un seul Guillaume pour cette année, né en 1897. En conservant la mère et en ajoutant Marie Kupper comme épouse, on retrouve le même résultat. La date de naissance de Guillaume à Hamborn, le 22 août 1897, vient des Archives nationales. Il reste à comparer les noms des parents au mariage n° 39.',['FI21','FI22','FI23','BR4','BR5','AN5']],
 ['Un mineur à Falck','Le 19 juin 1903, Christian Breyer se présente à la mairie de Falck. Le registre allemand le dit mineur. Six jours auparavant, le 13 juin à onze heures du soir, son épouse Josephine Sabine Trunzler a donné naissance à Karl Johann à leur domicile. Le père signe la déclaration. La table écrit Carl avec un C. L’enfant ne peut pas être celui mort en 1887 avec lequel une généalogie le confond.',['BR29','BR30','LB1','LB2']],
 ['Deux Anne à distinguer','Le 1ᵉʳ juin 1920, la veille du mariage de Guillaume à Merlebach, une Anne Breyer se marie à Freyming. Les relevés retiennent deux Anne quand on indique les prénoms du père et le nom de la mère. L’une est née en 1895, l’autre en 1907. Cette dernière aurait treize ans en 1920. La simple proximité des deux mariages ne permet pas de trancher la parenté.',['BR28','BR4','FI24','FI25','FI26']],
 ['Le 27 février 1907 à Heerlen','Dans le Limbourg néerlandais, à Heerlen, l’index de la naissance n° 70 donne Christian Breijer et Josephine Sabine Trunzler comme parents de Josephina Maria. Le relevé du mariage du mineur Jean Muller, né en 1902 à L’Hôpital, donne une épouse appelée Anne Breyer, exactement la même date de naissance et des parents de mêmes noms. Le lieu transcrit Harlem pourrait renvoyer à Heerlen. Les prénoms de l’enfant diffèrent. On conserve les deux mentions séparément en attendant de lire les actes.',['NL1','LB1','LB2','FI26']],
 ['Les enfants de Freyming','Le 15 novembre 1909 puis le 18 septembre 1911, les naissances de Catherine et Paul à Freyming donnent Christian Breyer pour père et Joséphine Sabine Trunzler pour mère, d’après les relevés du Groupement des cercles généalogiques de Moselle cités par Luca Breyer. Le père serait né vers 1859. Philippe, né le 26 août 1915, apparaît aussi dans les résultats. Un autre Chrétien apparaît en 1905. Qui meurt en 1936 ? La table donne le 15 juin pour Chrétien Breyer, n° 29, et le 4 mars 1919 pour Chrétien Brayer, n° 28. Elle recense aussi deux décès de Philippe en 1936 et 1938, et deux de Paul en 1934 et 1945. Seuls les actes permettront de distinguer les homonymes.',['BR31','BR32','BR33','LB1','LB2','FI24','FI25','MID1']],
 ['De Holz à Wadgassen','Le livre des familles de Wadgassen, tome III, notice 4596 citée par Kurt Grathwohl, et les arbres cités par Luca Breyer donnent le 31 octobre 1858 à Holz pour Christian et le 28 octobre 1885 à Wadgassen pour son mariage avec Joséphine. Les parents de Christian seraient Johann Nicolaus Breyer et Marie Langenfeld. L’index des familles de Limbach donne un mariage en 1852 entre Nikolaus Breyer de Sulzbach et Maria Langenfeld de Limbach. La naissance de Christian devra confirmer que ce sont les mêmes personnes. À Holz, les baptêmes conservés ne commencent qu’en 1897. L’inventaire de Trèves oriente vers la mairie de Heusweiler et le registre de baptêmes Kb 3 de la paroisse de Heusweiler pour l’année 1858.',['KG7','KG8','LB1','LB2','SB3','TR1','TR2']],
 ['Orpheline de père à quatre ans','Joséphine Sabine serait née le 28 août 1867 à Wadgassen. Son père Paul Trunzler, né en 1836, meurt le 12 février 1872 à Schaffhausen en Sarre. Il avait épousé Margaretha Karolina Forster le 13 mars 1862 à Wadgassen. La généalogie de Joséphine la fait mourir le 4 février 1953. La reconstitution des familles de Wadgassen citée par Édouard Jacobs situe ce décès à Emmersweiler. La notice citée par Grathwohl indique Emweiler. Le lieu reste à établir.',['KG8','KG9','TJ21','TJ42','TJ43','LB2','LB3','LB4','SF1']],
 ['Deux frères mariés en 1827','À Völklingen, le livre des familles Karrenbauer distingue deux frères. Johann Sebastian Forster épouse Katharina Elisabeth Huppert en février. Johann Peter épouse Maria Katharina Kreis en mai. Dans ce livre et dans celui des descendants de Hans Büch, Margaretha Karolina naît le 12 février 1839 dans le premier foyer. Chez Luca Breyer, sa naissance tombe le 12 avril et son père est Johann Peter. Grathwohl retient le 12 avril et Johann Sebastian. Le jour des noces est le 26 ou le 27 février 1827 selon les relevés. L’arbre conserve l’année 1839 et la filiation probable par Johann Sebastian. Les deux livres de la collection de Rudolf Klein ne constituent pas deux preuves indépendantes.',['KG9','KG10','KG11','KG12','SF1','SF2','SF3','SF4','SF5','LB4','LB7','TJ43']],
 ['Les familles de Völklingen et de Güchenbach','Le livre Büch fait de Johann Sebastian, né en 1798, un fils de Johann Georg Forster et de Catharina Margaretha Kurtz. Cette dernière aurait reçu le baptême protestant le 4 octobre 1761. Pour Katharina Elisabeth Huppert, née vers 1807 à Güchenbach, il indique Georg Friedrich Huppert et Katharina Elisabetha Kläs. Ces couples attendent encore une vérification dans les registres.',['SF2','SF5','LB8']],
 ['Le charpentier et le maître d’école','Le père de Paul est Johann Trunzler, charpentier, né à Berus le 14 mai 1808. Il épouse Katharina Burtin en 1833 à Wadgassen. Quand Johann naît, son père, lui aussi Johann, a 39 ans. Les relevés le disent maître d’école à Schwalbach et à Berus. Le petit Johann perd sa mère Anna Maria Mang avant ses neuf mois et son père en mars 1814, peu avant ses six ans. Les registres Kb 1 et Kb 2 de Berus couvrent ces années.',['TJ84','TJ85','TJ168','TJ169','LB5','LB6','SB1','SF1','TR3']],
 ['Six couples dans un même index','À la page 176 de l’index de Berus figurent six couples Truntzler, du charpentier jusqu’à Jakob et Anna Barbara Kurtz. Les liens de père en fils suivent le relevé de Jacobs. En remontant depuis le maître d’école, on retrouve Johann Peter, Johann Nikolaus, Johann Samuel puis Jakob. Les dates les plus anciennes restent approximatives. Le nom de la femme de Johann Nikolaus est Martin à Berus et Merling à Bous.',['SB1','SB2','TJ168','TJ336','TJ337','TJ672','TJ1344','TJ2688']],
 ['Du champ à l’atelier de couture','Anna Maria est la fille de Matthias Mang, tailleur d’habits de Schaffhausen, et d’Anna Eva Burg, née à Fürstenhausen. Le mariage est situé à Wadgassen en 1770. Le père et le grand-père de Matthias, Johannes et Michael, sont donnés comme cultivateurs. Le relevé remonte à Markus Mang, né en 1639, et Maria Löw, née vers 1645. En comptant Yvette, ce sont dix générations possibles.',['TJ169','TJ338','TJ339','TJ676','TJ677','TJ1352','TJ1353']],
 ["Un tisserand de Beeden à Völklingen", "Johann Christoph Forster naît à Beeden le 15 septembre 1736. Il est baptisé deux jours plus tard. Il tisse le lin et cultive la terre. Le 16 février 1762, il épouse Eva Margaretha Büch à Völklingen. Lorsque Eva meurt le 25 mars 1772, leur fils Johann Georg a deux ans. En juillet 1773, son père se remarie avec Anna Elisabeth Hubig, née en 1743. La génération précédente mène à Johann Nikolaus Forster, fermier, et à Christina Elisabetha Winter. On suspend la branche au-delà de Lorentz Forster, dont la naissance en 1667 précéderait de cinq ans le mariage attribué à ses parents.", ["SF6", "SF7", "SF8", "SF9", "SF10", "SF11"]],
 ["Un frère et une sœur épousent une sœur et un frère", "Le 24 février 1740 à Völklingen, deux familles font deux mariages. Johann Sebastian Kurtz épouse Anna Elisabeth Hubig. Sa sœur Anna Margaretha Kurtz épouse Johann Leonhard Hubig, frère de la mariée. Le livre Karrenbauer distingue les deux foyers. L’Anna Elisabeth Hubig du premier mariage est née en 1720. La femme qui porte le même nom et épouse le tisserand en 1773 serait sa nièce.", ["SF12", "SF13", "SF15", "SF26", "SF27", "SF20", "SF21"]],
 ["Trois chemins vers la même fille de verrier", "Le 9 juillet 1797, Johann Georg Forster épouse Catharina Margaretha Kurtz à Völklingen. Par sa mère Eva Büch, Johann Georg est petit-fils de Maria Johannetta Kurtz. La mariée serait pour sa part petite-fille de Johann Sebastian Kurtz, frère de Maria Johannetta. Une troisième piste passe par leur sœur Anna Elisabeth, mariée en 1727 à Johann Andreas Klicker. Leur fille Maria Catharina épouse Johann Nicolaus Rupprecht. Elle serait la grand-mère maternelle de la mariée de 1797. Les trois parcours reviennent au maître tailleur Johann Sebastian Kurtz et à son épouse Anna Agnes Reppert, aussi appelée Angelika. Les livres de familles et les relevés laissent subsister un doute sur l’identité de la mariée de 1797.", ["SF6","SF7","SF9","SF12","SF15","SF16","KG1","KG4","KG5","KG26","KG27","KG28","KG29"]],
 ["Le verre, de Rosteig à Klarenthal", "Dans son histoire des verriers de Klarenthal, H. Laufer suit le maître verrier Hans Conrad Reppert de Rosteig à Wingen, puis à Creutzwald. En 1662, il travaille avec son fils Hans Georg à la fondation de la verrerie de Klarenthal. Les deux hommes figurent encore dans une charte du 12 août 1688. Hans Conrad retourne ensuite à Rosteig, où il meurt en 1689. Hans Georg, époux d’Anna Sybilla, serait le père d’Anna Agnes. Laufer la dit morte en 1735. Les relevés du couple Kurtz et Reppert donnent 1734. Pour le mariage de Hans Conrad et de Catharina Schneider, la piste principale est Mattstall, le 14 février 1642. D’autres relevés proposent Lembach ou Sarre-Union.", ["SF28", "SF19", "SF16", "SF32", "SF37"]],
 ["Une piste à Lengefeld, en Saxe, vers 1482", "H. Laufer donne David Reipert comme père du verrier Hans Conrad. C’est le passage le plus délicat. La liste de Heinrich Brandt suit une autre descendance de David et ne démontre donc pas cette filiation. À Lengefeld, elle situe le mariage de David et Margarete Reichel au 14 juillet 1606. Elle remonte de David à Christoff, boucher, puis à Valten et à Asmus, situé vers 1482. Les dates de la ligne de David sont incohérentes et le mariage de Christoff y est postérieur à sa naissance. On ne donne donc pas de mère à David. En comptant Yvette, deux chemins jusqu’à Asmus comptent quinze générations possibles et le troisième seize. Les derniers noms restent des pistes à contrôler dans les sources saxonnes.", ["SF28", "SF29", "SF30", "SF31", "SF32", "SF33", "SF34", "SF35", "SF36", "SF38"]],
 ["Les Huppert de Güchenbach", "À Kölln, le baptême de Georg Friedrich Huppert est relevé le 25 septembre 1771. Cet agriculteur aurait épousé Katharina Elisabeth Kläs en 1798. On retrouve les mêmes prénoms chez leur fille présumée, mariée en 1827 à Völklingen. C’est le livre Büch qui rattache la fille au couple. Andreas Zewe relève un fils, puis remonte de Georg Friedrich à Johann Jakob Huppert et Maria Elisabeth Krebs, mariés en 1770. Leurs parents du côté Huppert seraient Johann Dietrich Huppert et Anna Katharina Schmidt, mariés à Kölln en 1723.", ["SF2", "HZ174", "HZ175", "HZ348", "HZ349", "HZ696", "HZ697", "LB8"]],
 ["Un chasseur de Schaffhausen", "En 1737 à Wadgassen, Anna Fischer épouse Johannes Mang. Selon Édouard Jacobs, son père Peter est fils du chasseur Joes Petrus Fischer et de Maria Kupfermuller. Sa mère Catherine Elisabeth Kirch aurait pour parents Georg Kirch et Gertrud Luxenburger, mariés à Bous en 1684. Jacobs situe la naissance du chasseur vers 1650, Grathwohl en 1666. Du côté Trunzler, le nom Kurtz apparaît aussi à Wehrden avec Hans Peter et Engel Brück. Rien ne suffit encore pour les rapprocher des Kurtz de Völklingen.", ["TJ676", "TJ677", "KG36", "KG37", "KG38", "TJ1354", "TJ1355", "TJ2708", "TJ2710", "TJ1353", "TJ2689", "TJ5378", "TJ5379"]],
 ["Quels registres ouvrir en Sarre ?", "À Wadgassen, paroisse de la Visitation, le registre Kb 10 couvre les mariages de 1854 à 1901. Il devrait contenir les unions Breyer et Trunzler en 1885 et Trunzler et Forster en 1862. Pour Joséphine Sabine, le baptême de 1867 serait à chercher dans Kb 6. Pour Chrétien né à Holz, le registre Kb 3 de Heusweiler couvre 1858. Enfin, à Limbach, le registre Kb 5 de Saint-Willibrord couvre le mariage de 1852 et Kb 3 le baptême de Maria en 1822. Ces cotes viennent des inventaires. Les actes eux-mêmes restent à lire.", ["TR1", "TR2", "TR4", "TR5", "TR6", "SB3", "LB1", "LB2"]],
 ["Catharina Kurtz, la tante ou la nièce ?", "Pour le mariage du 9 juillet 1797, le livre Büch désigne Catharina Margaretha, née en 1761. Mais le livre Forster signale lui-même un problème avec la dernière naissance, celle de Maria Karolina le 22 février 1822. Cette mère aurait alors 60 ans. La notice 403 du livre de Völklingen citée par Kurt Grathwohl désigne une autre Catharina, née le 5 décembre 1777, âgée de 44 ans en février 1822. La première est la tante de la seconde. La nièce, fille de Johann Sebastian Kurtz et Catharina Margaretha Rupprecht, est retenue à titre provisoire. Seul l’acte de mariage ou un acte donnant les parents de l’épouse permettra de trancher.", ["SF2", "SF6", "SF7", "SF39", "SF40", "KG1", "KG2", "KG3", "KG4", "KG5", "KG6", "KG25"]],
 ["De Wadgassen à Lisdorf par les Bürtin", "Katharina Burtin, épouse du charpentier Johann Trunzler, est aussi appelée Bürtin. Grathwohl et Jacobs proposent pour sa naissance le 24 juin 1810, un autre relevé le 15 juillet. Ses parents seraient Joseph Bürtin et Barbara Haen, mariés à Bous le 19 février 1798. La table de Bous rapproche ces deux noms. Joseph serait fils de Johann Baptist et de Katharina Satto. Par Barbara, on rejoint Andreas Haen et Margarethe Thiel, puis Johann Haen et Maria Schmitt à Lisdorf et la famille Thiel et Fritz à Mettlach.", ["KG16", "KG17", "KG18", "SB4", "TJ85", "KG19", "KG20", "KG21", "KG22", "KG23", "KG24", "TR4"]],
 ["Deux Johann en moins d’un an", "Dans le livre des familles de Wadgassen cité par Grathwohl, les premiers enfants du couple Breyer et Truntzler sont Mathilde, née le 25 juillet 1886 et morte deux jours plus tard, puis Johann, né le 13 juin 1887 et mort le 5 août. Le 6 avril 1888, un enfant reçoit de nouveau le prénom Johann. Bien plus tard, à Falck, le registre du 13 juin 1903 donne Karl Johann pour fils de Christian et Joséphine Sabine. Ces quatre enfants sont distingués dans le répertoire. Leur lien avec Guillaume dépend encore de la confirmation de ses parents.", ["KG7", "KG8", "KG13", "KG14", "KG15", "BR29"]],
 ["Les deux grands-mères du charpentier", "La grand-mère paternelle de Johann Trunzler, le charpentier de Berus, est Anna Margarethe Everhard, aussi écrite Eberhard. Grathwohl la rattache à Johann Peter Everhard et Anna Katharina Karrenbauer, mariés en 1723 à Völklingen. Du côté maternel, sa grand-mère Anna Eva Burg est fille de Paul Burg, de Fürstenhausen, et d’Anna Meyer, de Völklingen. Son mariage du 29 mai 1770 avec Matthias Mang est relevé à Wadgassen.", ["KG30", "KG31", "KG32", "KG33", "KG34", "KG35", "TJ337", "TJ339"]],
 ["Deux Kläs d’Engelfangen", "Un arbre propose un autre lien entre les deux familles de Katharina Elisabeth Huppert. Par sa mère, on remonterait à Johann Friedrich Klas. Par son père, on passerait par Maria Elisabeth Krebs, fille d’Anna Maria Klas. Johann Friedrich et Anna Maria seraient frère et sœur. Ils auraient pour parents Hans Matthias Kläs et Margaretha Elisabeth Krämer, mariés le 21 janvier 1721 à Kölln. Cette piste provient d’un arbre qui s’appuie sur FamilySearch. Les actes sont encore à trouver.", ["KG39", "KG40", "KG41", "HZ174", "HZ175", "HZ349"]]
 ]};

dossiers.moyeuvre={
 title:'Les Schmitt de la vallée de l’Orne',
 subtitle:'Une noce rassemble sept frères et sœurs. Deux générations plus tard, la famille compte un peintre qui signe Trévisse.',
 warning:'Le point de départ est Marguerite Schmitt, mère de Jean Leydinger. Les actes établissent la fratrie de Nicolas, Marguerite et Jean. Les épisodes des générations suivantes proviennent surtout du récit familial de Christian Schmitt. Le lien d’Émile avec Jean Leydinger et Marguerite Mohr reste à confirmer.',
 research:true,side:'mother',ids:[49,98,99,196,197,392,393,784],letters:[],
 paths:[
 ['À partir de Marguerite',[[0,'Les deux frères'],[1,'Nicolas et Rose'],[2,'Les glaceries belges'],[9,'Une fiche à La Haye'],[10,'Les fêtes de famille']]],
 ['La famille de Jean',[[3,'Le mariage de Léopold'],[4,'De l’usine au jardin'],[5,'Charles et son autoportrait'],[6,'Son fils, le peintre Trévisse']]],
 ['Les actes et les récits',[[7,'Quatre décès recoupés'],[8,'Retrouver les photos']]]
 ],
 sections:[
 ['De Stiring à Moyeuvre','En 1904, le mariage de Jean Leydinger indique que sa mère Marguerite Schmitt vit à Moyeuvre-Grande. Ses frères Nicolas et Jean ont eux aussi rejoint la vallée. Le 27 novembre 1851, Charles Schmitt reconnaît à Forbach le fils que Catherine Arnoul a mis au monde la veille. Le 3 février suivant, les parents se marient. Leurs noms se retrouvent à la naissance de Marguerite en 1854 puis de Jean à deux heures du matin le 27 décembre 1862. Le registre de Stiring-Wendel permet d’écarter le 3 octobre 1863 qu’indique une des notices.',['SC23','SC24','SC25','SC1','LY23','SC9','SC3','SC5','VSO2','VSO3']],
 ['Nicolas, puddleur aux forges','Le récit de famille place le mariage de Nicolas et Rose Ciron à Moyeuvre-Grande le 20 juin 1874. Leur fils François-Charles naît le mois suivant. Il racontera la maison achetée par son père en 1884, dont le grand jardin était clos de murs. Quand Rose meurt en 1887, le métier de Nicolas est celui de puddleur, l’ouvrier qui brasse la fonte dans un four pour la transformer en fer.',['VSO2','VSO5']],
 ['De Moyeuvre à Zelzate','En 1907, François-Charles rejoint les bureaux des glaceries de Zelzate en Belgique. Il y épouse Marie-Hélène Reyniers le 23 juillet. Leur fille Aimée naît le 15 juin 1908. La chronique familiale suit Aimée à Gand où elle étudie pour devenir infirmière, puis la ramène à Zelzate. C’est à Saint-Laurent qu’elle épouse Jean Deman le 4 mai 1935. Un portrait réunit les parents et leur fille.',['VSO5','VSO2']],
 ['Dix personnes sur la photo','Pour le mariage de Léopold, vers 1928 ou 1929, la famille pose autour de Marguerite Ecker. Sur la photo numérotée, la mère porte le numéro 8, son fils Léopold le 7. De 1 à 6, on reconnaît Charles, Louise, Jean-Baptiste, Anne, Jean et François. Les deux enfants sur le cliché, Charles et Marie-Louise, sont ceux de François. Un autre portrait montre Marguerite avec Jean-Baptiste.',['VSO7','VSO3']],
 ['François et ses rosiers','François Schmitt travaille au finissage de l’usine de Jamailles à Rosselange. Chez lui, il greffe des rosiers. D’après le récit de son petit-fils, ses fleurs attirent l’attention du directeur de l’usine, qui lui propose de devenir son jardinier. À sa retraite, François décline l’offre de continuer. Parmi les portraits conservés, on le voit à huit ans, puis aux côtés d’Anne Krämer, son épouse, en 1942.',['VSO7','VS75']],
 ['Un autoportrait à la peinture industrielle','François encourage son fils Charles à préparer un CAP d’électromécanicien. Charles aime aussi dessiner. Vers 1948 ou 1949, il réalise son autoportrait avec de la peinture industrielle. Son fils Christian a publié cette œuvre en tête de son hommage. Il y nomme sa mère Paule-Jeannine, originaire de Toulouse, et ses trois frères Jean-Louis, Joël et Serge.',['VSO8','VSO7','VS05']],
 ['Jean-Louis Schmitt signe Trévisse','Le fils aîné de Charles naît à Moyeuvre-Grande le 27 juillet 1949. Sous le nom de Trévisse, il travaille à l’encre de Chine, pratique la sculpture et peint de grandes toiles à l’acrylique. Il enseigne aussi à Briey. Son frère Christian le montre devant l’une de ses toiles vers 1983 ou 1984. Jean-Louis meurt à Briey le 12 décembre 1998. L’acte n° 442 figure dans le fichier de l’Insee de l’année suivante.',['VS99','VSO9','VSO10','VSO11','VSO8']],
 ['Quatre décès retrouvés','Les dates du tableau de mariage recoupent les fichiers de l’Insee pour trois des enfants. Léopold meurt le 5 septembre 1973 à Metz, et non à Moyeuvre-Grande comme le suggère le renvoi du tableau. François meurt à Rosselange le 19 avril 1975, Anne à Chartres le 19 juillet 1980. À la génération suivante, la naissance et le décès de Charles, fils de François, concordent aussi avec le fichier de 2005. Ces fichiers ne nomment pas les parents.',['VS73','VS75','VS80','VS05','VSO7','VSO8']],
 ['Un album commenté par la famille','Christian Schmitt a donné les noms et la place de chacun sur la photo de mariage. En suivant ses légendes, on passe du portrait de Nicolas à celui de son fils François-Charles, puis à la branche de Jean. Les liens ouvrent les pages de l’auteur, avec les photographies dans leur contexte.',['VSO2','VSO5','VSO3','VSO7','VSO8','VSO9']],
 ["Trois noms sur une fiche à La Haye", "Dans le registre de population de La Haye, Charles François Schmitt, Helene Reijniers et Aimée Schmitt partagent une fiche. On y retrouve le 17 juillet 1874 pour le père et le 15 juin 1908 pour sa fille. Pour Hélène, l’index donne le 12 juillet 1883 à « Coquianne ». La première année du registre, 1913, ne date pas leur arrivée. Le récit familial place le départ de Bruxelles en 1914, le passage par Rotterdam en 1915 et l’installation de François-Charles à La Haye en 1917.", ["NL2", "NL3", "VSO5"]],
 ["Des vers pour chaque fête", "En janvier 1937, François-Charles prend sa retraite. La famille quitte Zelzate pour Schaerbeek, où vit Jean Deman, le mari d’Aimée. Bien plus tard, dans une lettre datée du 2 septembre 1975, Jean se souvient que son beau-père aimait étudier l’histoire. Aux naissances et aux mariages, il écrivait des vers pour les siens.", ["VSO5"]]
 ]};

dossiers.parentsrose={
 title:'Rose Walter, née en Allemagne en 1908',
 subtitle:'À Freyming et à Merlebach, les mariages de Rose, Sophie et Anne Marie orientent vers Georges Walter et une mère prénommée Anne.',
 side:'mother',research:true,ids:[13,26,27,12,6],letters:[12,22,24,25,16],
 warning:'Georges et Anne sont des parents probables. Les filtres de recherche retrouvent un mariage, sans montrer la ligne qui nomme les parents. Le nom Bruder reste à vérifier.',
 paths:[
  ['De Lucien à ses grands-parents',[[0,'Les deux parents de Lucien'],[1,'Rose en 1908'],[2,'Les prénoms de ses parents'],[3,'Le nom de sa mère']]],
  ['Les enfants Walter à Merlebach',[[4,'Sophie et Louis Rinner'],[5,'Les deux Alfred'],[6,'Anne Marie et Léon Mank'],[7,'Les autres Walter']]],
  ['Une évacuation dans la Vienne',[[8,'Le carton de Joussé'],[9,'Deux décès à vérifier']]],
  ['Les tables de Sarrebruck',[[10,'Les naissances de 1908'],[11,'Les mariages Walter']]]
 ],
 sections:[
 ['Le mariage de Freyming','En 2022, l’acte de décès de Lucien Armand Leydinger nomme ses parents Émile Pierre Leydinger et Rose Walter. Leurs deux entrées à la table de Freyming se rejoignent au mariage n° 50 du 22 août 1928. Il faut regarder à la fois la lettre L et la lettre W. La table ne donne ni l’âge ni le lieu de naissance des mariés.',['L9','LY1','LY2']],
 ['Une naissance de l’autre côté de la frontière','La recherche Filae au nom de Walter avec un conjoint Leydinger fait apparaître une Rose Walter née en Allemagne en 1908 et mariée en Moselle. L’année 1928 et le prénom double Émile Pierre permettent de retrouver ce mariage. Rose devait avoir dix-neuf ou vingt ans. L’index ne suffit pas pour situer sa commune natale. Il ne faut pas la déduire du seul mot Allemagne.',['FI8','FI14','LY1','LY2','LY18','LY19']],
 ['Georges Walter et Anne','Quand on renseigne Georges Walter comme père et Anne comme prénom de la mère, Filae renvoie au mariage de Rose en 1928. Avec Jean ou Alfred à la place de Georges, la même recherche sur Rose dans le secteur ne donne plus ce résultat. En élargissant les années, on retrouve aussi Sophie, Anne Marie et Alfred Georges Walter. Ce sont des indices fournis par un même index. La copie du mariage permettrait de contrôler le couple en toutes lettres et de vérifier s’il y a d’autres prénoms.',['FI14','FI15','FI16','FI17','LY2']],
 ['Le nom de naissance de la mère','Eric Thisse donne pour mère à Rose une femme née Bruder, dont le prénom est privé. Le même arbre donne à Rose six frères et sœurs, Hélène, Jean, Emma, Alfred, Anne et Sophie. Les recherches avec Bruder ou Brueder comme nom de la mère n’ont pas retrouvé le mariage de 1928. Le filtre peut être sensible à l’orthographe ou à une lacune du relevé. La fiche de la mère conserve donc seulement le prénom Anne.',['MH4','MH11','FI16','FI17']],
 ['Sophie Walter, dix-neuf ans en 1932','Le 19 avril 1913 à Merlebach, la table inscrit Sophie Walter sous le n° 54. Filae situe en Moselle en 1913 la naissance de la Sophie Walter mariée à un Rinner. Le 2 juillet 1932, Sophie et Louis Rinner figurent au même n° 33 de la table des mariages. On retrouve cette union en recherchant les enfants de Georges Walter et d’Anne. La naissance et le mariage de Sophie offrent deux façons de contrôler la filiation de Rose.',['LY66','LY42','LY43','FI9','FI17','MH11']],
 ['Alfred et Alfred Georges','Un Alfred Walter est inscrit le 13 juin 1914, n° 85. Un décès au même nom figure le 10 septembre suivant, n° 50, sans âge dans la table. Le 26 mai 1921, un Alfred Georges Walter est inscrit au n° 96. L’Insee le retrouve à Freyming-Merlebach le 7 décembre 2008, acte de décès n° 361. Les deux naissances correspondent à la recherche par Georges et Anne. Ce décès récent pourrait donc aider à retrouver la commune d’origine de la famille.',['LY66','LY67','FI17','WA1']],
 ['Anne Marie Walter et Léon Mank','À Merlebach, la table donne Anne Marie Walter le 17 juillet 1918, n° 57. Un mariage n° 46 réunit Léon Mank et Anne Walter le 27 septembre 1938. Dans les deux sens, le relevé renvoie à une Anne Marie née en 1918 et à un Léon né en 1917. Un Léon Mank né le 25 juillet 1917 à Freyming est mort à Forbach le 18 avril 2002. Le mariage est la pièce qui permettrait de situer Anne Marie par rapport à Rose.',['LY66','LY68','FI10','FI11','FI17','LY72']],
 ['Hélène, Jean et Emma','Pour trois des prénoms de l’arbre Thisse, les rapprochements sont plus fragiles. La table de Merlebach comporte notamment une mention de reconnaissance en 1928 avec le prénom Emma. Un tel acte peut avoir lieu après la naissance. Aucune de ces entrées ne donne à elle seule une sœur ou un frère de plus à Rose.',['MH11','LY69','FI17']],
 ['Les Mosellans de Joussé','En 1939 et 1940, l’index des évacués de la Moselle renvoie au carton 22 W 49 pour Anny Mank, Alfred, Georges et Odile Walter. Tous viennent de Freyming-Merlebach et sont accueillis à Joussé dans la Vienne. Anny pourrait être Anne Marie, mariée l’année précédente. Pour départager les familles, il faut rechercher les âges, les adresses de départ et les personnes regroupées sur une même fiche. La cote est commune à la localité.',['EV22','EV23','EV24','EV21','LY68','LY69']],
 ['Les homonymes de Georges et d’Anne','Le 2 août 1951, un décès de Georges Walter est inscrit à Merlebach, n° 97. Le 1ᵉʳ juillet 1952, on trouve une Anne Walter, n° 61. La table ne donne ni âge ni conjoint. Un autre décès de Georges Walter figure déjà en 1920. Aucune de ces dates n’est attribuée aux parents de Rose. Il faut comparer les actes avec le mariage de 1928.',['LY70','LY67','LY2','FI16']],
 ["Jusqu’où mènent les tables de Sarrebruck", "Les index de naissance consultés pour 1908 à Altenkessel, Brebach, Dudweiler et Gersweiler n’ont pas livré de Rose ou Rosa Walter. À Ensheim, le n° 28 correspond à Rosa Adelheid Walter. Le prénom supplémentaire, l’absence de parents dans la table et la fréquence du nom ne permettent pas de l’identifier à Rose. Cette naissance reste hors de l’arbre.", ["SAW3", "SAW4", "SAW5", "SAW6", "SAW7", "SAW9", "FI8"]],
 ["Le couple Walter et Bruder reste à situer", "Le rapprochement de Georges Walter et d’Anne avec le nom Bruder vient de deux sources différentes. Les listes de mariages de Sarrebruck, Malstatt-Burbach et Saint-Jean entre 1901 et 1920 ne donnent pas le couple attendu. À Gersweiler, le n° 24 de 1909 concerne Georg Wilhelm Walter et Maria Walker. Le lieu de naissance de Rose dans son mariage à Freyming demeure le meilleur moyen de choisir le bon registre.", ["SAW1", "SAW2", "SAW8", "FI16", "MH11", "LY2"]]
 ]};

dossiers.riedseltz={
 title:'Les treize enfants de Riedseltz',
 subtitle:'Dans la famille d’Anne Beringer, les registres et les souvenirs d’un village éclairent les métiers et les mariages de deux générations.',
 ids:[7,14,15],side:'mother',letters:[],research:true,
 warning:'Le lien d’Anne Beringer avec le groupe Crouvoisier du train n° 55 est une hypothèse. Les treize actes de naissance de Riedseltz donnent comme parents Aloïs Beringer et Thérèse Jud.',
 paths:[
  ['Chez Aloïs Beringer et Thérèse Jud',[[0,'Les treize prénoms'],[1,'Les deux sœurs de Saint-Jean-de-Bassel'],[2,'Les enfants portant les prénoms des parents'],[3,'Le mariage de Mathilde']]],
  ['Les foyers et les métiers',[[4,'Les deux frères de Riedseltz'],[5,'Les familles Kopp'],[6,'La piste des Oblats'],[7,'Deux avis à Cleebourg']]]
 ],
 sections:[
 ['De Thérèse à Eugène','Aloïs Beringer et Thérèse Jud signent leur mariage en novembre 1893. Entre août 1894 et février 1910, les registres de Riedseltz donnent les noms de treize enfants. Dans l’ordre de naissance, on trouve Thérèse, Odile, Aloïs, Marie Françoise, Joseph, Laurent, Théodore, Charles, Marie Monique, François Alphonse, Anne Cécile, Mathilde et Eugène. Eva Heimgärtner les réunit dans sa généalogie sous le nom de Berringer. Le père signe Beringer.',['CF44','CF45','CF41','CF42','CF49','CF50','CF51','CF52','CF53','CF54','CF47','CF55','CF56','CF48','CF34','CF46','CF57','CF33']],
 ['Les deux sœurs de Saint-Jean-de-Bassel','À huit ans d’intervalle, deux femmes nées à Riedseltz meurent à Saint-Jean-de-Bassel en Moselle. Odile a 82 ans le 14 mars 1978. Marie Monique en a 83 le 9 novembre 1986. L’arbre les dit toutes deux religieuses. L’une soigne les malades, l’autre enseigne en Lorraine. Le village abrite depuis 1827 la maison mère des Sœurs de la Divine Providence. Les registres de la congrégation pourraient préciser leurs affectations. Le seul lieu de décès ne permet pas de les lui rattacher.',['CF50','CF56','BER2','BER9','CF33','BER13','BER14']],
 ['Comme leur père et leur mère','Née le 12 août 1894, l’aînée porte le prénom de sa mère. Le 23 mai 1921, Thérèse épouse André Joseph Kopp à Riedseltz. Les deux actes de naissance portent la même date de mariage. D’après la généalogie familiale, une de leurs quatre filles se prénomme elle aussi Thérèse. Le garçon né en octobre 1896 s’appelle Aloïs comme son père. Le relevé le dit mort le 4 avril 1914, à 17 ans. La date précède la Première Guerre mondiale. Son frère Joseph serait mort à 19 ans le 27 avril 1918. Ses états de service restent à retrouver.',['CF49','CF58','CF51','CF53','BER23','BER1','BER3','BER5','CF41','CF42']],
 ['Vingt-neuf ans après la déclaration de Mathilde','Le 19 juillet 1907, à cinq heures du matin, Mathilde naît à Riedseltz. Une main ajoute dans la marge son mariage avec Aloyse Muller dans la même commune, le 5 février 1937. Le greffe date la mention du 10. Dans le fichier des décès, on la retrouve avec sa date de naissance exacte à Haguenau le 30 octobre 1992. Le lieu diffère de Bischwiller indiqué dans l’arbre.',['CF46','BER11','CF33']],
 ['Trois prénoms dans le bulletin paroissial','Le 11 mars 2023, à la messe de Riedseltz, le bulletin associe les noms de Catherine et Théodore Beringer à celui d’Alphonse Beringer. La naissance de Théodore le 2 mars 1901 porte en marge son mariage à Ingolsheim en 1933 avec Catherine Bogner. Une Catherine Bogner, née dans ce village le 4 février 1909, meurt à Riedseltz le jour de ses 88 ans. Le frère de Théodore, Franz Alphons, est né en 1904. Le bulletin ne précise pas si c’est de lui qu’il s’agit.',['BER21','CF47','CF48','BER20','CF33','BER7','BER10']],
 ['Deux mariages Kopp, quatre parents différents','Deux enfants d’Aloïs Beringer et de Thérèse Jud ont épousé des Kopp à Riedseltz. Thérèse et Joseph auraient eu quatre filles, Thérèse, Marie, Élise et Odile. Dans le registre des décès, une Thérèse Kopp née à Riedseltz en 1924 y meurt en 2004. Charles Beringer épouse Marie Catherine Kopp le 14 mai 1934. Le greffe inscrit le mariage en marge de la naissance de Karl en 1935. Les deux années données pour elle correspondent à une femme née à Riedseltz le 27 mars 1910 et morte à Wissembourg le 5 octobre 1992. Leurs actes de naissance permettent de distinguer les deux foyers. André Joseph est le fils d’André Kopp et d’Élisabeth Hübsch. Marie Catherine est la fille de Joseph Théodore Kopp et de Catherine Klein. Les deux pères sont cultivateurs à Riedseltz.',['CF49','CF58','CF55','CF59','BER23','BER24','BER1','BER8','BER19','BER20','BER22']],
 ['Quel Laurent Beringer ?','Eva Heimgärtner dit Laurent père oblat. Son père le déclare sous le prénom de Lorenz, le lendemain de sa naissance à Riedseltz le 14 octobre 1899. L’acte porte en marge son décès à Strasbourg le 4 décembre 1978. Le fichier des décès le prénomme Lorent. La liste des Oblats comporte aussi un Laurent Beringer au n° 3671. On y lit Metz et 1900. Un récit de mission signale qu’en septembre 1968 un prêtre de ce nom, directeur de la Procure générale des missions à Paris, accompagne Yves Plumey en Pologne. Leurs étapes passent notamment par Poznań et Lubliniec. Il faudrait une notice biographique reliant ce prêtre à Riedseltz pour attribuer ce voyage au frère d’Anne.',['CF54','BER6','CF33','BER13','BER15','BER16']],
 ['La même église, dix ans plus tard','L’arbre attribue à Charles Beringer et Marie Catherine Kopp un fils nommé Théodore Aloise François. Un Théodore Aloyse Beringer, né à Riedseltz en 1936, meurt à Wissembourg le 15 février 2014. Les familles Beringer et Loehr annoncent la cérémonie pour Théo à l’église Saint-Gall de Cleebourg. Dix ans plus tard, la même église accueille les obsèques de Véronique Loehr née Beringer. L’avis nomme son mari, Dominique, et ses enfants, Anastasia et Pierrick. Le club de Cleebourg-Bremmelbach se souvient de Véronique comme secrétaire à l’époque où son père présidait l’association. L’hommage du club ne nomme pas le père. Les deux générations ne sont donc pas rattachées sur ce seul indice.',['BER8','BER19','CF33','BER17','BER18']]
 ]};

dossiers.beauraing={
 title:'De Falck à Beauraing',
 subtitle:'La famille d’Élisabeth Leidinger en Belgique. Deux frères y épousent deux sœurs à quatre ans d’intervalle.',
 ids:[48,96,97],side:'mother',letters:[],research:true,
 warning:'Cette branche dépend de la filiation d’Émile. Les notices Demoulin et Mormont proposent les parentés belges. Les actes consultés en Moselle, la table de Baronville et le fichier de Vouziers permettent d’en vérifier certains détails.',
 paths:[
  ['De part et d’autre de la frontière',[[0,'Élisabeth et Henri'],[1,'Les quatre enfants'],[2,'Les noms Defeche et Defesche']]],
  ['Les deux branches de Beauraing',[[3,'Ernest et Laure'],[4,'Victor et Irma'],[5,'Les mariages de Winenne'],[6,'Du côté des Ardennes']]],
  ['Les générations suivantes',[[7,'Les Bartiaux'],[8,'Les Walravens et les Depretz'],[9,'Les deux foyers de Maria Alberte']]]
 ],
 sections:[
 ['Le jour de naissance d’Élisabeth','À Falck, le 6 mars 1848, Pierre Leidinger épouse Marguerite Gaudron. Leur fils Pierre, le futur charpentier de Stiring, naît en juillet. Trois ans plus tard, le 28 septembre 1851 à huit heures, Pierre se présente à la mairie. Il déclare que Marguerite a mis au monde Élisabeth « hier vingt sept du présent mois à une heure du matin ». Le charpentier signe avec un cultivateur et un tisserand. Le 27 donné par Mickael Vogt est donc le bon jour. Le relevé belge indiquait le 25. Pour Marguerite aussi, le registre précise la date de naissance, le 18 mars 1820.',['BEX4','LY30','LY29','MV24','MV27','BE1','BEX3','GA1']],
 ['Le mariage de Sarreguemines','Le relevé belge situe le mariage d’Élisabeth et d’Henri le 23 décembre 1873 à Sarreguemines. On les retrouve à Beauraing, commune natale d’Henri, où quatre enfants leur sont attribués. Ernest naît en 1874, Victor en 1882, Marie Hélène en 1886 et Anna en 1889. Anna meurt avant ses deux ans. Le 4 mars 1905, l’index du décès d’Hélène nomme ses parents, Henri Defesche et Élisabeth Lindinger. Cette graphie revient chez son frère Victor. Élisabeth meurt le jour de Noël 1913 à Beauraing. Henri lui survit jusqu’en janvier 1926.',['BE1','MV27','BE2','BE3','BEX5','BEX6']],
 ['Quand le nom prend un s','À Beauraing, le fichier familial écrit Defeche pour Jacques Joseph et pour son fils François Joseph. À la génération suivante, Henri porte le nom de Defesche. Son père a épousé Marie Joseph Nicaise en janvier 1847. Les grands-parents proposés sont Jacques Joseph Defeche et Marie Victoire Gillet, Jean Pierre Nicaise et Marie Thérèse Jalet. Pour comparer les registres, il faut garder les deux graphies.',['BE1','BE34','BE35','BE36']],
 ['Les dix enfants d’Ernest et de Laure','Laure Justine Blin est née à Revin dans les Ardennes. Le 11 février 1898, elle épouse Ernest Léon Henri à Beauraing. Leurs dix enfants portent les prénoms de Joseph, Ernest, Hélène, René, Justine, Jules, Marius, Albert, Auguste et Maria Alberte. Entre la naissance de Joseph et celle de Maria Alberte s’écoulent vingt-sept ans. L’index belge nomme la mère d’Ernest Justine Blein, celle d’Hélène et de René Justine Blin. Pour Hélène et René, les jours relevés dans l’index tombent le lendemain des dates de naissance données par la famille. Seuls les actes diront si ce décalage vient du jour de déclaration.',['BEX9','BEX10','BEX11','BE2','BE37','BE4','BE5','BE6','BE7','BE8','BE9','BE10']],
 ['Les deux dates du mariage de Victor et Irma','La table des mariages de Baronville publiée par Wallonia réunit en 1905 Victor Joseph Defesche et Irma Elise Joseph Delisée. Le 19 novembre, le couple figure dans les index de Beauraing et de Baronville. Le 29, on le retrouve à Baronville. Le 19 pourrait correspondre aux publications du mariage. Les trois entrées nomment Henri Defesche et Élisabeth Lindinger pour Victor, Léon Eugène Isidore Delisée et Léopoldine Marie Focant pour Irma. À Baronville naît Paul en janvier 1906. Deux autres enfants sont signalés à Beauraing, Andrée en avril 1910 et Jean en février 1920. En 1934, Paul épouse Madeleine Godefroid. Cinq ans plus tard, Andrée épouse Paul Lafontaine.',['BEX2','BEX7','BEX12','BEX6','BEX8','BE3','BE11','BE12','BE13','BE38','BE39','BE40']],
 ['Deux frères épousent deux sœurs','Marie et Flore Naviaux sont sœurs. Leurs parents, Adelin Isidore Naviaux et Palmyre Françoise Philippe, se sont mariés à Winenne en 1901. C’est dans ce village que Marie épouse René Defesche le 10 mars 1933, puis Flore son frère Marius le 13 mars 1937. Si ces filiations se confirment, les enfants des deux couples ont les quatre mêmes grands-parents. On retrouve le prénom Marius chez le fils aîné attribué à René, né avant le mariage.',['BE2','BE6','BE8','BE14','BE15','BE24','BE26']],
 ['Deux frères dans les Ardennes','Le relevé situe la mort de Joseph Defesche dans la Vallée de Misère, près de Rocroi, le 24 mai 1928. Pour Jules, le fichier français des décès permet de contrôler deux dates. À Vouziers, l’acte n° 107 de 2002 concerne un Jules Defesche né le 9 avril 1914 et mort le 17 août 2002. Les deux dates concordent avec celles du fils d’Ernest et Laure. Le fichier ne donne pas les noms des parents.',['BE2','BE4','BEX1']],
 ['Six générations en passant par Winenne','Dans le relevé, on passe d’Élisabeth à Ernest, puis à René, à Micheline et à Bernard. La fiche de Bernard et Patricia Duterme nomme une sixième génération. Elle ne donne aucune date pour ces enfants. Bruno, frère de Bernard, est né en 1968 à Martouzin-Neuville et mort en 2008 à Beauraing. On retrouve ainsi, plus d’un siècle après la naissance du premier enfant d’Élisabeth, le village où le couple s’était installé.',['BE1','BE2','BE6','BE16','BE17','BE18','BE19','BE20','BE21']],
 ['Jusqu’aux familles de Jacqueline et Marie Françoise','Jean Charles Léon Ghislain Defesche meurt à Wavre en février 2015, onze jours avant ses 95 ans selon la notice. Deux filles sont indiquées avec Marie-Françoise Cornet. Du côté de Jacqueline et Michel Walravens, les prénoms Caroline et Axel apparaissent. Du côté de Marie Françoise et Pierre Depretz, on lit Sébastien et Frédéric. Trois notices prolongent la descendance d’une génération. Les conjoints laissés en blanc dans le relevé restent inconnus.',['BE13','BE29','BE30','BE31','BE32','BE33','BE41']],
 ['Les deux foyers de Maria Alberte','La notice de Maria Alberte indique un mariage à Beauraing avec Joseph Jaspard en 1943. Elle décrit aussi une famille avec Gérard Joine. Parmi les enfants, la même suite de prénoms apparaît deux fois sous les noms Defesche et Joine. Le relevé ne permet pas de savoir s’il s’agit d’un seul Ernest Joseph Albert Ghislain. Les fiches de Francis, Joseph, Bernadette, Michel et Daniel restent accessibles depuis celle de Maria Alberte.',['BE10','BE27','BE28','BE43']]
 ]};

// Les lignes des deux répertoires sont des mentions, sans identifiant de personne.
// Nom, accueil, origine, carton 22 W, page de l’index, observation éventuelle.
const evacuation = [
  ["Albrecht Eugénie", "Civray", "Freyming-Merlebach", 32, "EV25"],
  ["Bonhomme Anne", "Civray", "Freyming-Merlebach", 32, "EV26"],
  ["Bonhomme Arnaud", "Civray", "Freyming-Merlebach", 32, "EV26"],
  ["Bonhomme Barbe", "Civray", "Freyming-Merlebach", 32, "EV26"],
  ["Bonhomme Barbe", "Saint-Pierre-d’Exideuil", "Freyming-Merlebach", 113, "EV26"],
  ["Bonhomme Catherine", "Blanzay", "Freyming-Merlebach", 11, "EV26"],
  ["Bonhomme Elise", "Mauprévoir", "Freyming-Merlebach", 67, "EV26"],
  ["Bonhomme Gaspar", "Champagné-le-Sec", "Freyming-Merlebach", 20, "EV26"],
  ["Bonhomme Marie", "Luchapt", "Freyming-Merlebach", 60, "EV26"],
  ["Bonhomme Mathias", "Civray", "Freyming-Merlebach", 32, "EV26"],
  ["Bonhomme Nicolas", "Blanzay", "Freyming-Merlebach", 11, "EV26"],
  ["Bonhomme Pierre", "Blanzay", "Freyming-Merlebach", 11, "EV27"],
  ["Bonhomme Suzanne", "Civray", "Freyming-Merlebach", 32, "EV27"],
  ["Breyer Anne", "Saint-Romain", "Freyming-Merlebach", 116, "EV7"],
  ["Breyer Anne", "Le Vigeant", "Freyming-Merlebach", 134, "EV7"],
  ["Breyer Mathilde", "Pressac", "Freyming-Merlebach", 91, "EV7"],
  ["Carreau Pierre", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV28"],
  ["Drui Frédéric", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV29"],
  ["Houllé Marie-Louise", "Civray", "Freyming-Merlebach", 33, "EV30"],
  ["Kaczmarek Casimir", "Saint-Savin", "Creutzwald", 120, "EV31"],
  ["Kaczmarek Casimir", "La Trimouille", "Creutzwald", 124, "EV31"],
  ["Kaczmarek Casimir", "Saint-Savin", "Creutzwald", 372, "EV54"],
  ["Kaczmarek Czeslas", "Saint-Savin", "Creutzwald", 120, "EV31"],
  ["Kaczmarek François", "Saint-Savin", "Creutzwald", 120, "EV31"],
  ["Kaczmarek François", "Saint-Savin", "Creutzwald", 372, "EV54"],
  ["Kupper Eugène", "Charroux", "Freyming-Merlebach", 22, "EV8"],
  ["Kupper Joséphine", "Saint-Romain", "Freyming-Merlebach", 116, "EV8"],
  ["Kupper Nicolas", "Civray", "Freyming-Merlebach", 33, "EV8"],
  ["Kupper Nicolas", "Saint-Romain", "Freyming-Merlebach", 116, "EV8"],
  ["Kupper Paul", "Blanzay", "Freyming-Merlebach", 11, "EV8"],
  ["Kupper Paul", "Saint-Romain", "Freyming-Merlebach", 116, "EV8"],
  ["Leidinger Charles", "La Trimouille", "Creutzwald", 124, "EV9"],
  ["Leidinger Jean", "Thollet", "Freyming-Merlebach", 121, "EV9"],
  ["Leidinger Mathilde", "Thollet", "Creutzwald", 121, "EV9"],
  ["Leidinger Sophie", "Pressac", "Freyming-Merlebach", 91, "EV9"],
  ["Mank Anny", "Joussé", "Freyming-Merlebach", 49, "EV22"],
  ["Mank Marie", "Civray", "Freyming-Merlebach", 33, "EV22"],
  ["Mohr Appoline", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV32"],
  ["Mohr Iles-Marie", "Civray", "Freyming-Merlebach", 33, "EV32"],
  ["Mohr Joseph", "Mauprévoir", "Freyming-Merlebach", 67, "EV32"],
  ["Mohr Léon", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV32"],
  ["Moser Jean", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV33"],
  ["Moser Jean-Pierre", "Pressac", "Freyming-Merlebach", 91, "EV33"],
  ["Muller Agnès", "Civray", "Freyming-Merlebach", 33, "EV40"],
  ["Muller Albert", "Civray", "Freyming-Merlebach", 33, "EV40"],
  ["Muller Albert", "Savigné", "Merlebach", 339, "EV55"],
  ["Muller Albertine", "Asnois", "Freyming-Merlebach", 5, "EV34"],
  ["Muller Aloyse", "Civray", "Freyming-Merlebach", 33, "EV40"],
  ["Muller Alphonse", "Luchapt", "Freyming-Merlebach", 60, "EV34"],
  ["Muller Angéle", "Saint-Savin", "Freyming-Merlebach", 120, "EV34"],
  ["Muller Anne", "Pressac", "Freyming-Merlebach", 91, "EV35"],
  ["Muller Anne", "Civray", "Freyming-Merlebach", 33, "EV40"],
  ["Muller Auguste", "Civray", "Freyming-Merlebach", 33, "EV40"],
  ["Muller Barbe", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV35"],
  ["Muller Barbe", "Civray", "Freyming-Merlebach", 33, "EV40"],
  ["Muller Catherine", "Saint-Gaudent", "Freyming-Merlebach", 106, "EV35"],
  ["Muller Catherine", "Le Vigeant", "Freyming-Merlebach", 134, "EV35"],
  ["Muller Clémentine", "Luchapt", "Freyming-Merlebach", 60, "EV36"],
  ["Muller Gabriel", "Asnières-sur-Blour", "Freyming-Merlebach", 5, "EV36"],
  ["Muller henri", "Savigné", "Freyming-Merlebach", 101, "EV37"],
  ["Muller Henri", "Civray", "Freyming-Merlebach", 33, "EV41"],
  ["Muller Hélène", "Luchapt", "Freyming-Merlebach", 60, "EV37"],
  ["Muller Ida", "La Chapelle-Bâton", "Freyming-Merlebach", 21, "EV37"],
  ["Muller Jean", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV37"],
  ["Muller Jean", "Savigné", "Freyming-Merlebach", 101, "EV38"],
  ["Muller Jean-Pierre", "Saint-Romain", "Freyming-Merlebach", 116, "EV38"],
  ["Muller Joséphine", "Asnois", "Freyming-Merlebach", 5, "EV38"],
  ["Muller Juliette", "Genouillé", "Freyming-Merlebach", 44, "EV38"],
  ["Muller Louis", "Civray", "Freyming-Merlebach", 33, "EV41"],
  ["Muller Madeleine", "Civray", "Freyming-Merlebach", 33, "EV41"],
  ["Muller Marie", "Civray", "Freyming-Merlebach", 33, "EV41"],
  ["Muller Mathilde", "Civray", "Freyming-Merlebach", 33, "EV41"],
  ["Muller Michel", "Châtain", "Freyming-Merlebach", 24, "EV39"],
  ["Muller Miclel", "Le Vigeant", "Freyming-Merlebach", 134, "EV39"],
  ["Muller Nicolas", "Savigné", "Merlebach", 339, "EV56"],
  ["Muller Norbert", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV39"],
  ["Muller Othon", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV39"],
  ["Muller Paul", "Civray", "Freyming-Merlebach", 33, "EV41"],
  ["Muller Pierre", "Château-Garnier", "Freyming-Merlebach", 24, "EV40"],
  ["Muller Pierre", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV40"],
  ["Muller Pierre", "Pressac", "Freyming-Merlebach", 91, "EV40", "né le 4/04/1901"],
  ["Muller Pierre", "Pressac", "Freyming-Merlebach", 91, "EV40", "né le 24/06/1913"],
  ["Muller Pierre", "Saint-Pierre-d’Exideuil", "Freyming-Merlebach", 113, "EV40"],
  ["Muller Pierre", "Civray", "Freyming-Merlebach", 33, "EV41", "né le 21 septembre 1880"],
  ["Muller Pierre", "Civray", "Freyming-Merlebach", 33, "EV41", "né le 25/08/1911"],
  ["Muller Sophie", "Blanzay", "Freyming-Merlebach", 11, "EV40"],
  ["Pawlak Elise", "Anché", "Freyming-Merlebach", 2, "EV42"],
  ["Pfeiffer Angeline", "Blanzay", "Freyming-Merlebach", 11, "EV43"],
  ["Pfeiffer Catherine", "Civray", "Freyming-Merlebach", 34, "EV43"],
  ["Pfeiffer Georges", "Champniers", "Freyming-Merlebach", 20, "EV43"],
  ["Pfeiffer Henriette", "Champniers", "Freyming-Merlebach", 20, "EV43"],
  ["Pfeiffer Joseph", "Mauprévoir", "Freyming-Merlebach", 67, "EV43"],
  ["Pfeiffer Léon", "Champniers", "Freyming-Merlebach", 20, "EV43"],
  ["Pieper Catherine", "Payroux", "Freyming-Merlebach", 85, "EV10"],
  ["Pieper Fréderic", "La Trimouille", "Creutzwald", 124, "EV10"],
  ["Pister Anne", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV44"],
  ["Pister Catherine", "Châtain", "Freyming-Merlebach", 24, "EV44"],
  ["Pister Cécile", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV44"],
  ["Pister Elise", "Availles-Limouzine", "Freyming", 148, "EV57"],
  ["Pister Jean", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV44"],
  ["Pister Joseph", "Availles-Limouzine", "Freyming", 148, "EV57"],
  ["Pister Joseph Nicolas", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV44"],
  ["Pister Josephine", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV44"],
  ["Pister Marguerite", "Mauprévoir", "Freyming-Merlebach", 67, "EV44"],
  ["Pister Rose", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV44"],
  ["Reeb Charles", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV45"],
  ["Sacksteder Jean-Baptiste", "Pressac", "Freyming-Merlebach", 91, "EV46"],
  ["Schmitt Adélaïde", "Availles-Limouzine", "Freyming-Merlebach", 6, "EV47"],
  ["Schmitt Alexandre", "Le Vigeant", "Freyming-Merlebach", 134, "EV47"],
  ["Schmitt Auguste", "L’Isle-Jourdain", "Freyming-Merlebach", 47, "EV48"],
  ["Schmitt Auguste", "Luchapt", "Freyming-Merlebach", 60, "EV48"],
  ["Schmitt Barbe", "Civray", "Freyming-Merlebach", 34, "EV48"],
  ["Schmitt Catherine", "Civray", "Freyming-Merlebach", 34, "EV48"],
  ["Schmitt Emilie", "Mouterre-sur-Blourde", "Freyming-Merlebach", 74, "EV53"],
  ["Schmitt Henri", "Mauprévoir", "Freyming-Merlebach", 67, "EV49"],
  ["Schmitt Jean", "Civray", "Freyming-Merlebach", 34, "EV49", "né le 23 janvier 1885"],
  ["Schmitt Jean", "Civray", "Freyming-Merlebach", 34, "EV49", "né le 03/10/1916"],
  ["Schmitt Jean", "Civray", "Freyming-Merlebach", 34, "EV49", "né le 27 mai 1898"],
  ["Schmitt Louise", "Le Vigeant", "Freyming-Merlebach", 134, "EV50"],
  ["Schmitt Marguerite", "Saint-Pierre-d’Exideuil", "Freyming-Merlebach", 113, "EV51"],
  ["Schmitt Marie", "Civray", "Freyming-Merlebach", 34, "EV51"],
  ["Schmitt Marie", "Mauprévoir", "Freyming-Merlebach", 67, "EV51"],
  ["Schmitt Mathieu", "Mauprévoir", "Freyming-Merlebach", 67, "EV52"],
  ["Schmitt Mathilde", "Champniers", "Freyming-Merlebach", 20, "EV52"],
  ["Schmitt René", "Savigné", "Freyming-Merlebach", 101, "EV53"],
  ["Schmitt Rosalie", "Millac", "Freyming-Merlebach", 68, "EV53"],
  ["Schmitt Walpurga", "Coulombiers", "Freyming-Merlebach", 37, "EV53"],
  ["Schmitt · prénom non précisé", "Civray", "Freyming-Merlebach", 34, "EV52"],
  ["Walter Alfred", "Joussé", "Freyming-Merlebach", 49, "EV23"],
  ["Walter Georges", "Joussé", "Freyming-Merlebach", 49, "EV24"],
  ["Walter Odile", "Joussé", "Freyming-Merlebach", 49, "EV24"]
];
const evacPeriod=k=>S[k].url.includes('1940-1944')?'1940–1944':'1939–1940';
const evacPage=k=>S[k].url.split('#page=')[1];
function evacMatches(q){
 const terms=fold(q).replace(/leydinger/g,'leidinger').trim().split(/\s+/);
 return evacuation.filter(([who,where,from,box,k,note=''])=>{
   const full=fold([who,where,from,'22 W '+box,evacPeriod(k),note].join(' '));
   return terms.every(w=>/^\d+$/.test(w)?full.split(/\D+/).includes(w):full.includes(w));
 });
}
function evacResults(q=''){
 const rows=evacMatches(q);
 const total=rows.length;
 if(!total)return '<p role="status">Aucune mention dans cette sélection. Essaie un nom seul ou une autre orthographe.</p>';
 return `<div class="evac-total" role="status">${total} mention${total>1?'s':''} sur ${evacuation.length} · Ouvrir la page de l’index</div>
 <div class="evac-list" tabindex="0" role="region" aria-label="Dossiers des évacués">${rows.map(([who,where,from,box,k,note])=>
   `<a href="${e(S[k].url)}" target="_blank" rel="noopener noreferrer">
     <span><b>${e(who)}</b>${note?' · '+e(note):''}<small>${e(from)} → ${e(where)}</small></span>
     <span>22 W ${box}<small>${evacPeriod(k)} · p. ${evacPage(k)}</small></span>${ic('external')}
   </a>`).join('')}</div>`;
}
function evacIndex(){
 return `<label class="find mt">${ic('search')}<input type="search" autocomplete="off" id="evac-query" placeholder="Nom, commune ou cote" aria-label="Filtrer les évacués"></label>
 <div id="evac-results">${evacResults()}</div>`;
}

dossiers.civray={
 title:'De Merlebach à Civray en 1939',subtitle:'Où chercher les familles d’Yvette et de Lucien au moment de l’évacuation de la Moselle ?',
 ids:[5,6,12,13],side:'both',letters:[16],
 paths:[
  ['Dans les cartons de la Vienne',[[9,'Chercher par nom ou par lieu'],[0,'Yvette et Lucien'],[4,'Les communes d’accueil'],[1,'Les recensements'],[2,'Les cotes de Civray'],[3,'Montmorillon']]],
  ['Les noms de la famille',[[6,'Walter, Breyer et Leidinger'],[10,'Thollet et La Trimouille'],[5,'Les Kupper'],[11,'Les Bonhomme et les Pfeiffer'],[12,'Les Pister'],[13,'Les Schmitt et les Muller'],[7,'Les Pieper'],[8,'Le retour en Moselle']]]
 ],
 sections:[
 ['Onze ans et trois ans','Joe Rohr rapporte que le 1ᵉʳ septembre 1939, les habitants de Merlebach sont évacués vers Civray, dans la Vienne. Yvette Breyer a onze ans. Lucien Leydinger vient de fêter ses trois ans, deux jours plus tôt. Le récit retrace le déplacement de la commune. Le trajet personnel des deux enfants et de leurs parents reste inconnu.',['EV1','EV4','BR2','LY3']],
 ['Les noms des habitants','Pour retrouver les foyers, on aurait envie d’ouvrir les listes du recensement. Le Cercle généalogique de la Moselle signale une lacune dans les fonds départementaux de la série M pour 1918–1940. Des exemplaires communaux ont pu subsister. À Poitiers, le guide des Archives de la Vienne signale sous la cote 4 M 1206 un tableau des communes mosellanes évacuées avec les noms des habitants.',['EV2','EV3']],
 ['Les dossiers de Civray','Le répertoire décrit 1 214 dossiers de Merlebach avant l’armistice, toutes communes d’accueil confondues. La base nominative décrite dans le guide porte sur les chefs de famille, les femmes sous leur nom d’épouse. À Civray, les foyers Breyer se cherchent dans les cartons 22 W 32 puis 22 W 204. Pour Leydinger, il faut consulter 22 W 33 puis 22 W 205. La cote 22 W 403 concerne la commission cantonale. Aucun dossier individuel des deux familles n’a encore été identifié.',['EV2','EV5']],
 ['Une seconde commune dans la Vienne','Le nom Leydinger apparaît aussi parmi les naissances de Montmorillon dans la période 1916–1940. Cette plage couvre bien plus que l’évacuation. Pour vérifier une éventuelle présence en 1939, le répertoire donne notamment les cotes 22 W 72 et 22 W 270.',['EV6','EV2']],
 ['Où sont allés les habitants de Merlebach ?','Benoît Charenton relève dans les listes de la Vienne 3 138 habitants de Merlebach, dont 1 280 à Civray. Une partie des autres familles est répartie dans le sud de l’arrondissement de Montmorillon. Il faut donc étendre la recherche à toutes les communes d’accueil. Les deux index nominatifs de la série 22 W permettent de repérer les dossiers à consulter.',['EV20','EV21','EV7','EV12']],
 ['Nicolas Kupper à deux adresses','En 1939 et 1940, le nom de Nicolas Kupper apparaît à Civray et à Saint-Romain. Dans les deux cas, le lieu d’origine est Freyming-Merlebach. Le père de Marie aurait alors 67 ou 68 ans. Un autre Nicolas Kupper, né à Merlebach le 25 décembre 1910 et mort le 27 mars 1975, aurait eu une trentaine d’années. Les dossiers 22 W 33 et 22 W 116 permettraient de vérifier s’il s’agit de lui, d’un seul homme ayant changé de commune ou d’homonymes. À Saint-Romain, on trouve aussi Joséphine et Paul Kupper et une Anne Breyer. Une autre ligne au nom d’Anne Breyer renvoie au Vigeant.',['EV7','EV8','EV13','EV14','BR14','KP2','KP11']],
 ['Jean à Thollet et Sophie à Pressac','Les deux index de 1939 à 1944 ne donnent pas Leydinger avec un y. Sous la graphie Leidinger, Jean et Sophie viennent de Freyming-Merlebach. Jean est à Thollet, Sophie à Pressac où figure aussi Mathilde Breyer. À Joussé, Alfred, Georges et Odile Walter viennent également de Freyming-Merlebach. L’index est établi au nom du chef de famille. L’absence de Lucien, d’Émile et de Rose ne permet pas de savoir où ils ont passé ces mois.',['EV9','EV11','EV24','EV12','EV17','EV18','EV7']],
 ['Deux Pieper dans la Vienne','Catherine Pieper, originaire de Freyming-Merlebach, est inscrite à Payroux. Fréderic Pieper vient de Creutzwald et figure à La Trimouille. La liste ne fournit ni âge ni second prénom. On ne peut pas identifier cet homme à Willy sur ce seul indice.',['EV10','EV15','EV16']],
 ['En juillet 1946, le voyage en sens inverse','Maurice Bailly, maire de Civray, se rend à Merlebach pour l’inauguration de la rue de Civray. Les Archives de la Vienne décrivent trois photographies conservées dans la collection Ginette Marrant. Elles gardent la trace du lien entre les deux communes. Aucune personne de la famille n’y a été identifiée.',['EV19']],
 ['Les noms retrouvés dans les deux index','Cette sélection rassemble 131 mentions de 21 noms de famille dans 30 communes d’accueil. Les deux index couvrent 1939–1940 et 1940–1944. Chaque ligne mène à la page du répertoire où figure la cote du carton. Il faut ensuite consulter le dossier pour savoir qui vivait sous le même toit. Un même nom peut revenir plusieurs fois. La présence dans cette liste ne prouve aucune parenté.',['EV21','EV7','EV12']],
 ['Deux Leidinger à Thollet','Jean vient de Freyming-Merlebach et Mathilde de Creutzwald. Les deux lignes renvoient à Thollet, dans le carton 22 W 121. Un autre habitant de Creutzwald, Charles Leidinger, figure à La Trimouille. Charles Jacques Leydinger, époux d’Emma Houllé, y a-t-il séjourné ? Il meurt à Creutzwald en 1999. Soixante ans séparent ces mentions. Pour Sophie, inscrite à Pressac, on pourra chercher si le dossier mentionne son nom de naissance, Porta, et son mariage à Schœneck en 1927.',['EV9','EV16','EV17','EV18','LY25','MV13','LY13','CB2','MID1']],
 ['Un carton pour Blanzay','Au même numéro, 22 W 11, on trouve Angeline Pfeiffer, Paul Kupper et trois Bonhomme, Catherine, Nicolas et Pierre. Les cinq lignes donnent Freyming-Merlebach comme commune d’origine. Paul Kupper apparaît aussi à Saint-Romain. Barbe Bonhomme figure à la fois à Civray et à Saint-Pierre-d’Exideuil. Ces doublons apparents pourraient correspondre à des déplacements ou à deux personnes portant les mêmes nom et prénom.',['EV43','EV8','EV26','EV27']],
 ['Six Pister à Availles-Limouzine','Anne, Cécile, Jean, Joseph Nicolas, Josephine et Rose figurent tous les six au numéro 22 W 6, comme Pierre Carreau. Le répertoire suivant distingue Élise et Joseph Pister au numéro 22 W 148. Il donne Freyming pour commune d’origine, là où le premier répertoire écrivait Freyming-Merlebach. En septembre 1939, Robert Joseph Pister, futur époux d’Anne Rose Leydinger, n’avait que dix ans. Son nom est à chercher parmi les enfants rattachés à un foyer.',['EV44','EV28','EV57','EV21','LY59','PI1','PI2']],
 ['Trois Jean Schmitt à Civray','Dans le carton 22 W 34, trois hommes portent le même nom et viennent tous de Freyming-Merlebach. Une observation les distingue. Le premier est né le 23 janvier 1885, un autre le 3 octobre 1916 et le dernier le 27 mai 1898. À Pressac, deux Pierre Muller se distinguent par leurs naissances de 1901 et 1913. Deux autres Pierre Muller, nés en 1880 et 1911, figurent à Civray.',['EV49','EV40','EV41']]
 ]};

function dossierLink(key, label='', section) {
  const d=dossiers[key];
  return `<button class="member" data-dossier="${key}" ${section===undefined?'':'data-section="'+section+'"'}>
    ${ic('book')}<span><b>${e(label||d.title)}</b><small>${e(label?d.title:d.subtitle)}</small></span>${ic('next')}</button>`;
}

function dossierLinks(id) {
  const keys=Object.keys(dossiers).filter(key=>dossiers[key].ids.includes(id));
  return keys.length ? `<div class="group"><div class="hint">Histoires et parentés</div>${keys.map(k=>dossierLink(k)).join('')}</div>` : '';
}

function dossierResults(terms) {
  return Object.entries(dossiers).flatMap(([key,d])=>{
    const matches=text=>terms.every(t=>fold(text).includes(t));
    if(matches(d.title+' '+d.subtitle))return [dossierLink(key)];
    return d.sections.flatMap(([label,body],i)=>matches(label+' '+body)?[dossierLink(key,label,i)]:[]);
  });
}

let familySide='all';
const covers={riedseltz:'lorraine',beauraing:'lorraine',moyeuvre:'metier-3',sarre:'metier-13',siersthal:'metier-5',parentsrose:'lorraine',yvette:'W03-01',breyer:'metier-13',chantal:'reumaux',walter:'mine',liliane:'metier-14',juvelize:'metier-15',crouvoisier:'metier-8',hubsch:'metier-6',altenstadt:'metier-7',
 pieper:'W07-05',atelier:'W07-01',muller:'metier-3',famille:'W01-01',memoire:'W04-01',originesbreyer:'metier-5',originesleydinger:'metier-4',bonhomme:'metier-17',fratries:'metier-12',civray:'lorraine'};
const coverCredit=src=>src==='reumaux'?'Alain meier · CC BY-SA 4.0':/^(metier|mine|lorraine)/.test(src)?'Illustration IA':'Fonds familial';
// Same treatment for every family: closest generation first, then alphabetical order.
const nearest=d=>Math.min(...d.ids.map(id=>P[id].generation));
const dossierOrder=()=>Object.keys(dossiers).sort((a,b)=>nearest(dossiers[a])-nearest(dossiers[b])||dossiers[a].title.localeCompare(dossiers[b].title,'fr'));

function dossierGrid() {
  const shown=dossierOrder().filter(k=>familySide==='all'||dossiers[k].side==='both'||(dossiers[k].side||([4,5].includes(branches[dossiers[k].ids[0]])?'father':'mother'))===familySide);
  return `<section class="kin">
    <div class="kin-head"><p>Les frères et sœurs, les oncles et les tantes ont aussi leur histoire. Chaque récit renvoie aux sources et signale les parentés à vérifier.</p>
      <div class="seg">${[['all','Tout'],['mother','Côté Chantal'],['father','Côté Gérard']].map(([side,label])=>
        `<button data-side="${side}" class="${side===familySide?'active':''}" aria-pressed="${side===familySide}">${label}</button>`).join('')}</div>
    </div>
    <div class="trio mt">${shown.map(key=>{
      const d=dossiers[key],src=covers[key]||'lorraine';
      return `<button class="tile" data-dossier="${key}">${img(src,'','loading="lazy"')}
        <span class="cap"><b>${e(d.title)}</b><span>${e(d.subtitle)}</span><small>${d.research?'Parenté à vérifier · ':''}${coverCredit(src)}</small></span></button>`}).join('')}</div></section>`;
}

// Raccourcis vers les images consultables chez leurs dépositaires.
const illustrations={
  VSO3:'Voir Marguerite et son fils',VSO7:'Reconnaître les sept enfants',VSO8:'Voir l’autoportrait de Charles',VSO9:'Voir Jean-Louis dans son atelier',
  SC23:'Lire la reconnaissance de Nicolas',SC24:'Lire la naissance de Jean',SC27:'Lire la rectification du nom',
  GA1:'Naissance en 1820', GA2:'Décès en 1854', SC30:'Le baptême de Louise', OBR1:'Le baptême de Marie Madeleine',
  RW27:'La sépulture d’Agnès', RW28:'Catherine, veuve de Jacques', NL2:'La fiche de La Haye',
  JO9:'Les sept enfants, au milieu de la page 198', JO10:'Le titre de la liste de bronze',
  RW3:'Voir le baptême de 1716',RW4:'Voir le baptême de Jean Frédéric',RW5:'Lire le nom de Catherine Rohr',
  WX1:'Lire le mariage n° 7 dans l’index',WX5:'Voir les Wachs au n° 8097',WX4:'Lire les quatre noms au n° 8085',
  VSO6:'Découvrir l’avant-propos du livre',VSO2:'Voir le portrait de Nicolas',VSO5:'Voir le portrait de famille',
  BT1:'Lire le mariage de 1660', BT6:'Voir la sépulture de Catherine', BT7:'Lire le mariage d’Apolline', BT8:'Déchiffrer Hornung',
  SC9:'Lire la naissance de Marguerite', SC10:'Voir les parents de Charles', SC12:'Voir les parents de Louise', MO1:'Lire l’annuaire de 1927',
  BG43:'Voir le baptême de 1707',KA1:'Lire l’acte de 1859', KA7:'Voir le mariage de 1831', KM1:'Naissance de Catherine',KM3:'Le ménage Metz–Rimlinger',
  VA1:'Lire les noms des parents de Nicolas',VA2:'Voir les marques et signatures',WR1:'Naissance à Seingbouse',WR3:'Les deux employés du moulin',WR7:'Voir le père et le fils',WR8:'Le décès de Gaspard', BG42:'Voir le mariage de 1725',
  FI16:'Voir le résultat du mariage', FI17:'Comparer les autres Walter', LY66:'Voir les naissances Walter', EV22:'Anny à Joussé',
  MH11:'Les Walter dans l’arbre Thisse',LY49:'La table de Freyming',SM1:'Chercher Mohr de 1893 à 1902',SM2:'Chercher Mohr à partir de 1903',AE1:'La liste des incorporés de force', LY51:'Lire l’avis de Robert',LY52:'Lire la fiche militaire',LY53:'Voir la déclaration de Margaretha',LY6:'Lire l’avis d’Herbert',LY4:'Lire l’avis de Patrick',
  EV19:'Les trois photographies de 1946',EV9:'Les Leidinger dans la Vienne',EV8:'Les dossiers Kupper',EV10:'Les deux Pieper',EV7:'Les foyers Breyer',
  CF29:'Voir la liste du train n° 55',CF34:'Lire la naissance d’Anne à Riedseltz',PET1:'La table de Petersbach',PET2:'Les deux frères déclarent le décès',PET3:'Lire la première page du mariage',PET4:'Lire la suite du mariage',
  SIE8:'Naissance de Catherine Kling, 1818',SIE10:'Décès du charpentier de Siewiller',SIE11:'Le mariage Kling et Gossé',SIE13:'Naissance de Marguerite en 1814',
  SIE2:'Naissance de Nicolas en 1839',SIE3:'Mariage de Georges et Catherine en 1837',
  AN5:'Décret de Guillaume et Juliette',AN6:'Décret de Marie',LY46:'Lire l’avis de 2015',JO3:'Voir Rose dans le Journal officiel',LY44:'Contrôler le décès de 1935',MH8:'Index au nom de Guillaume',MH9:'Index au nom de Marie',LY38:'Voir Irène dans la table', MH1:'Rechercher la notice d’Yvette', MH2:'Lire l’extrait du Journal officiel', CH25:'Lire l’acte d’Alphonse', CH26:'Voir la première Élisabeth', BR20:'Voir le mariage dans la marge', BR25:'Voir les signatures de 1884', KP1:'Lire l’acte du 6 août 1872',
  LY26:'Voir Leidinger en 1879', LY23:'Comparer la signature de 1904', LY32:'Voir la marque du père', LY36:'Lire le décès de 1871',
  PI3:'Portrait d’Alain Pister, page 2', LY77:'Portrait de Mariette à 90 ans', VH12:'Voir le mariage de 1713', VH8:'Comparer les deux baptêmes', VH1:'Le mariage de 1763', VH2:'Le baptême de Marie Cécile',
  MAG2:'Voir les deux faces de la carte', LY33:'Lire le bulletin de Hochwald',
  MIN4:'L’école Sainte-Barbe vers 1920–1930', MIN5:'Le puits dans les années 1920',
  PP9:'Portrait d’Albert', PP10:'Portrait de Monique', PP12:'Portrait de Micheline',
  MD17:'Lire la rectification de 1872', MD6:'Les deux actes côte à côte'
};
function iconography(key,refs){
  return refs.filter(code=>Object.hasOwn(illustrations,code) &&
      (!code.startsWith('PP')||key==='atelier'&&refs.includes('PP12')&&refs.includes('PP9')) && S[code]?.url)
    .map(code=>`<a class="doclink" href="${e(S[code].url)}" target="_blank" rel="noopener noreferrer">${ic('camera')}${e(illustrations[code])}${ic('external')}</a>`).join('');
}
function lineageGuide(d){
  if(!d.paths)return '';
  return `<div class="lineages" id="lineages">
    <h3>${d===dossiers.civray?'Sur les traces des évacués':'De génération en génération'}</h3>
    <p class="sm">${d===dossiers.civray?'Retrouve les dossiers et les communes d’accueil dans les deux index.':'Choisis une génération pour lire le récit et voir ses sources.'}</p>
    ${d.paths.map(([label,rows],i)=>`<details ${i===0||i===1&&d.ids[0]===6?'open':''}>
      <summary>${e(label)}</summary>
      <ol>${rows.map(([index,relation])=>`<li><button data-jump="${index}">
        <span><small>${e(relation)}</small><b>${e(d.sections[index][0])}</b></span>${ic('down')}
      </button></li>`).join('')}</ol>
    </details>`).join('')}
  </div>`;
}
const passagesDirects={
  treize:['riedseltz',0],bassel:['riedseltz',1],kopp:['riedseltz',2],mathilde:['riedseltz',3],
  ingolsheim:['riedseltz',4],deuxkopp:['riedseltz',5],oblat:['riedseltz',6],cleebourg:['riedseltz',7],
  messidor:['originesbreyer',33],meunierkling:['originesbreyer',34],beitz:['originesbreyer',35],neuwiller:['originesbreyer',36],
  fratriecl:['liliane',0],sylvain:['liliane',9],convoi:['liliane',10],hubert:['liliane',11],beringer:['liliane',12],odette:['liliane',13],alois:['liliane',14],cheminot:['liliane',15],
  deuxeugene:['crouvoisier',6],
  elisabethfalck:['beauraing',0],defesche:['beauraing',1],defeche:['beauraing',2],blin:['beauraing',3],baronville:['beauraing',4],
  winenne:['beauraing',5],vouziers:['beauraing',6],bartiaux:['beauraing',7],walravens:['beauraing',8],joine:['beauraing',9],
  kling:['originesbreyer',29], gosse:['originesbreyer',30], margueritekling:['originesbreyer',31], petersbach:['originesbreyer',32],
  houlle:['fratries',23], brambauer:['fratries',24], guenviller:['fratries',25], deuxnaissances:['fratries',26],
  septenfants:['originesleydinger',40], jeanstiring:['originesleydinger',41], margaretamohr:['originesleydinger',42],
  schwarzenholz:['originesleydinger',43], weis:['originesleydinger',44], leinenbach:['originesleydinger',45],
  gaudron:['originesleydinger',46], deuxfamilles:['originesleydinger',47], adamwalter:['originesleydinger',48], eguenet:['originesleydinger',49],
  lesdeuxmeres:['siersthal',49], hottviller:['siersthal',50], oberbronn:['siersthal',51],
  porta:['fratries',20], ritchen:['fratries',21], hoffmann:['fratries',22], enfantmohr:['fratries',15],
  ensheim:['parentsrose',10], mariageswalter:['parentsrose',11], lahaye:['moyeuvre',9], versdefamille:['moyeuvre',10],
  metzlambach:['siersthal',41], wecker:['siersthal',42], tanneur:['siersthal',43], mathiaswecker:['siersthal',44],
  rohr:['siersthal',45], piette:['siersthal',46], spiesen:['siersthal',47], zimmer:['siersthal',48],
  rectificationbodot:['originesleydinger',38], barthelemy:['originesleydinger',39],
  agneswecker:['siersthal',40], jumeaux:['siersthal',37], lore:['siersthal',38], far:['siersthal',39],
  nicolasschmitt:['moyeuvre',1], zelzate:['moyeuvre',2], noce:['moyeuvre',3], rosiers:['moyeuvre',4],
  autoportrait:['moyeuvre',5], trevisse:['moyeuvre',6], albumschmitt:['moyeuvre',8],
  wachs:['siersthal',31], vacher:['siersthal',32], denis:['siersthal',33],
  lohre:['siersthal',34], michellohre:['siersthal',35], wax:['siersthal',36],
  martinschmid:['originesleydinger',37],
  hornung:['siersthal',29], lespingier:['siersthal',30],
  bodot:['originesleydinger',31], folkling:['originesleydinger',32], louisewalter:['originesleydinger',33],
  temoins:['originesleydinger',34], eugene:['originesleydinger',35], verreriesophie:['originesleydinger',36],
  apolline:['siersthal',28], margueriteschmitt:['originesleydinger',30],
  schmitt:['originesleydinger',25], arnoul:['originesleydinger',26], bodo:['originesleydinger',27],
  pflugscheid:['originesleydinger',28], puettlingen:['originesleydinger',29],
  bitche:['siersthal',17], baptemes:['siersthal',26], hanviller:['siersthal',27],
  everhard:['sarre',23], klas:['sarre',24],
  homonymes:['sarre',20], burtin:['sarre',21], wadgassenbreyer:['sarre',22],
  beeden:['sarre',12], doublenoce:['sarre',13], kurtz:['sarre',14], reppert:['sarre',15], lengefeld:['sarre',16], huppert:['sarre',17], fischer:['sarre',18], wadgassen:['sarre',19],
  mariette:['fratries',18], ajdnik:['fratries',19],
  parentsguillaume:['sarre',0], karl:['sarre',1], annebreyer:['sarre',2], heerlen:['sarre',3], holz:['sarre',5],
  josephine:['sarre',6], forster:['sarre',7], berus:['sarre',9], trunzler:['sarre',10], mang:['sarre',11],
  sacksteder:['originesleydinger',24],
  kieffer:['originesleydinger',19], possert:['originesleydinger',20], cordonnier:['originesleydinger',21], simon:['originesleydinger',22], crauser:['originesleydinger',23],
  catherinerimlinger:['siersthal',23], heimsbrunn:['siersthal',24], lucerne:['siersthal',25],
  parentsemile:['originesleydinger',17], freyming:['originesleydinger',18],
  ormersviller:['siersthal',21], rimlinger:['siersthal',22],
  walster:['bonhomme',11], forbach:['bonhomme',2],
  gaspard:['siersthal',2], metz:['siersthal',3], vax:['siersthal',4], wirig:['siersthal',5],
  moulin:['siersthal',6], matthias:['siersthal',7], huth:['siersthal',11], persem:['siersthal',14],
  meyer:['siersthal',16], meuniers:['siersthal',19], lambach:['siersthal',20],
  georgeswalter:['parentsrose',2], bruder:['parentsrose',3], rinner:['parentsrose',4],
  deuxalfred:['parentsrose',5], mank:['parentsrose',6], jousse:['parentsrose',8],
  kupper:['originesbreyer',23], julie:['originesbreyer',24], vachs:['originesbreyer',26],
  pierrejean:['fratries',1], rene:['fratries',2], carreau:['fratries',3], fratrierose:['fratries',4],
  alain:['fratries',17],
  thisse:['fratries',6], pister:['fratries',7], pawlak:['fratries',8], patrick:['fratries',9],
  gilbert:['fratries',10], mohr:['fratries',11], matricule:['fratries',12], charpentier:['fratries',13],
  verrier:['bonhomme',4], seingbouse:['bonhomme',10], siewiller:['originesbreyer',21],
  evacues:['civray',9],thollet:['civray',10],blanzay:['civray',11],availles:['civray',12],homonymescivray:['civray',13],refugies:['civray',4], ruecivray:['civray',8],
  decrets:['originesbreyer',18], juliette:['originesbreyer',19], hamborn:['originesbreyer',20],
  rose:['originesleydinger',10], irene:['originesleydinger',11], sophie:['originesleydinger',12],
  hewener:['originesleydinger',14], emilepierre:['originesleydinger',15], teterchen:['originesleydinger',16],
  erick:['fratries',14], alfred:['fratries',16], truntzler:['originesbreyer',27], glasdell:['bonhomme',12], mariejeanne:['atelier',8], associes:['atelier',9]
};
function passageLink(key,i){
  const found=Object.entries(passagesDirects).find(([,v])=>v[0]===key&&v[1]===i);
  return found?`<a class="under to-lineages" href="#${found[0]}">Lien vers ce passage ${ic('external')}</a>`:'';
}
function dossier(key,section) {
  const d=dossiers[key];
  const body=d.sections.map(([label,body,refs,photos],i)=>
    `<section id="passage-${i}" class="passage">
       <h3>${e(label)}</h3><p>${e(body)}</p>
       ${photos?`<div class="prints">${photos.map(j=>`<button data-photo="${j}" data-from="${key}" data-passage="${i}">${img(gallery[j][0],gallery[j][1])}<small>${e(gallery[j][1])}</small></button>`).join('')}</div>`:''}
       ${key==='originesbreyer'&&i===27?dossierLink('sarre','Lire les indices du mariage de Guillaume'):''}
       ${key==='sarre'&&i===14?'<button class="btn mt" data-show="1383">Les trois chemins jusqu’à Anna</button>':''}
       ${key==='sarre'&&i===15?'<button class="btn mt" data-branch="1383">Les ancêtres de la fille du verrier</button>':''}
       ${key==='sarre'&&i===16?'<button class="btn mt" data-show="88512">Suivre les trois chemins jusqu’à Asmus</button>':''}
       ${key==='sarre'&&i===9?'<button class="btn mt" data-branch="168">Les ancêtres du maître d’école</button>':''}
       ${key==='originesbreyer'&&i===9?dossierLink('siersthal','Découvrir les parents d’André et de Suzanne'):''}
       ${key==='originesbreyer'&&i===12?dossierLink('bonhomme','Continuer la branche Bonhomme'):''}
       ${key==='bonhomme'&&i===4?'<button class="sheet job mt wide" data-job="17">'+art(17,'Évocation d’une verrerie en Lorraine')+'<div><h3>Maître verrier</h3><small>Illustration créée par IA</small></div></button>':''}
       ${key==='siersthal'&&i===31?'<button class="btn mt" data-branch="90">Explorer la famille de Nicolas</button>':''}
       ${key==='originesleydinger'&&i===25?'<button class="btn mt" data-branch="49">Explorer la famille de Marguerite</button>':''}
       ${key==='originesleydinger'&&i===30?dossierLink('moyeuvre','Les deux frères de Marguerite'):''}
       ${key==='originesbreyer'&&(i===22||i===30)?'<button class="btn mt" data-branch="23">Explorer les Pfeiffer et les Kling</button>':''}
       ${key==='siersthal'&&i===42?'<button class="btn mt" data-branch="357">Ouvrir la branche Wecker</button>':''}
       ${key==='siersthal'&&i===50?'<button class="btn mt" data-branch="711">Les ancêtres proposés pour Odile</button>':''}
       ${key==='originesleydinger'&&i===43?'<button class="btn mt" data-branch="25">Ouvrir la branche de Marguerite Mohr</button>':''}
       ${key==='originesleydinger'&&i===40?dossierLink('fratries','Retrouver les six enfants identifiés',11):''}
       ${key==='fratries'&&i===11?dossierLink('originesleydinger','Les sept enfants au Journal officiel',40):''}
       ${key==='originesleydinger'&&passagesDirects.deuxfamilles[1]===i?dossierLink('beauraing','Retrouver Élisabeth et ses enfants en Belgique'):''}
       ${key==='civray'&&i===passagesDirects.evacues[1]?evacIndex():''}
       ${key==='civray'&&i===10?dossierLink('fratries','Sophie Porta, dans la marge du registre',passagesDirects.porta[1]):''}
       ${key==='civray'&&i===12?dossierLink('fratries','La famille d’Anne Rose et Robert',passagesDirects.pister[1]):''}
       ${key==='crouvoisier'&&i===6?dossierLink('liliane','Les Crouvoisier du train n° 55',10):''}
       ${key==='liliane'&&i===11?dossierLink('crouvoisier','Deux naissances n° 7 à Juvelize',6):''}
       ${key==='liliane'&&i===12?dossierLink('riedseltz','Les douze frères et sœurs proposés pour Anne'):''}
       ${key==='riedseltz'&&i===0?dossierLink('liliane','Les sept Crouvoisier du train n° 55',10):''}
       ${expandKin(key,i)}
       ${iconography(key,refs)}
       <details><summary>Sources · ${refs.join(' · ')}</summary>${refs.map(ref).join('')}</details>
       ${d.paths?`<div class="line"><button class="under to-lineages" data-index>↑ ${key==='civray'?'Revenir au sommaire':'Revenir aux générations'}</button>${passageLink(key,i)}</div>`:''}
     </section>`).join('');
  const neighbours={
    sarre:['originesbreyer','siersthal','civray'],siersthal:['originesbreyer','bonhomme','civray'],parentsrose:['originesleydinger','fratries','civray'],
    bonhomme:['originesbreyer','muller','atelier'],originesbreyer:['sarre','bonhomme','breyer','yvette','civray'],originesleydinger:['moyeuvre','fratries','walter','chantal','civray'],fratries:['originesleydinger','chantal','walter','civray'],
    breyer:['originesbreyer','yvette','atelier'],walter:['originesleydinger','chantal','civray'],
    riedseltz:['liliane','juvelize','hubsch'],liliane:['riedseltz','crouvoisier','juvelize'],beauraing:['originesleydinger','fratries'],civray:['originesbreyer','originesleydinger'],yvette:['originesbreyer','famille','atelier'],atelier:['famille','memoire','pieper'],famille:['yvette','atelier','chantal'],memoire:['atelier','pieper','yvette'],chantal:['walter','liliane','famille'],pieper:['muller','memoire','atelier']};
  const related=neighbours[key]||Object.keys(dossiers).filter(k=>k!==key&&dossiers[k].ids.some(i=>d.ids.includes(i))).slice(0,3);
  // Family photographs are shown whole, on a blurred copy of themselves.
  const cover=covers[key]||'lorraine',print=coverCredit(cover)==='Fonds familial';
  modal(e(d.title),`<figure class="banner${print?' print':''}">${print?img(cover,'','class="haze" aria-hidden="true"'):''}${img(cover,'')}<figcaption>${coverCredit(cover)}</figcaption></figure>
   <div class="reader"><div class="aside">
    ${d.research?`<p class="alert mt">${e(d.warning||'Parentés à vérifier. Les rapprochements proposés restent distincts des liens établis.')}</p>`:''}
    ${!d.research&&d.ids.some(id=>P[id].hyp)?'<p class="alert mt">Les actes documentent ces familles. Leur rattachement à Liliane Crouvoisier reste à confirmer.</p>':''}
    ${['originesbreyer','breyer'].includes(key)?dossierLink('sarre','Les parents de Guillaume et la famille Trunzler'):''}
    ${key==='sarre'?'<button class="btn mt" data-branch="21">Explorer la branche de Joséphine</button>':''}
    ${key==='originesleydinger'?'<button class="btn mt" data-branch="192">De Falck à Téterchen</button>':''}
    ${key==='originesleydinger'?'<button class="btn mt" data-branch="6">Voir la branche de Lucien</button>':''}
    ${['originesleydinger','fratries','walter'].includes(key)?dossierLink('parentsrose','Georges et Anne, parents probables de Rose'):''}
    ${key==='parentsrose'?'<button class="btn mt" data-branch="6">Voir la branche de Lucien</button>':''}
    ${key==='siersthal'?'<button class="btn mt" data-branch="44">Explorer la famille d’André Kupper</button><button class="btn mt" data-branch="354">Continuer avec les Huth et Meyer</button>':''}
    ${['originesbreyer','bonhomme'].includes(key)?dossierLink('siersthal','Du moulin de Seingbouse au pays de Bitche'):''}
    ${['originesleydinger','chantal','walter'].includes(key)?dossierLink('fratries','Les deux fratries et leurs descendants'):''}
    ${key==='originesbreyer'?'<button class="btn mt" data-branch="5">Voir les sept premières générations</button>':''}
    ${key==='originesbreyer'?dossierLink('bonhomme','Continuer jusqu’aux verriers vers 1590'):''}
    ${key==='bonhomme'?'<button class="btn mt" data-branch="183">Voir l’arbre des Bonhomme</button>':''}
    ${lineageGuide(d)}
    <details class="contents mt" ${small()?'':'open'}><summary>Dans ce dossier · ${d.sections.length} passages</summary>
      ${d.sections.map(([t],i)=>`<button data-jump="${i}">${e(t)} ${ic('down')}</button>`).join('')}</details>
    </div><article>
    <p class="lead">${e(d.subtitle)}</p>
    ${body}
    ${key==='chantal'||key==='walter'?'<button class="btn mt" data-act="story">Le sauvetage de Lucien</button>':''}
    ${related.length?'<h3>Dans la même famille</h3>'+related.map(k=>dossierLink(k)).join(''):''}
    <h3>Dans l’arbre</h3>${d.ids.map(id=>member(P[id])).join('')}
    ${d.letters.length?'<h3>Retrouver les actes</h3>':''}
    ${d.letters.map(i=>`<button class="member" data-letter="${i}">${ic('file')}${e(requests.find(r=>r[0]===i)[2])}${ic('next')}</button>`).join('')}
    <div class="line mt"><button class="pill" data-act="dossiers">Tous les dossiers</button>
    <a class="under" href="#${key}">Lien direct ${ic('external')}</a></div></article></div>`,'story');
  if(section!==undefined)jumpToPassage(section);
}

function jumpToPassage(i){
 const el=$('#passage-'+i);
 if(!el)return;
 if(small())A.querySelector('.contents').open=false;
 const top=A.querySelector('.mhead').offsetHeight;
 A.scrollTop+=el.getBoundingClientRect().top-A.getBoundingClientRect().top-top;
 const title=el.querySelector('h3');
 title.tabIndex=-1;
 title.focus({preventScroll:true});
}
