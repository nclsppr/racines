const family=[['Emilie','Lino Lohez','Aide à domicile',[['Sohan','2014'],['Inès','2016'],['Mila','2020']],0],['Elisabeth','Jérôme Bender','Caisse de retraites de Forbach',[['Nathan','2025']],11],['Magali','Florian Minaux','Infirmière',[['Maël','2025']],9],['Nicolas','','Ingénieur en informatique et manager',[],10]];
// Display order, and the matching entry in the list of occupations.
const kinOrder=[3,1,0,2],kinJob=i=>(i+1)%4;
const reumauxPhoto=[
 'reumaux','Le site du puits Reumaux en 2017',6,
 'Un bâtiment du puits Reumaux à Freyming-Merlebach, le 3 octobre 2017, cinquante-cinq ans après le sauvetage de Lucien Leydinger et René Pfeiffer.',
 {
  alt:'Bâtiment de surface du puits Reumaux, entre un grand arbre et un chemin clôturé',
  credit:'Alain meier · Wikimedia Commons',
  source:'https://commons.wikimedia.org/wiki/File:Puits_de_Reumaux.jpg',
  license:'https://creativecommons.org/licenses/by-sa/4.0/'
 }
];
const gallery=[
 ['3-0','Auguste Pieper',8,'Le document donne ses dates de naissance et de décès, du 10 mars 1866 au 3 juin 1920.'],
 ['2-2','Marguerite Muller',9,'Sur le support du portrait de Marguerite, on lit « Saargemünd », le nom allemand de Sarreguemines.'],
 ['2-0','Une photographie de mariage',9,'Ce tirage figure dans le dossier de Marguerite Muller. La même image accompagne les documents d’Auguste et du couple Pieper–Muller. La légende ne nomme pas les mariés. Le carton porte le nom d’Alb. Kuban, photographe à Sarrebruck et à Forbach.'],
 ['2-1','Un portrait sur papier timbré',9,'Photographie conservée dans le document de Marguerite Muller.'],
 ['1-0','Willy en communiant',4,'Le titre du fichier identifie Willy. Date de prise de vue inconnue.'],
 ['0-1','Willy en uniforme',4,'Ce portrait ovale provient du fichier « Willy en militaire ». Le nombre 121 est visible sur les deux pattes de col et sur l’insigne à huit côtés de la poche. L’insigne connu du 121ᵉ régiment d’infanterie, avec un château et un soleil, est différent. Le cliché seul ne permet pas de dater son service.'],
 ['0-0','Willy en extérieur',4,'Second cliché du fichier « Willy en militaire ».'],
 ['5-0','À l’école Sainte-Barbe',5,'On compte 52 élèves sur ce tirage sans date. Deux cadrages de la page familiale situent Micheline Pieper et Yvette Breyer dans le groupe. En 1952, Yvette épousera Willy, le frère du père de Micheline, et deviendra sa tante par alliance.',null,'ECO1'],
 ['4-0','Merlebach, le 9 juin 1941',5,'Le panneau date cette communion solennelle. La légende familiale cite Micheline Pieper et Yvette Breyer, toutes deux âgées de treize ans.',null,'ECO2'],
 reumauxPhoto,
 ["W03-01", "Willy et Yvette en tenue de mariage", 5, "Portrait joint au tableau des descendants de Guillaume dit Willy Pieper et Yvette Breyer, mariés à Merlebach le 27 août 1952. Le document associe ce tirage au couple. Il ne date pas la séance de pose.", null, "B"],
 ["W07-01", "Willy et Maria devant le magasin", 4, "Willy et sa sœur Maria sous les stores, avec la vaisselle exposée sur le trottoir. L’affiche de la Grande Quinzaine Commerciale annonce du 20 août au 3 septembre, sans année lisible. Nicolas situe la boutique au bout du terrain familial traversant du 10 rue Saint-Exupéry à Merlebach. L’adresse professionnelle de Willy était le 11 rue de Forbach.", null, "W07"],
 ["W01-01", "Marie-Claire et Charles", 5, "Le portrait accompagne le tableau Mager–Pieper. Le document situe le mariage de Marie-Claire et Charles le 12 octobre 1974 à Merlebach.", null, "W01"],
 ["W02-01", "Madeleine et Auguste", 8, "Portrait du couple dans le tableau Pieper–Babilon et dans le document consacré au mariage du 9 mai 1927. Auguste est le frère aîné de Willy.", null, "W02"],
 ["W07-05", "Réunis pour le mariage de 1927", 4, "Le groupe figure aussi dans le montage photographique de Willy. Les noms des invités ne sont pas tous donnés.", null, "W15"],
 ["W15-03", "Les mariés devant les volets", 8, "Autre tirage dans le document Mariage Madeleine et Auguste Pieper. Le scan est conservé avec ses marges.", null, "W15"],
 ["W04-01", "Micheline et Adrien", 5, "Portrait du tableau Thomas–Pieper. Le mariage de Micheline avec Adrien a lieu le 21 mai 1948 à Merlebach.", null, "W04"],
 ["W11-01", "La communion d’Albert", 4, "Le premier des cinq tirages du document consacré à Albert Pieper. La date de la fête n’est pas précisée.", null, "W11"],
 ["W11-02", "Albert, le communiant", 4, "Albert Pieper est le fils de Pierre Auguste Pieper et de Madeleine Babilon. Il a fait son apprentissage auprès de son oncle Willy.", null, "W11"],
 ["W07-02", "La famille au jardin", 4, "Ce groupe figure aussi dans le montage sur Willy. Celui-ci cite Albert, sa sœur Micheline et leurs cousins Marie-Antoinette et Raymond Friderich, de la famille maternelle de Micheline.", null, "W11"],
 ["W07-03", "Une pose en famille", 4, "Ce tirage de la communion d’Albert est aussi conservé dans le montage consacré à Willy.", null, "W11"],
 ["W07-04", "Le jardin, une autre pose", 4, "Cinquième photographie de la communion d’Albert. Elle figure également dans le montage de son oncle.", null, "W11"],
 ["W09-01", "Un portrait du dossier d’Auguste", 8, "Portrait reproduit sur une page blanche. La pièce est classée sous le nom du père de Willy. La datation reste à établir.", null, "D2"],
 ["W05-01", "Le couple du tableau Muller–Dorr", 18, "Le tableau de la descendance de Pierre Muller et Marie Dorr contient cette photographie. L’identité de chacun est à confirmer sur le tirage d’origine.", null, "C"],
 ['saint-valentin','Saint Valentin',271,'Valentin Metzinger, vers 1733. Église de l’Annonciation à Ljubljana, autel latéral de saint Valentin. Selon l’arbre de Philippe Pillet, le peintre serait le frère de Marie Marguerite Metzinger.',{alt:'Saint Valentin en chasuble rouge et or, entouré d’anges, au-dessus d’un malade et de l’homme qui lui tient le poignet',credit:'Valentin Metzinger · Wikimedia Commons',source:'https://commons.wikimedia.org/wiki/File:Valentin_Metzinger_-_Sv._Valentin.jpg',license:'https://creativecommons.org/publicdomain/mark/1.0/',terms:'Domaine public'},'MZ6'],
 ['palais-bosphore','Le palais de Hatice Sultan',542,'Gravure d’après Antoine Ignace Melling, architecte du sultan Selim III. Neveu du peintre Joseph Melling, il reçoit de Hatice des billets écrits en turc. La parenté avec Willy reste à établir.',{alt:'Un palais au bord du Bosphore et des barques à rames',credit:'Antoine Ignace Melling · Wikimedia Commons',source:'https://commons.wikimedia.org/wiki/File:Hatice_Sultan_saray_Melling.jpg',license:'https://creativecommons.org/publicdomain/mark/1.0/',terms:'Domaine public'},'MZ10'],
 ['sarrelouis-1767','Sarrelouis en 1767',134,'Plan dessiné à la main de la forteresse et de ses remparts, traversés par la Sarre. Cette année-là, Mathias Kreutzer est maître boulanger dans la ville.',{alt:'Plan ancien de la ville de Sarrelouis entourée de remparts en étoile verts et roses',credit:'Bibliothèque nationale de France · Wikimedia Commons',source:'https://commons.wikimedia.org/wiki/File:Plan_de_Sarrelouis_-_btv1b53100452z.jpg',license:'https://creativecommons.org/publicdomain/mark/1.0/',terms:'Domaine public'},'SAL24'],
 ['sarrelouis-place','La boulangerie du Roi',134,'Détail du plan de 1767. La légende donne le n° 58 à la boulangerie du Roi, au bord de la grande place, et le n° 57 au logement du gouverneur.',{alt:'Détail du plan de Sarrelouis avec la grande place, l’église et des îlots de maisons roses',credit:'Bibliothèque nationale de France · Wikimedia Commons',source:'https://commons.wikimedia.org/wiki/File:Plan_de_Sarrelouis_-_btv1b53100452z.jpg',license:'https://creativecommons.org/publicdomain/mark/1.0/',terms:'Domaine public'},'SAL24'],
];
const jobs=[
 ['Ingénieur en informatique et manager',10,[1],'Nicolas décrit les deux volets de son métier, l’ingénierie informatique et le management.'],
 ['Aide à domicile',0,[],'Emilie accompagne des personnes à leur domicile.'],
 ['Caisse de retraites',11,[],'Elisabeth travaille à la caisse de retraites de Forbach. Son poste exact reste à préciser.'],
 ['Infirmière',9,[],'Magali exerce le métier d’infirmière.'],
 ['Mineurs',-1,[6,12,18,10,22,20,24,50,770,102],'En septembre 1897 à Hamborn, le métier de Christian Breyer figure au baptême de son fils Wilhelm, le futur Guillaume de Merlebach. Il est Bergmann, mineur. Six ans plus tard à Falck, Christian exerce toujours ce métier lorsqu’il déclare son fils Karl Johann. Au mariage de 1904 à Sainte-Marie-aux-Chênes, Jean Leydinger et son beau-père Jakob Mohr sont également mineurs. Le même métier apparaît dès 1787 dans le mariage de la fille de Gaspard Possert. En novembre 1937, la chronique des naissances de Merlebach donne à Émile Leydinger le métier de mineur. Lucien, son fils, travaille à son tour à la mine de Merlebach. Pierre Muller, encore cloutier en 1873, est dit Bergmann, mineur, dans les déclarations de 1882 et de 1890. Le souvenir familial le dit aussi garde champêtre, un emploi qui reste à dater. Nicolas Kupper, le grand-père maternel d’Yvette, est déjà mineur en 1894. Le décret de 1927 donne le même métier à Guillaume Breyer, l’époux de sa fille Marie. Leurs postes et puits restent inconnus. À Schwarzenholz, les relevés attribuent aussi ce métier à Peter Weis.',['DU4','LMP5','SW2','SW4','BR29','LY23','TE4','R1','L9','MD3','MD4','MD5','MD6','C','BR14','BR12','CIV28Y','AN1','AN6']],
 ['Plomberie',1,[8,4,2],'Trois générations dans le travail du métal. En 1901, à Sarreguemines, Auguste se présente comme compagnon ferblantier. Le tableau familial le dit plombier à Merlebach. Gérard, son petit-fils, est déclaré installateur sanitaire en 1992 sur l’acte de naissance de Nicolas, qui se souvient aussi d’un père couvreur-zingueur. À dix-sept ans, Willy obtient le bronze parmi les apprentis ferblantiers. Le journal précise quatre jours plus tard que seuls des diplômes sont remis. En 1937, il annonce la réouverture de son atelier. En 1949, il recrute deux apprentis. André Thomas se souvient du plombier et du commerçant. Sirene enregistre une entreprise de couverture et plomberie au nom de Guillaume Pieper. De 1993 à 2012, la Société Pieper Associés est à son tour inscrite à Merlebach, à l’adresse du terrain familial.',['PSG1','PSG5','D','C','P10','PPM1','PPM18','PPM5','PPM8','ENT2','ENT7','ENT8','BOD2','A','GZ1']],
 ['Couture et confection',2,[33,632,634,2526,338,412],'Dans la branche de Joséphine Trunzler, le relevé de Schaffhausen indique que Matthias Mang était tailleur d’habits. À Sarrelouis, Suzanne Michel est présentée comme couturière. Les listes familiales citent aussi plusieurs tailleurs d’habits. À Saarwellingen, les relevés donnent ce métier à Johann Leinenbach.',['TJ338','SW12','SW13']],
 ['Clouterie et forge',3,[98,36,72,18,16,34,1262,1270,2524,2538,5028,20144],'Le cloutier forgeait à la main des clous de fer. À Merlebach, le mot allemand Nagelschmied revient deux fois au mariage de 1872. Il désigne le marié Pierre Muller et son père François. En 1888, le décès de François révèle un troisième cloutier, son propre père, lui aussi prénommé Pierre. Le 8 février 1901, le mariage des parents de Willy permet de lire sur la même page les métiers de ses deux grands-pères, Peter Müller, cloutier, et Wilhelm Pieper, forgeron. À Stiring-Wendel, les voisins de Charles Schmitt viennent en 1866 déclarer sa mort. Les trois hommes travaillent aux forges.',['SC5','MD2','MD3','MD11','PSG1','E']],
 ['Charpente et menuiserie',4,[78,314,182,364,48,84,96,192,186,372,184],'En 1798 à Petersbach, deux frères déclarent le décès du charpentier Johannes Kling. À Petersbach en 1808, puis à Siewiller en 1814 et en 1818, Jean Nicolas Kling exerce le métier de charpentier. Dans le village voisin de Veckersviller, Jean Pfeiffer est menuisier en 1809 et en 1817. Son fils Georges épouse Catherine, fille du charpentier, en 1837. À Stiring-Wendel en 1879, le charpentier Peter Leidinger signe la déclaration de naissance de son fils Johann. Deux autres Pierre exercent ce métier à Falck. Le relevé de Berus mentionne aussi le charpentier Johann Trunzler. À Freyming en 1800, Balthasar Wirig déclare la mort de son père Matthias. Les deux hommes sont charpentiers. En 1805, Balthasar travaille au moulin de Seingbouse comme meunier. En 1811, il est à nouveau charpentier. La liste familiale cite deux Nicolas Manck comme charpentiers. Le plus jeune exerce ce métier en 1816, à son mariage. Quarante-six ans plus tard, son fils Simon est cordonnier et Nicolas, ancien garde-frontière, touche une pension des douanes.',['VEC1','VEC2','SIE3','PET1','PET2','SIE11','SIE13','SIE8','LY26','LY30','TE12','TJ84','WR7','WR3','WR1','WR5','E','MD15','MD14','MD7','LEX2']],
 ['Meunerie',5,[58,5028,10104,7252,16912,182,183,734,1468,2936,11386],'Certains moulins broyaient le grain. Celui de Simpt German servait, selon la liste familiale, à produire de l’huile. À Seingbouse en 1805, Balthasar Wirig et Suzanne Bonhomme travaillent dans le même moulin. Lui est meunier et elle servante. Le registre de leur mariage situe le moulin à un quart de lieue du village. Un autre arbre situe la famille Muller au moulin de Ditschwiller, où Barthélémy puis son fils Nicolas auraient travaillé. À Hottviller, deux arbres citent le même ouvrage sur le meunier Adam Muller et le moulin transmis aux Wecker.',['RW24','RW25','RW26','WR3','WR4','E','KP8','BG11','BG24','BG26']],
 ['Vigne',6,[118,7232,7252,7254,58018,3646],'Dans la branche présumée de Liliane, plusieurs vignerons sont cités. En Champagne, à Moussy, le registre associe aussi la vigne à la famille d’Albert Pieper, par son épouse Monique Houdart.',['ENT4','PP10','PP13']],
 ['Tissage',7,[76,5048,60,126,194,384,94,376,750],'En déclarant le décès de Marguerite en 1884, Nicolas Pfeiffer indique le métier de son beau-père Georges Reeb, tisserand à Eschwiller. Le relevé familial donne le même métier à Joseph Reeb à Niederstinzel et à Jean Jacques Bircker à Siewiller. Pierre Leidinger est fileur de laine à Téterchen. Au mariage de 1787, Jean Nicolas Possert, le frère d’Anne, est tisserand à Falck. À Falck, Étienne Gaudron est aussi tisserand. Jean Dor, né à Freistroff en 1787, est dit tisserand de lin dans l’acte de décès de son fils. À Riedseltz, le même métier apparaît chez Michel Hübsch et Georges Klein. En 1849, deux autres tisserands déclarent le décès de la veuve de Georges. Les mentions de tissage remontent au moins au XVIIᵉ siècle dans la liste familiale.',['SIE24','EP376','EP750','TE4','TE3','LY30','GA1','GA2','MD8','CH13','CH14','CH15','CH19']],
 ['Travail de la terre',8,[158,316,638,1276,112,900,1806,1808,3616,3628,7256,7258,14516,58056,3602,30,120,122,246,366,732,1464],'En 1827 à Riedseltz, Pierre Hübsch et Georges Kolb sont tous deux cultivateurs quand leurs enfants se marient. À Seingbouse, Pierre Hamann est aussi cité comme maire. À Riedseltz, le mariage de Marguerite en 1805 donne Michel Heintz, son père, pour cultivateur. L’arbre Jacobs donne à Merlebach trois générations de cultivateurs ou laboureurs chez les Bonhomme.',['CH19','CH21','E','BG1','BG5','BG13']],
 ['Cordonnerie',12,[196,64,66,1260,29008,58016,1822,768,206],'En 1852, le mariage de Charles Schmitt rappelle que son père, lui aussi prénommé Charles, était cordonnier. À Téterchen, Simon Leidinger est cordonnier. Sa signature revient au baptême de deux de ses enfants, en 1750 puis en 1754. Antoine Michel est cité comme cordonnier. Trois arbres attribuent le même métier à Christian Pieper, à Lenzen. Un acte reste à trouver pour le confirmer. À Merlebach, Simon Manck, 32 ans, est cordonnier lorsqu’il déclare avec son père la mort de sa mère Catherine en 1862. À Schwarzenholz, Peter Leinenbach, fils de tailleur, est donné comme cordonnier.',['SW6','SC1','SC2','TE2','TE9','TE8','MD14','P12','PLZ1','PLZ2']],
 ['Maçons et tailleur de pierre',14,[62,124,38,46,92,374,176,11354,924,462,1852],'En 1676 à Hanviller, le curé emploie le mot Maurer pour le maçon Nicolas Brücker. En 1783, le curé de Siewiller écrit en latin le métier de Jean Gossé, maçon, dans le baptême de sa fille Anne Dorothée. À Siersthal, le mariage de 1831 nomme le père de Gaspard Kupper, lui aussi Gaspard, tailleur de pierres à Ormersviller. À Altenstadt, Georges Stübel et son fils Jean sont tous deux maçons. En 1859, Jean signe la déclaration de naissance de Marguerite à Riedseltz. Vingt ans plus tard, le registre du mariage de sa fille le dit maître maçon, en allemand Maurermeister. En Moselle, trois actes de 1872 à 1895 confirment le métier de maçon de Jean Jacques Dor. À Siewiller, Nicolas Pfeiffer est tailleur de pierre dans l’acte de naissance de sa fille, le 6 août 1872. Georges, son père, est maçon en 1837. Aux noces de Nicolas et Marguerite en 1871, il est désigné comme tailleur de pierre. Dans le Saulnois, Michel Burckel attribue le métier de maçon à Jean Girard, à son fils Nicolas et au grand-père de l’épouse de Nicolas, Georges Caquelet.',['SGR7','SGR11','SGR23','BT8','SIE20','KA7','SIE2','SIE3','ESC1','KP1','CH9','CH11','CH12','MD2','MD7','MD8']],
 ['Domestiques et journaliers',15,[25,98,198,398,28,56,58,90,45,88,89,178,179,180,183],'Margareta Mohr est domestique à Sainte-Marie-aux-Chênes le jour de son mariage en 1904. Le 21 janvier 1896, lors de son mariage avec Marie Félicie Robert, Jean-Baptiste Crouvoisier est inscrit comme Knecht, domestique à Donnelay. Le texte en allemand emploie Johann Baptist. En novembre de la même année, il est journalier à Juvelize. Ce métier, rémunéré à la journée, est aussi celui de son père François et de son beau-père Alphonse Robert dans l’acte du mariage. On retrouve ce métier à Siersthal chez les Kupper et les Metz, puis chez les Vachs à Merlebach. Suzanne Vachs est journalière lorsqu’elle se marie en 1859. Sa grand-mère Suzanne Bonhomme avait été servante au moulin de Seingbouse.',['LY23','SC1','SC14','SC16','KA1','KA3','KA5','KM1','VA1','WR3','KP6','CJ2','CJ3','CJ1','CJ4','CJ5','CJ6','LEX1']],
 ['Couverture et zinguerie',16,[4,2],'De 1959 à 1988, le répertoire Sirene enregistre rue de Forbach l’entreprise de couverture et de plomberie de Guillaume Pieper, dit Willy. Nicolas précise que son père Gérard était couvreur-zingueur. Au lendemain de la mort de Willy, l’établissement de sa femme Yvette succède au sien, avec continuité économique. Il reste inscrit à la même adresse jusqu’en 1993. Son acte de décès la dit « commerçante retraitée ». On ignore si elle travaillait elle-même sur les toits. Leur neveu Albert travaille aussi dans la couverture et la plomberie. Un client de Schœneck se souvient de ses travaux de zinguerie.',['ENT1','ENT2','ENT3','ENT6','ENT7','GZ1','PP9','CIV28Y']],
 ['Verrerie',17,[784,1568,3136,3138,6272,12544,2928,5856,2766,5532],'En remontant de Suzanne Bonhomme à Creutzwald, on rencontre Didier. Il aurait exercé comme maître verrier au XVIIᵉ siècle, tout comme son père François selon Edel Melin. Le nom de famille change au fil des relevés. Pour retrouver les deux hommes, il faut aussi chercher Gutmann et Bonnum. Une autre branche mène à Hans Conrad Reppert et à son fils Hans Georg, deux verriers associés à la fondation de la verrerie de Klarenthal en 1662. Dans la branche de Marguerite Schmitt, Christian Schmitt remonte à Martin Schmid, maître verrier à Verrerie-Sophie. L’étude d’Alexander Roth suit cette famille jusqu’à Peter Schmid, verrier en Suisse puis en Forêt-Noire en 1622. Cette scène imaginée évoque le travail du verre soufflé. Aucun portrait de Didier n’est connu dans le fonds.',['BG15','BG32','BG33','SF28','SF19','VSO6','VSO4','VSO17','ROT1']],
 ['Commerce',18,[4,5,584,910,1168,1174,3626],'En août 1727 à Saint-Avold, on inventorie la boutique de François Mathieu, ancien maire et l’un des plus gros marchands de la ville. Il vend de la toile, de la dentelle, des clous et des pipes en terre. Tout indique qu’il s’agit de l’ancêtre de la liste familiale. Cette liste cite aussi Mathias Becker, maire en 1687, et Jean Georges Mathieu, tanneur et maire en 1751, deux charges encore à vérifier. Nicolas Hinzelin était maître drapier. Au XXᵉ siècle, Willy tient son magasin à Merlebach. Le lendemain de sa mort, sa femme Yvette apparaît à son tour au registre des entreprises, à la même adresse. L’acte de décès de 1997 la décrit comme « commerçante retraitée ».',['SAV2','SAV1','E','C1','MAG','ENT1','CIV28Y']],
];
function art(n,alt=''){
 let key='metier-'+(n<0?13:n);return ' <span class="art" role="img" aria-label="Illustration · '+e(alt)+'" style="background-image:var(--'+key+')"></span>'}
