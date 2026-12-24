a=json.load(open('../sarre2/ajouts.json'))
P.update(a['people']);S.update(a['sources'])
z=json.load(open('../sarre2/pistes.json'))
for i,ids in [(2,[32]),(5,[34,35]),(6,[32]),(7,[32]),(8,[65]),(9,[65,32])]:
 k='SW'+str(i);cite(ids,k,z[k]['title'],z[k]['url'])
add(65,'À Rheinsberg, la cote 18831 couvre les baptêmes de 1768 à 1786. Registre non consulté.')
cite([6],'R4','De nieuwe Limburger • Maastricht, 12 avril 1962, n° 187, p. 15, col. 2. Brève sans nom, collection Delpher.','https://resolver.kb.nl/resolve?urn=MMCC01:048078010:mpeg21:a00191')
cite([6],'R5','FranceArchives • Centre des archives industrielles et techniques de la Moselle, Saint-Avold','https://francearchives.gouv.fr/fr/service/33901#service-33902')
cite([5],'BR1','Ville de Freyming-Merlebach • Fusion des deux communes en 1971','https://www.freyming-merlebach.fr/Ville/Une-ville-son-histoire/Bienfaits-fusion.html')
cite([1],'FAM','Témoignage de Nicolas • Ses trois sœurs, leurs familles et leurs métiers')
P['6']['note']=P['6']['note'].replace('En 1962,','En avril 1962,')
print(len(P),[k for k,p in P.items() if not p.get('id')])

add(1,'Ingénieur en informatique et manager, selon son témoignage.')
P['1']['given']='Nicolas Patrick Henri Frank'
P['3']['given']='Chantal Michèle Elisabeth Rose'
add(2,'Son métier d’installateur sanitaire est inscrit sur l’acte de naissance de son fils en septembre 1992.')
