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
       'Le 26 avril 1946, Marcel Lucas épouse Juliette Breyer à Merlebach, acte n° 27. Il faut relever la naissance de l’épouse dans le corps du mariage pour la comparer à celle de 1924. Ce mariage pourrait alors fournir les noms des deux parents de Juliette.',
       ['BR19','BR2']],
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
    sections: [
      ['Une fratrie proposée par trois arbres',
       'Les arbres de Strauss, jetienne et Karamol proposent dix enfants, Liliane comprise, pour Joseph et Élise. Les deux premiers nomment Lucien comme conjoint. Les dates ci-dessous concernent des personnes retrouvées sous ces noms. L’identité de leurs parents, et donc leur lien avec Liliane, doit être vérifiée pour chacune.',
       ['L3','L4','L5']],
      ['Roger Joseph Crouvoisier',
       'Né à Seltz le 19 août 1924, décédé à Montauban le 11 juillet 1997, n° 530. Seltz et Riedseltz, lieu du mariage de Joseph et Élise, sont deux communes distinctes du Bas-Rhin.',
       ['L5','CF4']],
      ['Marie-Thérèse Élisabeth Crouvoisier',
       'Sa naissance du 5 mars 1931 figure dans la table de Dieuze. Le fichier des décès renvoie au 19 avril 2008 à Cocheren, acte n° 10.',
       ['CF1','CF4']],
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
       'Les trois arbres citent Paul Pierre. Strauss et jetienne donnent Françoise Marie, Karamol inverse les deux prénoms en Marie Françoise. Il faut vérifier cette identité avant de compter une personne de plus. Bernadette Marie-Thérèse, également inscrite à Dieuze en 1939, reste à part.',
       ['L3','L4','L5','CF2']],
      ['Sylvain, le frère cadet dont parle Nicolas',
       'D’après Nicolas, Liliane avait un frère cadet prénommé Sylvain, mort enfant. Aucun des neuf noms proposés par les arbres ne reprend ce prénom. Une image mortuaire, un livret de famille ou un faire-part pourrait donner le nom sous lequel chercher.',
       ['L1','L3','L4','L5']]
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
    ['Le tournant de 1988',
     'Rue de Forbach, Sirene inscrit Yvette Pieper née Breyer dès le 26 octobre 1988 sous le numéro 349 922 526. L’activité de son entreprise, la couverture par éléments, est enregistrée jusqu’au 31 mars 1993. En septembre 1992, son fils Gérard est dit installateur sanitaire dans l’acte de naissance de Nicolas. Cet acte ne précise pas qui l’emploie.',
     ['ENT1','ENT2','ENT6','A']],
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
 ['Le foyer Pieper–Leydinger','Gérard et Chantal se marient le 21 juillet 1979. Sous leurs noms, le document familial réunit Nicolas, Elisabeth, Emilie et Magali. Le tableau de décembre 2014 indique déjà Sohan. Les informations recueillies ensuite sur les enfants de la fratrie figurent dans l’onglet Fratrie de Nicolas.',['B','J1','FAM']]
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
 subtitle:'Guillaume Breyer et Marie Kupper sont les parents les plus probables. En suivant Marie, on peut explorer onze générations, jusqu’à François Bonhomme, père du verrier Didier, né vers 1590 selon deux arbres.',
 ids:[5,10,11,22,23,44,45,46,47,90,91,92,93,182,183,366,367],side:'father',research:true,letters:[8,1,0,18,19,16],
 warning:'Filiation probable. Les 37 fiches qui dépendent de ce lien sont hachurées dans l’arbre. Les générations les plus anciennes proviennent d’arbres à vérifier.',
 paths:[
  ['La piste de Marie Kupper',[[0,'Merlebach · 1928'],[7,'Parents probables d’Yvette'],[8,'Parents de Marie'],[9,'Parents de Nicolas'],[10,'Parents de Suzanne Vachs'],[11,'Parents de Suzanne Wirig'],[12,'Parents de Suzanne Bonhomme']]],
  ['Trois fratries à Merlebach',[[23,'Marie, son frère et ses sœurs'],[24,'Julie Kupper et Jacques Albrecht'],[25,'Les aînés de Nicolas'],[26,'Les quatre Vachs']]],
  ['Guillaume, Marie et leurs enfants',[[18,'5 janvier 1927 · Deux décrets'],[19,'Juliette et Marie'],[20,'À Hamborn · La naissance de Guillaume']]],
  ['Les Pfeiffer de Siewiller',[[8,'Le mariage de 1894'],[21,'Nicolas Pfeiffer, tailleur de pierre'],[22,'Ses parents possibles']]],
  ['Autre couple · Jacques Breyer et Marie Müller',[[1,'Ludweiler · 1924'],[2,'Parents de Jacques'],[3,'Grands-parents de Jacques']]],
  ['La famille de Marie Müller',[[1,'Merlebach · 1897'],[4,'Parents de Marie'],[5,'Parents de Johann'],[6,'Parents de Marguerite Kieffer'],[16,'Parents de Nicolas Kieffer']]],
  ['Du côté de Marie Pierret',[[4,'Merlebach · 1884'],[13,'Parents de Marie Pierret'],[14,'Parents de Pierre Pierret']]],
  ['Les Muller de Gaubiving',[[5,'Merlebach · 1842'],[15,'Parents de Nicolas Müller']]],
  ['Parents possibles de Guillaume · à vérifier',[[20,'Hamborn · 1897'],[27,'Holz, Wadgassen et Freyming'],[28,'Frères et sœurs dans cette hypothèse']]],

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
 ['André Kupper et Suzanne Vachs','Édouard Jacobs remonte du mineur Nicolas à André Kupper, terrassier puis colporteur, né à Siersthal le 5 janvier 1834, et Suzanne Vachs, née à Merlebach le 8 janvier 1841. Il place leur mariage à Merlebach le 12 mai 1859 et leurs décès dans la même commune, le 20 mai 1891 et le 19 janvier 1899. Les dates de cette remontée sont à contrôler dans les registres.',['BR14','KP2','KP4','KP5']],
 ['Nicolas Vachs et Suzanne Wirig','L’arbre Jacobs indique pour Suzanne Vachs un père journalier né à Grossrosseln, le 1ᵉʳ avril 1816, et une mère née à Seingbouse, le 18 septembre 1811. Ils se seraient mariés à Merlebach le 2 mars 1840. Suzanne n’aurait eu que trois ans à la mort de son père, le 27 décembre 1844. Sa mère serait morte le 17 décembre 1878.',['KP5','KP6','KP7']],
 ['Balthasar Wirig et Suzanne Bonhomme','Dans ce même arbre, le père de Suzanne Wirig est meunier. Né à Freyming le 8 septembre 1780, Balthasar aurait épousé Suzanne Bonhomme à Seingbouse le 5 février 1805. Sa mort y est placée le 5 février 1814, neuf ans jour pour jour après le mariage. Suzanne Bonhomme serait née le 18 avril 1783 et morte le 24 février 1825 à Merlebach.',['KP7','KP8','KP9']],
 ['Jean Gaspard Bonhomme et Anne Élisabeth Muller','Le relevé d’Édouard Jacobs donne pour parents à Suzanne Bonhomme Jean Gaspard Bonhomme (1743–1803) et Anne Élisabeth Muller (1746–1787). La prochaine pièce à chercher de ce côté est le baptême de Suzanne. Le nom Muller apparaît souvent à Merlebach. Il ne prouve à lui seul aucun cousinage avec les Muller de Willy.',['KP9']],
 ['Pierre Pierret et Anne Barthel','En 1884, lorsque Marie Pierret épouse Johann Müller, ses parents sont déjà morts. L’acte cite Pierre, maçon, et Anne Barthel, domiciliés en dernier lieu à Ernestviller. L’arbre cdrevici donne à Anne le prénom composé Anne Marie et situe leur mariage à Ernestviller le 23 février 1852. Il place la mort de Pierre le 4 décembre 1874 et celle de sa femme le 25 juin 1876.',['BR24','MP7','MP8']],
 ['Antoine Pierret et Élisabeth Brucker','D’après le même arbre, Antoine, né le 29 juillet 1782 à Ernestviller, épouse le 28 septembre 1812 Élisabeth, née le 2 mars 1789 à Richeling. Du côté d’Anne Marie, il cite Pierre Barthel (1799–1875) et Anne Marie Filliat (1783–1863). Ces filiations attendent confirmation dans les actes.',['MP7','MP8','MP9','MP10']],
 ['Guillaume Muller et Catherine Haag','L’arbre d’Édouard Jacobs situe la naissance de Guillaume à Gaubiving le 4 janvier 1768. Ce charpentier aurait épousé Catherine Haag à Merlebach le 5 août 1806. Catherine y serait née le 17 mars 1780, de Nicolas Haag l’Aîné et d’Anne Élisabeth Lang.',['MP4','MP5','MP6']],
 ['Jean Jacques Kieffer et Ève Schmitt','Selon le relevé Jacobs, le maçon Nicolas Kieffer, fils de Jean Jacques (1748–1828) et d’Ève Schmitt (1750–1812), épouse Anne Marie Esse à Merlebach le 14 mai 1811. Elle serait la fille de Joseph Esse et Catherine Schilling.',['MP11','MP12','BR22']],
 ['Une fiche au nom complet d’Yvette','Dans l’index français de l’état civil de MyHeritage, une notice Marguerite Yvette Breyer associe les années 1928 et 1997 et comporte les rubriques père et mère. Leur contenu est masqué dans l’aperçu. Une deuxième mention concerne un fils né en 1959 et mort en 2016, les années de Gérard. En demandant les Breyer dont la mère s’appelle Marie Kupper, la première réponse porte le nom de Marguerite Yvette, avec les deux mêmes années. Pour valider le lien, il reste à lire les deux noms ensemble sur la fiche complète ou dans un acte.',['MH13','MH1','B','G','MH8','MH9','BR26','FI4','FI5']],
 ['Deux décrets pour un même foyer','Le 5 janvier 1927, Guillaume Breyer, mineur domicilié à Merlebach, figure dans un décret de naturalisations en Alsace-Lorraine. Le même jour, Marie Breyer née Kupper figure dans un décret de réintégrations. Les deux décisions sont à des endroits différents du registre BB/34/458, documents 11 et 8. Les inventaires renvoient exactement au même dossier, le n° 15270 X 26, cote BB/11/9444. Yvette naîtra l’année suivante.',['AN1','AN2','AN3','AN4','AN5','AN6','AN7']],
 ['Juliette, nommée avec son père','Le relevé des Archives nationales donne à Guillaume une fille, Juliette, née le 9 novembre 1924. À Merlebach, sa ligne précède celle d’Yvette dans la table alphabétique. Juliette porte le n° 157. Elle a trois ans lorsque naît Yvette. Une autre enfant, Marie, née en 1921, ressort dans une recherche par le nom des deux époux. C’est une piste encore distincte.',['AN1','AN5','BR2','FI3','BR16']],
 ['De Hamborn à Merlebach','Sur la rive droite du Rhin, Hamborn appartient aujourd’hui à Duisbourg. Le 22 août 1897, date de naissance de Guillaume, le quartier avait déjà son propre bureau d’état civil. Aux archives de Duisbourg, les registres et leurs index annuels constituent le fonds 315. Les pièces complémentaires sont classées dans le fonds 316. Il faut y chercher Guillaume sous les prénoms Guillaume et Wilhelm pour retrouver ses parents.',['AN1','DU1','DU2','DU3']],
 ['Nicolas Pfeiffer, le seul candidat de la table','Le 6 août 1872 à Siewiller, le tailleur de pierre Nicolas Pfeiffer se dit natif du village et âgé de 33 ans. Dans la table de 1833 à 1842, un seul Nicolas Pfeiffer apparaît. Son acte de naissance n° 22 le fait naître le 26 octobre 1839 à cinq heures du soir. Il aurait donc eu 32 ans et neuf mois à la naissance d’Anne Catherine. Pour trancher, il faut son mariage avec Marguerite Reeb. Il n’apparaît pas dans la table de Siewiller de 1863 à 1872.',['KP1','SIE1','SIE2','SIE4','SIE5','SIE6']],
 ['Georges Pfeiffer et Catherine Kling','Le père du Nicolas de 1839 est maçon. Au mariage du 1ᵉʳ février 1837 à Siewiller, Georges est né le 21 décembre 1809 à Weckerswiller, alors dans la Meurthe, et Catherine le 8 novembre 1817 à Siewiller. Leurs parents semblent être Jean Pfeiffer et Catherine Schneider pour lui, Nicolas Kling et Dorothée pour elle. Le nom de Dorothée est difficile à lire. Le rattachement de ce couple au tailleur de pierre reste à confirmer.',['SIE3','SIE2','KP1']],
 ['Paul, Élisabeth, Marie, Marguerite et Julie Kupper','Marie, née en mai 1899, serait la troisième des cinq enfants que le relevé d’Édouard Jacobs attribue à Nicolas Kupper et Anne Catherine Pfeiffer. Paul serait né le 6 février 1895, Élisabeth le 12 décembre 1896, Marguerite le 20 décembre 1901 et Julie le 8 septembre 1905. Paul meurt selon cet arbre en janvier 1943 à Merlebach. Pendant l’évacuation, un Paul Kupper apparaît à Saint-Romain dans la Vienne. Il reste à comparer son âge et son foyer avec ceux du frère de Marie.',['BR12','BR14','KP12','KP13','KP14','KP15','EV8']],
 ['Julie et Jacques à Saint-Avold','La dernière des cinq enfants aurait épousé Jacques Albrecht à Saint-Avold le 4 août 1937. Jacobs indique pour Jacques un baptême à Guerting le 7 juillet 1895 et un décès à Saint-Avold le 9 mai 1968. L’Insee confirme la date et la commune de naissance de Julie ainsi que son décès à Saint-Avold le 21 septembre 1989, acte n° 357. Si la filiation d’Yvette est confirmée, Julie serait sa tante maternelle.',['KP10','KP15','KP16','MH13']],
 ['Pierre, Suzanne et Marie, avant Nicolas','Selon le relevé de Merlebach repris par Édouard Jacobs, André Kupper et Suzanne Vachs perdent deux petites filles en mars 1870. Marie, âgée de huit mois, meurt le 1ᵉʳ et Suzanne, deux ans, le 27. Nicolas, futur mineur, naît en novembre de l’année suivante. Son aîné Pierre, né en avril 1863, est dit pâtre et journalier. À 43 ans, le 24 avril 1906, il aurait épousé Madeleine Becker à Merlebach. Les deux Marie Kupper, celle de 1869 et celle de 1899, appartiennent à deux générations différentes.',['KP4','KP5','KP17','KP18','KP19','KP20','BR12','BR14']],
 ['Quatre naissances chez les Vachs','Après Suzanne née en janvier 1841, le même arbre donne trois autres enfants à Nicolas Vachs et Suzanne Wirig. Élisabeth, née le 6 février 1842, ne vit qu’un jour. Catherine naît le 11 mars 1843 et Pierre le 13 décembre 1844. Leur père serait mort le 27 décembre 1844, deux semaines après la naissance de Pierre. Le dernier acte de l’année à retrouver est donc celui du décès de Nicolas.',['KP5','KP6','KP7','KP21','KP22','KP23']],
 ['Une famille Breyer passée de la Sarre à Freyming','Voici une piste nouvelle pour les parents de Guillaume. Christian Breyer, né à Holz en Sarre le 31 octobre 1858, épouse Joséphine Sabine Truntzler à Wadgassen le 28 octobre 1885. L’arbre de Luca Breyer leur donne des enfants nés à Wadgassen de 1886 à 1888, puis à Falck en 1903 et à Freyming de 1909 à 1915. Entre 1888 et 1903, on ne sait pas où vit le couple. Guillaume naît justement dans cet intervalle, à Hamborn en 1897, avant de devenir mineur à Merlebach. Les dates et le parcours sont compatibles, rien de plus. Aucun document consulté ne nomme Guillaume dans cette famille. Sa naissance à Hamborn, son mariage n° 39 de 1920 ou son dossier de naturalisation donneraient les noms de ses parents.',['LB1','BR4','AN5','DU3']],
 ['Mathilde, Jean, Charles, Anne, Catherine, Paul et Philippe','L’arbre de Luca Breyer attribue huit enfants à Christian et Joséphine. Un premier Jean, né en juin 1887, meurt au mois d’août. Mathilde naît en 1886 et Jean en 1888 à Wadgassen, Charles Jean le 13 juin 1903 à Falck, Anne le 27 février 1907, puis Catherine le 15 novembre 1909, Paul le 18 septembre 1911 et Philippe le 26 août 1915 à Freyming. L’arbre confond Charles Jean avec le Jean mort en 1887. L’Insee confirme les décès de Catherine à Freyming-Merlebach le 24 mai 2000, n° 164, et de Philippe à Boulay le 10 décembre 1994, n° 83. Leur mère Joséphine meurt en 1953 à Emmersweiler, le village natal de Jacques Breyer. Un lien entre les deux familles Breyer reste à chercher.',['LB1','MID1','BR18']]
 ]};

