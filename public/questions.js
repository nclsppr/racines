// Questions for the family. No register holds these answers: they are in a drawer, an album or someone's memory.
// The page can be sent, answered from a phone, or printed and filled in by hand.
const asks=[
 // The three answers most ancestors hang on. `on` names the flags of the records waiting behind the link.
 {q:'Comment s’appelaient les parents d’Yvette Breyer ?',on:['breyer'],id:5,
  know:'Sans doute Guillaume Breyer et Marie Kupper, mariés à Merlebach le 2 juin 1920. Aucun acte retrouvé ne les nomme encore comme ses parents.',
  look:'Le livret de famille d’Yvette et Willy, mariés à Merlebach le 27 août 1952. Ou le faire-part de Marie Kupper, morte en juin 1971.'},
 {q:'Comment s’appelaient les parents de Liliane Crouvoisier ?',on:['hyp'],id:7,
  know:'Sans doute Joseph Crouvoisier et Élise Hubsch, mariés à Riedseltz le 22 mai 1923. Trois arbres le disent, aucun acte ne le montre encore.',
  look:'Le livret de famille de Lucien et Liliane. Ou les faire-part de Joseph, mort en janvier 1981, et d’Élise, morte en juin 1995.'},
 {q:'Où reposent Émile Leydinger et Rose Walter ?',on:['leydinger','walter'],id:12,
  know:'Ils se marient à Freyming le 22 août 1928. Leurs parents sont sans doute Jean Leydinger et Marguerite Mohr pour lui, Georges Walter et Anne Wussler pour elle.',
  look:'Leur livret de famille, ou une photo de leur tombe. Les dates gravées mèneraient à leurs actes de décès, qui nomment d’ordinaire les parents.'},
 // Faces to name. The numbers are places in the album.
 {q:'Où sont Yvette et Micheline ?',photos:[7,8],
  know:'Les légendes disent qu’elles sont sur les deux photos, sans montrer leur place. À gauche, 52 élèves de l’école Sainte-Barbe. À droite, la communion du 9 juin 1941. Yvette Breyer et Micheline Pieper ont treize ans.'},
 {q:'Qui sont les quatre personnes derrière la table ?',photos:[11],
  know:'Willy pose devant le magasin en blouse claire, avec sa sœur Maria en tablier. La légende ne donne pas les autres noms. En juillet 1949, Willy cherchait deux apprentis.',
  also:'L’affiche annonce une quinzaine du 20 août au 3 septembre. Après la guerre, le 20 août tombe un samedi en 1949 et un dimanche en 1950. Laquelle des deux ?'},
 {q:'Qui sont les invités de 1927 ?',photos:[14],
  know:'Le 9 mai 1927 à Merlebach, Auguste Pieper, le frère aîné de Willy, épouse Madeleine Babilon. Reconnaissez-vous quelqu’un autour d’eux ?'},
 {q:'Qui sont ces mariés ?',photos:[2],tall:true,
  know:'Le carton porte le nom d’Alb. Kuban, photographe à Sarrebruck et à Forbach. La photo était rangée avec les papiers de Marguerite Muller et d’Auguste Pieper, mariés à Sarreguemines le 8 février 1901. <span class="nb">Est-ce eux ?</span>'},
 {q:'Qui est ce couple ?',photos:[23],
  know:'La photo accompagne le tableau des descendants de Pierre Muller et de Marie Dorr, mariés à Merlebach le 18 octobre 1872. Le document ne dit pas qui pose. <span class="nb">Est-ce bien eux ?</span>'},
 {q:'Où Willy a-t-il porté cet uniforme ?',photos:[5],detail:'insigne-121',tall:true,
  know:'Le nombre 121 est sur son col et sur un insigne à huit côtés. L’insigne connu du 121ᵉ régiment d’infanterie est différent, avec un château et un soleil. Qui reconnaît celui de Willy ?'},
 // Memories to tell.
 {q:'Quel frère retrouve Lucien à sa sortie de la mine ?',dossier:['fratries',2],
  know:'Le 11 avril 1962, un photographe de presse montre Lucien auprès de son frère, mineur lui aussi. Le journal ne donne pas son prénom.'},
 {q:'Dans quelle ville Rose Walter est-elle née ?',dossier:['parentsrose',1],
  know:'En Allemagne, en 1908. Un index cache le nom de la commune et laisse compter onze lettres. Berghaupten, en Forêt-Noire, est la meilleure piste.'},
 {q:'Quels toits l’entreprise Pieper a-t-elle couverts ?',dossier:['atelier',6],
  know:'Une école, une église, la maison d’un voisin ? Un ancien apprenti ou un client s’en souvient peut-être. Le nom de la rue suffit.'},
 {q:'Quels mots, quelles chansons, quels plats sont restés ?',
  know:'Un juron en platt, une berceuse, la recette des jours de fête. Écrivez-les comme ils se prononcent. Ou enregistrez la voix de quelqu’un qui les connaît encore.'}];
