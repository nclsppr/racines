import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';

const read = file => readFileSync(new URL('../public/'+file,import.meta.url));
const root = 'https://racines.pieper.fr/';
const html = read('index.html').toString();
const head = html.split('</head>')[0];
const meta = [...head.matchAll(/<meta (?:name|property)="([^"]+)" content="([^"]+)"/g)];
const values = key => meta.filter(m=>m[1]===key).map(m=>m[2]);
const get = key => {
 const result=values(key);
 assert.equal(result.length,1,key);
 return result[0];
};
assert.equal(head.match(/<link rel="canonical" href="([^"]+)"/)[1],root);
assert.equal(get('og:url'),root);
assert.equal(get('og:locale'),'fr_FR');
assert.equal(get('twitter:card'),'summary_large_image');
assert.equal(get('twitter:description'),get('og:description'));
assert.equal(get('twitter:title'),get('og:title'));
assert.ok(get('twitter:image:alt'));
assert.match(get('robots'),/^index,follow,max-image-preview:large$/);
const robots = read('robots.txt').toString();
assert.ok(robots.includes('User-agent: *\nAllow: /'));
assert.ok(robots.includes('Sitemap: '+root+'sitemap.xml'));
assert.doesNotMatch(robots,/Disallow:\s*\//i);
assert.deepEqual([...read('sitemap.xml').toString().matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1]),[root,root+'noms']);
const [site,page]=JSON.parse(head.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1])['@graph'];
assert.equal(site.name,get('og:site_name'));
assert.equal(site.url,root);
assert.equal(page.url,root);
assert.equal(site['@id'],page.isPartOf['@id']);
assert.equal(page.name,head.match(/<title>(.+?)<\/title>/)[1]);
assert.equal(page.description,get('description'));
assert.equal(page.primaryImageOfPage.contentUrl,values('og:image')[0]);
assert.deepEqual([page.primaryImageOfPage.width,page.primaryImageOfPage.height],[1200,630]);

function jpegSize(bytes){
 assert.equal(bytes.readUInt16BE(0),0xffd8);
 for(let i=2;i+8<bytes.length;){
  const marker=bytes.readUInt16BE(i);
  if([0xffc0,0xffc1,0xffc2].includes(marker))return [bytes.readUInt16BE(i+7),bytes.readUInt16BE(i+5)];
  assert.notEqual(marker,0xffda);
  i+=2+bytes.readUInt16BE(i+2);
 }
 assert.fail('Dimensions JPEG absentes');
}
const jpg = kind => 'assets/social/racines-'+kind+'.jpg';
const sizes={moselle:[1200,630],carre:[1080,1080],story:[1080,1920],x:[1200,600]};
for(const [kind,size] of Object.entries(sizes)){
 assert.deepEqual(jpegSize(read(jpg(kind))),size,kind);
 assert.ok(html.includes('href="'+jpg(kind)+'" download='));
}
// Plusieurs images différentes produisent une mosaïque recadrée dans Messages.
assert.equal(get('og:image'),root+jpg('famille'));
assert.equal(get('twitter:image'),get('og:image'));
assert.deepEqual(jpegSize(read(jpg('famille'))),sizes.moselle);
assert.ok(Buffer.byteLength(head.slice(0,head.indexOf(get('og:image')))) < 2048);
assert.ok(head.includes('href="favicon.svg"'));
const ico=read('favicon.ico');
assert.equal(ico.readUInt16LE(2),1);
assert.equal(ico.readUInt16LE(4),3);
for(const [i,n] of [16,32,48].entries()){
 const at=6+16*i;
 assert.equal(ico[at],n);
 assert.equal(ico[at+1],n);
 assert.ok(ico.readUInt32LE(at+12)+ico.readUInt32LE(at+8)<=ico.length);
}
for(const [name,n] of [['apple-touch-icon.png',180],['favicon-32.png',32],['favicon-96.png',96],...JSON.parse(read('site.webmanifest')).icons.map(i=>[i.src,parseInt(i.sizes)])]){
 const data=read(name);
 assert.equal(data.readUInt32BE(16),n);
 assert.equal(data.readUInt32BE(20),n);
}
// La page du film a sa propre carte, pour que le lien partagé montre le film.
const film=read('film.html').toString(), filmTag=key=>film.match(new RegExp('<meta (?:name|property)="'+key+'" content="([^"]+)"'))?.[1];
assert.equal(filmTag('og:url'),root+'film');
assert.equal(filmTag('og:image'),root+jpg('film'));
assert.deepEqual(jpegSize(read(jpg('film'))),sizes.moselle);
assert.equal(filmTag('og:video'),root+'assets/film/film.mp4');
assert.equal(filmTag('description'),filmTag('og:description'));
// L'adresse courte des questions montre la photo de classe, puis ouvre la page dans les archives.
const questions=read('questions.html').toString(), questionTag=key=>questions.match(new RegExp('<meta (?:name|property)="'+key+'" content="([^"]+)"'))?.[1];
assert.equal(questionTag('og:url'),root+'questions');
assert.equal(questionTag('og:image'),root+jpg('questions'));
assert.deepEqual(jpegSize(read(jpg('questions'))),sizes.moselle);
assert.equal(questionTag('description'),questionTag('og:description'));
assert(questions.includes("location.replace('./#questions')"));
assert.equal(get('og:image:type'),'image/jpeg');
assert.equal(get('og:image:width'),'1200');
assert.equal(get('og:image:height'),'630');
assert.equal(get('og:image:alt'),get('twitter:image:alt'));
console.log('Domaine canonique, indexation, carte unique, formats de partage, icônes et manifeste vérifiés.');
