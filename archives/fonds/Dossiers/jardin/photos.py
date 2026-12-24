import sys,re,io
sys.path.insert(0,"lib")
from PIL import Image
from pathlib import Path
import olefile
for file in Path('../../attachments').glob('*/*.doc'):
 key=next((str(i) for i,s in enumerate(['en militaire','en communiant','Marguerite Pieper','Auguste Pieper (père)','1941','Ecole']) if s in file.name),'x')
 if key=='x':continue
 print(key,file.name)
 f=olefile.OleFileIO(str(file))
 b=f.openstream('Data' if key in ['3','4','5'] else 'WordDocument').read()
 for i,m in enumerate(re.finditer(b'\xff\xd8\xff|\x89PNG\r\n',b)):
  data=io.BytesIO(b[m.start():])
  try:
   im=Image.open(data);im.load()
   print(i,im.format,im.size,data.tell(),len(b),im.getexif().get(274))
   if im.width<250:continue
   end=b.find(b'IEND',m.start())+8 if im.format=='PNG' else b.find(b'\xff\xd9',m.start())+2
   data=b[m.start():end];Image.open(io.BytesIO(data)).load()
   Path(f'photo{key}-{i}.'+im.format.lower()).write_bytes(data)
  except Exception as e:print(e)
