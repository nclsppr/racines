import re,sys,html
for file in sys.argv[1:]:
 s=open(file,'rb').read().decode('utf-8','replace')
 s=re.sub(r'(?is)<(script|style).*?</\1>', '',s)
 t=' '.join(html.unescape(re.sub('<[^>]*>',' ',s)).split())
 a=t.split('40 50 100 ')[-1].split('Search Settings')[0]
 print(file, a[:3900] if a!=t else t[:2000])
 print('\n'.join(html.unescape(x) for x in re.findall(r'href="(https://(?:gw.geneanet.org|en.geneanet.org/cimetieres)[^"]+)"',s)[:10]))
