import re,sys,html
for x in sys.argv[1:]:
 s=open(x).read()
 print(x,html.unescape(re.sub(r'\s+',' ',re.sub(r'<.*?>',' ',re.sub(r'<(script|style).*?</\1>','',s,flags=re.S|re.I),flags=re.S))))
