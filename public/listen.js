'use strict';
// The rescue read aloud. The page goes down at the pace of the voice: the lamp stays on the words being said,
// the clock follows, and the knocks run along the pipe as they are heard.
const rescueVoice={
 file:'assets/voix/lucien.m4a',length:166.2,
 // The second each sentence of the page is said: the opening, the six stops, then daylight.
 said:[[2.6,6.4,14.75],[20.7,23,26.2,29.6],[42.7,44.6,50.3,55.2,57,61],[70.9,73.1,75.8,80.7],[86.3,90.7,93.6],[99,103.3,103.3,106.6,110,113.1],[118.1,118.1,118.1,121.6],[134.2,134.2,136.9]],
 // Said over the last picture.
 after:[[151,'Après ce mercredi d’avril, Lucien a vécu encore cinquante-neuf ans.'],[156.3,'Deux de ses cinq enfants sont nés après le sauvetage.']],
 marks:['midi','14 h','19 h','23 h','3 h','matin','13 h 55'],
 dive:16.4,fall:31.8,dawn:131.9,knocks:[[46.2,'heard'],[63.9,'sent'],[66.3,'heard']]
};
// A paragraph, cut after each full stop.
const sentences=html=>html.match(/[^.!?…]+[.!?…]*\s*/g)||[];
let voice,voiceFile;
// The server only sends whole files, and Safari asks for pieces: load the sound first, then play it from memory.
// It also wants to be told what kind of sound it is.
const loadVoice=()=>voiceFile??=fetch(rescueVoice.file).then(r=>{if(!r.ok)throw new Error(r.status);return r.arrayBuffer()}).then(b=>URL.createObjectURL(new Blob([b],{type:'audio/mp4'}))).catch(err=>{voiceFile=null;throw err});
const minutes=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');

