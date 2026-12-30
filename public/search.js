// The search gives three kinds of answers: people, things to see (pages, places, trades, photographs) and passages of the stories.
// Each answer has a mark, from 1 for a mention to 4 for the very name typed, and the kind with the best mark comes first.
// Under each answer, the sentence that holds the words.
let asked='', only='';
const examples=['Merlebach','verrier','moulin','jumeaux','1789','film'];

// The pages of the site: a picture, a title, a line, the words people type to find them, and the way in.
const doors=()=>[
 ['film','Le film de la famille','Deux minutes cinquante, en trois dimensions','film films vidéo vidéos cinéma animation 3d','data-act="film"'],
 ['affiche','L’arbre à encadrer','Une affiche de 70 × 100 cm','affiche affiches poster imprimer impression imprimeur encadrer cadre pdf','data-act="poster"'],
 ['metier-13',rescueTitle,'Le sauvetage de Lucien Leydinger · À écouter','sauvetage sauveteurs mine mines mineur mineurs puits Reumaux Merlebach 1962 éboulement accident écouter audio voix Lucien Leydinger René Pfeiffer','data-nav="7"'],
 ['W07-01',heritageTitle,'Le magasin, la médaille et les histoires qui l’entourent','exposition diplôme médailles bronze','data-nav="6"'],
 ['metier-2','Les métiers',jobs.length+' fiches, du verrier à l’ingénieur','métier profession professions travail emploi','data-album="1"'],
 ['W07-05','Les photographies',gallery.length+' photos et documents','photo photos photographie portrait portraits image images album','data-album="2"'],
 ['atlas','L’atlas familial',Object.keys(towns).length+' lieux','atlas carte cartes plan lieu lieux commune communes ville villes village villages','data-nav="2"'],
 ['clock','Au fil du temps','Les naissances, les mariages et les décès, par siècle','chronologie frise date dates année années siècle siècles calendrier','data-nav="3"'],
 ['book','Les histoires de famille',Object.keys(dossiers).length+' dossiers','récit récits histoire dossier dossiers','data-act="dossiers"'],
 ['people','Les noms de famille',new Set(people.map(p=>p.surname).filter(Boolean)).size+' noms, de A à Z','nom patronyme patronymes','href="'+siteUrl+'noms"'],
 ['help','Qui se souvient ?','Les questions posées à la famille','question questions souvenir souvenirs témoignage témoignages mémoire aider','data-archive="3"'],
 ['file','Les demandes aux archives',openRequests.length+' lettres prêtes à envoyer','demande démarche démarches lettre lettres courrier courriers acte actes mairie','data-archive="0"'],
 ['file','Les sources',thousands(Object.keys(S).length)+' références','source référence références preuve preuves bibliographie','data-archive="1"'],
 ['branch','Les filiations à vérifier','Les liens qui attendent une preuve','incertitude incertitudes doute doutes hypothèse','data-archive="2"'],
 ['fan','Lire l’arbre','Les anneaux, les numéros Sosa et les autres vues','aide mode emploi comment éventail','data-act="help"'],
 ['file','Méthode et crédits','Lire les sources, et l’origine des images','à propos auteur contact licence droits mentions','data-act="about"'],
 ['share','Partager Racines','L’adresse du site','partage envoyer lien','data-act="share-site"']
];
const thing=(pic,title,detail,go,cite='')=>{
 const tag=go.startsWith('href')?'a':'button',shown=lite[pic]||images[pic];
 return `<${tag} class="member" ${go}><span class="avatar thing">${shown?img(pic,'','loading="lazy"'):ic(pic)}</span><span><b>${e(title)}</b><small>${e(detail)}</small>${cite}</span>${ic('next')}</${tag}>`;
};
// Two stories are pages of their own. Their paragraphs are read here heading by heading, so that an answer leads to the right chapter.
const plain=html=>html.replace(/<(svg|button)\b[\s\S]*?<\/\1>/g,' ').replace(/<[^>]*>/g,'').replace(/&#39;/g,'’').replace(/&\w+;/g,' ').replace(/\s+/g,' ').trim();
let tales;
const chapters=()=>tales??=[[7,rescueTitle,'metier-13',rescuePage],[6,heritageTitle,'W07-01',heritagePage]].flatMap(([page,title,pic,html])=>html().split(/(?=<h[23]\b)/).map((part,i)=>{
 const name=i?plain(/^<h[23][^>]*>([\s\S]*?)<\/h/.exec(part)[1]):title;
 return {page,part:i,pic,name,story:i?title:'',text:[...part.matchAll(/<p\b[^>]*>([\s\S]*?)<\/p>/g)].map(m=>plain(m[1])).join(' ')};
}).filter(c=>c.text));

function thingsWith(terms){
 const rows=[],full=terms.every(t=>t.length>2||t==='3d'),all=text=>terms.every(t=>has(text,t)),whole=text=>terms.every(t=>(text+' ').includes(' '+t+' '));
 const add=(score,...row)=>score&&rows.push([score,()=>thing(...row.map(x=>typeof x==='function'?x():x))]);
 if(full)for(const [pic,title,detail,words,go] of doors()){
  const text=flatOnce('page '+title,()=>title+' '+detail+' '+words);
  if(all(text))add(whole(text)?3.4:2.3,pic,title,detail,go);
 }
 for(const [name,{events,xy}] of Object.entries(towns)){
  const text=flatOnce('lieu '+name,()=>name),exact=text===' '+terms.join(' ');
  if(exact||full&&all(text))add((exact?3.5:whole(text)?3:2)+Math.min(events.length,400)/1000,'atlas',name,(xy?'Sur la carte':'Dans l’atlas')+' · '+events.length+(events.length>1?' événements':' événement'),`data-place="${e(name)}"`);
 }
 jobs.forEach(([title,n,ids,text],i)=>{
  const named=all(flatOnce('métier '+i,()=>title)),told=!named&&full&&all(flatOnce('fiche '+i,()=>title+' '+text));
  add(named?3.3:told?1.2:0,'metier-'+(n<0?13:n),title,'Métier'+(ids.length?' · '+ids.length+(ids.length>1?' personnes citées':' personne citée'):''),`data-job="${i}"`,()=>told?quote(text,terms):'');
 });
 gallery.forEach(([src,title,id,text,info],i)=>{
  const named=all(flatOnce('photo '+i,()=>title)),of=!named&&!info&&all(flatOnce('photo de '+i,()=>title+' '+nameOf(P[id])+' '+short(P[id]))),told=!named&&!of&&full&&all(flatOnce('légende '+i,()=>title+' '+text));
  add(named?2.5:of?2.2:told?1.1:0,src,title,'Album · '+(info?.credit.split(' · ')[0]||(of?short(P[id]):'Fonds familial')),`data-photo="${i}"`,()=>told?quote(text,terms):'');
 });
 return rows.sort((a,b)=>b[0]-a[0]);
}

// A story whose title has the words stands for all its passages, except those that carry the words in their own title.
function passagesWith(terms,keys=Object.keys(dossiers)){
 const rows=[],all=text=>terms.every(t=>has(text,t)),phrase=' '+terms.join(' ');
 const weight=text=>1+(terms.length>1&&text.includes(phrase)?.5:0)+Math.min(terms.reduce((n,t)=>n+text.split(' '+stem(t)).length-1,0),8)/20;
 for(const {page,part,pic,name,story,text} of chapters()){
  const words=flatOnce('chapitre '+page+' '+part,()=>name+' '+text),titled=story&&all(flatOnce('titre '+page+' '+part,()=>name));
  if(titled||all(words))rows.push([titled?2.5:weight(words),()=>thing(pic,name,story||'Récit',`data-tale="${page}" data-part="${part}"`,quote(text,terms))]);
 }
 for(const key of keys){
  const d=dossiers[key];
  const whole=all(flatOnce('dossier '+key,()=>d.title+' '+d.subtitle));
  const row=(title,detail,go='',cite='')=>()=>thing(covers[key],title,detail,`data-dossier="${key}"${go}`,cite&&cite());
  if(whole)rows.push([all(flatOnce('nom '+key,()=>d.title))?3.2:2.9,row(d.title,d.subtitle)]);
  d.sections.forEach(([label,body],i)=>{
   const named=all(flatOnce('titre '+key+i,()=>label));
   if(whole&&!named)return;
   const text=named||flatOnce('passage '+key+i,()=>label+' '+body);
   if(!named&&!all(text))return;
   rows.push([named?2.4:weight(text),row(label,d.title,` data-section="${i}"`,()=>key==='livret'?'':quote(body,terms))]);
  });
 }
 return rows.sort((a,b)=>b[0]-a[0]);
}

// The stretch of a text that gathers the most of the words typed, from the start of its sentence when it is near.
function quote(text,terms){
 const starts=terms.map(stem),found=[...text.matchAll(/[\p{L}\p{M}\p{N}]+/gu)].map(m=>[m.index,m[0],starts.findIndex(t=>fold(m[0]).startsWith(t))]).filter(w=>w[2]>=0);
 if(!found.length)return '';
 const around=at=>new Set(found.filter(w=>w[0]>=at&&w[0]<at+90).map(w=>w[2])).size;
 const [at]=found.reduce((a,b)=>around(b[0])>around(a[0])?b:a),ends=[...text.slice(0,at).matchAll(/[\p{Ll}\d»)][.?!] (?=[\p{Lu}\d«])/gu)],sentence=ends.length?ends.at(-1).index+3:0;
 let from=at-sentence<70?sentence:text.indexOf(' ',at-40)+1,to=from+150;
 to=to<text.length?text.lastIndexOf(' ',to):text.length;
 let cited='',i=from;
 for(const [k,w] of found)if(k>=from&&k+w.length<=to){cited+=e(text.slice(i,k))+`<mark>${e(w)}</mark>`;i=k+w.length}
 return `<span class="cite">${from===sentence?'':'… '}${cited}${e(text.slice(i,to))}${to<text.length?'\u00a0…':''}</span>`;
}
const withCite=(row,cite)=>{const end=row.lastIndexOf('</span>');return row.slice(0,end)+cite+row.slice(end)};
// Why someone is in the list, when their name does not say it: a trade, a place, a date or a line of their record.
// For the living, only a trade, a year and a place.
function reason(p,terms){
 const missing=terms.filter(t=>!named(p,t));
 if(!missing.length||p.id===1)return '';
 const alive=living(p),day=d=>alive?yr(d):d;
 const lines=[p.occupation,...[['Naissance',p.born,p.bp],['Baptême',p.baptism,p.baptismPlace],['Décès',p.died,p.dp],['Inhumation',p.burial,p.burialPlace]].map(([what,d,place])=>d||place?[what,d&&day(d),place].filter(Boolean).join(' · '):''),!alive&&p.note].filter(Boolean);
 const count=line=>missing.filter(t=>has(flat(line),t)).length;
 return lines.length?quote(lines.reduce((a,b)=>count(b)>count(a)?b:a),missing):'';
}
const living=p=>!p.died&&!p.burial&&+yr(p.born)>1915;

