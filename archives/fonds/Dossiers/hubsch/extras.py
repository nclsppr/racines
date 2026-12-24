from build import *
links.update(dict(x.strip().split(' ') for x in open('more6') if x.strip()))
source(20,'Zf484','Geneanet • Hypothèse Frison et Hemmerle, arbre frajul1319')
source(21,'Zf485','Geneanet • Ascendance de Barbara Schatz, arbre frajul1319')
source(22,'Zd999','Geneanet • Christine Fuchs, arbre de Didier Ott')
source(23,'Zn999','Geneanet • Christine Fuchs, arbre nguillin')
loadchart('Zf484',484,20)
loadchart('Zf485',485,21)
loadchart('Zd999',999,22)
loadchart('Zn999',999,23)
del d[1937]
d[968]['birth']='ABT 1680'
note(969,'Autre graphie possible, Marguerithe Hemmerle ou Hämerlin, née peut-être en 1682. L’ascendance proposée dépend de cette identification.')
d[970]['given']='Jean Jacques';d[970]['birth']='BEF 1692'
note(971,'Nom de naissance inconnu.')
d[999]['birth']='1696';d[999]['bp']=place('Schleithal')
note(999,'Les relevés proposent le 7 ou le 16 octobre 1696 et deux autres arbres une naissance vers 1690.')
d[1998].update(death='22 OCT 1725',dp=place('Schleithal'))
d[1938]['given']='Jean Marc';d[1939]['given']='Anne Elisabeth';d[3876]['given']='Mathias'
for n in (1936,1938,1939,3876,3877,3878,3879):
 note(n,'Hypothèse de l’arbre frajul1319. Vérifier les filiations dans les actes.' if n!=3876 else 'Aussi nommé Mathieu. Hypothèse de l’arbre frajul1319 à vérifier.')
sel=[484,485,968,969,970,971,999,1998,1999,1936,1938,1939,3876,3877,3878,3879]
for n in sel:assert n//2 in d;print(n,d[n])
json.dump({k:d[k] for k in sel},open('extra.json','w'),ensure_ascii=False,indent=2)
json.dump({k:v for k,v in src.items() if int(k[1:])>=20},open('extra_sources.json','w'),ensure_ascii=False,indent=2)
