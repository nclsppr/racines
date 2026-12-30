// Écrire une page par récit dans le dossier à publier : node scripts/recits.mjs public
// Sans dossier, tout est construit et contrôlé, rien n'est écrit.
// Chaque page est le site lui-même, avec le titre, l'image et le texte de son récit. Un lien envoyé à quelqu'un montre donc le récit.
// La publication lance ce script sur sa propre copie. Ne pas enregistrer dans le dépôt les pages produites ni l'accueil modifié.
import {existsSync,mkdirSync,readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';

const site='https://racines.pieper.fr/';
const source=new URL('../public/',import.meta.url), read=(f,from=source)=>readFileSync(new URL(f,from),'utf8');
const code=['data.js','images.js','icons.js','main.js','pages.js','branches.js','archive.js','questions.js','proches.js','familles.js','heritage.js','rescue.js'];
const {P,relatives,dossiers,passagesDirects,kinSections,covers,images,banners,lite,e,fold,nameOf,yr,storyBanner,rescuePage,heritagePage,rescueTitle,heritageTitle,familyPage,pageNames,ic,sheet,shareLink,storyAside,menuButtons}=
 runInNewContext(code.map(f=>read(f)).join('\n')+'\n;familyTab=1;({P,relatives,dossiers,passagesDirects,kinSections,covers,images,banners,lite,e,fold,nameOf,yr,storyBanner,rescuePage,heritagePage,rescueTitle,heritageTitle,familyPage,pageNames,ic,sheet,shareLink,storyAside,menuButtons})',
  {innerWidth:1000,document:{documentElement:{dataset:{recits:''}},querySelector:()=>({}),querySelectorAll:()=>[]},console,location:{hash:'',pathname:'/',origin:site}});

// Les récits qui parlent de proches encore en vie se partagent, mais les moteurs de recherche ne les proposent pas.
// À cette liste s'ajoute tout dossier qui nomme une personne née depuis moins de 110 ans et dont on ne connaît pas le décès.
const recents=new Set(['livret','famille','chantal','memoire','yvette','breyer','walter','liliane','pieper','atelier','fratries','civray','journaux','willy']);
const born=p=>+(yr(p.born||p.birth||p.baptism||'')||0), today=new Date().getFullYear();
const living=[...Object.values(P),...Object.values(relatives)].filter(p=>born(p)>today-110&&!p.died&&!p.death&&!p.dp&&!p.burial);
const names=living.filter(p=>p.given&&p.surname).flatMap(p=>[fold(nameOf(p)),fold(p.given.split(' ')[0]+' '+p.surname)]);
function namesLiving(key){
 const d=dossiers[key],text=fold(d.title+' '+d.subtitle+' '+d.sections.map(s=>s[0]+' '+s[1]).join(' '));
 const linked=[...d.ids,...Object.entries(kinSections).filter(([name])=>passagesDirects[name]?.[0]===key).flatMap(([,ids])=>ids)];
 return names.some(n=>text.includes(n))||linked.some(id=>living.includes(P[id]||relatives[id]));
}

const plain=s=>s.replace(/<[^>]+>/g,'').replace(/&nbsp;/g,'\u00a0').replace(/&#39;/g,'’').replace(/&quot;/g,'"').replace(/&amp;/g,'&').replace(/\s*\n\s*/g,' ').trim();
// Des phrases entières, dans la longueur que les messageries et les moteurs affichent.
const short=s=>{let out='';for(const part of s.match(/[^.?!]+[.?!]*\s*/g)||[s]){if(out&&(out+part).trim().length>200)break;out+=part}return out.trim()};
const intro=page=>plain(/<h1[^>]*>.*?<\/h1>\s*<p>(.*?)<\/p>/s.exec(page)[1]);
const lucien=rescuePage(),willy=heritagePage();
export const recits=[
 {name:'lucien',key:'lucien',title:rescueTitle,about:intro(lucien),cover:'galerie',index:true,page:lucien},
 {name:'willy',key:'heritage',title:heritageTitle,about:intro(willy),cover:'devanture',index:false,page:willy},
 ...Object.entries(dossiers).map(([key,d])=>({name:key,key,title:d.title,about:d.subtitle,cover:covers[key]||'lorraine',index:!recents.has(key)&&!namesLiving(key),dossier:d})),
 {name:'',key:'dossiers',title:'Les récits de la famille',about:`${Object.keys(dossiers).length+2} récits sur la famille de Gérard et Chantal Pieper, de Merlebach à la Sarre et de l’Alsace à la Forêt-Noire. On y croise des mineurs, des verriers, des tisserands et un peintre.`,cover:'banner-album',index:true}
];
// Une carte porte dans son nom l'empreinte de son titre et de son image. Si l'un des deux change, il faut la refaire : node scripts/cartes.mjs
export const carte=r=>'assets/social/recits/'+(r.name||'recits')+'-'+createHash('sha1').update(r.title+'|'+r.cover).digest('hex').slice(0,6)+'.jpg';
export const image=r=>[images[r.cover],'assets/'+r.cover+'.webp',lite[r.cover]].find(f=>f&&existsSync(new URL(f,source)));

const direct=process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href, target=direct&&process.argv.slice(2).find(a=>!a.startsWith('--'));
const folder=target?pathToFileURL(resolve(target)+'/'):source, model=read('index.html',folder);
const attr=s=>e(s).replace(/\u00a0/g,'&nbsp;');
function swap(html,old,next){
 const parts=html.split(old);
 assert.equal(parts.length,2,'Repère absent ou répété dans index.html : '+String(old).slice(0,80));
 return parts.join(next);
}
const tag=(html,kind,key,value)=>swap(html,new RegExp(`(?<=<meta ${kind}="${key}" content=")[^"]*(?=")`),attr(value));
// Les adresses partent de la racine du site. Le menu et les icônes sont déjà là quand la page s'affiche.
function marked(html,tab){
 html=swap(html,'<html lang="fr">','<html lang="fr" data-recits>');
 html=swap(html,'<meta charset="utf-8">','<meta charset="utf-8"><base href="/">');
 html=swap(html,'<nav id="nav" aria-label="Navigation principale"></nav>','<nav id="nav" aria-label="Navigation principale">'+menuButtons.replace(`data-nav="${tab}"`,'$& class="active" aria-current="page"')+'</nav>');
 return html.replace(/<i data-i="([\w-]+)"><\/i>/g,(all,name)=>`<i data-i="${name}">${ic(name)}</i>`);
}
const home=/<title>(.*?)<\/title>/.exec(model)[1];
const sky=/<div id="sky" data-page="0"><script>.*?<\/script>/s.exec(model)?.[0];
const listTitle='Les familles',listAbout='Récits de famille et pistes de recherche';

function passages(d,key){
 const aliases=d.sections.map(()=>[]);
 for(const [alias,[k,i]] of Object.entries(passagesDirects))if(k===key)aliases[i]?.push(alias);
 if(key==='livret')d.sections.forEach((_,i)=>aliases[i].push('livret-'+(i+1)));
 return d.sections.map(([title,text],i)=>`<section id="passage-${i}" class="passage"><h3>${aliases[i].map(a=>`<i id="${a}"></i>`).join('')}${e(title)}</h3><p>${e(text)}</p></section>`).join('\n');
}
export function page(r){
 const path='recits'+(r.name&&'/'+r.name),url=site+path,about=short(r.about),title=r.title+' · Racines',card=existsSync(new URL(carte(r),source))?carte(r):'assets/social/racines-famille.jpg';
 let html=marked(model,r.page?4:1);
 html=swap(html,'<html lang="fr" data-recits>',`<html lang="fr" data-recits data-home="${attr(home)}"${r.key==='dossiers'?' data-page="dossiers"':''}>`);
 html=swap(html,'<title>'+home+'</title>','<title>'+attr(title)+'</title>');
 html=swap(html,`<link rel="canonical" href="${site}">`,`<link rel="canonical" href="${url}">`);
 if(!r.index)html=tag(html,'name','robots','noindex,follow,max-image-preview:large');
 html=tag(html,'name','description',about);
 html=tag(html,'property','og:type',r.name?'article':'website');
 html=tag(html,'property','og:url',url);
 for(const [kind,ns] of [['property','og'],['name','twitter']]){
  html=tag(html,kind,ns+':title',r.title);
  html=tag(html,kind,ns+':description',about);
  html=tag(html,kind,ns+':image',site+card);
  html=tag(html,kind,ns+':image:alt',r.title);
 }
 html=swap(html,/(?<=<script type="application\/ld\+json">).*?(?=<\/script>)/s,JSON.stringify({'@context':'https://schema.org','@type':r.name?'Article':'CollectionPage',...(r.name?{headline:r.title}:{name:r.title}),description:about,url,image:site+card,inLanguage:'fr-FR',...(r.name==='lucien'?{audio:{'@type':'AudioObject',name:r.title,contentUrl:site+'assets/voix/lucien.m4a',encodingFormat:'audio/mp4',duration:'PT2M46S',inLanguage:'fr-FR'}}:{}),isPartOf:{'@type':'WebSite','@id':site+'#website',url:site,name:'Racines'}}).replace(/</g,'\\u003c'));
 html=swap(html,'<a href="">Réessayer</a>',`<a href="${path}">Réessayer</a>`);
 html=swap(html,'<div id="tree">','<div id="tree" hidden>');
 html=swap(html,'<div id="extra">','<div id="extra" hidden>');
 if(r.key==='dossiers'){
  html=swap(html,sky,'<div id="sky" data-page="1">');
  html=swap(html,'</head>',`<style>#sky{--art:url(${banners[1]})}@media(max-width:700px){#sky{--art:url(${banners[1].replace('assets/','assets/v/')})}}</style></head>`);
  html=swap(html,/<h1 id="title">.*?<\/h1><div id="sub"><\/div>/,`<h1 id="title">${listTitle}</h1><div id="sub">${listAbout}</div>`);
  return swap(html,'<section id="page" hidden></section>',`<section id="page" data-written="dossiers">${familyPage()}</section>`);
 }
 html=swap(html,sky,'<div id="sky" data-page="" hidden>');
 html=swap(html,'<link rel="stylesheet"','<link rel="preload" href="assets/eb-garamond-400.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet"');
 if(r.page){
  html=swap(html,'<body>','<body class="reading-heritage">');
  return swap(html,'<section id="page" hidden></section>',`<section id="page" data-written="${r.key}">${r.page}</section>`);
 }
 // La fenêtre du récit, telle que le site l'ouvrira. Le lecteur peut commencer, et retrouver sa page si le téléphone recharge l'onglet.
 return swap(html,'<dialog id="modal"><div id="dialogwrap"></div></dialog>',`<dialog id="modal" class="story written" open><div id="dialogwrap">${sheet(e(r.title),`${storyBanner(r.key)}
   <div class="reader"><div class="aside">${storyAside(r.key)}</div><article>
    <p class="lead">${e(r.about)}</p>
${passages(r.dossier,r.key)}
</article></div>`,shareLink(r.key,'Partager','pill'))}</div></dialog>
<script>(()=>{
 const A=document.getElementById('modal'),p=history.state?.place,s=p?.id&&document.getElementById(p.id);
 if(innerWidth<=800)A.querySelector('.contents').open=false;
 if(p)A.scrollTop=s?s.getBoundingClientRect().top-A.getBoundingClientRect().top-A.querySelector('.mhead').offsetHeight-1-p.offset:p.top||0;
})()</script>`);
}

if(direct){
 const pages=recits.map(r=>[r,page(r)]),seen=new Set;
 for(const [r,html] of pages){
  const where=r.name||'recits';
  assert(!seen.has(r.name)&&/^[a-z]*$/.test(r.name),'Nom de page : '+where);seen.add(r.name);
  assert(!html.includes('undefined')&&!html.includes('NaN'),where);
  // Les messageries ne lisent que le début de la page.
  assert(Buffer.byteLength(html.slice(0,html.indexOf('property="og:image"')))<2048,where+' : image de partage trop loin');
  assert(image(r),where+' : image introuvable');
  for(const [,src] of html.matchAll(/<img src="(?!https?:)([^"?]+)/g))assert(existsSync(new URL(src,source)),where+' : '+src);
  if(r.dossier)assert.equal(html.split('class="passage"').length-1,r.dossier.sections.length,where);
 }
 for(const words of [listTitle,listAbout])assert(read('events.js').includes(`'${words}'`),'Titre de la liste à reprendre dans events.js : '+words);
 assert(living.length&&recits.some(r=>r.index)&&!recits.find(r=>r.key==='livret').index);
 const late=recits.filter(r=>!existsSync(new URL(carte(r),source))),open=recits.filter(r=>r.index);
 if(target){
  assert(!model.includes('data-recits'),'Ce dossier a déjà ses pages. Repartir de la page d’accueil du dépôt.');
  mkdirSync(new URL('recits/',folder),{recursive:true});
  for(const [r,html] of pages)writeFileSync(new URL(r.name?'recits/'+r.name+'.html':'recits.html',folder),html);
  writeFileSync(new URL('sitemap.xml',folder),swap(read('sitemap.xml',folder),'</urlset>',open.map(r=>`  <url><loc>${site}recits${r.name&&'/'+r.name}</loc></url>\n`).join('')+'</urlset>'));
  writeFileSync(new URL('index.html',folder),marked(model));
 }
 console.log(`${pages.length} pages de récits ${target?'écrites':'prêtes'}, dont ${open.length} proposées aux moteurs de recherche, ${Math.round(pages.reduce((n,[,h])=>n+h.length,0)/1024)} Ko.`+(late.length?` Cartes à refaire : ${late.map(r=>r.name||'recits').join(', ')}.`:''));
 if(process.argv.includes('--liste'))for(const r of recits)console.log((r.index?'  ouvert  ':'  discret ')+(r.name||'(liste)').padEnd(18)+short(r.about));
}
