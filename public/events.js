const homepageTitle=document.documentElement.dataset.home||document.title, siteUrl=new URL('/',$('link[rel=canonical]').href).href;
let extra='';
const titles=['La famille de Gérard et Chantal Pieper','Les familles','L’atlas familial','Au fil du temps','L’album de famille','Le carnet de recherche',heritageTitle,rescueTitle];
const pageTitle=()=>tab?titles[tab]+' · Racines':homepageTitle;
function go(n){
 tab=n;A.close();if(n){expand(false);$('.film video[controls]')?.pause()}
 $$('#nav button').forEach((el,i)=>{const on=i===(n>5?4:n);el.classList.toggle('active',on);el.setAttribute('aria-current',on?'page':'false')});
 $('#tree').hidden=$('#extra').hidden=!!n;$('#page').hidden=!n;
 const reading=n>5;
 $('#sky').hidden=reading;
 document.body.classList.toggle('reading-heritage',reading);
 if(!reading)$('#sky').style.setProperty('--art','url("'+(n||!$('#sky').matches('.descent')?banners[n]:lite.mine)+'")');
 $('#title').textContent=titles[n];document.title=pageTitle();
 $('#sub').innerHTML=[`<span>L’arbre de</span>${kinOrder.map(i=>`<button data-family="${i}">${family[i][0]}</button>`).join('')}`,familyTab===2?thousands(kinList.length)+' proches à découvrir':familyTab?'Récits de famille et pistes de recherche':'Nicolas, Elisabeth, Emilie, Magali et leurs familles',Object.keys(towns).length+' lieux dans l’histoire familiale','L’ascendance et les proches, des dates les plus récentes aux plus anciennes','Récits, métiers et photographies',thousands(Object.keys(S).length)+' références et '+openRequests.length+' modèles de demandes'][n]||'';
 // The publication may have written this story in the page already: it stays, and so does the reader's place.
 const written=$('#page').dataset.written===pageKey();
 delete $('#page').dataset.written;
 if(!written)$('#page').innerHTML=n?[null,familyPage,atlas,chrono,albumPage,archives,heritagePage,rescuePage][n]():'';
 if(n===0){renderTree();if(!extra){extra=`<div class="stats"><button data-act="search"><b>${thousands(people.length)}</b> fiches</button><button data-kin="2"><b>${thousands(kinList.length)}</b> proches</button><button data-act="about"><b>18</b> générations</button><button data-nav="2"><b>${Object.keys(towns).length}</b> lieux</button><button data-act="dossiers"><b>${Object.keys(dossiers).length}</b> dossiers</button><a href="${siteUrl}noms"><b>${new Set(people.map(p=>p.surname).filter(Boolean)).size}</b> noms</a></div><div class="today">${newsBlock()}${comingBlock()}</div><figure class="film"><button class="tile feature" data-act="film"><picture><source media="${tall}" srcset="${lite['film-portrait']}">${img('film','','loading="lazy"')}</picture><span class="cap"><b>Le film de la famille</b><span>Une goutte de pluie tombe sur Merlebach et descend jusqu’en 1410. Deux minutes cinquante, en trois dimensions.</span><span class="btn">${ic('play')}Regarder</span></span></button></figure><div class="trailers">
 <button class="tile" data-act="story">${img('metier-13','','loading="lazy"')}<span class="cap"><b>${rescueTitle}</b><small>Lucien Leydinger · Avril 1962 · À écouter</small></span></button>
 <button class="tile" data-album="1">${img('metier-2','','loading="lazy"')}<span class="cap"><b>Les métiers</b><small>${jobs.length} fiches, du verrier à l’ingénieur</small></span></button>
 <button class="tile" data-album="2">${img('W07-05','','loading="lazy"')}<span class="cap"><b>Les photographies</b><small>${gallery.length} photos et documents</small></span></button></div>
 <section class="poster"><a href="${clip}Racines-affiche-70x100.pdf" target="_blank" rel="noopener" aria-label="Voir l’affiche en grand">${img('affiche','','loading="lazy"')}</a><div><h2>L’arbre à encadrer</h2><p>Une affiche de 70 × 100 cm. Le chêne est au-dessus de Merlebach, et ses racines portent les 1 409 ancêtres connus le 27 décembre 2026, chacun à la profondeur de son année de naissance. Plus on descend, plus on remonte le temps.</p><a class="btn" href="${clip}Racines-affiche-70x100.pdf" download>${ic('save')}Télécharger l’affiche</a><p class="sm">PDF prêt pour l’imprimeur, 11 Mo. En italique, les liens qui restent à confirmer.</p></div></section>
 <section class="poster recall"><button data-archive="3" aria-label="Voir les questions">${img('5-0','Une classe de l’école Sainte-Barbe, 52 élèves devant une porte vitrée','loading="lazy"')}</button><div><h2>Qui se souvient ?</h2><p>La famille a repéré Yvette et Micheline sur la photo de classe. En quelle année a-t-elle été prise ? ${askWords[asks.length].replace(/^./,c=>c.toUpperCase())} questions attendent la mémoire de la famille. Deux d’entre elles concernent ${thousands(asksWeight())} fiches de l’arbre.</p><button class="btn" data-archive="3">Voir les questions ${ic('next')}</button></div></section>
 <p class="sm mt">Les 18 générations comptent les pistes. Les rattachements d’Émile Leydinger, de Rose Walter, de Liliane Crouvoisier et de Mayeten Breinings restent à vérifier. <button data-archive="2" class="under">Voir les incertitudes</button></p>`;$('#extra').insertAdjacentHTML('afterbegin',extra);filmPreview()}}
 watchLists();
 if(n===2)mapInit();
 if(!reading)skyPage(n);if(!written)window.scrollTo(0,0);address(pageKey());
 heritageStart();rescueStart();
}
const clip='assets/film/', tall='(max-width:570px)';
// What the film shows: the second to jump to, a title, then the way to the records behind it.
const filmParts=[
 [0,'Le clocher de Merlebach','L’église et la ville, d’après le relevé laser de l’IGN'],
 [17,'Le toit',[2,5,4,8]],
 [31,'Le magasin','<button class="under" data-id="4">Willy, 11, rue de Forbach</button>'],
 [54,'La mine, avril 1962','<button class="under" data-act="story">Le sauvetage de Lucien Leydinger</button>'],
 [74,'Le fil',[76,94,194,60]],
 [87,'Le pays',()=>`<button class="under" data-nav="2">Les ${Object.keys(towns).length} lieux sur la carte</button>`],
 [104,'Le verre, 1622',[12544]],
 [114,'La source, vers 1410',[135344]],
 [127,'Les ancêtres','<button class="under" data-act="tree">L’arbre complet</button>'],
 [144,'L’aube','<button class="under" data-id="1">Nicolas, Elisabeth, Emilie et Magali</button>']];
