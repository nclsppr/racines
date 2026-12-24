'use strict';
// Les collatéraux et les rapprochements n'entrent jamais dans le calcul des Sosa.
// Chaque passage renvoie aux sources qui le justifient, y compris les désaccords.
const dossiers = {
  yvette: {
    title: 'Yvette et Micheline',
    subtitle: 'Deux camarades à Sainte-Barbe, puis une tante et sa nièce.',
    ids: [5, 4, 2, 8, 9], image: 7,
    sections: [
      ['Merlebach, le 30 janvier 1928',
       'La table des naissances de Merlebach inscrit Marguerite Ivette Breyer à la ligne qui suit Juliette Breyer. Le numéro 24 permet de retrouver son acte. Le fichier des décès reprend les mêmes jour, mois et année avec un Y et le nom de Freyming-Merlebach, adopté après la fusion de 1971.',
       ['BR2','BR8','BR1']],
      ['Deux filles de 1928',
       'Sur la photo de classe de l’école Sainte-Barbe, la famille a reconnu Yvette Breyer et Micheline Pieper. Elles ont moins de deux mois d’écart. Elles se retrouvent sur le cliché de la communion solennelle du 9 juin 1941 à Merlebach. Yvette a treize ans. La photo de classe, elle, ne porte pas de date connue.',
       ['D2','BR9'], [7,8]],
      ['Comment Yvette est devenue la tante de Micheline',
       'Auguste Pieper et Marguerite Muller ont notamment deux fils, Auguste et Guillaume, dit Willy. Le premier épouse Madeleine Babilon le 9 mai 1927 à Merlebach. Leur fille Micheline est donc la nièce de Willy. Le 27 août 1952, Yvette épouse Willy et devient la tante par alliance de sa camarade. La table de Merlebach réunit « Pieper Frédéric » et « Breyer Yvette » sous le numéro 80.',
       ['D','BR9','BR3','B']],
      ['Chez Willy et Yvette',
       'Le tableau familial recense quatre enfants, deux filles et deux garçons. Gérard, le dernier, est le père de Nicolas. Son avis de décès de 2016 mentionne bien un frère et plusieurs sœurs. Une autre photographie montre Willy devant son magasin avec Maria, sa sœur. Albert, le frère de Micheline, a fait son apprentissage chez son oncle.',
       ['B','F','BR9']],
      ['À Forbach, le 16 octobre 1997',
       'Yvette a 69 ans à son décès, près de neuf ans après celui de Willy. Trois actes peuvent désormais être comparés pour retrouver ses parents, la naissance n° 24 et le mariage n° 80 de Merlebach, puis le décès n° 379 de Forbach.',
       ['H','I','BR2','BR3']]
    ], letters: [8,1,0]
  },
  breyer: {
    title: 'Les Breyer de Merlebach',
    subtitle: 'Trois naissances et un mariage à comparer avant de reconstituer la fratrie.',
    ids: [5], research: true,
    sections: [
      ['Les parents d’Yvette restent à identifier',
       'Les tables décennales donnent des noms, des dates et des numéros d’actes. Elles ne nomment pas les parents. Les personnes ci-dessous sont des pistes locales. Aucune n’est comptée parmi les ascendants ni présentée comme sœur d’Yvette.',
       ['BR2','BR3']],
      ['Guillaume Breyer et Marie Kupper',
       'À Merlebach, les entrées Breyer et Kupper renvoient toutes deux au mariage n° 39 du 2 juin 1920. Il s’agit du même événement classé aux deux noms. Le mariage précède la naissance d’Yvette de près de huit ans. Il faudra comparer les époux aux parents inscrits dans l’acte de 1928.',
       ['BR4','BR5']],
      ['Juliette Breyer',
       'À la page où figure Yvette, la table de Merlebach donne le 9 novembre 1924 et le n° 157. L’index des décès permet de la suivre jusqu’à Creutzwald, le 3 juillet 2008, acte n° 90. Les deux lignes de la table se suivent parce que le classement est alphabétique.',
       ['BR2','BR7']],
      ['Catherine Irène Breyer',
       'La table de Merlebach inscrit Catherine le 10 janvier 1935, n° 4. Le fichier des décès donne les deux prénoms, la même date de naissance et un décès le 13 avril 2010 à Forbach, n° 144. Comparer les noms des parents dans ces deux actes au couple indiqué pour Yvette.',
       ['BR6','BR7']]
    ], letters: [8,0]
  },
  chantal: {
    title: 'La fratrie de Chantal',
    subtitle: 'À Freyming puis à Cocheren, deux générations de Leydinger apparaissent dans la presse.',
    ids: [3,6,7,2],
    sections: [
      ['Patrick Jean Pierre Leydinger',
       'Né le 2 mai 1959 à Freyming-Merlebach selon le fichier des décès, Patrick meurt à Fos-sur-Mer le 26 novembre 2019, à 60 ans. L’acte porte le n° 113. Un avis publié à Cocheren annonce une messe du souvenir à Belle-Roche pour le 7 décembre suivant.',
       ['LY4','LY5']],
      ['Un frère et plusieurs sœurs',
       'L’avis désigne M. et Mme Lucien Leydinger comme parents de Patrick. Il mentionne aussi son frère, ses sœurs et leurs familles, sans donner leurs prénoms. Le rapprochement avec les parents de Chantal est solide. Pour nommer aussi la mère de Patrick dans un acte, il reste à vérifier le décès de Fos-sur-Mer.',
       ['LY4','L1','L9']],
      ['Une famille de mineurs',
       'En avril 1962, le journal situe Lucien à Freyming et le dit déjà père de trois enfants. Lorsqu’il remonte après le sauvetage, un cliché le montre auprès de son propre frère, lui aussi mineur. Ce frère de Lucien appartient à la génération au-dessus de Patrick. La légende ne donne pas son prénom.',
       ['R1','R2']],
      ['Chantal et Gérard',
       'Chantal Leydinger et Gérard Pieper se marient à Freyming-Merlebach le 21 juillet 1979. Le tableau Pieper–Breyer, le document notarié et l’avis publié en 2016 relient les deux branches de la famille de Nicolas.',
       ['J1','B','F','A']]
    ], letters: [13]
  },
  walter: {
    title: 'Émile Pierre et Rose',
    subtitle: 'Deux lignes à Freyming permettent de retrouver leur mariage. Une stèle offre une autre piste.',
    ids: [6,12,13,3],
    sections: [
      ['Le mariage du 22 août 1928',
       'À Freyming, la table des mariages renvoie au n° 50 pour Émile Pierre Leydinger à la lettre L et pour Rose Walter à la lettre W. La date et le numéro sont identiques. Leur fils Lucien naît huit ans plus tard dans la commune voisine de Merlebach, le 30 août 1936, acte n° 116. Le décès de Lucien nomme ses deux parents.',
       ['LY1','LY2','LY3','L9']],
      ['Le frère de Lucien',
       'Le journal montre les retrouvailles des deux frères en 1962. À Merlebach, on retrouve notamment Émile René Leydinger, enregistré le 16 décembre 1931 sous le n° 242, décédé à L’Hôpital le 9 août 1982, acte n° 35. Ce prénom et ce lieu ne suffisent pas à reconnaître le frère sur la photo. Émile René ne doit pas non plus être confondu avec Émile Pierre, le père de Lucien.',
       ['R1','LY7','LY8']],
      ['Une autre naissance à comparer',
       'Anne figure dans la même table que Lucien, le 15 avril 1933, n° 79. L’index des décès donne Anne Rose Leydinger, née ce jour à Merlebach et décédée à Forbach le 16 février 2025, n° 101. Sa parenté reste à établir.',
       ['LY3','LY8']],
      ['La stèle de Hochwald',
       'Sur la même pierre, rue de France, on lit Leydinger, Walter, Jérôme Pawlak et Herbert Pawlak. L’avis de 2023 confirme que l’épouse d’Herbert portait le nom de naissance Leydinger. La pierre ne précise ni les prénoms du couple Leydinger–Walter ni les liens entre les défunts. Seul un contrôle du registre d’inhumation permettra de préciser qui y repose.',
       ['T1','T2','LY6']]
    ], letters: [12,2,1]
  },
  liliane: {
    title: 'Autour de Liliane Crouvoisier',
    subtitle: 'Neuf noms à comparer de Seltz à Creutzwald, et le souvenir de Sylvain.',
    ids: [7,3,14,15], research: true,
    sections: [
      ['Une fratrie proposée par trois arbres',
       'Les arbres de Strauss, jetienne et Karamol proposent dix enfants, Liliane comprise, pour Joseph et Élise. Les deux premiers nomment Lucien comme conjoint. Les dates ci-dessous concernent des personnes retrouvées sous ces noms. L’identité de leurs parents, et donc leur lien avec Liliane, doit être vérifiée pour chacune.',
       ['L3','L4','L5']],
      ['Roger Joseph Crouvoisier',
       'Né à Seltz le 19 août 1924, décédé à Montauban le 11 juillet 1997, n° 530. Seltz et Riedseltz, lieu du mariage de Joseph et Élise, sont deux communes distinctes du Bas-Rhin.',
       ['L5','CF4']],
      ['Marie-Thérèse Élisabeth Crouvoisier',
       'Sa naissance du 5 mars 1931 figure dans la table de Dieuze. Le fichier des décès renvoie au 19 avril 2008 à Cocheren, acte n° 10.',
       ['CF1','CF4']],
      ['François Laurent Crouvoisier',
       'La table de Dieuze porte ces deux prénoms le 17 novembre 1933. La rubrique donne la date de l’acte. Le registre complet doit encore confirmer le jour de naissance et les parents.',
       ['CF2','L3','L5']],
      ['Denise Antoinette Crouvoisier',
       'Le fichier des décès situe sa naissance à Dieuze le 21 janvier 1935. La table donne le 22 dans la colonne des actes, un décalage possible entre naissance et déclaration. Décès à Freyming-Merlebach le 4 août 1999, n° 206.',
       ['CF2','CF4']],
      ['Bernard René Crouvoisier',
       'Né à Dieuze le 24 février 1936, il meurt le 1er mai 2025 à Forbach, à 89 ans, acte n° 233. Sa notice et la table de Dieuze concordent. L’avis de sa famille ne nomme pas ses parents.',
       ['CF2','CF4','CF5']],
      ['Roland Alfred Crouvoisier',
       'La date de juillet 1941 porte une correction manuscrite dans la table de Dieuze. L’Insee donne le 12 juillet 1941 et le décès du 1er janvier 2021 à Thionville, n° 11.',
       ['CF2','CF4']],
      ['Jean-Marie Crouvoisier',
       'La table de Creutzwald porte Jean Marie au 4 septembre 1946, n° 162. Le décès à Freyming-Merlebach est enregistré le 15 mai 2002 sous le n° 146.',
       ['CF3','CF4']],
      ['Paul Pierre et Françoise Marie Crouvoisier',
       'Les trois arbres citent Paul Pierre. Strauss et jetienne donnent Françoise Marie, Karamol inverse les deux prénoms en Marie Françoise. Il faut vérifier cette identité avant de compter une personne de plus. Bernadette Marie-Thérèse, également inscrite à Dieuze en 1939, reste à part.',
       ['L3','L4','L5','CF2']],
      ['Sylvain, le frère cadet',
       'Nicolas se souvient d’un frère plus jeune que Liliane, décédé pendant son enfance. Aucun des neuf noms proposés par les arbres ne reprend ce prénom. Une date de décès compatible ne suffit pas pour l’identifier. Une image mortuaire, un livret de famille ou un faire-part pourrait donner le nom sous lequel chercher.',
       ['L1','L3','L4','L5']]
    ], letters: [14]
  },
  juvelize: {
    title: 'De Juvelize à Riedseltz',
    subtitle: 'Deux signatures, deux déclarations de naissance et deux dates de mariage à départager.',
    ids: [7,14,15,28,29,30,31,56,57,58,59],
    sections: [
      ['Une noce à Geistkirch',
       'Le 21 janvier 1896, à Juvelize, alors appelée Geistkirch, le registre allemand réunit Johann Baptist Crouvoisier et Marie Félicie Robert. Lui est domestique à Donnelay. Le texte donne Franz Crouvoisier et Viktoria Poste pour ses parents, Alphonse Robert et Marie Sophie Guepratte pour ceux de la mariée. Sur le feuillet suivant, les époux signent Jean Baptiste Crouvoisier et Marie Félicie Robert.',
       ['CJ2','CJ3']],
      ['Deux heures du matin, à deux ans d’intervalle',
       'Joseph Johann Baptist naît le 3 novembre 1896 à Juvelize. Son père déclare sa naissance le jour même. À Riedseltz, Elisabeth Hübsch naît le 25 août 1898 à la même heure. Son père Lorenz, cultivateur, se présente le lendemain. Il nomme son épouse Margaretha Stübel. Les actes permettent de reconnaître Laurent et Marguerite sous leurs prénoms allemands.',
       ['CJ1','CH1']],
      ['Quand Joseph et Élise se sont-ils mariés ?',
       'La mention en marge de la naissance de Joseph, ajoutée le 27 octobre 1923, donne le 22 mai 1923 à Riedseltz. Sur celle d’Elisabeth, on lit le 3 novembre 1923, alors que la mention est datée du 7 juin de cette année. Le 3 novembre est aussi l’anniversaire de Joseph. Certains arbres donnent le 21 mai. Le 22 mai est retenu provisoirement en attendant le registre des mariages.',
       ['CJ1','CH1','L8','H10']],
      ['Le lien à confirmer',
       'Ces deux actes établissent le couple et ses deux filiations. Aucun ne donne la liste de ses enfants. L’acte de naissance de Liliane ou son mariage avec Lucien permettrait de contrôler le rattachement de toute cette branche.',
       ['L9','L3','L4','L5']]
    ], letters: [6,14]
  }
};

