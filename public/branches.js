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
       'La construction de la cité Sainte-Barbe commence en 1905. Pour retrouver le quartier des deux écolières, on peut comparer les vues de Sainte-Barbe et du Hochwald réunies par les Houillères. Seule la vue du Hochwald est datée, vers 1920. Le fonds de Daniel Delboy conserve aussi une photographie de l’école prise entre 1920 et 1930, avant la scolarité des deux amies.',
       ['MIN1','MIN4']],
      ['Comment Yvette est devenue la tante de Micheline',
       'Auguste Pieper et Marguerite Muller ont notamment deux fils, Auguste et Guillaume, dit Willy. Le premier épouse Madeleine Babilon le 9 mai 1927 à Merlebach. Leur fille Micheline est donc la nièce de Willy. Le 27 août 1952, Yvette épouse Willy et devient la tante par alliance de sa camarade. La table de Merlebach réunit « Pieper Frédéric » et « Breyer Yvette » sous le numéro 80.',
       ['D','BR9','BR3','B','PP2','PP3']],
      ['Chez Willy et Yvette',
       'Le tableau familial recense quatre enfants, deux filles et deux garçons. Gérard, le dernier, est le père de Nicolas. Son avis de décès de 2016 mentionne bien un frère et plusieurs sœurs. Une autre photographie montre Willy devant son magasin avec Maria, sa sœur. Albert, le frère de Micheline, a fait son apprentissage chez son oncle.',
       ['B','F','BR9']],
      ['À Forbach, le 16 octobre 1997',
       'Yvette a 69 ans à son décès, près de neuf ans après celui de Willy. Trois actes peuvent désormais être comparés pour retrouver ses parents, la naissance n° 24 et le mariage n° 80 de Merlebach, puis le décès n° 379 de Forbach.',
       ['H','I','BR2','BR3']]
    ], letters: [8,1,0]
  },
  breyer: {
    title: 'Les Breyer de Merlebach',
    subtitle: 'Deux couples et plusieurs homonymes dans les registres de la commune.',
    ids: [5], research: true,
    sections: [
      ['Les parents d’Yvette restent à identifier',
       'Les tables décennales donnent des noms, des dates et des numéros d’actes. Elles ne nomment pas les parents. Les personnes ci-dessous sont des pistes locales. Aucune n’est comptée parmi les ascendants ni présentée comme sœur d’Yvette.',
       ['BR2','BR3']],
      ['Guillaume Breyer et Marie Kupper',
       'À Merlebach, les entrées Breyer et Kupper renvoient toutes deux au mariage n° 39 du 2 juin 1920. Il s’agit du même événement classé aux deux noms. Le mariage précède la naissance d’Yvette de près de huit ans. Il faudra comparer les époux aux parents inscrits dans l’acte de 1928.',
       ['BR4','BR5','BR11','BR13']],
      ['Marie Kupper et les signatures de 1894',
       'Maria Kupper naît à Merlebach le 14 mai 1899. Le 15, Nikolaus Kupper déclare sa fille et nomme son épouse Anna Pfeiffer. Le mariage de ce couple, le 12 avril 1894, présente Nikolaus comme mineur, né à Merlebach le 15 novembre 1871. Anna Katharina, née à Siewiller en août 1872, signe Pfeiffer. La marge de la naissance de Maria donne son décès à Freyming-Merlebach le 4 juin 1971. Elle ne nomme aucun époux. C’est l’arbre d’Édouard Jacobs qui la relie à Guillaume.',
       ['BR12','BR14','BR15','BR13']],
      ['Jacques Breyer, serrurier et aubergiste',
       'D’après l’arbre breyer1955, Jacques, aussi appelé Jakob Breyer, aurait exercé ces deux métiers. Né à Emmersweiler en Sarre le 19 janvier 1900, il aurait épousé Marie Muller le 18 février 1924 en Sarre. L’arbre le fait mourir le 4 novembre 1958 dans l’actuelle commune de Freyming-Merlebach. Il reste à comparer ce couple au précédent.',
       ['BR10','BR18']],
      ['Deux entrées au nom de Marie Breyer',
       'La naissance n° 51 du 3 avril 1921 et le décès n° 74 du 9 septembre 1947 figurent dans deux tables de Merlebach. Le décès est aussi indexé à Muller, sous le même numéro et à la même date. Ce double classement concorde avec le couple Breyer–Muller. Seul le texte de l’acte permettra de vérifier le prénom du mari. On ne peut donc pas attribuer ce décès à l’enfant de 1921. Marie Kupper, elle, est décédée en 1971.',
       ['BR16','BR17','PP6','BR18','BR12']],
      ['Juliette Breyer',
       'À la page où figure Yvette, la table de Merlebach donne le 9 novembre 1924 et le n° 157. L’index des décès permet de la suivre jusqu’à Creutzwald, le 3 juillet 2008, acte n° 90. Les deux lignes de la table se suivent parce que le classement est alphabétique.',
       ['BR2','BR7']],
      ['Catherine Irène Breyer',
       'La table de Merlebach inscrit Catherine le 10 janvier 1935, n° 4. Le fichier des décès donne les deux prénoms, la même date de naissance et un décès le 13 avril 2010 à Forbach, n° 144. Comparer les noms des parents dans ces deux actes au couple indiqué pour Yvette.',
       ['BR6','BR7']]
    ], letters: [8,0]
  },
  chantal: {
    title: 'La fratrie de Chantal',
    subtitle: 'À Freyming puis à Cocheren, deux générations de Leydinger apparaissent dans la presse.',
    ids: [3,6,7,2],
    sections: [
      ['Patrick Jean Pierre Leydinger',
       'Né le 2 mai 1959 à Freyming-Merlebach selon le fichier des décès, Patrick meurt à Fos-sur-Mer le 26 novembre 2019, à 60 ans. L’acte porte le n° 113. Un avis publié à Cocheren annonce une messe du souvenir à Belle-Roche pour le 7 décembre suivant.',
       ['LY4','LY5']],
      ['Un frère et plusieurs sœurs',
       'L’avis désigne M. et Mme Lucien Leydinger comme parents de Patrick. Il mentionne aussi son frère, ses sœurs et leurs familles, sans donner leurs prénoms. Le rapprochement avec les parents de Chantal est solide. Pour nommer aussi la mère de Patrick dans un acte, il reste à vérifier le décès de Fos-sur-Mer.',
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
      ['Le frère de Lucien',
       'Le journal montre les retrouvailles des deux frères en 1962. À Merlebach, on retrouve notamment Émile René Leydinger, enregistré le 16 décembre 1931 sous le n° 242, décédé à L’Hôpital le 9 août 1982, acte n° 35. Ce prénom et ce lieu ne suffisent pas à reconnaître le frère sur la photo. Émile René ne doit pas non plus être confondu avec Émile Pierre, le père de Lucien.',
       ['R1','LY7','LY8']],
      ['Une autre naissance à comparer',
       'Anne figure dans la même table que Lucien, le 15 avril 1933, n° 79. L’index des décès donne Anne Rose Leydinger, née ce jour à Merlebach et décédée à Forbach le 16 février 2025, n° 101. Sa parenté reste à établir.',
       ['LY3','LY8']],
      ['La stèle de Hochwald',
       'Sur la même pierre, rue de France, on lit Leydinger, Walter, Jérôme Pawlak et Herbert Pawlak. L’avis de 2023 confirme que l’épouse d’Herbert portait le nom de naissance Leydinger. La pierre ne précise ni les prénoms du couple Leydinger–Walter ni les liens entre les défunts. Seul un contrôle du registre d’inhumation permettra de préciser qui y repose.',
       ['T1','T2','LY6']]
    ], letters: [12,2,1]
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
      ['Sylvain, le frère cadet',
       'Nicolas se souvient d’un frère plus jeune que Liliane, décédé pendant son enfance. Aucun des neuf noms proposés par les arbres ne reprend ce prénom. Une date de décès compatible ne suffit pas pour l’identifier. Une image mortuaire, un livret de famille ou un faire-part pourrait donner le nom sous lequel chercher.',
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
  ids: [14,28,29],
  sections: [
    ['Le foyer de Jean-Baptiste et Marie-Félicie',
     'Les déclarations de naissance de Joseph, Maria Hermina, Alfons Edmund et Virginie Marguerite nomment toutes les quatre Johann Baptist Crouvoisier et Félicie Robert. On peut ainsi établir cette fratrie, même si le lien de Joseph avec Liliane reste à vérifier.',
     ['CJ1','CJ4','CJ5','CJ6']],
    ['Marie Hermine Germaine Crouvoisier',
     'Inscrite Maria Hermina, née le 1er mars 1898 à Juvelize et déclarée le lendemain. La marge de son acte indique son mariage avec Adrien Humbert le 19 juin 1922 à Juvelize, puis son décès à Dieuze le 31 janvier 1974. L’index français ajoute Germaine et renvoie au décès n° 8.',
     ['CJ4','CF4']],
    ['Alphonse Edmond Crouvoisier',
     'Né le 19 juin 1900 sous les prénoms Alfons Edmund. Une mention en marge donne son mariage avec Suzanne Marie Adam, à Nancy le 14 février 1925. Le fichier des décès le retrouve à Nancy le 21 juin 1984, deux jours après ses 84 ans, acte n° 1074.',
     ['CJ5','CF4']],
    ['Virginie Marguerite Crouvoisier',
     'Née le 17 avril 1902 à Juvelize, déclarée le lendemain sous le n° 2. Le fichier des décès la retrouve à Dieuze le 6 février 1989, acte n° 14. Les arbres donnent aussi Marguerite Virginie. Cette inversion ne justifie pas de compter deux sœurs.',
     ['CJ6','CF4','L3','L4']],
    ['En mai 1949 à Mulcey',
     'La table de Mulcey place l’acte de décès de Jean-Baptiste au 29 mai. Des arbres proposent le 31 mai. Le mois seul a été conservé dans la fiche de leur père en attendant le texte de l’acte.',
     ['CJ7','C1','C2']],
    ['Les autres noms à contrôler',
     'Les arbres de Strauss et de jetienne citent aussi Hubert Eugène, Eugène et Adèle. Les deux mentions du prénom Eugène justifient un contrôle individuel des actes.',
     ['L3','L4']]
  ], letters: []
};

dossiers.hubsch = {
  title: 'La famille Hübsch à Riedseltz',
  subtitle: 'Autour d’Élisabeth, six autres enfants proposés pour Lorenz Hübsch et Margaretha Stübel.',
  ids: [15,30,31], research: true,
  sections: [
    ['Élisabeth, appelée Élise',
     'L’acte de 1898 identifie ses deux parents. Colette Joeckel attribue six autres enfants au couple à Riedseltz. Les détails de ces six notices sont ceux de son arbre, à confronter à chaque déclaration de naissance.',
     ['CH1','H9']],
    ['Joseph Hübsch et Anne Marie Hübsch',
     'Joseph serait né le 17 mai 1880. L’arbre le marie à Marie Monique Schaub à Hagondange le 10 juin 1910 et situe son décès le 16 mai 1960 à Hœrdt. Pour Anne Marie, il propose une naissance en 1882, un mariage avec Michel Burckardt à Riedseltz en 1912 et un décès à Haguenau en 1973.',
     ['CH2','CH3']],
    ['Marguerite et Alphonse Hübsch',
     'Joeckel donne pour Marguerite les dates du 11 mai 1884 et du 26 janvier 1960. Elle place la naissance d’Alphonse le 18 décembre 1886 et son décès le 16 février 1957 à Riedseltz.',
     ['CH4','CH5']],
    ['Jacques et Marie Catherine Hübsch',
     'L’arbre situe la naissance de Jacques le 10 mars 1890 et celle de Marie Catherine le 3 août 1891. Il donne pour cette dernière un mariage avec Guillaume Höschler le 16 février 1914 à Neunkirch-lès-Sarreguemines.',
     ['CH6','CH7']]
  ], letters: []
};

dossiers.altenstadt = {
  title: 'Tisserands et maçons en Alsace',
  subtitle: 'Dans les registres de Riedseltz et d’Altenstadt, les métiers se retrouvent d’une génération à la suivante.',
  ids: [30,31,60,61,62,63,124,125,126,127,252,253,254,255],
  sections: [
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
     'Georges Klein meurt à Riedseltz le 11 janvier 1845 à une heure du matin. Son gendre et un garde champêtre se présentent à huit heures. Le 31 octobre 1849 à la même heure, deux tisserands, le fils et le gendre de Marie Anne Siegfried, déclarent son décès survenu la veille à vingt-deux heures. Les actes nomment les parents de Georges, Georges Pierre Klein et Sara, et ceux de Marie Anne, Jacques Siegfried et Élisabeth. Les noms de famille des deux mères demandent une seconde lecture.',
     ['CH14','CH15','CH12']]
  ], letters: []
};

dossiers.pieper = {
  title: 'Les frères et sœurs de Willy',
  subtitle: 'Les sept enfants d’Auguste Pieper et de Marguerite Muller, entre 1901 et 1917.',
  ids: [4,5,8,9],
  sections: [
    ['Maria et le magasin',
     'Maria, née en 1901 et mariée à Karl Bechtel, est l’aînée. Sur la photo de la devanture, la légende la situe aux côtés de son frère Willy. Les auvents sont déployés et les tables chargées de marchandises s’alignent sur le trottoir. Au premier plan, on distingue des bassines empilées.',
     ['D','BR9']],
    ['Deux frères nés le même jour',
     'Le tableau familial mentionne deux garçons le 23 janvier 1903. Auguste a un jumeau, Frédéric, mort-né. Ce dernier et le futur mari d’Yvette, né en 1914, sont donc deux enfants différents. Le mariage de 1927 donne les prénoms complets de l’aîné survivant, Pierre Auguste.',
     ['D','PP1','PP2']],
    ['Auguste et Madeleine',
     'Le 9 mai 1927 à Merlebach, Pierre Auguste Pieper épouse Madeleine Catherine Babilon. Leurs deux noms renvoient à l’acte n° 19. Le tableau familial indique qu’ils ont deux enfants, Micheline et Albert. Tous deux sont nés un 18 mars, à cinq ans d’intervalle. La table de 1928 inscrit Micheline Catherine Madeleine Augustine sous le n° 66.',
     ['PP2','PP3','PP4','BR9']],
    ['De la cour d’école aux deux mariages',
     'Micheline, la camarade d’Yvette, épouse Adrien Thomas le 21 mai 1948 à Merlebach, au lendemain des 24 ans d’Adrien. Leur mariage porte le n° 49. Quatre ans plus tard, Yvette entre à son tour dans la famille en épousant Willy.',
     ['PP5','BR9','BR3']],
    ['Paula, Élise, Willy et Jeanne',
     'Après les jumeaux viennent Paula en 1905, Élise en 1907, Willy en 1914 et Jeanne en 1917. Paula épouse Jacob Kreuz. Le tableau précise que les deux enfants cités auprès de Jeanne sont issus du premier mariage de son mari, Hans Meneghetti. La table de 1914 inscrit Willy sous les prénoms Friedrich Wilhelm, suivis d’un troisième prénom abrégé, le 9 janvier, n° 4.',
     ['D','PP1']],
    ['Un décès, deux noms',
     'Marguerite, la mère des sept enfants, meurt à Merlebach le 8 janvier 1951. Les entrées Muller et Pieper conduisent toutes les deux à l’acte n° 9. On retrouve le même mode de classement à la ligne de Marie Muller, inscrite également à Breyer.',
     ['D','PP6','PP7','BR17']]
  ], letters: [3,5]
};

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

function dossierGrid() {
  return `<section class="kin"><h2>Les générations précédentes</h2>
    <p>Les frères et sœurs, les oncles et les tantes ont aussi leur histoire. Chaque dossier indique les liens établis et les pistes à vérifier.</p>
    <div class="trio mt">${Object.entries(dossiers).map(([key,d])=>
      `<button class="sheet pad essay" data-dossier="${key}">
        <div class="eyebrow">${d.research?'Parenté à vérifier':e(short(P[d.ids[0]]))}</div>
        <h3>${e(d.title)}</h3><p>${e(d.subtitle)}</p>
        <span class="under mt">Lire le dossier ${ic('arrow')}</span></button>`).join('')}</div></section>`;
}

function dossier(key,section) {
  const d=dossiers[key];
  const body=d.sections.map(([label,body,refs,photos],i)=>
    `<section id="passage-${i}" class="passage">
       <h3>${e(label)}</h3><p>${e(body)}</p>
       ${photos?`<div class="prints">${photos.map(j=>`<button data-photo="${j}">${img(gallery[j][0],gallery[j][1])}<small>${e(gallery[j][1])}</small></button>`).join('')}</div>`:''}
       <details><summary>Sources · ${refs.join(' · ')}</summary>${refs.map(ref).join('')}</details>
     </section>`).join('');
  modal(e(d.title),`<p class="sm">${e(d.subtitle)}</p>
    ${d.research?'<p class="alert mt">Parentés à vérifier. Ces rapprochements ne modifient pas l’ascendance.</p>':''}
    ${!d.research&&d.ids.some(id=>P[id].hyp)?'<p class="alert mt">Les actes documentent ces familles. Leur rattachement à Liliane Crouvoisier reste à confirmer.</p>':''}
    ${body}
    <h3>Dans l’arbre</h3>${d.ids.map(id=>member(P[id])).join('')}
    ${d.letters.length?'<h3>Retrouver les actes</h3>':''}
    ${d.letters.map(i=>`<button class="member" data-letter="${i}">${ic('file')}${e(requests.find(r=>r[0]===i)[2])}${ic('next')}</button>`).join('')}
    <div class="line mt"><button class="pill" data-act="dossiers">Tous les dossiers</button>
    <a class="under" href="#${key}">Lien direct ${ic('external')}</a></div>`,'story');
  if(section!==undefined)$('#passage-'+section)?.scrollIntoView({block:'start'});
}
