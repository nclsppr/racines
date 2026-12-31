// Every page, person and window has an address, so the back button and shared links work.
// Calls made during one action are merged into a single history entry.
let shown='',routing=false,queued=null,routed=location.href;
const pageKey=()=>[personKey(selected),['familles','dossiers','proches'][familyTab],'atlas',tab===3?timeKey():'',['album','metiers','photos'][album],['demarches','sources','incertitudes','questions'][archive],'heritage','lucien'][tab]||'';
// What the address bar asks for: the word after the #, or else the page of a story.
function wanted(at=location){
 if(at.hash)return at.hash.slice(1);
 const page=/^\/recits(?:\/([\w-]*))?$/.exec(at.pathname);
 if(!page)return '';
 const name=page[1]||'';
 return Object.keys(pageNames).find(key=>pageNames[key]===name)??name;
}
const urlOf=key=>(hasPages?'/':location.pathname+location.search)+linkTo(key);
const here=()=>location.pathname+location.search+location.hash;
function address(key,dialog=false){
 if(!dialog)shown=key;
 if(routing)return;
 if(!queued)queueMicrotask(commitAddress);
 queued={key:key??(queued?.dialog?queued.key:null),dialog};
}
function commitAddress(){
 const {key,dialog}=queued,state=history.state,story=dialog&&A.dataset.dossier||'';queued=null;
 const url=key===null?here():urlOf(key);
 if(!dialog&&!state?.dialog&&url===here())return;
 // A window replaces the one it opens from, except a story: the way back leads to the passage being read.
 // A page replaces a window that has no address of its own.
 const swap=state?.dialog&&(dialog?!state.story||state.story===story:!state.own);
 const depth=dialog?(state?.dialog?(state.depth||1)-(swap?1:0):0)+1:0;
 try{history[swap?'replaceState':'pushState']({dialog,own:dialog&&key!==null,story,depth},'',url)}catch{}
 routed=location.href;
}
// Where the reader is in a story: the passage under the title, and how far it has moved up.
const storyLine=()=>A.getBoundingClientRect().top+A.querySelector('.mhead').offsetHeight+1;
function readingPlace(){
 const line=storyLine(),at=$$('.passage').findLast(s=>s.getBoundingClientRect().top<=line);
 return at?{id:at.id,offset:Math.round(at.getBoundingClientRect().top-line)}:{top:Math.round(A.scrollTop)};
}
function resumeReading({id,offset,top}){
 if(!id){A.scrollTop=top;return}
 if(!$('#'+id))moreOfStory(true);
 const at=$('#'+id);
 if(at)A.scrollTop+=at.getBoundingClientRect().top-storyLine()-offset;
}
// The place is kept with the address: it survives a photograph, a person, and a tab the phone has put to sleep.
function keepPlace(){
 clearTimeout(keepPlace.soon);
 if(!A.open||!A.dataset.dossier||queued||storyOf(wanted())!==A.dataset.dossier)return;
 try{history.replaceState({...history.state,place:readingPlace()},'')}catch{}
}
A.addEventListener('click',keepPlace,true);
A.addEventListener('scroll',()=>{clearTimeout(keepPlace.soon);keepPlace.soon=setTimeout(keepPlace,400)},{passive:true});
// The search keeps its words in the address when someone opens an answer: the way back leads to the list, at the same place.
const readSearch=key=>{try{return decodeURIComponent(key.slice(9))}catch{return ''}};
A.addEventListener('click',ev=>{
 const row=ev.target.closest?.('#results .member'),state=history.state;
 if(!row||!asked)return;
 try{history.replaceState({...state,own:true,story:state?.dialog?'chercher':'',place:{top:Math.round(A.scrollTop),row:$$('#results .member').indexOf(row)}},'',urlOf('chercher='+encodeURIComponent(asked)));routed=location.href}catch{}
},true);
A.addEventListener('close',()=>{
 if(A.open||queued)return;
 document.title=pageTitle();
 // Closing a story closes the windows under it. Closing a photograph or a person goes back to the story it came from.
 const {dialog,story,depth}=history.state||{};
 if(dialog)history.go(story?-(depth||1):-1);
 else if(wanted()!==shown){try{history.replaceState(null,'',urlOf(shown))}catch{}routed=location.href}
});
// A chapter stays in place while the pictures above it arrive, until the reader moves.
function settleOn(target){
 let moved=false;const stop=()=>moved=true,kinds=['wheel','touchmove','keydown'];
 for(const kind of kinds)addEventListener(kind,stop,{passive:true,once:true});
 target.tabIndex=-1;target.focus({preventScroll:true});
 // Images from a previous chapter may finish decoding after the next link opens.
 const align=()=>{if(!moved&&target.isConnected&&shown===target.id)target.scrollIntoView({block:'start'})};
 align();
 Promise.all([document.fonts.ready,...Array.from(document.querySelectorAll('#page img'),image=>{
  if(!(image.compareDocumentPosition(target)&Node.DOCUMENT_POSITION_FOLLOWING))return;
  image.loading='eager';
  return image.decode().catch(()=>{});
 })]).then(()=>{align();for(const kind of kinds)removeEventListener(kind,stop)});
}
// Direct links open the right page, offline too. Some words are typed by hand.
const byHand={arbre:'',accueil:'',carte:'atlas',chronologie:'chrono',archives:'demarches',histoires:'album',recits:'dossiers',willy:'heritage'};
function openReference(){
 const typed=wanted(),key=byHand[typed]??typed;
 if(!key){activeSosa=root=selected=1;mode=0;return go(0)}
 if(key.startsWith('chercher='))return search(readSearch(key));
 if(key==='heritage')return go(6);
 if(key==='lucien')return go(7);
 if(['heritage-hiver','heritage-rombas','heritage-togus','heritage-barriere','heritage-merker','heritage-victoire','heritage-donnelay','heritage-westernland','heritage-maykemper','heritage-gobelets','heritage-coldharbor','heritage-relais','heritage-prince','heritage-cravates','heritage-janet','heritage-tramway','heritage-roue','heritage-maria','heritage-celina','heritage-mercy','heritage-wussler','heritage-meres','heritage-sagefemme','heritage-aboutbour','heritage-deuxmardis','heritage-catherine','heritage-avre','heritage-paula','heritage-mesnil','heritage-hatice','heritage-dries','heritage-dentelle','heritage-elise','heritage-frances','heritage-suzanne','heritage-mairie','heritage-leintrey','heritage-panoyaux','heritage-dentellemoncourt','heritage-toul','heritage-lampes','heritage-weyer','heritage-bouquenom','heritage-bouquenom','heritage-breyer1947','heritage-eugenie','heritage-fontaine','heritage-elisabeth','heritage-beauraing','heritage-neumann','heritage-adele','heritage-cecile','heritage-provins','heritage-hector1918','heritage-serafine','heritage-mayenne','heritage-noel','heritage-bisping','heritage-hebams','heritage-marcus','heritage-valentin','heritage-rosa','heritage-coffre','heritage-soeurs','heritage-bernard','heritage-bremen','heritage-comptoir','heritage-lea','heritage-freres','heritage-jacob','heritage-gueblanche','heritage-august','heritage-lucien','heritage-trevisse'].includes(key)){
   if(tab!==6)go(6);
   A.close();
   address(key);
   return settleOn(document.getElementById(key));
 }
 if(key==='atlas')return go(2);
 if(key==='film'){go(0);return film()}
 const person=/^personne-(\d+)$/.exec(key);if(person&&personBySosa.has(person[1]))return pick(personBySosa.get(person[1]),+person[1]);
 const someone=/^arbre-(\d+)$/.exec(key);if(someone&&Object.hasOwn(relatives,someone[1]))return pick(+someone[1]);
 if(key==='familles'){familyTab=0;return go(1)}
 if(key==='album'){album=0;return go(4)}
 if(key==='incertitudes'||key==='questions'){archive=key==='questions'?3:2;return go(5)}
 if(key.startsWith('chrono')&&readTimeKey(key))return go(3);
 if(key==='proches'||(/^proche-\d+$/.test(key)&&Object.hasOwn(relatives,key.slice(7)))){
   familyTab=2;go(1);
   if(key!=='proches')relativePage(+key.slice(7));
   return;
 }
 if(key==='arbreyvette')return branchTree();
 if(key==='arbresarre')return branchTree(21);
 if(key==='arbreverriers')return branchTree(1383);
 if(key==='arbreforster')return branchTree(86);
 if(key==='arbretrunzler')return branchTree(168);
 if(key==='arbrefalck')return branchTree(192);
 if(key==='arbrereeb')return branchTree(47);
 if(key==='arbrepfeiffer')return branchTree(92);
 if(key==='arbregosse')return branchTree(187);
 if(key==='arbrekling')return branchTree(23);
 if(key==='arbrekupper')return branchTree(44);
 if(key==='arbremeyer')return branchTree(354);
 if(key==='arbremohr')return branchTree(25);
 if(key==='arbreagnes')return branchTree(711);
 if(key==='arbrewecker')return branchTree(357);
 if(key==='arbrewachs')return branchTree(90);
 if(key==='arbreschmitt')return branchTree(49);
 if(key==='arbrelucien')return branchTree(6);
 if(key==='arbrerose')return branchTree(13);
 if(key==='arbrebonhomme')return branchTree(183);
 if(Object.hasOwn(passagesDirects,key)){
   const [file,i]=passagesDirects[key];
   familyTab=1;familySide='all';go(1);return dossier(file,i);
 }
 const leaf=/^livret-([1-6])$/.exec(key);
 if(leaf){
   const passage=Number(leaf[1])-1;
   familyTab=1;familySide='all';go(1);return dossier('livret',passage);
 }
 if(key==='magasin'||key==='mariage'){album=2;go(4);light(key==='magasin'?11:10);return}
 if(key==='metiers'||key==='photos'){album=key==='metiers'?1:2;go(4);return}
 if(key==='sources'||key==='demarches'){archive=key==='sources'?1:0;go(5);return}
 if(key==='dossiers'||Object.hasOwn(dossiers,key)){
   familyTab=1; familySide='all';
   go(1);
   if(key!=='dossiers')dossier(key);
 }
}
function followLink(){
 const key=wanted();
 // A link sent before the stories had pages takes its new address.
 if(hasPages&&isStory(storyOf(key))&&urlOf(key)!==here())history.replaceState(history.state,'',urlOf(key));
 routed=location.href;
 if(key===shown){A.close();return}
 routing=true;try{openReference()}finally{routing=false}
 const place=history.state?.place;
 if(place&&A.dataset.dossier===storyOf(key))resumeReading(place);
 if(place&&key.startsWith('chercher=')){A.scrollTop=place.top;$$('#results .member')[place.row]?.focus({preventScroll:true})}
}
window.addEventListener('popstate',followLink);
// Links inside the page: some browsers only announce the new hash.
window.addEventListener('hashchange',()=>{if(routed!==location.href)followLink()});
// A link from one page of the site to another opens in place, without loading everything again.
if(hasPages)document.addEventListener('click',ev=>{
 const a=ev.target.closest?.('a[href]');
 if(!a||ev.defaultPrevented||ev.metaKey||ev.ctrlKey||ev.shiftKey||ev.altKey||a.target||a.hasAttribute('download')||a.origin!==location.origin||!/^\/(recits(\/.*)?)?$/.test(a.pathname))return;
 ev.preventDefault();
 const url=urlOf(wanted(a));
 if(url!==here())history.pushState(null,'',url);
 followLink();
});
// A direct link opens its page straight away. The tree, its 3D scene and the home are built only for those who go there.
const first=wanted();
// The publication wrote the text of this story in the page. Its links and records arrive without moving the reader:
// back to the kept place after a reload, unless the page has been scrolled meanwhile.
const reading=A.open&&(!window.moved&&history.state?.place||A.scrollTop>0&&readingPlace());
if(!first||/^(personne-|arbre|film$|chercher=)/.test(first)){routing=true;go(0);routing=false}
if(first)followLink();
if(!$('#nav .active')){routing=true;go(0);routing=false}
if(reading&&A.dataset.dossier){
 resumeReading(reading);
 // The titles grow a little when their font arrives.
 if(document.fonts.status!=='loaded')document.fonts.ready.then(()=>{if(!window.moved&&A.dataset.dossier===storyOf(first))resumeReading(reading)});
}
document.documentElement.classList.remove('opening');
removeEventListener('click',window.tap,true);
window.tapped?.classList.remove('asked');
if(window.tapped)(window.tapped.isConnected?window.tapped:twinOf(window.tapped))?.click();
// Everything has arrived: the next lost file gets its own second chance.
if(!window.again)try{sessionStorage.removeItem('retry')}catch{}
