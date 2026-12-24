'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s)), P=data.people,S=data.sources, people=Object.values(P), paths={},branches={},kids={};
const e=s=>String(s??'').replace(/[<>&"']/g,x=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[x])),fold=s=>String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ß/g,'ss').replace(/[-.’']/g,' '),caps=s=>s.toLowerCase().replace(/(^|[- '])(\p{L})/gu,(_,a,b)=>a+b.toUpperCase()).replace(/^Von /,'von '),nameOf=p=>[p.given,caps(p.surname)].filter(Boolean).join(' '),short=p=>[{4:'Willy',5:'Yvette'}[p.id]||p.given.split(' ')[0],caps(p.surname)].filter(Boolean).join(' '), yr=s=>(s||'').match(/\d{4}/)?.[0]||'', fmt=s=>s?(/^(avant|vers|après|entre)/.test(s)?s:yr(s)):'',dates=p=>p.born&&p.died?fmt(p.born)+' - '+fmt(p.died):p.born?fmt(p.born):p.died?'† '+fmt(p.died):'', uncertain=p=>!!(p.leydinger||p.walter||p.breyer||p.hyp||p.fragile);
const route=(id=1,l=[])=>{if(!id)return;let p=P[id],r=[...l,id];(paths[id]??=[]).push(r);branches[id]=r[2]||id;if(l.length)(kids[id]??=new Set()).add(l.at(-1));route(p.father,r);route(p.mother,r)};route();
const strokes={
 tree:'M12 21v-8m-6 7h12M12 13l-3-3m3 5 4-5M6 17a4 4 0 0 1-2-7 5 5 0 0 1 4-5 5 5 0 0 1 9 1 5 5 0 0 1 3 6 3.5 3.5 0 0 1-2 5z',
 search:'M18 10a7.5 7.5 0 1 1-15 0 7.5 7.5 0 0 1 15 0m-2 6 5 5',help:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M9 9a3 3 0 1 1 4 3q-1 .4-1 2m0 3h.01',
 people:'M15 20v-1a5 5 0 0 0-5-5H7a5 5 0 0 0-5 5v1M12 7.5a3.5 3.5 0 1 1-7 0 3.5 3.5 0 1 1 7 0M16 4a3.5 3.5 0 0 1 0 7m2 3a5 5 0 0 1 4 5v1',atlas:'M2 5l7-3 6 3 7-3v17l-7 3-6-3-7 3zM9 2v17m6-14v17',
 clock:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0m-10-6v6l4 2',
 book:'M12 6Q6 2 2 5v15q5-3 10 1 5-4 10-1V5q-5-3-10 1v15',
 file:'M14 2H5v20h14V7l-5-5v5h5m-11 5h8m-8 4h6',
 pin:'M19.5 10c0 5-7.5 12-7.5 12S4.5 15 4.5 10a7.5 7.5 0 0 1 15 0M15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
 layers:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
 fan:'M2 17a10 10 0 0 1 20 0Z M7 17a5 5 0 0 1 10 0M12 12V7M5 10l3.5 3.5m7 0L19 10',
 cube:'M12 2l9 5v10l-9 5-9-5V7zM3 7l9 5 9-5m-9 5v10',undo:'M9 5l-6 6 6 6M3 11h11a6 6 0 0 1 6 6v2',down:'M6 9l6 6 6-6',next:'M9 5l7 7-7 7',arrow:'M3 12h17M14 6l6 6-6 6',minus:'M5 12h14',plus:'M5 12h14M12 5v14',expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6',x:'M5 5l14 14m0-14L5 19',lock:'M5 10h14v11H5zM8 10V7a4 4 0 1 1 8 0v3m-4 5v2',birth:'M4 20V5h16v15zM8 3v4m8-4v4M4 10h16m-12 5h2',death:'M12 3v18M6 9h12',external:'M13 4h7v7m0-7L10 14m-1-9H4v15h15v-5',center:'M19 12a7 7 0 1 1-14 0 7 7 0 1 1 14 0M2 12h5m10 0h5M12 2v5m0 10v5',camera:'M3 20V7h5l2-3h4l2 3h5v13zM16 13a4 4 0 1 1-8 0 4 4 0 1 1 8 0',branch:'M12 21v-6H5V9m7 6h7V9M2 3h6v6H2zM16 3h6v6h-6z'};
const ic=x=>`<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="${strokes[x]}"/></svg>`;
$$('[data-i]').forEach(i=>i.innerHTML=ic(i.dataset.i));
function twig(x,y,a,s,d){let out=`<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0 0Q-1 ${-s/2} 0 ${-s}" fill="none" stroke="currentColor" stroke-width="${.55+d*.88}" stroke-linecap="round"/>`; if(d)for(let k of [-1,0,1])out+=twig(0,-s*.85,k*38+5,s*.73,d-1);else out+=`<path fill="currentColor" d="M0 0 Q-8 -4 -6 -10Q0 -7 0 0M0 -3Q7 -4 6 -11Q1 -10 0 -3M0 -6Q-5 -11 0 -16Q5 -11 0 -6"/>`;return out+'</g>'}
$('#oak').innerHTML=twig(0,20,0,17,3)+`<path d="M-26 30Q-3 26-3 12h6Q3 26 26 30Q10 30 3 26L15 34L2 29L0 40L-3 29L-16 34L-6 26Z" fill="currentColor"/>`;
const menu=[['tree','Arbre'],['people','Famille'],['atlas','Atlas'],['clock','Chronologie'],['book','Album'],['file','Archives']];
$('#nav').innerHTML=menu.map(([i,l],n)=>`<button data-nav="${n}">${ic(i)}${l}</button>`).join('');
// Cool tones on Gérard's side, warm tones on Chantal's side. The same palette as the engravings.
const color=['','#f3cf86','#6ea6cf','#dd9a4e','#5f9ed0','#8fd1d6','#eeb24a','#dd8459'];
const pics={4:'0-1',8:'3-0',9:'2-2'}, initials=p=>[p.given[0],p.surname[0]].join(''),img=(src,alt,att='')=>`<img src="${lite[src]||images[src]}" alt="${e(alt)}" decoding="async" ${att}>`;
const avatar=p=>`<span class="avatar" style="background:${color[branches[p.id]]}">${pics[p.id]?img(pics[p.id],''):initials(p)}</span>`;
const rel=p=>['','Point de départ',p.id===2?'Père':'Mère',p.id%2?'Grand-mère':'Grand-père',p.id%2?'Arrière-grand-mère':'Arrière-grand-père'][p.generation]||'Génération '+p.generation;
const tag=p=>p.leydinger?'Parents d’Émile à confirmer':p.walter?'Parents de Rose à confirmer':p.breyer?'Filiation d’Yvette à confirmer':p.fragile?'Chronologie incohérente':p.hyp?'Filiation de Liliane à vérifier':p.online?'Arbre en ligne à vérifier':'';
const member=(p,desc='')=>`<button class="member" data-id="${p.id}">${avatar(p)}<span><b>${e(p.id===3||p.id===1?short(p):nameOf(p))}</b><small>${e([desc,desc==='Naissance'?p.born:desc==='Décès'?p.died:dates(p),uncertain(p)?'Piste':''].filter(Boolean).join(' · ')||rel(p))}</small></span>${ic('next')}</button>`;
const ref=k=>{let s=S[k];return `<div class="ref"><b>${k}</b><div>${s.url?`<a href="${e(s.url)}" target="_blank" rel="noopener noreferrer">${e(s.title)} ${ic('external')}</a>`:e(s.title)}${s.url.includes('mail.google')?'<small>Gmail privé · compte du destinataire requis</small>':''}</div></div>`};
const A=$('#modal'), box=$('#dialogwrap'), small=()=>innerWidth<=800;
let tab=0,mode=0,root=1,selected=1,depth=small()?4:6,pistes=true,hist=[],album=0,archive=0;
const allowed=id=>id&&(pistes||!uncertain(P[id]));
function modal(label,content,cls=''){A.className=cls;box.innerHTML=`<div class="mhead line"><h2>${label}</h2><button class="ib" data-act="close" aria-label="Fermer">${ic('x')}</button></div><div class="mbody">${content}</div>`;if(!A.open)A.showModal();A.scrollTop=0}
const fact=(ico,k,desc)=>`<div class="fact">${ic(ico)}<div><small>${e(k)}</small><b>${e(desc)}</b></div></div>`;
function profile(){
 const p=P[selected],pair=[p.father,p.mother].filter(allowed),c=Array.from(kids[selected]||[]),spouses=[...new Set(c.flatMap(i=>[P[i].father,P[i].mother].filter(n=>n&&n!==selected)))],pic=pics[selected];
 let details=[p.baptism?fact('book','Baptême',[p.baptism,p.baptismPlace].filter(Boolean).join(' · ')):'',p.born||p.bp?fact('birth','Naissance',[p.born,p.bp].filter(Boolean).join(' · ')):'',p.died||p.dp?fact('death','Décès',[p.died,p.dp].filter(Boolean).join(' · ')):'',p.occupation?fact('book','Activité',p.occupation):'',...c.filter(i=>P[i].wedding).map(i=>fact('people','Mariage'+(i===7?' · date à vérifier':''),P[i].wedding))].join('');
 let drill=selected!==root&&pair.length;
 $('#profile').innerHTML=`<div class="head"><div class="eyebrow">Génération ${p.generation} · Sosa ${selected}</div>
 <div class="portrait" style="--tone:${color[branches[selected]]}">${pic?img(pic,nameOf(p)):'<b>'+initials(p)+'</b>'}</div>
 <h2>${e(p.id===1?short(p):nameOf(p))}</h2><small>${rel(p)}${selected===4?' · dit Willy':selected===5?' · dite Yvette':''}</small></div>
 <div class="body">
 ${tag(p)?`<div class="alert">${tag(p)}${p.leydinger?' · Le lien entre Émile et le couple Leydinger et Mohr repose sur les tables et l’index du mariage de 1928.'+([768,769,1536,1537,1538,1539,3072,3073,3074,3075].includes(p.id)?' Le baptême de 1750 porte le prénom Magdelaine au lieu de Marguerite pour la mère de Pierre.':''):p.walter?' · La recherche par les parents retrouve le mariage de 1928. Leur identité complète reste à vérifier sur l’acte.':p.breyer?' · L’index de MyHeritage concorde avec le fichier Insee. Il manque le texte de l’acte d’Yvette.'+(p.saar?' Le mariage de Guillaume doit aussi confirmer ses propres parents.':'')+(p.online?' Certaines données de cette fiche proviennent de relevés généalogiques.':''):p.fragile?' · Le mariage attribué à Mayeten vers 1560 la ferait se marier vers dix ans.':p.hyp?' · Toute cette lignée dépend de ses parents présumés.':''}</div>`:''}
 ${details?'<div class="events">'+details+'</div>':''}
 ${selected===6?`<button class="btn wide mt" data-act="story">Merlebach, avril 1962 ${ic('arrow')}</button>`:''}
 ${pair.length?`<div class="group"><div class="hint">${([5,7,10,12,13,46,179,192,384].includes(selected)||p.online)?'Parents présumés':'Parents'}</div>${pair.map(i=>member(P[i])).join('')}</div>`:`<p class="sm mt">${p.father||p.mother?'Pistes masquées.':'Parents non identifiés dans les sources réunies.'}</p>`}
 ${drill?`<button class="btn wide" data-center="${selected}">${ic('center')} Explorer cette ascendance</button>`:''}
 ${dossierLinks(selected)}
 ${kinLinks(selected)}
 ${spouses.length?`<div class="group"><div class="hint">${c.some(i=>P[i].wedding)||[6,7].includes(selected)?'Union':'Autre parent'}</div>${spouses.map(i=>member(P[i])).join('')}</div>`:''}
 ${c.length?`<div class="group"><div class="hint">Vers Nicolas</div>${c.map(i=>member(P[i])).join('')}<button class="under mt" data-act="path">Voir le chemin complet ${ic('arrow')}</button></div>`:''}
 ${p.note&&selected!==1?`<p class="sm mt">${e(p.note)}</p>`:''}
 ${gallery.some(r=>r[2]===selected)?`<button data-photos="${selected}" class="under mt">${ic('camera')} Dans l’album</button>`:''}
 ${jobs.map(([title,,ids],i)=>ids.includes(selected)?`<button class="under mt" style="margin-right:12px" data-job="${i}">${ic('book')} ${e(title)}</button>`:'').join('')}
 <button data-source="${selected}" class="pill wide mt">${ic('file')} Consulter les sources (${p.sources.length}) ${ic('next')}</button>
 </div>`;$('#profile').scrollTop=0;
}
function ancestors(id){return paths[id].map((r,i)=>`<h3>${paths[id].length>1?'Chemin '+(i+1):'De Nicolas à '+short(P[id])}</h3>${r.map((v,n)=>member(P[v],'G'+(n+1))).join('')}`).join('')}
function remember(){hist.push([root,selected,mode,depth,pistes]);if(hist.length>80)hist.shift()}
function pick(id,center=false){
 if(!P[id])return;remember();let was=tab;selected=id;if(uncertain(P[id]))pistes=true;
 let path=paths[id].find(r=>r.includes(root)&&(mode||r.length-r.indexOf(root)<=depth));
 if(center||!path){let a=paths[id][0];root=center?id:(mode?1:a[Math.max(0,a.length-3)]);fit(false)}
 A.close(); if(was)go(0);else renderTree();
 if(small()&&!document.body.classList.contains('expanded'))$('#profile').scrollIntoView({block:'start'});else if(!small()&&$('#workspace').getBoundingClientRect().top<0)$('#workspace').scrollIntoView({block:'start'});
}
function sources(n){let p=P[n];modal(e(nameOf(p)),`<p>${e(p.note||'Les références ci-dessous indiquent l’origine de cette fiche.')}</p>${tag(p)?'<p class="alert">'+tag(p)+'</p>':''}<h3 class="mt">Références</h3>${p.sources.map(ref).join('')}<button class="pill mt" data-show="${n}">Voir le chemin depuis Nicolas</button>`)}
function search(){modal('Rechercher',`<label class="find">${ic('search')}<input type="search" id="q" autocomplete="off" placeholder="Nom, lieu, métier, année ou n° Sosa"></label><div id="results"></div>`);$('#q').focus();$('#q').oninput=results;results()}
function results(){
 let q=fold($('#q').value.trim()),a=q.split(/\s+/),all=q?people.filter(p=>a.every(t=>fold([nameOf(p),short(p),p.bp,p.dp,p.born,p.died,p.occupation,p.note,p.id===1?'ingénieur informatique manager':''].join(' ')).includes(t))||String(p.id)===q).sort((a,b)=>Number(String(b.id)===q)-Number(String(a.id)===q)||Number(fold(short(b))===q)-Number(fold(short(a))===q)||Number(fold(nameOf(b)).includes(q))-Number(fold(nameOf(a)).includes(q))):[1,2,3,4,5,6,7].map(i=>P[i]);
 const persons=q?relativeMatches(a):[];
 const passages=q?dossierResults(a):[];
 let proches=family.map((f,i)=>[f,i]).filter(([f])=>q&&a.every(t=>fold(f.flat(Infinity).join(' ')).includes(t)));
 $('#results').innerHTML=`<div class="hint mt">${q?all.length+' fiches · '+persons.length+' proches · '+proches.length+' foyers · '+passages.length+' passages':'Nicolas, ses parents et ses grands-parents'}</div>${proches.map(([f,i])=>`<button class="member" data-family="${i}">${ic('people')}${f[0]} et ${f[1]} · ${f[3].map(x=>x[0]).join(', ')}</button>`).join('')}${all.map(p=>member(p,'N° '+p.id)).join('')}${persons.map(p=>relativeMember(p.id)).join('')}${passages.join('')}${q&&!persons.length&&!all.length&&!proches.length&&!passages.length?'<p class="mt">Essaie un nom plus court ou une autre orthographe.</p>':''}`
}

