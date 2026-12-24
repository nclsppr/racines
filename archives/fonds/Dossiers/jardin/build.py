from pathlib import Path
import base64, json,re,html
from geo import geo
def uri(f,t):return 'data:'+t+';base64,'+base64.b64encode(Path(f).read_bytes()).decode()
def read(f):return Path(f).read_text()
doc=json.loads(read('../data.json'));P=doc['people'];S=doc['sources']
def cite(ids,k,t,url=''):
 S[k]=dict(title=t,url=url)
 for n in ids:P[str(n)]['sources'].append(k)
def add(n,note):P[str(n)]['note']=(P[str(n)]['note']+' '+note).strip()
def link(num,url):S[num]['url']=url
for n,s in zip('IGH',['breyer-marguerite/c2bd9a6f769c4399ade4dd0b4bdc4189','pieper-gerard/723603985c584c4ca5f65e83b6c13a33','pieper-friederic/a8a7f83a709445f88c6e213e1881e862']):
 link(n,'https://www.libramemoria.com/defunts/'+s);S[n]['title']+=' • via Libra Memoria'
cite([6],'R1','Le Républicain Lorrain • Les emmurés de Merlebach en 1962, reportage photo, 21 février 2015','https://www.republicain-lorrain.fr/actualite/2015/02/21/drame-minier-au-denouement-heureux-les-emmures-de-merlebach-en-1962')
cite([6],'R2','Témoignage de Nicolas • Identification de son grand-père comme le mineur secouru avec René Pfeiffer en 1962')
cite([6],'R3','Le Républicain Lorrain • M. Lucien Leydinger, 4 février 2022','https://www.republicain-lorrain.fr/societe/2022/02/04/m-lucien-leydinger')
cite([4,5,8,9],'D2','Famille • Photographies et légendes des fichiers Word du 21 décembre 2014',S['D']['url'])
add(5,'Les documents familiaux la citent à l’école Sainte-Barbe et lors de la communion du 9 juin 1941 à Merlebach.')
add(6,'En 1962, Lucien et René Pfeiffer sont secourus à la mine de Merlebach. Nicolas a confirmé l’identité de son grand-père.')
cite([4],'P10','Geneanet • André Thomas, Frédéric Guillaume dit Willy Pieper','https://gw.geneanet.org/anthomas?lang=fr&n=pieper&p=frederic+guillaume+dit+willy')
add(4,'André Thomas le dit plombier et commerçant. Métier à confirmer.')
cite([32,64,65],'P11','Archion • Lenzen, baptêmes 1763–1793, cote 24139/1 et registre général 24138. Catalogue consulté, images sur abonnement.','https://www.archion.de/de/alle-archive/berlin-/-brandenburg/landeskirchliches-archiv-der-evangelischen-kirche-berlin-brandenburg-schlesische-oberlausitz/kirchenkreis-perleberg-wittenberge/lenzen')
add(32,'Les deux dates proposées sont couvertes par le registre des baptêmes de Lenzen, cote 24139/1. La table nominative est lacunaire. Vérifier les pages de janvier et de juin, puis les comparer au mariage de 1820.')
cite([64],'P12','Geneanet • sichel57, Christian Pieper','https://gw.geneanet.org/sichel57?lang=en&n=pieper&p=christian')
add(64,'Un arbre le donne cordonnier et originaire de Lenzen. À vérifier.')
for i,site in enumerate(['laureu','sichel57']): cite([65],'P'+str(i+13),'Geneanet • '+site+', Elisabeth Köhn','https://gw.geneanet.org/'+site+'?lang=en&n=kohn&p=elisabeth')
add(65,'Deux arbres proposent Rheinsberg, dans le Brandebourg, comme lieu de naissance. Aucun acte vérifié.')
cite([34,35],'P15','Geneanet • Rupp, piste Claude Alexandre Müller et Marie Catherine Egless','https://gw.geneanet.org/hrupp1?lang=en&n=muller&p=claude+alexandre')
for n in [34,35]:add(n,'Piste distincte chez Rupp, Claude Alexandre Müller, né en 1777, et Marie Catherine Egless, mariés en 1821. Contrôler la naissance de leur fille présumée Anna Maria à Sarrelouis vers 1825 avant tout rapprochement.')
add(56,'La naissance indiquée précède de quatre ans le mariage attribué aux parents. Chercher une reconnaissance dans les deux actes.')
add(2537,'Les années proposées correspondent à un âge inhabituel, environ 105 ans. Vérifier les actes et les homonymies.')
for n in [2360,1084]:add(n,'Deux Nicolas Metzinger sont dits morts en 1675. Les deux fiches restent distinctes.')
P['7']['wedding']='21 ou 22 mai 1923 à Riedseltz (Bas-Rhin)'
for p in P.values():p['sources']=list(dict.fromkeys(p['sources']))
if Path('plus.py').exists():exec(read('plus.py'))
doc.update(geo(P))
m=read('../../Demandes-restantes.txt')
def model(begin):
 t=m[m.index(begin):].split('Nicolas Pieper')[0]+'Nicolas Pieper'
 return t+'\n'+('[Postanschrift]' if 'Betreff' in t else '[Adresse postale]')