function jobCard(i){let [title,n,ids,desc,refs=[]]=jobs[i];modal(title,`${art(n,title)}<small>Illustration de métier</small><p class="mt">${desc}</p>${ids.map(id=>member(P[id])).join('')}${[5,10,16].includes(i)?dossierLink('atelier'):''}${[11,14].includes(i)?dossierLink('altenstadt'):''}${[4,8,14,15].includes(i)?dossierLink('originesbreyer'):''}${i===15?dossierLink('juvelize')+dossierLink('crouvoisier'):''}${[4,7,8,11,13,14].includes(i)?dossierLink('muller'):''}${[8,11,17].includes(i)?dossierLink('bonhomme','Les familles de Merlebach',i===17?4:i===8?9:3):''}${refs.map(ref).join('')}${i<4?ref('FAM'):''}${i===4?'<button class="btn mt" data-act="story">Le sauvetage de Lucien</button>':''}<button class="pill mt" data-album="1">Tous les métiers</button>`)}
function minePhotos(){
 const report=e(S.R1.url);
 return `<section class="mine-photos">
 <h3>Les photographies d’époque</h3>
 <small>Le Républicain Lorrain · Avril 1962</small>
 <a href="${report}#slide-3" target="_blank" rel="noopener noreferrer">Lucien, à gauche, aux côtés de René Pfeiffer ${ic('external')}</a>
 <a href="${report}#slide-5" target="_blank" rel="noopener noreferrer">Les retrouvailles de Lucien et de son frère ${ic('external')}</a>
 <small>Image’Est · Daniel Delboy</small>
 <a href="${e(S.MIN5.url)}" target="_blank" rel="noopener noreferrer">Le puits dans les années 1920 ${ic('external')}</a>
 <small>Houillères du Bassin de Lorraine · Brochure de 2003, p. 15</small>
 <a href="https://www.declic-communication.fr/wp-content/uploads/2021/10/BrochureFinDuCharbonAFreymingMerlebachHistoireDhommes_compressed.pdf#page=17" target="_blank" rel="noopener noreferrer">Le siège de Merlebach vu du ciel et la formation des apprentis mineurs (PDF) ${ic('external')}</a>
 </section>`
}
function photoCredit(info){
 return `<small class="photo-credit"><a href="${info.source}" target="_blank" rel="noopener noreferrer">${e(info.credit)}</a> · <a href="${info.license}" target="_blank" rel="noopener noreferrer">${info.terms||'CC BY-SA 4.0'}</a> · Format réduit</small>`
}
// Les références de tirages restent stables quelle que soit la présentation.
const albumOrder=[10,11,7,8,5,6,4,0,1,2,3,22,23,13,14,15,12,16,17,18,19,20,21,9,24,25,26,27];
function photoIndex(i){
 const current=Number(A.dataset.photo),step=i-current;
 return albumOrder[(albumOrder.indexOf(current)+step+albumOrder.length)%albumOrder.length];
}
let photoOrigin;
function light(i,origin){
 if(origin || !A.open || !A.classList.contains('photo'))photoOrigin=origin;
 const [src,t,id,desc,info,source='D2']=gallery[i];
 A.dataset.photo=i;
 modal(e(t),`<div class="zoom-print"><button class="wide" data-magnify aria-label="Agrandir la photographie" aria-pressed="false">${img(src,info?.alt||t,'class="original"')}</button></div>
 <button class="under print-toggle" data-magnify>${ic('search')} Agrandir la photographie</button>
 <div class="line"><button class="pill" data-photo="${photoIndex(i-1)}">← Avant</button><small>${albumOrder.indexOf(i)+1} / ${gallery.length}</small><button class="pill" data-photo="${photoIndex(i+1)}">Après →</button></div>
 <p class="mt">${e(desc)}</p>${info?photoCredit(info):''}
 ${photoOrigin?`<button class="pill mt" data-dossier="${photoOrigin.key}" data-section="${photoOrigin.passage}">← Revenir au passage</button>`:''}
 ${!info?`<a class="under mt" href="${images[src]}" download="Racines-${src}.jpeg">${ic('camera')} Télécharger le tirage original</a>`:''}
 ${src==='W07-01'?dossierLink('atelier'):i>=13&&i<=21?dossierLink('memoire'):i===12||i===10?dossierLink('famille'):i===23?dossierLink('muller'):i===7||i===8?dossierLink('yvette','Voir les deux portraits dans le groupe',1):id===5?dossierLink('yvette'):''}${member(P[id])}
 ${src==='reumaux'?`<button class="btn mt" data-act="story">Le sauvetage de Lucien ${ic('arrow')}</button>${minePhotos()}`:ref(source)+(src==='W07-01'?ref('MAG')+ref('ENT2'):'')}`,'photo');
}
let familyTab=1;
const livretChild=[900001,900011,900021,1];
const livretSection={1:[1,4],900011:[2,4],900001:[2,5],900021:[3,5]};
function childRecord(i){
 const p=kinName(livretChild[i]),[birth,baptism]=livretSection[p.id];
 return `<div class="child-record"><small>${e(nameOf(p))}</small>
 <button data-dossier="livret" data-section="${birth}">${ic('birth')}<span>${e(p.born)}<small>Saint-Avold</small></span></button>
 <button data-dossier="livret" data-section="${baptism}">${ic('book')}<span>Baptême · ${e(p.baptism)}</span></button></div>`;
}
function familyPage(){
 const tabs=segments('kin',['Les quatre enfants','Autres générations','Proches'],familyTab);
 return tabs+(familyTab===2?relativesIndex():familyTab?dossierGrid():`<div class="quartet mt">${kinOrder.map(i=>{const [name,other,job,ch,pic]=family[i];return `<article class="fam" id="fam${i}"><button data-job="${kinJob(i)}" class="wide" aria-label="Métier de ${name}">${img('metier-'+pic,'Illustration · '+job)}</button><div class="pad"><h2>${name}</h2>${childRecord(i)}<button class="under" data-job="${kinJob(i)}">${job} ${ic('next')}</button>${other?`<div class="hint">Avec ${other}</div>`:''}${ch.map(([n,d])=>`<div class="child"><b>${ic('birth')} ${n}</b>${d}</div>`).join('')}</div></article>`}).join('')}</div><p class="sm mt">Le livret de famille donne les prénoms, les naissances et les baptêmes. Nicolas a renseigné les métiers et les familles de chacun. Les illustrations de métiers sont imaginaires.</p><button class="btn mt" data-dossier="livret">${ic('book')} Du mariage aux quatre baptêmes</button> <button class="btn mt" data-kin="1">Découvrir les autres générations ${ic('arrow')}</button>`)}