const asksUrl='https://racines.pieper.fr/questions', waitingOn=a=>people.filter(p=>a.on.some(flag=>p[flag])).length;
const asksWeight=()=>asks.reduce((n,a)=>n+(a.on?waitingOn(a):0),0);
const askWords=['zéro','une','deux','trois','quatre','cinq','six','sept','huit','neuf','dix','onze','douze','treize','quatorze','quinze','seize'];
function asksPage(){
 const card=(a,i)=>{
  const more=a.id?`<button class="under" data-id="${a.id}">Voir sa fiche ${ic('next')}</button>`:a.dossier?`<button class="under" data-dossier="${a.dossier[0]}" data-section="${a.dossier[1]}">Ce qu’on sait déjà ${ic('next')}</button>`:'';
  const pictures=a.photos?`<div class="ask-photos">${a.photos.map(n=>`<button data-photo="${n}" aria-label="Agrandir : ${e(gallery[n][1])}">${img(gallery[n][0],gallery[n][1],'loading="lazy"')}</button>`).join('')}${a.detail?`<button data-photo="${a.photos[0]}" aria-label="Agrandir : ${e(gallery[a.photos[0]][1])}">${img(a.detail,'Le col et l’insigne, agrandis','loading="lazy"')}</button>`:''}</div>`:'';
  return `<li class="ask${a.on?' key':a.photos?a.detail?' pair close':a.photos.length>1?' pair':a.tall?' tall':' face':' tale'}" id="question-${i+1}">${pictures}<div>${a.on?`<p class="ask-count"><b>${waitingOn(a)}</b> ancêtres en attente</p>`:''}<h3>${a.q}</h3><p>${glue(a.know)}</p>${a.also?`<p>${glue(a.also)}</p>`:''}${a.look?`<p class="ask-look"><b>À chercher</b> ${glue(a.look)}</p>`:''}<div class="ask-lines" aria-hidden="true"><i></i><i></i><i></i></div><div class="row"><button class="pill" data-ask="${i}"><span>Répondre</span></button>${more}</div></div></li>`};
 const part=(title,text,test)=>`<h2>${title}</h2><p class="ask-lead">${text}</p><ol class="ask-list">${asks.map((a,i)=>test(a)?card(a,i):'').join('')}</ol>`;
 return `<section class="asks"><div class="ask-top"><h2>Qui se souvient ?</h2><p class="ask-lead">Certaines réponses ne sont dans aucun registre. Elles dorment dans un tiroir, dans un album ou dans la mémoire de quelqu’un. Une réponse partielle aide déjà.</p>
 <div class="row"><button class="btn" data-act="send-asks">${ic('external')}<span>Envoyer ces questions</span></button><button class="pill" data-act="print">${ic('file')}<span>Imprimer la liste</span></button></div>
 <p class="sm">« Répondre » prépare un message. Vous choisissez à qui l’envoyer. Rien n’est enregistré sur ce site.</p></div>
 ${part('Trois réponses pour '+thousands(asksWeight())+' ancêtres','Sur '+thousands(people.length-1)+' ancêtres, '+thousands(asksWeight())+' dépendent de trois liens qu’aucun acte ne prouve encore. Un nom donné de mémoire oriente la recherche. Un papier la termine.',a=>a.on)}
 ${part('Des visages à nommer','<span class="on-screen">Touchez une photo pour l’agrandir.</span>',a=>a.photos)}
 ${part('Des souvenirs à raconter','Pas besoin de papier pour celles-ci.',a=>!a.on&&!a.photos)}
 <p class="ask-foot">Merci de rendre cette feuille à la personne qui vous l’a donnée. Les réponses rejoindront l’arbre de la famille, sur racines.pieper.fr</p></section>`;
}
// On a phone the question opens in the messaging app the reader picks, ready for the answer. Elsewhere it is copied.
function answerAsk(i,b){
 const text=`« ${asks[i].q} »\n${asksUrl}\n\nMa réponse : `,say=x=>b.firstElementChild.textContent=x;
 if(navigator.share)navigator.share({text}).catch(()=>{});
 else if(navigator.clipboard?.writeText)navigator.clipboard.writeText(text).then(()=>say('Question copiée, à coller dans un message'),()=>say(asksUrl));
 else say(asksUrl);
}
