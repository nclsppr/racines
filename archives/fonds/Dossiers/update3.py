from pathlib import Path
src=Path('make2.py').read_text()
src=src.replace("months='janvier", """s('L9','Sarreguemines • Décès de Lucien Leydinger, acte 64/2022, copie intégrale du 8 février',mail+'')
s('J1','Document notarié familial • Mariage de Gérard et Chantal, mention du 21 juillet 1979',mail+'')
d[6]['note']='Mineur retraité. La copie intégrale de l’acte de décès n° 64, dressé le 3 février 2022, le dit fils d’Émile Pierre Leydinger et de Rose Walter, et époux de Liliane Marguerite Crouvoisier.'
d[7]['given']='Liliane Marguerite'
d[7]['note']='L’acte de décès de son mari Lucien confirme ses deux prénoms et l’orthographe Crouvoisier. Les parents proposés par les arbres restent à vérifier. Nicolas se souvient de Sylvain, son frère cadet, décédé lorsque Nicolas était jeune.'
d[3]['note']='Nom d’usage Pieper. Nicolas a identifié ses parents. La copie intégrale du décès de Lucien confirme le nom complet de son épouse.'
for k in (6,7):d[k]['sources'].insert(0,'L9')
for k in (2,3):d[k]['sources'].append('J1')
mar[1]=('21 JUL 1979','Freyming-Merlebach','J1')
put(12,'Émile Pierre','LEYDINGER','','','','','Père de Lucien Armand Leydinger. L’acte de décès de Lucien le dit déjà décédé. La date et le lieu sont inconnus.', ['L9'])
put(13,'Rose','WALTER','','','','','Mère de Lucien Armand Leydinger. L’acte de décès de Lucien la dit déjà décédée. La date et le lieu sont inconnus.', ['L9'])
for n in (12,13):d[n]['branch']='grand-père maternel'
months='janvier""")
src=src.replace("  if n in ids:g.append", "  if n in [12,13] and not p['death']:g.extend(['1 DEAT Y','2 SOUR @SL9@'])\n  if n in ids:g.append")
src=src.replace("  elif k==1:g.extend(['1 MARR Y','2 SOUR @SA@'])","  elif k==3:g.extend(['1 MARR Y','2 SOUR @SL9@'])")
src=src.replace("Ascendance-Pieper-Leydinger.ged","Pieper-Leydinger-Walter.ged")
Path('make3.py').write_text(src)
h=Path('publish.py').read_text()
h=h[:h.index("s=Path('make2.py')")]+h[h.index('from make2 import'):].replace('from make2 import','from make3 import')
h=h.replace("Arbre-actualise.html","Arbre-Pieper-Leydinger-Walter.html")
h=h.replace("Leurs parents restent à établir par les actes.","L’acte de décès de Lucien confirme le nom complet de son épouse, Liliane Marguerite Crouvoisier.")
h=h.replace("Chercher la copie intégrale du décès n° 64 du 2 février 2022 à Sarreguemines ou sa naissance du 30 août 1936 à Merlebach.","L’acte n° 64 nomme son père Émile Pierre Leydinger et sa mère Rose Walter. La naissance de Lucien, le 30 août 1936 à Merlebach, pourrait apporter des précisions sur ses parents.")
h=h.replace("'https://www.sarreguemines.fr/page/32-actes-detat-civil','État civil de Sarreguemines'", "S.L9.url,'Copie intégrale du décès de Lucien · Gmail'")
h=h.replace("p.died?'† '+yrs(p.died):'Dates inconnues'","p.died?'† '+yrs(p.died):[12,13].includes(p.id)?'Décès mentionné en 2022':'Dates inconnues'")
h=h.replace("Path('../Arbre-Pieper", """t=t.replace('Dates inconnues','Dates inconnues').replace("p.died?\'† \'+yrs(p.died):\'Dates inconnues\'", "p.died?'† '+yrs(p.died):[12,13].includes(p.id)?'Décès mentionné en 2022':'Dates inconnues'")
Path('../Arbre-Pieper""")
h=h.replace("Leydinger','Acte de décès n° 64","Leydinger et Walter','Filiation · acte n° 64")
Path('publish3.py').write_text(h)
x=Path('pdf2.py').read_text().replace('from make2 import','from make3 import').replace('Album-actualise.pdf','Album-Pieper-Leydinger-Walter.pdf').replace('Les 505 fiches','Les 507 fiches')
x=x.replace("card(402,483,183,60,'Liliane Crouvoisier'", "card(402,483,183,60,'Liliane Marguerite Crouvoisier'")
x=x.replace("rule(585,397,612,397,gray);card(612,397,195,56,'Parents de Lucien',['À rechercher • Sarreguemines, acte 64'],2)","""conn(585,612,397,360,409)
card(612,360,195,42,'Émile Pierre Leydinger',['Père de Lucien • Acte 64/2022'])
card(612,409,195,42,'Rose Walter',['Mère de Lucien • Acte 64/2022'])""")
x=x.replace("Freyming-M. désigne Freyming-Merlebach. Les grands-parents maternels ont été identifiés par Nicolas.","Freyming-M. désigne Freyming-Merlebach. Gérard et Chantal s’y sont mariés le 21 juillet 1979 (J1).")
x=x.replace("Les deux grands-parents sont identifiés. Leurs ascendances restent à documenter.","L’acte de décès de Lucien indique les noms de ses deux parents et de son épouse.")
x=x.replace("Les liens des sources A à E nécessitent l’accès à la messagerie de Nicolas.","Pour ouvrir les sources A à E, L9 et J1, il faut avoir accès à la messagerie de Nicolas.")
l=x.splitlines()
for i,z in enumerate(l):
 if z.startswith("('Les parents de Lucien Leydinger'"):
  l[i]="('Émile Pierre Leydinger et Rose Walter','L’acte de décès de leur fils Lucien les nomme et les dit décédés. Pour préciser leurs dates et lieux de naissance, chercher la copie intégrale de la naissance de Lucien, le 30 août 1936 à Merlebach. Vérifier ensuite les registres de mariage du couple.','Freyming-Merlebach • Mairie','https://www.freyming-merlebach.fr/'),"
 if z.startswith("('Lucien Armand Leydinger et Liliane Crouvoisier'"):
  l[i]="('Lucien Armand Leydinger et Liliane Marguerite Crouvoisier','Lucien, mineur retraité, est mort le 2 février 2022 à Sarreguemines. L’acte n° 64 dressé le 3 février le dit fils d’Émile Pierre Leydinger et de Rose Walter, tous deux déjà décédés. Il confirme l’identité de son épouse. La copie certifiée du 8 février se trouve dans le courriel du 9 février 2022 (L9).'),"
 if z.startswith("('Les parents de Liliane Crouvoisier'"):
  l[i]=z.replace('attribuent à Liliane Marguerite les parents Joseph Crouvoisier et Élise Hubsch','donnent Joseph Crouvoisier et Élise Hubsch comme parents de Liliane')
Path('pdf3.py').write_text('\n'.join(l)+'\n')
v=Path('control.py').read_text().replace('Ascendance-Pieper-Leydinger.ged','Pieper-Leydinger-Walter.ged').replace('Arbre-actualise.html','Arbre-Pieper-Leydinger-Walter.html')
v=v.replace(" page.click('#old')", """ page.evaluate('render(1)')
 page.click('[data-id="6"]')
 page.wait_for_function('location.hash==="#6"')
 page.wait_for_selector('[data-id="13"]')
 assert page.get_by_text('Rose Walter',exact=True).count()>0
 assert page.locator('a[href*=""]').count()==1
 page.click('#old')""")
Path('check3.py').write_text(v)
a=Path('../Demandes-actualisees.txt').read_text()
a=a[:a.index('1. SARREGUEMINES')]+"""La copie intégrale de l’acte de décès n° 64 de Lucien Armand Leydinger a été retrouvée dans le courriel « Acte » du 9 février 2022.

1. """+a[a.index('FREYMING-MERLEBACH  /'):]
a=a.replace('le 30 août 1936.','le 30 août 1936, fils d’Émile Pierre Leydinger et de Rose Walter.')
Path('../Demandes-restantes.txt').write_text(a)
