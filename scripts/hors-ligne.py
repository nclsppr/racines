"""Produit un HTML autonome et une archive ZIP depuis public. Python 3.9 ou ultérieur."""
from pathlib import Path
import base64
import re
import mimetypes
import zipfile
import json

root = Path(__file__).resolve().parents[1]
src = root / 'public'
out = root / 'dist'
out.mkdir(exist_ok=True)

def read(name):
    return (src / name).read_text('utf-8')

def uri(name):
    data = (src / name).read_bytes()
    mime = mimetypes.guess_type(name)[0] or 'application/octet-stream'
    return 'data:' + mime + ';base64,' + base64.b64encode(data).decode('ascii')

def script(match):
    name = match[1]
    code = read(name)
    # Le film reste en ligne, il pèserait trop dans le fichier autonome.
    code = code.replace("clip='assets/film/'","clip='https://racines.pieper.fr/assets/film/'")
    if name in ('data.js','images.js'):
        code = re.sub(r'"(assets/[^"]+)"', lambda f: json.dumps(uri(f[1])), code)
    return '<script>' + code.replace('</script>',r'<\/script>') + '</script>'

css = re.sub(r'url\((assets/[^)]+)\)',lambda f:'url('+uri(f[1])+')',read('style.css'))
site = read('index.html').replace('<link rel="manifest" href="site.webmanifest">','')
site = re.sub(r'(<link rel="(?:apple-touch-icon|icon)" [^>]*href=")([^"]+)"',lambda f:f[1]+uri(f[2])+'"',site)
site = re.sub(r'((?:href|src)=")(assets/social/[^"]+)"',lambda f:f[1]+uri(f[2])+'"',site)
site = site.replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>')
site = re.sub(r'(<link [^>]*href=")(assets/[^"]+)"',lambda f:f[1]+uri(f[2])+'"',site)
site = re.sub(r'<script src="([^"]+)"></script>',script,site)
(out/'Racines.html').write_text(site,encoding='utf-8')
with zipfile.ZipFile(out/'Racines-statique.zip','w',zipfile.ZIP_DEFLATED) as z:
    for path in sorted(src.rglob('*')):
        if path.is_file() and path.parent != src/'assets'/'film':
            z.write(path,path.relative_to(src))
print("Fichiers enregistrés dans",out)

