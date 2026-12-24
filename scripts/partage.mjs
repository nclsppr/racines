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
assert.deepEqual([...read('sitemap.xml').toString().matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1]),[root]);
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
assert.equal(get('twitter:image'),root+jpg('x'));
const groups=head.split('<meta property="og:image" content="').slice(1);
assert.equal(groups.length,2);
for(const [i,kind] of ['moselle','carre'].entries()){
 const block=groups[i], [w,h]=sizes[kind];
 assert.ok(block.startsWith(root+jpg(kind)+'"'));
 for(const [key,val] of [['type','image/jpeg'],['width',w],['height',h]]){
  assert.ok(block.includes('property="og:image:'+key+'" content="'+val+'"'));
 }
 assert.match(block,/property="og:image:alt" content="[^"]+"/);
}
console.log('Domaine canonique, indexation, Open Graph, X, JSON-LD et quatre images vérifiés.');
