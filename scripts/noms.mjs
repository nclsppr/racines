// Écrire la page des noms de famille, public/noms.html, à partir de l'arbre. Avec --check, vérifier seulement qu'elle est à jour.
// C'est la porte d'entrée pour un cousin qui cherche un nom et un village dans un moteur de recherche.
import {readFileSync,writeFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';

const base=new URL('../public/',import.meta.url), read=f=>readFileSync(new URL(f,base),'utf8');
const {data}=runInNewContext(read('data.js')+';({data})',{});
const html=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const plain=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ß/g,'ss');
const small=new Set(['von','de','du','la','le','der','den']);
const nice=s=>s.toLowerCase().split(' ').map((w,i)=>i&&small.has(w)?w:w.replace(/(^|[-’'])(\p{L})/gu,(m,a,b)=>a+b.toUpperCase())).join(' ');
const years=p=>[p.birth,p.born,p.baptism,p.death,p.died,p.burial].map(s=>+(/\b(1[3-9]\d\d|20\d\d)\b/.exec(s||'')||[])[1]).filter(Boolean);
// Par discrétion, la page commence aux arrière-grands-parents (Sosa 8). Les parents et les grands-parents n'y figurent pas.
const names=new Map();
for(const [id,p] of Object.entries(data.people)){
 if(+id<8||!p.surname)continue;
 const row=names.get(p.surname)??{id:+id,years:[],places:new Map()};
 row.id=Math.min(row.id,+id);row.years.push(...years(p));
 for(const place of [p.bp,p.dp,p.baptismPlace,p.burialPlace])if(place){const short=place.replace(/\s*\([^)]*\)/g,'').trim();if(short)row.places.set(short,(row.places.get(short)||0)+1)}
 names.set(p.surname,row);
}
const list=[...names].map(([name,r])=>({name:nice(name),...r})).sort((a,b)=>plain(a.name).localeCompare(plain(b.name),'fr')||a.name.localeCompare(b.name,'fr'));
const letters=new Map();
for(const r of list){const l=plain(r.name)[0].toUpperCase();(letters.get(l)??letters.set(l,[]).get(l)).push(r)}
const span=r=>{const a=Math.min(...r.years),b=Math.max(...r.years);return r.years.length?a===b?String(a):a+' à '+b:''};
const line=r=>{const all=[...r.places].sort((a,b)=>b[1]-a[1]).map(([p])=>p),places=all.slice(0,4).join(', '),more=all.slice(4).join(', '),when=span(r);return `<li${more?` data-more="${html(more)}"`:''}><a href="./#personne-${r.id}"><b>${html(r.name)}</b>${places||when?`<span>${html([places,when].filter(Boolean).join(' · '))}</span>`:''}</a></li>`};
const film=read('film.html'), logo=/<svg class="logo".*?<\/svg>/s.exec(film)[0].replace(/ id="[^"]*"/g,'');
const title=list.length+' noms de famille en Moselle, en Sarre et en Forêt-Noire', about='Berviller, Breyer, Crouvoisier, Leydinger, Pieper, Sackstetter, Walter… Les noms, les villages et les dates de l’arbre de Gérard et Chantal Pieper, de Merlebach à la Forêt-Noire.';
const page=`<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${title} · Racines</title>
<meta name="robots" content="index,follow">
<meta name="description" content="${about}">
<meta name="theme-color" content="#0a1724">
<link rel="canonical" href="https://racines.pieper.fr/noms">
<meta property="og:type" content="article">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Racines">
<meta property="og:url" content="https://racines.pieper.fr/noms">
<meta property="og:title" content="${title} · Racines">
<meta property="og:description" content="${about}">
<meta property="og:image" content="https://racines.pieper.fr/assets/social/racines-moselle.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/grenze-600.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{font-family:Grenze;font-weight:600;font-display:swap;src:url(assets/grenze-600.woff2)}
@font-face{font-family:Garamond;font-display:swap;src:url(assets/eb-garamond-400.woff2)}
*{box-sizing:border-box}
html{scroll-padding-top:76px;color-scheme:dark}
body{margin:0;background:#0a1724;color:#eaf0f6;font:400 19px/1.4 Garamond,serif}
main{max-width:1320px;margin:auto;padding:clamp(20px,4vw,56px) clamp(16px,4vw,72px) 80px}
a{color:#f0b84a;text-underline-offset:4px}:focus-visible{outline:3px solid #fff;outline-offset:3px}
.logo{display:block;width:clamp(130px,13vw,180px);height:auto}.logo .oak{fill:#f0b84a}.logo .word{fill:#fff}.logo .veins{fill:none;stroke:#0a1724;stroke-width:1.4}
h1{margin:clamp(28px,5vw,64px) 0 0;font:600 clamp(42px,6vw,88px)/1 Grenze,serif;color:#fff;text-wrap:balance}
.lead{font-size:clamp(20px,1.7vw,24px);max-width:36em;margin:16px 0 26px}
input{width:min(100%,440px);height:50px;padding:0 16px;border:1px solid #35506a;border-radius:4px;background:#10243a;color:#fff;font:inherit}
input::placeholder{color:#a3b6c8}
nav{position:sticky;top:0;z-index:1;display:flex;gap:2px;overflow-x:auto;margin:26px calc(-1*clamp(16px,4vw,72px)) 0;padding:10px clamp(16px,4vw,72px);background:#0a1724;border-bottom:1px solid #22384f}
nav a{flex:none;min-width:36px;padding:8px;text-align:center;text-decoration:none;font:600 22px/1 Grenze,serif}
section{display:grid;grid-template-columns:clamp(60px,12vw,190px) minmax(0,1fr);padding:34px 0;border-bottom:1px solid #22384f}
h2{margin:0;font:600 clamp(54px,7vw,104px)/.8 Grenze,serif;color:#5f86ab}
ul{list-style:none;margin:0;padding:0;columns:300px 3;column-gap:36px}
li{break-inside:avoid}li a{display:block;padding:7px 0;color:inherit;text-decoration:none}
li b{display:block;font:600 24px/1.1 Grenze,serif;color:#fff}li a:hover b{color:#f0b84a}li span{color:#a3b6c8;font-size:17px;line-height:1.25;display:block}
[hidden]{display:none!important}
@media print{body,nav,input{background:#fff;color:#10243a}h1,li b{color:#10243a}nav,input{display:none}li span{color:#4d6378}}
</style>
</head>
<body>
<main>
<a href="./" aria-label="Racines, l’arbre de la famille">${logo}</a>
<h1>Les ${list.length} noms de l’arbre</h1>
<p class="lead">Un de ces noms est peut-être aussi le vôtre. Choisissez-le pour ouvrir l’arbre à cet endroit. Certains liens restent à confirmer, et chaque fiche cite ses sources.</p>
<input type="search" aria-label="Filtrer les noms et les villages" placeholder="Un nom ou un village" autocomplete="off">
<nav aria-label="Lettres">${[...letters.keys()].map(l=>`<a href="#${l}">${l}</a>`).join('')}</nav>
${[...letters].map(([l,rows])=>`<section id="${l}"><h2>${l}</h2><ul>\n${rows.map(line).join('\n')}\n</ul></section>`).join('\n')}
<p id="none" hidden>Aucun nom, aucun village ne correspond.</p>
</main>
<script>
const plain=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/ß/g,'ss'),rows=[...document.querySelectorAll('li')].map(li=>[li,plain(li.textContent+' '+(li.dataset.more||''))]);
document.querySelector('input').addEventListener('input',ev=>{
 const q=plain(ev.target.value.trim());let any=false;
 for(const [li,text] of rows){li.hidden=!text.includes(q);any||=!li.hidden}
 for(const s of document.querySelectorAll('section'))s.hidden=!s.querySelector('li:not([hidden])');
 document.querySelector('nav').hidden=!!q;document.getElementById('none').hidden=any;
});
</script>
</body>
</html>
`;
assert(list.length>500&&!page.includes('undefined')&&!page.includes('NaN'));
for(const r of list)assert(data.people[r.id]&&r.id>7,r.name);
if(process.argv.includes('--check'))assert.equal(read('noms.html'),page,'Relancer node scripts/noms.mjs');
else writeFileSync(new URL('noms.html',base),page);
console.log(list.length+' noms, '+letters.size+' lettres, '+Math.round(page.length/1024)+' Ko.');
