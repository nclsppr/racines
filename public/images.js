// Light WebP versions for display. The original scans stay in assets and open on zoom or download.
const lite={
  "affiche":"assets/v/affiche.webp",
  "devanture":"assets/v/devanture.webp",
  "galerie":"assets/v/galerie.webp",
  "vitrine":"assets/v/vitrine.webp",
  "0-0":"assets/v/0-0.webp",
  "0-1":"assets/v/0-1.webp",
  "1-0":"assets/v/1-0.webp",
  "2-0":"assets/v/2-0.webp",
  "2-1":"assets/v/2-1.webp",
  "2-2":"assets/v/2-2.webp",
  "3-0":"assets/v/3-0.webp",
  "4-0":"assets/v/4-0.webp",
  "5-0":"assets/v/5-0.webp",
  "W01-01":"assets/v/W01-01.webp",
  "W02-01":"assets/v/W02-01.webp",
  "W03-01":"assets/v/W03-01.webp",
  "W04-01":"assets/v/W04-01.webp",
  "W05-01":"assets/v/W05-01.webp",
  "W07-01":"assets/v/W07-01.webp",
  "W07-02":"assets/v/W07-02.webp",
  "W07-03":"assets/v/W07-03.webp",
  "W07-04":"assets/v/W07-04.webp",
  "W07-05":"assets/v/W07-05.webp",
  "W09-01":"assets/v/W09-01.webp",
  "W11-01":"assets/v/W11-01.webp",
  "W11-02":"assets/v/W11-02.webp",
  "W15-03":"assets/v/W15-03.webp",
  "gravure-ardennes":"assets/v/gravure-ardennes.webp",
  "gravure-faubourg":"assets/v/gravure-faubourg.webp",
  "gravure-vigne":"assets/v/gravure-vigne.webp",
  "lorraine":"assets/v/lorraine.webp",
  "metier-0":"assets/v/metier-0.webp",
  "metier-1":"assets/v/metier-1.webp",
  "metier-10":"assets/v/metier-10.webp",
  "metier-11":"assets/v/metier-11.webp",
  "metier-12":"assets/v/metier-12.webp",
  "metier-13":"assets/v/metier-13.webp",
  "film":"assets/v/film.webp",
  "film-portrait":"assets/v/film-portrait.webp",
  "metier-14":"assets/v/metier-14.webp",
  "metier-15":"assets/v/metier-15.webp",
  "metier-16":"assets/v/metier-16.webp",
  "insigne-121":"assets/v/insigne-121.webp",
  "metier-17":"assets/v/metier-17.webp",
  "metier-18":"assets/v/metier-18.webp",
  "metier-2":"assets/v/metier-2.webp",
  "metier-3":"assets/v/metier-3.webp",
  "metier-4":"assets/v/metier-4.webp",
  "metier-5":"assets/v/metier-5.webp",
  "metier-6":"assets/v/metier-6.webp",
  "metier-7":"assets/v/metier-7.webp",
  "metier-8":"assets/v/metier-8.webp",
  "metier-9":"assets/v/metier-9.webp",
  "mine":"assets/v/mine.webp",
  "mine-scene":"assets/v/mine-scene.webp",
  "reumaux":"assets/v/reumaux.webp",
  "source":"assets/v/source.webp"
};
// One banner per page: tree, families, atlas, timeline, album, archives.
const banners=[
  "assets/v/mine-scene.webp",
  "assets/banner-famille.webp",
  "assets/banner-atlas.webp",
  "assets/banner-chronologie.webp",
  "assets/banner-album.webp",
  "assets/banner-archives.webp"
];
// A phone gets the same banners, three times lighter.
if(globalThis.matchMedia?.('(max-width:700px)').matches)for(let n=1;n<banners.length;n++)banners[n]=banners[n].replace(/^assets\/(?!v\/)/,'assets/v/');
images.source="assets/source.webp";
images.lichtenthal="assets/lichtenthal-1833.jpg";
images.pontBliesbruck="assets/bliesbruck-pont.jpg";
images.douaneSept="assets/noel-pieper-1926.jpg";
images.douaneDebut="assets/noel-pieper-provisoire.jpg";
images.annonceNoel="assets/avent-pieper-1953.jpg";
images.coupeBishop="assets/phare-bishop-rock-1911.jpg";
images.farst="assets/umhausen-depuis-farst.jpg";
images.oetztal="assets/vallee-oetztal-374.jpg";
images.ligneCure="assets/malden-1950-cure.jpg";
images.parentsCure="assets/malden-1950-parents.jpg";
images.hector1893="assets/marguerite-1893-h.webp";
images.muller1893="assets/marguerite-1893-m.webp";
images.carreauMirecourt="assets/dentelle-mirecourt.webp";
images.celinaCamus="assets/camus-1898.jpg";
images.charlesBarbier="assets/barbier-1898.jpg";
images.mansuy1896="assets/barbier-1896.jpg";
images.mercerieMaria="assets/mercerie-pieper-1905.jpg";
images.confiserieMaria="assets/confiserie-pieper-1905.jpg";
images.mercerieLouis="assets/mercerie-pieper-1911.jpg";
images.rug1927="assets/rug-engelfangen-1927.jpg";
images.kenFoyer="assets/revere-kenneth.jpg";
images.kenJoseph="assets/revere-joseph.jpg";
images.kenMta="assets/revere-mta.jpg";
images.peintureHarold="assets/malden-peinture.jpg";
images.heuresHoffman="assets/malden-heures.jpg";
images.janetFoyer="assets/malden-janet.jpg";
images.henryBoutique="assets/malden-henry.jpg";
images.rueQuinze="assets/kurz-quinze.jpg";
images.rueDeux="assets/kurz-deux.jpg";
images.neumann="assets/neumann.jpg";
images.sheldon1850="assets/sheldon-1850.jpg";
images.hector65="assets/hector-65e.jpg";
images.adeleGaube="assets/adele-gaube.jpg";
images.clerget1813="assets/clerget-1813.jpg";
images.clerget1819="assets/clerget-1819.jpg";
images.provins1918="assets/provins-1918.jpg";
images.broadwayNoms="assets/malden-noms.jpg";
images.broadwayAtelier="assets/malden-cravates.jpg";
images.purpleHeart1943="assets/purple-heart-1943.jpg";
images.browner="assets/hudnut-1913.jpg";
images.coldHarbor="assets/cold-harbor-1864.jpg";
images.coldCamp="assets/forbes-cold-harbor.jpg";
images.goussiez="assets/goussiez-1785.jpg";
images.avionCouverture="assets/popular-science-mars-1926.jpg";
images.avionPhoto="assets/maykemper-1926.jpg";
images.paquebot="assets/westernland.jpg";
images.manifeste1886="assets/westernland-1886.jpg";
images.valleeLyngdal="assets/lyngdal.jpg";
images.cheminDonnelay="assets/donnelay-2017.jpg";
images.tenon1908="assets/tenon-1908.jpg";
images.mariaCongres="assets/maykemper-congres-1951.png";
images.francisMaine="assets/francis-maine-1929.png";
images.martinM="assets/browner-458.png";
images.wochenblatt1813="assets/wochenblatt-1901-220.jpg";
images.roseAlice="assets/garnier-aubray-1916.jpg";
images.roseGeorges="assets/garnier-aubray-1920.jpg";
images.pragherPlace="assets/sarrelouis-pragher-1958.jpg";
images.geislautern1810="assets/geislautern-1810.jpg";
images.vintNoms="assets/vint-names-1950.jpg";
images.vintMetier="assets/vint-jobs-1950.jpg";

