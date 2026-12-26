const homepageTitle=document.title, siteUrl=$('link[rel=canonical]').href;
let extra='';
const titles=['La famille de Gérard et Chantal Pieper','Les familles','L’atlas familial','Au fil du temps','L’album de famille','Le carnet de recherche',heritageTitle,rescueTitle];
function go(n){
 tab=n;A.close();if(n){expand(false);$('video.film')?.pause()}
 $$('#nav button').forEach((el,i)=>{const on=i===(n>5?4:n);el.classList.toggle('active',on);el.setAttribute('aria-current',on?'page':'false')});
 $('#tree').hidden=$('#extra').hidden=!!n;$('#page').hidden=!n;
 const reading=n>5;
 $('#sky').hidden=reading;
 document.body.classList.toggle('reading-heritage',reading);
 if(!reading)$('#sky').style.setProperty('--art','url("'+banners[n]+'")');
 $('#title').textContent=titles[n];document.title=n?titles[n]+' · Racines':homepageTitle;
 $('#sub').innerHTML=[`<span>L’arbre de</span>${kinOrder.map(i=>`<button data-family="${i}">${family[i][0]}</button>`).join('')}`,familyTab===2?thousands(kinList.length)+' proches à découvrir':familyTab?'Récits de famille et pistes de recherche':'Nicolas, Elisabeth, Emilie, Magali et leurs familles',Object.keys(towns).length+' lieux dans l’histoire familiale','L’ascendance et les proches, des dates les plus récentes aux plus anciennes','Récits, métiers et photographies',thousands(Object.keys(S).length)+' références et '+requests.length+' modèles de demandes'][n]||'';
 $('#page').innerHTML=n?[null,familyPage,atlas,chrono,albumPage,archives,heritagePage,rescuePage][n]():'';
 if(n===0){renderTree();if(!extra){extra=`<div class="stats"><button data-act="search"><b>${thousands(people.length)}</b> fiches</button><button data-kin="2"><b>${thousands(kinList.length)}</b> proches</button><button data-act="about"><b>18</b> générations</button><button data-nav="2"><b>${Object.keys(towns).length}</b> lieux</button><button data-act="dossiers"><b>${Object.keys(dossiers).length}</b> dossiers</button></div>${comingBlock()}<button class="tile feature film" data-act="film">${img('film','','loading="lazy"')}<span class="cap"><b>Le film de la famille</b><span>Une minute et demie, du chêne jusqu’aux plus anciennes racines.</span><span class="btn">${ic('play')}Regarder</span></span></button><div class="trailers">
 <button class="tile" data-act="story">${img('metier-13','','loading="lazy"')}<span class="cap"><b>${rescueTitle}</b><small>Lucien Leydinger · Avril 1962</small></span></button>
 <button class="tile" data-album="1">${img('metier-2','','loading="lazy"')}<span class="cap"><b>Les métiers</b><small>${jobs.length} fiches, du verrier à l’ingénieur</small></span></button>
 <button class="tile" data-album="2">${img('W07-05','','loading="lazy"')}<span class="cap"><b>Les photographies</b><small>${gallery.length} photos et documents</small></span></button></div>
 <p class="sm mt">Les 18 générations comptent les pistes. Les rattachements d’Yvette Breyer, d’Émile Leydinger, de Rose Walter, de Liliane Crouvoisier et de Mayeten Breinings restent à vérifier. <button data-archive="2" class="under">Voir les incertitudes</button></p>`;$('#extra').insertAdjacentHTML('afterbegin',extra)}}
 if(n===2)mapInit();
 skyPage(reading?4:n);window.scrollTo(0,0);address(pageKey());
 heritageStart();rescueStart();
}
// The film loads only when someone asks for it. Safari needs the playlist in short pieces, other browsers read the single file.
function film(){
 if(tab)go(0);
 let box=$('.film');
 if(box.tagName!=='VIDEO'){
  const v=document.createElement('video');
  v.className='film';v.controls=v.playsInline=true;v.poster=lite.film;v.ariaLabel='Le film de la famille, avec de la musique et des textes à l’écran';
  v.innerHTML='<source src="assets/film/racines.m3u8" type="application/vnd.apple.mpegurl"><source src="assets/film/racines.mp4" type="video/mp4">';
  box.replaceWith(v);box=v;
 }
 box.scrollIntoView({block:'center'});box.focus({preventScroll:true});box.play().catch(()=>{});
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
 let i=({5:8,12:12,13:12,34:4,35:4,64:9,65:9})[id];modal(missingOne[sex]+' à identifier',`<p>La filiation de ${e(nameOf(P[id]))} reste à établir. ${id===5?'À Merlebach, comparer la naissance n° 24 de 1928 au mariage n° 80 de 1952, puis au décès n° 379 de Forbach.':id===12||id===13?'Lire le mariage n° 50 du 22 août 1928 à Freyming et la naissance de Lucien, n° 116 de 1936 à Merlebach.':'Chercher en priorité une naissance ou un mariage citant les deux parents.'}</p>${member(P[id])}${id===5?dossierLink('originesbreyer'):id===13?dossierLink('parentsrose'):id===12?dossierLink('originesleydinger'):''}<button class="btn mt" ${i!==undefined?'data-letter="'+i+'"':'data-nav="5"'}>Voir les démarches</button>`)}