const clock=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
const filmPeople=ids=>ids.map(id=>`<button class="under" data-id="${id}">${short(P[id])}</button>`).join('');
// The film loads only when someone asks for it. It comes in short pieces, in the size the connection can carry; a browser that cannot read pieces gets one file.
function film(at){
 if(tab)go(0);
 const box=$('.film');let v=box.querySelector('video[controls]');
 // On a phone it opens full screen: held sideways, the wide picture fills it.
 const phone=matchMedia('(pointer:coarse) and (max-width:950px)').matches;
 if(!v){
  v=document.createElement('video');
  v.controls=true;v.playsInline=!phone;v.poster=lite.film;v.ariaLabel='Le film de la famille : une goutte de pluie descend du clocher de Merlebach jusqu’en 1410';
  v.innerHTML=`<source src="${clip}film.m3u8" type="application/vnd.apple.mpegurl"><source src="${clip}film.mp4" type="video/mp4"><track kind="captions" srclang="fr" label="Français" src="${clip}film.vtt">`;
  box.replaceChildren(v);
  box.insertAdjacentHTML('beforeend',`<figcaption><ol>${filmParts.map(([s,name,more])=>`<li><button data-seek="${s}"><span>${clock(s)}</span> ${name}</button><div>${Array.isArray(more)?filmPeople(more):typeof more==='function'?more():more}</div></li>`).join('')}</ol><button class="pill" data-act="send-film">${ic('external')}<span>Partager le film</span></button><p>Décors reconstitués. Ville et relief : IGN. Photographie : fonds familial. Instruments : VSCO 2 Community Edition. Film achevé le 27 décembre 2026, avec les 1 409 ancêtres retrouvés ce jour-là.</p></figcaption>`);
 }
 if(at!==undefined)v.currentTime=at;
 v.scrollIntoView({block:'center'});v.focus({preventScroll:true});v.play().catch(()=>{});
 if(phone)v.requestFullscreen?.().then(()=>screen.orientation?.lock?.('landscape')).catch(()=>{});
}
// The poster comes alive on screen: a short silent loop, never with reduced motion or a data saver.
function filmPreview(){
 const tile=$('.film .tile');
 if(!tile||matchMedia('(prefers-reduced-motion:reduce)').matches||navigator.connection?.saveData)return;
 let v;
 new IntersectionObserver(([seen])=>{
  if(!v&&seen.isIntersecting){
   v=document.createElement('video');
   v.muted=v.loop=v.playsInline=true;v.tabIndex=-1;v.ariaHidden='true';v.src=clip+(matchMedia(tall).matches?'apercu-portrait.mp4':'apercu.mp4');
   v.onplaying=()=>v.classList.add('on');
   tile.querySelector('picture').after(v);
  }
  if(v)seen.isIntersecting?v.play().catch(()=>{}):v.pause();
 },{rootMargin:'120px'}).observe(tile);
}
function toTree(smooth){$('#tree').scrollIntoView({behavior:smooth?'smooth':'auto',block:'start'})}
function expand(on){const back=!on&&document.body.classList.contains('expanded');document.body.classList.toggle('expanded',on);if(back)toTree();$('#expand').innerHTML=ic(on?'x':'expand');$('#expand').ariaLabel=on?'Réduire la vue':'Plein écran';$('#expand').title=$('#expand').ariaLabel}
// The person at the centre leads to their card, which leaves the full screen on a phone.
function toCard(){if(stacked())expand(false);$('#profile').scrollIntoView({block:stacked()?'start':'nearest',behavior:'smooth'})}
function home(){remember();activeSosa=root=selected=1;mode=0;fit(false);go(0)}
// Opens the fan on another ancestor, for the links kept in the dossiers.
function branchTree(id=5){
 remember();pistes=true;halves.roots=true;activeSosa=root=selected=id;mode=0;depth=small()&&[6,13,26,27].includes(id)?4:({5:7,6:7,13:8,26:7,27:7,21:6,23:7,44:6,47:6,92:7,187:6,86:6,1383:7,168:6,192:5,354:7})[id]||6;fit(false);go(0);
 $('#workspace').scrollIntoView({block:'start'});
}
function gap(id,sex){
 if(!pistes&&parentReviews.has(id)){
  const info=parentReviews.get(id);
  return modal('Hypothèse masquée',`<p>${e(info.why)}</p><button class="btn mt" data-branch="${id}">Voir la branche avec les hypothèses</button>`);
 }
 let i=({12:12,13:12,34:4,35:4,64:9,65:9})[id];modal(missingOne[sex]+' à identifier',`<p>La filiation de ${e(nameOf(P[id]))} reste à établir. ${id===12||id===13?'Lire le mariage n° 50 du 22 août 1928 à Freyming et la naissance de Lucien, n° 116 de 1936 à Merlebach.':'Chercher en priorité une naissance ou un mariage citant les deux parents.'}</p>${member(P[id])}${id===13?dossierLink('parentsrose'):id===12?dossierLink('originesleydinger'):''}<button class="btn mt" ${i!==undefined?'data-letter="'+i+'"':'data-nav="5"'}>Voir les démarches</button>`)}
