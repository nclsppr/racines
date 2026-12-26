let fanTop=46,fanHigh=616,zoom=1,offX=0,offY=0,turn=0,tilt=0,active3=null,fanKey='',before=null,morphing=0;
const fan=$('#fan'),space=$('#space'),stage=$('#stage'),tip=$('#tip'),rad=Math.PI/180;
/* One drawing for everyone. The person chosen stands at ground level.
   Below, the roots open on the ancestors, one generation per ring. They spread where people have been found.
   Above, a trunk climbs from child to child up to the four children, and the brothers and sisters are its leaves. */
const pos=(a,r)=>[-Math.cos(a*rad)*r,Math.sin(a*rad)*r].map(v=>+v.toFixed(3)),arc=(a,b,r)=>`M${pos(a,r)} A${r} ${r} 0 0 0 ${pos(b,r)}`;
const ann=(a,b,r,R)=>arc(a,b,R)+(r?`L${pos(b,r)} A${r} ${r} 0 0 1 ${pos(a,r)}Z`:'L0 0Z');
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(hex,t)=>rgb(hex).map((v,i)=>Math.round(v*(1-t)+[10,23,36][i]*t));
// Colours sink into the ground as the generations go back in time.
const strata=(hex,i)=>mix(hex,[0,.06,.12,.3,.43,.54,.63,.7][Math.min(7,i)]);
const inkOn=c=>c[0]*.299+c[1]*.587+c[2]*.114>118?'#081420':'#f2f6fa';
function medianYear(ids){
 const years=ids.filter(Boolean).map(id=>+yr(kinName(id).born)).filter(Boolean).sort((a,b)=>a-b);
 return years.length?years[years.length>>1]:'';
}
// The real width of a text in em, measured once the typefaces are there.
const pen=document.createElement('canvas').getContext('2d'),widths=new Map();
function ems(text,big){
 const key=(big?1:0)+text;
 if(!widths.has(key)){pen.font=big?'600 100px Grenze,Georgia,serif':'400 100px Barlow,Arial,sans-serif';widths.set(key,Math.max(.4,pen.measureText(text).width/100))}
 return widths.get(key);
}
const typefaces=['600 100px Grenze','400 100px Barlow'],lettered=()=>typefaces.every(f=>document.fonts.check(f));
let rough=false;
Promise.all(typefaces.map(f=>document.fonts.load(f))).then(()=>{widths.clear();if(rough&&!tab&&!mode){rough=false;drawFan();move()}},()=>{});
const link=id=>P[id]?`data-id="${id}"`:`data-relative="${id}"`;
const firstOf=id=>{const p=kinName(id);return {4:'Willy',5:'Yvette'}[id]||p.given.split(' ')[0]||caps(p.surname||'?')};
const spoken=id=>nameOf(kinName(id))+' '+dates(kinName(id));
// Years and age, from the full writing to the shortest.
function whens(p){
 const full=dates(p).replace('· environ ','· ~'),bare=full.replace(/entre (\d{4}) et \d{4}/g,'$1').replace(/(vers |avant |après |[a-zûé]+ )+(?=\d{4})/g,'');
 return [...new Set([full,bare,bare.split(' · ')[0]])].filter(Boolean);
}
// Father first. Relatives keep their parents as links.
function couple(id){
 if(P[id])return [P[id].father,P[id].mother].map(n=>allowed(n)?n:null);
 const all=linked(id,'Parents'),father=all.find(n=>!femaleOf(n));
 return [father,all.find(n=>n!==father)].map(n=>n||null);
}
/* Foliage: one lobed sector per child, their own children as new leaves at the edge. Leaves too thin to read become a single one. */
function foliage(C,items,open=180,least=0){
 const up=(a,r)=>[-Math.cos(a*rad)*r,-Math.sin(a*rad)*r].map(v=>+v.toFixed(2)),turnTo=m=>m>90?m-180:m,S=open/items.length,start=90-open/2;
 // A wedge whose outer edge swells into n lobes.
 const leaf=(a,b,r,R,n)=>{let d=`M${up(a,r)}L${up(a,R)}`;for(let k=1;k<=n;k++){const s=(1.12*R*Math.sin((b-a)/n/2*rad)).toFixed(2);d+=`A${s} ${s} 0 0 1 ${up(a+(b-a)*k/n,R)}`}return d+(r?`L${up(b,r)}A${r} ${r} 0 0 0 ${up(a,r)}Z`:'Z')};
 const plate=(o,d,fill,m,r,size,flat,lines=[o.name])=>`<g class="sector" role="button" tabindex="0" ${o.key} aria-label="${e(o.label)}"><path d="${d}" fill="${fill}" stroke="#0a1724" stroke-width="2.5"/><g class="big" fill="${o.ink||'#081420'}" font-size="${size.toFixed(1)}" transform="translate(${up(m,r)})rotate(${flat?m-90:turnTo(m)})">${lines.map((x,k)=>`<text y="${(size*(.33+.95*(k-(lines.length-1)/2))).toFixed(1)}">${e(x)}</text>`).join('')}</g></g>`;
 // The largest writing between the point of the petal, too narrow, and its edge. A double name may take two lines.
 const write=(name,s)=>[[name],name.split(/(?<=-)/)].map(lines=>{const long=Math.max(...lines.map(x=>ems(x,1)));return {lines,long,size:Math.min(C*.185,C*.76/long,.97*C*s/(.92+.95*(lines.length-1)+s*long))}}).reduce((a,b)=>b.size>a.size*1.06?b:a);
 const print=(kid,w)=>Math.min(C*.16,C*.45/ems(kid.name,1),C*1.37*w*rad*.8);
 return items.map((o,j)=>{const a=start+j*S,m=a+S/2;let kids=o.kids||[];
  if(kids.some(kid=>print(kid,Math.min(22,S/kids.length))<least))kids=[{name:'+'+kids.length,key:`data-more="${o.id}"`,label:`Les ${kids.length} enfants ${ofName(o.name)}`,fill:kids[0].fill,ink:kids[0].ink}];
  const w=Math.min(22,S/Math.max(1,kids.length)),from=m-w*kids.length/2,r=C*1.12,R=C*1.62,flat=S>75,{lines,long,size}=write(o.name,S*rad);
  return kids.map((kid,k)=>{const s=from+k*w;return `<path d="M${up(s+w/2,C*.9)}L${up(s+w/2,r+4)}" stroke="${o.fill||'#f3cf86'}" stroke-width="${(C*.035).toFixed(1)}"/>`+plate(kid,leaf(s,s+w,r,R,1),kid.fill||'#fbe9c2',s+w/2,(r+R)/2+C*.02,print(kid,w))}).join('')
   +plate(o,leaf(a,a+S,0,C,Math.max(1,Math.min(3,Math.round(S/15)))),o.fill||'#f3cf86',m,flat?C*.55:Math.max(C*.6,(.92+.95*(lines.length-1))*size/S/rad+long*size/2),size,flat,lines)}).join('');
}
const theFour=()=>kinOrder.map(n=>{const [name,,job,kids]=family[n],to=root===1?`data-family="${n}"`:'data-id="1"';
 return {name,key:to,label:root===1?name+', '+job:name+', revenir à toute la famille',kids:kids.map(([kid])=>({name:kid,key:to,label:kid+', enfant '+ofName(name)}))}});
