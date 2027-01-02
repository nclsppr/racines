// Vérifier les renvois et préparer une version lisible directement sur GitHub.
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import {Script,runInNewContext} from 'node:vm';
import assert from 'node:assert/strict';

const base = new URL('../public/', import.meta.url);
const read = file => readFileSync(new URL(file,base),'utf8');
const {data,images,dossiers,gallery,jobs,requests,albumOrder,passagesDirects,evacuation,evacPeriod,evacPage,evacMatches,personBySosa,sosaNumbers,sosaFor,sideOf} = runInNewContext([
  read('data.js'),read('images.js'),read('icons.js'),read('main.js'),
  read('pages.js'), read('branches.js'), read('archive.js'), read('questions.js'), read('proches.js'), read('familles.js'), read('heritage.js'), read('rescue.js'), read('listen.js'), read('search.js'),
  `{
    const routes=${JSON.stringify(read('route.js'))};
    const records={
      1:{father:8,mother:9,wedding:'1er janvier 1900 à Merlebach'},
      2:{father:8,mother:9,wedding:'1er janvier 1900'},
      3:{father:9,mother:10,wedding:'29 février 1900'},
      4:{father:10,mother:11,wedding:'avant 3 mars 1900'},
      5:{father:8,mother:11,wedding:'1er janvier 1900'},
      6:{father:10,mother:9,wedding:'1er février 1800'},
      7:{father:10,mother:9,wedding:'2 février 1800'},
      8:{},9:{},10:{},11:{}
    };
    const sample=heritageWeddings(records);
    assert.equal(sample.length,2);
    assert(sample.every(row=>row.weekday===0&&row.month===0));
    const dates=heritageWeddings(P);
    const eighteenth=heritageSeries(dates,17,'weekday');
    assert.equal(eighteenth.bars[1].items.length,78,'Revoir le récit si les mariages du mardi évoluent');
    assert.equal(eighteenth.rows.length,118);
    assert.equal(heritageSeries(dates,0,'month').bars.flatMap(b=>b.items).length,dates.length);
    assert.equal(dates.filter(r=>r.date.toISOString().startsWith('1737-02-12')).length,2);
    const article=heritagePage();
    assert(!article.includes('undefined'));
    // The story is written for every reader, and its chapters keep their place in the list.
    assert(!/votre (grand|fratrie)|Nico,|Maga\\b/.test(article),'La chronique s’adresse à tous les lecteurs');
    for(let i=0;i<heritageChapters.length;i++)assert(article.includes('id="chapitre-'+i+'"')&&article.includes('data-chapter="'+i+'"'),'chapitre '+i);
    for(const key of ['valentin','rosa','soeurs','lea','trevisse','lucien']){
      assert(article.includes('href="#heritage-'+key+'"'));
      assert(article.includes('id="heritage-'+key+'"'));
    }
    assert(article.includes(S.MZ14.url)&&article.includes(S.VSO22.url));
    assert(!article.includes('mail.google'));
    assert(article.includes(images.lichtenthal));
    for(const k of ['MZ35','MZ36','MZ38','MZ39'])assert(article.includes(S[k].url));
    assert(article.includes(S.ICR15.url)&&article.includes(S.ICR3.url));
    // Every question leads to a real photo, record or story, and the two questions on parentage keep their weight.
    const questions=asksPage();
    assert(!questions.includes('undefined')&&asks.length<askWords.length);
    assert.equal(asksWeight(),515,'Un lien a été confirmé ? Retirer la question correspondante');
    const ranked=priorities();
    assert.equal(ranked.length,people.filter(p=>disputed.has(p.id)).length);
    assert.deepEqual(ranked.slice(0,3).map(r=>[r.id,r.exclusive,r.total]),[[7,277,277],[12,236,239],[21,209,212]]);
    assert.equal(dependsOn([12,13]),238);
    assert(reviewResults('716').includes('data-letter="52"'));
    for(const n of [56,1498,2964,7207])assert(disputed.has(n)&&researchTargets[n]);
    assert.equal(dependsOn([12,12]),236);
    for(const [id,[target,request]] of Object.entries(researchTargets)){
      assert(disputed.has(+id)&&P[id]&&target,id);
      if(request)assert(openRequests.some(([n])=>n===request));
    }
    assert(reviewResults('Emile Pierre Leydinger',6).includes('data-letter="12"'));
    assert(!reviewResults('12',5).includes('data-id="12"'));
    assert(reviewResults('12',6).includes('data-id="12"'));
    assert(reviewResults('impossible-nom-introuvable').includes('Aucune filiation'));
    assert(!reviewPage().includes('undefined'));
    for(const a of asks){
      assert(/ \\?$/.test(a.q),a.q);
      for(const n of a.photos||[])assert(gallery[n]&&images[gallery[n][0]],a.q);
      if(a.detail)assert(lite[a.detail]);
      if(a.id)assert(P[a.id]);
      if(a.dossier)assert(dossiers[a.dossier[0]].sections[a.dossier[1]],a.q);
    }
    assert.deepEqual(dossiers.muller.sections[passagesDirects.bernardprintz[1]][2].slice(0,3),['PMT1','PMT2','PMT3']);
    assert(article.includes('id="heritage-mayenne"')&&article.includes('21 h 30')&&article.includes('11 h 30'));
    for(const k of ['AVM1','AVM2','AVM3'])assert(article.includes(e(S[k].url)));
    for(const [,anchor] of article.matchAll(/href="#(heritage-[a-z]+)"/g)){
      assert(article.includes('id="'+anchor+'"')&&routes.includes("'"+anchor+"'"),anchor);
    }
    assert(article.includes('href="#heritage-paula"')&&article.includes('id="heritage-paula"'));
    for(const k of ['AVM4','AVS24','AVS25','AVS27','AVS33','AVS36','MLE18','ROS57'])assert(article.includes(e(S[k].url)));
    for(const k of ['BEX13','BEX15','BEX16','GA2','VWS9','VWS11'])assert(article.includes(e(S[k].url)));
    assert.deepEqual(noces1873.map(n=>n[3]),[75,76,77,78,79]);
    assert.deepEqual(noces1873.filter(n=>n[2]!==n[3]).map(n=>n.slice(2,4)),[[76,77],[77,78]]);
    const comparison=tables1873();
    assert.equal((comparison.match(/class="ecart"/g)||[]).length,2);
    for(const row of noces1873)for(const source of row.slice(4))assert(comparison.includes(e(S[source].url)));
    assert.equal(verdun1935.length,10);
    assert.equal(new Set(verdun1935.map(([nom])=>nom)).size,9);
    assert.deepEqual(verdun1935.map(([nom,ville],i)=>ville==='Merlebach'?i+1:null).filter(Boolean),[1,2,3,5,8]);
    assert.deepEqual(verdun1935[2],['Breyer','Merlebach']);
    assert.equal((volVerdun().match(/<strong>/g)||[]).length,10);
    assert.deepEqual(passagesDirects.pavemorin,['sarre',234]);
    assert.deepEqual(passagesDirects.albertlouis,['originesbreyer',162]);
    for(const id of ['JTR47','JTR48','JTR60','JTR61','JTR32','JTR34'])assert(dossiers.originesbreyer.sections[162][2].includes(id));
    assert(suitePieper[67]&&pieperVoyages(67).includes('47 fois sur 48'));
    assert.deepEqual(vente1939.map(r=>r[0]),[1,2,3,4,5,6,7,8,9,10,12,14]);
    assert(vente1939.every(r=>r.length===9&&r.every(Number.isInteger)));
    assert.deepEqual(vente1939[0],[1,165,150,165,150,154,140,143,130]);
    const écarts=vente1939.flatMap(r=>[1,3,5,7].map(c=>[r[0],(c+1)/2,r[c],r[c+1]]));
    assert.deepEqual(écarts.filter(([, ,m,f])=>10*m!==11*f),[[14,2,340,310]]);
    assert(pieperVoyages(66).includes(e(S.PLU127.url)));
    assert(suitePieper[66]&&pieperVoyages(66).includes('Keuth'));
    assert(suitePieper[65]&&pieperVoyages(65).includes('433 pas-'));
    assert(received.get(3)==='PSG1'&&!openRequests.some(r=>r[0]===3));
    assert(received.get(13)==='FOS2'&&!openRequests.some(r=>r[0]===13));
    assert(dossiers.chantal.sections[0][2].includes('FOS2'));
    assert.equal(openRequests.length,requests.length-received.size);
    for(const [i,src] of received)assert(!openRequests.some(r=>r[0]===i)&&S[src]);
    assert.equal(asks.filter(a=>a.on).map(a=>a.id).join(','),'7,12');
    const dieuze=familleDieuze();
    for(const n of [960050,960051,960054])assert(dieuze.includes('data-relative="'+n+'"'));
    assert(dieuze.includes('data-id="7"')&&received.has(44));
    const latest=newsBlock();
    assert(!latest.includes('undefined')&&news.length===6);
    for(const [,title,,to] of news)assert(newsPages[to]||P[to]||passagesDirects[to],title);
    const mothers=tableauFreyming();
    assert.equal(new Set(meresFreyming.map(row=>row[0])).size,14);
    assert.equal(meresFreyming.length,14);
    assert.equal(meresFreyming[8][0],'Leydinger-Walter');
    assert.equal(meresFreyming[8][2],6);
    assert.equal(meresFreyming.reduce((sum,row)=>sum+row[2],0),75);
    for(const [name,,count,ref] of meresFreyming){
      assert(mothers.includes(name)&&mothers.includes(e(S[ref].url)));
      assert(dossiers.journaux.sections[passagesDirects.meresfreyming[1]][2].includes(ref));
      assert(count>=5);
    }
    const dons=donsReumaux();
    assert.equal(secoursReumaux.length,39);
    assert.equal(secoursReumaux.filter(([n])=>n===null).length,10);
    assert.equal(secoursReumaux.reduce((a,[n])=>a+(n??0),0),61);
    assert.equal(secoursReumaux.reduce((a,[,f])=>a+f,0),25400);
    for(const i of [10,23])assert.deepEqual(secoursReumaux[i-1],[1,600]);
    assert(dons.includes(S.PXR39.url));
    assert(article.includes('Les trente-deux lampes de Reumaux'));
    const lampes=[...article.split('class="h-lampes"')[1].split('</dl>')[0].matchAll(/<dd>([0-9]+)<[/]dd>/g)].map(m=>Number(m[1]));
    assert.equal((photoLampes().match(/<img /g)||[]).length,2);
    assert(article.includes(photoLampes()));
    assert.deepEqual(lampes,[32,22,54]);
    assert.equal(lampes[0]+lampes[1],lampes[2]);
    for(const src of ['PXR40','PXR41','PXR42','ANNL1','ROL99586','ROL99580','ROL99579','ROL1925','SVL1','KLS8'])assert(article.includes(e(S[src].url)),src);
    assert.deepEqual(passagesDirects.septdeces,['beauraing',30]);
    assert.deepEqual(passagesDirects.vingtdeuxretours,['parentsrose',442]);
    assert.equal((Date.UTC(1842,4,29)-Date.UTC(1842,4,20))/86400000,9);
    assert.equal((Date.UTC(1840,1,21,15)-Date.UTC(1840,1,20,17))/3600000,22);
    const portraits=portraitsDeClasse();
    assert.equal((portraits.match(/class="school-zone"/g)||[]).length,4);
    for(const {photo,boxes} of portraitsEcole){
      assert(portraits.includes(images[gallery[photo][0]]));
      assert.equal(boxes.length,2);
      for(const [l,t,r,b] of boxes)assert(l+r<100000&&t+b<100000);
    }
    const classe=classeSainteBarbe();
    assert.equal((classe.match(/<i><[/]i>/g)||[]).length,52);
    assert.deepEqual([...classe.matchAll(/<b>([0-9]+)<[/]b>/g)].map(m=>Number(m[1])),[7,8,12,12,13]);
    assert(classe.includes('data-photo="7"'));
    const quotes=prixFerblanterie();
    assert.equal(offresMairie.length,4);
    assert.equal(offresMairie.filter(([,town])=>town==='Merlebach').length,3);
    assert.equal(offresMairie.find(([name])=>name==='Pieper')[2],119750);
    assert(quotes.includes('153,20 francs')&&quotes.includes(e(S.PPM2.url)));
    assert(quotes.includes(e(S.PPM40.url))&&!quotes.includes('reste inconnu'));
    assert.equal(travauxMairie.length,7);
    assert.deepEqual(travauxMairie.filter(([, ,ville])=>ville==='Merlebach').map(([,nom])=>nom),['Heil','Dome','Pieper','Dolisy','Ripp']);
    assert.equal(travauxMairie.filter(([lot,nom])=>lot==='Ferblanterie'&&nom==='Pieper').length,1);
    assert(chantierMerlebach().includes('5 des 7 lots'));
    const notices=avisForbach();
    assert(notices.includes('8,8 m'));
    for(const ref of ['WRF1','BMP8','RFB11','RFB12'])assert(notices.includes(e(S[ref].url)));
    const flandre=flandre1918();
    for(const ref of ['JFL1','JFL2','JFL3','JFL4','JFL5','JFL6','JFL7'])assert(flandre.includes(e(S[ref].url)));
    const maquis=registresEugene();
    assert.equal(finsMaquis.length,16);
    assert.equal(finsMaquis[2],'08-22');
    assert.equal(finsMaquis.map((fin,i)=>fin==='09-13'?i+1:null).filter(Boolean).join(','),'1,2,4,6,7,9,10,11,12,13');
    assert(maquis.includes('10 lignes sur 16')&&maquis.includes('eugene">11</li>')&&maquis.includes('Courvoisier'));
    for(const ref of ['FFI52A','FFI52M','FFI52G','FFI52S'])assert(maquis.includes(e(S[ref].url)));
    assert(article.includes('href="#heritage-bernard"')&&article.includes('id="heritage-bernard"'));
    assert(article.includes(e(S.PMT1.url))&&article.includes(e(S.PMT2.url)));
    assert(article.includes('href="#heritage-comptoir"')&&article.includes('id="heritage-comptoir"'));
    assert(article.includes('82,50')&&article.includes(e(S.PLU125.url)));
    assert(article.includes('href="#heritage-bremen"')&&article.includes('id="heritage-bremen"'));
    assert(article.includes(images.bremen1929)&&article.includes('Bild 102-01055'));
    for(const [name,section,ref] of [['bremen',54,'PLU30'],['europapieper',55,'PLU32'],['diplomepieper',56,'PLU51'],
        ['hanspieper',57,'PLU52'],['susannepieper',58,'PLU48'],['jeannelevy',59,'PLU59'],['cartespieper',60,'PLU66']]){
      assert.deepEqual(passagesDirects[name],['sarrelouis',section]);
      assert(dossiers.sarrelouis.sections[section][2].includes(ref));
      assert(pieperVoyages(section).includes(e(S[ref].url)));
    }
    assert(pieperVoyages(54).includes(images.bremen1929));
    assert.equal(gallery[25][0],'palais-bosphore');
    assert(article.includes('id="heritage-mesnil"')&&article.includes('href="#heritage-mesnil"'));
    for(const id of ['heritage-cecile','heritage-provins'])assert(article.includes('id="'+id+'"')&&article.includes('href="#'+id+'"'));
    for(const k of ['AVC1','AVC2','AVC3','AVC8','AVC9','AVC11','AVC12','AVC15'])assert(article.includes(e(S[k].url)));
    assert(article.includes(images.provins1918));
    for(const id of ['heritage-prince','heritage-cravates'])assert(article.includes('id="'+id+'"')&&article.includes('href="#'+id+'"'));
    const promotion=promotionDeBill();
    assert.equal(promotion.split('<i></i>').length-1,21);
    assert.equal(promotion.split('<span></span>').length-1,135);
    assert(promotion.includes('13,5')&&promotion.includes('156'));
    for(const k of ['MLD89','MLD90','MLD99','MLD102','MLD103','MLD105','MLD108','MLD109','MLD111'])assert(article.includes(e(S[k].url)));
    assert(article.includes(images.purpleHeart1943)&&article.includes(e(S.MLD114.url)));
    assert(article.includes('id="h-anna"')&&article.includes('988'));
    for(const k of ['vintNoms','vintMetier'])assert(images[k]&&article.includes(images[k]));
    assert(article.includes('médaille Henry Price')&&article.includes(e(S.VNT9.url)));
    assert(promotionWakefield().includes('31 des 70 diplômés')&&promotionWakefield().includes('44 %'));
    assert(article.includes(images.broadwayNoms)&&article.includes(images.broadwayAtelier));
    for(const id of ['heritage-coldharbor','heritage-relais'])assert(article.includes('id="'+id+'"')&&article.includes('href="#'+id+'"'));
    for(const photo of ['browner','martinM','coldHarbor','coldCamp'])assert(images[photo]&&article.includes(images[photo]));
    assert(article.includes(e(S.PCH7.url))&&article.includes('≈ 7 s')&&article.includes('25 s'));
    const sommaire=article.split('class="h-picks ')[1].split('</div>')[0];
    const ancres=[...sommaire.matchAll(/href="#(heritage-[^"]+)"/g)].map(m=>m[1]);
    const leintrey=article.split('class="h-digital h-leintrey"')[1].split('</table>')[0];
    assert.equal(leintrey.split('scope="row"').length-1,6);
    assert.equal(leintrey.split('<td>—</td>').length-1,3);
    for(const [i,age] of [[3,14],[4,12],[5,10],[6,8],[7,5],[8,3],[11,21],[12,14],[13,12]]){
      const url=e(S['LXR'+i].url);
      assert(leintrey.includes(url)&&leintrey.split(url)[1].split('</a>')[0].endsWith('>'+age+' ans'));
      assert(S['LXR'+i].title.includes(age+' ans'));
    }
    for(const k of ['LXR1','LXR2','LXR9','LXR10','DJB1','DJB2'])assert(article.includes(e(S[k].url)),k);
    assert.deepEqual(dossiers.crouvoisier.sections[33][2].slice(-4),['CXB1','VPT21','BRX5','CXB2']);
    assert(article.includes(chantierMerlebach())&&article.includes(e(S.PPM41.url)));
    assert.deepEqual(passagesDirects.aboutbour,['sarrelouis',79]);
    const bour=article.split('id="heritage-aboutbour"')[1].split('id="heritage-hatice"')[0];
    for(const k of ['ABJ1','ABJ3','MGR3'])assert(bour.includes(e(S[k].url)),k);
    assert(bour.includes('fils adoptif de Jean Nicolas Bour')&&bour.includes('probablement frère et sœur'));
    for(const [place,key] of ['passagemorel','cinqplumes','temoinsyvonne','filsanne','augustemoulin','deuxmelingue','deuxbattlogg'].entries())
      assert.deepEqual(passagesDirects[key],['muller',82+place]);
    for(const k of ['JMO1','JMO12','PECN3'])assert(article.includes(e(S[k].url)),k);
    const bapt=article.split('id="heritage-sagefemme"')[1].split('</figure>')[0];
    assert.equal((bapt.match(/<li[ >]/g)||[]).length,6);
    assert.equal((bapt.match(/class="h-marque-f/g)||[]).length,4);
    assert(bapt.includes(e(S.VKS1.url)));
    assert.equal((Date.UTC(1733,7,5)-Date.UTC(1733,3,14))/86400000,113);
    assert.equal((10*60+30-60)/60,9.5);
    const meres=article.split('id="heritage-meres"')[1].split('</figure>')[0];
    const releve=[...meres.matchAll(/data-parent="(.?)" class="([^"]*)"/g)];
    assert.equal(releve.length,86);
    assert.equal(releve.filter(([,c])=>c!=='-').length,32);
    assert.equal(releve.filter(([,c])=>'PMA'.includes(c)).length,31);
    assert.equal(releve.filter(([,c])=>c==='M').length,8);
    assert.equal(releve.filter(([,c])=>c.toUpperCase()==='M').length,9);
    assert.equal(releve.filter(([,,c])=>c.includes('h-ley')).length,5);
    for(const src of ['LMF75A','LMF75B','LMF75C','LMF75D','LMF75E'])assert(meres.includes(e(S[src].url)),src);
    assert.deepEqual(passagesDirects.meresmerlebach,['journaux',112]);
    assert.deepEqual(passagesDirects.numeroleydinger,['journaux',113]);
    for(const src of ['MTU1','MTU3','MTU4'])assert(article.includes(e(S[src].url)),src);
    assert.deepEqual(passagesDirects.janetassurances,['originesleydinger',254]);
    assert.deepEqual(passagesDirects.delphineplage,['originesleydinger',255]);
    assert.equal(ancres.length,70);
    for(const k of ['BJO1','BJO2','BJO3','BJO7','BJO8'])assert(article.includes(e(S[k].url)),k);
    assert.deepEqual(passagesDirects.enfantscivray,['sarre',269]);
    assert.deepEqual(passagesDirects.decesguillaume,['journaux',44]);
    assert.equal((Date.UTC(1947,9,11)-Date.UTC(1947,8,10))/86400000,31);
    assert(!data.people[10].death);
    for(const k of ['BADT1','BADT2','BRAD1'])assert(article.includes(e(S[k].url)),k);
    assert(dossiers.sarre.sections[passagesDirects.annemarieadt[1]][2].includes('BADT1'));
    assert(dossiers.journaux.sections[passagesDirects.pigeons[1]][2].includes('BADT2'));
    assert.equal(new Date(Date.UTC(1936,5,16)).getUTCDay(),2);
    assert(dossiers.journaux.sections[44][2].includes('BJO1'));
    assert(dossiers.civray.sections[15][2].includes('BJO3'));
    assert(dossiers.sarre.sections[41][2].includes('BJO7'));
    assert(article.includes('aria-label="Soixante-dix histoires à découvrir"'));
    for(const src of ['TLP2','TLP5','HLG3','HLG4','JGA1','JGA3','JGA4'])assert(article.includes(e(S[src].url)),src);
    for(const pic of ['roseGeorges','roseAlice','pragherPlace'])assert(images[pic]&&article.includes(images[pic]));
    assert.deepEqual(passagesDirects.garnier1920,['muller',50]);
    assert.deepEqual(passagesDirects.garnier1850,['muller',52]);
    assert(article.includes(e(S.HLG20.url))&&article.includes(e(S.HLG10.url)));
    assert(article.includes('Félicité est donc la demi-sœur de Victor.'));
    const winters=hiversFamille(data.people);
    assert.deepEqual(winters.map(x=>x.items.length),[0,1,0,2,1,1,3,0,2,0,7,1,0,2,0,2,0,0,0,1,1]);
    assert.deepEqual(winters[10].items.map(x=>x.p.id),[67,132,66,397,182,399,396]);
    const probe={given:'Élise',surname:'Essai',death:'29 FEB 1812'};
    assert.equal(hiversFamille([probe,probe,{...probe,death:'BEF 1 FEB 1812'}])[8].items.length,1);
    assert(article.includes('4 décès cet hiver-là sur 21 relevés'));
    assert.equal((Date.UTC(1814,2,16)-Date.UTC(1813,11,13))/86400000,93);
    assert.equal((Date.UTC(1814,2,16)-Date.UTC(1814,0,25))/86400000,50);
    for(const year of [1788,1811])assert.equal(new Date(Date.UTC(year,1,5)).getUTCDay(),2);
    assert(article.includes('Quatre femmes en 93 jours')&&article.includes(images.geislautern1810));
    for(const src of ['KGE1','KGE3','KGE7','KGE9'])assert(article.includes(e(S[src].url)));
    assert(article.includes('7 décès sur 24')&&article.includes(images.wochenblatt1813));
    assert(dossiers.sarrelouis.sections[4][2].includes('HVR1'));
    assert.deepEqual(ancres.slice(0,15),['heritage-meres','heritage-sagefemme','heritage-aboutbour','heritage-eugenie','heritage-deuxmardis','heritage-catherine','heritage-breyer1947','heritage-elise','heritage-frances','heritage-suzanne','heritage-mairie','heritage-leintrey','heritage-panoyaux','heritage-dentellemoncourt','heritage-toul']);
    for(const k of ['panoyaux1926','panoyaux1931','panoyaux1936','plaqueJouve'])assert(images[k]&&article.includes(images[k]));
    for(const k of ['JVR9','JVR10','JVR13','JVR14','JVR15','JVR18','JVR19','JVR20','JVR21','JVR22','JVR23','JVR24','JVR27','JVR28','HLG28'])assert(article.includes(e(S[k].url)),k);
    for(const k of ['JVR29','JVR30','JVR25'])assert(article.includes(e(S[k].url)),k);
    assert.deepEqual(passagesDirects.plaquefumin,['muller',65]);
    assert.deepEqual(passagesDirects.vingthuitgerminal,['muller',70]);
    assert.equal((carteMoncourt().match(/<circle /g)||[]).length,55);
    assert(article.includes(images.tulleJacquet));
    assert(barbara1870().includes(images.barbaraSheldon));
    for(const src of ['TSC21','TSC22','PTD9','MCT1','MCT2','MCT9','RHO14'])assert(article.includes(e(S[src].url)),src);
    assert.deepEqual(passagesDirects.cinquantecinqmois,['crouvoisier',100]);
    assert.deepEqual(passagesDirects.troisdossiers,['crouvoisier',105]);
    assert.deepEqual(passagesDirects.deuxbarbara,['hubsch',24]);
    assert.equal(ancres[15],'heritage-lampes');
    assert.equal(ancres[16],'heritage-weyer');
    assert.equal((Date.UTC(1844,9,3)-Date.UTC(1844,8,15))/86400000,18);
    assert(article.includes(e(S.SHB27.url)));
    assert.deepEqual(passagesDirects.nicolassheldon,['hubsch',25]);
    const prenoms=prenomsSchirmann();
    assert(article.includes(prenoms)&&prenoms.includes('7 enfants sur 7')&&prenoms.includes('Pour 5 d’entre eux'));
    assert.equal(prenoms.split('scope="row"').length-1,7);
    for(const k of ['WYP25','WYP26','WYP27','WYP37','WYP39','WYP40','WYP41'])assert(prenoms.includes(e(S[k].url)),k);
    const fete=feteSuzanne();
    assert(article.includes(fete)&&fete.includes('Kupper Pierre, geb. Hector, 6 Kinder.'));
    for(const k of ['KUX87','KUX88','KUX89'])assert(fete.includes(e(S[k].url)),k);
    assert.deepEqual(passagesDirects.neufelise,['crouvoisier',113]);
    for(const k of ['LHP1','LHP2','LHP3','LHP4','LHP5','LHP6','JCX7','DEF1'])assert(article.includes(e(S[k].url)),k);
    assert(article.includes((Date.UTC(1946,8,4)-Date.UTC(1944,11,19))/86400000+' jours'));
    const points=[...article.matchAll(/<i data-rang="([0-9]+)" class="([^"]*)">/g)];
    assert.equal(points.length,94);
    assert.equal(new Set(points.map(m=>m[1])).size,94);
    assert.equal(points.filter(m=>m[2].includes('locale')).length,13);
    assert.deepEqual(points.filter(m=>m[2].includes('elise')).map(m=>Number(m[1])),[14,26]);
    for(const [colonne,huit,neuf,ville] of [['Gauche',17,4,3],['Milieu',26,18,6],['Droite',19,10,4]]){
      assert(article.includes('<th scope="row">'+colonne+'</th><td>'+huit+'</td><td>'+neuf+'</td><td>'+ville+'</td>'),colonne);
    }
    for(const value of ['62 sur 94','32 sur 94','9 sur 13','4 sur 13'])assert(article.includes(value),value);
    assert.deepEqual(passagesDirects.franciswilliam,['originesleydinger',248]);
    assert.deepEqual(passagesDirects.helenasuhm,['parentsrose',446]);
    for(const k of ['FWB1','FWB2','FWB3','FWB4','FWB5','FWB6'])assert(article.includes(e(S[k].url)),k);
    assert(article.includes((Date.UTC(1914,9,24)-Date.UTC(1914,7,27))/86400000+' jours'));
    assert(article.includes('455 des 2 679 mariages enregistrés')&&article.includes(Math.round(100*455/(2224+455))+'&nbsp;%'));
    assert.deepEqual(passagesDirects.sixhector,['originesbreyer',98]);
    for(const k of ['KUX27','KUX80','KUX87','KUX88','KUX89'])assert(dossiers.originesbreyer.sections[98][2].includes(k),k);
    for(const k of ['CAV22','CAV23','CAV24','CAV25','VS05','BREI2004'])assert(dossiers.sarre.sections[47][2].includes(k),k);
    assert.equal((Date.UTC(1914+19,3,5)-Date.UTC(1933,2,29))/86400000,7);
    assert.equal((Date.UTC(2005,0,13)-Date.UTC(2004,9,16))/86400000,89);
    for(const k of ['YKB1','YKB2','YKB3'])assert(dossiers.journaux.sections[43][2].includes(k),k);
    const weyer=baptemesWeyer();
    for(const k of ['WYP17','WYP18','WYP19','WYP20','WYP21','WYP22'])assert(weyer.includes(e(S[k].url)),k);
    assert.equal((weyer.match(/<li>/g)||[]).length,6);
    assert.equal((weyer.match(/Un fils/g)||[]).length,4);
    assert(weyer.includes('2 prénoms d’enfants sur 6 baptêmes'));
    assert.deepEqual(passagesDirects.filsdeweyer,['originesbreyer',175]);
    assert.deepEqual(passagesDirects.placepere,['originesbreyer',180]);
    assert.equal((Date.UTC(1733,5,1)-Date.UTC(1733,3,14))/86400000,48);
    assert.equal((Date.UTC(1921,2,20)-Date.UTC(1921,2,3))/86400000,17);
    assert.equal(ancres[17],'heritage-bouquenom');
    for(const src of ['SBK4','SBK5','SBK6','SBK7','BIR62','BIR73','BIR74'])assert(article.includes(e(S[src].url)),src);
    assert.equal(1770-1674,96);
    assert(article.includes('96 ans')&&article.includes('Laudeck'));
    assert(article.includes(images.vitus1674));
    assert.equal((Date.UTC(1748,1,20)-Date.UTC(1748,0,29))/86400000,22);
    assert.deepEqual(passagesDirects.dispensebircker,['originesbreyer',173]);
    assert.deepEqual(passagesDirects.souslesnoms,['muller',73]);
    assert.deepEqual(passagesDirects.peretfils,['muller',80]);
    for(const k of ['JVR39','JVR40','JVR41','JVR42','JVR43','JVR31','JGM1','HLG40','PPM16'])assert(article.includes(e(S[k].url)),k);
    for(const k of ['beauchet1909','plumes1931'])assert(images[k]&&article.includes(images[k]));
    assert.deepEqual(passagesDirects.promessepezet,['muller',78]);
    const pezetAlbum=article.split('id="heritage-eugenie"')[1].split('</figure>')[0];
    for(const k of ['HLG44','HLG37'])assert(pezetAlbum.includes(e(S[k].url)),k);
    for(const k of ['badon1767','badon1772'])assert(images[k]&&pezetAlbum.includes(images[k]),k);
    assert(article.indexOf(images.badon1767)<article.indexOf(images.badon1772));
    assert(article.indexOf(images.badon1772)<article.indexOf(images.beauchet1909));
    assert.equal((Date.UTC(1772,0,21)-Date.UTC(1772,0,6))/86400000,15);
    assert(article.indexOf(images.beauchet1909)<article.indexOf(images.richez1915));
    assert.equal((Date.UTC(1809,0,27)-Date.UTC(1809,0,11))/86400000,16);
    assert(dossiers.muller.sections[80][1].includes('Seize jours'));
    for(const k of ['JVR1','JVR4','JVR6','JVR7','HLG23','PRHF3'])assert(article.includes(e(S[k].url)),k);
    for(const pic of ['richez1915','jouvetemoin'])assert(images[pic]&&article.includes(images[pic]));
    assert.equal((Date.UTC(1920,7,14)-Date.UTC(1920,4,20))/86400000,86);
    assert(dossiers.muller.sections[51][1].includes('Deux seulement signent'));
    assert(dossiers.muller.sections[55][1].includes('pas visibles'));
    assert.equal(ancres[18],'heritage-fontaine');
    assert.equal(ancres[19],'heritage-elisabeth');
    const grm=campagnesJoseph();
    assert.equal(grm.split('<b></b>').length-1,79);
    assert.equal(grm.split('<i></i>').length-1,2);
    assert(grm.includes('<i></i><b></b><i></i>')&&article.includes(grm));
    for(const src of ['JCR19','FNY1','FNY2','FNY6'])assert(article.includes(e(S[src].url)),src);
    for(const pic of ['fontaine46','fontaine47','fontaine80'])assert(images[pic]&&article.includes(images[pic]));
    assert(article.includes('Quatre des sept enfants'));
    assert.equal(ancres[20],'heritage-hiver');
    assert.equal((Date.UTC(1874,8,21)-Date.UTC(1873,11,23))/86400000,272);
    assert.equal((Date.UTC(1874,9,3)-Date.UTC(1874,8,21))/86400000,12);
    for(const src of ['LY27','ANNL1','LF1'])assert(article.includes(e(S[src].url)));
    for(const src of ['ANN1','ANN2','ANN3','ANN5','ANN16','ANN17'])assert(article.includes(e(S[src].url)));
    assert.equal(new Set(ancres).size,70);
    for(const id of ancres){
      assert(article.includes('id="'+id+'"'),id);
      assert(routes.includes("'"+id+"'"),'Lien direct manquant dans route.js pour '+id);
    }
    assert(article.includes('id="heritage-victoire"')&&article.includes('href="#heritage-victoire"'));
    for(const k of ['PMTV25','PMTV26','PMTV27','PMTV32','PMTV31','PMTV35','CHAL2'])assert(article.includes(e(S[k].url)));
    assert(images.tenon1908&&article.includes(images.tenon1908));
    assert.equal((datesTenon().match(/<li>/g)||[]).length,4);
    for(const k of ['PMT1','PMT2','PMT4','PMTV31'])assert(datesTenon().includes(e(S[k].url)));
    assert(article.includes('id="heritage-donnelay"')&&article.includes('href="#heritage-donnelay"'));
    for(const k of ['RHO4','RHO5','RHO6','RHO14','RHO19','EG8','CIN2022'])assert(article.includes(e(S[k].url)));
    assert(images.cheminDonnelay&&article.includes(images.cheminDonnelay));
    assert.equal((agesDonnelay().match(/<li[ >]/g)||[]).length,8);
    assert.equal((agesDonnelay().match(/class="centenaire"/g)||[]).length,2);
    assert.equal((Date.UTC(2008,1,17)-Date.UTC(2007,4,15))/86400000,278);
    assert(article.includes('id="heritage-westernland"')&&article.includes('href="#heritage-westernland"'));
    for(const k of ['NYB2','NYB3','NYB6','NYB7','NYB8','NYB10','NYB11','NYB12','MLD27','BFL1','BFL4','BFL6','BFL13','BFL14'])assert(article.includes(e(S[k].url)));
    for(const photo of ['paquebot','manifeste1886','valleeLyngdal'])assert(images[photo]&&article.includes(images[photo]));
    assert.equal((cinqDuWesternland().match(/<circle /g)||[]).length,5);
    assert.equal(37+32+575,46*14);
    assert(article.includes('id="heritage-barriere"')&&article.includes('href="#heritage-barriere"'));
    assert.equal((article.match(/<tr><th scope="row">(?:18|19|20|21|22|23)</g)||[]).length,6);
    assert(article.includes('id="heritage-merker"')&&article.includes('href="#heritage-merker"'));
    assert(article.includes(images.mariaCongres));
    for(const k of ['MFX1','MFX5','MFX6','MFX7','MFF1','MFF4','MFF11','MFF12'])assert(article.includes(e(S[k].url)));
    assert(article.includes('id="heritage-maykemper"')&&article.includes('href="#heritage-maykemper"'));
    for(const k of ['MYA2','MYA3','MYA4','MYA6','MYU5','MYU6','MYU7','MYB2','MYB3','MYB4','MYB5','MYB6','MYB7'])assert(article.includes(e(S[k].url)));
    for(const photo of ['avionPhoto','avionCouverture'])assert(images[photo]&&article.includes(images[photo]));
    assert(article.includes('<del>Germany</del> <ins>France</ins>'));
    assert(article.includes('id="heritage-gobelets"')&&article.includes('href="#heritage-gobelets"'));
    assert(article.includes(images.goussiez)&&article.includes(e(S.GOB1.url)));
    assert(article.includes(e(S.GOB1783.url))&&article.includes(e(S.GOB1785.url)));
    const commune=habitantsMerlebach().replace(/\\s/g,'');
    assert(commune.includes('3701')&&commune.includes('78&nbsp;%')&&commune.includes('4746')&&commune.includes('8447'));
    const bilan=bilanHudnut();
    assert(bilan.includes('219fr 255fr 17fr')&&bilan.includes('491 hommes')&&bilan.includes('475'));
    assert.deepEqual(passagesDirects.coldharbor,['hubsch',16]);
    assert.deepEqual(passagesDirects.relaisparis,['crouvoisier',85]);
    const provins=registreProvins();
    assert.deepEqual([...provins.matchAll(/data-acte="(\\d+)"/g)].map(m=>+m[1]),[253,254,255,256,257,254,253,255,256,257]);
    assert(provins.includes('32 heures')&&provins.includes('27 heures'));
    const mesnil=article.match(/<div class="h-mesnil-casse"[^>]*>(.*?)<\\/div>/)[1];
    assert.deepEqual([...mesnil.matchAll(/<span class="[^"]*">([0-9]+)/g)].map(m=>+m[1]),Array.from({length:30},(_,i)=>91+i));
    assert.deepEqual([...mesnil.matchAll(/class="typo">([0-9]+)/g)].map(m=>+m[1]),[92,96,98,101]);
    assert.deepEqual([...mesnil.matchAll(/class="temoin">([0-9]+)/g)].map(m=>+m[1]),[99,100]);
    for(const k of ['AVP1','AVP2','AVP3','AVP5','AVP6','AVP8','AVP13','AVP14','AVM6'])assert(article.includes(e(S[k].url)));
    assert(article.includes('heritage-hatice')&&article.includes(e(S.MZ47.url)));
    assert(article.includes(images.hector1893)&&article.includes(images.muller1893));
    for(const [name,i,k] of [['deuxnomshector',35,'PMT22'],['nocevacon',36,'PMT34'],['nocevacon',36,'PMTV1'],['nocevacon',36,'PMTV3'],['hectorvoid',37,'PMT28'],['hectorvoid',37,'PMTV6'],['anniversairehector',40,'PMTV9'],['anniversairehector',40,'PMTV10'],['ruechambon',38,'PMT44'],['jeanandrehector',39,'PMT52'],['anniversairehector',40,'PMT47'],['hatice',19,'MZ47']]){
      const [book,index]=passagesDirects[name];
      assert.equal(index,i);assert(dossiers[book].sections[i][2].includes(k));
    }
    assert(article.includes(images.hector65));
    for(const key of ['PMTJ1','PMTJ2','PMTJ3','PMTJ4','PMTJ5','PMTJ6','PMTJ7']){
      assert(dossiers.muller.sections[39][2].includes(key));
      assert(article.includes(e(S[key].url)));
    }
    assert(article.includes(images.marguerite1889)&&article.includes(e(S.PMT9.url)));
    for(const [name,i,k] of [['margueriteprince',32,'PMT4'],['nocehector',33,'PMT9'],['enfantshector',34,'PMT14']]){
      assert.deepEqual(passagesDirects[name],['muller',i]);
      assert(dossiers.muller.sections[i][2].includes(k));
    }
    for(const [i,k] of [[54,'PLU128'],[55,'PLU130']]){
      assert(pieperVoyages(i).includes(e(S[k].url))&&article.includes(e(S[k].url)));
      assert(dossiers.sarrelouis.sections[i][2].includes(k));
    }
    for(const k of ['PPM39','PPM38','YKM7','PJB1','PJB2','PJB3','PJB4','PJB5','PJB8','PJB9'])assert(anciensMerlebach().includes(e(S[k].url)));
    assert.deepEqual(pieper1953.map(row=>row[0]),['Jakob','Ludwig','Luise','Susanne','Wilhelm']);
    assert.equal(new Set(pieper1953.filter(row=>row[3]).map(row=>row[2])).size,2);
    assert(adressesPieper().includes('3 lignes sur 5')&&adressesPieper().includes(e(S.PLU68.url)));
    for(const k of Object.keys(suitePieper))assert(dossiers.sarrelouis.sections[suitePieper[k][1]]);
    assert(dossiers.sarrelouis.sections[58][1].includes('cinq lignes'));
    assert(S.PLU30.url.endsWith('more=607711#607711'));
    const sarrelouis=pieperSarrelouis(),dillingen=bailDillingen();
    assert.equal(pieper1927.length,6);
    assert.equal(new Set(pieper1927.map(row=>row[2])).size,4);
    assert.equal(pieper1927.filter(([nom])=>nom==='Friedrich').length,2);
    assert(sarrelouis.includes('4 fois')&&sarrelouis.includes('sur 6 lignes')&&sarrelouis.includes(e(S.PLU20.url)));
    for(const ref of ['PLU22','PLU23','PLU24','PLU25','PLU26','PLU27'])assert(dillingen.includes(e(S[ref].url)));
    assert(dillingen.includes('Y 136/48')&&dillingen.includes('une seule source'));
    const verrerie=paroissesBubenbach();
    for(const ref of ['BXF7','BXF8','BXF9','BXF10'])assert(verrerie.includes(e(S[ref].url)));
    const adresses=adresseMorgenster(),maisons=maisonsMorgenster();
    for(const ref of ['MGS0','MGS25','MGS27','MGS29','MGS31','MGS32'])assert(adresses.includes(e(S[ref].url)));
    assert.equal([...adresses.matchAll(/<li><b>([0-9]+)<[/]b>/g)].map(m=>m[1]).join(','),'183,181,176');
    assert.equal(maisons.split('class="courant"').length-1,10);
    assert.equal(maisons.split('class="variante"').length-1,2);
    assert(maisons.includes('20 logements sur 24')&&maisons.includes(e(S.MGS15.url)));
    const nocesRufin=mariagesRufin();
    for(const ref of ['PFD26','PFD22','PFD47','PFD46'])assert(nocesRufin.includes(e(S[ref].url)));
    const lea=leaCourteau();
    assert(lea.includes('<b>193</b>')&&lea.includes('23 jours après elle'));
    for(const ref of ['APC1','GEN37M','LEA40','GEN36','LIV16','PPI00'])assert(lea.includes(e(S[ref].url)));
    const genin=actesGenin();
    for(const ref of ['GEN36','POU31','POU36','APC1','GEN37M','GEN37X','GEN37T','EG10'])assert(genin.includes(e(S[ref].url)));
    const feuillets=Array.from(flandre.matchAll(/>P (5389[789]|5390[01]) · (\\d+) noms/g));
    assert.equal(feuillets.map(m=>m[1]).join(','),'53897,53898,53899,53900,53901');
    assert.equal(feuillets.reduce((total,m)=>total+Number(m[2]),0),53);
    assert(flandre.includes('Kadlubitz')&&flandre.includes('Kattowitz'));
    assert(flandre.includes(S.ICR19.url)&&flandre.includes(S.ICR20.url));
    // One stretch of pipe is one hour: the stops follow each other from noon to 13 h 55 the next day.
    const rescue=rescuePage();
    assert.equal(rescueStops[0][0],0);
    assert.equal((rescue.match(/class="r-joint"/g)||[]).length,26);
    for(const id of [930003,960038])assert(rescue.includes('data-relative="'+id+'"')&&disputed.has(id)===(id===930003));
    for(const [page,image] of chronicles)assert(albumPage().includes('data-nav="'+page+'"')&&lite[image]);
    assert(!/undefined|votre |Nico,/.test(rescue),'Le sauvetage s’adresse à tous les lecteurs');
    rescueStops.forEach(([at,hours],i)=>assert(Math.abs(at+hours-(rescueStops[i+1]?.[0]??25+55/60))<.001,'étape '+i));
    for(const k of ['R7','R8','R10','R11','R14'])assert(rescue.includes(e(S[k].url)),k);
    // La voix suit la page phrase par phrase. Le fichier lucien-lu.txt garde le texte du jour de l’enregistrement.
    const lu=[rescue.slice(rescue.indexOf('<h1'),rescue.indexOf('<div class="h-tools">')),...rescueStops.map(stop=>stop[3]),rescue.slice(rescue.indexOf('<section class="r-day">'),rescue.indexOf('<section class="r-notes">'))]
      .map(part=>Array.from(part.matchAll(/<(h1|h2|p|small)( id="r-title")?>([^]*?)<.(h1|h2|p|small)>/g),m=>sentences(m[3].replace(/<[^>]+>/g,''))).flat());
    const changed=' La voix ne dit plus le même texte que la page. Rétablir la phrase, ou refaire la voix (voir README).';
    assert.equal(lu.map(part=>part.length).join(','),rescueVoice.said.map(part=>part.length).join(','),changed);
    const words=text=>text.replace(/&nbsp;/g,' ').split(/[^0-9a-zà-ÿœ]+/i).join(' ').trim();
    assert.equal(words(lu.flat().join(' ')),words(${JSON.stringify(readFileSync(new URL('lucien-lu.txt',import.meta.url),'utf8'))}),changed);
    assert(article.includes(e(S.R7.url))&&article.includes('data-section="195"'));
    const times=Array.from(rescue.matchAll(/datetime="1962-04-11T([0-9]{2}):([0-9]{2})"/g),m=>Number(m[1])*60+Number(m[2]));
    assert.equal(times.join(','),'825,835,855');
    assert.equal(times[2]-times[1],20);
    assert(rescue.includes('23 heures d’enfermement')&&rescue.includes('26 h 45'));
    assert(rescue.includes(S.R1.url)&&rescue.includes(S.R4.url)&&rescue.includes(S.MIN6.url));
    for(const [,book,i] of rescue.matchAll(/data-dossier="(\\w+)" data-section="(\\d+)"/g))
      assert(dossiers[book].sections[i],book+' · '+i);
    assert(dossiers.originesleydinger.sections[137][2].includes('MLD12'));
    assert(article.includes('id="heritage-august"')&&article.includes('data-section="196"')&&article.includes('data-section="197"'));
    assert(article.includes('id="heritage-freres"')&&article.includes('href="#heritage-freres"'));
    assert(dossiers.crouvoisier.sections[6][2].includes('HAG76'));
    assert([S.JCR14,S.JCR1,S.JCR8,S.JCR9,S.JCR17,S.JCR18,S.BCM16,S.BCM17,S.BCM19,S.BCM20,S.ICR27,S.ICR28].every(src=>article.includes(e(src.url))));
    assert(dossiers.juvelize.sections[38][2].includes('BCM20'));
    for(const k of ['EBL1','EBL2','EBL3','EBL4','EBL16','EBL17','VDC1','VDC2','VDC3','VDC27','POU96','POU97','POU98','POU100','JCX1','CJ1'])assert(article.includes(e(S[k].url)),k);
    assert.deepEqual(dossiers.crouvoisier.sections[8][2].filter(k=>k.startsWith('POU')),['POU31','POU36','POU96','POU97','POU98','POU99','POU100']);
    assert.equal((Date.UTC(1926,2,7)-Date.UTC(1926,2,3))/86400000,4);
    assert.equal(article.split('<em>dentelière</em>').length-1,3);
    assert(dossiers.crouvoisier.sections[81][2].includes('JCR18'));
    assert(dossiers.crouvoisier.sections[60][2].includes('ICR28'));
    const legion=tableauEugene();
    assert.equal((legion.match(/<i[ >]/g)||[]).length,38+1+19);
    assert.equal((legion.match(/class="rang-huit"/g)||[]).length,2);
    assert.equal((legion.match(/class="rang-vide"/g)||[]).length,1);
    assert(legion.includes('<td>8</td><th scope="row">Crouvoisier</th><td>21 ans</td>'));
    assert.equal((palmaresMeres().match(/<i>/g)||[]).length,9+6+5);
    assert.equal((septRecensements().match(/<i>/g)||[]).length,6*2+3);
    assert(!article.includes('il manque encore l’acte de mariage de Bar-le-Duc'));
    assert(dossiers.liliane.sections[11][2].includes('HAG96'));
    assert.deepEqual(passagesDirects.hubschlaurent,['hubsch',4]);
    assert.equal((Date.UTC(1923,4,29)-Date.UTC(1923,4,22))/86400000,7);
    assert.equal(new Date(Date.UTC(1930,4,25)).getUTCDay(),0);
    assert.equal(new Date(Date.UTC(1930,5,1)).getUTCDay(),0);
    const mardis=article.split('id="heritage-deuxmardis"')[1].split('</figure>')[0];
    assert.equal((mardis.match(/<img /g)||[]).length,3);
    for(const src of ['HPA1','HPA2','HPA3','HPA4','CF61','GRM13','GRM14','GRM30','GRM31'])assert(article.includes(e(S[src].url)),src);
    for(const src of ['HPA1','HPA2','HPA3','HPA4','HPA5'])assert(dossiers.hubsch.sections[4][2].includes(src));
    assert(dossiers.hubsch.sections[1][2].includes('HPA8'));
    assert(dossiers.crouvoisier.sections[114][2].includes('ESO22'));
    assert(dossiers.crouvoisier.sections[9][2].includes('GCE7'));
    assert(dossiers.hubsch.sections[1][2].includes('HAG73'));
    assert.equal(actesHaguenau().split('class="insee"').length-1,6);
    assert.equal(actesHaguenau().split('class="absent"').length-1,3);
    assert(actesHaguenau().includes('class="mairie"><b>70</b>21 janv.'));
    for(const [section,key] of [[40,'PLR2'],[41,'RHB2'],[42,'PLZ4']])assert(dossiers.sarrelouis.sections[section][2].includes(key));
    assert(chambreHuppert().includes(e(S.RUG4.url))&&chambreHuppert().includes(e(S.RUG5.url)));
    assert(dossiers.sarre.sections[215][2].includes('RUGV6'));
    assert(dossiers.originesbreyer.sections[157][2].includes('JTR43'));
    assert(dossiers.originesbreyer.sections[165][1].includes('quarante-six jours'));
    assert.equal((Date.UTC(1789,2,8)-Date.UTC(1789,0,21))/86400000,46);
    assert.equal(((12*12+6)/(4*12+6)).toFixed(1),'2.8');
    assert(contratFriedrichweiler().includes('5 croix pour 9 habitants'));
    assert.equal(new Set(marquesFriedrichweiler.map(([who])=>who)).size,9);
    assert.deepEqual(lignesWadgassen.map(([,letters])=>[...letters].reduce((n,c)=>n+valeursWadgassen[c],0)),[1708,1708,1668]);
    assert(article.includes(datesWadgassen())&&article.includes(e(S.MNG71.url)));
    assert(dossiers.sarre.sections[138][2].includes('SFT73'));
    const lenzen=metiersLenzen();
    assert(lenzen.includes(images.lenzen1800)&&lenzen.includes('47 habitants')&&lenzen.includes('>45</b>'));
    assert.equal(lenzen.split('<dt>').length-1,5);
    assert(article.includes('45 Schuster')&&article.includes('fonds Schleiden'));
    assert(dossiers.sarrelouis.sections[13][2].includes('LENB6'));
    assert(pieperKopernitz().includes(S.RHB7.url)&&dossiers.sarrelouis.sections[41][2].includes('RHB7'));
    assert(pieperPhotographies().includes('8/78')&&dossiers.sarrelouis.sections[8][2].includes('PLU28'));
    const caps=placesJoseph();
    assert.equal(caps.places.length,32);
    assert.equal(caps.known,28);
    assert.equal(caps.unique,26);
    for(const n of [454,455])assert.equal(caps.places.filter(id=>id===n).length,2);
    assert.equal(P[454].bp,'Bisping');
    assert.equal(P[455].death,'');
    assert(article.includes('id="heritage-bisping"')&&article.includes('href="#heritage-bisping"'));
    assert.equal(article.split('class="caps-gap"').length-1,4);
    for(const k of ['ICR24','ICR1','ICR25','ICR26'])assert(cartesJoseph().includes(S[k].url));
    assert(pontBliesbruck().includes(images.pontBliesbruck)&&pontBliesbruck().includes('CC BY-NC'));
    assert(dossiers.liliane.sections[3][2].includes('JFL8'));
    assert(poidsNoel().includes('550')&&jouetsSarrelouis.some(([id,nom])=>id===650&&nom==='H. Donnevert'));
    for(const {noms,veuves,source} of merceriesSarre){
      assert(S[source]&&noms.length===8&&noms[5]==='Pieper');
      assert.equal(new Set(noms).size,8);
      assert(veuves.every(n=>noms.includes(n)));
    }
    assert.deepEqual(merceriesSarre.map(a=>a.veuves.length),[2,3]);
    assert(merceriesPieper().includes('6 noms de famille en commun'));
    assert.equal(new Set(jouetsSarrelouis.map(r=>r[0])).size,5);
    assert.deepEqual([2,3].map(i=>jouetsSarrelouis.reduce((kg,row)=>kg+row[i],0)),[1700,1599]);
    assert.deepEqual(jouetsSarrelouis.find(row=>row[0]===657).slice(2),[750,706]);
    assert(article.includes('href="#heritage-noel"')&&article.includes('id="heritage-noel"'));
    assert(article.includes('44,2 %')&&article.includes(images.douaneSept)&&article.includes(images.douaneDebut));
    assert(pieperVoyages(62).includes(images.annonceNoel)&&pieperVoyages(64).includes(images.coupeBishop));
    assert(article.includes('href="#heritage-avre"')&&article.includes('id="heritage-avre"'));
    assert(article.includes(e(S.AVS2.url))&&article.includes('doubles cousins germains'));
    assert(article.includes(images.oetztal)&&paysageAvre('farst').includes(images.farst));
    assert.equal((nocesAvre().match(/avre-Fritz/g)||[]).length,2);
    assert.equal((nocesAvre().match(/avre-Bolay/g)||[]).length,2);
    assert(article.includes('href="#heritage-wussler"')&&article.includes('id="heritage-wussler"'));
    assert(article.includes('href="#heritage-catherine"')&&article.includes('id="heritage-catherine"'));
    assert.deepEqual(passagesDirects.quatremaisons,['originesleydinger',251]);
    assert.deepEqual(passagesDirects.etudesmalden,['originesleydinger',252]);
    assert.deepEqual(passagesDirects.marycasey,['originesleydinger',253]);
    assert(article.includes(images.etudesMasters)&&article.includes('3 des 4 sœurs'));
    const ecole=ecoleMalden();
    assert.equal(ecole.split('<th scope="row">').length-1,4);
    for(const [cle,nom,ligne,annee] of [['MSO1','Vint',60,10],['MSO2','Casey',59,9],['MSO3','Cure',42,8],['JMS4','Masters',79,9]]){
      const tr=ecole.split('<tr>').find(s=>s.includes(e(S[cle].url)));
      assert(tr.includes(nom+' · '+ligne)&&tr.includes(annee+'ᵉ année'),nom);
    }
    for(const cle of ['MSO4','MSO5','JBM1','JBM2','JBM3'])assert(article.includes(e(S[cle].url)),cle);
    assert(dossiers.sarre.sections[27][2].includes('LF11'));
    assert(dossiers.originesleydinger.sections[197][2].includes('YCK3'));
    assert(!ligneCatherine().includes('Catherine a terminé'));
    assert(article.includes(images.ligneCure)&&article.includes(images.parentsCure));
    assert.equal(ligneCatherine().split('<li ').length-1,30);
    assert.equal(ligneCatherine().split('class="retenue"').length-1,5);
    assert(ligneCatherine().includes('class="catherine">15</li>'));
    assert(medaillesWendel().includes('43 noms sur 66'));
    assert(pompiersSchwarzenholz().includes(e(S.SHZMAN.url)));
    for(const k of ['celina','mercy'])assert(article.includes('href="#heritage-'+k+'"')&&article.includes('id="heritage-'+k+'"'));
    const communs=dossiersCommuns1898();
    assert.equal(communs.total,23);
    assert.deepEqual(communs.lignes.map(l=>l.second),[1,9,7,13,16,18,3,2,4,5,22]);
    assert.deepEqual(communs.lignes.filter(l=>l.second===l.rang).map(l=>l.nom),['Camus']);
    assert(article.includes(images.celinaCamus)&&article.includes(images.charlesBarbier));
    const m1936=colonneMercy();
    assert.equal(m1936.split('<li ').length-1,54);
    assert.equal(m1936.split('class="mc-v').length-1,13);
    assert.equal(m1936.split('mc-marie')[0].split('<li ').length-1,46);
    assert(m1936.includes('cinq enfants à 32 femmes, six à 12 et sept à 10'));
    assert(article.includes('href="#heritage-maria"')&&article.includes('id="heritage-maria"'));
    assert.equal((article.match(/<time datetime="(1901-12-10|1921-08-21|1966-12-24)"/g)||[]).length,3);
    assert(article.includes('href="#heritage-roue"')&&article.includes('id="heritage-roue"'));
    for(const key of ['AVE11','AVE12','AVE13'])assert(article.includes(e(S[key].url)));
    assert.equal((roueRug().match(/class="balancoire"/g)||[]).length,6);
    assert.equal((volLimoges().match(/<i[ >]/g)||[]).length,169);
    assert.equal((volLimoges().match(/class="rentre"/g)||[]).length,16);
    assert(volLimoges().includes('9,5')&&article.includes(e(S.AVE8.url)));
    assert(tableLaroche().includes(e(S.AVS19.url))&&tableLaroche().includes(e(S.AVS20.url)));
    assert(article.includes('href="#heritage-tramway"')&&article.includes('id="heritage-tramway"'));
    for(const k of ['MLD43','MLD44','MLD45','MLD46'])assert(article.includes(e(S[k].url)));
    assert(article.includes(images.kenFoyer)&&article.includes(images.kenJoseph)&&article.includes(images.kenMta));
    assert.deepEqual(relevesKen.map(([y,min,max])=>[y,min,max]),[[2007,250,500],[2008,50,100]]);
    assert.equal((maisonRevere().match(/class="certain"/g)||[]).length,6);
    assert(maisonRevere().includes('Au moins 300 heures'));
    assert.equal(rueMohr.length,23);
    assert.equal(new Set(rueMohr.map(v=>v[1])).size,23);
    assert.equal(new Set(rueMohr.map(v=>v[0])).size,12);
    assert.equal((voisinsMohr().match(/class="mine"/g)||[]).length,14);
    for(const [,name,,k] of rueMohr)assert(dossiers.originesleydinger.sections[218][2].includes(k)&&voisinsMohr().includes(e(name)));
    for(const k of ['RHG138','RWM2','RWM3'])assert(dossiers.parentsrose.sections[60][2].includes(k));
    const maldenBook=dossiers.originesleydinger.sections;
    assert.deepEqual(classeHatley.map(r=>r[2]),[null,5,10,10]);
    assert.equal(moisHatley().split('class="lu"').length-1,25);
    assert(moisHatley().includes('3 réponses sur 4')&&moisHatley().includes(e(S.MLD72.url)));
    assert(article.includes('href="#heritage-janet"')&&article.includes('id="heritage-janet"'));
    for(const k of ['MLD56','MLD57','MLD58','MLD61','MLD62','MLD65','MLD69'])assert(article.includes(e(S[k].url)));
    assert.deepEqual(passagesDirects.semainehoffman,['originesleydinger',220]);
    for(const k of [images.janetFoyer,images.heuresHoffman,images.henryBoutique])assert(article.includes(k)&&semaineHoffman().includes(k));
    for(const k of ['MEL2','MEL3','MEL8','MEL9','MEL10','MEL16','MEL17','MEL20'])assert(article.includes(e(S[k].url)));
    assert(article.includes('h-vis-0')&&article.includes('h-vis-1')&&article.includes('Croix de guerre avec étoile de bronze'));
    for(const img of [images.adeleGaube,images.clerget1813,images.clerget1819])assert(article.includes(img));
    assert.deepEqual(passagesDirects.ecolesheldon,['hubsch',15]);
    assert(ecoleSheldon().includes(images.sheldon1850)&&article.includes(ecoleSheldon()));
    assert.deepEqual(passagesDirects.sheldon,['hubsch',13]);
    assert.deepEqual(passagesDirects.neumann,['hubsch',14]);
    assert(article.includes(images.neumann)&&article.includes('Sept lignes pour huit enfants connus'));
    for(const k of ['SHB1','SHB2','SHB3','SHB4','SHB5','SHB6','SHB7','SHB8','SHB11'])assert(article.includes(e(S[k].url)));
    assert.deepEqual(passagesDirects.dixmars,['parentsrose',431]);
    assert.deepEqual(passagesDirects.julesbeauraing,['beauraing',22]);
    assert.deepEqual(passagesDirects.deuxpaul,['beauraing',23]);
    for(const id of ['heritage-beauraing','heritage-serafine','heritage-neumann','heritage-adele','heritage-hector1918']){
      assert(article.includes('id="'+id+'"')&&article.includes('href="#'+id+'"'));
    }
    for(const k of ['VWS13','VWS14','VWS16','VWS17','VWS19','VWS21','VWS23','BJD1','BJD2','BJD3','BJD5'])assert(article.includes(e(S[k].url)));
    assert(article.includes('sept annonces pour cinq anniversaires')&&article.includes('On ignore encore si c’était bien lui'));
    assert(dossiers.beauraing.sections[22][1].includes('18 ans')&&dossiers.beauraing.sections[23][1].includes('Si l’acte'));
    assert.deepEqual(passagesDirects.deuxserafine,['parentsrose',429]);
    assert(dossiers.parentsrose.sections[429][1].includes('75 ans et demi'));
    assert(maldenBook[219][1].includes('Le nombre de matchs')&&maldenBook[220][1].includes('37 ans'));
    const pompiers=pompiersSchwarzenholz();
    assert.equal(pompiers.split('<li ').length-1,29);
    assert.equal(pompiers.split('title="Mineur"').length-1,24);
    assert(article.includes('id="heritage-hebams"')&&article.includes('id="heritage-jacob"')&&article.includes(pompiers));
    for(const k of ['SHZ1758','SHZ1828','SWG28327'])assert(article.includes(e(S[k].url)));
    assert(maldenBook[94][2].includes('SWG28327'));
    assert(dossiers.parentsrose.sections[424][2].includes('OWA3'));
    for(let i=201;i<=208;i++)assert(autourDeJacob('originesleydinger',i).includes(e(S[maldenBook[i][2][0]].url)));
    assert(maldenBook[136][2].includes('MLD18')&&maldenBook[136][1].includes('Ledinger'));
    assert(maldenBook[198][1].includes('Elisab.')&&maldenBook[198][1].includes('pourraient'));
    assert(maldenSupplement(197).includes(images.royalvictoria));
    assert(maldenBook[197][2].includes('MLD30')&&maldenBook[136][2].includes('MLD30'));
    assert(article.includes('id="heritage-gueblanche"')&&article.includes('Catherine Lidenger'));
    for(const src of ['cassiniRoi','cassiniBnf'])assert(article.includes(images[src])&&cartesGueblanche().includes(images[src]));
    assert(fricheChronique().includes('douze enfants'));
    for(const slug of ['gueblanche','enfantsfriche','christienne','fillesguepratte']){
      const [k,i]=passagesDirects[slug];
      assert.equal(k,'juvelize');
      assert(dossiers[k].sections[i][2].length>=5);
    }
    assert.equal(maldenSupplement(196).split('<i></i>').length,18);
    for(const n of [136,196,197,198,199,200])assert(familyDocument('originesleydinger',n).includes(e(S[({136:'MLD18',196:'MLD19',197:'MLD17',198:'MLD27',199:'MLD14',200:'MLD21'})[n]].url)));
    assert(dossiers.parentsrose.sections[412][2].includes('ABLH10'));
    assert(dossiers.muller.sections[10][2].includes('APCH1'));
    assert(article.includes(S.PPM18.url)&&article.includes(S.LMP20.url));
    for(const [,book,i] of article.matchAll(/data-dossier="(\\w+)" data-section="(\\d+)"/g))
      assert(dossiers[book].sections[i],book+' · '+i);
    assert.match(dossiers.liliane.sections[passagesDirects.convoi[1]][0],/train n° 55/);
  }`,
  // La recherche : chaque page citée a son image et un bouton qui l’ouvre, et les réponses attendues arrivent en tête.
  `{
    const actions=${JSON.stringify(read('events.js'))},first=q=>thingsWith(termsOf(q))[0]?.[1]();
    for(const [pic,title,,,go] of doors()){
      assert(lite[pic]||images[pic]||glyphs[pic]||strokes[pic],'Recherche : image inconnue pour '+title);
      const act=/^data-act="([a-z-]+)"$/.exec(go);
      assert(act?actions.includes("case '"+act[1]+"':"):/^(href="http|data-(nav|album|archive)="[0-9]"$)/.test(go),'Recherche : bouton sans effet pour '+title);
    }
    assert(first('film').includes('data-act="film"')&&first('affiche').includes('data-act="poster"')&&first('sauvetage').includes('data-nav="7"'));
    assert(first('Merlebach').includes('data-place="Merlebach"'),'Recherche : Merlebach ne mène plus à la carte');
    const sisters=passagesWith(termsOf('sœurs'));
    assert(sisters.length>100&&sisters.length===passagesWith(termsOf('soeur')).length,'Recherche : « soeur » et « sœur » doivent donner les mêmes passages');
    assert(sisters.every(([,row])=>!/undefined|NaN/.test(row())));
    assert(chapters().filter(c=>c.page===6).length>6&&chapters().every(c=>c.name&&c.text&&!/[<>]|undefined/.test(c.name+c.text)),'Recherche : relire les chapitres des deux pages de récit');
    assert.match(passagesWith(termsOf('sœur Rosa'))[0][1](),/data-tale="6"/);
    assert.match(quote('Il part. Le moulin tourne encore.',['moulin']),/^<span class="cite">Le <mark>moulin<.mark> tourne encore[.]<.span>$/);
  }`,
  '({data,images,dossiers,gallery,jobs,requests,albumOrder,passagesDirects,evacuation,evacPeriod,evacPage,evacMatches,personBySosa,sosaNumbers,sosaFor,sideOf})'
].join('\n'),{assert,innerWidth:1000,siteUrl:'https://racines.pieper.fr/',document:{querySelector:()=>({}),querySelectorAll:()=>[]}});
const {people,sources,letters}=data;
// Distinguish the record, a later identification and the repository guide.
for(const [alias,keys] of Object.entries({
  deuxmaisons:['BMP8','WRF1','RFB1','RFB11','RFB12','YFF1','BR26','BR3','PPM6'],
  colsonbour:['RFB2','RFB3','RFB4','RFB5','RFB6'],sagesfemmes:['RFB7','RFB8','LMP1','LMP2'],
  evaneuhausen:['FK146','FK147','FK145','FK122','FK121','FK123','FK124'],
  serafinelehmann:['VWL8','VWS2','VWS3'],asfreyming:['MFR35','ASF1','ASF2','ASF3','LMP8'],
  deuxfamilles1930:['HWM5','HWB1','HWB2'],
  pecheurdanube:['FK146','FK125','FK126','FK131','FK136','FK144'],
  freresbavarois:['FK28','FK29','FK121','FK139'],
  soldatteterchen:['TE43','TE44','TE45'],
  gardemoscou:['GRM5','GRM6','GRM7','CJ1','CF61'],
  garderepublicain:['GRM12','GRM13','GRM14','CPR9','CPR10','CF2','GRM2','GRM3','GRM4', 'GRM30', 'GRM31'],
  flandre1918:['CJ1','ICR1','ICR14','ICR2','ICR3','ICR15','ICR16','ICR17','ICR18','ICR19','ICR20','JFL1','JFL2','JFL3','JFL4','JFL5','JFL6','JFL7'],julesthionville:['GLZ1','GLZ2','GLZ3','APC19'],
  zoufftgen:['GLZ1','GLZ4','KTC11','APC19'],evade1928:['GLZ1','EVD1','EVD2','EVD3','EVD4','EVD5','JCR5'],
  pictor:['MZ14','MZ16','MZ1'],annamariamenzinger:['MZ14','MZ15','MZ16','MZ18'],
  testamentvalentin:['MZ16','MZ2','MZ19'],jardinvalentin:['MZ19','MZ20','MZ21'],
  nocesmelling:['MZ26','MZ24','MZ25'],baptemesmelling:['MZ27','MZ28','MZ29','MZ31','MZ32','MZ33'],
  lettremelling:['MZ39','MZ40','MZ34','MZ7','MZ25','MZ35','MZ42','MZ43','MZ45'],
  soeurrosa:['MZ36','MZ35','MZ34','MZ37','MZ38','MZ25','MZ11'],ferblanc:['MZ41','MZ44','PPM1'],
  mariemelling:['MZ30','MZ31'],maisonmarguerite:['WRF1','MD3','PPM17'],radiola:['WRF2','WRF3','D'],
  trevisse:['VSO9','VSO22','VSO23'],metzinger:['MZ17','MZ6'],
  decrets:['JBV2','JBV3','JBV4','JBV7'],pompesmorgenster:['MGS10','MGS22','MGS23','MGS24','MGS30'],
  morgenster:['MGS0','MGS25','MGS26','MGS27','MGS29','MGS32'],binaud:['PFD22','PFD26','PFD47','PFD67','PFD12'],
  foyerheerlen:['MGS0','MGS20','MGS21','JBV8','ELC7'],
  deuxnocesanne:['WYP13','WYP14','WYP5'],troisnocesschalbach:['WYP5','WYP6','WYP7'],
  jeanpierre1685:['WYP2','WYP4'],marraineweyer:['WYP8','WYP9','WYP10'],deuxoswalt:['WYP15','WYP14'],
  bansjoeuf:['JTR15','JTR16'],emilejoeuf:['JTR17','JTR18','JTR19'],charlesdonnelay:['DNE1','DNE7','DNE2'],
  pauloucharles:['DNE4','DNE5','CIN1977','CIN1982','CIN2022','DNE6'],
  mariemercy:['MRC1','MRC2'],margueritemercy:['CIN1984'],josephduss:['DIE41','CJ1','JCX1','JCX2','JCX3'],deuxseptiemes:['GRM23','GRM24'],
  jeannefriche:['JRF13'],deuxfoyersjeanne:['JRF14','JRF15'],embermenil:['MNC13'],augustinejustine:['MNC16'],
  enfantsbarbier:['MNC19','MNC20'],troisprenomsbarbier:['VS80'],deuxdecrets:['BCN3','BCN4'],moncourt1871:['BCN1','BCN2'],vandeleville:['BCN14'],troismariecamus:['BCN18'],
  clercemile:['EBL1','EBL2','EBL3','EBL4','EBL5','EBL16','EBL17'],dentellierescamus:['VDC1','VDC2','VDC3','VDC6','VDC27'],
  pensionnairesfoug:['EBL5','EBL6','EBL7','VDC15','BCM12','BCM11','EBL1','DUB1','DUB2','DUB4','DUB5','DUB7','DUB8','DUB9','DUB10','DUB11'],
  pereswussler:['MWU1','MWU2'],deuxannamaria:['MWU3'],dixseptans:['HSF10','WHK68'],onclejakob:['MWU1','BLB37'],
  ecolehatley:['MLD72','MLD73','MLD74','MLD78'],soeursparker:['MLD49','MLD76','MLD72','MLD77','MLD79','MLD80','MLD81'],
  janetbasket:['MLD56','MLD57','MLD58','MLD20'],semainehoffman:['MLD65','MLD66','MLD67','MLD69','MLD20'],deuxjoe:['MLD59','MLD60','MLD61','MLD62','MLD63','MLD64'],
  dixmars:['VWS12','VWS13','VWS14','VWS15','VWS16','VWS17','VWS18','VWS19','VWS20','VWS21','VWS22','VWS23','VWL8','VWS3'],
  julesbeauraing:['BJD1','BJD2','BJD3','BJD4','BJD5','BE2','BEX1'],deuxpaul:['BWX1','BWX4','BWX5','BEN21','BEN22'],
  deuxserafine:['VWS2','VWS3','VWS4','VWS5','VWS6','VWS7','VWL8','VWS8','VWS9','VWS10','VWS11'],
  magdalenaruf:['RWM4','RWM5','RWM6'],deuxleidinger:['BEX13','BEX4','GA2','BE1'],
  registredefesche:['BEX13','BEX14','BEX15','BEX16','BEX17','BEX18','BEX19','BEX20','BEX21','BEX22','BEX23'],
  tramwayken:['MLD43','MLD44','MLD45','MLD46','MLD55', 'MTU3', 'MLD112'],deuxateliers:['MLD19','MLD20','MLD43','MLD47', 'MTU1', 'MTU2', 'MTU4', 'MLD112'],ruedejakob:['RUG26','MO1','RUE286','RUE287'],
  ateliercravates:['MLD1', 'MLD89', 'MLD90', 'MLD91', 'MLD18', 'MV32'],
  pensionboston:['MLD111', 'MLD112', 'MLD113', 'MLD18', 'MLD14'],
  tempete:['NYB7', 'NYB8', 'MLD25', 'MLD26', 'MLD27', 'NYB6', 'NYB9', 'NYB10', 'NYB2', 'NYB11', 'NYB12', 'MLD28'],
  augustboston:['NYB1', 'NYB2', 'NYB3', 'NYB4', 'NYB5', 'MLD25', 'MLD26', 'MLD27', 'MLD14', 'MLD16', 'BFL5', 'NYB8', 'NYB9'],
  enfantsfalck:['MLD15', 'BFL1', 'BFL2', 'BFL3', 'BFL4', 'BFL5', 'BFL6', 'BFL7', 'BFL8', 'BFL9', 'BFL10', 'BFL11', 'BFL12', 'MLD14', 'MV29', 'MV32', 'NYB2', 'BFL13', 'BFL14', 'MLD27', 'TGS2', 'TGS3'],
  carlmuller:['VWL8', 'VWL9', 'KLS14', 'KLS15', 'KLS1', 'KLS2', 'SWN16', 'KLS5', 'KLS4', 'KLS6', 'KLS7'],
  carolinasuhm:['KLS17', 'KLS9', 'SWN16', 'KLS1', 'KLS3', 'KLS8', 'WHK52', 'KLS16', 'KLS10', 'KLS11', 'KLS12', 'KLS13'],
  benedictsuhm:['KLS10', 'KLS11', 'SHT1', 'RHG119', 'SHT2', 'HGA2', 'KLS8', 'KLS14', 'KLS15'],
  magdalenaschonle:['SHT1', 'SHT3', 'BGE23', 'SHT4', 'SHT5', 'KLS10', 'KLS11', 'SHT6', 'SHT7'],
  deuxclaire:['RHO1', 'RHO2', 'RHO3', 'RHO6', 'RHO8', 'RHO9', 'RHO10', 'DNE6', 'CIN1982', 'CIN2022', 'CIN1977', 'DNE4', 'DNE5'],
  train34:['RHO13', 'RHO14', 'RHO15', 'RHO16', 'RHO17', 'RHO18', 'CRE02', 'RHO2', 'RHO3', 'RHO4', 'CIN1982', 'CIN2022'],
  deuxcentenaires:['RHO4', 'RHO5', 'RHO6', 'RHO7', 'RHO9', 'RHO10', 'RHO19', 'EG8', 'CIN2022', 'DNE6', 'FTD2', 'GHC41', 'GHC41_43', 'GHC44', 'GHC44_37', 'CJC1', 'CF4', 'CIN1974', 'CIN1977', 'CIN1999', 'PPI00', 'PPI90'],
  lihons:['LIH1', 'LIH2', 'LIH3', 'LIH4', 'LIH5', 'LIH11', 'LIH12', 'LIH13', 'LIH14', 'LIH15', 'GHC40_39', 'GHC41_41', 'CIN1974', 'GLZ1', 'STD1', 'LIH16'],
  paulcrovisier:['LIH9', 'LIH10', 'LIH6', 'LIH7', 'LIH8', 'ICR1', 'ICR2', 'ICR3', 'CIN1977', 'CIV29P', 'GHC44_37'],
  encrechalons:['CHAL4', 'CHAL5', 'CHAL1', 'CHAL2'],
  signatureschalons:['CHAL2', 'CHAL3', 'CHAL1', 'CHAL4', 'CHAL5', 'GOU1', 'GOU22', 'GOU23', 'GOB1', 'GOU33'],
  luziankieffer:['ROS73', 'ROS75', 'ROS64', 'ROS65', 'ROS66', 'ROS74', 'ROS67', 'ROS6', 'ROS2', 'ROS63', 'RMK1', 'RMK2'],
  deuxservices:['BVA1', 'MLD93', 'MLD92', 'MLD98', 'MLD99', 'MLD101', 'MLD18'],
  victoiresalme:['PMTV26', 'PMTV25', 'PMTV24', 'PMTV22', 'PMTV23', 'PMT34', 'PMTV1', 'PMTV27'],
  vingtetunseptembre:['PMTV27', 'PMTV28', 'PMTV22', 'PMTV23', 'PMTV25', 'PMTV26', 'PMTV1', 'PMTV3', 'HLG3'],
  roseaubray:['PMTV32', 'PMTV33', 'PMTV34', 'PMTV31', 'PMTV18', 'PMTV19', 'PMTV36', 'PMT3'],
  quatretenon:['PMTV31', 'PMT3', 'PMT4', 'PMT1', 'PMT2', 'PMTV35', 'PMT9', 'PMT34', 'PMTV18', 'PMTV25'],
  nathalievacon:['PMTV29', 'PMTV30', 'PFD11', 'PMTV13', 'PMTV14'],
  ruegobelins:['PMTV37', 'PMTV42', 'PMTV41', 'PMTV38', 'PMTV39', 'PMTV40', 'PMTV32', 'PMTV36', 'JGA1'],
  merkercongres:['MFX6', 'MYU6', 'MYU7', 'MFX1', 'MFX2', 'MFX3', 'MFX4', 'MFX5', 'MFX7', 'MFX8', 'AVS22', 'AVS31', 'AVS32', 'MYT7', 'MYT8', 'MYT9', 'MYU5'],
  ailesfrancfort:['MFF1', 'MFF2', 'MFF3', 'MFF4', 'MFF5', 'MFF6', 'MFF7', 'MFF8', 'MFF9', 'MYT2', 'MYT3', 'MYT5', 'MYA1', 'MYA4', 'MYA5', 'AVS31', 'AVS32'],
  dossard607:['MFF10', 'MFF11', 'MFF12', 'MFF1', 'MFF4', 'MYA4', 'MYA5', 'MFF13', 'MFF14', 'MFF15', 'MFF16', 'MFF17', 'MFF18'],
  horlogercorbeil:['CBL9', 'CBL10', 'CBL11', 'AVP11', 'AVE7', 'AVF16', 'AVE8', 'AVP9'],
  couturierebolay:['CBL22', 'CBL21', 'CBL1', 'CBL3', 'CBL4', 'CBL7', 'CBL13', 'CBL14', 'CBL15', 'CBL17', 'CBL18', 'CBL19', 'CBL20', 'CBL23', 'CBL24', 'AVF24', 'AVF25'],
  gardebarriere:['TEIL2', 'CHMZ1', 'TEIL1', 'GAT1', 'GAT2', 'AVM4', 'AVM1', 'TEIL4', 'GAT9'],
  septsemaines:['TEIL4', 'TEIL5', 'TEIL1', 'TEIL2', 'TEIL3', 'TEIL6'],
  louisadinan:['GAT2', 'GAT3', 'CHMZ9', 'CHMZ6', 'AVM4', 'AVT1', 'AVT2', 'GAT10', 'GAT11', 'GAT4', 'GAT17', 'GAT20', 'GAT21', 'TEIL2', 'CHMZ1', 'GAT1', 'TFD13', 'TFD14'],
  frankjacob:['TGS2', 'TGS1', 'TGS6', 'TGS3', 'TGS4', 'TGS5', 'BFL14', 'MLD14', 'MLD15', 'MLD17', 'MLD18', 'MLD31', 'MLD27'],
  mineslens:['LEN1', 'LEN2', 'LEN3', 'LMP5', 'LEN4', 'HBL1', 'HBL2'],
  freressuhm:['SHT9', 'SHT8', 'SHT10', 'KLS10', 'KLS11', 'SHT1', 'SHT2', 'KLS8'],
  signaturesrombas:['RMK1', 'RMK2', 'ROS65', 'ROS63', 'ROS64', 'ROS6', 'RMI9', 'RMI10', 'RMI11', 'RMI6', 'SAL39', 'ROS62'],
  motsrayes:['RMK3', 'RMK1', 'RMK2', 'RMK4', 'RMI1', 'RMI2', 'RMI3', 'RMI4', 'RMI12', 'RMI13', 'SAL32', 'PLG4', 'SAL28'],
  dixmichel:['RMI5', 'RMI6', 'RMI7', 'RMI8', 'SAL28', 'PLG4', 'PLG5'],
  nanettemichel:['RAX1', 'PLM3', 'PLM4', 'PLM5', 'PLG1', 'PLG2', 'SAL28', 'P1', 'PLG4', 'RAX2', 'PLS1', 'PLS2'],
  chezartisson:['RAX1', 'RAX3', 'RAX4', 'RAX5', 'RAX6', 'RMI6', 'SAL40', 'ROS30', 'ROS31', 'ICR4', 'ICR5', 'VLW18'],
  annapolis:['ANN2', 'ANN3', 'ANN1', 'SHB20', 'SHB18', 'SHB19', 'ANN8', 'ANN4', 'ANN5', 'ANN9', 'ANN10', 'ANN11', 'ANN12', 'ANN13', 'ANN14', 'ANN15', 'ANN6', 'ANN7'],
  domestiques:['ANN16', 'ANN17', 'ANN8', 'SHB12', 'SHB13', 'SHB2'],
  eugene1949:['EJO4', 'EJO3', 'EJO2', 'EJO1', 'JCR17', 'JCR18', 'CJ9', 'DEF2', 'FFI52M'],
  kissel:['KJD4', 'KJD5', 'KJD6', 'KJD1', 'KJD2', 'KJD3', 'KJD7', 'KJD8', 'KJD9', 'KJD10', 'KJD11', 'KJD12', 'CIV29G', 'CIV29P', 'GHC42_36'],
  deuxfevrier:['BREI1994', 'CIN1999', 'KJD13', 'KJD14', 'KJD15', 'KJD16', 'KJD17', 'KJD18', 'KJD19', 'KJD20', 'KJD21', 'KJD8', 'KJD9', 'PPI00', 'LEA40'],
  euphrosina:['SFA5', 'WSGQ18', 'SFA4', 'SHT8', 'SFA1', 'SFA2', 'SFA3', 'SFA6', 'SFA7', 'SFA8'],
  quinzefrancs:['TLP2', 'TLP1', 'TLP3', 'TLP4', 'TLP5', 'PLU9', 'TLP6'],
  garnier1920:['JGA1', 'JGA3', 'PMTV42', 'PMTV31', 'JGA2', 'PMTV40', 'JGA4', 'JVR1', 'JVR3', 'JVR6', 'JVR7', 'JGM7', 'JGM5', 'JGM6'],
  jeannegaveriaux:['JGA2', 'JGA3', 'JGA1', 'JGA5', 'JGA6', 'VS80', 'JGA8', 'JVR1'],
  garnier1850:['HLG3', 'HLG4', 'HLG5', 'PMTV27', 'PMTV25', 'PMTV17', 'PMTV18', 'PMTV16', 'PMT34', 'PMTV3'],
  lecoquetier:['HLG1', 'HLG2', 'HLG6', 'HLG9', 'HLG12', 'PMTV25', 'PMTV26', 'HLG17', 'HLG18', 'HLG19', 'HLG20', 'HLG21', 'HLG22'],
  felicitegarnier:['HLG9', 'HLG10', 'HLG7', 'HLG8', 'PMTV24', 'HLG2', 'HLG1', 'HLG3', 'HLG13', 'HLG14', 'HLG15', 'HLG16', 'HLG20', 'HLG21', 'HLG22'],
  roder1814:['KGE1', 'KGE2', 'KGE5'],
  ecoledesmines:['KGE7', 'KGE8', 'KGE9', 'KGE1', 'KGE3', 'KGE13'],
  deuxmardis:['KGE1', 'KGE2', 'KGE10', 'KGE11', 'KGE12', 'KGE5', 'VRG12'],
  deuxmagdalena:['KGE1', 'KGE3', 'KGE6', 'KGE5'],
  deuxfrancoisnieser:['WGN1', 'WGN2', 'WGN3', 'WGN4', 'WGN21', 'WGN22', 'WGN24', 'WGN25'],
  annegorges:['WGN9', 'WGN10', 'WGN11', 'WGN12', 'WGN13', 'WGN14', 'WGN15', 'WGN16', 'WGN17', 'WGN29', 'WGN30', 'WGN31', 'WGN32'],
  deuxfoisjumeaux:['WGN16', 'WGN17', 'WGN33', 'WGN14', 'WGN18', 'WGN19', 'WGN20', 'BREI1994', 'WGN35', 'WGN36'],
  anneleidinger:['ANNL1', 'BEX13', 'LF6', 'GA2', 'ANNL2', 'ANNL3', 'ANNL4'],
  schmittegel:['ANNL6', 'ANNL1', 'ANNL5', 'ANNL7', 'ANNL12', 'ANNL9', 'ANNL10', 'ANNL11'],
  troisnoces:['LY27', 'ANNL1', 'BEX13', 'SC9', 'SC1', 'SC2', 'LF1', 'LY29', 'BEX4', 'GA2'],
  marrainefaist:['SFA9', 'SFA10', 'SFA5', 'SHT8', 'SFA11', 'SFA12', 'SFA4'],
  vingtjours:['SFA11', 'RHG119', 'SHT1', 'SHT2', 'SHT8', 'KLS10', 'KLS11'],
  annavint:['VNT1', 'VNT2', 'VNT3', 'MLD17', 'MLD18', 'MLD20', 'MLD21', 'MLD1', 'MLD90', 'MLD91'],
  medaillevint:['VNT9', 'VNT1', 'VNT3', 'MLD21', 'VNT10', 'VNT11', 'VNT12'],
  wakefield:['VNT6', 'VNT5', 'VNT4', 'VNT1', 'MLD33', 'MLD21', 'VNT10', 'VNT7', 'VNT8', 'VNT9'],
  deuxstanstead:['MLD11', 'BQE1', 'BQE2', 'BQE3', 'MLD36'],
  tournerlapage:['FNY1', 'FNY2', 'FNY3', 'SHB2', 'SHB7', 'SHB17', 'ANN16', 'ANN17'],
  perefontaine:['FNY6', 'FNY7', 'FNY1', 'FNY2', 'SHB2', 'SHB7', 'SHB16', 'SHB17', 'ANN16'],
  tonneliersheldon:['FNY4', 'FNY5', 'FNY1', 'FNY3', 'ANN16', 'ANN17', 'SHB17'],
  sixkissel:['KMC22', 'KMC1', 'KMC2', 'KMC3', 'KJD1', 'KMC4', 'KMC5', 'KMC6', 'KMC7', 'KJD4', 'LXR2', 'LXR24', 'LXR25', 'LXR26'],
  deuxcolard:['KMC8', 'KMC9', 'KMC10', 'KMC11', 'KMC12', 'KMC14', 'KMC15', 'KMC16', 'KMC20', 'KMC21'],
  moncourt1906:['KMC17', 'KMC18', 'KMC19', 'KMC12', 'KMC13', 'PFD10', 'ROS57'],
  orageforbach:['E', 'LAP1', 'LAP2', 'LAP3', 'PRHF3', 'MZ11'],
  noceslapp:['E', 'LAP6', 'LAP4', 'LAP5', 'BTF20', 'MD15', 'MD14'],
  baptemejoseph:['HLG23', 'HLG13', 'HLG20', 'HLG21', 'HLG22'],
  quatretemoins:['JVR1', 'JVR2', 'JVR6', 'JGA3', 'JGA4', 'JVR9', 'JVR18', 'JVR20', 'JVR39', 'JVR40', 'JVR41', 'JVR42'],
  deuxoscar:['JVR4', 'JVR5', 'JGA2', 'JVR1'],
  julienjouve:['JVR3', 'JVR1', 'JVR6', 'JGA1', 'JVR7', 'JGA3', 'JGA4', 'JVR8'],
  deuxdimanches:['HLG24', 'HLG25', 'HLG13', 'HLG20', 'HLG21', 'HLG26', 'HLG31', 'HLG33'],
  marquesbircker:['BIR62', 'BIR73'],
  dispensebircker:['BIR73', 'BIR74', 'BIR78', 'BIR79'],
  jeanmathias:['BIR66', 'BIR77', 'BIR62', 'BIR73', 'TYS76', 'TYS77', 'BIR80', 'BIR81'],
  septdeces:['ANNL1', 'BEX13', 'GA2'],
  quatrejanviers:['ANNL1', 'ANNL8'],
  marrainebraig:['SFA13', 'SFA14', 'SHT9', 'KLS10', 'KLS11'],
  cipriansuhm:['SFA15', 'AMW61', 'SFA16', 'BLB30', 'SFA13'],
  vingtdeuxretours:['PXR41', 'PXR42', 'PXR40', 'PXR34', 'PXR35', 'PXR37'],
  josephinemasters:['MLD17', 'MLD18', 'MLD20', 'JMS1', 'JMS2'],
  affuteurmalden:['MLD32', 'JMS3', 'MLD33'],
  cartescorreze:['MCT2', 'MCT1', 'MCT4', 'MCT5'],
  deuxemile:['MCT3', 'MCT4', 'MCT1', 'MCT5', 'MCT6', 'MCT7', 'KJD4', 'KMC5', 'KMC12', 'KMC19', 'ROS57', 'MXJ1', 'MXJ2'],
  cinquantecinqmois:['MCT1', 'MCT8', 'MCT2'],
  bonnac:['RHO14', 'MCT2', 'MCT1', 'MCT7', 'RHO13'],
  jardiniers:['TSC1', 'TSC2', 'TSC3', 'TSC4', 'FTD9', 'GTD10', 'GTD13', 'VPT7'],
  patrontoul:['TSC5', 'TSC6', 'TSC7', 'TSC8', 'TSC9', 'TSC10', 'TSC11', 'TSC12', 'TSC13', 'TSC14', 'TSC15', 'PTD4', 'PTD5', 'VPT8'],
  blanchepassy:['PTD9', 'TSC16', 'TSC17', 'PTD10', 'TSC13', 'TSC18', 'TSC19', 'EG4'],
  troisdossiers:['TSC21', 'TSC22', 'TSC23', 'TSC24', 'GTD17', 'FTD14', 'TSC12', 'TSC18', 'PTD9'],
  luciensansdate:['TSC21', 'TSC25', 'APC8', 'DEF2', 'FFI52M'],
  deuxavantjulius:['LIH1', 'LIH11', 'LIH15', 'LIH16'],
  onziemes:['LIH17', 'LIH14', 'LIH12', 'LIH13'],
  deuxbarbara:['FNY1', 'FNY2', 'FNY8', 'FNY6', 'FNY9'],
  gabrielletemoin:['JVR9', 'JVR8', 'JVR3', 'JVR1', 'JVR6', 'JVR10', 'JVR11'],
  ruepanoyaux:['JVR15', 'JVR9', 'JVR1', 'JVR18', 'JVR19', 'JVR20', 'JVR21', 'JVR14', 'JVR10'],
  deuxtranscriptions:['JVR16', 'JVR17', 'JVR18', 'JVR8', 'JVR9'],
  plaquefumin:['JVR13', 'JVR28', 'JVR26', 'JVR27', 'JVR17', 'JVR9', 'JVR8', 'JGA4'],
  jeanneadoptee:['JVR15', 'JVR17', 'JVR19', 'JVR20', 'JVR21', 'JVR25', 'JVR29', 'JVR30'],
  remouleursduris:['JVR12', 'JVR9', 'JVR3', 'JVR8', 'JVR13', 'JVR34', 'JVR35'],
  decadidemange:['HLG28', 'HLG29', 'HLG27', 'HLG23', 'HLG20', 'HLG30'],
  troismarieanne:['HLG30', 'HLG28', 'HLG29', 'HLG31', 'HLG26', 'HLG35'],
  vingthuitgerminal:['HLG31', 'HLG32', 'HLG26', 'HLG33', 'HLG24'],
  filsdeweyer:['WYP20', 'WYP17', 'WYP18', 'WYP19', 'EP1478', 'WYP33', 'WYP34', 'WYP14', 'VEC25', 'VEC26'],
  deuxmarraines:['WYP21', 'WYP17', 'WYP22', 'WYP13', 'WYP14', 'WYP16'],
  deuxnocesfrederic:['WYP24', 'WYP23', 'WYP31', 'WYP14', 'WYP32'],
  avrilschirman:['WYP27', 'WYP14', 'WYP16', 'WYP25', 'WYP26', 'WYP24'],
  croixmarieeve:['WYP28', 'WYP29', 'WYP30', 'WYP35', 'WYP24', 'WYP25'],
  placepere:['BIR66', 'BIR80', 'BIR82', 'BIR83', 'TYS60'],
  nicolassheldon:['SHB27', 'SHB1', 'SHB2', 'SHB8', 'SHB9', 'SHB12', 'ANN16'],
  cousinesoberdorf:['SVL1', 'KLS8', 'VWL35', 'KLS15', 'VWL3', 'VWL4', 'VOG8', 'VOG0', 'VWL9', 'VWL8'],
  annasuhm:['VWL33', 'VWL32', 'SVL1', 'WSGQ20', 'SVL2', 'RHG119', 'VWL37'],
  freresoberdorf:['SHT9', 'KLS10', 'KLS11', 'SVL1', 'KLS8', 'VWL20', 'VWL35', 'KLS1', 'KLS14', 'KLS15', 'VWL8'],
  boulangeriemalden:['JMS5', 'JMS6', 'MLD1', 'MLD90', 'MLD32', 'MLD17', 'MLD18', 'JMS1'],
  salemstreet:['MLD32', 'JMS5', 'MLD34', 'MLD33', 'MLD17', 'MLD18', 'JMS1'],
  michiganjosephine:['JMS4', 'MLD112', 'MLD14', 'MLD15', 'MLD1', 'MLD18', 'JMS5', 'JMS1', 'JMS2'],
  lignevingtsix:['LXR1', 'LXR2', 'LXR3', 'LXR4', 'LXR5', 'LXR6', 'LXR7', 'LXR8', 'KMC3', 'KJD1', 'KMC4', 'KMC5', 'KJD4', 'CIV29P', 'LXR25'],
  bergerxures:['LXR9', 'LXR10', 'LXR11', 'LXR12', 'LXR13', 'LXR14', 'LXR15', 'LXR16', 'LXR17', 'LXR18', 'LXR19', 'LXR20', 'LXR21', 'LXR22', 'LXR23', 'LXR4', 'LXR7', 'LXR8'],
  jardinhospice:['LVC3', 'LVC2', 'LVC1', 'VPT9', 'VPT10', 'LVC4', 'LVC5', 'LVC6', 'LVC7', 'LVC8', 'LVC13', 'TSC1', 'FTD12'],
  vigneronrosieres:['LVC9', 'LVC10', 'LVC11', 'LVC12', 'LVC4', 'LVC5', 'LVC6', 'LVC7', 'LVC8', 'PTD12', 'FTD12', 'VS80', 'RSP9'],
  manoeuvrepanoyaux:['JVR33', 'JVR32', 'JVR31', 'JVR1', 'JVR3', 'JVR18', 'JVR19', 'JVR9', 'JGA1'],
  onzebadonvilliers:['HLG34', 'HLG23', 'HLG35', 'HLG30', 'HLG28', 'HLG29', 'HLG31'],
  marrainepifer:['WYP37', 'WYP27', 'WYP46', 'WYP14', 'WYP16', 'WYP24'],
  troismarques:['WYP40', 'WYP41', 'WYP42', 'WYP24'],
  mariebarbe:['WYP44', 'WYP43', 'WYP38', 'WYP39', 'WYP45', 'WYP24'],
  martinschalbach:['WYP36', 'WYP21', 'WYP22', 'WYP23', 'WYP24', 'WYP14'],
  franciswilliam:['FWB1', 'FWB2', 'MLD92', 'MLD1', 'MLD15', 'MLD14', 'MLD18', 'BVA1', 'TGS3'],
  francesanderson:['FWB3', 'FWB4', 'FWB6', 'FWB5', 'FWB2', 'MLD1', 'MLD111', 'MLD112', 'MLD18'],
  agescure:['CTN1', 'CTN2', 'MLD15', 'MLD1', 'MLD41', 'MLD32', 'MLD17', 'MLD71', 'MSO3'],
  helenasuhm:['SVL3', 'SVL4', 'SHT9', 'SVL5', 'SVL1', 'VWL33', 'VWL20', 'VWL35', 'SVL7', 'SVL8', 'SVL9', 'WAI19'],
  neufelise:['LHP3', 'LHP4', 'JCR8', 'LHP1', 'DIE33', 'CF7', 'CRE46', 'DEF1', 'LHP5', 'LF11', 'L3', 'L4', 'L5'],
  deuxpagesessey:['ESO1', 'ESO2', 'ESO3', 'ESO4', 'ESO5', 'ESO6', 'ESO7', 'GTD11', 'ESO8', 'ESO9', 'ESO10', 'ESO11', 'ESO12', 'ESO13', 'ESO14', 'ESO15', 'ESO16', 'ESO17', 'ESO18', 'ESO19', 'ESO20', 'ESO21', 'ESO22'],
  pensionnairerosieres:['RSV5', 'RSV4', 'RSV1', 'RSV2', 'RSV6', 'RSV7', 'RSV8', 'RSV9', 'RSV10', 'RSV11', 'RSV18', 'RSV19', 'LVC9', 'GTD10'],
  mariaber:['RSV13', 'RSV14', 'RSV15', 'RSV16', 'RSV17', 'RSV12', 'RSV1', 'RSV2', 'RSV3', 'RSV4', 'RSV5', 'RSV9', 'RSV10'],
  troiscronvoisier:['RSP1', 'RSP2', 'RSP3', 'RSP4', 'RSP5', 'EG10', 'PFD12', 'BREI2004', 'RSP10', 'RSP11', 'LVC10', 'VPT9'],
  deuxsoeurslay:['VS80', 'RSP12', 'RSP13', 'PTD12', 'RSP8', 'RSP9', 'LVC7', 'LVC8', 'LVC11', 'LVC12'],
  souslesnoms:['JVR39', 'JVR40', 'JVR31', 'JVR1', 'JVR6', 'JVR38', 'JGA4'],
  plumesmelingue:['JVR1', 'JVR38', 'JVR39', 'JVR41', 'JVR42', 'JVR43', 'JVR6', 'JMO12'],
  rouxemouleur:['JVR36', 'JVR37', 'JVR38', 'JVR44', 'JVR45', 'JVR46', 'JVR47', 'JVR12', 'JVR34', 'JVR35'],
  deuxbrunisseuses:['JGM1', 'JGM2', 'JGM3', 'JGM8', 'JGM4', 'JGA1', 'JVR4', 'JGM9', 'JGM10'],
  logederose:['JGM7', 'JGM5', 'JGM4', 'JGM6', 'JGA1', 'PMTV40', 'JGA2', 'PMTV42'],
  promessepezet:['HLG36', 'HLG37', 'HLG43', 'HLG28', 'HLG29', 'HLG26', 'HLG44'],
  deuxnicolaspezet:['HLG38', 'HLG36', 'HLG37', 'HLG34', 'HLG30', 'HLG23', 'HLG31', 'HLG26', 'HLG20'],
  peretfils:['HLG40', 'HLG39', 'HLG41', 'HLG23', 'HLG28'],
  onzepluviose:['HLG41', 'HLG42', 'HLG40', 'HLG23', 'HLG28'],
  enfantscivray:['BJO3', 'BJO4', 'BJO5', 'BJO6', 'YKM29', 'YKM27', 'BREI2003', 'BRR30', 'BR37', 'EVC416', 'EVC417'],
  decretsbreyer:['BJO8', 'BJO3', 'BJO4', 'BJO5', 'BR37', 'BR38', 'FI24', 'LB1', 'BR31'],
  jeannecamon:['VEB1', 'VEB2', 'EG5', 'YKM22', 'VEB3', 'BREI2004', 'CAV22', 'CAV23'],
  cesarebenetti:['VEB4', 'VEB3', 'VEB5', 'VEB6', 'VEB1', 'VEB2', 'VEB7', 'VEB8'],
  quatremaisons:['MLD17', 'MLD18', 'MSO1', 'MSO2', 'MSO3', 'JMS4', 'MLD112', 'MLD14', 'MLD15', 'MLD21', 'JMS1'],
  etudesmalden:['MSO5', 'MLD42', 'JMS4', 'MSO3', 'JMS5', 'MLD32', 'MSO4', 'MLD33', 'MLD112'],
  marycasey:['MSO2', 'MLD17', 'MLD18', 'MLD14', 'MLD15', 'MLD20', 'MSO6', 'MSO7', 'MSO8'],
  filsanne:["PECN1", "PECN2", "JMO5", "JVR3", "JVR8", "JVR13", "JVR31", "PECN10"],
  augustemoulin:["PECN5", "JMO6", "PECN6", "JMO11"],
  deuxmelingue:["PECN3", "PECN4", "JVR38", "JVR39", "JVR43", "JMO12", "JMO13"],
  deuxbattlogg:["PECN7", "PECN8", "PECN9", "PECN11", "JMO1", "JMO5", "JMO9"],
  octobrenicolas:['RM16','HBRP49','HBRP51','RM17','HBRP54','HBRP110','HBRP111'],
  henricusmang:['SFT98','SFT107','SFT111'],
  baptemessuhm:['GBSU4','GBSU1','GBSU3','HSF5'],
  passagemorel:['JMO5', 'JMO4', 'JVR39', 'JMO1', 'JMO2', 'JMO3'],
  cinqplumes:['JMO6', 'JMO11', 'JMO7', 'JMO8', 'JMO9', 'JMO10', 'JMO1', 'JMO12', 'JVR1'],
  temoinsyvonne:['JMO12', 'JMO13', 'JVR19', 'JVR20', 'JVR21', 'JVR9', 'JVR10', 'JVR15'],
  aboutbour:['ABJ1', 'ABJ3', 'ABJ2', 'ABJ4', 'ABJ5', 'MGR3', 'ROS46', 'ROS28'],
  sagefemme:['VKS1', 'WYP42', 'WYP29', 'VKS23', 'VKS22'],
  dixschirman:['VKS2', 'WYP29', 'VKS4', 'VKS5', 'VKS7', 'VKS9', 'VKS8', 'VKS10', 'VKS1', 'VKS12', 'VKS13', 'VKS14', 'VKS15', 'VKS3', 'VKS11'],
  demiheure:['VKS9', 'VKS16', 'VKS17', 'WYP29', 'VKS25', 'WYP37', 'VKS24'],
  christinawalter:['VKS7', 'VKS18', 'VKS19', 'VKS20', 'VKS21', 'VKS6'],
  deuxfreresuntereiner:['VKS22', 'VKS23', 'VKS18', 'VKS19', 'VKS21', 'VEC20', 'VEC26', 'VEC27'],
  marqueetienne:['VKS19', 'VKS18', 'VKS8', 'VKS6', 'VKS5', 'VKS15'],
  septdinan:['TFD5', 'GAT16', 'GAT20', 'TFD1', 'TFD2', 'TFD3', 'GAT21', 'TFD4', 'TEIL2', 'TEIL4', 'GAT4', 'TFD8', 'TFD9', 'TFD10', 'TFD11', 'TEIL1'],
  saintbrandan:['TFD18', 'TFD19', 'TFD17', 'TFD20', 'TFD21', 'TEIL2', 'TFD10', 'TFD4', 'TFD5', 'GAT20', 'GAT16', 'GAT17'],
  blinlatour:['RVP19', 'BE37', 'RVP28', 'RVP10', 'RVP11', 'RVP12', 'RVP13', 'RVP14', 'RVP15', 'RVP16'],
  troisgraphies:['RVP17', 'RVP18', 'BE37', 'RVP11', 'RVP14', 'RVP15', 'RVP16', 'RVP20', 'RVP31', 'RVP32', 'RVP33', 'RVP34'],
  fondeurrocroi:['RVP3', 'RVP1', 'RVP2', 'RVP4', 'RVP5', 'RVP6', 'RVP7', 'BE2', 'BE4', 'RVP24'],
  reneerevin:['RVP21', 'RVP22', 'RVP24', 'RVP9', 'RVP8', 'RVP6', 'RVP5', 'RVP4', 'RVP23', 'RMB1', 'RVP29', 'PPI16', 'RVP30', 'BE2', 'BE4'],
  sixiememarraine:['SVL3', 'KLS10', 'KLS11', 'SHT9', 'SUG1', 'SUG4', 'HGA2', 'SVL9', 'SFA13', 'SFA15', 'SVL1', 'SVL7'],
  deuxpagesvingtdeux:['SUG5', 'SVL7', 'SVL8', 'SUG6', 'SVL9', 'SUG7', 'SUG8', 'SUG1', 'SUG2', 'SUG3', 'SUG4', 'SFA15', 'SFA16', 'SVL1', 'SVL3', 'SFA13'],
  janetassurances:['MTU1', 'MTU6', 'MTU4', 'MTU5', 'MLD112', 'NYB3', 'MLD56', 'MLD20', 'MLD60'],
  delphineplage:['MTU3', 'MLD112', 'MLD43', 'MLD55', 'MLD44'],
  meresmerlebach:['LMF75D', 'LMP1', 'LY3', 'L9', 'LMF75A', 'LMF75B', 'LMF75C', 'LMF75E', 'LMP7', 'LY12'],
  numeroleydinger:['LMF75A', 'LY7', 'CIV28E'],
  troiswilliam:['MLD18', 'MLD1', 'MLD89', 'MLD92', 'MLD93', 'MLD94', 'MLD95', 'MLD96', 'MLD97', 'MLD98'],
  billprince:['MLD109', 'MLD108', 'MLD98', 'MLD101', 'MLD18', 'MLD92', 'MLD99'],
  plongeurs:['MLD102', 'MLD103', 'MLD104', 'MLD107', 'MLD98', 'MLD110'],
  septminutes:['MLD102', 'MLD105', 'MLD106', 'MLD110'],
  deuxpurplehearts:['MLD99', 'MLD100', 'MLD98', 'MLD101'],
  veterinaire:['HVE3', 'HVE1', 'HVE4', 'HVE5', 'HEL12', 'HEL11'],
  succession1887:['HVE2', 'HVE1', 'HVE6'],
  alfredwarzee:['WZE7','WZE8','WZE9','WZE5','WZE2'],cousinwarzee:['BEX13','WZE1','WZE4','WZE5'],emilewarzee:['WZE2','WZE3','WZE5','WZE6'],
  lignequinze:['MLD32','MLD41','MLD42'],frontierescure:['MLD32','MLD1','MLD15'],ethelparker:['MLD11','MLD36'],deuxusines:['MLD23','MLD35','MLD82','MLD83','MLD84','MLD85','MLD86','MLD87','MLD88'],
  portelance:['SHZMAN','SWG30035'],nocesrollar:['KBT155','KBT405'],dixjoursweis:['SWG8848','SWG19491'],palmareswendel:['EMV39','EMV3'],
  deuxhorlogers:['AVS27','AVS28','AVS29','AVS31','AVS32','AVK1','AVK2','AVK3','AVK4','AVK5','AVK6','AVK7','AVK8','AVK9','AVK10','AVK11','AVK12'],paulinebund:['AVS33','AVS25','AVS24','AVS36','MLE18','ROS57'],
  imprimeriemesnil:['AVP1', 'AVP6', 'AVP5', 'AVE8', 'AVE9'],
  cecilelesueur:['AVP5', 'AVP6', 'AVP4', 'AVP2', 'AVP3'],
  brocheuse:['AVP2', 'AVP3', 'AVP13', 'AVP7', 'AVE8', 'AVP6', 'AVP8', 'AVP14'],
  noceslesueur:['AVC20','AVC21','AVC22','AVC4','AVC5'],accordcecile:['AVC1','AVC2','AVC3','AVC7'],
  georgetteherve:['AVC7','AVP12','AVC8','AVC9'],georgesherve:['AVC11','AVC15','AVC9','AVC17'],
  maykemper:['AVS31', 'AVS32', 'MYA1', 'MYA2', 'MYA3', 'MYA4', 'MYA5', 'MYA6', 'MYA7', 'MYT2', 'MYT3', 'MYT5', 'MYT7', 'MYT8', 'MYT9'],
  detroit:['AVS22', 'AVS31', 'AVS32', 'AVK8', 'AVK12', 'MYT1', 'MYT2', 'MYT3', 'MYT4', 'MYT5', 'MYT6', 'MYT7', 'MYT8', 'MYT9', 'MYU1'],
  eauclaire:['AVS22', 'MYT6', 'MYT7', 'MYT8', 'MYT9', 'MYU2', 'MYU3', 'MYU4', 'MYU8', 'MYU5', 'MYU6', 'MYU7', 'MYB1', 'MYB2', 'MYB3', 'MYB4', 'MYB5', 'MYB6', 'MYB7'],
  muzy:['AVC1', 'AVC23', 'AVC24', 'AVC25', 'AVC26', 'AVC27', 'AVC28', 'AVC29', 'AVC30', 'AVC31'],
  onzeaout:['CHMZ1', 'CHMZ2', 'CHMZ3', 'CHMZ4', 'CHMZ5', 'CHMZ6', 'CHMZ7', 'CHMZ8', 'CHMZ9', 'CHMZ10', 'CHMZ11', 'CHMZ12', 'AVM7', 'AVM4', 'AVT1', 'AVT2', 'TFD12'],
  provins:['AVC10','AVC11','AVC12','AVC13','AVC14','AVC15','AVC16'],
  mauriceherve:['AVP9', 'AVP10', 'AVE7', 'AVP11', 'AVP12', 'AVF22'],
  chefdinan:['AVM6', 'AVM1', 'AVM4', 'TFD6', 'TFD7'],
  nocesdinan:['AVM7','AVM4','AVT1','AVT2','AVT3','AVT4','AVT5'],
  quatremuller:['AVS38', 'AVS1', 'AVS15', 'AVS18', 'AVS21', 'AVS45', 'AVS46'],
  noceslaroche:['AVS39', 'AVS40', 'AVS2', 'AVS10', 'AVS13', 'AVS18'],
  barbeholving:['AVS41', 'AVS42', 'AVS43', 'AVS44', 'AVS18', 'AVS15'],
  juliettet:['AVM1','AVM4','AVM5','CIN1982','PPI90'],verdunbreyer:['FKU13','BMP1','BMP35A'],
  mariemerker:['AVS15','AVS16','AVS22','AVS26'],soeursmuller:['AVS18','AVS19','AVS20','AVS23'],
  deuxjosephleger:['AVE1','AVE5','AVE6'],ruedefrance:['AVE2','AVE3','AVE4','AVE11','AVE12','AVE13'],pavemorin:['AVM1','AVM2','AVM3','AVE13','AVF30','AVF31','AVF32'],rouerug:['RUG10','RUG26','RUG27'],
  horlogersavre:['AVS1','AVS2'],temoindessin:['AVS2','AVS4','AVS10','AVS13','AVS14'],troiscorbeil:['AVS3','AVS5'],
  nocesavre:['AVR1','AVF1','AVF2'],trouzler:['AVF5','AVF8'],neuffritz:['AVR6','AVR7'],cousinsavre:['AVF11','AVF12'],
  corbeilfritz:['AVF21','AVR12'],amelieleger:['AVF17','AVF27'],parrainmarcus:['SFT61','SFT68'],
  farst:['FAR3','FAR5'],mariagesumhausen:['SFT200','SFT201'],oetztal:['FAR6','FAR7'],
  uhlipetersbach:['PET13','PKE1'],parentskling:['PKF1','PKF4'],deuxjeankling:['PKE1','PKE2'],
  deuxsecretaires:['FKU3','BMP6','FKU14','FKU15'],medaillemarguerite:['FKU4','FKU5','DU4'],
  noelpieper1926:['PLU75','PLU83','PLU84'],aventpieper:['PLU81'],susanne1964:['PLU78','PLU79'],
  bishoprock:['PLU88','PLU89','PLU91','PLU92'],capnord:['PLU32','PLU100','PLU101','PLU102','PLU104','PLU107'],
  jeannepieper:['PJE19','PJE2'],jeannot:['CRE02'],paulakreuz:['PJE7', 'RKX1'],mariabechtel:['PSG5','PSG6','PJE16','VS73'],signaturespieper:['PSG1','PSG2','PSG5'],organisteweber:['PSG2','PSG7'],demijournee:['PLU112','PLU117','PLU118','PLU127'],bareme1939:['PLU122','PLU123','PLU124','PLU125','PLU126'],
  pieper1916:['PJE11','PJE12','PJE13','PJE22'],elisemerlebach:['PJE10','PJE20','PJE21'],
  albertmichel:['PPM16','PPM37','PPM38','PPM39','PJB1','PJB2','PJB3', 'PJB4', 'PJB5', 'PJB6', 'PJB7', 'VS73', 'PPI21A', 'PJB8', 'PJB9', 'PJB10'],pierremadeleine:['PP3','PJB1','PJB2','PJB3'],deuxfoltz:['BTF6','BTF7','BTF10'],
  apprentiferblantier:['PPM1','PPM18','PPM19'],assesseur:['PPM25','PPM27'],
  cinemakraemer:['PPM20','PPM23'],toitsmerlebach:['PPM29'],
  alfred:['LYG1','LYG2','LYG3','LYG4','LYG5','LYG6','LYG8','LYG9','LYG10','WA1'],tailleurschirmeier:['NOB1','NOB2'],
  meresfreyming:['LMP10','RFM1','RFM2','RFM3','RFM4','LMP8','AMW107','RFM5','JO3'],
  harmoniefreyming:['LMP20','LMP21','LMP9','RFM6','LMP10','RFM7'],
  medaillerose:['LMP20','LMP21','LMP10'],treizeminutes:['BMP21'],
  deuxparoisses:['DIOW4','DIOW5'],hamborn:['DU4','DU6'],
  ecolesheldon:['SHB1','SHB2','SHB12','SHB13','SHB14'],
  adelemelling:['MEL2','MEL3','MEL4','MEL10'],ruedeconde:['MEL5','MEL6','MEL7','MZ46'],
  clerget:['MEL9','MEL10','MEL8','MEL12'],chancourtois:['MEL8','MEL11','MEL12','MEL14','MEL16','MEL17','MEL18'],adelepyrenees:['MEL19','MEL20','MEL21'],
  sheldon:['SHB1','SHB2','SHB3','SHB4','SMR1','FB35A'],
  neumann:['SHB2','SHB5','SHB6','SHB7','SHB8','SHB9','SHB10','SHB11', 'SHB28', 'SHB27'],
  gobelets:['GOB1','GOU1','GOU18','PLG4'],garnisongoussiez:['GOB1778','GOB1780','GOB1783','GOB1785','GOB1786'],
  feipel:['MZF1','MZF2','MZF3','MZF4'],marievacon:['PMTV11','PMTV12','PMT34','PMT35'],
  sabotiermauvages:['PMTV16','PMTV13','PMTV14','PMTV15'],sixgarnier:['PMTV19','PMTV17','PMTV18','PMTV20','PMTV21'],
  coldharbor:['SHB18','SHB19','SHB20','HUD13','HUD20','HUD21','SHB26', 'ANN1', 'ANN2', 'ANN3', 'ANN8'],
  deuxbrowner:['SHB2','SHB7','SHB25'],fontainesheldon:['SHB15','SHB16','SHB17'],
  relaisparis:['PCH1','PCH2','PCH3','APC2','POU96'],deuxreceveurs:['PCH1','PCH2','PCH5','PCH7'],
  einsiedeln:['BER27','BER30','BER32','BER34'],
  oblat:['BER33','BER28','CF54','BER15','BER25','BER26','BER16'],
  louismercerie:['PLU8'],franklin:['FB35A','FB35B','SMR1','SMR2','SMR3','SMR4']
})){
  const [book,index]=passagesDirects[alias];
  const [,text,refs]=dossiers[book].sections[index];
  for(const key of keys)assert(sources[key]?.url&&refs.includes(key),alias+' · '+key);
  if(alias==='franklin')assert.match(text,/Barbara Brauner.*Schweighart.*inexpliqué/);
}
// Un doublon dans un objet JavaScript masque la première destination.
const aliases=read('branches.js').split('const passagesDirects={')[1].split('\n};')[0];
const names=[...aliases.matchAll(/(\w+)\s*:\s*\[\s*['"]/g)].map(m=>m[1]);
assert.equal(names.length,Object.keys(passagesDirects).length,'Vérifier les raccourcis des dossiers et leurs doublons');
for(const [id,ref] of [[13,'BLB16'],[26,'BLB1'],[27,'BLB3']])assert(people[id].sources.includes(ref));
for(const [clip,page] of [['BLB17','BLB16'],['BLB18','BLB1'],['BLB19','BLB3'],['BLB20','BLB2'],['BLB21','BLB4'],['BLB22','BLB23']]){
  assert(sources[clip].url.includes('/'+sources[page].url.split('/').pop()+'/'),clip);
}
// Chaque renvoi conditionnel du lecteur ne doit apparaître qu’une fois.
const renvois = read('branches.js').split('\n').map(l=>l.trim())
  .filter(l=>l.startsWith('${key===') && l.includes('dossierLink('));
assert.equal(new Set(renvois).size,renvois.length,'Renvoi en double dans les dossiers');
for(const [alias,ref] of Object.entries({josefwalter:'HAG1',hagenbach:'HAG3',franziska1844:'AWZ33',
    enfantsanton:'GWB6',georgmineur:'GWB8',deuxgeorgwalter:'GWB13',deuxgeorg:'SFK156',magdalenabayer:'GSU1',suhm1805:'GSU14',eausuhm:'GSU5',filleulswussler:'SWN5',merlenbach:'KCP6',noelerich:'EXN5',salairesmine:'EXN8',retraitesjean:'EXN15',deuxpierrekupper:'KUX30',sixhector:'KUX80',leonpfeiffer:'KUX55',cuvelette1939:'KUX79',sectionalbrecht:'KUX85',contratwalter:'BLB16',georg1951:'BLB1',anna1952:'BLB3',theresia1869:'BLB27',karolinabiedermann:'GWB15',magdalenawussler:'AWZ37',
    christinaboschert:'SWN20',nocesarmbruster:'SWN17',magdalena1845:'SWN15',actearmbruster:'SWN27',mairesuhm:'GSU22',ecoleohlsbach:'GSU24',contratssuhm:'GSU29',permis1866:'GCH2',
    registredomicile:'RXE3',mohr1930:'MND1',neudorf1883:'MND4',dossier23834:'MND2',
    wehrden1738:'JGT1',bousdifferten:'JGT4',lorsong:'JTR11',saintcharles:'JTR5',noceslorson:'JTR4',georgtrunzler:'JGT11',
    bisping:'BIS1',deuxchemins:'BIS22',louisecaps:'BIS11',fratriecaps:'BIS6',florentin:'BIS19',gerbe:'BIS30',bliesbruck:'GRM18',crowoisier:'ICR1',
    waldstrasse:'SHZJ53',hebams:'SWG28327',manggartner:'SFB283',volontairessarre:'SHZF',noceswolf:'SHZ1758',feexen:'SHZ1829',maisonlauer:'SHZ1728',janvierwolf:'SWG29629',policierohlsbach:'OWA2',
    coffre1798:'RUG5',cahiersrug:'RUGA3',marrainerug:'RUG1',seldefriedrichweiler:'JTR59',lievreslorson:'JTR58',maisonlorson:'JTR50',chevaldifferten:'JTR55',frereslorson:'JTR51',nocesremark:'JTR53',albertlouis:'JTR47',ecoletrunzler:'JTR49',
    veuvesdifferten:'JTR35',retourlorson:'JTR28',placetrunzler:'JTR39',
    legionjoeuf:'JTR2',victorinekrebs:'JTR10',pierreemile:'JTR4',declarations1928:'R8X1',declarations8x:'R8X2',
    fratriespath:'BWJ12', josephhaigerach:'HSF3', kreszentiaspath:'HSF1', jakobinaspath:'HSF5', bansnordrach:'HSF8', franziskawussler:'HSF10', benediktnordrach:'HSF12', ameriquespath:'HSF16', emilemineur:'MND1', questionnaire1926:'ELC13', domicile1918:'ELC7', livresainte:'ELC1', successionjean:'LY26',
    jacquesanne:'MLE1', quatreenfantsmoyeuvre:'MLE2', edouardmoyeuvre:'MLE7', montreedmond:'MLE8', citesaintrobert:'MLE10', irenejeannine:'MLE27', albertjacques:'MLE14', marcellereifer:'MLE16',
    autreswussler:'BAW2', karolinawussler:'KWA1', marrainekarolina:'KWA3', deuxgepp:'KWA5', cousinsgepp:'KWA8', gregorgepp:'KWA16', franziska1830:'KWA18', johannesmittelbach:'KWA19', hewener1927:'HWM2', enfantshewener:'HWM9', deuxfamilles1930:'HWM5', piqueurmank:'HWM7',
    euphrosina1847:'WAI1', lorenz1851:'WAI6', franziska1854:'WAI14', georg1855:'WAI12', wilhelmettheresia:'WAI16', theresiaohlsbach:'WAI18', janvier1837:'SWN17', georgarmbruster:'WAI28', catharinamittelbach:'WAI31', magdalenazapf:'AWZ31',
    deuxpeintres:'SAW13', vorstadt:'SAW33', ludweiler:'WX6', antonpeterstal:'PTR1', mai1812:'PTR11', theresarmbruster:'PTR4', temoinandreas:'SWN17',
    septmank:'MFR1', jumeauxmank:'MFR6', marsmank:'MFR9', mankohlmann:'MFR19', citesaintebarbe:'MFR25', catherinemank:'MFR13', asfreyming:'MFR35', mank1947:'MFR52', jakobmaria:'MFR36', servantefreyming:'MFR54', jardiniermercier:'MFR58', rougetlaut:'MFR62',
    matriculejean:'LY52', postalereserve:'JML5', troisfoissept:'LY52', feuillethen:'JML8', livreputtlingen:'JML9', recensementroncourt:'LY22', magdalenaschmid:'WFB1', charrongengenbach:'WFB6', partagebruderle:'AWZ6', oberthalzapf:'WFB4', puitsberghaupten:'WFB12', zoufftgen:'KTC11', herminecarling:'KTC17', paulettemarcel:'KTC0', deuxmeres1953:'KTC1', renecarling:'KTC20', emmersweiler:'TJ21', villagewarndt:'BVL35', refectoiremineurs:'BVL4', deuxlivressulzbach:'BVL2', troisregistresholz:'BVL10', peterjosefholz:'LIMB235', franziskavollmer:'RWG7', cerises:'VOG8', fermevollmer:'VOG0', mariebruder:'VOG14', notariatkinzig:'VOG18', entreesmoselle:'VOG5', annamariapeterstal:'APR2', agesarmbruster:'AWZ43', morgenster:'MGS0', signaturebreyer:'MGS0', pompesmorgenster:'MGS10', foyerheerlen:'MGS18',
    arbregeorg:'BGW1', arbreanna:'BAW2', theresiawalter:'VWL1', serafinelehmann:'VWL8', louise1880:'VWL7', deuxvollmer:'VWL10', paulvollmer:'VWL32', ottoporteabsent:'VWL12', bruderamerique:'VWL15', deuxanniversaires:'VWL23', bansgeorg:'KGB7', troiscontrats:'KGB1', paroisse1821:'DSB1', tablesbreyer:'DSB4', johanetta:'DSB6',
    depart1912:'PXR1', puitsreumaux:'PXR3', memoirelehmann:'PXR7', gendrelehmann:'PXR9', francoisewussler:'LMW1', franziska1871:'LMW26', enfantslehmann:'LMW6', franciscalehmann:'PXR12', zartlehmann:'LY1', roselehmann:'LY13', berthelehmann:'KFM1', jeancharleslehmann:'KFM11', luisewussler:'LMW11', deuxcontratswussler:'LMW31', leydinger1928:'SEL1', sellerbach:'LY23', lacune1907:'MO4', deuxnicolasjacques:'KFM1', manckbour:'MD15', fratrievictorine:'MD7', manckbobitsch:'NMG14', troisguenviller:'NMG9', manknassweiler:'NMG3',
    cousinssuhm:'BWJ12', temoinsuhm:'SKG100', mariagesuhm1795:'SKG5', parentsmichaelsuhm:'SKG11', deuxdispenses:'HSF1', huitenfantssuhm:'SKG14', theresia1769:'RWG25', soeurskauffeisen:'SKG28', ageskauffeisen:'SKG100', mariagegeorgius:'SKG26', wusler1725:'SKG22', speth1728:'SKG43', laurentius1734:'SKG46', christinageorger:'SKG94', susannamerx:'SKG106', enfantslaurentius:'SKG71', albertusoehler:'SKG47', evafaist:'SKG68', sondersbach1611:'SKG67', registressuhm:'SKG23', herbertwalter:'PXR18', deuxschnurr:'PXR28', adolf1874:'PXR29', nordrach1671:'SKG115', deuxmichael:'RWG22',
    remariagespath:'WAI31', michael1850:'WSGQ1', michaelsuhm1851:'WSGQ48', franciscussuhm:'WSGQ48', lorenzsuhm:'WSGQ5', walburgahorn:'WSGQ8', fratriesuhm:'HSF1', baptemessuhm:'WSGQ15', vogtreichenbach:'WSGQ21', mandatsuhm:'GSU11', livrefoncier:'WSGQ28', woehrle1825:'WSGQ31', nocessuhm:'WSGQ23', anastasiamaile:'WSGQ25', toile1826:'WSGQ30', agathawussler:'BLB37', ascendanceagatha:'WSGQ63', suhm1725:'WSGQ32', spath1679:'WSGQ39', mariagemerx:'WSGQ46', leibgeding:'WSGQ48',
    enfantsphilipp:'SFT205', annafrischmann:'SFT33', deuxavril:'SFT235', enfantssanter:'SFT55', jacobmang:'SFT61', pesteumhausen:'SFT238', laupen1692:'SRX1', roserupprecht:'SRX1', rupprecht1718:'SRX4', klicker1748:'SRX5', datesklicker:'SRX5', nocesdeuxfois:'SF13', cousines1741:'SF12', septkurtz:'SF13', johanngeorg1775:'SRX6', jumeauxrupprecht:'SRX7', mariagesrupprecht:'SRX7', epicierrupprecht:'SRX8', sellerbach1829:'SRX8', reutler1853:'SRX8', soeursweber:'SRX8',
    chapellebraun:'WHK43', passagebraun:'WHK25', jardinohlsbach:'WHK44', dispensebraun:'AWZ37', meresspath:'WHK74', croisementspath:'WHK86', parentsbraun:'WHK16', helenabraun:'WHK14', nocespaul:'WHK21', quatremariagesbraun:'WHK82', nocesbraun:'WHK80', cunegundbraun:'WHK85', cordonnierbraun:'WHK94', filleulpaul:'WHK98', baptemesbenedikt:'WHK61', benedikt1779:'WHK34', agatha1788:'WHK29', anna1811:'WHK7', fratriebenedikt:'WHK7', magdalena1817:'WHK12', agathapfaffenbach:'WHK56', parrainsmittelbach:'WHK68', enfantsmaile:'WSGQ25', euphrosina1835:'WHK50', jumeauxmaile:'WHK54', deuxandreas:'WAI19',
    siegfrit:'CH27',gendreklein:'CH28',troisprenoms:'ESC10',santer:'SFT212',
    naviaux:'BEN1',marienaviaux:'BEN2',noceswanlin:'BEN9',paulwanlin:'BEN7',deuxherbiet:'BEN17',
    parentswanlin:'BEN9',godfroid:'BEN20',emiliadelisee:'BEX6',enfantscompere:'BEN26',limiteswanlin:'BEN20',
    jacobperger:'SFT215',henricusmang:'SFT107',signaturedufils:'ESC11',enfantsmeyer:'ESC12',postroff:'ESC13',
    catherineeywiller:'EYW10',lorenzspaeth:'HGA1',marraineshaigerach:'HGA3',
    emmamerlebach:'LY69', flaus1933:'FLP19', andreas1837:'WAP1', parrainskarolina:'WAP3', deuxjohannpaul:'WAP5', caecilia1865:'WAP7', katharina1865:'WAP9', nocesduffner:'WAP12', suhm1835:'WAP14', scieriereichenbach:'WAP16',
    deuxparoisses:'DIOW1', deuxfrereswussler:'WAP29', theresia1823:'WAP34', huitohlsbach:'WAP4', parrainberghaupten:'WAP23', freresduffner:'WAP27', duffner1881:'WAP32', deuxgeorg1816:'WAP57', cinquanteflorins:'WAP68', messetheresia:'WAP69', messekarolina:'WAP70',
    parentsbayer:'RHG1', bayer1771:'RHG23', mariages1788:'RHG36', susanna1747:'RHG5', soeursjorger:'SKG104', lorenzbayer:'RHG27', meretheodor:'HSF5', nocesagatha:'RHG43', troisfilsphilipp:'WHK7', veronikabau:'RHG39', huitfilleuls:'RHG49', deuxpetitswohle:'RHG47', apreslaplainte:'GSU5', terresdemagnus:'RHG88', maisonmagnus:'RHG102', cerisiersdenordrach:'RHG93', deuxregistres:'RHG97', michaeljung:'RHG99', deuxdeces1860:'RHG69', claraharter:'RHG71', famillebiedermann:'RHG84', theresiafondation:'RHG74', veuveohlsbach:'RHG75', cinqwalter:'BGE1', nocescroisees:'RHG161', tailleurschirmeier:'RHG82', scieriewalter:'RHG111', troisjoseph:'RHG105', marraineswalter:'RHG105', obertalwalter:'RHG122', deuxmichaelzapf:'GWB6', franziskaveuve:'RHG183', franziskarepple:'RHG206', deuxcousineswalter:'RHG227', maisonmariaanna:'RHG162', georg1834:'RHG196', parrainanton:'RHG209', onclegeorg:'BGE3', sophiabiedermann:'RHG216', anna1814:'RHG237', serafina1847:'BWF2', sandhas1820:'RHG218', demisoeurkatharina:'RHG247', contratswussler:'RHG152', annuaire1927:'RHG138', charron1921:'RHG140', incendiewussler:'RHG143', wusslerneuhausen:'RHG149', luisedeuxfois:'RHG154', luisevetter:'RHG155', caisseberghaupten:'RHG242', sophiewussler:'LY66', baptemeswalter:'RHG259', marianna1803:'RHG264', deuxenfants1834:'RHG196', jakobzapf:'RHG274', sixjoursbruderle:'RHG278', autrefranz1792:'RWG3',
    see1645:'TYS4', noel1643:'TYS2', eliaspircher:'TYS9', matthaus1645:'TYS5', deuxnocessee:'TYS16', pians:'TYS42', mariaspaner:'TYS108', marrainepians:'TYS114', glittstein:'TYS21', enfantdesimon:'TYS23', parrainssee:'TYS4', zangerle:'TYS12', jacobpircher:'TYS99', temoinsreciproques:'TYS47', homonymessee:'TYS27', mathiasoumatthaus:'TYS31', autresmatthaus:'TYS39', annazalfin:'TYS105', deuxchristian:'TYS118', veitbircker:'TYS5', merehenri:'TYS54', bouquenom:'TYS52', matheus1684:'TYS77', chrisman:'TYS91', deuxsins:'TYS65', wagner1729:'TYS83', marquesbircker:'BIR62', dispensebircker:'BIR73', jeanmathias:'BIR66', secondesnocesbircker:'TYS87', deuxgailbach:'OR2', eppenbrunn:'TYS72',
    florinswalter:'AMW153', tutellesbruderle:'AMW157', tailleurbillian:'AMW225', ursulabillian:'AMW220', partagewalter:'AMW162', veufscierie:'AMW2',
    deuilscierie:'AMW1', partagesscierie:'AMW11', ottiliabiberach:'AMW2', enfantskalble:'AMW14', agnes1833:'RHG199', heritierwalter:'AMW33',
    franziskaavril:'AMW72', cinqfilleuleszapf:'WHK72', quatreohlsbach:'AMW47', theresiabauer:'AMW68', ceciliaficht:'AMW199', meublebruderle:'AMW165',
    tutellecarl:'AMW158', contratcarolina:'AMW36', maisonmohr:'AMW84', encherepflug:'AMW87', kurzstrasse:'MO1', nocesmohr:'AMW92',
    lorraine1919:'AMW92', registreexpulsions:'AMW128', autresmohr:'AMW103', franzpflug:'AMW94', paechmohr:'AMW76', saintail1911:'AMW112',
    villagesroncourt:'AMW119', eblinger:'AMW169', jeanadameblinger:'TE5', barbeversio:'AMW170', nocepuisbapteme:'TE1', cordonniersimon:'AMW207',
    initialesps:'AMW193', tuteurschneider:'AMW210', francoisoncle:'TE4', jumellescrauser:'AMW190', tailleurcrauser:'TE8', bonnelottonville:'AMW194',
    hollingen:'TE10', simonbettinger:'AMW185', enfantssimon:'AMW182', merlebachloire:'AMW135', adresses1939:'AMW136', ricamarie:'AMW149',
    deuxcommunes1939:'AMW140', comptesvienne:'EMV5', ecolesevacuees:'AMW144', ouvriersvienne:'AMW138', freresleydinger:'AMW104', jeanpuits:'AMW111',
    roseaout1938:'AMW107', margueritemoyeuvre:'AMW108', mathildeacte:'LY83', galerie1833:'AMW280', planberghaupten:'AMW278', heritiersbillian:'AMW253',
    tailleursbilian:'AMW263', decesjohannes:'BLB11', franziskacredit:'AMW255', justinaveronica:'AMW275', scieur1830:'AMW286', decisiongalerie:'AMW297',
    indexlaupen:'VRG1', margelaupen:'VRG2', deuxheinrich:'VRG3', laeupen:'VRG14', enfantsgretz:'VRG15', hartmanngretz:'VRG14',
    wolffbarbel:'RSRB146', mariamerge:'VRG19', annadaniel:'SRX4', deuxfoyersgretz:'VRG36', fratriegretz:'RSRP41', gretzpetitepierre:'VRG29',
    soeurskreis:'VRG26', saintsylvestre:'VRG41', fevriermaria:'VRG34', sixfranzwe:'VRG34', reutlersaanen:'VRG23', christophwehrden:'VRG23',
    deuxannalutz:'SFK155', deuxconseillers:'VRG23', deuxnoces1780:'VRG24', jumeauxreutler:'VRG24', sixschneider:'VRG24', geislauternklas:'VRG24',
    fillesklas:'VRG25', deuxjohanngeorg:'VRG44', soeursreutler:'VRG26', prenomfranz:'VRG27', huitwolf:'VRG44', schmidtschluckert:'VRG25',
    tisserandreutler:'VRG47', temoinsumhausen:'SFT215', langenfeld1631:'SFT205', josephohlsbach:'JWO1', deuxfilleulsursula:'JWO3', deuxjosephohlsbach:'JWO9',
    quatreousix:'AMW68', michaeldohlsbach:'AMW307',
    sepulturesholling:'HEL12', trou1685:'HEL8', andre1684:'HEL8', ottonville1693:'HEL13', enfantseblinger:'HEL1', valmunster1618:'HEL3',
    holling1676:'HEL10', sophie1939:'SRW1', departs1913:'MGB1', entredeuxlettres:'LY66', peter1913:'WSM12', serafineouvriere:'VWL9',
    deuxclaire:'RHO1',cartescorreze:'MCT2',deuxemile:'MCT3',cinquantecinqmois:'MCT1',bonnac:'RHO14',jardiniers:'TSC1',patrontoul:'TSC5',blanchepassy:'PTD9',troisdossiers:'TSC21',luciensansdate:'TSC21',deuxavantjulius:'LIH1',onziemes:'LIH17',train34:'RHO13',deuxcentenaires:'RHO4',lihons:'LIH1',paulcrovisier:'LIH9',feuille1890:'WSM1', benedictsuhm:'KLS10',magdalenaschonle:'SHT1',carlmuller:'VWL8',carolinasuhm:'KLS17',valentinjanvier:'WSM3', valentinscies:'WSM9', katharinawussler:'WSM14', fanfare1955:'WSM17', cartonnerie1950:'WSM20',
    joseph1861:'JWO15', partageohlsbach:'JWO17', mateus1558:'SAE1', apollonia1601:'VRG23', deuxmattheus:'VRG23', saanen1640:'VRG23',
    saaneverssarre:'SAE2', huitreutler:'VRG23', mereetfille1749:'VRG44', cousines1731:'VRG44', deuxfoisleber:'VRG44', annabarbara1735:'VRG44',
    stiringcharente:'SRW2', rinner1937:'SRW4',
    frieda1914:'FRD2', tuteurfrieda:'FRD2', ruelongue1914:'FRD4', deuxadolphe:'PXR1', troiswussler:'BAW17', deuxwussler1914:'FRD3',
    georgeswussler:'FRD7', deuxjours1952:'LMW2', seraphinemichel:'MIB7', karletadelheid:'MIB4', juin1957:'LY26', kranz1832:'AWZ1',
    dixzapf:'RHG211', lehmannsarre:'LMW2', dorner1828:'RHG211', philipp1826:'KZP6', deuxmarieanne:'RHG161', parrain1817:'KZP1',
    troisjosefzapf:'KZP2', franzmichael1812:'KZP8', roncourt1907:'LY108', saintemarie1907:'NRC67', albert1907:'NRC71', catharina1796:'KZP16',
    bernardus1810:'AWZ13',
    reconnaissancemohr:'MMX1',photosleinenbach:'MMX20',ecoleerich:'EMV1',dossierthollet:'EMV5',evacuationmines:'EMV6'})){
  const [key,i]=passagesDirects[alias];
  assert(dossiers[key].sections[i][2].includes(ref),alias);
  assert(dossiers[key].paths.some(([,rows])=>rows.some(([n])=>n===i)),alias);
}
// Les deux dates de Joachim restent visibles, les homonymes de Rheinsberg restent hors de l’arbre.
for(const [alias,ref] of Object.entries({successionpieper:'SIR88',pierremadeleine:'PPI83',adrienthomas:'PPI00',
    noelpieper:'PLU18',alfredsaintrambert:'ICR23',ludwigpieper:'PLU11',ludwigannuaire:'PLU16',pieperrheinsberg:'RHB4',filmspieper:'RHB6',briestiel:'PPI99'})){
  const [book,i]=passagesDirects[alias];
  assert(dossiers[book].sections[i][2].includes(ref),alias);
}
assert.equal(people[32].birth,'1793');
assert.match(people[32].note,/6 janvier 1793.*6 juin/);
assert.match(letters[9],/24139\/1 und 24138/);
for (const [anchor,ref] of Object.entries({joachimpieper:'PLJ5',baptemelenzen:'PLZ3',christianpieper:'PLZ12',
    rheinsberg:'PLR2',pieperrheinsberg:'PLR7',livrespieper:'CGPM54',gertrudepieper:'PLG4',catherinefelicie:'PLG5',
    valeriemichel:'ROS2',mariemichel:'ROS63',stanislaskieffer:'ROS66',michelriche:'ROS52',
    encrechalons:'CHAL4',signatureschalons:'CHAL2',luziankieffer:'ROS73',signaturesrombas:'RMK1',motsrayes:'RMK3',dixmichel:'RMI5',nanettemichel:'RAX1',chezartisson:'RAX1',quinzefrancs:'TLP2',aboutbour:'ABJ1',gobelets:'GOB1',garnisongoussiez:'GOB1783',briestiel:'ROS19',charlottegoussier:'PLG4',reinegoussier:'GOU2',nicolashentz:'GOU3',
    anneparis:'GOU51',demorlant:'GOU50',annemetz:'GOU39',poinsignon:'GOU38',
    ferdinandpoinsignon:'GOU54',annamariamuller:'PLS1',louismercerie:'PLU2',ludwigannuaire:'PLU3',pieperdillingen:'PLU26'})){
  const [key,index]=passagesDirects[anchor];
  assert.equal(key,'sarrelouis');
  assert(dossiers[key].sections[index][2].includes(ref),anchor);
  assert(dossiers[key].paths.some(([,rows])=>rows.some(([i])=>i===index)),anchor);
}
// Registres allemands, pistes québécoises et reconstitutions à confirmer.
assert.equal(people[64].father,null);
assert.equal(people[64].mother,null);
assert.equal(people[266].birth,'1691');
assert.equal(people[266].baptism,'1er avril 1691');
assert.equal(people[266].death,'');
assert.equal(people[535].father,null);
for (let i=1;i<=14;i++)assert(sources['PAV'+i].url.includes('/viewer/churchRegister/'));
for (const [anchor,ref] of Object.entries({
    registreslenzen:'PAV1',actepieper:'LENB6',filmspieper:'RHB6',volumespieper:'PLR1',
    enfantsaugustin:'PKT268',freresaugustin:'PAU16',pachtenaugustin:'PKT80',angelikabalzer:'PAU1',
    articlepachten:'PKH84',laliberte:'PAU21',bernhardwalter:'BWF1',luisewalter:'BWF3',
    lettremartin:'VSO13',bubenbach:'VSO15',forbachschmitt:'VSO16',malden:'MLD1',
    melrose:'MLD6',coaticook:'MLD11',atelieraugust:'MLD19',royalvictoria:'MLD17',deuxservices:'BVA1',frankjacob:'TGS2',mineslens:'LEN1',freressuhm:'SHT9',marrainebraig:'SFA13',cipriansuhm:'SFA15',vingtdeuxretours:'PXR41',septdeces:'ANNL1',quatrejanviers:'ANNL1',josephinemasters:'MLD17',affuteurmalden:'MLD32',annapolis:'ANN2',domestiques:'ANN16',eugene1949:'EJO4',kissel:'KJD4',deuxfevrier:'BREI1994',euphrosina:'SFA5',roder1814:'KGE1',ecoledesmines:'KGE7',deuxmardis:'KGE1',deuxmagdalena:'KGE1',deuxfrancoisnieser:'WGN1',annegorges:'WGN9',deuxfoisjumeaux:'WGN16',anneleidinger:'ANNL1',schmittegel:'ANNL6',troisnoces:'LY27',marrainefaist:'SFA9',vingtjours:'SFA11',annavint:'VNT1',medaillevint:'VNT9',wakefield:'VNT6',deuxstanstead:'MLD11',tournerlapage:'FNY1',perefontaine:'FNY6',deuxbarbara:'FNY1',tonneliersheldon:'FNY4',sixkissel:'KMC22',deuxcolard:'KMC8',moncourt1906:'KMC17',filsdeweyer:'WYP20',deuxmarraines:'WYP21',deuxnocesfrederic:'WYP24',avrilschirman:'WYP27',croixmarieeve:'WYP28',placepere:'BIR66',nicolassheldon:'SHB27',cousinesoberdorf:'SVL1',annasuhm:'VWL33',freresoberdorf:'SHT9',boulangeriemalden:'JMS5',salemstreet:'MLD32',michiganjosephine:'JMS4',lignevingtsix:'LXR1',bergerxures:'LXR9',jardinhospice:'LVC3',vigneronrosieres:'LVC9',marrainepifer:'WYP37',troismarques:'WYP40',mariebarbe:'WYP44',martinschalbach:'WYP36',franciswilliam:'FWB1',francesanderson:'FWB3',agescure:'CTN1',helenasuhm:'SVL3',neufelise:'LHP3',deuxpagesessey:'ESO1',pensionnairerosieres:'RSV5',mariaber:'RSV13',troiscronvoisier:'RSP1',deuxsoeurslay:'VS80',enfantscivray:'BJO3',decretsbreyer:'BJO8',jeannecamon:'VEB1',cesarebenetti:'VEB4',quatremaisons:'MLD17',etudesmalden:'MSO5',marycasey:'MSO2',sagefemme:'VKS1',dixschirman:'VKS2',demiheure:'VKS9',christinawalter:'VKS7',deuxfreresuntereiner:'VKS22',marqueetienne:'VKS19',septdinan:'TFD5',saintbrandan:'TFD18',blinlatour:'RVP19',troisgraphies:'RVP17',fondeurrocroi:'RVP3',reneerevin:'RVP21',sixiememarraine:'SVL3',deuxpagesvingtdeux:'SUG5',janetassurances:'MTU1',delphineplage:'MTU3',meresmerlebach:'LMF75D',numeroleydinger:'LMF75A',tempete:'NYB7',augustboston:'NYB1',enfantsfalck:'MLD15',westernland:'MLD27',silverstreet:'MLD14',soeursmalden:'MLD17',mullermathieu:'PMH1',merchen:'GHM1',
    beninghamann:'GHM13',moulinhamann:'GHM62',gaspardfrison:'GHM77'
})){
  const [book,i]=passagesDirects[anchor];
  assert.equal(dossiers[book].sections[i][2][0],ref,anchor);
  if(dossiers[book].paths)assert(dossiers[book].paths.some(([,rows])=>rows.some(([n])=>n===i)),anchor);
}
// Le lot du 25 décembre 2026.
for (const [anchor,ref] of Object.entries({claudiusmuller:'MEG7',deuxbommersbach:'MEG5',ludwigferblantier:'SLA1',habitants1846:'SLA3',
    blesse1918:'VLW1',margueritewirig:'WRN1',waldwisse:'KLB1',dudweiler:'DUD1',franklin:'SMR1',clous1844:'VRN1'})){
  const [key,index]=passagesDirects[anchor];
  assert(dossiers[key].sections[index][2].includes(ref),anchor);
}
assert.equal(people[1115].father,people[1057].father);
for(const [alias,source] of [['dieuzemarie','DIE31'],['francoislaurent','DIE33'],['rolanddieuze','DIE41'],['jeanmariecreutzwald','CRE46']]){
  const [book,i]=passagesDirects[alias];
  assert(dossiers[book].sections[i][2].includes(source));
  for(const id of [14,15])assert(people[id].sources.includes(source));
}
assert(!dossiers.liliane.sections[9][1].includes('mort enfant'));
assert(people[14].sources.includes('GRM1') && !sources.GRM1.url);
assert(dossiers.journaux.sections[passagesDirects.garderepublicain[1]][2].includes('GRM1'));
assert(!people[14].sources.includes('GLZ1'));
assert.match(letters[50],/Sulzbach.*1\. September 1821/);
assert.match(letters[52],/15 février 1735.*626 071/);
assert.match(letters[51],/B 03\. 04\.3/);
// Les chiffres de juillet sont des secours prévus. Garder les bilans successifs séparés.
for(const [anchor,refs] of Object.entries({
  lampesreumaux:['PXR34','PXR35','PXR36','PXR37', 'ROL99586', 'ROL99580', 'ROL99579', 'ROL1925'], secourslehmann:['PXR38','PXR39','LMW18'],
  bilanreumaux:['PXR5','PXR7','PXR37','PXR39','EXN14'], herbertwalter:['PXR39','PXR18','PXR19'],
  deuxschnurr:['PXR39','PXR28'], zartlehmann:['PXR39','PXR6']
})){
  const [book,i]=passagesDirects[anchor];
  assert.equal(book,'parentsrose');
  for(const ref of refs)assert(dossiers[book].sections[i][2].includes(ref),anchor+' / '+ref);
}
// W13 est une seule photo. La vue de Delboy et la commande de mobilier sont des documents distincts.
for(const [anchor,refs] of Object.entries({
  classesaintebarbe:['ECO1','ECO2'], ecolesaintebarbe:['ECO3','EV1','EMV4','MIN4'],
  neufchateau:['YKM6'], volmoulins:['YKM21'], neveunicolas:['KUX5','KUX6','KUX86'],
  famillesjoeuf:['JTR18','JTR22','JTR23','JTR24','JTR25','JTR26','JTR27'], convoiannemasse:['JTR21','JTR23']
})){
  const [book,i]=passagesDirects[anchor];
  for(const ref of refs)assert(dossiers[book].sections[i][2].includes(ref),anchor+' / '+ref);
}
assert(sources.ECO3.url.endsWith('/d5d0vwbf94btr3k3/p10'));
assert(people[5].sources.includes('ECO3'));
assert(!dossiers.yvette.sections[2][1].includes('avant la scolarité'));
// Une même annonce peut paraître plusieurs fois. Conserver les références de chaque numéro.
for(const [anchor,refs] of Object.entries({
  offremairie:['PPM32','PPM33','PPM2','PPM40','PPM41'], voeuxwilly:['PPM6','PPM34'],
  deuxapprentis:['PPM8','PPM9','PPM35'], onzeferblantier:['PPM11','PPM36','PPM12'],
  piepervienne:['EV10','EV16','PIV1','PIV2']
})){
  const [book,i]=passagesDirects[anchor];
  for(const ref of refs)assert(dossiers[book].sections[i][2].includes(ref),anchor+' / '+ref);
}
// Les journaux identifient les lieux et les événements. Les parentés restent à vérifier.
for(const [anchor,refs] of Object.entries({
  quatrestoll:['CJT1','CJT2','CJT3','KTC20','KTC21','CF63'],
  leacourteau:['GEN36','LEA40','APC1','GEN37M','LIV16','PPI00'],
  genin:['GEN36','POU31','POU36','APC1','APC12','GEN37T','GEN37M','GEN37X','EG10', 'GCE1', 'GCE2', 'GCE3', 'GCE4', 'GCE5', 'GCE6', 'GCE7', 'GCE8', 'GCE9'],
  maquislasalle:['FFI52A','FFI52M','DEF2','FFI52G','FFI52S'], apolline1953:['CJA1','CJA2','CIV29G','CIV29P','CIN1996','CF4'], tombolafalck:['CJF1','CJF2','EVD1','STD1','GLZ1', 'DJB1', 'DJB2'], noeldieuze:['GRM8','GRM9'], polodieuze:['GRM11','GRM10','CPR9']
})){
  const [book,i]=passagesDirects[anchor];
  assert.equal(book,'crouvoisier');
  const dossier=dossiers[book];
  assert(dossier.paths.some(([,rows])=>rows.some(([n])=>n===i)),anchor);
  for(const ref of refs)assert(dossier.sections[i][2].includes(ref),anchor+' / '+ref);
}
// Les verriers de la Forêt-Noire et les trois récits Crouvoisier du 26 décembre 2026.
for (const [anchor,ref] of Object.entries({"hansschmid": "ROT1", "quatrefreres": "ROT1", "peterschmid": "ROT1", "samuelschmid": "ROT1", "grunwald1660": "VSO17", "entlebuch": "SGW2", "achat1759": "VSO4", "potasse": "VSO18", "amende1763": "VSO19", "antoinette": "VSO15", "mariageseugene": "VSO16", "mersey1833": "SMF1", "flandre1918": "ICR1", "woippy1927": "GDM1", "evade1928": "EVD1"})){
  const [key,index]=passagesDirects[anchor];
  assert(dossiers[key].sections[index][2].includes(ref),anchor);
  assert(dossiers[key].paths.some(([,rows])=>rows.some(([n])=>n===index)),anchor);
}
assert.equal(dossiers.verriers.sections.length,12);
// Les soldats retrouvés dans les listes de pertes allemandes.
for (const [anchor,ref] of Object.entries({"neuvechapelle1914": "VLW3", "hostenbach1918": "VLW6", "mangsoldats": "VLW7", "josefberinger": "VLW10", "augustthiry": "VLW15", "cousinsrosselange": "VLW13", "dorchesterhewener": "ICR10", "alfredsaintrambert": "ICR4", "ernestcambrai": "ICR7"})){
  const [key,index]=passagesDirects[anchor];
  assert(dossiers[key].sections[index][2].includes(ref),anchor);
  assert(dossiers[key].paths.some(([,rows])=>rows.some(([n])=>n===index)),anchor);
}
assert.equal(people[392].mother,785);
assert.equal(people[392].birth,'');
for(const ref of ['BXF7','BXF8','BXF9','BXF10']){
  assert(people[392].sources.includes(ref));
  assert(dossiers.originesleydinger.sections[passagesDirects.bubenbach[1]][2].includes(ref));
}
assert.equal(people[25088].death,'BEF 1583');
const numbers = new Set(requests.map(r=>r[0]));
assert.equal(numbers.size, requests.length);
assert.equal(numbers.size, letters.length);
for(const [i] of requests) assert(letters[i]?.trim(), 'Lettre '+i);
assert.match(letters[49],/29 avril 1815.*31 juillet 1860/);
assert(dossiers.muller.letters.includes(49));
assert(dossiers.muller.sections[passagesDirects.matriculemuller[1]][2].includes('PMH1'));
assert.match(letters[26],/mariage n° 29/);
assert.match(sources.BR31.title,/mariages de .*Paul/);
assert.equal(people[164].father,328);
assert.equal(people[165].mother,331);
assert(people[329].saar && people[329].breyer);
for(const [key,ref] of Object.entries({merkercongres:'MFX6',ailesfrancfort:'MFF1',dossard607:'MFF10',horlogercorbeil:'CBL9',couturierebolay:'CBL22',gardebarriere:'TEIL2',septsemaines:'TEIL4',louisadinan:'GAT2',maykemper:'MYT9',detroit:'MYU1',eauclaire:'MYB7',muzy:'AVC31',onzeaout:'AVT2',hackenspiel:'YIL8',cartegoettelborn:'YIL32',soeurslimbach:'LIMB308',nocesdecembre:'YIL10',noceseva:'YIL2',boisgresaubach:'LIMB399',bergerzenner:'HVS21',ecolesholzsulzbach:'YIL30'})){
 const [book,index]=passagesDirects[key];
 assert.equal(book,'sarre');
 assert(dossiers[book].sections[index][2].includes(ref));
 assert(dossiers[book].paths.some(([,rows])=>rows.some(([i])=>i===index)));
}
assert(dossiers.sarre.sections[passagesDirects.bernardi[1]][2].includes('KONF15'));
assert.match(letters[36],/Holz.*Heusweiler/);
assert.match(letters[37],/Johann Sebastian und Johann Peter/);
assert.match(letters[38],/Juliette Breyer.*3 juillet 2008/);
assert(dossiers.originesbreyer.sections[passagesDirects.mereyvette[1]][2].includes('YFF1'));
assert(dossiers.fratries.sections[passagesDirects.ireneforbach[1]][2].includes('IRF2'));
assert.match(letters[33],/18\. Januar 1882/);
assert.match(letters[34],/29\. September 1883/);
assert.match(letters[35],/Güchenbach/);
for (const [anchor,ref] of Object.entries({frereswalter:'BGE1',billian:'BGE2',armbruster:'BGE4',annamariaspaeth:'BGE13',deces1823:'BGE22',benedikt:'BGE24',johannwalter:'BWJ1',haigerach:'BWJ9',deuxtheresia:'BWJ3',antonwalter:'BWJ10',suhm:'BWJ12',troisregistres:'PUM1',livreschwarzenholz:'SWM2'})) {
  const [key,section]=passagesDirects[anchor];
  assert(dossiers[key].sections[section][2].includes(ref),anchor);
}
assert.match(letters[32],/Wallerchen.*14 avril 1905/);
assert.match(sources.BRX6.url,/wucher-marianne/);
assert.match(letters[31],/1675 W.*médaille/);
assert.match(sources.LY96.url,/404$/);
assert.match(sources.LY97.url,/412$/);
assert.match(letters[30],/1788.*Emma Louise Marie/);
assert.match(letters[29],/Berghaupten.*1905.*1908/);
assert(dossiers.parentsrose.sections[passagesDirects.mariagelouise[1]][2].includes('FLP2'));
assert.match(letters[18],/Wilhelm Breyer.*Hamborn/);
assert.match(letters[19],/BB\/11\/9444.*15270 X 26/);
for(const [route,[key,i]] of Object.entries(passagesDirects)){
  assert(!Object.hasOwn(dossiers,route) && dossiers[key]?.sections[i],route);
}
assert.equal(Object.values(passagesDirects).filter(([key])=>key==='pfeiffer').length,dossiers.pfeiffer.sections.length);
assert.equal(passagesDirects.jumeaux[0],'siersthal');
assert.equal(passagesDirects.jumeauxpfeiffer[0],'pfeiffer');
const covered=new Set([...dossiers.originesbreyer.ids,...dossiers.bonhomme.ids,...dossiers.siersthal.ids,...dossiers.sarre.ids]);
const breyer=Object.values(people).filter(p=>p.breyer);
assert(breyer.every(p=>covered.has(p.id)));
assert(dossiers.originesbreyer.warning.includes(breyer.length+' fiches'));
// An ancestor can be reached from siblings in different generations.
function lengths(n,goal){
 if(!n)return [];
 if(n===goal)return [1];
 const p=people[n];
 return [...lengths(p.father,goal),...lengths(p.mother,goal)].map(k=>k+1);
}
for(const n of [2700,2701])assert.deepEqual(lengths(5,n).sort((a,b)=>a-b),[10,11]);
for(const n of [22192,22193])assert.deepEqual(lengths(5,n).sort((a,b)=>a-b),[13,13,13,14]);
assert.deepEqual(lengths(5,88770).sort((a,b)=>a-b),[15,15,15,16]);
assert.equal(people[5378].father,people[2764].father);
assert.equal(people[5378].mother,people[2764].mother);
assert.deepEqual(lengths(5,5528).sort((a,b)=>a-b),[11,11,12,12]);
assert.equal(people[10759].mother,null);
assert.equal(people[21516].mother,null);
assert.equal(people[86071].mother,null);
assert.equal(people[5823].surname,'');
assert(dossiers.sarre.sections[passagesDirects.prebietschied[1]][2].includes('YRMOBH'));
assert(dossiers.originesbreyer.sections[passagesDirects.meunierjuncker[1]][2].includes('YRSAND7'));
assert.equal(people[2774].mother,null);
// Les dates des relevés Gretz et Kurtz ne sont pas conciliées.
assert.equal(people[2778].father,5556);
assert.equal(people[2778].mother,5557);
assert.equal(people[5556].father,11112);
assert.equal(people[5556].mother,11113);
for(const id of [5556,5557,11112,11113]){
 assert(people[id].saar && people[id].breyer);
 assert.equal(people[id].birth,'');
}
assert.equal(people[5557].father,null);
assert.equal(people[5557].mother,null);
assert.equal(people[2779].father,null);
assert.equal(people[11123].surname,'');
assert.equal(people[204].birth,'');
assert.equal(people[205].birth,'');
assert.equal(people[1649].given,'');
assert.equal(people[1390].father,2780);
assert.equal(people[2780].father,5560);
assert(dossiers.originesleydinger.sections[passagesDirects.instituteurweis[1]][2].includes('RSRT544'));
assert(dossiers.sarre.sections[passagesDirects.troisklicker[1]][2].includes('RSRP68'));
assert.equal(people[44385].given,'');
assert.equal(people[2704].baptism,'avril 1640');
assert.equal(sources.MNG68.url,'');
assert(dossiers.sarre.sections[passagesDirects.umhausen[1]][2].includes('MNG68'));
for(const n of [1352,2704,2705,5408,5409])assert(people[n].sources.includes('MNG68'));
assert(!people[2704].birth);
for(const [anchor,source] of Object.entries({umhausen:'SFT68',santer:'SFT241',ensdorf:'SFR1',werbeln:'SFW1',deuxmang:'SFW2',nocesmang:'SFJEL',fratriejosephine:'SF4091'})) {
  assert(dossiers.sarre.sections[passagesDirects[anchor][1]][2].includes(source));
}
assert(dossiers.sarre.sections[passagesDirects.pecheurs[1]][2].includes('SFVOL'));
assert.deepEqual(lengths(5,1338),[9,9]);
assert.equal(people[669].father,people[671].father);
assert.equal(people[334].baptism,'28 avril 1709');
assert(dossiers.sarre.sections[passagesDirects.soeursmetzen[1]][2].includes('THAL281'));
assert.deepEqual(lengths(5,88512).sort((a,b)=>a-b),[15,15,16]);
assert.deepEqual(lengths(5,1383).sort((a,b)=>a-b),[9,9,10]);
assert.deepEqual(lengths(5,700).sort((a,b)=>a-b),[8,9]);
for(const shared of [2944,2945,2950,2951])assert.deepEqual(lengths(184,shared),[5,5]);
for(const id of [6000,6001,6002,6003])assert.equal(lengths(23,id).length,2);
assert.equal(people[188].birth,'4 FEB 1790');
assert.equal(people[377].death,'25 NOV 1814');
assert.equal(people[754].epAssumed,true);
assert.equal(lengths(5,6032)[0],11);
assert.equal(people[46].birth,'25 OCT 1839');
assert.equal(people[23].wedding,'14 novembre 1871 à Eschwiller (Bas-Rhin)');
assert(dossiers.originesbreyer.sections[passagesDirects.eschwiller[1]][2].includes('ESC1'));
assert.equal(people[173].birth,'5 DEC 1777');
assert.equal(people[709].wedding,'17 mai 1713 à Volmunster');
assert(!people[709].birth && people[709].baptism==='17 mai 1714');
assert(!people[11064].mother);
assert.equal(dossiers.sarre.sections[passagesDirects.lengefeld[1]][0].includes('1482'),true);
const leydinger=Object.values(people).filter(p=>p.leydinger||p.walter);
assert(leydinger.every(p=>dossiers.originesleydinger.ids.includes(p.id)));
assert.equal(Math.max(...leydinger.map(p=>p.generation))-people[6].generation+1,15);
assert.deepEqual(lengths(5,22080).sort((a,b)=>a-b),[13,14]);
assert.deepEqual(lengths(6,22080),[14]);
assert(people[44162].leydinger && people[44162].breyer);
assert.equal(people[5522].father,null);
assert.equal(people[105304].father,null);
assert.equal(people[25].wedding,'18 janvier 1882 à Saarwellingen (Sarre)');
assert.equal(people[51].birth,'13 AUG 1859');
assert.match(people[51].note,/13 août.*5 août/);
assert.match(letters[33],/13\. August 1859/);
assert.equal(people[101].given,'Elisabeth');
assert(!people[101].birth&&people[101].sources.includes('SM1831'));
for(const id of [50,101])assert(people[id].sources.includes('SM1858'));
for(const [slug,refs] of [['livremohr',['SM1858','SM18821','RIE2']],['mohrwolf',['SM1831','SM1858','SM18821','KBT382']]]){
 const [book,index]=passagesDirects[slug];
 for(const ref of refs)assert(dossiers[book].sections[index][2].includes(ref));
}
assert.equal(people[50].mother,101);
assert.equal(people[50].father,null);
for(const id of [50,51,101,102,103])assert(people[id].sources.includes('SM18821'));
for(const n of [1,2])assert(sources['SM1882'+n].url.endsWith(images['mohr1882-'+n]));
assert(existsSync(new URL('assets/actes/saarwellingen-1882-4.pdf',base)));
assert.equal(people[206].death,'JUN 1866');
for(const [slug,ref] of Object.entries({livremohr:'CGPM57',annemohrparis:'MZMPARIS',anneweissgeneration:'MZM1859',deuxjohannweis:'TWZ966027',maasweis:'TWZ966035',antoniabartosch:'TWZP60',troisfoyersweis:'TWZ966028',foyerweis:'WZ102'})){
  const [book,i]=passagesDirects[slug];
  assert(dossiers[book].sections[i][2].includes(ref),slug);
}
assert.equal(people[2772].bp,'');
assert.equal(people[6580].death,'BET 27 JUN 1688 AND 9 OCT 1694');
assert.equal(people[3290].wedding,'avant 1683');
for(const anchor of ['heritagebuch','veuveschlang','annacett']){
  const [book,i]=passagesDirects[anchor];
  assert(dossiers[book].sections[i][2].includes('BZTHE'));
}
assert.equal(sosaNumbers(22080),'22080, 44368, 52648');
assert.equal(sosaNumbers(44162),'44162, 88738, 105298');
assert.equal(personBySosa.get('52648'),22080);
assert.equal(personBySosa.get('5546'),2760);
for(const p of Object.values(people))assert.equal(personBySosa.get(String(p.id)),p.id);
// Une même fiche peut figurer dans plusieurs branches. La navigation doit rester sur le trajet demandé.
for(const [number,id] of personBySosa){
  const n=Number(number);
  assert.equal(sosaFor(id,n),n);
  let side=n;
  while(side>7)side=Math.floor(side/2);
  assert.equal(sideOf(n),side);
  if(n===1)continue;
  const child=personBySosa.get(String(Math.floor(n/2)));
  assert.equal(sosaFor(child,n),Math.floor(n/2));
  assert.equal(sosaFor(id,Math.floor(n/2)),n);
  assert.equal(people[child][n%2?'mother':'father'],id);
}
assert(dossiers.sarre.sections[passagesDirects.bietschied[1]][2].includes('KBKGP'));
assert(dossiers.originesleydinger.sections[passagesDirects.gageschlang[1]][2].includes('KB6581'));
for (const n of [10,12,13]) {
  const p=people[n];
  assert(people[p.father].child===n && people[p.mother].child===n);
}
// Les scripts partagent le même espace de noms : un nom déclaré deux fois bloque la page.
{
  const files=[...read('index.html').matchAll(/<script src="([^"]+)"/g)].map(m=>m[1]).filter(f=>!f.includes('three'));
  new Script(files.map(read).join('\n;'));
}
// Le site ne mentionne jamais l'IA, à la demande de la famille.
for(const file of ['index.html','site.webmanifest','data.js','images.js','icons.js','main.js','fan.js','threeview.js','pages.js','branches.js','archive.js','proches.js','familles.js','descent.js','events.js','route.js']){
  const found=read(file).match(/.{0,60}(?:\bIA\b|\bAI\b|intelligence artificielle|ImageGen|ChatGPT|OpenAI|Midjourney|DALL-E|\bCodex\b|\bClaude (?:Code|AI)\b).{0,40}/);
  assert(!found, file+' mentionne l’IA : '+found?.[0]);
}
assert.equal(jobs[17][0],'Verrerie');
for(const [key,path] of Object.entries(images)){
  assert(path.startsWith('assets/') && !path.includes('..') && existsSync(new URL(path,base)), key);
}
assert.deepEqual([...albumOrder].sort((a,b)=>a-b),Array.from({length:gallery.length},(_,i)=>i));
for(const [key,,id,,info,code='D2'] of gallery){
  assert(images[key] && people[id] && (info||sources[code]),key);
}
for(const [title,illustration,ids,,refs=[]] of jobs){
  if(illustration!==null) assert(images['metier-'+(illustration<0?13:illustration)], title);
  ids.forEach(id=>assert(people[id], title+' '+id));
  refs.forEach(ref=>assert(sources[ref], ref));
}
const lines=['# Histoires et parentés', '',
  'Ces récits complètent les fiches de l’arbre. Les numéros Sosa concernent les ascendants des quatre enfants de Gérard et Chantal. Les frères et sœurs des ascendants sont présentés avec leur famille. Les filiations présumées sont signalées dans l’arbre et les dossiers.', '',
  '[Ouvrir les dossiers sur Racines](https://racines.pieper.fr/#dossiers) · [Le sauvetage de Lucien](https://racines.pieper.fr/#lucien) · [Consulter l’index des sources](../SOURCES.md) · [Registres et crédits de recherche](Registres-2027-01-02.md)', ''];
let passages=0;
for(const [key,d] of Object.entries(dossiers)){
  assert(/^[a-z]+$/.test(key));
  d.ids.forEach(id=>assert(people[id],key+' '+id));
  d.letters.forEach(i=>assert(numbers.has(i),key+' '+i));
  for (const [label,rows] of d.paths||[]){
    assert(label && rows.length>=2, key);
    for (const [i,relation] of rows) assert(Number.isInteger(i) && d.sections[i] && relation, key+' '+i);
  }
  lines.push('## ['+d.title+'](https://racines.pieper.fr/#'+key+')','', d.subtitle,'');
  if(d.research) lines.push('**Parenté à vérifier.** '+(d.warning||'Les rapprochements proposés restent distincts des liens établis.'), '');
  else if(d.ids.some(id=>people[id].hyp)) lines.push('Le rattachement de cette famille à Liliane Crouvoisier reste à confirmer.', '');
  for(const [label,body,refs,photos=[]] of d.sections){
    assert(label && body && refs.length, key);
    photos.forEach(i=>assert(gallery[i],key+' '+i));
    const links=refs.map(code=>{
      const source=sources[code];
      assert(source, key+' '+code);
      assert(!source.url || /^https?:\/\/(?!mail\.)/.test(source.url), code);
      return source.url?'['+code+']('+source.url+')':code;
    });
    lines.push('### '+label,'',body,'','Sources · '+links.join(' · '),'');
    if(key==='civray' && d.sections[passagesDirects.evacues[1]][0]===label){
      assert.equal(evacMatches('Leydinger').length,4);
      assert.equal(evacMatches('22 W 121').length,2);
      assert.equal(evacMatches('jousse walter').length,3);
      assert.equal(evacMatches('jean schmitt civray').length,3);
      assert.equal(evacMatches('1944 pister').length,2);
      assert.equal(new Set(evacuation.map(row=>row[1])).size,31);
      assert.equal(new Set(evacuation.map(row=>row[0].split(' ')[0])).size,32);
      assert.equal(evacuation.length,166);
      assert.equal(evacMatches('mundanjohl saint-romain')[0][3],116);
      assert.equal(evacMatches('metzinger').length,11);
      assert.equal(evacMatches('schneider savigne').length,4);
      lines.push('| Nom | Origine | Accueil | Carton | Répertoire |','| --- | --- | --- | --- | --- |');
      for(const [who,where,from,box,k,note] of evacuation){
        assert(sources[k].url.includes('22W_liste_') && Number(evacPage(k))>0);
        const link='['+evacPeriod(k)+' · p. '+evacPage(k)+']('+sources[k].url+')';
        lines.push('| '+[who+(note?' · '+note:''),from,where,'22 W '+box,link].join(' | ')+' |');
      }
      lines.push('');
    }
    passages++;
  }
}
const md=lines.join('\n');
const path=new URL('../archives/Familles.md', import.meta.url);
if(process.argv.includes('--check')) assert(readFileSync(path,'utf8')===md,'Relancer node scripts/dossiers.mjs');
else writeFileSync(path,md);
console.log(Object.keys(dossiers).length,'dossiers,',passages,'passages,',gallery.length,'photos,',jobs.length,'métiers,',letters.length,'courriers.');
