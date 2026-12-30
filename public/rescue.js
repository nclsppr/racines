'use strict';
// April 1962, told at the pace it happened. Two pipes run down the page and one stretch of pipe is one hour.
const rescueTitle='Vingt-six heures sous terre';
// Hours since the rock fell at noon, hours until the next stop, a class of its own, then the text.
const rescueStops=[
 [0,2,'',`<small>Mardi 10 avril 1962, vers midi</small><h2>La roche craque</h2>
 <p>Lucien Leydinger et René Pfeiffer se réfugient au fond de la galerie. Derrière eux, le passage s’effondre.</p>`],
 [2,5,'r-knocks',`<small>Vers 14 heures</small><h2>Des coups dans le tuyau</h2>
 <p>À l’étage 686, dans la veine 2 ouest, l’équipe se compte. Deux hommes manquent. Les mineurs appellent et perçoivent une réponse. Lucien et René frappent sur les conduites d’air.</p>
 <div class="r-knock"><button class="btn" data-knock>Frapper sur la conduite</button><span role="status"></span></div><small class="r-hint">Les coups sont reconstitués pour ce récit.</small>`],
 [7,4,'',`<h2>Quatre-vingts mètres</h2>
 <svg class="r-gallery" viewBox="0 0 80 10" role="img" aria-label="Deux hommes, à l’échelle, dans une galerie de quatre-vingts mètres fermée par un éboulement"><path d="M0 1V9H80"/><path class="fall" d="M66 9 68.4 6.8 70 7.6 71.8 4.6 73.6 5.8 75 2.6 77 3.8 78.6 .8 80 1.6V9Z"/><path class="men" d="M24 9V7.7M26.2 9V7.7"/><circle cx="24" cy="7.2" r=".34"/><circle cx="26.2" cy="7.2" r=".34"/></svg>
 <p>C’est à peu près ce qui leur reste de galerie. Ils peuvent marcher. Pour dormir, ils s’allongent à même le sol.</p>`],
 [11,4,'',`<p>Le grisou oblige les sauveteurs à porter des appareils respiratoires. Ils se relaient par équipes de quatre. À la surface, la nuit tombe.</p>`],
 [15,4.4,'r-milky',`<small>Mercredi 11 avril, vers 3 heures</small><h2>Un liquide blanc</h2>
 <p>Quelque chose de blanc arrive par la conduite d’eau. Les sauveteurs ont fait passer une dizaine de litres de lait. Lucien et René ne savent pas ce que c’est. Ils n’en boivent pas.</p>`],
 [19.4,6.5167,'',`<h2>Trois enfants</h2>
 <p>Lucien habite Freyming. Avec Liliane, il a déjà trois enfants. Ce matin-là, Chantal n’a pas encore deux ans.</p>`]
];
const rescueStop=([at,hours,kind,text])=>{
 const joints=[];
 for(let h=Math.ceil(at);h<at+hours;h++)joints.push(`<i class="r-joint" style="top:${100*(h-at)/hours}%"><span>${h===12?'minuit':(12+h)%24+' h'}</span></i>`);
 return `<li class="r-stop ${kind}" data-at="${at}" data-hours="${hours}" style="--h:${hours}"><span class="r-pipes" aria-hidden="true">${joints.join('')}${kind==='r-knocks'?'<i class="r-pulse"></i>'.repeat(3):kind==='r-milky'?'<i class="r-milk"></i>':''}</span><div>${text}</div></li>`;
};
const rescueNotes=()=>[
 ['Le café du fond',`<p>Vers trois heures, ils n’avaient pas osé toucher au lait. Au début de l’après-midi, le téléphone sonne à la surface. Les sauveteurs ont rejoint les deux hommes. Ils boivent du café.</p>
 <ol class="r-minutes" aria-label="Le 11 avril 1962, à la surface">
 <li><time datetime="1962-04-11T13:45">13 h 45</time><p>La nouvelle est officielle. Sur le carreau, des mineurs en bottes se massent dans l’escalier. Devant l’infirmerie, le moteur de l’ambulance tourne déjà.</p></li>
 <li><time datetime="1962-04-11T13:55">13 h 55</time><p>Lucien et René paraissent. Sur les ${heritageLink('R1','photos du journal')}, René retrouve sa femme. Lucien est aux côtés de son frère. Puis l’ambulance part pour l’hôpital de Freyming.</p></li>
 <li><time datetime="1962-04-11T14:15">14 h 15</time><p>L’équipe de l’après-midi aurait dû descendre depuis un quart d’heure. ${heritageLink('R10','Les mineurs restent en haut')}. Ils font grève pour leur sécurité. Les ${heritageLink('R11','derniers sauveteurs')} remontent à leur tour.</p></li>
 </ol>
 <p class="r-photos"><a href="${e(S.R1.url)}#slide-3" target="_blank" rel="noopener noreferrer">Voir Lucien et René Pfeiffer ${ic('external')}</a><a href="${e(S.R1.url)}#slide-5" target="_blank" rel="noopener noreferrer">Voir Lucien et son frère ${ic('external')}</a><a href="${e(S.R1.url)}#slide-4" target="_blank" rel="noopener noreferrer">Voir René et sa femme ${ic('external')}</a></p>
 <small>Photographies du Républicain Lorrain, avril 1962</small>`],
 ['Le même matin, deux nouvelles',`<p>Le 12 avril, à Maastricht, ${heritageLink('R4','De nieuwe Limburger')} annonce que les deux hommes sont encore prisonniers de la roche. Le même matin, au Luxembourg, on peut déjà lire les noms des deux rescapés dans le ${heritageLink('R7','Luxemburger Wort')}. La dépêche de l’Associated Press explique ce qui les a sauvés. À plus de six cents mètres sous terre, les conduites d’eau et d’air ont tenu.</p>
 <p>La dépêche compte 23 heures d’enfermement. Le ${heritageLink('R8','Tageblatt')} parle de 23 heures d’efforts pour les atteindre. Du mardi vers midi au mercredi à 13 h 55, les horaires du journal lorrain donnent près de 26 heures jusqu’à la surface. Un autre passage de ce même journal donne 26 h 45. On ignore d’où vient l’écart.</p>
 <p class="r-more">${heritageLink('R14','Comparer les coupures et les horaires')} · ${heritagePassage('pressemerlebach','Les deux noms à Luxembourg')}</p>`],
 ['Le frère sans prénom',`<p>La légende de la photographie ne donne pas le prénom du frère. Le décès d’Émile René, ouvrier de cokerie né à Merlebach en 1931, confirme sa parenté avec Lucien. Pour Pierre Jean, né à Freyming en 1928, la filiation reste à vérifier. Aucun document ne permet de reconnaître l’un ou l’autre sur le cliché.</p>
 <div class="h-folk">${heritagePerson([930003,'frère possible','Pierre Jean Leydinger'])}${heritagePerson([960038,'frère','Émile René Leydinger'])}</div><p class="r-more">${heritagePassage('pierrejean','La piste de Pierre Jean')} · ${heritagePassage('rene','Les deux René Leydinger')}</p>`],
 ['L’âge de Lucien',`<p>Au Luxembourg, la dépêche donne vingt-cinq ans à René et un an de plus à Lucien. Le Républicain Lorrain donne aussi vingt-six ans à Lucien et douze ans de mine. Il est ${heritageLink('LY3','né le 30 août 1936')}. En avril 1962, il a donc encore vingt-cinq ans. S’il compte bien douze ans de mine, il a commencé vers 1950, à treize ou quatorze ans.</p>`],
 ['Mineur, comme son père',`<p>Émile, son père, est mineur à Merlebach en 1937. Ses deux grands-pères probables sont mineurs eux aussi, Jean à Sainte-Marie-aux-Chênes en 1904, Georges à Berghaupten en 1905. Dans ce village de la Forêt-Noire, on extrayait de la houille.</p>
 <div class="h-folk">${[[6,'père de Chantal'],[12,'père de Lucien'],[24,'grand-père probable'],[26,'grand-père probable']].map(heritagePerson).join('')}</div>`],
 ['Le même puits, en 1925',`<p>Le 26 mars 1925, ${heritageLink('PXR8','la cage du puits Reumaux')} se décroche et tombe de 170 mètres. 58 mineurs sont tués. Parmi eux, Adolphe Lehmann et son fils Charles, venus de Berghaupten, comme les parents probables de Rose, la mère de Lucien.</p>
 <p>La femme d’Adolphe s’appelait Françoise Wussler et la mère probable de Rose, Anne Wussler. Elles étaient ${heritagePassage('francoisewussler','peut-être sœurs')}. L’acte qui le prouverait n’a pas encore été trouvé.</p>
 <p class="r-more">${heritagePassage('puitsreumaux','Adolphe et Charles, le 26 mars 1925')}</p>
 <figure><button class="wide" data-photo="${gallery.indexOf(reumauxPhoto)}" aria-label="Agrandir la photographie du site du puits Reumaux">${img('reumaux',reumauxPhoto[4].alt,'width="900" height="600" loading="lazy"')}</button><figcaption>Le site du puits Reumaux le 3 octobre 2017. ${photoCredit(reumauxPhoto[4])}</figcaption></figure>`],
 ['Deux mois après Luisenthal',`<p>Le 7 février 1962, un coup de grisou tue ${heritageLink('MIN6','299 mineurs à Luisenthal')}, près de Völklingen. La mine se trouve à une quinzaine de kilomètres de Merlebach, de l’autre côté de la frontière. Quand la roche craque au puits Reumaux, deux mois ont passé.</p>`],
 ['Le rapport à retrouver',`<p>Le rapport de sauvetage n’a pas encore été retrouvé. À Saint-Avold, les archives industrielles gardent un dossier sur les accidents collectifs de 1948 à 1983 et les revues de presse des Houillères. On ignore si ce sauvetage y figure. Le ${heritageLink('R12','travail de Sébastien Mellard')} sur les accidents des Houillères donne une autre piste. Son relevé est anonyme.</p>
 <p class="r-more">${heritagePassage('mineurde1962','Les cotes à demander')}</p><button class="btn" data-letter="10">Demander le rapport ${ic('arrow')}</button>`]
];
function rescuePage(){
 return `<article class="heritage rescue" aria-labelledby="r-title">
 <section class="r-front">
 <div class="h-deck">
 <h1 id="r-title">${rescueTitle}</h1>
 <p>Le 10 avril 1962, au puits Reumaux de Merlebach, un éboulement enferme Lucien Leydinger et René Pfeiffer au fond d’une galerie. Lucien a <span class="nb">vingt-cinq ans</span>.</p>
 <div class="h-tools"><button class="btn" data-listen>Écouter · 3 min ${ic('play')}</button><button class="pill" data-down>Descendre ${ic('down')}</button><button data-heritage-copy>Partager</button><button data-act="print">Imprimer</button><span role="status" id="h-status"></span></div>
 </div>
 <figure>${img('galerie','Deux mineurs poussent un wagonnet de charbon dans une galerie boisée','width="1280" height="853" fetchpriority="high"')}<figcaption>Illustration. Les silhouettes sont imaginaires.</figcaption></figure>
 </section>
 <section class="r-deep" aria-label="Les vingt-six heures">
 <div class="r-clock" aria-hidden="true"><b></b><span></span><small></small></div>
 <i class="r-lamp" aria-hidden="true"></i>
 <div class="r-line">
 <p class="r-key"><span aria-hidden="true"><i></i><i></i></span>À gauche, la conduite d’air. À droite, la conduite d’eau. Un tronçon vaut une heure. Les horaires suivent le récit du Républicain Lorrain, de l’éboulement vers midi au retour au jour.</p>
 <ol>${rescueStops.map(rescueStop).join('')}</ol></div>
 </section>
 <section class="r-day">
 <figure>${img('mine-scene','Deux silhouettes devant le chevalement de la mine, dans la lumière','width="1672" height="941" loading="lazy"')}</figure>
 <div><small>Mercredi 11 avril 1962</small><h2>13 h 55</h2><p>Après presque vingt-six heures, Lucien et René retrouvent le jour.</p></div>
 </section>
 <section class="r-notes">
 <p class="r-credit">Illustration. Les silhouettes sont imaginaires. Les bruits de la lecture à voix haute sont reconstitués.</p>
 ${rescueNotes().map(([title,text])=>`<section><h2>${title}</h2><div>${text}</div></section>`).join('')}
 <section class="r-last"><p class="h-finish">Lucien est mort le 2 février 2022, à 85 ans. Après ce mercredi d’avril, il a vécu encore cinquante-neuf ans. Deux de ses cinq enfants sont nés après le sauvetage.</p>
 ${heritageProof('Les sources du récit','R1 R4 R7 R8 R9 R10 R11 R12 R13 R14 R2 LY3 L9 LY49 MH14 LMP3 LMP5 LY23 BLB16 PXR8 PXR3 PXR1 LMW6 WUS2 MIN6 MIN5 MIN2 MIN3 R5 R6')}
 <div class="h-end"><button data-branch="6">Les ancêtres de Lucien ${ic('tree')}</button><button data-nav="6">${heritageTitle} ${ic('arrow')}</button></div>
 <div class="h-imprint">Racines · <a href="https://racines.pieper.fr/recits/lucien">racines.pieper.fr/recits/lucien</a></div></section>
 </section></article>`;
}

