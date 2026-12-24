// Vérifier les renvois et préparer une version lisible directement sur GitHub.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import assert from 'node:assert/strict';

const base = new URL('../public/', import.meta.url);
const read = file => readFileSync(new URL(file,base),'utf8');
const {data,images,dossiers,gallery,jobs,requests,albumOrder,passagesDirects} = runInNewContext([
  read('data.js'), 'const S=data.sources, people=Object.values(data.people), P=data.people, yr=s=>s?.match(/\\d{4}/)?.[0];',
  read('pages.js'), read('branches.js'), read('archive.js'),
  '({data,images,dossiers,gallery,jobs,requests,albumOrder,passagesDirects})'
].join('\n'));
const {people,sources,letters}=data;
const numbers = new Set(requests.map(r=>r[0]));
assert.equal(numbers.size, requests.length);
assert.equal(numbers.size, letters.length);
for(const [i] of requests) assert(letters[i]?.trim(), 'Lettre '+i);
assert.match(letters[18],/Wilhelm Breyer.*Hamborn/);
assert.match(letters[19],/BB\/11\/9444.*15270 X 26/);
for(const [route,[key,i]] of Object.entries(passagesDirects)){
  assert(!Object.hasOwn(dossiers,route) && dossiers[key]?.sections[i],route);
}
const covered=new Set([...dossiers.originesbreyer.ids,...dossiers.bonhomme.ids,...dossiers.siersthal.ids,...dossiers.sarre.ids]);
const breyer=Object.values(people).filter(p=>p.breyer);
assert(breyer.every(p=>covered.has(p.id)));
assert(dossiers.originesbreyer.warning.includes(breyer.length+' fiches'));
assert.equal(Math.max(...breyer.map(p=>p.generation))-people[5].generation+1,13);
const leydinger=Object.values(people).filter(p=>p.leydinger||p.walter);
assert(leydinger.every(p=>dossiers.originesleydinger.ids.includes(p.id)));
assert.equal(Math.max(...leydinger.map(p=>p.generation))-people[6].generation+1,10);
for (const n of [10,12,13]) {
  const p=people[n];
  assert(people[p.father].child===n && people[p.mother].child===n);
}
assert.equal(jobs[17][0],'Verrerie');
for(const [key,path] of Object.entries(images)){
  assert(path.startsWith('assets/') && !path.includes('..') && existsSync(new URL(path,base)), key);
}
assert.deepEqual([...albumOrder].sort((a,b)=>a-b),Array.from({length:gallery.length},(_,i)=>i));
for(const [key,,id,,info,code='D2'] of gallery){
  assert(images[key] && people[id] && (info||sources[code]),key);
}
for(const [title,illustration,ids,,refs=[]] of jobs){
  if(illustration!==null) assert(images['metier-'+(illustration<0?13:illustration)], title);
  ids.forEach(id=>assert(people[id], title+' '+id));
  refs.forEach(ref=>assert(sources[ref], ref));
}
const lines=['# Histoires et parentés', '',
  'Ces récits complètent les fiches de l’arbre. Les numéros Sosa concernent les ascendants des quatre enfants de Gérard et Chantal. Les frères et sœurs des ascendants sont présentés avec leur famille. Les filiations présumées sont signalées dans l’arbre et les dossiers.', '',
  '[Ouvrir les dossiers sur Racines](https://racines.pieper.fr/#dossiers) · [Le sauvetage de Lucien](https://racines.pieper.fr/#lucien) · [Consulter l’index des sources](../SOURCES.md)', ''];
let passages=0;
for(const [key,d] of Object.entries(dossiers)){
  assert(/^[a-z]+$/.test(key));
  d.ids.forEach(id=>assert(people[id],key+' '+id));
  d.letters.forEach(i=>assert(numbers.has(i),key+' '+i));
  for (const [label,rows] of d.paths||[]){
    assert(label && rows.length>=2, key);
    for (const [i,relation] of rows) assert(Number.isInteger(i) && d.sections[i] && relation, key+' '+i);
  }
  lines.push('## ['+d.title+'](https://racines.pieper.fr/#'+key+')','', d.subtitle,'');
  if(d.research) lines.push('**Parenté à vérifier.** '+(d.warning||'Les rapprochements proposés restent distincts des liens établis.'), '');
  else if(d.ids.some(id=>people[id].hyp)) lines.push('Le rattachement de cette famille à Liliane Crouvoisier reste à confirmer.', '');
  for(const [label,body,refs,photos=[]] of d.sections){
    assert(label && body && refs.length, key);
    photos.forEach(i=>assert(gallery[i],key+' '+i));
    const links=refs.map(code=>{
      const source=sources[code];
      assert(source, key+' '+code);
      assert(!source.url || /^https?:\/\/(?!mail\.)/.test(source.url), code);
      return source.url?'['+code+']('+source.url+')':code;
    });
    lines.push('### '+label,'',body,'','Sources · '+links.join(' · '),'');
    passages++;
  }
}
const md=lines.join('\n');
const path=new URL('../archives/Familles.md', import.meta.url);
if(process.argv.includes('--check')) assert(readFileSync(path,'utf8')===md,'Relancer node scripts/dossiers.mjs');
else writeFileSync(path,md);
console.log(Object.keys(dossiers).length,'dossiers,',passages,'passages,',gallery.length,'photos,',jobs.length,'métiers,',letters.length,'courriers.');
