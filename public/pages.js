const family=[['Emilie','Lino Lohez','Aide à domicile',[['Sohan','2 mai 2014'],['Inès','3 octobre 2016'],['Mila','23 février 2020']],0],['Elisabeth','Jérôme Bender','Caisse de retraites de Forbach',[['Nathan','26 novembre 2025']],11],['Magali','Florian Minaux','Infirmière',[['Maël','16 février 2025']],9]];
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
 ['2-2','Marguerite Muller',9,'Portrait d’atelier conservé dans le document « Marguerite Pieper, née Muller ».'],
 ['2-0','Une photographie de mariage',9,'Ce tirage figure dans le dossier de Marguerite Muller. La légende ne date pas la prise de vue et ne nomme pas les deux personnes.'],
 ['2-1','Un portrait sur papier timbré',9,'Photographie conservée dans le document de Marguerite Muller.'],
 ['1-0','Willy en communiant',4,'Le titre du fichier identifie Willy. Date de prise de vue inconnue.'],
 ['0-1','Willy en uniforme',4,'L’un des deux portraits du fichier « Willy en militaire ».'],
 ['0-0','Willy en extérieur',4,'Second cliché du fichier « Willy en militaire ».'],
 ['5-0','À l’école Sainte-Barbe',5,'Micheline Pieper et Yvette Breyer sont camarades de classe. En 1952, Yvette épousera Willy, le frère du père de Micheline, et deviendra sa tante par alliance.'],
 ['4-0','Merlebach, le 9 juin 1941',5,'Le panneau date cette communion solennelle. La légende familiale cite Micheline Pieper et Yvette Breyer, alors âgée de treize ans.'],
 reumauxPhoto
];
const jobs=[
 ['Ingénieur en informatique et manager',10,[1],'Nicolas décrit les deux volets de son métier, l’ingénierie informatique et le management.'],
 ['Aide à domicile',0,[],'Emilie accompagne des personnes à leur domicile.'],
 ['Caisse de retraites',11,[],'Elisabeth travaille à la caisse de retraites de Forbach. Son poste exact reste à préciser.'],
 ['Infirmière',9,[],'Magali exerce le métier d’infirmière.'],
 ['Mineurs de fond',-1,[6,18],'Lucien a travaillé à la mine de Merlebach. Pour Pierre Muller, les sources divergent entre le travail à la mine, la clouterie et le métier de garde champêtre.'],
 ['Plomberie',1,[8,4,2],'Trois générations à Merlebach. Le tableau familial dit qu’Auguste était plombier. Gérard, son petit-fils, est déclaré installateur sanitaire en 1992 sur l’acte de naissance de Nicolas. Entre eux, un arbre en ligne présente Willy comme plombier et commerçant. Cette mention reste à confirmer.'],
 ['Couture et confection',2,[33,632,634,2526],'À Sarrelouis, Suzanne Michel est présentée comme couturière. Les listes familiales citent aussi plusieurs tailleurs d’habits.'],
 ['Clouterie et forge',3,[36,72,18,34,1262,1270,2524,2538,5028,20144],'À Saint-Avold et Merlebach, le métier de cloutier apparaît sur plusieurs générations de Muller. Le cloutier forgeait à la main des clous de fer.'],
 ['Charpente',4,[78,314],'Deux Nicolas Manck figurent comme charpentiers dans les documents. Le plus récent est né en 1792 à Merlebach.'],
 ['Meunerie',5,[58,5028,10104,7252,16912],'Certains moulins broyaient le grain. Celui de Simpt German servait, selon la liste familiale, à produire de l’huile.'],
 ['Vigne',6,[118,7232,7252,7254,58018,3646],'Dans la branche présumée de Liliane, plusieurs vignerons sont cités. Certains cumulaient cette activité avec d’autres métiers.'],
 ['Tissage',7,[76,5048,60,126],'Jean Dor, né à Freistroff en 1787, est dit tisserand. À Riedseltz, le même métier apparaît chez Michel Hübsch et Georges Klein. En 1849, deux autres tisserands déclarent le décès de la veuve de Georges. Les mentions de tissage remontent au moins au XVIIᵉ siècle dans la liste familiale.'],
 ['Travail de la terre',8,[158,316,638,1276,112,900,1806,1808,3616,3628,7256,7258,14516,58056,3602,30],'Le terme de laboureur revient souvent dans les relevés. À Seingbouse, Pierre Hamann est aussi cité comme maire.'],
 ['Cordonnerie',12,[64,66,1260,29008,58016,1822],'Antoine Michel est cité comme cordonnier. La même profession est attribuée à Christian Pieper dans un arbre en ligne.'],
 ['Maçons',null,[62,124],'À Altenstadt, Georges Stübel et son fils Jean sont tous deux maçons. En 1859, Jean signe la déclaration de naissance de Marguerite à Riedseltz. Vingt ans plus tard, le registre du mariage de sa fille le dit maître maçon, en allemand Maurermeister.',['CH9','CH11','CH12']],
 ['Domestique à Donnelay',null,[28],'Le 21 janvier 1896, lors de son mariage avec Marie Félicie Robert, Jean-Baptiste Crouvoisier est inscrit comme Knecht, domestique à Donnelay. Le texte en allemand emploie Johann Baptist. Il signe Jean Baptiste.',['CJ2','CJ3']]
];
function art(n,alt=''){
 if(n===null)return `<span class="act-art">${ic('file')}<small>Registre d’état civil</small><b>${alt==='Maçons'?'Altenstadt · 1856':'Juvelize · 1896'}</b></span>`;
 let key='metier-'+(n<0?13:n);return ' <span class="art" role="img" aria-label="Illustration · '+e(alt)+'" style="background-image:var(--'+key+')"></span>'}
