import json
d=json.load(open('../data.json'));P={};S={}
def src(n,t,path):
 S['SR'+str(n)]={'title':'Geneanet • Hans-Martin Rupp, '+t,'url':'https://gw.geneanet.org/hrupp1?lang=en&n='+path.replace('/','&p=')}
src(1,'Gertrud Bommersbach','bommersbach/gertrud')
src(2,'Bernhard Bommersbach, FB Ensdorf 40 et Lisdorf 390','bommersbach/bernhard')
src(3,'Anna Entgen Krämer, FB Lisdorf 390','kramer/anna+entgen')
src(4,'Heinrich Krämer, OFB Lisdorf 1753','kramer/heinrich')
src(5,'Margaretha Küffer, FB Lisdorf 1753','kuffer/margaretha')
src(6,'Clesgen Krämer, FB Lisdorf 1751','kramer/clesgen')
src(7,'Els Küffer, FB Lisdorf 1751','kuffer/els')
src(8,'Gertrud Schmidt, FB Lisdorf 389','schmidt&oc=4/gertrud')
src(9,'Mayeten Breinings','breinings/mayeten')
src(10,'Gersten Breunings, FB Ensdorf 54','breunings/gersten')
src(11,'Brunnick von Ensdorf, FB Ensdorf 50','von+ensdorf/brunnick')
src(12,'Guerst von Ensdorf, FB Altforweiler 413','von+ensdorf/guerst')
src(13,'Gerstlis von Ensdorf, renvoi à FamilySearch GM6G-PFJ','von+ensdorf&oc=1/gerstlis')
def modify(i,s,n):
 p=d['people'][str(i)].copy(); p['sources']=p['sources']+['SR'+str(s)];p['note']=(p['note']+' '+n).strip(); P[i]=p
modify(1057,1,'Hans-Martin Rupp donne les mêmes parents, avec un époux Peter Jakob Michel mort en 1700. Date et identité à contrôler.')
modify(2114,2,'Rupp propose une naissance vers 1600 au moulin de Bommersbach et un décès vers 1664 à Ensdorf. Il le décrit comme assesseur de justice.')
modify(2115,3,'Aussi Krämer. Rupp propose une naissance vers 1610 à Lisdorf et un mariage religieux vers 1630.')
modify(4229,8,'Meunière, née à Ensdorf et décédée à Bous selon Rupp.')
def year(x):
 return x.replace('ABT','vers').replace('AFT','après')
def person(i,g,n,s,b='',d='',l='',m='',nt=''):
 P[i]=dict(id=i,child=i//2,generation=i.bit_length(),given=g,surname=n,birth=b,death=d,born=year(b),died=year(d),bp=l,dp=m,branch='grand-père paternel',wedding='',sources=['SR'+str(s)],online=True,note=('Piste de l’arbre Rupp à vérifier. '+nt).strip())
L='Lisdorf (Sarre)'; E='Ensdorf (Sarre)'
person(4230,'Heinrich','KRÄMER',4,'ABT 1580','AFT 1643',L,L,'Meier et Hochgerichtsmeier selon Rupp.')
person(4231,'Margaretha','KÜFFER',5,'ABT 1580')
person(8460,'Clesgen','KRÄMER',6,'ABT 1550','',L)
person(8461,'Els','KÜFFER',7,'ABT 1555','',L)
person(16920,'Hansen','KRÄMER',6)
person(16921,'Helena','HEẞHAMMEL',6)
person(16922,'Michel Claus','KÜFFER',7)
person(33840,'Theobald','MOSELANUS',6,nt='Dit Kremer.')
person(33841,'Helena','KRÄMER',6)
person(33842,'Augustin','HEẞHAMMEL',6)
person(33843,'Elisa','',6,nt='Nom inconnu.')
person(33844,'Michael','KÜFFER',7)
person(33845,'','MARGENS',7,nt='Prénom inconnu.')
person(8458,'Heinrich','SCHMIDT',8)
person(8459,'Mayeten','BREININGS',9,'ABT 1550','1620',nt='Le mariage donné vers 1560 impliquerait un âge d’environ dix ans. Chronologie incohérente, toutes les filiations antérieures dépendent de ce lien.')
person(16918,'Gersten','BREUNINGS',10,'1515','1600',nt='Tonnelier, aussi appelé Gerst von Ensdorf. Filiation incertaine via Mayeten.')
person(33836,'Brunnick','VON ENSDORF',11,'ABT 1465','AFT 1534',E,E,'Aussi appelé Brunigh Groß. Rupp rapporte l’achat d’une maison et d’une ferme en 1534. Filiation incertaine via Mayeten.')
person(33837,'Anna','',11,nt='Nom inconnu. Filiation incertaine via Mayeten.')
person(67672,'Guerst','VON ENSDORF',12,'ABT 1430',nt='Domicilié à Ensdorf selon Rupp. Filiation incertaine via Mayeten.')
person(135344,'Gerstlis','VON ENSDORF',13,'ABT 1410','',E,nt='Piste fragile. Rupp indique 1410 sans acte et renvoie à la fiche collaborative FamilySearch GM6G-PFJ. Un homonyme serait né vers 1455. Chronologie à vérifier dès Mayeten Breinings.')
for i,p in P.items():
 assert i//2 in P or str(i//2) in d['people']
 p['father']=i*2 if i*2 in P else p.get('father')
 p['mother']=i*2+1 if i*2+1 in P else p.get('mother')
for i in [8459,16918,33836,33837,67672,135344]:P[i]['fragile']=True
json.dump({'people':P,'sources':S},open('ajouts.json','w'),ensure_ascii=False,indent=2)
print(len(P),len(S))