const segments=(name,labels,sel)=>`<div class="seg">${labels.map((x,i)=>`<button class="${i===sel?'active':''}" data-${name}="${i}">${x}</button>`).join('')}</div>`;
// The two long stories, one for each side of the family.
const chronicles=[
 [6,'vitrine','Willy Pieper · 1931','La médaille de papier','Un apprenti ferblantier gagne le bronze. Le journal prévient qu’il n’y aura pas de médaille.'],
 [7,'mine','Lucien Leydinger · 1962','Vingt-six heures sous terre','Au fond de la mine, deux hommes frappent sur un tuyau pour dire qu’ils sont vivants.']
];
function albumPage(){
 const stories=[[8,'Le plombier de Sarrelouis','De la Sarre à Merlebach, le parcours d’Auguste dans le tableau familial.','metier-1'],[5,'Yvette et Micheline','Camarades de classe à Sainte-Barbe, elles deviennent tante et nièce en 1952.','W03-01','yvette'],[1168,'La boutique de 1727','Toiles, dentelle, clous et pipes en terre chez François Mathieu, marchand à Saint-Avold.','metier-18','muller',12],[134,'Cinq boulangers à Sarrelouis','Dans la forteresse de Vauban, le pain est une affaire de famille.','sarrelouis-place','sarrelouis',1],[271,'Le peintre de Saint-Avold','Deux mots latins pour Valentin Metzinger dans le registre de Ljubljana.','saint-valentin-detail','peintre',3],[542,'Des Melling au Bosphore','La famille d’Agnès, sa fille aînée, mène jusqu’au palais d’une sultane.','palais-bosphore','peintre',4],[1086,'À l’enseigne du Grand-Cerf','Treize hottes de vin et soixante serviettes dans une auberge de 1706.','metier-6','peintre']];
 return segments('album',['Récits','Métiers','Photos'],album)+[
 ()=>`<div class="covers mt">${chronicles.map(([page,src,who,title,text])=>`<button class="tile" data-nav="${page}">${img(src,'')}<span class="cap"><small>${who}</small><b>${title}</b><span>${text}</span></span></button>`).join('')}</div><div class="trio mt">${stories.map(([n,t,d,src,key,part])=>`<button class="tile" ${key?`data-dossier="${key}"${part?` data-section="${part}"`:''}`:`data-id="${n}"`}>${img(src,'','loading="lazy"')}<span class="cap"><small>${short(P[n])}</small><b>${t}</b><span>${d}</span></span></button>`).join('')}</div>`,
 ()=>`<div class="trio crafts mt">${jobs.map(([t,p,ids],i)=>`<button class="tile" data-job="${i}">${img('metier-'+(p<0?13:p),'','loading="lazy"')}<span class="cap"><b>${t}</b><small>${i<4?['Nicolas','Emilie','Elisabeth','Magali'][i]:ids.length===1?'1 personne citée':ids.length+' personnes citées'}</small></span></button>`).join('')}</div>`,
 ()=>`<div class="wall mt">${albumOrder.map(i=>{const [src,t,,,info]=gallery[i];return `<button data-photo="${i}">${img(src,info?.alt||t,'loading="lazy"')}<b>${e(t)}</b><small>${e(info?.credit||'Fonds familial')}</small></button>`}).join('')}</div>`
 ][album]()+`<p class="sm mt">${album===2?'Les tirages de famille proviennent des documents transmis les 15 et 21 décembre 2014. La photographie du puits Reumaux date de 2017. Le tableau, la gravure et le plan de Sarrelouis appartiennent au domaine public.':'Les illustrations de métiers et de récits sont des scènes imaginées. Les portraits de famille se trouvent dans Photos.'}</p>`;
}
const entries=[];
entries.push(
 {p:P[2],other:P[3],dt:'21 juillet 1979',type:'Mariage religieux',loc:'Église Notre-Dame, cité La Chapelle',dossier:'livret',section:4},
 {p:P[10],dt:'5 janvier 1927',type:'Décret',loc:'Naturalisation · Merlebach',dossier:'originesbreyer',section:18},
 {p:P[11],dt:'5 janvier 1927',type:'Décret',loc:'Réintégration · Merlebach',dossier:'originesbreyer',section:18},
 {p:P[4],dt:'11 septembre 1931',type:'Distinction',loc:'Palmarès des apprentis ferblantiers · Merlebach',dossier:'journaux',section:22},
 {p:P[4],dt:'18 avril 1937',type:'Entreprise',loc:'Annonce de réouverture de la ferblanterie · Merlebach',dossier:'journaux',section:25},
 {p:P[4],dt:'19 juillet 1949',type:'Entreprise',loc:'Recrutement de deux apprentis · Merlebach',dossier:'journaux',section:27},
 {p:P[6],dt:'2 septembre 1936',type:'Presse',loc:'La cigogne chez les Leydinger-Walter · Merlebach',dossier:'journaux',section:0},
 {p:P[13],dt:'14 mai 1939',type:'Distinction',loc:'Remise de la médaille à Freyming · Salle Gabrys',dossier:'journaux',section:4},
 {p:P[13],dt:'28 juillet 1938',type:'Distinction',loc:'Médaille de bronze de la Famille française · Journal officiel du 10 août',dossier:'originesleydinger',section:10},
 {p:P[25],dt:'6 février 1931',type:'Distinction',loc:'Médaille de bronze de la Famille française · Sept enfants à Freyming',dossier:'originesleydinger',section:111},
 {p:P[25],dt:'4 mai 1949',type:'Publication',loc:'Les sept enfants de Marguerite à nouveau au Journal officiel',dossier:'originesleydinger',section:40},
 {p:P[19],dt:'16 octobre 1872',type:'Rectification',loc:'Prénom de Marie Dor · Merlebach',dossier:'muller'},
 {p:P[18],dt:'11 novembre 1890',type:'Déclaration',loc:'Naissances d’Élisabeth et Henri · Merlebach',dossier:'muller'},
 {p:P[28],dt:'3 novembre 1896',type:'Déclaration',loc:'Naissance de Joseph · Juvelize',dossier:'crouvoisier'},
 {p:P[5],dt:'26 octobre 1988',type:'Entreprise',loc:'Succession de l’établissement de Willy · Freyming-Merlebach',dossier:'atelier',section:7},
 {p:P[5],dt:'31 mars 1993',type:'Entreprise',loc:'Fermeture · Couverture, Freyming-Merlebach',dossier:'atelier'},
 {p:P[5],dt:'9 juin 1941',type:'Communion',loc:'Merlebach',dossier:'yvette'},
 {p:P[6],dt:'10 avril 1962',type:'Éboulement',loc:'Puits Reumaux, Merlebach',story:true},
 {p:P[6],dt:'11 avril 1962',type:'Sauvetage',loc:'Puits Reumaux, Merlebach',story:true}
);
const months='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(' ');
function sortD(d){return Number(yr(d))*10000+(months.findIndex(t=>d.includes(t))+1)*100+(Number(d.match(/^(\d{1,2})(?:er)?\b/)?.[1])||0)}
let century=0,kind='',scope='all',timeQuery='';
const filters={all:'Toute la famille',line:'Ascendance',kin:'Les proches',willy:'Autour de Willy',yvette:'Autour d’Yvette',lucien:'Autour de Lucien',liliane:'Autour de Liliane'};
const firstAncestor=p=>P[p.id]?p.id:familyTrail.get(p.id).anchor;
const pendingLink=p=>P[p.id]?uncertain(p):familyTrail.get(p.id).possible;
const inGroup=p=>scope==='all'||(scope==='line'?!!P[p.id]:scope==='kin'?!P[p.id]:
 paths[firstAncestor(p)].some(r=>r.includes(({willy:4,yvette:5,lucien:6,liliane:7})[scope])));
