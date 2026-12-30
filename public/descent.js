// Living engravings. On the tree page the banner becomes a descent: the mine and an oak at ground level,
// then the real family roots, where depth follows birth years. Other pages get a lamp-lit banner.
const memories=[
 {at:1986,src:'W07-01',title:'Le magasin de Willy',text:'Willy et sa sœur Maria devant la vitrine. Dans la mémoire familiale, sa fille Marie-Jeanne dirige ensuite la maison de couvreurs. La Société Pieper Associés ferme en 2012.',link:'data-dossier="atelier" data-section="6"'},
 {at:1962,src:'metier-13',title:'Vingt-six heures sous terre',text:'En avril 1962, Lucien Leydinger et René Pfeiffer remontent vivants du puits Reumaux.',link:'data-act="story"'},
 {at:1927,src:'W07-05',title:'Le mariage de 1927',text:'Auguste Pieper et Madeleine réunissent la famille.'},
 {at:1866,src:'3-0',title:'Auguste, le plombier',text:'Né à Sarrelouis en 1866, il s’installe à Merlebach en 1903.',link:'data-id="8"'},
 {at:1822,src:'metier-3',title:'Les cloutiers Muller',text:'Pierre, François, puis un autre Pierre, qui finira mineur.',link:'data-dossier="muller"'},
 {at:1787,src:'metier-7',title:'Jean Dor, tisserand de lin',text:'Il naît à Freistroff en 1787.',link:'data-id="76"'},
 {at:1767,src:'sarrelouis-1767',title:'La ville en étoile',text:'À Sarrelouis, les ancêtres d’Auguste sont boulangers, tanneurs et cordonniers.',link:'data-dossier="sarrelouis"'},
 {at:1727,src:'metier-18',title:'La boutique de François Mathieu',text:'Toiles, dentelle, clous et pipes en terre, dans le magasin d’un ancien maire de Saint-Avold.',link:'data-dossier="muller" data-section="12"'},
 {at:1699,src:'saint-valentin-detail',title:'Valentin, le peintre',text:'Né à Saint-Avold dans une famille d’aubergistes, il part peindre les églises de Slovénie.',link:'data-dossier="peintre" data-section="3"'},
 {at:1620,src:'metier-17',title:'Didier Bonhomme, verrier',text:'Né à Creutzwald en 1620 selon des arbres encore à vérifier.',link:'data-dossier="bonhomme"'}
];
const GROUND='#0a1724',calm=matchMedia('(prefers-reduced-motion:reduce)');
// Older centuries are compressed: fewer people, fewer certainties.
const depthAt=y=>y>=1600?-(2000-y)*1.55-6:-626-(1600-y)*.85;
const yearAt=d=>d>=-626?2000+(d+6)/1.55:1600+(d+626)/.85;

