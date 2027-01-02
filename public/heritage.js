'use strict';
// A feature in the album. Keep evidence close to the passage it supports.
const heritageTitle='La médaille de papier de Willy Pieper';
const heritageDays=['lundi','mardi','mercredi','jeudi','vendredi','samedi','dimanche'];
const heritagePhoto=(n,alt)=>`<button data-photo="${n}" aria-label="Agrandir · ${e(alt)}">${img(gallery[n][0],alt,'loading="lazy"')}</button>`;
const heritageLink=(key,label)=>`<a href="${e(S[key].url)}" target="_blank" rel="noopener noreferrer">${label}</a>`;
// JCR8, p. 62 F. F. La numérotation commence au premier nom sous « Médaille d’argent ».
// 21 noms dans la première colonne, 44 dans la deuxième, 29 avant le bronze.
function argentMoselle(){
 const neuf=new Set([5,9,14,20,22,26,32,33,37,40,41,42,48,50,51,52,54,55,58,61,62,63,66,67,68,76,77,78,80,84,87,93]);
 const hopital=new Set([14,16,18,26,27,34,39,41,54,81,88,89,94]);
 const elise=new Set([14,26]);
 const colonnes=[['Gauche',21],['Milieu',44],['Droite',29]];
 const rangs=Array.from({length:colonnes.reduce((n,[,taille])=>n+taille,0)},(_,i)=>i+1);
 const lignes=colonnes.map(([nom,taille],i)=>{
  const debut=colonnes.slice(0,i).reduce((n,[,nb])=>n+nb,0);
  const noms=rangs.slice(debut,debut+taille);
  const n=noms.filter(r=>neuf.has(r)).length;
  return `<tr><th scope="row">${nom}</th><td>${taille-n}</td><td>${n}</td><td>${noms.filter(r=>hopital.has(r)).length}</td></tr>`;
 });
 const groupe=(n,places)=>{
  const score=set=>places.filter(i=>set.has(i)).length;
  return `<div class="lhp-group"><div>${n} enfants <span class="lhp-all">${places.length} sur 94</span><span class="lhp-ville">${score(hopital)} sur 13</span><span class="lhp-deux">${score(elise)} sur 2</span></div>
   <div class="lhp-grid" aria-hidden="true">${places.map(i=>`<i data-rang="${i}" class="${hopital.has(i)?'locale':''}${elise.has(i)?' elise':''}"></i>`).join('')}</div></div>`;
 };
 return `<figure class="lhp h-digital">
  <figcaption>Les 94 médaillées d’argent de Moselle<small>Première promotion de 1948 · Un point par femme</small></figcaption>
  <div role="radiogroup" aria-label="Mettre en évidence les médaillées">
   <label><input type="radio" name="lhp" value="all">Moselle</label>
   <label><input type="radio" name="lhp" value="ville" checked>L’Hôpital</label>
   <label><input type="radio" name="lhp" value="deux">Les deux Élise</label>
  </div>
  <div aria-live="polite" aria-atomic="true">
   ${groupe(8,rangs.filter(i=>!neuf.has(i)))}
   ${groupe(9,rangs.filter(i=>neuf.has(i)))}
   <div class="lhp-text">
    <span class="lhp-all">62 femmes avec huit enfants, 32 avec neuf. Le décompte s’arrête au titre «&nbsp;Médaille de bronze&nbsp;».</span>
    <span class="lhp-ville">13 des 94 femmes habitent L’Hôpital. Parmi les quatre qui ont neuf enfants, deux se prénomment Élise.</span>
    <span class="lhp-deux">La 14ᵉ de la liste est née Grill. La 26ᵉ est inscrite sous le nom de Crouvoisier, née Hubch.</span>
   </div>
  </div>
  <details>
   <summary>Retrouver les deux noms sur la page</summary>
   <div>À gauche, comptez 14 femmes à partir du titre « Médaille d’argent ». Au milieu, repartez de 1 et arrêtez-vous à la 5ᵉ. Une femme occupe parfois deux lignes.</div>
   <table>
    <caption>Les trois colonnes du journal, jusqu’au bronze</caption>
    <thead><tr><th scope="col">Colonne</th><th scope="col">8 enfants</th><th scope="col">9 enfants</th><th scope="col">Dont à L’Hôpital</th></tr></thead>
    <tbody>${lignes.join('')}</tbody>
   </table>
   <div>La dernière colonne du tableau réunit les femmes de L’Hôpital déjà comptées dans les deux précédentes.</div>
  </details>
  <small>${heritageLink('JCR8','Lire les trois colonnes du Journal officiel, p. 62 F. F.')}</small>
 </figure>`;
}
function photoLampes(){
 return `<figure class="rol-hall">
  <a href="${e(S.ROL99586.url)}" target="_blank" rel="noopener noreferrer">
   <img src="${e(images.rolHall)}" width="1280" height="923" loading="lazy" alt="Dans le hall de paie, la foule entoure les cercueils couverts de fleurs. L’autel se dresse à droite, entre les sapins.">
   <img src="${e(images.rolLampes)}" width="1230" height="733" loading="lazy" alt="Détail à droite. Deux lampes de mineur à crochet au milieu des couronnes, entre les cierges.">
  </a>
  <figcaption>Merlebach, le 30 mars 1925. Le hall de paie et un détail du même cliché.
   <small>${heritageLink('ROL99586','Agence Rol, n° 99586')} · BnF, via Wikimedia Commons · Domaine public</small>
  </figcaption>
 </figure>`;
}
const bilanHudnut=()=>{
 const morts=125+94, blesses=255, captifs=28, doubles=5+6;
 const seuls=captifs-doubles, total=morts+blesses+seuls;
 return `<details class="h-proof h-digital h-hudnut"><summary>Comment 502 mentions deviennent ${total} hommes</summary>
  <p>Pour les douze compagnies du 8ᵉ régiment, le ${heritageLink('SHB23','musée militaire de New York')} donne 505 pertes à Cold Harbor. En 1913, James Hudnut ${heritageLink('HUD10','reprend le calcul nom par nom')}. Voici comment lire sa ${heritageLink('HUD21','page 21')}.</p>
  <div class="h-hudnut-bar" aria-hidden="true" style="grid-template-columns:${morts}fr ${blesses}fr ${seuls}fr"><i></i><i></i><i></i></div>
  <dl><div><dt>Tués ou morts de leurs blessures</dt><dd>${morts}</dd></div>
  <div><dt>Blessés qui survivent à leur blessure</dt><dd>${blesses}</dd></div>
  <div><dt>Prisonniers en plus des blessés</dt><dd>${seuls}</dd></div></dl>
  <p>Sur les ${captifs} prisonniers, ${doubles} figurent déjà chez les blessés, dont cinq mortellement touchés. Il en reste ${seuls} à ajouter. Sur ces <strong>${total} hommes</strong>, ${total-16} sont comptés pour la seule journée du 3 juin. Le livre compte les pertes du régiment, sans donner ici l’effectif total engagé.</p>
 </details>`;
};
const travauxMairie=[
 ['Plâtrerie','Heil','Merlebach'],
 ['Menuiserie','Scharf-Ehrhardt','Forbach'],
 ['Installation','Dome','Merlebach'],
 ['Ferblanterie','Pieper','Merlebach'],
 ['Chauffage à vapeur','Ehl','Saint-Avold'],
 ['Électricité','Dolisy','Merlebach'],
 ['Peinture','Ripp','Merlebach']
];
function feteSuzanne(){
 const jours=[
  ['KUX87','26 mai','La vente de fleurs','3'],
  ['KUX88','27 mai','Le concert annoncé','4'],
  ['KUX89','30 mai','Les quatre médailles','2']
 ];
 return `<figure class="h-digital h-suzanne">
  <blockquote lang="de">Kupper Pierre, geb. Hector, 6 Kinder.<span lang="fr">Madame Pierre Kupper, née Hector, six enfants.</span></blockquote>
  <figcaption><cite>Metzer freies Journal</cite> · Mai 1934, page 6</figcaption>
  <ol>${jours.map(([ref,jour,titre,col])=>`<li>${heritageLink(ref,`<strong>${jour}</strong><span>${titre}</span><small>Colonne ${col}</small>`)}</li>`).join('')}</ol>
 </figure>`;
}
function chantierMerlebach(){
 const surPlace=travauxMairie.filter(([, ,ville])=>ville==='Merlebach').length;
 return `<figure class="h-digital h-chantier">
  <blockquote lang="de">Klempnerarbeiten: Pieper, hier<span lang="fr">Ferblanterie, Pieper, d’ici.</span></blockquote>
  <figcaption>Les artisans de Merlebach obtiennent <strong>${surPlace} des ${travauxMairie.length} lots</strong> intérieurs cités.</figcaption>
  <ol>${travauxMairie.map(([lot,nom,ville])=>`<li${nom==='Pieper'?' class="h-lot-pieper"':''}><span>${lot}</span><b>${nom}</b><span>${ville}</span></li>`).join('')}</ol>
  <small>Dans l’ordre du ${heritageLink('PPM40','journal du 2 septembre 1932')}. La charpente et la couverture figurent à part. La couverture revient à Friedrich, de Hombourg-Haut.</small>
 </figure>`;
}
const heritageProof=(title,keys)=>`<details class="h-proof"><summary>${title}</summary>${keys.split(' ').map(ref).join('')}</details>`;
// Un hiver commence en décembre. Les années seules, les bornes et les proches sont hors champ.
function hiversFamille(records){
 const hivers=Array.from({length:21},(_,i)=>({year:1803+i,items:[]}));
 const vus=new Set();
 for(const p of Object.values(records)){
  const match=/^(\d{1,2}) (DEC|JAN|FEB) (\d{4})$/.exec(p.death||'');
  if(!match)continue;
  const [,day,month,year]=match, winter=+year-(month==='DEC'?0:1);
  const ligne=hivers[winter-1803];
  if(!ligne)continue;
  const rank=['DEC','JAN','FEB'].indexOf(month)*32+Number(day);
  const key=[p.given,p.surname,p.death].join('|');
  if(vus.has(key))continue;
  vus.add(key);
  ligne.items.push({p,rank});
 }
 for(const row of hivers)row.items.sort((a,b)=>a.rank-b.rank||a.p.id-b.p.id);
 return hivers;
}
function hiver1813(){
 const rows=hiversFamille(P), cible=rows[10].items;
 const total=rows.reduce((s,r)=>s+r.items.length,0);
 const max=Math.max(1,...rows.map(r=>r.items.length));
 const prev=Math.max(...rows.filter(r=>r.year!==1813).map(r=>r.items.length));
 return `<figure class="h-digital h-hiver">
  <figcaption><strong>${cible.length} décès sur ${total}</strong> durant l’hiver 1813–1814
   <span>Décès datés de décembre à février, sur les 21 hivers qui entourent celui de 1813–1814.</span></figcaption>
  <div class="h-gel" aria-hidden="true">${rows.map(({year,items})=>`<div class="${year===1813?'pic':''}">
    <i style="height:${100*items.length/max}%">${items.length?`<b>${items.length}</b>`:''}</i>
    ${(year-1803)%5===0?`<span>${year}</span>`:''}</div>`).join('')}</div>
  <small>Chaque barre commence en décembre. Même si on écarte les trois dates de Sarrelouis à vérifier, il reste ${cible.length-3} décès cet hiver-là sur ${total-3} relevés. Les autres hivers en comptent au plus ${prev} chacun.</small>
  <details><summary>Voir les ${total} noms et les dates</summary>
   <p>Un hiver par ligne, de décembre 1803 à février 1824. Les fiches d’ascendance, même hypothétiques, entrent dans le calcul si le jour du décès est connu. Les proches en sont exclus. Un nom, des prénoms et un jour de décès identiques ne comptent qu’une fois.</p>
   <dl>${rows.map(({year,items})=>`<div><dt>${year}–${year+1}</dt><dd>${items.map(({p})=>`<button data-source="${p.id}" class="h-link">${e(nameOf(p))} · ${e(p.died)}</button>`).join('')||'Aucune date relevée'}</dd></div>`).join('')}</dl>
   ${heritageLink('HVR5','Comment vérifier le décompte')}
  </details>
 </figure>`;
}
function preuveMartin(){
 return `<figure class="h-digital h-martin">
 <a href="${e(S.SHB20.url)}" target="_blank" rel="noopener noreferrer">${img('martinM','Browner, Martin, 27 ans. Compagnie M, blessé à Cold Harbor le 3 juin, mort à Annapolis le 13 août 1864.','width="943" height="182" loading="lazy"')}</a>
 <figcaption>${heritageLink('SHB20','État de New York, 8ᵉ régiment d’artillerie, p. 458')}. Le M paraît tout à droite de la deuxième ligne.</figcaption>
 <div><small>Sur la pierre d’Annapolis</small><p lang="en">Martin Brownie<br>PVT<br><strong>Co M</strong><br>8 NY ART<br>Aug 14 1864</p>
 ${heritageLink('ANN2','Voir la stèle')} · ${heritageLink('ANN3','Voir le revers')}</div>
 </figure>`;
}
function registreTogus(){
 return `<figure class="h-digital h-francis">
  <a href="${e(S.TGS3.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.francisMaine)}" width="785" height="340" loading="lazy" alt="Francis J. Bruhmuller, né à Ausable, Michigan, le 22 juin 1886. La dernière ligne le nomme Frank J. Bruhmuller."/></a>
  <figcaption>${heritageLink('TGS3','Registre des soldats du Maine, 1929, p. 247')}, troisième notice à gauche. James W. Hanson, vol. 1, State Library of Pennsylvania, via Internet Archive. Domaine public aux États-Unis.</figcaption>
 </figure>`;
}
function prenomsSchirmann(){
 // Un acte par enfant. Le baptême de 1716 déborde sur l’image où figure la marraine.
 const actes=[
  [1706,'Étienne','Étienne','WYP25'],
  [1708,'George Jacques','George','WYP26'],
  [1711,'Anne Marie','Anne Marie','WYP27'],
  [1712,'Anne Marguerite','Anne Marguerite','WYP37'],
  [1716,'Marie Barbe','Anne Barbe','WYP39'],
  [1718,'Jean Adam','Jean Adam','WYP40'],
  [1722,'Jean Jacques','Jean Jacques','WYP41']
 ];
 const partages=actes.filter(([,a,b])=>a.split(' ').some(n=>b.split(' ').includes(n))).length;
 const entiers=actes.filter(([,a,b])=>a===b).length;
 return `<figure class="h-digital h-filleuls">
  <figcaption>Chez Bastienne et Frédéric, <strong>${partages} enfants sur ${actes.length}</strong> partagent au moins un prénom avec leur parrain ou leur marraine. Pour ${entiers} d’entre eux, tout le prénom se répète.</figcaption>
  <table><thead><tr><th scope="col">Acte</th><th scope="col">Enfant</th><th scope="col">Parrain ou marraine</th></tr></thead>
  <tbody>${actes.map(([an,enfant,adulte,ref])=>`<tr><th scope="row">${heritageLink(ref,String(an))}</th><td>${enfant}</td><td>${adulte}</td></tr>`).join('')}</tbody></table>
  <small>Chaque année ouvre un extrait du registre. On compare les prénoms en français dans les sept actes de naissance ou de baptême retrouvés à Schalbach et à Veckersviller. Pour Marie Ève, connue par ${heritagePassage('croixmarieeve','son mariage')}, il manque le baptême.</small>
 </figure>`;
}
function ecoleMalden(){
 const soeurs=[
  ['Josephine','Masters','JMS4',79,9],
  ['Mary','Casey','MSO2',59,9],
  ['Anna','Vint','MSO1',60,10],
  ['Catherine','Cure','MSO3',42,8]
 ];
 const secondaire=soeurs.filter(([, , , ,annee])=>annee>8).length;
 return `<figure class="h-digital h-filleuls">
  <figcaption><strong>Avril 1940 · Jusqu’où sont-elles allées à l’école&nbsp;?</strong><br>Pour ${secondaire} des ${soeurs.length} sœurs, la feuille indique au moins une année de secondaire achevée.</figcaption>
  <table><thead><tr><th scope="col">Prénom</th><th scope="col">Nom et ligne</th><th scope="col">Année achevée</th></tr></thead>
  <tbody>${soeurs.map(([prenom,nom,ref,ligne,annee])=>`<tr><th scope="row">${heritageLink(ref,prenom)}</th><td>${nom} · ${ligne}</td><td>${annee}ᵉ année</td></tr>`).join('')}</tbody></table>
  <small>Chaque prénom ouvre la feuille d’origine. La ${heritageLink('MSO4','colonne 14')} indique la dernière année terminée. H-1 correspond à la neuvième et H-2 à la dixième. On compte chaque sœur une fois. Le rapprochement des ${heritagePassage('quatremaisons','quatre ménages')} reste probable. Pour ${heritagePassage('marycasey','Mary')}, deux avis de décès risquaient de nous égarer.</small>
 </figure>`;
}
function baptemesWeyer(){
 const actes=[
  ['WYP17','27 oct. 1686',''],['WYP18','1ᵉʳ août 1688',''],
  ['WYP19','26 sept. 1689',''],['WYP20','28 sept. 1691',''],
  ['WYP21','8 déc. 1695','Anna Maria'],['WYP22','9 juil. 1697','Brigitta']
 ];
 const nommes=actes.filter(([, ,nom])=>nom).length;
 return `<figure class="h-digital h-weyer">
  <ol>${actes.map(([ref,jour,nom])=>`<li>${heritageLink(ref,`<span>${jour}</span>${nom?`<strong>${nom}</strong>`:'Un fils'}`)}</li>`).join('')}</ol>
  <figcaption>${nommes} prénoms d’enfants sur ${actes.length} baptêmes retrouvés. Chaque date ouvre l’extrait du registre de Weyer. Archives d’Alsace, 3 E 528/1, vues 9, 13, 15, 18, 26 et 34, reproduites par William Gann.</figcaption>
 </figure>`;
}
const heritagePassage=(key,label)=>{
 const [book,i]=passagesDirects[key];
 return `<button class="h-link" data-dossier="${book}" data-section="${i}">${label}</button>`;
};

// Les deux extraits montrent les mêmes sept lignes du recensement de Malden.
function datesTenon(){
 const actes=[['PMT4','31 janvier 1891','Marguerite Printz','mère de Marguerite'],['PMT1','23 décembre 1891','Bernard Muller','frère de Marguerite'],['PMT2','24 août 1898','Bernard Muller','père de Marguerite'],['PMTV31','28 mai 1910','Paul Victor Garnier','frère d’Amélie']];
 return `<figure class="h-digital h-tenon">
  <figcaption>Quatre décès au 4 rue de la Chine <span>Les proches des deux épouses de Jean Baptiste Hector</span></figcaption>
  <ol>${actes.map(([id,date,nom,lien])=>`<li><span>${date}</span><div>${heritageLink(id,nom)} <small>${lien}</small></div></li>`).join('')}</ol>
 </figure>`;
}
function agesDonnelay(){
 const rows=[['André',1894,79],['Charles',1897,79],['Paul',1899,77],['Émile',1904,85],['Marie',1907,100],['Léa',1914,84],['Claire',1922,100],['Yvonne',1924,76]];
 return `<figure class="h-digital h-donnelay">
  <figcaption>Huit naissances à Donnelay <span>Premier prénom, année de naissance et âge au décès</span></figcaption>
  <ol>${rows.map(([name,year,age])=>`<li${age===100?' class="centenaire"':''}><span>${name} <small>${year}</small></span><i aria-hidden="true"><b style="width:${age}%"></b></i><strong>${age} ans</strong></li>`).join('')}</ol>
  <p>Sur ${heritageLink('RHO5','50 décès au nom exact de Crouvoisier')} entre 1972 et 2025, huit personnes sont nées à Donnelay. Les deux seules centenaires du relevé y sont nées. Un nom commun ne suffit pas à prouver une parenté. ${heritageLink('RHO4','Vérifier les huit lignes et le calcul')}.</p>
 </figure>`;
}
function atelierDeFrances(){
 const feuille=(src,key,alt)=>`<a class="h-broadway-feuille" href="${e(S[src].url)}" target="_blank" rel="noopener noreferrer">${img(key,alt,'width="1510" height="570" loading="lazy"')}</a>`;
 return `<figure class="h-digital h-broadway">
  <fieldset>
   <legend>Malden · 5 janvier 1920</legend>
   <input type="radio" name="h-broadway" id="h-frances" checked><label for="h-frances">Frances<i aria-hidden="true"> · </i><span>23</span></label>
   <input type="radio" name="h-broadway" id="h-josephine"><label for="h-josephine">Josephine<i aria-hidden="true"> · </i><span>20</span></label>
   <input type="radio" name="h-broadway" id="h-anna"><label for="h-anna">Anna<i aria-hidden="true"> · </i><span>21</span></label>
   <div class="h-broadway-registre">
    ${feuille('MLD89','broadwayNoms','Lignes 18 à 24. Josephine et Anna sont les filles de Catherine Bruhmuller, Frances sa belle-fille.')}
    ${feuille('MLD90','broadwayAtelier','Ligne 20, Ironer, repasseuse. Ligne 21, Book keeper, tenue des comptes dans un bureau. Ligne 23, Fore-lady, contremaîtresse dans un atelier de cravates.')}
   </div>
   <div class="h-metier-frances"><b>Frances, la belle-fille</b> · <i>Fore-lady</i>, contremaîtresse. Dans la marge, le nombre 178 désigne le personnel d’encadrement.</div>
   <div class="h-metier-anna"><b>Anna, la fille</b> · <i>Book keeper</i>. Elle tient les comptes d’un bureau. Le code 988 réunit les emplois de tenue des comptes et de caisse.</div>
   <div class="h-metier-josephine"><b>Josephine, la fille</b> · <i>Ironer</i>, repasseuse. À droite, le code 448 classe son emploi dans la confection.</div>
  </fieldset>
  <figcaption>${heritageLink('MLD1','Voir la feuille entière')} · Archives nationales des États-Unis, T625/713, feuille 4A, famille 62, lignes 18 à 24. ${heritageLink('MLD91','Lire les codes de 1920')}.</figcaption>
 </figure>`;
}

// Les effectifs viennent de l’avis de 2016, repris dans la presse spécialisée.
function promotionDeBill(){
 const effectif=156,diplomes=21;
 const taux=(100*diplomes/effectif).toFixed(1).replace('.',',');
 return `<figure class="h-digital h-promotion">
   <strong>${diplomes} diplômés sur ${effectif} au départ</strong>
   <div aria-hidden="true">${'<i></i>'.repeat(diplomes)}${'<span></span>'.repeat(effectif-diplomes)}</div>
   <figcaption>Environ ${taux}&nbsp;% de la promotion n°&nbsp;13, d’après ${heritageLink('MLD98','l’avis de décès de Bill')}. Chaque point représente un homme. Les points pleins figurent les diplômés. Il reste à vérifier ces nombres dans le registre de la promotion.</figcaption>
 </figure>`;
}

function pageDuMesnil(){
 // Page de droite de la vue 3, 6 M 335. Uniquement les mentions en toutes lettres.
 const typographes=[[92,'Louise','fille'],[96,'Adèle Eugénie','épouse'],[98,'Jean Émile','chef de ménage'],[101,'Eugénie','épouse']];
 const cases=Array.from({length:30},(_,i)=>i+91);
 const femmes=typographes.filter(([,,lien])=>lien==='fille'||lien==='épouse');
 return `<figure class="h-digital h-mesnil">
  <div class="h-mesnil-titre"><span>Le Mesnil-sur-l’Estrée · 1891</span>Qui est typographe sur cette page&nbsp;?</div>
  <div class="h-mesnil-casse" aria-hidden="true">${cases.map(n=>`<span class="${typographes.some(([ligne])=>ligne===n)?'typo':n===99||n===100?'temoin':''}">${n}</span>`).join('')}</div>
  <p>Sur ${cases.length} personnes, le recenseur écrit ${typographes.length} fois «&nbsp;typographe&nbsp;» en toutes lettres. Il s’agit de ${femmes.length} femmes et d’un homme.</p>
  <ul>${typographes.map(([ligne,prenom,lien])=>`<li><b>${ligne}</b> ${prenom}, ${lien}</li>`).join('')}</ul>
  <figcaption>${heritageLink('AVP1','Lire la page de droite, lignes 91 à 120')}. Les deux cases soulignées, 99 et 100, portent une abréviation différente. Elles sont exclues du compte. Chaque case représente une personne de cette page.</figcaption>
 </figure>`;
}

function premierSalaire(){
 const [,,,homme,femme]=vente1939[0];
 const ligne=(libellé,n)=>`<div><span>${libellé}</span><i aria-hidden="true" style="width:${100*n/homme}%"></i><b>${String(n/2).replace('.5',',50')}</b></div>`;
 return `<figure class="h-digital h-comptoir">
   <figcaption>Sarrelouis en 1939 · En reichsmarks</figcaption>
   <strong>Allocation commune aux filles et aux garçons</strong>
   ${ligne('1ʳᵉ année',40)}${ligne('2ᵉ année',60)}${ligne('3ᵉ année',80)}
   <strong>Première année à la vente ou à la caisse</strong>
   ${ligne('Femmes',femme)}${ligne('Hommes',homme)}
   <small>Le barème du commerce de détail, groupe A. Un ${heritageLink('PLU126','accord particulier')} pouvait abaisser le minimum pour éviter un licenciement après l’apprentissage. Les salaires versés chez Pieper restent inconnus.</small>
 </figure>`;
}
// A child's wedding field describes their parents. Sosa slots can repeat.
// Reject imprecise dates, invalid calendar days and inconsistent duplicates.
function heritageWeddings(records){
 const pairs=new Map();
 for(const {father,mother,wedding} of Object.values(records)){
  const match=/^(1er|[1-9]\d?) (\p{L}+) ((?:17|18|19)\d\d)(?: à .+)?$/u.exec(wedding);
  if(!match||!records[father]||!records[mother]||father===mother)continue;
  const day=parseInt(match[1],10),month=months.indexOf(match[2]),year=+match[3];
  const date=new Date(Date.UTC(year,month,day));
  if(month<0||date.getUTCDate()!==day)continue;
  const key=father+'-'+mother;
  if(!pairs.has(key))pairs.set(key,{father,mother,wedding,date,year,month,weekday:(date.getUTCDay()+6)%7});
  else if(pairs.get(key)?.date.getTime()!==date.getTime())pairs.set(key,null);
 }
 return [...pairs.values()].filter(Boolean).sort((a,b)=>a.date-b.date);
}
function heritageSeries(unions,period,unit){
 const rows=unions.filter(r=>!period||Math.floor(r.year/100)===period);
 const bars=(unit==='month'?months:heritageDays).map((label,i)=>({label,items:rows.filter(r=>r[unit]===i)}));
 return {rows,bars};
}
function heritageChart(unions,period=17,unit='weekday',pistes=true){
 const {rows,bars}=heritageSeries(unions,period,unit);
 const highest=Math.max(0,...bars.map(b=>b.items.length));
 const first=bars.filter(b=>b.items.length===highest).map(b=>b.label);
 const peak=first.length===1?(unit==='month'?'en ':'le ')+first[0]:first.join(' et ');
 const noun=highest===1?'mariage':'mariages';
 const scale=unit==='month'?'Mois':'Jour';
 const choices=(key,values,selected)=>values.map(([k,label])=>`<button data-${key}="${k}" aria-pressed="${k===selected}">${label}</button>`).join('');
 return `<div class="h-callout"><strong>${highest}<small> sur ${rows.length}</small></strong><span>${rows.length===0?'Aucune date':first.length===1?noun+' '+peak:noun+' par '+(unit==='month'?'mois':'jour')+' · '+peak}</span></div>
 <div class="h-controls">
 <div role="group" aria-label="Période">${choices('period',[[17,'1700–1799'],[18,'1800–1899'],[19,'1900–1999'],[0,'Ensemble']],period)}</div>
 <div role="group" aria-label="Regrouper les dates">${choices('unit',[['weekday','Jour'],['month','Mois']],unit)}</div></div>
 <button class="h-scope" data-scope-weddings aria-pressed="${pistes}"><span aria-hidden="true">${pistes?'✓':''}</span>Inclure les branches à confirmer</button>
 <div class="h-chart-caption" role="status">${scale} du mariage · ${period?period+'00–'+period+'99':'1700–1999'} · ${rows.length} couples${pistes?'':' · Sans les branches à confirmer'}</div>
 <div class="h-bars">${bars.map(({label,items},i)=>`<button data-bar="${i}" aria-expanded="false" aria-controls="h-unions" ${items.length?'':'disabled'} style="--pct:${100*items.length/(rows.length||1)}%">
 <span>${label}</span><span class="h-track"><span></span></span><b>${items.length}</b><span>${(100*items.length/(rows.length||1)).toLocaleString('fr-FR',{maximumFractionDigits:1})} %</span></button>`).join('')}</div>
 <div id="h-unions" hidden></div>
 <div class="h-chart-note">Choisissez une ligne pour retrouver les couples et leurs dates.</div>`;
}
// Each stop is a scale and a point of the original print, in percentages, then what to look at there.
const heritageStops=[
 [3.6,81,86,`<p>Regardez tout en bas de la photo, à droite. Une marmite est couchée sur le flanc.</p>`],
 [3,57,55,`<p>Un peu plus haut, un homme en blouse claire pose les mains sur les hanches. C’est Willy Pieper. Sa sœur Maria est là aussi.</p>`],
 [4.4,60,43,`<p>Derrière eux, il reste si peu de place aux murs que les louches pendent en grappes. À gauche, des rangées de cafetières.</p>`],
 [6.4,36.6,63.5,`<p>Du 20 août au 3 septembre, c’est la Grande Quinzaine Commerciale de Merlebach. L’affiche ne donne pas l’année.</p><p>Une autre édition, en ${heritageLink('PPM16','mars 1933')}, attire la foule devant les vitrines. Les clients calculent combien de tickets ils recevront, un pour dix francs d’achats. Chez Wolff, rue de Forbach, on expose les lots, dont une cuisine et un livret de 5 000 francs. La colonne voisine annonce la naissance d’Albert Pieper.</p>`],
 [6.4,37.5,26,`<p>1904, au-dessus de la porte. Willy est né dix ans plus tard. Cette date ne peut donc pas être celle de la photo.</p>`],
 [1,50,50,`<p>On connaît cette devanture de deux côtés. Dans la famille, on se souvient du terrain de la rue Saint-Exupéry. En le traversant, on arrivait au magasin.</p>
 <p>Pour un client qui venait de l’autre rue, Willy avait donné un point de repère dans ${heritageLink('PPM29','une petite annonce de 1955')}. Il cherchait un apprenti pour la ferblanterie et une apprentie au magasin, rue de Forbach, «&nbsp;en face place du Marché&nbsp;».</p>`]
];
// Year, title, place and date, then the people of the chapter with what links them to the family.
const heritageChapters=[
 ['1931','Deux Guillaume et un billard','Merlebach, août 1931',[[4,'père de Gérard']]],
 ['1952','Le jour où Yvette est devenue la tante de sa camarade de classe','Merlebach, de l’école Sainte-Barbe au mariage',[[5,'mère de Gérard'],[4,'père de Gérard'],[901008,'nièce de Willy'],[901009,'neveu de Willy']]],
 ['1936','Deux pigeons et une cigogne','Merlebach et Freyming, de 1936 à 1939',[[10,'père d’Yvette'],[6,'père de Chantal'],[13,'mère de Lucien'],[12,'père de Lucien']]],
 ['1962','Ce qu’on entend dans un tuyau','Puits Reumaux, les 10 et 11 avril 1962',[[6,'père de Chantal']]],
 ['1759','Deux mots pour un peintre','De Saint-Avold à Ljubljana, de 1699 à 1759',[[960306,'frère présumé de Marie Marguerite'],[950021,'dit Trévisse, piste du côté de Lucien']]],
 ['1700','Et vous, vous diriez quel jour\u00a0?','Les mariages de l’arbre, de 1700 à 1999',[]],
 ['1979','Les quatre noms dans le livret','Freyming-Merlebach, 21 juillet 1979',[[2,'fils de Willy et d’Yvette'],[3,'fille de Lucien et de Liliane']]]
];
const heritagePerson=([id,role,name])=>{
 const p=kinName(id);
 return `<button data-${P[id]?'source':'relative'}="${id}">${P[id]?avatar(p):`<span class="avatar" aria-hidden="true">${initials(p)}</span>`}<span><b>${e(name||short(p))}</b><small>${e(role)}${dates(p)?' · '+e(dates(p)):''}</small></span></button>`;
};
const heritageHead=(i,anchor)=>{
 const [,title,place,folk]=heritageChapters[i];
 return `<h2 tabindex="-1"${anchor?` id="heritage-${anchor}"`:''}>${title}</h2><p class="h-place">${place}</p>${folk.length?`<div class="h-folk" role="group" aria-label="Les personnes de ce chapitre">${folk.map(heritagePerson).join('')}</div>`:''}`;
};
// Les masses entières sont celles de cet exemple historique simplifié.
function visTellurique(){
 const families=[[[7,'Lithium'],[23,'Sodium'],[39,'Potassium']],[[16,'Oxygène'],[32,'Soufre']]];
 const cylinder=(group,index)=>{
  const phase=group[0][0];
  const point=m=>{
   const a=(m-phase)*Math.PI/8;
   return [(92+64*Math.sin(a)).toFixed(2),(23+4*m+11*Math.cos(a)).toFixed(2)];
  };
  const path=front=>Array.from({length:42*4},(_,i)=>{
   const m=i/4;
   if((Math.cos((m+.125-phase)*Math.PI/8)>0)!==front)return '';
   return 'M'+point(m)+'L'+point(m+.25);
  }).join('');
  return `<svg class="h-vis-${index}" viewBox="0 0 295 215" aria-hidden="true" focusable="false">
   <path d="M28 23a64 11 0 0 1 128 0v168a64 11 0 0 1-128 0Z" fill="currentColor" opacity=".05"/>
   <g fill="none" stroke="currentColor"><path d="M28 23v168a64 11 0 0 0 128 0V23" opacity=".35"/><ellipse cx="92" cy="23" rx="64" ry="11" opacity=".35"/>
   <path d="${path(false)}" stroke-width="1.5" opacity=".24"/><path d="${path(true)}" stroke-linecap="round" stroke-width="2"/>
   <path d="M92 27V199" stroke-dasharray="3 4" stroke="var(--link)"/></g>
   ${group.map(([m,label])=>`<g transform="translate(92 ${point(m)[1]})"><path d="M0 0H82" stroke="currentColor" opacity=".55"/><circle r="5" fill="var(--link)"/><text x="89" y="5" fill="currentColor" font-size="15">${label} · ${m}</text></g>`).join('')}
  </svg>`;
 };
 return `<figure class="h-vis h-digital">
  <fieldset><legend>Faites tourner le cylindre</legend>
   <input type="radio" name="h-vis" id="h-vis-0" checked><label for="h-vis-0">Lithium</label>
   <input type="radio" name="h-vis" id="h-vis-1"><label for="h-vis-1">Oxygène</label>
   ${families.map(cylinder).join('')}
   <span class="h-vis-0">7, 23, 39. Le lithium, le sodium et le potassium s’alignent à seize unités d’intervalle.</span>
   <span class="h-vis-1">16, 32. Un tour plus bas, le soufre se retrouve sous l’oxygène.</span>
  </fieldset>
  <figcaption>Schéma simplifié de la ${heritageLink('MEL17','vis tellurique')}. Masses arrondies, cinq éléments choisis. Le système de 1862 ne réussit pas tous les rapprochements. ${heritageLink('MEL18','Voir la maquette de Londres')}.</figcaption>
 </figure>`;
}
// Les deux séries d’heures proviennent des mêmes cinq actes de Provins.
function registreProvins(){
 const lignes=[
  [253,'Louis Maurice Lefèvre','Ajusteur mécanicien','AVC10',[17,17,0],[18,9,0]],
  [254,'Georges Étienne Hervé','Bourrelier','AVC11',[17,10,30],[18,10,0]],
  [255,'Alfred Alexis Patry','Employé de commerce','AVC11',[18,5,0],[19,9,0]],
  [256,'Alphonse Bouchaud','Cultivateur','AVC12',[18,14,15],[19,11,0]],
  [257,'Louis Charles Baudouin','Employé de commerce','AVC12',[18,18,30],[19,12,0]]
 ];
 const minute=([j,h,m])=>j*1440+h*60+m;
 const serie=col=>{
  const rows=lignes.slice().sort((a,b)=>minute(a[col])-minute(b[col]));
  const debut=minute(rows[0][col]),fin=minute(rows[rows.length-1][col]);
  return `<div class="h-serie-${col}"><ol>${rows.map(a=>{
   const [id,nom,metier,source]=a,[jour,h,m]=a[col];
   return `<li data-acte="${id}">
    <a target="_blank" rel="noopener noreferrer" href="${e(S[source].url)}">
     <span>${jour} sept.<br><b>${h}&nbsp;h${m?'&nbsp;'+m:''}</b></span>
     <span><b>${nom}</b><br>${metier}</span>
     <span>n°&nbsp;${id}</span>
    </a>
   </li>`;
  }).join('')}</ol>
  <div class="h-ecart">${(fin-debut)/60} heures entre ${col===4?'le premier et le dernier décès':'la première et la dernière déclaration'} de cette série.</div></div>`;
 };
 return `<figure class="h-provins h-digital"><fieldset>
  <legend>Provins · septembre 1918</legend>
  <input id="h-actes-5" type="radio" name="h-actes" checked><label for="h-actes-5">Ordre des actes</label>
  <input id="h-actes-4" type="radio" name="h-actes"><label for="h-actes-4">Ordre des décès</label>
  ${serie(5)}${serie(4)}
 </fieldset>
 <figcaption>Cinq actes consécutifs, du n° 253 au n° 257. Chacun ouvre sa page du registre. Seuls ces cinq décès à l’hôpital complémentaire n° 3 sont comptés. Les actes ${heritageLink('AVC10','précédent')} et ${heritageLink('AVC13','suivant')} indiquent d’autres lieux.</figcaption></figure>`;
}
// Les dates sont gravées sur les verres. Le dessin ne reproduit ni les chiffres entrelacés ni les cartouches.
function valleeLyngdal(){
 return `<figure class="h-digital h-vallee">
  <a href="${e(S.LYG6.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.valleeLyngdal)}" loading="lazy" width="1803" height="1353" alt="La rivière serpente dans la vallée de Lyngdal, entre les champs et les collines boisées."/></a>
  <figcaption>Lyngdal, entre 1943 et 1949. Le paysage autour du bourg. On ne peut y situer Alfred. Lie-Svendsen, Mittet &amp; Co. AS, ${heritageLink('LYG6','Bibliothèque nationale de Norvège, NB MIT FNR 03735')}. Domaine public.</figcaption>
 </figure>`;
}
function cinqDuWesternland(){
 const rows=Array.from({length:14},(_,r)=>`M5 ${r*10+5}h451`).join('');
 return `<figure class="h-manifeste h-digital">
  <a class="h-cinq" href="${e(S.MLD27.url)}" target="_blank" rel="noopener noreferrer" aria-label="Ouvrir la page entière du registre">
   <img src="${e(images.manifeste1886)}" width="5528" height="7632" loading="lazy" alt="Wilh., Elisab., Johann, August et Jacob. Le registre donne 33, 24, 6 et 3 ans puis indique un nourrisson."/>
  </a>
  <figcaption>Le bébé s’appelle Jacob. Juste au-dessus de lui, August, trois ans. ${heritageLink('MLD27','Lignes 453 à 457')}, registre d’arrivée à New York, n° 1464, 1886. Archives nationales américaines, M237, bobine 501, vue 832, via Internet Archive.</figcaption>
  <a class="h-ligne-frank" href="${e(S.MLD27.url)}" target="_blank" rel="noopener noreferrer" aria-label="Suivre la ligne 470 en entier">
   <span><img src="${e(images.manifeste1886)}" width="5528" height="7632" loading="lazy" alt="Max Frank, 24 ans. Une croix suit son âge."/></span>
   <span><img src="${e(images.manifeste1886)}" width="5528" height="7632" loading="lazy" alt="Died Nov. 28th, décédé le 28 novembre."/></span>
  </a>
  <figcaption>Tout en bas de la même page, le début et la fin de la ${heritageLink('MLD27','ligne 470')}. Max Frank, boucher, 24 ans. On a rapproché les deux extrémités de la ligne.</figcaption>
  <div class="h-traversee">
   <strong>575 sur 644</strong>
   <span>Près de neuf passagers sur dix en entrepont</span>
   <svg viewBox="0 0 460 140" role="img" aria-label="644 passagers dans l’ordre du manifeste. 37 en première classe, 32 en deuxième et 575 en entrepont, dont les cinq voyageurs repérés. Décès aux lignes 184 et 470.">
    <g fill="none" stroke-width="5.6" stroke-dasharray=".1 9.9" stroke-linecap="round">
     <path stroke="#b1b8ae" d="${rows}"/>
     <path stroke="#254941" d="M235 125h221 M5 135h131"/>
     <path stroke="#ae792e" d="M145 135h311"/>
    </g>
    <path d="M451 31l8 8m0-8l-8 8 M91 101l8 8m0-8l-8 8" stroke="#1b2826" stroke-width="2.1" fill="none"/>
    <g fill="#a63726">${[453,454,455,456,457].map(n=>`<circle cx="${(n-1)%46*10+5}" cy="95" r="4.25"/>`).join('')}</g>
   </svg>
   <ul><li>575 en entrepont</li><li>37 en première</li><li>32 en deuxième</li></ul>
  </div>
  <figcaption>Un point par passager, dans l’ordre de la liste, équipage exclu. En rouge, les cinq voyageurs. Les deux croix signalent les décès compris dans le total. La ${heritageLink('NYB12','première classe commence à la ligne 576')}, la ${heritageLink('NYB6','deuxième à la ligne 613')}. Il ne s’agit pas d’un plan du navire.</figcaption>
 </figure>`;
}
function photoMaykemper(){
 return `<figure class="h-aero h-digital">
  <a href="${e(S.MYA4.url)}" target="_blank" rel="noopener noreferrer" aria-label="Ouvrir la page 19 de Popular Science">
   <img src="${e(images.avionPhoto)}" width="3216" height="5056" loading="lazy" alt="J. H. Maykemper debout près de la grande hélice, puis assis au volant entre les deux ailes repliées à la verticale."/>
  </a>
  <figcaption>À gauche, l’hélice. À droite, le volant et les deux ailes relevées. <cite>Popular Science Monthly</cite>, mars 1926, p. 19. ${heritageLink('MYA4','Voir la page entière')} · Internet Archive, domaine public aux États-Unis.</figcaption>
 </figure>`;
}
function verresGoussiez(id='verre-article'){
 const verre=(x,y,an,nom,teinte)=>`<g transform="translate(${x} ${y})" stroke="${teinte}" stroke-width="1.6" fill="none">
   <ellipse cx="9" cy="189" rx="88" ry="11" fill="${teinte}" opacity=".13"/>
   <path d="M-83 12  -68 177 Q-65 197 0 197 Q65 197 68 177 L83 12Z" fill="url(#${id})"/>
   <path d="M-69 167 Q0 188 69 167 M-68 175 Q0 195 68 175 M-68 182 Q0 202 68 182" opacity=".8"/>
   <path d="M-76 21 -62 172 M-62 24 -51 174 M62 24 51 174 M76 21 62 172 M-70 28 Q0 48 70 28" opacity=".48"/>
   <ellipse cy="12" rx="83" ry="11" fill="#fffaee" fill-opacity=".72"/>
   <ellipse cy="13" rx="78" ry="8" opacity=".65"/>
   <path d="M-44 100 Q-62 69 -26 45 M44 100 Q62 69 26 45 M-45 95l-11 -7m10 -1 -11 -11m10 3 -8 -14m11 5 -4 -15m10 6 1 -12m82 46 11 -7m-10 -1 11 -11m-10 3 8 -14m-11 5 4 -15m-10 6 -1 -12" stroke-linecap="round"/>
   <path d="M-47 117 Q0 110 47 117 L45 147 Q0 154 -45 147Z" fill="#fffdf5" fill-opacity=".64"/>
   <g stroke="none" fill="${teinte}" text-anchor="middle" font-family="Georgia,serif"><text y="91" font-size="34" font-style="italic">${an}</text><text y="140" font-size="23">${nom}</text></g>
 </g>`;
 return `<figure class="h-digital h-verres">
  <a href="${e(S.GOB1.url)}" target="_blank" rel="noopener noreferrer">
   <svg viewBox="0 0 506 255" aria-hidden="true">
   <defs><linearGradient id="${id}"><stop stop-color="#becac9"/><stop offset=".1" stop-color="#fff"/><stop offset=".21" stop-color="#a1b5b4" stop-opacity=".36"/><stop offset=".55" stop-color="#fffffc" stop-opacity=".88"/><stop offset=".84" stop-color="#a1b5b4" stop-opacity=".44"/><stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#a4acb5"/></linearGradient></defs>
   <path d="M25 181H481" stroke="#cec0a3" stroke-width="1"/>
   ${verre(147,19,1784,'Hentz','#315b55')}${verre(352,40,1781,'Goussiez','#713f37')}
   </svg>
   <span>Voir la photographie du lot 38 ${ic('arrow')}</span>
  </a>
  <figcaption>Dessin évocateur. Les inscriptions sont abrégées. La photographie de la vente montre les monogrammes et les noms gravés.</figcaption>
 </figure>`;
}
function habitantsMerlebach(){
 const avant=4746,apres=8447,ecart=apres-avant;
 const nombre=n=>n.toLocaleString('fr-FR');
 const ligne=(annee,n)=>`<div><dt>${annee}</dt><dd><i aria-hidden="true" style="width:${100*n/apres}%"></i></dd><dd>${nombre(n)}</dd></div>`;
 return `<figure class="h-digital h-habitants">
  <figcaption>Merlebach · Habitants de la commune avant la fusion avec Freyming</figcaption>
  <dl>${ligne(1921,avant)}${ligne(1931,apres)}</dl>
  <p>De 1921 à 1931, Merlebach gagne <strong>${nombre(ecart)} habitants</strong>, soit ${Math.round(100*ecart/avant)}&nbsp;% de plus qu’en 1921. Willy a sept ans au début de la décennie, dix-sept à la fin, l’année de son diplôme.</p>
  <details class="h-proof"><summary>Pourquoi ces deux années&nbsp;?</summary>
  <p>La ${heritageLink('MBH21','quatrième colonne du journal de 1937')} et le ${heritageLink('MBH22','tableau démographique de Merlebach')} concordent pour 1921 et 1931. Ils diffèrent de 19 habitants pour 1926 et de 21 pour 1936. Le pourcentage arrondi rapporte la hausse aux ${nombre(avant)} habitants de départ.</p></details>
 </figure>`;
}
function heritagePage(){
 const unions=heritageWeddings(P);
 const viaJosephine=unions.filter(({father,mother})=>trunzlerLine.has(father)&&trunzlerLine.has(mother)).length;
 const counts=period=>heritageSeries(unions,period,'weekday').bars.map(b=>b.items.length);
 const old=counts(17),middle=counts(18),all=counts(0);
 const total=a=>a.reduce((x,y)=>x+y,0);
 return `<article class="heritage" aria-labelledby="h-title">
 <section class="h-front">
 <div class="h-deck">
 <h1 id="h-title">La médaille de papier de Willy Pieper</h1>
 <p>En 1931, un apprenti ferblantier de Merlebach remporte le bronze. Quatre jours après le palmarès, le journal prévient qu’aucune médaille ne sera distribuée.</p>
 <div class="h-tools"><button class="btn" data-tour>Lire l’histoire ${ic('down')}</button><button data-heritage-copy>Partager</button><button data-act="print">Imprimer</button><span role="status" id="h-status"></span></div>
 <div role="navigation" class="h-picks h-digital" aria-label="Soixante-dix histoires à découvrir">
 <a href="#heritage-meres"><span>1936</span>Où est Rose ? · 86 naissances à Merlebach ${ic('arrow')}</a>
 <a href="#heritage-sagefemme"><span>1753</span>La sage-femme dont le nom manque · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-aboutbour"><span>1974</span>Les deux noms de René · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-eugenie"><span>1767</span>Le parrain, la marraine et les mariés · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-deuxmardis"><span>1923</span>Les deux mardis d’Élise et de Laurent · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-catherine"><span>1940</span>Comment retrouver les prénoms de quatre sœurs ? · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-breyer1947"><span>1947</span>La médaille du garde de Merlebach · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-elise"><span>1948</span>Les deux Élise de L’Hôpital · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-frances"><span>1914</span>Le petit garçon du 12 Silver Street · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-suzanne"><span>1934</span>La médaillée que le journal appelle Pierre · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-mairie"><span>1932</span>Un Pieper sur le chantier de la mairie ${ic('arrow')}</a>
 <a href="#heritage-leintrey"><span>1872</span>Les six enfants d’Adélaïde · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-panoyaux"><span>1915</span>La femme qui signait Émilie · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-dentellemoncourt"><span>1914</span>Les cartes que Marie Eugénie a gardées · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-toul"><span>1904</span>Le chauffeur né un 29 février · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-lampes"><span>1925</span>Les lampes de Reumaux en images · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-weyer"><span>1695</span>Les prénoms d’Anna Maria et de Brigitte · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-bouquenom"><span>1674</span>Un Tyrolien et deux marques · piste côté Yvette ${ic('arrow')}</a>

 <a href="#heritage-fontaine"><span>1880</span>Sept enfants, puis un mot pour le grand-père · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-elisabeth"><span>1874</span>Trois mariages en 272 jours · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-hiver"><span>1814</span>Dix heures entre deux familles · Willy, Yvette et Lucien ${ic('arrow')}</a>
 <a href="#heritage-coldharbor"><span>1864</span>La lettre M sur la tombe de Martin · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-rombas"><span>1906</span>Les signatures de Rombas · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-togus"><span>1886</span>La date gravée à Togus · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-maykemper"><span>1926</span>La voiture qui repliait ses ailes · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-merker"><span>1951</span>Les deux noms de Maria · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-barriere"><span>1886</span>Qui gardait la barrière&nbsp;? · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-victoire"><span>1849</span>Elle signe Victoire · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-donnelay"><span>2022</span>Les deux centenaires de Donnelay · piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-westernland"><span>1886</span>Les deux vagues du Westernland · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-gobelets"><span>1784</span>Deux verres gravés, un mariage entre les deux · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-relais"><span>1927</span>Deux sœurs, deux noces, une adresse · côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-prince"><span>1967</span>Bill et son chien parachutiste · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-cravates"><span>1920</span>Qui repassait les cravates à Malden ? · piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-cecile"><span>1907</span>Un grand-père à la noce de Cécile · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-provins"><span>1918</span>Georges et les cinq noms de Provins · piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-adele"><span>1876</span>La peintre et le neveu qui a enroulé les éléments · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-hector1918"><span>1918</span>Au n° 723, une Croix de guerre · piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-neumann"><span>1836</span>Un futur saint à côté de Martin&nbsp;? Une piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-serafine"><span>1950</span>Les trois anniversaires, sur la piste de Rose ${ic('arrow')}</a>
 <a href="#heritage-beauraing"><span>1932</span>Était-ce notre Jules à la table des Degeimbre ? ${ic('arrow')}</a>
 <a href="#heritage-mesnil"><span>1891</span>Héloïse et le témoin de la ligne 100 ${ic('arrow')}</a>
 <a href="#heritage-hatice"><span>XVIIIᵉ</span>Les quatre-vingts diamants de Hatice, une piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-dries"><span>1906</span>Le futur peintre de la ligne 917, une piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-dentelle"><span>1886</span>Les trois dentellières, une piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-paula"><span>1925</span>Les quatre prénoms de la mariée, une piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-bernard"><span>1889</span>Deux Marguerite, une signature, une piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-freres"><span>1947</span>Trois frères, trois Médailles militaires, une piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-janet"><span>1931</span>Les six invaincues de Malden, une piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-tramway"><span>1950</span>Le grand-père de l’étage au-dessus, une piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-roue"><span>1906</span>Le moulin, la grande roue et les poupées, une piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-avre"><span>1884</span>Les horlogers de Marie et le prénom de sa sœur, une piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-maria"><span>1901</span>« Lisez Mothern », deux mots pour retrouver le mariage de Maria ${ic('arrow')}</a>
 <a href="#heritage-celina"><span>1898</span>Les signatures de Célina et de sa mère, une piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-mercy"><span>1936</span>La médaille de Marie sous le prénom de Louis, une piste côté Liliane ${ic('arrow')}</a>
 <a href="#heritage-wussler"><span>1815</span>Les deux pères sont témoins, une piste côté Rose ${ic('arrow')}</a>
 <a href="#heritage-noel"><span>1926</span>Combien pèse Noël chez les Pieper&nbsp;? Une piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-bisping"><span>1740</span>Trois Christophe et une signature sur une piste de Liliane ${ic('arrow')}</a>
 <a href="#heritage-hebams"><span>1858</span>La sage-femme qui relierait Lucien et Yvette ${ic('arrow')}</a>
 <a href="#heritage-marcus"><span>1668</span>Deux dates cachées dans un titre, une piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-valentin"><span>1759</span>Les cent ducats du peintre de Saint-Avold ${ic('arrow')}</a>
 <a href="#heritage-rosa"><span>1796</span>Sœur Rosa et l’abbaye épargnée ${ic('arrow')}</a>
 <a href="#heritage-coffre"><span>1798</span>Le coffre et le jeu du rideau, une piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-soeurs"><span>1887</span>Deux sœurs épousent deux frères, une piste côté Yvette ${ic('arrow')}</a>
 <a href="#heritage-bremen"><span>1936</span>Quel Ludwig Pieper part pour New York&nbsp;? Une piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-lea"><span>1936</span>La tante et la nièce, 193 jours d’écart. Une piste côté Liliane ${ic('arrow')}</a>

 <a href="#heritage-comptoir"><span>1939</span>Le premier salaire d’une vendeuse à Sarrelouis, une piste côté Willy ${ic('arrow')}</a>
 <a href="#heritage-august"><span>1944</span>Les 90 000 bouchons d’August, une piste côté Lucien ${ic('arrow')}</a>
 <a href="#heritage-lucien"><span>1962</span>Lucien remonte. Ses camarades refusent de descendre ${ic('arrow')}</a>
 <a href="#heritage-trevisse"><span>1982</span>Le pinceau noir de Trévisse ${ic('arrow')}</a>
 </div>
 </div>
 <figure class="h-shop">
 <div class="h-frame">${img('devanture','Sous deux stores, Willy pose les mains sur les hanches devant la vaisselle exposée sur le trottoir.','fetchpriority="high"')}</div>
 <figcaption>Willy et sa sœur Maria devant la boutique de Merlebach, année inconnue. <button class="h-link" data-photo="11">Voir le tirage</button></figcaption>
 </figure>
 <div class="h-steps">${heritageStops.map(([,,,text],i)=>`<div data-stop="${i}">${text}</div>`).join('')}</div>
 </section>

 <div class="h-body">
 <div class="h-rail" role="navigation" aria-label="Les sept chapitres"><ol>${heritageChapters.map(([year,title],i)=>`<li><button data-chapter="${i}"><b>${year}</b><span>${title}</span></button></li>`).join('')}</ol></div>
 <div class="h-text">
 <section class="h-leaf" id="chapitre-0">
 ${heritageHead(0)}
 <p>À dix-sept ans, Willy apparaît dans le journal sous le prénom de Guillaume. Pour trouver son nom, il faut passer les électriciens et s’arrêter juste avant le forgeron. À la ligne des apprentis ferblantiers, il y a trois garçons. Louis Vervin, de Freyming, obtient l’or. Les deux autres viennent de Merlebach, s’appellent tous les deux Guillaume et remportent tous les deux le bronze. L’un s’appelle Seidel. L’autre, Pieper.</p>
 <p>Qu’avait-il fabriqué&nbsp;? Une boîte, une gouttière, un arrosoir&nbsp;? Le palmarès ne le dit pas. On en sait curieusement plus sur ce qui a disparu de la salle.</p>
 <p>Pour l’exposition, chez Kraemer, les journaux annoncent plus de sept cents objets. On pourra même y voir le mobilier d’un logement entier de cinq pièces. Dans la nuit du 17 au 18 août, des cambrioleurs brisent une fenêtre du cinéma Kraemer. Ils forcent le tiroir-caisse, n’y trouvent pas d’argent et repartent avec les billes et la montre du billard. ${heritagePassage('cinemakraemer','La brève du 20 août')} ne signale la disparition d’aucun des travaux exposés.</p>
 <p>Le ${heritageLink('PPM1','11 septembre')}, le <i>Metzer freies Journal</i> publie enfin les résultats. Sa dernière phrase promet aussi un diplôme aux lauréats. Et puis, quatre jours plus tard, tout en haut de la dernière colonne, arrive cette petite phrase.</p>
 <blockquote lang="de">«&nbsp;… doch Medaillen kommen keine zur Verteilung.&nbsp;»<span lang="fr">«&nbsp;… mais aucune médaille ne sera distribuée.&nbsp;»</span><cite>${heritageLink('PPM18','Metzer freies Journal · 15 septembre 1931, page 5')}</cite></blockquote>
 <p>Sur chaque diplôme, on inscrira le nom du métal. À l’hôtel Union, les artisans ont déjà décidé d’en commander environ cent cinquante. Pour vérifier les comptes de l’exposition, ils ont choisi un pâtissier et un photographe.</p>
 <h3 class="h-digital" id="heritage-suzanne" tabindex="-1">La médaillée que le journal appelle Pierre</h3>
 <p class="h-digital">Trois ans après le bronze de papier de Willy, à Merlebach, on retrouve une autre médaille du côté d’Yvette. Elle revient à une femme qui pourrait être la tante par alliance de Marie Kupper, la mère d’Yvette. Le journal l’appelle <strong>«&nbsp;Kupper Pierre&nbsp;»</strong>.</p>
 <p class="h-digital">Dimanche 27 mai 1934, onze heures et demie. Dans la salle des séances de la mairie, l’Harmonie de la Ligue française joue l’ouverture. Des écoliers récitent des poèmes et chantent. Le maire Colson prend la parole. Le palmarès compte quatre mères. Une médaille d’argent, trois de bronze. Voici la dernière ligne.</p>
 ${feteSuzanne()}
 <p class="h-digital">Pierre, c’est le mari. Pour trouver le prénom de la médaillée, il faut revenir au ${heritageLink('KUX27','Messin du 3 mai')}. Après le nom d’Hector, écrit cette fois avec un <i>k</i> en plus, on lit enfin <strong>Suzanne</strong>. La ${heritageLink('KUX80','liste du 3 juin')} reprend la même distinction. ${heritagePassage('deuxpierrekupper','Lequel des deux Pierre avait-elle épousé&nbsp;?')} Le frère cadet de Nicolas, grand-père d’Yvette, si le rapprochement avec le Pierre né en 1875 est juste.</p>
 <p class="h-digital">La cérémonie se termine par <i>La Marseillaise</i>. Pour la suite, le programme du dimanche annonce un concert devant la mairie. On ignore si Suzanne a pu assister à la fête. Quant aux six enfants, les relevés d’état civil permettent de proposer ${heritagePassage('sixhector','six prénoms, d’Amélie à Étienne')}.</p>
 <h3 class="h-digital" id="heritage-mairie" tabindex="-1">À la mairie, un Pieper entre Dome et Ehl</h3>
 <p class="h-digital">Le 18 avril 1932, à dix heures, on ouvre ${heritagePassage('offremairie','les plis du bureau n° 4')}. Merlebach va transformer l’ancien presbytère en mairie. Pour la ferblanterie, quatre entreprises ont proposé un prix. Tout au bas de la ${heritageLink('PPM2','liste publiée trois jours plus tard')}, une offre de <strong>1&nbsp;197,50 francs</strong>. C’est la moins chère. On lit «&nbsp;Pieper, Merlebach&nbsp;».</p>
 <p class="h-digital">Qui a eu le travail&nbsp;? La réponse tient en trois mots, dans la ${heritageLink('PPM40','cinquième colonne du 2 septembre')}, entre l’installation confiée à Dome et le chauffage à vapeur d’Ehl.</p>
 ${chantierMerlebach()}
 <p class="h-digital">Le petit mot allemand <i lang="de">hier</i> veut dire «&nbsp;ici&nbsp;». C’est donc bien un Pieper de Merlebach. <strong>Était-ce Willy&nbsp;?</strong> L’apprenti du concours a dix-huit ans. À la fin de l’année suivante, un ferblantier de la rue de Forbach signe ${heritagePassage('voeuxwilly','«&nbsp;Pieper W.&nbsp;»')}. Pour en avoir le cœur net, il faudrait retrouver la signature sur l’offre originale.</p>
 <p class="h-digital">Le journal annonce l’inauguration pour le 11 septembre, un an jour pour jour après la publication du palmarès de Willy. Le 13, ${heritageLink('PPM41','la photo de Gangloff')} montre deux portes et, entre les deux étages, les mots «&nbsp;Mairie Merlebach&nbsp;». Derrière la façade, la ville a prévu douze bureaux, un logement pour le concierge et une salle des séances de 65&nbsp;m².</p>
 <p>En février 1939, l’apprenti du palmarès siège à son tour au comité des artisans. ${heritageLink('PPM25','Le Messin')} donne son prénom en toutes lettres. En juillet, un Pieper figure parmi cinq délégués désignés pour rencontrer une commission parlementaire. Ripp le peintre et Dolisy l’électricien, les deux dirigeants de février, précèdent son nom. ${heritagePassage('assesseur','C’est très probablement Willy.')} On ignore s’il a fait le voyage à Forbach.</p>
 ${habitantsMerlebach()}
 <p class="h-digital">Willy avait de qui tenir. Trente ans avant son prix, son père Auguste était déjà ${heritageLink('PSG5','compagnon ferblantier')}. Et les deux grands-pères de Willy&nbsp;? Sur ${heritageLink('PSG1','une même page du mariage de ses parents')}, lisez le métier de Wilhelm Pieper, forgeron, puis celui de Peter Müller, cloutier. La même page nomme aussi la veuve de Wilhelm, Maria née Müller. Est-ce elle qui vendait ${heritagePassage('annamariamuller','des confiseries à Sarrelouis')} en 1905&nbsp;?</p>
 <p class="h-digital">Suzanne Michel, l’arrière-grand-mère de Willy du côté des Pieper, était couturière à Sarrelouis. Son père Antoine était cordonnier. Et Christian, le père présumé de son mari Joachim Pieper&nbsp;? Les généalogistes en font un autre cordonnier, à Lenzen sur l’Elbe. On espérait le reconnaître à son métier. Puis on a ouvert un livre de 1804 et lu, au milieu d’une longue liste, ${heritagePassage('christianpieper','«&nbsp;45 Schuster&nbsp;»')}. Quarante-cinq cordonniers pour 2&#8239;095 habitants.</p>
 ${heritageProof('La couturière et les cordonniers de Lenzen','SAL1 P1 P2 PLZ1 PLZ2 PLZ15 PLZ13 PLZ14 LENB10A')}
 ${heritageProof('Le palmarès, le rectificatif et les artisans','PP1 PPM20 PPM21 PPM22 PPM23 PPM24 PPM19 PPM1 PPM18 PPM32 PPM33 PPM2 PPM40 PPM41 PPM30 PPM31 PPM7 PPM25 PPM26 PPM27 PPM28')}
 <h3 class="h-digital" id="heritage-sagefemme" tabindex="-1">La sage-femme dont le nom manque</h3>
 <p class="h-digital">Sur une piste encore incertaine du côté d’Yvette, ouvrez ${heritageLink('VKS1','le registre de Veckersviller')}. Allez tout en bas, sous les lignes en latin. Cinq marques entourées se suivent. Une sixième se glisse sous la première. Quatre sont celles de femmes.</p>
 <p class="h-digital">Le 3 mai 1753, Christine Gall met au monde Jean Jacques Schirman. Deux femmes, Barbara Gall et Suzanne Muller, assistent au baptême. Celle qui baptise le nouveau-né, c’est <strong>la sage-femme</strong>. À côté du prénom de Jean Jacques, le curé écrit <i lang="la">in necessitate</i>. Il y avait urgence.</p>
 <figure class="h-digital h-veckersviller">
  <div class="h-veckersviller-entete"><span>Veckersviller</span><span>3 et 4 mai 1753</span></div>
  <ol aria-label="Les six marques dans l’ordre du registre">
   <li><b>Le père</b>Étienne<br>Schirman</li>
   <li><b>Le parrain</b>Jacques<br>Schirman</li>
   <li class="h-marque-f"><b>La marraine</b>Catherine<br>Kirchner</li>
   <li class="h-marque-f h-marque-cle"><b>La sage-femme</b>Nom<br>absent</li>
   <li class="h-marque-f"><b>La témoin</b>Barbara<br>Gall</li>
   <li class="h-marque-f"><b>La témoin</b>Suzanne<br>Muller</li>
  </ol>
  <figcaption>Schéma de lecture · ${heritageLink('VKS1','Voir les six marques sur l’acte')}<br>Archives de la Moselle, 9 NUM /706ED/GG1, vue 127. Extrait publié par Wm. L. Gann.</figcaption>
 </figure>
 <p class="h-digital">Le lendemain, le parrain et la marraine sont à l’église pour la suite des cérémonies. Au bas de l’acte, le curé a pris soin d’indiquer à qui appartient chaque marque. Sous la quatrième, on peut lire que c’est celle de la femme qui a baptisé l’enfant. <strong>Des six personnes, elle seule reste sans nom.</strong> On ne sait pas encore ce qu’est devenu ${heritagePassage('sagefemme','Jean Jacques')}.</p>
 <p class="h-digital">Pour sa sœur ${heritagePassage('demiheure','Catherine')}, on connaît même le temps écoulé entre la naissance et le baptême. Neuf heures et demie. Et pour ${heritagePassage('christinawalter','Anne Marie')}, le nom de la marraine réserve une surprise. On le retrouve vingt-deux ans plus tard, au mariage de la filleule, à la place de la mère du marié. Était-ce la même femme&nbsp;?</p>
 <p class="h-digital">En tout, <strong>neuf baptêmes</strong> retrouvés entre 1733 et 1756 donnent les mêmes parents, Étienne Schirman et Christine Gall. Cinq filles et quatre garçons. Il y a pourtant ${heritagePassage('dixschirman','au moins dix enfants')}. Le dernier indice est un ${heritageLink('VKS14','mariage de 1763')}. Nicolas, le frère qui manquait, y signe son nom. Son père ${heritageLink('VKS15','fait une croix')}.</p>
 ${heritageProof('Les neuf baptêmes, le mariage de Nicolas et les signatures de 1765','VKS1 VKS2 VKS4 VKS5 VKS7 VKS8 VKS9 VKS10 VKS12 VKS13 VKS14 VKS15 VKS18 VKS19')}
 <h3 class="h-digital" id="heritage-weyer" tabindex="-1">Le prénom écrit deux fois</h3>
 <p class="h-digital">Le 8 décembre 1695, à Weyer, le prêtre écrit deux fois «&nbsp;Anna Maria&nbsp;». La première, ${heritageLink('WYP21','tout en haut de l’acte')}, c’est la petite fille qu’il vient de baptiser. La seconde, trois lignes plus bas, c’est sa marraine, Anna Maria Untereiner. Neuf ans plus tôt, une femme du même nom avait déjà tenu un petit garçon de cette maison sur les fonts.</p>
 <p class="h-digital">On était venu chercher ici le prénom de George Schirman, un ancêtre probable d’Yvette. Regardez ce que le curé a laissé aux enfants de Frédéric et d’Élisabeth de Veckersviller.</p>
 ${baptemesWeyer()}
 <p class="h-digital">Les deux filles, Anna Maria et Brigitte, ont gardé leur prénom. Pour chacun des quatre garçons, on lit simplement «&nbsp;filius&nbsp;», un fils. C’est même ${heritageLink('WYP20','la date du quatrième baptême')} qu’on avait donnée à George dans notre arbre. ${heritagePassage('filsdeweyer','Un autre Jean pourrait la revendiquer.')} Le registre ne permet pas de trancher.</p>
 <p class="h-digital">Brigitte nous laisse tout de même un indice. Le 9 juillet 1697, sa marraine s’appelle ${heritageLink('WYP22','Marguerite Pfeiffer')}. Elle est célibataire. Quatorze ans plus tard, George épouse ${heritageLink('WYP14','une veuve de ce nom')}. Et si sa future femme avait déjà tenu sa petite sœur dans ses bras&nbsp;? ${heritagePassage('deuxmarraines','Suivre Marguerite d’une noce à l’autre.')}</p>
 <p class="h-digital">Entre-temps, ${heritagePassage('deuxnocesfrederic','Élisabeth est morte et Frédéric s’est remarié')}. Sa seconde épouse, Bastienne, vient d’avoir une fille. À quelques jours des noces de George, le prêtre ouvre son registre pour ${heritageLink('WYP27','le baptême du 12 avril 1711')}. Encore une fois, la petite et la marraine s’appellent toutes les deux Anne Marie.</p>
 <p class="h-digital">L’année suivante, ${heritagePassage('marrainepifer','encore deux Anne Marguerite')}. De quoi donner envie de regarder les autres enfants de Bastienne, un par un.</p>
 ${prenomsSchirmann()}
 <p class="h-digital">Regardez la ligne de 1716. Cette fois, la filleule et sa marraine ont seulement leur second prénom en commun. Le 19 mars, Anne Barbe Gall laisse sa marque sous le baptême de ${heritageLink('WYP38','Marie Barbe')}. Près de vingt-cinq ans plus tard, ${heritageLink('WYP44','au bas du mariage')}, cherchez la marque de Marie Barbe elle-même. La croix à gauche est celle de Jean, son mari. Dans l’ovale suivant, ${heritagePassage('mariebarbe','sa main a dessiné une petite boucle')}.</p>
 <h3 class="h-digital" id="heritage-bouquenom" tabindex="-1">Le Tyrol en un mot, Mathias en trois traits</h3>
 <p class="h-digital">Sur une piste encore incertaine du côté d’Yvette Breyer, on cherchait un homme appelé Veit Bircker. Le 20 mai 1674, à Bouquenom, Marie Friedrich de Siewiller épouse un homme dont le nom se lit <strong>Vitus Bürger</strong>. Repérez son prénom à droite, puis revenez vers la gauche à la ligne suivante. Le curé a écrit <em lang="la">tyrolensis</em>. Le marié vient du Tyrol.</p>
 <figure class="h-digital h-bouquenom">
  <a href="${e(S.SBK4.url)}" target="_blank" rel="noopener noreferrer">${img('vitus1674','Le 20 mai 1674, Vitus Bürger est dit tyrolensis. Viennent ensuite le nom de la juridiction, difficile à lire, puis celui de Maria Friedrich.','width="1010" height="329" loading="lazy"')}</a>
  <figcaption>${heritageLink('SBK4','Mariage du 20 mai 1674 à Bouquenom')}, détail. Archives d’Alsace, site de Strasbourg, 3 E 434 /2/1, vue 88 sur 147. Consulté le 31 décembre 2026. ${heritageLink('SBK5','Licence Ouverte')}.</figcaption>
 </figure>
 <p class="h-digital">Un peu plus loin, le curé passe du latin à l’allemand. On croit lire <em lang="de">Gericht Landeck</em>, la juridiction de Landeck. Or le village de See, où l’on cherchait Veit, dépendait alors de ${heritageLink('SBK7','Laudeck')}. Relisez les deux noms. Un <em>n</em> ou un <em>u</em>, et ${heritagePassage('bouquenom','on change de juridiction')}.</p>
 <p class="h-digital">Il faudra encore <strong>96 ans</strong>, jusqu’en 1770, pour que la justice de See passe à ${heritageLink('SBK6','Landeck')}. Le prêtre ne nomme aucun village pour Vitus. Pour savoir si Marie et lui sont les parents d’${heritagePassage('merehenri','Henri Bircker')}, on cherche le baptême d’Henri, vers 1678.</p>
 <p class="h-digital">À Siewiller, on retrouve Henri au ${heritageLink('BIR62','mariage de son fils Jean Jacques en 1729')}. Au bas de la page, sur six personnes en plus du curé, deux écrivent leur nom. Les quatre autres laissent une marque. Celle d’Henri fait une boucle. Tout à droite, près du nom de Mathias Bircker, un témoin, on voit deux traits debout et un troisième en travers.</p>
 <figure class="h-digital h-marques">
  <div><a href="${e(S.BIR62.url)}" target="_blank" rel="noopener noreferrer"><span>1729</span><svg viewBox="0 0 124 86" role="img" aria-label="Deux traits verticaux inégaux traversés par un trait presque horizontal"><path d="M46 9 Q45 44 46 78 M74 18 Q75 43 78 63 M12 35 Q51 38 93 37 Q101 37 105 42"/></svg>Le témoin</a>
  <a href="${e(S.BIR73.url)}" target="_blank" rel="noopener noreferrer"><span>1748</span><svg viewBox="0 0 124 86" role="img" aria-label="Deux traits verticaux inégaux, le dernier plus court, traversés par un trait incliné"><path d="M48 7 Q48 48 47 79 M73 22 L77 74 M13 30 Q18 34 36 33 Q69 34 108 41"/></svg>Le père de la mariée</a></div>
  <figcaption>Schémas d’après les deux actes de Siewiller. Chaque dessin mène à sa page du registre. ${heritagePassage('marquesbircker','Comparer les deux marques')}.</figcaption>
 </figure>
 <p class="h-digital">Dix-neuf ans plus tard, le même dessin apparaît aux ${heritageLink('BIR73','noces de Marie Marguerite Bircker')}, à droite de ses trois grandes lettres, <strong>M M B</strong>. C’est la marque de son père. Lui aussi s’appelle Mathias. Est-ce la même main&nbsp;? Un ${heritagePassage('jeanmathias','troisième acte')}, entre les deux, empêche de conclure trop vite.</p>
 <p class="h-digital">Le 29 janvier 1748, vingt-deux jours avant les noces, Marie Marguerite et Jean Bleichner ont obtenu une ${heritageLink('BIR74','dispense de parenté')}. En remontant ${heritagePassage('dispensebircker','quatre générations de chaque côté')}, leurs deux arbres se rejoignent. Le nom de l’ancêtre commun manque sur cette page.</p>
 <h3 class="h-digital" id="heritage-hiver" tabindex="-1">Dix heures entre deux familles</h3>
 <p class="h-digital">Chez les ancêtres possibles de Lucien, deux parents meurent à dix heures d’intervalle. Pour comprendre ce qui les relie, il faut avancer de neuf ans dans les registres.</p>
 <p class="h-digital">Le 5 février 1814, à onze heures du soir, ${heritageLink('SC32','Élisabeth Schmitt')} meurt. Sa fille Louise Walter a vingt-huit ans. Elle a déjà perdu ${heritageLink('SC31','son père Jean Adam')} le 30 juin précédent.</p>
 <p class="h-digital">Le lendemain matin, le 6 février à neuf heures, ${heritageLink('SC22','Guillaume Arnu')} meurt à Folkling. Son fils a douze ans. Les deux amis qui déclarent le décès sont déjà venus un mois plus tôt pour ${heritageLink('SC20','Anne Barbier')}, la mère du garçon.</p>
 <p class="h-digital">En dix heures, Louise et le garçon de Folkling ont chacun perdu le seul parent qui leur restait. Neuf ans plus tard, le 2 septembre 1823, on les retrouve ${heritageLink('SC12','sur la même page du registre de Forbach')}. Le garçon a vingt-deux ans. L’acte le nomme Guillaume Arnould. ${heritageLink('SC13','Il épouse Louise Walter')}, trente-huit ans, veuve d’Antoine Zimmer. On ignore quand ils se sont rencontrés. Et nous n’avons trouvé aucun lien entre cette famille Walter et celle de Rose.</p>
 <p class="h-digital">Du côté d’Yvette, un troisième acte nous ramène à cette même soirée. Le 5 février, vers dix heures du soir, une heure à peine avant la mère de Louise, ${heritageLink('WR5','Balthasar Wirig')} meurt au moulin de Seingbouse. C’était le ${heritageLink('WR3','neuvième anniversaire de son mariage')} avec Suzanne Bonhomme.</p>
 ${hiver1813()}
 <p class="h-digital">Les actes de décès nous donnent quatre dates. Pour les trois de Sarrelouis, il faut encore vérifier les registres. Du côté de Willy, les arbres donnent le 21 décembre pour la mort de la mère de Suzanne Michel, le 30 pour son grand-père et le 31 pour son père. À treize ans, ${heritagePassage('decembre1813','elle aurait perdu les trois en dix jours.')}</p>
 <p class="h-digital">Que se passait-il dans sa ville&nbsp;? Une ${heritageLink('HVR1','chronique locale')} rapporte que, le 29 novembre 1813, le maire signalait déjà l’arrivée de quatre bateaux de malades venus de Trèves. Les salles de l’hôpital étaient pleines. La caserne aussi.</p>
 <figure class="h-digital h-neige"><a href="${e(S.HVR2.url)}" target="_blank" rel="noopener noreferrer">${img('wochenblatt1813','Extrait allemand sur les habitants de Sarrelouis occupés à soigner les malades et les blessés en 1813.','width="784" height="327" loading="lazy"')}</a>
 <figcaption>Un récit publié en 1901 décrit les habitants occupés à soigner les blessés et les malades. ${heritageLink('HVR2','Evangelisches Wochenblatt, 28 juillet 1901, p. 220')}. SULB, domaine public, détail de la colonne de droite.</figcaption></figure>
 <p class="h-digital">L’${heritageLink('HVR3','inventaire de la garnison')} décrit un registre de soldats admis à l’hospice civil. La chronique évoque une épidémie. Rien ne permet de lui attribuer les trois décès chez les Michel. Ce que nous pouvons compter dépend aussi des actes retrouvés et des branches explorées. Ces dates ne permettent pas de mesurer la mortalité dans ces villages.</p>
 <p class="h-digital"><strong>Quatre femmes en 93 jours.</strong> Marie Louise Röder, une parente possible d’Yvette, aurait perdu deux tantes en décembre, puis sa mère le 25 janvier. Cinquante jours plus tard, le 16 mars 1814, c’est sa petite sœur Maria Catharina qui meurt. Elle aurait eu dix-neuf ans le mois suivant. ${heritagePassage('fillesklas','Ces quatre femmes')} ne figurent pas dans le graphique, qui compte les décès dans l’ascendance directe.</p>
 <figure class="h-digital h-geis"><a href="${e(S.KGE9.url)}" target="_blank" rel="noopener noreferrer">${img('geislautern1810','Sur la carte de 1810, les maisons de Geislautern en rouge suivent le coude de la rivière.','width="387" height="258" loading="lazy"')}</a>
 <figcaption>Geislautern, trois ans avant cet hiver. En haut à gauche, on lit « Ban de Werden ». ${heritageLink('KGE9','Saarkohlen-Atlas, 1810')}, carte reproduite par Delf Slotta, p. 8.</figcaption></figure>
 <p class="h-digital">Cet hiver-là, des habitants des environs viennent chercher à l’école des mines de quoi faire des fumigations. Le typhus sévit autour du village. Or ${heritageLink('KGE13','de Bonnard, qui raconte la scène en 1835,')} assure que Geislautern a été épargné. Pourquoi ces quatre décès si rapprochés&nbsp;? ${heritagePassage('ecoledesmines','Les documents ne le disent pas.')}</p>
 <p class="h-digital">Du moulin de Seingbouse, une autre piste mène jusqu’à Fouligny. Chez les descendants présumés de Marguerite Wirig, deux filles seraient nées le même jour. Vingt-cinq ans plus tard, la même histoire semble se répéter chez leur frère. ${heritagePassage('deuxfoisjumeaux','Deux fois des jumeaux ?')}</p>
 <div class="h-digital">${heritageProof('Les actes et les récits de Sarrelouis et de Geislautern','KGE1 KGE2 KGE3 KGE7 KGE13 KGE8 KGE9 SC20 SC21 SC22 SC32 SC12 SC13 WR6 WR5 WR3 WR4 P1 P2 SAL21 SAL1 HVR1 HVR2 HVR3 HVR4 HVR5')}</div>
 <h3 class="h-digital" id="heritage-rombas" tabindex="-1">Elle écrit les deux noms</h3>
 <p class="h-digital">À Rombas, le 31 juillet 1906, Maria signe juste sous le nom de son mari. Elle est la petite-fille de Gertrude Pieper, peut-être la sœur de Guillaume, notre ancêtre du côté de Willy.</p>
 <p class="h-digital">Au premier feuillet, le greffier qu’elle épouse s’appelle <i>Stanislaus Luzian Kieffer</i>. En bas du second, il a signé <i>Lucien Kieffer</i>. Sur la ligne au-dessous, Maria écrit ${heritageLink('RMK2','<strong>Kieffer Michel</strong>')}. Suivent les signatures d’un ouvrier des forges et d’un instituteur. Franz et Edmund, eux aussi, ont choisi leur prénom français. François et Edmond.</p>
 <p class="h-digital">En janvier 1919, une main a barré trente-neuf mots allemands sur un formulaire de la mairie. Dans les blancs, on a écrit en français que Félix Michel, le père de Maria, est mort la veille à sept heures du soir. Le secrétaire du tribunal venu déclarer le décès signe ${heritageLink('RMK3','<i>L. Kieffer</i>')}. Tout porte à croire que c’est Lucien.</p>
 <p class="h-digital">Leurs noms sont à nouveau côte à côte dans le ${heritageLink('ROS65','<i>Journal officiel</i> du 11 janvier 1995')}. Pour retrouver Maria, il faut lire «&nbsp;Marie&nbsp;». Sa ligne s’achève à Ravensbrück, le 23 janvier 1945. La ligne suivante, celle de Stanislas Lucien, s’achève à Dachau, le 13 février. <strong>Trois semaines, jour pour jour.</strong></p>
 <p class="h-digital">L’arrêté leur reconnaît à tous deux la mention «&nbsp;Mort en déportation&nbsp;». Il ne dit pas quand ils se sont vus pour la dernière fois. De toutes ces lignes, celle où Maria a écrit elle-même ses deux noms est celle à laquelle on revient.</p>
 <p class="h-digital">Et ce lien avec nous&nbsp;? Dans ${heritageLink('RAX1','le registre de Rosselange')}, la mère de Gertrude s’appelle <strong>Nanette Michel</strong>. C’est le surnom qu’on prête à Suzanne, la mère de Guillaume. ${heritagePassage('nanettemichel','Un an d’écart sur l’âge de Gertrude')} nous oblige à chercher sa naissance sur deux années.</p>
 <p class="h-digital">${heritagePassage('signaturesrombas','Les quatre signatures')} · ${heritagePassage('motsrayes','Les quatre prénoms de sa mère')} · ${heritagePassage('dixmichel','Les deux petits garçons aux prénoms inversés')}</p>
 ${heritageProof('Les deux actes de Rombas, la table de 1882, les dossiers de Caen et l’arrêté','RMK1 RMK2 RMK3 RMK4 ROS63 ROS64 ROS65 ROS73 SAL28 PLG4 RAX1 PLM3 PLM5')}
 <h3 class="h-digital" id="heritage-gobelets" tabindex="-1">Elle a son verre aussi</h3>
 <p class="h-digital">Une piste encore incertaine du côté de Willy nous mène à Drouot, à Paris. Le 1<sup>er</sup> juin 2012, deux petits gobelets passent en vente ensemble. Huit centimètres et sept millimètres de haut. Quelques éclats. Sur la photo, celui de gauche est un peu en retrait. C’est lui qui va nous donner la clé.</p>
 ${verresGoussiez()}
 <p class="h-digital">À droite, on a gravé le nom de <strong>M. Goussiez</strong>, son poste de quartier-maître au régiment de la Reine et une date, 1781. Pas de prénom. À gauche, trois ans plus tard, une femme a droit à ses deux prénoms et à son nom de naissance, <strong>Marie Anne Hentz</strong>. L’inscription précise qu’elle est l’épouse de Goussiez, officier du même régiment.</p>
 <p class="h-digital">Glissons entre les deux verres une troisième date. D’après le relevé du registre, le ${heritageLink('GOU1','27 août 1783 à Thionville')}, Pierre Marie Goussiez épouse Anne Marie Hentz. Les prénoms de la mariée ont changé de place. Le z de Goussiez, lui, est resté.</p>
 <figure class="h-digital h-valogne"><a href="${e(S.GOB1785.url)}" target="_blank" rel="noopener noreferrer" aria-label="Ouvrir la page 210 de l’État militaire de 1785">${img('goussiez','XLII. La Reine, à Valogne. Sous le major de Chalup, le quartier-maître trésorier M. Goussiez.','width="2302" height="3712" loading="lazy"')}</a>
 <figcaption>La dernière ligne donne la fonction de Goussiez. <i>État militaire de France</i> pour 1785, p. 210, détail. John Carter Brown Library, domaine public. ${heritageLink('GOB1785','Lire la page entière')}.</figcaption></figure>
 <p class="h-digital">Ouvrez aussi ${heritageLink('GOB1783','l’exemplaire de 1783')}. À côté de «&nbsp;La Reine&nbsp;», quelqu’un a barré Metz à la plume. En 1785 et en 1786, l’imprimeur donne «&nbsp;Valogne&nbsp;». C’est là que serait née Charlotte, la fille du couple. Son fils Jacques Charles a épousé ${heritagePassage('gobelets','Gertrude Pieper')}, qui serait la sœur de Guillaume, le grand-père de Willy. Il reste à lire le baptême de Charlotte, son mariage en 1810 et celui de Gertrude pour vérifier cette parenté.</p>
 <p class="h-digital">Remontons quarante-six ans avant le premier verre. À Châlons, sur la piste de celui qui pourrait être le futur quartier-maître, le curé écrit Goussier avec un r. Regardez maintenant ${heritageLink('CHAL2','la signature sous le baptême du 21 novembre 1735')}, en bas à gauche. On dirait déjà le z du verre. Au baptême du petit frère, il faudra ${heritagePassage('encrechalons','chercher le prénom dans la marge')}.</p>
 <p class="h-digital">Et Marie Anne&nbsp;? Treize ans après la date de son verre, elle se remarie à Metz. Sur le dernier feuillet de son ${heritagePassage('annemetz','troisième mariage')}, cherchez la petite ligne au milieu des grands paraphes. Cette fois, c’est elle qui écrit son nom. Elle signe ${heritageLink('GOU40','«&nbsp;anne hentz&nbsp;»')}.</p>
 <p class="h-digital">En 2012, <strong>228 ans</strong> après la date du verre de Marie Anne, les deux gobelets se retrouvent côte à côte. Le catalogue donne un résultat de 900&nbsp;€ pour la paire. Qui les a gardés ensemble&nbsp;? Là, le catalogue se tait.</p>
 ${heritageProof('Les deux verres, les garnisons et la piste de Gertrude','GOB1 GOU1 GOB1778 GOB1780 GOB1783 GOB1785 GOB1786 GOU18 GOU51 GOU37 GOU39 GOU40 PLG4 SAL28 SAL30 P1')}
 <h3 class="h-digital" id="heritage-aboutbour" tabindex="-1">Les deux noms de René</h3>
 <p class="h-digital">Sur la piste encore incertaine de Gertrude Pieper, du côté de Willy, trois enfants nés à Dieuze entre 1912 et 1920 portent le nom d’About-Bour. Pour comprendre ce qui relie ces deux noms, il a fallu quitter la Moselle et ouvrir un registre de Chalon-sur-Saône.</p>
 <p class="h-digital">En haut de la ${heritageLink('ABJ1','vue 52')}, on lit que René Marie Louis About-Bour, maroquinier, est mort le 2 septembre 1974. Il avait 62 ans. On trouve le nom de son père, Louis About, puis celui de sa mère, Ernestine Mangenot. Quelques mots éclairent la seconde moitié de son nom. René est dit <strong>«&nbsp;fils adoptif de Jean Nicolas Bour&nbsp;»</strong>.</p>
 <p class="h-digital">Vingt ans plus tôt, à Paris, une assistante sociale de 38 ans est morte. Elle s’appelait ${heritageLink('ABJ3','Marie-Louise Marguerite About-Bour')}. Elle aussi était née à Dieuze. Son père aussi s’appelait Louis About. Sa mère, veuve à Dieuze, est inscrite sous le nom de Marie-Louise Mangenot. Alors, deux femmes&nbsp;?</p>
 <p class="h-digital">À Rosselange, le ${heritageLink('MGR3','relevé de naissance de 1890')} donne à une fille de la famille Mangenot trois prénoms qui se répondent d’un acte à l’autre. <strong>Ernestine Marie Louise.</strong> René et Marie-Louise Marguerite étaient probablement frère et sœur. Pour en avoir le cœur net, il reste à lire leurs actes de naissance. Pour ${heritagePassage('aboutbour','la troisième, Alice Pauline')}, le lien reste à établir. Seul l’acte de René mentionne une adoption.</p>
 ${heritageProof('Les deux actes, la piste de Rosselange et les trois naissances à vérifier','ABJ1 ABJ3 ABJ2 ABJ4 ABJ5 MGR3 ROS46 ROS28')}
 <h3 class="h-digital" id="heritage-hatice" tabindex="-1">Les quatre-vingts diamants de Hatice</h3>
 <p class="h-digital">Une piste encore incertaine du côté de Willy nous emmène à Constantinople à la fin du XVIIIᵉ siècle. Un mercredi matin, Hatice Sultan, sœur du sultan Selim III, envoie quatre-vingts diamants à Antoine Ignace Melling. Il doit les faire coudre dès maintenant. Les autres suivront.</p>
 <p class="h-digital">À quoi sont destinés ces diamants&nbsp;? À <strong>un étui à peigne</strong>.</p>
 <figure class="h-landscape h-digital">
 ${heritagePhoto(25,'Le palais de Hatice Sultan et les embarcations sur le Bosphore')}
 <figcaption>Le palais de Hatice Sultan sur le Bosphore. Gravure d’après Antoine Ignace Melling. ${heritageLink('MZ10','Voir la gravure en grand')} · Domaine public.</figcaption>
 </figure>
 <p class="h-digital">L’homme qui a aménagé ce palais doit aussi livrer une moustiquaire. Quand arrivera-t-elle&nbsp;? Hatice la veut pour demain. Quelques lignes plus bas dans ${heritageLink('MZ47','la transcription des billets')}, c’est dimanche. Les robes et l’étui sont arrivés, écrit la princesse. Elle demande qu’on installe la moustiquaire mercredi.</p>
 <p class="h-digital">On aimerait pouvoir compter les jours de retard. Les deux billets n’ont ni mois ni année. Rien ne garantit même qu’il s’agisse du même étui ou de la même moustiquaire.</p>
 <p class="h-digital">Pour voir comment Hatice écrivait, regardez ${heritageLink('MZ49','le billet du jeudi')}. En haut, «&nbsp;Melling Calfa&nbsp;». Le texte est en turc, écrit en caractères latins. Tout en bas, le jour est en italien.</p>
 <p class="h-digital">Et le peintre de Saint-Avold&nbsp;? ${heritageLink('MZ46','Joseph Melling')} était l’oncle d’Antoine et lui avait enseigné la peinture à Strasbourg. C’est par la mère de Joseph, Agnès Metzinger, que ${heritagePassage('hatice','la piste remonte vers les Pieper')}. Le baptême de Marie Marguerite, qui serait la sœur d’Agnès, manque encore.</p>
 <p class="h-digital">Un nom rapproche les deux familles. En 1721, à Sarrelouis, le tourneur Jean Nicolas Metzinger aurait eu pour témoin ${heritagePassage('feipel','un certain Valentin Feipel')}. C’est le nom du mari présumé de Marie Marguerite. Pour savoir si les deux hommes étaient beaux-frères, il faut encore lire le mariage de Saint-Avold de 1716.</p>
 <p class="h-digital">Le ${heritageLink('PRHF3','9 juin 1716')}, jour proposé pour ces noces, revient sur une autre branche possible de Willy. Ce serait aussi le jour où ${heritagePassage('orageforbach','Jean Lapp aurait été frappé par la foudre près de Forbach')}. Le relevé confirme l’année d’un décès à ce nom. Pour le jour et les circonstances, il manque encore la page du registre.</p>
 ${heritageProof('Les billets de Hatice et la famille des peintres','MZ47 MZ48 MZ49 MZ50 MZ10 MZ46 MZ34 MZ25 MZ1 MZ7 MZ2 MZ11')}
 <h3 class="h-digital" id="heritage-adele" tabindex="-1">La peintre et le neveu qui a enroulé les éléments</h3>
 <p class="h-digital">Sur cette piste encore incertaine du côté de Willy, ouvrez d’abord ${heritageLink('MEL8','l’acte de décès n° 923')}. Paris, 28 avril 1876. En haut de la page de droite, à la fin de l’acte, un nom court sous la dernière ligne. L’homme qui signe vient déclarer la mort de sa tante. Quatorze ans plus tôt, il présentait à l’Académie des sciences une invention qu’on retrouve aujourd’hui dans l’histoire du tableau périodique.</p>
 <p class="h-digital">Sa tante, c’est Adèle. La fille du peintre à qui Hatice confiait ses diamants. Pour la retrouver dans les registres, il faut chercher <strong>Adélaïde Melling</strong>. Pour trouver ses tableaux, essayez <strong>Adèle Clerget</strong>.</p>
 <figure class="h-landscape h-digital h-gaube">
  <a href="${e(S.MEL20.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.adeleGaube)}" width="1600" height="1390" alt="Deux hommes près de l’eau et des filets suspendus sur la rive, au pied de la montagne" loading="lazy"></a>
  <figcaption><em>Vue prise dans les Pyrénées</em>. Isidore Laurent Deroy a lithographié ce paysage d’après Adèle. ${heritageLink('MEL20','Voir la feuille en grand')} · domaine public, Wikimedia Commons.</figcaption>
 </figure>
 <p class="h-digital">Son père lui donnait même des conseils pour choisir une chambre d’hôtel. À Pau, lui ${heritageLink('MEL19','écrit-il en 1821')}, demandez le deuxième étage de l’hôtel de France, côté midi. De là, elle reconnaîtra le pic à sa forme. On ignore si Adèle a suivi le conseil. Elle savait déjà composer un paysage. Quatre ans plus tôt, elle avait fait tenir ${heritageLink('MEL21','le Pont-Neuf')} sur une aquarelle de la taille d’une carte postale.</p>
 <p class="h-digital">Le jour de ${heritagePassage('adelemelling','son mariage')}, Adèle doit lever un doute sur sa propre identité. Elle est née à Constantinople. Le papier qui en témoigne la dit fille «&nbsp;de Melling et de Louise&nbsp;». Il faut ${heritageLink('MEL3','son serment et celui des quatre témoins')} pour rétablir les noms complets de ses parents. Ils sont pourtant là, tous les deux.</p>
 <figure class="h-landscape h-digital h-clerget"><div>
  <a href="${e(S.MEL9.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.clerget1813)}" width="748" height="989" alt="2 octobre 1813. Amélie Louise Clerget et Louis Aimé César Béguyer de Chancourtois" loading="lazy"></a>
  <a href="${e(S.MEL10.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.clerget1819)}" width="748" height="990" alt="29 décembre 1819. Olivier Clerget et Adélaïde Melling" loading="lazy"></a>
 </div><figcaption>Deux fiches à la suite. À gauche, le mariage des parents du neveu en 1813. À droite, celui d’Adélaïde en 1819. Archives de Paris, V3E/M 212, ${heritageLink('MEL9','vue 46')} et ${heritageLink('MEL10','vue 47')}, consultées le 31 décembre 2026, Licence Ouverte.</figcaption></figure>
 <p class="h-digital">Avez-vous repéré le nom commun aux deux fiches&nbsp;? Adèle épouse Olivier <strong>Clerget</strong>. La mère du neveu s’appelle Amélie Louise <strong>Clerget</strong>. Frère et sœur&nbsp;? Il manque encore ${heritagePassage('clerget','la preuve de leur filiation commune')}. Sur l’acte de 1876, en revanche, on peut lire en toutes lettres «&nbsp;neveu de la défunte&nbsp;».</p>
 <p class="h-digital">Ce neveu, ${heritagePassage('chancourtois','Alexandre Émile Béguyer de Chancourtois')}, a eu une idée que vous pouvez essayer avec un rouleau de papier. En 1862, sept ans avant le tableau de Mendeleïev, il range les éléments par masse croissante sur une ligne qui s’enroule autour d’un cylindre. Un tour vaut seize unités de masse. Et voilà que des éléments aux propriétés voisines se retrouvent les uns sous les autres.</p>
 ${visTellurique()}
 ${heritageProof('Les Melling, les Clerget et la vis tellurique','MZ25 MZ46 MEL1 MEL2 MEL3 MEL4 MEL5 MEL6 MEL7 MEL8 MEL9 MEL10 MEL11 MEL12 MEL13 MEL14 MEL15 MEL16 MEL17 MEL18 MEL19 MEL20 MEL21 MEL22')}
 <h3 class="h-digital" id="heritage-bernard" tabindex="-1">Deux Marguerite, une signature</h3>
 <p class="h-digital">Une piste du côté de Willy nous mène à la mairie du 20ᵉ arrondissement de Paris. Deux femmes sont là, devant le même registre. Toutes deux s’appellent Marguerite. L’une vient de déclarer qu’elle ne sait pas signer. Juste sous ces mots, l’autre écrit son prénom en toutes lettres.</p>
 ${signatureMuller()}
 <p class="h-digital">Le 20 avril 1889, la plus jeune épouse Jean Baptiste Hector. Sa mère s’appelle Marguerite Printz, son père Bernard Muller. Bernard serait le frère de François Muller, l’arrière-grand-père de Willy. Nous avons retrouvé la mère ${heritagePassage('margueriteprince','sous le nom de Prince')}. C’est ainsi qu’on l’avait déjà inscrite quatre ans plus tôt, au ${heritageLink('PMT8','mariage de son fils Pierre')}. Là aussi, elle avait déclaré ne pas savoir signer.</p>
 <p class="h-digital">Revenez au milieu de la ${heritageLink('PMT9','page du mariage')}. Avant même que l’adjoint ne demande aux fiancés s’ils veulent se prendre pour époux, trois enfants entrent dans le récit. Jean est né à Saint-Avold. Herminie et Émilie sont nées à Paris. Le lendemain des noces, quelqu’un rouvre les deux registres parisiens et inscrit dans chaque marge le mariage des parents.</p>
 <p class="h-digital">La ${heritageLink('PMT14','table des naissances du quartier')} réserve une surprise. Entre Herminie et Émilie, il y a un petit Albert. Le ${heritageLink('PMT15','1er juin 1887')}, son père est venu le reconnaître. Pourquoi ne figure-t-il pas au mariage&nbsp;?</p>
 <p class="h-digital">Il a fallu passer du 20ᵉ au 19ᵉ arrondissement. Dans ${heritageLink('PMT21','une table')}, l’enfant s’appelle Ernest Alexandre. Dans ${heritageLink('PMT20','l’autre')}, Albert Ernest. La première indique le 3 juin. La seconde donne un numéro, le 1565. Et là, ${heritageLink('PMT19','dans l’acte de décès')}, les trois prénoms se rejoignent enfin. Albert Ernest Alexandre est mort le 2 juillet 1887. Il avait un mois.</p>
 <p class="h-digital">Un ${heritagePassage('enfantshector','autre Albert')} naît en 1890. Son grand-père Bernard signe à sa naissance, puis, moins de trois mois plus tard, ${heritageLink('PMT17','à son décès')}.</p>
 <p class="h-digital">En 1891, ${heritageLink('PMT4','Marguerite, la mère')}, puis ${heritageLink('PMT1','Bernard, son fils')}, meurent à 326 jours d’intervalle. ${heritageLink('PMT2','Bernard, le père')}, meurt en 1898. Les ${heritagePassage('bernardprintz','trois actes')} donnent le 4 rue de la Chine. C’était ${heritageLink('PMT3','l’hôpital Tenon')}.</p>
 <p class="h-digital">Et la jeune femme qui avait signé en 1889&nbsp;? Quatre ans plus tard, la mairie la classe deux fois. Essayez de la retrouver dans ces deux pages.</p>
 ${tablesMarguerite()}
 <p class="h-digital">Les deux noms conduisent à la même adresse, au 26 rue Duris. Marguerite y meurt le samedi 18 février 1893 à huit heures et demie du soir. Elle a 35 ans. Le lundi, c’est son mari qui signe.</p>
 <p class="h-digital">Il faut avancer de trente-huit ans et changer de département pour retrouver le prénom d’Émilie. Sur ${heritagePassage('hectorvoid','une seule double page du village de Void')}, deux foyers Hector se font face.</p>
 <p class="h-digital">À droite, chez le cultivateur Lucien Hector, on lit «&nbsp;sa sœur&nbsp;». C’est très probablement notre Émilie, née à Paris en 1888. Pour comprendre pourquoi ils ont deux mères différentes, il faut ouvrir ${heritagePassage('nocevacon','le seul mariage de Vacon en 1896')}.</p>
 <p class="h-digital">Amélie, la seconde épouse de Jean Baptiste, avait déjà une fille. En juillet 1892, à Vacon, c’est le grand-père qui déclare la naissance de Marie Marguerite. En septembre, ${heritagePassage('marievacon','Amélie vient à la mairie avec son père et son frère')} pour reconnaître l’enfant. Aucun des deux actes ne donne le nom du père de la petite fille.</p>
 <h3 class="h-digital" id="heritage-victoire" tabindex="-1">Elle signe Victoire</h3>
 <p class="h-digital">Une piste côté Willy nous mène chez les parents d’Amélie Garnier, la seconde épouse de Jean Baptiste Hector. Quel prénom sa mère choisissait-elle entre les deux qu’on lui avait donnés ?</p>
 <p class="h-digital">Le 5 novembre 1849, à dix heures du matin, le maire de Luméville inscrit ${heritageLink('PMTV25','Marguerite Victoire Salme')} dans le registre des mariages. Elle a vingt-quatre ans, elle est manouvrière. Elle épouse un sabotier de vingt ans, Victor Céleste Garnier. ${heritageLink('PMTV26','Tournez la page')}. Repérez la grande boucle du V de Garnier. Juste en dessous, la mariée a écrit <i>Victoire Salme</i>. Tout en bas, sa mère, Jeanne Bussy, a signé elle aussi. Elle fabriquait des clous, comme son mari.</p>
 <p class="h-digital">Une autre signature permet de remonter d’une génération. En 1844, ${heritageLink('HLG10','Félicité Garnier signe à côté de son père')}. Dans ${heritageLink('HLG9','son acte de mariage')}, on lit la date du décès de sa mère, le 27 août 1825. Félicité avait six ans. Dix-huit ans avant les noces de Félicité, cette date avait déjà été lue ${heritageLink('HLG20','au remariage de son père à Dainville')}. La nouvelle mariée, Magdelaine Courtois, est la mère de Victor. ${heritagePassage('felicitegarnier','Félicité est donc la demi-sœur de Victor.')}</p>
 <p class="h-digital">Félicité a aussi une grande sœur, Marie. Elle n’a encore que trois ans et huit mois quand le maire de Badonvilliers annonce les noces de son aînée, ${heritagePassage('deuxdimanches','deux dimanches de suite à midi')}. Au bas des deux pages du ${heritageLink('HLG24','registre ouvert au mois de mars 1823')}, on lit le métier de Joseph. Il est déjà garde forestier. Le mardi suivant, ${heritageLink('HLG26','Marie et Joseph signent côte à côte')}.</p>
 <p class="h-digital">Pour trouver la date de naissance de Joseph, le père de Félicité, suivez le renvoi au bas du ${heritageLink('HLG23','baptême de Badonvilliers')}. Le curé a repris le mot « sixième ». Ce 6 mars 1782, la marraine signe du même nom que la mère du petit Joseph, ${heritagePassage('baptemejoseph','Catherine Caboret')}. On ignore ce qui liait les deux femmes.</p>
 <p class="h-digital">Le 21 janvier 1772, à Badonvilliers, Marie Anne Étienne signe près d’Éloy Pezet. Pour les marier, il a fallu ${heritagePassage('promessepezet','une dispense de l’évêque de Toul')}. Dans le même registre, en bas de deux pages qui se font face, les familles Garnier et Pezet font baptiser ${heritagePassage('deuxnicolaspezet','deux garçons à soixante-douze jours d’intervalle')}.</p>
 <p class="h-digital">Avant de marier Joseph, remontez encore de huit ans, à la ${heritageLink('HLG34','page de droite du registre de 1774')}. Un garçon en mars et une fille en avril, ${heritagePassage('onzebadonvilliers','à onze jours d’écart')}. Lui, c’est le grand frère de Joseph. Elle, la grande sœur de la future mariée.</p>
 <p class="h-digital">À ${heritageLink('HLG28','dix heures, le 21 décembre 1799')}, ce petit Joseph a dix-sept ans. Son père vient consentir à son mariage au temple décadaire de Demange-aux-Eaux. La mariée, Marie Anne, a vingt-quatre ans. Dans ${heritagePassage('troismarieanne','son baptême')}, vous trouverez trois Marie Anne. Et c’est la fille du couple qui signera tout près de Joseph, ${heritagePassage('vingthuitgerminal','trente-huit jours avant ses vingt-deux ans')}.</p>
 <p class="h-digital">En janvier 1809, le nom de Joseph se lit deux fois sur ${heritageLink('HLG40','une même page de Badonvilliers')}. Il signe deux déclarations de décès consécutives. ${heritagePassage('peretfils','Père dans la première, fils dans la seconde.')}</p>
 <p class="h-digital">Le samedi 16 mars 1850, à huit heures du soir, Victoire met au monde ${heritageLink('HLG3','Marie Emélie à Luméville')}. Dans la ${heritageLink('HLG4','table de cette année-là')}, il y a cinq naissances. Une seule sous le nom de Garnier. Nous connaissons maintenant ${heritagePassage('garnier1850','six enfants de Victor et Victoire dans trois communes.')}</p>
 <p class="h-digital">Le 16 mars 1901, <strong>cinquante et un ans jour pour jour</strong> après la naissance de Marie Emélie, c’est Victor qui va déclarer que Victoire est morte chez eux, à ${heritageLink('PMTV27','l’écluse n° 11 de Vacon')}. Cette fois le prénom de sa signature est passé devant. Et deux chiffres ont changé de place. On lui donne pour anniversaire le 12 septembre. Son père, lui, était venu déclarer sa naissance ${heritagePassage('vingtetunseptembre','le 21, six heures après sa venue au monde')}.</p>
 <p class="h-digital">Leur fils Paul Victor est parti à Paris. En 1889, il est gardien de la paix. Pour déclarer sa fille ${heritageLink('PMTV32','Marie Amélie Eugénie')}, il vient avec un marchand de vins et un employé des postes. Tous trois habitent avenue Ledru-Rollin. Deux ans plus tard, pour la naissance d’Eugène, le père et ses deux témoins ont le même métier. Ce sont ${heritagePassage('ruegobelins','trois gardiens de la paix')}. Sur cinq naissances retrouvées chez Paul et Rose, quatre situent le ménage dans la même rue, celle des Gobelins, au 9, au 12 puis au 15.</p>
 <p class="h-digital">En 1910, on le retrouve journalier. ${heritagePassage('roseaubray','Rose Aubray, sa femme, est concierge')} au 3 rue des Mûriers.</p>
 <figure class="h-digital h-vallee h-carte-tenon">
  <a href="${e(S.PMTV35.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.tenon1908)}" loading="lazy" width="3232" height="2072" alt="Derrière les arbres, les pavillons de l’hôpital Tenon reliés par des galeries. Cachet de la rue des Pyrénées sur le timbre de dix centimes."/></a>
  <figcaption>Paris, hôpital Tenon. Le cachet porte encore les deux chiffres «&nbsp;08&nbsp;». ${heritageLink('PMTV35','Carte postale n° 1036')}, BIU Santé, CISA0951, via Wikimedia Commons, Licence Ouverte 1.0.</figcaption>
 </figure>
 <p class="h-digital">Et voilà qu’au bas de ${heritageLink('PMTV31','la page du 29 mai 1910')}, on retrouve une adresse déjà lue trois fois chez les Muller. Paul est mort la veille, à sept heures du soir, au 4 rue de la Chine. C’est ${heritageLink('PMT3','l’hôpital Tenon')}. Les deux familles de Jean Baptiste se rejoignent dans les registres du même quartier, à dix-neuf ans de distance.</p>
 ${datesTenon()}
 <p class="h-digital">Le 12 août 1916, Alice, la fille de Rose et de Paul, épouse un machiniste, Alexandre Ribemont. Elle a dix-neuf ans. Avec sa mère et deux de ses témoins, dont une lingère, cela fait quatre femmes qui donnent la même adresse, le 3 rue des Mûriers. Regardez ${heritageLink('PMTV42','la page de droite')}. Sous <i>Garnier</i>, on lit <i>Aubray</i>. Soixante-sept ans après le mariage de Victoire à Luméville, voilà de nouveau les signatures d’une mère et de sa fille sur la même page.</p>
 <p class="h-digital">Gardez le nom d’Aubray en tête. Quatre ans plus tard, le 14 août 1920, c’est Georges, le petit frère d’Alice, qui se marie. Ouvrez ${heritageLink('JGA1','le registre à l’acte 2433')}. Qui signe, encore une fois, juste sous Garnier&nbsp;?</p>
 <figure class="h-digital h-roses"><div>
 <a href="${e(S.PMTV42.url)}" target="_blank" rel="noopener noreferrer">${img('roseAlice','Garnier, signature d’Alice, puis Aubray à droite du registre.','width="277" height="181" loading="lazy"')}1916 · Alice et Rose</a>
 <a href="${e(S.JGA1.url)}" target="_blank" rel="noopener noreferrer">${img('roseGeorges','Garnier, signature de Georges, puis Aubray et Ribemont.','width="370" height="246" loading="lazy"')}1920 · Georges et Rose</a>
 </div><figcaption>Mariages Ribemont et Garnier du 12 août 1916, Garnier et Gavériaux du 14 août 1920. Détails, Archives de Paris, 20M 312 n° 803 et 20M 337 n° 2433. Téléchargés le 31 décembre 2026, ${heritageLink('JGA4','Licence Ouverte')}.</figcaption></figure>
 <p class="h-digital">Dans le second extrait, le troisième nom à gauche, Ribemont, est celui du marié de 1916. L’autre témoin, Julien Jouve, nous ramène à la famille de la mariée. Après le nom de sa mère, on lit deux nombres, <strong>281 et 2140</strong>.</p>
 <p class="h-digital">Dans le ${heritageLink('JGA3','registre 281, à l’acte 2140')}, on retrouve Eugénie Richez, passementière, morte quatre-vingt-six jours avant la noce. C’est chez elle, au 43 rue des Panoyaux, que sa fille Jeanne donne son domicile le jour du mariage.</p>
 <h3 class="h-digital" id="heritage-eugenie" tabindex="-1">Le parrain, la marraine et les mariés</h3>
 <p class="h-digital">Sur une piste par alliance du côté de Willy, ouvrez le registre de Badonvilliers en ${heritageLink('HLG44','novembre 1767')}. On baptise le petit Claude Pezet. Sous la dernière ligne, Éloy Pezet signe à gauche. À sa droite, Marie Anne Étienne écrit ses deux prénoms d’un seul trait. Ce sont <strong>le parrain et la marraine</strong>.</p>
 <p class="h-digital">Quinze images plus loin, le 21 janvier 1772, on retrouve ces deux noms. Cette fois, Éloy Pezet et Marie Anne Étienne se marient. Comparez le <i>z</i> de Pezet qui descend sous la ligne, puis la façon dont Marie Anne forme le <i>E</i> d’Étienne.</p>
 <figure class="h-digital h-panoyaux">
  <a href="${e(S.HLG44.url)}" target="_blank" rel="noopener noreferrer">1767 · Le baptême de Claude${img('badon1767','Éloi Pezet signe à gauche et Marie Anne Étienne au milieu, juste avant le curé.','width="1210" height="236" loading="lazy"')}</a>
  <a href="${e(S.HLG37.url)}" target="_blank" rel="noopener noreferrer">1772 · Les noces d’Éloy et de Marie Anne${img('badon1772','Éloi Pezet en haut à gauche. Plus bas, après Nicolas Pezet, la signature de Marie Anne Étienne.','width="1030" height="247" loading="lazy"')}</a>
  <figcaption>Archives départementales de la Meuse, Badonvilliers, E dépôt 18 (1 E 6). Détails des vues 21 et 36 sur 39, consultées le 31 décembre 2026.</figcaption>
 </figure>
 <p class="h-digital">Les signatures se ressemblent. Il s’agit très probablement des mêmes personnes, à plus de quatre ans d’intervalle. Pour en être sûr, on aimerait connaître les parents du parrain et de la marraine. Le baptême ne les nomme pas. Une autre page du registre nous livre la ${heritageLink('HLG36','promesse des fiancés')}. ${heritagePassage('promessepezet','Ils avaient quarante jours. Quinze leur ont suffi.')}</p>
 <h3 class="h-digital">Six ans et sept mois avant de se dire oui</h3>
 <p class="h-digital">À Paris, sur la même piste du côté de Willy, deux autres signatures se suivent en bas à droite d’un ${heritageLink('JVR39','acte de mariage parisien')}. E. Richez, puis J. Jouve. On pourrait croire qu’Eugénie et Julien viennent de se marier. Ce jeudi 7 janvier 1909, ils sont tous les deux <strong>témoins</strong>.</p>
 <p class="h-digital">La mariée, c’est Marie Antoinette, la sœur de Julien. Elle travaille les plumes. Elle épouse Eugène Beauchet, marchand de vins. Pour Eugénie, le rédacteur inscrit « 3 rue Élisa Borey ». Pour Julien, ${heritagePassage('souslesnoms','deux mots suffisent')}. <strong>« Même adresse. »</strong></p>
 <p class="h-digital">Le ${heritageLink('JVR31','registre militaire de Julien')} porte déjà ce numéro le 17 février 1908. On aimerait savoir quand ils se sont rencontrés. Le registre ne le dit pas.</p>
 <p class="h-digital">Trois actes de naissance, trois façons de décrire le travail d’Eugénie. Elle est ourdisseuse à la naissance de ${heritagePassage('jeannegaveriaux','Jeanne en 1896')}, ménagère à celle de ${heritageLink('JGM1','Madeleine en 1899')}. À celle ${heritageLink('JVR4','du petit Oscar en 1901')}, le rédacteur réunit le père et la mère en deux mots, « tisseurs mariés ». En 1909, Eugénie est passementière.</p>
 <p class="h-digital">Le samedi 7 août 1915, c’est elle qui se marie. Ouvrez ${heritageLink('JVR1','l’acte 794')}, tout en bas à gauche. Il est 11 h 55. Eugénie, veuve d’Oscar Gavériaux, épouse le limonadier Julien Jouve. Pour voir qui l’accompagne, remontez en haut de la page de droite.</p>
 <p class="h-digital"><strong>Quatre témoins, quatre femmes.</strong> Marie vend du vin. Émilie blanchit le linge. Emma est cartonnière. La plus jeune, Ernestine, a vingt-quatre ans. Elle est passementière comme Eugénie. Sous les noms des époux, deux de chaque côté, ${heritagePassage('quatretemoins','les quatre femmes signent')}.</p>
 <figure class="h-digital h-panoyaux">
  <a href="${e(S.JVR40.url)}" target="_blank" rel="noopener noreferrer">1909 · Les deux derniers noms à droite${img('beauchet1909','Sous la signature du témoin précédent, E. Richez et J. Jouve. Marie Antoinette signe Jouve à gauche.','width="940" height="302" loading="lazy"')}</a>
  <a href="${e(S.JVR6.url)}" target="_blank" rel="noopener noreferrer">1915 · Julien en haut à gauche, Eugénie à droite${img('richez1915','Signatures de Julien Jouve et d’Eugénie Richez. Au-dessous, les quatre signatures des témoins.','width="1064" height="196" loading="lazy"')}</a>
  <a href="${e(S.JVR7.url)}" target="_blank" rel="noopener noreferrer">1920 · Cherchez Julien en bas à droite${img('jouvetemoin','Aux noces de Jeanne, le témoin Jouve signe sous Gavériaux. Deux traits prolongent son nom.','width="1024" height="268" loading="lazy"')}</a>
  <figcaption>Mariages Beauchet et Jouve du 7 janvier 1909, Jouve et Richez du 7 août 1915, Garnier et Gavériaux du 14 août 1920. Détails, Archives de Paris, 11M 404 n° 40, 20M 308 n° 794 et 20M 337 n° 2433. Téléchargés le 31 décembre 2026, ${heritageLink('JGA4','Licence Ouverte')}.</figcaption>
 </figure>
 <p class="h-digital">Le grand paraphe au milieu des extraits de 1915 et de 1920, c’est celui de Paul Burg, l’adjoint qui célèbre les deux mariages. Regardez maintenant les deux traits sous le nom de Jouve. Cinq ans et sept jours après ses noces, le limonadier de la rue des Panoyaux semble avoir changé de place. De marié, il serait devenu témoin au ${heritageLink('JGA1','mariage de Jeanne')}. Même nom, même métier, même rue, même geste. Tout porte à croire que c’est ${heritagePassage('julienjouve','son beau-père')}. L’acte ne le dit pas.</p>
 <p class="h-digital">À son mariage, Julien donne le 43 rue des Panoyaux. En janvier 1926, c’est encore son adresse dans ${heritageLink('JVR33','l’acte de décès')}. Son frère, lui, habitait ${heritagePassage('manoeuvrepanoyaux','un peu plus loin dans la même rue')}. C’est là qu’on a retrouvé l’une des quatre femmes qui signent avec Eugénie.</p>
 <p class="h-digital">Et Marie, la première des quatre témoins de 1915 ? Elle signe <strong>Beauchet</strong>, juste sous Julien. Mariée en 1909, témoin à son tour en 1915. C’est très probablement la sœur de Julien. Son âge, son nom et son métier concordent. Le ${heritageLink('JMO12','29 mars 1919')}, au mariage de sa fille Yvonne, on peut enfin lire sur la même page son nom de naissance, Marie Antoinette Jouve, son métier de marchande de vins et le numéro de la maison, ${heritagePassage('plumesmelingue','19 rue Mélingue')}.</p>
 <figure class="h-digital h-panoyaux">
  <a href="${e(S.JVR43.url)}" target="_blank" rel="noopener noreferrer">1931 · Tout à droite, le métier de Marie${img('plumes1931','Eugène Beauchet, 61, Loiret et Marie, 70, Paris. Sous le marchand de vins, le mot plumassière semble se lire.','width="1100" height="152" loading="lazy"')}</a>
  <figcaption>Au 19, on retrouve le couple de ${heritageLink('JVR41','1926')}. Les nombres 61 et 70 désignent les années de naissance. Sous « marchand de vins », on croit lire « plumassière », le métier de la mariée de 1909. ${heritageLink('JVR42','Recensement de 1931')}, Archives de Paris, D2M8 457, p. 900. Détail téléchargé le 31 décembre 2026, ${heritageLink('JGA4','Licence Ouverte')}.</figcaption>
 </figure>
 <p class="h-digital">Marie était déjà plumassière à ${heritageLink('JMO1','dix-huit ans')}. Dans ${heritagePassage('cinqplumes','les cinq actes de naissance retrouvés')} de ses enfants, de 1889 à 1901, on la dit chaque fois plumassière. À la mort de son premier mari, ${heritagePassage('passagemorel','ses deux frères viennent ensemble à la mairie')}. Sept ans après, ils y reviennent ${heritagePassage('filsanne','pour leur mère, Anne Parent')}. À chacun de ses deux mariages, Yvonne aura pour témoin ${heritagePassage('temoinsyvonne','une femme du 56 rue des Panoyaux')}.</p>
 <p class="h-digital">Au bas de ${heritageLink('PECN3','la page du 26 octobre 1932')}, le métier de Marie est écrit à la machine. On lit bien « plumassière ». Elle est morte la veille ${heritagePassage('deuxmelingue','au 29 rue Mélingue')}. Quatre ans plus tard, Yvonne donne ce même numéro.</p>
 <p class="h-digital">${heritagePassage('deuxbrunisseuses','Jeanne et Madeleine')}, les deux filles d’Eugénie, se marient à moins de dix-sept mois d’intervalle. Elles ont le même métier, brunisseuse. Quand Madeleine se remarie en 1934 avec un adjudant domicilié à Gao, son témoin parisien est très probablement ${heritagePassage('logederose','le mari de Jeanne')}.</p>
 <h3 class="h-digital" id="heritage-panoyaux" tabindex="-1">La femme qui signait Émilie</h3>
 <p class="h-digital">Sur une branche encore incertaine du côté de Willy, une signature nous a conduits de Paris au champ de bataille de Verdun. En 1915, au mariage de Julien Jouve et d’Eugénie Richez, une des quatre témoins signe ${heritageLink('JVR6','« Émilie Jouve »')}. À trente-deux ans, elle est blanchisseuse au 56 rue des Panoyaux, dans le 20ᵉ arrondissement de Paris. Le registre ne dit pas ce qui la lie aux mariés.</p>
 <p class="h-digital">Huit ans plus tôt, le frère de Julien, Jean Paul Alphonse, avait épousé ${heritageLink('JVR9','Gabrielle Émilie Thomas')}. Même métier, même rue, au 53. ${heritageLink('JVR10','Née en avril 1883')}, elle a exactement l’âge de notre témoin. En janvier 1908, leur fille Jeanne naît au 53.</p>
 <p class="h-digital">Et puis vient le 7 juin 1916. À quatre heures du matin, devant Verdun, un éclat d’obus tue Jean Paul Alphonse. Jeanne a huit ans. Au bas de la ${heritageLink('JVR13','fiche militaire de son père')}, trois lignes racontent la suite.</p>
 <figure class="h-digital h-jouve h-plaque">
  <a href="${e(S.JVR28.url)}" target="_blank" rel="noopener noreferrer">${img('plaqueJouve','La mention du bois Fumin, de la plaque d’identité et du transfert à Douaumont.','width="910" height="237" loading="lazy"')}</a>
  <figcaption>« Identifié par plaque d’identité ». Après une première inhumation au bois Fumin, son corps a été transféré à ${heritageLink('JVR27','Douaumont')}. Archives de Paris, D4R1 1061, matricule 3333. Extrait téléchargé le 31 décembre 2026, ${heritageLink('JGA4','Licence Ouverte')}.</figcaption>
 </figure>
 <p class="h-digital">En 1918, l’adjoint au maire Alexandre Chaumont revient sur ${heritagePassage('deuxtranscriptions','l’acte de décès')}. On s’était trompé d’arrondissement de naissance. La ${heritageLink('JVR18','rectification')} donne aussi le nom de sa femme, Gabrielle Émilie Thomas, et son dernier domicile à lui. <strong>Le 56 rue des Panoyaux.</strong></p>
 <p class="h-digital">À cette adresse, deux lignes du recensement vont nous donner la réponse. Regardez le prénom de la mère. Puis gardez un œil sur les deux nombres à droite des prénoms. Ils indiquent les années de naissance, 1883 et 1908.</p>
 <figure class="h-digital h-jouve h-foyers">
  <a href="${e(S.JVR22.url)}" target="_blank" rel="noopener noreferrer"><b>1926</b> Gabrielle et Jeanne ${img('panoyaux1926','Jouve Gabrielle, 83, blanchisseuse. Jeanne, 08, fille.','width="1014" height="118" loading="lazy"')}</a>
  <a href="${e(S.JVR23.url)}" target="_blank" rel="noopener noreferrer"><b>1931</b> Émilie et Jeanne ${img('panoyaux1931','Jouve Émilie, 83, employée des PTT. Jeanne, 08, comptable.','width="1085" height="136" loading="lazy"')}</a>
  <a href="${e(S.JVR24.url)}" target="_blank" rel="noopener noreferrer"><b>1936</b> Émilie et Jeanne ${img('panoyaux1936','Jouve Émilie, 1883. Sa fille Jeanne, 1908, comptable.','width="1007" height="118" loading="lazy"')}</a>
  <figcaption>Trois recensements, six lignes, deux personnes. Pour lire les pages entières, ouvrez ${heritageLink('JVR19','1926')}, ${heritageLink('JVR20','1931')} ou ${heritageLink('JVR21','1936')}. Archives de Paris, D2M8 312, 462 et 704, extraits téléchargés le 31 décembre 2026, ${heritageLink('JGA4','Licence Ouverte')}.</figcaption>
 </figure>
 <p class="h-digital">La blanchisseuse est devenue employée des PTT. Sa fille est comptable. Et la femme qui signait Émilie en 1915 était très probablement ${heritagePassage('ruepanoyaux','la belle-sœur de Julien')}. Trente-cinq ans après ce mariage, le 2 octobre 1950, Gabrielle Émilie meurt ${heritageLink('JVR14','chez elle, au 56')}.</p>
 <p class="h-digital">Il reste une page à voir. Ouvrez ${heritageLink('JVR15','la naissance de Jeanne')}, en haut à gauche. Dans la marge, le 12 avril 1918, une décision du tribunal change le statut de la petite fille de dix ans. Elle est ${heritagePassage('jeanneadoptee','adoptée par la Nation')}.</p>
 <p class="h-digital">Descendez d’une ligne. La petite fille a maintenant cinquante et un ans. Elle épouse René Désiré Duprey le 21 décembre 1959. En ouvrant ${heritageLink('JVR29','la naissance de René')}, on retrouve Jeanne dans la marge, à droite du n° 2330. Leurs deux registres parisiens se terminent en Bretagne. Pour lui, ${heritageLink('JVR30','Trégrom en 1990')}. Pour elle, ${heritageLink('JVR25','Lannion en 2002')}, à quatre-vingt-quatorze ans.</p>
 <p class="h-digital">${heritagePassage('plaquefumin','La plaque du bois Fumin')} · ${heritagePassage('gabrielletemoin','Les deux signatures de 1907')} · ${heritagePassage('remouleursduris','Les rémouleurs de la rue Duris')}</p>
 <p class="h-digital">${heritagePassage('victoiresalme','Les deux signatures à Luméville')} · ${heritagePassage('quatretenon','Les quatre actes de Paris')} · ${heritagePassage('nathalievacon','Nathalie, une autre petite-fille')}</p>
 <p class="h-digital">Du second mariage de Jean Baptiste sont nés ${heritagePassage('ruechambon','quatre enfants rue Chambon')}. L’aîné, ${heritageLink('PMT52','Jean André')}, a eu vingt et un ans vingt jours avant de mourir dans la Somme. Sa sœur Marie Amélie ${heritagePassage('anniversairehector','s’est mariée le jour de ses vingt-huit ans')}.</p>
 <h3 class="h-digital" id="heritage-hector1918" tabindex="-1">La Croix de guerre du numéro 723</h3>
 <p class="h-digital">Du côté de Willy, notre lien avec Marguerite Muller reste à vérifier. Après sa mort, son mari, Jean Baptiste Hector, a épousé Amélie Eugénie Garnier. Leur fils Jean André a laissé une trace inattendue dans les registres de la Meuse.</p>
 <p class="h-digital">La fiche des morts pour la France nous envoie au numéro 728. C’est ${heritageLink('PMTJ7','Lucien André Lebrun')} qui nous attend. Cinq numéros plus tôt, au ${heritageLink('PMTJ6','numéro 723')}, le nom, les parents, le jour et le lieu de naissance concordent. Voilà Jean André Hector, cultivateur à Void.</p>
 <p class="h-digital">Tout en bas à gauche, la plume le dit «&nbsp;mitrailleur d’élite aussi simple que courageux&nbsp;». Il pointait sa pièce pour riposter aux mitrailleuses ennemies. La dernière ligne lui attribue la <strong>Croix de guerre avec étoile de bronze</strong>. Un jour sépare les deux dates du feuillet. La citation le fait tomber le 30 mars. Plus haut, il est porté disparu le 29.</p>
 <h3 class="h-digital">Les trois visages du journal de marche</h3>
 <figure class="h-landscape h-digital">
  <a href="${e(S.PMTJ5.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.hector65)}" width="1949" height="1018" loading="lazy" alt="Quatorze militaires du 65ᵉ bataillon autour du drapeau en Alsace en 1917"></a>
  <figcaption>Les officiers du bataillon de Jean André en Alsace, en 1917. En comptant depuis la gauche, repérez les numéros 10, 11 et 13 de la ${heritageLink('PMTJ5','légende')}. Jean André ne figure pas parmi les hommes nommés. Photo anonyme, BnF, Gallica, vue 135, via Wikimedia Commons. Domaine public.</figcaption>
 </figure>
 <p class="h-digital">Le 29 mars 1918, à six heures du soir, le onzième homme de la photo, le commandant de Frayssinet, avance au centre de la deuxième vague. Il est mortellement touché. Le dixième, le lieutenant Brazier, est blessé lui aussi. Il passe le commandement au treizième, le lieutenant Ménard. Le ${heritageLink('PMTJ1','journal du bataillon')} raconte comment, dans la nuit, on cherche les blessés. De Jean André, il ne dit rien.</p>
 <p class="h-digital">Tournez la page. Tout en haut, à gauche, le rédacteur a fait ${heritageLink('PMTJ2','le compte')}. Sur 648 chasseurs engagés, 225 sont revenus. Ces chiffres ne permettent pas de compter les morts. Pour Jean André, c’est ${heritagePassage('jeanandrehector','sa fiche individuelle')} qui retient le 29 mars, au sud de Courtemanche.</p>
 ${heritageProof('Le 65ᵉ bataillon dans la Somme','PMT52 PMTJ1 PMTJ2 PMTJ3 PMTJ4 PMTJ5 PMTJ6 PMTJ7')}
 ${heritageProof('Les mariages et les registres de Paris et de la Meuse','PMT8 PMT9 PMT16 PMT10 PMT11 PMT14 PMT15 PMT19 PMT20 PMT21 PMT12 PMT17 PMT13 PMT18 PMT4 PMT5 PMT6 PMT1 PMT2 PMT3 PMH17 PMH18 PMH19 PMH20 PMH64 M11 PMT22 PMT23 PMT24 PMT25 PMT26 PMT27 PMT28 PMT29 PMT30 PMT34 PMT35 PMT44 PMT47 PMT51 PMT52 PMT53')}
 </section>

 <section class="h-leaf" id="chapitre-1">
 ${heritageHead(1)}
 <figure class="h-diptych"><div>${heritagePhoto(7,'La classe de Sainte-Barbe')}${heritagePhoto(10,'Yvette et Willy en tenue de mariage')}</div>
 <figcaption>À gauche, l’école Sainte-Barbe. À droite, le portrait du couple conservé avec le tableau de famille. Le mariage a eu lieu le 27 août 1952, la date de la pose reste inconnue.</figcaption></figure>
 <p>Tout en haut de la photo, cherchez les deux losanges dans les vitres de la porte. Juste dessous, sept filles debout. Tout en bas, treize assises par terre. En comptant celles du milieu, on arrive à ${heritagePassage('classesaintebarbe','52 écolières')}. La légende familiale nomme Micheline Pieper et Yvette Breyer, sans flèche pour les reconnaître. Quarante-huit jours séparent leurs naissances, en 1928.</p>
 <p class="h-digital">Elles ont quatre ans quand la mairie fait paraître une annonce pour une école de huit classes à Sainte-Barbe. Dans le journal du 29 juin 1932, descendez tout en bas de la page, au ${heritagePassage('ecolesaintebarbe','lot n° 12')}. Quelqu’un va devoir livrer et installer le mobilier des écoliers.</p>
 <p>Le <button class="h-link" data-photo="8">9 juin 1941</button>, les deux filles se retrouvent en blanc, à treize ans, sur la photo de communion de Merlebach. Cette fois, la date est écrite en gros, sur un panneau posé aux pieds du premier rang.</p>
 <p>Onze ans après, un mercredi d’août, Yvette épouse Willy. Or le père de Micheline, Auguste, est le grand frère de Willy. À vingt-quatre ans, Yvette devient donc la tante de sa camarade de classe. Quelqu’un dans la famille a tenu à le préciser, entre parenthèses, sous les deux noms de la photo de classe.</p>
 <h3 class="h-digital" id="heritage-noel" tabindex="-1">Combien pèse Noël chez les Pieper&nbsp;?</h3>
 <p class="h-digital">Le 4 septembre 1926, Noël tient déjà une colonne dans le journal du commerce. Willy fête ses douze ans cette année-là. À Sarrelouis, le grand magasin fondé par Ludwig Pieper, ${heritagePassage('ludwigpieper','son oncle présumé')}, figure en plein milieu de la liste.</p>
 <p class="h-digital">Pour savoir ce que la maison pourra faire venir d’Allemagne sans payer de droits de douane, descendez la colonne jusqu’au numéro <strong>657</strong>. Puis reprenez le même numéro trois samedis plus tard.</p>
 ${poidsNoel()}
 <p class="h-digital">Entre les deux samedis, la maison a perdu 44 kilos sur le papier. Combien de boîtes sont arrivées au magasin&nbsp;? La réponse a peut-être tenu dans la poche d’un transporteur. À chaque passage, ${heritageLink('PLU84','le douanier inscrivait sur un certificat')} le poids qui venait de passer et ce qu’il restait à importer.</p>
 <p class="h-digital">${heritagePassage('noelpieper1926','Retrouver les listes et l’accord de 1926')} · ${heritagePassage('aventpieper','Feuilleter les réclames de l’Avent de 1953')}</p>
 <h3 class="h-digital" id="heritage-bremen" tabindex="-1">Quel Ludwig Pieper part pour New York&nbsp;?</h3>
 <p class="h-digital">Le 9 juillet 1936, sur la liste du paquebot <i>Bremen</i>, on lit le nom d’un négociant de Sarrelouis, Ludwig Pieper. Serait-ce ${heritagePassage('ludwigpieper','le fondateur du grand magasin')}, l’oncle présumé de Willy&nbsp;?</p>
 ${photoBremen()}
 <p class="h-digital">Sur la liste de Brême, à la ${heritageLink('PLU30','ligne 2-10')}, le voyageur a 36 ans. Dans la case réservée à sa famille, on lit le prénom de <strong>Meta</strong>. C’est sa femme. Or le fondateur, lui, a environ 80 ans et sa femme s’appelle Johanna.</p>
 <p class="h-digital">Pour joindre Meta, Ludwig donne le 8 Kaiser-Friedrich-Ring. Deux ans plus tard, ${heritageLink('PLU37','le journal imprime cette même adresse')} à côté du nom du grand magasin Ludwig Pieper. Après la guerre, le boulevard change de nom. On retrouve ${heritagePassage('susannepieper','deux commerçants Pieper au numéro 8')}, Jakob et Ludwig. Et si notre voyageur était ${heritagePassage('bremen','celui que le registre de 1920 appelle «&nbsp;Ludwig le jeune&nbsp;»')}&nbsp;?</p>
 <p class="h-digital">Le ${heritageLink('PLU128','15 juillet 1936 à New York')}, Ludwig prévoit un séjour de trois semaines. Pour lire le nom de son hôtel sur la seconde feuille, partez de sa ligne, la dixième. Dans la colonne 23, on lit «&nbsp;as above&nbsp;», comme au-dessus. Une ligne plus haut, même réponse. Encore une ligne et voici le New Weston. Cet été-là, à l’angle de Madison Avenue et de la 50ᵉ Rue, on propose ${heritageLink('PLU35','la chambre à quatre dollars')}. La réclame vante la salle à manger climatisée. Reste à savoir si Ludwig y est descendu.</p>
 <p class="h-digital">Le 11 juillet, la chronique maritime situe le <i>Bremen</i> au large de ${heritageLink('PLU88','Bishop Rock')}. Deux ans plus tard, l’<i>Europa</i>, sur la liste duquel figure un Jakob Pieper de Sarrelouis, passe devant ${heritagePassage('bishoprock','le même phare')}. Les deux fois, il reste quatre jours de mer jusqu’à New York.</p>
 <p class="h-digital">Le ${heritageLink('PLU130','20 juin 1938')}, à l’arrivée de Jakob, un autre prénom apparaît. À la ligne 5 de la seconde feuille, vue 692, Jakob donne le nom de sa femme, <strong>Erna Pieper</strong>. Elle habite la même rue que Meta. Jusqu’ici nous avions deux hommes portant le nom des associés du magasin. Nous avons maintenant ${heritagePassage('europapieper','deux couples à retrouver')} dans les mariages de Sarrelouis.</p>
 <p class="h-digital">Pour retrouver Jeanne, la petite sœur de Willy, il suffit de revenir ${heritagePassage('jeannepieper','aux prénoms de son mari')}. La famille l’appelle Hans. À Merlebach, un Jean du même nom vend ${heritagePassage('radiola','un tourne-disques en forme de valise')}. Dans une publicité de 1951, Jean est le premier des sept distributeurs de radios. Tout au bout, on retrouve le nom de la maison qui formait ${heritageLink('WRF11','un Jean Meneghetti à Thionville')} vingt-trois ans plus tôt. Il reste à vérifier si c’est bien le mari de Jeanne.</p>
 <p class="h-digital">À Sarrelouis, le souvenir qu’une habitante a gardé des fondateurs est celui d’un petit poêle à charbon. Elle a raconté à Florian Russi que Johanna et Ludwig l’emportaient au marché pour s’y réchauffer tous les deux.</p>
 <p class="h-digital">${heritagePassage('cartespieper','Au dos d’une carte de l’école de filles')}, entre les mots d’un message en français, on peut encore lire le nom de l’éditeur, Ludwig Pieper.</p>
 <p class="h-digital">À Sarrebruck, le ${heritagePassage('ludwigpieper','fonds Schleiden')} signale une photo de groupe prise vers 1920. Les propriétaires du magasin et leurs employés, peut-être. La légende ne donne aucun nom. Il reste à voir le cliché.</p>
 <p class="h-digital">À Sarrelouis, le magasin servait même d’adresse aux voisins. Pour Noël, un chausseur proposait des chaussons bien chauds. Où aller les essayer&nbsp;? Dans ${heritagePassage('noelpieper','deux réclames à un an d’intervalle')}, la ville change de nom. Le magasin d’en face reste le même.</p>
 <h3 class="h-digital" id="heritage-comptoir" tabindex="-1">Après trois ans à égalité</h3>
 <p class="h-digital">Ludwig Pieper, le fondateur du grand magasin de Sarrelouis, était peut-être l’oncle de Willy. Le 14 février 1939, un certain ${heritageLink('PLU116','J. Pieper')}, probablement Jakob, assiste à une réunion de commerçants à Sarrebruck. Peut-on donner à tout le personnel le ${heritagePassage('demijournee','mercredi après-midi')} libre&nbsp;?</p>
 <p class="h-digital">Quatre jours plus tôt, le journal du commerce soulevait ${heritageLink('PLU127','une objection très pratique')}. Si toutes les boutiques ferment ensemble, où les vendeuses feront-elles leurs courses&nbsp;?</p>
 <p class="h-digital">Dans le numéro de janvier, il suffit de tourner une page pour voir ce qui attend une jeune fille au bout de son apprentissage. Page 34, ${heritageLink('PLU124','une seule colonne')} pour elle et son camarade. Page 33, pour le même travail à la caisse, ${heritageLink('PLU125','deux colonnes')}.</p>
 ${premierSalaire()}
 <p class="h-digital">Ces sept marks cinquante d’écart, on les retrouve aussi à Sarrebruck. En tout, ${heritagePassage('bareme1939','47 des 48 comparaisons')} donnent exactement 10&nbsp;% de plus aux hommes. La seule exception se cache tout en bas du tableau, dans la catégorie de Sarrelouis.</p>
 <p class="h-digital">Une autre histoire du magasin se lit sur ${heritageLink('TLP2','une enveloppe expédiée à Sarrebruck')}. Pour affranchir le courrier, la maison Pieper imprimait sa façade en rouge, jusque dans le détail des fenêtres qui tournent à l’angle. Comparez le dessin à ${heritageLink('PLU9','la deuxième photo de cette publicité')}. La légende de l’enveloppe donne 1961. ${heritagePassage('quinzefrancs','Le cachet et les quinze francs nous ramènent en 1956.')}</p>
 <figure class="h-digital h-pragher"><a href="${e(S.TLP5.url)}" target="_blank" rel="noopener noreferrer">${img('pragherPlace','Une passante avec deux sacs traverse la place devant la mairie. Dans une voiture, un visage se tourne vers le photographe.','width="973" height="614" loading="lazy"')}</a>
 <figcaption>La place du magasin, le 8 septembre 1958. On voit la mairie de Sarrelouis. ${heritageLink('TLP5','Willy Pragher, Großer Markt mit Rathaus')}. Landesarchiv Baden-Württemberg, Abt. Staatsarchiv Freiburg, W 134 Nr. 046483 Bild 1, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener noreferrer">CC BY 4.0</a>.</figcaption></figure>
 ${heritageProof('Les deux colonnes et la demi-journée de repos','PLU122 PLU123 PLU124 PLU125 PLU126 PLU112 PLU16 PLU113 PLU116 PLU127 PLU117')}
 <p class="h-digital">En 1939, plus d’un an après la mort du fondateur, ${heritagePassage('diplomepieper','le grand magasin reçoit un diplôme du régime nazi')}. Le document désigne l’entreprise. Il ne permet pas de savoir qui était présent à la cérémonie.</p>
 <p class="h-digital">Un bail de 1925 entre la maison Ludwig Pieper et un négociant de Dillingen, Eugen Levy, a laissé une autre trace. Après la guerre, ${heritagePassage('jeannelevy','Eugen et sa femme Johanna')} demandent la restitution de deux biens. Face à eux, ${heritagePassage('susannepieper','Susanne, la veuve de Franz Pieper')}. Nous n’avons pas encore la décision.</p>
 <p class="h-digital">Après la guerre, le jeune ${heritageLink('PLU10','Florian Russi')} allait parfois chez Pieper rien que pour prendre l’ascenseur. Il fallait faire la queue. Un monsieur aux cheveux gris actionnait les leviers, appuyait sur les boutons et annonçait les étages. Le magasin faisait vivre bien des familles de sa classe. Plusieurs pères y travaillaient, et plus de mères encore.</p>
 <p class="h-digital">En 1957, ${heritagePassage('hanspieper','Hans Pieper, petit-fils du fondateur')}, entre à son tour dans la maison. Il en prendra la direction. La chambre de commerce de la Sarre rappelle les deux distinctions qu’il a reçues, dont la croix du Mérite de première classe de la République fédérale d’Allemagne. Cent vingt-cinq ans après les débuts de la maison, ${heritageLink('PLU54','26 jeunes se forment chez Pieper')}. On y apprend même la cuisine et l’informatique.</p>
 <p class="h-digital">Pour retrouver Willy rue de Forbach, ouvrez le journal du 1ᵉʳ janvier 1938. Ce jour-là, ${heritagePassage('voeuxwilly','les vœux du Nouvel An')} paraissent en français et en allemand. Dans les deux éditions, la petite annonce de Willy est restée en français.</p>
 <p>Albert, le petit frère de Micheline, apprend le métier chez son oncle. En juillet 1949, Albert a seize ans. Trois jours de suite, Willy fait paraître ${heritagePassage('deuxapprentis','la même annonce pour deux apprentis')}. Qui a répondu&nbsp;? Le journal ne le dit pas.</p>
 <p class="h-digital">Dans le journal, on lit ses trois prénoms dans l’ordre. Albert, Michel, Auguste. Auguste, comme son père. Et Michel, comme son grand-père maternel&nbsp;? Le journal de 1933 nous donne le métier de ce grand-père. Un ${heritagePassage('albertmichel','palmarès des chemins de fer')} nous donne peut-être son prénom.</p>
 <p class="h-digital">Bien avant le mariage de Willy et d’Yvette, on retrouve déjà les deux familles ${heritagePassage('deuxmaisons','dans la même rue')}. En juillet 1937, pour les obsèques d’Anne Pfeiffer, la grand-mère maternelle d’Yvette, rendez-vous au 12, rue de Forbach. En janvier 1951, pour ${heritagePassage('maisonmarguerite','Marguerite, la mère de Willy')}, rendez-vous au 11. Aujourd’hui, les deux numéros se font presque face.</p>
 <p class="h-digital">En juillet 1951, Willy cherche des couvreurs au 11. En décembre, on peut y acheter un poste de radio à crédit. Deux ans plus tard, dans une réclame pour ${heritagePassage('radiola','un tourne-disques en forme de valise')}, on reconnaît le nom du mari de Jeanne, la petite sœur de Willy. Il reste à vérifier que c’est bien lui.</p>
 <p>Des années plus tard, on retrouve le nom d’Yvette rue de Forbach, cette fois au registre des entreprises de couverture. Son acte de décès la dit « commerçante retraitée ». Dans les souvenirs de la famille, c’est leur fille Marie-Jeanne qui dirige la maison après la mort de Willy.</p>
 <h3 class="h-digital" id="heritage-avre" tabindex="-1">La signature de Marie entre deux Fritz</h3>
 <p class="h-digital">Dans une branche probable d’Yvette, il y a un mariage à lire en commençant par la fin. Regardez ${heritageLink('AVS2','les quatre signatures')}, tout en bas à gauche. La première et la troisième disent «&nbsp;Fritz&nbsp;». Entre les deux, Marie Müller vient d’écrire son nom.</p>
 <p class="h-digital">Revenez ${heritageLink('AVS1','une page en arrière')}. Nous sommes à Sarreguemines, le 22 septembre 1884. Marie épouse Johann Fritz, horloger comme son père Philippe. Pour retrouver l’autre Fritz, tournez de nouveau la page. C’est le premier témoin. Lui aussi s’appelle Johann. Lui aussi est horloger.</p>
 <p class="h-digital">Le témoin a fait le voyage depuis Saint-Germain-sur-Avre. Est-ce l’oncle du marié&nbsp;? L’âge diffère d’un an. En 1887, on retrouve Philippe, le père du marié, au bout du chemin inverse. Il a quitté Sarreguemines pour assister aux noces d’Héloïse, fille de Jean, horloger à Saint-Germain. Cette fois, le registre précise ${heritageLink('AVE8','«&nbsp;oncle de la future&nbsp;»')}. ${heritagePassage('corbeilfritz','Regarder comment signent Héloïse et sa sœur Rose')}.</p>
 <h3 class="h-digital" id="heritage-mesnil" tabindex="-1">Héloïse et le témoin de la ligne 100</h3>
 <p class="h-digital">Sur cette branche probable d’Yvette, on connaissait le métier du mari d’Héloïse Fritz. Jean Émile Lesueur était typographe. Pour elle, on avait deux mots, «&nbsp;ouvrière de fabrique&nbsp;». Et puis, au Mesnil-sur-l’Estrée, on a tourné une page.</p>
 <p class="h-digital">Le 15 juin 1891, à quatre heures de l’après-midi, Émile vient déclarer la naissance de Cécile Jeanne. La petite a trois heures et demie. ${heritageLink('AVP5','En bas à droite')}, le maire a tout juste la place d’écrire la date et l’heure de la déclaration. ${heritageLink('AVP6','De l’autre côté du feuillet')}, il donne le métier d’Héloïse en toutes lettres. Elle est ouvrière d’imprimerie.</p>
 <p class="h-digital">Tout en bas, à côté de la signature d’Émile, on lit «&nbsp;Décambos&nbsp;». L’un des témoins, Alexandre Jules Décambos, est ouvrier imprimeur. Ouvrons ${heritageLink('AVP1','le recensement de cette même année')}. Maison 32, ménage 36, ligne 99, Héloïse. Maison 33, ménage 37, ligne 100, un Décambos, lui aussi dans l’imprimerie. Deux prénoms en commun et un an d’écart. ${heritagePassage('imprimeriemesnil','Comparer le témoin et le voisin probable')}.</p>
 ${pageDuMesnil()}
 <p class="h-digital">Cinq ans plus tard, ${heritageLink('AVP2','le métier d’Héloïse tient en un mot')}, «&nbsp;brocheuse&nbsp;». Le travail des brocheuses consiste à ${heritageLink('AVP14','coudre ensemble les cahiers d’un livre')}. En 1901, on lit ${heritageLink('AVP3','le nom de Didot dans la colonne du patron')}, pour Émile cette fois. Voici ${heritageLink('AVP8','l’entrée des ateliers sur une carte postale')}.</p>
 <p class="h-digital">Le 1<sup>er</sup> août 1902, à six heures et quart du soir, ${heritageLink('AVP13','Héloïse meurt chez elle')}. Elle a trente-trois ans. Cécile en a onze.</p>
 <h3 class="h-digital" id="heritage-cecile" tabindex="-1">Qui signe à la noce de Cécile&nbsp;?</h3>
 <p class="h-digital">Sur cette branche probable d’Yvette, regardez ${heritageLink('AVC3','les signatures en haut à droite')}. D’abord «&nbsp;Crosnier Auguste&nbsp;», puis «&nbsp;Cécile Lesueur&nbsp;». Juste en dessous, au milieu de la ligne, un nom tracé d’un trait épais. <strong>Fritz.</strong></p>
 <p class="h-digital">C’est le grand-père de la mariée. Jean est horloger à Saint-Rémy-sur-Avre. Ce samedi 22 juin 1907, il est venu au Mesnil pour donner son consentement. Cécile a eu seize ans la semaine dernière. ${heritagePassage('accordcecile','Le jour même de son anniversaire')}, à Vert-en-Drouais, sa grand-mère paternelle a donné le sien devant le maire.</p>
 <p class="h-digital">Cécile et Auguste ont tous les deux perdu leur père et leur mère. Pour comprendre qui entoure Cécile, il faut revenir quatre ans en arrière. Quand son père, Émile, se remarie avec Alexandrine Ledoigt, ouvrière d’imprimerie, ${heritageLink('AVC21','un maçon et un jardinier')} signent comme témoins. Ce sont son frère et son beau-frère. Deux ans plus tard, ${heritagePassage('noceslesueur','les mêmes hommes reviennent à la mairie')} déclarer la mort d’Émile.</p>
 <p class="h-digital">Un mot nous ramène à Héloïse. Il tient sur la toute dernière ligne de ${heritageLink('AVC1','la page où commence le mariage')}, juste après le nom de sa fille. À seize ans, ${heritagePassage('cecilelesueur','Cécile est brocheuse')}, comme sa mère.</p>
 <p class="h-digital">Quatre ans plus tard, à Muzy, allez tout à droite du ${heritageLink('AVC26','recensement de 1911')}. La dernière colonne sert à nommer le patron de chacun. Pour Auguste, menuisier, deux traits répètent le nom de l’imprimerie Firmin Didot. Pour Cécile, devenue couturière, on a écrit un seul mot. ${heritagePassage('muzy','«&nbsp;Patronne&nbsp;»')}.</p>
 <h3 class="h-digital" id="heritage-maykemper" tabindex="-1">La voiture qui repliait ses ailes</h3>
 <p class="h-digital">Sur une branche encore incertaine du côté d’Yvette, on trouve un homme qui voulait garer son avion dans un garage ordinaire. Regardez-le de face. On voit ses cheveux, ses yeux, le haut de ses épaules. Tout le reste disparaît derrière le volant et les deux grandes ailes dressées de chaque côté de sa tête.</p>
 ${photoMaykemper()}
 <figure class="h-digital h-aero-cover">
  <a href="${e(S.MYA2.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.avionCouverture)}" width="650" height="883" loading="lazy" alt="En couverture, un engin rouge à hélice quitte la route sous les yeux d’un passant." /></a>
  <figcaption>La une de mars 1926. Illustration, <cite>Popular Science Monthly</cite>. Internet Archive, domaine public aux États-Unis.</figcaption>
 </figure>
 <p class="h-digital">En couverture, l’engin rouge s’élève déjà au-dessus de la route. À l’intérieur, ${heritageLink('MYA3','le journaliste promet')} qu’il suffit d’un levier pour passer des roues à l’hélice. Le tout tiendrait dans moins de <strong>1,83&nbsp;m</strong> de large, ailes repliées.</p>
 <p class="h-digital">Un détail manque à cette belle histoire. Dans ${heritageLink('MYA6','le brevet allemand')}, il faut <em>démonter l’hélice</em> pour que le moteur entraîne les roues. Les deux photos ont été prises au sol. On aimerait savoir si quelqu’un a vu cette voiture décoller.</p>
 <p class="h-digital h-aero-clear">L’inventeur s’appelle ${heritagePassage('maykemper','J. H. Maykemper')}. Une revue aéronautique allemande donne ses prénoms, Johann Heinrich, et sa ville, Francfort. C’est très probablement le technicien que <strong>Marie Stéphanie Merker</strong>, fille d’un horloger de Sarreguemines, a épousé en 1918. Ce jour-là, elle a ${heritageLink('AVS32','signé de sa main')} «&nbsp;Maria Maykemper geborene Merker&nbsp;».</p>
 <p class="h-digital">Regardez ce que promet déjà ${heritageLink('MFF1','l’annuaire de 1923')}. Au 11 de la Senckenbergstraße, Heinrich tient ${heritagePassage('ailesfrancfort','un bureau d’ingénieur pour les avions')} et les appareils sans moteur inspirés du vol des oiseaux. C’est le numéro que le voyageur donne pour son épouse. La même année que la photo, ${heritageLink('MFF4','l’annuaire imprime ses trois initiales')}, J. H. F.</p>
 <p class="h-digital">Berlin, 31 mai 1925. Il est quatre heures passées, il pleut. À l’abri sous un parasol, le reporter de ${heritageLink('MFF16','<i>Flight</i>')} voit enfin s’élancer le premier des petits avions du tour d’Allemagne. C’est un <i>Kolibri</i>. Un Maykemper de Francfort était inscrit dans cette catégorie sous ${heritagePassage('dossard607','le numéro 607')}. Cherchez-le parmi les <strong>sept</strong> appareils qui ont pris le départ. Le plus petit numéro de ${heritageLink('MFF12','la liste')} est le <strong>608</strong>.</p>
 <p class="h-digital">C’est Maria qui nous permet de retrouver son mari de l’autre côté de l’Atlantique. À Détroit, le 12 septembre 1937, ${heritagePassage('detroit','les deux fiches de Maria')} donnent, l’une, sa ville natale sous son nom allemand, Saargemünd, l’autre, la France et sa date de naissance exacte, le 25 janvier 1894. Le couple arrive de Francfort. Lui est ingénieur. Chacun a indiqué la même maison de Bad Kreuznach, celle de sa mère à lui.</p>
 <p class="h-digital">Treize ans plus tard, ${heritageLink('MYU5','à la ligne 27 du recensement d’Eau Claire')}, dans le Wisconsin, on hésite encore sur le pays de naissance de Maria.</p>
 <figure class="h-digital h-maria-pays">
  <div lang="en" aria-hidden="true"><span>26</span><span>Maykemper, Henry F.</span><span>Germany</span><span>27</span><span>Maria S.</span><span><del>Germany</del> <ins>France</ins></span></div>
  <figcaption>Sur la ligne de Maria, «&nbsp;Germany&nbsp;» est barré. On lit «&nbsp;France&nbsp;» au-dessus. Extrait retranscrit de la ${heritageLink('MYU5','feuille 75')}, 12 avril 1950. Sa ville natale était allemande à sa naissance.</figcaption>
 </figure>
 <p class="h-digital">Les prénoms, les initiales et le métier concordent. Henry a bien 54 ans. Maria a un an de trop sur la feuille. Le couple semble être le bon. Leurs deux noms réapparaissent au bas d’une ${heritagePassage('eauclaire','résolution du Congrès américain')} en faveur de la suspension de leur expulsion. Ce qui s’est passé entre-temps reste à éclaircir.</p>
 <p class="h-digital">À Eau Claire, <strong>21 jours</strong> après le passage du recenseur, un ingénieur du nom d’Henry Maykemper dépose un nouveau brevet. Cette fois, la machine tient dans une main. Elle sert à ${heritageLink('MYB3','humecter le linge en le repassant')}.</p>
 <p class="h-digital">Dans ${heritageLink('MYB4','l’un des six brevets américains')} retrouvés pour des fers à repasser, Henry explique comment passer du repassage à sec à la vapeur ou au jet d’eau. Si c’est bien notre homme, il a décidément le goût des machines qui savent faire plusieurs métiers.</p>
 <h3 class="h-digital" id="heritage-merker" tabindex="-1">Les deux noms de Maria</h3>
 <p class="h-digital">Sur une branche encore incertaine d’Yvette, la fille d’un horloger de Sarreguemines nous emmène à Washington. Le 5 juin 1951, le greffier de la Chambre des représentants lit une liste de ${heritageLink('MFX5','382 dossiers')}. Les deux derniers noms tiennent sur trois lignes.</p>
 <figure class="h-digital h-congres">
  <a href="${e(S.MFX6.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.mariaCongres)}" width="1212" height="184" loading="lazy" alt="Deux numéros masqués, suivis des noms Maykemper, John Henry, or Henry Maykemper, puis Maykemper, Maria."/></a>
  <figcaption>${heritageLink('MFX6','Congressional Record, page 6158')}, colonne du milieu, juste avant les amendements. Extrait de l’édition numérisée par le gouvernement américain. Les deux rectangles noirs figurent sur la page.</figcaption>
 </figure>
 <p class="h-digital">Pourquoi ces deux noms ensemble&nbsp;? Le Congrès se prononce sur la suspension de leur expulsion des États-Unis. La Chambre retire deux entrées plus haut dans la liste et en ajoute six après Maria. Une semaine plus tard, ${heritageLink('MYU7','le texte adopté le 12 juin')} donne son accord. Le couple y occupe les <strong>379ᵉ et 380ᵉ places sur 386</strong>. Cette fois, les numéros sont imprimés.</p>
 <p class="h-digital">Suivons celui de Maria dans ${heritageLink('MFX7','l’index des services d’immigration')}. À la ligne 41 d’une fiche, le prénom est bien là. L’année de naissance aussi, 1894. Mais le nom a changé.</p>
 <p class="h-digital"><strong>Merker.</strong> Le nom qu’elle avait pris soin d’ajouter après celui de son mari, trente-trois ans plus tôt, en ${heritageLink('AVS32','signant le registre de Sarreguemines')}.</p>
 <p class="h-digital">Le numéro voisin ramène lui aussi en arrière. John Henry y redevient Johann H., né en 1896. Les deux enregistrements se situent dans le comté de Cook, en Illinois. ${heritagePassage('merkercongres','Ces deux lignes')} nous disent avec une quasi-certitude de quel couple il s’agit. On ignore ce qui a conduit à la procédure et ce qui s’est passé ensuite.</p>
 <p class="h-digital"><a href="#heritage-maykemper">Revoir la voiture aux ailes repliables</a></p>
 ${heritageProof('La voiture, les voyages, les six brevets et les lignes du Congrès','AVS22 AVS31 AVS32 AVK8 MFF1 MFF2 MFF3 MFF4 MFF8 MFF9 MFF10 MFF11 MFF12 MFF13 MFF14 MFF15 MFF16 MFF17 MFF18 MFX1 MFX2 MFX3 MFX4 MFX5 MFX6 MFX7 MFX8 MYA1 MYA2 MYA3 MYA4 MYA5 MYA6 MYA7 MYT1 MYT2 MYT3 MYT4 MYT5 MYT6 MYT7 MYT8 MYT9 MYU5 MYU6 MYU7 MYB2 MYB3 MYB4 MYB5 MYB6 MYB7')}
 <h3 class="h-digital" id="heritage-provins" tabindex="-1">Les cinq noms de Provins</h3>
 <p class="h-digital">Toujours sur cette piste du côté d’Yvette, les sœurs Fritz ont eu leurs enfants à <strong>dix jours d’intervalle</strong>. Rose a donné naissance à Georges le 5 juin 1891. Le 15, Héloïse a eu Cécile. Jean, l’horloger, est leur grand-père à tous les deux.</p>
 <p class="h-digital">À Saint-Rémy, en 1906, ${heritagePassage('georgetteherve','la ligne de Georgette')} porte le mot «&nbsp;couturière&nbsp;». À la ligne suivante, ${heritageLink('AVC9','la transcription du recensement')} donne Georges apprenti bourrelier. Un ${heritageLink('AVC17','bourrelier')} fabrique les harnais des chevaux.</p>
 <p class="h-digital">Douze ans passent. Ce mot, <strong>bourrelier</strong>, revient juste après «&nbsp;célibataire&nbsp;» sur la page de gauche. ${heritagePassage('georgesherve','Georges Étienne Hervé')} est désormais brigadier au 6ᵉ régiment de dragons. Il a vingt-sept ans.</p>
 <figure class="h-digital h-landscape h-registre-provins">
  <a href="${e(S.AVC11.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.provins1918)}" width="1280" height="815" loading="lazy" alt="Registre de Provins. À gauche, acte 254 de Georges Étienne Hervé, fils de Pierre Maurice Hervé et de Rose Fritz. À droite, acte 255 d’Alfred Alexis Patry."></a>
  <figcaption>Au milieu, le nom de Rose Fritz. Dans la marge, «&nbsp;Mort pour la France&nbsp;». ${heritageLink('AVC11','Agrandir le registre')}. Archives départementales de Seine-et-Marne, Provins, 6 E 398/185, vue 227, actes 254 et 255.</figcaption>
 </figure>
 <p class="h-digital">Georges est mort le 17 septembre 1918 à dix heures et demie du matin à l’hôpital complémentaire n° 3 de Provins. Sa ${heritageLink('AVC15','fiche militaire')} porte deux indications, «&nbsp;suites de blessures&nbsp;» et «&nbsp;broncho pneumonie double grippale&nbsp;». On ignore comment elles s’articulent.</p>
 <p class="h-digital">Au bas des deux actes, on retrouve les mêmes noms. Alphonse Morice, le gestionnaire de l’hôpital, et Edmond Caillat, sergent, ont déclaré ${heritagePassage('provins','cinq décès à la suite')}. Lisez les heures dans le registre, puis passez à l’ordre des décès. Georges change de place.</p>
 ${registreProvins()}
 ${heritageProof('Les deux cousins et le registre de Provins','AVE7 AVE8 AVP5 AVP6 AVP12 AVC1 AVC2 AVC3 AVC4 AVC5 AVC6 AVC7 AVC8 AVC9 AVC10 AVC11 AVC12 AVC13 AVC14 AVC15 AVC16 AVC17 AVC18 AVC19 AVC20 AVC21 AVC22')}
 <p class="h-digital">Étienne, le frère d’Héloïse, est typographe comme son beau-frère. Une coquille se serait-elle glissée dans ${heritageLink('AVE13','les deux annonces de son mariage')} avec Alexandrine Oursel, une tisseuse&nbsp;? En haut de la page de gauche, il a 22 ans. En bas, il en a 23.</p>
 <p class="h-digital">Le maire a tout bon. Il a lu les bans à midi deux dimanches de suite, ${heritageLink('AVE12','le 22')} et le 29 décembre 1895. Entre les deux, le lendemain de Noël, Étienne a fêté ${heritageLink('AVE11','son anniversaire')}. ${heritagePassage('ruedefrance','Retrouver sa famille rue de France')}.</p>
 <p class="h-digital" id="heritage-mayenne" tabindex="-1">Dans la famille de Jean l’horloger, sur cette branche possible d’Yvette, il faut aussi surveiller les aiguilles. À Mayenne, la ${heritageLink('AVM2','table de 1897')} et celle ${heritageLink('AVM3','des dix années réunies')} donnent toutes deux le 12 mai pour Marcel, le fils d’Étienne. Il est pourtant né le 11, au Pavé Morin.</p>
 ${heuresMarcel()}
 <p class="h-digital">Étienne a présenté le bébé à la mairie le lendemain matin. Il se dit imprimeur. À côté du nom d’Alexandrine, on lit désormais «&nbsp;brodeuse&nbsp;». En marge, une autre main nous emmène ${heritagePassage('pavemorin','au Mans, le jour des noces de Marcel')}. Pour retrouver la mariée, il a fallu ouvrir le registre de ${heritageLink('AVM4','Fougères')}. La même date, le 6 mai 1924, y figure à côté du nom de Marcel. ${heritagePassage('juliettet','Juliette Théfenne a dix-sept ans')}.</p>
 <p class="h-digital">Le père de Juliette, lui aussi, a deux mariages inscrits en marge de ${heritageLink('CHMZ1','sa naissance')}. L’un est écrit de travers, l’autre à l’endroit. Lisez les deux dates. Dinan, 11 août 1903. Fougères, ${heritagePassage('onzeaout','11 août 1925')}. Vingt-deux ans jour pour jour.</p>
 <p class="h-digital">Le 7 octobre 1939, un Marcel Fritz de Dinan passe ${heritageLink('AVM6','une petite annonce dans <i>L’Ouest-Éclair</i>')}. Chef cuisinier, il cherche une place dans un hôtel, un hôpital ou un collège. Il a quarante-deux ans, exactement l’âge du fils d’Étienne. ${heritagePassage('chefdinan','Comment vérifier que c’est lui ?')}</p>
 <h3 class="h-digital" id="heritage-barriere" tabindex="-1">Qui gardait la barrière&nbsp;?</h3>
 <p class="h-digital">Sur cette branche possible d’Yvette, remontons jusqu’aux grands-parents paternels de Juliette. Le 5 mars 1878, à huit heures du soir, Louis Marie Théfenne vient ${heritageLink('CHMZ1','déclarer la naissance de son fils')} à Chemazé, en Mayenne. Son métier&nbsp;? Garde-barrière.</p>
 <p class="h-digital">Huit ans plus tard, la famille habite à Teillé, en Loire-Atlantique. Retrouvez le même métier dans les six dernières lignes du hameau de La Vallée.</p>
 <figure class="h-digital h-teille">
  <table>
   <caption>La Vallée · 1886</caption>
   <thead><tr><th scope="col">Ligne</th><th scope="col">Prénom</th><th scope="col">Âge</th><th scope="col">Profession</th></tr></thead>
   <tbody>
    <tr><th scope="row">18</th><td>Louis</td><td>37</td><td>Chef d’équipe</td></tr>
    <tr><th scope="row">19</th><td>Jeanne</td><td>34</td><td>Garde-barrière</td></tr>
    <tr><th scope="row">20</th><td>Marie Louise</td><td>11</td><td></td></tr>
    <tr><th scope="row">21</th><td>François</td><td>10</td><td></td></tr>
    <tr><th scope="row">22</th><td>Louis</td><td>8</td><td></td></tr>
    <tr><th scope="row">23</th><td>Célimène&nbsp;?</td><td>4</td><td></td></tr>
   </tbody>
  </table>
  <figcaption>Ce foyer réunit <strong>6 des 23 habitants</strong> recensés à La Vallée. Transcription abrégée, dernier prénom incertain. ${heritageLink('TEIL2','Archives de Loire-Atlantique, 2 M 589, vue 12')}, sur la page de droite.</figcaption>
 </figure>
 <p class="h-digital">C’est ${heritagePassage('gardebarriere','Jeanne Courtel')}, la mère du petit Louis. Son mari est chef d’équipe. On pourrait croire que le recenseur s’est trompé de ligne. Mais l’année précédente déjà, à la mort de leur fille ${heritageLink('TEIL1','Léontine')}, on avait inscrit le même métier à côté du nom de Jeanne.</p>
 <p class="h-digital">Il manque donc une petite fille à cette table. Il manque aussi un petit garçon, qui naîtra en décembre. Il s’appellera Constant. Dans le registre des décès de 1887, ${heritageLink('TEIL4','le nom de Jeanne')} et ${heritageLink('TEIL5','celui de Constant')} apparaissent à ${heritagePassage('septsemaines','sept semaines d’intervalle')}. Elle avait trente-cinq ans. Il avait quatre mois.</p>
 <p class="h-digital">Le petit Louis, celui de la ligne 22, semble réapparaître cinq ans plus tard à ${heritagePassage('louisadinan','Dinan, quatre lignes sous un autre Louis Théfenne')}. Deux lignes plus bas, lisez bien l’âge de ${heritagePassage('septdinan','la petite Yvonne')}. Il se compte en mois. Et quinze ans plus tard, qui retrouve-t-on juste avant elle sur ${heritagePassage('saintbrandan','la liste de Saint-Brandan')}&nbsp;?</p>
 ${heritageProof('Les six lignes de La Vallée et la piste de Dinan','CHMZ1 TEIL1 TEIL2 TEIL3 TEIL4 TEIL5 TEIL6 GAT1 GAT2 GAT3 GAT4 GAT20 GAT21 AVM4 AVM1')}
 <p class="h-digital">Revenons à la dernière signature du mariage de Marie en 1884. Ferdinand Laroche, sculpteur. Le 26 avril 1892, c’est très probablement lui qui vient ${heritageLink('AVS4','déclarer la mort de Johann')}. Le 29 juillet de l’année suivante, ${heritageLink('AVS16','Marie signe à nouveau')}. Son deuxième mari s’appelle Adam Merker. Encore un horloger&nbsp;!</p>
 <p class="h-digital">Cette fois, juste avant le prénom de Marie, le registre dit ${heritageLink('AVS15','<i lang="de">Geschäftsinhaberin</i>')}. Elle tient un commerce. La page ne dit pas ce qu’on y vend.</p>
 <p class="h-digital">Vingt ans jour pour jour après la déclaration de 1892, Ferdinand meurt à son tour. Dans l’acte, on a donné à sa femme le prénom de Marie. Une ${heritageLink('AVS13','décision du tribunal')} le remplace par Marguerite. Qui est-elle&nbsp;?</p>
 <div class="h-digital">${tableLaroche()}</div>
 <p class="h-digital">Les deux lignes mènent à ${heritageLink('AVS18','la même page')}. On y lit les noms de ses parents, Michel Müller et Barbe Houvig. Ce sont aussi ceux de Marie. Même village de naissance, Puttelange. En inscrivant Marie au lieu de Marguerite, on avait très probablement donné à la veuve le prénom de sa sœur. ${heritagePassage('quatremuller','Quatre naissances sous le nom de Huvig')} · ${heritagePassage('soeursmuller','Comparer les trois actes et retrouver Anna Merker')} · ${heritagePassage('temoindessin','Les trois frères sculpteurs')}.</p>
 <p class="h-digital">Johann, le premier mari de Marie, est né le 5 juin 1848. En remontant de quarante jours dans ${heritageLink('AVR1','le relevé des actes de Saint-Rémy')}, on trouve le mariage de ses parents. Et, à la même date, les deux mêmes noms de famille dans l’autre sens.</p>
 ${nocesAvre()}
 <p class="h-digital">${heritagePassage('neuffritz','Les neuf enfants Fritz')} · ${heritagePassage('troiscorbeil','Où sont restés les grands-parents ?')}</p>
 <h3 class="h-digital" id="heritage-paula" tabindex="-1">Les quatre prénoms de la mariée</h3>
 <p class="h-digital">Sarreguemines, le 30 septembre 1925. Il est six heures dix du soir. Sur cette branche possible d’Yvette, la fille de Marie Müller et de l’horloger Adam Merker épouse Charles Bund. L’officier d’état civil lui donne trois prénoms. Barbe, Madeleine, Paula.</p>
 <p class="h-digital">Descendez tout en bas de ${heritageLink('AVS33','la page du mariage')}, juste à droite de la signature de Charles. La jeune femme de vingt-huit ans y a mis un quatrième prénom.</p>
 <blockquote class="h-digital">«&nbsp;Pauline Bund née Merker&nbsp;»<cite>${heritageLink('AVS33','De la main de la mariée, acte n° 85')}</cite></blockquote>
 <p class="h-digital">Est-ce ainsi que l’appelaient ses sœurs&nbsp;? Dans le registre de sa naissance, en allemand, elle s’appelle Barbara Magdalena Paula. Et sur ${heritageLink('AVS36','la page de Charles')}, on retrouve les trois prénoms inscrits au mariage. Pour lire Pauline, il fallait la laisser signer.</p>
 <div class="h-register h-digital"><div><b>${heritageLink('AVS24','Marguerite Joséphine')}</b>2 avril 1896 – 25 avril 1992<br>96 ans et 23 jours</div><div><b>${heritageLink('AVS25','Barbe Madeleine Paula')}</b>3 août 1897 – 15 août 1993<br>96 ans et 12 jours</div></div>
 <p class="h-digital">Les deux sœurs ont eu 96 ans à seize mois et un jour d’intervalle. Elles sont nées et mortes à Sarreguemines. ${heritagePassage('paulinebund','Les deux vies dans les marges des registres')}.</p>
 <p class="h-digital">Leur mère aussi a laissé deux traces dans la table des décès. Une à son nom, ${heritageLink('AVS29','Marie Müller')}, l’autre à celui de ${heritageLink('AVS28','son mari')}. Le même numéro apparaît deux fois, le 132. Le 16 mai 1913, Adam lui-même vient ${heritageLink('AVS27','déclarer la mort de Marie')}, survenue la veille à sept heures du soir. Cinq ans plus tard, ${heritagePassage('deuxhorlogers','il signe au mariage de leur fille aînée')}.</p>
 <div class="h-digital">${heritageProof('Les deux sœurs et les signatures de la famille','AVS33 AVS24 MLE18 AVS25 ROS57 AVS36 AVS27 AVS31 AVS32')}</div>
 <h3 class="h-digital" id="heritage-marcus" tabindex="-1">Les grandes lettres au-dessus du marié</h3>
 <p class="h-digital">Au-dessus du nom de Marcus Mang, un ancêtre possible d’Yvette, le scribe grossit certaines lettres en plein mot. Dans le titre latin, le D et le I de <i lang="la">DIe</i> prennent presque toute la place. Le e final est minuscule.</p>
 <p class="h-digital">Essayez de lire ces lettres comme des chiffres romains. Rien qu’avec D et I, vous avez déjà 501.</p>
 <div class="h-digital">${datesWadgassen()}</div>
 <p class="h-digital">Pourquoi ces deux années&nbsp;? En 1901, Michael Tritz décrit ce registre. Le registre de Wadgassen a été ouvert en 1708. Pour les mariages, on a remonté le temps de quarante ans. Et le premier nom souligné sous le titre, sur la page de 1668, est celui de ${heritagePassage('umhausen','Marcus, qui épouse Maria Löw')}.</p>
 <p class="h-digital">Juste après son nom, on croit lire <i lang="de">von Umbhaußen</i>. D’Umhausen. Ouvrez ${heritageLink('SFT68','le registre de ce village du Tyrol')}. Page de droite, cinquième inscription. En avril 1640, on baptise un petit Marcus, fils de Philipp Mang et d’Elisabeth Santer. Au mariage en Sarre, on retrouve Philipp et Elisabeth. C’est très probablement le même garçon.</p>
 <p class="h-digital">Au baptême d’un des frères de Marcus, on croit lire un nom minuscule, Farst. Dix ans avant ce baptême, le hameau comptait deux maisons. ${heritagePassage('farst','Regarder le village depuis Farst')}.</p>
 ${paysageAvre('oetztal')}
 <p class="h-digital">Qu’a-t-il emporté de sa vallée&nbsp;? L’histoire de Werbeln situe son départ en 1664. Ni le baptême ni le mariage ne disent comment il a fait le voyage.</p>
 ${heritageProof('Les deux registres et le récit de Werbeln','MNG68 MNG71 MNG72 SFT68 SFB283 SFB260 SFW1')}
 <h3 class="h-digital" id="heritage-roue" tabindex="-1">Six balançoires et un tuyau sur le poêle</h3>
 <p class="h-digital">À Püttlingen, en Sarre, un petit garçon fait tourner une grande roue à la main. Dans les six balançoires, de petites poupées font le tour avec elle. L’enfant s’appelle Karl Rug. Il pourrait être un cousin éloigné d’Yvette.</p>
 <div class="h-digital">${roueRug()}</div>
 <p class="h-digital">Dans chacune des six maisons où Christian a vécu depuis son mariage, raconte Karl, son père avait un atelier. Chez les Rug, on garde tout ce qui peut encore servir. Les murs et les coffres suffisent à peine à ranger les outils. Du temps de Luisenthal, sa mère, Karoline, aidait à tenir les pièces.</p>
 <p class="h-digital">Pour les machines à vapeur, il y a un ennui. Les deux chaudières de Christian ne fournissent pas assez de vapeur. Alors on en pose une autre sur le poêle. Un long tuyau amène la vapeur jusqu’aux machines. Trop compliqué, trop dangereux pour un petit garçon. Karl préfère jouer à la main, surtout avec le moulin et la grande roue. C’est le moulin qu’il date de 1906.</p>
 <p class="h-digital">Vingt ans plus tard, ${heritagePassage('rouerug','deux lignes de l’annuaire')} les réunissent au numéro 24. Christian s’occupe toujours des machines. Karl, lui, se prépare à devenir pasteur.</p>
 ${heritageProof('Les souvenirs de Karl et les deux lignes de l’annuaire','RUG10 RUG9 RUG27 RUG26 RUGS1 RUG1 RUGA4')}
 <h3 class="h-digital" id="heritage-coffre" tabindex="-1">Il suffit de dire «&nbsp;du pain de boulanger&nbsp;»</h3>
 <p class="h-digital">Christian Rug, un cousin possible du côté d’Yvette, a gardé un souvenir très précis de sa grand-mère. Chez elle, à Völklingen, les enfants grimpent sur un coffre et soulèvent un coin du rideau du lit. Katharina Elisabeth les attend.</p>
 <p class="h-digital">«&nbsp;Kss, kss&nbsp;!&nbsp;» C’est elle qui leur fait peur. Quand le jeu a assez duré, Katharina Elisabeth demande à sa fille de sortir du pain de boulanger. Aussitôt, les enfants dégagent le couvercle. Chez eux, ils ne mangent que le pain cuit à la maison.</p>
 <div class="h-digital">${chambreHuppert()}</div>
 <p class="h-digital">Christian a raconté la scène à son fils Karl. En la mettant par écrit, Karl précise qu’il a encore le coffre. Il porte la date de 1798, l’année où se serait mariée la mère de Katharina Elisabeth. ${heritagePassage('marrainerug','La marraine de Christian')} pourrait être Margaretha Forster, l’arrière-grand-mère d’Yvette.</p>
 <p class="h-digital">Le 5 octobre 1944, jour des 43 ans de Karl, les bombes détruisent à Sarrebruck des manuscrits du XVIIIᵉ siècle dont ${heritagePassage('cahiersrug','il avait pris le temps de faire des copies')}. On lui doit aussi le plan d’une chambre où des enfants jouaient à se faire peur.</p>
 ${heritageProof('Le récit de Christian, le portrait et les copies de Karl','RUG5 RUG4 RUG13 RUGS1 RUG1 RUGA3 RUGA7 RUGC')}
 <h3 class="h-digital" id="heritage-soeurs" tabindex="-1">Sept enfants, les mêmes quatre grands-parents</h3>
 <p class="h-digital">Maria Langenfeld, qui serait l’arrière-grand-mère d’Yvette, avait-elle une sœur prénommée Anna Maria&nbsp;? Chez les filles d’Anna Maria, le ${heritageLink('YIL6','livre des familles d’Illingen')} raconte une drôle d’histoire de cousins.</p>
 <p class="h-digital">Le 24 janvier 1887, Maria Hackenspiel épouse Martin Breier. Sa grande sœur Margaretha connaît déjà le marié. Cinq ans plus tôt, elle a épousé Anton, le frère de Martin. Les enfants des deux couples seront cousins germains deux fois, par leurs mères et par leurs pères.</p>
 <p class="h-digital">Sur les ${heritagePassage('hackenspiel','sept naissances à Göttelborn')}, cinq portent un nom qu’on peut encore déchiffrer sur la ${heritagePassage('cartegoettelborn','carte de 1907')}. On y reconnaît le nom de jeune fille des deux sœurs.</p>
 <p class="h-digital">Le dernier jour de 1903, Joseph, le fils aîné de Margaretha, épouse ${heritagePassage('nocesdecembre','la belle-fille d’Elisabeth, la troisième sœur')}. Le lendemain, la mariée fête ses vingt-quatre ans.</p>
 ${heritageProof('Deux sœurs, deux frères et le lieu-dit de Göttelborn','YIL1 YIL6 YIL7 YIL8 YIL9 YIL10 YIL11 YIL12 YIL31 YIL32')}
 ${heritageProof('Les deux écolières, le mariage et le magasin','ECO1 ECO2 ECO3 EV1 EMV4 MIN4 BR2 PP4 D W02 BR3 B W07 MAG PPM6 PPM34 PPM8 PPM9 PPM35 PP8 PPM29 ENT1 CIV28Y MAG3 BMP8 BR12 YFF1 BR26 WRF1 MD3 PPM11 PPM36 PPM12 WRF2 WRF3 PLU9 PLU10 PMH46 PLU17 PLU18 PPM16 PPM37 PP3')}
 </section>

 <section class="h-leaf" id="chapitre-2">
 ${heritageHead(2)}
 <div class="h-digital">${volLimoges()}</div>
 <p>Pour passer de la famille de Gérard à celle de Chantal, on peut rester à la même page du même journal. Page six, quatrième colonne. Il suffit de changer de numéro.</p>
 <div class="h-news">
 <div><h3>${heritageLink('BMP1','7 août 1936')}</h3><p>Le dimanche précédent, deux pigeons de Merlebach ont pris les deux premières places d’un concours depuis Bordeaux. Le journal donne la distance, 750 kilomètres, et le nom du propriétaire, «&nbsp;Breyer Guill.&nbsp;»</p></div>
 <div><h3>${heritageLink('LMP1','2 septembre 1936')}</h3><p>Un autre oiseau arrive à Merlebach. C’est la cigogne. Elle laisse une petite fille chez les Flauder, une autre chez les Thiry. Chez Émile Leydinger et Rose Walter, elle dépose un garçon.</p></div>
 </div>
 <p>Le dimanche du concours, c’était le 2 août. Le garçon est né le 30. Quatre dimanches tout juste entre les deux arrivées. L’éleveur porte le même nom que le père d’Yvette. Il manque encore de quoi assurer qu’il s’agit du même Guillaume.</p>
 <p class="h-digital">Chrétien Breyer serait un frère de Guillaume, le père d’Yvette. Il ${heritageLink('BRAD1','épouse Anne Adt à Freyming')} le 15 juin 1936. Le lendemain, à dix heures, les voilà à l’église du Hochwald. Anne travaille depuis des années chez les Hug. C’est dans leur maison que la famille du médecin-chef de l’hôpital a tenu à ${heritageLink('BADT1','fêter les noces')}, en tout petit comité.</p>
 <p class="h-digital">Le 18 juin, toujours en page six, le journal raconte comment la tempête a surpris les pigeons de Montluçon. Le lendemain du départ, au soir, ${heritageLink('BADT2','77 des 320 oiseaux sont rentrés')}. Le journal ne dit pas si un Breyer participait à ce vol.</p>
 <p class="h-digital">Un an avant le vol de Bordeaux, un Breyer de Merlebach était déjà troisième au départ de Verdun. Cette fois le prénom manque. Sur les dix premiers prix, ${heritagePassage('verdunbreyer','cinq reviennent à Merlebach')}, dont les trois premiers.</p>
 <p class="h-digital">Dans le palmarès de 1937, cherchez Breyer au départ de Neufchâteau. À la première place, Albert Porzio. À la deuxième, Guillaume Breyer. À la troisième, encore Breyer. À la quatrième, Porzio. Et à la cinquième, Breyer. ${heritagePassage('neufchateau','Les cinq prix se partagent entre deux hommes')}. Quant à la ${heritagePassage('volmoulins','coupe Steinhauer')}, c’est tout le club de Merlebach qui a gagné le droit de la garder.</p>
 <p class="h-digital">Deux ans plus tôt, à Merlebach, on pouvait voir cette cigogne ${heritagePassage('sagesfemmes','grandeur nature à l’Hôtel Moderne')}. Un petit garçon dans le bec, elle accueillait les invités venus fêter trois sages-femmes. L’une d’elles, Cécile Haag, habitait justement ${heritagePassage('colsonbour','rue de Forbach')}.</p>
 <p>Pour le garçon annoncé chez les Leydinger, il suffit d’attendre le ${heritageLink('LMP2','numéro du 6 septembre')}. Dans les dix-huit naissances du mois d’août, cherchez le troisième nom en partant de la fin, juste avant les deux petites filles. Vous y êtes.</p>
 <div class="h-name">Lucien Armand Leydinger</div>
 <h3 class="h-digital" id="heritage-meres" tabindex="-1">Où est Rose ?</h3>
 <p class="h-digital">Le doigt sur le nom de Lucien, remontez la colonne. Dix-huit bébés en août à Merlebach. Pour retrouver sa mère, il faut refermer le journal du 6 septembre et reprendre ${heritageLink('LMP1','celui du 2')}. Le garçon y est encore sans prénom, mais la cigogne a donné les deux noms de la maison. <strong>Leydinger-Walter.</strong></p>
 <figure class="h-digital h-86noms">
  <figcaption><strong>86 enfants, aucune mère nommée</strong>Dans ces cinq listes, le journal donne le père de 32 enfants. Chaque point représente un bébé, dans l’ordre de la page.</figcaption>
  <div class="h-86leg"><span><i></i>Aucun parent nommé</span><span><i class="h-pere"></i>Père indiqué</span><span><i class="h-ley"></i>Nom Leydinger</span></div>
  ${[
   // Dans l’ordre du journal, un caractère par enfant. P = père nommé, - = aucun parent.
   // En octobre 1937, M = mineur, m = second jumeau du même mineur, A = autre métier ou situation.
   ['LMF75A','5 au 31 déc. 1931','Émile René',10,'P'.repeat(15)+'-'+'P'.repeat(3)],
   ['LMF75B','1ᵉʳ avr. au 1ᵉʳ mai 1933','Anne Rose',12,'-'.repeat(20)],
   ['LMF75C','Mars 1935','Hélène',14,'-'.repeat(15)],
   ['LMF75D','Août 1936','Lucien Armand',16,'-'.repeat(18)],
   ['LMF75E','Oct. 1937','Hildegard Emilie',12,'MMmAAMMAMAMMMA']
  ].map(([source,mois,prenom,rang,liste])=>`<div class="h-86mois">
   <div>${heritageLink(source,mois)}<span>${prenom} · ${rang}/${liste.length}</span></div>
   <span class="h-86ligne" aria-hidden="true">${[...liste].map((c,i)=>`<i data-parent="${c}" class="${c==='-'?'':'h-pere'}${i+1===rang?' h-ley':''}"></i>`).join('')}</span>
   <span class="h-86lecture">Père indiqué pour ${liste.replaceAll('-','').length} enfants sur ${liste.length}.</span>
  </div>`).join('')}
  <figcaption>Ces cinq listes ont été choisies parce qu’on y lit « Leydinger ». Émile René et Anne Rose sont frère et sœur de Lucien. Hildegarde est probablement sa sœur. Pour Hélène, ${heritagePassage('meresmerlebach','la parenté reste à établir')}.</figcaption>
 </figure>
 <p class="h-digital">En octobre 1937, le journal va jusqu’à donner le métier ou la situation de treize pères. Huit sont mineurs. Et si vous comptez les enfants de mineurs, vous en trouverez neuf. Cherchez le mot <i lang="de">Zwillinge</i> à la ${heritageLink('LMF75E','deuxième place')}. Jean Baptiste et Pierre Laurent Clam sont jumeaux.</p>
 <p>En août 1938, à la ${heritageLink('JO3','page 9512 du Journal officiel')}, on retrouve Rose Walter sous son nom de naissance, avec son prénom et le nombre de ses enfants. Ils sont six. Elle reçoit la médaille de bronze de la Famille française. Pour retrouver la fête, il faut bien lire les deux colonnes voisines du 11 mai suivant. À Merlebach, la fête des mères est reportée. À Freyming, l’harmonie demande à ses musiciens de venir en uniforme à 9&nbsp;h&nbsp;30 pour répéter à l’école des garçons.</p>
 <p>Le dimanche 14 mai 1939, rendez-vous à onze heures, salle Gabrys. Au programme, les chants des écolières. Le ${heritageLink('LMP10','compte rendu')} nomme quatorze mères. Une reçoit l’argent. Parmi les treize noms du bronze, le huitième est celui de Mme Leydinger-Walter.</p>
 <figure class="h-medals">
  <div aria-hidden="true"><span>1</span>${Array.from({length:13},(_,i)=>`<span>${i+1}</span>`).join('')}</div>
  <figcaption>Une médaille d’argent et treize de bronze, dans l’ordre du journal. ${heritagePassage('medaillerose','Retrouver Rose à Freyming')}</figcaption>
 </figure>
 <p class="h-digital">On peut maintenant redonner ${heritagePassage('meresfreyming','un prénom aux quatorze mères')}. Juste avant Rose, il y a Catherine. Juste après, Christine. En reprenant les listes parues entre février 1938 et février 1939, on compte 75 enfants dans ces quatorze familles. Treize familles sont citées à Freyming. Une seule à Merlebach. C’est la ligne de Rose.</p>
 <p class="h-digital">Un peu plus bas dans la même colonne, le journal revient sur ${heritagePassage('harmoniefreyming','les uniformes de l’harmonie')}. Tous les musiciens n’en avaient pas. Les tenues disponibles étaient très usées.</p>
 <p class="h-digital">Neuf mois plus tôt, le samedi 13 août 1938, on trouvait Rose à la ${heritageLink('LMP8','page 5 du Messin')}. À la ${heritageLink('ASF2','page 7')}, on pouvait préparer son dimanche. À 14 heures, départ du Grand Prix des commerçants de Merlebach, avec signature obligatoire à la cantine de la mine. À 14 h 30, les joueurs de la réserve de l’AS Freyming devaient partir jouer à Béning. Un des joueurs portait le nom du mari d’Anne Walter, sœur possible de Rose. ${heritagePassage('asfreyming','Qui était le footballeur Mank ?')}</p>
 <p class="h-digital">Six ans après la fête, le journal imprime quatre fois le nom de Merlebach dans une liste de Lorrains en Norvège. Au bas de la ${heritageLink('LYG1','colonne du Messin')}, un nom qui pourrait être celui d’un frère de Rose. ${heritagePassage('alfred','Qui est cet Alfred Walter qui attend sa libération à Lyngdal ?')}</p>
 ${valleeLyngdal()}
 <p class="h-digital">À Rom, dans le secteur de Lyngdal, le même bâtiment abritait le réfectoire et le cinéma du camp. En 2019, la commune décrit ${heritageLink('LYG9','une maison des jeunes avec une salle de skate')}. Dans plusieurs pièces subsistent des ${heritageLink('LYG10','peintures murales')}. Lequel des cinq camps du secteur a accueilli Alfred&nbsp;? Le journal ne le précise pas.</p>
 ${heritageProof('Les concours, les cinq listes de naissances et la fête de Rose','LMF75A LMF75B LMF75C LMF75D LMF75E BMP1 BMP3 CIV28Y YKM6 YKM21 BR4 BR5 LMP1 LMP2 RFB7 RFB8 LY3 L9 JO3 LMP8 ASF2 ASF3 LMP20 LMP21 LMP9 LMP10 RFM1 RFM2 RFM3 RFM4 RFM5 RFM7')}
 <h3 class="h-digital" id="heritage-breyer1947" tabindex="-1">La médaille du garde de Merlebach</h3>
 <p class="h-digital">C’est peut-être le père d’Yvette. Ouvrez le <i>Journal officiel</i> du 15 octobre 1947 à la ${heritageLink('BJO1','page 227 M. O.')}. Troisième colonne, juste après Pierre Bretzner. On y lit deux lignes.</p>
 <blockquote class="h-digital">«&nbsp;M. Breyer (Guillaume), garde aux Houillères du bassin de Lorraine, à Merlebach.&nbsp;»</blockquote>
 <p class="h-digital">Pour savoir de quelle distinction il s’agit, il faut revenir au ${heritageLink('BJO2','sommaire du numéro')}. Ces pages sont réservées à la <strong>médaille d’honneur du travail</strong>.</p>
 <p class="h-digital">Jusqu’ici, notre arbre donnait 1940 pour la mort de Guillaume. Cette année venait d’un répertoire de familles. On cherche en vain son nom dans ${heritagePassage('decesguillaume','les tables de Freyming et de Merlebach')}. Sept ans plus tard, voici un Guillaume Breyer à Merlebach. Le père d’Yvette y était ${heritageLink('JBV2','mineur en 1927')}. Était-il devenu garde&nbsp;? La liste ne donne ni son âge ni la date d’une éventuelle remise. On garde la question ouverte.</p>
 <p class="h-digital">Et peut-être une deuxième médaille dans la fratrie. À Merlebach, cherchez ${heritageLink('JBM1','la colonne du milieu, page 62 F. F.')} du 16 janvier 1949. Entre deux autres femmes appelées Muller, voici <strong>Joséphine, née Breyer</strong>. Cinq enfants et la ${heritageLink('JBM2','médaille de bronze')} de la Famille française. Est-ce ${heritagePassage('bening','la jeune femme de Béning')} qui pourrait être la sœur de Guillaume&nbsp;? Le ${heritageLink('JBM3','décret du 27 décembre 1948')} ne donne ni son âge ni le prénom de son mari.</p>
 <p class="h-digital">Pour Paul, Catherine et Philippe, que l’on croit de la même fratrie que Guillaume, le <i>Journal officiel</i> livre un indice bien plus précis. Chacun a droit à sa date de naissance.</p>
 <figure class="h-digital h-teille">
  <table>
   <caption>Les Breyer · Trois décrets de naturalisation</caption>
   <thead><tr><th scope="col">Journal</th><th scope="col">Qui y figure</th><th scope="col">Où chercher</th></tr></thead>
   <tbody>
    <tr><td>1937</td><th scope="row">Paul et Zina</th><td>${heritageLink('BJO7','p. 5391')}</td></tr>
    <tr><td>1947</td><th scope="row">Catherine et Jacques</th><td>${heritageLink('BJO3','p. 9208')}</td></tr>
    <tr><td>1947</td><th scope="row">Philippe</th><td>${heritageLink('BJO8','p. 10694')}</td></tr>
   </tbody>
  </table>
  <figcaption>${heritagePassage('decretsbreyer','Trente et un jours')} séparent les deux décrets de 1947, signés le 10 septembre et le 11 octobre.</figcaption>
 </figure>
 <p class="h-digital">Ces quelques lignes départagent ${heritagePassage('cavallini','Zina et Dina')}, les deux prénoms qu’un journal avait donnés à la mariée de Paul. Une autre ligne dessine le chemin de l’exil. Suivez les ${heritagePassage('enfantscivray','trois enfants de Jacques')} dans l’ordre des naissances. <strong>Freyming, Freyming, puis Civray.</strong> Le 2 mai 1940, la petite Élisabeth naît dans la Vienne. À quelques kilomètres, sur la liste de ${heritagePassage('savigne','Savigné')}, on retrouve une Catherine et un Jacques Schneider venus de Moselle. Il faut rester prudent. Sur les mêmes pages, un autre duo porte ces deux noms.</p>
 ${heritageProof('Les Breyer, la médaille et les trois décrets','BJO1 BJO2 JBV2 DU4 MH8 BRE2 BRE3 BRE4 BRE5 BJO7 BJO3 BJO4 BJO5 BJO6 BJO8 BR37 BR38 BRR30 EVC416 EVC417 YKM29 YKM27 BREI2003')}
 <h3 class="h-digital" id="heritage-wussler" tabindex="-1">Les deux pères sont témoins</h3>
 <p class="h-digital">Sur une piste de Rose Walter, dont le lien avec ces familles de la Forêt-Noire reste à prouver, ouvrez ${heritageLink('MWU1','le registre de Gengenbach')}. En haut à gauche, le 30 janvier 1815 à dix heures du matin, Georg Wüßler épouse M. Anna Wüßler. Si vous étiez le curé, comment feriez-vous pour les distinguer&nbsp;?</p>
 <p class="h-digital">Il commence par les parents. Le père de Georg s’appelle Mathias Wüßler. La mère de Georg, Catharina Huber. Le père de la mariée, Heinrich Wüßler. Et sa mère&nbsp;? Agatha Wüßler. Sur les six personnes, une seule échappe au nom de Wüßler. Vient le moment d’inscrire les témoins. Le curé fait court. Les deux pères.</p>
 <p class="h-digital">Ce qui les distingue le mieux, c’est le nom de leur hameau. Lui vient de Mittelbach, elle de Schwärzenbach. C’est grâce à ce second nom qu’on reconnaît, six ans plus tard, ${heritagePassage('onclejakob','le probable frère de la mariée')}. Et pour voir comment le curé s’en sort quand deux femmes ont presque les mêmes prénoms, cherchez ${heritagePassage('deuxannamaria','la mère et la marraine du petit Michael')}.</p>
 <h3 class="h-digital" id="heritage-hebams" tabindex="-1"><span id="heritage-jacob" tabindex="-1">Le nom de la sage-femme</span></h3>
 <p class="h-digital">Le premier nom au bas de l’acte de naissance de Jacob Mohr, arrière-grand-père probable de Lucien, est celui d’une femme. Elle a assisté Elisabeth Mohr à Schwarzenholz le 3 juin 1858. Deux jours plus tard, à neuf heures du matin, c’est elle qui déclare le petit garçon à la mairie de Saarwellingen.</p>
 <p class="h-digital">On lit «&nbsp;Anna Maria&nbsp;». Puis une grande boucle descend sous la ligne. <strong>Et si c’était Gärtner&nbsp;?</strong> ${heritageLink('SWG28327','Roland Schober')} connaît justement une Anna Maria Gärtner, sage-femme au village. Sa propre fille, Elisabeth, aurait eu sept mois et un jour quand Jacob est né.</p>
 <p class="h-digital">Tout en bas de sa fiche, une note raconte comment on appelait ses descendants. «&nbsp;Hebams&nbsp;» ou «&nbsp;Hewams&nbsp;». En allemand, une sage-femme se dit <i>Hebamme</i>. Le métier de cette femme serait devenu le surnom de toute une famille.</p>
 <p class="h-digital">Et voici pourquoi on aimerait tant reconnaître sa signature. ${heritagePassage('manggartner','Sa mère s’appelait Elisabeth Mang')}. En suivant les Mang, on pourrait retrouver le tailleur Matthias, du côté d’Yvette. Une parente possible d’Yvette aurait donc aidé à mettre au monde un ancêtre probable de Lucien. Pour le vérifier, il nous manque notamment ${heritagePassage('hebams','une seconde signature')} et l’acte de mariage d’Elisabeth en 1827.</p>
 <p class="h-digital">Dans la marge de gauche, une autre main a ajouté trois lignes bleues. À quelques centimètres du nom de la sage-femme tient ${heritagePassage('livremohr','la fin de la vie de Jacob')}. Il avait 79 ans. Pour remonter d’une génération, c’est ${heritagePassage('mohrwolf','l’âge de sa mère')} qui nous donne du fil à retordre.</p>
 <p class="h-digital">La petite Elisabeth, celle de sept mois, aurait pour petite-fille ${heritageLink('SHZ1758','cette mariée au diadème')}. Le 17 octobre 1950, Paulina Wolf pose avec Josef Neu. Regardez la croix au-dessus du bouquet. Près de 65 ans plus tôt, on en distingue une aussi au cou de ${heritageLink('SHZ1828','Margaretha Löw, en robe sombre')}. Les deux photos sont conservées à la mairie. ${heritagePassage('noceswolf','Le mari de Margaretha serait le frère du grand-père de Paulina.')}</p>
 <p class="h-digital">La sœur d’Elisabeth, Maria, aurait eu une fille, Franziska. Sur ${heritageLink('SHZ1728','la photo de la maison associée à Franziska et à son mari')}, le cheval cache une partie de la porte. L’archive dit que c’était une boulangerie. En 1953, le maître boulanger du numéro 6 s’appelle ${heritagePassage('maisonlauer','Peter Lauer, comme le mari de Franziska')}. Un détail nous retient. Sur la fiche familiale, ce dernier est mineur.</p>
 <p class="h-digital">Pour retrouver le mari de Margaretha, il faut peut-être chercher parmi ${heritagePassage('volontairessarre','les pompiers du village')}. Dans la liste de 1896, descendez jusqu’au n°&nbsp;19. En chemin, arrêtez-vous au n°&nbsp;9. Ce volontaire de 71 ans pourrait être le beau-frère de la sage-femme.</p>
 <div class="h-digital">${pompiersSchwarzenholz()}
 ${heritageProof('Les pistes à vérifier, de la signature aux deux photographies','SM1858 SWG28327 SWG27991 SFB283 SF3833 SWG29638 SWG29635 SWG28502 SHZ1758 SHZ1828 SWG29617 SHZF SHZMAN SWG30035 SWG30106 SWG28720')}</div>
 <p class="h-digital">Dans la liste manuscrite, repérez aussi ${heritagePassage('portelance','le premier porte-lance')}. En Lorraine, un autre palmarès de la branche de Lucien nous ramène à Moyeuvre. ${heritagePassage('palmareswendel','Qui a reçu une médaille pour quarante ans de travail en 1939 ?')}</p>
 <h3 class="h-digital" id="heritage-elisabeth" tabindex="-1">Trois mariages en 272 jours</h3>
 <p class="h-digital">À Falck, sur une branche probable de Lucien, Pierre Leidinger, l’ouvrier des forges de Stiring, a une sœur prénommée Élisabeth. Pour assister à son mariage, rendez-vous à Sarreguemines le 23 décembre 1873. La ${heritageLink('BEX15','table des mariages')} indique le numéro 77.</p>
 <div class="h-register h-digital"><div><b>${heritageLink('BEX16','Ouvrir le n° 77')}</b>20 décembre<br>Hasserick et Bauer</div><div><b>${heritageLink('BEX13','Tourner la page · n° 78')}</b>23 décembre<br>Defesche et Leidinger</div></div>
 <p class="h-digital">C’est un autre mariage, célébré trois jours plus tôt. Tournez la page. Il est onze heures du matin. Élisabeth est là, ouvrière d’usine, vingt-deux ans. Le marié vient de Beauraing, en Belgique. Il s’appelle Henri Defesche et travaille dans la faïencerie. Ses parents ont donné leur accord devant un notaire à Beauraing, un mois plus tôt.</p>
 <p class="h-digital">Le père d’Élisabeth, lui aussi prénommé Pierre, est présent. C’est le charpentier de Falck. Au cours de la cérémonie, on lit ${heritageLink('GA2','l’acte de décès de Marguerite Gaudron')}, la mère de la mariée. Élisabeth avait deux ans lorsqu’elle l’a perdue.</p>
 <p class="h-digital">Tout au bas de ${heritageLink('BEX13','la page')}, les deux époux signent, chacun en commençant par son nom. «&nbsp;Defesche Henri&nbsp;», «&nbsp;Leidinger Elisabeth&nbsp;». En dessous, une seconde main trace le même nom. ${heritagePassage('deuxleidinger','Celle de son père.')}</p>
 <p class="h-digital"><strong>Entre les deux sœurs, il y a le mariage de leur frère.</strong> Le 12 février 1874, à Stiring-Wendel, ${heritageLink('LY27','Pierre Leidinger fils épouse Marguerite Schmitt')}. Retenez les deux noms. On va les retrouver en sens inverse.</p>
 <p class="h-digital">Le 21 septembre 1874, à dix heures, le charpentier revient à Sarreguemines. <strong>Anne Leidinger épouse Johann Georg Schmitt.</strong> Le troisième mariage de la fratrie en 272 jours. La petite sœur d’Élisabeth a vingt ans, elle est servante à Sarreguemines. ${heritageLink('ANNL1','Dans la marge du n° 76')}, l’officier a noté la présence du père et la date du décès de la mère. Anne avait alors dix-sept jours.</p>
 <p class="h-digital">Avant de descendre aux signatures, arrêtez-vous à la fin des bans. L’officier énumère ${heritagePassage('septdeces','sept extraits de décès')}. Un seul pour Anne. Les six autres concernent les parents et les grands-parents de Johann Georg. Dans ce long paragraphe en allemand, un mot revient ${heritagePassage('quatrejanviers','quatre fois, une pour chacun des grands-parents')}. <em lang="de">Januar</em>.</p>
 <p class="h-digital">Il y a donc deux mariages Leidinger et Schmitt en 1874. Pourtant, Johann Georg et Marguerite ont des parents différents. Descendez au bas de l’acte d’Anne. Après Schmitt, vous verrez deux fois Leidinger, côte à côte cette fois. ${heritagePassage('anneleidinger','Reconnaissez-vous la signature du charpentier ?')}</p>
 <p class="h-digital">Douze jours après les noces d’Anne, ${heritageLink('LF1','Marie naît à Stiring-Wendel')}. La petite fille porte le nom de Leidinger. C’est chez Marguerite et Pierre que la famille vient de s’agrandir.</p>
 <p class="h-digital">${heritagePassage('troisnoces','Les trois mariages et les deux familles Schmitt')} · ${heritagePassage('registredefesche','Comparer les cinq mariages, du 75 au 79')}</p>
 <h3 class="h-digital" id="heritage-beauraing" tabindex="-1">Était-ce notre Jules à la table des Degeimbre&nbsp;?</h3>
 <p class="h-digital">Sur cette branche probable de Lucien, Jules Defesche, petit-fils d’Élisabeth, avait dix-huit ans le soir où cinq enfants de Beauraing sont rentrés en courant, persuadés d’avoir vu la Vierge. C’était le 29 novembre 1932, le premier soir des apparitions de Beauraing. Un Jules Defesche figure dans deux récits de leur retour. On ignore encore si c’était bien lui.</p>
 <p class="h-digital">${heritageLink('BJD1','Vers six heures du soir')}, les enfants sont devant l’école des sœurs, route de Rochefort. Ils viennent chercher l’une des deux Gilberte à l’étude. Albert montre le pont du chemin de fer. C’est là, au-dessus du pont, qu’ils disent avoir vu une dame.</p>
 <p class="h-digital">Un récit les suit jusque chez les Degeimbre. ${heritageLink('BJD3','À table avec Germaine, la mère')}, il y a deux amis, Raymond Gobert et Jules Defesche. Les enfants arrivent tout rouges, à bout de souffle. Ils parlent tous à la fois.</p>
 <p class="h-digital">C’est ${heritageLink('BJD2','un souvenir attribué à Gilberte Degeimbre')}, neuf ans ce soir-là, qui donne à Jules un rôle dans la scène. Il fait une remarque ironique. Andrée, la grande sœur de Gilberte, a quatorze ans. Elle prend Jules à part et le prévient. S’il continue, elle lui donnera une gifle. On ne sait même pas ce qu’il a dit.</p>
 <p class="h-digital">Les deux récits sont tardifs. Aucun ne donne l’âge de Jules. ${heritageLink('BE2','Le fils d’Ernest Defesche et de Laure Blin')} est né à Beauraing le 9 avril 1914. La même date se retrouve ${heritageLink('BEX1','à Vouziers, en 2002')}. Dans ${heritageLink('BJD5','l’index de cette généalogie belge')}, une seule des 38 entrées au nom de Defesche porte le prénom Jules. Enlevez le <i>s</i> et trois hommes nés avant 1932 ont Jules pour premier prénom. Un quatrième le porte en second prénom. L’index est loin de recenser tout le village.</p>
 <p class="h-digital">Ce qui nous manque, c’est un détail qui le placerait dans cette pièce. Les ${heritagePassage('julesbeauraing','papiers de la commission de Namur et de Louis Wilmet')} en ont-ils gardé un&nbsp;?</p>
 <h3 class="h-digital" id="heritage-westernland" tabindex="-1">Les deux vagues du <i>Westernland</i></h3>
 <p class="h-digital">Sur une branche encore incertaine du côté de Lucien, un petit garçon de Lorraine nous a laissé le nom d’un bateau. Il avait presque trois ans quand il a traversé l’Atlantique. Il en avait vingt-neuf quand il a signé ${heritageLink('NYB2','ce papier à Boston')}.</p>
 <figure class="h-digital h-paquebot">
  <a href="${e(S.NYB10.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.paquebot)}" loading="lazy" width="450" height="286" alt="Le Westernland vu de profil, ses quatre mâts et ses deux cheminées."/></a>
  <figcaption>Le <i>Westernland</i> de la Red Star Line. ${heritageLink('NYB10','Carte postale non datée')}, Simplon Postcards, via Wikimedia Commons. Domaine public.</figcaption>
 </figure>
 <p class="h-digital">Samedi 27 novembre 1886. Le paquebot a quitté Anvers une semaine plus tôt. Sur la passerelle, le second officier voit une vague arriver sur sa droite. Une autre surgit à gauche. Dans ${heritageLink('NYB7','le journal de Chester')}, il raconte le moment où les deux se rejoignent devant lui. Il estime leur hauteur à près de quarante pieds. Douze mètres.</p>
 <p class="h-digital">Le pont avant s’effondre. Les ${heritageLink('NYB8','poutres d’acier se brisent')}. On transforme une cabine en hôpital. Le soir, à onze heures, on confie à la mer les corps de quatre marins. Le lendemain, ceux de deux passagers.</p>
 <p class="h-digital h-aero-clear">Le 2 décembre, à New York, ${heritageLink('MLD26','le capitaine Randle signe le registre')}. À la ligne 456, on lit le prénom que nous cherchions.</p>
 ${cinqDuWesternland()}
 <p class="h-digital">Quatorze lignes après August, une croix à côté de l’âge de Max Frank. À l’autre bout de la ligne, la date de sa mort, le 28 novembre. ${heritageLink('NYB11','Cinq pages plus tôt')}, la même date apparaît à côté du nom d’un enfant de dix ans. Ces deux croix nous ont permis de ${heritagePassage('tempete','vérifier le récit des journaux')}.</p>
 <p class="h-digital">Est-ce bien August Bruhmuller, le futur inventeur de Malden&nbsp;? Sa ${heritageLink('NYB3','demande de naturalisation')} donne Anvers, New York, décembre 1886. À une lettre près, le bateau aussi. Mais il y est écrit <i>Westerland</i> et la date d’arrivée tombe quatre jours trop tard. Quant à la ligne où l’on espérait lire Catherine, le prénom de sa mère, on déchiffre «&nbsp;Elisab.&nbsp;». Voilà pourquoi ces ${heritagePassage('augustboston','cinq lignes restent une piste')}. Rien ne nous dit où étaient les enfants quand les vagues ont frappé.</p>
 <p class="h-digital">Catherine, elle, a laissé deux chiffres au ${heritageLink('MLD15','recenseur de 1910')}. Onze enfants mis au monde. Neuf encore en vie. En Moselle, les relevés font apparaître ${heritageLink('BFL4','une petite Marie morte à Falck')} et ${heritageLink('BFL6','un décès au nom de Jean Guillaume à Moyeuvre')}. Si ces enfants sont bien les siens, le compte serait bon. La naissance d’un Frédéric que suggérait un index en 1892 reste introuvable.</p>
 <p class="h-digital">Un prénom nous ramène à la dernière des cinq lignes du bateau. À Moyeuvre, quinze mois après la naissance de ${heritageLink('BFL13','Johann Wilhelm')}, le mineur Wilhelm Brühmüller déclare que sa femme, Katharina Leidinger, vient de mettre au monde un garçon. Il était une heure du matin quand est né ${heritageLink('BFL14','Jacob, le 22 juin 1886')}. Le jour des deux vagues, il aurait eu <strong>cinq mois et cinq jours</strong>. L’âge d’un nourrisson, comme à la ligne 457. Mais à Malden, ${heritagePassage('enfantsfalck','deux recensements se contredisent')} sur son âge.</p>
 <h3 class="h-digital" id="heritage-togus" tabindex="-1">La date que la pierre avait gardée</h3>
 <p class="h-digital">Sur la piste encore incertaine de la famille de Lucien, une tombe nous attend dans le Maine. À ${heritageLink('TGS1','la rubrique de la naissance de Frank Jacob Bruhmuller')}, le cimetière américain de Togus affiche <i>Not Available</i>. Date inconnue.</p>
 <p class="h-digital">Un peu plus bas, ouvrez ${heritageLink('TGS2','la photographie de la stèle')}. Passez la croix, les trois lignes du nom, le grade, la compagnie. L’avant-dernière ligne se lit sans peine.</p>
 <p class="h-digital"><strong>June 22 1886.</strong> Le 22 juin 1886. Au jour près, la naissance de ${heritageLink('BFL14','Jacob Brühmüller à Moyeuvre')}, le fils de Katharina Leidinger.</p>
 <p class="h-digital">Il reste à ouvrir le registre des soldats du Maine. Lisez la deuxième ligne.</p>
 ${registreTogus()}
 <p class="h-digital"><i>Ausable, Mich.</i> Le registre du Maine fait naître le soldat dans le Michigan. La date et l’unité concordent avec la pierre. Et la ligne de démobilisation nous apprend que Francis portait aussi le prénom de <strong>Frank</strong>.</p>
 <p class="h-digital">Le Michigan, c’est justement là que ${heritageLink('MLD14','le recenseur de Malden')} fait naître les trois enfants qui suivent Jacob dans la liste. Pour Jacob lui-même, il a écrit Allemagne. En 1886, c’était bien le pays de Moyeuvre. Mais il a écrit aussi juin 1885. ${heritagePassage('frankjacob','Laquelle de ces lignes appartient au bébé du bateau')}&nbsp;? Pour en avoir le cœur net, il nous manque encore le nom des parents du soldat.</p>
 ${heritageProof('Le registre du Maine, la stèle et les deux recensements','TGS1 TGS2 TGS3 TGS6 BFL14 MLD14 MLD15 MLD17 MLD18 MLD27 TGS4 TGS5')}
 <h3 class="h-digital" id="heritage-august" tabindex="-1">Les 90 000 bouchons d’August</h3>
 <p class="h-digital">Sur la piste des Leydinger de Falck, on a rencontré un inventeur. Sa mère, Catherine, pourrait être la demi-sœur de Pierre Leidinger, l’ouvrier des forges de Stiring. En 1900, August Bruhmuller a seize ans. À Malden, près de Boston, le recenseur note qu’il travaille dans une fabrique de chaussures en caoutchouc. Dix ans plus tard, il travaille le bois dans une fabrique de brosses.</p>
 <p class="h-digital">Juillet 1944. À l’arsenal de Charlestown, August a une commande de 90&nbsp;000 bouchons en bois sur les bras. L’atelier en sort 300 par jour. À ce rythme, il faudrait 300 jours de travail. August imagine une lame qui descend le long d’un guide et taille le bouchon en cône d’un seul geste. La cadence monte à ${heritagePassage('atelieraugust','1 400 par jour')}. Sur le même chantier, deux de ses fils travaillent, l’un à la peinture, l’autre à la tôlerie. ${heritagePassage('deuxateliers','Six ans plus tard, on croit reconnaître Harold et Joseph.')}</p>
 <p class="h-digital">Et son frère Julius&nbsp;? En 1910, il est bijoutier. On le retrouve des années plus tard à la tête d’un ${heritagePassage('royalvictoria','hôtel aux Bahamas')}. Sur son certificat de décès à New York, à la case 15, le nom de sa mère est tapé à la machine. <strong>Catherine Lidenger.</strong> Et qui a fourni les renseignements&nbsp;? Deux cases plus bas, un mot, «&nbsp;Patient&nbsp;». C’est Julius lui-même que le document désigne.</p>
 <p class="h-digital">Trois ans plus tard, dans le journal de Malden, pour le décès de William, le frère de Julius, on lit ${heritagePassage('malden','«&nbsp;Ledinger&nbsp;»')}. Le ${heritageLink('BFL1','relevé du mariage de 1879 à Falck')} correspond aux noms des époux et des parents attendus. Il nous reste à lire l’acte.</p>
 ${heritageProof('La famille de Malden, la commande de l’arsenal et l’hôtel de Nassau','MLD19 MLD20 MLD17 MLD22 MLD18 MLD14 MLD15 MLD16 MLD24 MV32')}
 <h3 class="h-digital" id="heritage-frances" tabindex="-1">Le petit garçon du 12 Silver Street</h3>
 <p class="h-digital">À Malden, dans le Massachusetts, sur une branche qui pourrait rejoindre celle de Lucien, on connaissait Frances et le petit William, son fils présumé. On les avait trouvés côte à côte dans le ${heritageLink('MLD89','recensement de 1920')}. Il a fallu remonter six ans en arrière et lire, entre les nouvelles de la famille Walsh et celles des scouts, le petit paragraphe que voici.</p>
 <figure class="h-digital h-francis h-silver">
  <a href="${e(S.FWB1.url)}" target="_blank" rel="noopener noreferrer">${img('maldenFrancis','Francis William Bruhmuller, fils de Wm H et de Frances Wall Bruhmuller. Le journal rapporte son décès et ses obsèques.','width="854" height="426" loading="lazy"')}</a>
  <figcaption>${heritageLink('FWB1','Malden Evening News, 26 octobre 1914, page 6')} · Rubrique «&nbsp;Maplewood&nbsp;», cinquième colonne. Microfilm de la bibliothèque de Malden.</figcaption>
 </figure>
 <p class="h-digital"><strong>Francis William.</strong> Une seule lettre distingue son premier prénom de celui de sa mère, Frances. Le samedi 24 octobre, après quelques jours de diphtérie, il meurt à l’hôpital. Il a deux ans et cinq mois, écrit le journal. Le dimanche, ses obsèques ont lieu à la maison, au 12 Silver Street. À Holy Cross, le révérend Holland de la paroisse Saint-Joseph officie au bord de la tombe.</p>
 <p class="h-digital">La ${heritageLink('FWB2','fiche de Frances sur FamilySearch')} la dit mère des deux garçons. Si cette parenté se confirme, William avait <strong>58 jours</strong> quand son grand frère est mort. Le ${heritageLink('BVA1','fichier des anciens combattants')} et ${heritageLink('MLD92','sa fiche familiale')} donnent le 27 août 1914 pour sa naissance. Une lettre invite à la prudence. Le journal imprime H après le prénom du père, là où l’on attendait un N. Et la mère est appelée Wall, ailleurs Whall. ${heritagePassage('franciswilliam','Les deux actes de naissance à comparer')}</p>
 <p class="h-digital">Treize ans plus tard, le nom de Frances réapparaît peut-être dans l’État voisin du Rhode Island. Lisez la ligne du milieu dans l’index des mariages de Providence, d’abord à la lettre B, puis à la lettre A.</p>
 <figure class="h-double-entry h-digital h-providence">
  <a href="${e(S.FWB3.url)}" target="_blank" rel="noopener noreferrer">Page 130 · Frances G. Bruhmuller ${img('providenceFrances','Bruhmuller Frances G et Harry E Anderson, 17 août 1927, volume 33, page 135.','width="1849" height="164" loading="lazy"')}</a>
  <a href="${e(S.FWB4.url)}" target="_blank" rel="noopener noreferrer">Page 22 · Harry E. Anderson ${img('providenceHarry','Anderson Harry E et Frances G Bruhmuller, 17 août 1927, volume 33, page 135.','width="1850" height="165" loading="lazy"')}</a>
  <details>
   <summary>Lire les deux lignes en gros caractères</summary>
   <div lang="en"><b>Bruhmuller Frances G</b> and Harry E Anderson<br>Aug 17 1927 … 33&nbsp;: 135</div>
   <div lang="en"><b>Anderson Harry E</b> and Frances G Bruhmuller<br>Aug 17 1927 … 33&nbsp;: 135</div>
  </details>
  <figcaption>Providence, index des mariages de 1921 à 1930, publié en 1932. Library of Congress.</figcaption>
 </figure>
 <p class="h-digital">Les époux changent de place. À droite, les deux nombres restent les mêmes. Ils renvoient à <strong>un seul mariage</strong>, celui du 17 août 1927, ${heritageLink('FWB6','volume 33, page 135')}. Même avec le livre ouvert, on aurait tort de situer la cérémonie à Providence. Cette année-là, ${heritageLink('FWB5','455 des 2 679 mariages enregistrés')} par la ville, soit 17&nbsp;%, ont été célébrés ailleurs.</p>
 <p class="h-digital">En 1940, à Boston, ${heritagePassage('pensionboston','William, le père présumé, se dit divorcé')}. Pour savoir si la mariée de 1927 était bien ${heritagePassage('francesanderson','la mère de Francis William')}, on espère retrouver dans l’acte les noms de ses propres parents.</p>
 <div class="h-digital">${heritageProof('Le journal, les deux garçons et les pages de Providence','FWB1 MLD1 MLD89 FWB2 MLD92 BVA1 MLD18 FWB3 FWB4 FWB5 FWB6 MLD111')}</div>
 <h3 class="h-digital" id="heritage-cravates" tabindex="-1">Qui repassait les cravates à Malden&nbsp;?</h3>
 <p class="h-digital">À Malden, sur une branche possible de Lucien, ouvrez le recensement de janvier 1920. Entre deux William, vous trouverez Frances. Elle a vingt-huit ans. Le premier William est vraisemblablement son mari, le second a cinq ans. Et elle, que fait-elle de ses journées&nbsp;?</p>
 <p class="h-digital">Choisissez l’une des trois femmes pour suivre sa ligne d’un bout à l’autre de la page. À gauche, le recenseur note le lien avec Catherine, qui tient la maison. À droite, il écrit le métier.</p>
 ${atelierDeFrances()}
 <p class="h-digital">Deux fois, la même mention, <i>Necktie shop</i>. ${heritagePassage('ateliercravates','Frances et Josephine')} connaissent les cravates par cœur. On aimerait savoir si l’une dirigeait l’atelier où l’autre tenait le fer. La feuille ne donne aucun nom d’entreprise.</p>
 <p class="h-digital">Ligne 21, Anna, la sœur de Josephine, tient les comptes d’un bureau. Trente ans plus tard, on pourrait la perdre de vue. Les journaux l’appellent désormais «&nbsp;Mrs Roger Vint&nbsp;». ${heritagePassage('annavint','Comment retrouver Anna derrière le prénom de son mari&nbsp;?')}</p>
 <figure class="h-double-entry h-digital h-vint">
  <a href="${e(S.VNT2.url)}" target="_blank" rel="noopener noreferrer">Les noms · Lignes 19 et 20 ${img('vintNoms','Un prénom biffé, Roger réécrit au-dessus, puis Anna, épouse, cinquante ans.','width="1513" height="131" loading="lazy"')}</a>
  <a href="${e(S.VNT3.url)}" target="_blank" rel="noopener noreferrer">Le travail · Les mêmes lignes ${img('vintMetier','Sur la première ligne, 40 heures et le métier de secrétaire à la Grande Loge. Sur la deuxième, H pour la tenue du foyer.','width="1960" height="134" loading="lazy"')}</a>
  <figcaption>Au 70 Cedar Street, c’est le prénom de Roger qu’il a fallu réécrire. Celui d’Anna se lit juste en dessous. ${heritageLink('VNT1','Recensement américain de 1950')}, Malden, district 23-28, feuille 16, foyer 174. Archives nationales des États-Unis.</figcaption>
 </figure>
 <p class="h-digital">Les quarante heures de la première ligne sont celles de Roger. Il est secrétaire auprès des grands maîtres de la Grande Loge du Massachusetts. Le 22 septembre 1961, à Boston, l’un d’eux lui remet ${heritagePassage('medaillevint','la médaille Henry Price')}. Sur la seconde ligne, un H pour la tenue du foyer. Pour Anna, la case des heures reste vide.</p>
 <p class="h-digital">À Boston, en 1940, ${heritagePassage('pensionboston','une croix minuscule après William')} nous apprend qui a répondu aux questions du recenseur.</p>
 ${heritageProof('Les trois femmes de Broadway, la médaille et la petite croix de Boston','VNT1 VNT2 VNT3 VNT9 MLD17 MLD20 MLD21 MLD1 MLD89 MLD90 MLD91 MLD111 MLD112 MLD113 MLD18 MLD30 MV32')}
 <h3 class="h-digital" id="heritage-prince" tabindex="-1">Le marin qui sautait en parachute avec son chien</h3>
 <p class="h-digital">Si ${heritagePassage('malden','Catherine de Malden')} est bien Anne Catherine Leidinger de Falck, on tient peut-être un cousin de Lucien aux États-Unis. Il s’appelle Bill. ${heritageLink('MLD109','Ouvrez la page 7 et regardez la photo du bas')}. Juin 1967, à Little Creek. Un berger allemand galope dans l’herbe. À l’autre bout de la laisse, un homme en treillis, penché en avant, sourit. Ils rentrent de six mois dans le delta du Mékong.</p>
 <p class="h-digital">Prince a quatre ans. La police de Norfolk l’a confié aux nageurs de combat de la marine américaine. Il suit Bill à peu près partout. Mais pour sauter d’un avion, le berger a ses réserves. Bill ${heritageLink('MLD108','raconte au journaliste Orr Kelly')} qu’il fallait lui mettre une muselière. Une fois dans les airs, il lui parlait. Prince se calmait.</p>
 <p class="h-digital">Comment passe-t-on de Catherine à Bill&nbsp;? Dans ${heritageLink('MLD18','le journal de Malden du 8 avril 1941')}, à la mort du fils de Catherine, quelques lignes suffisent pour réunir ${heritagePassage('troiswilliam','trois William N. Bruhmuller')}. Le défunt, son fils <i>Jr</i> et un petit-fils <i>3rd</i>. Le nom complet de ${heritagePassage('billprince','Bill')} est William N. Bruhmuller III. Né à Malden le 10 août 1935, il avait alors cinq ans. Il nous manque son acte de naissance pour confirmer le nom de ses parents.</p>
 <p class="h-digital">À dix-sept ans, Bill s’engage dans la marine. En novembre 1954, il reçoit son diplôme de nageur de combat. Il est l’un des rares à avoir terminé la formation.</p>
 ${promotionDeBill()}
 <p class="h-digital">En 1958, la marine prête ${heritageLink('MLD103','douze plongeurs à un laboratoire de l’armée de l’air')}. Dans la ${heritageLink('MLD102','liste du capitaine Olson')}, le quatrième nom du premier groupe est celui de Bill. Parmi les épreuves, les deux pieds dans une bassine d’eau glacée pendant ${heritagePassage('septminutes','sept minutes')}. À quoi bon éprouver ainsi des hommes qui passent leur vie dans l’eau&nbsp;?</p>
 <p class="h-digital">Sur la couverture du rapport de 1959, on lit <i>Project Mercury</i>. Les ${heritagePassage('plongeurs','trois groupes de quatre plongeurs')} ont aidé à mettre au point les épreuves de sélection des premiers astronautes américains. En avril 1959, la NASA présente les ${heritageLink('MLD110','sept pilotes retenus')}.</p>
 <p class="h-digital">En 1962, Bill fait partie des tout premiers membres de la SEAL Team Two. Sur la liste de la Navy Divers Association, on lit ${heritagePassage('deuxpurplehearts','deux Purple Hearts')} à côté de son nom. Cette décoration distingue les militaires blessés au combat.</p>
 <figure class="h-digital h-pourpre">
  <a href="${e(S.MLD115.url)}" target="_blank" rel="noopener noreferrer">${img('purpleHeart1943','Deux photographies de la Purple Heart et de son ruban, sur une même planche datée du 16 avril 1943.','width="1024" height="864" loading="lazy"')}</a>
  <figcaption>Le modèle de la décoration, photographié en 1943. Les deux vues précèdent de vingt-quatre ans le retour de Bill et Prince. ${heritageLink('MLD114','Archives nationales des États-Unis, Coast Guard, 26-G-04-16-43(2)')}.</figcaption>
 </figure>
 <p class="h-digital">Revenez ${heritageLink('MLD109','à la photographie du haut de la page 7')}. Cette fois, Bill est en uniforme, casquette blanche. Il tient la laisse de Prince à deux mains, avec des gants blancs.</p>
 ${heritageProof('Du journal de Malden aux deux photographies de Little Creek','MLD18 MLD92 MLD98 MLD101 MLD99 MLD100 MLD102 MLD103 MLD104 MLD105 MLD106 MLD107 MLD110 MLD108 MLD109 MLD114 MLD115')}
 <h3 class="h-digital" id="heritage-janet" tabindex="-1">Les six invaincues de Malden</h3>
 <p class="h-digital">Sur la piste américaine de Lucien, encore à confirmer, voici Jan. Pour faire connaissance, ouvrez ${heritageLink('MLD56','l’album du lycée de Malden de 1931')}. C’est elle, en bas à gauche. Sous le nom de Janet Anne Bruhmuller, ses camarades ont trouvé le moyen de la décrire en une ligne. «&nbsp;Janet et le basket sont inséparables.&nbsp;»</p>
 <p class="h-digital">Le lycée vient de lancer des matchs entre les classes. Chez les filles de dernière année, ${heritageLink('MLD57','le compte rendu sportif')} tient en quelques lignes. Six noms, dont celui de Janet, et une équipe qui a gagné tous ses matchs jusque-là. Pas un score. Six pages plus loin, on retrouve Janet au cercle En Ka. Avec les autres filles, elle a économisé pour donner ${heritageLink('MLD58','un bal le lendemain de Noël')}.</p>
 <p class="h-digital">Neuf ans après l’album de classe, une transcription envoie Janet travailler dans une ${heritageLink('MTU6','confiserie')}. Saurez-vous repérer les deux chiffres qui changent son histoire&nbsp;?</p>
 <figure class="h-digital h-ligne1940">
  <a href="${e(S.MTU1.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.janetLigne)}" width="1440" height="120" loading="lazy" alt="Ligne de Janet, 42 heures, Secretary, Casualty Ins. puis 236 et 80 au crayon."></a>
  <figcaption>Malden, 1940 · ligne 24. NARA, T627/1609, vue 482, extrait.</figcaption>
 </figure>
 <p class="h-digital">À droite de 236, le code des secrétaires, on lit <strong>80</strong>. Dans la ${heritageLink('MTU4','colonne des codes de 1940')}, 080 désigne les assurances. Voilà qui aide à lire les deux mots de la colonne voisine, <i lang="en">Casualty Ins.</i> Janet travaille ${heritagePassage('janetassurances','dans les assurances')}. Cette semaine-là, elle a fait quarante-deux heures.</p>
 <p class="h-digital">En 1950, on croit retrouver Jan sous le nom de Janet Hoffman. Cette fois, le recenseur veut savoir comment chacun a passé la semaine. Regardez la dernière case à droite, juste sous le 84.</p>
 ${semaineHoffman()}
 <p class="h-digital">Comment passer de Bruhmuller à Hoffman&nbsp;? En 1959, ${heritageLink('MLD20','l’avis de décès d’August')} nomme sa fille Janet et donne l’adresse où vit le couple en 1950. Un détail résiste. Le ${heritageLink('NYB3','27 mai 1913 donné par son père')} confirme la date de ${heritageLink('MLD70','l’arbre familial')}. Elle aurait donc eu 36 ans au recensement, où l’on en lit 37. ${heritagePassage('semainehoffman','Il reste à vérifier le mariage')} pour être sûrs d’avoir retrouvé notre joueuse.</p>
 <p class="h-digital">Et son frère Joe&nbsp;? En 1935, les élèves l’ont ${heritageLink('MLD62','imaginé rescapé d’un naufrage')} au large de Revere, en compagnie d’une championne de golf. Tout le récit est ${heritageLink('MLD61','une fiction de la promotion')}. À côté de ${heritageLink('MLD59','son portrait de 1935')}, on lit son projet, construire des bateaux. Un an plus tard, ${heritagePassage('deuxjoe','il revient sans photo')}. Ses camarades disent qu’il déborde d’électricité dès qu’on lui parle de basket.</p>
 ${heritageProof('Les portraits, les rencontres du lycée et la famille de Janet','MLD56 MLD57 MLD58 MLD20 MLD70 MLD65 MLD66 MLD69 MLD67 MLD34 MLD59 MLD60 MLD61 MLD62 MLD63 MLD64 MLD68 MTU1 MTU4 MTU5 MTU6 MLD112')}
 <h3 class="h-digital" id="heritage-tramway" tabindex="-1">Le grand-père de l’étage au-dessus</h3>
 <p class="h-digital">À cinq ans, Kenneth Bruhmuller a pour grand-père August, l’homme qui a inventé l’outil qui taille les bouchons. La mère d’August, Catherine, pourrait être ${heritagePassage('malden','Anne Catherine Leidinger de Falck')}, du côté de Lucien. Pour trouver l’autre grand-père de Kenneth, il suffit de monter l’escalier.</p>
 <p class="h-digital">Dix ans avant la visite du recenseur chez Ken, son grand-père maternel a déjà répondu pour les huit personnes de son foyer. Dans le registre de 1940, une ligne nous emmène au bord de la mer. Delphine, la future mère de Ken, a travaillé au ${heritagePassage('delphineplage','comptoir d’un kiosque sur la plage')}.</p>
 <figure class="h-digital h-ligne1940">
  <a href="${e(S.MTU3.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.delphineLigne)}" width="2414" height="262" loading="lazy" alt="En haut, le métier de conducteur de tramway du père. Deux lignes plus bas, Counter Girl et Beach Stand."></a>
  <figcaption>Revere, 1940 · lignes 20 à 22. NARA, T627/1643, vue 583, extrait. Au bout de la ligne de Delphine, seize semaines travaillées en 1939 et 90 dollars de salaire.</figcaption>
 </figure>
 <p class="h-digital">En avril 1950, à Revere, près de Boston, le recenseur commence par le bas de la maison. Il écrit le nom de Joseph Bruhmuller, puis les prénoms de sa femme, Delphine, et de leur fils Kenneth. Quatre lignes après le premier Joseph en arrive un deuxième, Joseph Patenaude. À droite, sous la rubrique du métier, un mot anglais, «&nbsp;Operator&nbsp;».</p>
 <p class="h-digital">Soixante-deux ans plus tard, on lit la suite dans le ${heritageLink('MLD44','Revere Journal')}. Le voisin du dessus conduisait un tramway. C’est lui qui a transmis à Ken sa passion des tramways.</p>
 ${maisonRevere()}
 <p class="h-digital">Ken, lui, conduisait un autocar. Il faisait tous les jours la liaison entre Portland et Boston. À la fin des années 1990, il a même transporté les joueurs de baseball des Portland Sea Dogs. Sa fierté, raconte le journal.</p>
 <p class="h-digital">Et les tramways&nbsp;? Pendant des années, au musée de Kennebunkport, dans le Maine, Ken a été instructeur. Le petit garçon du rez-de-chaussée transmettait à son tour ce qu’il tenait de ${heritagePassage('tramwayken','son grand-père du dessus')}.</p>
 ${heritageProof('Deux étages à Revere et deux années au musée','MLD43 MLD44 MLD45 MLD46 MLD55 MLD20 MLD19 MLD18 MLD30 MTU3 MLD112')}
 <h3 class="h-digital" id="heritage-catherine" tabindex="-1">Les quatre sœurs de Malden</h3>
 <p class="h-digital">C’est encore une piste pour la famille de Lucien. Dans le ${heritageLink('MLD18','journal du 8 avril 1941')}, à Malden, près de Boston, quatre sœurs viennent de perdre leur frère William. On aimerait savoir comment elles s’appellent. Le journal répond Daniel, Roger, Charles et Frank.</p>
 <p class="h-digital">Ce sont les prénoms de leurs maris. Mais ${heritageLink('MLD17','trois ans plus tôt')}, à la mort de leur frère Julius, le même journal avait fait autrement. Il avait donné leurs quatre prénoms. Et, chaque fois, une adresse.</p>
 <p class="h-digital">Au 90 de Mountain Avenue, c’est Mary. Au 232 de Clifton Street, c’est Anna. Entre les deux articles, quatre feuilles d’avril 1940 nous rendent très probablement les quatre sœurs. Regardez la petite croix entourée à côté du prénom d’Anna. C’est elle qui a répondu aux questions. Josephine aussi.</p>
 ${ecoleMalden()}
 <p class="h-digital">Dix ans passent. Josephine et Catherine habitent toutes deux Salem Street. Leurs noms se suivent à une page d’écart dans le registre. Chacune a droit à une deuxième série de questions. Pour trouver les réponses, suivez le numéro entouré jusqu’au bas de la feuille.</p>
 ${ligneCatherine(false)}
 <figure class="h-double-entry h-digital">
  <a href="${e(S.MLD42.url)}" target="_blank" rel="noopener noreferrer">Catherine · Feuille 15, ligne 15 ${img('parentsCure','Germany et France. Douzième année, case Oui cochée.','width="580" height="89" loading="lazy"')}</a>
  <a href="${e(S.MSO5.url)}" target="_blank" rel="noopener noreferrer">Josephine · Feuille 16, ligne 1 ${img('etudesMasters','Germany et France après correction. Même mention S12 et même case Oui cochée.','width="580" height="126" loading="lazy"')}</a>
  <figcaption>Malden, avril 1950. Les deux lignes donnent les mêmes pays de naissance pour leurs parents. Puis vient la même réponse à la question sur l’école. Recensement fédéral, National Archives, district 23-73, ${heritageLink('MLD32','feuille 15')} et ${heritageLink('JMS5','feuille 16')}.</figcaption>
 </figure>
 <p class="h-digital"><strong>Les deux lignes disent S12 et «&nbsp;oui&nbsp;».</strong> Selon ${heritageLink('MLD33','les consignes de 1950')}, elles auraient achevé leur douzième année. Dix ans plus tôt, on lisait huit pour Catherine et neuf pour Josephine. Ont-elles repris le chemin de l’école à l’âge adulte&nbsp;? Ou quelqu’un a-t-il répondu à leur place&nbsp;? Pour le savoir, on cherche encore leurs noms dans les registres scolaires. ${heritagePassage('etudesmalden','Comparer les réponses ligne à ligne')}</p>
 <p class="h-digital">À cinq ans, Catherine figurait déjà dans ${heritageLink('MLD15','le recensement de 1910')}. À l’époque, la case de sa mère disait «&nbsp;Germany&nbsp;». En 1950, les agents doivent utiliser les frontières de leur temps. Si cette mère est bien née à Falck, le village est passé d’un pays à l’autre entre les deux enquêtes. On tient une explication possible. Pour son père, la mention du ${heritagePassage('frontierescure','Michigan en 1920')} reste une énigme.</p>
 <p class="h-digital">${heritagePassage('soeursmalden','Retrouver les quatre sœurs')} · ${heritagePassage('ethelparker','Deux Ethel au Québec')} · ${heritagePassage('ecolehatley','Dix mois d’école à Hatley')}</p>
 </section>

 <section class="h-leaf h-mine" id="chapitre-3">
 ${heritageHead(3,'lucien')}
 <figure class="h-landscape">${img('mine','Deux silhouettes devant le chevalement de la mine dans la lumière du matin','loading="lazy"')}<figcaption>Illustration. Les silhouettes sont imaginaires.</figcaption></figure>
 <p>Le garçon de la page six est devenu mineur, comme son père. Le mardi 10 avril, vers midi, Lucien et son camarade René Pfeiffer entendent la roche craquer. Ils se réfugient au fond de la galerie.</p>
 <ol class="h-clock">
 <li style="--h:2"><b>Midi</b><span>Derrière eux, la galerie s’effondre.</span></li>
 <li style="--h:13"><b>14 h</b><span>Deux hommes manquent à l’appel. Vers deux heures de l’après-midi, les mineurs qui les cherchent entendent des coups contre les conduites d’air. De l’autre côté, Lucien et René leur répondent.</span></li>
 <li style="--h:11"><b>3 h</b><span>En pleine nuit, les sauveteurs leur font passer du lait par la conduite d’eau. Les deux hommes voient arriver un liquide blanc. Faute de savoir ce que c’est, ils n’y touchent pas.</span></li>
 <li><b>13 h 55</b><span>Mercredi, retour au jour après près de vingt-six heures. Sur une photographie du journal, Lucien retrouve son frère. Lui aussi est mineur.</span></li>
 </ol>
 <p class="h-digital">Dix minutes avant de les voir, on savait déjà que les deux hommes buvaient du café. Le téléphone venait de l’annoncer. Vingt minutes après leur retour, ${heritagePassage('apresreumaux','leurs camarades sont encore en haut')}. L’équipe de quatorze heures refuse de descendre. Elle veut des garanties pour sa sécurité.</p>
 <p class="h-digital">Le lendemain, le ${heritageLink('R7','Luxemburger Wort')} imprime les noms de Lucien et de René. À plus de six cents mètres sous terre, les deux conduites ont tenu. On lit vingt-trois heures d’enfermement. Les horaires du Républicain Lorrain donnent près de vingt-six heures jusqu’à la surface. ${heritagePassage('pressemerlebach','Comparer les horaires')}</p>
 <p>Le Républicain Lorrain donne vingt-six ans à Lucien. La cigogne de la page six permet de refaire le calcul. Son anniversaire tombe en août. Ce mercredi-là, Lucien a encore vingt-cinq ans.</p>
 <p>C’est Nicolas, l’un de ses petits-enfants, qui l’a reconnu dans ${heritageLink('R1','ce récit du Républicain Lorrain')}. Pour retrouver les deux hommes à la sortie du puits, on peut aussi <button class="h-link" data-act="story">descendre avec eux pendant vingt-six heures</button>.</p>
 <div class="h-digital h-reumaux">
 <h3 id="heritage-lampes" tabindex="-1">Les trente-deux lampes de Reumaux</h3>
 <p>Le lundi 30 mars 1925, à Merlebach, tous les magasins sont fermés. ${heritageLink('PXR42','Même les réverbères portent le deuil')}. Au puits Reumaux, les familles entrent dans le hall où les mineurs viennent chercher leur paie. Les places de droite leur sont réservées. Sous la verrière, trente-deux cercueils de bois clair. Sur chacun, ${heritagePassage('lampesreumaux','une lampe de mineur allumée')}.</p>
 <p>Quatre jours plus tôt, la cage du puits est tombée. Parmi les morts, ${heritagePassage('puitsreumaux','Adolphe Lehmann et son fils Charles')}. Le drame a peut-être déjà touché la famille de Lucien, trente-sept ans avant son sauvetage. Françoise Wussler, la femme d’Adolphe, pourrait être une tante de Rose, la mère de Lucien.</p>
 ${photoLampes()}
 <p>Regardez en bas à droite du cliché, entre les grands cierges. Sur la lampe du premier rang, on voit même le crochet qui permettait de la suspendre. La photographie ne dit ni le nom des mineurs sous les fleurs ni combien de lampes brûlaient. Pour comprendre le décompte, revenons aux ${heritageLink('PXR34','journaux du lendemain')}.</p>
 <p>Dans la dépêche de Metz, datée de ce même lundi, on lit déjà cinquante-quatre morts. Pourquoi, alors, trente-deux lampes&nbsp;? ${heritageLink('PXR41','Un journal luxembourgeois donne la réponse')}. La veille des obsèques, vingt-deux des mineurs avaient été ramenés au pays.</p>
 <dl class="h-lampes" aria-label="Le décompte du 30 mars 1925">
 <div><dt>Cercueils dans le hall</dt><dd>32</dd></div>
 <div><dt>Corps déjà rapatriés</dt><dd>22</dd></div>
 <div><dt>Morts annoncés le 30 mars</dt><dd>54</dd></div>
 </dl>
 <p>Ce bilan est provisoire. ${heritagePassage('vingtdeuxretours','D’où venaient les vingt-deux autres mineurs&nbsp;?')}</p>
 <p>Pour retrouver les deux veuves Lehmann dans la liste des dons, il faut chercher leurs maris. À la ligne 10, Charles, marié à Élisabeth Zart depuis moins de dix mois le jour de l’accident. À la ligne 23, son père, Adolphe. ${heritagePassage('secourslehmann','Les deux lignes se terminent de la même façon')}. Un enfant. Six cents francs.</p>
 <p>Sur le ${heritagePassage('bilanreumaux','tableau du souvenir')} du 5 avril, un seul nom sépare le fils du père. C’est celui de Joseph Schnur. Lui aussi venait de Berghaupten.</p>
 <p>Et le gendre&nbsp;? Le 30 mars, ${heritageLink('PXR40','l’Obermosel-Zeitung')} annonce que les Lehmann ont perdu un père, un fils et un gendre. Le lendemain, ${heritageLink('PXR10','le Badischer Beobachter')} reprend presque mot pour mot la même nouvelle. On ne peut donc pas compter deux témoignages indépendants. ${heritagePassage('gendrelehmann','Le troisième homme reste à identifier.')}</p>
 </div>
 ${heritageProof('Le sauvetage de Lucien et les familles de 1925','R1 R2 R4 R7 R8 R9 R10 R11 R14 LY3 LMP2 L9 LMP5 PXR1 PXR3 PXR5 PXR7 PXR34 PXR35 PXR36 PXR37 ROL99586 ROL99580 ROL99579 ROL1925 PXR38 PXR39 PXR40 PXR41 PXR42 PXR10 PXR8 EXN14 LMW18 LMW19 LMW6 LMW26 BAW3 WUS2')}
 </section>

 <section class="h-leaf h-paint" id="chapitre-4">
 ${heritageHead(4,'valentin')}
 <figure class="h-altarpiece">
 ${heritagePhoto(24,'Saint Valentin, une palme à la main, au-dessus d’un malade dont un homme âgé tient le poignet')}
 <figcaption>Valentin Metzinger, <i>Saint Valentin</i>, vers 1733. Église de l’Annonciation, Ljubljana. ${heritageLink('MZ6','Wikimedia Commons')} · Domaine public.</figcaption>
 </figure>
 <p>En bas du tableau, un vieil homme serre le poignet d’un malade. Suivez son regard. Le saint à la palme s’appelle Valentin. Le peintre aussi.</p>
 <p>À Saint-Avold, le dimanche de Pâques 1699, on baptise les jumeaux, Valentin et Jean-Philippe Metzinger. Leur père est boucher. À la Charrue, l’hôtel que tient la famille, on peut mettre cent chevaux à l’écurie.</p>
 <p>Le fil qui mène à Willy passe peut-être par Marie Marguerite. Le généalogiste Philippe Pillet la donne pour sœur des jumeaux. Il reste à retrouver son baptême. Son mari, lui aussi, s’appelle Valentin.</p>
 <p>En octobre 1721, le père et la mère des jumeaux meurent à six jours d’intervalle. Lors de la vente des biens, Valentin est absent. Où est-il passé&nbsp;?</p>
 <p>Six ans plus tard, il refait surface dans un livre d’impôts de Ljubljana. Il y ouvre un atelier. Plus de 350 de ses huiles sont encore conservées en Slovénie et en Croatie.</p>
 <p>Le 9 mars 1759, Valentin signe son ${heritagePassage('testamentvalentin','testament')}. Il veut reposer en pleine terre, sans apparat. Il laisse dix florins à la maison des pauvres et demande à ses pensionnaires de suivre son cercueil.</p>
 <p class="h-digital">Valentin laisse cent ducats et d’autres espèces. Son neveu Jean et sa nièce Marie hériteront à parts égales. Il leur demande de placer en lieu sûr ce qui restera une fois les legs et les frais payés. Dans ${heritageLink('MZ19','la transcription du testament')}, page 123, celui qui tient la plume appelle le peintre <i>Menzinger</i>. Tournez la page. Sous la date, de sa propre main cette fois, il signe <i>Metzinger</i>.</p>
 <p>Le 12 mars, le registre des décès de Saint-Nicolas lui donne un <i>n</i> à la place du <i>t</i>. Menzinger. Et ${heritageLink('MZ14','au bas de la page 204')}, à cheval sur deux lignes, ces deux mots.</p>
 <blockquote lang="la">Pictor egregius<span lang="fr">Peintre éminent.</span></blockquote>
 <p>Revenez deux feuillets en arrière. Exactement au même endroit, tout en bas à gauche, on lit ${heritagePassage('annamariamenzinger','Anna Maria Menzingerin')}. Probablement sa femme. Les deux inscriptions sont séparées de 150 jours.</p>
 <p class="h-digital">Il reste une dernière page à tourner. Dans le livre des maisons de Ljubljana, tout en bas de la page 132, cherchez ${heritagePassage('jardinvalentin','une petite maison et un jardin')}. Sur une ligne, le nom du peintre. Juste dessous, en 1759, les deux noms du testament. Jean et Marie Melling sont devenus Janez et Marija.</p>
 <p class="h-digital">Dix ans plus tard, le 21 janvier, on baptise deux petites filles nées à douze heures d’intervalle. Dans les deux actes, on lit ${heritagePassage('mariemelling','le même nom de marraine')}. Serait-ce Marie&nbsp;? Un ${heritagePassage('nocesmelling','Jean-Baptiste Melling')}, fils de Nicolas, s’est marié dans cette paroisse en 1761. Serait-ce son frère&nbsp;? En rapprochant ${heritagePassage('baptemesmelling','quatre actes de baptême')}, on tombe sur une autre énigme. Qui est Maria Elisabeth&nbsp;?</p>
 <h3 class="h-digital" id="heritage-rosa" tabindex="-1">Sœur Rosa et l’abbaye épargnée</h3>
 <p class="h-digital">Dans une branche possible de la famille de Willy, il y a une jeune fille dont on connaît le visage. Une main sur la poitrine, elle nous regarde par-dessus son épaule. C’est Marie-Louise. Son père, Joseph Melling, lui a appris à peindre. C’est lui qui a fait ${heritageLink('MZ35','son portrait au pastel, page 39')}.</p>
 <p class="h-digital">Le 24 avril 1776, elle a treize ans. Son père doit expliquer à la margrave de Bade pourquoi elle attend toujours son tableau. Au bas de la page, il évoque ${heritageLink('MZ39','«&nbsp;mon inquiétude sur le sort de ma femme et de mes enfants&nbsp;»')}. Que deviendront-ils s’il meurt&nbsp;? Il faut ${heritageLink('MZ40','tourner la page')} pour lire son idée. Ouvrir ${heritagePassage('lettremelling','une école de dessin')} à Strasbourg.</p>
 <p class="h-digital">Vingt ans plus tard, le 4 juillet 1796, les troupes françaises entrent dans la vallée de Beuern. À l’abbaye de Lichtenthal, les religieuses restées sur place négocient pendant des semaines. Elles évitent le pillage. Pour savoir qui a laissé un récit de ces journées, il faut chercher un nom en tout petits caractères, ${heritageLink('MZ36','page 179, note 1471')}.</p>
 <p class="h-digital">${heritagePassage('soeurrosa','Sœur Rosa Melling')}. C’est la jeune fille du pastel. Elle a trente-trois ans. On lui doit aussi deux grandes peintures au parloir de l’abbaye. On ignore encore ce qu’elle a dit ou fait elle-même au cours des négociations.</p>
 <figure class="h-landscape h-digital">
 <a href="${e(S.MZ38.url)}" target="_blank" rel="noopener noreferrer">${img('lichtenthal','L’abbaye de Lichtenthal vue de la colline, avec un dessinateur à l’ombre d’un parasol au premier plan.','width="1212" height="1080" loading="lazy"')}</a>
 <figcaption>Tout en bas à gauche, un artiste travaille sous un parasol. Cette vue de l’abbaye paraît 37 ans après l’arrivée des troupes. ${heritageLink('MZ38','Lithographie de C. Guise, 1833')}, Generallandesarchiv Karlsruhe, J-B Lichtenthal 13, 2. Domaine public.</figcaption>
 </figure>
 <p class="h-digital">Et Willy dans tout ça&nbsp;? À Karlsruhe, une note de frais classée au nom de Joseph mentionne un couteau à couleur. La ligne suivante compte deux batz pour ${heritagePassage('ferblanc','«&nbsp;une petite machine de fer blanc&nbsp;»')}. On aimerait bien pouvoir la montrer au ferblantier de Merlebach.</p>
 <h3 id="heritage-trevisse" tabindex="-1">Le pinceau noir de Trévisse</h3>
 <p>Du côté de Lucien, une parenté encore à confirmer nous mène aux Schmitt de la vallée de l’Orne. Vers 1949, Charles peint son autoportrait à la peinture industrielle. Son fils Jean-Louis reçoit à Noël ses premiers tubes de peinture à l’huile. Vers quatorze ans, il peint le sien.</p>
 <p>Son frère Christian se souvient que l’école gardait les dessins de Jean-Louis aux murs. La ${heritageLink('VSO22','notice d’un film de 1982')} raconte un geste de l’artiste adulte. Un dessin à la plume apparaît à l’écran. La main de Jean-Louis entre dans le cadre. Avec un gros pinceau, il recouvre de noir son propre dessin. Il signe ses œuvres ${heritagePassage('trevisse','Trévisse')}.</p>
 ${heritageProof('Le tableau, les deux pages du registre et les Schmitt','MZ17 MZ6 MZ1 MZ2 MZ11 MZ4 MZ16 MZ14 MZ15 MZ18 MZ19 MZ20 MZ26 MZ30 VSO8 VSO9 VSO23 VSO22 VS99')}
 </section>

 <section class="h-leaf" id="chapitre-5">
 ${heritageHead(5)}
 <p>Willy et Yvette se marient le mercredi 27 août 1952. Rose et Émile, les parents de Lucien, un mercredi d’août eux aussi, en 1928. Dans l’arbre de la famille, un autre jour revient beaucoup plus souvent.</p>
 <figure class="h-calendar"><div class="h-data">${heritageChart(unions)}</div>
 <figcaption>Une date complète par couple de l’arbre d’ascendance, en calendrier grégorien. Les ${unions.length} couples comprennent des filiations hypothétiques.<span class="h-digital"> Décochez la case pour écarter les couples dont au moins une fiche porte un avertissement de filiation ou de chronologie.</span></figcaption></figure>
 <p class="h-digital">À elle seule, une question sur ${heritagePassage('josephine','les parents de Joséphine Sabine')} change la lecture du graphique. Sur les ${unions.length} couples mariés entre 1700 et 1999 qui y figurent, <strong>${viaJosephine} ne sont reliés à Nicolas que par elle</strong>. L’acte de naissance de 1867 permettrait de vérifier le premier lien de cette branche. Il resterait ensuite à contrôler les générations précédentes.</p>
 <p>De 1700 à 1799, on compte ${old[1]} mardis et seulement ${old[5]} samedis sur ${total(old)} mariages datés, toutes branches comprises. Au siècle suivant, on compte encore ${middle[1]} mardis sur ${total(middle)} dates. Et les vendredis&nbsp;?</p>
 <p>On en compte ${all[4]} parmi les ${unions.length} couples des trois siècles. Deux de ces vendredis relient une mère et sa fille.</p>
 <h3 id="heritage-maria" tabindex="-1">Quatre signatures et une correction dans la marge</h3>
 <p>À Merlebach, le vendredi 18 octobre 1872, Marie Dor épouse Pierre Muller. Leur fille Marguerite épouse Auguste Pieper à Sarreguemines le vendredi 8 février 1901. Sous la signature d’Auguste, elle écrit ${heritageLink('PSG2','« Margaretha Pieper geborene Müller »')}. À leur suite signent ${heritagePassage('organisteweber','un sacristain organiste et un aubergiste')}. Ce sont les noces des parents de Willy.</p>
 <p>Trois cent six jours plus tard, ${heritagePassage('signaturespieper','Auguste signe de nouveau')}. La veille, à dix heures du matin, Marguerite a mis au monde Maria, la grande sœur qui figure avec Willy sur la photo du magasin. Dans la ${heritageLink('PSG5','marge de son acte de naissance')}, quelqu’un a mis Sarreguemines entre parenthèses. Juste dessous, en français cette fois, on lit ${heritagePassage('mariabechtel','« lisez Mothern »')}. C’est là que Maria s’est mariée, un dimanche d’août 1921.</p>
 <figure class="maria-marge h-digital">
   <figcaption>Une vie en trois lignes <span>Sarreguemines · Acte n° 439</span></figcaption>
   <ol>
     <li><time datetime="1901-12-10">10 déc. 1901</time><div><b>Sarreguemines</b>À dix heures du matin naît Maria Margaretha. Son père la déclare le lendemain.</div></li>
     <li><time datetime="1921-08-21">21 août 1921</time><div><b>Mothern</b>À 19 ans, elle épouse Charles Bechtel. Le lieu du mariage est corrigé dans la marge.</div></li>
     <li><time datetime="1966-12-24">24 déc. 1966</time><div><b>Freyming</b>Elle meurt la veille de Noël, quatorze jours après ses 65 ans. Le tableau de famille lui en donnait 61.</div></li>
   </ol>
   <div>${heritageLink('PSG5','Lire l’acte et sa marge')} ${heritageLink('PSG6','Retrouver Maria dans la table')}</div>
 </figure>
 <p>Il y a même deux noces le mardi 12 février 1737. À Volmunster, le registre donne Nicolas Persem et Odile Klein. À Béning, des arbres de famille proposent cette même date pour Nicolas Muller et Anne Élisabeth Mohr. Si la seconde date se confirme, les deux Nicolas auront un autre point commun. Chacun a une fille prénommée Anne Élisabeth.</p>
 <p class="h-digital">Dans la branche présumée du père de Lucien, un tailleur de village nous a mis sur la piste d’une jeune femme. En Bavière, de 1652 à 1661, Mathias Fischer est quatre fois parrain chez les Sagstetter. Le 24 juillet 1667, un tailleur du même nom et du même village apparaît à une noce. Cette fois, regardez du côté de ${heritagePassage('evaneuhausen','la mariée, Eva, fille du pêcheur')}. Dans le registre de Neuhausen, son prénom tient en trois lettres, juste après « sponsa ».</p>
 <p class="h-digital">Dans une branche possible de Rose, à Berghaupten, deux frères se marient le même lundi à dix heures. Cinq ans plus tard, leur sœur et un autre frère font de même, à onze heures. En lisant les ${heritagePassage('cinqwalter','cinq actes de mariage de la fratrie')}, on découvre ce que les dix mariés avaient en commun. Tous avaient déjà perdu leur mère.</p>
 <p class="h-digital">En remontant la branche maternelle d’Yvette, on retrouve ${heritagePassage('deuxnocesanne','Anne Marguerite Pfeiffer à ses deux mariages')}. En 1702, le curé donne les noms de ses parents. En 1711, il la reconnaît à celui de son défunt mari. Aux deux noces, un témoin s’appelle Matthieu Piffer. Pour trouver le frère d’Anne Marguerite, il faut descendre jusqu’à la septième ligne d’un acte où le curé a marié ${heritagePassage('troisnocesschalbach','trois couples le même jour')}.</p>
 <p class="h-digital">Un relevé familial donne à Matthieu, qu’on appelle aussi Mathias, une date de naissance précise, le 29 avril 1685. Faites l’essai sur ${heritagePassage('jeanpierre1685','les quatre baptêmes de Weyer')}. Une seule fois le prêtre précise comment s’appelle l’enfant. Et ce jour-là, il s’appelle Jean Pierre.</p>
 <p>En épousant Guillaume Breyer, Marie Kupper, la mère d’Yvette, avait perdu la nationalité française. Le 5 janvier 1927, elle la retrouve le jour même où Guillaume l’obtient. En marge des ${heritagePassage('decrets','deux décrets')}, cherchez le même numéro, 15270 X 26. Le décret de Guillaume cite aussi une petite fille de deux ans, Juliette. Yvette naîtra l’année suivante. ${heritagePassage('juliettecreutzwald','Les actes de décès des deux sœurs')} donnent les mêmes parents.</p>
 <p class="h-digital">Allez maintenant à la ${heritageLink('JBV8','dernière feuille du décret de Guillaume')}. Tout en haut, une ligne manuscrite renvoie au traité de Versailles. Elle nous apprend qu’avant même ses dix-sept ans, Guillaume devait déjà avoir son domicile en Alsace-Lorraine. ${heritagePassage('foyerheerlen','Où vivait-il à neuf ans, quand sa petite sœur est née aux Pays-Bas ?')}</p>
 <h3 class="h-digital">Le 183 dans une cité de 24 logements</h3>
 <p class="h-digital">Un autre récit nous ramène chez les Trunzler de ${heritagePassage('maisonlorson','Friedrichweiler')}, dont le lien avec Yvette reste à établir. Au printemps 1945, Pierre Lorson rentre en Sarre. Il vient d’apprendre la mort de sa mère. Chez ${heritagePassage('retourlorson','sa sœur Marguerite Trunzler')}, il retrouve les visages de ses sœurs enfants dans ceux de ses neveux et de sa nièce. Le temps d’un instant, il a de nouveau dix ans.</p>
 <p class="h-digital">Le 27 février 1907, à cinq heures du matin, Josephine Sabine Trunzler, la grand-mère d’Yvette, met au monde Josephina Maria. À la ligne du numéro de maison, le secrétaire de Heerlen écrit en néerlandais «&nbsp;eenhonderd drie en tachtig&nbsp;». Cent quatre-vingt-trois. Pourtant, à Morgenster, il n’y a que vingt-quatre logements. En septembre, ${heritagePassage('morgenster','deux bébés nés le même jour')} donnent un indice. L’un naît au 181, l’autre au 176. Les trois numéros suivent sans doute l’ancien usage de Heerlen. On comptait les maisons à l’échelle de tout un quartier.</p>
 <p class="h-digital">Dans la plupart de ces maisons jumelles, il fallait longer le mur pour trouver la porte, tout au fond sur le côté. Après la moisson, les ${heritagePassage('pompesmorgenster','glaneuses de Morgenster')} portaient leur grain au moulin, puis leur farine à la coopérative pour en faire du pain. C’est un souvenir du quartier. On ignore si Josephine Sabine a fait ce chemin.</p>
 ${heritageProof('La naissance de Josephina et les maisons de Morgenster','MGS0 MGS25 MGS27 MGS29 MGS15 MGS30 MGS31')}
 ${heritageProof('Les jours de noce, les deux Nicolas et les décrets de 1927','WYP13 WYP14 WYP5 WYP2 CIV28Y CIV28J JBV8 ELC7 JBV3 JBV4 JBV1 JBV2 BR4 BR5 MD2 MD3 D BR3 B LY1 LY2 VH6 BG9 BG10 BG11 BG12')}
 </section>

 <section class="h-leaf h-last" id="chapitre-6">
 ${heritageHead(6)}
 <p>Gérard et Chantal, eux, ont choisi le samedi. À 16&nbsp;h&nbsp;15, toutes ces histoires tiennent dans les deux pages ouvertes d’un livret de famille.</p>
 <div class="h-register"><div><b>Les parents de Gérard</b>Frédéric Guillaume Nicolas Pieper<br>Marguerite Yvette Breyer</div><div><b>Les parents de Chantal</b>Lucien Armand Leydinger<br>Liliane Marguerite Crouvoisier</div></div>
 <p>Relisez les prénoms. Marguerite, c’est le premier d’Yvette et le deuxième de Liliane. Guillaume se cache au milieu de ceux de Willy. Son troisième prénom, Nicolas, est devenu le premier de l’aîné des enfants de Gérard et Chantal.</p>
 <p>Ce deuxième prénom de Liliane nous a évité de raconter trop vite une histoire. Sur la ${heritagePassage('convoi','liste du train n° 55')}, en novembre 1940, il y a une petite Liliane Crouvoisier, cinq ans. Son nom de famille tient en deux guillemets, sous ceux des voyageurs qui la précèdent. À Metz, on retrouve une enfant du même âge qui porte ce nom. Seulement, elle s’appelle Liliane Marie Adrienne. Rien ne permet encore de dire que la mère de Chantal était dans ce train.</p>
 <h3 class="h-digital" id="heritage-deuxmardis" tabindex="-1">Les deux mardis d’Élise et de Laurent</h3>
 <p class="h-digital">Le mardi ${heritageLink('CF61','22 mai 1923')}, à Riedseltz, Élise Hübsch, la mère présumée de Liliane, épouse Joseph Crouvoisier. Sept jours plus tard, à Paris, c’est au tour de son frère Laurent. Il est 11&nbsp;h&nbsp;40 quand Laurent se présente à la mairie du IVᵉ avec Alice, une jeune femme de chambre de vingt ans.</p>
 <p class="h-digital">Descendez tout en bas de leur acte. Laurent a signé petit. À côté, Alice attaque son nom par un grand H à boucles. Un arbre de famille l’appelait «&nbsp;Haniel&nbsp;». Elle signe <strong>Hamel</strong>.</p>
 <figure class="h-double-entry h-digital">
  <a href="${e(S.HPA1.url)}" target="_blank" rel="noopener noreferrer">Les mariés · Leurs deux signatures ${img('nocesParis','Les deux premières signatures se lisent Hubsch et Hamel.','width="303" height="88" style="max-width:303px" loading="lazy"')}</a>
  <a href="${e(S.HPA1.url)}" target="_blank" rel="noopener noreferrer">Marguerite Stubel · Mère de Laurent ${img('margueriteParis','Marguerite Stubel, sa veuve, cultivatrice, domiciliée à Riedseltz.','width="843" height="39" loading="lazy"')}</a>
  <a href="${e(S.HPA1.url)}" target="_blank" rel="noopener noreferrer">Marie Louise Letourneux · Mère d’Alice ${img('marielouiseParis','Marie Louise Letourneux, sa veuve, cultivatrice, domiciliée à Brecé.','width="871" height="37" loading="lazy"')}</a>
  <figcaption>Mariage Hubsch et Hamel, 29 mai 1923. Trois extraits du même acte, n° 590. Archives de Paris, 4M 274, feuillet 98, vue 8. Téléchargés le 31 décembre 2026, Licence Ouverte.</figcaption>
 </figure>
 <p class="h-digital">À cinq lignes d’intervalle, on lit deux fois les mêmes mots, «&nbsp;sa veuve, cultivatrice&nbsp;». Marguerite travaille la terre à Riedseltz, en Alsace. Marie Louise fait le même métier à Brecé, en Mayenne. Marie Louise a donné son consentement par acte authentique. À ${heritageLink('HPA2','Brecé, dans la marge du registre de naissance d’Alice')}, on retrouve le nom de Laurent et la date du mariage.</p>
 <p class="h-digital">Laurent a dû obtenir, lui aussi, une autorisation. Elle est datée du 8 mai et vient de la Garde républicaine. Dans la famille, on se souvenait de Joseph, le mari d’Élise, à cheval. Voici un deuxième garde républicain, ${heritagePassage('hubschlaurent','son frère')}.</p>
 <details class="h-proof h-digital"><summary>Laurent était-il lui aussi à cheval&nbsp;?</summary>
 <p>Le ${heritageLink('HPA4','Journal de Mulhouse du 13 juillet 1920')} publie 45 noms sous la rubrique des admissions dans la cavalerie de la Garde. Comptez les 19 premiers au bas de la deuxième colonne. Tout en haut de la suivante, entre Martin Hiebel et Charles Huser, le 21ᵉ est Laurent Hubsch, proposé par la compagnie du Bas-Rhin. Les hommes doivent rejoindre l’école de Strasbourg au plus tard le 16 juillet. Le nom, le département et le métier concordent. Faute de date de naissance dans la liste, l’identification reste très probable. Rien n’indique que les deux beaux-frères aient servi ensemble.</p></details>
 ${heritageProof('Deux mariages, un registre de naissance et le couple en 1926','CF61 CJ1 CH1 HPA1 HPA2 HPA3 HPA4 DIE31 H8')}
 <p>Et le père présumé de Liliane&nbsp;? Dans la famille, on se souvient de Joseph Jean-Baptiste, ${heritagePassage('garderepublicain','gendarme à cheval à Dieuze')}. Sur la ${heritagePassage('flandre1918','liste des prisonniers de 1918')}, cherchez la deuxième ligne. Un W a pris la place du U et du V. «&nbsp;Crowoisier&nbsp;». À droite, son village revient deux fois, là où il est né et là où vit sa famille. Geistkirch, c’est Juvelize.</p>
 <p class="h-digital">Pour retrouver sa ${heritageLink('ICR1','fiche à la Croix-Rouge')}, ouvrez le fichier à la lettre K. Entre Otto Krowke et Alfred Kroworsch, le nom de Joseph commence toujours par ${heritagePassage('crowoisier','un C')}.</p>
 <p class="h-digital">Remontez d’une ligne. Peter Coster, né à Metz, est prisonnier comme Joseph. La liste française est datée du 17 février 1919. Le 14 mars, les deux noms paraissent en Allemagne, à une page d’écart. Pour ${heritageLink('ICR15','Peter, devenu Koster')}, on lit encore «&nbsp;disparu&nbsp;». En haut de la ${heritageLink('ICR3','page suivante')}, sous le nom de Joseph, on lit «&nbsp;prisonnier&nbsp;».</p>
 <p class="h-digital">Quel régiment chercher pour Joseph&nbsp;? Les Français écrivent «&nbsp;45&nbsp;», les Prussiens «&nbsp;425&nbsp;». En haut de la liste française, un mot aide à trancher. Les prisonniers ont été capturés en ${heritageLink('ICR14','Flandre')}. Or, en octobre 1918, c’est là que se bat la division du ${heritageLink('JFL1','425ᵉ')}. Celle du 45ᵉ est du côté de ${heritageLink('JFL6','Saint-Quentin et de Wassigny')}. Tout en bas de la ${heritageLink('ICR3','colonne de gauche')}, Peter Hoffmann est le deuxième homme de la compagnie de Joseph. Son nom, sa date de naissance et son village nous conduisent à ${heritageLink('ICR28','une autre liste française')}. Pour Peter, les trois chiffres sont là. Le 425ᵉ reste le plus probable pour Joseph. Les ${heritageLink('ICR27','dates de capture de la liste de Peter')} ne permettent pas de préciser celle de Joseph.</p>
 <p class="h-digital">En mars 1931, Joseph déclare la naissance de sa fille ${heritagePassage('dieuzemarie','Marie-Thérèse')}. Le maire note son unité, le peloton 91. En mai 1930, les femmes de Dieuze avaient lancé une souscription pour offrir un fanion à ce ${heritageLink('GRM12','peloton à cheval')}. Les ${heritageLink('GRM13','sœurs de Lixheim')} avaient reçu la commande des broderies d’or.</p>
 <p class="h-digital">Le dimanche ${heritageLink('GRM30','25 mai 1930')}, tout est prévu pour 14&nbsp;h&nbsp;30. Le lendemain, ${heritageLink('GRM31','deux nouvelles se suivent')} dans <em>Le Messin</em>. Le mauvais temps a fait reporter la remise d’une semaine. Les gardes ont tout de même gagné au polo.</p>
 <p class="h-digital">Le dimanche suivant, le 1ᵉʳ juin d’après ce report, Mlle Michel tend le fanion au lieutenant Didiot. Il promet de bien le conserver. <em>La Marseillaise</em> retentit. Le peloton défile en grande tenue, fanion en tête. Et voici ${heritageLink('GRM14','le deuxième match')}. Quatre périodes de dix minutes. Cette fois, les dragons de Lunéville battent les gardes, huit à six.</p>
 <p class="h-digital">À Dieuze, en août 1932, les cors de chasse sonnent à la lisière du bois. Après une heure de polo, les cavaliers de la garde ont battu les dragons de Lunéville ${heritagePassage('polodieuze','six à un')}. En juillet 1933, les deux équipes se retrouvent. Six gardes croisent le sabre à cheval et Dieuze gagne encore. Le lendemain de Noël 1938, les trompettes alternent avec les danses des enfants. Les gardes font ${heritagePassage('noeldieuze','des tours de magie')}. À la fin de la matinée, 138 enfants reçoivent des jouets et des friandises. On ignore si Joseph a pris part à ces fêtes.</p>
 <details class="h-proof h-digital"><summary>Quarante hommes, trente-neuf chevaux. Qui n’avait pas de monture&nbsp;?</summary>
 <p>Le quarantième avait une camionnette. Dans un ${heritageLink('GRM28','peloton à cheval')}, le conducteur était le seul des quarante sous-officiers sans monture. À Vouziers, le garde ${heritageLink('GRM7','Pierre Tourteaux')} se souvenait qu’un homme dormait chaque nuit à l’écurie. Il veillait à ce que les chevaux ne se blessent en ruant ou en se détachant. Reste à savoir comment les hommes du 91 se partageaient les nuits à Dieuze.</p></details>
 <p class="h-digital">En septembre 1939, on retrouve le peloton près du ${heritagePassage('bliesbruck','pont de Bliesbruck')}. Il reste à savoir si Joseph en faisait encore partie. Le ${heritagePassage('josephduss','16 juillet 1941')}, on le retrouve à Dieuze. Il vient déclarer son fils Roland, né quatre jours plus tôt. Un Joseph apparaît bien dans une ${heritageLink('JCX1','liste de prisonniers de 1940')}. Né à Vého en mars, il ne peut être ${heritageLink('CJ1','celui de Juvelize, né en novembre')}. Les recherches dans les cent numéros de la liste, avec plusieurs orthographes, n’ont donné aucune identification sûre. La ${heritageLink('JCX7','lecture des noms')} est parfois incertaine. Le récit familial d’une capture puis d’une déportation à Auschwitz reste à documenter. Le 19 décembre 1944, son fils ${heritagePassage('francoislaurent','François Laurent')} meurt à Freistroff. Il vient d’avoir onze ans.</p>
 <h3 class="h-digital" id="heritage-relais" tabindex="-1">Qui leur a donné l’adresse&nbsp;?</h3>
 <p class="h-digital">Pour les deux sœurs Crouvoisier de Juvelize, dont la parenté avec Joseph reste à établir, on connaît jusqu’à l’heure de la noce. Ouvrez ${heritageLink('APC2','le registre du 9 mai 1925')}. Eugénie se marie à 10&nbsp;h. À 10&nbsp;h&nbsp;05, c’est au tour de Constance. Un employé d’autobus, un employé de tramways. Et sur chacune des deux fiches militaires des époux, le même métier ajouté à la main. Receveur.</p>
 <p class="h-digital">En 1926, à Montrouge, ${heritageLink('POU96','la dernière ligne de la page')} est pour Michel Pougetoux, machiniste. Tournez. ${heritageLink('POU97','Les deux premières')} sont pour sa femme Eugénie et leur fils Jean. Si c’est bien ${heritageLink('POU98','Jean Raymond, né à Paris le 3 mars')}, il avait <strong>quatre jours</strong> à la date du ${heritageLink('POU100','recensement du 7 mars')}. Il faut encore lire l’acte de naissance pour en être sûr. ${heritagePassage('nocesparis','Suivre ce foyer de Montrouge à Paris')}</p>
 <p class="h-digital">La même année, on a failli perdre la trace de Constance. Le relevé donne soixante et un ans à son François. Sur ${heritageLink('PCH3','la page de droite, passage Dareau')}, il suffit de remonter au titre de la colonne. Année de naissance. <strong>01</strong> pour lui, né en 1901. <strong>00</strong> pour elle, née en 1900, et juste à côté, «&nbsp;Moselle&nbsp;».</p>
 <p class="h-digital">Le 27 septembre, ${heritageLink('PCH1','la fiche de Michel')} passe du 30, avenue de la République à Montrouge au 43, rue de la Tombe-Issoire à Paris. En janvier 1927, ${heritageLink('PCH2','sur celle de François')}, revoilà le 30. Les beaux-frères se sont succédé à la même adresse. Était-ce le même appartement&nbsp;? ${heritagePassage('relaisparis','Suivre les deux sœurs')} · ${heritagePassage('deuxreceveurs','Les deux hommes en 1939')}</p>
 <details class="h-proof h-digital h-ticket"><summary>Qu’avait donc le receveur à la ceinture&nbsp;?</summary>
  <p>Regardez ${heritageLink('PCH7','les deux photographies de la page 12')} de <i>L’Écho de la STCRP</i> d’octobre 1929. Deux hommes en uniforme montrent le métier de Michel et François. Le journal ne donne pas leurs noms. À gauche, la planchette à billets. À droite, un appareil qui imprime sur le ticket le trajet et la classe du voyageur. À la fin du service, trois compteurs ont déjà fait les additions.</p>
  <p>Combien de temps pour un voyageur&nbsp;? Dans l’exemple choisi par la compagnie, l’écart atteint environ <strong>18 secondes</strong>.</p>
  <div class="h-timing"><div>Avec monnaie à rendre <b>25 s</b></div><div>Avec un ticket à oblitérer <b>≈ 7 s</b></div></div>
  <p>La compagnie estimait le gain général à environ la moitié du temps. Ici, elle a choisi le cas plus lent où il fallait rendre la monnaie. Elle ne précise ni combien de trajets elle a chronométrés ni sur quelles lignes.</p>
 </details>
 <h3 class="h-digital" id="heritage-neumann" tabindex="-1">À côté de Martin, le nom d’un futur saint</h3>
 <p class="h-digital">Sur une branche probable de Liliane, Madelaine Hübsch pourrait être la cousine du tisserand Michel. Pour la retrouver, il faut traverser l’Atlantique et ouvrir le registre de la paroisse Sainte-Cécile à Sheldon, dans l’État de New York. ${heritageLink('SHB1','Famille 49')}. À gauche, Madelaine et son mari Nicolas Brauner. À droite, sept prénoms.</p>
 <figure class="h-sheldon h-digital">
  <figcaption>La page de droite <span>Sheldon · 1850</span></figcaption>
  <div class="h-sheldon-row"><b>Riedseltz</b><span>Marguerite <small>1830</small><br>Madelaine <small>1832</small><br>Ferdinand <small>1834</small></span></div>
  <div class="h-sheldon-row"><b>Williamsville</b><span>Martin <small>1836</small><br>Élisabeth <small>1838</small></span></div>
  <div class="h-sheldon-row"><b>Sheldon</b><span>Marie Françoise <small>1840</small><br>Nicolas <small>1844</small></span></div>
  <div class="h-chart-note">${heritageLink('SHB2','Sept lignes pour huit enfants connus')}. Le premier Ferdinand est mort en Alsace en 1833. Les lieux suivent les indications du registre, qui ne précise pas ici s’il s’agit des naissances ou des baptêmes.</div>
 </figure>
 <p class="h-digital">Arrêtez-vous à Martin, le quatrième. À côté de la date retouchée, on déchiffre «&nbsp;Neuman&nbsp;» puis «&nbsp;Williamsvill&nbsp;». En dessous, pour sa sœur Élisabeth, le scribe se contente de quelques petits traits. Même prêtre&nbsp;?</p>
 <figure class="h-neumann h-digital">
  <img src="${e(images.neumann)}" alt="Jean Népomucène Neumann en habit d’évêque" width="1045" height="1555" loading="lazy">
  <figcaption>${heritageLink('SHB11','Jean Népomucène Neumann')}, devenu évêque de Philadelphie. Peintre anonyme, vers 1860. Domaine public.</figcaption>
 </figure>
 <p class="h-digital">Le 12 juillet 1836, un prêtre de vingt-cinq ans arrive à Buffalo. Il s’appelle Jean Népomucène Neumann. On lui confie une quarantaine de familles autour de ${heritageLink('SHB5','Williamsville')}. Pour les premiers offices, l’église a des murs, un autel provisoire et quelques bancs de fortune. Elle attend encore son toit et son plancher. Le ${heritageLink('SHB6','19 juin 1977')}, Paul VI le canonisera.</p>
 <p class="h-digital">A-t-il baptisé les deux enfants&nbsp;? Un détail nous retient. ${heritageLink('SHB7','Un relevé familial')} fait naître Martin le 23 mai, un peu plus de sept semaines avant l’arrivée de Neumann. Il a pu être baptisé plus tard. Il reste à chercher, dans le ${heritageLink('SHB8','registre de Williamsville')}, ${heritagePassage('neumann','la signature au bas des deux actes')}.</p>
 <p class="h-digital">Pour le petit dernier, on a retrouvé ${heritageLink('SHB27','les deux dates sur la même ligne')}. Nicolas naît le 15 septembre 1844. Dix-huit jours plus tard, le 3 octobre, on le baptise. En dressant la liste de Sheldon, quelqu’un semble avoir fabriqué une troisième date, le 15 octobre. ${heritagePassage('nicolassheldon','Le jour de la naissance et le mois du baptême réunis sur le papier.')}</p>
 <h3 class="h-digital">Trois traits dans la colonne de l’école</h3>
 <p class="h-digital">Toujours à Sheldon, le 24 juillet 1850, le recenseur fédéral s’arrête à la ${heritagePassage('ecolesheldon','maison 469')}. On y retrouve probablement les Brauner sous un nom qui ressemble à Brown. Regardez tout à droite.</p>
 <div class="h-digital">${ecoleSheldon()}</div>
 <p class="h-digital">Trois petits traits, un par ligne. La ${heritageLink('SHB13','consigne du recenseur')} en donne le sens. Sur les six jeunes du foyer, trois sont allés à l’école dans l’année. Un garçon de quatorze ans, sans doute Martin, puis Elizabeth et Frances, douze et dix ans. Si c’est bien la même famille, Frances est la petite Maria Francisca de la page paroissiale.</p>
 <p class="h-digital">Dix ans passent. Sur la ${heritageLink('ANN16','feuille de 1860')}, seul le petit dernier, Nicholas, porte la marque de l’école. Cette fois, regardez la colonne des métiers. À côté du nom d’Elizabeth, le recenseur a écrit <i lang="en">Domestic</i>. Pour la jeune femme de vingt ans juste en dessous, probablement Frances, il semble répéter le mot. Dans les ${heritageLink('ANN17','instructions du recenseur')}, une précision tient en deux mots, <i lang="en">at wages</i>. ${heritagePassage('domestiques','Elizabeth gagnait un salaire')}. Au-dessus d’elle, le prénom de Martin est enfin lisible.</p>
 <h3 class="h-digital" id="heritage-fontaine" tabindex="-1">Sept enfants, puis un mot pour le grand-père</h3>
 <p class="h-digital">À Sheldon, dans l’État de New York, on tient peut-être la trace d’Élisabeth Brauner, sur une branche encore incertaine de Liliane. On la cherche sous le nom de ${heritageLink('SHB17','Fontaine')}. Le recenseur a écrit <i>Fountain</i>.</p>
 <p class="h-digital">Le 23 juin 1870, il arrive chez John, le ${heritagePassage('tonneliersheldon','tonnelier qui cultive la terre')}. Il ne lui reste que trois lignes sur la page. Juste de quoi inscrire John, Elizabeth et un petit garçon de sept ans, John lui aussi.</p>
 <figure class="h-digital h-fontaine">
  <a href="${e(S.FNY1.url)}" target="_blank" rel="noopener noreferrer"><span>Page 46 · Les trois dernières lignes</span>${img('fontaine46','Habitation 375, famille 377. John, 36 ans, Elizabeth, 30 ans, et John, sept ans.','width="1136" height="210" loading="lazy"')}</a>
  <details>
   <summary><span>Tourner la page</span><span>Replier la page 47</span></summary>
   <a href="${e(S.FNY2.url)}" target="_blank" rel="noopener noreferrer"><span>Page 47 · Les quatre premières lignes</span>${img('fontaine47','Trois filles de cinq ans, trois ans et quatre mois. Dernière ligne, Brauner Nicholas, 67 ans, cultivateur.','width="1137" height="299" loading="lazy"')}</a>
   <p>La famille continue sur la page suivante, avec trois filles. Barbara n’a que quatre mois. Au-dessous, le dernier membre de la famille a 67 ans. <strong>Nicholas Brauner.</strong></p>
  </details>
  <figcaption>${heritagePassage('tournerlapage','La famille 377 à cheval sur deux pages')} · Recensement américain de 1870, Archives nationales des États-Unis, M593, bobine 1119, vues 650 et 651.</figcaption>
 </figure>
 <p class="h-digital">Un détail a failli nous échapper. Deux pages, deux petites Barbara. L’une a cinq mois et l’autre quatre. Le recenseur semble pourtant avoir inscrit le même mois de naissance. ${heritagePassage('deuxbarbara','Comparer les deux lignes, puis celle du petit Louis.')}</p>
 <p class="h-digital">À la quatrième ligne de la page 47, un nom ressort. Que fait un Brauner chez les Fountain&nbsp;? La feuille de 1870 les réunit sous un même toit. Celle de 1880 pose une question de plus. Quel lien unit chacun à la personne en tête du foyer&nbsp;?</p>
 <p class="h-digital">Cette fois, c’est Elizabeth qui vient en premier. Elle est veuve. Sous son nom, <strong>deux fils et cinq filles</strong>. Le plus jeune, Edward, a un an. Tout en bas, Nicholas, 77 ans. Son nom a encore changé d’orthographe. Suivez la dernière ligne du doigt jusqu’à la huitième colonne.</p>
 <figure class="h-digital h-fontaine">
  <a href="${e(S.FNY6.url)}" target="_blank" rel="noopener noreferrer"><span>17 juin 1880 · Maison 317, famille 328</span>${img('fontaine80','Elizabeth Fountain en tête, sept enfants, puis Nicholas Browner. Sur la dernière ligne, le mot Father.','width="1150" height="502" loading="lazy"')}</a>
  <figcaption><strong><i lang="en">Father</i>. C’est son père.</strong> ${heritagePassage('perefontaine','Relire les lignes 6 à 14')} · Archives nationales des États-Unis, T9, bobine 948, Sheldon, district 210, page 32.</figcaption>
 </figure>
 <p class="h-digital">Trente ans plus tôt, le recenseur avait coché la case de l’école pour ${heritagePassage('ecolesheldon','la petite Elizabeth')}. Sur la feuille de 1880, la même question a glissé de la colonne 11 à la colonne 21. On y voit quatre traits d’affilée. <strong>Quatre des sept enfants</strong> ont fréquenté l’école dans l’année, les filles de 13, 10, 8 et 5 ans.</p>
 <p class="h-digital">Il reste deux ans d’écart. L’enfant de la ${heritageLink('SHB2','famille 49 à Sainte-Cécile')} aurait 42 ans. Le recenseur en donne 40 à la mère de famille. Le nom de son père rend l’identification très probable. Le mariage nous dirait peut-être aussi le nom de sa mère.</p>
 ${heritageProof('Les deux pages de 1870, le père en 1880 et le métier de John','FNY1 FNY2 FNY3 FNY4 FNY5 FNY6 SHB2 SHB7 SHB12 SHB13 ANN16 SHB17')}
 <h3 class="h-digital" id="heritage-coldharbor" tabindex="-1">La lettre M sur la tombe de Martin</h3>
 <p class="h-digital">À Annapolis, dans le Maryland, une pierre porte peut-être le nom du fils de Madelaine Hübsch, sur une branche encore incertaine de Liliane. En la lisant, on aurait deux bonnes raisons de passer son chemin. Dans les registres de New York, le soldat s’appelle <strong>Browner</strong> et il est mort le 13 août 1864. Sur la pierre, c’est <strong>Brownie</strong>, le 14.</p>
 ${preuveMartin()}
 <p class="h-digital">Regardez la troisième ligne. Ce petit <i>M</i> nous ramène à sa compagnie, dans le bon régiment et dans la ville où le greffier dit qu’on l’a enterré. Sur les ${heritageLink('ANN5','151 lignes de l’index de la compagnie')}, deux seulement donnent le prénom Martin en toutes lettres. ${heritageLink('ANN11','L’autre Martin')} est mort le 25 août. Il était caporal. Celui de la tombe 964 est simple soldat.</p>
 <p class="h-digital">C’est très probablement la tombe du soldat de Sheldon. Pourquoi ce jour d’écart&nbsp;? Le ${heritageLink('ANN1','cimetière')} donne bien le 14 comme date de décès. ${heritagePassage('annapolis','Comparer la pierre aux listes de la compagnie')}</p>
 <p class="h-digital">Comment remonter du soldat à sa famille&nbsp;? Pour commencer, ouvrez le registre militaire de Sheldon, dans l’État de New York. Chaque ligne court sur deux pages. Sur ${heritageLink('SHB18','la page de gauche')}, descendez jusqu’au neuvième nom. <strong>Martin Browner</strong>. À la place de son domicile, le greffier a écrit un seul mot, <i lang="en">Deceased</i>. Décédé.</p>
 <p class="h-digital">Suivez la ligne du doigt ${heritageLink('SHB19','sur la page de droite')}. Le soldat était cultivateur et célibataire. Son père s’appelait Nicholas. Le greffier termine par l’adresse où écrire à ses parents, à Strykersville.</p>
 <figure class="h-digital h-cold">
  <a href="${e(S.SHB22.url)}" target="_blank" rel="noopener noreferrer">${img('coldHarbor','Deux cavaliers, des soldats à pied et des chariots devant la taverne de Cold Harbor.','width="1024" height="760" loading="lazy"')}</a>
  <figcaption>Cold Harbor, Virginie, <strong>3 juin 1864</strong>. Edwin Forbes dessine la taverne le jour où Martin est blessé. Le dessin montre les lieux. Aucun des hommes n’est identifié comme Martin. ${heritageLink('SHB22','Library of Congress, dessin 233a')}.</figcaption>
 </figure>
 <p class="h-digital">Le 2 janvier 1864, à vingt-sept ans, Martin Browner s’engage pour trois ans dans le 8ᵉ régiment d’artillerie de New York. Le 3 juin, il est blessé à Cold Harbor. D’après les états de New York, il meurt à Annapolis le 13 août, soixante et onze jours plus tard. Dans le livre du régiment, son nom tient sur une demi-ligne.</p>
 <figure class="h-digital h-browner">
  <a href="${e(S.HUD13.url)}" target="_blank" rel="noopener noreferrer" aria-label="Voir la page entière du livre de James Hudnut">${img('browner','Browner, Martin, compagnie M, mort le 13 août.','width="1964" height="2878" loading="lazy"')}</a>
  <figcaption>Entre William Brown et James Bump, Martin Browner. ${heritageLink('HUD13','James M. Hudnut, 1913, p. 13')}, d’après les ${heritageLink('SHB20','états militaires de New York')}.</figcaption>
 </figure>
 <p class="h-digital">À Sheldon, le greffier lui attribue <strong>70 jours de captivité</strong>. Un détail nous arrête. Les ${heritageLink('HUD20','deux pages')} où Hudnut énumère les ${heritageLink('HUD21','28 prisonniers')} incluent cinq hommes mortellement blessés. Martin n’y figure pas. On ignore encore ce qui lui est arrivé entre la blessure et sa mort.</p>
 ${bilanHudnut()}
 <details class="h-proof h-digital"><summary>Un second dessin de Cold Harbor</summary><figure class="h-cold">${img('coldCamp','Des tentes derrière les retranchements, à côté de maisons de bois.','width="1024" height="581" loading="lazy"')}<figcaption>En attendant une attaque derrière les retranchements. Edwin Forbes, juin 1864. ${heritageLink('SHB21','Library of Congress, dessin 234')}.</figcaption></figure></details>
 <p class="h-digital">Alors, est-ce notre Martin&nbsp;? Son prénom, l’année 1836 et le prénom de son père concordent. Williamsville revient deux fois, comme lieu de naissance du soldat et comme possible lieu de baptême du garçon. Un ${heritagePassage('deuxbrowner','Ferdinand apparaît même deux lignes plus haut')} sur une autre liste de Sheldon. Mais le greffier écrit Mary là où l’on attendrait Madeleine. Il donne juin pour la naissance, là où l’arbre indique le 23 mai. On cherchait ${heritageLink('SHB8','l’acte de baptême')} pour savoir si un futur saint avait tenu le registre. Il pourrait aussi nous donner le jour et le lieu de naissance de l’enfant, deux indices pour identifier le soldat. ${heritagePassage('coldharbor','Reprendre le fil de la neuvième ligne')} · ${heritagePassage('fontainesheldon','La piste de sa sœur Élisabeth')}</p>
 <p class="h-digital">Pour Madelaine, deux pièces se complètent. ${heritageLink('SHB3','Le prêtre')} écrit qu’il l’a enterrée le 21 août et qu’elle est morte le 19. Elle avait 64 ans. Sur ${heritageLink('SHB4','la pierre')}, on lit l’année 1867 qui manque à l’extrait.</p>
 <div class="h-digital">${heritageProof('Les Brauner de Riedseltz à Sheldon','SMR1 FB35A FB35B SHB1 SHB2 SHB3 SHB4 SHB5 SHB6 SHB7 SHB8 SHB9 SHB10 SHB11 SHB12 SHB13 SHB14')}</div>
 <h3 class="h-digital" id="heritage-dries" tabindex="-1">Le futur peintre de la ligne 917</h3>
 <p class="h-digital">Dans une chambre sous les toits de Bar-le-Duc, un jeune homme cloue sa toile au mur. Il n’a ni châssis ni chevalet. Pas même assez de place pour reculer. Sur cette toile, il va faire entrer une forêt, sa mère, ses deux sœurs, un ami violoniste et lui-même.</p>
 <p class="h-digital">Comment sommes-nous arrivés dans cette chambre&nbsp;? En suivant une piste encore incertaine du côté de Liliane. C’est chez les neveux de Célina Camus que l’histoire commence. Lisez jusqu’au bout la ${heritageLink('EBL1','ligne d’un garçon de la rue de l’Hospice')}.</p>
 <p class="h-digital">Mars 1906. Chez les Legrand, les deux fils travaillent déjà. Le cadet, Émile, a quinze ou seize ans. Le recenseur a inversé ses prénoms. On lit Lucien Émile, clerc d’huissier. Il reste une dernière case, celle du patron. <strong>Driesbach.</strong></p>
 <div class="h-register h-digital"><div><b>Rue de l’Hospice · page 233</b>${heritageLink('EBL1','6975 · Lucien Émile Legrand')}<br>Clerc chez Driesbach</div><div><b>Rue du Bourg · page 31</b>${heritageLink('EBL2','915 · Henry Joseph Driesbach')}<br>Huissier, patron</div></div>
 <p class="h-digital">C’est très probablement lui. Juste dessous, au 916, sa femme Lucie Virginie Burgunder. Au <strong>917</strong>, leur fils Jean. Le ${heritageLink('EBL3','19 octobre précédent')}, il est né dans cette rue. Au ${heritageLink('EBL16','4 mars 1906')}, il a quatre mois. Rien ne dit qu’Émile ait rencontré le bébé.</p>
 <p class="h-digital">Quinze ans plus tard, ${heritageLink('EBL17','rue Traversière')}, retrouvez les Driesbach tout en bas de la page de gauche. Sous le nom du père, lisez les quatre prénoms qui se suivent. <strong>Lucie, Jean, Jeanne, Suzanne.</strong></p>
 <p class="h-digital">Les voilà tous les quatre dans ${heritageLink('EBL4','<em>Le Déjeuner en forêt</em>')}, achevé en 1928. On a apporté du melon, du pain, une brioche. Dans la forêt de Massonge, Lucie pose pour son fils. Lui s’est peint devant sa toile. Ce peintre, c’est <strong>Jean Dries</strong>.</p>
 <p class="h-digital">${heritagePassage('clercemile','Du registre au tableau')} · ${heritagePassage('pensionnairesfoug','Où sont passés les deux frères Legrand ?')}</p>
 ${heritageProof('Les deux rues et le souvenir du peintre','EBL1 EBL2 EBL3 EBL4 EBL16 EBL17 EBL5 VDC24 BCM11 EBL14 EBL15')}
 <h3 class="h-digital" id="heritage-dentelle" tabindex="-1">Trois sœurs au bout du fil</h3>
 <p class="h-digital">Revenons à Adèle, la mère d’Émile. Avant de la retrouver rue de l’Hospice, on peut la chercher sous son nom de jeune fille, Camus. Dans la transcription du recensement de Vandeléville de 1886, elle apparaît entre ses deux sœurs. Trois filles dans le foyer, trois fois le même métier.</p>
 <figure class="h-digital h-lace">
   ${img('carreauMirecourt','Fils blancs enroulés sur des fuseaux de bois disposés en éventail sur un carreau rouge à Mirecourt','width="1320" height="880" loading="lazy"')}
   <ol start="9" aria-label="Les lignes du recensement de 1886">${[['VDC1','Marie'],['VDC2','Adèle'],['VDC3','Célina']].map(([key,name],i)=>`<li><span>${i+9}</span>${heritageLink(key,name+' Camus')}<em>dentelière</em></li>`).join('')}</ol>
   <figcaption>Les lignes 9 à 11 de la page 8, côté gauche, d’après la transcription automatique du recensement. À vérifier sur le manuscrit. Le carreau à rouleau photographié à Mirecourt illustre le métier. On ignore quels outils les sœurs utilisaient. ${heritageLink('VDC27','Photo de Ji-Elle, 2019')}, réduite au format WebP, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" rel="noopener noreferrer" target="_blank">CC BY-SA 4.0</a>.</figcaption>
 </figure>
 <p class="h-digital">Cinq ans plus tard, ${heritageLink('VDC6','Marie fait toujours de la dentelle')}. Elle vit avec Lucien Bichet, sabotier. Pour ${heritageLink('VDC13','Adèle, mère de deux petits garçons')}, le recensement dit désormais «&nbsp;sans profession&nbsp;». Et Célina&nbsp;? La transcription hésite d’une année à l’autre sur le nom de son métier. Bientôt, on pourra lire son nom écrit de sa main.</p>
 <p class="h-digital">${heritagePassage('dentellierescamus','Retrouver les trois sœurs')} · ${heritagePassage('deuxcamus','La mère que la liste donne pour épouse')}</p>
 <h3 class="h-digital" id="heritage-celina" tabindex="-1">Elle redevient française le jour où il devient français</h3>
 <p class="h-digital">Sur une piste de la famille de Liliane, il y a un numéro à retenir. <strong>5693 X 95.</strong> Le 4 septembre 1898, à Paris, Félix Faure signe deux décrets. Ouvrez-les à la première page et regardez la marge de gauche.</p>
 <p class="h-digital">Dans le premier, Marie Célina Camus, femme Barbier, retrouve la nationalité française qu’elle avait perdue par son mariage. Dans l’autre, la première ligne est pour un mécanicien, Charles Mansuy Barbier. Il est naturalisé. Même numéro dans la marge. Même ville, Bar-le-Duc. Ce sont les deux époux.</p>
 ${extraitsBarbier()}
 <p class="h-digital">La date de naissance de Charles mérite un détour. Le ${heritagePassage('moncourt1871','26 février 1871')}, il naît à Moncourt. Ce jour-là, à Versailles, la France et l’Allemagne signent les préliminaires de paix. Sur les deux décrets qui le nomment, le village est encore suivi du nom de son ancien département, la Meurthe.</p>
 <p class="h-digital">Deux ans avant les noces, un troisième décret situe déjà Charles dans ${heritagePassage('vandeleville','le village où elle est née')}. Dans l’inventaire, un u a pris la place du n de Vandeléville.</p>
 <p class="h-digital">Revenez 195 jours en arrière. À la mairie de Bar-le-Duc, le lundi 21 février, il est dix heures trois quarts. Le père de la mariée est mort. Sa mère est là. Toutes deux ont pour premier prénom Marie. ${heritageLink('BCM1','Regardez les signatures, au bas de la page de droite')}. À côté de Charles, la jeune femme a écrit «&nbsp;Célina Camus&nbsp;». Juste dessous, sa mère, «&nbsp;Félicienne Thomas&nbsp;».</p>
 <p class="h-digital">Cet acte donne aussi le nom de la mère de Charles, Marie Joséphine Guépratte. C’est par elle que nous sommes arrivés jusqu’ici. Il reste à établir qu’elle était bien la sœur de Marie Sophie, grand-mère de Joseph Crouvoisier.</p>
 <p class="h-digital">Sur ${heritagePassage('neveucelina','sept recensements du couple')}, un seul fait apparaître un troisième habitant. En 1911, rue de Grimonbois, un neveu de vingt-trois ans vit avec eux. Marc Auguste Legrand est comptable. Son père Charles Joseph, chauffeur, est l’un des ${heritagePassage('durenne','deux beaux-frères')} qui ont signé aux noces.</p>
 <p class="h-digital">À quel âge trouve-t-on déjà Marc au travail&nbsp;? Regardez ${heritageLink('BCM11','la ligne 2483, dix ans plus tôt')}. Il a <strong>treize ans</strong>. À droite du mot «&nbsp;fils&nbsp;», le recenseur a serré sur deux lignes «&nbsp;commis de greffe civil&nbsp;». Et il a donné le nom de son patron, Caillotelle. En suivant ${heritagePassage('greffemarc','ce nom dans le même registre')}, on arrive au 24 rue Voltaire, chez ${heritageLink('BCM20','le greffier du tribunal civil de Bar-le-Duc')}. C’est très probablement lui.</p>
 <p class="h-digital">En 1906, ${heritageLink('EBL1','la ligne de Marc')} est juste au-dessus de celle d’Émile, le jeune clerc. On lit «&nbsp;Marc Auguste&nbsp;». L’employé a tellement serré les mots «&nbsp;contributions directes&nbsp;» que la fin déborde dans la colonne du patron.</p>
 <p class="h-digital">En 1915, ${heritagePassage('marclegrand','Marc rejoint la 6ᵉ section d’infirmiers')}. Il entre à l’hôpital de Châlons-sur-Marne le 9 juillet et y meurt le 20. Il avait vingt-sept ans. Sur sa fiche Mort pour la France, Marc est devenu Marcel. Pour le retrouver, il faut lire les chiffres.</p>
 <div class="h-digital">${matriculesMarc()}</div>
 <p class="h-digital">Au bas de la page de gauche, ${heritageLink('BCM19','l’acte de décès n° 2588')} donne deux fois son prénom. Marc Auguste, dans la marge puis dans le texte. On apprend qu’il est mort à cinq heures du soir, à l’hôpital Saint-Étienne. De sa mère, «&nbsp;feue Marie Camus&nbsp;», on sait qu’elle est morte avant lui. Dans le registre militaire de Marc, un second prénom se devine au bord de la case. En 1901, on lit Marie Adèle. En 1906, Louise Adèle. Pour savoir quels prénoms sa mère portait à la naissance de Marc, il reste à retrouver l’acte de Vandeléville.</p>
 ${heritageProof('Les signatures, les décrets et le neveu','BCM1 BCM2 BCM13 BCM11 BCM20 BCM21 BCM22 BCM23 BCM16 BCM17 BCM19 BCN3 BCN4 BCN5 BCN6 BCN7 BCN8 BCN9 BCN11 BCN14 BCN13 MNC2 MNC18 MNC19 MNC21 MNC22 MNC26 CJ2')}
 <h3 class="h-digital" id="heritage-mercy" tabindex="-1">La médaille de Marie sous le prénom de Louis</h3>
 <p class="h-digital">Pour trouver une tante possible de Joseph, descendez la ${heritageLink('MRC1','première colonne du Messin du 14 février 1936')}. Arrêtez-vous à «&nbsp;Mercy Louis&nbsp;». Entre parenthèses, un mot, «&nbsp;veuve&nbsp;». La ligne se termine par «&nbsp;née Crouvoisier&nbsp;». Il faut encore passer à la suivante pour lire le prénom de celle qu’on décore. Marie.</p>
 <p class="h-digital">Le journal lui attribue six enfants et la médaille de bronze de la Famille française. À Haraucourt-sur-Seille, le couple qui correspond le mieux est celui de ${heritagePassage('mariemercy','Marie-Clémentine Crouvoisier et Louis Mercy')}. La liste ne nomme aucun des six enfants. Une première piste mène à ${heritagePassage('margueritemercy','Marguerite')}.</p>
 ${colonneMercy()}
 ${heritageProof('Les deux colonnes et la piste de Marguerite','MRC1 MRC2 MRC3 MRC4 GHC45 GHC45_37 CIN1984')}
 <h3 class="h-digital" id="heritage-freres" tabindex="-1">Trois frères, trois Médailles militaires</h3>
 <p class="h-digital">Le 7 janvier 1937, à Metz, la revue de la place de la République vient de finir. Les gendarmes se retrouvent pour fêter un camarade décoré. Dans le journal, il tient en un mot, «&nbsp;Crouvoisier&nbsp;». Trois fils de Félicie Robert et de Jean-Baptiste Crouvoisier recevront la Médaille militaire. Lequel fête-t-on ce jour-là&nbsp;?</p>
 <p class="h-digital">Cherchez le nom de Joseph, le père présumé de Liliane, entre Pitois et Bur. Il est dans la ${heritageLink('JCR1','troisième colonne de la page 6895')}. Sur la ligne du dessous, on lit «&nbsp;18 ans de services.&nbsp;»</p>
 <p class="h-digital">Pour savoir ce que ces hommes ont en commun, il faut remonter dix-sept pages. Le ${heritageLink('JCR14','décret du 29 juin 1934')} confère à Joseph Jean-Baptiste Crouvoisier la <strong>Médaille militaire</strong>. Le 8 juillet, son nom paraît au <em>Journal officiel</em>, sous la 4ᵉ légion de garde républicaine mobile. On se souvenait de lui à cheval. ${heritagePassage('medaillejoseph','Son nom dans le décret')} ajoute une date à ce souvenir.</p>
 <p class="h-digital">Le dimanche suivant, près des casernes de Dieuze, les cavaliers disputent la coupe de polo. Les gardes finissent deuxièmes. Puis arrive une voiture. Elle roule, et personne ne tient le volant. ${heritagePassage('autodieuze','Un maréchal des logis-chef la commande à distance')}, par électricité. Le journal raconte la démonstration. On ignore si Joseph a pu la voir.</p>
 <h3 class="h-digital">Après dix-huit ans de services, la ligne s’arrête</h3>
 <p class="h-digital">Dans la liste des médaillés du 8 juillet 1934, cherchez ${heritagePassage('medaillejoseph','Joseph, le père présumé de Liliane')}. Une fois son nom trouvé, lisez aussi celui qui le précède et celui qui le suit. Pour Pitois, trois campagnes et une blessure. Pour Bur, deux campagnes. Entre eux, la ligne de Joseph s’arrête après <strong>dix-huit ans de services</strong>.</p>
 <div class="h-digital">${campagnesJoseph()}</div>
 <p class="h-digital">Le chiffre manque. La raison aussi. Mais on sait où retrouver Joseph pendant la Grande Guerre. Sur une ${heritagePassage('flandre1918','liste de prisonniers capturés en Flandre')}, son village, Geistkirch, apparaît deux fois sur la même ligne. Une fois pour dire où il est né. Une autre pour dire où écrire à sa famille.</p>
 <h3 class="h-digital">Le numéro huit entre Preud’homme et Zerr</h3>
 <p class="h-digital">Pour le plus jeune des trois frères, ${heritagePassage('ruegaudree','Eugène Hubert')}, on connaissait la fin de l’histoire. À Haguenau, son ${heritagePassage('deuxeugene','acte de décès de 1976')} place «&nbsp;médaillé militaire&nbsp;» juste avant sa date de naissance et «&nbsp;gendarme retraité&nbsp;» juste après. Il manquait la date du décret.</p>
 <p class="h-digital">Le 12 juillet 1947, le <em>Journal officiel</em> publie le ${heritagePassage('tableaueugene','tableau des candidats')}. Dans la 6ᵉ légion «&nbsp;ter&nbsp;», Eugène porte le numéro huit. Ouvrez maintenant la ${heritageLink('JCR18','page 8129 du mois d’août')}. Les numéros ont disparu. Comptez jusqu’à huit. Les deux voisins d’Eugène sont toujours là, Preud’homme et Zerr. Et cette fois on lit, après son nom, «&nbsp;21 ans de services, 1 campagne.&nbsp;»</p>
 <p class="h-digital">Remontez huit pages. Le ${heritageLink('JCR17','décret qui lui accorde la médaille')} porte la date du <strong>11 juillet 1947</strong>. La veille du jour où le journal le présentait encore comme candidat.</p>
 ${tableauEugene()}
 <p class="h-digital">À Metz, un mot allemand aide à distinguer deux des frères. Dans ${heritageLink('CPR44','les bans de Suzanne Marie Adam et d’Alphonse Edmond')}, à la dernière colonne du journal, on lit <i lang="de">Fussgendarm</i>. Alphonse était gendarme à pied. C’est Joseph que la famille se rappelle à cheval. ${heritagePassage('suzanneadam','Retrouver Suzanne à Nancy')}</p>
 <p class="h-digital">En janvier 1937, le décret de Joseph remonte déjà à deux ans et demi. Pour Eugène, il faudra attendre encore dix ans. Et Alphonse Edmond&nbsp;? Son ${heritageLink('JCR16','décret du 10 décembre 1936')} a tout juste quatre semaines. Le <em>Journal officiel</em> donne ${heritageLink('JCR4','ses deux prénoms')}, dix-sept ans de services et une campagne. C’est très probablement ${heritagePassage('medaillemetz','lui que fête la brigade')}.</p>
 ${heritageProof('Les trois frères, la revue de Metz et la Médaille militaire','JCR14 JCR1 JCR19 ICR2 ICR3 JCR4 JCR16 JCR6 JCR15 JCR17 JCR18 JCR10 CJ1 CJ5 CJ9 HAG76 DIE31 GRM12 CPR15 CPR44 CPR1 CPR6 APC23 APC24 APC25 APC26')}
 <h3 class="h-digital" id="heritage-elise" tabindex="-1">Les deux Élise de L’Hôpital</h3>
 <p class="h-digital">Pour retrouver la mère présumée de Liliane dans le <i>Journal officiel</i> du 18 avril 1948, on aurait pu donner trois indices. Elle s’appelle Élise, elle habite L’Hôpital et on lui compte neuf enfants. Ouvrez la ${heritageLink('JCR8','page 62 du supplément')}. <strong>Deux femmes répondent aux trois indices.</strong></p>
 <p class="h-digital">Dans la première colonne, on tombe sur Élise née Grill. Il faut remonter tout en haut de la colonne voisine. Entre Charlotte et Élisabeth se trouve ${heritagePassage('medailleelise','«&nbsp;Crouvoisier, née Hubch (Elise)&nbsp;»')}. Il manque un <i>s</i> à Hubsch. Le nom du mari et le domicile des époux dans ${heritageLink('CRE46','l’acte de naissance de Jean-Marie')} permettent de reconnaître, très probablement, la femme de Joseph.</p>
 ${argentMoselle()}
 <p class="h-digital">Neuf enfants dans le palmarès, dix dans ${heritagePassage('fratriecl','les arbres de la famille')}. Comment lire cet écart&nbsp;? Dans le ${heritageLink('LHP3','décret qui fixe les règles')}, un mot compte autant que les chiffres. Il fallait avoir eu des enfants vivants <strong>simultanément</strong>. Le seuil était de huit pour l’argent, de dix pour l’or.</p>
 <p class="h-digital">Le 19 décembre 1944, ${heritageLink('DIE33','François Laurent')} meurt à Freistroff. Il a onze ans. À Creutzwald, <strong>624 jours plus tard</strong>, le 4 septembre 1946, Jean-Marie vient au monde. Ces deux frères ne se sont jamais connus.</p>
 <p class="h-digital">Si les dix enfants proposés sont bien ceux de Joseph et d’Élise, au plus neuf des dix ont pu vivre en même temps. Le décret prévoyait aussi ${heritageLink('LHP4','une exception pour les enfants morts pour la France')}. La ${heritageLink('DEF1','fiche de François Laurent')} indique «&nbsp;victime civile&nbsp;». Elle ne précise pas si cette mention lui a été accordée.</p>
 <p class="h-digital">Le ${heritageLink('LHP5','dossier de candidature')} devait donner l’état civil des enfants vivants et décédés. ${heritagePassage('neufelise','C’est là qu’on aimerait lire leurs prénoms.')} Quatre filiations sont établies par les actes de Dieuze et de Creutzwald. Celle de Liliane reste à vérifier.</p>
 <p class="h-digital">Et si un jour vous retrouvez une médaille dans les affaires de famille, regardez le ruban. Le ${heritageLink('LHP6','modèle d’argent de 1948')} portait une rosette de 18&nbsp;mm et une bande vert lumière entre deux bandes rouge ponceau. On ignore si Élise a reçu l’insigne en main propre.</p>
 <p class="h-digital">Neuf mois plus tard, ${heritagePassage('medailleanne','Anne Beringer, à Haguenau')}, figure au palmarès de bronze. Tout indique qu’il s’agit de sa belle-sœur, la femme d’Eugène. Avec Marie, la veuve de Louis Mercy, voilà trois lignes où les enfants se comptent sans qu’apparaisse un seul de leurs prénoms.</p>
 ${palmaresMeres()}

 ${heritageProof('Les palmarès, les règles de 1947 et les quatre filiations','JCR8 LHP1 LHP2 LHP3 LHP4 LHP5 LHP6 DIE31 DIE33 DIE41 CRE46 DEF1 CF7 LF11 CH1 CJ1 JCR9 CF34 HAG76 HAG96 JCR3 MRC1 L3 L4 L5')}
 <h3 class="h-digital" id="heritage-lea" tabindex="-1">La tante avait six mois de plus que sa nièce</h3>
 <p class="h-digital">Une autre famille Crouvoisier de Juvelize, dont le lien avec Joseph reste à établir, nous emmène à Paris. Au 148, avenue Jean-Jaurès, en 1936, le recenseur écrit deux fois «&nbsp;vendeuse&nbsp;». Les deux jeunes femmes ont presque le même âge. Sur ${heritageLink('GEN36','la feuille de droite')}, on croit reconnaître Marie Amélie, la fille du boulanger, puis Léa Crouvoisier. Pour préciser le lien de Léa avec cette famille, trois lettres suffisent. «&nbsp;Par.&nbsp;»</p>
 <p class="h-digital">Le 1ᵉʳ avril 1937, à 11&nbsp;h&nbsp;55, Marie Amélie se marie. Ouvrez ${heritageLink('GEN37M','l’acte n° 343')} en bas à droite. André est charcutier, comme son père et sa mère. Marie Amélie est boulangère, comme ses parents. ${heritagePassage('genin','Trois boulangers, trois charcutiers')}.</p>
 <p class="h-digital">Trois ans plus tard, le même adjoint, Joseph Revol, marie ${heritageLink('LEA40','Apolline Léa')}. Elle donne le même numéro, le 148, et le même métier, boulangère. Le témoin, Léon Genin, est le père de Marie Amélie. C’est aussi le mari de la grande sœur de Léa. Voilà ce que cachaient les trois lettres. ${heritagePassage('leacourteau','Léa était la tante de Marie Amélie')}. Elles étaient nées dans le même village, à 193 jours d’intervalle.</p>
 <p class="h-digital">Le marié s’appelle Livier Courteau. Sur le registre de la mairie, il est maréchal des logis aux armées. Dans ${heritageLink('LIV16','l’inventaire de la Résistance')}, à la cinquième ligne de la page 844, il faut suivre son nom jusqu’à la colonne FFI. On y lit «&nbsp;Homologué&nbsp;». Son dossier pourrait nous dire où il a servi.</p>
 <p class="h-digital">On les retrouve près de soixante ans plus tard en Provence. En février 2000, le fichier des décès porte à Mallemort les noms de ${heritageLink('PPI00','Léa et Livier')}. Elle le 3, lui le 26, vingt-trois jours plus tard.</p>
 <h3 class="h-digital" id="heritage-donnelay" tabindex="-1">Les deux centenaires de Donnelay</h3>
 <p class="h-digital">Sur une branche probable de Liliane, Claire Mathilde Crouvoisier a eu cent ans le 19 avril 2022. Elle est morte ${heritageLink('CIN2022','quatre jours plus tard')}. En tête de son ${heritageLink('RHO6','avis de décès dans <i>Le Progrès</i>')}, à côté de deux communes du Rhône, on retrouve le petit village mosellan où elle est née. Donnelay.</p>
 <figure class="h-digital h-paquebot h-chemin">
  <a href="${e(S.RHO19.url)}" target="_blank" rel="noopener noreferrer"><img src="${e(images.cheminDonnelay)}" loading="lazy" width="3648" height="2736" alt="À Donnelay, une route se divise sous les arbres."/></a>
  <figcaption>À Donnelay, le 8 juin 2017. ${heritageLink('RHO19','Photographie de Havang(nl)')}, Wikimedia Commons, CC0.</figcaption>
 </figure>
 <p class="h-digital">Quinze ans avant Claire, une autre petite fille du village avait déjà franchi le cap. Même nom de naissance, Crouvoisier. Même département à la fin de sa vie, le Rhône. Marie Louise Joséphine, née le 15 mai 1907, a vécu 278 jours au-delà de ses cent ans. Elle est morte à ${heritageLink('EG8','Givors le 17 février 2008')}.</p>
 <p class="h-digital">Pour savoir si Marie était la cousine germaine du père de Claire, il faut d’abord résoudre ${heritagePassage('pauloucharles','une énigme de prénom')}. Le père s’appelle Paul dans les relevés de Moselle et Charles dans le Rhône. Ce qui nous met sur sa trace, c’est que sa femme et sa fille s’appellent toutes les deux Claire.</p>
 ${agesDonnelay()}
 <p class="h-digital">Voici le détail qui nous a fait revenir aux listes d’expulsés de 1940. Dans ${heritageLink('RHO14','l’index du train n° 34')}, cherchez entre Lucie Farjon et Clément Deplanche. Vous lirez «&nbsp;Crouvoisier Claire&nbsp;». Puis, juste au-dessous, encore «&nbsp;Crouvoisier Claire&nbsp;». La mère et la fille auraient eu 45 et 18 ans. Deux passagères ou une ligne comptée deux fois&nbsp;? ${heritagePassage('train34','Il nous manque les âges sur la liste du 18 novembre')}.</p>
 <p class="h-digital">${heritagePassage('deuxclaire','Les trois actes de Saint-Laurent-de-Chamousset')} · ${heritagePassage('deuxcentenaires','La parenté à vérifier')}</p>
 <h3 class="h-digital" id="heritage-leintrey" tabindex="-1">Les six enfants d’Adélaïde</h3>
 <p class="h-digital">Dans le recensement de Leintrey, une petite Marie Louise de dix ans se cache entre sa sœur Joséphine et son frère Auguste. Pour la retrouver, il a fallu laisser de côté son nom et chercher celui de sa mère.</p>
 <p class="h-digital">Sur une branche encore incertaine de Liliane, la mère de Paul Victor Crouvoisier s’appelle ${heritageLink('CIV29P','Marie Louise Gissel')}. À Leintrey, en 1862, on trouve une petite ${heritageLink('KJD1','Marie Louise Kissel')}. Si c’est la même personne, sa mère serait <strong>Adélaïde André</strong>.</p>
 <p class="h-digital">En 1872, ${heritageLink('LXR2','Adélaïde est à la ligne 23')}. Trois lignes plus bas, voici Marie Louise, avec un R. La transcription automatique a rangé toute la fratrie sous le nom de <em>Rissel</em>.</p>
 <table class="h-digital h-leintrey" aria-describedby="leintrey-note">
  <caption>Les enfants qui vivent avec Adélaïde</caption>
  <thead><tr><th scope="col">Prénom</th><th scope="col">Leintrey<br>1872</th><th scope="col">Xures<br>1881</th></tr></thead>
  <tbody>${[
   ['Édouard',14],['Joséphine',12,21,'LXR11'],['Marie Louise',10],['Auguste',8],['Joseph',5,14,'LXR12'],['Prosper',3,12,'LXR13']
  ].map(([nom,age,ageXures,sourceXures],i)=>`<tr><th scope="row">${nom}</th><td>${heritageLink('LXR'+(i+3),age+' ans')}</td><td>${sourceXures?heritageLink(sourceXures,ageXures+' ans'):'—'}</td></tr>`).join('')}</tbody>
 </table>
 <p class="h-digital" id="leintrey-note">Touchez un âge pour voir la transcription de FranceArchives. Un tiret signifie que l’enfant ne figure pas dans ce ménage à Xures. Les pages manuscrites restent à vérifier.</p>
 <p class="h-digital"><strong>Six âges sur six</strong> concordent. En retranchant chaque âge de 1872, on retrouve les ${heritagePassage('sixkissel','six années de naissance des enfants Kissel')} données par les relevés. À Xures, neuf ans plus tard, on reconnaît Joséphine, Joseph et Prosper. Chacun a exactement neuf ans de plus que sur la liste de Leintrey.</p>
 <p class="h-digital">Regardez maintenant comment s’appelle ${heritageLink('LXR9','le père à Xures')}. Lui a gardé son K. Sur la même page, ses enfants ont un R. Avant d’ajouter un troisième nom à Marie Louise, il faudra voir comment la plume du recenseur formait ces deux lettres.</p>
 <p class="h-digital">${heritagePassage('lignevingtsix','Marie Louise à la ligne 26')} · ${heritagePassage('bergerxures','Le métier du père à Xures')}</p>
 ${heritageProof('Les deux ménages et les registres à vérifier','LXR1 LXR2 LXR5 LXR9 LXR10 LXR11 LXR12 LXR13 KMC3 KJD1 KMC4 KMC5 LXR24 LXR27 LXR25 LXR26')}
 <h3 class="h-digital" id="heritage-dentellemoncourt" tabindex="-1">Les cartes que Marie Eugénie a gardées</h3>
 <p class="h-digital">Les jours de pluie, Michel regardait les cartes de sa grand-mère. Sur l’une d’elles, de petits trous couraient tout autour du bord. On aurait dit de la dentelle.</p>
 <p class="h-digital">Cette grand-mère, c’est <strong>Marie Eugénie Vaimbois</strong>. Sa fille Jeanne a très probablement épousé ${heritagePassage('deuxemile','Émile Kissel')}, qui pourrait être le neveu de Marie Louise Crouvoisier. C’est par cette piste, du côté de Liliane, que nous sommes arrivés jusqu’au ${heritageLink('MCT1','récit de Michel Rassemusse')}.</p>
 <p class="h-digital">Moncourt, août 1914. Des soldats français emmènent trois hommes du village. Le mari de Marie Eugénie est l’un d’eux. Lui aussi se fait appeler Émile. Quand il part, leur petite Jeanne n’a pas encore trois ans. Sa grande sœur, Marie Émilienne, en a six.</p>
 <p class="h-digital"><strong>Pendant près de deux ans, aucune nouvelle.</strong> Et puis Marie Eugénie apprend qu’Émile est en Corrèze. Ils commencent à s’écrire. Les cartes montrent Tulle et la campagne alentour. Dans l’adresse, le village de Marie Eugénie a changé de nom. On écrit désormais <i lang="de">Monthoffen in Lothringen</i>.</p>
 ${carteMoncourt()}
 <p class="h-digital">En 1919, les petites filles retrouvent leur père. Selon Michel, la séparation a duré ${heritagePassage('cinquantecinqmois','cinquante-cinq mois')}. Il ignore combien de temps son grand-père est resté prisonnier. Michel n’avait que onze ans quand Émile est mort. De toutes les cartes qu’il aimait regarder, très peu ont survécu aux déménagements, à l’humidité et aux souris.</p>
 <p class="h-digital">Et pourtant, l’histoire entre cette famille et le Limousin n’est pas finie. Le 17 novembre 1940, les habitants de Moncourt montent dans des cars pour la gare de Gelucourt. Où les envoie-t-on&nbsp;? Michel raconte qu’à Avricourt, les voyageurs regardent de quel côté s’engage le train. Il part vers l’ouest.</p>
 <p class="h-digital">Reprenez ${heritageLink('RHO14','l’index du train des deux Claire')}. On y trouve Émile Jacquet, Marie Jacquet, Paul Rassemusse, puis une seconde Marie Jacquet. ${heritagePassage('bonnac','La mère et la fille&nbsp;?')} Cette fois, Marie Eugénie et Émile passent près de cinq ans ensemble à Bonnac-la-Côte. En octobre 1945, au retour, il reste deux maisons et l’église, raconte leur petit-fils.</p>
 <p class="h-digital">${heritageLink('MCT2','Voir Émile jeune et lire la suite du témoignage')} · ${heritagePassage('cartescorreze','Ce que Michel en a gardé')}</p>
 <p class="h-digital">Le 14 juillet 1928 se prépare à Thionville. Rendez-vous à ${heritageLink('EVD5','huit heures et quart précises au café Marty')}. Les anciens combattants doivent se ranger derrière le drapeau de la section pour la revue de la garnison. Sur ${heritageLink('EVD4','les sept noms annoncés')}, six doivent recevoir la Médaille des Évadés. Le quatrième, J. Crouvoisier, pourrait bien être ${heritagePassage('evade1928','Jules Joseph, le douanier')}, un cousin possible de Joseph, le garde de Dieuze.</p>
 <p class="h-digital">Quinze ans plus tard, c’est en Silésie que l’on retrouve Jules Joseph. Sur ${heritageLink('GLZ1','son acte de décès')}, le même village revient deux fois. Wallisfurth, le domicile de Jules, puis celui de ${heritagePassage('julesthionville','sa femme Madeleine')}.</p>
 <p class="h-digital">À Falck, en 1937, ${heritageLink('CJF1','une tombola pour assurer les sportifs')} semble nous ramener au même homme. Le président du club s’appelle Crouvoisier, il travaille aux douanes. Mais en novembre, ${heritageLink('CJF2','le journal ajoute une lettre')} après le nom du premier président. Un <strong>A</strong>. À Donnelay, à quatre ans d’écart, sont nés <em>deux</em> futurs douaniers Crouvoisier. Le deuxième s’appelait ${heritagePassage('tombolafalck','André Jules')}. Sa parenté avec Liliane et son passage à Falck restent à prouver.</p>
 <p class="h-digital">À la ${heritageLink('DJB1','page 121 du répertoire des Douanes')}, entre Cridlig et Cuenot, on lit simplement «&nbsp;Crouvoisier Jules&nbsp;». Lequel des deux&nbsp;? La date qui suit les départage. Le 4 mai 1894 est la date de naissance d’${heritageLink('STD1','André Jules')}. Sa fiche est très probablement celle que l’inventaire de 1938–1939 classe au ${heritageLink('DJB2','7ᵉ bataillon de Metz')}. Il reste à trouver sa brigade en 1937.</p>
 <p class="h-digital">À Juvelize est aussi né un autre ${heritagePassage('maquislasalle','Eugène Crouvoisier')}, en 1911. Sa parenté avec Joseph reste à établir. Pour le retrouver parmi les résistants, cherchez la onzième ligne de la liste du maquis Max et Vivay. À droite de son nom, la période reconnue s’achève le 13 septembre 1944. Remontez la colonne, puis redescendez-la. Sur cette seule page, neuf autres lignes finissent le même jour.</p>
 <p class="h-digital">Le ${heritageLink('EJO4','9 octobre 1949')}, en haut de la troisième colonne, on découvre la Médaille militaire accordée le 3 octobre à un Eugène Crouvoisier. L’adjudant-chef a dix-neuf ans de services, deux de moins que le gendarme décoré deux ans plus tôt. Est-ce l’homme du maquis&nbsp;? Il manque encore son état de services. ${heritagePassage('eugene1949','De Jeunesse à Bourgoin, retrouver la ligne d’Eugène')}</p>
 <h3 class="h-digital" id="heritage-toul" tabindex="-1">Le chauffeur né un 29 février</h3>
 <p class="h-digital">À la ${heritageLink('TSC21','page 913 de l’inventaire de la Résistance')}, descendez de deux lignes après Eugène. Vous êtes chez un autre Crouvoisier, sur une branche probable de Liliane. À côté du prénom Marcel, une date saute aux yeux. <strong>29 février 1904, Toul.</strong></p>
 <p class="h-digital">Ces trois indices nous ramènent au fils d’une jardinière, ${heritagePassage('patrontoul','Marie Eugénie Thiébaut')}. Marcel est chauffeur à Nancy. Dans les ${heritageLink('PTD9','bans du 4 juin 1926')}, il habite au 17, rue du Téméraire. Cinq ans plus tard, ${heritagePassage('blanchepassy','on le retrouve avec Blanche')}. Il est toujours chauffeur.</p>
 <p class="h-digital">Maintenant, faites glisser votre doigt vers la droite sur la ligne de Marcel. Le mot «&nbsp;Homologué&nbsp;» apparaît deux fois.</p>
 <table class="h-digital h-toul"><caption>Les trois lignes Crouvoisier du répertoire GR 16 P</caption><thead><tr><th scope="col">Prénom</th><th scope="col">Cote</th><th scope="col">Homologations</th></tr></thead>
 <tbody><tr><th scope="row">Eugène</th><td>151738</td><td>FFI</td></tr>
 <tr><th scope="row">Lucien</th><td>151739</td><td>Aucune mention</td></tr>
 <tr><th scope="row">Marcel</th><td>151740</td><td>RIF et DIR</td></tr></tbody></table>
 <p class="h-digital">Pour Eugène, ce sont les Forces françaises de l’intérieur. Pour Marcel, la Résistance intérieure française et une seconde rubrique qui réunit ${heritageLink('TSC22','les déportés et les internés résistants')}. Pour savoir ce que Marcel a vécu, il nous manque ${heritagePassage('troisdossiers','le dossier lui-même')}. Ces deux mentions concernent Marcel. Elles ne permettent aucune conclusion sur le parcours de Joseph.</p>
 <p class="h-digital">Entre les deux, il y a Lucien. Pas de date de naissance, pas de commune. ${heritagePassage('luciensansdate','Peut-on reconnaître le garçon de la photo de classe de Juvelize&nbsp;?')}</p>
 <h3 class="h-digital" id="heritage-bisping" tabindex="-1">La signature de Louise</h3>
 <p class="h-digital">À la page 124 du registre de Bisping, une piste du côté de Liliane commence par une rature. Nous sommes le 6 septembre 1740. Le curé écrit trois fois le même prénom. Christophe vient de naître. Christophe, le père, est manœuvre. Et voici ${heritagePassage('bisping','le troisième Christophe')}, le parrain, qui signe au bas de l’acte. Au-dessus du mot rayé, on lit le nom du nouveau-né. Caps.</p>
 <p class="h-digital">À côté de lui signe Louise Caps. Trois jours plus tard, sur la même page, une autre marraine fait une marque. Le curé dessine une boucle autour, pour qu’on sache à qui elle appartient.</p>
 <p class="h-digital">Si l’on retrouve ${heritagePassage('louisecaps','la signature de Louise')} vingt-cinq ans plus tôt, au mariage d’une femme de ce nom avec André Bailly, on tiendra peut-être le début d’une autre histoire. Car le parrain du petit Christophe est précisément le fils d’un André Bailly. Sa marraine serait-elle venue au baptême avec son propre fils&nbsp;?</p>
 <p class="h-digital">Et le nouveau-né&nbsp;? Si c’est bien lui qui épouse Catherine Florentin, son nom pourrait revenir deux fois dans l’arbre de Joseph Crouvoisier. Par une fille, Marie, du côté du père de Joseph. Par une autre, Marguerite, du côté de sa mère.</p>
 <div class="h-digital">${cheminsCaps()}</div>
 <p class="h-digital">Reste à comparer ${heritagePassage('deuxchemins','les deux mariages de 1796 et 1806')} et à retrouver ${heritagePassage('florentin','la trace de Catherine')}. Une date qu’on lui donnait pour sa mort pourrait bien être celle des noces suivantes de son mari.</p>
 <div class="h-digital">${heritageProof('Le registre de Bisping et les deux branches de Joseph','BIS1 BIS2 BIS3 BIS9 BIS11 BIS14 BIS15 BIS22 BIS19 BIS20 CJ1 CJ2 CJ3')}</div>
 <h3 class="h-digital" id="heritage-gueblanche" tabindex="-1">Cherchez le clocher</h3>
 <p class="h-digital">Dans la branche présumée de Liliane, une jeune femme a laissé son nom au bas d’une page de registre. Elle s’appelle Elisabeth Barbelin. Elle vient d’épouser Joseph Friche à Juvrecourt, le 12 février 1754. Trois dimanches de suite, on a annoncé leur mariage ici et dans une autre paroisse. Le curé en donne deux fois le nom. On déchiffre «&nbsp;Gueblanche&nbsp;».</p>
 <p class="h-digital">Retrouvez ce nom sur la carte du roi. Juste à droite du dernier <i>e</i>, un clocher au bord d’un ruisseau. Passez à l’autre carte. Le clocher est toujours là. Cette fois, le nom commence à sa droite. Le <i>ch</i> de «&nbsp;Gueblanche&nbsp;» a laissé place à un <i>g</i>.</p>
 <div class="h-digital">${cartesGueblanche()}</div>
 <p class="h-digital">C’est ${heritagePassage('gueblanche','Guéblange-lès-Dieuze')}. Le nom du village nous renseigne sur les bans de Joseph. Son lieu de naissance reste à vérifier.</p>
 <p class="h-digital">La septième des douze enfants du couple s’appelle Elisabeth, comme sa mère. Le livre de Juvrecourt permet de lire ce qui s’est passé entre les dix et les onze ans de ${heritagePassage('enfantsfriche','la petite Elisabeth')}. En mai 1777 naît sa sœur Marguerite. En août, elle perd Césaire, puis en octobre Nicolas. Le 2 janvier, Marguerite meurt à son tour. Le 13 mars, c’est leur mère, celle dont on vient de lire la signature. On ignore la cause de ces quatre décès.</p>
 <p class="h-digital">À Guéblange-lès-Dieuze, en 1953, la liste des onze élus commence par «&nbsp;MM.&nbsp;». À l’avant-dernière place, entre André et Marcel, on lit «&nbsp;${heritagePassage('apolline1953','Crouvoisier Apolline')}&nbsp;». Nous avions cherché une fille née Crouvoisier. Un témoin qui a connu la conseillère nous a mis sur la piste de son mariage. Selon toute vraisemblance, c’était <strong>Appoline Deprez</strong>, 46 ans, épouse de Paul Victor Crouvoisier.</p>
 <p class="h-digital">À Thionville, le ${heritagePassage('quatrestoll','4, rue Stoll')} revient en 1939 et en 1946, pour une naissance puis pour une entreprise de transports. Qui habitait cette maison&nbsp;?</p>
 <h3 class="h-digital" id="heritage-serafine" tabindex="-1">Les trois anniversaires de Gengenbach</h3>
 <p class="h-digital">À en croire ${heritageLink('VWS14','la transcription automatique du journal du 7 mars 1950')}, trois habitants de Gengenbach vont fêter leurs 75 ans en l’espace de quatre jours. La femme du milieu nous intéresse. Serafine Lehmann, née Walter, pourrait être une tante de Rose, la mère de Lucien.</p>
 <div class="h-mars h-digital">
  <div class="h-mars-head"><span>Gengenbach · Mars 1950</span>Quel âge a la femme du milieu&nbsp;?</div>
  <div class="h-mars-jours"><div><span>8 mars</span>Armbruster<b>75 ans</b></div><div><span>10 mars</span>Lehmann<b>?</b></div><div><span>11 mars</span>Fritsch<b>75 ans</b></div></div>
  <div class="h-mars-scan">${heritageLink('VWS13','Comparer les âges sur l’original')}</div>
  <details><summary>Vérifier l’âge de Serafine</summary><p><strong>76 ans.</strong> Le 6 se voit mieux dans ${heritageLink('VWS21','le journal d’Offenbourg')}. Même ordre, mêmes noms, mêmes âges. Les deux journaux ont pu recevoir la même liste.</p></details>
  <details><summary>Et en 1951, le 10 ou le 19 mars&nbsp;?</summary><p>Le texte automatique indique ${heritageLink('VWS17','le 19')}. Regardez ${heritageLink('VWS16','le chiffre après le 1')}. C’est un zéro. Le prénom s’écrit cette fois <i>Seraphine</i>. Elle a 77 ans le <strong>10 mars</strong>.</p></details>
 </div>
 <p class="h-digital">L’année suivante, Serafine ${heritageLink('VWS19','ouvre la liste des anniversaires')}. Les six femmes se suivent dans le même ordre ${heritageLink('VWS23','à Offenbourg')}. Sur six ans, de 1950 à 1955, on a retrouvé ${heritagePassage('dixmars','sept annonces pour cinq anniversaires')}. Seul 1953 nous échappe. Les cinq âges ramènent au même jour, le <strong>10 mars 1874</strong>.</p>
 <p class="h-digital">À treize ans, Serafine était entrée à ${heritageLink('VWL9','la fabrique de cigares de Gengenbach')}. Elle y a travaillé des dizaines d’années. Pour ses 80 ans, ${heritagePassage('serafinelehmann','Serafine')} reçoit des vœux et des cadeaux. Elle tient à remercier tout le monde. Le 13 mars 1954, dans ${heritageLink('VWS2','un petit cadre noir')}, elle signe de son nom et ajoute un seul mot pour adresse. Brückenhäuser, son quartier. Dans les décès du même mois, à Berghaupten, on retrouve ${heritagePassage('deuxserafine','une autre Serafine née Walter')}. Celle de Heiligenreute avait fêté ${heritageLink('VWS9','ses 75 ans le 20 septembre précédent')}. En mars 1955, le journal annonce à quelques jours d’intervalle ${heritageLink('VWS3','les 81 ans de l’une')} et ${heritageLink('VWS11','la messe anniversaire de l’autre')}.</p>
 <p class="h-digital">Serafine et Franziska Walter auraient-elles épousé deux cousins&nbsp;? Dans les registres d’Oberdorf, on trouve deux petites filles à neuf ans d’intervalle. ${heritageLink('SVL1','Maria Anna')} et ${heritageLink('KLS8','Carolina')} sont cousines germaines. Leurs pères sont frères. Or ce sont les noms de ces deux femmes qui ressortent quand on cherche les mères des deux mariés. ${heritagePassage('cousinesoberdorf','Suivre les deux familles jusqu’aux noces de 1886 et de 1899.')} Il reste à lire les deux actes en entier.</p>
 <p>Et Chantal&nbsp;? Son quatrième prénom est Rose. La mère de Lucien, celle qu’on est allé chercher au huitième rang de la liste de bronze, est là aussi, dans le prénom de sa petite-fille.</p>
 <p>Il reste une place à prendre dans l’album. Celle d’une feuille de papier, peut-être rangée sous un nom que personne ne pense à chercher. Si vous ouvrez un vieux carton et que vous tombez sur un diplôme d’apprenti ferblantier, regardez la date, puis le prénom.</p>
 <p class="h-finish">Merlebach, 1931.<br>Cherchez Guillaume. C’est Willy.</p>
 ${heritageProof('Le livret, les mariages parisiens, les registres militaires et les onze élus','LV1 J1 L9 FAMR1 CF29 CF69 CPR6 BR3 PP1 PPM1 PPM18 DIE31 GRM12 GRM13 GRM14 ICR14 JFL1 JFL5 JFL6 JFL7 GEN36 GEN37M APC1 LEA40 LIV16 PPI00 FFI52A FFI52M DEF2 CJA1 CJA2 CIV29G CIV29P CIN1996')}
 <div class="h-end"><button data-dossier="livret" data-section="0">Le mariage de Gérard et Chantal ${ic('arrow')}</button><button data-nav="0">Retrouver l’arbre ${ic('tree')}</button></div>
 <div class="h-imprint">Racines · Photographies du fonds familial Pieper · <a href="https://racines.pieper.fr/recits/willy">racines.pieper.fr/recits/willy</a></div>
 </section></div></div></article>`;
}

function heritageAction(button){
 const d=button.dataset;
 if('heritageCopy' in d){
  sendLink(wanted().startsWith('heritage-')?wanted():pageKey(),text=>{$('#h-status').textContent=text});
  return true;
 }
 const behavior=matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth';
 if('tour' in d){
  const first=$('[data-stop]');
  first.tabIndex=-1;first.focus({preventScroll:true});
  first.scrollIntoView({behavior,block:heritageStacked()?'end':'center'});
  return true;
 }
 if('chapter' in d){
  const section=$('#chapitre-'+d.chapter);
  section.scrollIntoView({behavior});
  section.querySelector('h2').focus({preventScroll:true});
  return true;
 }
 const chart=button.closest('.h-data');
 if(!chart)return false;
 const period=Number(d.period??chart.querySelector('[data-period][aria-pressed=true]').dataset.period);
 const unit=d.unit??chart.querySelector('[data-unit][aria-pressed=true]').dataset.unit;
 const checked=chart.querySelector('[data-scope-weddings]').getAttribute('aria-pressed')==='true';
 const include='scopeWeddings' in d?!checked:checked;
 const unions=heritageWeddings(P).filter(r=>include||(!uncertain(P[r.father])&&!uncertain(P[r.mother])));
 if('period' in d||'unit' in d||'scopeWeddings' in d){
  chart.innerHTML=heritageChart(unions,period,unit,include);
  chart.querySelector('scopeWeddings' in d?'[data-scope-weddings]':'period' in d?'[data-period][aria-pressed=true]':'[data-unit][aria-pressed=true]').focus({preventScroll:true});
  return true;
 }
 if('bar' in d){
  const show=button.getAttribute('aria-expanded')!=='true';
  $$('[data-bar]').forEach(b=>b.setAttribute('aria-expanded',show&&button===b));
  const result=$('#h-unions');
  result.hidden=!show;
  if(show){
   const {items,label}=heritageSeries(unions,period,unit).bars[+d.bar];
   const spouse=id=>`<button class="h-link" data-source="${id}">${e(nameOf(P[id]))}</button>`;
   result.innerHTML=`<button class="h-clear" aria-label="Fermer la liste" data-clear-bar="${d.bar}">${ic('x')}</button>
    <h3 tabindex="-1">${label} · ${items.length} ${items.length===1?'couple':'couples'}</h3>
    <ol>${items.map(({father,mother,wedding})=>`<li><span>${e(wedding)}</span>${spouse(father)} et ${spouse(mother)}</li>`).join('')}</ol>`;
   result.querySelector('h3').focus({preventScroll:true});
   result.scrollIntoView({block:'nearest'});
  }
  return true;
 }
 if('clearBar' in d){
  const selected=chart.querySelector(`[data-bar="${d.clearBar}"]`);
  selected.setAttribute('aria-expanded',false);
  $('#h-unions').hidden=true;
  selected.focus();
  return true;
 }
 return false;
}

// The photograph follows the text, and the list of chapters follows the reader.
const heritageStacked=()=>matchMedia('(max-width:980px) and (orientation:portrait)').matches;
let heritageWatch=[];
function heritageStart(){
 heritageWatch.forEach(w=>w.disconnect());heritageWatch=[];
 const photo=$('.h-frame img');
 if(!photo)return;
 const aim=(scale,x,y)=>{
  // Never show past the edge of the print.
  const half=50/scale,hold=v=>Math.min(100-half,Math.max(half,v));
  photo.style.transform=`translate(50%,50%) scale(${scale}) translate(${-hold(x)}%,${-hold(y)}%)`;
 };
 aim(1,50,50);
 const seen=new Map();
 const follow=(nodes,margin,act)=>{
  const watch=new IntersectionObserver(list=>{
   list.forEach(o=>seen.set(o.target,o.isIntersecting));
   act(nodes.findLastIndex(n=>seen.get(n)));
  },{rootMargin:margin});
  nodes.forEach(n=>watch.observe(n));heritageWatch.push(watch);
 };
 const stops=$$('[data-stop]'),leaves=$$('.h-leaf'),marks=$$('.h-rail button'),line=$('.h-rail ol');
 follow(stops,heritageStacked()?'-55% 0px -20% 0px':'-45% 0px -45% 0px',i=>{
  stops.forEach((s,j)=>s.classList.toggle('on',i===j));
  if(i>=0)aim(...heritageStops[i]);
  else if(stops[0].getBoundingClientRect().top>innerHeight/2)aim(1,50,50);
 });
 follow(leaves,'-35% 0px -60% 0px',i=>{
  if(i<0)return;
  marks.forEach((b,j)=>i===j?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'));
  line.scrollLeft=marks[i].offsetLeft-line.clientWidth/2+marks[i].offsetWidth/2;
 });
}

function carteMoncourt(){
 const bord=(n,point)=>Array.from({length:n},(_,i)=>{
  const [x,y]=point(i);
  return `<circle cx="${x}" cy="${y}" r="6"/>`;
 }).join('');
 const trous=bord(17,i=>[30+40*i,16])+bord(16,i=>[50+40*i,464])
   +bord(11,i=>[16,40+40*i])+bord(11,i=>[684,40+40*i]);
 return `<figure class="h-digital h-carte-moncourt">
  <a href="${e(S.MCT9.url)}" target="_blank" rel="noopener noreferrer">
   <svg aria-hidden="true" viewBox="0 0 700 480"><g fill="currentColor">${trous}</g></svg>
   <img src="${e(images.tulleJacquet)}" width="1280" height="853" loading="lazy" alt="Le cours de la Corrèze entre les deux quais de Tulle, en 2012.">
  </a>
  <figcaption>Un trou par mois de séparation. Nous avons imaginé cette bordure de 55 trous d’après le souvenir de Michel. La vue de Tulle date du 4 septembre 2012. ${heritageLink('MCT9','Photo de Babsy, Wikimedia Commons')} · <a href="https://creativecommons.org/licenses/by-sa/3.0/" target="_blank" rel="noopener noreferrer">CC BY-SA 3.0</a>.</figcaption>
 </figure>`;
}
