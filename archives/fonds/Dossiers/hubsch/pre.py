import os,re,sys,html,json
def text(file):
 s=open(file,'rb').read().decode('utf-8','replace')
 s=re.sub(r'(?is)<(script|style).*?</\1>', '',s)
 t=' '.join(html.unescape(re.sub('<[^>]*>',' ',s)).split())
 return t.split('More hints')[-1].split('Photos and archival')[0].split('Family Tree owner')[0].strip()
def rows(file):
 s=open(file).read()
 return [(int(i.replace(',','')),p,html.unescape(re.sub('<[^>]*>','',n)).strip(),html.unescape(re.sub('<[^>]*>','',d)).strip()) for i,p,n,d in re.findall(r'(?mi)<li[^>]*>\s*([0-9,]+) - <a href="([^"]+)">(.*?)</a>(.*?)</li>',s)]
def renum(id,root):
 return id + (root-1)*(2**(id.bit_length()-1))
if __name__=='__main__':
 for fn in sys.argv[1:]:
  if not os.path.exists(fn):continue
  print(fn,len(rows(fn)),text(fn)[:740])