dossiers.crouvoisier = {
  title: 'Les enfants Crouvoisier et Robert',
  subtitle: 'À Juvelize, les actes distinguent plusieurs familles du même nom.',
  ids: [14,28,29],
  sections: [
    ['Le foyer de Jean-Baptiste et Marie-Félicie',
     'Les déclarations de naissance de Joseph, Maria Hermina et Alfons Edmund nomment toutes trois Johann Baptist Crouvoisier et Félicie Robert. On peut ainsi établir cette fratrie, même si le lien de Joseph avec Liliane reste à vérifier.',
     ['CJ1','CJ4','CJ5']],
    ['Marie Hermine Germaine Crouvoisier',
     'Inscrite Maria Hermina, née le 1er mars 1898 à Juvelize et déclarée le lendemain. La marge de son acte indique son mariage avec Adrien Humbert le 19 juin 1922 à Juvelize, puis son décès à Dieuze le 31 janvier 1974. L’index français ajoute Germaine et renvoie au décès n° 8.',
     ['CJ4','CF4']],
    ['Alphonse Edmond Crouvoisier',
     'Né le 19 juin 1900 sous les prénoms Alfons Edmund. Une mention en marge donne son mariage avec Suzanne Marie Adam, à Nancy le 14 février 1925. Le fichier des décès le retrouve à Nancy le 21 juin 1984, deux jours après ses 84 ans, acte n° 1074.',
     ['CJ5','CF4']],
    ['Les autres noms à contrôler',
     'Les arbres de Strauss et de jetienne citent aussi Marguerite Virginie, Hubert Eugène, Eugène et Adèle. Les inversions de prénoms et la répétition du prénom Eugène justifient un contrôle individuel des actes.',
     ['L3','L4']]
  ], letters: []
};