// On a phone the share sheet opens. Elsewhere the link is copied, or shown when the browser refuses.
function sendLink(key,say){
 const url=siteUrl+linkTo(key),copy=()=>navigator.clipboard?.writeText?navigator.clipboard.writeText(url).then(()=>say('Lien copié'),()=>say(url)):say(url);
 if(navigator.share&&matchMedia('(pointer:coarse)').matches)navigator.share({title:document.title,url}).catch(err=>{if(err.name!=='AbortError')copy()});
 else copy();
}
document.addEventListener('click',ev=>{
 const a=ev.target.closest?.('[data-share]');
 if(!a||ev.metaKey||ev.ctrlKey||ev.shiftKey||ev.altKey)return;
 ev.preventDefault();
 const text=a.firstElementChild,before=a.dataset.label??=text.textContent;
 text.setAttribute('role','status');
 sendLink(a.dataset.share,said=>{text.textContent=said;a.classList.add('said');clearTimeout(a.wait);a.wait=setTimeout(()=>{text.textContent=before;a.classList.remove('said')},said.startsWith('http')?12000:2600)});
});
document.addEventListener('click',ev=>{
 let b=ev.target.closest('button,[data-gap],[data-id],[data-relative],[data-more],[data-town],[data-family]');if(!b)return;
 let d=b.dataset;
 if('home'in d)return home();
 if(b.closest('.heritage')&&(heritageAction(b)||rescueAction(b)))return;
 if('toc' in d)return unfold(b.getAttribute('aria-expanded')!=='true');
 if('index' in d){
   markPassage(b.closest('section').id.slice(8));
   const here=A.querySelector('.lineages [aria-current]');
   unfold(true);
   A.scrollTop=0;
   if(here&&stacked())here.scrollIntoView({block:'center'});
   (here||A.querySelector('.lineages summary')).focus({preventScroll:true});
   return;
 }
 if(d.nav){go(+d.nav);if(!+d.nav)toTree();return}
 if('century' in d){
  century=century===+d.century?0:+d.century;
  refreshTime();
  $('[data-century="'+d.century+'"]').focus({preventScroll:true});
  return;
 }
 if('timeClear' in d){
  readTimeKey('chrono');
  refreshTime();
  $('#time-query').focus({preventScroll:true});
  return;
 }
 if(d.depth)return sky3.dive(+d.depth);
 if(d.jump!==undefined){
   const key=A.dataset.dossier;
   const alias=addressOf(key,d.jump);
   if(alias)address(alias,true);
   return jumpToPassage(d.jump);
 }
 if(d.side!==undefined){
   familySide=d.side;
   $('#page').innerHTML=familyPage();
   $('#page [data-side="'+familySide+'"]').focus({preventScroll:true});
   return;
 }
 if('magnify' in d){
   const pane=A.querySelector('.zoom-print'),large=pane.classList.toggle('magnified');
   const label=large?'Réduire la photographie':'Agrandir la photographie';
   pane.querySelector('button').setAttribute('aria-pressed',String(large));
   if(large)pane.querySelector('img').src=images[gallery[A.dataset.photo][0]];
   pane.querySelector('button').setAttribute('aria-label',label);
   A.querySelector('.print-toggle').innerHTML=ic('search')+' '+label;
   pane.scrollLeft=(pane.scrollWidth-pane.clientWidth)/2;
   pane.scrollTop=(pane.scrollHeight-pane.clientHeight)/2;
   return;
 }
 if(d.evac!==undefined){
   const input=$('#evac-query');
   input.value=d.evac;
   input.dispatchEvent(new Event('input',{bubbles:true}));
   if(b.hasAttribute('data-to-index')){
     input.scrollIntoView({block:'center'});
     input.focus({preventScroll:true});
   }
   return;
 }
 if(d.rest)return growList(b,!ev.detail);
 if('only' in d){only=d.only;results();A.scrollTop=0;return $('#results [data-only="'+only+'"]')?.focus({preventScroll:true})}
 if(d.try){$('#q').value=d.try;results();if(!ev.detail)$('#q').focus();return}
 if(d.place){town=d.place;tx=ty=0;mapScale=1;return go(2)}
 if(d.tale){go(+d.tale);if(+d.part)settleOn($$('#page :is(h2,h3)')[d.part-1]);return}
 if('sources' in d){archive=1;go(5);$('#filter').value=asked;return $('#filter').dispatchEvent(new Event('input',{bubbles:true}))}
 if(d.seek)return film(+d.seek);
 if(b.closest('.film figcaption'))$('.film video')?.pause();
 if(d.dossier)return dossier(d.dossier,d.section);
 if(d.kin!==undefined){familyTab=+d.kin;return go(1)}
 // From the tree and the search, everyone takes the centre. Elsewhere, relatives open their card.
 const person=+(d.id||d.relative);
 if(person&&(d.id||b.closest('#tree,#results,.siblings')))return person===root&&b.matches('.sector')?toCard():pick(person,+d.sosa);
 if(person)return relativePage(person);
 if(d.more)return modal('Les enfants '+ofName(short(kinName(+d.more))),'<div class="siblings">'+childrenOf(+d.more).map(n=>personLink(n)).join('')+'</div>');
 if(d.gap)return gap(+d.gap,+d.sex);
 if(d.branch)return branchTree(+d.branch);
 if(d.center){mode=0;return pick(+d.center)}
 if(d.show)return modal('Chemin de parenté',ancestors(+d.show));
 if(d.source)return sources(+d.source);
 if(d.album){album=+d.album;return go(4)}
 if(d.archive){archive=+d.archive;return go(5)}
 if(d.letter)return letter(+d.letter);
 if(d.ask)return answerAsk(+d.ask,b);
 if(d.photo)return light(+d.photo,d.from?{key:d.from,passage:d.passage}:undefined);
 if(d.photos)return light(gallery.findIndex(t=>t[2]===+d.photos));
 if(d.job)return jobCard(+d.job);
 if(d.family){familyTab=0;go(1);let card=$('#fam'+d.family);card.scrollIntoView({block:'center'});card.classList.add('spot');return}
 if(d.mode){if(mode===+d.mode)return;remember();mode=+d.mode;if(mode){if(!P[selected])selected=familyTrail.get(selected).anchor;root=1;spaceDepth=18;grow3=true}else root=selected;fit(false);renderTree();return address(personKey(selected))}
 if(d.town){town=d.town;drawMap();$('#towns').scrollTop=0;if(!ev.detail)$('#map [aria-pressed=true]').focus({preventScroll:true});return}
 if(d.map){if(+d.map===0){tx=ty=0;mapScale=1}else{let old=mapScale;mapScale=Math.min(8,Math.max(1,mapScale*+d.map));tx*=mapScale/old;ty*=mapScale/old}drawMap();return}
 switch(d.act){
 case 'share-site':
   modal('Partager Racines',$('#share-template').innerHTML,'share');
   $('#share-url').value=siteUrl;
   $('[data-act="send-site"]').hidden=typeof navigator.share!=='function';
   break;
 case 'copy-site':{
   const status=$('#share-status'),field=$('#share-url');
   navigator.clipboard?.writeText ? navigator.clipboard.writeText(siteUrl).then(()=>{
     status.textContent='Lien copié.';
   },selectLink) : selectLink();
   function selectLink(){
     field.focus();field.select();
     status.textContent='Le lien est sélectionné. Choisissez « Copier » dans le menu.';
   }
   break;
 }
 case 'send-site':{
   const status=$('#share-status');
   navigator.share({title:homepageTitle,url:siteUrl}).catch(err=>{
     if(err.name!=='AbortError')status.textContent='Partage indisponible. Vous pouvez copier le lien.';
   });
   break;
 }
 case 'dossiers':familySide='all';familyTab=1;go(1);break;case 'story':go(7);break;case 'film':if(A.open)go(0);film();break;case 'poster':go(0);settleOn($('.poster'));break;case 'tree':toTree();break;case 'descend':sky3?sky3.dive(1986):toTree();break;case 'surface':scrollTo({top:0,behavior:'smooth'});break;
 case 'motion':{const off=!sky3.paused;sky3.pause(off);b.innerHTML=ic(off?'play':'pause');b.setAttribute('aria-pressed',off);b.ariaLabel=b.title=off?'Relancer l’animation':'Arrêter l’animation';break}
 case 'skip':{const goal=$(tab?'#page':'#workspace');goal.tabIndex=-1;goal.focus({preventScroll:true});goal.scrollIntoView({block:'start'});break}
 case 'print':window.print();break;
 case 'send-asks':
 case 'send-film':{const film=d.act==='send-film',url=film?siteUrl+'film':asksUrl,say=x=>b.lastChild.textContent=x;navigator.share?navigator.share({title:film?'Le film de la famille':'Qui se souvient ?',url}).catch(()=>{}):navigator.clipboard?.writeText?navigator.clipboard.writeText(url).then(()=>say('Lien copié'),()=>say(url)):say(url);break}
 case 'copy-link':{const url=siteUrl+'#'+personKey(selected);navigator.clipboard?.writeText?navigator.clipboard.writeText(url).then(()=>{b.textContent='Lien copié'},()=>{b.textContent=url}):b.textContent=url;break}
 case 'path':modal('Chemin de parenté',ancestors(selected));break;case 'about':about();break;case 'search':search();break;case 'help':help();break;case 'close':A.close();break;
 case 'copy':{let input=$('#model');input.focus();input.select();try{b.textContent=document.execCommand('copy')?'Copié':'Copier la sélection'}catch{b.textContent='Copier la sélection'}break}
 case 'back':if(hist.length){[root,selected,mode,depth,pistes,activeSosa]=hist.pop();spaceDepth=18;fit(false);renderTree();address(personKey(selected))}break;
 case 'in':scaleBy(1.34);break; case 'out':scaleBy(1/1.34);break;case 'fit':fit();break;case 'expand':expand(!document.body.classList.contains('expanded'));break
 }
});
window.addEventListener('beforeprint',()=>moreOfStory(true));
document.addEventListener('click',ev=>openSources(ev.target.closest?.('summary')?.parentElement),true);
document.addEventListener('toggle',ev=>{if(ev.target.open)openSources(ev.target)},true);
// The button that does the same thing, once a page has been drawn again.
function twinOf(b){
 const key=[...b.attributes].filter(a=>a.name.startsWith('data-')).map(a=>`[${a.name}="${CSS.escape(a.value)}"]`).join('');
 return key&&[...$$('button'+key)].find(x=>x.offsetParent);
}
// A tab that redraws its page drops the focus. From the keyboard, it goes back to the same button, or to the start of the page.
document.addEventListener('click',ev=>{
 const b=ev.target.closest?.('button');
 if(!b||ev.detail||b.isConnected||document.activeElement!==document.body)return;
 const twin=twinOf(b);
 if(twin)twin.focus({preventScroll:true});else{const page=$(tab?'#page':'#workspace');page.tabIndex=-1;page.focus({preventScroll:true})}
});
let timeDelay;
function refreshTime(){
 clearTimeout(timeDelay);
 if(tab!==3||A.open)return;
 $('#scope').value=scope;
 $('#when').value=century;
 $('#etype').value=kind;
 if($('#time-query').value!==timeQuery)$('#time-query').value=timeQuery;
 $('#time-results').innerHTML=timeResults();
 // A filter edits the current page. Back from a person or story restores it in one step.
 shown=timeKey();
 try{history.replaceState(history.state,'','#'+shown);routed=location.hash}catch{}
}
document.addEventListener('input',ev=>{
 if(['proof-query','proof-side'].includes(ev.target.id)){
   $('#proof-results').innerHTML=reviewResults($('#proof-query').value,+$('#proof-side').value);
   return;
 }

 if(ev.target.id!=='time-query')return;
 timeQuery=ev.target.value;
 clearTimeout(timeDelay);
 timeDelay=setTimeout(refreshTime,150);
});
document.addEventListener('change',ev=>{
 let {id,value,checked}=ev.target;
 if(id==='gens'){remember();if(mode)spaceDepth=+value;else depth=+value;if(mode&&pathFor(selected).length>+value)activeSosa=selected=root;fit(false);renderTree()}
 const half=ev.target.dataset.half;
 if(half){halves[half]=checked;if(!checked)halves[half==='trunk'?'roots':'trunk']=true;fit(false);renderTree();return $(`[data-half="${half}"]`)?.focus({preventScroll:true})}
 if(id==='pistes'){
  remember();pistes=checked;
  if(!allowed(root))root=pathFor(root).slice().reverse().find(allowed)||1;
  if(!allowed(selected))selected=root;
  if(P[selected])activeSosa=sosaFor(selected);
  renderTree();address(personKey(selected));$('#pistes').focus({preventScroll:true});
 }
 if(id==='town'){town=value;tx=ty=0;mapScale=1;drawMap();$('#towns').scrollTop=0}
 if(['when','etype','scope'].includes(id)){
  if(id==='when')century=+value;else if(id==='etype')kind=value;else scope=value;
  refreshTime();
 }
});
document.addEventListener('input',ev=>{if(ev.target.id==='evac-query')$('#evac-results').innerHTML=evacResults(ev.target.value);if(ev.target.id==='kin-query'){$('#kin-results').innerHTML=relativeResults(ev.target.value);watchLists()}if(ev.target.id==='filter'){$('#source-results').innerHTML=sourceResults(ev.target.value);watchLists()}});
document.addEventListener('keydown',ev=>{
 if(ev.target.id==='q'&&ev.key==='Enter'){ev.preventDefault();if(matchMedia('(pointer:coarse)').matches)return ev.target.blur();return $('#results .member')?.click()}
 // The arrows go down the list of answers, and back up to the field.
 if(['ArrowDown','ArrowUp'].includes(ev.key)&&A.open&&$('#q')){
  const stops=[$('#q'),...$$('#results .member')],at=stops.indexOf(document.activeElement);
  if(at>=0){ev.preventDefault();stops[Math.min(stops.length-1,Math.max(0,at+(ev.key==='ArrowDown'?1:-1)))].focus()}
  return;
 }
 if(ev.target.matches('input,textarea,select'))return;
 if(A.open){if(A.classList.contains('photo')&&['ArrowRight','ArrowLeft'].includes(ev.key))light(photoIndex(+A.dataset.photo+(ev.key==='ArrowRight'?1:-1)));return}
 if(ev.key==='/'){ev.preventDefault();search()}
 if(ev.key==='Escape')expand(false);
 if(ev.target.matches('.sector,[data-town]')&&['Enter',' '].includes(ev.key)){ev.preventDefault();ev.target.dispatchEvent(new MouseEvent('click',{bubbles:true}))}
});
A.onclick=ev=>{if(ev.target===A)A.close()};
for(let k of Object.keys(images).filter(k=>k.startsWith('metier-')))document.documentElement.style.setProperty('--'+k,'url("'+(lite[k]||images[k])+'")');
