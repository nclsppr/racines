from show import *
for f in sys.argv[1:]:
 d=show(f)
 for x in d.split("Avis de décès publiés le ")[1:]:
  if re.search(r'Merlebach|Forbach|Creutzwald|Cocheren|Avold|Hombourg|Théding|Ars-Laquenexy|Metz|Boulay|Saar',x):
   print(f,x.split('Copier')[0][:165])
