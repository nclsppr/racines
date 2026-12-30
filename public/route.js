// Every page, person and window has an address, so the back button and shared links work.
// Calls made during one action are merged into a single history entry.
let shown='',routing=false,queued=null,routed=location.hash;
const pageKey=()=>[personKey(selected),['familles','dossiers','proches'][familyTab],'atlas',tab===3?timeKey():'',['album','metiers','photos'][album],['demarches','sources','incertitudes','questions'][archive],'heritage','lucien'][tab]||'';
function address(key,dialog=false){
 if(!dialog)shown=key;
 if(routing)return;
 if(!queued)queueMicrotask(commitAddress);
 queued={key:key??(queued?.dialog?queued.key:null),dialog};
}
function commitAddress(){
 const {key,dialog}=queued,state=history.state;queued=null;
 const hash=key?'#'+key:key===null?location.hash:'';
 if(!dialog&&!state?.dialog&&hash===location.hash)return;
 // A window replaces the one it opens from. A page replaces a window that has no address of its own.
 const swap=state?.dialog&&(dialog||!state.own);
 try{history[swap?'replaceState':'pushState']({dialog,own:dialog&&key!==null},'',location.pathname+location.search+hash)}catch{}
 routed=location.hash;
}
A.addEventListener('close',()=>{
 if(A.open||queued)return;
 if(history.state?.dialog)history.back();
 else if(location.hash.slice(1)!==shown){try{history.replaceState(null,'',location.pathname+location.search+(shown?'#'+shown:''))}catch{}routed=location.hash}
});
// Direct links open the right page, offline too. Some words are typed by hand.
const byHand={arbre:'',accueil:'',carte:'atlas',chronologie:'chrono',archives:'demarches',histoires:'album',recits:'dossiers'};
function openReference(){
 const typed=location.hash.slice(1),key=byHand[typed]??typed;
 if(!key){activeSosa=root=selected=1;mode=0;return go(0)}
 if(key==='heritage')return go(6);
 if(key==='lucien')return go(7);
 if(['heritage-valentin','heritage-rosa','heritage-soeurs','heritage-lea','heritage-lucien','heritage-trevisse'].includes(key)){
   if(tab!==6)go(6);
   A.close();
   address(key);
   const target=document.getElementById(key);
   target.focus({preventScroll:true});
   const align=()=>{if(location.hash==='#'+key&&target.isConnected)target.scrollIntoView({block:'start'})};
   align();
   Promise.all([document.fonts.ready,...Array.from(document.querySelectorAll('.heritage img'),image=>{
     if(!(image.compareDocumentPosition(target)&Node.DOCUMENT_POSITION_FOLLOWING))return;
     image.loading='eager';
     return image.decode().catch(()=>{});
   })]).then(align);
   return;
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
 routed=location.hash;
 const key=location.hash.slice(1);
 if(key===shown){A.close();return}
 routing=true;try{openReference()}finally{routing=false}
}
window.addEventListener('popstate',followLink);
// Links inside the page: some browsers only announce the new hash.
window.addEventListener('hashchange',()=>{if(routed!==location.hash)followLink()});
// A direct link opens its page straight away. The tree, its 3D scene and the home are built only for those who go there.
if(!location.hash||/^#(personne-|arbre|film$)/.test(location.hash)){routing=true;go(0);routing=false}
if(location.hash)followLink();
if(!$('#nav .active')){routing=true;go(0);routing=false}
document.documentElement.classList.remove('opening');
// Everything has arrived: the next lost file gets its own second chance.
try{sessionStorage.removeItem('retry')}catch{}
