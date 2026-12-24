import json,re,unicodedata as un
from pathlib import Path
def key(s):return re.sub('[^a-z]','',un.normalize('NFKD',s.split(' (')[0].lower()))
cs={key(i['nom']):i['centre']['coordinates'] for f in Path('.').glob('communes*.json') for i in json.loads(f.read_text()) if 'centre'in i}
print({i:cs[i] for i in cs if any(x in i for x in ('seebach','freyming','wissemb','bathel','betting','bisping','gueblang','maizieres','bellesforet'))})
cs.update(lisdorf=[6.763,49.294],ensdorf=[6.78,49.305],sarrelouis=[6.75,49.314],merlebach=[6.819,49.148],altenstadt=[7.967,49.028],oberseebach=[7.989,48.968],rechtenbachpalatinatallemagne=[7.94,49.05],bisping=[6.891,48.805])
for a,b in [('bathelemontlesbauzemont','bathelemont'),('bettinglessaintavold','betting')]:
 if b in cs:cs[a]=cs[b]
def geo(people):
 d={}
 for p in people.values():
  for s in [p['bp'],p['dp']]:
   if s:d[s]=cs.get(key(s))
 print('hors carte', [s for s,v in d.items() if not v]);print({s:v for s,v in d.items() if v and not (5.9<v[0]<8.5 and 48.5<v[1]<49.6)})
 bounds=[]
 for f in json.load(open('france.json'))['features']:
  if f['properties']['code'] in ('57','54','67','88','55'):
   poly=f['geometry']['coordinates']
   if f['geometry']['type']=='Polygon': poly=[poly]
   for part in poly:
    bounds.append([f['properties']['code'],[[round(x,4),round(y,4)] for x,y in part[0]]])
 return dict(coords=d,bounds=bounds)
if __name__=='__main__':geo(json.load(open('../data.json'))['people'])