doc['letters']=[model(a) for a in ['Objet — Copie intégrale de l’acte de décès n° 379','Objet — Actes de naissance','Objet — Vérification','Objet — Mariage Pieper','Betreff — Geburt','Objet — Registres','Objet — Recherche dans','Objet — Copie intégrale de l’acte de décès n° 375']]
doc['letters'].append("""Objet — Acte de naissance de Marguerite Yvette Breyer, 30 janvier 1928

Madame, Monsieur,

Je recherche la copie intégrale de l’acte de naissance de ma grand-mère Marguerite Yvette Breyer, née le 30 janvier 1928. Le fichier des décès de l’Insee cite Freyming-Merlebach. Pourriez-vous vérifier les registres des deux anciennes communes, Freyming et Merlebach, et m’indiquer comment obtenir l’acte comportant les noms des parents et les mentions marginales ?

Merci de me signaler tout justificatif requis.

Bien cordialement,
Nicolas Pieper
[Adresse postale]""")
doc['letters'].append("""Betreff — Kirchenbücher Lenzen (Elbe), Taufe 1793, Signatur 24139/1

Sehr geehrte Damen und Herren,

ich suche einen Taufeintrag für Johann Joachim Friedrich Balthasar Pieper (auch Friderich Baltazar), vermutlich in Lenzen (Elbe). Als Geburtsdatum werden der 6. Januar oder der 6. Juni 1793 genannt. Die vermuteten Eltern sind Christian Pieper und Elisabeth Köhn.

Könnten Sie mir bitte mitteilen, ob sich in den Kirchenbüchern 24139/1 oder 24138 ein passender Eintrag findet und wie ich eine Kopie mit den Angaben zu Eltern und Paten erhalten kann? Falls Kosten entstehen, bitte ich um vorherige Rücksprache.

Mit freundlichen Grüßen
Nicolas Pieper
[Postanschrift]""")
def encode(d):return json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
fonts=''.join('@font-face{font-family:'+fam+';font-style:'+style+';font-weight:'+str(weight)+';src:url('+uri(f'f{i}.woff2','font/woff2')+') format("woff2");font-display:swap}' for i,fam,style,weight in [(1,'DM','normal',400),(2,'DM','normal',500),(3,'DM','normal',600),(5,'NR','italic',400),(7,'NR','normal',400),(8,'NR','normal',500),(9,'NR','normal',600)])
photos={p.stem[5:]:uri(p,'image/jpeg') for p in Path('.').glob('photo*.jpeg')}
photos['mine']=uri(next(Path('.').glob('exec-4b1*.webp')),'image/webp')
photos.update({f.stem:uri(f,'image/webp') for f in Path('public/assets').glob('metier-*.webp')})
credits='\n\n'.join(read(f) for f in ['three.license','newsreader.license','dmsans.license'])
js='\n'.join(read(f) for f in ['main.js','fan.js','threeview.js','pages.js','archive.js','events.js'])
site=read('index.html').replace('%%CSS%%',fonts+read('style.css')+read('layout.css')).replace('%%ILL%%',uri(next(Path('.').glob('exec-4b4*.webp')),'image/webp')).replace('%%CREDITS%%',html.escape(credits)).replace('%%THREE%%',read('three.min.js')).replace('%%DONNEES%%',encode(doc)).replace('%%PHOTOS%%',encode(photos)).replace('%%APP%%',js)
Path('../../Racines-Pieper.html').write_text(site)
Path('base.json').write_text(encode({k:doc[k] for k in ['people','sources']}))
print(len(site),len(P),len(S))
