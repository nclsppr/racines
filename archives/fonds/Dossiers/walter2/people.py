import json,sys
def ppl(n):
 js=json.load(open(n))['response']
 print(n,js.get('total'))
 for p in js['persons']:
  b,d,na=p['birth'],p['death'],p['name']
  if b['date']>'19191230' or b['date']<'18850201':continue
  if na.get('last','').lower() not in ['walter','ley(d)inger','leydinger','leidinger','walther']:continue
  print(p['id'],' '.join(na.get('first',[])),na.get('last'), b['date'],b['location'].get('city'), d['date'],d['location'].get('city'),d.get('certificateNumber'))
for f in sys.argv[1:]:ppl(f)
