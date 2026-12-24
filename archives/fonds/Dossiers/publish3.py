from pathlib import Path
import json
from make3 import *
t=Path('template.html').read_text()
t=t.replace('Vers 1530','Les lignées')
t=t.replace("if(old)get('old').dataset.id=old.id;else get('old').hidden=true;", """get('old').onclick=()=>{
 const tours=[[4,'Pieper et Müller','Sarrelouis et la Sarre'],[16912,'Bommersbach','Vers 1510 · hypothèse'],[20116,'Muller, Dorr et Manck','Vers 1530 · hypothèse'],[77,'Dor et Kieffer','Hestroff et Freistroff'],[5,'Breyer','Parents à identifier'],[6,'Leydinger et Walter','Filiation · acte n° 64'],[7,'Crouvoisier','Parents proposés'],[15,'Hübsch et Stübel','Riedseltz en Alsace'],[116032,'Hinzelin','Vers 1520 · hypothèse'],[116038,'Rinier','Vers 1520 · hypothèse']];
 show('Explorer les lignées','<p>Les premières générations sont recoupées avec les documents de famille. Les filiations proposées par les arbres en ligne restent à vérifier.</p><div class="items">'+tours.map(([id,n,title])=>'<button class="item" data-id="'+id+'"><span>'+n+'</span><span>'+title+'</span></button>').join('')+'</div>');
};""")
t=t.replace("Rechercher les parents de Chantal","Vérifier la branche maternelle").replace("if(type==='mother')show", "if(type==='mother')show")
t=t[:t.index(" if(type==='mother')show")]+""" if(type==='mother')show('La famille de Chantal','<p>Nicolas a identifié Lucien Armand Leydinger et Liliane Crouvoisier. L’acte de décès de Lucien confirme le nom complet de son épouse, Liliane Marguerite Crouvoisier.</p><p><strong>Lucien</strong> · L’acte n° 64 nomme son père Émile Pierre Leydinger et sa mère Rose Walter. La naissance de Lucien, le 30 août 1936 à Merlebach, pourrait apporter des précisions sur ses parents.</p><p><strong>Liliane</strong> · Vérifier les noms de Joseph Jean Baptiste Crouvoisier et Élise Hubsch sur son acte de naissance ou sur son acte de mariage avec Lucien. La mention de son frère Sylvain provient du souvenir de Nicolas.</p><p>'+link(S.L9.url,'Copie intégrale du décès de Lucien · Gmail')+'</p>');
"""+t[t.index(" else show('Poursuivre"):]
t=t.replace("'+role+'</span>","'+role+(p?.hyp?' · piste':'')+'</span>")
t=t.replace("esc(life(p)):mater?", "esc(life(p)):mater?")
t=t.replace(" (data.length?", """ (p.hyp?'<p style="color:var(--rust)"><strong>Piste maternelle à vérifier.</strong> Le lien de Liliane avec les parents proposés par Geneanet reste à confirmer par un acte.</p>':p.online?'<p style="color:var(--rust)">Filiation proposée par un arbre publié. Acte original à vérifier.</p>':'')+
 (data.length?""")
t=t.replace("const shortcut=p.id===1?","const shortcut=[1,3,6,7].includes(p.id)?")
t=t.replace("data-help=\"mother\">Vérifier la branche maternelle","data-help=\"mother\">Vérifier la branche maternelle")
t=t.replace("const name=p=>", "const name=p=>").replace("if(!P[id])return;", "if(!P[id])return;")
t=t.replace("lang=\"fr\"","lang=\"fr\"").replace(':root{',':root{--rust:#8b4123;')
t=t.replace("const yrs=d=>d?", "const yrs=d=>d?.startsWith('entre ')?d:d?")
t=t.replace("placeholder=\"Nom, prénom, lieu ou numéro Sosa\"", "placeholder=\"Nom, prénom, lieu ou numéro Sosa\"")
t=t.replace("const hits=list.filter(p=>", "const hits=list.filter(p=>")
t=t.replace('<div class="detail">','<div class="detail">')
t=t.replace('Dates inconnues','Dates inconnues').replace("p.died?'† '+yrs(p.died):'Dates inconnues'", "p.died?'† '+yrs(p.died):[12,13].includes(p.id)?'Décès mentionné en 2022':'Dates inconnues'")
Path('../Arbre-Pieper-Leydinger-Walter.html').write_text(t.replace('__DATA__',Path('data.json').read_text()))