function listen(){
 if(voice)return voice.play();
 const page=$('.rescue'),still=matchMedia('(prefers-reduced-motion:reduce)').matches,{said,after,length}=rescueVoice;
 const blocks=[[...$$('.r-front h1,.r-front .h-deck>p')],...$$('.r-stop').map(r=>[...r.querySelectorAll('small:not(.r-hint),h2,p')]),[...$$('.r-day small,.r-day h2,.r-day p')]];
 // One line for each sentence: when it is said, where it stands, what it says.
 const lines=blocks.flatMap((block,b)=>block.flatMap(el=>{
  if(!el.querySelector('.say'))el.innerHTML=sentences(el.innerHTML).map(s=>`<span class="say">${s}</span>`).join('');
  return [...el.querySelectorAll('.say')].map(span=>({b,span,text:span.textContent.trim()}));
 }));
 const times=said.flat();
 lines.forEach((l,i)=>l.at=times[i]??Infinity);
 for(const [at,text] of after)lines.push({at,text,b:blocks.length-1});
 page.insertAdjacentHTML('beforeend',`<div class="voice loading" role="group" aria-label="Lecture à voix haute"><p class="v-caption" aria-hidden="true"></p>
 <div class="v-pipe"><i class="v-lit"></i>${rescueVoice.marks.map((m,i)=>`<i class="v-joint" style="left:${(100*said[i+1][0]/length).toFixed(2)}%"><span>${m}</span></i>`).join('')}<i class="v-lamp"></i><input type="range" min="0" max="${length}" step="1" value="0" aria-label="Moment du récit"></div>
 <div class="v-tools"><button data-voice="play"></button><span class="v-time"></span><span role="status"></span><button class="v-follow" data-voice="follow" hidden>Suivre la voix</button><button data-voice="stop" aria-label="Arrêter la lecture">${ic('x')}</button></div></div>`);
 const bar=page.lastElementChild,button=bar.querySelector('[data-voice="play"]'),range=bar.querySelector('input'),caption=bar.querySelector('.v-caption'),clock=bar.querySelector('.v-time'),back=bar.querySelector('.v-follow'),status=bar.querySelector('[role="status"]');
 const sound=new Audio();
 let following=true,at=scrollY,set=null,before=0,frame=0,last=0,path=[],shown,lock;
 // Where the page stands at each second. Between two sentences it glides, and it never goes back up.
 const survey=()=>{
  const lamp=innerHeight*.44,top=scrollY,day=$('.r-day').getBoundingClientRect(),points=[[0,0]];
  const add=(t,y)=>{const [t0,y0]=points.at(-1);if(t>t0)points.push([t,Math.max(y0,y)])};
  for(const {span,at,b} of lines)if(span&&b<blocks.length-1){
   const box=span.getBoundingClientRect();
   if(b===1&&at===said[1][0])add(rescueVoice.dive,points.at(-1)[1]);
   add(at,b?box.top+top-lamp:box.bottom+top-innerHeight+150);
  }
  // The last picture fills a wide screen. On a phone it stands just above the pipe.
  const room=innerHeight-bar.offsetHeight;
  add(rescueVoice.dawn,day.top+top+(day.height>room?(day.height-innerHeight)/2:day.height-room));add(length,0);
  const slope=points.slice(1).map(([t,y],i)=>(y-points[i][1])/(t-points[i][0]));
  path=points.map(([t,y],i)=>[t,y,slope[i-1]*slope[i]>0?2*slope[i-1]*slope[i]/(slope[i-1]+slope[i]):0]);
 };
 const placeAt=t=>{
  const i=Math.max(0,Math.min(path.length-2,path.findLastIndex(p=>p[0]<=t)));
  if(still)return path.findLast(p=>p[0]<=t&&said.some(s=>s[0]===p[0]||p[0]===rescueVoice.dawn))?.[1]??0;
  const [t0,y0,m0]=path[i],[t1,y1,m1]=path[i+1],h=t1-t0,s=Math.min(1,(t-t0)/h);
  return y0*(1+2*s)*(1-s)**2+m0*h*s*(1-s)**2+y1*s*s*(3-2*s)+m1*h*s*s*(s-1);
 };
 const follow=on=>{following=on;back.hidden=on;if(on){at=scrollY;set=null}};
 const flash=(el,name,ms)=>{el.classList.add(name);setTimeout(()=>el.classList.remove(name),ms)};
 const show=()=>{
  const t=sound.currentTime||0,now=lines.findLastIndex(l=>l.at<=t+.12),line=lines[now],playing=!sound.paused;
  bar.style.setProperty('--at',(100*t/length).toFixed(3)+'%');
  if(document.activeElement!==range||playing)range.value=t;
  const said=minutes(t)+' / '+minutes(length);
  if(clock.textContent!==said)clock.textContent=said,range.setAttribute('aria-valuetext',minutes(t)+' sur '+minutes(length));
  if(now!==shown){
   shown=now;
   lines.forEach((l,i)=>{l.span?.classList.toggle('lit',i<=now);l.span?.classList.toggle('now',i===now||l.at===line?.at)});
  }
  // The words of the voice, whenever they are not in sight.
  const box=line?.span?.getBoundingClientRect(),hidden=line&&(!box||box.bottom<60||box.top>innerHeight-130)&&t-line.at<9&&t>2;
  const state=bar.matches('.loading')?'La voix arrive…':bar.matches('.lost')?'La voix n’a pas pu être chargée.':'',words=state||(hidden?line.text:'');
  if(status.textContent!==state)status.textContent=state;
  if(caption.dataset.words!==words){caption.dataset.words=words;caption.classList.toggle('on',!!words);if(words)caption.textContent=words}
  if(playing&&t>before&&t-before<.6){
   if(before<rescueVoice.fall&&t>=rescueVoice.fall&&!still)flash(page,'falling',4200);
   for(const [k,name] of rescueVoice.knocks)if(before<k&&t>=k)flash($('.r-knocks'),name,1700);
  }
  before=t;
 };
 const tick=now=>{
  frame=requestAnimationFrame(tick);
  if(A.open&&!sound.paused)sound.pause();
  show();
  if(sound.paused||!following){last=now;return}
  // The reader has taken hold of the scroll bar.
  if(set!==null&&Math.abs(scrollY-set)>60)return follow(false);
  const goal=placeAt(sound.currentTime);
  at=still?goal:at+(goal-at)*(1-Math.exp(-Math.min(100,now-last)/170));last=now;
  if(!still||Math.abs(scrollY-goal)>2)scrollTo({top:at,behavior:'instant'});
  set=scrollY;
 };
 const face=()=>{
  const on=!sound.paused;
  button.innerHTML=ic(on||loading?'pause':'play');button.setAttribute('aria-label',on||loading?'Pause':'Écouter');
  page.classList.toggle('listening',on&&!!voice?.ready);
  // The screen stays on while the voice speaks. The browser lets go of it when the page is hidden.
  if(!on)lock?.release(),lock=null;
  else if(!lock||lock.released)navigator.wakeLock?.request('screen').then(l=>{if(voice&&!sound.paused&&(!lock||lock.released))lock=l;else l.release()}).catch(()=>{});
 };
 const mine=ev=>{
  if(ev.type==='keydown'&&!['ArrowUp','ArrowDown','PageUp','PageDown','Home','End'].includes(ev.key)||ev.type!=='wheel'&&ev.target===range)return;
  if(following&&!sound.paused)follow(false);
 };
 const keys=ev=>{
  if(A.open||ev.metaKey||ev.ctrlKey||ev.altKey)return;
  if(ev.key==='Escape')voice.stop();
  else if(ev.key===' '&&(ev.target===range||!ev.target.closest('button,a,input,summary'))){ev.preventDefault();sound.paused?voice.play():sound.pause()}
 };
 let loading=false;
 const start=()=>{
  if(loading)return;
  loading=true;range.disabled=true;
  // A sound started by the tap itself may be followed by the voice, even if the file takes a while to come.
  bar.classList.add('loading');bar.classList.remove('lost');
  sound.src='data:audio/wav;base64,UklGRiYAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQIAAAAAAA==';sound.play().catch(()=>{});
  loadVoice().then(url=>{
   if(!voice)return;
   loading=range.disabled=false;bar.classList.remove('loading');voice.ready=true;
   sound.src=url;sound.play().catch(face);
  },()=>{if(!voice)return;loading=false;bar.classList.remove('loading');bar.classList.add('lost');face()});
 };
 voice={
  play(){if(!voice.ready)return start();if(sound.ended)sound.currentTime=0;sound.play().catch(()=>{});follow(true)},
  act(name){if(name==='play')sound.paused||!voice.ready?voice.play():sound.pause();else if(name==='follow')follow(true);else voice.stop()},
  stop(){
   const inside=bar.contains(document.activeElement);
   cancelAnimationFrame(frame);sound.pause();sound.removeAttribute('src');lock?.release();
   for(const kind of ['wheel','touchmove','keydown'])removeEventListener(kind,mine);
   removeEventListener('keydown',keys);removeEventListener('resize',survey);document.removeEventListener('visibilitychange',face);sizes.disconnect();
   if(navigator.mediaSession)navigator.mediaSession.metadata=null;
   page.classList.remove('listening','falling');bar.remove();voice=null;
   if(inside)$('[data-listen]')?.focus({preventScroll:true});
  }
 };
 for(const kind of ['wheel','touchmove','keydown'])addEventListener(kind,mine,{passive:true});
 addEventListener('keydown',keys);addEventListener('resize',survey);document.addEventListener('visibilitychange',face);
 // A picture or a font may arrive on the way and push the rest of the page.
 const sizes=new ResizeObserver(survey);sizes.observe(page);
 for(const kind of ['play','pause','ended'])sound.addEventListener(kind,face);
 sound.addEventListener('ended',()=>{if(sound.currentTime>10)setTimeout(()=>voice?.stop(),600)});
 range.addEventListener('input',()=>{sound.currentTime=before=+range.value;if(!following)follow(true);show()});
 if(navigator.mediaSession){
  navigator.mediaSession.metadata=new MediaMetadata({title:rescueTitle,artist:'Racines',artwork:[{src:new URL(lite.galerie,document.baseURI).href,sizes:'1280x853',type:'image/webp'}]});
  for(const [name,act] of [['play',()=>voice?.play()],['pause',()=>sound.pause()],['stop',()=>voice?.stop()],['seekto',({seekTime})=>sound.currentTime=seekTime]])try{navigator.mediaSession.setActionHandler(name,act)}catch{}
 }
 scrollTo({top:0,behavior:'instant'});survey();start();face();
 frame=requestAnimationFrame(t=>{last=t;tick(t)});
 button.focus({preventScroll:true});
}
