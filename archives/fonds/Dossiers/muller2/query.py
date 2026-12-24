import re,sys,subprocess,concurrent.futures,html
def run(x):
 f,q=x.split(':')
 subprocess.run(['curl','-LsS','--max-time','15','https://www.geneanet.org/fonds/individus/?'+q+'&go=1','-o',f])
 s=open(f).read()
 a=re.findall(r'(?is)href="(https://gw.geneanet.org/[^"]+)"[^>]*>(.*?)</a>',s)
 print(f,len(a))
 print('\n'.join(f+' '+html.unescape(url).split('org/')[1]+' '+ ' '.join(html.unescape(re.sub('<[^>]*>',' ',cont)).split())[:110] for url,cont in a[:10]))
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(run,sys.argv[1:]))
