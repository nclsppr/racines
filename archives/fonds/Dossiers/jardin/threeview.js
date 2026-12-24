let spaceDepth=18,renderer;
function draw3(){
 if(active3){active3.dispose();active3=null}
 const T=window.THREE;
 try{
 if(!renderer){renderer=new T.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'});renderer.setPixelRatio(Math.min(window.devicePixelRatio,2))}
 }catch(err){space.innerHTML='<div class="no3">La 3D requiert WebGL. Active l’accélération graphique dans le navigateur ou utilise l’éventail.<button class="pill" data-mode="0">Voir l’éventail</button></div>';return}
 let scene=new T.Scene(),group=new T.Group(),cam=new T.OrthographicCamera(-1,1,1,-1,.1,1700),lines=[],dots=[],projected=[],halo=[],mats={},path=paths[selected].find(r=>r.includes(root))||[],g=new T.SphereGeometry(1,12,8),label=document.createElement('div'),cmap=['',0xfff5c5,0xa1ffe6,0xffcf96,0x6fe3bd,0xffd26f,0x95dfff,0xff946b];
 label.className='labels';space.replaceChildren(renderer.domElement,label);cam.position.z=700;scene.add(group);
 function walk(id,i=0){let children=i+1<spaceDepth?[P[id].father,P[id].mother].filter(allowed).map(n=>walk(n,i+1)):[];return {id,i,children,mass:children.length?children.reduce((s,n)=>s+n.mass,0):1}}
 let tree=walk(root),maxI=1;
 function measure(node){maxI=Math.max(node.i,maxI);node.children.forEach(measure)}measure(tree);
 let geometries=[g];
 function place(node,lo,hi,par){
 let {id,i,children}=node,t=i/maxI,x=i?(lo+hi)/2:0,y=-94+Math.sqrt(t)*176,z=(Math.sin(id*2.345)*.25+Math.cos((lo+hi)*.019)*.75)*Math.sqrt(t)*75;
 if(i>2)y+=Math.sin(id*525)*Math.min(i*.75,7);
 let pos=new T.Vector3(x,y,z),on=path.includes(id),hue=on?0xffdf8d:cmap[branches[id]],key=hue;
 if(!mats[key])mats[key]=new T.MeshBasicMaterial({color:hue});
 let orb=new T.Mesh(g,mats[key]),size=selected===id?4.7:i===0?4:i<3?2.8:on?2.3:1.55-i*.038;orb.position.copy(pos);orb.scale.setScalar(size);group.add(orb);
 dots.push({id,pos,size,path:on,orb,i});if(i<3||id===selected)halo.push(dots.at(-1));
 if(par){
 let mid=(pos.y+par.y)/2,curve=new T.CubicBezierCurve3(par,new T.Vector3(par.x,mid,par.z),new T.Vector3(pos.x,mid,pos.z),pos);
 let lg=new T.BufferGeometry().setFromPoints(curve.getPoints(12));geometries.push(lg);
 let lk='l'+hue+(uncertain(P[id])?'h':'');mats[lk]??=new T.LineBasicMaterial({color:hue,transparent:true,opacity:on?1:uncertain(P[id])?.35:.58});
 let line=new T.Line(lg,mats[lk]);group.add(line);
 }
 let at=lo,tot=children.reduce((s,c)=>s+c.mass,0);
 children.forEach((c,j)=>{let frac=children.length===1?1:(.78*c.mass/tot+.11),w=(hi-lo)*frac;place(c,at,at+w,pos);at+=w})
 }
 place(tree,-180,180,null);
 let lights=[],noise=12345,rnd=()=>((noise=noise*16807%2147483647)/2147483647);
 for(let i=0;i<1100;i++)lights.push((rnd()-.5)*760,(rnd()-.5)*450,-200+rnd()*260);
 let dust=new T.BufferGeometry();dust.setAttribute('position',new T.Float32BufferAttribute(lights,3));geometries.push(dust);mats.dust=new T.PointsMaterial({color:0xbadad0,size:.55,transparent:true,opacity:.36});scene.add(new T.Points(dust,mats.dust));
 label.innerHTML=halo.map(o=>`<button class="lbl ${o.id===selected?'current':''}" data-id="${o.id}">${e(short(P[o.id]))}</button>`).join('');
 function paint(){
 let w=space.clientWidth,h=space.clientHeight;if(!w||!h)return;let scale=Math.min(w/395,h/230)*zoom,hw=w/scale/2,hh=h/scale/2;
 if(renderer.domElement.clientWidth!==w||renderer.domElement.clientHeight!==h||renderer.domElement.width!==Math.floor(w*renderer.getPixelRatio()))renderer.setSize(w,h);
 Object.assign(cam,{left:-hw,right:hw,top:hh,bottom:-hh});cam.updateProjectionMatrix();group.rotation.set(tilt,turn,0,'YXZ');
 renderer.render(scene,cam);
 for(let o of dots){let v=o.pos.clone().applyMatrix4(group.matrixWorld).project(cam);o.x=(1+v.x)*w/2;o.y=(1-v.y)*h/2;o.z=v.z}
 let taken=[];[...halo].sort((a,b)=>(b.id===selected)-(a.id===selected)||a.i-b.i).forEach(o=>{let el=label.children[halo.indexOf(o)],width=el.offsetWidth||88,x=Math.max(2,Math.min(w-width-3,o.x-width/2)),y=o.y>h-34?o.y-32:o.y+9;
 let hide=o.x<0||o.y<0||o.x>w||o.y>h||taken.some(([a,b,c])=>Math.abs(y-b)<26&&x<a+c&&a<x+width);
 el.style.visibility=hide?'hidden':'visible';if(!hide){el.style.transform=`translate(${x}px,${y}px)`;taken.push([x,y,width])}
 });
 }
 active3={paint,hit(ev){if(ev.target.closest('[data-id]'))return;let r=space.getBoundingClientRect(),best=ev.pointerType==='touch'?18:10,id;for(let n of dots){let d=Math.hypot(n.x-ev.clientX+r.left,n.y-ev.clientY+r.top);if(d<best){best=d;id=n.id}}space.style.cursor=id?'pointer':'grab';return id},
 dispose(){geometries.forEach(g=>g.dispose());Object.values(mats).forEach(m=>m.dispose());scene.clear()}}
 paint()
}
new ResizeObserver(()=>{if(!tab&&mode)active3?.paint()}).observe(stage);
