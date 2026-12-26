// Les fiches Sosa vivent dans P. Les autres personnes et les liens viennent de l’export.
const relatives=entourage.people, disputed=new Set(entourage.challenged);
const households=new Map(), kinship=new Map(), familyTrail=new Map();
const circle=p=>p.id===1?'la fratrie':p.id===2838?nameOf(p):short(p);
const kinName=id=>P[id]||relatives[id];
function linkKin(a,b,role,possible=false){
 if(a===b)return;
 if(!kinship.has(a))kinship.set(a,new Map());
 kinship.get(a).set(b,{id:b,role,possible});
}
for(const f of entourage.families){
 for(const id of [...f.adults,...f.children]){
  if(!households.has(id))households.set(id,[]);
  households.get(id).push(f);
 }
 for(const id of f.adults){
  for(const spouse of f.adults)linkKin(id,spouse,f.married?'Union':'Autre parent',!!f.uncertainCouple);
  for(const child of f.children){
   linkKin(id,child,'Enfants',disputed.has(child));
   linkKin(child,id,'Parents',disputed.has(child));
  }
 }
 for(const id of f.children)for(const sib of f.children)
  linkKin(id,sib,'Fratrie',disputed.has(id)||disputed.has(sib));
}
for(const [a,b] of entourage.siblings){
 linkKin(a,b,'Fratrie');
 linkKin(b,a,'Fratrie');
}
for(const [a,b] of entourage.possible){
 linkKin(a,b,'Fratrie',true);
 linkKin(b,a,'Fratrie',true);
}
for(const [a,b,role] of entourage.associations){
 const possible=role.endsWith(' possible');
 linkKin(a,b,possible?role.slice(0,-9):role,possible);
}
// Rejoindre la fiche d’ascendance la plus proche en privilégiant la fratrie de la personne.
const pending=Object.keys(P).map(Number).filter(n=>kinship.has(n)).sort((a,b)=>a-b);
for(const id of pending)familyTrail.set(id,{anchor:id,possible:uncertain(P[id])});
for(const n of pending){
 const trail=familyTrail.get(n);
 for(const link of kinship.get(n).values()){
  if(familyTrail.has(link.id))continue;
  familyTrail.set(link.id,{anchor:trail.anchor,via:n,localDoubt:!!(trail.localDoubt||link.possible),possible:trail.possible||link.possible});
  pending.push(link.id);
 }
}
const kinSections={
 ernestcambrai:[968023, 960375],
 alfredsaintrambert:[968031],
 dorchesterhewener:[965779, 965780, 920003],
 cousinsrosselange:[960380, 968031, 960382, 968023],
 augustthiry:[965427],
 josefberinger:[960066, 960075],
 mangsoldats:[965311, 965317, 965312],
 hostenbach1918:[965443, 965420],
 neuvechapelle1914:[965420],
 evade1928:[965453],
 woippy1927:[900102],
 mersey1833:[971091, 971093, 971092, 971094, 971095, 971096, 971097],
 mariageseugene:[971002, 971003, 971004, 971005, 971006, 971007, 971008, 971009],
 antoinette:[971014, 971015, 971016, 971017, 971018, 971019, 971020, 971021, 971022, 971023, 971024, 971025, 971026, 971027, 971028, 971029, 971030],
 amende1763:[971042, 971041],
 achat1759:[971038, 971042, 971001],
 entlebuch:[971088, 971089, 971090],
 grunwald1660:[971044, 971045, 971046, 971047, 971048, 971036, 971037, 971039, 971040],
 samuelschmid:[971058, 971061, 971069, 971060, 971062, 971063, 971064, 971065, 971066, 971067, 971068, 971049, 971050, 971051, 971052, 971053, 971054, 971055, 971056, 971057, 971072, 971073, 971074, 971075, 971076],
 peterschmid:[971082, 971083, 971084, 971085, 971071, 971080],
 quatrefreres:[971078, 971079, 971080, 971081],
 naviaux:[970048,970049,970118,970119,970120,970121],
 marienaviaux:[970122,970123,970124,970027,970032,970011],
 noceswanlin:[970125,970126,970129,970130,970131,970132,970133,970134,970108],
 paulwanlin:[970108,970109,970044,970020,970127,970128],
 deuxherbiet:[970135,970136,970137,970138,970139,970109,970127,970128],
 parentswanlin:[970130,970157,970158,970132,970159,970160,970134,970161,970162],
 godfroid:[970043,970019,970106,970107,970140,970141,970142,970143,970144],
 emiliadelisee:[970018,970104,970105,970145,970146,970147,970148],
 enfantscompere:[970149,970150,970151,970152,970153,970154,970155,970113,970156,970112],
 limiteswanlin:[970140,970141,970125,970126,970161,970162],
 jacobperger:[5408,5409,965847,965848],
 henricusmang:[965847,965848,5408],
 signaturedufils:[94,95,189],
 enfantsmeyer:[378,379,189,960317,960318,960319],
 postroff:[378,379,756,757,758,759],
 catherineeywiller:[191,382,383],
 lorenzspaeth:[969318,969319,969590,969591,969592,969324,969300],
 marraineshaigerach:[969591,969339,969340,969590,969592,969324,969344,969300,969318],
 siegfrit:[126,127,252,253,254,255,967049],
 troisprenoms:[189,94,188,378,379,960319],
 santer:[5409,5408,965899],
 registreslenzen:[32, 64, 65],
 actepieper:[32, 64, 65],
 enfantsaugustin:[532, 533, 266, 969200, 969201, 969202, 969203, 969204, 969205, 969206, 969207, 969208, 969209],
 freresaugustin:[1064, 1065, 532, 969210, 969211],
 pachtenaugustin:[266, 267, 133],
 angelikabalzer:[534, 535, 267],
 articlepachten:[8544, 17088],
 laliberte:[531, 530, 969212, 969213, 969214, 969215],
 bernhardwalter:[969000, 969001, 969004, 969005, 969006, 969008],
 luisewalter:[969002, 969001, 969000, 969004, 969005, 969006, 13],
 lettremartin:[784, 392],
 bubenbach:[392, 784],
 forbachschmitt:[196, 392, 393],
 malden:[960024, 960022, 96, 960021],
 melrose:[960024],
 coaticook:[960024],
 mullermathieu:[72, 73, 144, 145, 146, 147],
 merchen:[5028, 969102, 5029, 2514, 2515],
 beninghamann:[638, 969100, 639, 969101, 319],
 moulinhamann:[1469, 1468, 1276, 1277, 638, 969103, 969105, 969107, 969109, 969111, 969113],
 gaspardfrison:[121, 242, 243],
 franklin:[968417, 968418, 968419, 968420, 968421, 968422, 967001, 967002],
 margueritewirig:[968408, 968409, 968410, 968411, 968412, 968413, 968414],
 waldwisse:[968402, 968403, 968404, 968406, 968407],
 ludwigferblantier:[902121],
 claudiusmuller:[968401, 34, 35],
 annemohrparis:[966048, 966049, 966050, 966051, 966052],
 deuxjohannweis:[966027, 966024, 966032, 966021, 966029],
 troisfoyersweis:[966025, 966033, 966034, 966026, 966027, 966028, 966020, 966021, 966022, 966023, 966024],
 maasweis:[966022, 966030, 966035, 966036, 966037, 966038, 966039, 966040, 966041, 966042, 966043, 966044, 966045, 966046, 966047],
 antoniabartosch:[966023, 966031],

 enfantsmathieu:[902123,902124,902125,902126,902127,902128],
 henrichemont:[902106,902112,902110,902115,902129,902130,902131,902132,902133,902134],
 loupershouse:[902101,902102,902103,902104,902105],
 deuxdor:[902116,902117,902120,902118,902119],
 fratriefrancois:[902106,902107,902108,902114,902109,902110,902111],
 bernardprintz:[902107,902113,902135,902136,902137,902138,902139,902140,902141,902142,902143,902144],
 ludwigpieper:[902121,902122],
 gertrudepieper:[960361,960364,960320,960362],catherinefelicie:[960369,960361,960364],
 valeriemichel:[960368,968001,968002,968004,968005],mariemichel:[968002,968006],
 stanislaskieffer:[968006,968002],michelriche:[968023,968025,960375,968020],
 briestiel:[968019,968015,968029,960380],charlottegoussier:[960362,960320,960364],
 reinegoussier:[968201,968202,968204,960362],nicolashentz:[968207,968208,968214,968202],
 anneparis:[968202,968201,968224],demorlant:[968224,968226,968227],
 annemetz:[968202,968225,968224],poinsignon:[968225,968229,968230,968231],
 ferdinandpoinsignon:[968228,968225,968202],annamariamuller:[17,34,35,16],
 louismercerie:[902121],ludwigannuaire:[902121,902122,8],
 balthasarhubsch:[967011,967012,967013,967014],
 instituteurweis:[966001,966007,966008],mariarollar:[966001,966002,966003,966004],deuxjager:[966005,966006],
 boulangers:[960324,960325,960326,960327,960328,960329,960330,960331,960332,960333,960334,960335,960336,960337,960347,960348,960349,960350],michel:[960351,960352,960353,960354,960355,960356,960357,960358,960359,960360,960338,960339,960340,960341,960342,960343,960344,960345,960346],pachten:[960321,960322,960323],decembre1813:[960320],germinal1801:[960391,960387,960388,960384],sacksteder:[1542,771,960440,960439,960442,960437,960438,960441],
 liste1698:[1552,1548,776,960410,960411,960412,960413],freresbavarois:[3084,3098,1549,960420,960421],deuxadam:[1564,960427,960428,3128],
 fillesdesimon:[1548,1549,960400,960398,960399,960397,960395,960396],mariagesecret1741:[960415,960435,960436,782],sagefemme1744:[960424,775,777],
 cloche1746:[960405,960442,1542],hiver1758:[774,960414,960431,960398,960425],dispense1742:[960390,960391],noce1818:[960386,960383],cousinesgaudron:[960161,960021],rosselange:[960361,960364,960320,960362,960368,960373],mangenot:[960382,960373,960378],
 louiseallemagne:[960275],enfantswussler:[940006,940007,940008,940009],
 emmametz:[960279],emmaflaus:[960279,960275,960276],
 berghaupten:[960275],mariagelouise:[960275,960276],flauss:[960276],robertflaus:[960277],jacquelineflaus:[960278],decesflaus:[960275,960276],
 journalrene:[960038,930004],hildegarde:[960255],fiancailles:[960004,960028],machiniste:[960016],gourmands:[960027,960001],mathildefreyming:[960012],pigeons:[960256],ruelongue:[930010],chevaliers:[930010,960256],sixkupper:[930010,930011,930012,930013,960256],robertkupper:[960256,960258],jeankupper:[960256,960257],jeanmineur:[940010],jacquesmatricule:[960016],nocesor:[910003,910004],messes:[930007,901009,901011],
 deuxapprentis:[901009],albertmichel:[901002,901007,901009],elisepieper:[901005],bulletinalbert:[901009,901011],bulletinherbert:[930007],parentsmank:[960025,960273,960274],mercier:[960273,960274],velo:[960053],boucher:[960025,940008],rinnerjournal:[960026,940006],signatureskupper:[930010,930011,930012],dernierkupper:[930013,960256],restaurant:[930004,930005],
 grandcerf:[960313,960314,960315,960316],charrue:[960301,960302,960303,960304,960305,960306,960307,960308,960309,960310,960311,960312],metzinger:[960306],melling:[960301],
 bros:[960260,960262,960263,960264,960265,960271,960272],bon:[960261,960266,960267],emmanuel:[960259,960268,960269,960270],
 elisabethemilie:[900011,900001],magali:[900021],nativite:[900011],baptemespieper:[900001,900021],
  bachrahling:[960250,960252,960251,960253],fery:[960245,960246,960247,960248,960249,960228],deuxhauswald:[960254],annefreyming:[960003],johann:[940010],
  onclesbach:[960228,960245,960230,960231,960243,960244,960246],
  josephpfeiffer:[960225,960226,960227],josephreb:[960228,960229],thal:[960230,960231],annebach:[960232,960233,960234,960235],hauswald:[960235],
  marierosemoser:[930003,960036],monteurfluck:[965076,965074,965070,965069],
  soeurskupper:[930011,930012,965067,965068],enfantsmuller:[930011,965067,965069,965070,965071],margueritejulie:[930012,965068,965072],guillaumeauguste:[965073],
  flucktomczak:[965069,965070,965074,965075],thannenkirch:[965074],saintromain:[930012,965072],savigne:[960286,940003],
  soeursmetzen:[965013,965014,965015,965016],jungfernhof:[965035,965041],pretdunfoin:[965018,965038],
  deuxjohannbrill:[965017,965018,965019,965020,965021,965022,965023,965024,965025,965026,965027,965028,965029,965030,965031,965032,965033,965057,965058],
  enfantsagnes:[965010,965046,965047,965048,965049,965050,965051,965052,965053,965054,965055,965056],
  moulintraut:[965034,965035,965036,965037,965038,965039,965040,965041,965042,965043,965044,965045,965063,965064,965065,965066],
  hongrie:[965018,965035,965059,965060,965061,965062],charlesbreyer:[940004,960281,965012],choralepaul:[940004],deuxpretres:[965047],johannatraut:[965038,965041],
  werbeln:[965316,965318],
  ruewerbeln:[965309,965314,965310,965315,965317,965311,965312,965313],
  troispeter:[965319,965322,965307,965388,965308,965306,965346],
  nocesmang:[965189,965208,965192,965245,965209,965247,965210],
  grandperemang:[965220,965222,965203,965221,965208,965206,965209],
  deuxsoeurstruntzler:[965357,965384,965359,965386,965407,965406,965408],
  fratriejosephine:[965389,965390,965391,965392,965393,965394,965395],
  thiry:[965392,965425,965426,965427,965428,965432,965435,965441],
  tisserandsfolmer:[965127,965137,965166,965175,965176,965180,965181],
  beyrend:[965168,965169,965127,965172,965184,965186,965276],
  deuxgeorg:[965123,965129],
  deuxeverhard:[965086,965088,965090,965091,965089],
  rappweiler:[965001,965002,965003,965004,965007],katharinalangenfeld:[965005,965006,965008,965009,965011],peterheck:[965010],
  knoepfly:[960242,960241],mariannewucher:[960287,940005,960282],egisto:[960288,960289,960290,960281,960291],modene:[960289,960281,960292,960293],iris:[960294,960290],
  cinqbreyer:[940003,940004,940005,960241],deuxchretien:[960241],aloyserauschenberger:[940003,960240],serenade:[940004,960281],catherineschneider:[940003,960286],annemarieadt:[960241,960242,960280,960257],philippebreyer:[940005,960282,960283],rauschenberger:[960284,960285,940003,960240],famillecatherine:[940003,960284,960285],francoisebreyer:[940005,960283],cavallini:[960281],vaudreching:[960241],
  nocesheinz:[960236,960237],heinz:[960238,960236,960237],bening:[940002,960239],mariagesbreyer:[940003,960240,960241,960242],enfantsfreyming:[940003,940004,940005],
 filleskopp:[960075,960062,960076,960078,960077,960079],enfantsberinger:[960069,960080,960081],kubler:[960073,960082],
 treize:[960062,960063,960064,960065,960066,960067,960068,960069,960070,960071,960041,960072,960073],
 bassel:[960063,960070],kopp:[960062,960075,960064,960066],mathilde:[960072,960074],
 ingolsheim:[960068,960083,960071],deuxkopp:[960062,960075,960076,960077,960078,960079,960069,960080,960081,960084,960085,960086,960087],
 oblat:[960067],cleebourg:[960069,960080,960081],
 nocesparis:[965467,965468,965482,965483,965472,965484],
 genin:[965469,965470,965472,965467,965468,965493,965494,965471],
 saline:[965467,965473,965469],
 train27:[965467,965468],
 signaturesjuvelize:[965467,965468,965454],
 classe1937:[965486,965485,965467,965468],
 lucienkampot:[965486,965485],
 julesthionville:[965453,965450,965451],
 maquislasalle:[965077],
 medaillemetz:[900102],
 constanceparis:[965472,965484,965482],
 donnelay:[965450,965454,965462,965467,965475,965479],
 temoinsparis:[965482,965483,965472,965484,965495,965496,965497,965498],
 pistesjuvelize:[965473,965474,965485,965488,965487],
 fratriesdonnelay:[965454,965455,965461,965462,965463,965450,965451],
 marielucie:[965485,965499,965467,965468],ruestoll:[965500,965453],muret:[965467,965468],
 famillebernard:[960053,965489,965490,965491,965492],
 feudonnelay:[56,57],
 septcrouvoisier:[56,57,28,965450,965454,965462,965467,965475,965479],
 francoisgermain:[56,112,113],
 rousselot:[114,115,231],
 suzanneadam:[965080,900102],
 frerestoul:[965501,965502,965515,965517,965522,965519],
 maraichere:[965518,965517,965528,965527,965522,965523,965524,965525,965526],
 temeraire:[965523,965529,965524,965525,965530,965595],
 louistoul:[965526,965517,965518],
 velosvic:[965467,965473],
 ecolejulesferry:[965525,965517,965518],
 jardiniertoul:[965517,965518],
 dombasle:[965512,965591,965592,965593,965594],
 enfantsgermain:[112,113,56,965501,965503,965505,965507],
 deuxinstituteurs:[204,205],
 remering:[204,102],
 peterman:[204,205],
 tuilier:[966001,966002,966003,966004,965569,965574,965561,965564],
 maisonrollar:[965535,965536,965575,965531,965576,965532,966003],
 departwagner:[965544,965545,965577,965578,965579,965580,965540,965538,965532],
 aschbach:[965552,965553,965582,965581,965583,965545,965544,965538,965539],
 schellenbach:[965551,965581,965582,965587,965552,965545],
 moto:[10],
 deuxrues:[930010,960256,23,10,11],
 neufchateau:[10],
 ageanne:[23,22,11],
 heintz:[22],
 restaurateur:[930013,930020],
 alacroix:[930010],
 fillesmarianne:[960287,965596,965597,965598,965599,965605,965606,965607,965608],
 robertwucher:[965600,965601,960287,965596,965598,965602,965603,965604],
 alainwucher:[965600,965604],
 valerie:[965596,965597],
 deuxnumeros:[13,26,969303],
 maconsmoncourt:[231,462,463,924,926,1852,1848,925,1853],
 deuxmarguerite:[115,231,462,463,965609],
 quarantejours:[965612,965613,462,463,965610],
 tuilierberger:[231,965614,965615,965616,965617,965618,965620,965621],
 quinzeavril:[1848,1849,924],
 blancheeglise:[926,927,463,965611],
 chateauvoue:[927,1854,1855,3708,3709,3710,3711],
 sixposte:[57,114,115,965648,965639,965643,965653,965658],
 marierose:[57,114,115,965643,965644],
 freresposte:[114,228,229,965630,965631],
 mereeustache:[228,456,457,965626,965625],
 lindres:[228,229,965622,965663,965664,965665],
 janvier1814:[965668,965669,965670,965671,965672,965673],
 azoudange:[965632,965634,965635,965636,965637,965638],
 troiscatherine:[459,229,965663,965664,965666,965667],
 livremohr:[50,51,25,102,204],
 deceslouise:[960275,960276],dottelbach:[13,960275],louisrinner:[960026,940006],pereirene:[920002,920003,12,13,6],
 jeanmarieemile:[960005,960007,965679],
 eugeneley:[960005,960007,965680,965681,965679],
 emmavideau:[960005,960007,965682],
 jeancharlesgries:[960002,960012,960013,965683],
 margueritegries:[965683,965684],
 beatriceley:[965683,965684,965685,965686,965687],
 familleeugene:[965680,965681,965688,965689,965690,965691,965692,965693,965694,965695,965696,965697,965698],
 heleneleydinger:[12,13],
 emilpeter:[12,24,25],
 cuisinieralbrecht:[930013, 930020],
 cafealbrecht:[930013, 930020],
 volmoulins:[10],
 deuxphilippe:[940005],
 jeanmarcbreyer:[940005],
 patriciamundanjohl:[965072, 965073],
 troisjacques:[965710, 930020, 930013, 965715, 965699, 965701],
 augustethiel:[965710, 965716, 965711, 965712, 930020],
 marieannethiel:[965711, 965710, 930020, 965713, 965714],
 pompieralbrecht:[930020, 930013, 965699, 965700, 965701, 965702],
 enfantsalbrecht:[965699, 965700, 965701, 965702, 965703, 965704, 965705, 965706, 965707, 965708, 965709],
 classeemile:[12,24,960016], prisonniersemile:[12],
 mohr1930:[25,24], neudorf1883:[25,50,51], dossier23834:[25,12], registredomicile:[24,25,12],
 mineuremile:[12,13,6], mohr1931:[24,25], minesbriey:[12,24,25], recensementbriey:[24,25,12],
 ecoleerich:[960005,24,25], dossierthollet:[24,25,940010,960006], evacuationmines:[12,13,6],
 reconnaissancemohr:[966049,966048,966050], deuxmargueritemohr:[24,25], mohr1828:[50], photosleinenbach:[51,103],
 contratwalter:[26,27,13,960275], georg1951:[26], anna1952:[27], departberghaupten:[26,13,940006],
 cadetskupper:[22, 44, 45, 965717, 965718, 965719, 965720, 965723],
 deuxpierrekupper:[930014, 930021, 965721, 965718, 965722, 44, 45],
 sixhector:[965722, 965718, 965724, 965725, 965726, 965727, 965728, 965729],
 sworacki:[965724, 965730, 965733],
 neveunicolas:[22, 11, 965726, 965731],
 deuxfilskupper:[965726, 965731, 965734, 965725, 965732, 965735],
 cuvelette1939:[22, 965726, 965731],
 jacob1916:[930020],
 leonpfeiffer:[960096, 23],
 menage36:[23, 46, 47, 960092, 960093, 960094, 960097],
 jacques496:[960091],
 registrespfeiffer:[960092, 960094, 930010],
 mecanicienpaul:[930010, 11, 10],
 demissionpaul:[930010, 960256],
 diplomejean:[960256],
 chevalierpaul:[930010],
 betting1930:[930010],
 baguesjean:[960256],
 sectionalbrecht:[930013, 930020],
 noelerich:[960005,24,25], salairesmine:[12,24], retraitesjean:[24,12], registre219:[26,27,13], merlenbach:[26,27],
 decrets:[10,11,920001,5], wehrden1738:[672,673,336,965736,965737,21,10], bousdifferten:[965738,965739,965740,965741,965742],
 lorsong:[965742,965743,965748,965749,965750,965751,965758,965759], saintcharles:[965753,965755,965757], noceslorson:[965753,965754,965755,965756],
 georgtrunzler:[965752,965744,965742,965743], legionjoeuf:[965744,965747,965745], victorinekrebs:[965745,965760,965761,965744,965746,965747], pierreemile:[965747,965744,965745],
 declarations1928:[13,12], declarations8x:[13,26,27],
 fratriespath:[13,26,969320,969321], kreszentiaspath:[26,969338,969322,969318,969319], benediktnordrach:[26,969345,969342,969341], ameriquespath:[26], franziskawussler:[26,27,969343,969344],
 emilemineur:[12,25], questionnaire1926:[12,25], domicile1918:[24,25], livresainte:[12,24,25], successionjean:[12,24],
 jacquesanne:[24,960016,965762], quatreenfantsmoyeuvre:[965763,965764,965765,965766], edouardmoyeuvre:[960016,965767],
 montreedmond:[965766], citesaintrobert:[965766,965768], irenejeannine:[965769,965770], albertjacques:[965769,965775],
 marcellereifer:[965768,965769,965770,965771,965772,965773,965774,965775,965776,965777,965778],
 karolinawussler:[27,13,969353,969416], marrainekarolina:[27,969416,969351,969418],franziska1830:[26],johannesmittelbach:[27,969368,969369],
 hewener1927:[920002,920003,965779,965780],deuxfamilles1930:[965780,960274,920003,960025],piqueurmank:[960273,960025],
 georgarmbruster:[27,969388],wilhelmettheresia:[27,969372,969382],magdalenazapf:[27,969407,969409],
 deuxpeintres:[26],ludweiler:[13],mai1812:[27,969369,969368],temoinandreas:[27,969362,969385,969386,969388,969390],
 septmank:[940008,960025,960273,960274,965785,965786,965787,965788,965789,965790],jumeauxmank:[965785,965786,965794],marsmank:[965788,965789],
 mankohlmann:[965786,965791],citesaintebarbe:[965791,965792],catherinemank:[965790,965793],mank1947:[940008,960025],
 jakobmaria:[960273,960274,965795,965796],servantefreyming:[960274,965797,965798],jardiniermercier:[965797,965799,965800],rougetlaut:[965798,965801,965802,965803,965804,965805,965806],
 matriculejean:[24,25,12],postalereserve:[24],troisfoissept:[24,25,12],feuillethen:[24,12],livreputtlingen:[25],recensementroncourt:[24],
 magdalenaschmid:[969004],franziskavollmer:[969006,26,13,969302,969300,969324],cerises:[969006,969302],fermevollmer:[969006,969302,969306,969307,969308],mariebruder:[969006,13,969308,969309,969302],notariatkinzig:[26,27,969302],entreesmoselle:[26,27,13],
 zoufftgen:[965453,965807,965808],herminecarling:[965453,965807,965808,965809],paulettemarcel:[965808,965809,965810,965811],deuxmeres1953:[965808,965809],renecarling:[965453,965807],
 emmersweiler:[21],villagewarndt:[21],refectoiremineurs:[21],deuxlivressulzbach:[20],troisregistresholz:[20],peterjosefholz:[20],
 morgenster:[20,21,10,940002],signaturebreyer:[20,21,940002],pompesmorgenster:[20,21,940002],foyerheerlen:[10,20,21,940002],
 georgberghaupten:[969303,969006,969300,969325],
 soeursspaeth:[969300,969324,969325,969006],
 annawussler:[969359,969350,969351],
 schwarzenbach:[969350,969351,969362,969363,969400,969401],
 autreswussler:[969350,969351],
 bruderle:[969351,969359,969308],
 johannwalter:[969006,969004,969005],
 haigerach:[969324,969300,969318,969319],
 deuxtheresia:[969300,969331],
 antonwalter:[969004,969005,969311,969312,969314,969315],
 suhm:[969318,969319,969320,969321,969322,969323],
 frereswalter:[969004,969313,969311,969312],
 billian:[969314,969315,969005,969316,969317],
 armbruster:[969362,969363,969350],
 annamariaspaeth:[969363,969365],
 deces1823:[969365,969364],
 benedikt:[969364],
 magnuswalter:[969328,969300,969324],
 franziskawalter:[969302,969303],
 sebastianwalter:[969331,969332,969302],
 carlfranz:[969327,969300],
 mariaannazopf:[969400,969401,969351],
 karlbruderle:[969400,969401],
 dispensespaeth:[969318,969319],
 theresiassuhm:[969319,969322,969323],
 deuxmariaanna:[969400,969401,969413,969414],
 josefzopf:[969401,969406,969407,969408,969409],
 josefbruderle:[969402,969403,969404,969400],
 josefgengenbach:[969405,969402,969403],
 felixspaeth:[969336,969322],
 theresiahaigerach:[969321,969319],
 karolina:[969415,969416,969411],
 parrainjosef:[969417,969405,969411],
 katharinakranz:[969410,969406,969407],
 marrainezapf:[969411,969412,969351],
 remariageanton:[969004],
 decesanton:[969004],
 barbarabruderle:[969005],
 deceskranz:[969407,969406],
 josefwalter:[969329,969006],
 hagenbach:[969329],
 enfantsanton:[969329,969008,969000,969330,969006,969331],
 deuxfranziska:[969000,969330,969324],
 georgmineur:[969008,969333],
 luisewilhelmine:[969334,969333,969008],
 deuxgeorgwalter:[969335,969008,969325],
 karolinabiedermann:[969333,969008],
 magdalenawussler:[969366,969367,969362],
 armbrustermittelbach:[969363,969362],
 successionwussler:[969362,969363],
 carolinewalter:[969326,969324,969300],
 theresia1869:[969352],
 charronwussler:[969355],
 magdalena1842:[969374,969376],
 josephagnesschmid:[969311],
 johannesbruderle:[969314],
 magdalenabayer:[969323],
 suhm1805:[969322,969323],
 filleulswussler:[969362,969363],
 marrainebraun:[969374,969366,969367],
 josephmittelbach:[969385,969363],
 christinaboschert:[969369],
 nocesarmbruster:[969385],
 magdalena1845:[969376,969366],
 josephhaigerach:[969337],
 jakobinaspath:[969339,969340],
 bansnordrach:[969341,969342],
 deuxgepp:[969418,969419,969420],
 cousinsgepp:[969421,969422,969423,969424],
 gregorgepp:[969424],
 euphrosina1847:[969377,969356],
 lorenz1851:[969378,969379],
 franziska1854:[969370],
 georg1855:[969381],
 theresiaohlsbach:[969382,969383,969384,969392,969393],
 janvier1837:[969383,969384,969385],
 catharinamittelbach:[969388,969389],
 antonpeterstal:[969386,969387,969368],
 theresarmbruster:[969390,969391],
 charrongengenbach:[969405],
 partagebruderle:[969405,969400],
 oberthalzapf:[969406],
 annamariapeterstal:[969368,969369],
 agesarmbruster:[969363],
 arbregeorg:[969303,969301,969302,969304,969305],
 arbreanna:[969359,969350,969351],
 theresiawalter:[969301,969300,969331],
 serafinelehmann:[969304,969310],
 louise1880:[969305],
 deuxvollmer:[969306,969307,969308],
 paulvollmer:[969346,969347,969306],
 ottoporteabsent:[969309,969308],
 bruderamerique:[969308],
 deuxanniversaires:[969302],
 bansgeorg:[26,27],troiscontrats:[26,27],paroisse1821:[20],tablesbreyer:[20],johanetta:[20],
 depart1912:[969430, 969435, 26],
 puitsreumaux:[969430, 969433],
 memoirelehmann:[969430, 969433],
 gendrelehmann:[969430, 969433],
 francoisewussler:[969431, 969354, 969359, 27, 969350, 969351],
 franziska1871:[969354, 969431, 969430],
 franciscalehmann:[969441, 969432],
 zartlehmann:[969433, 969438],
 roselehmann:[969434, 969439, 13],
 berthelehmann:[969432, 969436, 969437],
 jeancharleslehmann:[969440, 969432, 969437],
 luisewussler:[969442, 969443, 969357],
 leydinger1928:[12, 13, 24, 25],
 sellerbach:[25, 50, 51],
 deuxnicolasjacques:[969436, 965832, 969432],
 manckbour:[78, 79, 965815, 965819, 965831],
 fratrievictorine:[39, 965812, 965813, 965814, 965815, 965816, 965817],
 manckbobitsch:[965815, 965818, 965819, 965820, 965821, 965822, 965823, 965824, 965825, 965826, 965827, 965828, 965829, 965830],
 troisguenviller:[965819, 965831, 965832, 965833, 965834],
 manknassweiler:[965795, 965796, 965835, 965836, 960273, 965837, 965838, 965839, 965840],
 temoinsuhm:[969451, 969450, 969322, 969336],
 mariagesuhm1795:[969320, 969321, 969452, 969453, 969450, 969451],
 parentsmichaelsuhm:[969322, 969323, 969319, 969450, 969451],
 deuxdispenses:[969322, 969338, 969321, 969318, 969319],
 huitenfantssuhm:[969450, 969451, 969462, 969463, 969464, 969321, 969465, 969466, 969467, 969468, 969322, 969469],
 theresia1769:[969321, 969320],
 soeurskauffeisen:[969451, 969453, 969450, 969452],
 ageskauffeisen:[969451, 969453],
 mariagegeorgius:[969450, 969451, 969454, 969455],
 wusler1725:[969454, 969455, 969450],
 speth1728:[969452, 969453, 969458, 969459],
 laurentius1734:[969456, 969457, 969460, 969461, 969474, 969475],
 christinageorger:[969457, 969451, 969453],
 susannamerx:[969475, 969474, 969457],
 enfantslaurentius:[969456, 969457, 969470, 969471, 969451, 969472, 969453, 969473],
 albertusoehler:[969460, 969461, 969456],
 evafaist:[969460],
 deuxschnurr:[969430],
 adolf1874:[969430, 969432, 969441],
 nordrach1671:[969461],
 deuxmichael:[969320, 969322, 969336, 969468],
 remariagespath:[969320, 969321, 969476, 969318],
 michael1850:[969320, 969476],
 michaelsuhm1851:[969322, 969338, 969323, 969319],
 franciscussuhm:[969322, 969468],
 lorenzsuhm:[969464, 969450, 969451],
 walburgahorn:[969465, 969477],
 fratriesuhm:[969322, 969323, 969319, 969338, 969478, 969479, 969480, 969481, 969318],
 baptemessuhm:[969338, 969339, 969479, 969480],
 vogtreichenbach:[969322, 969338, 969479, 969480],
 mandatsuhm:[969322],
 livrefoncier:[969322],
 nocessuhm:[969478, 969482, 969484, 969485, 969481, 969483, 969318],
 anastasiamaile:[969483, 969486, 969487, 969490, 969491],
 toile1826:[969486, 969487],
 agathawussler:[969488, 969489, 969486],
 ascendanceagatha:[969488, 969489, 969486],
 suhm1725:[969450, 969451],
 spath1679:[969452, 969453],
 mariagemerx:[969474, 969475, 969457],
 leibgeding:[969320, 969322],
 enfantsphilipp:[5408, 965841, 5409, 2704],
 annafrischmann:[965841, 965842, 965843, 965844, 965845],
 deuxavril:[965841, 5408],
 enfantssanter:[5409, 965846, 965847, 965848, 2704, 965849, 965845],
 jacobmang:[965847, 965848],
 pesteumhausen:[5408, 965843, 965846],
 laupen1692:[1388, 1389],
 roserupprecht:[1388],
 rupprecht1718:[1388, 1389, 694],
 klicker1748:[694, 695, 965862, 347],
 datesklicker:[694, 695, 1390, 1391],
 nocesdeuxfois:[692, 693, 965851, 965850, 346, 347, 965859, 965862],
 cousines1741:[965852, 965856, 965853, 965854, 965855],
 septkurtz:[965856, 965857, 965858, 346, 965859, 965860, 965861, 965864],
 johanngeorg1775:[965863, 173, 965861],
 jumeauxrupprecht:[965862, 965859, 965865, 965866, 965867, 965868, 965869, 965870],
 mariagesrupprecht:[965869, 965878, 965865, 965871, 965868, 965875, 965876, 965877],
 epicierrupprecht:[965867, 965872, 965873, 965874, 965879, 965880],
 sellerbach1829:[965880, 965884, 965881, 965885, 965882, 965883],
 reutler1853:[965887, 965896, 965890, 965898, 965889, 965897, 965888, 965892],
 soeursweber:[965893, 965894, 965895, 965886, 965891, 965868, 965875],
 chapellebraun:[969366, 969367, 969362, 969350, 969359],
 passagebraun:[969366, 969367],
 jardinohlsbach:[969366, 969367],
 dispensebraun:[969367, 969366, 969513, 969365],
 meresspath:[969513, 969512, 969365, 969364],
 croisementspath:[969452, 969453, 969513, 969365, 969320, 969303, 969359],
 parentsbraun:[969512, 969513, 969514, 969515, 969367],
 helenabraun:[969516, 969366, 969367, 969362],
 nocespaul:[969366, 969367, 969517],
 quatremariagesbraun:[969518, 969519, 969520, 969484, 969522, 969367],
 nocesbraun:[969520, 969521, 969484, 969485, 969522, 969523, 969465, 969477],
 cunegundbraun:[969482, 969484, 969485, 969478, 969481, 969483],
 cordonnierbraun:[969522, 969523],
 filleulpaul:[969522, 969523, 969524, 969525, 969526, 969367],
 baptemesbenedikt:[969364, 969365, 969362, 969366],
 benedikt1779:[969364, 969365, 969492, 969493],
 agatha1788:[969488, 969489, 969494, 969495, 969492, 969493],
 anna1811:[969496, 969497, 969498, 969499, 969492, 969493],
 fratriebenedikt:[969492, 969493, 969489, 969496, 969364, 969366, 969486],
 magdalena1817:[969500, 969499, 969498, 969489, 969488],
 agathapfaffenbach:[969501, 969502, 969503, 969504, 969505, 969506],
 parrainsmittelbach:[969486, 969344, 969343],
 enfantsmaile:[969486, 969487, 969483, 969506, 969507, 969508, 969509, 969510, 969511],
 euphrosina1835:[969508, 969486, 969487],
 jumeauxmaile:[969510, 969511, 969501, 969502, 969486, 969487],
 deuxandreas:[969511, 969510, 969382],
 emmamerlebach:[960279, 960275, 960276],
 flaus1933:[960276, 960277, 960278],
 andreas1837:[969527, 969362, 969363, 969350, 969366, 969529],
 parrainskarolina:[969528, 969527, 969393, 969372, 969382],
 deuxjohannpaul:[969529, 969378, 969527, 969393],
 caecilia1865:[969530, 969528, 969529, 969393],
 katharina1865:[969531, 969377, 969362, 969363],
 nocesduffner:[969376, 969532, 969374, 969381],
 suhm1835:[969532, 969533, 969534, 969322],
 scieriereichenbach:[969533, 969532, 969535, 969376],
 deuxfrereswussler:[969350, 969351, 969527, 969541, 969359],
 theresia1823:[969541, 969548, 969527, 969546, 969547],
 huitohlsbach:[969372, 969382],
 parrainberghaupten:[969527, 969393, 969537, 969538, 969539, 969540],
 freresduffner:[969542, 969543, 969532, 969376, 969544, 969545],
 duffner1881:[969535, 969549, 969550, 969551, 969552, 969553, 969554, 969555, 969556, 969557],
 deuxgeorg1816:[969546, 969547, 969558, 969559, 969560, 969561, 969562, 969563, 969564, 969541],
 cinquanteflorins:[969541, 969548, 969527],
 messetheresia:[969318, 969319, 969300, 969303],
 messekarolina:[969565, 969566, 969333, 969008],
 fratriecl:[960049,960050,960051,960052,960053,960054,960055],convoi:[960040,960041,960089,960132,960042,960133,960134],
 deuxliliane:[960089,960042,960132,960133,960134],
 hubert:[960040,960041],odette:[960089,960042,960049],deuxeugene:[960040,965077],adelejuvelize:[965078],humbertjuvelize:[900101,965079],alphonsejuvelize:[900102,965080],
 ruegaudree:[960040,960042,960132,960133],garderepublicain:[960051],naissancesdieuze:[960050,960052],rolandfreyming:[960054],gendarme:[900102,965080],
 erick:[960005,960007],francoislaurent:[960051],dieuzemarie:[960050],rogerseltz:[960049],
 madeleinehubsch:[960045,960046,967031],
 rosinegrimm:[967034,960060,960061,967032,967033],
 buckenmeyer:[960047,960048,967035,967036,967037,967038,967039,967040],
 troismichel:[967001,967002,967003,967004],
 deuxfoyerspierre:[967005,967006,967007,967008,967009,967010],
 noceskolb:[967017,967015,967016,967018,967019,967020,967048],
 fratriehubsch:[967021,967022,967023,967024,967025,967026,967027,967028],
 gendreklein:[967029,967030,967051,967052,63,900104,126,127],
 hubschaines:[967041,967042],hubschmarguerite:[967043,920006],hubschelisabeth:[920007],hubschlaurent:[967046,967047],hubschjacques:[967044,967045],
 siegfriedlux:[967049,967050],
 alois:[960043,960045,960046],cheminot:[960044,960060,960061],
 beringer:[960041,960043,960044,960045,960046,960047,960048],
 messidor:[960056,960057],beitz:[960058,960059],
 elisabethfalck:[960019,960018,960020],defesche:[960019,970001,970003,970004,970005,970006],
 defeche:[970096,970097,970098,970099,970100,970101],
 blin:[970003,970007,970008,970009,970010,970011,970012,970013,970014,970015,970016,970017],
 baronville:[970004,970018,970019,970020,970021,970043,970044],winenne:[970011,970027,970014,970032,970048,970049,970028,970034],
 vouziers:[970008,970013,970022],bartiaux:[970029,970052,970053,970054,970055,970056,970057,970058],
 walravens:[970021,970045,970046,970047,970083,970084,970086,970087],joine:[970017,970036,970037,970038,970039,970040,970041,970042],
 neufpfeiffer:[960090, 960091, 960092, 960093, 960094, 960095, 960096, 960097],
 douzereeb:[960180, 960181, 960182, 960183, 960184, 960185, 960186, 960187, 960188, 960189, 960190],
 jacquespfeiffer:[960091, 960110, 960111, 960112, 960113, 960114, 960115, 960116, 960117, 960118, 960119, 960120, 960121, 960122, 960123],
 karljakob:[960001,960027],fructidor:[960098,960105],georgespfeiffer:[960094,960124,960125],aiguilleur:[960124,960215,960216,960217,960218],
 barbara:[960094,960124,960125,960126,960127],orsel:[960117,960140,960209,960210],gerold:[960199,960200,960219,960220,960221,960222,960139],
 binaud:[960157,960156,960138,960168,960223],thole:[960142,960224,960112],clemenceparis:[960119],zingueurs:[960138,960156,960157,960168],
 jumeauxpfeiffer:[960113, 960114, 960137, 960120, 960121, 960123],
 josephineparis:[960115, 960138, 960156, 960157],
 sieviller:[960115, 960091, 960110],
 aloise:[960139, 960116, 960199, 960200],
 schirmeck:[960123, 960143, 960112],
 erna:[960148, 960123, 960149, 960150, 960151, 960152],
 anniethole:[960112, 960136, 960142, 960143, 960144],
 leonie:[960117, 960140, 960209, 960210],
 mitius:[960094, 960124, 960125, 960126, 960127, 960128, 960154, 960129, 960141],
 rosepfeiffer:[960125, 960145, 960146],
 peiffer:[960167],
 foret:[960099,960100,960101,960102],deuxtailleurs:[960098,960105,960103,960104],mittersheim:[960158,960159,960162],veuvepeifer:[960166],
 bircker:[960088,960109,960155],dorothee:[960088,960109],margueritekling:[960039],
 houlle:[960001,960027],brambauer:[960004,960028,960029],guenviller:[960029,960030,960031,960032,960033,960034,960035],
 rene:[960038,960029],
 septenfants:[940010,960001,960002,960003,960004,960005],porta:[940010,960006,960008,960009],
 ritchen:[960005,960007,960010,960011],mariette:[960002,960012,960013,960014],hoffmann:[960015,960016,960017],
 deuxfamilles:[960018,960019,960020,960021,960022,960023,960024],mank:[940008,960025],rinner:[940006,960026],
 lahaye:[950003,950005,950006],
 rectificationbodot:[940036],nicolasschmitt:[950001,950002,950003,950004],zelzate:[950003,950005,950006,950007],
 noce:[950008,950009,950010,950011,950012,950013,950014,950015,950016],rosiers:[950012,950017,950018,950019],
 autoportrait:[950019,950020,950021,950022,950023,950024],trevisse:[950021,950022],
 wax:[940033,940034,940035],apolline:[940025,940026,940027,940028,940029,940030],baptemes:[940031,940022,940023,940024,940032,940025],juliette:[920001,960037],thisse:[920002,920003,920004,920005],patrick:[930001,930002],fratriechantal:[930001,960259,960260,960261],
 pierrejean:[930003,960036],pister:[930004,930005],alain:[930022,930023,930024,930025],
 ajdnik:[930026,930027,930028],wadgassenbreyer:[940019,940020,940021,940001],heerlen:[940002],pawlak:[930006,930007,930008,930009],kupper:[930010,930011,930012],
 julie:[930013,930014,930015,930016,930020,930021],vachs:[930017,930018,930019],
 kieffer:[940011,940012],possert:[940015],simon:[940013],cordonnier:[940014],
 teterchen:[940018],gaspard:[940016,968415,968416],heimsbrunn:[940017],mohr:[940010,960001,960002,960003,960004,960005],
 fratrierose:[940006,940007,940008,940009]
};
function expandKin(key,i){
 const found=Object.entries(kinSections).find(([name])=>passagesDirects[name][0]===key&&passagesDirects[name][1]===i);
 if(!found)return '';
 const names=found[1].map(n=>nameOf(kinName(n)));
 return '<div class="kin-jumps">'+found[1].map((n,j)=>{
  const name=names[j], homonym=names.indexOf(name)!==names.lastIndexOf(name);
  const manck=key==='journaux'&&i===87&&[969436,965832].includes(n);
  const label=manck?name+' · '+(n===969436?'Merlebach 1918':'Guenviller 1893'):homonym?[name,relativeDates(kinName(n))].filter(Boolean).join(' · '):name;
  return `<button class="pill" data-${P[n]?'id':'relative'}="${n}">${ic('people')}${e(label)}</button>`;
 }).join('')+'</div>';
}
const relativeDates=p=>!p.born&&p.baptism?['baptême en '+yr(p.baptism),dates(p)].filter(Boolean).join(' · '):dates(p);
const around=p=>'Autour '+ofName(circle(p));
const kinList=Object.values(relatives).sort((a,b)=>
 (a.surname||a.given).localeCompare(b.surname||b.given,'fr')||a.given.localeCompare(b.given,'fr')||a.id-b.id);
