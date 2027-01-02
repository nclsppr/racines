// Exercer les fiches et les liens réciproques avec les fonctions utilisées sur le site.
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';
const read=f=>readFileSync(new URL('../public/'+f,import.meta.url),'utf8');
const elements={};
const document={
 querySelector:key=>elements[key]??={innerHTML:'',dataset:{},focus(){},showModal(){},querySelector:()=>({focus(){}})},
 querySelectorAll:()=>[]
};
const script=['data','images','icons','main','pages','branches','archive','proches','familles','heritage'].map(k=>read(k+'.js')).join('\n');
const check=`
assert.equal(kinship.get(965485).get(965467).possible,false);
assert.equal(kinship.get(965486).get(965485).possible,true);
assert(!kinship.get(965486).has(965499));
assert(kinship.get(965467).get(28).possible);
for(const child of [965469,965472,965482]) {
  for(const id of [965467,965468])assert.equal(kinship.get(child).get(id).possible,false);
}
assert.equal(kinship.get(965490).get(960053).role,'Parents');
assert(!kinship.get(965490).has(965489));
assert.equal(kinship.get(965491).get(965492).role,'Union');
assert(familyDocument('crouvoisier',8).includes(data.sources.APC2.url));
assert(familyDocument('liliane',5).includes(data.sources.CF5.url));
assert.equal(kinship.get(965501).get(112).possible,true);
assert(kinship.get(965595).get(965523).possible);
assert.equal(kinship.get(965531).get(966003).role,'Enfants');
assert(!P[204].mother&&!P[204].father);
// Heimsbrunn. Les neuf collatéraux sont baptisés, la filiation de Vincent reste proposée.
const rimelin=kinSections.rimelin.slice(3);
assert.equal(new Set(rimelin).size,10);
for (const id of rimelin) {
 const child=P[id]||relatives[id];
 assert(child.baptism&&!child.born,id);
 assert.equal(disputed.has(id),id===716);
 for(const parent of [1432,1433])assert.equal(kinship.get(id).get(parent).possible,id===716);
}
assert.equal(relatives[940040].baptism,'22 septembre 1700');
assert.equal(relatives[940041].baptism,'17 décembre 1704');
assert(P[2866].sources.includes('RM23'));
assert.equal(P[1432].baptism,'1666');
for(const id of kinSections.octobrenicolas.slice(2)){
 const child=P[id]||relatives[id];
 assert(child.baptism&&!child.born&&!child.died,id);
 for(const parent of [2864,2865])assert.equal(kinship.get(id).get(parent).possible,id===1432);
}
assert(familyDocument(...passagesDirects.octobrenicolas).includes(data.sources.RM16.url));
assert(familyDocument(...passagesDirects.rimelin).includes(data.sources.RM23.url));
for(const id of [965239,965240])assert(disputed.has(id));
// Hargarten. Les deux demi-sœurs ont le même père et chacune sa mère.
for(const [id,mother,other] of [[389,779,960397],[960457,960397,779]]){
  assert.equal(kinship.get(id).get(778).role,'Parents');
  assert.equal(kinship.get(id).get(mother).role,'Parents');
  assert(!kinship.get(id).has(other));
}
assert.equal(kinship.get(389).get(960457).role,'Demi-sœur');
assert.equal(kinship.get(960457).get(389).role,'Demi-sœur');
assert.equal(P[778].born,'1715');
assert.equal(P[778].baptism,'7 mars 1715');
assert(!P[779].baptism);
assert.equal(P[389].baptism,'6 septembre 1750');
assert.equal(relatives[960457].baptism,'31 octobre 1757');
assert(familyDocument(...passagesDirects.borrhargarten).includes(data.sources.HAR3.url));
// Mariaposching : les quatre frères et la sœur de Marie, puis les deux noces d’Ursula Stich.
for(const id of [3098,960443,960444,960445])assert.equal(kinship.get(3084).get(id).role,'Fratrie');
assert.equal(P[3098].baptism,'5 juillet 1656');
assert.equal(P[6168].burial,'12 janvier 1688');
assert.equal(relatives[960444].baptism,'23 juillet 1658');
assert.equal(kinship.get(6169).get(960450).role,'Fratrie');
assert(disputed.has(960450));
const fratrieSchirman=childrenOf(974955).filter(i=>parentsOf(i).includes(974954));
assert.equal(fratrieSchirman.length,10);
for(const [i,n] of [2,4,5,7,8,9,10,1,12].entries()){
 assert(fratrieSchirman.includes(975023+i));
 assert(relatives[975023+i].sources.includes('VKS'+n));
}
assert.deepEqual(parentsOf(975041),[975036,975037]);
assert.deepEqual(parentsOf(975042),[975043,975044]);
assert.equal(kinship.get(975020).get(975022).role,'Père adoptif');
assert.equal(kinship.get(975022).get(975020).role,'Fils adoptif');
assert(!kinship.get(975020).get(975022).possible);
assert(!kinship.get(975021).has(975022));
for(const child of [975020,975021]){
 assert(disputed.has(child));
 for(const parent of [960381,968028])assert(kinship.get(child).get(parent).possible);
}
for(const [i,child] of [975013,975014,975015,975016,975017].entries()){
 assert.deepEqual(parentsOf(child),[975010,974982]);
 assert(relatives[child].sources.includes('JMO'+(6+i)));
}
assert.deepEqual(parentsOf(974908),[975210,975211]);
assert.deepEqual(parentsOf(975012),[975212]);
assert(kinship.get(975012).get(975212).possible);
for(const [id,date] of [[974908,'14 décembre 1913'],[975013,'27 août 1889'],[974982,'25 octobre 1932'],[975012,'8 février 1900']])
 assert.equal(relatives[id].died,date);
for(const [slug,ref] of [['filsanne','PECN1'],['augustemoulin','PECN5'],['deuxmelingue','PECN3'],['deuxbattlogg','PECN7'],['henricusmang','SFT98'],['baptemessuhm','GBSU3']])
 assert(familyDocument(...passagesDirects[slug]).includes(e(data.sources[ref].url)),slug);
assert(disputed.has(960382)&&kinship.get(960373).get(960382).possible);
assert(relatives[901007].sources.includes('PPM37'));
for(const [slug,ref] of [['morgenster','MGS0'],['pompesmorgenster','MGS30'],['binaud','PFD67'],['zingueurs','PFD68'],['noelpieper','PLU19'],['pieperdillingen','PLU21'],['ludwigpieper','PLU10'],['alfredsaintrambert','ICR5'],['albertmichel','PPM37']]){
  assert(familyDocument(...passagesDirects[slug]).includes(e(data.sources[ref].url)),slug);
}
for(const spouse of [960455,960456])assert.equal(kinship.get(960448).get(spouse).role,'Union');
assert(relatives[960448].sources.includes('FK144'));
assert.equal(kinship.get(960454).get(12337).role,'Union');
assert.equal(kinship.get(12336).get(960449).role,'Fratrie');
assert(familyDocument(...passagesDirects.pecheurdanube).includes(data.sources.FK131.url));
assert(familyDocument('crouvoisier',35).includes(data.sources.VPT12.url));
for(const id of [965596,965598]){
  assert.equal(kinship.get(id).get(960287).possible,false);
  assert.equal(kinship.get(id).get(965600).possible,true);
}
for(const id of [965605,965606,965607,965608]){
  assert.equal(kinship.get(id).get(960287).role,'Grand-mère');
  assert.equal(kinship.get(id).size,1);
}
assert(!kinship.get(965602).has(965601));
assert(!kinship.get(965603).has(960287));
assert.equal(relatives[930020].occupation,'Restaurateur');
assert.equal(relatives[965711].died,'9 novembre 1937');
assert(relatives[960096].occupation.includes('service de santé'));
for(const [a,b] of [[965718,965722],[965719,965723],[965721,930014],[965721,930021],[965726,965718],[965733,965724]]){
  assert(kinship.get(a).get(b).possible&&kinship.get(b).get(a).possible);
}
for(const [a,b] of [[965724,965730],[965725,965732],[965726,965731]]){
  assert.equal(kinship.get(a).get(b).role,'Union');
  assert(!kinship.get(a).get(b).possible);
}
assert(!kinship.get(965721).has(965718));
assert(!kinship.get(965726).has(930014));
assert(!P[115].father && P[115].mother===231);
assert.equal(P[1854].mother,3709);
assert.equal(P[1855].father,3710);
assert(!kinship.get(965626).has(457) && !kinship.get(965626).has(965625));
assert.equal(kinship.get(965626).get(456).possible,true);
assert(kinship.get(965609).get(231).role==='Union');
assert(kinship.get(965612).get(462).possible);
assert(kinship.get(965648).get(114).possible);
assert(kinship.get(965668).get(459).possible);
assert(!P[50].father && P[50].mother===101);
assert.deepEqual(parentsOf(50),[101]);
assert(saulnoisPaths(false).includes('data-id="1852"'));
assert(saulnoisPaths(true).includes('data-id="3708"'));
assert(familyDocument(...passagesDirects.livremohr).includes(data.sources.CGPM57.url));
assert(familyDocument(...passagesDirects.annemohrparis).includes(data.sources.MZMPARIS.url));
assert.equal(kinship.get(966049).get(966048).role,'Parents');
assert.equal(kinship.get(966049).get(966048).possible,false);
assert.equal(kinship.get(966048).get(50).possible,true);
assert.equal(kinship.get(966048).get(51).possible,true);
assert.equal(kinship.get(966027).get(966025).role,'Parents');
assert.equal(kinship.get(966024).get(103).role,'Parents');
assert(!kinship.get(966027).has(103));
assert(!kinship.get(966028).has(102));
assert.equal(relatives[966049].born,'21 décembre 1914');
const portrait=werbelnPortrait();
assert.deepEqual([...portrait.matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1])),[965310,965312,965317,965309,965311,965314,965308,965315,965307,965313]);
assert.equal((mangPaths().match(/data-(?:relative|id)=/g)||[]).length,11);
const markup=relativesIndex();
assert(kinList.length>100);
// The list is written a hundred rows at a time: unroll it to the end, everyone must be there once.
let unrolled=markup;
while(restOf('proches'))unrolled+=nextRows('proches');
const listed=[...unrolled.matchAll(/data-relative="([0-9]+)"/g)].map(m=>m[1]);
assert.equal(listed.length,kinList.length);
assert.equal(new Set(listed).size,kinList.length);
for(const p of kinList){
 const id=p.id;
 assert(!P[id]&&kinship.get(id).size&&P[familyTrail.get(id).anchor],id);
 const chain=routeToKin(id);
 assert.equal(chain.at(-1).id,id);
 assert(chain.length<=kinList.length);
 relativePage(id);
 assert(box.innerHTML.includes('Ce qui nous relie'));
 const body=box.innerHTML;
 assert(body.includes(e(nameOf(p))),id);
 for(const [other,link] of kinship.get(id)){
  assert(kinship.get(other).get(id).possible===link.possible,id);
  assert(body.includes((P[other]?'data-id=':'data-relative=')+'"'+other+'"'),id);
 }
 assert(!body.includes('undefined'),id);
}
for (const key of Object.keys(kinSections)){
 const [d,i]=passagesDirects[key];
 assert(dossiers[d].sections[i]);
 const buttons=expandKin(d,i);
 for(const id of kinSections[key]){
   assert(kinName(id),key);
   assert(buttons.includes((P[id]?'data-id=':'data-relative=')+'"'+id+'"'),key);
 }
}
for (const p of people){
 selected=p.id;
 profile();
 assert(!$('#profile').innerHTML.includes('undefined'),p.id);
}
for(const id of [960041,960062,960063,960064,960065,960066,960067,960068,960069,960070,960071,960072,960073]){
 for(const parent of [960043,960044])assert.equal(kinship.get(id).get(parent).possible,false,id);
}
for(const [a,b] of [[960040,960041],[960073,960082],[960069,960080]]){
 const link=kinship.get(a).get(b);
 assert.equal(link.role,'Union');
 assert(!link.possible);
 assert.equal(entries.filter(x=>x.type==='Mariage'&&x.p.id===a&&x.other?.id===b).length,1);
}
for(const id of [72,120,126,204]){
 selected=id;
 profile();
 const child=P[id].child;
 assert(P[child].wedding_comment && $('#profile').innerHTML.includes(e(P[child].wedding_comment)),id);
}
assert.equal(relatives[902113].died,'31 janvier 1891');
assert(relatives[902113].sources.includes('PMT4'));
for(const i of [902135,902137])assert.deepEqual(parentsOf(i),[902107,902113]);
for(const i of [974584,974585,974586,974587,974588,974589])assert.deepEqual(parentsOf(i),[974583,902135]);
assert.equal(relatives[902135].died,'18 février 1893');
assert.deepEqual(parentsOf(974583),[974595,974596]);
assert.deepEqual(parentsOf(974596),[974600,974601]);
assert.deepEqual(parentsOf(974597),[974598,974599]);
for(const i of [974603,974691,974763,974764])assert.deepEqual(parentsOf(i),[974598,974599]);
assert.deepEqual(parentsOf(974760),[974597]);
assert.equal(relatives[974760].died,'24 juillet 1955');
assert.equal(relatives[974603].born,'5 novembre 1861');
assert.equal(kinship.get(974691).get(974762).role,'Union');
assert.equal(kinship.get(974603).get(974761).role,'Union');
assert.equal(kinship.get(974602).get(974690).role,'Union');
assert.equal(relatives[974690].died,'14 septembre 1990');
for(const i of [974604,974605,974606,974602])assert.deepEqual(parentsOf(i),[974583,974597]);
assert.equal(relatives[974604].died,'29 mars 1918');
assert.equal(relatives[974586].died,'2 juillet 1887');
assert.equal(relatives[974587].died,'24 juillet 1970');
assert.equal(relatives[974588].died,'7 septembre 1890');
assert.equal(relatives[974589].died,'17 juillet 1891');
assert.equal(relatives[902136].died,'23 décembre 1891');
assert.equal(relatives[902136].occupation,'Vernisseur');
assert.equal(relatives[902107].died,'24 août 1898');
assert.equal(relatives[902107].occupation,'Cloutier · Journalier');
const bernards=expandKin(...passagesDirects.bernardprintz);
for (const n of [902107,902136,902142,902144]){
 assert(bernards.includes('data-relative="'+n+'"'));
 assert(bernards.includes(e(nameOf(relatives[n])+' · '+dates(relatives[n]))));
}
assert(disputed.has(72));
assert.equal(P[60].wedding,'20 novembre 1796 à Riedseltz (Bas-Rhin)');
assert(P[63].sources.includes('CH27'));
assert.equal(kinship.get(967029).get(126).possible,false);
for(let id=968419;id<=968426;id++)assert.deepEqual(parentsOf(id),[968418,968417]);
assert(disputed.has(968417));
assert.equal(relatives[968417].died,'19 août 1867');
assert.equal(relatives[968417].burial,'21 août 1867');
assert.deepEqual(parentsOf(967030),[967051,967052]);
assert.equal(kinship.get(965899).get(5409).possible,false);
assert.equal(kinship.get(965899).get(5409).role,'Union');
assert.deepEqual(parentsOf(960317),[378,379]);
assert(kinship.get(960319).get(378).possible);
assert.equal(P[191].birth,'2 JUL 1788');
assert.equal(P[191].baptism,'4 juillet 1788');
assert(!disputed.has(94)&&!disputed.has(189)&&disputed.has(379));
for(const [a,b] of [[967003,967004],[967017,967015],[967016,967018],[960045,960046],[967030,967029]]){
 assert.equal(kinship.get(a).get(b).role,'Union');
}
for(const [a,b] of [[967017,967018],[967015,967016],[967034,960060],[960046,967031],[967005,120]]){
 assert(kinship.get(a).get(b).possible);
}
for(const id of [968201,968224,968225])assert.equal(kinship.get(968202).get(id).role,'Union');
// L’affichage lie les jours à leur mois par des espaces insécables.
const plain=s=>s.replace(/\u00a0/g,' ');
const anne=plain(relativeBody(968202));
assert(anne.includes('24 mars 1795 · Paris') && anne.includes('Divorce'));
for(const id of [968201,968224,968225])assert(anne.includes(e(nameOf(kinName(id)))));
assert(anne.indexOf('3 mars 1794')<anne.indexOf('24 mars 1795'));
assert(anne.indexOf('24 mars 1795')<anne.indexOf('27 janvier 1797'));
assert(!plain(relativeBody(968225)).includes('24 mars 1795'));
assert(relativeBody(968202).includes('24\u00a0mars 1795'));
assert.equal(kinship.get(968228).get(968202).possible,false);
assert.equal(kinship.get(968228).get(968225).role,'Parents');
assert(!kinship.get(968228).has(968224));
assert(!kinship.get(968002).get(960368).possible);
assert(!kinship.get(960368).get(960361).possible);
assert.deepEqual(parentsOf(968002),[960368,968001]);
assert.deepEqual(parentsOf(968006),[974823,974824]);
assert.deepEqual(parentsOf(968001),[974825,974826]);
assert(kinship.get(960362).get(968202).possible);
assert(kinship.get(902121).get(17).possible);
// Le parrain de Bernhard n’est pas assimilé à un père.
assert(kinship.get(13).get(969006).possible);
// The display can cross a reviewed identity without changing parentage, Sosa or the export.
assert.deepEqual(couple(13),[26,27]);
assert.deepEqual(couple(26),[969006,969300]);
assert.deepEqual(couple(27),[969350,969351]);
assert.equal(roseCount(),46);
assert.deepEqual(couple(101),[974221,974222]);
const childrenInBook=(id,n)=>{const a=entourage.families.find(f=>f.id===id).children;assert.equal(a.length,n);assert.equal(new Set(a).size,n);return a};
const nocesMaria=entourage.families.find(f=>f.id===974370);
assert.deepEqual(nocesMaria.adults,[974488,901001]);
assert(!nocesMaria.uncertainCouple&&nocesMaria.married);
assert.equal(nocesMaria.wedding,'21 août 1921 · Mothern, Bas-Rhin, France');
assert.equal(relatives[901001].died,'24 décembre 1966');
assert(!relatives[974488].died);
const fricheKids=childrenInBook(225,12);
assert(fricheKids.includes(225));
assert.equal(fricheKids.filter(n=>relatives[n]?.died?.endsWith('1777')).length,2);
assert.equal(fricheKids.filter(n=>relatives[n]?.died&&n!==974233).length,5);
assert.equal(childrenInBook(935,10).filter(n=>relatives[n]?.given==='Nicolas').length,2);
assert(childrenInBook(59,5).includes(974252));
assert.equal(relatives[974252].born,'mars 1837');
assert.equal(relatives[965481].born,'6 décembre 1903');
assert.equal(relatives[965481].died,'22 juin 1984');
assert.equal(relatives[965479].given,'Marie-Clémentine');
assert(relatives[965479].sources.includes('MRC1'));
assert.equal(relatives[974520].born,'26 février 1871');
assert.equal(relatives[974571].died,'20 juillet 1915');
assert.deepEqual(parentsOf(974571),[974569,974541]);
assert.deepEqual(parentsOf(974572),[974569,974541]);
assert.equal(relatives[974572].born,'1890');
assert.equal(relatives[974572].occupation,'Clerc d’huissier chez Driesbach en 1906');
for(const id of [974537,974540,974541])assert.match(relatives[id].occupation,/dentellière/i);
assert(!entourage.families.find(f=>f.id===974382).uncertainCouple);
assert(entourage.families.find(f=>f.id===974396).uncertainCouple);
assert.equal(relatives[974537].born,'28 juillet 1869');
assert(childrenInBook(974383,4).includes(974537));
assert(childrenInBook(974379,9).includes(974528));
assert(childrenInBook(974380,5).includes(974535));
assert.deepEqual(childrenInBook(974381,1),[974536]);
assert(childrenInBook(974333,9).includes(974262));
assert.equal(kinship.get(960024).get(974260).role,'Identité');
assert(kinship.get(960024).get(974260).possible);
assert.equal(relatives[974262].died,'21 novembre 1938');
assert.equal(P[101].mother,null);
assert.equal(P[101].father,null);
assert(!P[101].birth);
assert.equal(relatives[974220].born,'16 mai 1831');
assert(reviewNote(101).includes('27 ans et 18 jours')&&reviewNote(101).includes('26 ans'));
assert(treeReview(101).includes('data-dossier="originesleydinger"'));
assert(treeReview(974222).includes('Lien avec la mère'));
assert.equal(treeStatus(974221,101),'Rattachement à vérifier');
assert.deepEqual(levels(13,parentsOf).map(r=>r.length),[2,4,8,16,8,6,4]);
assert.equal(treeStatus(26,13),'Filiation probable');
assert.equal(treeStatus(27,13),'Filiation probable');
assert.equal(treeStatus(969006,26),'Rattachement à vérifier');
assert.equal(treeStatus(8459,4229),'Chronologie contradictoire');
assert(treeReview(6).includes('data-branch="13"'));
assert(reviewNote(13).includes('1869')&&reviewNote(13).includes('1882'));
assert(lineage(13).includes('data-relative="969474"'));
for(const [id,review] of identityReviews){
 assert(!sosaFor(review.candidate));
 assert(review.refs.every(k=>S[k].url || (id===101&&['SM1831','SM1858'].includes(k)&&S[k].title.includes('acte n°'))));
 assert.equal(reviewedIdentity(id),review);
 assert(reviewNote(id).includes('Identité possible'));
}
// Les enfants ont les quatre mêmes grands-parents. Ne pas fusionner les Joseph.
const illingenHomes=[974107,974108].map(id=>entourage.families.find(f=>f.id===id));
const illingenKids=new Set(illingenHomes.flatMap(f=>f.children));
assert.equal(illingenKids.size,7);
assert.equal([...illingenKids].filter(id=>relatives[id].note.includes('Hackenspielhaus')).length,5);
for(const home of illingenHomes){
  const grandparents=home.adults.flatMap(id=>[...kinship.get(id).values()].filter(link=>link.role==='Parents').map(link=>link.id));
  assert.deepEqual(grandparents.sort(),[974005,974011,974015,974016]);
}
assert.equal(relatives[974022].given,relatives[974025].given);
assert.notEqual(relatives[974022].born,relatives[974025].born);
assert(naissancesIllingen().includes('5 sur 7'));
assert.equal(P[41].birth,'MAY 1822');
assert(!uncertain(P[21])&&uncertain(P[87])&&uncertain(P[175]));
assert(!trunzlerLine.has(20)&&!trunzlerLine.has(41));
assert([...trunzlerLine].every(n=>P[n].saar));
pistes=false;
assert(allowed(21)&&!allowed(43)&&!allowed(87));
pistes=true;
assert.equal(treeStatus(86,43),'Filiation probable');
assert.equal(treeStatus(42,21),'Filiation probable');
assert.equal(relatives[965758].died,'avril 1959');
assert.deepEqual(parentsOf(974200),[86,87]);
assert.deepEqual(parentsOf(974202),[974201,974200]);
assert.deepEqual(parentsOf(974204),[974202,974203]);
assert.deepEqual(parentsOf(974205),[965748,965749]);
for(let n=974200;n<=974210;n++){
 assert(familyTrail.get(n).possible,'Lien aux Breyer à vérifier pour '+n);
 assert(Object.values(kinSections).some(ids=>ids.includes(n)),'Récit absent pour '+n);
}
for(const [id,review] of parentReviews){
 assert(dossiers[review.story].sections[review.section][2].length);
 assert(reviewNote(id).includes(review.grade.toLowerCase()));
}
assert(!personBySosa.has('52')&&!personBySosa.has('54'));
linkKin(26,969359,'Identité',true);
assert.deepEqual(parentsOf(26),[],'Deux candidats concurrents ne se départagent pas automatiquement');
kinship.get(26).delete(969359);
assert.deepEqual(parentsOf(26),[969006,969300]);
for(const [id,who,parents] of [[969303,26,[969006,969300]],[969359,27,[969350,969351]]]){
 assert.equal(kinship.get(who).get(id).role,'Identité');
 assert(kinship.get(who).get(id).possible&&kinship.get(id).get(who).possible);
 assert(!P[who].father&&!P[who].mother);
 assert.deepEqual(parentsOf(id),parents);
 assert.deepEqual(levels(id,parentsOf).map(row=>row.length),id===969303?[2,4,8,6,6,4]:[2,4,8,4,4,4]);
 const chart=kinzigLine(id);
 assert(chart.includes('data-center="'+id+'"'));
 const targets=[...chart.matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1]));
 assert.deepEqual(targets,levels(id,parentsOf).flat().map(([n])=>n));
 assert(!chart.includes('data-id='));
 assert(kinWarning(familyTrail.get(id)).includes('Rose'));
 assert(bondOf(id).includes('pourrait concerner'));
}
for(const id of Object.keys(relatives).map(Number).filter(n=>n>=969300&&n<=969689)){
 assert(familyTrail.get(id).possible,'Lien à Rose à vérifier pour '+id);
 assert([...Object.values(kinSections),...Object.values(kinzigChildren)].some(ids=>ids.includes(id)),'Récit à relier pour '+id);
}
assert.equal(kinship.get(969302).get(969301).possible,false);
assert.equal(kinship.get(969302).get(969304).possible,true);
assert(kinship.get(969400).get(969413).possible);
assert(!kinship.get(969400).get(969401).possible);
assert.equal(relatives[969301].baptism,'21 juillet 1859');
assert.equal(relatives[969378].baptism,'5 mars 1850');
assert.equal(relatives[969378].born,'4 mars 1850');
assert.equal(relatives[969309].died,'');
assert.deepEqual(childrenOf(969362),[969370,969371,969372,969373,969527,969374,969350,969375,969376,969377,969378,969379,969380,969381]);
assert.deepEqual(childrenOf(969372),[969536,969528,969529,969537,969530,969538,969539,969540]);
assert.deepEqual([...ohlsbachBirths().matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1])),childrenOf(969372));
assert.deepEqual(parentsOf(969323),[969567,969568]);
assert(disputed.has(969323)&&kinship.get(969567).get(969323).possible);
assert.deepEqual(parentsOf(969340),[969575,969576]);
assert.deepEqual(parentsOf(969577),[969498,969499]);
assert.deepEqual(parentsOf(969582),[969583,969584]);
assert.equal(relatives[969584].died,'7 avril 1814');
{
 const ids=[...walterWeddings().matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1]));
 assert.equal(ids.shift(),969312);
 const mothers=new Set([969312]),spouses=new Set();
 assert.equal(ids.length,15);
 while(ids.length){
  const [child,partner,mother]=ids.splice(0,3);
  assert.equal(parentsOf(child)[1],969312);
  assert.equal(parentsOf(partner)[1],mother);
  assert.equal(kinship.get(child).get(partner).role,'Union');
  mothers.add(mother);
  spouses.add(child).add(partner);
 }
 assert.equal(spouses.size,10);
 assert.deepEqual([...mothers],[969312,969584,969315,969607,969627]);
 for(const id of mothers)assert(relatives[id].died);
}
{
 assert.deepEqual(kinSections.alfred,[940009]);
 const marks=[...lyngdalList().split('lyngdal-key')[0].matchAll(/<i class="([^"]*)">(W?)</g)];
 assert.equal(marks.length,100);
 assert.deepEqual(marks.flatMap((m,i)=>m[1]==='merlebach'?[i+1]:[]),[46,84,93,97]);
 assert.deepEqual(marks.flatMap((m,i)=>m[1]==='freyming'?[i+1]:[]),[28,58,62]);
 assert.equal(marks[92][2],'W');
}
assert.deepEqual(parentsOf(969654),[969311,969312]);
assert(disputed.has(969654));
assert.deepEqual(parentsOf(969648),[969333]);
assert.deepEqual(parentsOf(969649),[969548,969541]);
assert.deepEqual(parentsOf(969636),[969629,969623]);
assert.deepEqual(parentsOf(969656),[969400,969401]);
assert.deepEqual(parentsOf(969664),[969400,969401]);

// Une date de confirmation incompatible ne doit pas fusionner les deux cousins.
assert.deepEqual(parentsOf(971594),[971590,971591]);
assert.deepEqual(parentsOf(971556),[971538,971514]);
assert.deepEqual(parentsOf(965876),[971594,971601]);
assert.deepEqual(parentsOf(971539),[2774,2775]);
assert.notEqual(relatives[971539].born,relatives[965300].born);
assert.deepEqual(childrenOf(971524),[971567,971568,971569]);
assert.deepEqual(childrenOf(965876),[971610,965875,971612,971614]);
assert.deepEqual(parentsOf(971554),[971540,971542]);
assert.deepEqual(parentsOf(969684),[969669,969670]);
for(const id of [969687,969688]){
  assert.deepEqual(parentsOf(id),[969684,969685]);
  assert.equal(kinship.get(id).get(969384).role,'Marraine');
  assert.equal(kinship.get(id).get(969689).role,'Parrain');
}
assert(!disputed.has(969684));
for(const [lo,hi] of [[971500,971625],[969684,969689]]){
  for(let id=lo;id<=hi;id++){
    assert(Object.values(kinSections).some(ids=>ids.includes(id)),'Fiche sans récit pour '+id);
    assert(familyTrail.get(id).possible,'Lien à vérifier pour '+id);
  }
}
assert.deepEqual(parentsOf(3078),[6156,6157]);
assert.deepEqual(parentsOf(6156),[12312,12313]);
assert.deepEqual(parentsOf(969725),[3072,3073]);
assert(kinship.get(940013).get(969725).possible);
assert.equal(kinship.get(969725).get(969726).possible,false);
assert.equal(relatives[969726].died,'27 octobre 1745');
assert(relatives[940006].sources.includes('SRW1'));
assert(relatives[969304].occupation.includes('fabrique de cigares'));
assert.equal(relatives[969684].burial,'21 novembre 1861');
assert.deepEqual(parentsOf(971532),[971631,971632]);
assert.deepEqual(parentsOf(971631),[971626,971627]);
assert.equal(childrenOf(971631).length,12);
assert.equal(childrenOf(971532).length,10);
assert.deepEqual(childrenOf(971534),[971659,971536,971590,971660,971661,971662,971537,971538]);
assert.equal(relatives[971667].baptism,relatives[971672].baptism);
for(const id of [3078,6156,969725,969727,969729,969732,971631,971532,971654])assert(disputed.has(id));
for(const [lo,hi] of [[969725,969735],[971626,971683]]){
  for(let id=lo;id<=hi;id++)assert(Object.values(kinSections).some(ids=>ids.includes(id)),'Fiche sans récit pour '+id);
}

assert.deepEqual(parentsOf(969401),[969406,969407]);
assert(!disputed.has(969401)&&disputed.has(969400));
assert(!kinship.get(969401).get(969618).possible);
assert(kinship.get(969359).get(969351).possible);
assert.deepEqual([...childrenOf(969406)].sort(),[969401,969408,969409,969410,969411,969618,969657,969739,969743,969745]);
for(const [id,given,source] of [
 [969344,'Franziska','MWU1'],[969486,'Jakob','MWU3'],[969488,'Heinrich','MWU1'],[969489,'Agatha','MWU1'],
 [960016,'Jacques','EMV39'],[966001,'Maria','SWG30030'],[966002,'Johann','KBT155'],
 [966007,'Elisabeth','SWG8848'],[966008,'Sebastian','SWG6776'],[966031,'Antonie','SWG36075'],
 [974260,'Catherine','MLD32'],[974261,'William','MLD32'],[974265,'John','MLD35'],[974270,'Catherine','MLD42']
]){
 assert.equal(relatives[id].given,given);
 assert(relatives[id].sources.includes(source),id+' / '+source);
}
assert.deepEqual(parentsOf(969747),[969488,969489]);
assert.deepEqual(parentsOf(969748),[969749,969750]);
assert.deepEqual(parentsOf(969310),[969752,969753]);
assert(disputed.has(969310));
assert.deepEqual(parentsOf(969752),[969754,969755]);
assert.deepEqual(parentsOf(969753),[969756,969757]);
assert.deepEqual(parentsOf(969756),[969758,969759]);
assert.deepEqual(parentsOf(969757),[969760,969761]);
for(const id of [969764,969765])assert.deepEqual(parentsOf(id),[969758,969759]);
assert.deepEqual(parentsOf(969766),[969768,969769]);
for(const id of [969762,969763])assert.deepEqual(parentsOf(id),[969756,969757]);
assert.equal(relatives[969759].died,'25 octobre 1823');
assert.equal(relatives[969753].born,'17 octobre 1835');
assert.equal(relatives[969752].born,'18 juillet 1845');
for(const id of [969344,969751])assert.deepEqual(parentsOf(id),[969748,969747]);
for(const id of [974512,974515])assert.deepEqual(parentsOf(id),[966002,966001]);
assert.deepEqual(parentsOf(974514),[974512,974513]);
assert.deepEqual(parentsOf(969745),[969406,969407]);
assert.equal(relatives[969408].born,relatives[969408].baptism);
assert.deepEqual(parentsOf(969740),[969741,969742]);
assert.deepEqual(parentsOf(969744),[969402,969403]);
assert.equal(kinship.get(969739).get(969740).role,'Union');
for(const [i,n] of [[190,3],[191,14]]){
  assert.equal(birthIndex1907(i).split('<a href=').length-1,n);
}
// Le greffe nomme la mère et le tuteur de Frieda, sans établir de paternité.
assert.deepEqual(parentsOf(969737),[969736]);
assert(!disputed.has(969737));
assert.equal(relatives[969737].born,'1er mars 1914');
assert.equal(kinship.get(969737).get(969738).role,'Tuteur');
assert.equal(kinship.get(969738).get(969737).role,'Pupille');
assert(!childrenOf(969738).includes(969737));
for(const [a,b] of [[969738,969430],[969736,969360]]){
  assert(kinship.get(a).get(b).possible&&kinship.get(b).get(a).possible);
  assert.equal(kinship.get(a).get(b).role,'Identité');
  assert.deepEqual(parentsOf(a),[]);
}
for(const id of [969736,969737,969738]){
  assert(kinSections.frieda1914.includes(id));
  assert(familyTrail.get(id).possible);
}
assert.deepEqual(parentsOf(969658),[969659,969660]);
assert.deepEqual(parentsOf(969677),[969412,969411]);
assert.deepEqual(parentsOf(969678),[969412,969411]);
assert.deepEqual(parentsOf(969714),[969712,969713]);
assert.deepEqual(parentsOf(969701),[3074,3075]);
assert.deepEqual(parentsOf(969707),[969705,969706]);
assert.deepEqual(parentsOf(1539),[3078,3079]);
assert.deepEqual(parentsOf(1538),[3076,3077]);
for(const id of [1538,1539,969383,969412,969671,969672,969705,969715,969716,969717,969718])assert(disputed.has(id));
for(const id of [969665,969666,969668,969677,969678])assert.equal(kinship.get(id).get(969401).role,'Marraine');
assert.equal(relatives[969313].born,'17 avril 1795');
assert.equal(relatives[969700].baptism,'27 octobre 1702');
assert.equal(relatives[969701].baptism,relatives[969700].baptism);
assert.equal(relatives[969714].baptism,'décembre 1717');
assert.equal(relatives[969329].born,'4 septembre 1822');
assert.equal(relatives[969546].died,'8 avril 1860');
assert.equal(relatives[969565].died,'8 juillet 1860');
assert.deepEqual(parentsOf(969333),[969565,969566]);
assert.deepEqual(parentsOf(969541),[969546,969547]);
assert.deepEqual(parentsOf(969547),[969560,969561]);
assert.deepEqual(parentsOf(969546),[969558,969559]);
assert.equal(relatives[969529].died,'26 octobre 1863');
assert.deepEqual(childrenOf(969376),[969535,969549,969550,969551,969552,969553,969554,969555,969556,969557]);
for(let i=969549;i<=969557;i++)assert(disputed.has(i)&&kinship.get(i).get(969376).possible);
assert.deepEqual(parentsOf(969531),[969377]);
assert.deepEqual(parentsOf(969532),[969533,969534]);
assert.deepEqual(parentsOf(969535),[969532,969376]);
assert.equal(relatives[969527].born,'8 octobre 1837');
assert.equal(relatives[969529].baptism,'2 juin 1863');
assert.equal(relatives[969531].died,'15 novembre 1865');
assert.equal(relatives[969535].died,'19 novembre 1869');
assert.equal(relatives[969372].occupation,'Vigneron');
assert(disputed.has(960279)&&relatives[960279].sources.includes('LY69'));
assert.deepEqual([...parrainsVigneron().matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1])),[969372,969527,969382,969393,969528]);
for(const id of ['EMF1','LY69','FLP1','FLP11'])assert(emmasTroisVilles().includes(e(S[id].url)));
assert.equal(childrenOf(969350).length,10);
assert.equal(childrenOf(969006).length,5);
assert.equal(childrenOf(969320).length,7);
assert.equal(childrenOf(969450).length,9);
assert.equal(childrenOf(969322).length,8);
assert.deepEqual(childrenOf(969338),[969478,969479,969480,969481,975112,975110,975111]);
for(const child of [975112,975110,975111])assert.deepEqual(parentsOf(child),[969322,969338]);
assert.equal(relatives[975111].born,'22 septembre 1832');
assert.equal(relatives[975111].baptism,'23 septembre 1832');
assert.equal(relatives[969322].born,'18 septembre 1784');
assert.equal(relatives[969320].born,'29 septembre 1773');
assert(!kinship.get(969450).get(969464).possible);
assert(kinship.get(969450).get(969465).possible);
assert(kinship.get(969322).get(969468).possible);
assert.deepEqual(parentsOf(969468),[]);
assert.deepEqual(parentsOf(969486),[969488,969489]);
assert.deepEqual(parentsOf(969487),[969490,969491]);
assert.equal(childrenOf(969456).length,6);
assert.deepEqual(parentsOf(969365),[969452,969453]);
assert.deepEqual(parentsOf(969513),[969452,969453]);
assert.deepEqual(parentsOf(969523),[969477,969465]);
assert.deepEqual(parentsOf(969484),[969512,969513]);
assert.deepEqual(parentsOf(969516),[969367,969366]);
assert.deepEqual(parentsOf(969496),[969492,969493]);
assert.deepEqual(childrenOf(969486),[969483,969506,969507,969508,969509,969510,969511]);
assert.equal(relatives[969516].baptism,'18 mai 1830');
assert.equal(relatives[969516].died,'21 avril 1832');
assert.equal(relatives[969510].born,'8 septembre 1838');
assert.equal(relatives[969511].baptism,'9 septembre 1838');
assert(!relatives[969364].born&&!disputed.has(969496));
for(const n of [969364,969365,969488,969489,969512,969513])assert(disputed.has(n));
assert.deepEqual([...nocesSpath().matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1])),[969513,969512,969367,969365,969364,969366]);
assert.deepEqual([...cheminsHaigerach().matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1])),[969452,969453,969320,969318,969300,969303,969365,969362,969350,969359]);
assert.equal(relatives[969451].died,'9 octobre 1814');
assert(!relatives[969451].born&&!relatives[969453].born);
assert.deepEqual(parentsOf(969457),[969474,969475]);
assert.deepEqual(kinzigRanks(969303)[3][1].children,[969321,969322]);
assert.deepEqual(kinzigRanks(969303)[4][1].children,[969453,969451]);
assert.deepEqual([...cousinsSuhm().matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1])),[969450,969451,969321,969320,969318,969322,969323,969319]);
for(const id of [969320,969321,969322,969450,969451,969452,969453,969456,969457]){
 assert(disputed.has(id));
 for(const n of parentsOf(id))assert(kinship.get(id).get(n).possible);
}
const georgWithLeads=kinzigLine(969303);
assert.equal(childrenOf(969430).length,5);
assert.deepEqual(childrenOf(5409),[965846,965847,965848,2704,965849,974281]);
// Les baptêmes Mang × Perger sont communs aux deux pistes, sans choisir le père.
for(const jacob of [965847,965848]){
 assert(relatives[jacob].sources.includes('SFT98'));
 assert.deepEqual(childrenOf(jacob),[]);
}
assert.equal(relatives[974281].baptism,'1644');
assert(kinship.get(5409).get(974281).possible);
assert.deepEqual(parentsOf(965743),[974408,974409]);
assert.deepEqual(parentsOf(965759),[974414,974415]);
assert.deepEqual(parentsOf(974407),[974410,974411]);
assert.deepEqual(parentsOf(974412),[974410,974411]);
assert.deepEqual(parentsOf(974416),parentsOf(974404));
assert.deepEqual(parentsOf(974421),parentsOf(974400));
assert.deepEqual(parentsOf(974425),[965268,974424]);
assert.deepEqual(parentsOf(974427),[974426,974425]);
assert.deepEqual(parentsOf(974441),parentsOf(974428));
assert.deepEqual(parentsOf(974429),[974428,974427]);
assert.deepEqual(parentsOf(974430),parentsOf(974444));
assert.deepEqual(parentsOf(974433),[974430,974429]);
assert.deepEqual(parentsOf(974435),[974433,974434]);
assert.deepEqual(parentsOf(974451),[974452]);
assert.deepEqual(parentsOf(974467),[974466,974465]);
assert.deepEqual(parentsOf(974459),[908,909]);
assert.deepEqual(parentsOf(974468),[454,455]);
assert.deepEqual(parentsOf(235),parentsOf(227));
for(const [a,b] of [[974450,974465],[974451,974467],[974452,974466]])assert(kinship.get(a).get(b).possible);
assert(bondOf(974450).startsWith('Marraine de Christophe Caps'));
assert(bondOf(974451).startsWith('Parrain de Christophe Caps'));
assert.equal(kinship.get(908).get(974465).role,'Sœur');
for(const id of [974450,974451])assert.equal(kinship.get(454).get(id).possible,false);
for(const id of [974490,974491,974494])assert.deepEqual(parentsOf(id),[965386,965359]);
for(const id of [974500,974501])assert.deepEqual(parentsOf(id),[974498,974499]);
assert.deepEqual(parentsOf(974503),[974490,974500]);
assert.deepEqual(parentsOf(974504),[974501,974491]);
for(const i of [974511,974549])assert.deepEqual(parentsOf(i),[974547,974548]);
for(const i of [974554,974555,974556,974557,974558])assert.deepEqual(parentsOf(i),[974551,974511]);
assert.deepEqual(parentsOf(974608),[974559,974508]);
assert.deepEqual(parentsOf(974609),[974560,974509]);
for(const id of [974970,974971,974972]){
 assert.deepEqual(parentsOf(id),[965519,974969]);
 assert(disputed.has(id));
}
for(const id of [965516,974975])assert.deepEqual(parentsOf(id),[974973,974974]);
assert.deepEqual(parentsOf(974976),[974977,974978]);
for(const [a,b] of [[965515,974976],[965521,974979]])assert(kinship.get(a).get(b).possible);
assert.equal(relatives[965520].died,'6 août 1980');
assert.equal(relatives[974971].died,'25 avril 1978');
assert.deepEqual(parentsOf(974968),[974263,974750]);
assert(disputed.has(974968));
assert.equal(relatives[974968].died,'24 octobre 1914');
assert.match(relatives[974750].note,/Wall.*Whall.*Anderson/);
assert.deepEqual(parentsOf(974751),[974263,974750]);
assert.deepEqual(parentsOf(974752),[974751]);
assert(disputed.has(974751)&&disputed.has(974752));
assert.equal(relatives[974752].died,'23 septembre 2016');
assert.equal(relatives[974752].born,'10 août 1935');
assert.match(relatives[974750].occupation,/cravates/);
assert.deepEqual(parentsOf(974710),[974559,974508]);
assert(disputed.has(974711)&&!disputed.has(974710));
assert.deepEqual(parentsOf(974712),[974713,974714]);
assert.equal(kinship.get(974609).get(974712).role,'Union');
assert.equal(kinship.get(974560).get(974715).role,'Union');
assert.equal(relatives[974609].occupation,'Brocheuse · Couturière à son compte');
for(const i of [974770,974771])assert.deepEqual(parentsOf(i),[974712,974609]);
for(const i of [974804,974805,974806,974807,974808])assert.deepEqual(parentsOf(i),[974772,974773]);
assert.deepEqual(parentsOf(974772),[974809,974810]);
assert.deepEqual(parentsOf(974773),[974811,974812]);
assert.deepEqual(parentsOf(974731),[974813,974814]);
assert.deepEqual(parentsOf(974817),[974772,974816]);
assert.equal(relatives[974773].died,'2 mars 1887');
assert.equal(relatives[974731].born,'31 janvier 1883');
assert.deepEqual(parentsOf(974730),[974772,974773]);
assert.equal(relatives[974730].born,'4 mars 1878');
assert.equal(relatives[974770].died,'11 avril 1997');
assert.equal(relatives[974771].born,'15 février 1919');
assert.equal(relatives[974560].died,'15 août 1905');
assert.equal(relatives[974710].died,'17 septembre 1918');
assert.equal(relatives[974710].born,'5 juin 1891');
assert.equal(relatives[974509].died,'1er août 1902');
for(const i of [974508,974509])assert.deepEqual(parentsOf(i),[974494,974502]);
assert.deepEqual(parentsOf(974502),[974552,974553]);
for(const i of [974562,974563,974577])assert.deepEqual(parentsOf(i),[974264,974561]);
assert.deepEqual(parentsOf(974564),[974566]);
for(const child of [975046,975047])assert.deepEqual(parentsOf(child),[970008,970022]);
for(const child of [975048,975049,975050])assert.deepEqual(parentsOf(child),[970102,970103]);
assert.deepEqual(parentsOf(974568),[974566]);
assert.deepEqual(parentsOf(974565),[974563,974564]);
assert.equal(relatives[974517].born,'5 janvier 1889');
for(const i of [974517,974581,974582])assert.deepEqual(parentsOf(i),[974579,974580]);
assert.equal(relatives[974581].died,'9 février 1975');
assert.equal(relatives[974517].died,'26 mars 1975');
assert.equal(relatives[974565].born,'vers 1945');
assert.equal(relatives[974577].born,'27 mai 1913');
assert.equal(relatives[974562].born,'19 août 1909');
assert.equal(relatives[974264].born,'2 février 1884');
assert(!parentsOf(974260).length);
assert.equal(relatives[974578].born,'vers 1907');
assert.deepEqual(parentsOf(974802),[974494,974502]);
assert.deepEqual(parentsOf(974803),[974506]);
assert.deepEqual(parentsOf(974510),[974494,974502]);
assert.deepEqual(parentsOf(974573),[974575,974576]);
for(const [i,day] of [[974511,'15 mai 1913'],[974556,'25 avril 1992'],[974557,'15 août 1993'],[974592,'9 août 1985'],[974593,'28 juin 1982'],[974594,'19 janvier 1990']])assert.equal(relatives[i].died,day);
for(const [a,b] of [[974591,974554],[974592,974557],[974574,974593],[974594,974593]]){
 assert(kinship.get(a).has(b)&&kinship.get(b).has(a));
}
assert.deepEqual(parentsOf(974591),[974740,974741]);
assert.equal(relatives[974591].occupation,'Technicien · Ingénieur');
assert.equal(relatives[974554].born,'25 janvier 1894');
assert.equal(kinship.get(974740).get(974741).role,'Union');
assert.equal(relatives[974740].occupation,'Commerçant');
assert.deepEqual(parentsOf(974574),[974510,974573]);
assert.equal(relatives[974574].born,'11 mai 1897');
assert.equal(relatives[974574].died,'18 octobre 1948');
assert.equal(relatives[974573].occupation,'Tisseuse · Brodeuse');
assert.equal(relatives[974510].occupation,'Typographe · Imprimeur');
assert.deepEqual(parentsOf(974478),[74,75]);
assert.deepEqual(parentsOf(974484),[974483,901004]);
for(const id of [974483,901004])assert(!kinship.get(974484).get(id).possible);
assert(kinship.get(974484).has(974827));
for(const id of [974486,974487])assert.deepEqual(parentsOf(id),[974485]);
assert.deepEqual(parentsOf(974437),[974432,974431]);
assert.deepEqual(parentsOf(974438),[974448,974449]);
assert.deepEqual(parentsOf(974419),[974402,974403]);
assert.deepEqual(parentsOf(974418),[974400,974401]);
assert.equal(childrenOf(965749).length,9);
for(const [a,b] of [[974281,974289],[974400,974449]])for(let n=a;n<=b;n++){
 assert(familyTrail.get(n).possible,'Lien aux Breyer à vérifier pour '+n);
 assert(Object.values(kinSections).some(ids=>ids.includes(n)),'Récit absent pour '+n);
}
assert.deepEqual(childrenOf(965841),[965842,965843,965844,965845]);
assert(kinship.get(5408).get(965841).possible);
assert(kinship.get(5408).get(965842).possible);
assert(!kinship.get(5409).get(965846).possible);
assert(expandKin('sarre',139).includes('baptême en 1635'));
assert(expandKin('sarre',139).includes('baptême en 1637'));
assert.equal(childrenOf(692).length,7);
assert.equal(childrenOf(965862).length,6);
assert.equal(childrenOf(965868).length,7);
assert.equal(childrenOf(965867).length,5);
assert.deepEqual(parentsOf(965862),[694,695]);
assert.deepEqual(parentsOf(965859),[692,693]);
assert.equal(P[694].baptism,'16 décembre 1725');
for(let id=965841;id<=965898;id++)assert(Object.values(kinSections).some(ids=>ids.includes(id)),'Récit à relier pour '+id);
assert.deepEqual(parentsOf(965902),[6000,6001]);
assert.deepEqual(childrenOf(965904),[965915,965916,965917,965918]);
assert.deepEqual(childrenOf(965905),[965910,965911,965912,965913,965914]);
assert(kinship.get(965902).get(2946).possible);
assert(kinship.get(965905).get(6001).possible);
assert(!kinship.get(965904).get(6001).possible);
assert(kinship.get(1500).get(965936).possible);
assert(kinship.get(3000).get(965936).possible);
assert(kinship.get(965938).get(750).possible);
for(let id=965900;id<=965948;id++)assert(Object.values(kinSections).some(ids=>ids.includes(id)),'Récit à relier pour '+id);
assert.equal(childrenOf(965815).length,12);
assert.equal(childrenOf(965795).length,7);
assert.equal((lehmannFamily().match(/data-relative=/g)||[]).length,7);
assert.equal(relatives[969433].died,'26 mars 1925');
assert.equal(relatives[969430].died,relatives[969433].died);
for(const [a,b] of [[969354,969431],[969357,969442],[965832,969436]]){
 assert.equal(kinship.get(a).get(b).role,'Identité');
 assert(kinship.get(a).get(b).possible&&kinship.get(b).get(a).possible);
}
assert(!kinship.get(965832).has(969432));
assert(kinship.get(969436).has(969432));
assert(kinship.get(969435).get(969431).possible);
assert(kinship.get(965815).get(39).possible);
assert(kinship.get(965819).get(965815).possible);
assert(!kinship.get(969431).has(27));
assert.equal(childrenOf(969004).length,6);
assert.equal((wusslerBirths().match(/data-relative=/g)||[]).length,14);
assert.equal((annaSiblings().match(/data-relative=/g)||[]).length,10);
assert.equal((spathFamily().match(/data-relative=/g)||[]).length,7);
assert.deepEqual([...households.get(969001)[0].adults],[969000]);
assert.equal(kinship.get(969002).get(969001).role,'Fratrie');
assert.equal(relatives[969001].baptism,'14 septembre 1847');
assert.equal(relatives[969002].baptism,'30 janvier 1851');
assert(kinship.get(531).get(969212).possible);
assert(kinship.get(638).get(969101).possible);
assert(kinship.get(969213).get(531).possible);
assert.equal(relatives[969213].baptism,'24 mars 1691');
for(let id=969200;id<=969209;id++)assert(kinship.get(id).get(532).possible);
assert(!relatives[969205].baptism);
assert.equal(relatives[969111].baptism,'4 décembre 1686');
assert.equal(kinship.get(5028).get(969102).role,'Union');
assert(!relatives[960024].died);
assert(relatives[960024].note.includes('Ledinger')&&relatives[960024].note.includes('reste à établir'));
assert.equal(relatives[967034].birthName,'GRIMM');
assert.equal(relatives[960046].born,'1826');
assert.equal(relatives[967045].born,'août 1891');
assert.equal(relatives[967003].born,'11 juillet 1800');
assert.equal(P[60].born,'5 novembre 1801');
assert.equal(P[185].birth,'21 MAY 1783');
assert.equal(relatives[960001].born,'19 février 1906');
assert.equal(relatives[960157].surname,'BINAUD');
assert.equal(relatives[960223].died,'13 juin 1978');
assert(relatives[960223].sources.includes('PFD67'));
assert.equal(relatives[975002].surname,'BELLAMY');
for(const id of [975001,975002,960168])assert(kinship.get(960223).has(id));
for(const [child,parent] of [[960094,46],[960117,960091],[960125,960094],[960124,960215],[960216,960217],[960200,960222]]){
 const edge=kinship.get(child).get(parent);
 assert.equal(edge.role,'Parents');
 assert(!edge.possible);
}
assert.equal(kinship.get(960128).get(960154).role,'Union');
assert.equal(P[187].birth,'25 MAR 1783');
for (const [a,b] of [[965001,164],[965002,165],[965003,164],[965005,164],[965006,965004]])assert(kinship.get(a).get(b).possible);
assert.equal(kinship.get(930011).get(965067).role,'Union');
assert.equal(kinship.get(930012).get(965068).role,'Union');
assert.equal(relatives[965072].birthName,'KUPPER');
assert(!relatives[965072].marriedName);
assert.equal(relatives[965073].born,'août 1929');
assert(kinship.get(965073).get(930012).possible);
assert(kinship.get(965072).get(965068).possible);
assert(relativeMatches(['marguerite','julie','kupper']).some(([p])=>p.id===965072));
assert.equal(kinship.get(965010).get(167).role,'Union');
for (const parent of [940004,960281])assert(kinship.get(965012).get(parent).possible);
assert.equal(kinship.get(965020).get(334).role,'Fratrie');
assert.equal(kinship.get(965020).get(965027).role,'Union');
assert.equal(kinship.get(965048).get(167).role,'Fratrie');
assert.equal(relatives[965018].baptism,'4 juin 1706');
assert(kinship.get(187).get(960088).possible);
assert.equal(kinship.get(960075).get(960084).role,'Parents');
assert.equal(kinship.get(960080).get(960087).role,'Parents');
assert(!kinship.get(960080).has(960084));
assert.equal(kinship.get(960029).get(960033).role,'Petit-fils');
assert.equal(kinship.get(960033).get(960029).role,'Grand-père');
assert.equal(kinship.get(960029).get(960031).role,'Enfants');
assert(!kinship.get(960031).has(960033));
assert(!kinship.get(960031).has(960030));
for(const id of [960255]){
 assert(kinship.get(id).get(12).possible);
 assert(kinship.get(id).get(13).possible);
}
assert.equal(kinship.get(6).get(960038).possible,false);
assert.equal(kinship.get(920001).get(960037).possible,false);
assert.equal(kinship.get(930003).get(960036).possible,true);
assert.equal(relatives[960036].died,'2 avril 2008');
assert(relatives[960036].sources.includes('MOS1'));
assert.equal(relatives[965076].born,'6 mai 1938');
assert(kinship.get(965076).get(965070).possible);
assert(relatives[965076].sources.includes('FLU71'));
assert(!relatives[930020].baptism);
assert.equal(relatives[930020].born,'juillet 1895');
assert.equal(relatives[965699].died,'30 juillet 2019');
assert(kinship.get(930013).get(965699).possible);
assert(kinship.get(965699).get(965701).role==='Enfants');
assert(!kinship.get(965702).has(965707));
assert(kinship.get(965699).get(965707).role==='Petits-enfants');
assert(dossiers.parentsrose.sections[passagesDirects.felixspaeth[1]][2].includes('RWG28'));
assert.equal(kinship.get(930022).get(930004).role,'Parents');
assert.equal(kinship.get(930004).get(6).possible,false);
assert.equal(kinship.get(920001).get(5).possible,false);
assert(!kinship.get(930008).has(930006));
assert(!kinship.get(930024).has(930023));
for(const [id,father,mother] of [[920001,10,11],[920002,12,13],[960038,12,13],[930004,12,13],
 [972001,960001,960027],[972002,26,27],[972004,960026,940006],[960036,972005,972006],
 [965679,960005,960007],[965685,965683,965684],[965487,965467,965468],[972010,972011,972012],[965471,965470,965469],[972007,972008,972009],[965683,960002,960012],[965473,965467,965468],[965466,965462,965463]]){
 assert.deepEqual(parentsOf(id),[father,mother]);
 assert(!disputed.has(id));
}
assert(disputed.has(13)&&disputed.has(12));
assert.equal(kinship.get(965471).get(972007).role,'Union');
assert(relatives[965471].sources.includes('GEN37M'));
assert(disputed.has(965077));
assert.equal(kinship.get(965487).get(972010).role,'Union');
assert.equal(kinship.get(965466).get(965949).role,'Union');
assert(!kinship.get(965466).has(965487));
assert.equal(relatives[965949].marriedName,'CROUVOISIER');
assert.equal(relatives[965463].surname,'GISSEL');
// Pendant la propagation de la page, une fiche manquante ne doit pas bloquer le récit.
const conseillere=relatives[965949];
try{
 delete relatives[965949];
 const links=expandKin('crouvoisier',67);
 assert(!links.includes('965949') && links.includes('965466') && links.includes('965487'));
}finally{relatives[965949]=conseillere;}
assert(expandKin('crouvoisier',67).includes('965949'));
assert(kinship.get(972002).get(13).possible);
assert(kinship.get(920001).has(11));
for(const id of [930001,960259,960260,960261]){
 for(const parent of [6,7])assert.equal(kinship.get(id).get(parent).possible,false);
 assert.equal(kinship.get(id).get(3).possible,false);
 assert.equal(kinship.get(3).get(id).role,'Fratrie');
}
assert.equal(relatives[960260].marriedName,'BROS');
assert.equal(relatives[960261].marriedName,'BON');
for(const [id,first,alias] of [[960260,'christiane','bros'],[960261,'murielle','bon']]){
 for(const name of [alias,'leydinger'])assert(relativeMatches([first,name]).some(([p])=>p.id===id));
}
for(const [a,b,kids] of [[960260,960262,[960263,960264,960265]],[960261,960266,[960267]],[960259,960268,[960269,960270]]]){
 assert.equal(kinship.get(a).get(b).role,'Union');
 for(const id of kids){
  for(const parent of [a,b]){
   assert.equal(kinship.get(id).get(parent).role,'Parents');
   assert(!kinship.get(id).get(parent).possible);
  }
  assert(!familyTrail.get(id).possible);
  assert(relatives[id].sources.includes('FAM3'));
 }
}
assert.equal(nameOf(relatives[960268]),'Carine Reif');
assert.equal(relatives[960268].marriedName,'LEYDINGER');
for(const nom of ['reif','leydinger'])assert(relativeMatches(['carine',nom]).some(([p])=>p.id===960268));
assert(relatives[960268].sources.includes('FAM5'));
assert.equal(nameOf(relatives[960263]),'Céline Popiela-Bros');
assert.equal(relatives[960263].surname,'BROS');
for(const id of [960271,960272]){
 assert.equal(relatives[id].surname,'');
 assert.equal(kinship.get(id).get(960263).role,'Parents');
 assert.equal(kinship.get(960263).get(id).role,'Enfants');
 assert.equal([...kinship.get(id).values()].filter(e=>e.role==='Parents').length,1);
}
assert.equal(kinship.get(960271).get(960272).role,'Fratrie');
assert(relativeMatches(['celine','popiela','bros']).some(([p])=>p.id===960263));
for(const nom of ['bros','popiela'])assert(relativeMatches(['celine',nom]).some(([p])=>p.id===960263));
for(const id of [930010,930011,930012]){
 assert(!disputed.has(id));
 for(const parent of [22,23])assert(!kinship.get(id).get(parent).possible);
}
assert.equal(kinship.get(960256).get(960257).role,'Union');
for(const parent of [960273,960274])assert.equal(kinship.get(960025).get(parent).role,'Parents');
const berghaupten=familyWussler();
for(const k of ['BAW13','BAW15','BAW16'])assert(berghaupten.includes(S[k].url));
assert(berghaupten.includes('Le lien avec Rose Walter reste à établir.'));
assert(!P[27].father && !P[27].mother);
const kinzig=kinzigMap();
assert(kinzig.includes('Berghaupten') && kinzig.includes('19,4 km'));
assert.equal((kinzig.match(/type="checkbox"/g)||[]).length,4);
assert.equal((kinzig.match(/r="100"/g)||[]).length,4);
assert(kinzig.includes('Döttelbach'));
assert.equal(P[6].mother,13);
assert(P[6].sources.includes('FAMR1') && P[13].sources.includes('FAMR1'));
assert(!P[26].father && !P[26].mother);
assert(roseLineage().includes('Parents probables'));
assert.equal((kinzigGenerations().match(/<summary>/g)||[]).length,2);
assert(!kinzigGenerations().includes('data-id='));
assert(kinzigGenerations().includes('Viktoria Geppert'));
assert(kinzigGenerations().includes('Parents de Maria Anna'));
for (const [,n] of kinzigGenerations().matchAll(/data-section="([0-9]+)"/g)) {
  assert(dossiers.parentsrose.sections[n]?.[2].length>0);
}
for(const [alias,ref] of Object.entries({remariageanton:'RWG30',decesanton:'RWG34',barbarabruderle:'RWG38',
    deceskranz:'AWZ31',registresbade:'BXF1',mohr1931:'EPI20',mineuremile:'HBL3',minesbriey:'EPI2',recensementbriey:'EPI4'})) {
  const [book,n]=passagesDirects[alias];
  assert(dossiers[book].sections[n][2].includes(ref));
  assert(dossiers[book].paths.some(([,rows])=>rows.some(([i])=>i===n)));
}
assert(walterTable().includes(S.WUS1.url));
for(const code of ['SWN1','SWN5','SWN7','SWN9','SWN11','BAW15','SWN12','SWN15'])assert(wusslerBirths().includes(S[code].url));
assert.equal((armbrusterWeddings().match(/<li>/g)||[]).length,4);
for(const code of ['SWN17','PTR7','WAI31','PTR3'])assert(armbrusterWeddings().includes(S[code].url));
assert.equal((wusslerBirths().match(/<li>/g)||[]).length,14);
for(const code of ['WAI1','WAI4','WAI6','WAI10','WAI12','WAP1'])assert(wusslerBirths().includes(S[code].url));
assert(wusslerBirths().includes('<span>4 mars 1850</span>'));
for(const code of ['JBV1','JBV2','JBV3','JBV4'])assert(breyerDecrees().includes(S[code].url));
for(const code of ['RWG22','HSF3','HSF1','HSF5','BWJ12','HSF8','HSF10'])assert(spathFamily().includes(S[code].url));
assert.equal((vollmerYears().match(/<li>/g)||[]).length,5);
assert(vollmerYears().includes(S.VOG1.url));
assert.equal((heerlenMiners().match(/<li>/g)||[]).length,3);
assert(!P[1472].birth && !P[1479].birth);
assert.equal(P[739].wedding,'avril 1711');
assert.equal(relatives[960463].baptism,'29 avril 1685');
assert.equal(kinship.get(960468).get(1473).role,'Parents');
assert.equal(kinship.get(1479).get(960471).role,'Union');
assert.equal(weyerBaptisms().match(/<li>/g).length,4);
for(const key of ['WYP1','WYP2','WYP3','WYP4'])assert(weyerBaptisms().includes(e(S[key].url)));
assert.equal(kinship.get(960472).get(6168).role,'Parents');
assert(!kinship.get(960472).has(6169));
assert.equal(kinship.get(960472).get(960473).role,'Union');
assert.equal(lohamWitness().match(/<li>/g).length,5);
for(const key of ['FK122','FK121','FK123','FK124','FK146'])assert(lohamWitness().includes(e(S[key].url)));
assert(heerlenMiners().includes(e(S.MGS0.url)));
const gardens=morgensterGardens();
assert.equal(gardens.split('<li>').length-1,6);
assert.equal(gardens.split('<i></i>').length-1,46);
assert(gardens.includes(S.MGS23.url));
const decrees=breyerDecrees().split('<li>').slice(1);
assert.deepEqual(decrees.map(row=>row.split('class="remitted"').length-1),[17,20]);
assert.equal(relatives[960306].died,'12 mars 1759');
assert(relatives[960306].sources.includes('MZ14'));
assert(relatives[960306].sources.includes('MZ19'));
assert.equal(kinship.get(960301).get(960460).role,'Union');
assert(disputed.has(960474));
assert(disputed.has(974701));
assert.deepEqual(parentsOf(974702),[974701]);
assert.deepEqual(parentsOf(974704),[974702,974703]);
assert.equal(kinship.get(974702).get(974703).role,'Union');
assert.equal(kinship.get(974704).get(974705).role,'Union');
assert.equal(relatives[974702].died,'21 juin 1831');
assert.equal(relatives[974704].died,'27 avril 1876');
assert.equal(relatives[974706].born,'2 janvier 1820');
assert.equal(kinship.get(974706).get(974704).role,'Tante');
assert.equal(kinship.get(974704).get(974706).role,'Neveu');
assert.equal(kinship.get(960474).get(960475).role,'Union');
for(const id of [960476,960477]){
  for(const parent of [960474,960475])assert(kinship.get(id).has(parent));
}
assert(relatives[960476].sources.includes('MZ36'));
assert.equal((mellingWorkshop().match(/<li>/g)||[]).length,2);
for(const id of [960461,960462]){
  assert(disputed.has(id));
  assert(relatives[id].sources.includes('MZ20'));
  for(const parent of [960301,960460])assert(kinship.get(id).get(parent).possible);
}
assert.equal((mellingBaptisms().match(/<li>/g)||[]).length,4);
for(const key of ['MZ27','MZ28','MZ29','MZ31'])assert(mellingBaptisms().includes(data.sources[key].url));
assert(relatives[950021].sources.includes('VSO22'));
assert(!relatives[965477].died);
assert.equal(kinship.get(965477).get(974780).role,'Identité');
assert(kinship.get(965477).get(974780).possible);
assert.equal(relatives[974780].born,relatives[965477].born);
assert(!parentsOf(974780).length);
assert(!relatives[974780].sources.includes('DNE1'));
assert.deepEqual(parentsOf(974785),[968205,968206]);
assert.deepEqual(parentsOf(974598),[974786,974787]);
assert.deepEqual(parentsOf(974599),[974788,974789]);
for(const i of [974793,974794,974795,974796])assert.deepEqual(parentsOf(i),[974764,974790]);
for(const i of [974800,974801])assert.deepEqual(parentsOf(i),[974798,974799]);
assert(kinship.get(974266).get(974801).possible);
for(const i of [974266,974801])assert(kinship.get(i).get(974822).possible);
assert.deepEqual(parentsOf(974822),[]);
assert.deepEqual(parentsOf(974828),[]);
assert.deepEqual(parentsOf(974787),[974845,974846]);
assert.deepEqual(parentsOf(974841),[974598,974599]);
assert.deepEqual(parentsOf(974848),[971565,971560]);
assert.deepEqual(parentsOf(974849),parentsOf(974848));
assert.deepEqual(parentsOf(974853),[974850,974849]);
assert.equal(relatives[971558].died,'décembre 1813');
assert.equal(relatives[971558].dp,'');
assert.equal(relatives[971561].died,'13 décembre 1813');
assert.equal(relatives[971560].died,'25 janvier 1814');
assert.equal(relatives[974848].died,'16 mars 1814');
assert.deepEqual(parentsOf(974860),[968409,974855]);
assert.deepEqual(parentsOf(968414),[968409,968408]);
for(let id=974862;id<=974868;id++)assert.deepEqual(parentsOf(id),[974861,968413]);
assert.equal(relatives[974868].born,relatives[974867].born);
assert.equal(relatives[974867].born,'2 novembre 1887');
assert.equal(relatives[974869].born,'24 mai 1886');
assert(!relatives[974869].died);
assert.equal(relatives[974870].born,'25 novembre 1912');
assert.equal(relatives[974871].born,'14 octobre 1916');
assert(relatives[974871].sources.includes('BREI1994'));
assert.deepEqual(parentsOf(969774),[969765,969767]);
assert.deepEqual(parentsOf(969775),parentsOf(969774));
assert.deepEqual(parentsOf(969776),parentsOf(969774));
assert.equal(relatives[969776].born,'29 juin 1831');
assert.notDeepEqual(parentsOf(969775),parentsOf(969763));
assert.equal(relatives[969775].born,'7 septembre 1829');
assert.equal(relatives[969762].born,'27 septembre 1829');
assert.deepEqual(parentsOf(974847),[974786,974787]);
assert.deepEqual(parentsOf(974843),[974786,974842]);
assert.deepEqual(parentsOf(974786),[974902,974903]);
assert.deepEqual(parentsOf(974838),[974905,974906]);
assert.deepEqual(parentsOf(974958),[974902,974903]);
assert.deepEqual(parentsOf(974959),[974938,974939]);
for(const i of [974980,974981,974982])assert.deepEqual(parentsOf(i),[974907,974908]);
assert.equal(relatives[974986].occupation,'Adjudant');
for(const k of ['JGM4','JGM9','JGM10'])assert(relatives[974986].sources.includes(k),k);
assert.match(relatives[974986].note,/probablement.*état de services/);
assert.deepEqual(parentsOf(974984),[974837,974838]);
assert.deepEqual(parentsOf(974987),[974902,974903]);
assert.deepEqual(parentsOf(974988),[974938,974939]);
assert.deepEqual(parentsOf(974989),[974786,974842]);
assert.deepEqual(parentsOf(974938),[974990,974991]);
assert.deepEqual(parentsOf(974939),[974992,974993]);
assert.equal(relatives[974903].died,'27 janvier 1809');
assert(!relatives[974796].note.includes('monteur'));
assert.match(relatives[974796].occupation,/Mouleur/);
assert.deepEqual(parentsOf(974840),[974907,974908]);
assert.deepEqual(parentsOf(974904),[974837,974838]);
assert.deepEqual(parentsOf(974909),[974786,974842]);
assert.deepEqual(parentsOf(974910),[974911,974912]);
assert.deepEqual(parentsOf(974935),[974913,974934]);
assert.deepEqual(parentsOf(974934),[974936,974937]);
assert.deepEqual(parentsOf(974842),[974938,974939]);
assert.equal(relatives[974909].born,'18 avril 1801');
assert.equal(relatives[974913].died,'7 juin 1916');
assert.equal(relatives[974934].died,'2 octobre 1950');
assert.equal(relatives[968426].born,'15 septembre 1844');
assert.equal(relatives[968426].baptism,'3 octobre 1844');
assert.deepEqual(parentsOf(974922),[974942,974943]);
assert.deepEqual(parentsOf(974923),[974944,974945]);
for(const id of [974948,974949]){
 assert.deepEqual(parentsOf(id),[2956,2957]);
 assert(relatives[id].baptism&&!relatives[id].born);
}
for(const id of [974952,974954,974956,974957])assert.deepEqual(parentsOf(id),[2956,974950]);
for(const id of [974960,974961,974962,974963])assert.deepEqual(parentsOf(id),[2956,974950]);
assert.deepEqual(parentsOf(974964),[974965,974966]);
assert.deepEqual(parentsOf(960294),[960290,974967]);
assert(kinship.get(960294).get(974967).possible);
assert.equal(relatives[974960].baptism,'13 novembre 1712');
assert.equal(relatives[974961].baptism,'19 mars 1716');
assert(!relatives[974962].baptism);
assert.equal(relatives[974963].baptism,'7 juin 1722');
assert.equal(relatives[974957].baptism,'12 avril 1711');
assert.equal(relatives[960293].born,'3 mars 1921');
assert(!P[1478].birth&&!P[1478].born);
assert.equal(P[2957].death,'FEB 1704');
assert.deepEqual(parentsOf(974913),[974907,974908]);
assert.deepEqual(parentsOf(965939),[974914,974915]);
assert(kinship.get(965938).get(974917).possible);
assert.equal(kinship.get(974917).get(974922).role,'Signature à comparer');
assert.deepEqual(parentsOf(974916),[974917,974918]);
assert.deepEqual(parentsOf(974919),[974920,974921]);
for(let id=974914;id<=974923;id++)assert(Object.values(kinSections).some(ids=>ids.includes(id)),'Siewiller '+id);
assert.deepEqual(parentsOf(974839),[974837,974838]);
assert.deepEqual(parentsOf(969767),[969770,969771]);
for(const id of [969772,969773])assert.deepEqual(parentsOf(id),[969765,969767]);
for(let child=974884;child<=974890;child++)assert.deepEqual(parentsOf(child),[968424]);
assert(!kinship.get(974883).has(974884));
for(const [a,b] of [[968424,974883],[974829,974830],[974894,974896],[974897,974901]]){
 assert.equal(kinship.get(a).get(b).role,'Union');
 assert(kinship.get(a).get(b).possible&&kinship.get(b).get(a).possible);
}
for(let child=974891;child<=974895;child++)assert.deepEqual(parentsOf(child),[974829,974830]);
for(let child=974897;child<=974900;child++){
 assert.deepEqual(parentsOf(child),[974894,974896]);
 assert(kinship.get(child).get(974896).possible);
}
assert.equal(relatives[974898].born,'5 décembre 1904');
assert.equal(relatives[974900].died,'16 août 1993');
assert(!relatives[974899].died);
assert.deepEqual(parentsOf(965463),[974829,974830]);
assert.deepEqual(parentsOf(974832),[974831,965465]);
for(const id of [974833,974835,974836])assert.deepEqual(parentsOf(id),[974834]);
assert(kinship.get(965464).get(974834).possible);
assert(kinship.get(968423).get(974828).possible);
assert.equal(relatives[974822].born,'22 juin 1886');
assert.deepEqual(parentsOf(974266),[974261,974260]);
assert.deepEqual(parentsOf(974791),[974764,974790]);
assert.deepEqual(parentsOf(974792),[974603,974761]);
assert.equal(relatives[974599].born,'21 septembre 1825');
assert.equal(relatives[968201].born,'21 novembre 1735');
assert.equal(relatives[974751].died,'13 octobre 1974');
assert.deepEqual(parentsOf(974781),[974783,974784]);
assert.deepEqual(parentsOf(974782),[974780,974781]);
assert.equal(relatives[974782].born,'19 avril 1922');
assert(relatives[965477].sources.includes('CIN1977'));
assert(!relatives[965477].sources.includes('DNE1'));
assert(kinship.get(965808).get(965453).possible);
assert(kinship.get(965810).get(965808).possible);
assert.equal(kinship.get(965810).get(965811).role,'Fratrie');
assert(relatives[940002].sources.includes('MGS0'));
assert.equal((mankChildren().match(/<li>/g)||[]).length,7);
assert(mankChildren().includes(S.MKP1.url));
for(const child of [965785,965786,965787,965788,965789,960025,965790]){
 assert(mankChildren().includes('data-relative="'+child+'"'));
 for(const parent of [960273,960274])assert.equal(kinship.get(child).get(parent).possible,child!==960025);
}
assert.equal(sexed(965788,'Fils','Fille'),'Fils ou fille');
assert(kinship.get(960274).get(965798).possible);
assert(kinship.get(960273).get(965795).possible);
assert.equal((annaSiblings().match(/<li>/g)||[]).length,10);
for(const code of ['BAW2','KWA1','BAW14','BAW8'])assert(annaSiblings().includes(S[code].url));
assert(hewenerChildren().includes(S.HWM2.url));
assert(!hewenerChildren().includes('undefined'));
for(const child of [965781,965782,965783,920003,965784]){
 assert(hewenerChildren().includes('data-relative="'+child+'"'));
 for(const parent of [965779,965780])assert.equal(kinship.get(child).get(parent).role,'Parents');
}
assert(!disputed.has(920003));
assert(kinzigGenerations().includes('Christina Boschert'));
assert(disputed.has(965766) && disputed.has(965767));
assert.equal(relatives[965769].born,'9 février 1939');
assert.equal(relatives[965768].died,'10 novembre 2012');
assert.equal(kinship.get(965768).get(965771).role,'Enfants');
assert(!kinship.get(965766).has(965771));
assert.equal(kinship.get(965762).get(960016).possible,true);
assert.equal(relatives[965762].surname,'STEFFEN');
assert(relatives[965763].sources.includes('MGS28')&&disputed.has(965763));
assert.equal(kinship.get(965770).get(965769).role,'Union');
assert(dossiers.originesbreyer.sections[passagesDirects.decrets[1]][2].includes('JBV2'));
assert(dossiers.originesbreyer.sections[passagesDirects.juliette[1]][2].includes('JBV2'));
assert.equal(relatives[965747].born,'13 mars 1911');
assert(relatives[965744].occupation.includes('Légion étrangère'));
assert(kinship.get(965744).get(965745).possible);
assert(kinship.get(965736).get(672).possible);
assert(kinship.get(920001).has(11));
for(const code of ['LY23','MND1','J31F41'])assert(mohrNames().includes(S[code].url));
assert(kinzigGenerations().includes('Magdalena Bayer'));
assert(wusslerBirths().includes('Acte n° 204'));
assert(berghaupten.includes('Maria Anna Zopf'));
assert(dossiers.parentsrose.sections[passagesDirects.mariaannazopf[1]][2].includes('AWZ4'));
assert(dossiers.parentsrose.sections[passagesDirects.rosewalter[1]][2].includes('L9'));
for(const name of ['schwarz','rauschenberger'])assert(relativeMatches(['mathilde',name]).some(([p])=>p.id===960284));
for(const name of ['breyer','martine'])assert(relativeMatches(['francoise',name]).some(([p])=>p.id===960283));
for(const n of [960241,960280])assert(relatives[n].sources.includes('BADT1'));
assert.equal(relatives[960280].occupation,'Employée chez la famille Hug');
assert(relatives[960256].sources.includes('BADT2'));
assert.equal(relatives[960241].bp,'Vaudreching');
assert.equal(relatives[940005].dp,'Boulay-Moselle');
assert.equal(relatives[940003].dp,'Freyming-Merlebach');
for(const [a,b] of [[960241,960280],[940004,960281],[940005,960282],[940005,960283]])assert.equal(kinship.get(a).get(b).role,'Union');
for(const child of [960284,960285])assert(kinship.get(child).get(940003).possible);
assert(!kinship.get(940003).get(960286).possible);
for(const i of [974994,974995,974996]){
  assert.deepEqual(parentsOf(i),[960286,940003]);
  assert(kinship.get(i).get(940003).possible);
}
for(const i of [974967,974999])assert.deepEqual(parentsOf(i),[974997,974998]);
assert(kinship.get(974999).get(975000).possible);
assert.equal(relatives[960242].died,'20 mars 1929');
assert(relativeMatches(['marianne','wucher']).some(([p])=>p.id===960287));
assert.equal(kinship.get(960291).get(960289).role,'Union');
for(const [a,b] of [[960287,940005],[960287,960282],[960294,960290],[960290,960281],[960288,960281],[960289,960288]])assert(kinship.get(a).get(b).possible);
const pagesPresse=Object.values(passagesDirects).filter(([d])=>d==='journaux');
assert.equal(new Set(pagesPresse.map(([,i])=>i)).size,dossiers.journaux.sections.length);
const choixPresse=dossiers.journaux.paths.flatMap(([,liens])=>liens.map(([i])=>i));
assert.equal(new Set(choixPresse).size,dossiers.journaux.sections.length);
for(const entry of entries.filter(x=>x.dossier==='journaux')){
 assert(dossiers.journaux.sections[entry.section]);
 assert(kinName(entry.p.id));
}
assert.equal(P[27].surname,'WUSSLER');
assert(P[27].walter && !P[27].death);
assert.equal(kinship.get(960275).get(13).possible,true);
assert(kinship.get(960275).get(27).possible);
assert.equal(kinship.get(960275).get(960276).role,'Union');
assert(!kinship.get(960275).get(960276).possible);
for(const child of [960277,960278,960279]){
 for(const id of [960275,960276])assert(kinship.get(child).get(id).possible);
}
assert.equal(dossiers.parentsrose.sections[passagesDirects.annewussler[1]][2][1],'WUS1');
assert(disputed.has(960256));
assert.equal(kinship.get(960256).get(960258).possible,true);
assert(disputed.has(930003));
assert.equal(relatives[960019].born,'27 septembre 1851');
assert(!disputed.has(960019));
assert.equal(relatives[960019].occupation,'Ouvrière d’usine');
assert.equal(relatives[970001].born,'novembre 1847');
assert.equal(relatives[970001].occupation,'Ouvrier en faïencerie');
assert.deepEqual(parentsOf(960020),parentsOf(960019));
assert.equal(relatives[960020].occupation,'Servante');
assert.deepEqual(parentsOf(974874),[974924,974925]);
assert.deepEqual(parentsOf(974875),[974926,974927]);
for(const id of [969347,969777,969778,969779,969780,969781,969782,969783])assert.deepEqual(parentsOf(id),[969764,969766]);
for(const id of [969764,969756])assert.deepEqual(parentsOf(id),[969758,969759]);
assert.deepEqual(parentsOf(969753),[969756,969757]);
assert.deepEqual([...cousinesOberdorf().matchAll(/data-relative="([0-9]+)"/g)].map(m=>Number(m[1])),[969758,969759,969764,969347,969306,969302,969756,969753,969310,969304]);
assert.equal(kinship.get(974268).get(975003).possible,true);
assert(relatives[940002].sources.includes('JBM1'));
assert(relatives[969781].sources.includes('SVL9'));
assert.equal(kinship.get(974267).get(974928).possible,true);
assert.equal(relatives[974516].occupation,'Affûteur d’outils');
for(const id of [974932,974933])assert.deepEqual(parentsOf(id),[974930,974931]);
for(const [a,b] of [[965524,974929],[974900,974933]])assert.equal(kinship.get(a).get(b).possible,true);
assert.deepEqual(parentsOf(974873),[974874,974875]);
for(let id=974876;id<=974881;id++)assert.deepEqual(parentsOf(id),[974873,960020]);
assert(!relatives[974876].died&&!relatives[974879].died);
assert(kinship.get(974269).has(974882));
assert.equal(relatives[974882].died,'mai 1972');
assert.equal(relatives[974882].born,'1897');
assert.deepEqual(parentsOf(970001),[970096,970097]);
assert(kinship.get(960019).has(970001));
assert.deepEqual([...routeToKin(960047)].map(x=>x.id),[960040,960041,960043,960046,960047]);
assert.equal(dossiers.liliane.sections[passagesDirects.convoi[1]][0],'Sept Crouvoisier dans le train n° 55');
assert(dossiers.originesbreyer.sections[passagesDirects.messidor[1]][1].includes('18 juillet 1798'));
for(const i of [960042,960132,960133]){
 assert.equal(kinship.get(i).get(960040).role,'Parents');
 assert(!kinship.get(i).get(960040).possible);
 assert(!kinship.get(i).has(960041));
 assert(!familyTrail.get(i).localDoubt);
}
assert(relatives[960042].given.includes('Suzanne'));
assert(kinship.get(900101).get(965079).role==='Union');
assert(kinship.get(900102).get(965080).role==='Union');
assert(kinship.get(14).get(965077).possible);
assert(kinship.get(14).get(965078).possible);
for(const n of [960050,960051,960054,960055]){
 assert.deepEqual(parentsOf(n),[14,15]);
 assert(!disputed.has(n));
 assert(!kinship.get(n).get(14).possible&&!kinship.get(n).get(15).possible);
 assert(kinship.get(7).get(n).possible);
}
assert(!kinship.get(960050).get(960054).possible);
assert(!kinship.get(960050).get(960055).possible);
assert.equal(relatives[968032].died,'1er octobre 1998');
assert(disputed.has(968032));
assert(disputed.has(902121));
assert.equal(kinship.get(902121).get(974280).role,'Petit-fils');
assert.equal(kinship.get(974280).get(902121).role,'Grand-père');
assert.equal(relatives[974280].died,'mars 2019');
assert(relatives[974280].sources.includes('PLU52'));
assert(relatives[902121].note.includes('un autre homme'));
assert(relatives[902122].sources.includes('PLU11'));
assert.equal(relatives[901010].given,'Adrien Victor Raymond');
assert(relatives[901007].sources.includes('PPI83'));
assert.equal(relatives[960051].born,'17 novembre 1933');
assert(relatives[965077].sources.includes('DEF2'));
assert(!kinship.get(965077).has(960133));
assert(relatives[960042].note.includes('Zusane'));
for(const i of [960089,960134]){
 assert(kinship.get(i).get(960040).possible);
 assert(!kinship.get(i).has(960041));
}
assert.notEqual(relatives[960133].given,P[7].given);
assert(!disputed.has(960043) && !disputed.has(960044));
for(const [a,b] of [[967042,15],[960040,14],[967042,967053],[967046,15],[967046,975004],[975004,975006]]){
 assert.equal(kinship.get(a).get(b).possible,false);
}
for(const n of [967042,967053,960040,960041,960042,960043,960044]){
 assert(!familyTrail.get(n).localDoubt);
}
assert(kinship.get(975008).get(967041).possible);
assert(kinship.get(975009).get(965493).possible);
assert(kinship.get(965077).get(14).possible);
for(const n of [960049,960050,960051,960052,960053,960054,960055]){
 assert(familyTrail.get(n).localDoubt);
}
assert(relativeMatches(['pister','conseiller']).some(([p])=>p.id===930022));
assert(relativeMatches(['alain','pister'],true).some(([p])=>p.id===930004));
assert(dossiers.fratries.sections[passagesDirects.alain[1]][0].includes('Alain'));
assert(dossiers.originesleydinger.sections[passagesDirects.sacksteder[1]][0].includes('sœurs'));
assert.equal(kinship.get(49).get(950008).possible,false);
assert.equal(kinship.get(49).get(950001).possible,false);
assert.equal(relatives[950008].born,'27 décembre 1862');
assert.equal(entries.filter(a=>a.p.id===940036&&a.type==='Mariage').length,1);
for(let id=970118;id<=970162;id++){
 assert(Object.values(kinSections).some(ids=>ids.includes(id)),'Récit belge à relier pour '+id);
 assert(familyTrail.get(id).possible);
 for(const parent of parentsOf(id))assert(kinship.get(id).get(parent).possible);
}
assert.deepEqual(parentsOf(970048),[970118,970119]);
assert.deepEqual(parentsOf(970108),[970125,970126]);
assert.deepEqual(parentsOf(970149),[970151]);
assert.deepEqual(parentsOf(970113),[970149,970150]);
assert.equal(kinship.get(970113).get(970155).role,'Fratrie');
assert(kinship.get(970129).get(970130).possible);
assert(!kinship.get(970106).has(970149));
assert.equal(kinship.get(970011).get(970014).role,'Fratrie');
assert.equal(kinship.get(970027).get(970032).role,'Fratrie');
assert.equal(kinship.get(970014).get(970032).role,'Union');
assert(!kinship.get(970014).has(970027));
assert.equal(kinship.get(970084).get(970091).role,'Enfants');
assert.equal(households.get(970091)[0].adults.length,1);
assert.deepEqual([...routeToKin(970059)].map(x=>x.id),[960019,970003,970011,970029,970053,970059]);
assert.equal(P[93].born,'8 novembre 1818');
assert.equal(P[93].father,186);
assert.equal(P[187].father,374);
assert.equal(kinship.get(93).get(960039).role,'Fratrie');
assert.equal(kinship.get(186).get(960039).possible,false);
assert.equal(entries.filter(a=>a.p.id===93&&a.type==='Naissance').length,1);
assert.equal(P[90].mother,181);
assert.equal(P[181].surname,'LOHRE');
assert.equal(P[180].baptism,'15 juin 1786');
assert.equal(P[360].birth,'');
assert.equal(familyTrail.get(950021).anchor,49);
assert.deepEqual(routeToKin(950021).map(link=>link.id),[950008,950012,950019,950021]);
assert(!kinWarning(familyTrail.get(950021)).includes('Marguerite'));
assert(kinWarning(familyTrail.get(950021)).includes('Émile'));
assert(familyTrail.get(950021).possible);
assert.equal(kinship.get(950019).get(950021).role,'Enfants');
assert(!kinship.get(950018).has(950017));
// Une orthographe voisine ou un prénom traduit doit mener à la même personne, et le nom passe avant une simple mention.
for(const q of [['trunzler','nikolaus'],['truntzler','nicolas'],['trunzler','1892']])assert(relativeMatches(q).some(([p])=>p.id===965420),q.join(' '));
assert(relativeMatches(['pierre','mang']).some(([p])=>p.id===965309));
assert.match(relativeMatches(['nikolaus','truntzler'])[0][0].given,/Nikolaus/);
assert(relativeMatches(['trevisse']).some(([p])=>p.id===950021));
assert.equal(P[49].birth,'16 MAR 1854');
assert.equal(P[199].father,398);
assert.equal(P[97].birth,'18 MAR 1820');
assert.equal(P[194].given,'Étienne');
assert.equal(P[1423].death,'12 MAR 1741');
assert(!P[1429].surname&&!P[1429].father);
assert.equal(P[713].baptism,'12 mai 1692');
assert.equal(P[5693].father,11386);
assert.equal(P[103].father,206);
assert(kinship.get(12).get(960005).possible);
assert(kinship.get(960013).get(960002).possible);
assert(!kinship.get(6).has(960013));
assert.equal(kinship.get(940010).get(960006).role,'Union');
assert.equal(entries.filter(a=>a.p.id===960021&&a.other?.id===96).length,1);
assert.equal(entries.find(a=>a.p.id===25&&a.type==='Distinction'&&a.dt==='6 février 1931').section,passagesDirects.mohr1931[1]);
assert.equal(entries.find(a=>a.p.id===25&&a.type==='Publication'&&a.dt==='4 mai 1949').section,passagesDirects.septenfants[1]);
for (const ref of ['J31F41','J31F38','J31F71','LMP19']) {
  assert(dossiers.originesleydinger.sections[passagesDirects.mohr1931[1]][2].includes(ref));
}
relativePage(960115);
for(const i of [2,4,5])assert(box.innerHTML.includes('data-dossier="pfeiffer" data-section="'+i+'"'));
assert.equal(kinship.get(960115).get(960091).possible,false);
assert.equal(kinship.get(960143).get(960112).possible,true);
assert.equal(kinship.get(960139).get(960199).possible,false);
assert.deepEqual(routeToKin(960151).map(a=>a.id),[960091,960123,960151]);
assert.equal(relatives[960114].died,'30 décembre 1971');
assert.equal(relatives[960116].born,'21 juin 1908');
assert.equal(relatives[960141].surname,'MITIUS');
assert.equal(P[397].death,'7 JAN 1814');
assert.equal(relatives[940025].baptism,'7 juin 1678');
assert.equal(entries.filter(a=>a.p.id===5676&&a.type==='Mariage').length,1);
assert.equal(entries.filter(a=>a.type==='Baptême').length,Object.values(entourage.parish).filter(a=>a.baptism).length);
assert(towns.Schorbach.events.some(([p,k])=>p.id===5677&&k==='Inhumation'));
assert(towns['Verrerie-Sophie'].xy&&towns['Völklingen'].xy&&towns['Püttlingen'].xy);
for(scope of Object.keys(filters)){
 const html=chrono();
 assert(!html.includes('undefined')&&datesInScope().length);
}
scope='kin';
assert(datesInScope().every(a=>relatives[a.p.id]));
assert(chrono().includes('data-relative="930022"'));
assert.equal(sortD('1er mai 2025'),20250501);
for(const [group,route] of Object.entries(timeScopes)){
 assert(readTimeKey(route));
 assert.equal(scope,group);
 assert.equal(timeKey(),route);
}
assert(!readTimeKey('chronoinconnue'));
assert(readTimeKey('chronolucien?periode=1600&type=Bapt%C3%AAme&q=mariaposching'));
assert.deepEqual(datesInScope().map(a=>a.p.id),[960445,960444,3098,960443]);
assert.equal(timeKey(),'chronolucien?periode=1600&type=Bapt%C3%AAme&q=mariaposching');
assert(chrono().includes('data-century="16" aria-pressed="true"'));
assert(readTimeKey('chrono?q=leydinger+1962'));
assert.equal(datesInScope().filter(a=>a.story).length,2);
assert(readTimeKey('chrono?q=Willy+Pieper'));
assert(datesInScope().some(a=>a.p.id===4));
assert(readTimeKey('chrono?q=kaiser+sagstetter+1642'));
assert(datesInScope().some(a=>a.type==='Mariage'&&a.p.id===6168));
assert(readTimeKey('chrono?periode=123&type=Inconnu&q=introuvablexyz'));
assert.equal(kind,'');assert.equal(century,0);
assert(chrono().includes('Aucun événement trouvé'));
assert(readTimeKey('chrono'));
assert.equal(datesInScope().length,entries.length);
scope='lucien';
assert(datesInScope().some(a=>a.p.id===49));
assert(!datesInScope().some(a=>a.p.id===5));
scope='yvette';kind='Baptême';century=16;
assert(datesInScope().some(a=>a.p.id===940025));
scope='all';kind='';century=0;
pistes=false;
assert.deepEqual(parentsOf(13),[]);
assert.deepEqual(couple(26),[null,null]);
assert.deepEqual(couple(27),[null,null]);
assert.deepEqual(couple(101),[null,null]);
assert.equal(treeReview(101),'');
assert(!reviewNote(101).includes('1831'));
assert.equal(roseCount(),0);
assert.equal(treeReview(6),'');
assert(!lineage(13).includes('969006'));
assert(!levels(1,parentsOf).flat().some(([id])=>!P[id]));
assert.deepEqual(levels(969303,parentsOf).map(row=>row.length),[2,4,8]);
assert.equal(kinzigLine(969303),georgWithLeads);
assert(datesInScope().some(a=>a.p.id===930004));
assert(!datesInScope().some(a=>a.p.id===49));
assert(!chrono().includes('Lien à vérifier'));
assert(kinLinks(6).includes('930004'));
assert(kinLinks(1).includes('900001'));
assert(!Object.values(images).some(path=>path.includes('livret')));
assert.equal(dossiers.livret.sections.length,6);
assert.equal(Object.values(passagesDirects).filter(([key])=>key==='livret').length,6);
assert.equal(passagesDirects.baptemes[0],'siersthal');
assert.equal(passagesDirects.baptemespieper[0],'livret');
for(const [i,pair] of Object.entries(livretSection)){
 const p=kinName(+i);
 assert.equal(p.bp,'Saint-Avold');
 assert.equal(p.surname,'PIEPER');
 for(const [j,type] of ['Naissance','Baptême'].entries()){
  const items=entries.filter(a=>a.p.id===+i&&a.type===type);
  assert.equal(items.length,1);
  assert.equal(items[0].section,pair[j]);
  assert.equal(items[0].dossier,'livret');
  assert(towns[townName(items[0].loc)].xy);
 }
}
assert.equal(relatives[900011].born,'10 mars 1995');
assert.equal(relatives[900001].baptism,'23 février 1997');
assert.equal(relatives[900021].baptism,'11 juillet 1999');
assert.equal(relatives[900003].born,'2014');
assert.equal(entries.filter(a=>a.dossier==='livret').length,11);
familyTab=0;
assert(!familyPage().includes('undefined'));
kinList.length`;
console.log(runInNewContext(script+'\nfunction address(){}\n'+check,{document,assert,innerWidth:1000,URLSearchParams}),'fiches de proches vérifiées.');
