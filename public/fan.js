let zoom=1,offX=0,offY=0,turn=0,tilt=0,active3=null;
const fan=$('#fan'),space=$('#space'),stage=$('#stage'),tip=$('#tip'),rad=Math.PI/180;
const pos=(a,r)=>[-Math.cos(a*rad)*r,-Math.sin(a*rad)*r].map(v=>+v.toFixed(3)),arc=(a,b,r)=>`M${pos(a,r)} A${r} ${r} 0 0 1 ${pos(b,r)}`;
const ann=(a,b,r,R)=>arc(a,b,R)+(r?`L${pos(b,r)} A${r} ${r} 0 0 0 ${pos(a,r)}Z`:'L0 0Z');
const tones={1:['#183932'],2:['#214c41'],3:['#874638'],4:['#2d6858','#3d7966','#548a73','#699d85','#7ba691'],5:['#a67435','#b78341','#bc904e'],6:['#39657b','#4a768c','#618ba1'],7:['#b4553a','#bb6043','#c16c50','#c67659','#c97c61']};
function drawFan(){
 let rings=depth-1,r0=rings<4?123:85,step=(512-r0)/rings,slots=[[root]],code='',deco='';
 for(let i=1;i<=rings;i++)slots[i]=slots[i-1].flatMap(n=>n?[P[n].father,P[n].mother].map(k=>allowed(k)?k:null):[null,null]);
 for(let i=0;i<depth;i++){
 let ids=slots[i],w=180/ids.length,r=i===0?0:r0+step*(i-1),R=i===0?r0:r+step;
 ids.forEach((id,j)=>{
 let a=j*w,b=a+w,m=(a+b)/2,d=ann(a,b,r,R),missing=!id,par=i?slots[i-1][j>>1]:0,p=P[id],br=branches[id],colors=tones[br],fill=missing?(par?'#e7e5d9':i%2?'#eeede5':'#f1f0e9'):colors[Math.min(colors.length-1,Math.max(0,i-2))],label='',s=id===selected&&i>0,click=missing?par?id||'gap':'':id;
 if(!i){let main=short(p).split(' ');label=`<text y="${-r0*.43}" fill="#fffbed" font-family="NR" font-size="${Math.min(31,r0*2.35/Math.max(7,main[0].length))}">${e(main[0])}</text><text y="${-r0*.13}" fill="#fffbed" font-size="${Math.min(18,r0*2/Math.max(6,main[1]?.length||1))}">${e(main.slice(1).join(' '))}</text>`}
 else if(!missing&&i<=6){
 let nm=short(p).split(' '),wide=i<=2,rows=i===6?[nm.at(-1)]:nm.length>=2?[nm[0],nm.slice(1).join(' ')]:nm,angle=wide?m-90:(m>90?m-180:m),l=wide?Math.min(r*w*rad*.82,R*1.1):step*.9;
 let size=Math.min(wide?step*.285:step*.25,depth<=4?(i===1?34:i===2?32:29):i===1?27:i===2?24:i===3?19:i===4?17:i===5?15:12,l*1.96/Math.max(...rows.map(n=>n.length),1));
 if(size>=7)label=`<g transform="translate(${pos(m,(R+r)/2)})rotate(${angle})" fill="white" font-size="${size}" font-weight="500">${rows.map((n,k)=>`<text y="${size*(.32+1.12*(k-(rows.length-1)/2))}">${e(n)}</text>`).join('')}</g>`;
 }else if(missing&&par&&i<=5)label=`<g transform="translate(${pos(m,(r+R)/2)})" stroke="#938e7d" stroke-width="2" fill="none"><circle r="13"/><path d="M-6 0H6M0 -6V6"/></g>`;
 code+=`<g ${click?`class="sector" role="button" tabindex="0" ${missing?`data-gap="${par}" data-sex="${j%2}"`:`data-id="${id}"`} aria-label="${missing?'Parent à identifier de '+e(nameOf(P[par])):e(nameOf(p)+' '+dates(p))}"`:''}><path d="${d}" fill="${fill}" stroke="#fffef9" stroke-width="${i>6?1:2.6}"/>${p&&uncertain(p)?`<path d="${d}" fill="url(#hatch)" pointer-events="none"/>`:''}${label}</g>`;
 if(s)deco+=`<path pointer-events="none" d="${d}" fill="none" stroke="#ffca63" stroke-width="5"/>`;
 })}
 let count=depth>=3?4:2;
 for(let j=0;j<count;j++){
 let n=slots[count===4?2:1][j],a=180/count*j,b=a+180/count,col=color[branches[n]]||'#9b8e75';
 let title=n?caps(P[n].surname)||P[n].given:'';
 deco+=`<path id="arc${j}" d="${arc(a+1,b-1,535)}" fill="none"/><path d="${arc(a+.6,b-.6,521)}" fill="none" stroke="${col}" stroke-width="1.5"/><circle cx="${pos(a+.6,521)[0]}" cy="${pos(a+.6,521)[1]}" r="3" fill="${col}"/><text fill="${col}" font-size="17" font-weight="600" letter-spacing="3.6"><textPath href="#arc${j}" startOffset="50%">${e(title.toUpperCase())}</textPath></text>`
 }
 fan.innerHTML=`<svg viewBox="-572 -577 1144 619" text-anchor="middle" aria-label="Éventail de ${e(nameOf(P[root]))}" role="group"><defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><path d="M0 0V10" stroke="white" opacity=".19" stroke-width="4"/></pattern></defs><g id="drawing">${code+deco}</g></svg>`;
}
function renderTree(){
 $('#mode0').className=mode?'':'active';$('#mode1').className=mode?'active':'';
 $('.back').disabled=!hist.length;$('#gens').innerHTML=Array.from({length:mode?17:8},(_,i)=>`<option value="${i+2}" ${(mode?spaceDepth:depth)===i+2?'selected':''}>${i+2} générations</option>`).join('');
 let bar=$('#focusbar');bar.hidden=root===1;bar.innerHTML=`<button data-home>← Nicolas</button><span>Ascendance de ${e(nameOf(P[root]))}</span>`;
 if(root===5&&pistes)bar.innerHTML+='<button class="under" data-branch="183">Suite · de Suzanne aux ancêtres de la 11ᵉ génération →</button>';
 if(root===183)bar.innerHTML+='<button class="under" data-branch="5">← Revenir à Yvette</button><button class="under" data-dossier="bonhomme">Lire le récit des verriers</button>';
 fan.hidden=!!mode;space.hidden=!mode;tip.hidden=true;
 $('#legend').innerHTML=`${mode?'<span>Glisser pour tourner · choisir un point</span>':'<span><i class="sw"></i>À identifier</span><span><i class="sw striped"></i>Lien incertain</span>'}<label><input id="pistes" class="switch" type="checkbox" ${pistes?'checked':''}>Pistes fragiles</label><button data-act="help" aria-label="Lire la légende">${ic('help')}</button>`;
 profile();if(mode)draw3();else drawFan();move();
}
function move(){
 $('#ratio').textContent=Math.round(zoom*100)+' %';
 if(mode){active3?.paint();return}
 let sf=Math.min(fan.clientWidth/1144,fan.clientHeight/619)||1;
 $('#drawing')?.setAttribute('transform',`translate(${offX/sf},${offY/sf+(zoom-1)*250})scale(${zoom})`)
}
function fit(paint=true){zoom=1;offX=offY=turn=tilt=0;if(paint)move()}
function scaleBy(f,x=0,y=0){let prior=zoom;zoom=Math.min(9,Math.max(1,zoom*f));let k=zoom/prior;offX=offX*k+x*(1-k);offY=offY*k+y*(1-k);limit();move()}
function limit(){let x=fan.clientWidth*(zoom-1)/2,y=fan.clientHeight*(zoom-1)/2;offX=Math.max(-x,Math.min(x,offX));offY=Math.max(-y,Math.min(y,offY))}
function hint(ev,id,alt){if(!id&&!alt){tip.hidden=true;return}
 let p=P[id],r=stage.getBoundingClientRect();tip.innerHTML=p?`${e(nameOf(p))}<small>${e([dates(p),p.bp,tag(p)].filter(Boolean).join(' · ')||rel(p))}</small>`:e(alt);tip.hidden=false;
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