dossiers.hubsch = {
  title: 'La famille Hübsch à Riedseltz',
  subtitle: 'Autour d’Élisabeth, six autres enfants proposés pour Lorenz Hübsch et Margaretha Stübel.',
  ids: [15,30,31], research: true,
  sections: [
    ['Élisabeth, appelée Élise',
     'L’acte de 1898 identifie ses deux parents. Colette Joeckel attribue six autres enfants au couple à Riedseltz. Les détails de ces six notices sont ceux de son arbre, à confronter à chaque déclaration de naissance.',
     ['CH1','H9']],
    ['Joseph Hübsch et Anne Marie Hübsch',
     'Joseph serait né le 17 mai 1880. L’arbre le marie à Marie Monique Schaub à Hagondange le 10 juin 1910 et situe son décès le 16 mai 1960 à Hœrdt. Pour Anne Marie, il propose une naissance en 1882, un mariage avec Michel Burckardt à Riedseltz en 1912 et un décès à Haguenau en 1973.',
     ['CH2','CH3']],
    ['Marguerite et Alphonse Hübsch',
     'Joeckel donne pour Marguerite les dates du 11 mai 1884 et du 26 janvier 1960. Elle place la naissance d’Alphonse le 18 décembre 1886 et son décès le 16 février 1957 à Riedseltz.',
     ['CH4','CH5']],
    ['Jacques et Marie Catherine Hübsch',
     'L’arbre situe la naissance de Jacques le 10 mars 1890 et celle de Marie Catherine le 3 août 1891. Il donne pour cette dernière un mariage avec Guillaume Höschler le 16 février 1914 à Neunkirch-lès-Sarreguemines.',
     ['CH6','CH7']]
  ], letters: []
};