dossiers.originesleydinger={
 title:'Sur les traces de Lucien Leydinger',
 subtitle:'Ses parents sont Émile Pierre Leydinger et Rose Walter. Deux fratries se dessinent autour d’eux. Le lien avec les charpentiers de Falck reste incertain.',
 ids:[6,12,13,3],side:'mother',research:true,letters:[12,17,1,2,16,10],
 paths:[['Le foyer de Lucien',[[0,'Merlebach · 1936'],[1,'Parents de Lucien'],[15,'Naissance d’Émile Pierre à retrouver']]],
        ['Autour de Rose Walter',[[10,'La médaille de Rose'],[11,'Sœur probable de Lucien'],[14,'La famille d’Irène'],[12,'Sœur et mère possibles de Rose'],[13,'Désaccord sur le prénom du père']]],
        ['Les Leidinger de Falck · lien avec Émile inconnu',[[2,'Sainte-Marie-aux-Chênes · 1904'],[3,'Parents de Johann'],[4,'Parents du marié de 1904'],[5,'Parents de Pierre, né en 1848'],[6,'Parents de Pierre, né en 1819'],[9,'Parents du charpentier de Falck'],[16,'Téterchen · de 1676 à 1792']]]],
 sections:[
 ['Lucien Armand Leydinger','L’acte de décès de 2022 identifie Lucien, mineur retraité, né le 30 août 1936 à Merlebach, son épouse Liliane Marguerite Crouvoisier et ses parents Émile Pierre Leydinger et Rose Walter. La table de Merlebach renvoie à la naissance n° 116.',['L9','LY3']],
 ['Émile Pierre Leydinger et Rose Walter','Le mariage n° 50 de Freyming est inscrit deux fois à la date du 22 août 1928. La table indique les époux, sans citer leurs parents. Pour les quatre grands-parents de Lucien, il faut le texte du mariage. Les tables des naissances de Freyming et de Merlebach de 1903 à 1912 n’ont livré aucune Rose ou Rosa Walter. Rose a pu naître ailleurs ou en dehors de ces années.',['LY1','LY2','LY18','LY19','L9']],
 ['Johann Leydinger, né en 1904','Pourquoi examiner cette famille ? Un Johann Leydinger est né le 9 août 1904 à Sainte-Marie-aux-Chênes et mort le 24 juillet 1962 à Freyming. Son acte de naissance n° 52, déclaré le 10 août, porte aussi un mariage à Schœneck en septembre 1927. C’est un autre homme que le mari de Rose. Une éventuelle parenté entre les deux reste à établir.',['LY25','LY20','LY1','GNF']],
 ['Johann Leydinger et Margareta Mohr','Le 2 janvier 1904 à Sainte-Marie-aux-Chênes, l’acte n° 1 réunit le mineur Johann Leydinger et Margareta Mohr, domestique. Elle est née à Püttlingen le 29 septembre 1883. Ses parents sont Jakob Mohr, mineur, et Anna Weis, domiciliés à Pflugscheid. Les deux époux signent. En août, on les retrouve à la naissance de leur fils Johann.',['LY23','LY24','LY25']],
 ['Peter Leidinger et Margaretha Schmitt','À Stiring-Wendel, le 6 juin 1879, le charpentier Peter déclare la naissance de Johann, né le matin à sept heures. Le père signe Leidinger avec un i. Au mariage de 1904, le fils signe Leydinger avec un y. Même date de naissance, mêmes parents. Peter est alors décédé et Margaretha vit à Moyeuvre-Grande. Le mariage des parents le 12 février 1874 indique que Peter est né à Falck le 22 juillet 1848. Margaretha est la fille de Carl Schmitt et de Catharina Arnould.',['LY26','LY23','LY27','LY28']],
 ['Pierre Leidinger et Marguerite Gaudron','Le registre de Falck nomme le nouveau-né Pierre, prénom que le mariage en allemand traduit par Peter. À sa naissance le 22 juillet 1848, ses parents ont chacun 28 ans. Son père est charpentier. Ses parents se sont mariés dans la commune le 6 mars. Marguerite, repasseuse née le 28 mars 1820, y est dite fille de Pierre Gaudron, tisserand, et de feu Angélique Engler.',['LY29','LY30','LY31']],
 ['Pierre Leidinger et Élisabeth Nesler','Le père du petit Pierre de 1848 s’appelle lui aussi Pierre. Sa naissance à Falck, le 3 novembre 1819 à trois heures de l’après-midi, est déclarée le lendemain. Son père, un autre Pierre, est charpentier et a 26 ans. Ne sachant pas écrire, il fait une marque. Le mariage de 1848 donne le nom de sa mère, Élisabeth Nesler, également écrit Nesseler dans les relevés. La date de naissance qu’on y lit, le 4 décembre, diverge de l’acte de 1819.',['LY32','LY30','FL1','FL2']],
 ['Un prénom manque à l’appel','Les tables de Sainte-Marie-aux-Chênes donnent Johann en 1904, Karl Jakob en 1906, Anna en 1910 et Ludwig en 1911. À Roncourt on trouve Franz Adam en 1908. Les relevés de Sainte-Marie entre 1893 et 1912 n’ont pas livré d’Emil Peter. La table ne permet ni d’attribuer tous ces enfants au même couple ni d’y ajouter Émile.',['LY20','LY21','LY22']],
 ['Le frère mineur de Lucien','Le journal montre un frère de Lucien lors du sauvetage d’avril 1962. Pour retrouver son prénom, deux fonds de Saint-Avold pourraient compléter la légende de la photographie. La cote 1351 CAITM concerne les accidents collectifs et les grèves de 1948 à 1983. Les cotes 2228 à 2237 rassemblent les revues de presse des Houillères de 1957 à 2006. La présence d’un dossier sur cet accident reste à vérifier.',['R1','R5','R6']],
 ['Pierre Leidinger et Anne Possert','Quatre charpentiers de père en fils portent le prénom Pierre. Celui qui signe d’une marque en 1819 avait épousé Élisabeth Nesseler à Falck le 26 février 1818. La table écrit Leydinger. Il meurt chez lui à cinq heures du matin le 23 novembre 1871, à 79 ans. Son fils Pierre déclare le décès. Le défunt, veuf, est né à Téterchen. Ses parents sont Pierre Leidinger, lui-même charpentier dans ce village, et Anne Possert.',['LY34','LY35','LY32','LY36','LY37','LY30','LY27']],
 ['La médaille de Rose et ses six enfants','Le 28 juillet 1938, un décret attribue à Rose Walter la médaille de bronze de la Famille française. Son nom figure à la page 9512 du Journal officiel du 10 août 1938, dans la colonne de gauche, entre les familles Levy et Limbach. Elle y est désignée sous le nom de son époux Émile Leydinger à Merlebach, avec six enfants. Lucien allait avoir deux ans. Ce décompte ne donne ni les prénoms des enfants ni l’effectif final de la fratrie.',['JO3','JO4','JO5','JO6','JO7','JO8','MH2','MH4','JO1','JO2','LY3']],
 ['Irène Walter, Leydinger et Hewener','Le 1ᵉʳ juin 1926, à Merlebach, la table porte Irène Walter, n° 74. Juste dessous, les mêmes noms et date sont repris avec le n° 110 et la mention « Rec ». Une Irène Leydinger née le même jour au même endroit meurt à Forbach le 16 février 2015, n° 86. Entre ces deux dates, le 18 avril 1947 à Freyming, les entrées Irène Leydinger et Gauthier Frédéric Jean Hewener renvoient au même mariage n° 37. Gauthier et Irène meurent tous deux un 16 février, à trente et un ans d’intervalle, en 1984 et 2015. L’arbre d’Eric Thisse nomme Irène Hewener née Leydinger comme sœur de Lucien. L’index français associe aussi à Rose Walter un enfant né en 1926 et mort en 2015. L’ensemble rend cette parenté probable. Il faut vérifier dans les actes la reconnaissance et le passage du nom Walter à Leydinger.',['LY38','LY39','LY40','LY41','LY45','LY8','MH3','MH4','MH7','LY1']],
 ['Sophie Walter et la piste Bruder','Dans l’arbre d’Eric Thisse, les fiches de Sophie et de Rose se répondent. Chacune cite l’autre comme sœur et donne une mère née Bruder. La fiche de Rose lui attribue sept enfants, dont Irène. Ces notices viennent d’un seul contributeur. À Merlebach, une Sophie Walter épouse Louis Rinner le 2 juillet 1932, acte n° 33. Pour vérifier qu’il s’agit de la sœur de Rose, il faut comparer les parents des mariées. Le mariage de 1928 est la pièce à lire pour savoir si Bruder est bien le nom de la mère de Rose.',['MH4','MH5','MH3','LY2','LY42','LY43']],
 ['Émile Pierre ou Gilbert Charles Émile ?','L’arbre Thisse présente Gilbert Charles Émile Leydinger, né vers 1907 et mort en 1935, comme père d’Irène, fils d’une Mohr et frère de François Adam Leydinger. La naissance d’un Franz Adam est indexée à Roncourt en 1908. Dans le mariage de 1928 et le décès de Lucien, le prénom du mari de Rose est Émile Pierre. La table des décès de Creutzwald donne Gilbert Charles Émile le 23 mars 1935, acte n° 18. Plus de dix-sept mois séparent ce décès de la naissance de Lucien, ce qui exclut cette paternité. Il faut donc distinguer les deux hommes. La piste Mohr explique pourquoi on examine le foyer de Sainte-Marie-aux-Chênes.',['LY44','MH6','MH4','LY22','LY23','LY1','L9','LY3']],
 ['Irène, Évelyne et André Thisse','La recherche Filae avec Émile Pierre Leydinger et Rose Walter comme parents fait ressortir un seul décès, celui d’Irène, née en 1926. Une recherche par son conjoint Gauthier Hewener conduit à la même notice. L’avis de 2015 nomme sa fille Évelyne Hewener et son gendre André Thisse, ainsi qu’un frère et plusieurs sœurs sans les prénommer. Le nom Thisse est aussi celui du contributeur de l’arbre. On ne connaît pas son lien exact avec eux. Le relevé de Filae peut être celui qu’indexe MyHeritage. La copie du décès d’Irène permettrait de vérifier les noms des deux parents en toutes lettres.',['FI1','FI2','FI5','LY46','LY45','MH3','MH7']],
 ['Et si Émile Pierre était inscrit sous le nom de Mohr ?','Aucun Emil Peter Leydinger n’a été trouvé dans les tables de Sainte-Marie-aux-Chênes entre 1893 et 1912. Une explication reste à tester. Jean Leydinger et Marguerite Mohr se marient le 2 janvier 1904. Un fils né avant cette date aurait pu être déclaré sous le nom de sa mère, puis légitimé par le mariage. Il se trouverait alors à la lettre M et non à la lettre L. Trois vérifications sont possibles, les pages qui suivent la lettre L dans les deux tables des naissances, une mention de légitimation dans l’acte de mariage n° 1 de 1904, et les naissances de Püttlingen, le village de Marguerite. Aucun document ne donne aujourd’hui Émile Pierre comme fils de ce couple.',['SM1','SM2','LY23','LY22','LY56','CB1']],
 ['Avant Falck, les Leidinger de Téterchen','Deux arbres Geneanet prolongent la lignée au-delà du charpentier de Téterchen. Pierre Leidinger, né le 2 février 1750 et mort en février 1792, aurait épousé Anne Petit en 1786, puis Anne Possert en 1787. Gilbert Renard le dit fileur de laine, alors que l’acte de décès de son fils en 1871 le dit charpentier. Son père Simon Étienne, mort le 26 mars 1755, aurait épousé Marguerite Schneider le 9 février 1745. Les deux arbres ne s’accordent pas sur sa naissance, 1718 ou 1721. Chantal Bausmayer remonte ensuite à Pierre (1693-1743), marié à Élisabeth Krauser le 8 février 1718, puis à Albert Leidinger, mort en 1707, et Catherine Poppe, mariés en 1676. Ces générations n’ont pas été contrôlées dans les registres. Elles ne concernent Lucien que si Émile Pierre appartient bien à cette famille.',['CB1','GR1','LY36','LY34']]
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
 ['Trois Suzanne de mère en fille','À partir de Marie Kupper, la piste passe par son père Nicolas, sa grand-mère Suzanne Vachs, puis Suzanne Wirig et enfin Suzanne Bonhomme. Les trois Suzanne seraient nées en 1841, 1811 et 1783. La dernière aurait épousé Balthasar Wirig, meunier, à Seingbouse le 5 février 1805. Leur fille Suzanne aurait eu à peine deux ans à la mort de son père.',['BR12','BR14','KP5','KP7','KP8','KP9']],
 ['Bonhomme ou Guthmann ?','Le 5 février 1765 à Merlebach, Anne Élisabeth Muller épouse Jean Gaspard Bonhomme selon Édouard Jacobs. L’arbre Schweikert donne le même mariage, le même décès le 3 novembre 1803 et un fils Nicolas aux mêmes dates, mais appelle le marié Gaspard Guthmann. Jacobs le décrit comme laboureur et manœuvre. Il recense douze enfants dans ce premier foyer. Suzanne, la dernière, aurait trois ans à la mort de sa mère le 6 janvier 1787. En mai, son père se remarie avec Anne Marie Weber. Leur fille Barbe est donc une demi-sœur de Suzanne dans cet arbre.',['BG1','BG2','BG3','BG4','BG40','KP9']],
 ['Jean Étienne Bonhomme et Anne Élisabeth Walster','Le père de Jean Gaspard serait né à Merlebach le 24 septembre 1699 et y serait mort le 17 juin 1776. Sa femme serait née le 2 janvier 1707 à Großrosseln. Pour leur mariage, deux dates circulent, le 25 septembre 1725 à Forbach et vers 1728. Autre difficulté, le remariage de Jean Étienne en 1747 chez Jacobs s’accorde mal avec le décès de sa première femme en 1758 chez Schweikert. Antoine Rougé situe à Freyming la résidence du curé commun aux deux villages dès 1696. C’est aussi là qu’il faudra chercher les baptêmes.',['BG5','BG6','BG7','BG8','BG41']],
 ['François Bonhomme et Marie Delesse','Deux relevés situent leur mariage au 13 novembre 1682 à Merlebach. François, appelé Frantz, aurait d’abord épousé Marie Noël. Les deux généalogistes lui attribuent une charge d’échevin à l’église. Édouard Jacobs le dit cultivateur et Edel Melin le dit aussi maire en 1682. Les deux s’accordent sur le décès de Marie le 12 mai 1723 et celui de François le 19 février suivant. Leurs années de naissance divergent.',['BG13','BG14','BG35','BG36','BG5']],
 ['Didier, maître verrier de Creutzwald','Les noms de Didier Bonhomme, Dietrich Gutmann et Didier Bonnum désignent, dans les généalogies consultées, le même verrier né à Creutzwald le 3 février 1620. Il aurait épousé Ève Pierre, aussi appelée Stein, vers 1644. Les deux arbres lui attribuent les fonctions de sergent, d’échevin de justice et de maire. Ils donnent le 28 juin 1706 pour sa mort à Ham-sous-Varsberg. Pour Ève, l’un indique ce même jour à Creutzwald et l’autre le 26 juin 1708. Il reste à chercher les deux sépultures.',['BG15','BG16','BG32','BG34']],
 ['Deux Anne dont le nom manque','À la onzième génération en comptant Yvette, les deux arbres nomment François Bonhomme et Anne comme parents de Didier, Georges Pierre et une autre Anne comme parents d’Ève. François et Georges seraient nés vers 1590. Edel Melin donne aussi le métier de maître verrier à François. Les noms de naissance des deux femmes restent inconnus. Leurs fiches distinctes permettent de conserver chaque filiation sans confondre les deux Anne.',['BG15','BG16','BG32','BG33','BG34','BG37']],
 ['Une auberge et la mairie à Merlebach','Dans les deux arbres, le père de Marie Delesse est Étienne, dit Steffen, aubergiste, maître échevin et maire de Merlebach, mort le 23 janvier 1690. Sa femme se prénomme Marie Anne chez Jacobs, Jeanne chez Melin. Les deux donnent Jolivaux comme nom de naissance et le 13 septembre 1694 pour son décès. Ils lui attribuent le même père, Étienne Jolivaux.',['BG14','BG17','BG18','BG21','BG36','BG38','BG39']],
 ['Symon Delesse et Alison Babillon','Les généalogies donnent ce couple pour parents de l’aubergiste. Elles situent sa naissance entre 1600 et 1615. Chez Jacobs, le mariage de ses parents est daté du 15 décembre 1619. Le décalage appelle une vérification. La naissance de Symon placée à Merlebach dès 1580 pose une autre question car Antoine Rougé situe les débuts du village vers 1590. L’historien retrouve un Jean Babillon en 1621 lors de la vente de terrains pour financer une église. Aucun lien avec Alison n’est établi.',['BG17','BG19','BG20','BG38','BG41']],
 ['Nicolas Muller et Anne Élisabeth Mohr','Les parents d’Anne Élisabeth Muller se seraient mariés à Béning-lès-Saint-Avold le 12 février 1737. Le père est donné comme journalier ou comme meunier, né en 1717 ou 1718. Le lieu de naissance de son épouse varie entre Betting et Béning. Dans un arbre, elle serait fille de Sébastien Mohr et de Barbara Büsser. Les dates proposées donneraient environ 55 ans à Barbara à la naissance de cette enfant. La filiation demande une vérification dans les registres.',['BG2','BG4','BG9','BG10','BG11','BG12','BG30','BG31']],
 ['Le moulin de Ditschwiller','Dans l’arbre Schweikert, le métier de meunier réunit trois générations. Jean Pierre Muller, né vers 1647 à Hombourg-Haut, aurait épousé Anne Catherine Kloeckner, originaire de Rosbruck. Leur fils Barthélémy aurait épousé Anne Marie Hamann le 23 janvier 1702 à Seingbouse. Le relevé rattache Barthélémy et son fils Nicolas au moulin de Ditschwiller, à Cocheren. Les décès d’Anne Marie et de Barthélémy sont situés à Béning, en 1752 et 1765.',['BG11','BG24','BG25','BG26','BG27']],
 ['Une piste commune à Willy et à Yvette','Dans la liste familiale de Willy, Pierre Hamann, laboureur et maire de Seingbouse, et Anne Catherine Becker sont les parents de Jean Pierre Hamann. Dans la piste d’Yvette, un Pierre Hammen, également laboureur et mort en 1717 à Seingbouse, et Anne Catherine Becker sont les parents d’Anne Marie. Les deux généalogies nomment Adam Becker et Marguerite Michel pour parents d’Anne Catherine. Les années de naissance divergent. Si les baptêmes confirment qu’Anne Marie et Jean Pierre sont frère et sœur, les deux branches se rejoindraient. Les fiches restent distinctes en attendant.',['E','BG25','BG28','BG29']],
 ['Johann Mathias Wahlster et Anna Margaretha Maquiné','Pour la mère de Jean Gaspard, les relevés passent de Walster à Wahlster. L’arbre Schweikert donne comme parents Johann Mathias, né vers 1670 à Schwalbach et mort le 23 avril 1730 à Großrosseln, et Anna Margaretha, née vers 1675. Son nom apparaît sous deux formes, Maquiné et Mackiné. C’est le baptême de leur fille à Großrosseln en 1707 qui permettrait de contrôler ce couple.',['BG6','BG8','BG22','BG23']],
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
  ['Les générations récentes',[[6,'Irène et Gauthier Hewener'],[7,'Anne et Robert Pister'],[8,'Elfriede et Herbert Pawlak'],[9,'Patrick et Kalidja']]],
  ['Vérifier la piste Mohr',[[10,'Gilbert · 1934 ou 1907 ?'],[11,'Les enfants de Jean et Marguerite'],[12,'La fiche du mineur'],[13,'Le décès du charpentier']]]
 ],
 sections:[
 ['Six enfants en 1938, sept dans l’arbre','Dans le Journal officiel de 1938, Rose Walter, épouse d’Émile Leydinger à Merlebach, reçoit la médaille de bronze de la Famille française pour six enfants. L’arbre d’Eric Thisse réunit Irène, Pierre, René, Lucien et trois femmes nées Leydinger, connues sous les noms de Carreau, Pawlak et Pister. Une naissance plus tardive pourrait expliquer le septième enfant. Le décret ne donne aucun prénom.',['JO3','JO4','MH10','L9']],
 ['Pierre Jean Leydinger, le 1ᵉʳ novembre 1928','Soixante et onze jours après le mariage d’Émile et Rose, la table de Freyming inscrit Pierre Jean Leydinger au n° 248. À la recherche d’un fils de Rose Walter, l’index français sur MyHeritage fait ressortir un Pierre Jean né en 1928. L’arbre Thisse cite un Pierre, sans date. À Freyming, un Pierre Jean Leydinger épouse Marie Rose Moser le 4 novembre 1949, acte n° 104. Si le marié est bien le nouveau-né de 1928, il venait d’avoir 21 ans depuis trois jours. Ces deux actes permettraient de vérifier ses parents.',['LY1','LY2','LY49','MH14','MH4','MH10','LY15','LY16']],
 ['Qui retrouve Lucien à sa sortie de la mine ?','Le journal montre un frère mineur de Lucien en avril 1962, sans le prénommer. En plus de Pierre, l’arbre donne un frère appelé René. À Merlebach, Émile René Leydinger figure au 16 décembre 1931, n° 242. Il meurt à L’Hôpital le 9 août 1982. À Freyming, René Louis Leydinger apparaît le 5 juillet 1937. Il meurt à Forbach le 16 février 2017, acte n° 98. Un relevé Filae ressort en indiquant pour parents Louis Leydinger et Émilie Kaczmarek, mariés à Freyming le 30 octobre 1936. René Louis appartient donc vraisemblablement à un autre foyer. L’avis de Guenviller donne le 17 février pour son décès, un jour après la date de l’Insee. Le prénom usuel d’Émile René reste à vérifier.',['R1','MH10','LY7','LY50','LY8','LY62','LY63','FI6','FI7','LY64','LY14','LY65'],[9]],
 ['Carreau, Pawlak et Pister','Les prénoms de ces trois femmes sont privés dans l’arbre. Les avis de leurs époux donnent deux correspondances possibles, Elfriede Leydinger et Anne Leydinger. Pour Carreau, le prénom manque toujours. On ne peut pas attribuer à cette sœur une naissance d’après le seul calendrier. Ainsi, les inscriptions de René Louis à Freyming le 5 juillet 1937 et d’Hildegarde à Merlebach le 27 octobre suivant ne sont séparées que de 114 jours. Plusieurs foyers portent le patronyme.',['MH10','LY6','LY51','LY3','LY50']],
 ['Rose et les six autres Walter','Dans l’arbre Thisse, les notices d’Hélène, Jean, Emma, Alfred, Anne et Sophie Walter désignent Rose Leydinger née Walter comme sœur. Celle de Rose renvoie à Sophie et à cinq autres frères et sœurs. Les parents apparaissent sous les noms Walter et Bruder, sans prénoms visibles. Ces sept notices ont le même auteur. Pour tester cette piste, on peut comparer les noms des parents dans les mariages des enfants.',['MH11','MH4','MH5']],
 ['Deux mariages à quatre ans d’intervalle','Le 22 août 1928 à Freyming, le mariage n° 50 réunit Rose Walter et Émile Pierre Leydinger. Le 2 juillet 1932 à Merlebach, le mariage n° 33 réunit Sophie Walter et Louis Rinner. Une Sophie Walter inscrite à Merlebach le 19 avril 1913, n° 58, aurait alors dix-neuf ans. Pour le mariage, le jour est surchargé à la lettre W et se lit plus facilement à la lettre R. Si le même couple est nommé dans les deux actes, on pourra remonter avec les lieux de naissance, les domiciles et les éventuelles mentions de décès.',['LY1','LY2','LY42','LY43','LY66','MH11']],
 ['Quatre générations autour d’Irène','Irène Hewener née Leydinger meurt en 2015, le 16 février comme son époux Gauthier, mort trente et un ans plus tôt. L’avis nomme leur entourage à trois générations. Pour Irène, il cite sa fille Évelyne Hewener et son gendre André Thisse, puis Eric et Hélène, Régis et Magalie à la ligne des petits-enfants, et enfin Noémie, son arrière-petite-fille. La rédaction ne précise ni les couples de parents à chaque génération, ni le nom de famille de Noémie.',['LY46','LY41','LY45','LY39','LY40','FI1']],
 ['Anne Rose Leydinger et Robert Pister','Anne est inscrite le 15 avril 1933 à Merlebach, n° 79. L’index des décès et l’avis de 2025 la retrouvent sous les prénoms Anne Rose et le nom d’épouse Pister. Robert Joseph Pister, né le 25 juin 1929 à Freyming, est mort à Stiring-Wendel le 16 avril 2017. Son avis nomme son épouse Anne née Leydinger, évoque son fils déjà décédé et cite sa belle-fille Claudine Pister née Wolf. Sandra Pister, accompagnée de Marc, et Yannick Pister figurent à la génération des petits-enfants. Anne est morte à Forbach le 16 février 2025. Son acte n° 101 permettrait de vérifier si elle est la sœur de Lucien.',['LY3','LY8','LY9','LY51','LY59','LY60','MH10']],
 ['Elfriede Leydinger et Herbert Pawlak','Herbert Pierre Pawlak naît à Merlebach le 18 octobre 1941 et meurt à Saint-Avold le 29 janvier 2023. Son avis cite Elfriede, née Leydinger, ses fils Fabrice et Hervé, sa belle-fille Angélique et ses petits-enfants Lukas et Amélie. En octobre 2025, la paroisse de Hochwald associe Herbert à un autre petit-fils, Jérôme. Leurs deux noms côtoient Leydinger et Walter sur la stèle. À Merlebach, le 15 février 1944, une Elfriede Leydinger est inscrite au n° 39. Si c’est bien l’épouse d’Herbert et la sœur de Lucien, cette naissance serait postérieure au décompte de 1938.',['LY11','LY10','LY6','LY33','T1','T2','LY17','MH10','JO3']],
 ['De Cocheren à Fos-sur-Mer','Patrick Jean Pierre Leydinger est né le 2 mai 1959. À sa mort le 26 novembre 2019 à Fos-sur-Mer, l’avis nomme Kalidja, son épouse, et désigne ses parents comme Monsieur et Madame Lucien Leydinger. Il cite aussi un frère, des sœurs et les enfants des neveux et nièces. La famille annonce une messe le 7 décembre à 18 heures à Belle-Roche. La piste d’un frère de Chantal est solide. Le prénom de la mère reste à contrôler dans l’acte de décès n° 113.',['LY4','LY5','LY61','L1','L9']],
 ['Quel âge avait Gilbert Leydinger ?','L’arbre Thisse présente Gilbert Charles Émile, né vers 1907, comme le père d’Irène. À Creutzwald, son nom complet figure dans la table des décès au 23 mars 1935, n° 18, dix-sept mois avant la naissance de Lucien. À Merlebach, un Gilbert Leydinger figure le 26 août 1934 au n° 129. Un enfant de cet âge aurait eu près de sept mois en mars 1935. L’acte de décès doit permettre de choisir entre un adulte, ce nourrisson ou un autre homonyme. Le père de Lucien s’appelle Émile Pierre.',['MH6','MH12','LY44','LY3','L9','LY1']],
 ['Les enfants de Jean Leydinger et de Marguerite Mohr','L’arbre de Mickael Vogt réunit Jean, Charles Jacques, François Adam, Anne, Louis et Erick, avec un septième nom masqué. Plusieurs prénoms se retrouvent en allemand dans les tables de Sainte-Marie-aux-Chênes et de Roncourt. Le relevé de Bouly78 donne François Adam comme fils de Jean et de Marguerite Mohr et situe son mariage avec Mathilde Bossenmeyer le 25 septembre 1931 à Oberdorf-Spachbach, dans le Bas-Rhin. Rien ne permet encore de donner ces mêmes parents à Émile Pierre.',['MH12','LY20','LY21','LY22','LY23','LY25','LY55','LY56','LY58']],
 ['Jean, mineur aux yeux bleus','La fiche militaire n° 538 de la classe 1899 donne Jean Leidinger, né le 6 juin 1879 à Stiring-Wendel, mineur domicilié à Sainte-Marie-aux-Chênes. Il mesure 1,67 m, a les cheveux blonds et les yeux bleus. Ses parents sont Pierre et Marguerite Schmidt. La date de naissance et le domicile relient la fiche au Johann qui épouse Margareta Mohr en 1904. Le registre de naissance et la fiche militaire écrivent Leidinger avec un i, le marié signe avec un y.',['LY52','LY26','LY23','LY24','LY56']],
 ['Un décès déclaré par Margaretha Schmitt','Jean n’a pas encore trois ans lorsque son père Peter Leidinger, charpentier né à Falck, meurt à son domicile de Stiring-Wendel. Sa femme Margaretha née Schmitt déclare qu’il est mort à cinq heures et demie du matin le 6 avril 1882. L’acte n° 33 donne les parents du défunt, Peter Leidinger et Margaretha Gaudron. La table confirme le mois d’avril. Le relevé de Bouly78 situe ce décès un mois trop tôt, le 6 mars.',['LY53','LY54','LY57','LY26','LY27','LY29']],
 ['Erick Leydinger, incorporé de force','Le plus jeune fils connu de Jean Leydinger et Marguerite Mohr naît le 13 juin 1915 à Sainte-Marie-aux-Chênes. L’Alsace et la Moselle sont annexées de fait en 1940. Erick est incorporé dans l’armée allemande et meurt le 8 décembre 1944 aux environs d’Aix-la-Chapelle. Il est reconnu mort pour la France et son décès est transcrit à Puttelange-aux-Lacs. L’arbre de Chantal Bausmayer et une liste établie d’après le Service historique de la Défense donnent les mêmes éléments. Si Émile Pierre était le fils de Jean et Marguerite, Erick serait un oncle de Lucien. Ce lien n’est pas démontré.',['CB3','AE1','CB1']],
 ['Que sont devenus les enfants de Jean et Marguerite ?','Le fichier des décès de l’Insee confirme quatre personnes de l’arbre Bausmayer. Charles Jacques, né le 6 décembre 1906 à Sainte-Marie-aux-Chênes, meurt à Creutzwald le jour de ses 93 ans, acte n° 155. François Adam, né le 24 août 1908 à Roncourt, meurt à Haguenau le 9 février 1994, n° 94. Anne, née le 23 mars 1910, meurt à Saint-Avold le 20 septembre 2003, n° 316. Louis, né le 28 octobre 1911, meurt à Freyming-Merlebach le 4 mai 1989, n° 142. Charles Jacques et Louis portent les noms des mariés de Merlebach en 1931 et de Freyming en 1936. Émile Pierre n’apparaît ni dans cet arbre ni dans le fichier, qui commence en 1970. Il est donc probablement mort avant cette date.',['CB1','CB2','MID1','LY13','LY14']],
 ['Alfred Walter, un frère possible de Rose','L’arbre Thisse cite un Alfred parmi les frères de Rose Walter, sans date. L’Insee connaît un Alfred Georges Walter né le 26 mai 1921 à Merlebach et mort le 7 décembre 2008 à Freyming-Merlebach, acte n° 361. Le prénom et la commune concordent, mais Walter est un nom courant dans le bassin houiller. Une copie intégrale de son décès donnerait les noms de ses parents. Une mère née Bruder rendrait la piste solide. Rose n’apparaît pas dans ce fichier sous son nom de naissance.',['MH11','MID1','LY66']]
 ]};