const eventIndex=new WeakMap();
function eventText(a){
 if(!eventIndex.has(a)){
  const names=[a.p,a.other].filter(Boolean).map(p=>p.id===4||p.id===5?nameWords(p).name+' '+short(p):nameWords(p).name);
  eventIndex.set(a,fold([...names,a.dt,a.loc,a.type].join(' ')));
 }
 return eventIndex.get(a);
}
const eventCentury=a=>Math.floor(+yr(a.dt)/100);
function datesInScope(period=century){
 const terms=fold(timeQuery).split(/\s+/).filter(Boolean);
 return entries.filter(a=>(!kind||a.type===kind)&&(!period||eventCentury(a)===period)
  &&(inGroup(a.p)||(a.other&&inGroup(a.other)))
  &&(pistes||!(pendingLink(a.p)||a.other&&pendingLink(a.other)))
  &&terms.every(t=>eventText(a).includes(t)));
}
function eventButton(a){
 const action=a.story?'data-act="story"':a.dossier?`data-dossier="${a.dossier}" ${a.section===undefined?'':'data-section="'+a.section+'"'}`:
  P[a.p.id]?`data-id="${a.p.id}"`:`data-relative="${a.p.id}"`;
 const title=nameOf(a.p)+(a.other?' et '+nameOf(a.other):'');
 const detail=[a.type,a.loc,a.other&&a.p.id===14?'Date à vérifier':'',
  pendingLink(a.p)||a.other&&pendingLink(a.other)?'Lien à vérifier':a.p.online?'À vérifier':''].filter(Boolean).join(' · ');
 return `<button ${action} style="--tone:${color[branches[firstAncestor(a.p)]]}"><span class="when">${e(a.dt)}</span><span><b>${e(title)}</b><small>${e(detail)}</small></span>${ic('next')}</button>`;
}
// The next dates among direct ancestors, closest generations first. Living people and recent deaths are left out.
function comingDates(now=new Date()){
 const today=new Date(now.getFullYear(),now.getMonth(),now.getDate()),near=new Map();
 for(const a of entries){
  const m=/^(\d{1,2})(?:er)? (\S+) (\d{4})$/.exec(a.dt),month=m?months.indexOf(m[2]):-1;
  if(month<0||!P[a.p.id]||uncertain(a.p)||[a.p,a.other].some(p=>p&&!p.died&&!(+yr(p.born)<1916)))continue;
  if(a.type==='Décès'&&now.getFullYear()-m[3]<30)continue;
  const next=new Date(today.getFullYear(),month,+m[1]);if(next<today)next.setFullYear(next.getFullYear()+1);
  const wait=Math.round((next-today)/864e5),rank=a.p.generation,key=a.type+a.dt+(a.p.id);
  if(wait<=45&&!near.has(key))near.set(key,{...a,wait,rank,years:next.getFullYear()-m[3]});
 }
 return [...near.values()].sort((a,b)=>a.rank-b.rank||a.wait-b.wait).slice(0,3).sort((a,b)=>a.wait-b.wait);
}
function comingBlock(){
 const list=comingDates();if(!list.length)return '';
 return `<section><h2 class="coming">Bientôt dans la famille</h2><div class="timeline soon">${list.map(a=>eventButton({...a,dt:(a.wait?a.wait===1?'Demain':'Dans '+a.wait+' jours':'Aujourd’hui'),loc:[a.dt,a.years+' ans',a.loc].filter(Boolean).join(' · ')})).join('')}</div></section>`;
}
// For readers who come back, newest first: a day, a title, one line, then the story, the person or the page it opens. Add each publication at the top and keep six.
const news=[
 ['31 décembre 2026','Les trois anniversaires de Gengenbach','Sur la piste de Rose Walter, un chiffre change l’âge de Serafine, un autre déplace son anniversaire de neuf jours. Les deux journaux sont ouverts à la bonne page.','dixmars'],
 ['31 décembre 2026','Était-ce notre Jules à la table des Degeimbre ?','À Beauraing, deux récits du soir du 29 novembre 1932 nomment un Jules Defesche. Celui de la famille avait dix-huit ans. Un homonyme reste possible.','julesbeauraing'],
 ['31 décembre 2026','Héloïse et le témoin de la ligne 100','Une signature sur l’acte de naissance de Cécile nous ramène au recensement de 1891. Le témoin figure probablement juste sous le nom de la mère. Tous deux travaillent dans l’imprimerie.','imprimeriemesnil'],
 ['31 décembre 2026','Les quatre-vingts diamants de Hatice','À Constantinople, une princesse confie quatre-vingts diamants au neveu du peintre Joseph Melling. Elle veut les faire coudre sur un étui à peigne. Une piste du côté de Willy.','hatice'],
 ['31 décembre 2026','Le futur peintre de la ligne 917','En 1906, le nom du patron d’Émile, jeune clerc d’huissier, mène chez les Driesbach. Leur fils Jean a quatre mois. Une piste du côté de Liliane.','clercemile'],
 ['31 décembre 2026','Le père d’Élisabeth est à la page suivante','Sur une branche probable de Lucien, la table des mariages envoie au mauvais couple. Au n° 78, une ouvrière de vingt-deux ans signe juste au-dessus de son père.','deuxleidinger'],


];
const newsPages={search:'data-act="search"',questions:'data-archive="3"',dossiers:'data-kin="1"',lucien:'data-act="story"'};
const newsAction=to=>newsPages[to]?newsPages[to]:typeof to==='number'?`data-id="${to}"`:(([file,i])=>`data-dossier="${file}" data-section="${i}"`)(passagesDirects[to]);
const newsBlock=()=>`<section><h2 class="coming">Du nouveau</h2><div class="timeline soon">${news.map(([day,title,line,to])=>`<button ${newsAction(to)} style="--tone:var(--accent)"><span class="when">${day}</span><span><b>${glue(title)}</b><small>${glue(line)}</small></span>${ic('next')}</button>`).join('')}</div></section>`;
// What happened around the family: a date, a sentence, the page that says so.
const wiki='https://fr.wikipedia.org/wiki/';
const landmarks=[
 ['septembre 2003','L’extraction du charbon s’arrête à Merlebach, au puits Vouters.',wiki+'Freyming-Merlebach'],
 ['février 1971','Merlebach et Freyming deviennent une seule ville.',S.BR1.url],
 ['1er janvier 1957','La Sarre rejoint l’Allemagne fédérale.',wiki+'Sarre_(protectorat)'],
 ['5 décembre 1944','Des chasseurs français, puis l’armée américaine, entrent dans Merlebach.',S.EV1.url],
 ['1er mai 1944','Merlebach est bombardé, puis encore en décembre et en janvier. Six personnes meurent et 55 maisons sont détruites.',S.EV1.url],
 ['19 août 1942','Le service dans l’armée allemande devient obligatoire pour les jeunes Mosellans.',wiki+'Malgré-nous'],
 ['30 novembre 1940','L’Allemagne annexe la Moselle. Merlebach et Freyming sont réunis sous le nom de Merlenbach-Freymengen.',wiki+'Freyming-Merlebach'],
 ['1er septembre 1939','Merlebach est évacué vers Civray, dans la Vienne. Freyming part vers L’Isle-Jourdain.',S.EV1.url],
 ['13 janvier 1935','La Sarre vote son retour à l’Allemagne, avec 90,7 % des voix.',wiki+'Territoire_du_bassin_de_la_Sarre'],
 ['10 janvier 1920','Le traité de Versailles s’applique. La Sarre passe sous le contrôle de la Société des Nations.',wiki+'Territoire_du_bassin_de_la_Sarre'],
 ['11 novembre 1918','L’armistice. La Moselle et l’Alsace redeviennent françaises.',wiki+'Freyming-Merlebach'],
 ['août 1914','La guerre commence. Les hommes de Moselle se battent sous l’uniforme allemand.',wiki+'Freyming-Merlebach'],
 ['1900','Merlebach grandit « à l’américaine » autour du charbon, écrira Joseph Rohr.',S.RO1.url],
 ['10 mai 1871','Traité de Francfort. Merlebach et Riedseltz deviennent allemands.',wiki+'Traité_de_Francfort_(1871)'],
 ['20 novembre 1815','Sarrelouis, fondée par Louis XIV, devient prussienne.',wiki+'Sarrelouis'],
 ['20 septembre 1792','Les mairies remplacent les curés pour écrire les naissances, les mariages et les décès.',wiki+'Histoire_de_l’état_civil_en_France'],
 ['septembre 1781','Freyming devient français, quinze ans après Merlebach.',S.ELC9.url],
 ['février 1766','Le duc Stanislas meurt. La Lorraine devient française, et Merlebach avec elle.',wiki+'Duché_de_Lorraine'],
 ['5 août 1680','On pose la première pierre de Sarrelouis, une ville forte française.',wiki+'Sarrelouis'],
 ['1629','Merlebach construit sa première chapelle, dédiée à la Nativité de la Vierge.',S.RO1.url],
 ['1618','La guerre de Trente Ans commence. Elle laisse la Lorraine ruinée et dépeuplée pour de longues années.',wiki+'Guerre_de_Trente_Ans'],
 ['20 septembre 1602','Pierre Ernest de Créhange fonde Freyming dans la forêt. Ses habitants sont dispensés de certaines taxes.',S.ELC9.url],
 ['1590','Un texte cite la ferme Glashutte, « la verrerie ». Merlebach grandira autour d’elle.',S.RO1.url]];