const glsl=`
precision highp float;
uniform float uTime;uniform vec3 uLamp;
const vec3 INK=vec3(.031,.075,.122),BLUE=vec3(.17,.34,.48),GOLD=vec3(.945,.725,.29),PALE=vec3(1.,.91,.70);
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float noise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){return noise(p)*.55+noise(p*2.1+7.)*.3+noise(p*4.3+13.)*.15;}
// One engraved line per unit of s, thinner as the light grows.
float engrave(float s,float light){float w=max(fwidth(s)*1.1,.02),t=abs(fract(s)-.5)*2.;return mix(1.-smoothstep(light-w,light+w,t),light,smoothstep(.45,1.1,w));}
`;
// Roots slide aside like a curtain in front of an open picture.
const curtain=`
uniform vec4 uGap[${memories.length}];uniform float uOpen[${memories.length}],uFace;
vec3 part(vec3 p){
 float k=(cameraPosition.z-p.z)/(cameraPosition.z-uFace),front=smoothstep(uFace-16.,uFace-2.,p.z);
 vec2 q=cameraPosition.xy+(p.xy-cameraPosition.xy)/k;
 for(int i=0;i<${memories.length};i++){
  vec2 d=q-uGap[i].xy;float side=uGap[i].z,reach=side*2.2,a=abs(d.x),low=1.-smoothstep(uGap[i].w,uGap[i].w+38.,abs(d.y));
  if(uOpen[i]>0.&&a<reach)p.x+=clamp(d.x/5.,-1.,1.)*side*(1.-a/reach)*uOpen[i]*front*low*k;
 }
 return p;
}
`;
let sky3=null;
function mountSky(){
 const T=window.THREE,view=$('#sky .view'),hud=$('#hud');
 // Local files cannot feed WebGL textures. The still banner stays in place.
 if(!T||calm.matches||location.protocol==='file:'&&!images.mine.startsWith('data:'))return null;
 let r;try{r=new T.WebGLRenderer({antialias:true,alpha:false,powerPreference:'high-performance'})}catch{return null}
 r.setClearColor(GROUND);r.outputColorSpace=T.LinearSRGBColorSpace;
 let ratio=Math.min(devicePixelRatio||1,1.75);r.setPixelRatio(ratio);
 const canvas=r.domElement;canvas.setAttribute('aria-hidden','true');view.prepend(canvas);
 const cam=new T.PerspectiveCamera(38,1,1,2000),time={value:0},lamp={value:new T.Vector3(0,60,60)},mouse={value:new T.Vector2()};
 const gaps={uGap:{value:memories.map(()=>new T.Vector4())},uOpen:{value:memories.map(()=>0)},uFace:{value:34}},bead={value:1};
 const loader=new T.TextureLoader(),texture=(src,done)=>{const t=loader.load(src,()=>{done?.(t);wake()});t.colorSpace=T.NoColorSpace;t.anisotropy=4;t.generateMipmaps=true;return t};
 // The pictures under the ground wait for the first scroll, so a visitor who stays at the surface never downloads them.
 let waiting=[];
 const later=(uniform,src,done)=>{const load=()=>{uniform.value=texture(src,done)};waiting?waiting.push(load):load();return uniform};
 const deeper=()=>{if(!waiting||scrollY<8)return;const list=waiting;waiting=null;removeEventListener('scroll',deeper);list.forEach(load=>load());wake()};
 addEventListener('scroll',deeper,{passive:true});
 const shader=(o,u={})=>new T.ShaderMaterial({...o,uniforms:{uTime:time,uLamp:lamp,...u},fragmentShader:glsl+o.fragmentShader,vertexShader:'uniform float uTime;\n'+o.vertexShader});
 let page=0,paused=false,running=false,last=0,w=1,h=1,full=1,half=90,wide=140,y=64,aim=64,slow=0,frames=0,home=null,banner=null,pointer=null;

 /* Banner of the inner pages. The light rests where the engraving has its own: the lanterns, the river, the sun, the album, the flame. */
 const lights=[,[.73,.4],[.83,.3],[.8,.2],[.8,.47],[.865,.46]],rest=new T.Vector2;
 function buildBanner(){
  const scene=new T.Scene(),u={uMap:{value:null},uSize:{value:new T.Vector2(1,1)},uView:{value:new T.Vector2(1,1)},uMouse:mouse,uBox:{value:new T.Vector4(0,0,1,1)},uAt:{value:new T.Vector2(.5,.5)},uFade:{value:0}};
  const quad=new T.Mesh(new T.PlaneGeometry(2,2),shader({depthTest:false,vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`
   uniform sampler2D uMap;uniform vec2 uSize,uView,uMouse,uAt;uniform vec4 uBox;uniform float uFade;varying vec2 vUv;
   void main(){
    // Same frame as the still picture: its box, the part it shows, the edge that fades.
    vec2 at=(vUv-uBox.xy)/uBox.zw;
    float va=uView.x/uView.y,ba=va*uBox.z/uBox.w,ia=uSize.x/uSize.y;vec2 k=ba>ia?vec2(1.,ia/ba):vec2(ba/ia,1.);
    vec2 uv=clamp((at*k+(1.-k)*uAt-.5)*.965+.5,0.,1.);
    float lum=dot(texture2D(uMap,uv).rgb,vec3(.3,.59,.11));
    uv+=uMouse*vec2(-.011,.008)*(1.-lum*.8);
    vec3 c=texture2D(uMap,uv).rgb;lum=dot(c,vec3(.3,.59,.11));
    vec2 d=(vUv-uLamp.xy)*vec2(va,1.);float near=exp(-dot(d,d)*3.2);
    float flick=.94+.06*noise(vec2(uTime*5.,3.));
    // Where the light is strongest, the amber of the engraving stays amber.
    c*=.62+near*.8*flick;c+=GOLD*near*.10*(.4+lum);c/=max(1.,max(c.r,max(c.g,c.b)));
    // Coal dust drifting through the beam
    vec2 q=vUv*vec2(va,1.)*26.+vec2(uTime*.22,uTime*.13);vec2 id=floor(q);float s=hash(id);
    float mote=smoothstep(.09,.0,length(fract(q)-vec2(.3+.4*hash(id+3.),.3+.4*hash(id+8.))))*step(.86,s);
    c+=PALE*mote*near*(.5+.5*sin(uTime*1.7+s*40.));
    if(uFade>0.)c=mix(vec3(.039,.090,.141),c,clamp(at.x/uFade,0.,1.)*step(0.,at.y));
    gl_FragColor=vec4(c,1.);}`},u));
  quad.frustumCulled=false;scene.add(quad);
  const cache={};
  return {scene,show(n){
   const src=banners[n],t=cache[src]??=texture(src,x=>{if(page===n){u.uSize.value.set(x.image.width,x.image.height);resize()}});
   u.uMap.value=t;if(t.image)u.uSize.value.set(t.image.width,t.image.height)},
   ready:()=>!!u.uMap.value?.image,resize(){
    const still=getComputedStyle(view,':before'),px=side=>parseFloat(still[side])||0,[x,y]=still.backgroundPosition.split(' ').map(parseFloat);
    u.uView.value.set(w,h);
    u.uBox.value.set(px('left')/w,1-(px('top')+px('height'))/h,px('width')/w,px('height')/h);
    u.uAt.value.set(x/100,1-y/100);
    u.uFade.value=(/([\d.]+)%\)$/.exec(still.maskImage)?.[1]||0)/100;
    const {uBox:{value:b},uAt:{value:a},uSize:{value:s}}=u,r=w*b.z/(h*b.w)/(s.x/s.y),kx=Math.min(1,r),ky=Math.min(1,1/r),[lx,ly]=lights[page]||[.5,.5];
    rest.set((b.x+(lx-(1-kx)*a.x)/kx*b.z)*2-1,(b.y+(1-ly-(1-ky)*a.y)/ky*b.w)*2-1).clampScalar(-.92,.92)}};
 }

 /* Tree page */
 function buildHome(){
  const scene=new T.Scene(),bank={pos:[],mid:[],nor:[],uv:[],tint:[],idx:[]},V=T.Vector3,tmp=new T.Color();
  let seed=7;const rnd=()=>((seed=seed*16807%2147483647)/2147483647),spread=()=>rnd()*2-1;
  // Merged tubes: one draw call for the whole tree and its roots.
  function tube(pts,rad,sides,hex,dim=0){
   const lines=Math.max(4,Math.round(Math.max(...rad)*3.4)),base=bank.pos.length/3,ref=Math.abs(pts.at(-1).y-pts[0].y)>pts.at(-1).distanceTo(pts[0])*.8?new V(1,0,0):new V(0,1,0);tmp.set(hex);let run=0;
   pts.forEach((p,i)=>{
    const t=(pts[i+1]||p).clone().sub(pts[i-1]||p).normalize(),n=t.clone().cross(ref).normalize(),b=t.clone().cross(n);
    if(i)run+=p.distanceTo(pts[i-1]);
    for(let k=0;k<=sides;k++){const a=k/sides*Math.PI*2,q=n.clone().multiplyScalar(Math.cos(a)).addScaledVector(b,Math.sin(a));
     bank.pos.push(p.x+q.x*rad[i],p.y+q.y*rad[i],p.z+q.z*rad[i]);bank.mid.push(p.x,p.y,p.z);bank.nor.push(q.x,q.y,q.z);bank.uv.push(run,k/sides,lines);bank.tint.push(tmp.r,tmp.g,tmp.b,dim)}
    if(i)for(let k=0;k<sides;k++){const A=base+(i-1)*(sides+1)+k,B=A+sides+1;bank.idx.push(A,B,A+1,B,B+1,A+1)}
   });
  }
  const mesh=()=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(bank.pos,3));g.setAttribute('mid',new T.Float32BufferAttribute(bank.mid,3));g.setAttribute('normal',new T.Float32BufferAttribute(bank.nor,3));g.setAttribute('grain',new T.Float32BufferAttribute(bank.uv,3));g.setAttribute('tint',new T.Float32BufferAttribute(bank.tint,4));g.setIndex(bank.idx);for(const k in bank)bank[k]=[];return g};
  const bark=shader({vertexShader:curtain+`attribute vec4 tint;attribute vec3 grain,mid;varying vec3 vN,vP,vUv;varying vec4 vT;
    void main(){vec4 p=modelMatrix*vec4(position,1.);vec3 m=(modelMatrix*vec4(mid,1.)).xyz;p.xyz+=part(m)-m;vP=p.xyz;vN=normalize(mat3(modelMatrix)*normal);vUv=grain;vT=tint;gl_Position=projectionMatrix*viewMatrix*p;}`,
   fragmentShader:`varying vec3 vN,vP,vUv;varying vec4 vT;
    void main(){
     vec3 n=normalize(vN),toLamp=uLamp-vP;float d=length(toLamp),under=smoothstep(4.,-14.,vP.y);
     float sun=max(dot(n,normalize(vec3(.62,.55,.45))),0.)*(1.-under);
     float beam=max(dot(n,toLamp/d),0.)/(1.+d*d*.00016)*mix(.35,1.,under);
     float rim=pow(1.-max(dot(n,normalize(cameraPosition-vP)),0.),2.5);
     float a=vUv.y*6.2832,x=vUv.x;
     float light=clamp(.2+sun*.95+beam*1.05+rim*.1+(noise(vec2(x*.35,cos(a)*3.))-.5)*.4,0.,1.);
     // Sap rising from the oldest ancestors to the tree
     float wave=fract(vP.y/170.-uTime*.09),pulse=exp(-pow((wave-.5)*13.,2.))*under*(1.-vT.a*.6);
     float wave2=sin(a*3.+x*.17)*.55+sin(a*2.-x*.11)*.75+sin(a+x*.31)*.4;
     float ink=engrave(vUv.y*vUv.z*2.+wave2,light);
     // Knots and cross cuts
     ink*=.72+.28*engrave(x*.55+wave2*.7,clamp(light*1.5+.25,0.,1.));
     vec3 base=mix(vT.rgb*.62,mix(vT.rgb,GOLD,.35),light);
     vec3 c=mix(INK,base,ink*(1.-vT.a*.45))+GOLD*pulse*.55;
     float fade=smoothstep(-190.,-40.,vP.z);c=mix(INK*1.3,c,.35+.65*fade);
     gl_FragColor=vec4(c,1.);}`},gaps);

  /* Oak above ground: one trunk, four equal limbs, one for each child */
  const tips=[],limbs=[[],[],[],[]];
  function grow(from,dir,len,rad,level,limb){
   const pts=[from.clone()],rr=[rad],p=from.clone(),d=dir.clone();
   for(let i=1;i<=5;i++){d.add(new V(spread()*.16,level<2?.05:.03,spread()*.16)).normalize();p.addScaledVector(d,len/5);pts.push(p.clone());rr.push(rad*(1-.4*i/5))}
   tube(pts,rr,level<2?12:level<4?7:4,'#8a6a3c');
   if(level>=3)for(const q of level===6?[p,pts[3]]:[p]){const t=q.clone();tips.push(t);limbs[limb].push(t)}
   if(level===6)return;
   const n=level<3?3:2;
   for(let i=0;i<n;i++){const a=i/n*6.283+rnd()*1.4,out=new V(Math.cos(a),0,Math.sin(a)*.8);
    grow(p,d.clone().addScaledVector(out,.72+rnd()*.25).add(new V(0,.1,0)).normalize(),len*.75*(.88+rnd()*.24),rr.at(-1)*(n>2?.68:.72),level+1,limb)}
  }
  const bole=[],girth=[];for(let k=0;k<=9;k++){const t=k/9;bole.push(new V(Math.sin(t*3)*1.1,-4+t*31,0));girth.push(5.4+4.6*Math.pow(1-t,3)-t*.9)}
  tube(bole,girth,18,'#8a6a3c');
  [[-.98,.62,.22],[-.36,1,-.3],[.36,1,.3],[.98,.62,-.22]].forEach((d,i)=>grow(bole[8].clone(),new V(...d).normalize(),i%3?33:27,3.7,1,i));
  // Flared collar joining the trunk to the roots
  for(let i=0;i<9;i++){const a=i/9*6.283+rnd()*.4,o=new V(Math.cos(a),0,Math.sin(a)),pts=[],rr=[];for(let k=0;k<=5;k++){const t=k/5;pts.push(new V(o.x*(2+t*(9+rnd()*3)),9*Math.pow(1-t,2)-t*5,o.z*(2+t*8)));rr.push(2.5*(1-t*.78))}tube(pts,rr,8,'#8a6a3c')}
  const oak=new T.Mesh(mesh(),bark);scene.add(oak);
  const crown=tips.reduce((s,p)=>s.add(p),new V()).multiplyScalar(1/tips.length),leaf=new T.InstancedBufferGeometry();
  leaf.setAttribute('position',new T.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));leaf.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));leaf.setIndex([0,1,2,0,2,3]);
  const N=innerWidth<620?6500:13000,at=new Float32Array(N*3),look=new Float32Array(N*4);
  for(let i=0;i<N;i++){const p=tips[i%tips.length],s=5.6;at.set([p.x+spread()*s,p.y+spread()*s*.8,p.z+spread()*s],i*3);
   const nx=(p.x-crown.x),ny=(p.y-crown.y),nz=(p.z-crown.z),l=Math.hypot(nx,ny,nz)||1;look.set([rnd()*6.283,2+rnd()*2.1,Math.max(0,.36+.62*(nx*.62+ny*.6+nz*.4)/l)+spread()*.22,rnd()],i*4)}
  leaf.setAttribute('at',new T.InstancedBufferAttribute(at,3));leaf.setAttribute('look',new T.InstancedBufferAttribute(look,4));leaf.instanceCount=N;
  const leaves=new T.Mesh(leaf,shader({side:T.DoubleSide,vertexShader:`attribute vec3 at;attribute vec4 look;varying vec2 vUv;varying vec4 vL;
    void main(){vUv=uv;vL=look;float a=look.x+sin(uTime*1.3+at.x*.09+look.w*4.)*.16;mat2 m=mat2(cos(a),sin(a),-sin(a),cos(a));
     vec3 p=at+vec3(sin(uTime*.7+at.y*.05)*.5,0.,0.);vec4 q=viewMatrix*modelMatrix*vec4(p,1.);q.xy+=m*(position.xy*vec2(.62,1.)*look.y);gl_Position=projectionMatrix*q;}`,
   fragmentShader:`varying vec2 vUv;varying vec4 vL;
    void main(){float x=abs(vUv.x-.5)*2.,e=sin(vUv.y*3.1416)*(.72+.2*sin(vUv.y*25.));if(x>e)discard;
     float light=clamp(vL.z,0.,1.);vec3 c=mix(vec3(.09,.20,.29),vec3(.24,.40,.47),step(.62,vL.w)*.7);c=mix(c,mix(vec3(.72,.46,.14),PALE,smoothstep(.72,1.05,light)),smoothstep(.2,.62,light+(vL.w-.5)*.22));
     c*=1.-.45*smoothstep(.12,.0,x)*step(.1,vUv.y);c*=.86+.14*step(.5,fract(vUv.y*5.+x));gl_FragColor=vec4(c,1.);}`}));
  leaves.frustumCulled=false;scene.add(leaves);
  // Name plates hang at the heart of each limb.
  const hearts=limbs.map(l=>l.reduce((s,p)=>s.add(p),new V()).multiplyScalar(1/l.length));

  /* Roots: one per position in the tree, placed by birth year */
  const dots=[],roots=new T.Group();
  (function lay(id,i,lo,hi,from,above,weight){
   const p=P[id],year=+yr(p.born)||0,a=(lo+hi)/2*Math.PI/180;
   // Without a birth date, a generation counts for about thirty years.
   const when=i?Math.min(above-9,year||above-31):1992,age=2000-when,R=i?(13+112*Math.pow(Math.min(1,age/330),.62))*(1-.62*Math.min(1,Math.max(0,age-330)/230)):0;
   const pos=new V(Math.sin(a)*R*(1+spread()*.12),depthAt(when),Math.cos(a)*R*(1+spread()*.12));
   const kin=[p.father,p.mother].filter(Boolean),mass=countOf(id),rad=Math.max(.3,.5*Math.pow(mass,.4)),doubt=uncertain(p),tone=i?color[branches[id]]:'#f3cf86';
   if(i)dots.push({id,i,pos,when,doubt,tone});
   const start=from||new V(Math.sin(a)*3,-3,0),far=start.distanceTo(pos),pts=[],rr=[],steps=mass>3?12:7,sway=[spread(),spread(),spread(),spread()],w0=weight;
   for(let k=0;k<=steps;k++){const t=k/steps,s=t*t*(3-2*t),b=Math.sin(t*Math.PI),q=new V(start.x+(pos.x-start.x)*s,start.y+(pos.y-start.y)*t,start.z+(pos.z-start.z)*s);
    q.x+=(sway[0]*b+sway[1]*Math.sin(t*6.28)*.6)*far*.1;q.z+=(sway[2]*b+sway[3]*Math.sin(t*6.28)*.6)*far*.1;pts.push(q);rr.push((w0+(rad-w0)*Math.sqrt(t))*(1+.12*Math.sin(t*17+id)))}
   if(i)tube(pts,rr,mass>20?12:mass>3?8:5,tone,doubt?.75:0);
   // Fine rootlets
   if(i)for(let k=0;k<(kin.length?2:4);k++){const b=pts[2+Math.floor(rnd()*(steps-2))].clone(),dir=new V(spread(),-.5-rnd()*.6,spread()).normalize(),l=5+rnd()*15,q=[b.clone()],e=[.2];for(let j=1;j<=4;j++){dir.x+=spread()*.35;dir.z+=spread()*.35;b.addScaledVector(dir,l/4);q.push(b.clone());e.push(.2*(1-j/4.4))}tube(q,e,3,tone,1)}
   const total=kin.reduce((s,n)=>s+countOf(n),0);let c=lo;
   kin.forEach(n=>{const share=kin.length===1?1:.66*countOf(n)/total+.17,span=(hi-lo)*share;lay(n,i+1,c,c+span,i?pos:null,when,i?rad:4.6);c+=span});
  })(1,0,-180,180,null,2000,0);
  const rootMesh=new T.Mesh(mesh(),bark);roots.add(rootMesh);
  const sprite=document.createElement('canvas');sprite.width=sprite.height=64;const cx=sprite.getContext('2d'),gr=cx.createRadialGradient(32,32,0,32,32,32);
  gr.addColorStop(0,'#fff');gr.addColorStop(.22,'rgba(255,255,255,.95)');gr.addColorStop(.34,'rgba(255,255,255,.3)');gr.addColorStop(1,'rgba(255,255,255,0)');cx.fillStyle=gr;cx.fillRect(0,0,64,64);
  const glow=new T.CanvasTexture(sprite),beads=new T.BufferGeometry();
  beads.setAttribute('position',new T.Float32BufferAttribute(dots.flatMap(d=>d.pos.toArray()),3));
  beads.setAttribute('color',new T.Float32BufferAttribute(dots.flatMap(d=>{tmp.set('#ffdf9c').lerp(new T.Color(d.tone),.35);return [tmp.r,tmp.g,tmp.b].map(v=>v*(d.doubt?.5:1))}),3));
  roots.add(new T.Points(beads,shader({transparent:true,depthWrite:false,blending:T.AdditiveBlending,vertexShader:curtain+`attribute vec3 color;uniform float uBead;varying vec3 vC;
    void main(){vC=color;vec4 p=modelMatrix*vec4(position,1.);p.xyz=part(p.xyz);vec4 m=viewMatrix*p;gl_PointSize=uBead/-m.z;gl_Position=projectionMatrix*m;}`,
   fragmentShader:`uniform sampler2D uMap;varying vec3 vC;void main(){vec4 t=texture2D(uMap,gl_PointCoord);gl_FragColor=vec4(vC*t.rgb,t.a);}`},{...gaps,uMap:{value:glow},uBead:bead})));scene.add(roots);

  /* Engraving at the surface, with a hand-drawn depth map */
  const dm=document.createElement('canvas');dm.width=836;dm.height=470;const dx=dm.getContext('2d');dx.scale(.5,.5);
  const shape=(v,...p)=>{dx.fillStyle=`rgb(${v},${v},${v})`;dx.beginPath();p.forEach(([a,b],i)=>i?dx.lineTo(a,b):dx.moveTo(a,b));dx.closePath();dx.fill()};
  dx.filter='blur(5px)';shape(0,[0,0],[1672,0],[1672,941],[0,941]);
  shape(28,[0,560],[220,515],[720,570],[1672,580],[1672,941],[0,941]);shape(70,[0,700],[600,690],[1100,700],[1672,700],[1672,941],[0,941]);
  shape(115,[430,800],[600,770],[900,790],[1100,860],[1672,800],[1672,941],[430,941]);
  shape(165,[1345,255],[1520,215],[1592,240],[1575,480],[1672,560],[1672,941],[1040,941],[1110,690],[1160,655],[1240,690],[1390,400]);
  shape(255,[0,760],[172,800],[215,655],[290,650],[300,790],[335,690],[390,680],[435,830],[640,890],[960,945],[0,945]);
  const depthMap=new T.CanvasTexture(dm);depthMap.colorSpace=T.NoColorSpace;
  const art=new T.Mesh(new T.PlaneGeometry(1,1),shader({vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`
   uniform sampler2D uMap,uDepth;uniform vec2 uMouse;varying vec2 vUv;
   vec3 wheel(vec3 c,vec2 p,vec2 o,float dir){vec2 d=p-o;float r=length(d);if(r>37.5||r<19.||d.y>13.)return c;
    float a=atan(d.y,d.x)+uTime*.55*dir,s=abs(fract(a/6.2832*18.)-.5)*2.;float w=1.5/r*18./3.1416;
    vec3 k=mix(vec3(.95,.80,.52),vec3(.075,.18,.27),smoothstep(1.-w-.12,1.-w+.04,s));
    if(o.x>1500.&&abs(p.x-1527.)<5.)k=vec3(.075,.18,.27);return k;}
   void main(){
    vec2 uv=vUv;float z=texture2D(uDepth,uv).r;
    uv+=uMouse*vec2(-.017,.010)*(z-.25);
    vec2 px=vec2(uv.x*1672.,(1.-uv.y)*941.);
    // Clouds and smoke breathe; the buildings stay still
    float air=smoothstep(.12,.0,z);uv+=air*vec2(noise(uv*5.+vec2(uTime*.05,0.))-.5,noise(uv*6.+vec2(3.,uTime*.045))-.5)*.013;
    vec3 c=texture2D(uMap,uv).rgb;
    c=wheel(c,px,vec2(1434.,352.),1.);c=wheel(c,px,vec2(1523.,342.),-1.);
    vec2 s=px-vec2(1150.,150.);float a=atan(s.x,s.y),ray=.5+.5*sin(a*21.+uTime*.35+sin(a*9.-uTime*.21)*2.);
    float warm=smoothstep(.12,.45,c.r-c.b)*air*smoothstep(700.,60.,length(s))*step(0.,s.y);c+=vec3(1.,.72,.3)*ray*warm*.20;
    // Head lamps of the two miners
    float l=exp(-length(px-vec2(272.,660.))*.045)+exp(-length(px-vec2(379.,691.))*.05);c+=PALE*l*(.75+.25*sin(uTime*2.1)*noise(vec2(uTime*3.,1.)));
    c*=mix(1.,.42,smoothstep(.42,0.,vUv.x)*smoothstep(.35,.75,vUv.y));
    c=mix(c,INK*1.2,smoothstep(.10,.0,vUv.y)*.85);gl_FragColor=vec4(c,1.);}`},{uMap:{value:texture(lite['mine-scene'],()=>{home.loaded=true;if(page===0)$('#sky').classList.add('live')})},uDepth:{value:depthMap},uMouse:mouse}));
  scene.add(art);

  /* Rock, drawn in world coordinates behind the roots */
  const earth=new T.Mesh(new T.PlaneGeometry(1,1),shader({vertexShader:'varying vec2 vP;void main(){vec4 p=modelMatrix*vec4(position,1.);vP=p.xy;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:`
   varying vec2 vP;
   void main(){
    vec2 p=vP;float turf=(noise(vec2(p.x*.05,1.))-.5)*7.+noise(vec2(p.x*2.6,4.))*2.2-1.;if(p.y>turf)discard;
    float warp=(fbm(p*.011)-.5)*62.+(fbm(p*.05)-.5)*9.,y=p.y+p.x*.12+warp,b=floor(y/23.),f=fract(y/23.),r=hash(vec2(b,3.)),old=smoothstep(-300.,-760.,p.y);
    float coal=step(.66,r)*step(p.y,-48.)*(1.-step(.5,old)),soil=smoothstep(-34.,-4.,p.y-turf);
    float tone=mix(.24+r*.36,.05,coal);tone*=1.-.6*smoothstep(.1,.0,min(f,1.-f));tone+=(noise(p*.35)-.5)*.16;
    vec2 d=p-uLamp.xy;float near=1./(1.+dot(d,d)*.00042),light=tone*(.34+1.75*near)+soil*.05;
    vec3 lit=mix(BLUE*.95,mix(GOLD,PALE,near*.25),smoothstep(.32,.98,near*(.62+r*.55)));
    float ink=engrave(y*.62+noise(p*.22)*1.1,clamp(light,0.,.95));
    ink*=mix(1.,engrave(p.x*.55-y*.3+noise(p*.2+5.)*.8,clamp(light*1.9+.12,0.,1.)),.55);
    vec3 c=mix(INK*.86,lit,ink*(.42+.62*near));
    // Coal glitters under the lamp
    c+=PALE*coal*step(.982,hash(floor(p*1.35)))*near*near*(.6+.4*sin(uTime*2.+hash(floor(p*1.35)+2.)*40.));
    // Pebbles near the surface
    if(p.y>-60.){vec2 q=p*vec2(.105,.15),g=floor(q);float m=9.,k=0.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){vec2 o=g+vec2(i,j),s=o+.5+(vec2(hash(o),hash(o+9.))-.5)*.7;float e=length((q-s)*vec2(1.,1.2))/(.18+.24*hash(o+4.));if(e<m){m=e;k=hash(o+6.);}}
     float in1=smoothstep(1.02,.94,m)*step(.62,k)*smoothstep(-60.,-30.,p.y);float s=engrave(p.y*.9-p.x*.5+k*9.,clamp(.42+near*.6-m*.38,0.,1.));c=mix(c,mix(INK,lit,s*.9),in1);c*=1.-.7*smoothstep(.1,.0,abs(m-1.02))*step(.62,k)*smoothstep(-60.,-30.,p.y);}
    // Ammonites in the limestone
    vec2 cell=floor(p/74.),o=(cell+.5+(vec2(hash(cell+21.),hash(cell+33.))-.5)*.5)*74.,v=p-o;float rr=length(v),size=7.+9.*hash(cell+5.);
    if(hash(cell+2.)>.58&&p.y<-300.&&rr<size){float an=atan(v.y,v.x)+hash(cell)*6.,sp=fract(log(rr+.6)*1.75-an/6.2832),shell=smoothstep(0.,.13,sp)*smoothstep(1.,.86,sp),rib=.55+.45*sin(an*24.+log(rr+.6)*9.);
     c=mix(c,mix(INK*.8,lit,shell*rib*(.3+near*.9)),smoothstep(size,size-1.2,rr));}
    // Veins of gold in the oldest rock
    float vein=smoothstep(.013,.0,abs(fbm(p*.017+9.)-.5))*old;c+=GOLD*vein*(.18+near*.95)*(.8+.2*sin(uTime+p.x*.1));
    c*=mix(1.,.55,smoothstep(.5,1.,abs(p.x)/260.));
    gl_FragColor=vec4(c,1.);}`}));
  earth.frustumCulled=false;scene.add(earth);

  /* The spring: the oldest roots reach a pool of light */
  const spring=new T.Mesh(new T.PlaneGeometry(1,1),shader({transparent:true,vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`
   uniform sampler2D uMap;uniform vec2 uMouse;varying vec2 vUv;
   void main(){vec2 uv=(vUv-.5)*.97+.5+uMouse*vec2(-.006,.004);float water=smoothstep(.36,.2,uv.y);
    uv.x+=water*sin(uv.y*160.+uTime*1.6)*.0016;uv.y+=water*sin(uv.x*70.+uTime*1.1)*.0011;
    vec3 c=texture2D(uMap,uv).rgb;float lum=dot(c,vec3(.3,.59,.11));c*=.86+.16*sin(uTime*.9)*lum;
    c+=GOLD*smoothstep(.5,.9,lum)*water*.18*noise(uv*60.+uTime*.6);
    float side=smoothstep(0.,.16,vUv.x)*smoothstep(1.,.84,vUv.x);
    gl_FragColor=vec4(c,smoothstep(.98,.7,vUv.y+noise(vUv*14.)*.06)*side);}`},{uMap:later({value:null},lite.source||images.source),uMouse:mouse}));
  scene.add(spring);

  /* Pictures buried at their own date */
  const frames=memories.map((m,i)=>{
   const u={uMap:{value:null},uCrop:{value:new T.Vector2(1,1)},uOn:{value:0}};
   later(u.uMap,lite[m.src]||images[m.src],t=>{const a=t.image.width/t.image.height;u.uCrop.value.set(Math.min(1,1.25/a),Math.min(1,a/1.25))});
   const f=new T.Mesh(new T.PlaneGeometry(1.65,1.4),shader({transparent:true,depthTest:false,depthWrite:false,vertexShader:'varying vec2 vQ;varying vec3 vP;void main(){vQ=position.xy;vec4 p=modelMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:`
    uniform sampler2D uMap;uniform vec2 uCrop;uniform float uOn;varying vec2 vQ;varying vec3 vP;
    void main(){vec2 at=vQ/vec2(1.25,1.)+.5,e=min(at,1.-at)*vec2(1.25,1.);float edge=min(e.x,e.y);
     if(edge<.006+.008*noise(at*34.)){float far=length(max(-e,0.));gl_FragColor=vec4(INK*.5,uOn*.72*pow(1.-smoothstep(0.,.2,far),1.6));return;}
     vec2 uv=(at-.5)*uCrop+vec2(.5,1.-uCrop.y*.5-(1.-uCrop.y)*.28);vec3 c=texture2D(uMap,uv).rgb;float lum=dot(c,vec3(.3,.59,.11));
     float d=length(uLamp.xy-vP.xy);c*=.5+.62/(1.+d*d*.0005);
     c=mix(c,INK*.7,step(edge,.03));c=mix(c,GOLD,step(.018,edge)*step(edge,.026));
     gl_FragColor=vec4(c,uOn);}`},u));
   f.renderOrder=2;scene.add(f);return {m,f,u,side:i%2?-1:1,y:depthAt(m.at),on:0};
  });
  const motes=new Float32Array(420*3);for(let i=0;i<420;i++)motes.set([spread()*190,spread()*130,spread()*110+20],i*3);
  const dust=new T.BufferGeometry();dust.setAttribute('position',new T.BufferAttribute(motes,3));
  const air=new T.Points(dust,new T.PointsMaterial({size:1.5,map:glow,color:'#ffd98a',transparent:true,opacity:.55,depthWrite:false,blending:T.AdditiveBlending}));air.frustumCulled=false;air.renderOrder=3;scene.add(air);
  return {scene,oak,leaves,hearts,roots,art,earth,spring,frames,dots,air,loaded:false};
 }
 const mass={};function countOf(id){return mass[id]??=1+[P[id].father,P[id].mother].filter(Boolean).reduce((s,n)=>s+countOf(n),0)}

 /* Overlay: captions, names, year, century scale */
 const deepest=depthAt(1405),marks=[1900,1800,1700,1600,1500];
 hud.innerHTML=`<div class="shade"></div>`+kinOrder.map(i=>`<button class="limb" data-family="${i}"><b>${family[i][0]}</b>${family[i][3].length?`<span>${ic('birth')}${family[i][3].map(x=>x[0]).join(', ')}</span>`:''}</button>`).join('')+`<button class="limb bole" data-dossier="famille"><b>Gérard et Chantal</b></button>`+memories.map((m,i)=>`<button class="memory" ${m.link||`data-photo="${gallery.findIndex(g=>g[0]===m.src)}"`} tabindex="-1"><b>${e(m.title)}</b><span>${e(m.text)}</span>${/^metier/.test(m.src)?'<small>Illustration</small>':''}</button>`).join('')+
  Array.from({length:12},()=>'<button class="root-name" tabindex="-1"></button>').join('')+
  `<div class="when" aria-hidden="true"><b></b><small></small></div><div class="scale">${marks.map(y=>`<button data-depth="${y}">${y}</button>`).join('')}<i></i></div><div class="spring"><h2>Vers 1410, le fil se perd</h2><p>Gerstlis von Ensdorf n’apparaît que dans un arbre en ligne. Plus haut, chaque acte retrouvé rend une racine plus sûre.</p><button class="btn" data-id="135344">Voir cette piste</button><button class="pill" data-act="surface">Remonter à la surface</button></div>`;
 const caps=[...hud.querySelectorAll('.memory')],names=[...hud.querySelectorAll('.root-name')],plates=[...hud.querySelectorAll('.limb')],finale=hud.querySelector('.spring'),when=hud.querySelector('.when'),scale=hud.querySelector('.scale'),needle=scale.querySelector('i');
 const span=()=>$('#sky').offsetHeight-view.offsetHeight,topOf=()=>$('#sky').getBoundingClientRect().top+scrollY;
 const START=64,END=()=>deepest-half*.95,yFor=p=>START+(END()-START)*p;
 hud.querySelectorAll('.scale button').forEach(b=>b.style.top=(depthAt(+b.dataset.depth)-START)/(deepest-START)*100+'%');
 function dive(year){scrollTo({top:topOf()+Math.max(0,Math.min(1,(depthAt(year)-START)/(END()-START)))*span(),behavior:'smooth'})}

 function resize(){
  const box=view.getBoundingClientRect();w=Math.round(box.width);h=Math.round(box.height);if(!w||!h)return;full=Math.max(h,canvas.clientHeight);
  r.setPixelRatio(ratio);r.setSize(w,full,false);cam.aspect=w/h;full>h?cam.setViewOffset(w,h,0,0,w,full):cam.clearViewOffset();bead.value=4.5*ratio*h;const portrait=w/h<.8;cam.userData.z=portrait?310:260;
  cam.updateProjectionMatrix();half=Math.tan(19*Math.PI/180)*cam.userData.z;wide=half*w/h;banner?.resize();
  if(home){
   const far=(cam.userData.z+120)*Math.tan(19*Math.PI/180),H=Math.max(far*2+34,far*2*w/h/1.777+22);
   home.art.scale.set(H*1.777,H,1);home.art.position.set(0,H/2-24,-120);
   // The camera starts left of the tree, so wide windows need the picture to start there too.
   home.shift=portrait?-H*1.777*.27:Math.min(0,H*.8885-far*w/h-14-Math.min(48,wide*.34));
   const k=Math.min(1,wide/118);home.roots.scale.set(k,1,k);
   const crown=portrait?Math.min(.72,wide/70):1;for(const o of [home.oak,home.leaves]){o.scale.setScalar(crown);o.updateMatrixWorld()}
   const sw=Math.max(wide*2.9,half*2.5*1.5);home.spring.scale.set(sw,sw/1.5,1);home.spring.position.set(0,END()+sw/1.5*.5-half*1.32,-46);
   // Phones: the picture fills the width left of the century scale. At its date it rests above the middle.
   const face=portrait?46:34,px=h/2/((cam.userData.z-face)*Math.tan(19*Math.PI/180)),s=!portrait?Math.min(64,wide*.6):w<620?Math.min(68,(w-88)/1.25/px):Math.min(wide*1.12,60);
   gaps.uFace.value=face;home.lift=portrait?half*.16:0;
   home.frames.forEach((o,i)=>{o.y=depthAt(o.m.at)+home.lift;o.f.scale.setScalar(s);o.f.position.set(!portrait?Math.min(o.side*wide*.56,(w/2-72)/px-s*.625):w<620?(16-w/2)/px+s*.625:o.side*wide*.12,o.y,face);o.f.rotation.set(0,portrait?0:-o.side*.2,o.side*-.025);o.size=s});
  }
  wake();
 }
 const at=new T.Vector3(),flat=v=>{v.project(cam);return [(1+v.x)*w/2,(1-v.y)*full/2]},ramp=(a,b,v)=>{const t=Math.max(0,Math.min(1,(v-a)/(b-a)));return t*t*(3-2*t)};
 // Same curtain as in the shader, for the names tied to the roots.
 function part(p){
  const z=cam.position.z,face=gaps.uFace.value,k=(z-p.z)/(z-face),front=ramp(face-16,face-2,p.z),x=cam.position.x+(p.x-cam.position.x)/k,Y=cam.position.y+(p.y-cam.position.y)/k;
  if(front)gaps.uGap.value.forEach((g,i)=>{const on=gaps.uOpen.value[i],d=x-g.x,reach=g.z*2.2;if(on&&Math.abs(d)<reach)p.x+=Math.max(-1,Math.min(1,d/5))*g.z*(1-Math.abs(d)/reach)*on*front*(1-ramp(g.w,g.w+38,Math.abs(Y-g.y)))*k});return p}
 // Tall screens show one picture at a time.
 function settle(){
  const tall=w/h<.8,down=Math.min(1,Math.max(0,(20-y)/40)),offs=home.frames.map(o=>Math.abs(o.y-y-home.lift));
  home.frames.forEach((o,i)=>{
   const off=offs[i],room=(tall?Math.min(half*.62-off,Math.min(...offs.filter((_,j)=>j!==i))-off):half*1.25-off)/half;
   o.on=o.u.uOn.value=Math.max(0,Math.min(1,room/(tall?.14:.4)))*down;o.f.visible=o.on>0;
   gaps.uOpen.value[i]=ramp(0,tall?.26:.5,room)*down;gaps.uGap.value[i].set(o.f.position.x,o.f.position.y,o.size*.625+3,o.size*.5+2)});
 }
 // Captions and names move with every frame. Choosing which names fit takes every other frame.
 let tied=[];const spot=d=>{at.copy(d.pos).applyMatrix4(home.roots.matrixWorld);const z=at.z;return {d,z,p:flat(part(at))}};
 function overlay(choose){
  const tall=w/h<.8,taken=[],end=Math.min(1,Math.max(0,1-(y-END())/(half*.55))),down=Math.min(1,Math.max(0,(20-y)/40));hud.style.setProperty('--down',down);hud.classList.toggle('deep',down>.5);
  // The year leaves before the last words arrive: they share the same corner.
  const nowYear=Math.round(Math.min(1992,Math.max(1410,yearAt(y))));when.firstChild.textContent=nowYear;when.lastChild.textContent='il y a '+(new Date().getFullYear()-nowYear)+' ans';needle.style.top=Math.min(100,Math.max(0,(y-START)/(deepest-START)*100))+'%';
  const shown=Math.max(0,end*2-1);when.style.opacity=scale.style.opacity=down*Math.max(0,1-end*2);scale.style.visibility=down>.05&&end<.47?'visible':'hidden';finale.style.opacity=shown;finale.style.visibility=shown>.05?'visible':'hidden';
  const up=Math.max(0,Math.min(1,(y-4)/14));
  const spots=plates.map((el,i)=>{el.style.opacity=up;el.style.visibility=up>.05?'visible':'hidden';if(!up)return;
   if(i<4){at.copy(home.hearts[i]);at.x+=[-13,-7,7,13][i];at.y+=tall?(i%3?1:-9):i%3?13:-5}else at.set(0,14,9);at.applyMatrix4(home.oak.matrixWorld);const p=flat(at);
   return {x:p[0]-el.offsetWidth/2,y:p[1]-el.offsetHeight/2,w:el.offsetWidth}});
  if(up){
   // The two middle names stay apart. On tall screens all four stay below the buttons, on wide ones below the menu.
   const clash=spots[1].x+spots[1].w+8-spots[2].x;if(clash>0){spots[1].x-=clash/2;spots[2].x+=clash/2}
   const low=tall?$('#launch').getBoundingClientRect().bottom-view.getBoundingClientRect().top+10:$('header').offsetHeight+4;
   spots.slice(0,4).forEach((o,i)=>o.y=Math.max(o.y,low+(tall&&!(i%3)?48:0)));
   // Nicolas hangs on the left: he gives way to the launch buttons.
   if(!tall){const top=view.getBoundingClientRect(),b=$('#launch').lastElementChild.getBoundingClientRect(),n=spots[0],H=plates[0].offsetHeight;
    if(n.x<b.right-top.left+6&&n.y+H>b.top-top.top-6&&n.y<b.bottom-top.top+6)n.y=b.top-top.top-6-H}
   spots.forEach((o,i)=>plates[i].style.transform=`translate(${Math.max(8,Math.min(w-o.w-8,o.x))}px,${o.y}px)`)}
  const floor=tall?Math.min(when.offsetTop,$('#ride').offsetTop)-6:h;
  home.frames.forEach((o,i)=>{
   const on=o.on,el=caps[i];
   el.style.opacity=on;el.style.visibility=on>.05?'visible':'hidden';el.tabIndex=on>.5?0:-1;if(!on)return;
   const a=flat(at.set(-.625,-.5,0).applyMatrix4(o.f.matrixWorld)),b=flat(at.set(.625,.5,0).applyMatrix4(o.f.matrixWorld)),edge=w<620?66:14,W=Math.min(w-edge-14,Math.max(230,b[0]-a[0])),x=Math.max(14,Math.min(w-W-edge,a[0]));
   if(o.W!==W){o.W=W;el.style.width=W+'px';o.H=el.offsetHeight}el.style.transform=`translate(${x}px,${a[1]+8}px)`;
   // A caption waits until it has cleared the year and the buttons.
   if(tall){const clear=Math.max(0,Math.min(1,1+(floor-a[1]-8-o.H)/24))*on;el.style.opacity=clear;el.style.visibility=clear>.05?'visible':'hidden'}taken.push([a[0]-6,b[1]-6,b[0]+6,a[1]+o.H+14]);
  });
  if(!choose){for(const o of tied){const s=spot(o.d).p;o.el.style.transform=`translate(${s[0]+9}px,${s[1]-13}px)`}return}
  tied=[];
  if(w<620)for(const b of scale.children){const Y=scale.offsetTop+b.offsetTop;taken.push([w-66,Y-14,w,Y+14])}
  if(w<801){taken.push([0,h-130,190,h]);taken.push([w-190,h-170,w,h])}else taken.push([w/2-160,h-215,w/2+160,h]);
  let k=0;
  if(down>.6){
   const live=home.dots.filter(d=>Math.abs(d.pos.y-y)<half*.86).map(spot).filter(o=>o.z>-80).sort((a,b)=>(b.d.shown||0)-(a.d.shown||0)||a.d.i-b.d.i||b.z-a.z);
   home.dots.forEach(d=>d.shown=0);const max=w<620?5:12;
   for(const o of live){if(k>=max)break;const el=names[k];if(el.dataset.id!=o.d.id){el.dataset.id=o.d.id;const p=P[o.d.id];el.innerHTML=`${e(short(p))}${yr(p.born)?` <small>${yr(p.born)}</small>`:''}`;el.classList.toggle('doubt',o.d.doubt);o.d.wide=0}
    const W=o.d.wide||=el.offsetWidth,x=o.p[0]+9,Y=o.p[1]-13;if(x<4||x+W>w-(w<620?6:70)||taken.some(t=>x<t[2]&&x+W>t[0]&&Y<t[3]&&Y+26>t[1]))continue;
    taken.push([x-4,Y-3,x+W+4,Y+29]);el.style.transform=`translate(${x}px,${Y}px)`;el.style.visibility='visible';o.d.shown=1;tied.push({d:o.d,el});k++}
  }
  for(;k<names.length;k++){names[k].style.visibility='hidden'}
 }
 function frame(now){
  running=false;const box=view.getBoundingClientRect(),seen=box.bottom>0&&box.top<innerHeight&&!document.hidden;if(!seen||A.open&&frames>2){last=0;return}
  const dt=last?Math.min(.05,(now-last)/1000):.016;
  // Lower the resolution once if the device struggles.
  if(last&&frames++>20&&now-last>30&&++slow>40&&ratio>1){ratio=1;slow=-1e9;resize()}
  last=now;if(!paused)time.value+=dt;
  const px=pointer?pointer[0]:page?rest.x+Math.sin(time.value*.5)*.05:Math.sin(time.value*.5)*.28,py=pointer?pointer[1]:page?rest.y+Math.cos(time.value*.37)*.08:Math.cos(time.value*.37)*.2,ease=1-Math.exp(-dt*5);
  mouse.value.x+=(px-mouse.value.x)*ease;mouse.value.y+=(py-mouse.value.y)*ease;const m=mouse.value;
  if(page===0&&home){
   aim=yFor(Math.max(0,Math.min(1,-$('#sky').getBoundingClientRect().top/Math.max(1,span()))));y+=(aim-y)*(1-Math.exp(-dt*8));if(Math.abs(aim-y)<.02)y=aim;
   const s=Math.max(0,Math.min(1,(START-y)/70)),phone=w/h<.8;
   cam.position.set((phone?0:-Math.min(48,wide*.34)*(1-s))+m.x*9,y+m.y*5,cam.userData.z-14*Math.sin(s*Math.PI));cam.lookAt(cam.position.x*.62+(phone?0:-Math.min(18,wide*.12)*(1-s)),y+m.y*1.5,0);
   // The title leaves with the sky, at the speed of the tree.
   view.style.setProperty('--rise',((y-START)/half*h/2).toFixed(1)+'px');view.style.setProperty('--fade',Math.max(0,1-s*1.5).toFixed(3));
   lamp.value.set(cam.position.x+m.x*wide*.95,y+m.y*half*.95,62);
   home.roots.rotation.y=.35+(START-y)*.0026+m.x*.05;home.earth.scale.set(Math.max(700,wide*5),half*4,1);home.earth.position.set(0,y,-62);home.spring.visible=y<END()+half*2.4;home.air.position.set(0,y,0);const q=home.air.geometry.attributes.position;if(!paused){for(let i=0;i<q.count;i++){let v=q.getY(i)+dt*(1.2+i%5*.5);if(v>130)v=-130;q.setY(i,v)}q.needsUpdate=true}
   home.art.position.x=home.shift*(phone?1:1-s);home.art.visible=home.oak.visible=home.leaves.visible=y>-half*1.3;home.frames.forEach(o=>o.f.position.y=o.y+Math.sin(time.value*.6+o.y)*.7);settle();
   home.scene.updateMatrixWorld();cam.updateMatrixWorld();r.render(home.scene,cam);overlay(frames%2===0||paused);
  }else if(banner?.ready()){lamp.value.set(.5+m.x*.5,.5+m.y*.5,0);r.render(banner.scene,cam);$('#sky').classList.add('live')}
  if(!paused||Math.abs(aim-y)>.02||Math.hypot(px-m.x,py-m.y)>.002)wake();else{overlayIfHome();last=0}
 }
 const overlayIfHome=()=>{if(page===0&&home)overlay(true)};
 function wake(){if(!running){running=true;requestAnimationFrame(frame)}}
 addEventListener('scroll',wake,{passive:true});document.addEventListener('visibilitychange',wake);A.addEventListener('close',wake);
 view.addEventListener('pointermove',ev=>{if(ev.pointerType!=='mouse')return;const b=view.getBoundingClientRect();pointer=[(ev.clientX-b.left)/b.width*2-1,1-(ev.clientY-b.top)/b.height*2];wake()});
 view.addEventListener('pointerleave',()=>{pointer=null;wake()});
 new ResizeObserver(resize).observe(view);
 return {dive,wake,get paused(){return paused},pause(v){paused=v;wake()},
  show(n){page=n;$('#sky').classList.remove('live');if(n){banner??=buildBanner();banner.show(n);resize()}else{home??=buildHome();if(home.loaded)$('#sky').classList.add('live');resize()}}};
}
function skyPage(n){
 const sky=$('#sky');sky.dataset.page=n;
 sky3??=mountSky()||false;
 sky.classList.toggle('descent',!!sky3&&n===0);
 if(sky3)sky3.show(n);
}
