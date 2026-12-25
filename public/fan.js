let fanTop=46,fanHigh=616,zoom=1,offX=0,offY=0,turn=0,tilt=0,active3=null,fanKey='';
const fan=$('#fan'),space=$('#space'),stage=$('#stage'),tip=$('#tip'),rad=Math.PI/180;
// The fan opens downwards: the four children at ground level, each generation one step deeper.
const pos=(a,r)=>[-Math.cos(a*rad)*r,Math.sin(a*rad)*r].map(v=>+v.toFixed(3)),arc=(a,b,r)=>`M${pos(a,r)} A${r} ${r} 0 0 0 ${pos(b,r)}`;
const ann=(a,b,r,R)=>arc(a,b,R)+(r?`L${pos(b,r)} A${r} ${r} 0 0 1 ${pos(a,r)}Z`:'L0 0Z');
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(hex,t)=>rgb(hex).map((v,i)=>Math.round(v*(1-t)+[10,23,36][i]*t));
// Colours sink into the ground as the generations go back in time.
const strata=(hex,i)=>mix(hex,[0,.06,.12,.3,.43,.54,.63,.7][Math.min(7,i)]);
const inkOn=c=>c[0]*.299+c[1]*.587+c[2]*.114>118?'#081420':'#f2f6fa';
function medianYear(ids){
 const years=ids.filter(Boolean).map(id=>+yr(P[id].born)).filter(Boolean).sort((a,b)=>a-b);
 return years.length?years[years.length>>1]:'';
}
/* Above the ground: the four children as foliage, their own children as new leaves at the edge. */
function crown(C){
 const up=(a,r)=>[-Math.cos(a*rad)*r,-Math.sin(a*rad)*r].map(v=>+v.toFixed(2)),turnTo=m=>m>90?m-180:m;
 // A wedge whose outer edge swells into n lobes.
 const leaf=(a,b,r,R,n)=>{let d=`M${up(a,r)}L${up(a,R)}`;for(let k=1;k<=n;k++){const s=(1.12*R*Math.sin((b-a)/n/2*rad)).toFixed(2);d+=`A${s} ${s} 0 0 1 ${up(a+(b-a)*k/n,R)}`}return d+(r?`L${up(b,r)}A${r} ${r} 0 0 0 ${up(a,r)}Z`:'Z')};
 const plate=(n,label,d,fill,m,r,size,name)=>`<g class="sector" role="button" tabindex="0" data-family="${n}" aria-label="${e(label)}"><path d="${d}" fill="${fill}" stroke="#0a1724" stroke-width="2.5"/><g class="big" fill="#081420" font-size="${size.toFixed(1)}" transform="translate(${up(m,r)})rotate(${turnTo(m)})"><text y="${(size*.33).toFixed(1)}">${name}</text></g></g>`;
 return kinOrder.map((n,j)=>{const [name,,job,kids]=family[n],a=j*45,w=Math.min(22,45/Math.max(1,kids.length)),from=a+22.5-w*kids.length/2,r=C*1.12,R=C*1.62;
  return kids.map(([kid],k)=>{const s=from+k*w;return `<path d="M${up(s+w/2,C*.9)}L${up(s+w/2,r+4)}" stroke="#f3cf86" stroke-width="${(C*.035).toFixed(1)}"/>`+plate(n,kid+', enfant '+ofName(name),leaf(s,s+w,r,R,1),'#fbe9c2',s+w/2,(r+R)/2+C*.02,Math.min(C*.16,C/kid.length),kid)}).join('')
   +plate(n,name+', '+job,leaf(a,a+45,0,C,3),'#f3cf86',a+22.5,C*.62,C*.185,name)}).join('');
}
/* Above the ground, for anyone but the four children: descendants up to them, like a trunk between its side shoots. */
let rising=true;
const heirsShown=()=>rising&&root!==1;
function heirs(from){
 const line=[...paths[root].reduce((a,b)=>b.length<a.length?b:a)].reverse(),n=line.length-1;
 const step=Math.min(62,(505-from)/n),up=(a,r)=>[-Math.cos(a*rad)*r,-Math.sin(a*rad)*r].map(v=>+v.toFixed(2));
 const wedge=(a,b,r,R)=>`M${up(a,r)}L${up(a,R)}A${R} ${R} 0 0 1 ${up(b,R)}L${up(b,r)}A${r} ${r} 0 0 0 ${up(a,r)}Z`;
 const leaves=(id,left)=>left?Math.max(1,childrenOf(id).reduce((s,k)=>s+leaves(k,left-1),0)):1;
 const rings=Array.from({length:n},()=>'');let mark='';
 const place=(id,a,b,i)=>{
  const direct=id===line[i],p=kinName(id),r=from+(i-1)*step,R=r+step,m=(a+b)/2,w=b-a,chord=(r+R)*rad*w/2;
  const tone=id===1?[243,207,134]:direct?strata(color[branches[id]],0):strata(color[branches[P[id]?id:familyTrail.get(id).anchor]],4),name=id===1?'La fratrie':short(p),first=id===1?name:p.given.split(' ')[0]||name;
  const along=t=>Math.min(26,step*.5,Math.min(chord*.86,R*1.25)*2.1/t.length),across=Math.min(15,chord*.75,step*1.8/first.length);
  const [size,text,flat]=along(name)>=Math.max(9,across)?[along(name),name,true]:along(first)>=across?[along(first),first,true]:[across,first,false];
  rings[i-1]+=`<g class="sector" role="button" tabindex="0" ${P[id]?'data-id':'data-relative'}="${id}" aria-label="${e(name+(id===1?'':' '+dates(p)))}"><path d="${wedge(a,b,r,R)}" fill="rgb(${tone})" stroke="#0a1724" stroke-width="${w<3?.8:2}"/>${size>=8?`<g class="big" fill="${inkOn(tone)}" font-size="${size.toFixed(1)}" transform="translate(${up(m,(r+R)/2)})rotate(${flat?m-90:m>90?m-180:m})"><text y="${(size*.34).toFixed(1)}">${e(text)}</text></g>`:''}</g>`;
  if(id===selected)mark=`<path pointer-events="none" d="${wedge(a,b,r,R)}" fill="none" stroke="#fff3d6" stroke-width="4"/>`;
  if(i<n&&id!==1)spread(id,a,b,i+1);
 };
 // The direct line keeps the middle. Its brothers and sisters share what is left on both sides.
 const spread=(id,a,b,i)=>{
  const all=childrenOf(id),main=id===line[i-1]?line[i]:0,rest=all.filter(k=>k!==main),wide=b-a;
  const keep=main?(rest.length?wide*(wide>60?.72:.84):wide):0;
  const share=(list,from,to)=>{const total=list.reduce((s,k)=>s+leaves(k,n-i),0);let at=from;for(const k of list)place(k,at,at+=leaves(k,n-i)/total*(to-from),i)};
  if(!main)return share(rest,a,b);
  const half=Math.ceil(rest.length/2),side=(wide-keep)/2;
  share(rest.slice(0,half),a,a+side);place(main,a+side,b-side,i);share(rest.slice(half),b-side,b);
 };
 spread(root,14,166,1);
 return {code:rings.map((g,i)=>`<g class="ring heirs" style="--i:${i+1}">${g}</g>`).join(''),mark,reach:from+n*step};
}
function drawFan(){
 let rings=root===1?depth-1:Math.min(depth-1,Math.max(2,levels(root,parentsOf).length+1)),phone=stage.clientWidth<620,top=root===1,C=phone?196:rings<4?150:138,reach=top?C*1.77:0,r0=top?0:rings<4?123:85,step=(512-r0)/rings,slots=[[root]],code='',deco='';
 const sky=heirsShown()?heirs(r0):null;
 fanTop=top?Math.round(reach)+10:sky?Math.round(sky.reach)+12:46;fanHigh=fanTop+570;stage.style.setProperty('--fan',fanHigh);
 for(let i=1;i<=rings;i++)slots[i]=slots[i-1].flatMap(n=>n?[P[n].father,P[n].mother].map(k=>allowed(k)?k:null):[null,null]);
 for(let i=0;i<=rings;i++){
 let ids=slots[i],w=180/ids.length,r=i===0?0:r0+step*(i-1),R=i===0?r0:r+step;
 code+=`<g class="ring" style="--i:${i}">`;
 if(!i&&top){code+=`<g class="crown">${crown(C)}</g></g>`;continue}
 ids.forEach((id,j)=>{
 let a=j*w,b=a+w,m=(a+b)/2,d=ann(a,b,r,R),missing=!id,par=i?slots[i-1][j>>1]:0,p=P[id],tone=missing?null:strata(color[branches[id]],i),fill=missing?(par?'#132638':'#0d1c2b'):`rgb(${tone})`,ink=tone?inkOn(tone):'',label='',s=id===selected&&i>0,click=missing?par?id||'gap':'':id;
 if(!i){let main=short(p).split(' ');label=`<g fill="#081420"><text y="${r0*.42}" class="big" font-size="${Math.min(36,r0*2.7/Math.max(7,main[0].length))}">${e(main[0])}</text><text y="${r0*.66}" font-size="${Math.min(18,r0*2/Math.max(6,main[1]?.length||1))}" font-weight="500">${e(main.slice(1).join(' '))}</text></g>`}
 else if(!missing&&i<=6){
 let nm=short(p).split(' '),wide=i<=2,rows=i===6?[nm.at(-1)]:nm.length>=2?[nm[0],nm.slice(1).join(' ')]:nm,angle=wide?90-m:(m>90?180-m:-m),l=wide?r?Math.min((r*.75+R*.25)*w*rad*.86,R*1.1):R*.9:step*.9;
 let size=Math.min(wide?step*.32:step*.28,depth<=4?(i===1?38:i===2?35:32):i===1?30:i===2?27:i===3?21:i===4?19:i===5?16:13,l*2.3/Math.max(...rows.map(n=>n.length),1),wide?99:(r+R)/2*w*rad*.9/rows.length);
 if(size>=7)label=`<g class="big" transform="translate(${pos(m,r?(R+r)/2:R*.6)})rotate(${angle})" fill="${ink}" font-size="${size}">${rows.map((n,k)=>`<text y="${size*(.34+1.04*(k-(rows.length-1)/2))}">${e(n)}</text>`).join('')}</g>`;
 }else if(missing&&par&&i<=5)label=`<g transform="translate(${pos(m,(r+R)/2)})" stroke="#7f97ab" stroke-width="1.6" fill="none"><path d="M-6 0H6M0 -6V6"/></g>`;
 code+=`<g ${click?`class="sector" role="button" tabindex="0" ${missing?`data-gap="${par}" data-sex="${j%2}"`:`data-id="${id}"`} aria-label="${missing?'Parent à identifier de '+e(nameOf(P[par])):e(nameOf(p)+' '+dates(p))}"`:''}><path d="${d}" fill="${fill}" stroke="#0a1724" stroke-width="${i>6?.8:2}"/>${p&&uncertain(p)?`<path d="${d}" fill="url(#hatch)" pointer-events="none" ${(p.walter||p.leydinger)?'stroke="#fff" stroke-dasharray="3 4" stroke-width="2"':''}/>`:''}${label}</g>`;
 if(s)deco+=`<path pointer-events="none" d="${d}" fill="none" stroke="#fff3d6" stroke-width="4"/>`;
 });
 code+='</g>';
 // Median birth year of each ring, written along the ground line.
 if(i){const y=medianYear(ids),x=r+step/2;if(y&&x>reach+24&&(!phone||rings<6))deco+=`<text class="rule" x="${x}" y="-12" font-size="${phone?27:16}">${y}</text>`+(phone?'':`<text class="rule soft" x="${-x}" y="-12" font-size="16">G${P[root].generation+i}</text>`)}
 }
 if(sky){code=sky.code+code;deco+=sky.mark}
 let count=depth>=3?4:2;
 for(let j=0;j<count;j++){
 let n=slots[count===4?2:1][j],a=180/count*j,b=a+180/count,col=color[branches[n]]||'#6d8296';
 let title=n?caps(P[n].surname)||P[n].given:'';
 deco+=`<path id="arc${j}" d="${arc(a+1,b-1,547)}" fill="none"/><path d="${arc(a+.8,b-.8,521)}" fill="none" stroke="${col}" stroke-width="2"/><text class="big" fill="${col}" font-size="${phone?30:23}"><textPath href="#arc${j}" startOffset="50%">${e(title)}</textPath></text>`
 }
 const key=[root,depth,pistes,rising].join(),fresh=key!==fanKey&&!document.hidden;fanKey=key;
 fan.innerHTML=`<svg viewBox="-572 ${-fanTop} 1144 ${fanHigh}" text-anchor="middle" aria-label="Éventail de ${e(who(P[root]))}" role="group"><defs><pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><path d="M0 0V9" stroke="#0a1724" opacity=".34" stroke-width="3"/></pattern><radialGradient id="dawn" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="${fanTop}" gradientTransform="scale(${(560/fanTop).toFixed(3)} 1)"><stop stop-color="#f0b84a" stop-opacity=".34"/><stop offset="1" stop-color="#f0b84a" stop-opacity="0"/></radialGradient></defs><g id="drawing" class="${fresh?'reveal':''}">${top||sky?`<rect x="-572" y="${-fanTop}" width="1144" height="${fanTop}" fill="url(#dawn)" pointer-events="none"/>`:''}${code}<path d="M-560 0H560" stroke="#f0b84a" stroke-width="1.5" pointer-events="none"/>${deco}</g></svg>`;
}
function renderTree(){
 $('#mode0').className=mode?'':'active';$('#mode1').className=mode?'active':'';
 $('.back').disabled=!hist.length;$('#gens').innerHTML=Array.from({length:mode?17:8},(_,i)=>`<option value="${i+2}" ${(mode?spaceDepth:depth)===i+2?'selected':''}>${i+2} générations</option>`).join('');
 let bar=$('#focusbar');bar.hidden=root===1;bar.innerHTML=`<div class="trail">${root===1?'':trailTo(root)}</div>`;
 if(root===5&&pistes)bar.innerHTML+='<button class="under" data-branch="183">Branche Bonhomme · 11 générations →</button>';
 if(root===5&&pistes)bar.innerHTML+='<button class="under" data-branch="44">Branche Kupper · 13 générations →</button>';
 if(root===5&&pistes)bar.innerHTML+='<button class="under" data-branch="21">Branche Trunzler · 16 générations possibles →</button>';
 if(root===5&&pistes)bar.innerHTML+='<button class="under" data-branch="41">Les deux sœurs Metzen →</button>';
 if(root===41)bar.innerHTML+='<button class="under" data-branch="5">← Yvette</button><button class="under" data-dossier="sarre" data-section="54">Les deux sœurs Metzen</button>';
 if(root===21&&pistes)bar.innerHTML+='<button class="under" data-branch="5">← Yvette</button><button class="under" data-dossier="sarre">Les Breyer en Sarre</button><button class="under" data-branch="168">Les ancêtres du maître d’école →</button>';
 if(root===21&&pistes)bar.innerHTML+='<button class="under" data-branch="86">Les Forster et les Kurtz →</button>';
 if(root===86)bar.innerHTML+='<button class="under" data-branch="21">← Joséphine</button><button class="under" data-branch="1383">Les verriers et la Saxe →</button><button class="under" data-dossier="sarre" data-section="20">Les deux Catharina</button>';
 if(root===21||root===86)bar.innerHTML+='<button class="under" data-dossier="sarre" data-section="66">Les deux branches Karrenbauer</button><button class="under" data-dossier="sarre" data-section="71">Les pêcheurs de 1572</button>';
 if(root===1383)bar.innerHTML+='<button class="under" data-branch="86">← Les Forster</button><button class="under" data-dossier="sarre" data-section="16">La piste de Lengefeld</button><button class="under" data-show="88512">Les trois chemins vers Asmus</button>';
 if(root===168)bar.innerHTML+='<button class="under" data-branch="21">← Joséphine</button><button class="under" data-dossier="sarre" data-section="9">Le maître d’école</button>';
 if(root===6&&pistes)bar.innerHTML+='<button class="under" data-branch="192">Falck et Téterchen · 10 générations →</button>';
 if(root===192)bar.innerHTML+='<button class="under" data-branch="6">← Lucien</button><button class="under" data-dossier="originesleydinger" data-section="19">Kieffer ou Leydinger</button>';
 if(root===44&&pistes)bar.innerHTML+='<button class="under" data-branch="5">← Yvette</button><button class="under" data-branch="354">Huth et Meyer · jusqu’à la 13ᵉ génération →</button>';
 if(root===354)bar.innerHTML+='<button class="under" data-branch="44">← André Kupper</button><button class="under" data-dossier="siersthal">Les familles du pays de Bitche</button>';
 if(root===6)bar.innerHTML+='<button class="under" data-dossier="originesleydinger" data-section="17">Les parents d’Émile</button><button class="under" data-dossier="parentsrose">Les parents de Rose</button><button class="under" data-dossier="fratries">Les fratries</button>';
 if(root===183)bar.innerHTML+='<button class="under" data-branch="5">← Revenir à Yvette</button><button class="under" data-dossier="bonhomme">Lire le récit des verriers</button>';
 fan.hidden=!!mode;space.hidden=!mode;tip.hidden=true;
 $('#legend').innerHTML=`${mode?'<span>Glisser pour tourner · choisir un point</span>':'<span><i class="sw"></i>À identifier</span><span><i class="sw striped"></i>Lien incertain</span>'}<label><input id="pistes" class="switch" type="checkbox" ${pistes?'checked':''}>Pistes fragiles</label>${mode||root===1?'':`<label><input id="rising" class="switch" type="checkbox" ${rising?'checked':''}>Descendants</label>`}${mode?'':'<button class="under" data-act="print">Imprimer l’éventail</button>'}<button data-act="help" aria-label="Lire la légende">${ic('help')}</button>`;
 profile();if(mode)draw3();else drawFan();move();
}
function move(){
 $('#ratio').textContent=Math.round(zoom*100)+' %';
 if(mode){active3?.paint();return}
 let sf=Math.min(fan.clientWidth/1144,fan.clientHeight/fanHigh)||1;
 $('#drawing')?.setAttribute('transform',`translate(${offX/sf},${offY/sf-(zoom-1)*(fanHigh/2-fanTop)})scale(${zoom})`)
}
function fit(paint=true){zoom=1;offX=offY=turn=tilt=0;if(paint)move()}
function scaleBy(f,x=0,y=0){let prior=zoom;zoom=Math.min(9,Math.max(1,zoom*f));let k=zoom/prior;offX=offX*k+x*(1-k);offY=offY*k+y*(1-k);limit();move()}
function limit(){let x=fan.clientWidth*(zoom-1)/2,y=fan.clientHeight*(zoom-1)/2;offX=Math.max(-x,Math.min(x,offX));offY=Math.max(-y,Math.min(y,offY))}
function hint(ev,id,alt){if(!id&&!alt){tip.hidden=true;return}
 let p=kinName(id),r=stage.getBoundingClientRect();tip.innerHTML=p?`${e(+id===1?FOUR:nameOf(p))}<small>${e(+id===1?'La fratrie':[dates(p),p.bp,P[id]?tag(p):''].filter(Boolean).join(' · ')||(P[id]?rel(p):'Proche'))}</small>`:e(alt);tip.hidden=false;
 tip.style.left=Math.max(6,Math.min(ev.clientX-r.left+12,r.width-tip.offsetWidth-6))+'px';tip.style.top=Math.max(3,ev.clientY-r.top-tip.offsetHeight-9)+'px'}