// Pairs of a relative and a score, best names first.
function relativeMatches(terms,withKin=false){
 return byScore(kinList,p=>{
  const names=withKin?[...kinship.get(p.id).keys()].map(n=>nameOf(kinName(n))):[];
  return matchScore(p,terms,fold([nameOf(p),p.surname,p.marriedName,p.birthName,p.bp,p.born,p.dp,p.died,p.baptism,p.baptismPlace,p.burial,p.burialPlace,p.occupation,p.note,...names].join(' ')));
 });
}
function relativeMember(id,detail,withYears=true){
 const p=relatives[id],t=familyTrail.get(id),anchor=P[t.anchor],b=branches[t.anchor];
 const title=detail===undefined?around(anchor):detail;
 const subtitle=[p.birthName?'Nom de naissance · '+caps(p.birthName):'',p.marriedName?(p.marriedName.includes('-')?'Née '+caps(p.surname):'Épouse '+caps(p.marriedName)):'',title,withYears?relativeDates(p):'',detail===undefined&&t.possible?(t.localDoubt?'Lien à vérifier':tag(anchor)):''].filter(Boolean).join(' · ');
 return `<button class="member" data-relative="${id}"><span class="avatar" style="background:${color[b]}">${e(initials(p))}</span><span><b>${e(nameOf(p))}</b><small>${e(subtitle||'Proche')}</small></span>${ic('next')}</button>`;
}
function kinLinks(id){
 const grouped=new Map();
 for(const link of kinship.get(id)?.values()||[]){
  if(P[id]&&P[link.id])continue;
  if(P[id]&&!pistes&&(link.possible||familyTrail.get(link.id).possible))continue;
  const label=link.role==='Identité'?'Même personne ?':link.role;
  if(label==='Parents'||label==='Enfants')continue;
  if(!grouped.has(label))grouped.set(label,[]);
  const desc=link.possible?'Lien à vérifier':'';
  grouped.get(label).push(P[link.id]?member(P[link.id],desc):relativeMember(link.id,desc));
 }
 return [...new Set(['Union','Autre parent','Fratrie',...grouped.keys()])].filter(k=>grouped.has(k))
  .map(k=>`<div class="group"><div class="hint">${e(k)}</div>${grouped.get(k).join('')}</div>`).join('');
}
// Remonter jusqu’à la première fiche Sosa puis décrire chacun des liens collatéraux.
function routeToKin(id){
 const trail=[];
 for(let n=id;!P[n];){
  const next=familyTrail.get(n).via;
  trail.unshift(kinship.get(next).get(n));
  n=next;
 }
 return trail;
}
/* One block for everyone: the path to the four children, then ancestors and descendants. */
const linked=(id,role)=>[...kinship.get(id)?.values()||[]].filter(l=>l.role===role&&(pistes||!l.possible)).map(l=>l.id);
// An identity is a comparison, never a new generation or a change to the Sosa records.
// Only reviewed matches can extend a branch. A name match alone is insufficient.
const identityReviews=new Map([
 [26,{candidate:969303,section:172,record:'le décès n° 97 de 1951',refs:['BLB16','BLB1','LY70','BGW1']}],
 [27,{candidate:969359,section:173,record:'le décès n° 61 de 1952',refs:['BLB16','BLB3','WUS1','BAW2']}]
]);
function reviewedIdentity(id){
 const review=identityReviews.get(id),p=P[id];
 if(!review||!p||p.father||p.mother||!review.refs.every(k=>S[k]))return;
 const matches=[...kinship.get(id)?.values()||[]].filter(l=>l.role==='Identité');
 if(matches.length===1&&matches[0].possible&&matches[0].id===review.candidate)return review;
}
// All views use the same two ordered slots, even if only one parent is known.
function couple(id){
 const p=P[id],match=p&&pistes&&reviewedIdentity(id);
 if(p&&!match)return [p.father,p.mother].map(n=>allowed(n)?n:null);
 const all=linked(match?match.candidate:id,'Parents'),father=all.find(n=>!femaleOf(n));
 return [father,all.find(n=>n!==father)].map(n=>n||null);
}
const parentsOf=id=>couple(id).filter(Boolean);
// Here the grade concerns one relationship, not every event in the person's life.
const parentReviews=new Map([
 [5,{grade:'Probable',story:'originesbreyer',section:76,why:'Les index de décès concordent sur Marie Kupper et Guillaume Breyer. Le décès n° 379 de Forbach permettrait de vérifier la filiation.'}],
 [7,{grade:'Possible',story:'liliane',section:0,why:'Trois arbres proposent Joseph Crouvoisier et Élise Hubsch. Leur mariage est documenté. Il reste à lire un acte nommant Liliane comme leur fille.'}],
 [12,{grade:'Probable',story:'originesleydinger',section:17,why:'L’index des mariages de Freyming renvoie à Jean Leydinger et Marguerite Mohr. L’acte n° 50 de 1928 permettra de vérifier le nom de leur fils.'}],
 [13,{grade:'Probable',story:'parentsrose',section:2,why:'Les mariages de Rose, Sophie et Anne Marie renvoient à Georges Walter et Anne Wussler dans le même index. La copie du mariage de Rose à Freyming en 1928 doit encore le confirmer.'}]
]);
function treeStatus(id,from){
 const p=P[id];
 if(p){
  if(p.fragile)return 'Chronologie contradictoire';
  const grade=parentReviews.get(p.child)?.grade;
  return grade&&uncertain(p)?'Filiation '+grade.toLowerCase():uncertain(p)?tag(p):'';
 }
 if(kinship.get(from)?.get(id)?.possible)return 'Filiation possible';
 if(familyTrail.get(id)?.possible&&(P[root]||!from))return 'Rattachement à vérifier';
 return '';
}
function reviewNote(id){
 const info=parentReviews.get(id),match=reviewedIdentity(id);
 if(!info&&!match)return '';
 if(!pistes)return '<button class="under mt" data-branch="'+id+'">Afficher les hypothèses masquées '+ic('arrow')+'</button>';
 if(match){
  const person=kinName(match.candidate);
  return `<div class="alert review"><b>Identité possible</b>
    <p>La filiation de Rose reste à vérifier. Les parents affichés sont ceux de ${e(nameOf(person))} (Berghaupten, ${yr(person.born)}). Pour vérifier ce rapprochement, il faut comparer ${match.record} à Merlebach avec les registres du pays de Bade.</p>
    <button class="under" data-dossier="parentsrose" data-section="${match.section}">Examiner cette famille ${ic('next')}</button>
    <details><summary>Comparer les documents</summary>${match.refs.map(ref).join('')}</details></div>`;
 }
 const choices=id===13?[...identityReviews.keys()].filter(n=>reviewedIdentity(n)&&P[n].child===id):[];
 return `<div class="alert review"><b>Filiation ${info.grade.toLowerCase()}</b><p>${e(info.why)}</p>
  ${choices.length?`<b>Identités possibles à Berghaupten</b>${choices.map(n=>{
   const candidate=kinName(reviewedIdentity(n).candidate);
   return `<button class="match" data-branch="${n}">${e(short(candidate))} · ${yr(candidate.born)} ${ic('next')}</button>`;
  }).join('')}` :''}
  <button class="under" data-dossier="${info.story}" data-section="${info.section}">Lire les indices ${ic('next')}</button></div>`;
}
function roseCount(){
 // Ignore the two proposed parents themselves, count shared ancestors only once.
 return new Set([...identityReviews.keys()].filter(n=>reviewedIdentity(n)&&P[n].child===13)
  .flatMap(n=>levels(n,parentsOf).flat().map(([m])=>m))).size;
}
function treeReview(id){
 if(!pistes||mode)return '';
 const match=reviewedIdentity(id),info=parentReviews.get(id);
 if(match)return `<button class="review-link" data-dossier="parentsrose" data-section="${match.section}">Identité possible · ${e(short(kinName(match.candidate)))} (${yr(kinName(match.candidate).born)}) ${ic('next')}</button>`;
 if(!P[id]&&[13,26,27].includes(familyTrail.get(id)?.anchor))return `<button class="review-link" data-branch="13">Lien avec Rose à vérifier · Revenir à son arbre ${ic('arrow')}</button>`;
 if(id===1||id===6||id===13){
  const count=roseCount();
  if(!count)return '';
  return id===13
   ?`<button class="review-link" data-dossier="parentsrose" data-section="0">Parents probables · ${count} ascendants possibles au-delà ${ic('next')}</button>`
   :`<button class="review-link" data-branch="13">Rose Walter · ${count} ascendants possibles en Bade ${ic('arrow')}</button>`;
 }
 if(info)return `<button class="review-link" data-dossier="${info.story}" data-section="${info.section}">Filiation ${info.grade.toLowerCase()} · Voir les indices ${ic('next')}</button>`;
 return '';
}
// Number 1 answers for Nicolas and his three sisters, so their children are listed together.
const sisters=[900001,900011,900021];
const childrenOf=id=>[...new Set([...(kids[id]||[]),...(id===1?[1,...sisters]:[id]).flatMap(n=>linked(n,'Enfants'))])].filter(n=>id>3||!sisters.includes(n)).sort((a,b)=>sortD(kinName(a).born||kinName(a).baptism||'')-sortD(kinName(b).born||kinName(b).baptism||''));
const personLink=(id,desc)=>P[id]?member(P[id],desc):relativeMember(id,desc);
const mothers=new Set(people.map(p=>p.mother));
const femaleOf=id=>P[id]?mothers.has(id):relatives[id].sex==='F';
const sexed=(id,m,f)=>!P[id]&&!['M','F'].includes(relatives[id].sex)?m+' ou '+f.toLowerCase():femaleOf(id)?f:m;
// Each level lists a person once, even when two branches meet there.
function levels(id,next){
 const seen=new Set([id]),all=[];
 for(let row=[[id]];;){
  const above=[];
  for(const [n] of row)for(const m of next(n))if(!seen.has(m)){seen.add(m);above.push([m,n])}
  if(!above.length)return all;
  all.push(above);row=above;
 }
}
const firstName=id=>id===1?'la fratrie':kinName(id).given.split(' ')[0]||caps(kinName(id).surname);
const upTitle=i=>['Parents','Grands-parents','Arrière-grands-parents'][i]||(i+1)+' générations plus haut';
const downTitle=i=>['Enfants','Petits-enfants','Arrière-petits-enfants'][i]||(i+1)+' générations plus bas';
function levelRows(all,title,describe,from,to){
 return all.slice(from,to).map((row,i)=>`<div class="level"><h4>${title(i+from)}</h4>${row.map(([m,n])=>personLink(m,describe(m,n,i+from))).join('')}</div>`).join('');
}
// Blood relatives only: brothers and sisters of an ancestor, then their children.
function sharedWith(id,trail){
 const {anchor}=familyTrail.get(id);
 if(anchor===1||!trail.slice(1).every(l=>l.role==='Enfants')||!['Fratrie','Enfants'].includes(trail[0].role))return '';
 const theirs=linked(trail[0].id,'Parents'),pair=trail[0].role==='Enfants'?theirs.filter(n=>P[n]):parentsOf(anchor).filter(n=>theirs.includes(n));
 return pair.length?'. '+(pair.length>1?'Nos ancêtres communs sont ':'Notre ancêtre commun est ')+pair.map(n=>short(kinName(n))).join(' et ')+'.':'';
}
function bondOf(id){
 if(P[id]){
  if(P[id].breyer&&P[id].leydinger)return 'Deux lignées proposées, l’une par Yvette et l’autre par Lucien. Les numéros Sosa indiquent les différentes places dans l’arbre.';
  const a=pathFor(id),g=a.length,F=femaleOf(id);
  const role=['','',F?'Mère':'Père',F?'Grand-mère':'Grand-père',F?'Arrière-grand-mère':'Arrière-grand-père',F?'Arrière-arrière-grand-mère':'Arrière-arrière-grand-père'][g]||(F?'Aïeule directe':'Aïeul direct')+', '+(g-1)+' générations au-dessus de la fratrie';
  return role+(g>3?', du côté '+ofName(P[a[1]].given.split(' ')[0])+(g>4?' par '+short(P[a[2]]):''):'');
 }
 if(sisters.includes(id))return 'L’une des quatre enfants de Gérard et Chantal';
 const trail=routeToKin(id),last=trail.at(-1),from=familyTrail.get(id).via;
 if(last.role==='Identité')return 'Cette fiche pourrait concerner '+nameOf(kinName(from))+'. Les deux identités restent à vérifier.';
 const role={Enfants:sexed(id,'Fils','Fille'),Parents:sexed(id,'Père','Mère'),Fratrie:sexed(id,'Frère','Sœur'),Union:sexed(id,'Époux','Épouse'),'Autre parent':'Autre parent d’un enfant'}[last.role]||last.role;
 return role+' '+(from===1?'de la fratrie':ofName(short(kinName(from))))+(P[from]&&from>3?', '+(femaleOf(from)?'notre aïeule':'notre aïeul'):'')+(last.possible?' · lien à vérifier':'')+sharedWith(id,trail);
}
// The same path in words, from the four children down to this person.
function trailTo(id){
 const steps=P[id]?pathFor(id):[...paths[familyTrail.get(id).anchor][0],...routeToKin(id).map(l=>l.id)];
 return steps.map(n=>n===id?`<b aria-current="true">${e(n===1?'La fratrie':short(kinName(n)))}</b>`:`<span><button ${P[n]?'data-id':'data-relative'}="${n}">${e(n===1?'La fratrie':short(kinName(n)))}</button>${ic('next')}</span>`).join('');
}
function lineage(id){
 const up=levels(id,parentsOf),down=levels(id,childrenOf),size=all=>all.reduce((n,r)=>n+r.length,0);
 const line=new Set(P[id]?paths[id].flat():[]),parents=m=>sexed(m,'Père','Mère');
 const upText=(m,n,i)=>parents(m)+(i?' '+ofName(firstName(n)):'')+(!P[m]&&familyTrail.get(m).possible?' · Piste':''),downText=(m,n,i)=>[i?'Enfant '+ofName(firstName(n)):'',line.has(m)&&m!==1?'Notre lignée':''].filter(Boolean).join(' · ');
 const block=(way,all,title,text,name,none)=>`<section class="way ${way}"><h3>${name}${all.length?` <span>${size(all)}</span>`:''}</h3>${all.length?levelRows(all,title,text,0,way==='up'?2:1):`<p class="sm">${none}</p>`}${all.length>(way==='up'?2:1)?`<details><summary>${way==='up'?'Remonter plus haut':'Descendre plus bas'} (${size(all.slice(way==='up'?2:1))})</summary>${levelRows(all,title,text,way==='up'?2:1,all.length)}</details>`:''}</section>`;
 return `<div class="lineage"><h3>Ce qui nous relie</h3><p>${e(bondOf(id))}</p><div class="trail">${trailTo(id)}</div>
 ${id!==root||mode?`<button class="btn wide mt" data-center="${id}">${ic('center')} Voir au centre de l’arbre</button>`:''}
 ${P[id]&&paths[id].length>1?`<button class="under" data-show="${id}">Voir les ${paths[id].length} chemins de parenté ${ic('arrow')}</button>`:''}
 ${block('up',up,upTitle,upText,'Ses ancêtres',P[id]&&(P[id].father||P[id].mother)?'Pistes masquées.':'Ses parents ne sont pas identifiés dans les sources réunies.')}
 ${block('down',down,downTitle,downText,'Ses descendants','Aucun descendant connu dans les sources réunies.')}</div>`;
}
function kinWarning(t){
 if(!t.possible)return '';
 const anchor=P[t.anchor],notes=[];
 if(t.localDoubt&&anchor.id===26)return '<p class="alert">La famille du Georg né en 1869 est documentée à Berghaupten. Son identité avec le père présumé de Rose reste à vérifier.</p>';
 if(t.localDoubt&&anchor.id===27)return '<p class="alert">Cette branche part de l’Anna signalée en 1882. Son identité avec la mère présumée de Rose reste à vérifier.</p>';
 if(t.localDoubt)notes.push('Le rattachement à la famille '+ofName(circle(anchor))+' reste à vérifier.');
 if(uncertain(anchor))notes.push(tag(anchor)+'.');
 return `<p class="alert">${e(notes.join(' '))}</p>`;
}
function relativeBody(id){
 const p=relatives[id],t=familyTrail.get(id),anchor=P[t.anchor],families=households.get(id)||[];
 const refs=[...new Set([...p.sources,...families.flatMap(f=>f.sources)])];
 const unions=families.filter(f=>f.adults.includes(id)&&f.wedding);
 const marriages=unions.map(f=>{
  const spouse=f.adults.find(n=>n!==id);
  const partner=spouse&&(unions.length>1||f.divorce)?nameOf(kinName(spouse)):'';
  return fact('rings','Mariage',f.wedding,partner)+
   (f.divorce?fact('book','Divorce',f.divorce,partner):'');
 });
 const stories=Object.keys(kinSections).filter(k=>kinSections[k].includes(id)||kinzigChildren[k]?.includes(id));
 if(!stories.length&&id>=970001&&id<=970117)stories.push('defesche');
 const context=stories.map(story=>{
  const [key,i]=passagesDirects[story];
  return dossierLink(key,dossiers[key].sections[i][0],i);
 }).join('');
 return `${kinWarning(t)}
  <div class="events">
   ${p.birthName?fact('birth','Nom de naissance',caps(p.birthName)):''}
   ${p.marriedName?.includes('-')?fact('birth','Nom de naissance',caps(p.surname)):p.marriedName?fact('rings','Nom d’épouse',p.given+' '+caps(p.marriedName)):''}
   ${p.born||p.bp?fact('birth','Naissance',[p.born,p.bp].filter(Boolean).join(' · ')):''}
   ${p.baptism?fact('book','Baptême',[p.baptism,p.baptismPlace].filter(Boolean).join(' · ')):''}
   ${marriages.join('')}
   ${p.died||p.dp?fact('death','Décès',deathOf(p)):''}
   ${p.burial?fact('book','Inhumation',[p.burial,p.burialPlace].filter(Boolean).join(' · ')):''}
   ${p.occupation?fact('tool','Activité',p.occupation):''}
  </div>
  ${id>=970001&&id<=970117?'<p class="sm mt">Famille de Beauraing · Parentés proposées dans la généalogie Demoulin et Mormont.</p>':''}
  ${id>=970118&&id<=970162?'<p class="sm mt">Famille de Beauraing · Parentés proposées d’après les index de l’état civil belge. Les actes restent à vérifier.</p>':''}
  ${p.note?`<p class="mt">${e(p.note)}</p>`:''}
  ${id>=950001&&id<=950028?iconography('moyeuvre',p.sources):''}
  ${id===960013?iconography('fratries',p.sources):''}
  ${id===930022?`<a class="under mt" href="${e(S.PI3.url)}" target="_blank" rel="noopener noreferrer">Voir le portrait dans le bulletin de Spicheren ${ic('external')}</a>`:''}
  ${lineage(id)}${kinLinks(id)}${context}
  <details class="mt"><summary>Sources (${refs.length})</summary>${refs.map(ref).join('')}</details>
  <div class="kin-jumps"><button data-kin="2" class="under">${ic('people')} Tous les proches</button><a class="under" href="#proche-${id}">Lien vers la fiche ${ic('external')}</a></div>`;
}
// Relatives take the colour of the branch they belong to.
const toneOf=id=>color[P[id]?sideOf(sosaFor(id)):branches[familyTrail.get(id).anchor]];
// The same card in the side panel when the person stands at the centre of the tree.
function relativeCard(id){
 const p=relatives[id],anchor=P[familyTrail.get(id).anchor];
 $('#profile').innerHTML=`<div class="head"><div class="eyebrow">${e(around(anchor))}</div><div class="portrait" style="--tone:${toneOf(id)}"><b>${e(initials(p))}</b></div>
 <h2>${e(nameOf(p))}</h2><small>${e(dates(p))}</small></div><div class="body">${relativeBody(id)}</div>`;$('#profile').scrollTop=0;
}
function relativePage(id){
 const p=relatives[id];if(!p)return;
 modal(e(nameOf(p)),`<div class="hint">Famille · ${e(around(P[familyTrail.get(id).anchor]))}</div>${relativeBody(id)}`);
 address('proche-'+id,true);
 A.querySelector('[data-act="close"]').focus({preventScroll:true});
}
function relativeResults(query=''){
 const list=relativeMatches(fold(query.trim()).split(/\s+/),true);
 return `<p class="hint mt" role="status">${list.length} ${list.length===1?'proche':'proches'}${!list.length?' · Essaie un prénom ou un nom plus court.':''}</p>
 <div class="kin-list">${list.map(([p])=>relativeMember(p.id)).join('')}</div>`;
}
function relativesIndex(){
 return `<div class="kin-tools"><div><h2>Les proches</h2><p class="sm">Retrouve les frères, sœurs, conjoints et enfants qui prolongent les branches de l’arbre. Une fiche permet de passer d’une génération à l’autre.</p></div>
 <label class="find">${ic('search')}<input type="search" aria-label="Filtrer les proches" id="kin-query" autocomplete="off" placeholder="Nom, lieu, métier ou parent"></label></div>
 <div id="kin-results">${relativeResults()}</div>`;
}