document.addEventListener('click',ev=>{
 let b=ev.target.closest('button,[data-gap],[data-id],[data-relative],[data-more],[data-town],[data-family]');if(!b)return;
 let d=b.dataset;
 if('home'in d)return home();
 if(b.closest('.heritage')&&(heritageAction(b)||rescueAction(b)))return;
 if('index' in d){
   markPassage(b.closest('section').id.slice(8));
   const here=A.querySelector('.lineages [aria-current]');
   A.scrollTop=0;
   if(here&&small())here.scrollIntoView({block:'center'});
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
   const link=Object.entries(passagesDirects).find(([,v])=>v[0]===key&&v[1]===+d.jump);
   if(link)address(link[0],true);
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
     status.textContent='Le lien est sélectionné. Choisis « Copier » dans le menu.';
   }
   break;
 }
 case 'send-site':{
   const status=$('#share-status');
   navigator.share({title:homepageTitle,url:siteUrl}).catch(err=>{
     if(err.name!=='AbortError')status.textContent='Partage indisponible. Tu peux copier le lien.';
   });
   break;
 }
 case 'dossiers':familySide='all';familyTab=1;go(1);break;case 'story':go(7);break;case 'film':film();break;case 'tree':toTree();break;case 'descend':sky3?sky3.dive(1986):toTree();break;case 'surface':scrollTo({top:0,behavior:'smooth'});break;
 case 'motion':{const off=!sky3.paused;sky3.pause(off);b.innerHTML=ic(off?'play':'pause');b.setAttribute('aria-pressed',off);b.ariaLabel=b.title=off?'Relancer l’animation':'Arrêter l’animation';break}
 case 'skip':{const goal=$(tab?'#page':'#workspace');goal.tabIndex=-1;goal.focus({preventScroll:true});goal.scrollIntoView({block:'start'});break}
 case 'print':window.print();break;
 case 'copy-link':{const url=siteUrl+'#'+personKey(selected);navigator.clipboard?.writeText?navigator.clipboard.writeText(url).then(()=>{b.textContent='Lien copié'},()=>{b.textContent=url}):b.textContent=url;break}
 case 'path':modal('Chemin de parenté',ancestors(selected));break;case 'about':about();break;case 'search':search();break;case 'help':help();break;case 'close':A.close();break;
 case 'copy':{let input=$('#model');input.focus();input.select();try{b.textContent=document.execCommand('copy')?'Copié':'Copier la sélection'}catch{b.textContent='Copier la sélection'}break}
 case 'back':if(hist.length){[root,selected,mode,depth,pistes,activeSosa]=hist.pop();spaceDepth=18;fit(false);renderTree();address(personKey(selected))}break;
 case 'in':scaleBy(1.34);break; case 'out':scaleBy(1/1.34);break;case 'fit':fit();break;case 'expand':expand(!document.body.classList.contains('expanded'));break
 }
});
// A tab that redraws its page drops the focus. From the keyboard, it goes back to the same button, or to the start of the page.
document.addEventListener('click',ev=>{
 const b=ev.target.closest?.('button');
 if(!b||ev.detail||b.isConnected||document.activeElement!==document.body)return;
 const key=[...b.attributes].filter(a=>a.name.startsWith('data-')).map(a=>`[${a.name}="${CSS.escape(a.value)}"]`).join('');
 const twin=key&&[...$$('button'+key)].find(x=>x.offsetParent);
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
document.addEventListener('input',ev=>{if(ev.target.id==='evac-query')$('#evac-results').innerHTML=evacResults(ev.target.value);if(ev.target.id==='kin-query')$('#kin-results').innerHTML=relativeResults(ev.target.value);if(ev.target.id==='filter')$$('#sources .ref').forEach(r=>r.hidden=!fold(r.textContent).includes(fold(ev.target.value)))});
document.addEventListener('keydown',ev=>{
 if(ev.target.id==='q'&&ev.key==='Enter'){ev.preventDefault();return $('#results button')?.click()}
 if(ev.target.matches('input,textarea,select'))return;
 if(A.open){if(A.classList.contains('photo')&&['ArrowRight','ArrowLeft'].includes(ev.key))light(photoIndex(+A.dataset.photo+(ev.key==='ArrowRight'?1:-1)));return}
 if(ev.key==='/'){ev.preventDefault();search()}
 if(ev.key==='Escape')expand(false);
 if(ev.target.matches('.sector,[data-town]')&&['Enter',' '].includes(ev.key)){ev.preventDefault();ev.target.dispatchEvent(new MouseEvent('click',{bubbles:true}))}
});
A.onclick=ev=>{if(ev.target===A)A.close()};
for(let k of Object.keys(images).filter(k=>k.startsWith('metier-')))document.documentElement.style.setProperty('--'+k,'url("'+(lite[k]||images[k])+'")');