images.fontaine46="assets/sheldon-1870-p46.jpg";

images.fontaine47="assets/sheldon-1870-p47.jpg";

images.fontaine80="assets/sheldon-1880-p32.jpg";

images.richez1915="assets/richez-jouve-1915.jpg";

images.jouvetemoin="assets/gaveriaux-garnier-1920.jpg";

images.vitus1674="assets/bouquenom-1674.png";

images.outilsMalden="assets/malden-outils-1950.jpg";

images.tulleJacquet="assets/tulle-babsy-2012.jpg";

images.barbaraSheldon="assets/sheldon-trois-lignes-1870.jpg";

images.panoyaux1926="assets/panoyaux-1926.jpg";

images.panoyaux1931="assets/panoyaux-1931.jpg";

images.panoyaux1936="assets/panoyaux-1936.jpg";

images.plaqueJouve="assets/jouve-douaumont.jpg";

images.rolHall="assets/merlebach-rol-99586.jpg";

images.rolEntree="assets/merlebach-rol-99580.jpg";

images.rolCortege="assets/merlebach-rol-99579.jpg";

images.rolLampes="assets/merlebach-rol-99586-detail.jpg";

images.boulangerieMalden="assets/malden-1950-boulangerie.jpg";

images.maldenFrancis="assets/malden-francis-1914.webp";

images.providenceFrances="assets/providence-frances-1927.webp";

images.providenceHarry="assets/providence-harry-1927.webp";

images.beauchet1909="assets/beauchet-jouve-1909.jpg";

images.plumes1931="assets/beauchet-melingue-1931.jpg";

images.etudesMasters="assets/malden-josephine-etudes.jpg";

images.margueriteParis="assets/paris-hubsch-1923-stubel.jpg";

images.marielouiseParis="assets/paris-hubsch-1923-letourneux.jpg";

images.nocesParis="assets/paris-hubsch-1923-signatures.jpg";

images.badon1767="assets/badonvilliers-1767.jpg";

images.badon1772="assets/badonvilliers-1772.jpg";

images.janetLigne="assets/janet-metier.webp";

images.delphineLigne="assets/delphine-metier.webp";