// A knock on a metal pipe, close by or from the other side of the fall.
function rescueHit(audio,at,far){
 const out=audio.createGain(),low=audio.createBiquadFilter();
 low.type='lowpass';low.frequency.value=far?760:4200;
 out.gain.value=far?.2:.28;
 low.connect(out).connect(audio.destination);
 for(const [pitch,level,length] of [[311,.9,.75],[803,.5,.42],[1560,.32,.24],[2710,.2,.12]]){
  const tone=audio.createOscillator(),fade=audio.createGain();
  tone.frequency.value=pitch*(far?.985:1);
  fade.gain.setValueAtTime(0,at);
  fade.gain.linearRampToValueAtTime(level,at+.003);
  fade.gain.exponentialRampToValueAtTime(.0008,at+length*(far?1.5:1));
  tone.connect(fade).connect(low);
  tone.start(at);tone.stop(at+1.3);
 }
}
let rescueAudio,rescueBusy=false;
function rescueKnock(button){
 if(rescueBusy)return;
 rescueBusy=true;
 const row=button.closest('.r-stop'),status=button.parentElement.querySelector('[role=status]');
 const beats=[0,.38,.76],answer=1.9;
 status.textContent='';
 try{
  rescueAudio??=new AudioContext();
  rescueAudio.resume().then(()=>{
   const now=rescueAudio.currentTime+.04;
   for(const b of beats){rescueHit(rescueAudio,now+b,false);rescueHit(rescueAudio,now+answer+b,true)}
  }).catch(()=>{});
 }catch{}
 row.classList.add('sent');
 setTimeout(()=>{row.classList.replace('sent','heard');status.textContent='On vous répond.'},answer*1000);
 setTimeout(()=>{row.classList.remove('heard');rescueBusy=false},answer*1000+2000);
}
function rescueAction(button){
 const d=button.dataset;
 if('listen' in d){listen();return true}
 if('voice' in d){voice?.act(d.voice);return true}
 if('knock' in d){rescueKnock(button);return true}
 if('down' in d){
  const first=$('.r-stop h2');
  first.tabIndex=-1;first.focus({preventScroll:true});
  first.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'center'});
  return true;
 }
 return false;
}
// The clock reads the time where the lamp is, a little above the middle of the screen.
let stopRescueClock;
function rescueStart(){
 voice?.stop();
 stopRescueClock?.();
 stopRescueClock=null;
 const clock=$('.r-clock');
 if(!clock)return;
 // The single file to keep on a computer has no room for the voice.
 if(location.protocol==='file:')$('[data-listen]')?.remove();
 // The mouse is on its way to the button: the sound can already set off.
 else $('[data-listen]')?.addEventListener('pointerenter',ev=>{if(ev.pointerType==='mouse')loadVoice().catch(()=>{})},{once:true});
 const [time,day,since]=clock.children,rows=$$('.r-stop');
 let previous;
 const read=()=>{
  const middle=innerHeight*.44;
  const row=rows.findLast(r=>r.getBoundingClientRect().top<=middle)||rows[0];
  rows.forEach(r=>r.classList.toggle('on',r===row));
  const box=row.getBoundingClientRect(),d=row.dataset;
  const hours=+d.at+d.hours*Math.min(1,Math.max(0,(middle-box.top)/box.height));
  const minutes=Math.round(hours*12)*5;
  if(minutes===previous)return;
  previous=minutes;
  const h=Math.floor(minutes/60),m=String(minutes%60).padStart(2,'0');
  time.textContent=(12+h)%24+' h '+m;
  day.textContent=h<12?'mardi 10 avril':'mercredi 11 avril';
  since.textContent=minutes?(h?h+' h '+m:+m+' minutes')+' sous terre':'';
 };
 addEventListener('scroll',read,{passive:true});addEventListener('resize',read);
 stopRescueClock=()=>{removeEventListener('scroll',read);removeEventListener('resize',read)};
 read();
}
