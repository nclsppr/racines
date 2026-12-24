import subprocess,sys,concurrent.futures,os,json
if os.path.exists('urls.json'):d=json.load(open('urls.json'))
else: d={}
def run(x):
 f,url=x.split(':',1)
 d[f]='https://gw.geneanet.org/'+(url if '?' in url else 'ejacobs?lang=fr&n='+url)
 subprocess.run(['curl','-LsS','--max-time','15',d[f],'-o',f])
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(run,sys.argv[1:]))
json.dump(d,open('urls.json','w'))
subprocess.run(['python','show.py']+[x.split(':')[0] for x in sys.argv[1:]])