function search(words){
 modal('Rechercher',`<label class="find">${ic('search')}<input type="search" id="q" autocomplete="off" autocapitalize="off" enterkeyhint="search" aria-label="Rechercher" placeholder="Nom, lieu, métier, année ou n° Sosa"></label><p class="unseen" role="status"></p><div id="results"></div>`,'seek');
 document.title=pageTitle();
 const field=$('#q');field.value=words??asked;field.oninput=results;results();getReady();
 // Coming back to the list does not bring the keyboard over it.
 if(words===undefined){field.focus();field.select()}
}
const recordOf=p=>flatOnce('fiche de '+p.id,()=>[nameOf(p),short(p),p.bp,p.dp,p.born,p.died,p.baptism,p.baptismPlace,p.burial,p.burialPlace,p.occupation,p.note,p.id===1?FOUR+' ingénieur informatique manager':''].join(' '));
// Everything is read once, a little at a time while the first word is typed, so that the keyboard never waits.
let ready;
function getReady(){
 if(ready)return;
 ready=[()=>sourcesWith(''),()=>thingsWith(['racines']),...kinList.map(p=>()=>relativeText(p)),...people.map(p=>()=>recordOf(p)),...Object.keys(dossiers).map(key=>()=>passagesWith(['racines'],[key]))];
 const some=()=>{const until=performance.now()+8;while(ready.length&&performance.now()<until)ready.pop()();if(ready.length)setTimeout(some,4)};
 setTimeout(some,120);
}
function results(){
 asked=$('#q').value.trim();
 const q=fold(asked).replace(/^(?:sosa|n°|numero)\s*(?=\d+$)/,''),out=$('#results'),said=A.querySelector('[role=status]');
 if(!q){
  only='';said.textContent='';
  out.innerHTML=`<div class="row tries"><span class="hint">Par exemple</span>${examples.map(x=>`<button class="under" data-try="${x}">${x}</button>`).join('')}</div><div class="hint mt">La fratrie, les parents et les grands-parents</div>${[1,2,3,4,5,6,7].map(i=>member(P[i],'Sosa '+sosaNumbers(i))).join('')}`;
  return;
 }
 const terms=termsOf(q),byNumber=personBySosa.get(q),near=p=>fold(short(p))===q?.2:fold(nameOf(p)).includes(q)?.1:0;
 const lineage=byScore(people,p=>{
  if(p.id===byNumber)return 99;
  const s=matchScore(p,terms,()=>recordOf(p));
  return s&&s+near(p);
 }).map(([p,s])=>[s/terms.length,()=>withCite(member(p,'Sosa '+sosaNumbers(p.id),p.id===byNumber?+q:undefined),s<99?reason(p,terms):'')]);
 const kin=relativeMatches(terms).map(([p,s])=>[(s+near(p))/terms.length,()=>withCite(relativeMember(p.id),reason(p,terms))]);
 const homes=family.flatMap((f,i)=>terms.every(t=>has(flatOnce('foyer '+i,()=>f.flat(Infinity).join(' ')),t))?[[3.5,()=>`<button class="member" data-family="${i}"><span class="avatar" style="background:#f3cf86">${ic('birth')}</span><span><b>${e(f[0]+(f[1]?' et '+f[1]:''))}</b><small>${e([f[2],f[3].map(x=>x[0]).join(', ')].filter(Boolean).join(' · '))}</small></span>${ic('next')}</button>`]]:[]);
 // Whoever bears the name comes before those whose notes mention it, ancestors first when it is a tie.
 const best=k=>k[0]==='people'?[1.95,1.95,2.6,3.6][Math.min(3,Math.floor(k[3][0][0]))]:k[3][0][0];
 const kinds=[
  ['people','Personnes','personne',[...homes,...lineage,...kin].sort((a,b)=>b[0]-a[0])],
  ['things','À voir','réponse',thingsWith(terms)],
  ['stories','Récits','passage',passagesWith(terms)]
 ].filter(k=>k[3].length).sort((a,b)=>best(b)-best(a));
 const count=([,,word,rows])=>thousands(rows.length)+' '+word+(rows.length>1?'s':''),cited=sourcesWith(asked).length;
 if(!kinds.some(k=>k[0]===only))only='';
 const chosen=kinds.length===1?kinds[0]:kinds.find(k=>k[0]===only),full=rows=>longList('answers',rows,row=>row[1]());
 said.textContent=kinds.map(count).join(', ')||'Aucune réponse';
 out.innerHTML=(kinds.length>1?`<div class="seg kinds" role="group" aria-label="Choisir les réponses">${[['','Tout'],...kinds].map(([key,label,,rows])=>`<button data-only="${key}" class="${key===only?'active':''}" aria-pressed="${key===only}">${label}${rows?` <small>${thousands(rows.length)}</small>`:''}</button>`).join('')}</div>`:'')
  +(chosen?`<div class="hint mt">${count(chosen)}</div>${full(chosen[3])}`
   :kinds.map((k,i)=>{const [key,label,,rows]=k,few=i?4:6;return `<section><h3>${label}</h3>${rows.slice(0,rows.length===few+1?few+1:few).map(row=>row[1]()).join('')}${rows.length>few+1?`<button class="under more" data-only="${key}">${{people:'Toutes les personnes',things:'Tout ce qu’il y a à voir',stories:'Tous les passages'}[key]} · ${thousands(rows.length)} ${ic('arrow')}</button>`:''}</section>`}).join(''))
  +(!kinds.length?`<p class="mt">Rien ne répond à « ${e(asked)} ». Essayez un nom plus court ou une autre orthographe, ou <a href="${siteUrl}noms">parcourez les noms de famille</a>.</p>`:'')
  +(cited&&!only?`<section><h3>Sources</h3>${thing('file',thousands(cited)+(cited>1?' références contiennent ces mots':' référence contient ces mots'),'Registres, journaux et archives','data-sources')}</section>`:'');
 watchLists();
}