let pointers=new Map(),drag=false,prevDist;
const distance=()=>{let [a,b]=[...pointers.values()];return Math.hypot(a.x-b.x,a.y-b.y)};
stage.addEventListener('pointerdown',ev=>{if(!pointers.size)drag=false;pointers.set(ev.pointerId,{x:ev.clientX,y:ev.clientY});if(pointers.size===2)prevDist=distance()});
stage.addEventListener('pointermove',ev=>{
 let el=ev.target.closest('.sector'),pt=pointers.get(ev.pointerId);
 if(!pt){if(ev.pointerType==='mouse')hint(ev,mode?active3?.hit(ev):el?.dataset.id,el?.dataset.gap?'Parent à identifier':null);return}
 let x=ev.clientX,y=ev.clientY,dx=x-pt.x,dy=y-pt.y;
 if(!drag&&Math.hypot(dx,dy)<4)return;drag=true;tip.hidden=true;stage.setPointerCapture(ev.pointerId);pointers.set(ev.pointerId,{x,y});
 if(pointers.size===2){let d=distance();scaleBy(d/(prevDist||d));prevDist=d;return}
 if(mode){turn+=dx*.009;tilt=Math.min(1.35,Math.max(-1.35,tilt+dy*.008))}else{offX+=dx;offY+=dy;limit()}move()
});
for(let evt of ['pointerup','pointercancel','pointerleave'])stage.addEventListener(evt,ev=>{pointers.delete(ev.pointerId);tip.hidden=true});
stage.addEventListener('click',ev=>{if(drag&&ev.detail){ev.stopPropagation();return}if(mode){let n=active3?.hit(ev);if(n)pick(n)}},true);
stage.addEventListener('wheel',ev=>{if(!ev.ctrlKey&&!ev.metaKey&&zoom===1&&!mode)return;ev.preventDefault();let r=stage.getBoundingClientRect();scaleBy(Math.exp(-ev.deltaY*.002),ev.clientX-r.left-r.width/2,ev.clientY-r.top-r.height/2)},{passive:false});