function jobCard(i){let [title,n,ids,desc,refs=[]]=jobs[i];modal(title,`${n===null?'':art(n,title)+'<small>Illustration de métier · création par IA</small>'}<p class="mt">${desc}</p>${ids.map(id=>member(P[id])).join('')}${refs.map(ref).join('')}${i<4?ref('FAM'):''}${i===4?'<button class="btn mt" data-act="story">Le sauvetage de Lucien</button>':''}<button class="pill mt" data-album="1">Tous les métiers</button>`)}
function minePhotos(){
 const report=e(S.R1.url);
 return `<section class="mine-photos">
 <h3>Les photographies d’époque</h3>
 <small>Le Républicain Lorrain · Avril 1962</small>
 <a href="${report}#slide-3" target="_blank" rel="noopener noreferrer">Lucien, à gauche, aux côtés de René Pfeiffer ${ic('external')}</a>
 <a href="${report}#slide-5" target="_blank" rel="noopener noreferrer">Les retrouvailles de Lucien et de son frère ${ic('external')}</a>
 <small>Houillères du Bassin de Lorraine · Brochure de 2003, p. 15</small>
 <a href="https://www.declic-communication.fr/wp-content/uploads/2021/10/BrochureFinDuCharbonAFreymingMerlebachHistoireDhommes_compressed.pdf#page=17" target="_blank" rel="noopener noreferrer">Le siège de Merlebach vu du ciel et la formation des apprentis mineurs (PDF) ${ic('external')}</a>
 </section>`
}
function photoCredit(info){
 return `<small class="photo-credit"><a href="${info.source}" target="_blank" rel="noopener noreferrer">${e(info.credit)}</a> · <a href="${info.license}" target="_blank" rel="noopener noreferrer">CC BY-SA 4.0</a> · Format réduit</small>`
}
function story(){
 const [src,,,caption,info]=reumauxPhoto;
 modal('Les emmurés de Merlebach',`<div class="eyebrow">Avril 1962 &nbsp; / &nbsp; Moselle</div>${img('mine','Évocation de deux mineurs à la surface','class="cover mt"')}<small>Illustration générée pour ce récit. Les silhouettes sont imaginaires.</small>
<p class="lead">Mardi 10 avril 1962, vers midi. Lucien Leydinger et René Pfeiffer entendent la roche craquer au puits Reumaux. Ils se réfugient au fond de la galerie. Derrière eux, le passage s’effondre.</p>
<p>À l’étage 686, dans la veine 2 ouest, l’équipe se compte. Deux hommes manquent. Vers 14 heures, les mineurs perçoivent une réponse à leurs appels. Lucien et René frappent sur les tuyaux d’air.</p>
<h3>La nuit dans la galerie</h3>
<p>Les deux hommes disposent d’environ 80 mètres pour se déplacer. Ils dorment à même le sol. Vers trois heures du matin, les sauveteurs font passer du lait par la conduite d’eau. Les mineurs voient le liquide blanc arriver, mais ignorent ce que c’est. Ils n’en boivent pas.</p>
<h3>Mercredi 11 avril, 13 h 55</h3>
<p>Après environ vingt-six heures sous terre, les deux mineurs retrouvent le jour. Leurs camarades les attendent autour du puits. Sur une photographie du journal, Lucien retrouve son frère, mineur lui aussi. Les deux rescapés sont ensuite conduits à l’hôpital de Freyming.</p>
${minePhotos()}
<figure class="mine-site">
 <button class="wide" data-photo="${gallery.indexOf(reumauxPhoto)}" aria-label="Voir le site du puits Reumaux dans l’album">${img(src,info.alt,'class="cover" width="1280" height="853" loading="lazy"')}</button>
 <figcaption>${e(caption)}${photoCredit(info)}</figcaption>
</figure>
<h3>Ce que disent les journaux</h3>
<p>Les éditions des 11 et 12 avril du <em>Républicain Lorrain</em> permettent de dater l’accident et la remontée. Celle du 12 présente Lucien comme un père de trois enfants habitant Freyming, avec douze ans de mine. Elle lui donne 26 ans. Né le 30 août 1936, il en avait encore 25. La brève néerlandaise du 12 avril relate les signaux sans nommer les hommes. Nicolas a reconnu dans ce récit l’histoire de son grand-père.</p>
${member(P[6])}<button class="btn mt" data-letter="10">Demander le rapport de sauvetage</button><h3 class="mt">Les sources du récit</h3>${['R1','R4','R2','LY3','L9','MIN2','MIN3'].map(ref).join('')}`,'story')}
const photoIndex=i=>(i+gallery.length)%gallery.length;
function light(i){
 const [src,t,id,desc,info]=gallery[i];
 modal(e(t),`${img(src,info?.alt||t,'class="original"')}
 <div class="line"><button class="pill" data-photo="${photoIndex(i-1)}">← Avant</button><small>${i+1} / ${gallery.length}</small><button class="pill" data-photo="${photoIndex(i+1)}">Après →</button></div>
 <p class="mt">${e(desc)}</p>${info?photoCredit(info):''}
 ${id===5?dossierLink('yvette'):''}${member(P[id])}
 ${src==='reumaux'?`<button class="btn mt" data-act="story">Le sauvetage de Lucien ${ic('arrow')}</button>${minePhotos()}`:ref('D2')}`,'photo');
 A.dataset.photo=i
}
let familyTab=0;
function familyPage(){
 const tabs=segments('kin',['Fratrie de Nicolas','Autres générations'],familyTab);
 return tabs+(familyTab?dossierGrid():`<div class="siblings"><button data-id="1">${avatar(P[1])} Nicolas Pieper</button>${family.map((f,i)=>`<button data-family="${i}">${f[0]}</button>`).join('')}</div>
<div class="trio">${family.map(([sis,other,job,ch,pic],i)=>`<article class="sheet fam" id="fam${i}"><button data-job="${i+1}" class="wide" aria-label="Métier de ${sis}">${art(pic,job)}</button><div class="pad"><h2>${sis}</h2><button class="under" data-job="${i+1}">${job} ${ic('next')}</button><div class="hint">Avec ${other}</div>${ch.map(([n,d])=>`<div class="child"><b>${n}</b>${d}</div>`).join('')}</div></article>`).join('')}</div><div class="sheet nico mt">${art(10)}<div><div class="eyebrow">Leur frère</div><h2>Nicolas Pieper</h2><p>Ingénieur en informatique et manager</p><button class="under mt" data-id="1">Voir sa fiche ${ic('arrow')}</button></div></div><p class="sm mt">Témoignage de Nicolas. Les noms de famille des sœurs et des enfants restent à préciser. Les illustrations de métiers sont imaginaires.</p><button class="btn mt" data-kin="1">Découvrir les autres générations ${ic('arrow')}</button>`)}
const segments=(name,labels,sel)=>`<div class="seg">${labels.map((x,i)=>`<button class="${i===sel?'active':''}" data-${name}="${i}">${x}</button>`).join('')}</div>`;
function albumPage(){return segments('album',['Récits','Métiers','Photos'],album)+[`<button class="sheet feature" data-act="story">${img('mine','Illustration de la mine')}<div class="pad"><div class="eyebrow">Merlebach · Avril 1962</div><h2>Vingt-six heures sous terre</h2><p>Lucien Leydinger et René Pfeiffer ont un moyen de dire aux sauveteurs qu’ils sont en vie. Ils frappent.</p><span class="under mt">Lire le récit →</span></div></button><div class="trio mt">${[[8,'Le plombier de Sarrelouis','De la Sarre à Merlebach, le parcours d’Auguste dans le tableau familial.'],[5,'Yvette et Micheline','Camarades de classe à Sainte-Barbe, elles deviennent tante et nièce en 1952.'],[1174,'Saint-Avold en 1687','La liste Muller donne Mathias Becker, marchand, comme maire de la ville.']].map(([n,t,d],i)=>`<button class="sheet pad essay" ${i===1?'data-dossier="yvette"':'data-id="'+n+'"'}><div class="eyebrow">${short(P[n])}</div><h3>${t}</h3><p>${d}</p></button>`).join('')}</div>`,`<div class="trio mt">${jobs.map(([t,p,ids],i)=>`<button class="sheet job" data-job="${i}">${art(p,t)}<div><h3>${t}</h3><small>${i<4?['Nicolas','Emilie','Elisabeth','Magali'][i]:ids.length===1?'1 personne citée':ids.length+' personnes citées'}</small></div></button>`).join('')}</div>`,`<div class="trio mt">${gallery.map(([src,t,,,info],i)=>`<button class="sheet job gallery" data-photo="${i}">${img(src,info?.alt||t,'loading="lazy"')}<div><h3>${e(t)}</h3><small>${e(info?.credit||'Fonds familial · document de 2014')}</small></div></button>`).join('')}</div>`][album]+`<p class="sm mt">${album===2?'Les tirages de famille proviennent des documents transmis le 21 décembre 2014. La photographie du puits Reumaux date de 2017.':'Les illustrations sont des créations par IA. Les portraits de famille se trouvent dans Photos.'}</p>`}
const entries=[];
for(let p of people){
 for(let [type,dt,loc] of [['Naissance',p.born,p.bp],['Décès',p.died,p.dp]])if(yr(dt))entries.push({type,dt,loc,p});
 if(p.wedding&&p.father&&p.mother)entries.push({type:'Mariage',dt:p.wedding,loc:'',p:P[p.father],other:P[p.mother]})
}
entries.push(
 {p:P[5],dt:'9 juin 1941',type:'Communion',loc:'Merlebach',dossier:'yvette'},
 {p:P[6],dt:'10 avril 1962',type:'Éboulement',loc:'Puits Reumaux, Merlebach',story:true},
 {p:P[6],dt:'11 avril 1962',type:'Sauvetage',loc:'Puits Reumaux, Merlebach',story:true}
);
const months='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(' ');
function sortD(d){return Number(yr(d))*10000+(months.findIndex(t=>d.includes(t))+1)*100+(Number(d.match(/^(\d{1,2})\b/)?.[1])||0)}
entries.sort((a,b)=>sortD(b.dt)-sortD(a.dt));
let century=0,kind='';
function chrono(){let list=entries.filter(a=>(!kind||a.type===kind)&&(!century||Math.floor(+yr(a.dt)/100)===century)&&(pistes||!uncertain(a.p)));
 return `<div class="row"><label class="sel"><select id="when">${[0,20,19,18,17,16,15,14].map(n=>`<option value="${n}" ${n===century?'selected':''}>${n?n+'00 – '+n+'99':'Toutes les années'}</option>`).join('')}</select><i>${ic('down')}</i></label><label class="sel"><select id="etype">${['','Naissance','Mariage','Décès','Communion','Éboulement','Sauvetage'].map(n=>`<option value="${n}" ${n===kind?'selected':''}>${n||'Tous les événements'}</option>`).join('')}</select><i>${ic('down')}</i></label><small>${list.length} événements</small></div><p class="sm mt">Les mentions « vers », « avant » et « après » gardent leur sens. Le classement utilise l’année indiquée comme repère.</p><div class="timeline sheet mt">${list.map(a=>`<button ${a.story?'data-act="story"':a.dossier?`data-dossier="${a.dossier}"`:`data-id="${a.p.id}"`}><span>${e(a.dt)}</span><i style="background:${color[branches[a.p.id]]}"></i><div><small>${a.type}${a.other&&a.p.id===14?' · Date à vérifier':''}${uncertain(a.p)?' · Piste fragile':a.p.online?' · À vérifier':''}</small><h3>${e(nameOf(a.p)+(a.other?' & '+nameOf(a.other):''))}</h3><small>${e(a.loc)}</small></div>${ic('next')}</button>`).join('')||'<p class="pad">Aucun événement pour ces filtres.</p>'}</div>`}
