import re,sys,html
for x in sys.argv[1:]:
 s=open(x).read()
 s=re.sub(r'<(script|style|svg)\b.*?</\1>','',s,flags=re.I|re.S)
 s=re.sub(r'</(div|tr|li|p|h\d|span|a|td)>','\n',s,flags=re.I)
 s=re.sub('<.*?>','',s,flags=re.S)
 s=re.sub('[ \t\r]+',' ',html.unescape(s))
 s=re.sub(' *\n[\s\n]*','\n',s)
 print(x, s[:1400])
 open(x+'.txt','w').write(s)
