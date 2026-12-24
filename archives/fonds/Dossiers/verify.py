from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,os
d=json.load(open('data.json'))['people']
f=Path('../Famille-Pieper-Leydinger.ged').read_text()
assert len(re.findall(r'^0 @I\d+@ INDI',f,re.M))==len(d)
parents={}
for group in re.split(r'^0 @F\d+@ FAM',f,flags=re.M)[1:]:
 for n in re.findall(r'1 CHIL @I(\d+)@',group):
  parents[n]=re.findall(r'1 (?:HUSB|WIFE) @I(\d+)@',group)
def walk(j,seen):
 assert j not in seen;seen=seen+[j]
 branches=parents.get(j,[])
 assert branches==[str(d[j][k]) for k in ['father','mother'] if d[j][k]]
 if not branches:yield seen
 for b in branches:yield from walk(b,seen)
paths=list(walk('1',[]));assert set(n for path in paths for n in path)==set(d)
print('profondeur',max(map(len,paths)))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium' if os.path.isfile('/usr/bin/chromium') else None,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1080,'height':845})
 page.on('pageerror',lambda e: print(e))
 page.set_content(Path('../Arbre-Pieper-Leydinger.html').read_text())
 page.screenshot(path='arbre.png',full_page=True)
 for w in [390,1080]:
  page.set_viewport_size(dict(width=w,height=810))
  print(page.evaluate("""()=>Object.keys(P).filter(id=>{render(Number(id));return document.body.scrollWidth>innerWidth || !document.querySelector('h2').textContent.trim()})"""))
 b.close()