const towns={};
for(let p of people)for(let [n,d,k] of [[p.bp,p.born,'Naissance'],[p.dp,p.died,'Décès']])if(n){let nm=n.split(' (')[0];(towns[nm]??={xy:data.coords[n],events:[]}).events.push([p,k,d])}
let town='Merlebach',mapScale=1,tx=0,ty=0;
function atlas(){let cities=Object.keys(towns).sort((a,b)=>a.localeCompare(b,'fr'));return `<div class="atlas"><section class="sheet mapbox"><div id="map"></div><div class="mapctrl"><button class="ib" data-map="1.55" aria-label="Zoom avant">${ic('plus')}</button><button class="ib" data-map=".645" aria-label="Zoom arrière">${ic('minus')}</button><button class="ib" data-map="0" aria-label="Réinitialiser la carte">${ic('center')}</button></div></section><aside class="sheet pad"><label class="sel"><select id="town" aria-label="Choisir un lieu">${cities.map(n=>`<option ${n===town?'selected':''} value="${e(n)}">${e(n)} (${towns[n].events.length})</option>`).join('')}</select><i>${ic('down')}</i></label><div id="towns"></div></aside></div><p class="sm mt">Naissances et décès localisés dans l’ascendance. Positions approximatives au centre des communes. Les lieux éloignés ou ambigus restent dans la liste. Carte simplifiée d’après l’API Géo et France GeoJSON.</p>`}
const project=([x,y])=>[(x-5.67)*290,(49.59-y)*440];
function drawMap(){
 const el=$('#map');let pts=Object.entries(towns).filter(([n,v])=>v.xy);
 el.innerHTML=`<svg viewBox="0 0 808 496" role="group" aria-label="Carte des communes"><g transform="translate(${404+tx} ${248+ty})scale(${mapScale})translate(-404 -248)">${data.bounds.map(([n,p])=>`<path fill="${n==='57'?'#f3eddb':n==='67'?'#e4e6d6':'#f9f7eb'}" stroke="#adaf96" stroke-width="1" d="M${p.map(c=>project(c).map(n=>n.toFixed(1)).join(',')).join('L')}Z"/>`).join('')}
 ${[['SARRE',373,83],['MOSELLE',398,282],['BAS-RHIN',598,391],['MEURTHE-ET-MOSELLE',69,468]].map(([n,x,y])=>`<text font-size="12" letter-spacing="3.3" fill="#728271" x="${x}" y="${y}">${n}</text>`).join('')}
 ${pts.sort(([a],[b])=>(a===town)-(b===town)).map(([n,v])=>{
 let [x,y]=project(v.xy),hot=town===n,sz=4+Math.sqrt(v.events.length)*1.5,show=hot||['Saint-Avold','Riedseltz','Sarrelouis','Apach','Sarreguemines','Juvelize'].includes(n);
 return `<g data-town="${e(n)}" role="button" aria-label="${e(n)}" transform="translate(${x} ${y})scale(${1/mapScale})"><title>${e(n)} · ${v.events.length}</title><circle r="${hot?sz+4:sz}" fill="${hot?'#b25334':'#275e51'}" stroke="white" stroke-width="1.6"/>${show?`<text x="${n==='Saint-Avold'?-9:9}" y="${hot?-16:17}" text-anchor="${n==='Saint-Avold'?'end':'start'}" style="paint-order:stroke;stroke:#f8f6ee;stroke-width:4;fill:#253e35;font-size:15px;font-weight:600">${e(n)}</text>`:''}</g>`}).join('')}</g></svg>`;
 el.querySelectorAll('g[data-town] text').forEach(t=>{let a=t.parentElement;a.parentElement.append(a);if(a.dataset.town==='Riedseltz'&&town!=='Riedseltz')t.setAttribute('y','32');if(a.dataset.town==='Juvelize'&&town!=='Juvelize')t.setAttribute('y','30')});$('#town').value=town;let t=towns[town];$('#towns').innerHTML=`<h2 class="mt">${e(town)}</h2>${!t.xy?'<small>Hors de la carte régionale</small>':''}${t.events.map(([p,k,d])=>member(p,k)).join('')}`;
}
function mapInit(){let el=$('#map'),p;el.onpointerdown=ev=>{p=[ev.clientX,ev.clientY,tx,ty]};el.onpointermove=ev=>{if(!p)return;let dx=ev.clientX-p[0],dy=ev.clientY-p[1];if(Math.abs(dx)+Math.abs(dy)<5)return;el.setPointerCapture(ev.pointerId);tx=p[2]+dx*808/el.clientWidth;ty=p[3]+dy*808/el.clientWidth;drawMap()};el.onpointerup=el.onpointercancel=()=>p=null;drawMap()}