const sprig=(id,i)=>{const c=strata(toneOf(id),i);return {name:firstOf(id),key:link(id),label:spoken(id),fill:`rgb(${c})`,ink:inkOn(c)}};
// The trunk follows our own line. For anyone else it follows the longest descent, and stops where two generations are left.
function trunkLine(id){
 if(P[id])return [...pathFor(id)].reverse().slice(1,-1);
 for(let line=[],n=id;;){
  const [next,below]=childrenOf(n).map(k=>[k,levels(k,childrenOf).length]).sort((a,b)=>b[1]-a[1])[0]||[];
  if(!(below>1))return line;
  line.push(n=next);
 }
}
const halves={trunk:true,roots:true};
/* Leaves of one side of the trunk, tier by tier. A brother alone on his twig also shows his children. */
function twigs(list,tiers,room,phone){
 const long=(id,small)=>ems(firstOf(id),1)*(small?phone?9.5:10.5:phone?11:12.5)+(phone?21:27),MORE=phone?25:30,out=[];
 if(list.length<=tiers)for(const id of list){
  const twig=[{id,long:Math.min(room,long(id))}],kids=childrenOf(id);let left=room-twig[0].long;
  kids.forEach((k,i)=>{if(left<0)return;const l=long(k,true),last=i===kids.length-1;
   if(l+(last?0:MORE)<=left){twig.push({id:k,long:l,small:true});left-=l}else{if(left>=MORE)twig.push({more:kids.length-i,of:id,long:MORE,small:true});left=-1}});
  out.push(twig);
 }else for(let t=0,i=0;t<tiers&&i<list.length;t++){
  const twig=[];let left=room;
  while(i<list.length){
   const rest=t===tiers-1&&i<list.length-1?MORE:0,l=twig.length?long(list[i]):Math.min(room-rest,long(list[i]));
   if(twig.length&&l+rest>left){if(t===tiers-1)twig.push({more:list.length-i,long:MORE});break}
   twig.push({id:list[i++],long:l});left-=l;
  }
  out.push(twig);
 }
 return out;
}
/* Heights in real pixels, so that names stay readable on a phone. The trunk and the fan share the height of the window. */
function measure(line,rows,rings,top,W,phone){
 const room=document.body.classList.contains('expanded')?stage.clientHeight:Math.max(phone?430:520,innerHeight-stage.offsetTop-(phone?160:22));
 const n=line.length,r0=phone?54:76,strip=!n?0:phone?3:16,max=phone?n<4?3:n<7?2:1:n<3?4:n<5?3:n<8?2:1;
 let R=rings?Math.min(phone?Math.min(W*.455,W/2-19):W*.46,r0+rings*(phone?56:92)):r0,C=!top?0:phone?Math.min(W*.275,62+Math.max(0,top-5)*6):Math.min(160,98+Math.max(0,top-6)*10);
 const wanted=C,spread=c=>Math.sqrt(Math.max(0,(c*1.78)**2-(W/2-(phone?98:134))**2));
 const w0=r0,w1=r0*(phone?.92:.84),wide=k=>W/2-(w0+(w1-w0)*k/Math.max(1,n))-(phone?5:10);
 const sides=rows.map((list,k)=>{const half=k%2?list.length>>1:Math.ceil(list.length/2);let t=1;
  while(t<max&&[list.slice(0,half),list.slice(half)].some(s=>twigs(s,t,wide(k),phone).flat().some(o=>o.more||0)))t++;
  return [list.slice(0,half),list.slice(half)].map(s=>twigs(s,t,wide(k),phone))});
 const tier=phone?21:24,dated=phone?29:30,need=sides.map(s=>Math.max(s[0].length,s[1].length)*tier+3),tall=phone?30:35,low=phone?21:n>13?22:25;
 const sum=h=>need.reduce((s,v)=>s+Math.max(h,v),0),above=(h,c)=>strip+sum(h)+(n?phone?7:12:0)+Math.max(c*1.78+3,spread(c)&&spread(c)+(phone?84:112)),floor=phone?84:124;
 const total=(h,c,q)=>Math.max(floor,above(h,c))+q+(phone?22:28);
 let h=tall;
 const least=rings?Math.min(R,Math.max(r0+rings*(phone?33:44),phone?R*.92:Math.min(W*.33,room*.47))):R,over=()=>total(h,C,R)-room,crop=low=>{while(C>low*wanted/(phone?62:98)&&over()>0)C-=1};
 if(over()>0)R=Math.max(least+(R-least)*.4,R-over());
 crop(phone?56:84);
 if(over()>0)R=Math.max(least,R-over());
 while(n&&h>low&&over()>0)h-=.5;
 crop(phone?50:76);
 const y=[strip];need.forEach(v=>y.push(y.at(-1)+Math.max(h,v)));
 return {R,C,r0,w0,w1,y,sides,dated:h>=dated,U:Math.max(floor,above(h,C)),D:R+(phone?22:28)};
}
/* Above the ground: the trunk, its leaves, then the foliage. All sizes come in pixels and are scaled by u. */
function drawTrunk(line,g,u,phone){
 const n=line.length,H=g.y[n],f=v=>+(v*u).toFixed(2),w=y=>g.w0+(g.w1-g.w0)*Math.max(0,y)/Math.max(1,H),lift=phone?3:5,bump=phone?1.5:3;
 const longest=Math.max(1,...g.sides.flat(2).map(twig=>twig.reduce((s,o)=>s+o.long,0))),slope=Math.min(phone?7:8,Math.atan((phone?14:28)/longest)/rad);
 let code='';
 g.sides.forEach((pairOf,k)=>{const yb=g.y[k],yt=g.y[k+1];
  pairOf.forEach((tiers,s)=>{const dir=s?1:-1,reachable=Math.min(32,(yt-yb)/Math.max(1,tiers.length));
   tiers.forEach((twig,t)=>{
    const middle=yb+(yt-yb)*(tiers.length-t-.5)/tiers.length,x=w(middle)-2,y=middle-(phone?4:6);let at=phone?4:7,inner='';
    twig.forEach((o,q)=>{
     const h=o.small?phone?15:18:phone?18:22,l=o.long-3,tone=strata(toneOf(o.id||o.of||line[k]),o.more?6:o.id&&P[o.id]?1:o.small?5:4),name=o.id?firstOf(o.id):'+'+o.more,size=Math.min(o.small?phone?9.5:10.5:phone?11:12.5,(o.long-(phone?14:18))/ems(name,1));
     const d=`M0 0C${f(dir*l*.1)} ${f(-h*.64)} ${f(dir*l*.64)} ${f(-h*.68)} ${f(dir*l)} ${f(-h*.05)}C${f(dir*l*.74)} ${f(h*.55)} ${f(dir*l*.14)} ${f(h*.6)} 0 0Z`;
     const act=o.id?link(o.id):`data-more="${o.of||(k?line[k-1]:root)}"`,label=o.id?spoken(o.id):o.more+' autres enfants';
     inner+=`<g transform="translate(${f(dir*at)},0)"><g class="sprout" style="--i:${k+q}"><g class="sector" role="button" tabindex="0" ${act} aria-label="${e(label)}"><rect x="${f(dir>0?-2:-o.long)}" y="${f(-reachable/2)}" width="${f(o.long+2)}" height="${f(reachable)}" fill="transparent"/><path d="${d}" fill="rgb(${tone})" stroke="#0a1724" stroke-width="${f(1)}"/><text class="big" x="${f(dir*l*.5)}" y="${f(size*.31)}" fill="${inkOn(tone)}" font-size="${f(size)}">${e(name)}</text></g></g></g>`;
     at+=o.long;
    });
    const last=twig.at(-1),reach=at-last.long+4;
    code+=`<g transform="translate(${f(dir*x)},${f(-y)})rotate(${(-dir*slope).toFixed(2)})"><path d="M0 0H${f(dir*reach)}" stroke="#b98a3c" stroke-width="${f(1.6)}" class="twig"/>${inner}</g>`;
   });
  });
 });
 line.forEach((id,k)=>{
  const p=kinName(id),yb=g.y[k]-(k?0:g.y[0]),yt=g.y[k+1],mid=(yb+yt)/2,tone=strata(toneOf(id),0),name=short(p);
  const under=whens(p).find(s=>ems(s)*(phone?9:10)<=w(mid)*2-12)||whens(p).at(-1)||'';
  const side=y=>w(y)+bump,d=`M${f(-side(yb))} ${f(-yb)}Q${f(-w(mid)+bump*.6)} ${f(-mid)} ${f(-side(yt))} ${f(-yt)}Q0 ${f(-yt-lift*2)} ${f(side(yt))} ${f(-yt)}Q${f(w(mid)-bump*.6)} ${f(-mid)} ${f(side(yb))} ${f(-yb)}${k?`Q0 ${f(-yb-lift*2)} ${f(-side(yb))} ${f(-yb)}`:''}Z`;
  const wide=w(mid)*2-12,two=under&&g.dated,h=yt-yb,size=Math.min(phone?12.5:two?h*.43:15,15,wide/ems(name,1)),small=Math.min(phone?9.5:Math.max(9.5,h*.315),11,wide/ems(under||' ')),c=mid+lift*.8+(k?0:g.y[0]*.2);
  code+=`<g class="sector" role="button" tabindex="0" ${link(id)} aria-label="${e(spoken(id))}"><path d="${d}" fill="rgb(${tone})" stroke="#0a1724" stroke-width="${f(1.5)}"/>${P[id]&&uncertain(p)?`<path d="${d}" fill="url(#hatch)" pointer-events="none" opacity=".4"/>`:''}<text class="big" y="${f(-c+(two?-size*.12:size*.33))}" fill="${inkOn(tone)}" font-size="${f(size)}">${e(name)}</text>${two?`<text y="${f(-c+size*.12+small*.95)}" fill="${inkOn(tone)}" opacity=".78" font-size="${f(small)}">${e(under)}</text>`:''}</g>`;
 });
 return code;
}
/* A name in its sector, along the ring or along the radius: whichever reads larger. Years and age follow when there is room. */
function inscribe(p,i,[a,b,r,R],key,top,u,phone,ink){
 const w=(b-a)*rad,m=(a+b)/2,step=R-r,mid=r?(r+R)/2:R*.6,nm=short(p).split(' '),plain=top&&i===6?[nm.at(-1)]:nm.length>=2?[nm[0],nm.slice(1).join(' ')]:nm;
 const cap=top?depth<=4?i===1?38:i===2?35:32:[30,27,21,19,16,13][i-1]:([19,17,15.5,14,12.5,11][i-1]||10)*u;
 let s=0,names,flat;
 for(const lines of [plain,plain.flatMap(n=>n.split(/(?<=-)/))])for(const along of i>2?[false,true]:[true]){
  const n=lines.length;let size=Math.min(cap,step*(along?.64:.56)/Math.max(2,n),along?cap:mid*w*.86/n);
  for(let k=0;k<n*3;k++)size=Math.min(size,(along?r?(mid+size*(k%n-n/2+.5))*w*.88:R*.82:step*.88)/ems(lines[k%n],1));
  if(size>s*1.06)s=size,names=lines,flat=along;
 }
 if(s<(top?7:7*u))return '';
 const n=names.length,round=flat&&r;let when='',small=0;
 if(!top){
  small=Math.max((phone?8.2:9)*u,Math.min(11.5*u,s*.68));
  const tight=Math.min(s,((flat?step*.88:mid*w*.94)-small*1.2)/(1.04*n));
  if(tight>=Math.min(s,(phone?9.5:11)*u))when=whens(p).find(x=>ems(x)*small<=(round?(mid+tight*.52*n)*w*.9:step*.9))||'';
  if(when)s=tight;
 }
 const tall=s*1.04*n+(when?small*1.2:0),rows=names.map((x,k)=>[x,s,-tall/2+s*(.86+1.04*k),'class="big"']);
 if(when)rows.push([when,small,tall/2-small*.22,'opacity=".8"']);
 return `<g class="word" fill="${ink}"${round?'':` transform="translate(${pos(m,mid)})rotate(${flat?90-m:m>90?180-m:-m})"`}>${rows.map(([x,size,y,look],k)=>round?`<path id="${key}-${k}" d="${arc(a,b,mid+y)}" fill="none"/><text ${look} font-size="${size.toFixed(1)}"><textPath href="#${key}-${k}" startOffset="50%">${e(x)}</textPath></text>`:`<text ${look} font-size="${size.toFixed(1)}" y="${y.toFixed(1)}">${e(x)}</text>`).join('')}</g>`;
}
// Rootlets: this line goes on beyond the last ring. The more people it holds, the thicker the tuft.
function hairs(id,i,[a,b,R],u,phone){
 const rows=levels(id,parentsOf),many=rows.reduce((s,x)=>s+x.length,0),room=(b-a)*rad*R/u,n=Math.max(1,Math.min(5,Math.round(Math.log2(many+1)),Math.floor(room/5))),tall=(phone?6:8)+Math.min(6,rows.length*.8),gap=Math.min(phone?7:9,room/(n+.6))*u/R/rad,m=(a+b)/2;
 return `<path class="word" pointer-events="none" fill="none" stroke="rgb(${strata(toneOf(id),Math.max(0,i-2))})" stroke-width="${(1.5*u).toFixed(1)}" stroke-linecap="round" d="${Array.from({length:n},(_,k)=>{const x=k-(n-1)/2,t=m+x*gap,l=tall*(1-Math.abs(x)*.14);return `M${pos(t,R)}Q${pos(t+gap*x*.1,R+l*.6*u)} ${pos(t+gap*x*.34+gap*.18,R+l*u)}`}).join('')}"/>`;
}
// A bud where a parent is still to be found: 0 father, 1 mother, 2 both.
const missingOne=['Père','Mère','Parents'];
function bud(id,sex,[a,b],R,u,phone,alone){
 const m=(a+b)/2,s=Math.max(2.5,Math.min(phone?7:8.5,(b-a)*rad*R/u/2-.5)),[x,y]=pos(m,R+(s+4)*u),k=v=>(v*u).toFixed(1);
 return `<g class="sector bud word" role="button" tabindex="0" data-gap="${id}" data-sex="${sex}" aria-label="${missingOne[sex]} à identifier de ${e(nameOf(P[id]))}" transform="translate(${x},${y})"><path d="M${k(-s)} 0a${k(s)} ${k(s)} 0 1 0 ${k(2*s)} 0a${k(s)} ${k(s)} 0 1 0 ${k(-2*s)} 0Z" fill="#17304a" stroke="#6f8ba3" stroke-width="${k(1.2)}"/>${s<4?'':`<path d="M${k(-s*.45)} 0H${k(s*.45)}M0 ${k(-s*.45)}V${k(s*.45)}" stroke="#d5e2ee" stroke-width="${k(1.4)}" stroke-linecap="round"/>`}<circle r="${k(phone?15:14)}" fill="transparent"/>${alone?`<text x="${k(s+8)}" y="${k(phone?4:4.5)}" font-size="${k(phone?12:13.5)}" fill="#a3b6c8" text-anchor="start">${missingOne[sex]} à identifier</text>`:''}</g>`;
}
/* The angle of each ancestor. Roots grow where people have been found: the more there is to read above someone, the wider the sector.
   A missing parent only keeps the room of a bud. The first view stays even, so that no branch comes before another. */
