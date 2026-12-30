// Dessiner l'image de partage de chaque récit : node scripts/cartes.mjs
// Seules les cartes manquantes sont refaites. Avec --tout ou des noms de récits, elles sont redessinées.
// Il faut Google Chrome. Les cartes sont enregistrées dans le dépôt, la publication ne les redessine pas.
import {existsSync,mkdirSync,mkdtempSync,readFileSync,readdirSync,rmSync,writeFileSync} from 'node:fs';
import {spawn} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
import {recits,carte,image} from './recits.mjs';

const site=new URL('../public/',import.meta.url),folder=new URL('assets/social/recits/',site),asked=process.argv.slice(2);
const list=recits.filter(r=>asked.includes('--tout')||asked.includes(r.name||'recits')||!asked.length&&!existsSync(new URL(carte(r),site)));
const logo=/<svg class="logo".*?<\/svg>/s.exec(readFileSync(new URL('film.html',site),'utf8'))[0];
// Pour les photos : les bords du tirage à couper (haut, droite, bas, gauche), la place des visages, et la largeur pour une image en hauteur.
const shop=['4% 5.5% 6% 5%','50% 50%'];
const frames={'W07-01':shop,devanture:shop,'W07-05':['8% 5% 7% 4%','62% 50%'],'W01-01':['7% 9% 14% 12%','50% 16%',660],'W03-01':['13% 32.5% 30% 16%','50% 8%',620],'W04-01':['2% 3% 2% 1%','50% 10%',680],'saint-valentin':['0','50% 4%',600]};
// Un article ou une préposition ne reste pas seul au bout d'une ligne, un prénom ne quitte pas son nom.
const lines=s=>s.replace(/&/g,'&amp;').replace(/ ([?!:;])/g,'\u00a0$1').replace(/(?<![\p{L}’])(les?|la|de|du|des|et|à|en|au|aux|leurs|quatre|Lucien) /giu,'$1\u00a0');
const html=(r,[crop,at,width]=frames[r.cover]||[])=>`<!doctype html><meta charset="utf-8"><base href="${site}"><style>
@font-face{font-family:Grenze;font-weight:600;src:url(assets/grenze-600.woff2)}
*{box-sizing:border-box;margin:0}body{position:relative;width:1200px;height:630px;overflow:hidden;background:#0a1724;color:#fff}
img{position:absolute;inset:0 0 0 auto;width:${width||880}px;height:630px;object-fit:cover;object-view-box:inset(${crop||0});object-position:${at||'50% 32%'};-webkit-mask:linear-gradient(90deg,${width?'transparent,#000 42%':'transparent 2%,#0000001f 14%,#000 56%'})}
body:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#0a1724 ${width?'30%,#0a172400 58%':'24%,#0a172400 62%'})}
.logo{position:absolute;z-index:1;left:52px;top:52px;width:236px}.oak{fill:#f0b84a}.word{fill:#fff}.veins{fill:none;stroke:#0a1724;stroke-width:1.4}
h1{position:absolute;z-index:1;left:58px;bottom:56px;width:640px;font:600 92px/1.02 Grenze;text-wrap:balance;text-shadow:0 0 26px #0a1724,0 0 8px #0a1724}
</style>${logo}<img src="${image(r)}"><h1>${lines(r.title)}</h1>
<script>const h=document.querySelector('h1');let n=92;const fit=()=>{while(n>50&&(h.scrollWidth>640||h.offsetHeight>n*1.02*4+4||h.offsetHeight>330))h.style.fontSize=(n-=2)+'px'}</script>`;

const home=mkdtempSync(join(tmpdir(),'cartes-')),late=setTimeout(()=>{console.error('Chrome ne répond plus.');chrome.kill();process.exit(1)},90000);
const program=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome'].find(existsSync);
assert(program,'Google Chrome est introuvable.');
const chrome=spawn(program,['--headless=new','--remote-debugging-port=0','--allow-file-access-from-files','--hide-scrollbars','--no-first-run','--user-data-dir='+home,'about:blank'],{stdio:['ignore','ignore','pipe']});
try{
 const address=await new Promise((done,fail)=>{let text='';chrome.on('exit',()=>fail(new Error('Chrome s’est arrêté. '+text.slice(-300))));chrome.stderr.on('data',d=>{text+=d;const found=/ws:\/\/\S+/.exec(text);if(found)done(found[0])})});
 const socket=new WebSocket(address),waiting=new Map;let id=0;
 await new Promise((done,fail)=>{socket.onopen=done;socket.onerror=fail});
 socket.onmessage=({data})=>{const m=JSON.parse(data),w=waiting.get(m.id);if(!w)return;waiting.delete(m.id);m.error?w[1](new Error(m.error.message)):w[0](m.result)};
 const ask=(method,params={},sessionId)=>new Promise((...w)=>{waiting.set(++id,w);socket.send(JSON.stringify({id,method,params,sessionId}))});
 mkdirSync(folder,{recursive:true});
 const {targetId}=await ask('Target.createTarget',{url:'about:blank'}),{sessionId}=await ask('Target.attachToTarget',{targetId,flatten:true}),say=(m,p)=>ask(m,p,sessionId);
 await say('Emulation.setDeviceMetricsOverride',{width:1200,height:630,deviceScaleFactor:1,mobile:false});
 for(const r of list){
  const name=r.name||'recits',file=join(home,name+'.html');writeFileSync(file,html(r));
  await say('Page.navigate',{url:'file://'+file});
  const ready=`(async()=>{while(typeof fit!=='function')await new Promise(r=>setTimeout(r,20));await document.fonts.load('600 92px Grenze');await document.querySelector('img').decode();fit();return n+','+document.fonts.check('600 92px Grenze')})()`;
  const said=(await say('Runtime.evaluate',{expression:ready,awaitPromise:true,returnByValue:true})).result.value;
  assert(/^\d+,true$/.test(said),name+' : '+said);
  // Une carte trop lourde n'est pas affichée par toutes les messageries.
  let quality=84,jpeg;do{jpeg=Buffer.from((await say('Page.captureScreenshot',{format:'jpeg',quality})).data,'base64');quality-=4}while(jpeg.length>190*1024&&quality>=60);
  writeFileSync(new URL(carte(r),site),jpeg);
  console.log(name.padEnd(18)+said.split(',')[0]+' px, '+Math.round(jpeg.length/1024)+' Ko');
 }
 socket.close();
}finally{clearTimeout(late);chrome.removeAllListeners('exit');chrome.kill();await new Promise(r=>setTimeout(r,300));rmSync(home,{recursive:true,force:true,maxRetries:5,retryDelay:200})}
// Une carte dont le titre ou l'image a changé ne sert plus.
const kept=new Set(recits.map(r=>carte(r).split('/').pop()));
for(const file of readdirSync(folder))if(!kept.has(file)){rmSync(new URL(file,folder));console.log('retirée : '+file)}
console.log(`${list.length} cartes dessinées, ${kept.size} au total.`);