function dossierLink(key, label='', section) {
  const d=dossiers[key];
  return `<button class="member" data-dossier="${key}" ${section===undefined?'':'data-section="'+section+'"'}>
    ${ic('book')}<span><b>${e(label||d.title)}</b><small>${e(label?d.title:d.subtitle)}</small></span>${ic('next')}</button>`;
}

function dossierLinks(id) {
  const keys=Object.keys(dossiers).filter(key=>dossiers[key].ids.includes(id));
  return keys.length ? `<div class="group"><div class="hint">Histoires et parentés</div>${keys.map(k=>dossierLink(k)).join('')}</div>` : '';
}

function dossierResults(terms) {
  return Object.entries(dossiers).flatMap(([key,d])=>{
    const matches=text=>terms.every(t=>fold(text).includes(t));
    if(matches(d.title+' '+d.subtitle))return [dossierLink(key)];
    return d.sections.flatMap(([label,body],i)=>matches(label+' '+body)?[dossierLink(key,label,i)]:[]);
  });
}

function dossierGrid() {
  return `<section class="kin"><h2>Les générations précédentes</h2>
    <p>Les frères et sœurs, les oncles et les tantes ont aussi leur histoire. Chaque dossier indique les liens établis et les pistes à vérifier.</p>
    <div class="trio mt">${Object.entries(dossiers).map(([key,d])=>
      `<button class="sheet pad essay" data-dossier="${key}">
        <div class="eyebrow">${d.research?'Parenté à vérifier':e(short(P[d.ids[0]]))}</div>
        <h3>${e(d.title)}</h3><p>${e(d.subtitle)}</p>
        <span class="under mt">Lire le dossier ${ic('arrow')}</span></button>`).join('')}</div></section>`;
}

