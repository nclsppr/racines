import re,html,sys
def clean(t):return ' '.join(html.unescape(re.sub('<[^>]*>',' ',t)).split())
def rows(f):
 s=open(f).read()
 for t in re.findall(r'(?si)<tr\b[^>]*>(.*?)</tr>',s):
  cells=[clean(c) for c in re.findall(r'(?si)<td\b[^>]*>(.*?)</td>',t)]
  if len(cells)>4:yield cells
if __name__=='__main__':
 for l in rows(sys.argv[1]): print('|'.join(l))
