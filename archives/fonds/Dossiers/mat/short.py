import os,re,sys,html
for file in sys.argv[1:]:
 s=open(file,'rb').read().decode('utf-8','replace')
 s=re.sub(r'(?is)<(script|style).*?</\1>', '',s)
 t=' '.join(html.unescape(re.sub('<[^>]*>',' ',s)).split())
 a=t.split('More hints')[-1].split('Photos and archival')[0].split('Search the original')[0]
 print(file, a[:1500] if a!=t else t[1600:2500])
