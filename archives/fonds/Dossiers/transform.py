from pathlib import Path
import json
s=Path('make.py').read_text()
s=s.replace("Ses parents restent à identifier dans son acte de naissance avec filiation ou dans l’acte de mariage du couple.','ABF'", "Nicolas identifie ses parents comme Lucien Leydinger et Liliane Crouvoisier.','ABF'")
s=s.replace("months='",'''def normpl(x):
 return re.sub(r', [0-9]{5}', '',x).replace(', Meurthe-et-Moselle, France',' (Meurthe-et-Moselle)').replace('Juvrécourt','Juvrecourt').replace('Chateau-Salins','Château-Salins')
def ingest(folder):
 src.update(json.load(open(folder+'/new_sources.json')))
 for k,v in json.load(open(folder+'/new.json')).items():
  n=int(k);assert n not in d,n
  d[n]=v
  for x in ['bp','dp']:v[x]=normpl(v[x])
  if folder=='hubsch':v['hyp']=True
  if n>7:v['online']=True
 if os.path.isfile(folder+'/mar.json'):
  for k,(date,place,ref) in json.load(open(folder+'/mar.json')).items():mar[int(k)]=(date,normpl(place),ref)
for folder in ['mat','piepersarre','muller2','hubsch']:
 if os.path.isfile(folder+'/new.json'):ingest(folder)
for x,v in json.load(open('muller2/updates.json')).items():
 n=int(x);pr=d[n]['sources'];d[n].update(v);d[n]['sources']=pr+v['sources']
d[19]['sources'].append('M20');d[38]['sources'].append('M19')
d[3]['sources'].append('L1')
d[8]['sources'].append('P1')
d[7].update(given='Liliane',surname='CROUVOISIER',note='Nom de naissance confirmé par Nicolas. Deux arbres indiquent Liliane Marguerite, épouse de Lucien Leydinger. L’un écrit Crouvoizier. Nicolas se souvient de Sylvain, son frère cadet, décédé durant son enfance. Son identité reste à documenter.')
src['L1']['title']='Témoignage de Nicolas • Lucien, Liliane et son frère cadet Sylvain'
d[15]['note']+=' Le mariage est daté du 21 mai 1923 par plusieurs arbres, du 22 dans le relevé Kolb.'
d[6]['note']+=' La naissance de Merlebach, le 30 août 1936, est aussi à rechercher.'
d[7]['wedding_comment']='Le nom de Liliane est confirmé. Les parents proposés par les arbres publics restent à vérifier.'
d[235]['note']+=' Le couple Caps et Florentin apparaît aussi aux numéros 454 et 455.'
mar.update({8:('8 JAN 1852','','P1'),16:('19 JUL 1820','Sarrelouis (Saarlouis)','P2'),33:('17 APR 1787','Sarrelouis (Saarlouis)','P2'),18:('27 APR 1842','Saint-Avold','M7'),19:('3 APR 1845','Hestroff','M9'),36:('29 APR 1815','Saint-Avold','M11'),37:('22 JAN 1805','Betting-lès-Saint-Avold','M13'),38:('16 MAY 1820','Hestroff','M15'),39:('30 DEC 1816','Merlebach','M17')})
for k,p in d.items():
 for code in p['sources']:assert code in src,(k,code)
src['P4']['title']=src['P4']['title'].replace('de Angélique','d’Angélique')
src['M3']['title']=src['M3']['title'].replace('de Anne','d’Anne')
months=\'''' )
s=s.replace("mm.update(ABT=", "mm.update(BET='entre',AND='et',ABT=")
s=s.replace(" w=''"," if n==235:f,m=454,455\n w=''")
s=s.replace("w=dt(date)+' à '+place","w=dt(date)+(' à '+place if place else '')\n  if _ not in p['sources']:p['sources'].append(_)")
s=s.replace("def pl(x):return x+(', Sarre, Allemagne' if 'Saarlouis' in x else ', Moselle, France')", """def pl(x):
 if 'Saarlouis' in x:return x+', Sarre, Allemagne'
 if 'Suisse' in x or 'Allemagne' in x or 'France' in x:return x
 if '(' in x:return x.replace(' (',', ').replace(')','')+', France'
 return x""")
s=s.replace("  if p['note']:note(p['note'])","""  if p.get('hyp'):note('Branche proposée de Liliane Crouvoisier. Le lien avec ses parents et les filiations suivantes restent à vérifier.')
  elif p.get('online'):note('Filiation proposée par un arbre en ligne. Contrôler les actes originaux.')
  if p['note']:note(p['note'])""")
s=s.replace("g.extend(['1 MARR','2 DATE '+date,'2 PLAC '+pl(place),'2 SOUR @S'+j+'@'])","g.extend(['1 MARR','2 DATE '+date]+(['2 PLAC '+pl(place)] if place else [])+['2 SOUR @S'+j+'@'])")
s=s.replace("  j={1:'A',2:'B',4:'D',9:'C'}.get(k,'E')\n  g.append('1 SOUR @S'+j+'@')", """  if k==7:note('Parents de Liliane d’après les arbres Strauss et jetienne. Filiation à confirmer.')
  if k in [1,2,3,4,9]:refs={1:['A'],2:['B'],3:['L1'],4:['D'],9:['C']}[k]
  elif k==7:refs=['L3','L4','L5']
  else:refs=list(dict.fromkeys(j for i in [x,y] if i for j in d[i]['sources'] if j not in ['L6','L2','L7']))
  for j in refs:g.append('1 SOUR @S'+j+'@')""")
s=s.replace("../Famille-Pieper-Leydinger.ged","../Ascendance-Pieper-Leydinger.ged")
s=s.replace("if not r['url'].startswith", "if r['url'] and not r['url'].startswith")
Path('make2.py').write_text(s)
