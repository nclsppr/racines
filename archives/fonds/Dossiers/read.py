import re,sys,html
for file in sys.argv[1:]:
 s=open(file,'rb').read().decode('utf-8','replace')
 s=re.sub(r'(?is)<(script|style).*?</\1>', '',s)
 if file.endswith('.links'): continue
 t=html.unescape(re.sub('<[^>]*>',' ',s))
 print(' '.join(t.split()))
 for href,txt in re.findall(r'(?si)<a\b[^>]*?href="([^"]*)"[^>]*?>(.*?)</a>',s):
  print(href,' '.join(html.unescape(re.sub('<[^>]*>',' ',txt)).split())[:100])
