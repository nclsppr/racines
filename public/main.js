'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s)), P=data.people,S=data.sources, people=Object.values(P), paths={},branches={},kids={};
// French spacing: a line never starts with « ? » and never cuts a number, « n° 5 » or « 5 mars ».
const glue=s=>s.replace(/ (?=[»?!:;])/g,'\u00a0').replace(/« /g,'«\u00a0').replace(/(\d) (?=\d{3}(?!\d))/g,'$1\u00a0').replace(/(n°|nos|p\.) (?=\d)/g,'$1\u00a0').replace(/(\d|er|ᵉʳ) (?=(?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)(?!\p{L}))/gu,'$1\u00a0');
const thousands=n=>String(n).replace(/(\d)(?=(\d{3})+$)/g,'$1\u00a0');
const e=s=>glue(String(s??'')).replace(/[<>&"']/g,x=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[x])),fold=s=>String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ß/g,'ss').replace(/[-.’']/g,' '),caps=s=>s.toLowerCase().replace(/(^|[- '])(\p{L})/gu,(_,a,b)=>a+b.toUpperCase()).replace(/^Von /,'von '),nameOf=p=>[p.given,caps(p.marriedName?.includes('-')?p.marriedName:p.surname)].filter(Boolean).join(' '),short=p=>[{4:'Willy',5:'Yvette'}[p.id]||p.given.split(' ')[0],caps(p.surname)].filter(Boolean).join(' '), yr=s=>(s||'').match(/\d{4}/)?.[0]||'', fmt=s=>s?(/^(avant|vers|après|entre)/.test(s)?s:yr(s)):'',dates=p=>p.born&&p.died?[fmt(p.born)+' - '+fmt(p.died),ageAtDeath(p)].filter(Boolean).join(' · '):p.born?fmt(p.born):p.died?'† '+fmt(p.died):'', uncertain=p=>!!(p.leydinger||p.walter||p.hyp||p.fragile);
// Age at death, exact when both days are known and rounded otherwise. The baptism stands in for a missing birth.
function ageAtDeath(p){
 const read=s=>!yr(s)||/^(avant|après|entre)/.test(s)?null:{y:+yr(s),m:months.findIndex(t=>s.includes(t)),d:+(s.match(/(\d{1,2})(?:er)? \p{L}/u)?.[1]||0),near:s.startsWith('vers')};
 // A full baptism date is closer to the truth than a birth known only by its year.
 const start=p.baptism&&(!p.born||p.born===yr(p.baptism))?p.baptism:p.born;
 const a=read(start),b=read(p.died||p.burial);
 if(!a||!b||b.y<a.y||b.y-a.y>112)return '';
 const exact=a.d&&b.d&&!a.near&&!b.near,count=(n,word)=>n+' '+word+(n>1&&word!=='mois'?'s':'');
 if(!exact)return b.y>a.y?'environ '+count(b.y-a.y,'an'):a.near||b.near?'':'moins d’un an';
 const gap=(b.y-a.y)*12+b.m-a.m-(b.d<a.d?1:0);
 if(gap<0)return '';
 if(gap>=24)return count(Math.floor(gap/12),'an');
 if(gap)return gap===12?'1 an':count(gap,'mois');
 const days=Math.round((Date.UTC(b.y,b.m,b.d)-Date.UTC(a.y,a.m,a.d))/864e5);
 return days?count(days,'jour'):'le jour de sa naissance';
}
const deathOf=p=>{const age=ageAtDeath(p);return [[p.died,age&&p.died?(age.startsWith('le ')?age:'à '+age):''].filter(Boolean).join(', '),p.dp].filter(Boolean).join(' · ')};
// Une fiche peut occuper plusieurs places, y compris dans les deux moitiés de l’arbre.
const sosaByPath={},personBySosa=new Map();
function route(id=1,trail=[],sosa=1){
 if(!id)return;
 const p=P[id],r=[...trail,id];
 (paths[id]??=[]).push(r);
 (sosaByPath[id]??=[]).push(sosa);
 personBySosa.set(String(sosa),id);
 branches[id]??=r[2]||id;
 if(trail.length)(kids[id]??=new Set()).add(trail.at(-1));
 route(p.father,r,sosa*2);
 route(p.mother,r,sosa*2+1);
}
route();
const sosaNumbers=id=>[...sosaByPath[id]].sort((a,b)=>a-b).join(', ');
// Un numéro Sosa code chaque étape du trajet en binaire, père 0 et mère 1.
// On conserve le trajet choisi quand on monte ou descend dans cette lignée.
let activeSosa=1;
function sosaFor(id,from=activeSosa){
 const places=sosaByPath[id];
 if(!places)return;
 if(places.length===1)return places[0];
 const current=from.toString(2);
 return places.find(n=>current.startsWith(n.toString(2))||n.toString(2).startsWith(current))??id;
}
const pathFor=id=>paths[id][sosaByPath[id].indexOf(sosaFor(id))];
const sideOf=sosa=>sosa<4?sosa:parseInt(sosa.toString(2).slice(0,3),2);
const strokes={
 layers:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',undo:'M9 5l-6 6 6 6M3 11h11a6 6 0 0 1 6 6v2',down:'M6 9l6 6 6-6',save:'M12 3v12M7 10l5 5 5-5M4 20h16',next:'M9 5l7 7-7 7',arrow:'M3 12h17M14 6l6 6-6 6',minus:'M5 12h14',plus:'M5 12h14M12 5v14',pause:'M9 5v14M15 5v14',play:'M8 5l11 7-11 7z',expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',x:'M5 5l14 14m0-14L5 19',lock:'M5 10h14v11H5zM8 10V7a4 4 0 1 1 8 0v3m-4 5v2',external:'M13 4h7v7m0-7L10 14m-1-9H4v15h15v-5',center:'M19 12a7 7 0 1 1-14 0 7 7 0 1 1 14 0M2 12h5m10 0h5M12 2v5m0 10v5'};
const ic=x=>`<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">${glyphs[x]||`<path d="${strokes[x]}"/>`}</svg>`;
// Number 1 stands for the four children: they share every ancestor.
const FOUR='Nicolas, Elisabeth, Emilie et Magali',who=p=>p.id===1?FOUR:short(p);
$$('[data-i]').forEach(i=>i.innerHTML=ic(i.dataset.i));
const menu=[['tree','Arbre'],['people','Famille'],['atlas','Atlas'],['clock','Chronologie'],['book','Album'],['file','Archives']];
const menuButtons=menu.map(([i,l],n)=>`<button data-nav="${n}">${ic(i)}${l}</button>`).join('');
$('#nav').innerHTML=menuButtons;
// Cool tones on Gérard's side, warm tones on Chantal's side. The same palette as the engravings.
const color=['','#f3cf86','#6ea6cf','#dd9a4e','#5f9ed0','#8fd1d6','#eeb24a','#dd8459'];
const pics={4:'0-1',8:'3-0',9:'2-2'}, initials=p=>[p.given[0],p.surname[0]].join(''),img=(src,alt,att='')=>`<img src="${lite[src]||images[src]}" alt="${e(alt)}" decoding="async" ${att}>`;
const avatar=p=>`<span class="avatar" style="background:${color[branches[p.id]]}">${p.id===1?ic('mark'):pics[p.id]?img(pics[p.id],''):initials(p)}</span>`;
const rel=p=>['','Enfants de Gérard et Chantal',p.id===2?'Père':'Mère',p.id%2?'Grand-mère':'Grand-père',p.id%2?'Arrière-grand-mère':'Arrière-grand-père'][p.generation]||'Génération '+p.generation;
const tag=p=>p.breyer&&p.leydinger?'Parenté commune à vérifier':p.leydinger?'Parents d’Émile à confirmer':p.walter?'Parents de Rose à confirmer':p.fragile?'Chronologie incohérente':p.hyp?'Filiation de Liliane à vérifier':p.online?'Arbre en ligne à vérifier':'';
const ofName=name=>(/^[aeiouyhàéèêëîïôùü]/i.test(name)?'d’':'de ')+name;
const member=(p,desc='',sosa)=>`<button class="member" data-id="${p.id}"${sosa?' data-sosa="'+sosa+'"':''}>${avatar(p)}<span><b>${e(p.id===1&&!/^(Naissance|Décès|Baptême|Inhumation)$/.test(desc)?FOUR:p.id===3||p.id===1?short(p):nameOf(p))}</b><small>${e([desc,desc==='Naissance'?p.born:desc==='Décès'?p.died:desc==='Baptême'?p.baptism:desc==='Inhumation'?p.burial:dates(p),uncertain(p)?'Piste':''].filter(Boolean).join(' · ')||rel(p))}</small></span>${ic('next')}</button>`;
// Long lists are written a hundred rows at a time, as the reader scrolls. The button serves the keyboard.
const lists={};
let nearEnd;
function longList(id,items,row,attributes=''){
 lists[id]={items,row,at:0};
 return `<div data-list="${id}" ${attributes}>${nextRows(id)}</div>${restOf(id)}`;
}
function nextRows(id){const l=lists[id];return l.items.slice(l.at,l.at+=100).map(l.row).join('')}
function restOf(id){const left=lists[id].items.length-lists[id].at;return left>0?`<button class="pill wide mt" data-rest="${id}">Afficher la suite · encore ${thousands(left)}</button>`:''}
function growList(button,focus){
 const id=button.dataset.rest,box=$(`[data-list="${id}"]`),first=box.children.length;
 box.insertAdjacentHTML('beforeend',nextRows(id));button.outerHTML=restOf(id);watchLists();
 if(focus){const row=box.children[first],goal=row.matches('button,a')?row:row.querySelector('button,a')||row;goal.tabIndex=0;goal.focus({preventScroll:true})}
}
function watchLists(){
 nearEnd??=new IntersectionObserver(all=>all.forEach(x=>x.isIntersecting&&x.target.isConnected&&growList(x.target)),{rootMargin:'1500px'});
 nearEnd.disconnect();$$('[data-rest]').forEach(b=>nearEnd.observe(b));
}
const ref=k=>{let s=S[k];return `<div class="ref"><b>${k}</b><div>${s.url?`<a href="${e(s.url)}" target="_blank" rel="noopener noreferrer">${e(s.title)} ${ic('external')}</a>`:e(s.title)}${s.url.includes('mail.google')?'<small>Gmail privé · compte du destinataire requis</small>':''}</div></div>`};
// A passage can cite thirty records, and a story four hundred passages: each list is written when someone opens it.
const sourceList=refs=>`<details data-refs="${refs.join(' ')}"><summary>Sources · ${refs.join(' · ')}</summary></details>`;
function openSources(list){
 const refs=list?.dataset.refs;if(!refs)return;
 delete list.dataset.refs;list.insertAdjacentHTML('beforeend',refs.split(' ').map(ref).join(''));
}
// Every story has a page of its own at /recits/…, so a link sent to someone shows its title and its picture.
// The publication writes these pages (scripts/recits.mjs) and marks the site. Without the mark, offline for instance, addresses stay behind the #.
const hasPages=document.documentElement?.dataset.recits!==undefined;
const pageNames={heritage:'willy',dossiers:''};
const storyOf=key=>Object.hasOwn(passagesDirects,key)?passagesDirects[key][0]:/^livret-\d$/.test(key)?'livret':key.startsWith('heritage-')?'heritage':key;
const isStory=key=>key==='lucien'||Object.hasOwn(pageNames,key)||Object.hasOwn(dossiers,key);
function linkTo(key){
 const story=storyOf(key);
 if(!hasPages||!isStory(story))return key&&'#'+key;
 const name=pageNames[story]??story;
 return 'recits'+(name&&'/'+name)+(story===key?'':'#'+key);
}
const shareLink=(key,label,cls='')=>`<a class="under ${cls}" href="${linkTo(key)}" data-share="${key}"><span>${label}</span> ${ic('share')}</a>`;
const A=$('#modal'), box=$('#dialogwrap'), small=()=>innerWidth<=800,stacked=()=>innerWidth<=980;
let tab=0,mode=0,root=1,selected=1,depth=small()?4:6,pistes=true,hist=[],album=0,archive=0;
const allowed=id=>id&&(pistes||!P[id]||!uncertain(P[id]));
const sheet=(label,content,tools='')=>`<div class="mhead line"><h2>${label}</h2>${tools}<button class="ib" data-act="close" aria-label="Fermer">${ic('x')}</button></div><div class="mbody">${content}</div>`;
function modal(label,content,cls='',tools=''){A.className=cls;delete A.dataset.dossier;box.innerHTML=sheet(label,content,tools);if(!A.open)A.showModal();A.scrollTop=0;address(null,true)}
const fact=(ico,k,desc,note)=>`<div class="fact">${ic(ico)}<div><small>${e(k)}</small><b>${e(desc)}</b>${note?'<small>'+e(note)+'</small>':''}</div></div>`;
// The four children come first and on equal footing.
function kinProfile(){
 $('#profile').innerHTML=`<div class="head"><div class="eyebrow">Génération 1</div><div class="portrait" style="--tone:#f3cf86">${ic('mark')}</div>
 <h2>La fratrie</h2><small>Les enfants de Gérard et Chantal</small></div>
 <div class="body"><div class="four">${kinOrder.map(i=>`<button class="member" data-family="${i}"><span class="avatar">${ic('birth')}</span><span><b>${family[i][0]}</b><small>${e([family[i][2],family[i][3].map(x=>x[0]).join(', ')].filter(Boolean).join(' · '))}</small></span>${ic('next')}</button>`).join('')}</div>
 <div class="group"><div class="hint">Leurs parents</div>${[2,3].map(i=>member(P[i])).join('')}</div>
 ${dossierLinks(1)}<button data-source="1" class="pill wide mt">${ic('file')} Consulter les sources (${P[1].sources.length}) ${ic('next')}</button></div>`;$('#profile').scrollTop=0;
}
// Shortcuts to the far ends of some branches, shown on the card.
function shortcuts(id){
  let out='';
  if(id===5&&pistes)out+='<button class="under" data-branch="183">Branche Bonhomme · 11 générations →</button>';
  if(id===5&&pistes)out+='<button class="under" data-branch="44">Branche Kupper · 13 générations →</button>';
  if(id===5&&pistes)out+='<button class="under" data-branch="21">Branche Trunzler · 16 générations possibles →</button>';
  if(id===5&&pistes)out+='<button class="under" data-branch="41">Les deux sœurs Metzen →</button>';
  if(id===41)out+='<button class="under" data-branch="5">← Yvette</button><button class="under" data-dossier="sarre" data-section="54">Les deux sœurs Metzen</button>';
  if(id===21&&pistes)out+='<button class="under" data-branch="5">← Yvette</button><button class="under" data-dossier="sarre">Les Breyer en Sarre</button><button class="under" data-branch="168">Les ancêtres du maître d’école →</button>';
  if(id===21&&pistes)out+='<button class="under" data-branch="86">Les Forster et les Kurtz →</button>';
  if(id===86)out+='<button class="under" data-branch="21">← Joséphine</button><button class="under" data-branch="1383">Les verriers et la Saxe →</button><button class="under" data-dossier="sarre" data-section="20">Les deux Catharina</button>';
  if(id===21||id===86)out+='<button class="under" data-dossier="sarre" data-section="66">Les deux branches Karrenbauer</button><button class="under" data-dossier="sarre" data-section="71">Les pêcheurs de 1572</button>';
  if(id===1383)out+='<button class="under" data-branch="86">← Les Forster</button><button class="under" data-dossier="sarre" data-section="16">La piste de Lengefeld</button><button class="under" data-show="88512">Les trois chemins vers Asmus</button>';
  if(id===168)out+='<button class="under" data-branch="21">← Joséphine</button><button class="under" data-dossier="sarre" data-section="9">Le maître d’école</button>';
  if(id===6&&pistes)out+='<button class="under" data-branch="13">Rose Walter et les familles de Berghaupten →</button><button class="under" data-branch="192">Falck et Téterchen · 10 générations →</button>';
  if(id===192)out+='<button class="under" data-branch="6">← Lucien</button><button class="under" data-dossier="originesleydinger" data-section="19">Kieffer ou Leydinger</button>';
  if(id===44&&pistes)out+='<button class="under" data-branch="5">← Yvette</button><button class="under" data-branch="354">Huth et Meyer · jusqu’à la 13ᵉ génération →</button>';
  if(id===354)out+='<button class="under" data-branch="44">← André Kupper</button><button class="under" data-dossier="siersthal">Les familles du pays de Bitche</button>';
  if(id===6)out+='<button class="under" data-dossier="originesleydinger" data-section="17">Les parents d’Émile</button><button class="under" data-dossier="parentsrose">Les parents de Rose</button><button class="under" data-dossier="fratries">Les fratries</button>';
  if(id===183)out+='<button class="under" data-branch="5">← Revenir à Yvette</button><button class="under" data-dossier="bonhomme">Lire le récit des verriers</button>';
  return out&&'<div class="further">'+out+'</div>';
}
function profile(){
 if(selected===1)return kinProfile();
 if(!P[selected])return relativeCard(selected);
 const p=P[selected],c=Array.from(kids[selected]||[]),spouses=[...new Set(c.flatMap(i=>[P[i].father,P[i].mother].filter(n=>n&&n!==selected)))],pic=pics[selected];
 let details=[p.baptism?fact('book','Baptême',[p.baptism,p.baptismPlace].filter(Boolean).join(' · ')):'',p.born||p.bp?fact('birth','Naissance',[p.born,p.bp].filter(Boolean).join(' · ')):'',p.died||p.dp?fact('death','Décès',deathOf(p)):'',p.burial?fact('book','Inhumation',[p.burial,p.burialPlace].filter(Boolean).join(' · ')):'',p.occupation?fact('tool','Activité',p.occupation):'',...c.filter(i=>P[i].wedding).map(i=>fact('rings','Mariage'+(i===7?' · date à vérifier':''),P[i].wedding,P[i].wedding_comment))].join('');
 $('#profile').innerHTML=`<div class="head"><div class="eyebrow">Génération${new Set(paths[selected].map(r=>r.length)).size>1?'s':''} ${[...new Set(paths[selected].map(r=>r.length))].sort((a,b)=>a-b).join(' et ')} · Sosa ${sosaNumbers(selected)}</div>
 <div class="portrait" style="--tone:${color[sideOf(sosaFor(selected))]}">${pic?img(pic,nameOf(p)):'<b>'+initials(p)+'</b>'}</div>
 <h2>${e(p.id===1?short(p):nameOf(p))}</h2><small>${[p.generation<5?rel(p):'',dates(p)].filter(Boolean).join(' · ')}${selected===4?' · dit Willy':selected===5?' · dite Yvette':''}</small></div>
 <div class="body">
 ${tag(p)&&!reviewedIdentity(selected)?`<div class="alert">${tag(p)}${p.breyer&&p.leydinger?' · Les parents d’Yvette sont connus. Ceux d’Émile restent à confirmer. Le rapprochement des Büch de Bietschied repose sur des généalogies publiées.':p.leydinger?' · Le lien entre Émile et le couple Leydinger et Mohr repose sur les tables et l’index du mariage de 1928.'+([768,769,1536,1537,1538,1539,3072,3073,3074,3075].includes(p.id)?' Le baptême de 1750 porte le prénom Magdelaine au lieu de Marguerite pour la mère de Pierre.':p.online?' Certaines données de cette fiche proviennent d’arbres en ligne.':''):p.walter?' · La recherche par les parents retrouve le mariage de 1928. Leur identité complète reste à vérifier sur l’acte.':p.fragile?' · Le mariage attribué à Mayeten vers 1560 la ferait se marier vers dix ans.':p.hyp?' · Toute cette lignée dépend de ses parents présumés.':''}</div>`:''}
 ${reviewNote(selected)}
 ${details?'<div class="events">'+details+'</div>':''}
 ${selected===6?`<button class="btn wide mt" data-act="story">Merlebach, avril 1962 ${ic('arrow')}</button>`:''}
 ${shortcuts(selected)}
 ${p.note&&p.note.length>800?`<details class="bio sm mt"><summary>Lire la notice complète</summary><p>${e(p.note)}</p></details>`:p.note?`<p class="sm mt">${e(p.note)}</p>`:''}
 ${lineage(selected)}
 ${kinLinks(selected)}
 ${spouses.length?`<div class="group"><div class="hint">${c.some(i=>P[i].wedding)||[6,7].includes(selected)?'Union':'Autre parent'}</div>${spouses.map(i=>member(P[i])).join('')}</div>`:''}
 ${dossierLinks(selected)}
 ${gallery.some(r=>r[2]===selected)?`<button data-photos="${selected}" class="under mt">${ic('camera')} Dans l’album</button>`:''}
 ${jobs.map(([title,,ids],i)=>ids.includes(selected)?`<button class="under mt" style="margin-right:12px" data-job="${i}">${ic('tool')} ${e(title)}</button>`:'').join('')}
 <button data-source="${selected}" class="pill wide mt">${ic('file')} Consulter les sources (${p.sources.length}) ${ic('next')}</button>
 <button class="under mt" data-act="copy-link">${ic('external')} Copier le lien vers cette fiche</button>
 </div>`;$('#profile').scrollTop=0;
}
function ancestors(id){return paths[id].map((r,i)=>`<h3>${paths[id].length>1?'Chemin '+(i+1)+' · Sosa '+sosaByPath[id][i]:'De la fratrie à '+(id===2838?nameOf(P[id]):short(P[id]))}</h3>${r.map((v,n)=>member(P[v],'G'+(n+1),Math.floor(sosaByPath[id][i]/2**(r.length-1-n)))).join('')}`).join('')}
function remember(){hist.push([root,selected,mode,depth,pistes,activeSosa]);if(hist.length>80)hist.shift()}
// One click is enough: the person takes the centre, with the ancestors below and the way up to us above.
const personKey=id=>id===1?'':P[id]?'personne-'+sosaFor(id):'arbre-'+id;
function pick(id,sosa){
 if(!kinName(id))return;
 const was=tab,held=stage.contains(document.activeElement);remember();
 activeSosa=sosaByPath[id]?.includes(sosa)?sosa:sosaFor(id)??1;
 if(mode&&P[id])selected=id;else{mode=0;root=selected=id;fit(false)}
 if(P[id]&&uncertain(P[id]))pistes=true;
 if(parentReviews.has(id)||reviewedIdentity(id))halves.roots=true;
 A.close();if(was)go(0);else renderTree();
 if(held&&!mode)fan.querySelector('.ring .sector')?.focus({preventScroll:true});
 address(personKey(id));
 if(document.body.classList.contains('expanded'))return;
 // Bring the drawing into view, never past it.
 const box=stage.getBoundingClientRect(),bottom=innerHeight-(small()?62:0);
 if(box.top<0||box.top>bottom*.45||stacked()&&box.bottom>bottom+40)$('#workspace').scrollIntoView({block:'start',behavior:was||routing||matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'});
}
function sources(n){let p=P[n];modal(e(nameOf(p)),`<p>${e(p.note||'Les références ci-dessous indiquent l’origine de cette fiche.')}</p>${tag(p)?'<p class="alert">'+tag(p)+'</p>':''}<h3 class="mt">Références</h3>${p.sources.map(ref).join('')}<button class="pill mt" data-show="${n}">Voir le chemin jusqu’à la fratrie</button>`)}
// A border family changes spelling with the clerk. Names also match by ear, and first names by their French or German twin.
const twins=new Map('jean johann johannes joannes joes hans|pierre peter petrus|nicolas nikolaus nicolaus klaus|jacques jacob jakob|joseph josef|josephine josefine josephina|georges georg|guillaume wilhelm willy|francois franz franciscus|francoise franziska|charles karl carl|louis ludwig|henri henry heinrich|frederic friedrich|etienne stephan|andre andreas|antoine anton|michel michael|matthieu mathieu mathias matthias|laurent lorenz|chretien christian|conrad konrad|adam adamus|paul paulus|catherine katharina catharina|marguerite margaretha margarethe margareta margarete|elisabeth elisabetha elise|marie maria|anne anna|barbe barbara|madeleine magdalena|suzanne susanna|jeanne johanna|therese theresia|gertrude gertrud|eve eva|helene helena|agathe agatha'.split('|').flatMap((g,i)=>g.split(' ').map(w=>[fold(w),i])));
const byEar=s=>[[/sch/g,'s'],[/ch/g,'x'],[/ck|q|c(?![eiy])/g,'k'],[/c/g,'s'],[/ph/g,'f'],[/t?h(?![aeiouy])/g,m=>m[0]==='t'?'t':''],[/th/g,'t'],[/dt|d$/g,'t'],[/tz|ts|z/g,'s'],[/w/g,'v'],[/y/g,'i'],[/ou/g,'u'],[/(.)\1+/g,'$1'],[/([ao])[eu]/g,'$1'],[/[ae]i/g,'e'],[/ie/g,'i'],[/ue/g,'u']].reduce((r,[a,b])=>r.replace(a,b),s);
const heard=new WeakMap();
function nameWords(p){
 if(!heard.has(p)){const name=fold([p.given,p.surname,p.marriedName,p.birthName].filter(Boolean).join(' '));heard.set(p,{name,words:name.split(/\s+/).map(w=>[w,byEar(w)])})}
 return heard.get(p);
}
// Three points for the name as typed, two for a close spelling, one for any other mention. No points, no result.
function matchScore(p,terms,text){
 const {name,words}=nameWords(p);let sum=0;
 for(const t of terms){
  const ear=t.length>3&&/^[a-z]+$/.test(t)&&byEar(t),twin=twins.get(t);
  const s=name.includes(t)?3:ear&&ear.length>2&&words.some(([w,k])=>k.startsWith(ear))||twin!==undefined&&words.some(([w])=>twins.get(w)===twin)?2:text.includes(t)?1:0;
  if(!s)return 0;
  sum+=s;
 }
 return sum;
}
const byScore=(list,score)=>list.map(p=>[p,score(p)]).filter(([,s])=>s).sort((a,b)=>b[1]-a[1]);
function search(){modal('Rechercher',`<label class="find">${ic('search')}<input type="search" id="q" autocomplete="off" placeholder="Nom, lieu, métier, année ou n° Sosa"></label><div id="results"></div>`);$('#q').focus();$('#q').oninput=results;results()}
function results(){
 const q=fold($('#q').value.trim()),a=q.split(/\s+/),byNumber=personBySosa.get(q);
 const all=q?byScore(people,p=>p.id===byNumber?99:matchScore(p,a,fold([nameOf(p),short(p),p.bp,p.dp,p.born,p.died,p.baptism,p.baptismPlace,p.burial,p.burialPlace,p.occupation,p.note,p.id===1?FOUR+' ingénieur informatique manager':''].join(' '))))
  .sort(([x,s],[y,t])=>t-s||Number(fold(short(y))===q)-Number(fold(short(x))===q)||Number(fold(nameOf(y)).includes(q))-Number(fold(nameOf(x)).includes(q))):[1,2,3,4,5,6,7].map(i=>[P[i],0]);
 const persons=q?relativeMatches(a):[];
 const passages=q?dossierResults(a):[];
 const proches=family.map((f,i)=>[f,i]).filter(([f])=>q&&a.every(t=>fold(f.flat(Infinity).join(' ')).includes(t)));
 // Whoever bears the name comes before those whose notes mention it, ancestors first when it is a tie.
 const rows=[...all.map(([p,s])=>[s,()=>member(p,'Sosa '+sosaNumbers(p.id),p.id===byNumber?+q:undefined)]),...persons.map(([p,s])=>[s,()=>relativeMember(p.id)])].sort((x,y)=>y[0]-x[0]);
 $('#results').innerHTML=`<div class="hint mt">${q?[[all,'fiche'],[persons,'proche'],[proches,'foyer'],[passages,'passage']].map(([l,w])=>l.length+' '+w+(l.length>1?'s':'')).join(' · '):'La fratrie, les parents et les grands-parents'}</div>${proches.map(([f,i])=>`<button class="member" data-family="${i}">${ic('people')}${[f[0]+(f[1]?' et '+f[1]:''),f[3].map(x=>x[0]).join(', ')].filter(Boolean).join(' · ')}</button>`).join('')}${rows.map(([,row])=>row()).join('')}${passages.join('')}${q&&!persons.length&&!all.length&&!proches.length&&!passages.length?'<p class="mt">Essayez un nom plus court ou une autre orthographe.</p>':''}`;
}

