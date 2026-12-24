const homepageTitle=document.title, siteUrl=$('link[rel=canonical]').href;
let extra='';
const titles=['La famille de Gérard et Chantal Pieper','Les familles','L’atlas familial','Au fil du temps','L’album de famille','Le carnet de recherche'];
function go(n){
 tab=n;A.close();if(n)expand(false);
 $$('#nav button').forEach((el,i)=>{el.classList.toggle('active',n===i);el.setAttribute('aria-current',n===i?'page':'false')});
 $('#tree').hidden=$('#extra').hidden=!!n;$('#page').hidden=!n;
 $('#sky').style.setProperty('--art','url("'+banners[n]+'")');
 $('#title').textContent=titles[n];document.title=n?titles[n]+' · Racines':homepageTitle;
 $('#sub').innerHTML=[`<span>L’arbre de</span>${kinOrder.map(i=>`<button data-family="${i}">${family[i][0]}</button>`).join('')}`,familyTab===2?kinList.length+' proches à découvrir':familyTab?'Récits de famille et pistes de recherche':'Nicolas, Elisabeth, Emilie, Magali et leurs familles',Object.keys(towns).length+' lieux dans l’histoire familiale','L’ascendance et les proches, des dates les plus récentes aux plus anciennes','Récits, métiers et photographies',Object.keys(S).length+' références et '+requests.length+' modèles de demandes'][n];
 $('#page').innerHTML=n?[null,familyPage,atlas,chrono,albumPage,archives][n]():'';
 if(n===0){renderTree();if(!extra){extra=`<div class="stats"><button data-act="search"><b>${people.length}</b> fiches</button><button data-act="about"><b>18</b> générations</button><button data-nav="2"><b>${Object.keys(towns).length}</b> lieux</button><button data-act="dossiers"><b>${Object.keys(dossiers).length}</b> dossiers</button></div><div class="trailers">
 <button class="tile" data-act="story">${img('metier-13','','loading="lazy"')}<span class="cap"><b>Les emmurés de Merlebach</b><small>Le récit d’avril 1962</small></span></button>
 <button class="tile" data-album="1">${img('metier-2','','loading="lazy"')}<span class="cap"><b>Les métiers</b><small>${jobs.length} fiches, du verrier à l’ingénieur</small></span></button>
 <button class="tile" data-album="2">${img('W07-05','','loading="lazy"')}<span class="cap"><b>Les photographies</b><small>${gallery.length} tirages de famille et de lieux</small></span></button></div>
 <p class="sm mt">Les 18 générations comptent les pistes. Les rattachements d’Yvette Breyer, d’Émile Leydinger, de Rose Walter, de Liliane Crouvoisier et de Mayeten Breinings restent à vérifier. <button data-archive="2" class="under">Voir les incertitudes</button></p>`;$('#extra').insertAdjacentHTML('afterbegin',extra)}}
 if(n===2)mapInit();skyPage(n);window.scrollTo(0,0);
}
function toTree(smooth){$('#tree').scrollIntoView({behavior:smooth?'smooth':'auto',block:'start'})}
function expand(on){const back=!on&&document.body.classList.contains('expanded');document.body.classList.toggle('expanded',on);if(back)toTree();$('#expand').innerHTML=ic(on?'x':'expand');$('#expand').ariaLabel=on?'Réduire la vue':'Plein écran';$('#expand').title=$('#expand').ariaLabel}
function home(){remember();root=selected=1;mode=0;fit(false);go(0)}
// Opens the fan on another ancestor, for the links kept in the dossiers.
function branchTree(id=5){
 remember();pistes=true;root=selected=id;mode=0;depth=({5:7,6:7,21:6,23:7,44:6,47:6,92:7,187:6,86:6,1383:7,168:6,192:5,354:7})[id]||6;fit(false);go(0);
 $('#workspace').scrollIntoView({block:'start'});
}
function gap(id,sex){let i=({5:8,12:12,13:12,34:4,35:4,64:9,65:9})[id];modal((sex?'Mère':'Père')+' à identifier',`<p>La filiation de ${e(nameOf(P[id]))} reste à établir. ${id===5?'À Merlebach, comparer la naissance n° 24 de 1928 au mariage n° 80 de 1952, puis au décès n° 379 de Forbach.':id===12||id===13?'Lire le mariage n° 50 du 22 août 1928 à Freyming et la naissance de Lucien, n° 116 de 1936 à Merlebach.':'Chercher en priorité une naissance ou un mariage citant les deux parents.'}</p>${member(P[id])}${id===5?dossierLink('originesbreyer'):[12,13].includes(id)?dossierLink('originesleydinger'):''}<button class="btn mt" ${i!==undefined?'data-letter="'+i+'"':'data-nav="5"'}>Voir les démarches</button>`)}
document.addEventListener('click',ev=>{
 let b=ev.target.closest('button,[data-gap],[data-id],[data-town],[data-family]');if(!b)return;
 let d=b.dataset;
 if('home'in d)return home();
 if('index' in d){
   A.scrollTop=0;
   A.querySelector('.lineages summary').focus({preventScroll:true});
   return;
 }
 if(d.nav){go(+d.nav);if(!+d.nav)toTree();return}
 if(d.depth)return sky3.dive(+d.depth);
 if(d.jump!==undefined)return jumpToPassage(d.jump);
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
 if(d.dossier)return dossier(d.dossier,d.section);
 if(d.kin!==undefined){familyTab=+d.kin;return go(1)}
 if(d.relative)return relativePage(+d.relative);
 if(d.id)return pick(+d.id);
 if(d.gap)return gap(+d.gap,+d.sex);
 if(d.branch)return branchTree(+d.branch);
 if(d.center)return pick(+d.center,true);
 if(d.show)return modal('Chemin de parenté',ancestors(+d.show));
 if(d.source)return sources(+d.source);
 if(d.album){album=+d.album;return go(4)}
 if(d.archive){archive=+d.archive;return go(5)}
 if(d.letter)return letter(+d.letter);
 if(d.photo)return light(+d.photo,d.from?{key:d.from,passage:d.passage}:undefined);
 if(d.photos)return light(gallery.findIndex(t=>t[2]===+d.photos));
 if(d.job)return jobCard(+d.job);
 if(d.family){familyTab=0;go(1);let card=$('#fam'+d.family);card.scrollIntoView({block:'center'});card.classList.add('spot');return}
 if(d.mode){if(mode===+d.mode)return;remember();mode=+d.mode;let a=paths[selected][0];if(mode){root=1;spaceDepth=18;grow3=true}else if(!paths[selected].some(r=>r.includes(root)&&r.length-r.indexOf(root)<=depth))root=a[Math.max(0,a.length-3)];fit(false);return renderTree()}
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
 case 'dossiers':familySide='all';familyTab=1;go(1);break;case 'story':story();break;case 'tree':toTree();break;case 'descend':sky3?sky3.dive(1986):toTree();break;case 'surface':scrollTo({top:0,behavior:'smooth'});break;
 case 'motion':{const off=!sky3.paused;sky3.pause(off);b.innerHTML=ic(off?'play':'pause');b.setAttribute('aria-pressed',off);b.ariaLabel=b.title=off?'Relancer l’animation':'Arrêter l’animation';break}
 case 'path':modal('Chemin de parenté',ancestors(selected));break;case 'about':about();break;case 'search':search();break;case 'help':help();break;case 'close':A.close();break;
 case 'copy':{let input=$('#model');input.focus();input.select();try{b.textContent=document.execCommand('copy')?'Copié':'Copier la sélection'}catch{b.textContent='Copier la sélection'}break}
 case 'back':if(hist.length){[root,selected,mode,depth,pistes]=hist.pop();spaceDepth=18;fit(false);renderTree()}break;
 case 'in':scaleBy(1.34);break; case 'out':scaleBy(1/1.34);break;case 'fit':fit();break;case 'expand':expand(!document.body.classList.contains('expanded'));break
 }
});
document.addEventListener('change',ev=>{
 let {id,value,checked}=ev.target;
 if(id==='gens'){remember();if(mode)spaceDepth=+value;else depth=+value;if(!paths[selected].some(r=>r.includes(root)&&r.length-r.indexOf(root)<=+value))selected=root;fit(false);renderTree()}
 if(id==='pistes'){remember();pistes=checked;if(!allowed(root))root=1;if(!allowed(selected))selected=root;renderTree()}
 if(id==='town'){town=value;tx=ty=0;mapScale=1;drawMap();$('#towns').scrollTop=0}
 if(['when','etype','scope'].includes(id)){
  if(id==='when')century=+value;else if(id==='etype')kind=value;else scope=value;
  $('#page').innerHTML=chrono();$('#'+id).focus({preventScroll:true});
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
go(0);

// Les liens vers un dossier ouvrent la bonne rubrique, y compris hors ligne.
function openReference(){
 const key=location.hash.slice(1);
 if(key==='atlas')return go(2);
 if(['chrono','chronoyvette','chronolucien','chronowilly','chronoliliane','chronoproches'].includes(key)){
  scope=key==='chronoproches'?'kin':key.slice(6)||'all';century=0;kind='';return go(3);
 }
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
 if(key==='arbrebonhomme')return branchTree(183);
 if(Object.hasOwn(passagesDirects,key)){
   const [file,i]=passagesDirects[key];
   familyTab=1;familySide='all';go(1);return dossier(file,i);
 }
 if(key==='magasin'||key==='mariage'){album=2;go(4);light(key==='magasin'?11:10);return}
 if(key==='metiers'||key==='photos'){album=key==='metiers'?1:2;go(4);return}
 if(key==='sources'||key==='demarches'){archive=key==='sources'?1:0;go(5);return}
 if(key==='lucien'){album=0; go(4); story(); return}
 if(key==='dossiers'||Object.hasOwn(dossiers,key)){
   familyTab=1; familySide='all';
   go(1);
   if(key!=='dossiers')dossier(key);
 }
}
window.addEventListener('hashchange',openReference);
openReference();