const landmarkRow=([dt,text,url])=>`<a class="mark" href="${e(url)}" target="_blank" rel="noopener noreferrer"><span class="when">${dt}</span><span>${e(text)}</span>${ic('next')}</a>`;
// They answer to the search box too, but not to a kind of event, since they belong to nobody.
const landmarksOf=decade=>{const terms=fold(timeQuery).split(/\s+/).filter(Boolean);
 return kind?[]:landmarks.filter(m=>Math.floor(+yr(m[0])/10)*10===decade&&terms.every(t=>fold(m[0]+' '+m[1]).includes(t)))};
function decades(list){
 const groups=new Map();
 for(const a of list){const d=Math.floor(+yr(a.dt)/10)*10;if(!groups.has(d))groups.set(d,[]);groups.get(d).push(a)}
 return `<div class="timeline">${[...groups].map(([d,rows])=>{
  const marks=landmarksOf(d),all=[...rows.map(a=>[sortD(a.dt),eventButton(a)]),...marks.map(m=>[sortD(m[0]),landmarkRow(m)])].sort((a,b)=>b[0]-a[0]);
  return `<section><h2>${d}</h2><div style="--estimate:${all.length*69}px">${all.map(r=>r[1]).join('')}</div></section>`}).join('')}</div>`;
}
const timeScopes={all:'chrono',line:'chronoascendance',kin:'chronoproches',willy:'chronowilly',yvette:'chronoyvette',lucien:'chronolucien',liliane:'chronoliliane'};
function timeKey(){
 const params=new URLSearchParams();
 if(century)params.set('periode',century*100);
 if(kind)params.set('type',kind);
 if(timeQuery.trim())params.set('q',timeQuery.trim());
 const query=params.toString();
 return timeScopes[scope]+(query?'?'+query:'');
}
function readTimeKey(key){
 const [route,query]=key.split('?');
 const group=Object.keys(timeScopes).find(k=>timeScopes[k]===route);
 if(!group)return false;
 const params=new URLSearchParams(query),period=Number(params.get('periode'))/100,type=params.get('type');
 scope=group;
 century=entries.some(a=>eventCentury(a)===period)?period:0;
 kind=entries.some(a=>a.type===type)?type:'';
 timeQuery=params.get('q')||'';
 return true;
}
function timeResults(){
 // Keep the other periods available when the reader narrows the list to a century.
 const all=datesInScope(0),list=century?all.filter(a=>eventCentury(a)===century):all;
 const totals=new Map(entries.map(a=>[eventCentury(a),0]));
 for(const a of all)totals.set(eventCentury(a),totals.get(eventCentury(a))+1);
 const max=Math.max(1,...totals.values());
 const count=n=>thousands(n)+' événement'+(n>1?'s':'');
 const bars=[...totals].map(([n,num])=>{
  const label=n+'00 – '+n+'99 · '+count(num);
  return `<button data-century="${n}" aria-pressed="${n===century}" title="${label}" aria-label="${label}" ${num||n===century?'':'disabled'}>
   <span>${thousands(num)}</span><i style="--height:${num?Math.max(2,Math.round(52*num/max)):0}px"></i><b>${n}00</b></button>`;
 }).join('');
 const filtered=century||kind||timeQuery||scope!=='all';
 return `<div class="time-overview" role="group" aria-label="Événements par période de cent ans">${bars}</div>
 <div class="line time-summary"><span role="status">${count(list.length)}${century?' de '+century+'00 à '+century+'99':''}</span>
 ${filtered?'<button class="under" data-time-clear>Effacer les filtres</button>':''}</div>
 ${list.length?decades(list):'<p class="mt">Aucun événement trouvé. Essayez un autre nom ou élargissez la période.</p>'}`;
}
function chrono(){
 const control=(id,title,options,sel)=>`<label class="sel"><select id="${id}" aria-label="${title}">${options.map(([k,v])=>`<option value="${e(k)}" ${k===sel?'selected':''}>${e(v)}</option>`).join('')}</select><i>${ic('down')}</i></label>`;
 const times=[...new Set(entries.map(eventCentury))].map(n=>[n,n+'00 – '+n+'99']);
 const types=[...new Set(entries.map(a=>a.type))].sort((a,b)=>a.localeCompare(b,'fr'));
 return `<div class="timefilters">
  <label class="find">${ic('search')}<input type="search" id="time-query" aria-label="Rechercher dans la chronologie" placeholder="Nom, lieu ou année" autocomplete="off" value="${e(timeQuery)}"></label>
  ${control('scope','Branche familiale',Object.entries(filters),scope)}
  ${control('when','Période',[[0,'Toutes les années'],...times],century)}
  ${control('etype','Type d’événement',[['','Tous les événements'],...types.map(t=>[t,t])],kind)}
 </div>
 <p class="sm mt">Choisir une barre pour filtrer par période de cent ans. Les dates approximatives gardent l’année indiquée.</p>
 <div id="time-results">${timeResults()}</div>`;
}
const towns={};
const townName=name=>name.split(/ \(|, /)[0].replace(/^Saarlouis$/,'Sarrelouis');
const coordinates=new Map(Object.entries(data.coords).map(([k,xy])=>[townName(k),xy]));
function addLifeEvents(p){
 for(const [type,dt,loc] of [['Naissance',p.born,p.bp],['Baptême',p.baptism,p.baptismPlace],['Décès',p.died,p.dp],['Inhumation',p.burial,p.burialPlace]]){
  if(yr(dt)){
   const page=type==='Décès'&&p.id===2?1:livretSection[p.id]?.[type==='Baptême'?1:0];
   entries.push({type,dt,loc,p,...(page!==undefined?{dossier:'livret',section:page}:{})});
  }
  if(!loc)continue;
  const name=townName(loc);
  (towns[name]??={xy:coordinates.get(name),events:[]}).events.push([p,type,dt]);
 }
}
function addWedding(p,other,wedding){
 const [dt,loc]=wedding.split(/ à | · /);
 if(yr(dt))entries.push({type:'Mariage',dt,loc,p,other,...(p.id===2&&other.id===3?{loc:loc+' · 16 h 15',dossier:'livret',section:0}:{})});
}
// The country changed around people who stayed. One life for each of the four families.
const rulers={F:['France','#6ea6cf'],D:['Prusse, puis Allemagne','#eeb24a'],L:['Duché de Lorraine','#55789a'],S:['Sarre à part','#8ba3b9']};
const ruled=[
 ['Merlebach',[[1700,'L'],[1766,'F'],[1871,'D'],[1918,'F'],[1940,'D'],[1944,'F']],[9,22]],
 ['Riedseltz',[[1700,'F'],[1871,'D'],[1918,'F'],[1940,'D'],[1945,'F']],[30]],
 ['Sarrelouis',[[1700,'F'],[1815,'D'],[1920,'S'],[1935,'D'],[1945,'S'],[1957,'D']],[50]]];
function borders(){
 const from=1700,to=new Date().getFullYear(),at=y=>((y-from)/(to-from)*100).toFixed(2);
 const strip=(times,a,b)=>times.map(([y,r],i)=>[Math.max(y,a),Math.min(times[i+1]?.[0]??to,b),r]).filter(([y,z])=>z>y);
 const land=(r,y,z)=>r!=='D'||y<1871&&z>1871?rulers[r][0]:z>1871?'Allemagne':'Prusse';
 const said=([y,z,r])=>`${land(r,y,z)} de ${y} à ${z===to?'aujourd’hui':z}`;
 const bars=list=>list.map(([y,z,r])=>`<i style="left:${at(y)}%;width:${(at(z)-at(y)).toFixed(2)}%;background:${rulers[r][1]}" title="${said([y,z,r])}">${z-y>44?land(r,y,z):''}</i>`).join('');
 return `<figure class="borders"><h2>Les frontières ont bougé, pas les villages</h2>
 <p>Marguerite Muller et Nicolas Kupper sont nés à Merlebach, dans l’Empire allemand. Ils y sont morts, en France. À Riedseltz, Laurent Hübsch a vécu l’inverse.</p>
 <ul>${Object.values(rulers).map(([name,tone])=>`<li style="--tone:${tone}">${name}</li>`).join('')}</ul>
 ${ruled.map(([place,times,lives])=>{const all=strip(times,from,to);
  return `<div class="strip"><b>${place}</b><div role="img" aria-label="${place} : ${all.map(said).join(', ')}">${bars(all)}</div></div>`+
  lives.map(id=>{const a=+yr(P[id].born),b=+yr(P[id].died),own=strip(times,a,b);
   return `<div class="strip life"><button class="under" data-id="${id}">${short(P[id])}</button><div role="img" aria-label="${own.map(said).join(', ')}">${bars(own)}<span style="left:${at(a)}%">${a}</span><span style="left:${at(b)}%">${b}</span></div></div>`}).join('')}).join('')}
 <div class="strip years"><b></b><div>${[1700,1750,1800,1850,1900,1950,2000].map(y=>`<span style="left:${at(y)}%">${y}</span>`).join('')}</div></div>
 <figcaption>La Sarre est à part de 1920 à 1935 sous la Société des Nations, puis de 1945 à 1956 sous administration française. Jakob Mohr naît à Schwarzenholz et meurt à Pflugscheid, près de Sarrelouis et de Sarrebruck. Sources : <a class="under" href="${S.RO1.url}" target="_blank" rel="noopener noreferrer">Joseph Rohr</a>, <a class="under" href="${wiki}Traité_de_Francfort_(1871)" target="_blank" rel="noopener noreferrer">traité de Francfort</a>, <a class="under" href="${wiki}Sarrelouis" target="_blank" rel="noopener noreferrer">Sarrelouis</a>, <a class="under" href="${wiki}Traité_de_Ryswick" target="_blank" rel="noopener noreferrer">traité de Ryswick</a>.</figcaption></figure>`;
}
let town='Merlebach',mapScale=1,tx=0,ty=0;
function atlas(){let cities=Object.keys(towns).sort((a,b)=>a.localeCompare(b,'fr'));return `<div class="atlas"><section class="sheet mapbox"><div id="map"></div><div class="mapctrl"><button class="ib" data-map="1.55" aria-label="Zoom avant">${ic('plus')}</button><button class="ib" data-map=".645" aria-label="Zoom arrière">${ic('minus')}</button><button class="ib" data-map="0" aria-label="Réinitialiser la carte">${ic('center')}</button></div></section><aside class="sheet pad"><label class="sel"><select id="town" aria-label="Choisir un lieu">${cities.map(n=>`<option ${n===town?'selected':''} value="${e(n)}">${e(n)} (${towns[n].events.length})</option>`).join('')}</select><i>${ic('down')}</i></label><div id="towns"></div></aside></div><p class="sm mt">Naissances, baptêmes, décès et inhumations des ascendants et des proches. Un baptême peut être classé au village de la famille dans la paroisse. Les repères indiquent approximativement les centres des localités. Les lieux éloignés ou ambigus restent dans la liste. Fond de carte simplifié d’après l’API Géo et France GeoJSON. Coordonnées allemandes arrondies d’après <a class="under" href="https://www.geonames.org/export/" target="_blank" rel="noopener noreferrer">GeoNames</a> (<a class="under" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener noreferrer">CC BY 4.0</a>).</p>${borders()}`}
const project=([x,y])=>[(x-5.67)*290,(49.59-y)*440];
function drawMap(){
 const el=$('#map');let pts=Object.entries(towns).filter(([n,v])=>v.xy);
 el.innerHTML=`<svg viewBox="0 0 808 496" role="group" aria-label="Carte des communes"><g transform="translate(${404+tx} ${248+ty})scale(${mapScale})translate(-404 -248)">${data.bounds.map(([n,p])=>`<path fill="${n==='57'?'#1f4260':n==='67'?'#19354f':'#132a40'}" stroke="#47698a" stroke-width="1" d="M${p.map(c=>project(c).map(n=>n.toFixed(1)).join(',')).join('L')}Z"/>`).join('')}
 ${[['Sarre',373,83],['Moselle',398,282],['Bas-Rhin',598,391],['Meurthe-et-Moselle',69,468]].map(([n,x,y])=>`<text font-size="14" fill="#86a0b8" x="${x}" y="${y}">${n}</text>`).join('')}
 ${pts.sort(([a],[b])=>(a===town)-(b===town)).map(([n,v])=>{
 let [x,y]=project(v.xy),hot=town===n,sz=3+Math.sqrt(v.events.length)*1.35,show=hot||['Saint-Avold','Riedseltz','Sarrelouis','Apach','Sarreguemines','Juvelize'].includes(n);
 return `<g data-town="${e(n)}" tabindex="0" role="button" aria-pressed="${hot}" aria-label="${e(n)}" transform="translate(${x} ${y})scale(${1/mapScale})"><title>${e(n)} · ${v.events.length}</title><circle r="${hot?sz+4:sz}" fill="${hot?'#fff3d6':'#f0b84a'}" stroke="#0a1724" stroke-width="1.4"/>${show?`<text x="${n==='Saint-Avold'?-9:9}" y="${hot?-16:17}" text-anchor="${n==='Saint-Avold'?'end':'start'}" style="paint-order:stroke;stroke:#10263a;stroke-width:4;fill:#eef3f8;font-size:15px;font-weight:600">${e(n)}</text>`:''}</g>`}).join('')}</g></svg>`;
 el.querySelectorAll('g[data-town] text').forEach(t=>{let a=t.parentElement;a.parentElement.append(a);if(a.dataset.town==='Riedseltz'&&town!=='Riedseltz')t.setAttribute('y','32');if(a.dataset.town==='Juvelize'&&town!=='Juvelize')t.setAttribute('y','30')});$('#town').value=town;let t=towns[town];$('#towns').innerHTML=`<h2 class="mt">${e(town)}</h2>${!t.xy?'<small>Hors de la carte régionale</small>':''}${t.events.map(([p,k,d])=>P[p.id]?member(p,k):relativeMember(p.id,[k,d,pendingLink(p)?'Lien à vérifier':''].filter(Boolean).join(' · '),false)).join('')}`;
}
function mapInit(){let el=$('#map'),p;el.onpointerdown=ev=>{p=[ev.clientX,ev.clientY,tx,ty]};el.onpointermove=ev=>{if(!p)return;let dx=ev.clientX-p[0],dy=ev.clientY-p[1];if(Math.abs(dx)+Math.abs(dy)<5)return;el.setPointerCapture(ev.pointerId);tx=p[2]+dx*808/el.clientWidth;ty=p[3]+dy*808/el.clientWidth;drawMap()};el.onpointerup=el.onpointercancel=()=>p=null;drawMap()}

