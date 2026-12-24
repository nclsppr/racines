from build import *
import zipfile,shutil,hashlib,mimetypes
assets=Path('public/assets')
pub=Path('public')
for code,s in S.items():
 if 'mail.google.com' in s['url']:
  s.update(url='',title=s['title']+' · fonds privé')
def save(n,st): (pub/n).write_text(st)
ft=re.sub('data:font/woff2;base64,[A-Za-z0-9+/=]+',lambda _,itr=iter([1,2,3,5,7,8,9]):'assets/f'+str(next(itr))+'.woff2',fonts)
save('style.css',ft+read('style.css')+read('layout.css'))
save('data.js','const data='+encode(doc)+',images='+encode({k:'assets/'+('photo'+k+'.jpeg' if '-' in k and k[0].isdigit() else k+'.webp') for k in photos})+';')
scripts=['assets/three.min.js','data.js','main.js','fan.js','threeview.js','pages.js','archive.js','events.js']
for f in scripts[2:]:save(f,read(f))
tmpl=read('index.html').split('<script>%%THREE%%')[0].replace('%%ILL%%','assets/lorraine.webp').replace('%%CREDITS%%',html.escape(credits)).replace('<style>%%CSS%%</style>','<link rel="stylesheet" href="style.css">').replace('Archives familiales privées','Collection familiale').replace('data-i="lock"','data-i="book"')
save('index.html',tmpl+'\n'.join('<script src="'+s+'"></script>'for s in scripts)+'\n</body></html>')
save('robots.txt','User-agent: *\nDisallow: /\n')
files={};mimes={}
for p in pub.rglob('*'):
 if not p.is_file() or p.name in ['jobs.webp','pro.webp']: continue
 k='/'+str(p.relative_to(pub));d=p.read_bytes()
 files[k]={'size':len(d),'hash':hashlib.sha256(d).hexdigest()[:32]}
 mimes[k]={'.js':'text/javascript; charset=utf-8','.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.license':'text/plain; charset=utf-8'}.get(p.suffix,mimetypes.guess_type(k)[0])
 assert b'mail.google.com' not in d
Path('manifest.json').write_text(json.dumps(files))
Path('mimes.json').write_text(json.dumps(mimes))
with zipfile.ZipFile('../../Racines-statique.zip','w',zipfile.ZIP_DEFLATED) as z:
 for k in files:z.write(pub/k[1:],k[1:])
print('Site',len(files),'fichiers',sum(a['size'] for a in files.values()))
