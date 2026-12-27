"""Dossier imprimable. Dépendances facultatives : ReportLab et les polices Liberation."""
from pathlib import Path
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

# Conserver les flux JPEG natifs et éviter le surcoût de l’encodage ASCII85.
rl_config.useA85 = False
folder = Path(__file__).resolve().parents[1] / 'public/assets/actes'
fonts = Path('/usr/share/fonts/truetype/liberation')
for key, family in [('roman', 'Serif-Regular'), ('title', 'Serif-Bold'),
                    ('text', 'Sans-Regular'), ('label', 'Sans-Bold')]:
    pdfmetrics.registerFont(TTFont(key, str(fonts / ('Liberation' + family + '.ttf'))))

w, h = A4
navy, gold, faint, muted = [colors.HexColor(c) for c in ('#122f49','#855721','#eaf0f3','#405d73')]
pdf = Canvas(str(folder/'saarwellingen-1882-4.pdf'), pagesize=A4, invariant=1, pageCompression=1)
pdf.setAuthor('Racines · Famille Pieper')
pdf.setTitle('Jacob Mohr et Anna Weiß · Saarwellingen, mariage n° 4 de 1882')
pdf.setSubject('Acte de mariage civil en deux pages et guide de lecture')

def draw(x, y, msg, font='roman', size=12, color=navy, right=False):
    pdf.setFillColor(color)
    pdf.setFont(font, size)
    fn = pdf.drawRightString if right else pdf.drawString
    fn(x, h-y, msg)

def paragraph(x, y, msg, width=505, font='roman', size=13, step=17):
    for line in simpleSplit(msg, font, size, width):
        draw(x, y, line, font, size)
        y += step
    return y

def rule(y):
    pdf.setStrokeColor(colors.HexColor('#b6c4ca'))
    pdf.setLineWidth(.6)
    pdf.line(44,h-y,w-44,h-y)

def frame(n, chapter):
    pdf.bookmarkPage('page'+str(n))
    pdf.addOutlineEntry(chapter,'page'+str(n))
    draw(44,37,'R A C I N E S     /     S A R R E','label',9,gold)
    draw(w-44,37,'SAARWELLINGEN     •     REGISTRE B     •     N° 4','label',8,muted,True)
    rule(51)
    rule(789)
    draw(44,809,'racines.pieper.fr   /   Mohr et Weiß','label',9,navy)
    pdf.linkURL('https://racines.pieper.fr/#schwarzenholz',(44,h-815,230,h-798),relative=0)
    draw(w-44,809,'27 décembre 2026      /      '+str(n)+' sur 3','text',9,muted,True)

frame(1, 'Guide de lecture')
draw(44,103,'Jacob Mohr et Anna Weiß','title',34)
draw(45,133,'Le mariage civil du 18 janvier 1882','roman',19,gold)
y=paragraph(45,172,'Le mineur Jacob Mohr, 23 ans, et Anna Weiß, 22 ans, habitent le même village, Schwarzenholz. À la mairie de Saarwellingen, l’officier d’état civil inscrit leur lieu de naissance, les noms de trois parents et les métiers de deux générations de mineurs.')
pdf.setFillColor(faint)
pdf.roundRect(44,h-371,w-88,136,4,fill=1,stroke=0)
for x,name,birth,desc in [
    (59,'Jacob Mohr','3 juin 1858 à Schwarzenholz','Sa mère Elisabeth Mohr habite aussi Schwarzenholz. Elle est célibataire. Aucun père ne figure dans la filiation de Jacob.'),
    (310,'Anna Weiß','13 août 1859 à Schwarzenholz','Elle est fille de Peter Weiß, mineur retraité, et d’Anna Maria Leinenbach. Le livre de Bernd Gauer la nomme Anna Catharina Weis.')]:
    draw(x,262,name,'title',17)
    draw(x,282,birth,'label',10,muted)
    assert paragraph(x,306,desc,221,size=11.6,step=14.7)<377

draw(44,406,'Des mots à retrouver dans le registre','title',19)
y=430
for phrase,desc in [
 ('achtzehnten','« Le dix-huit ». La date en tête de la première page concorde avec le relevé de Gauer. La certification au bas de la seconde paraît datée du 16. Ce chiffre reste à comparer au registre principal.'),
 ('der unverheiratheten','« De la célibataire ». La mention précède le prénom de la mère de Jacob. Le baptême du fils pourrait aider à identifier sa famille.'),
 ('pensionirter Bergmann','« Mineur retraité ». Cette précision se rapporte au père de la mariée. Jacob est lui-même qualifié de Bergmann, mineur.')]:
    draw(45,y,phrase,'label',10.7,gold)
    y=paragraph(193,y,desc,354,size=12.1,step=15)+11

assert y<620, y
draw(44,628,'Le 23 janvier à Schwarzenholz','title',19)
y=paragraph(45,651,'Le livre de Gauer situe la cérémonie religieuse cinq jours après le mariage civil. Le registre de la paroisse Saint-Barthélemy, Kb 7, reste à consulter. En 1904, à Sainte-Marie-aux-Chênes, Margareta Mohr est dite fille de Jakob et d’Anna. Son lien avec Émile Leydinger reste à vérifier dans le mariage de Freyming du 22 août 1928.',size=12.5,step=16)
assert y<744, y
rule(744)
draw(44,760,'Bernd Gauer, Die Einwohner von Schwarzenholz vor 1906, M–Z, p. 684, foyer 1405.','text',9,muted)
draw(44,775,'Lecture et deux photographies communiquées par Dieter Kerpen le 27 décembre 2026.','text',9,muted)
pdf.showPage()
for i, (title,legend) in enumerate([
    ('Les époux et leurs parents','Première page · Lieu, date, identité des époux et filiations.'),
    ('Les témoins et la déclaration','Seconde page · Témoins, déclaration de mariage et certification du double.')],1):
    frame(i+1, title)
    draw(44,84,title,'title',22)
    photo = folder / f'saarwellingen-1882-4-{i}.jpg'
    pdf.drawImage(str(photo),44,h-751,w-88,648,preserveAspectRatio=True,anchor='c')
    draw(44,774,legend,'text',9,muted)
    pdf.showPage()
pdf.save()