function dossier(key,section) {
  const d=dossiers[key];
  const body=d.sections.map(([label,body,refs,photos],i)=>
    `<section id="passage-${i}" class="passage">
       <h3>${e(label)}</h3><p>${e(body)}</p>
       ${photos?`<div class="prints">${photos.map(j=>`<button data-photo="${j}">${img(gallery[j][0],gallery[j][1])}<small>${e(gallery[j][1])}</small></button>`).join('')}</div>`:''}
       <details><summary>Sources · ${refs.join(' · ')}</summary>${refs.map(ref).join('')}</details>
     </section>`).join('');
  modal(e(d.title),`<p class="sm">${e(d.subtitle)}</p>
    ${d.research?'<p class="alert mt">Parentés à vérifier. Ces rapprochements ne modifient pas l’ascendance.</p>':''}
    ${body}
    <h3>Dans l’arbre</h3>${d.ids.map(id=>member(P[id])).join('')}
    ${d.letters.length?'<h3>Retrouver les actes</h3>':''}
    ${d.letters.map(i=>`<button class="member" data-letter="${i}">${ic('file')}${e(requests.find(r=>r[0]===i)[2])}${ic('next')}</button>`).join('')}
    <button class="pill mt" data-act="dossiers">Tous les dossiers</button>`,'story');
  if(section!==undefined)$('#passage-'+section)?.scrollIntoView({block:'start'});
}
