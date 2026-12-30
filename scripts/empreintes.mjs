// Relier la page à ses scripts et à son style : node scripts/empreintes.mjs public
// Chaque adresse porte l'empreinte de son fichier. Un fichier inchangé reste dans le navigateur d'une publication à l'autre.
// Pendant une mise à jour, un visiteur peut recevoir une page neuve et un vieux script. Le navigateur refuse alors ce script,
// et la page se recharge au lieu de démarrer à moitié.
// La publication lance ce script sur sa propre copie. Ne pas enregistrer dans le dépôt la page modifiée.
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';

assert(process.argv[2],'Indiquer le dossier à publier.');
const folder=pathToFileURL(resolve(process.argv[2])+'/'),page=new URL('index.html',folder),files=[];
let html=readFileSync(page,'utf8');
assert(!html.includes('integrity='),'Cette page a déjà ses empreintes. Repartir de celle du dépôt.');
html=html.replace(/(<script src|<link rel="stylesheet" href)="([\w./-]+\.(?:js|css))"/g,(all,tag,file)=>{
 const hash=createHash('sha256').update(readFileSync(new URL(file,folder))).digest();
 files.push(file);
 return `${tag}="${file}?version=${hash.toString('hex').slice(0,12)}" integrity="sha256-${hash.toString('base64')}"`;
});
for(const file of ['data.js','main.js','branches.js','proches.js','familles.js','heritage.js','route.js','style.css'])assert(files.includes(file),'Fichier non relié : '+file);
assert.equal(html.split('</head>').length,2);
// La révision Git de cette publication, pour savoir ce que le site sert.
if(process.env.GITHUB_SHA)html=html.replace('</head>',`<meta name="revision" content="version=${process.env.GITHUB_SHA}"></head>`);
writeFileSync(page,html);
console.log(files.length+' fichiers reliés à la page.');