dossiers.civray={
 title:'De Merlebach à Civray en 1939',subtitle:'Où chercher les familles d’Yvette et de Lucien au moment de l’évacuation de la Moselle ?',
 ids:[5,6,12,13],side:'both',letters:[16],
 sections:[
 ['Onze ans et trois ans','Joe Rohr rapporte que le 1ᵉʳ septembre 1939, les habitants de Merlebach sont évacués vers Civray, dans la Vienne. Yvette Breyer a onze ans. Lucien Leydinger vient de fêter ses trois ans, deux jours plus tôt. Le récit retrace le déplacement de la commune. Le trajet personnel des deux enfants et de leurs parents reste inconnu.',['EV1','EV4','BR2','LY3']],
 ['Les noms des habitants','Pour retrouver les foyers, on aurait envie d’ouvrir les listes du recensement. Le Cercle généalogique de la Moselle signale une lacune dans les fonds départementaux de la série M pour 1918–1940. Des exemplaires communaux ont pu subsister. À Poitiers, le guide des Archives de la Vienne signale sous la cote 4 M 1206 un tableau des communes mosellanes évacuées avec les noms des habitants.',['EV2','EV3']],
 ['Les dossiers de Civray','Le répertoire décrit 1 214 dossiers de Merlebach avant l’armistice, toutes communes d’accueil confondues. La base nominative décrite dans le guide porte sur les chefs de famille, les femmes sous leur nom d’épouse. À Civray, les foyers Breyer se cherchent dans les cartons 22 W 32 puis 22 W 204. Pour Leydinger, il faut consulter 22 W 33 puis 22 W 205. La cote 22 W 403 concerne la commission cantonale. Aucun dossier individuel des deux familles n’a encore été identifié.',['EV2','EV5']],
 ['Une seconde commune dans la Vienne','Le nom Leydinger apparaît aussi parmi les naissances de Montmorillon dans la période 1916–1940. Cette plage couvre bien plus que l’évacuation. Pour vérifier une éventuelle présence en 1939, le répertoire donne notamment les cotes 22 W 72 et 22 W 270.',['EV6','EV2']],
 ['Où sont allés les habitants de Merlebach ?','Benoît Charenton relève dans les listes de la Vienne 3 138 habitants de Merlebach, dont 1 280 à Civray. Une partie des autres familles est répartie dans le sud de l’arrondissement de Montmorillon. Il faut donc étendre la recherche à toutes les communes d’accueil. Les deux index nominatifs de la série 22 W permettent de repérer les dossiers à consulter.',['EV20','EV21','EV7','EV12']],
 ['Nicolas Kupper à deux adresses','En 1939 et 1940, le nom de Nicolas Kupper apparaît à Civray et à Saint-Romain. Dans les deux cas, le lieu d’origine est Freyming-Merlebach. Le père de Marie aurait alors 67 ou 68 ans. Un autre Nicolas Kupper, né à Merlebach le 25 décembre 1910 et mort le 27 mars 1975, aurait eu une trentaine d’années. Les dossiers 22 W 33 et 22 W 116 permettraient de vérifier s’il s’agit de lui, d’un seul homme ayant changé de commune ou d’homonymes. À Saint-Romain, on trouve aussi Joséphine et Paul Kupper et une Anne Breyer. Une autre ligne au nom d’Anne Breyer renvoie au Vigeant.',['EV7','EV8','EV13','EV14','BR14','KP2','KP11']],
 ['Jean à Thollet et Sophie à Pressac','Les deux index de 1939 à 1944 ne donnent pas Leydinger avec un y. Sous la graphie Leidinger, Jean et Sophie viennent de Freyming-Merlebach. Jean est à Thollet, Sophie à Pressac où figure aussi Mathilde Breyer. À Joussé, Alfred, Georges et Odile Walter viennent également de Freyming-Merlebach. L’index est établi au nom du chef de famille. L’absence de Lucien, d’Émile et de Rose ne permet pas de savoir où ils ont passé ces mois.',['EV9','EV11','EV12','EV17','EV18','EV7']],
 ['Deux Pieper dans la Vienne','Catherine Pieper, originaire de Freyming-Merlebach, est inscrite à Payroux. Fréderic Pieper vient de Creutzwald et figure à La Trimouille. La liste ne fournit ni âge ni second prénom. On ne peut pas identifier cet homme à Willy sur ce seul indice.',['EV10','EV15','EV16']],
 ['En juillet 1946, le voyage en sens inverse','Maurice Bailly, maire de Civray, se rend à Merlebach pour l’inauguration de la rue de Civray. Les Archives de la Vienne décrivent trois photographies conservées dans la collection Ginette Marrant. Elles gardent la trace du lien entre les deux communes. Aucune personne de la famille n’y a été identifiée.',['EV19']]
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
const covers={yvette:'W03-01',breyer:'metier-13',chantal:'reumaux',walter:'mine',liliane:'metier-14',juvelize:'metier-15',crouvoisier:'metier-8',hubsch:'metier-6',altenstadt:'metier-7',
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
  MH11:'Les Walter dans l’arbre Thisse',LY49:'La table de Freyming',SM1:'Chercher Mohr de 1893 à 1902',SM2:'Chercher Mohr à partir de 1903',AE1:'La liste des incorporés de force', LY51:'Lire l’avis de Robert',LY52:'Lire la fiche militaire',LY53:'Voir la déclaration de Margaretha',LY6:'Lire l’avis d’Herbert',LY4:'Lire l’avis de Patrick',
  EV19:'Les trois photographies de 1946',EV9:'Les Leidinger dans la Vienne',EV8:'Les dossiers Kupper',EV10:'Les deux Pieper',EV7:'Les foyers Breyer',
  SIE2:'Naissance de Nicolas en 1839',SIE3:'Mariage de Georges et Catherine en 1837',
  AN5:'Décret de Guillaume et Juliette',AN6:'Décret de Marie',LY46:'Lire l’avis de 2015',JO3:'Voir Rose dans le Journal officiel',LY44:'Contrôler le décès de 1935',MH8:'Index au nom de Guillaume',MH9:'Index au nom de Marie',LY38:'Voir Irène dans la table', MH1:'Rechercher la notice d’Yvette', MH2:'Lire l’extrait du Journal officiel', CH25:'Lire l’acte d’Alphonse', CH26:'Voir la première Élisabeth', BR20:'Voir le mariage dans la marge', BR25:'Voir les signatures de 1884', KP1:'Lire l’acte du 6 août 1872',
  LY26:'Voir Leidinger en 1879', LY23:'Comparer la signature de 1904', LY32:'Voir la marque du père', LY36:'Lire le décès de 1871',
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
    <h3>De génération en génération</h3>
    <p class="sm">Choisis une génération pour lire le récit et voir ses sources.</p>
    ${d.paths.map(([label,rows],i)=>`<details ${i===0||i===1&&d.ids[0]===6?'open':''}>
      <summary>${e(label)}</summary>
      <ol>${rows.map(([index,relation])=>`<li><button data-jump="${index}">
        <span><small>${e(relation)}</small><b>${e(d.sections[index][0])}</b></span>${ic('down')}
      </button></li>`).join('')}</ol>
    </details>`).join('')}
  </div>`;
}
const passagesDirects={
  kupper:['originesbreyer',23], julie:['originesbreyer',24], vachs:['originesbreyer',26],
  pierrejean:['fratries',1], rene:['fratries',2], carreau:['fratries',3], fratrierose:['fratries',4],
  thisse:['fratries',6], pister:['fratries',7], pawlak:['fratries',8], patrick:['fratries',9],
  gilbert:['fratries',10], mohr:['fratries',11], matricule:['fratries',12], charpentier:['fratries',13],
  verrier:['bonhomme',4], seingbouse:['bonhomme',10], siewiller:['originesbreyer',21],
  refugies:['civray',4], ruecivray:['civray',8],
  decrets:['originesbreyer',18], juliette:['originesbreyer',19], hamborn:['originesbreyer',20],
  rose:['originesleydinger',10], irene:['originesleydinger',11], sophie:['originesleydinger',12],
  hewener:['originesleydinger',14], emilepierre:['originesleydinger',15], teterchen:['originesleydinger',16],
  erick:['fratries',14], alfred:['fratries',16], truntzler:['originesbreyer',27], glasdell:['bonhomme',12]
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
       ${key==='originesbreyer'&&i===12?dossierLink('bonhomme','Continuer la branche Bonhomme'):''}
       ${key==='bonhomme'&&i===4?'<button class="sheet job mt wide" data-job="17">'+art(17,'Évocation d’une verrerie en Lorraine')+'<div><h3>Maître verrier</h3><small>Illustration créée par IA</small></div></button>':''}
       ${iconography(key,refs)}
       <details><summary>Sources · ${refs.join(' · ')}</summary>${refs.map(ref).join('')}</details>
       ${d.paths?`<div class="line"><button class="under to-lineages" data-index>↑ Revenir aux générations</button>${passageLink(key,i)}</div>`:''}
     </section>`).join('');
  const neighbours={
    bonhomme:['originesbreyer','muller','atelier'],originesbreyer:['bonhomme','breyer','yvette','civray'],originesleydinger:['fratries','walter','chantal','civray'],fratries:['originesleydinger','chantal','walter','civray'],
    breyer:['originesbreyer','yvette','atelier'],walter:['originesleydinger','chantal','civray'],
    civray:['originesbreyer','originesleydinger'],yvette:['originesbreyer','famille','atelier'],atelier:['famille','memoire','pieper'],famille:['yvette','atelier','chantal'],memoire:['atelier','pieper','yvette'],chantal:['walter','liliane','famille'],pieper:['muller','memoire','atelier']};
  const related=neighbours[key]||Object.keys(dossiers).filter(k=>k!==key&&dossiers[k].ids.some(i=>d.ids.includes(i))).slice(0,3);
  modal(e(d.title),`<figure class="banner">${img(covers[key]||'lorraine','')}<figcaption>${coverCredit(covers[key]||'lorraine')}</figcaption></figure>
   <div class="reader"><div class="aside">
    ${d.research?`<p class="alert mt">${e(d.warning||'Parentés à vérifier. Les rapprochements proposés restent distincts des liens établis.')}</p>`:''}
    ${!d.research&&d.ids.some(id=>P[id].hyp)?'<p class="alert mt">Les actes documentent ces familles. Leur rattachement à Liliane Crouvoisier reste à confirmer.</p>':''}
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