// Rassembler les deux index après chargement de toutes les fiches.
// Une union figure sur la fiche de l’enfant commun ou dans une famille annexe.
for(const p of [...people,...kinList]){
 Object.assign(p,entourage.parish[p.id]);
 addLifeEvents(p);
 if(p.wedding&&p.father&&p.mother)addWedding(P[p.father],P[p.mother],p.wedding);
}
for(const f of entourage.families){
 if(f.wedding&&f.adults.length===2&&f.adults.some(id=>relatives[id]))
  // Un remariage peut réunir un ascendant et une personne hors de l’ascendance.
  // Le lien de la chronologie doit alors ouvrir la fiche du proche.
  addWedding(...(P[f.adults[0]]?[...f.adults].reverse():f.adults).map(kinName),f.wedding);
}
entries.push(
 {p:relatives[960027],dt:'12 février 1949',type:'Commerce',loc:'Parution de l’inscription d’Aux Gourmands · Creutzwald',dossier:'journaux',section:7},
 {p:relatives[930004],dt:'25 décembre 1984',type:'Entreprise',loc:'Fermeture administrative · Restauration à Forbach',dossier:'journaux',section:45}
);
entries.sort((a,b)=>sortD(b.dt)-sortD(a.dt));
for(const t of Object.values(towns))t.events.sort((a,b)=>sortD(b[2]||'')-sortD(a[2]||''));
