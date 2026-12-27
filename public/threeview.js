let spaceDepth=18,renderer,grow3=false,growing=0;
// Every ancestor hangs below the previous generation: a cone of roots with one level per generation.
function draw3(){
 cancelAnimationFrame(growing);
 if(active3){active3.dispose();active3=null}
 const T=window.THREE;
 try{
  if(!renderer){renderer=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'});renderer.setPixelRatio(Math.min(window.devicePixelRatio,2))}
 }catch(err){space.innerHTML='<div class="no3">La 3D requiert WebGL. Activez l’accélération graphique dans le navigateur ou utilisez l’éventail.<button class="pill" data-mode="0">Voir l’éventail</button></div>';return}
 const HEIGHT=215,RADIUS=215,scene=new T.Scene(),group=new T.Group(),cam=new T.PerspectiveCamera(34,1,1,4000);
 const path=new Set();
 for(let n=sosaFor(selected);n;n=Math.floor(n/2))path.add(n);
 const label=document.createElement('div'),trash=[],dots=[],segs=[];
 const keep=x=>(trash.push(x),x);
 label.className='labels';space.replaceChildren(renderer.domElement,label);scene.add(group);
 function walk(id,i=0){const children=i+1<spaceDepth?parentsOf(id).map(n=>walk(n,i+1)):[];return {id,i,children,mass:children.length?children.reduce((s,n)=>s+n.mass,0):1}}
 const tree=walk(root);let maxI=1;const levels=[];
 (function measure(n){maxI=Math.max(n.i,maxI);(levels[n.i]??=[]).push(n.id);n.children.forEach(measure)})(tree);
 const depthOf=i=>-HEIGHT*i/maxI,radiusOf=i=>i?34+(RADIUS-34)*Math.pow(i/maxI,.72):0;
 function place(node,lo,hi,from,sosa){
  const {id,i,children}=node,a=(lo+hi)/2*rad,r=radiusOf(i)*(i>3?1+Math.sin(id*7.31)*.07:1),pos=new T.Vector3(Math.sin(a)*r,depthOf(i),Math.cos(a)*r);
  const branch=sideOf(sosa),on=path.has(sosa),dot={id,pos,i,on,branch,sosa};dots.push(dot);
  if(from){
   const mid=(pos.y+from.y)/2,c=new T.CubicBezierCurve3(from,new T.Vector3(from.x,mid,from.z),new T.Vector3(pos.x,mid,pos.z),pos);
   segs.push({c,i,id,on,branch});
  }
  let at=lo;const total=children.reduce((s,c)=>s+c.mass,0);
  children.forEach(c=>{const share=children.length===1?1:.7*c.mass/total+.15,w=(hi-lo)*share;place(c,at,at+w,pos,sosa*2+(c.id===couple(id)[1]?1:0));at+=w});
 }
 place(tree,-180,180,null,sosaFor(root));
 segs.sort((a,b)=>a.i-b.i);
 // All links in one buffer, ordered from the surface down so they can be revealed progressively.
 const pts=[],cols=[],tint=new T.Color(),ground=new T.Color('#0a1724'),STEPS=14,upto=[];
 for(const s of segs){
  tint.set(color[s.branch]).lerp(ground,s.on?0:treeStatus(s.id)?.52:.08+.22*s.i/maxI);
  const p=s.c.getPoints(STEPS);
  for(let k=0;k<STEPS;k++){if(k%2&&treeStatus(s.id))continue;pts.push(...p[k].toArray(),...p[k+1].toArray());cols.push(tint.r,tint.g,tint.b,tint.r,tint.g,tint.b)}
  upto[s.i]=pts.length/3;
 }
 const links=keep(new T.BufferGeometry());links.setAttribute('position',new T.Float32BufferAttribute(pts,3));links.setAttribute('color',new T.Float32BufferAttribute(cols,3));
 group.add(new T.LineSegments(links,keep(new T.LineBasicMaterial({vertexColors:true,transparent:true,opacity:1}))));
 const gold=keep(new T.MeshBasicMaterial({color:'#ffd98a'}));
 const trail=segs.filter(s=>s.on).map(s=>{const m=new T.Mesh(keep(new T.TubeGeometry(s.c,18,.55,6)),gold);group.add(m);m.level=s.i;return m});
 // Soft round sprite shared by every point.
 const cv=document.createElement('canvas');cv.width=cv.height=64;const cx=cv.getContext('2d'),gr=cx.createRadialGradient(32,32,0,32,32,32);
 gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.32,'rgba(255,255,255,.95)');gr.addColorStop(.42,'rgba(255,255,255,.28)');gr.addColorStop(1,'rgba(255,255,255,0)');cx.fillStyle=gr;cx.fillRect(0,0,64,64);
 const sprite=keep(new T.CanvasTexture(cv)),clouds=[];
 function cloud(list,size){
  if(!list.length)return;list.sort((a,b)=>a.i-b.i);
  const g=keep(new T.BufferGeometry()),p=[],c=[];
  for(const d of list){p.push(...d.pos.toArray());tint.set(d.on?'#ffe3a6':color[d.branch]);if(!d.on&&treeStatus(d.id))tint.lerp(ground,.45);c.push(tint.r,tint.g,tint.b)}
  g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));
  group.add(new T.Points(g,keep(new T.PointsMaterial({size,map:sprite,vertexColors:true,transparent:true,depthWrite:false}))));
  clouds.push({g,list});
 }
 const current=d=>d.on&&d.id===selected;
 cloud(dots.filter(d=>current(d)||d.i===0),30);
 cloud(dots.filter(d=>!current(d)&&d.i&&(d.on||d.i<3)),18);
 cloud(dots.filter(d=>!d.on&&d.i>2),9.5);
 // One horizontal circle per level, with its median birth year.
 const every=maxI>11?3:maxI>7?2:1,rings=[],circle=Array.from({length:97},(_,k)=>new T.Vector3(Math.cos(k*Math.PI/48),0,Math.sin(k*Math.PI/48)));
 const ringGeo=keep(new T.BufferGeometry().setFromPoints(circle)),surface=keep(new T.LineBasicMaterial({color:'#f0b84a',transparent:true,opacity:.75})),level=keep(new T.LineBasicMaterial({color:'#5f86a8',transparent:true,opacity:.34}));
 for(let i=0;i<=maxI;i++){
  if(i%every&&i!==maxI||i===maxI-1&&i%every===0&&every>1)continue;
  const r=i?radiusOf(i)+9:RADIUS+9,m=new T.LineLoop(ringGeo,i?level:surface);m.position.y=depthOf(i);m.scale.setScalar(r);scene.add(m);
  const year=medianYear(levels[i]);rings.push({at:new T.Vector3(-r,depthOf(i),0),i,text:(space.clientWidth<520?'G':'Génération ')+(P[root].generation+i)+(i&&year?' · '+year:'')});
 }
 const halo=dots.filter(d=>d.i<3||current(d));
 label.innerHTML=halo.map(o=>`<button class="lbl ${o.id===selected?'current':''}" ${link(o.id)} ${P[o.id]?'data-sosa="'+o.sosa+'"':''}>${e(who(kinName(o.id)))}</button>`).join('')+rings.map(r=>`<span class="lvl">${r.text}</span>`).join('');
 const names=[...label.querySelectorAll('.lbl')],marks=[...label.querySelectorAll('.lvl')],center=new T.Vector3(0,-HEIGHT*.6,0);
 let shown=maxI;
 function reveal(v){
  shown=v;const whole=Math.floor(v),a=upto[whole]||0,b=upto[Math.min(maxI,whole+1)]||a;
  links.setDrawRange(0,Math.floor((a+(b-a)*(v-whole))/2)*2);
  trail.forEach(m=>m.visible=m.level<=v);clouds.forEach(c=>c.g.setDrawRange(0,c.list.filter(d=>d.i<=v).length));
 }
 function paint(){
  const w=space.clientWidth,h=space.clientHeight;if(!w||!h)return;
  if(renderer.domElement.clientWidth!==w||renderer.domElement.clientHeight!==h||renderer.domElement.width!==Math.floor(w*renderer.getPixelRatio()))renderer.setSize(w,h);
  const half=Math.tan(17*rad),far=Math.max((HEIGHT/2+52)/half,(RADIUS+30)/(half*w/h))+RADIUS*.3,pitch=Math.max(-.5,Math.min(1.45,tilt+.2)),d=far/zoom;
  cam.aspect=w/h;cam.position.set(0,center.y+Math.sin(pitch)*d,Math.cos(pitch)*d);cam.lookAt(center);cam.updateProjectionMatrix();group.rotation.y=turn+.5;
  renderer.render(scene,cam);
  const flat=v=>{const q=v.project(cam);return [(1+q.x)*w/2,(1-q.y)*h/2,q.z]};
  for(const o of dots)[o.x,o.y,o.z]=flat(o.pos.clone().applyMatrix4(group.matrixWorld));
  const taken=[];
  halo.map((o,k)=>[o,names[k]]).sort(([a],[b])=>(b.id===selected)-(a.id===selected)||a.i-b.i).forEach(([o,el])=>{
   const width=el.offsetWidth||88,x=Math.max(2,Math.min(w-width-3,o.x-width/2)),y=o.y>h-40?o.y-36:o.y+11;
   const hide=o.i>shown||o.x<0||o.y<0||o.x>w||o.y>h||taken.some(([a,b,c])=>Math.abs(y-b)<28&&x<a+c&&a<x+width);
   el.style.visibility=hide?'hidden':'visible';if(!hide){el.style.transform=`translate(${x}px,${y}px)`;taken.push([x,y,width])}
  });
  rings.forEach((r,k)=>{const [x,y]=flat(r.at.clone()),el=marks[k],left=Math.max(6,x-el.offsetWidth-8);
   const hide=r.i>shown||y<4||y>h-6||taken.some(([a,b,c])=>Math.abs(y-8-b)<22&&left<a+c&&a<left+el.offsetWidth);
   el.style.visibility=hide?'hidden':'visible';el.style.transform=`translate(${left}px,${y-(r.i?9:22)}px)`;if(!hide)taken.push([left,y-9,el.offsetWidth])});
 }
 active3={paint,hit(ev,withPlace=false){if(ev.target.closest('[data-id],[data-relative]'))return;const r=space.getBoundingClientRect();let best=ev.pointerType==='touch'?18:10,id;for(const n of dots){const d=Math.hypot(n.x-ev.clientX+r.left,n.y-ev.clientY+r.top);if(d<best){best=d;id=withPlace?n:n.id}}space.style.cursor=id?'pointer':'grab';return id},
 dispose(){trash.forEach(x=>x.dispose());scene.clear()}};
 if(grow3&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
  const start=performance.now(),mine=active3;
  (function step(now){
   if(active3!==mine)return;
   const t=Math.min(1,Math.max(0,(now-start)/1600));reveal(maxI*(1-Math.pow(1-t,2)));paint();if(t<1)growing=requestAnimationFrame(step);
  })(start);
 }else paint();
 grow3=false;
}