function shares(slots,r0,step,u,phone){
 const last=slots.length-1,span=slots.map(()=>[]),need=slots.map(()=>[]);
 if(root===1){slots.forEach((row,i)=>row.forEach((n,j)=>span[i][j]=[j*180/row.length,(j+1)*180/row.length]));return span}
 const least=i=>(i<3?phone?58:84:phone?26:36)*u/(r0+step*(i-.5))/rad,bud=i=>Math.min(40,(phone?27:32)*u/(r0+step*(i-1)+13*u)/rad);
 for(let i=last;i;i--)slots[i].forEach((n,j)=>{
  const f=need[i+1]?.[2*j]||0,m=need[i+1]?.[2*j+1]||0;
  need[i][j]=n?Math.max(least(i),f+m+(!f!==!m?bud(i+1):0)):0;
 });
 span[0][0]=[0,180];
 for(let i=1;i<=last;i++)slots[i-1].forEach((n,j)=>{
  const f=need[i][2*j],m=need[i][2*j+1];if(!n||!f&&!m)return;
  const [a,b]=span[i-1][j],w=b-a,k=Math.min(1,w/(f+m)),spare=w-(f+m)*k;
  const cut=f&&m?a+f*k+spare*(.25+.5*f/(f+m)):f?b-Math.min(bud(i),w*.35):a+Math.min(bud(i),w*.35);
  if(f)span[i][2*j]=[a,cut];if(m)span[i][2*j+1]=[cut,b];
 });
 return span;
}
function drawFan(){
 drawnIn=place();rough=!lettered();
 const W=stage.clientWidth||820,u=1144/W,phone=W<620,top=root===1,f=v=>+(v*u).toFixed(2),person=kinName(root);
 const crowned=top||halves.trunk,rooted=top||halves.roots,known=levels(root,parentsOf).length,rings=top?depth-1:rooted?Math.min(depth-1,known):0;
 const line=top||!crowned?[]:trunkLine(root),path=[root,...line],rows=line.map((id,k)=>childrenOf(path[k]).filter(n=>n!==id));
 const items=!crowned?[]:P[root]?theFour():childrenOf(path.at(-1)).map(id=>({id,...sprig(id,0),kids:childrenOf(id).map(k=>sprig(k,2))}));
 const g=top?null:measure(line,rows,rings,items.length,W,phone),C=top?phone?196:rings<4?150:138:g.C*u,r0=top?0:g.r0*u,rim=top?512:g.R*u,step=rings?(rim-r0)/rings:0,rise=top?0:(g.y[line.length]+(line.length?phone?7:12:0))*u,reach=C*1.77;
 fanTop=Math.round(top?reach+10:g.U*u);fanHigh=fanTop+Math.round(top?570:g.D*u);stage.style.setProperty('--fan',fanHigh);
 const baseSosa=sosaFor(root),slots=[[root]];for(let i=1;i<=rings;i++)slots[i]=slots[i-1].flatMap(n=>n?couple(n):[null,null]);
 const span=shares(slots,r0,step,u,phone);
 let code='',deco='';
 for(let i=top?1:0;i<=rings;i++){
  const ids=slots[i],r=i?r0+step*(i-1):0,R=i?r+step:r0;
  code+=`<g class="ring" style="--i:${i}">`;
  ids.forEach((id,j)=>{
   if(!span[i][j])return;
   const sosa=id&&baseSosa?baseSosa*2**i+j:null;
   const [a,b]=span[i][j],w=b-a,m=(a+b)/2,d=ann(a,b,r,R),missing=!id,par=i?slots[i-1][j>>1]:0,p=kinName(id),tone=missing?null:strata(sosa?color[sideOf(sosa)]:toneOf(id),i),fill=missing?(par?'#132638':'#0d1c2b'):`rgb(${tone})`,ink=tone?inkOn(tone):'';
   let label='',more='';
   if(!i){
    const [first,...rest]=short(p).split(' '),last=rest.join(' '),years=[yr(p.born||p.baptism),yr(p.died||p.burial)],when=years[0]&&years[1]?years.join('-'):years[0]||(years[1]?'† '+years[1]:''),q=r0/u;
    label=`<g fill="${ink}" class="word"><text y="${f(q*.36)}" class="big" font-size="${f(Math.min(phone?20:27,q*1.7/(first.length*.47)))}">${e(first)}</text><text y="${f(q*.61)}" font-size="${f(Math.min(phone?12.5:16,q*1.4/(Math.max(1,last.length)*.52)))}" font-weight="500">${e(last)}</text><text y="${f(q*.82)}" font-size="${f(phone?10:12)}" opacity=".78">${when}</text></g>`;
   }else if(!missing)label=i>6&&top?'':inscribe(p,i,[a,b,r,R],`t${i}-${j}`,top,u,phone,ink);
   else if(i===1)label=`<g class="word" transform="translate(${pos(m,(r+R)/2)})rotate(${90-m})" fill="#a3b6c8"><text y="${f(4)}" font-size="${f(phone?11:13)}">${j?'Mère':'Père'} ?</text></g>`;
   else if(par&&i<=5)label=`<g class="word" transform="translate(${pos(m,(r+R)/2)})" stroke="#7f97ab" stroke-width="1.6" fill="none"><path d="M-6 0H6M0 -6V6"/></g>`;
   if(!top){const [x,y]=couple(id);if(i===rings&&(x||y))more=hairs(id,i,[a,b,R],u,phone);else if(P[id]&&!(x&&y))deco+=bud(id,x||y?x?1:0:2,x||y?x?[span[i+1][2*j][1],b]:[a,span[i+1][2*j+1][0]]:[a,b],R,u,phone,!i&&!x&&!y)}
   const unproved=!!(p&&(P[id]?uncertain(p):par&&kinship.get(par)?.get(id)?.possible));
   const act=!missing?link(id)+(sosa?' data-sosa="'+sosa+'"':'')+` aria-label="${e(spoken(id))}${unproved?' · lien à vérifier':''}"`:par&&P[par]?`data-gap="${par}" data-sex="${j%2}" aria-label="Parent à identifier de ${e(nameOf(P[par]))}"`:'';
   code+=`<g ${act?'class="sector" role="button" tabindex="0" '+act:''}><path data-w="${i},${j}" d="${d}" fill="${fill}" stroke="#0a1724" stroke-width="${i>6?.8:2}"/>${unproved?`<path data-w="${i},${j}" d="${d}" fill="url(#hatch)" pointer-events="none" ${(p.walter||p.leydinger)&&i?'stroke="#fff" stroke-dasharray="3 4" stroke-width="2"':''}/>`:''}${more}${label}</g>`;
   if(!i)deco+=`<path data-w="0,0" pointer-events="none" d="${d}" fill="none" stroke="#fff3d6" stroke-width="${f(phone?1.5:2.5)}"/>`;
  });
  code+='</g>';
  // First view only. Median birth year of each ring, written along the ground line.
  if(i&&top){const y=medianYear(ids),x=r+step/2;if(y&&x>reach+24&&(!phone||rings<6))deco+=`<text class="rule word" x="${x.toFixed(1)}" y="-12" font-size="${phone?27:16}">${y}</text>`+(phone?'':`<text class="rule soft" x="${-x}" y="-12" font-size="16">G${i+1}</text>`)}
 }
 // The names of the four families, around the first view.
 if(top&&rings>1)for(let j=0;j<4;j++){
  const n=slots[2][j],a=45*j,b=a+45,col=n?toneOf(n):'#6d8296',title=n?caps(kinName(n).surname||'')||kinName(n).given:'';
  deco+=`<g class="word"><path id="arc${j}" d="${arc(a+1,b-1,rim+35)}" fill="none"/><path d="${arc(a+.8,b-.8,rim+9)}" fill="none" stroke="${col}" stroke-width="2"/><text class="big" fill="${col}" font-size="${phone?30:23}"><textPath href="#arc${j}" startOffset="50%">${e(title)}</textPath></text></g>`;
 }
 const sky=`<g id="trunk"${line.length?' clip-path="url(#growth)"':''}>${line.length?drawTrunk(line,g,u,phone):''}</g>`+(items.length?`<g id="canopy" transform="translate(0,${-rise})"><g class="crown">${foliage(C,items,!line.length?180:P[root]?194:172,P[root]?0:8*u)}</g></g>`:'');
 const now={root,slots,span,r0,step,rise:items.length?rise:0,C,fanTop,line:line.length},state=[root,baseSosa,depth,pistes,halves.trunk,halves.roots].join(),fresh=state!==fanKey&&!document.hidden,from=fresh&&wayBetween(before,now);
 fanKey=state;
 // The view left behind fades under the new one.
 const ghost=from?[...fan.querySelectorAll('#scene>.ring')].map(g=>g.innerHTML).join('').replace(/ (class="sector"|data-\w+="[^"]*"|role="button"|tabindex="0"|aria-label="[^"]*")/g,'').replace(/(id="|href="#)t/g,'$1old'):'';
 fan.innerHTML=`<svg viewBox="-572 ${-fanTop} 1144 ${fanHigh}" text-anchor="middle" aria-label="${e(top?'Éventail de la famille':'Arbre de '+who(person)+', ses ancêtres en bas et ses descendants en haut')}" role="group"><defs><pattern id="hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><path d="M0 0V9" stroke="#0a1724" opacity=".34" stroke-width="3"/></pattern><radialGradient id="dawn" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="${fanTop}" gradientTransform="scale(${(560/fanTop).toFixed(3)} 1)"><stop stop-color="#f0b84a" stop-opacity=".34"/><stop offset="1" stop-color="#f0b84a" stop-opacity="0"/></radialGradient><clipPath id="growth"><rect x="-572" y="${-fanTop}" width="1144" height="${fanTop+2}"/></clipPath></defs><g id="drawing" class="${fresh?from?'leaves':'reveal leaves':''}"><g id="scene"><rect x="-572" y="${-fanTop}" width="1144" height="${fanTop}" fill="url(#dawn)" pointer-events="none"/>${ghost?`<g class="ghost" aria-hidden="true">${ghost}</g>`:''}${sky}${code}<path d="M-560 0H560" stroke="#f0b84a" stroke-width="1.5" pointer-events="none"/>${deco}</g></g></svg>`;
 if(fresh)grow(before,now,from);
 before=now;
}
/* Moving from one person to another. If one is an ancestor of the other, the wedge chosen opens until it fills the fan. */
function wayBetween(old,now){
 if(!old||old.root===now.root)return null;
 for(const [a,b,down] of [[old,now,true],[now,old,false]])for(let L=1;L<a.slots.length;L++){const J=a.slots[L].indexOf(b.root);if(J>=0)return {down,L,J}}
 return null;
}
function grow(old,now,from){
 cancelAnimationFrame(morphing);
 if(!old||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 const inner=(s,i)=>i<=0?0:s.r0+s.step*(i-1),outer=(s,i)=>i<0?0:i?s.r0+s.step*i:s.r0,scene=$('#scene'),canopy=$('#canopy'),clip=$('#growth rect'),drawing=$('#drawing');
 // Where a sector of the new view stood in the former one. What was not drawn there keeps its place inside its child's sector.
 const stood=(i,j)=>{
  const up=i-from.L,own=up>=0?j>>up:from.J>>-up,at=up>=0?from.J:j;
  if(!from.down&&(up<0||own!==at))return own===at?[0,180]:(up>=0?own<at:at<own)?[0,0]:[180,180];
  const s=from.down?old.span[from.L+i]?.[from.J*2**i+j]:old.span[up]?.[j-from.J*2**up];
  if(s)return s;
  const [A,B]=stood(i-1,j>>1),[a,b]=now.span[i-1][j>>1],k=(B-A)/(b-a);
  return now.span[i][j].map(v=>A+(v-a)*k);
 };
 const cells=from?[...fan.querySelectorAll('#scene>.ring [data-w],#scene>[data-w]')].map(el=>{
  const [i,j]=el.dataset.w.split(',').map(Number),k=from.down?from.L+i:i-from.L;
  return {el,to:[...now.span[i][j],inner(now,i),outer(now,i)],from:[...stood(i,j),inner(old,k),outer(old,k)],end:el.getAttribute('d')};
 }):[];
 const start=performance.now(),time=from?760:620,lerp=(a,b,k)=>a+(b-a)*k;
 drawing.classList.add('moving');
 const frame=t=>{
  const x=Math.min(1,Math.max(0,(t-start)/time)),k=x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
  scene.setAttribute('transform',`translate(0,${lerp(old.fanTop-now.fanTop,0,k).toFixed(2)})`);
  for(const c of cells){const [a,b,r,R]=c.from.map((v,n)=>lerp(v,c.to[n],k));c.el.setAttribute('d',x<1?ann(a,Math.max(b,a+.01),r,Math.max(R,.01)):c.end)}
  const height=lerp(old.rise,now.rise,k);
  canopy?.setAttribute('transform',`translate(0,${-height.toFixed(2)})`+(x<1?`scale(${lerp(old.C/now.C||1,1,k).toFixed(3)})`:''));
  if(now.line){clip.setAttribute('y',x<1?-height:-fanTop);clip.setAttribute('height',(x<1?height:fanTop)+2)}
  if(x<1)morphing=requestAnimationFrame(frame);else{scene.removeAttribute('transform');drawing.classList.remove('moving');$('#scene .ghost')?.remove()}
 };
 frame(start);
 // A page in the background never draws its frames: finish anyway.
 setTimeout(()=>{if(before===now&&drawing.classList.contains('moving')){cancelAnimationFrame(morphing);frame(start+time)}},time+500);
}
// The whole fan in miniature, with the place of the person chosen. It leads back to the four children.
function miniature(){
 const at=P[root]?root:familyTrail.get(root).anchor,line=pathFor(at),RING=8;
 let base='',lit='',a=0,b=180;
 (function walk(id,i,a,b){
  if(!id||i>7)return;
  if(i)base+=`<path d="${ann(a,b,(i-1)*RING,i*RING)}" fill="rgb(${strata(toneOf(id),Math.min(4,i-1))})"/>`;
  const [f,m]=couple(id),c=(a+b)/2;walk(f,i+1,a,c);walk(m,i+1,c,b);
 })(1,0,0,180);
 line.slice(1).forEach((id,k)=>{const c=(a+b)/2;if(P[line[k]].father===id)b=c;else a=c;if(k<7)lit+=`<path d="${ann(a,b,k*RING,(k+1)*RING)}"/>`});
 const m=(a+b)/2,g=line.length-1,[x,y]=pos(m,Math.min(g,7)*RING-RING/2),[x2,y2]=pos(m,7*RING+Math.min(9,(g-7)*2));
 return `<svg viewBox="-68 -24 136 92" aria-hidden="true"><path d="M-21 0A7 7 0 0 1 -19 -11A9 9 0 0 1 -6 -20A9 9 0 0 1 8 -19A9 9 0 0 1 20 -10A7 7 0 0 1 21 0Z" fill="#f3cf86"/>${base}<g fill="#fff3d6">${lit}</g>${g>7?`<path d="M${x} ${y}L${x2} ${y2}" stroke="#fff3d6" stroke-width="1.4"/><circle cx="${x2}" cy="${y2}" r="3.2" fill="#fff3d6"/>`:''}<path d="M-64 0H64" stroke="#f0b84a" stroke-width="1"/></svg><span>Toute la famille</span>`;
}
function renderTree(){
 $('#mode0').className=mode?'':'active';$('#mode1').className=mode?'active':'';
 $('.back').disabled=!hist.length;$('#gens').innerHTML=Array.from({length:mode?17:8},(_,i)=>`<option value="${i+2}" ${(mode?spaceDepth:depth)===i+2?'selected':''}>${i+2} générations</option>`).join('');
 const bar=$('#focusbar'),up=tally(childrenOf),down=tally(parentsOf);
 bar.innerHTML=root===1?'':mode?`<div class="trail">${trailTo(root)}</div>`:up&&down?`<div class="halves" role="group" aria-label="Afficher dans l’arbre">${[['trunk','Ses descendants',up],['roots','Ses ancêtres',down]].map(([half,label,n])=>`<label><input type="checkbox" class="switch" data-half="${half}" ${halves[half]?'checked':''}>${label} <span>${n}</span></label>`).join('')}</div>`:'';bar.hidden=!bar.innerHTML;
 fan.hidden=!!mode;space.hidden=!mode;tip.hidden=true;
 $('#legend').innerHTML=`${mode?'<span>Glisser pour tourner · choisir un point</span>':(root===1?'<span><i class="sw"></i>À identifier</span>':'<span><svg class="sign" viewBox="-9 -9 18 18" aria-hidden="true"><circle r="7.5" fill="#17304a" stroke="#6f8ba3" stroke-width="1.3"/><path d="M-3.4 0H3.4M0 -3.4V3.4" stroke="#d5e2ee" stroke-width="1.5"/></svg>À identifier</span><span><svg class="sign" viewBox="-9 -9 18 18" aria-hidden="true"><path d="M-6 -8Q-7 -2 -5.5 6M0 -8Q-.6 0 .8 8M6 -8Q6.6 -2 5 6" fill="none" stroke="#7fb3dc" stroke-width="1.7" stroke-linecap="round"/></svg>Lignée qui continue</span>')+'<span><i class="sw striped"></i>Lien incertain</span>'}<label><input id="pistes" class="switch" type="checkbox" ${pistes?'checked':''}>Pistes fragiles</label>${mode?'':'<button class="under" data-act="print">Imprimer cette vue</button>'}<button data-act="help" aria-label="Lire la légende">${ic('help')}</button>`;
 const away=root!==1&&!mode,mini=$('#mini'),far=$('#far'),gen=P[root]&&pathFor(root).length;
 mini.hidden=!away;far.hidden=!!mode;far.classList.toggle('guide',root===1);$('#workspace').dataset.title=away?'La famille '+ofName(nameOf(kinName(root))):'La famille de Gérard et Chantal Pieper';
 if(away){mini.innerHTML=miniature();far.innerHTML=!gen?e(bondOf(root).split(/[,.·]/)[0]):gen>3?`<b>${gen-1}</b> générations<br>jusqu’à nous`:rel(P[root])}else far.textContent='Choisis un nom pour voir ses ancêtres et ses descendants.';
 profile();if(mode)draw3();else drawFan();move();
}
// Sizes are in real pixels, so the drawing is measured again when its place changes. A phone hiding its address bar changes nothing.
let drawnIn='';
const place=()=>[stage.clientWidth,document.body.classList.contains('expanded')?stage.clientHeight:stacked()?0:innerHeight].join();
function remeasure(){if(tab||!drawnIn)return;if(mode)active3?.paint();else if(place()!==drawnIn){drawFan();move()}}
new ResizeObserver(remeasure).observe(stage);addEventListener('resize',remeasure);
const tally=next=>levels(root,next).reduce((n,row)=>n+row.length,0);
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
 if(!pt){if(ev.pointerType==='mouse')hint(ev,mode?active3?.hit(ev):el?.dataset.id||el?.dataset.relative,el?.dataset.gap?missingOne[+el.dataset.sex]+' à identifier':el?.dataset.more?'Voir toute la fratrie':null);return}
 let x=ev.clientX,y=ev.clientY,dx=x-pt.x,dy=y-pt.y;
 if(!drag&&Math.hypot(dx,dy)<4)return;drag=true;tip.hidden=true;stage.setPointerCapture(ev.pointerId);pointers.set(ev.pointerId,{x,y});
 if(pointers.size===2){let d=distance();scaleBy(d/(prevDist||d));prevDist=d;return}
 if(mode){turn+=dx*.009;tilt=Math.min(1.35,Math.max(-1.35,tilt+dy*.008))}else{offX+=dx;offY+=dy;limit()}move()
});
for(let evt of ['pointerup','pointercancel','pointerleave'])stage.addEventListener(evt,ev=>{pointers.delete(ev.pointerId);tip.hidden=true});
stage.addEventListener('click',ev=>{if(drag&&ev.detail){ev.stopPropagation();return}if(mode){let n=active3?.hit(ev,true);if(n)pick(n.id,n.sosa)}},true);
stage.addEventListener('wheel',ev=>{if(!ev.ctrlKey&&!ev.metaKey&&zoom===1&&!mode)return;ev.preventDefault();let r=stage.getBoundingClientRect();scaleBy(Math.exp(-ev.deltaY*.002),ev.clientX-r.left-r.width/2,ev.clientY-r.top-r.height/2)},{passive:false});

