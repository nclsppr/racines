"""Export the UTF-8 GEDCOM 5.5.1 and the CSV and Markdown source indexes."""
from collections import defaultdict
import csv
import vallee
import parentes
from datetime import datetime
from io import StringIO
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DEST = ROOT.parent / 'exports' / 'Racines-Pieper.ged'
CSV = DEST.with_name('sources.csv')
MARKDOWN = ROOT.parent / 'SOURCES.md'
js=(ROOT.parent/'public'/'data.js').read_text(encoding="utf-8")
data=json.JSONDecoder().raw_decode(js.removeprefix('const data='))[0]
ppl = {int(n):p for n,p in data['people'].items()}
src = data['sources']
# Marriage of the parents is recorded in the child's record in the local database.
marriage_refs = {
    1:['LV1','J1'], 2:['BR3','B'], 3:['L9'], 4:['PSG1','PSG2','PSG3','PSG4','D'], 6:['LY1','LY2'],
    5:['BR4','BR5'], 11:['BR14','BR15'], 22:['KP4','KP5'], 45:['KP6','KP7'], 91:['KP8','KP9'],
    7:['CF61','CJ1','CH1','DIE41','L8','H8','CH8'], 8:['P1','PLU5'], 9:['MD2'], 14:['CJ2','CJ3'],
    15:['CH9','CH10','H1'], 16:['P2'], 18:['M7'], 19:['M9'], 30:['CH19','H6'], 31:['CH12','H3'],
    33:['P2'], 36:['M11'], 37:['M13'], 38:['M15'], 39:['MD15','MD16'],
    61:['CH21','H7'], 62:['H3'], 124:['H3'],
}
for s, cc in [('C1',(28,29,56,57,112,113,114,225,226,451,452,453,907,1809,1813,3628,14504,29028)),
              ('C2',(900,1800,3601,3603,7206,7207)),('C3',(58,59,116,117,911))]:
    marriage_refs.update({ch:[s] for ch in cc})
birth_refs = {1:['LV2','A'], 2:['LV1','A','G'], 3:['LV1','A'], 4:['PP1','H','B'], 5:['CIV28Y','BR2','BR8','B'],
              6:['LY3','L9','LMP1','LMP2','LMF75D'], 9:['MD3'], 19:['MD12'], 39:['APCH1'], 78:['MD15'], 14:['CJ1'], 15:['CH1'], 28:['CJ2'], 29:['CJ2'],
              30:['CH9'], 31:['CH11'], 60:['CH19'], 61:['CH19'], 62:['CH12'], 63:['CH13','CH12'], 126:['CH14'], 127:['CH15']}
death_refs = {2:['LV2','G','F'], 4:['H'], 5:['CIV28Y','BR8','I','BR26','YFF1','YFF2'], 6:['L9','L2'], 14:['L6'], 15:['L6'],
              9:['MD3','PP6','PP7','WRF1'], 36:['MD11'], 38:['MD8'], 39:['MD7'], 59:['CJ11'], 78:['MD9'], 79:['MD14'], 28:['CJ7','C1'], 124:['CH12'], 125:['CH12'], 123:['CH20'], 247:['CH21'], 126:['CH14'], 127:['CH15']}

birth_refs.update({10:['DU4','AN1','AN5','JBV2','GNF','BR11'],11:['BR12','JBV4'],22:['NK1','NK2','BR14'],23:['KP1'],44:['KP4'],45:['KP5'],46:['KP1'],90:['KP6'],91:['KP7'],182:['KP8'],183:['KP9'],366:['KP9'],367:['KP9']})
death_refs.update({11:['BR12','YFF4'],22:['NK1','NK2','NK3','KP2'],44:['KP4'],45:['KP5'],90:['KP6'],91:['KP7'],182:['KP8'],183:['KP9'],366:['KP9'],367:['KP9']})

marriage_refs.update({46:['SIE3'],183:['BG1','BG2','BG3','BG4'],367:['BG9','BG10','BG11','BG12'],732:['BG13','BG14','BG35','BG36'],734:['BG24','BG25'],1464:['BG15','BG16','BG32']})
# Pour chaque événement, privilégier la notice de la personne concernée.
for n,refs in {
    92:'SIE3',93:'SIE3',366:'BG1 BG3',367:'BG2 BG4',732:'BG5 BG7',733:'BG6 BG8',
    734:'BG9 BG11',735:'BG10 BG12',1464:'BG13 BG35',1465:'BG14 BG36',1466:'BG22',
    1467:'BG23',1468:'BG24',1469:'BG25',2928:'BG15 BG32',2929:'BG16 BG34',
    2930:'BG17 BG38',2931:'BG18 BG39',2936:'BG26',2937:'BG27',5856:'BG15 BG33',5858:'BG16 BG37'
}.items():
    birth_refs[n]=death_refs[n]=refs.split()
birth_refs.update({13:['FI8','FI14','FI16'],24:['LY26','LY52'],25:['LY23'],44:['KA3','KA4'],45:['KA1','VA3'],
                   48:['LY29','LY27'],88:['OR1','KA7'],89:['KM1','KM2','KA7'],90:['VA1'],91:['WR1','WR2','VA2'],
                   96:['LY32','LY30'],97:['LY30','LY31'],178:['KM3'],179:['KM3'],192:['LY36'],358:['RM1'],359:['RM2'],733:['BG43']})
death_refs.update({48:['LY53','LY54'],88:['KA1'],89:['KA5'],90:['KA1'],176:['OR2','KA7','KA6'],177:['OR4','KA7','KA6'],
                   178:['KA7'],182:['WR6','WR5'],183:['VA2'],192:['LY36','LY37'],358:['RM1'],359:['RM3'],
                   364:['WR7'],366:['WR8'],367:['WR3','BG2']})
marriage_refs.update({12:['LY23','LY24'],22:['KA1','KA2'],24:['LY27','LY28'],44:['KA7','KA8'],45:['VA1','VA2'],
                      48:['LY30','LY31'],89:['KM3'],91:['WR3','WR4'],96:['LY34'],179:['RM1','RM2'],366:['BG42','BG7'],710:['BK1','HB710']})
for n,p in ppl.items():
    record='HB'+str(n)
    if record in p['sources']:
        birth_refs.setdefault(n,[record])
        death_refs.setdefault(n,[record])
        if p.get('wedding'):
            marriage_refs.setdefault(n,[k for k in ('HB'+str(n*2),'HB'+str(n*2+1),record) if k in src])
birth_refs[177]=['VH2']
death_refs[1543]=['TE28']
marriage_refs.update({354:['VH5'],355:['VH6'],177:['VH1','HB354','HB355'],771:['TE27']})
birth_refs.update({45:['VA4','VA3'],385:['TE19','TE16'],716:['RM6','RM9'],718:['RM12'],719:['RM13']})
death_refs.update({1434:['RM19'],1435:['RM20'],90:['VA7','KA1'],179:['RM4'],384:['TE16','TE3'],385:['TE17'],716:['RM6'],717:['RM7'],718:['RM12'],719:['RM13'],768:['TE8'],771:['TE22']})
marriage_refs.update({10:['LB1','LB2'],21:['TJ42','TJ43','SF1'],42:['TJ84','TJ85','SB1'],43:['SF2','SF3'],
                      84:['TJ168','TJ169','SB1'],168:['TJ336','TJ337','SB1'],169:['TJ338','TJ339'],
                      192:['TE4'],336:['TJ672','SB1'],338:['TJ676','TJ677'],358:['RM6','RM7'],
                      384:['TE1'],385:['TE21'],672:['TJ1344','SB1'],676:['TJ1352','TJ1353'],
                      716:['RM14'],768:['TE5'],1344:['TJ2688','SB1','SB2']})
for n,p in ppl.items():
    if p.get('saar'):
        refs=[ref for ref in p['sources'] if ref.startswith(('TJ','LB','SB','SF','HZ','KG','LGF','LAGF','LIMB','KONF','THAL'))]
        birth_refs[n]=refs
        death_refs[n]=refs
marriage_refs.update({20:['LGF1','LGF2','SB3','LIMB234'],41:['LIMB235','LIMB129','LGF2'],82:['LIMB17','LIMB235','LAGF1'],83:['LIMB54','LIMB131','THAL65'],167:['LIMB56','LIMB371','THAL64','THAL522'],334:['THAL64'],335:['THAL522','THAL281']})
birth_refs.update({41:['LGF2','LGF3','LIMB234'],82:['LIMB235','LAGF1','YIL3'],83:['LIMB129','YIL2'],166:['LIMB131','HVS7'],332:['LIMB130'],333:['LIMB399','HVS21'],666:['HVS21']})
death_refs.update({41:['LGF2','LGF3'],82:['LAGF1','YIL3'],83:['YIL2'],666:['HVS21'],667:['HVS21']})
marriage_refs.update({41:['YIL1','YIL2','YIL3','LIMB235','LIMB129'],166:['LIMB130','LIMB399','HVS21'],333:['HVS21']})
marriage_refs.update({10:['KG7','KG8','LB1'],21:['KG9','KG10','SF1'],43:['SF2','SF7','KG11'],85:['KG16','KG17','SB4'],171:['KG19','KG20'],342:['KG21','KG22'],337:['KG30','KG31','KG32'],349:['KG40'],350:['KG41'],86:['KG1','KG2','SF6','SF7'],87:['HZ174','HZ175'],172:['SF7'],173:['KG4','KG5'],174:['HZ174','HZ348'],
 344:['SF7'],345:['SF9'],346:['SF12','SF13'],347:['KG28','KG29'],348:['HZ348','HZ696'],677:['TJ1354','TJ1355'],
 690:['SF10'],692:['SF15','SF16','KG26','KG27'],693:['SF20','SF14'],695:['KG27','KG28'],1382:['SF17','SF18'],1383:['SF28','SF19'],708:['VH10'],709:['VH12','VH13'],710:['VH11','BK1'],1355:['TJ1355','TJ2710'],
 2766:['SF28','SF32','SF37'],2689:['TJ5378','TJ5379'],5532:['SF29','SF33'],11065:['SF29','SF30'],22128:['SF29']})
marriage_refs.update({1352:['MNG68','MNG71','SFB283','SFB260','SF3823','SF3824','SFW4'],2704:['SFT205','SF3855','SF3856'],2705:['SFB257','SFB202'],43290:['SFR1','SFB363','SFR7']})
marriage_refs.update({337:['KG31','KG32','SFB193','SFK158','SFP60'],693:['SFL16','SFK155','SF20','SF14'],674:['SFB86','SF3600','SF3601'],675:['SFB194','SF3617','SFP62'],1382:['SF17','SFP79','SFL15'],2764:['SFB235','SFL24'],2765:['SFP79'],5530:['SFL32','SFP79','SFP122'],5548:['SFP79','SFP124','SF3620'],11057:['SFL39'],11061:['SFL39','SFSCH9'],22192:['SFL42','SFP80','SF3628'],44385:['SFL47','SFP126']})
# Les dates des généalogies sarroises restent à vérifier dans les registres.
for n,p in ppl.items():
    record='RSR'+str(n)
    if record in p['sources']:
        birth_refs[n]=death_refs[n]=[record]
for n,p in ppl.items():
    record='YR'+str(n)
    if record in p['sources']:
        birth_refs[n]=death_refs[n]=[record]
birth_refs[10758]=death_refs[10758]=['YRZ10758','YRMOBH']
marriage_refs.update({696: ['YR1392', 'YR1393', 'YRP54', 'SFP124'], 5379: ['YRZ10758', 'YRZEL', 'YRMOBH'], 10758: ['YR21516', 'YR21517'], 43032: ['YR86064', 'YR86065'], 43035: ['YR86070', 'YR86071'], 1455: ['YR2910', 'YR2911', 'YRSAND0', 'YRSAND1']})
birth_refs[1388]=['RSRP113','RSR1388','SRX1','SRX4','SRX5']
for n in (694,695,1389,1390,1391):
    refs=['SRX5','SRX6'] if n in (694,695) else ['SRX5']
    refs+={694:['KG29','SRX4'],695:['KG28'],1389:['RSR1389','RSRP41'],1390:['RSR1390','KG27'],1391:['KG27']}[n]
    birth_refs[n]=death_refs[n]=refs
birth_refs[3297]=['RSRB290','RSR3297']
marriage_refs.update({102:['RSRT544','SW10','SW11'],205:['RSR410','RSR411'],411:['RSR822','RSR823'],
    823:['RSR1646','RSR1647'],412:['RSR824','RSR825'],824:['RSRB247','RSRP75','RSR1648','RSR1649'],
    1648:['RSRB246','RSRB290','RSR3296','RSR3297'],415:['RSR830','RSR831'],
    694:['RSR1388','RSR1389','RSRP41','RSRP113','SRX4'],1389:['RSRP41','RSRB146','SFB270'],
    1390:['RSR2780','RSR2781','RSRP68','RSRP138'],2780:['RSR5560','RSR5561','RSRP68','SFP35'],
    685:['RSR1370','RSR1371'],1370:['RSR2740','RSR2741'],2740:['RSR5480','RSR5481']})
birth_refs.update({196:['SC10'],197:['SC10'],198:['SC12'],199:['SC12']})
death_refs.update({396:['SC22','SC12'],397:['SC20','SC21','SC12'],11354:['BT8','BT12']})
marriage_refs.update({98:['SC10','SC11'],99:['SC12','SC13']})
birth_refs.update({49:['SC9'],98:['SC3','SC4','SC1'],99:['SC14','SC15','SC1']})
death_refs.update({98:['SC5'],196:['SC18','SC19','SC1'],199:['SC16','SC1','SC2'],5677:['BT6']})
marriage_refs.update({49:['SC1','SC2'],2838:['BT1']})
death_refs.update({2838:['VH12'],2832:['VH10'],2840:['VH11']})
for n in (180,181,360,361,362,363,*range(720,728),*range(1444,1456)):
    refs=[k for k in ppl[n]['sources'] if k.startswith('WX')]
    birth_refs[n]=death_refs[n]=refs
birth_refs[784]=death_refs[784]=['VSO15','DHM1']
marriage_refs.update({90:['WX1','WX3','WX9','WX14'],180:['WX4','WX25'],181:['WX16','WX17'],360:['WX27','WX28'],362:['WX18','WX19'],363:['WX20','WX21']})
for n in (356,357,712,713,714,715,1428,1429):
    birth_refs[n]=death_refs[n]=[k for k in ppl[n]['sources'] if k.startswith('RW')]
birth_refs[357]=['RW3','RW15']
death_refs.update({197:['SC28','SC29'],394:['SC26','SC27'],395:['SC26','SC27'],1421:['RW28'],1423:['RW27'],1422:['HB1422','RW22']})
marriage_refs.update({178:['RW10','RW11','RW15'],356:['RW12','RW13'],361:['WX42','WX43'],725:['WX49','WX50','WX51','WX52'],363:['WX20','WX37','WX38']})
birth_refs.update({97:['GA1'],199:['SC30']})
death_refs.update({24:['LY26','MV1'],96:['LF10','MV24'],97:['GA2','BEX13','ANNL1'],193:['LF9','MV33'],195:['LY31'],398:['SC31'],399:['SC32'],392:['SC33'],394:['SC34','SC35']})
for n in (50,51,102,103,204,205,206,207,412,413,415):
    birth_refs[n]=death_refs[n]=[k for k in ppl[n]['sources'] if k.startswith(('SW','MV'))]
marriage_refs.update({25:['MV3','MV4'],51:['SW2','SW3','SW8','SW9'],102:['RSRT544','SW10','SW11','TWE2'],103:['SW6','SW7'],206:['SW12','SW13','SW14']})
birth_refs[7207]=death_refs[7207]=['C2']
birth_refs.update({56:['C1','C2','FTD1'],115:['C1','C3','FTD6']})
marriage_refs.update({28:['C1','FTD5','FTD19','FTD20'],57:['C1','FTD6']})
birth_refs.update({92:['VEC1','SIE3'],93:['SIE8','SIE14'],186:['SIE10','PKF5','PKF16'],187:['SIE20']})
death_refs.update({185:['VEC2','VEC3','VEC4','SIE3'],186:['SIE10','SIE3']})
birth_refs.update({372:['PET2','PKF7','PKE1']})
death_refs.update({372:['PET1','PET2','PET8'],744:['PET10','PKE1']})
marriage_refs[93]=['SIE11','SIE12']
marriage_refs[17]=['P15','MEG7']
# Herchenbach, Rittenhofen et Bietschied. Les index ne prouvent pas les filiations.
for n,p in ppl.items():
    record='KB'+str(n)
    if record in p['sources'] and n not in (2760,2761):
        birth_refs[n]=death_refs[n]=[record]
birth_refs[44162]=['KBKGHH','KB105298','KBP45']
death_refs[6580]=['BZTHE']
death_refs[105304]=['KB105304','KBKGPK']
death_refs[11040]=['KB11040','KBB66']
death_refs[22083]=['KBB471','KB22083']
marriage_refs.update({
    25:['SM18821','SM18822','SM1405','KBJAKOBR'],
    822:['KB1644','KB1645'],1645:['KB3290','KB3291'],
    3290:['BZTHE','KB6581','KBB66','KBP23'],13162:['KB26324','KB26325','KBKGP','SB4'],
    26326:['KBB192','KB52652','KB52653','KB22090'],
    2760:['KB5520','KB5521','KBB66','KBB166'],2772:['KB5544','KB5545']
})
marriage_refs.update({
    57:['C1', 'FTD6', 'PST1', 'PST59', 'PST101', 'SGR1'],
    114:['C1', 'PST1', 'PST2', 'PST4', 'PST5', 'PST58'],
    231:['SGR7', 'SGR8', 'SGR9', 'SGR10', 'SGR47', 'SGR48', 'SGR52', 'SGR54'],
    462:['SGR11', 'SGR12', 'SGR13', 'SGR14', 'SGR52'],
    463:['SGR15', 'SGR16', 'SGR17', 'SGR18', 'SGR57'],
    927:['SGR27', 'SGR28', 'SGR29', 'SGR30', 'SGR69', 'SGR71'],
    1854:['SGR31', 'SGR32', 'SGR63', 'SGR64'],
})
birth_refs.update({114:['PST1','PST4','PST59','FTD6'],115:['C1','C3','FTD6','SGR1','SGR2','SGR3','PST101'],
                   228:['PST2','PST4'],231:['SGR4','SGR5','SGR49'],462:['SGR7','SGR9','SGR53'],463:['SGR8','SGR10','SGR54'],
                   924:['SGR11','SGR13','SGR55'],926:['SGR15','SGR17','SGR56'],927:['SGR16','SGR18','SGR59']})
death_refs.update({458:['PST5','PST43'],463:['SGR8','SGR10','SGR54'],1849:['SGR20','SGR22','SGR70']})
month = dict(zip("janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
                 "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()))
month.update(vers='ABT', avant='BEF', après='AFT', entre='BET', et='AND', **{'1er':'1'})
def datefr(value):
    return ' '.join(month.get(w,w) for w in value.split())

def place(x):
    if x.endswith(' (Saxe)'):return x[:-7]+', Saxe, Allemagne'
    if x.endswith((' (Allemagne)',' (Autriche)',' (Luxembourg)',' (Suisse)')):return x[:-1].replace(' (',', ')
    if x=='Sarrelouis (Saarlouis)':return 'Saarlouis, Sarre, Allemagne'
    if x.endswith(' (Sarre)'):return x[:-8]+', Sarre, Allemagne'
    if x.endswith((' (Marne)',' (Bouches-du-Rhône)',' (Bas-Rhin)',' (Haut-Rhin)',' (Meurthe-et-Moselle)',' (Haute-Garonne)',' (Cantal)',' (Manche)',' (Seine-Saint-Denis)',' (Aisne)',' (Seine-et-Marne)',' (Val-d’Oise)')):
        return x[:-1].replace(' (',', ')+', France'
    return x

lines = []
def raw(line):
    assert '\n' not in line and '\r' not in line
    lines.append(line)
def text_line(level,tag,txt):
    # Split long single lines with CONC, preserving spaces and uninterrupted URLs.
    for i,para in enumerate(str(txt).strip().splitlines()):
        line = para.replace('@','@@')
        prefix = f'{level} {tag} ' if i==0 else f'{level+1} CONT '
        while len((prefix+line).encode()) > 244:
            j=min(len(line)-1,236)
            while len((prefix+line[:j]).encode())>244 or line[j-1].isspace() or line[j].isspace() or line[j-1]=='@':
                j-=1
            raw(prefix + line[:j])
            prefix = f'{level+1} CONC '
            line=line[j:]
        raw((prefix+line).rstrip())
def cite(codes,level=1):
    for ref in dict.fromkeys(codes):
        assert ref in src,ref
        raw(f'{level} SOUR @S{ref}@')
def event(tag,date='',location='',refs=()):
    if not date and not location:
        raw(f'1 {tag} Y')
    else:
        raw(f'1 {tag}')
        if date:raw(f'2 DATE {date}')
        if location:text_line(2,'PLAC',place(location))
    cite(refs,2)
def occupation(title,refs,date='',location=''):
    text_line(1,'OCCU',title)
    if date:raw(f'2 DATE {date}')
    if location:text_line(2,'PLAC',place(location))
    cite(refs,2)
# Graphies lues dans les actes ou les tables. Les identités en conflit restent en notes.
recorded_names = {
    270:('Valentin','FEIPEL',['MZF2','PRHF1']),
    968201:('Pierre Marie','GOUSSIEZ',['GOU1']),
    974597:('Emélie Eugénie','GARNIER',['PMTV11']),
    50:('Jacob','MOHR',['SM18821']),
    51:('Anna','WEIẞ',['SM18821']),
    102:('Peter','WEIẞ',['SM18821']),
    94:('Jean Georges','REB',['ESC9']),
    126:('Georg','KLEIN',['CH27','CH13']),
    127:('Maria','SIEGFRIT',['CH27']),
    189:('Marie Anne','MEYER',['ESC8','ESC9']),
    383:('Jeanne','CARBON',['EYW10']),
    965899:('Abraham','SCHÖPFF',['SFT212']),
    969590:('Lorenz','SPÄTH',['HGA2']),
    970043:('Madeleine Marie Ghislaine','GODFROID',['BEN21']),
    970106:('Désiré Joseph Louis','GODFROID',['BEN20']),
    970157:('Edouard Auguste','MARCHAND',['BEN10']),
}
def person(i,given,surname='',sex=None,private=True,nick=''):
    raw(f'0 @I{i}@ INDI')
    if private:raw('1 RESN privacy')
    text_line(1,'NAME',given+(' /'+surname+'/' if surname else ''))
    if given:text_line(2,'GIVN',given)
    if surname:text_line(2,'SURN',surname)
    if nick:text_line(2,'NICK',nick)
    if i in recorded_names:
        other,family,codes=recorded_names[i]
        text_line(1,'NAME',other+' /'+family+'/')
        raw('2 TYPE aka')
        text_line(2,'GIVN',other)
        text_line(2,'SURN',family)
        cite(codes,2)
    if sex:
        assert sex in ('M','F','U','X'), (i, sex)
        raw('1 SEX '+sex)

# Link to the actual father/mother fields. Several couples appear on two paths.
links=defaultdict(list)
for n in sorted(ppl):
    t = tuple(int(ppl[n][f]) if ppl[n].get(f) is not None else None for f in ('father','mother'))
    if any(t):links[t].append(n)
aschild={}
asspouse=defaultdict(list)
for pair,kids in links.items():
    for k in kids:aschild[k]=kids[0]
    for parent in pair:
        if parent:
            assert parent in ppl
            asspouse[parent].append(kids[0])
def ancestry(n,seen):
    assert n not in seen, n
    yield n
    for role in ('father','mother'):
        parent=ppl[n][role]
        if parent:
            yield from ancestry(int(parent),seen|{n})
paths=list(ancestry(1,set()))
assert set(paths)==set(ppl)

# Only the children's given names and dates, exactly as provided. Sex and surname
# of each child are deliberately left unspecified. No marriage assumed.
sisters=[
  (900001,'Emilie','Aide à domicile','Lino','Lohez',
    [('Sohan','2014'),('Inès','2016'),('Mila','2020')]),
  (900011,'Elisabeth','Travaille à la caisse de retraites de Forbach','Jérôme','Bender',[('Nathan','2025')]),
  (900021,'Magali','Infirmière','Florian','Minaux',[('Maël','2025')])
]
# The four Juvelize birth records name the same parents. Only Joseph has
# a Sosa number. The three other children are linked to his family of origin.
crouvoisier = [
    (900101, 'Marie Hermine Germaine', 'F', '1 MAR 1898', 'CJ4', '31 JAN 1974', 'Dieuze', 8,
     'Inscrite Maria Hermina. Mariage avec Adrien Humbert le 19 juin 1920 à Juvelize, n° 1. La mention marginale est datée du 25 août 1922. Le fichier des décès ajoute le prénom Germaine.'),
    (900102, 'Alphonse Edmond', 'M', '19 JUN 1900', 'CJ5', '21 JUN 1984', 'Nancy', 1074,
     'Inscrit Alfons Edmund. Son acte de naissance mentionne son mariage avec Suzanne Marie Adam le 14 février 1925 à Nancy. Le journal de langue allemande de Metz le dit Fussgendarm, gendarme à pied, à la publication des bans du 20 janvier.'),
    (900103, 'Virginie Marguerite', 'F', '17 APR 1902', 'CJ6', '6 FEB 1989', 'Dieuze', 14,
     'Son père déclare sa naissance le 18 avril 1902.'),
]
assert aschild[14] == 14 and 14 in links[28,29]
# Collatéraux documentés de la famille Pieper. Les fiches sans acte
# individuel citent leur tableau familial et conservent les divergences.
# numéro, prénoms, nom, sexe, naissance, commune, décès, commune, références, note
pieper = [
    (901001,'Marie Marguerite','PIEPER','F','10 DEC 1901','Sarreguemines','24 DEC 1966','Freyming','PSG5 PSG6 C D BR9 W07',
     'Maria Margaretha dans l’acte n° 439. Née à dix heures, déclarée le lendemain. Dans la marge, la commune du mariage est corrigée en « lisez Mothern ». Elle y épouse Charles Bechtel le 21 août 1921. Décédée à Freyming à 65 ans et 14 jours, et non à 61 ans comme dans le tableau familial. Sur la photo de la devanture, la légende la situe aux côtés de son frère Willy.'),
    (901002,'Pierre Auguste','PIEPER','M','23 JAN 1903','Sarrelouis (Saarlouis)','7 JUL 1990','Freyming-Merlebach','C D PP8 PP2 PPM16 PPI90',
     'Dit Auguste. Le fichier Insee porte SAARLOUIS en toutes lettres. Décès n° 204.'),
    (901003,'Frédéric','PIEPER','M','23 JAN 1903','Sarrelouis (Saarlouis)','23 JAN 1903','Sarrelouis (Saarlouis)','C D',
     'Jumeau mort-né de Pierre Auguste. Prénom de mémoire familiale. Le tableau simplifié précise qu’il n’avait pas reçu de prénom à la naissance.'),
    (901004,'Pauline Marie','PIEPER','F','OCT 1905','Merlebach','5 OCT 1997','Freyming-Merlebach','C D PP8 PPI97',
     'Dite Paula. Marie Pauline dans le tableau et au mariage, Pauline Marie au décès. Le décès de Madeleine confirme les prénoms de ses parents, Jean Jacques Kreuz et Pauline Marie Pieper. Le fichier des décès donne le 9 octobre, les tableaux le 7.'),
    (901005,'Joséphine Élisabeth','PIEPER','F','12 DEC 1907','Merlebach','1954','','C D PPM17 PJE20 PJE21','Dite Élise. Le relevé de naissance de 1907 et celui du décès en 1954 donnent Joséphine Elisabeth avec les mêmes filtres sur les parents. Le jour de naissance vient de la famille. Au 26 janvier annoncé dans le journal du 28, elle aurait 46 ans révolus, dans sa 47ᵉ année. Jour du décès à vérifier.'),
    (901006,'Paula Jeanne','PIEPER','F','22 SEP 1917','Merlebach','16 FEB 2006','Freyming-Merlebach','C D PP8 PPI06',
     'Dite Jeanne ou Jeannelé. W06 nomme son mari Jean Jules Meneghetti, W12 l’appelle Hans. Les relevés du mariage recoupent les prénoms. Les deux enfants du premier mariage de son époux ont un foyer séparé. Pour le marchand du 11, rue de Forbach, il reste à établir le métier de Jean Jules.'),
    (901007,'Madeleine Catherine','BABILON','F','5 JUN 1904','Merlebach','21 FEB 1983','Freyming-Merlebach','BR9 PP2 PP3 PP9 PPM16 PPI83 PPM37 PPM38 YKM7 PPM39 PJB1 PJB2 PJB3 PJB5 PJB7 PJB4 VS73','En 1933, Auguste est dit gendre d’un cheminot Babilon. Michel Babilon, facteur enregistrant à Merlebach, figure au palmarès de 1932. Dans le relevé du mariage de 1927, on trouve Madeleine Catherine Babillon avec deux l. Les entrées du père et de la mère donnent Michel Babillon et Marie Catherine Bernecker. La presse cite le même couple en 1937. Filiation très probable à vérifier sur l’acte n° 19 ou la naissance de 1904. Le 11 août 1937, la nécrologie donne 58 ans au cheminot retraité, un an de moins que le relevé. Elle mentionne trois enfants adultes sans les nommer. Le relevé de 1904 et celui de 1907 donnent à Madeleine un frère très probable, Albert Michel Joseph. Les actes de naissance permettraient de le vérifier.'),
    (901008,'Micheline Catherine Madeleine Augustine','PIEPER','F','18 MAR 1928','Merlebach','6 MAY 2026','Freyming-Merlebach','PP4 PP8 PP12 BR9 D2 ECO1 ECO2 PPI26 PPV26',
     'Camarade de classe puis nièce par alliance d’Yvette Breyer. Naissance n° 66 et décès n° 87.'),
    (901009,'Albert Michel Auguste','PIEPER','M','18 MAR 1933','Merlebach','3 MAY 2021','Sarreguemines','BR9 PP8 PP9 PPM16 BUC3 PPI21A',
     'La chronique du 23 mars 1933 annonce ses trois prénoms. Apprenti chez son oncle Willy. Décès n° 249, daté du 3 mai dans le relevé de l’Insee et dans l’avis de la famille. Le bulletin municipal donne le 5 mai.'),
    (901010,'Adrien Victor Raymond','THOMAS','M','20 MAY 1924','Silly-en-Gouffern (Orne)','30 DEC 1999','Freyming-Merlebach','BR9 PP5 PP12 PPI00','Décès n° 363. Le fichier de 2000 précise les trois prénoms et les lieux. Les deux dates concordent avec celles du tableau familial.'),
    (901011,'Monique Suzanne','HOUDART','F','26 DEC 1933','Moussy (Marne)','3 JAN 2024','Forbach','PP10 PP11 BR9 BUC4 PPI24 PPMOUS',
     'Son avis et celui de son époux confirment la graphie Houdart. Décès n° 10.'),
    (901012,'Jean-Marc Georges Auguste','PIEPER','M','7 AUG 1958','Épernay (Marne)','10 MAR 2021','Moussy (Marne)','PP8 PP9 PP10 PPI21J',
     'Décès n° 1. Une activité viticole est inscrite au nom de Jean-Marc Pieper à Moussy le 18 décembre 1998. Identité à contrôler.'),
    (901013,'Thierry Albert André','PIEPER','M','20 MAR 1960','Épernay (Marne)','11 JUL 1982','Lunéville (Meurthe-et-Moselle)','PP8 PP9 PP10 PPI82',
     'Décès n° 227, à 22 ans.'),
    (901014,'Michel','THOMAS','M','11 DEC 1953','','1956','','BR9 C PP12',
     'Le tableau familial et l’avis de sa mère précisent qu’il est mort à trois ans.'),
]
pieper_families = [
    (901020,901002,901007,[901008,901009],'9 MAY 1927','PP2 PP3 BR9 PP9 PJB1 PJB2 PJB3'),
    (901021,901010,901008,[910021,901014,910022,910023],'21 MAY 1948','W04 PP5 BR9 PP12'),
    (901022,901009,901011,[901012,901013,910032],'','W02 PP9 PP10 BR9'),
]
# Family charts dated December 2014. Leave unrecorded surnames and
# partners empty. A union with no wedding information is not a marriage.
recent = [
    (910001,'Marie-Jeanne','PIEPER','F','1953','B'),
    (910002,'Henri','PIEPER','M','1955','B'),
    (910003,'Marie-Claire','PIEPER','F','1956','B W01'),
    (910004,'Charles','MAGER','M','1951','W01'),
    (910005,'Fabrice','','M','1976','W01'),
    (910006,'Angèle','','F','1979','W01'),
    (910007,'Sandrine','','F','1980','W01'),
    (910008,'Jean-Luc','GOSSÉ','M','','W01'),
    (910009,'Cédric','','M','','W01'),
    (910010,'Fabrice','PIERRARD','M','','W01'),
    (910021,'Monique','','F','1949','W04'),
    (910022,'André','','M','1955','W04'),
    (910023,'Alain','','M','1963','W04'),
    (910024,'Marie-Anne','HECTOR','F','','W04'),
    (910025,'Nathalie','ALLMANG','F','','W04'),
    (910032,'Isabelle','','F','','W02 PP10'),
]
for start,names,source in [
    (910011,['Étienne','Élodie','Léo','Ève','Rose'],'W01'),
    (910026,['Amandine','Sébastien','Nicolas','Margaux','Tiphaine','Florian'],'W04'),
    (910033,['Mathieu','Pauline','Élodie','Samantha'],'W02'),
]:
    for i,name in enumerate(names,start):
        recent.append((i,name,'',{910026:'F',910027:'M'}.get(i),'',source))
# None indicates no marriage asserted, blank means marriage without a date.
recent_families = [
    (910001,910004,910003,[910005,910006,910007],'12 OCT 1974','W01'),
    (910002,910008,910006,[910011,910012],'','W01'),
    (910003,910009,910006,[910013],None,'W01'),
    (910004,910010,910007,[910014,910015],'','W01'),
    (910005,910022,910024,[910026,910027],'','W04'),
    (910006,910023,910025,[910028],'','W04'),
    (910007,None,910026,[910029,910030],None,'W04'),
    (910008,910027,None,[910031],None,'W04'),
    (910009,901012,None,[910033,910034],None,'W02'),
    (910010,None,910032,[910035,910036],None,'W02'),
]
siblings_willy=[row[0] for row in pieper[:6]]
siblings_gerard=[910001,910002,910003]
origin={i:4 for i in siblings_willy}
origin.update({i:2 for i in siblings_gerard})
unions=defaultdict(list)
for family,dad,mum,children,wed,refs in pieper_families+recent_families:
    for child in children:origin[child]=family
    for parent in (dad,mum):
        if parent:unions[parent].append(family)
assert links[8,9][0]==4

def association(i,relation,refs=('FAM',)):
    raw(f'1 ASSO @I{i}@')
    raw(f'2 RELA {relation}')
    cite(refs,2)
raw('0 HEAD')
raw('1 SOUR RacinesPieper')
raw('2 NAME Racines de Nicolas Pieper')
raw('1 SUBM @U1@')
raw('1 GEDC')
raw('2 VERS 5.5.1')
raw('2 FORM LINEAGE-LINKED')
raw('1 CHAR UTF-8')
raw('1 LANG French')
text_line(1,'NOTE','Fichier de travail contenant des données de personnes vivantes et des hypothèses non vérifiées. Respecter les restrictions de chaque fiche.')
text_line(2,'CONT','Source Acknowledgments · Guides de recherche du 2 janvier 2027')
for credit in data['researchCredits']:
    text_line(2,'CONT',credit)
raw('0 @U1@ SUBM')
raw('1 NAME Nicolas Pieper')
# Additional siblings in the same register, kept apart when the given names differ.
# Dates lues dans la colonne des baptêmes de Saint-Amarin (EDEPOT/141/RP/2).
# Vincentius figure déjà dans l’ascendance proposée, sous le numéro 716.
rimelin_baptisms={
    940037:('Joannes Petrus','M','7 MAY 1692','RM23','Le curé écrit Rimele. Sous une rature, il précise que Maria est fille de Jean Meyer.'),
    940038:('Ottilia','F','14 FEB 1694','RM24','Le père est inscrit sous la forme Rimele. La marraine se prénomme aussi Ottilia.'),
    940039:('Nicolaus','M','23 NOV 1696','RM25','Le registre porte « 23. 9bris ». Le millésime figure sur la page en regard.'),
    940017:('Anna Maria','F','OCT 1698','RM15','Entre Elisabetha et Catharina. Le jour paraît être le 15, lecture à confirmer.'),
    940040:('Catharina','F','22 SEP 1700','RM26','Une autre Catharina est baptisée en décembre 1704. Les sépultures des pages 274 à 277 ne permettent pas d’identifier la première fille. Le registre passe de juin 1700 à juin 1701.'),
    940041:('Catharina','F','17 DEC 1704','RM27','Dernier baptême de 1704. Le père est inscrit sous la forme Rümelin. Une sœur du même prénom a été baptisée en septembre 1700.'),
    940042:('Joannes Theobaldus','M','17 APR 1706','RM28','Le curé abrège Joannes en « Jo ». Joannes Krafft et Catharina Junckerin sont parrain et marraine.'),
    940043:('Joannes','M','7 JAN 1708','RM29','Premier baptême de 1708. À la ligne précédente, la mère porte le même nom, mais le père est Nicolas Korb.'),
    940044:('Josephus','M','9 JAN 1710','RM30','Premier baptême de 1710. Le nom de Catharina Junckerin revient parmi les marraines.')
}
# Même paroisse, registre précédent (EDEPOT/141/RP/1). Les décès sans
# filiation et les confirmations restent des pistes distinctes du baptême.
rimelin_older={
    940045:('Catharina','F','OCT 1663','HBRP49','HBRP109','Le jour manque. Le 18 septembre 1664, le registre mentionne une Catharina de moins d’un an. Le nom est pâle et les parents manquent.'),
    940046:('Maria','F','7 OCT 1664','HBRP49','','Le registre porte « 7mo 8bris ». Nicolaus et Catharina figurent aussi au baptême de sa sœur en 1663.'),
    940047:('Anna','F','MAY 1669','HBRP51','','Le jour semble être le 25. La ligne précédente est datée de septembre de la même année.'),
    940048:('Joannes Theobaldus','M','APR 1671','RM17','HBRP110 HBRP111','Il porte les prénoms de son père. Le jour semble être le 9. En avril 1675, le curé note la mort d’un enfant de quatre ans dont les prénoms et l’âge concordent. Les parents manquent.'),
    940049:('Jacobus','M','9 NOV 1673','HBRP54','HBRP82 HBRP112','Le registre porte « 9no 9bris ». Une liste de 1679 distingue un Jacobus dit Junior. Rien ne permet encore de lui attribuer le décès du 17 octobre 1681.'),
}
other_children = [
    (940033,90,'Elisabeth','WACHS','F','11 JUN 1820','Großrosseln (Sarre)','WX9 WX10 WX11',True,'Mariage proposé à Ludweiler avec Nikolaus Kessler, le 29 septembre 1849.'),
    (940034,90,'Johann','WACHS','M','30 DEC 1822','Großrosseln (Sarre)','WX9 WX10 WX12',True,'Mariage proposé à Ludweiler avec Barbara Kessler, le 5 février 1850.'),
    (940035,90,'Jean Baptiste','WACHS','M','11 AUG 1826','Großrosseln (Sarre)','WX22 WX23',True,'Mariage proposé à Petite-Rosselle avec Suzanne Decker le 13 avril 1850.'),
    (940031,2838,'Christine','MEYER','F','','Bitche','BT9 BT1',False,'Baptême inscrit à Bitche, famille de Hanviller.'),
    (940032,2838,'Nicolas','MEYER','M','','Bitche','BT10 BT1',False,'Le registre de Bitche donne la date de baptême.'),
    (940025,2838,'Apolline','MEYER','F','','','BT7 BT5 BT6 BT11 DBT4',False,'Fille de Georges Meyer et de Catherine Brücker. Son père assiste à son mariage à Bitche.'),
    (940022,2838,'Catherine','MEYER','F','','Bitche','BT2 BT1',False,'Fille de Georges Meyer et de Catherine Brücker. Le registre de Bitche donne son baptême.'),
    (940023,2838,'Anne','MEYER','F','','Bitche','BT3 BT1',False,'Le registre de Bitche donne son baptême.'),
    (940024,2838,'Marguerite','MEYER','F','','Bitche','BT4 BT1',False,'Fille de Georges et Catherine de Hanviller. La date est celle du baptême.'),
    (940019,10,'Mathilde','BREYER','F','25 JUL 1886','Wadgassen (Sarre)','KG7 KG8 KG13',True,'Décédée deux jours après sa naissance selon le relevé de Wadgassen.'),
    (940020,10,'Johann','BREYER','M','13 JUN 1887','Wadgassen (Sarre)','KG7 KG8 KG14',True,'Le premier Johann meurt en août 1887. Un second enfant reçoit le même prénom en 1888.'),
    (940021,10,'Johann','BREYER','M','6 APR 1888','Wadgassen (Sarre)','KG7 KG8 KG15',True,'Second Johann dans la notice n° 4596. La naissance de Karl Johann à Falck en 1903 est distincte.'),
    (940001,10,'Karl Johann','BREYER','M','13 JUN 1903','Falck','BR29 BR30',False,'Déclaré le 19 juin. Le père Christian, mineur, signe.'),
    (940002,10,'Josephina Maria','BREIJER','F','27 FEB 1907','Heerlen, Limbourg, Pays-Bas','MGS0 MGS2 MGS6 NL1 MGS15 MGS10 MGS25 MGS26 MGS27 MGS29 MGS31 MGS32 BR44 BR45 FI29 LB1 LB2 JBM1 JBM2 JBM3 LF11',False,'Née à cinq heures du matin à Morgenster, au n° 183. Acte n° 70 de Heerlen, volume 33, vue 127. La cité comptait 24 logements. Le même registre donne pour deux enfants nés à Morgenster le 19 septembre les numéros 181 et 176. Ces numéros sont probablement ceux du quartier. La correspondance avec les adresses ultérieures reste inconnue. Christian, 48 ans, mineur, signe Breyer. Sa femme Josephine Sabine Trunzler est déclarée sans profession. La table de Béning donne le prénom Joséphine lors du mariage avec Jean Muller en 1925. Le relevé du mariage donne Anne et la même date de naissance que Josephina Maria. L’identité de la mariée reste à confirmer. Une Joséphine Muller née Breyer est décorée à Merlebach en 1948 pour cinq enfants. Sans dossier nominatif, ni la distinction ni ce nombre d’enfants ne peuvent encore lui être attribués.'),
    (940003,10,'Catherine','BREYER','F','15 NOV 1909','Freyming','BR37 LB1 FI24 BR41 BR42 FI31 BRR8 BRR9 BRR20 BRR22 BRR23 BREI2000 BR7 BJO3 BJO4 BJO5 BJO6 BRR30 EVC416 EVC417',True,'Catharina dans la table des naissances, n° 54. L’année et le nom de sa mère concordent avec les critères du mariage de Catherine à Freyming en décembre 1928. Rattachement à confirmer. Le décret du 10 septembre 1947 nomme Catherine, née le 15 novembre 1909 à Freyming, femme de Jacques Schneider. Leur mariage de 1935 est établi. Le veuvage d’Aloyse reste à contrôler dans cet acte.'),
    (940004,10,'Paul','BREYER','M','18 SEP 1911','Freyming','BR37 LB1 FI24 BR31 BRR3 BRR10 BRR11 BRR15 BRP13 BRP14 BRP35A BJO7',True,'Le mariage avec Zina Cavallini figure à Freyming en décembre 1934. La presse cite Paul parmi les chanteurs de l’Union chorale et raconte la sérénade de ses camarades. En janvier 1935, le journal le donne secrétaire avec Paul Miller. En 1937 et 1939, il figure parmi les assesseurs du comité. Le nom de la mère dans le relevé concorde avec le travail de Luca Breyer. Le Journal officiel du 16 mai 1937 donne la date de naissance de Paul, son métier d’ouvrier mineur et le nom de son épouse Zina Cavallini. Tous deux sont naturalisés français.'),
    (940005,10,'Philippe','BREYER','M','26 AUG 1915','Freyming','BR38 LB1 FI24 MID1 BR31 BRR4 BRR5 BRR16 BRR17 BR7 BREI1994 BJO8',True,'Naissance n° 115 dans la table de Freyming. Les deux mariages avec Elfriede Hildegarde Schmitt puis Alphonsine Françoise Martine ressortent avec le nom Trunzler pour sa mère. La filiation reste à contrôler dans les actes. Le décret du 11 octobre 1947 le naturalise français. Freyming et la date complète de sa naissance concordent. Référence 722 X 38–57.'),
    (940006,13,'Sophie','WALTER','F','19 APR 1913','Merlebach','WUS6 WUS7 FI17 LY66 LY42 LY43 MKP14 SRW1',True,'La presse annonce son mariage avec le mineur Louis Rinner en 1932. Le 30 décembre 1939, le caporal Alfred Rothenmacher cherche à joindre Sophie Rinner née Walter, de Stiring-Wendel. La rubrique des évacués ne précise ni son lieu d’accueil ni le lien entre eux.'),
    (940007,13,'Alfred','WALTER','M','13 JUN 1914','Merlebach','WUS6 FI17 LY66 LY67',True,'Le décès du 10 septembre 1914 au même nom reste à contrôler.'),
    (940008,13,'Anne Marie','WALTER','F','17 JUL 1918','Merlebach','WUS6 WUS8 FI17 LY66 LY68 FI10 FI11 MKP12 MKP13',True,'Mariage probable avec Léon Mank en 1938.'),
    (940009,13,'Alfred Georges','WALTER','M','26 MAY 1921','Merlebach','WUS6 WUS9 FI17 LY66 WA1',True,'Frère possible de Rose. Comparer les parents au décès n° 361 de 2008 et au mariage de Rose. Un Alfred Walter de Merlebach figure dans la liste de Lyngdal publiée en 1945. Le journal ne donne pas son âge. L’identité reste à vérifier sur les listes norvégiennes ou dans le carton F/9/3412 à Pierrefitte.'),
    (940010,12,'Johann','LEYDINGER','M','9 AUG 1904','Sainte-Marie-aux-Chênes','LY25 LY23 AMW111 AMW104 AMW105',False,'Un Jean Leydinger de Sainte-Marie-aux-Chênes, mineur de 22 ans au puits Simon, paraît dans Le Messin en mars 1927. En 1934, François et Jean Leidinger sont cités comme frères. Les âges publiés concordent. Mariage avec Sophie Porta à Schœneck le 26 septembre 1927, porté en marge de la naissance.'),
    (940011,96,'Élisabeth','KIEFFER','F','6 DEC 1817','Falck','TE12 TE13',False,'Son père, Pierre Kieffer ou Leydinger, la reconnaît à la naissance.'),
    (940012,96,'Marguerite','LEIDINGER','F','28 APR 1830','Falck','TE18',False,'Déclaration de son père Pierre, charpentier à Falck.'),
    (940013,768,'Anne Marguerite','LEIDINGER','F','','Téterchen','TE10',False,'Baptême de 1718, à distinguer de celui de Simon en 1721.'),
    (940014,384,'Marguerite','LEIDINGER','F','11 OCT 1754','Téterchen','TE9',False,'Fille du cordonnier Simon et de Marguerite Schneider.'),
    (940015,385,'Jean Nicolas','POSSERT','M','','Falck','TE21 TE4 TE16',False,'Tisserand et témoin des mariages de sa sœur Anne.'),
    (940016,88,'Catherine','KUPPER','F','','Ormersviller','OR3 OR4 WRN2',False,'Épouse Frédéric Bour en 1814. Sa mère Cécile et elle font une croix au mariage. Albert Buchheit la fait naître vers 1786 et mourir à Ormersviller le 4 février 1868.'),
    (940018,192,'Anne Marie','LEIDINGER','F','11 SEP 1789','Téterchen','TE25 TE26',False,'Son père Peter Leidinger signe le baptême le jour même.'),
    *((i,716,name,'RIMELIN',sex,'','Heimsbrunn (Haut-Rhin)',source,False,note)
      for i,(name,sex,_,source,note) in rimelin_baptisms.items()),
    *((i,1432,name,'RIMELIN',sex,'','Heimsbrunn (Haut-Rhin)',source,False,note)
      for i,(name,sex,_,source,_,note) in rimelin_older.items())
]
# Les mariages renseignés sur la fiche d’un enfant sont ceux de ses parents.
for n,p in ppl.items():
    ref='EP'+str(n)
    if ref not in p['sources']:continue
    birth_refs.setdefault(n,[ref])
    death_refs.setdefault(n,[ref])
    if p.get('wedding') and p.get('father'):
        marriage_refs.setdefault(n,['EP'+str(p['father']),'EP'+str(p['mother'])])
birth_refs.update({46:['ESC1','SIE2'],47:['ESC1','EP47'],184:['VEC14'],368:['VEC19'],369:['VEC18'],371:['MIT1'],739:['VEC25']})
death_refs.update({6000:['TYS9'],6001:['TYS8']})
death_refs.update({2954:['VEC44'],2955:['VEC43'],1472:['VEC38'],1473:['VEC39'],1474:['VEC41'],1475:['VEC42'],742:['MIT2'],743:['MIT3'],23:['SIE26','BMP8','BMP9','BMP10','EP23'],47:['SIE24'],184:['VEC13'],368:['VEC16'],369:['VEC31','VEC32','VEC36'],736:['VEC17'],737:['VEC23'],738:['VEC24'],739:['VEC22'],1476:['VEC29'],1477:['VEC30'],1478:['VEC26'],1479:['EP1479','VEC28']})
marriage_refs.update({23:['ESC1','ESC2','ESC3'],371:['MIT4','MIT5'],368:['VEC37','EP736','EP737'],184:['VEC15'],369:['VEC20','VEC21']})
birth_refs.update({185:['EYW2','EYW1']})
marriage_refs.update({92:['EYW1'],185:['EYW5']})
birth_refs.update({47:['ESC6','ESC1'],94:['ESC9','ESC4'],95:['EYW8','ESC4'],188:['NIE1','ESC8'],189:['ESC10','ESC8'],190:['EYW7'],191:['EYW10'],376:['NIE2','EP376'],377:['THA1'],754:['KUT1','BCH1'],1508:['BCH2'],1509:['BCH3'],3016:['RAH1','BCH4'],3017:['BCH4'],3018:['BCH3'],3019:['BCH3'],6032:['BCH5']})
death_refs.update({188:['ESC7','ESC4'],191:['EYW9','ESC4'],376:['NIE2'],377:['THA1'],754:['THA2','BCH1'],1508:['KUT2','KUT4'],1509:['KUT5'],3016:['RAH1'],3017:['RAH2','BCH4'],3018:['BCH3'],3019:['BCH3'],6032:['BCH5']})
marriage_refs.update({47:['ESC4','ESC5'],94:['ESC8'],95:['EYW7','ESC4'],754:['KUT3','KUT1']})
birth_refs.update({6038:['BCH9'],6039:['BCH10','KUT11']})
death_refs.update({3018:['KUT6','BCH11'],3019:['KUT7','BCH8'],6038:['KUT10','BCH9'],6039:['KUT11','BCH10']})
marriage_refs.update({60:['RZT32','RZH37'],63:['CH27','RZT159']})
birth_refs.update({72:['PMH1','M11'],146:['PMH38','PMH42'],147:['PMH39','PMH41','PMH43']})
death_refs.update({72:['M11'],146:['PMH38','PMH40'],147:['PMH39','PMH41','PMH43']})
marriage_refs.update({36:['M11','PMH3','SAVM2','SAVM3'],18:['M7','PMH4','PMH5'],73:['PMH38','PMH39','PMH42'],146:['PMH44']})
# Familles proposées pour les branches de Nalbach, Pachten, Hemmersdorf et Saint-Avold.
prh_doubt = (77, 135, 154, 155, 266, 267, 270, 310, 311, 533, 534, 620, 621, 1066, 1067, 1068, 1243, 2134, 2136, 2486, 4268, 4272, 4972, 4973, 8536, 8544, 9944, 9945, 9946, 9947, 17072, 19888, 19889, 19890)
prh_refs={n:[k for k in rec['sources'] if k.startswith('PRH') and not k.startswith('PRHG')] for n,rec in ppl.items() if any(k.startswith('PRH') for k in rec['sources'])}
for n,refs in prh_refs.items():
    if n in (155,620) or n in (540, 541, 1066, 1067, 2132, 2134, 2135, 4268, 8536, 17072, 34144, 1068, 1069, 2136, 2137, 4272, 4273, 8544, 17088, 1240, 1241, 1242, 1243, 2486, 2487, 4972, 4973, 9944, 9945, 9946, 9947, 19888, 19889, 19890, 19891, 19892, 19893, 19894, 19895, 39776, 39777, 39778, 39780, 39781):
        birth_refs[n]=death_refs[n]=refs
death_refs[310]=['PRHL1']
death_refs[621]=['PRHL2','PRHL6']
marriage_refs.update({77:['PRHL42'],135:['MZ11','PRHF3','MZF1','MZF2'],155:['PRHL1'],266:['SAL11','PRHP1'],621:['PRHL11','PRHL12']})
# Dossiers de Juvelize, Ancy et Moncourt. Les relevés de mariage ne prouvent pas à eux seuls les filiations.
birth_refs.update({118: ['LRTC40', 'LRTB41'], 119: ['LRTC30', 'LRTB32'], 236: ['LRTB41'], 237: ['LRTB41'], 238: ['LRTC30', 'LRTB31', 'LRTB32'], 239: ['LRTC30', 'LRTB31', 'LRTB32'], 472: ['LRM756'], 473: ['LRM756'], 474: ['LRTB41'], 475: ['LRTB41'], 944: ['LRTB41'], 945: ['LRTB41'], 946: ['LRM472'], 947: ['LRM472'], 1888: ['LRTB41'], 1889: ['LRTB41'], 1893: ['LRM172'], 1894: ['LRM184'], 1895: ['LRM184'], 3784: ['LRM157'], 3785: ['LRTB41'], 116: ['LRTD5'], 232: ['LRTC50'], 233: ['LRTD1'], 464: ['LRTC50', 'LRTB51', 'LRTD3', 'LRTE7'], 928: ['LRTD3', 'LRTE7', 'LRTD4'], 929: ['LRTD3', 'LRTE7', 'LRTD4', 'LRTB50'], 466: ['LRTD1', 'LRTD18', 'LRTE8'], 932: ['LRTE8', 'LRTE9', 'LRTH1'], 933: ['LRTD17'], 934: ['LRTE10', 'LRTD17'], 935: ['LRTE10', 'LRTE11', 'LRTD17'], 1870: ['LRAL2'], 1871: ['LRAL6']})
death_refs.update({118: ['LRTC40', 'C3'], 119: ['LRTC30', 'LRTB32'], 236: ['LRTB41'], 237: ['LRTB41'], 238: ['LRTC30', 'LRTB31', 'LRTB32'], 239: ['LRTC30', 'LRTB31', 'LRTB32'], 472: ['LRTB41'], 473: ['LRTB41'], 474: ['LRTB41'], 475: ['LRTB41'], 944: ['LRTB41'], 945: ['LRTB41'], 946: ['LRM472'], 947: ['LRM472'], 1888: ['LRTB41'], 1889: ['LRTB41'], 1892: ['LRTB41'], 1893: ['LRM172'], 1895: ['LRM184'], 3785: ['LRTB41'], 232: ['LRTC50'], 233: ['LRTD1'], 464: ['LRTC50', 'LRTB51', 'LRTD3', 'LRTE7'], 465: ['LRTC50', 'LRTB51', 'LRTD3', 'LRTE7'], 928: ['LRTD3', 'LRTE7', 'LRTD4'], 929: ['LRTD3', 'LRTE7', 'LRTD4', 'LRTB50'], 466: ['LRTD1', 'LRTD18', 'LRTE8'], 467: ['LRTD1', 'LRTD18', 'LRTE8', 'LRTE10'], 932: ['LRTE8', 'LRTE9', 'LRTH1'], 933: ['LRTD17'], 934: ['LRTE10', 'LRTD17'], 1870: ['LRAL2'], 1871: ['LRAL6'], 3742: ['LRAL1']})
marriage_refs.update({59: ['LRTC30', 'LRTC40'], 118: ['LRM681', 'LRTB41'], 119: ['LRTB31', 'LRTB32'], 236: ['LRM756'], 237: ['LRM437', 'LRTB41'], 472: ['LRM284', 'LRTB41'], 473: ['LRM472'], 944: ['LRM127', 'LRTB41'], 946: ['LRM172'], 947: ['LRM184'], 116: ['LRTC50', 'LRTD1'], 232: ['LRTD3', 'LRTE7'], 464: ['LRTD4', 'LRTE7'], 233: ['LRTE8'], 466: ['LRTE9', 'LRTH1'], 467: ['LRTE10'], 934: ['LRTE12'], 935: ['LRAL1'], 1870: ['LRAL3']})

marriage_refs.setdefault(36,[]).extend(['GHM35', 'GHM51'])
marriage_refs.setdefault(37,[]).extend(['GHM58'])
marriage_refs.setdefault(146,[]).extend(['GHM40', 'GHM60', 'GHM61'])
marriage_refs.setdefault(319,[]).extend(['GHM13', 'GHM15', 'GHM17', 'GHM55'])
marriage_refs.setdefault(2514,[]).extend(['GHM6', 'GHM7', 'GHM1'])
marriage_refs.setdefault(734,[]).extend(['GHM62', 'GHM63'])

# Le statut porte sur le lien entre l’enfant et ses parents. Une union peut
# être établie même si le rattachement de la génération suivante reste ouvert.
birth_refs[17]=['PLU5']
death_refs[35]=['PLU7']
# Nalbach et Pachten. L’année de naissance et le baptême sont deux informations distinctes.
birth_refs[266]=['SAL4','PRHP2','PAU9']
death_refs[266]=['SAL4','PAU11']
marriage_refs[133]=['SAL4','PAU7','PAU9','PAU10']
marriage_refs[266].extend(['PAU12','PAU13','PAU14','PAU15'])
uncertain_parentage = {
    186,372,  # Le mariage de Siewiller et les deux Jean Kling.
    37,74,  # Les deux Catherine Foltz de Betting et la filiation de Jean.
    113,117,227,235,454,455,  # Les deux chemins proposés vers le couple Caps et Florentin.
    7207,  # Catherine Prieur, née vers 1603, mariage des parents proposé en 1605.
    1538,1539,3078,6156,  # Pistes Schneider et Eblinger à confirmer.
    121,242,319,2514,  # Parents des Frison, d’Anne Haman et de Simon Schmitt à vérifier.
    133,532,  # Les familles Augustin restent à contrôler sur les registres de la Sarre.
    17,  # Le mariage de 1852 et les baptêmes de 1825 et 1826 restent à lire.
    32,  # Le baptême de Joachim et les pièces de son mariage restent à lire.
    # Familles proposées au-delà des Weis de Schwarzenholz
    207,410,413,825,826,827,1649,1650,1651,1652,1653,1654,1655,3297,3299,3302,3303,6594,6595,13188,13189,13190,13191,26378,
    57,114,115,228,229,231,462,463,924,926,927,1854,1855,
    *prh_doubt, 7,12,13,56,72,90,102,103,179,180,181,192,204,205,206,207,
    356,357,358,359,360,361,362,363,384,392,411,412,413,415,713,714,716,717,
    722,723,724,725,726,727,823,824,1432,1455,1648,2910,2911,4229,5029,
    # De Schwarzenholz aux familles de Herchenbach et de Bietschied
    822,1644,1645,1646,1647,3290,6581,13162,13163,26324,26326,52652,
    # Filiations proposées dans la compilation Dancourt–Boudry
    393,394,395,785,1570,3140,
    # Branches de Juvelize, Moncourt et Ancy
    116,118,119,232,233,236,237,238,464,466,467,472,473,932,933,934,935,
    944,946,947,1892,1893,1895,
}

# Relevés de Schwarzenholz et des paroisses voisines
for n,p in ppl.items():
    record='WZ'+str(n)
    if record in p['sources']:
        birth_refs[n]=death_refs[n]=[record]
death_refs[206]=['SW6','WZG206']
birth_refs.update({225:['JRF2','C1'],450:['C1','C2'],451:['JRF2','JRF12','C1'],935:['MNC1','LRTE10']})
birth_refs.update({454:['BIS1'],455:['C1','C3','BIS14'],227:['C1','C3'],235:['C3','BIS15'],908:['C3','BIS7'],909:['C3','BIS7']})
death_refs.update({454:['C1','C3','BIS15','BIS16'],227:['C1','C3'],235:['C3','BIS15'],908:['C3','BIS7'],909:['C3','BIS7']})
marriage_refs[113]=['C1','C3','BIS21','BIS22']
marriage_refs[117]=['C3','BIS15']
birth_refs.update({37:['E','BTF6','BTF15','M8'],74:['M13','M1','BTF4','BTF5'],75:['M14','BTF1','BTF2','BTF3']})
death_refs.update({37:['M8','M13'],74:['M13','BTF4'],75:['M14','BTF2']})
marriage_refs[37]=['M13','M14','BTF1','BTF5']
marriage_refs[18]=['PMH4','BTF9','BTF10']
birth_refs[118].append('MNC2')
birth_refs[119].append('MNC2')
death_refs[451]=['JRF2','JRF12']
marriage_refs[225]=['JRF1','JRF2']
marriage_refs[59].append('MNC2')
marriage_refs[935].extend(['MNC1','MNC11'])
marriage_refs.setdefault(112,[]).append('JRF16')
birth_refs[50]=['SM1858','SM18821']
birth_refs[51]=['SM18821','SM1405']
death_refs[50]=['SM1858','SM1405','MV3']
death_refs[51]=['SM1405','MV4','KBANNAR']
for n in (786,787,788,789,790,791,1570,1571,3140,3141,6280):
    birth_refs[n]=death_refs[n]=[code for code in ppl[n]['sources'] if code.startswith('DB')][:2]
marriage_refs[51].extend(['WZ102','WZ103'])
marriage_refs.update({413: ['WZ826', 'WZ827'], 826: ['WZ1652', 'WZ1653'], 1654: ['WZ3308', 'WZ3309'], 1653: ['WZ3306', 'WZ3307', 'WZP136', 'WZB459'], 825: ['WZ1650', 'WZ1651'], 6594: ['WZP15', 'WZP82', 'WZGCON', 'WZGBLASS']})

# Les inventaires de registres ne témoignent pas du contenu des actes.
joachim = ['PLJ1','PLJ2','P7','PLJ3','PLJ4','PLJ5','PLJ6']
birth_refs[32]=death_refs[32]=joachim
birth_refs[33]=death_refs[33]=['PLM1','PLM2','PLM3','PLM4','PLM5']
marriage_refs[16]=joachim
marriage_refs[736]=['WYP5','EP1472','EP1473']
marriage_refs[739]=['WYP14','WYP16','EP1478','EP1479']
death_refs[2957]=['WYP23','WYP31','WYP24']
marriage_refs[1478]=['WYP15','EP2956','EP2957']

# Les jours de naissance, de baptême et de déclaration sont distingués dans les registres.
birth_refs.update({378:['ESC13'],379:['ESC14']})
death_refs.update({95:['ESC15'],189:['ESC11'],190:['EYW11'],378:['ESC13'],379:['ESC14'],
                   758:['ESC14'],759:['ESC14'],5408:['SFT241'],5409:['SFT246']})

# Hargarten-aux-Mines. Les baptêmes de 1750 et de 1757 distinguent les deux foyers de Pierre Borr.
birth_refs.update({389:['HAR3'],778:['TE37']})
death_refs.update({389:['FK12'],778:['HAR8'],779:['HAR6']})
marriage_refs.update({194:['FK15'],389:['HAR1','HAR2'],778:['FKG9','FKG10'],779:['FKG11','FKG12']})

# Téterchen, Hargarten et Vaudreching. Les Berviller, nommés aussi Altenmeyer et Anthonmeyer, les Borr et les Meyer.
birth_refs.update({768:['TE6','TE7'],1558:['TE38'],1564:['FK27']})
death_refs.update({1556:['TE47'],1558:['HAR12'],1559:['HAR11'],3116:['VAU3'],3117:['TE41'],3118:['HAR16'],3119:['HAR17','HAR19'],6232:['VAU1'],6233:['VAU2']})
marriage_refs.update({779:['HAR10'],1559:['HAR15']})

# Mariaposching et Berg, en Basse-Bavière. Les registres donnent des baptêmes et des sépultures.
birth_refs.update({3084:['FK125','FK126','FK140'],3098:['FK121'],6168:['FK127'],6169:['FK128']})
death_refs.update({6168:['FK127'],6169:['FK128'],12336:['FK131'],12337:['FK132'],12338:['FK137']})
marriage_refs.update({3084:['FK126','FK125'],6168:['FK129']})

birth_refs[8]=['PSG1','D']
birth_refs[9]=['MD3','PSG1']

def extra_unions(n):
    for a,b,first,second,ref in parentes.relations:
        if n==a:association(b,first,ref.split())
        if n==b:association(a,second,ref.split())
    for f,dad,mum,*_ in parentes.unions:
        if n in (dad,mum):raw(f'1 FAMS @F{f}@')

birth_refs[317]=['E']
birth_refs[1500]=death_refs[1500]=['BIR93']
death_refs[1268]=['E','LAP2','LAP1']
death_refs[11112]=['RSRB146']
death_refs.update({12:['CIV28E','L9'],13:['CIV28E','L9']})
for n in sorted(ppl):
    p=ppl[n]
    person(n,p['given'],p['surname'],'M' if n==1 or n%2==0 else 'F',n in (1,3,7),'Willy' if n==4 else '')
    for ev,field,loc,refs in [('BIRT','birth','bp',birth_refs),('DEAT','death','dp',death_refs)]:
        if p[field] or p[loc]:
            event(ev,p[field],p[loc],refs.get(n,()))
            if n==39 and ev=='BIRT':
                text_line(2,'NOTE','Victoire Manck dans le registre commun à Kirsch et Apach. Le 11 est la lecture la plus probable du jour manuscrit. La date du 12 avril donnée auparavant reste à comparer au mariage de 1845.')
    if n==1500:event('BURI','15 JAN 1742','Siewiller (Bas-Rhin)',['BIR93'])
    if n==454:event('BAPM','6 SEP 1740','Bisping',['BIS1'])
    if n==908:occupation('Manœuvre',['BIS1'],'6 SEP 1740','Bisping')
    if n==1:
        event('BAPM','18 OCT 1992','Merlebach (église de la Nativité)',['LV5'])
        text_line(2,'NOTE','Acte de baptême n° 88.')
    if n==2:occupation('Installateur sanitaire',['A'],'SEP 1992')
    if n==4:
        occupation('Apprenti ferblantier',['PPM1'],'1931','Merlebach')
        event('EVEN','11 SEP 1931','Merlebach',['PPM1','PPM18','PPM19'])
        text_line(2,'NOTE','Bronze parmi les apprentis ferblantiers. Le rectificatif du 15 septembre précise que seuls les diplômes indiquant le métal sont distribués.')
        occupation('Ferblantier-installateur',['PPM3','PPM4','PPM5','PPM6','PPM34'],'1933','Merlebach')
        event('EVEN','18 APR 1937','Merlebach',['PPM5'])
        text_line(2,'NOTE','Annonce de réouverture de la ferblanterie après le service militaire.')
        event('EVEN','FEB 1939','Merlebach',['PPM7','PPM25'])
        text_line(2,'NOTE','Élection de Guillaume Pieper comme assesseur de l’Union des artisans de Merlebach et Freyming annoncée dans la presse.')
        occupation('Plombier et commerçant',['P10','ENT2','ENT7','PPM29','SIR88'])
        text_line(2,'NOTE','Métier indiqué par André Thomas. Sirene enregistre une entreprise de couverture et plomberie au nom de Guillaume Pieper.')
    if n==5:
        occupation('Commerçante retraitée',['CIV28Y'])
        occupation('Entreprise individuelle de couverture à son nom',['ENT1','ENT6','SIR88','SIR88D'],'FROM 26 OCT 1988 TO 31 MAR 1993','Freyming-Merlebach')
        text_line(2,'NOTE','Sirene enregistre une succession avec continuité économique le 26 octobre 1988. Les tâches exercées personnellement ne sont pas précisées.')
        raw('1 EVEN')
        raw('2 TYPE Communion solennelle')
        raw('2 DATE 9 JUN 1941')
        raw('2 PLAC Merlebach')
        cite(['D2','BR9','ECO2'],2)
    if n==6:
        occupation('Mineur',['L9','R1'])
        raw('1 EVEN')
        raw('2 TYPE Sauvetage au puits Reumaux')
        raw('2 DATE 11 APR 1962')
        raw('2 PLAC Merlebach')
        text_line(2,'NOTE','Le Républicain Lorrain situe le retour au jour à 13 h 55. La durée varie selon les récits. Le Luxemburger Wort nomme les deux mineurs et signale les conduites restées intactes.')
        cite(['R1','R2','R4','R7','R8','R9','R14'],2)
    if n==8:
        occupation('Ferblantier',['PSG1'],'8 FEB 1901','Sarreguemines')
        occupation('Compagnon ferblantier',['PSG5'],'11 DEC 1901','Sarreguemines')
        occupation('Plombier',['D'])
    if n==16:
        occupation('Forgeron',['PSG1'])
        text_line(2,'NOTE','Lecture de Schmiedes sur le mariage de son fils en 1901, après le décès de Wilhelm.')
    if n==17:event('RESI','8 FEB 1901','Sarrelouis (Saarlouis)',['PSG1'])
    if n in (8,9):event('RESI','8 FEB 1901','Sarreguemines',['PSG1'])
    if n in (18,19):event('RESI','8 FEB 1901','Merlebach',['PSG1'])
    if n==694:event('BAPM','16 DEC 1725','Völklingen (Sarre)',['SRX5','SRX6'])
    if n==1389:event('BAPM','18 FEB 1691','Völklingen (Sarre)',['SRX5','RSRP41'])
    if n in (694,695,1389,1391):
        event('CONF',{694:'1740',695:'1742',1389:'1705',1391:'1721'}[n],refs=['SRX5'])
    if n==82:event('BAPM','','Konfeld (Sarre)',['YIL3'])
    if n==667:event('BURI','27 OCT 1747','Bettingen (Sarre)',['HVS21'])
    if n==2704:event('BAPM','APR 1640',p['baptismPlace'],['SFT68'])
    if n==10:
        event('BAPM','9 SEP 1897','Hamborn (Allemagne)',['DU4'])
        text_line(2,'NOTE','RBO 193, p. 403, n° 544. Wilhelm, fils de Christian Breyer et de Josephine Sabine Trunzler. Domicile des parents à Fahrn.')
        occupation('Mineur',['JBV2','AN1','AN5'],'5 JAN 1927','Merlebach')
        event('NATU','5 JAN 1927',refs=['JBV1','JBV2','JBV5','JBV7','JBV8','ELC7','AN1','AN3','AN5'])
        text_line(2,'NOTE','Décret BB/34/458, document 11, f. 23. Dossier 15270 X 26, BB/11/9444. Remise de 17/20 des droits du sceau.')
    if n==11:
        raw('1 EVEN')
        raw('2 TYPE Réintégration dans la nationalité française')
        raw('2 DATE 5 JAN 1927')
        cite(['JBV3','JBV4','JBV6','JBV7','AN2','AN4','AN6'],2)
        text_line(2,'NOTE','Décret BB/34/458, document 8, f. 13. Dossier 15270 X 26, BB/11/9444. Remise totale des droits du sceau.')
    if n==6:
        association(930006,'Sœur possible',['MH10','T1','LY6'])
    if n==12:occupation('Mineur',['LMP5'],'1937','Merlebach')
    if n==13:
        raw('1 EVEN')
        raw('2 TYPE Médaille de bronze de la Famille française')
        raw('2 DATE 28 JUL 1938')
        text_line(2,'NOTE','Décret du 28 juillet publié au Journal officiel du 10 août 1938, page 9512. Six enfants à Merlebach.')
        cite(['JO3','JO4','JO5','JO6','JO7','JO8','LMP8'],2)
        raw('1 EVEN')
        raw('2 TYPE Fête des mères en l’honneur des médaillées')
        raw('2 DATE 14 MAY 1939')
        raw('2 PLAC Freyming')
        text_line(2,'NOTE','Salle Gabrys, 36 rue Principale. Les annonces des 11 et 12 mai et le compte rendu du 16 situent la cérémonie à Freyming. Mme Leydinger-Walter est la huitième des treize mères citées pour le bronze. Le compte rendu ne précise pas si elle était présente.')
        cite(['LMP9','LMP10','LMP20','LMP21'],2)
    if n==23:event('BURI','19 JUL 1937','Merlebach',['BMP8','BMP9','BMP11'])
    if n==44:occupation('Journalier',['NK1','NK2'],'15 NOV 1871','Merlebach')
    if n==22:occupation('Mineur',['BR14'],'12 APR 1894','Merlebach')
    if n==24:
        occupation('Mineur',['LY23','LY52'],'2 JAN 1904','Sainte-Marie-aux-Chênes')
        raw('1 EVEN')
        raw('2 TYPE Fin des obligations militaires')
        raw('2 DATE 10 NOV 1928')
        text_line(2,'NOTE','Metz, matricule 538, classe 1899. Une annotation distincte et non datée mentionne sept enfants vivants. Les prénoms ne sont pas donnés.')
        cite(['LY52'],2)
    if n==25:occupation('Domestique',['LY23'],'2 JAN 1904','Sainte-Marie-aux-Chênes')
    if n==44:
        occupation('Terrassier',['KA1'],'12 MAY 1859','Merlebach')
        occupation('Colporteur',['KP4'])
    if n==45:occupation('Journalière',['KA1'],'12 MAY 1859','Merlebach')
    if n==48:
        occupation('Ouvrier aux forges',['LF1'],'3 OCT 1874','Stiring-Wendel')
        occupation('Ouvrier aux forges',['LF2'],'5 NOV 1876','Stiring-Wendel')
        occupation('Charpentier',['LY26'],'6 JUN 1879','Stiring-Wendel')
        occupation('Charpentier',['LY53'],'6 APR 1882','Stiring-Wendel')
    if n==96:
        occupation('Charpentier',['LF7'],'12 MAY 1856','Falck')
        occupation('Charpentier',['BEX13'],'23 DEC 1873','Falck')
        occupation('Charpentier',['ANNL1'],'21 SEP 1874','Falck')
    if n==192:occupation('Charpentier',['LF9'],'13 MAR 1860','Falck')
    if n==194:occupation('Tisserand',['GA1'],'19 MAR 1820','Falck')
    if n==101:event('RESI','3 JUN 1858','Schwarzenholz (Sarre)',['SM1858'])
    if n in (50,51):
        event('PROP','7 NOV 1910','Pflugscheid (Sarre)',['AMW84','AMW87','AMW88'])
        text_line(2,'NOTE','Le tribunal cite les deux époux au registre de Güchenbach, article 752, 2 Kurzstraße. La date est celle de la première publication.')
    if n==50:
        occupation('Mineur',['SM18821'],'18 JAN 1882','Schwarzenholz (Sarre)')
        occupation('Mineur',['LY23'],'1904','Pflugscheid (Sarre)')
    if n==88:occupation('Journalier',['KA7','KA3'],'1831','Siersthal')
    if n==89:occupation('Journalière',['KA7','KA5'])
    if n in (96,97,194):occupation(p['occupation'],['LY30','LY31'],'1848','Falck')
    if n==192:occupation('Charpentier',['LY32'],'1819','Falck')
    if n==20:
        occupation('Mineur',['DU4'],'9 SEP 1897','Fahrn (Allemagne)')
        occupation('Mineur',['BR29'],'19 JUN 1903','Falck')
        occupation('Mineur',['MGS0'],'27 FEB 1907','Heerlen, Limbourg, Pays-Bas')
    if n in (20,21):event('RESI','27 FEB 1907','Heerlen, Limbourg, Pays-Bas',['MGS0'])
    if n in (84,168,338,676,1352):occupation(p['occupation'],['TJ'+str(n)])
    if n==181:occupation('Ménagère',['VA7'],'1844','Großrosseln (Sarre)')
    if n in (358,359):occupation(p['occupation'],['RM4'])
    if n==384:
        occupation('Fileur de laine',['TE4','TE3'],'1787','Téterchen')
        occupation('Journalier',['TE25','TE26'],'1789','Téterchen')
        occupation('Charpentier',['LY36'],'','Téterchen')
        text_line(2,'NOTE','Dans la déclaration du décès du fils en 1871.')
    if n in (392,394):occupation('Manœuvre',['SC10','SC11'],'1822')
    if n==396:occupation('Journalier',['SC22','SC12'],'','Folkling')
    if n==398:occupation('Journalier',['SC12','SC16'])
    if n==98:
        occupation('Journalier',['SC1'],'3 FEB 1852','Forbach')
        occupation('Ouvrier aux forges',['SC5'],'17 OCT 1866','Stiring-Wendel')
    if n==196:
        occupation('Manœuvre',['SC3','SC4'],'11 APR 1823','Forbach')
        occupation('Cordonnier',['SC18','SC1'])
    if n==198:occupation('Manœuvre',['SC1','SC2'],'3 FEB 1852','Forbach')
    if n==5677:event('BURI','5 DEC 1707','Schorbach',['BT6'])
    if n==385:event('BAPM','14 OCT 1757','Falck',['TE19'])
    if n==716:
        event('BAPM','17 AUG 1702','Heimsbrunn (Haut-Rhin)',['RM9'])
        text_line(2,'NOTE','Rapprochement à confirmer au mariage de 1735.')
    if n==768:
        event('BAPM','16 FEB 1721','Téterchen',['TE6','TE7'])
        text_line(2,'NOTE','Jour lu sur le second exemplaire.')
        occupation('Cordonnier',['AMW207'],'3 MAY 1744','Téterchen')
        occupation('Cordonnier',['TE2','TE9','TE8'],'1750','Téterchen')
    if n==770:
        occupation('Manœuvre',['TE19'],'1757','Falck')
        occupation('Mineur',['TE22','TE4'],'','Falck')
    if n==1543:event('BURI','20 AUG 1764','Falck',['TE28'])
    if n==177:event('BAPM','30 NOV 1767','Ormersviller',['VH2'])
    if n in (708,709,710):event('BAPM',datefr(p['baptism']),p['baptismPlace'],['VH8' if n==709 else 'VH7'])
    if n==174:event('BAPM','25 SEP 1771','Kölln (Sarre)',['HZ174'])
    if n==344:event('BAPM','17 SEP 1736','Beeden (Sarre)',['SF7'])
    if n==345:event('BAPM','24 MAY 1742','Völklingen (Sarre)',['SF7'])
    if n==1419:event('BAPM','25 NOV 1688','Eschviller (Volmunster)',['VH16'])
    if n in (173,346,347):event('BAPM',{173:'7 DEC 1777',346:'23 NOV 1747',347:'21 MAY 1752'}[n],'Völklingen (Sarre)',['SF40'])
    if n==711:event('BAPM','MAR 1707','Ormersviller',['VH15'])
    if n==1419:event('BURI','23 DEC 1737','Volmunster',['VH14'])
    falck={1564: 'FK27', 774: 'FK40', 776: 'FK34', 777: 'FK36', 782: 'FK37', 783: 'FK39', 1542: 'TE29', 1548: 'FK25', 1549: 'FK26'}
    if n in falck:event('BAPM',datefr(p['baptism']),'Falck',[falck[n]])
    if n==778:event('BAPM',datefr(p['baptism']),p['baptismPlace'],['TE37'])
    if n==389:event('BAPM',datefr(p['baptism']),p['baptismPlace'],['HAR3'])
    if n in (778,779):event('BURI',datefr(p['burial']),p['burialPlace'],['HAR8' if n==778 else 'HAR6'])
    if n==3098:event('BAPM','5 JUL 1656',parentes.MPO,['FK121'])
    if n==1558:
        event('BAPM',datefr(p['baptism']),p['baptismPlace'],['TE38'])
        occupation('Laboureur',['HAR13'],'15 JUL 1733','Hargarten-aux-Mines')
        occupation('Maire',['HAR14'],'1 JUL 1738','Hargarten-aux-Mines')
    if n==3116:occupation('Charron',['TE38'],'10 DEC 1689','Téterchen')
    burials={1556:'TE47',1558:'HAR12',1559:'HAR11',3117:'TE41',6232:'VAU1'}
    if n in burials:event('BURI',datefr(p['burial']),p['burialPlace'],[burials[n]])
    if n==6168:
        event('BURI','12 JAN 1688',parentes.MPO,['FK127'])
        occupation('Pêcheur et chasseur',['FK127','FK128'])
    if n==6169:event('BURI','18 APR 1685',parentes.MPO,['FK128'])
    if n in (12336,12338):occupation(p['occupation'],['FK125','FK131'] if n==12336 else ['FK125'])
    if n in (337,674):event('BAPM',datefr(p['baptism']),p['baptismPlace'],['SFK158'])
    if n in (34,68,69,139):event('BAPM',datefr(p['baptism']),p['baptismPlace'],[{34:'P15',68:'MEG2',69:'MEG3',139:'MEG4'}[n]])
    if n==204:
        occupation('Instituteur',['RSRT544','TWE1'],'FROM 17 MAR 1846','Thalexweiler (Sarre)')
        occupation('Sacristain',['RSRT544','TWE1'],'FROM 2 APR 1849','Thalexweiler (Sarre)')
    if n in (830,2780,2781,5560):
        event('BAPM',datefr(p['baptism']),p['baptismPlace'],['RSR'+str(n)])
    if n in (830,2778,2779,11121):
        event('BURI',datefr(p['burial']),p['burialPlace'],['RSR'+str(n)])
    if n==1349:event('BURI',datefr(p['burial']),p['burialPlace'],['SF3601'])
    if n==693:event('BAPM','18 FEB 1720','Völklingen (Sarre)',['SF12'])
    if n in (696,697):
        event('BAPM','28 OCT 1697' if n==696 else '18 APR 1692','Kölln (Sarre)',['HZ'+str(n)])
        event('BURI','29 NOV 1771' if n==696 else '5 APR 1769','Kölln (Sarre)',['HZ'+str(n)])
    if p.get('saar') and p.get('occupation') and n>=174:occupation(p['occupation'],birth_refs[n])
    if n==354:event('BAPM','5 JUL 1740','Epping',['VH3'])
    if n==355:event('BAPM','3 MAY 1740','Ormersviller',['VH4'])
    if n==354:occupation('Laboureur',['VH1','VH2'],'1767','Ormersviller')
    if n==708:occupation('Laboureur',['VH1'],'','Epping')
    if n==710:
        occupation('Laboureur',['VH1'],'','Ormersviller')
        occupation('Cordonnier',['HB710'])
    if n==1432:
        event('BAPM','1666','Heimsbrunn (Haut-Rhin)',['RM16'])
        text_line(2,'NOTE','5 octobre, année déduite des pages 96 et 97. Identification probable d’après le nom du père dans le mariage de 1692.')
    if n==1537:event('BAPM','23 JAN 1701','Téterchen',['TE11'])
    if n==2866:occupation('Juré',['RM14'],'1692','Heimsbrunn (Haut-Rhin)')
    if n==176:
        occupation('Tailleur de pierres',['OR1','KA7'],'8 JAN 1803','Ormersviller')
        occupation('Maçon',['OR2'],'4 AUG 1803','Ormersviller')
    if n==178:occupation('Laboureur',['KM1'],'1804','Siersthal')
    if n in (178,179):occupation('Journalier' if n==178 else 'Journalière',['KA7','KA5'])
    if n==180:event('BAPM','15 JUN 1786','Sarrebruck (Sarre)',['WX5'])
    if n==720:event('BURI','26 JUN 1779','Sarrebruck (Sarre)',['WX5'])
    if n==1449:event('BURI','15 MAR 1774','Sarrebruck (Sarre)',['WX31'])
    if n==357:event('BAPM','16 JAN 1716','Rohrbach-lès-Bitche',['RW3'])
    if n==714:event('BAPM','12 FEB 1688','Rohrbach-lès-Bitche',['RW4'])
    if n==713:event('BAPM','12 MAY 1692','Oberbronn (Bas-Rhin)',['OBR1'])
    if n==199:event('BAPM','11 JUN 1785','Forbach',['SC30'])
    if n==1421:event('BURI',location='Volmunster',refs=['RW28'])
    if n==1423:event('BURI',location='Volmunster',refs=['RW27'])
    if n==11386:occupation('Meunier',['RW24','RW25','RW26'],location='Hottviller')
    if n==6594:occupation('Meunier',['WZAM'])
    if n==102:
        occupation('Mineur',['SW2','SW4','SW8'])
        occupation('Mineur retraité',['SM18821'],'18 JAN 1882','Schwarzenholz (Sarre)')
    if n==206:occupation('Cordonnier',['SW6','SW3'])
    if n==412:occupation('Tailleur',['SW12','SW13'])
    if n==207:event('BURI','2 JAN 1849','Schwarzenholz (Sarre)',['SW15'])
    if n==14:
        raw('1 EVEN')
        raw('2 TYPE Capture par les Français')
        raw('2 DATE BET 19 SEP 1918 AND 15 NOV 1918')
        raw('2 PLAC Flandre')
        text_line(2,'NOTE','Les dates encadrent les captures de toute la liste. La liste prussienne du 14 mars 1919 place Josef Crouvoisier sous la 1ʳᵉ compagnie de mitrailleuses du 425ᵉ. La liste française P 53898 et la fiche qui en dérive portent 45. La compagnie, la naissance et le rapprochement de trois autres noms du 425ᵉ sur les deux listes font préférer le 425ᵉ. La 38ᵉ division de Landwehr, à laquelle les Américains rattachent le 425ᵉ en 1918, est en Flandre. La 221ᵉ, celle du 45ᵉ, est vers Saint-Quentin et Wassigny en octobre. Le 17 février 1919 est la date de la liste n° 603. Jour de capture et date de libération inconnus.')
        cite(['ICR1','ICR2','ICR3','ICR14','ICR15','ICR16','JFL1','JFL2','JFL3','JFL4','JFL5','JFL6','JFL7'],2)
        occupation('Garde républicain, peloton 91',['DIE31'],'5 MAR 1931','Dieuze')
        text_line(2,'NOTE','La famille se souvient de Joseph à cheval. En mai 1930, la presse désigne le 91 de Dieuze comme un peloton à cheval. La remise du fanion annoncée pour le 25 mai est reportée d’une semaine. Rien ne dit si Joseph participait à ses fêtes.')
        cite(['GRM1','GRM10','GRM11','GRM12','GRM13','GRM30','GRM31','GRM14'],2)
        occupation('Garde républicain',['DIE33','CPR9','CPR10'],'17 NOV 1933','Dieuze')
        raw('1 EVEN')
        raw('2 TYPE Médaille militaire')
        raw('2 DATE 29 JUN 1934')
        text_line(2,'NOTE','Date du décret. Garde, 4ᵉ légion de garde républicaine mobile, 18 ans de services. Publication le 8 juillet 1934. Nombre de campagnes non indiqué.')
        cite(['JCR14','JCR1','JCR19','JCR2'],2)
        occupation('Gendarme',['DIE41'],'16 JUL 1941','Dieuze')
        text_line(2,'NOTE','L’acte est rédigé en allemand à Duss, nom de Dieuze. Le père y figure sous les prénoms Josef Johann Baptist.')
        occupation('Garde',['CRE46'],'4 SEP 1946')
    if n in (14,15):event('RESI','4 SEP 1946','L’Hôpital',['CRE46'])
    if n==10:
        raw('1 EVEN')
        raw('2 TYPE Cité dans une liste de pertes de l’armée allemande')
        raw('2 DATE 3 JUN 1918')
        text_line(2,'NOTE','Liste prussienne n° 1153, page 23993. Breyer, Wilhelm, 22 août, Hamborn, Ruhrort, légèrement blessé. Ni l’année de naissance, ni le régiment, ni le lieu de la blessure ne sont imprimés.')
        cite(['VLW1','VLW2'],2)
    if n==25:
        raw('1 EVEN')
        raw('2 TYPE Médaille de bronze de la Famille française')
        raw('2 DATE 6 FEB 1931')
        raw('2 PLAC Freyming')
        text_line(2,'NOTE','Le décret du 6 février 1931 paraît au Journal officiel des 9 et 10 février, p. 1745. Jean Leidinger et Marguerite Mohr ont sept enfants. Le Messin reprend cette liste le 14 février.')
        cite(['J31F41','J31F38','J31F36','J31F13','J31F71','LMP19'],2)
        raw('1 EVEN')
        raw('2 TYPE Nouvelle publication de la liste de bronze de la Famille française')
        raw('2 DATE 4 MAY 1949')
        raw('2 PLAC Freyming')
        text_line(2,'NOTE','Journal officiel, p. 198 F. F., sept enfants. La liste ne les nomme pas.')
        cite(['JO9','JO10','JO11'],2)
    extra_unions(n)
    if n==197:
        occupation('Journalière',['SC26'],'26 NOV 1839','Forbach')
        raw('1 FAMS @F940036@')
    if n==394:occupation('Pâtre',['SC26','SC27'])
    for jobid,title,source in [(356,'Laboureur','RW11'),(712,'Journalier','RW12'),(714,'Tanneur','RW16'),(722,'Laboureur','WX42'),(726,'Scieur de long','WX37'),(1452,'Tisserand','WX36')]:
        if n==jobid:occupation(title,[source])
    if n==360:occupation('Vacher',['WX25'])
    if n==784:occupation('Maître verrier',['VSO6','VSO4'],'1759','Verrerie-Sophie')
    if n==180:occupation('Journalier',['VA1'])
    if n==183:occupation('Servante au moulin',['WR3'],'5 FEB 1805','Seingbouse')
    if n==364:occupation('Charpentier',['WR7'],'1800','Freyming')
    if n==366:occupation('Cultivateur',['WR8'],'1803','Merlebach')
    if n==733:event('BAPM','23 JAN 1707','Forbach',['BG43'])
    if n==1466:occupation('Cultivateur',['BG43'],'1707','Großrosseln (Sarre)')
    if n not in (176,354,708,710) and p.get('occupation') and 'HB'+str(n) in p['sources']:
        occupation(p['occupation'],['HB'+str(n)])
    if n==372:occupation('Charpentier',['PET2'],'18 JUL 1798','Petersbach (Bas-Rhin)')
    if n==744:occupation('Meunier',['PET10'],'','Petersbach (Bas-Rhin)')
    if n==184:
        event('BAPM','4 AUG 1779','Veckersviller',['VEC14'])
        occupation('Garde forestier',['VEC10'],'22 MAR 1816','Veckersviller')
    if n==368:
        event('BAPM','16 APR 1753','Veckersviller',['VEC19'])
        occupation('Cordonnier et milicien',['VEC14'],'4 AUG 1779','Veckersviller')
        occupation('Laboureur',['VEC16'],'23 AUG 1789','Veckersviller')
    if n==369:event('BAPM','5 APR 1762','Veckersviller',['VEC18'])
    if n==742:
        event('BURI','7 APR 1761','Mittersheim',['MIT2'])
        occupation('Laboureur',['MIT2'],'6 APR 1761','Mittersheim')
    if n==743:event('BURI','31 MAR 1769','Mittersheim',['MIT3'])
    if n==185:event('BAPM','22 MAY 1783','Paroisse d’Eschwiller (Bas-Rhin)',['EYW2'])
    if n==370:occupation('Cultivateur',['EYW2'],'22 MAY 1783','Eywiller (Bas-Rhin)')
    if n==740:occupation('Cultivateur',['EYW5'],'8 JAN 1771','Eywiller (Bas-Rhin)')
    if n==371:event('BAPM','8 JAN 1751','Mittersheim',['MIT1'])
    if n==739:event('BAPM','15 MAY 1722','Veckersviller',['VEC25'])
    if n==2954:event('BURI','28 MAR 1750','Veckersviller',['VEC44'])
    if n==2955:event('BURI','11 JUL 1734','Veckersviller',['VEC43'])
    if n==1472:event('BURI','30 SEP 1723','Veckersviller',['VEC38'])
    if n==1473:event('BURI','23 MAY 1752','Veckersviller',['VEC39'])
    if n==1474:event('BURI','21 MAY 1747','Schalbach',['VEC41'])
    if n==1475:event('BURI','14 FEB 1750','Schalbach',['VEC42'])
    if n==1479:event('BURI','18 JAN 1733','Veckersviller',['VEC28'])
    if n==736:
        occupation('Manœuvre',['VEC15'],'28 JUL 1778','Veckersviller')
        occupation('Buraliste',['VEC23','VEC17'],'30 DEC 1778','Veckersviller')
    if n==738:
        occupation('Soldat du duché de Lorraine',['VEC20','VEC21'],'20 JAN 1750','Veckersviller')
        occupation('Laboureur',['VEC15','VEC24'],'18 NOV 1786','Veckersviller')
    if n==94:occupation('Tisserand',['ESC6'],'29 MAY 1847','Eschwiller (Bas-Rhin)')
    if n==189:event('BAPM','4 AUG 1792',p['baptismPlace'],['ESC10'])
    if n==191:event('BAPM','4 JUL 1788',p['baptismPlace'],['EYW10'])
    if n==188:
        event('BAPM','5 FEB 1790','Niederstinzel',['NIE1'])
        occupation('Maçon',['ESC8'],'10 JAN 1813','Thal-Drulingen (Bas-Rhin)')
        occupation('Maçon',['ESC9'],'31 AUG 1818','Eschwiller (Bas-Rhin)')
        occupation('Maître maçon, pensionnaire de l’État',['ESC7'],'9 JUN 1827','Eschwiller (Bas-Rhin)')
    if n==190:
        occupation('Tailleur d’habits',['EYW7'],'21 APR 1812','Eywiller (Bas-Rhin)')
        occupation('Journalier',['EYW8'],'9 JUN 1825','Eywiller (Bas-Rhin)')
        occupation('Journalier',['EYW11'],'28 JUL 1828','Eywiller (Bas-Rhin)')
        occupation('Laboureur',['ESC15','EP190'])
    if n==376:
        occupation('Tisserand',['NIE1'],'5 FEB 1790','Niederstinzel')
        occupation('Maître tisserand',['NIE2'],'3 APR 1800','Niederstinzel')
    if n==378:occupation('Manœuvre',['ESC8','ESC13'])
    if n==756:occupation('Manœuvre',['ESC13'])
    if n==758:occupation('Manœuvre',['ESC14'])
    if n==380:
        occupation('Tailleur d’habits',['EYW7'],'21 APR 1812','Eywiller (Bas-Rhin)')
        occupation('Maître d’école',['EP380'])
    if n==382:occupation('Laboureur',['EYW7','EYW9'],'21 APR 1812','Eywiller (Bas-Rhin)')
    if n==754:
        event('BAPM','26 SEP 1736','Kuttolsheim (Bas-Rhin)',['KUT1','BCH1'])
        occupation('Maître d’école',['EP754'])
        occupation('Maçon',['THA1','THA2','THA3'])
    if n==1508:occupation('Boucher',['KUT3','KUT1','KUT2'],'3 JUL 1725','Kuttolsheim (Bas-Rhin)')
    if n==1509:event('BURI','7 DEC 1750','Kuttolsheim (Bas-Rhin)',['KUT5'])
    if n==3016:event('BURI','25 MAR 1739','Rahling',['RAH1'])
    if n==3018:occupation('Aubergiste selon Sylvain Schaming',['BCH11'])
    if n==3019:event('BURI','5 MAY 1722','Kuttolsheim (Bas-Rhin)',['KUT7'])
    if n==6038:event('BURI','7 APR 1716','Kuttolsheim (Bas-Rhin)',['KUT10'])
    if n==6000:event('BURI','','Cimetière Saint-Sébastien de See, Tyrol (Autriche)',['TYS9'])
    if n==3017:event('BURI','4 SEP 1750','Rahling',['RAH2'])
    if n==94:occupation('Tisserand',['SIE24'],'1 SEP 1884','Eschwiller (Bas-Rhin)')
    if n==92:
        occupation('Maçon',['SIE3'],'1 FEB 1837','Siewiller (Bas-Rhin)')
        occupation('Tailleur de pierre',['ESC1'],'14 NOV 1871','Eschwiller (Bas-Rhin)')
    if n not in (46,92,94,184,188,190,368,374,376,378,380,382,736,738,742,754,756,758) and p.get('occupation') and 'EP'+str(n) in p['sources']:
        occupation(p['occupation'],['EP'+str(n)])
    if n==184:
        occupation('Menuisier',['VEC1'],'21 DEC 1809','Veckersviller')
        occupation('Menuisier',['VEC2','VEC3'],'9 AUG 1817','Veckersviller')
        occupation('Journalier',['SIE3'],'1 FEB 1837','Veckersviller')
    if n==187:event('BAPM','25 MAR 1783','Siewiller (Bas-Rhin)',['SIE20'])
    if n==374:occupation('Maçon',['SIE20'],'25 MAR 1783','Siewiller (Bas-Rhin)')
    if n==186:
        occupation('Charpentier',['SIE11'],'15 MAY 1808','Petersbach (Bas-Rhin)')
        occupation('Charpentier',['SIE13','SIE8','SIE10'],'8 NOV 1818','Siewiller (Bas-Rhin)')
    if n==46:occupation('Tailleur de pierre',['KP1'],'6 AUG 1872','Siewiller (Bas-Rhin)')
    if n==90:occupation('Journalier',['VA1','KA1'])
    if n in (732,734,1464,1468,2928,2930,2936,5856,5820,5822):
        occupation(p['occupation'],birth_refs[n])
    if n==182:
        occupation('Charpentier',['WR7'],'1800','Freyming')
        occupation('Meunier',['WR3'],'5 FEB 1805','Seingbouse')
        occupation('Charpentier',['WR1','WR5'],'1811','Seingbouse')
    if n==18:
        for title,dates in [('Cloutier', [('1872','MD2'),('1873','MD3'),('8 FEB 1901','PSG1')]),
                            ('Mineur', [('1882','MD4 MD5'),('1888','MD10'),('1890','MD6')])]:
            for year,refs in dates:occupation(title,refs.split(),year,'Merlebach')
    if n in (462,924,1848,1852,3708):occupation(p["occupation"],p["sources"])
    if n==28:
        occupation('Domestique',['CJ2'],'21 JAN 1896','Donnelay')
        for year,ref in [('1896','CJ1'),('1898','CJ4'),('1900','CJ5'),('1902','CJ6')]:
            occupation('Journalier',[ref],year,'Juvelize')
    if n==6156:occupation(p['occupation'],['HEL1'])
    if n==36:occupation('Cloutier',['MD2','MD11'])
    if n==38:occupation('Maçon',['MD12','MD2','MD7','MD8'])
    if n in (56,58):occupation('Journalier',['CJ2'],'1896','Donnelay' if n==56 else 'Juvelize')
    if n==72:occupation('Cloutier',['MD11','PMH1'])
    if n==146:occupation('Militaire et tailleur d’habits',['E','PMH38','PMH40'])
    if n==76:occupation('Tisserand de lin',['MD8'])
    if n==78:
        occupation('Charpentier',['MD15'],'1816','Merlebach')
        occupation('Préposé des douanes',['APCH1'],'APR 1821','Apach')
        occupation('Garde-frontière',['MD7','MD14','LEX2'])
        text_line(2,'NOTE','Pensionnaire des douanes au décès de Catherine Bour en 1862.')
    if n==30:occupation('Cultivateur',['CH1'],'26 AUG 1898','Riedseltz (Bas-Rhin)')
    if n==60:occupation('Tisserand',['CH19','CH9'])
    if n in (120,122):occupation('Cultivateur',['CH19'],'10 JAN 1827','Riedseltz (Bas-Rhin)')
    if n in (310,620,621):event('BAPM',datefr(p['baptism']),p['baptismPlace'],{310:['PRHL1'],620:['PRHL5','PRHL8'],621:['PRHL2','PRHL6']}[n])
    if n in prh_refs and p.get('occupation'):occupation(p['occupation'],prh_refs[n])
    if n==266:event('BAPM',datefr(p['baptism']),p['baptismPlace'],['PAU9','PAU11'])
    if n==334:event('BAPM',datefr(p['baptism']),p['baptismPlace'],['THAL64'])
    if n==62:
        occupation('Maçon',['CH12','CH11'])
        occupation('Maître maçon',['CH9'])
    if n==450:occupation('Manœuvre et vigneron',['JRF2'])
    if n in (118,119):
        occupation('Vigneron' if n==118 else 'Domestique',['MNC2'],'1836','Emberménil (Meurthe-et-Moselle)')
    if n==1870:
        occupation('Charron',['LRAL1'],'31 MAY 1695','Moncourt')
        event('BURI','6 FEB 1743','Moncourt',['LRAL2'])
    if n==1871:event('BURI','14 OCT 1750','Moncourt',['LRAL6'])
    if n==246:occupation('Cultivateur',['CH21','CH20'],'16 SEP 1805','Riedseltz (Bas-Rhin)')
    if n==124:occupation('Maçon',['CH12'])
    if n==126:occupation('Tisserand',['CH13','CH14'],'','Riedseltz (Bas-Rhin)')
    if n in aschild:
        raw(f'1 FAMC @F{aschild[n]}@')
        if (n in uncertain_parentage or p.get('epAssumed') or p.get('saar')
                or (n not in (177,354,355,708,709,710,711,1421) and 'HB'+str(n) in p['sources'])):
            raw('2 STAT challenged')
    for f in asspouse.get(n,[]):raw(f'1 FAMS @F{f}@')
    if n==1:
        occupation('Ingénieur en informatique et manager',['FAM'])
        for i,*_ in sisters:association(i,'Sœur')
        text_line(1,'NOTE','Les tableaux W03 et W06 rattachent les quatre enfants à Gérard Pieper et Chantal Leydinger.')
        if 'FAM' not in p['sources']:cite(['FAM'])
    if p.get('leydinger'):text_line(1,'NOTE','Le chemin par Lucien dépend du rattachement d’Émile à Jean Leydinger et Marguerite Mohr, encore à confirmer.')
    if p.get('fragile'):text_line(1,'NOTE','Piste fragile. Cette ascendance dépend de Mayeten Breinings. La chronologie du mariage proposé est incohérente. Aucune filiation à ce niveau n’est considérée comme établie.')
    elif p.get('hyp'):text_line(1,'NOTE','Le rattachement de cette branche à Liliane Crouvoisier dépend de sa filiation, qui reste à confirmer.')
    elif p.get('online'):text_line(1,'NOTE','Filiation proposée par un arbre publié. Consulter les actes originaux pour la confirmer.')
    if p.get('note'):text_line(1,'NOTE',p['note'])
    if p.get('original'):text_line(1,'NOTE',f"Liste Muller, numéro d’origine {p['original']}. Filiation familiale à vérifier par les actes.")
    cite(p['sources'])

# Les liens à un seul parent n’attribuent pas de filiation au conjoint.
# Une hypothèse de parenté n'attribue pas automatiquement les deux parents.
person(930001,'Patrick Jean Pierre','LEYDINGER','M',private=False)
event('BIRT','2 MAY 1959','Freyming',['FOS2','LY61'])
event('DEAT','26 NOV 2019','Fos-sur-Mer (Bouches-du-Rhône)',['FOS2','LY61','LY5'])
raw('1 FAMC @F3@')
raw('1 FAMS @F930001@')
text_line(1,'NOTE','Patrick est le frère de Chantal et l’oncle maternel de Nicolas. Son neveu était à ses obsèques à Fos-sur-Mer. L’acte n° 113 écrit Jean-Pierre avec un trait d’union et nomme ses deux parents. Le lieu de naissance y est désigné sous le nom actuel de Freyming-Merlebach.')
cite(['FOS2','FOS1','FAM2','LY4','LY5','LY61','LV1'])
person(930002,'Kalidja',sex='F')
raw('1 FAMS @F930001@')
cite(['LY4'])

person(930003,'Pierre Jean','LEYDINGER','M')
extra_unions(930003)
event('BIRT','1 NOV 1928','Freyming',['LY49'])
raw('1 FAMC @F6@')
raw('2 STAT challenged')
text_line(1,'NOTE','Frère possible de Lucien. L’index français fait ressortir un Pierre Jean né en 1928 pour une recherche par la mère. Comparer les actes n° 248 de 1928 et n° 104 de 1949 avant de lui attribuer le mariage avec Marie Rose Moser.')
cite(['LY49','MH10','MH14','LY15','LY16'])

person(930004,'Anne Rose','LEYDINGER','F',private=False)
event('BIRT','15 APR 1933','Merlebach',['CIV28A','LY3','LY60','LMP4','LMF75B'])
event('DEAT','16 FEB 2025','Forbach',['CIV28A','LY9','LY60'])
raw('1 FAMS @F930002@')
raw('1 FAMC @F6@')
text_line(1,'NOTE','Le décès n° 101 nomme Émile Pierre Leydinger et Rose Walter, et la dit veuve de Robert Joseph Pister.')
occupation('Restauration, rue Nationale',['PIS1','PIS2','PIS3'],location='Forbach')
text_line(2,'NOTE','Le répertoire Sirene enregistre la fermeture de l’établissement au 25 décembre 1984.')
cite(['CIV28A','LY51','LY9','LY60','PI1'])
person(930005,'Robert Joseph','PISTER','M',private=False)
event('BIRT','25 JUN 1929','Freyming',['LY59'])
event('DEAT','16 APR 2017','Stiring-Wendel',['LY59','LY51'])
raw('1 FAMS @F930002@')
text_line(1,'NOTE','L’avis cite son fils déjà décédé, sa belle-fille Claudine Pister née Wolf et ses petits-enfants Sandra et Yannick Pister.')
cite(['LY51','LY59','PI1'])

person(930022,'Alain Robert','PISTER','M',private=False)
event('BIRT','8 MAR 1958','Metz',['PI2'])
event('DEAT','4 JAN 2016','Spicheren',['PI2','PI1'])
occupation('Conseiller municipal',['PI1','PI3','PI4','PI5'],'FROM 1989 TO 2016','Spicheren')
occupation('Conseiller délégué aux travaux',['PI3'],'FROM 2008 TO 2014','Spicheren')
raw('1 FAMC @F930002@')
raw('1 FAMS @F930007@')
raw('1 FAMS @F930008@')
text_line(1,'NOTE','Le bulletin de Spicheren reproduit son portrait à la page 2. Sa famille et la municipalité publient deux avis le 7 janvier 2016.')
cite(['PI1','PI2','PI3','PI4','PI5','LY51'])
person(930023,'Claudine','WOLF','F')
raw('1 FAMS @F930007@')
cite(['PI1','LY51'])
for i,g,sex in [(930024,'Sandra','F'),(930025,'Yannick','M')]:
    person(i,g,'PISTER',sex)
    raw('1 FAMC @F930008@')
    text_line(1,'NOTE','L’avis d’Alain cite ses deux enfants. Celui de Robert reprend les mêmes prénoms parmi ses petits-enfants. La filiation maternelle reste à documenter.')
    cite(['PI1','LY51'])

person(930006,'Elfriede','LEYDINGER','F')
raw('1 FAMS @F930003@')
association(6,'Frère possible',['MH10','T1','LY6'])
text_line(1,'NOTE','Une Elfriede Leydinger est inscrite le 15 février 1944 à Merlebach, n° 39. L’identité de l’épouse d’Herbert reste à comparer avec cette inscription.')
cite(['LY6','LY17','T1','T2'])
person(930007,'Herbert Pierre','PAWLAK','M',private=False)
event('BIRT','18 OCT 1941','Merlebach',['LY10','LY11'])
event('DEAT','29 JAN 2023','Saint-Avold',['LY6','LY10'])
raw('1 FAMS @F930003@')
raw('1 FAMS @F930004@')
text_line(1,'NOTE','L’avis de 2023 cite Lukas et Amélie, ses petits-enfants. Le bulletin paroissial de 2025 nomme son petit-fils Jérôme.')
cite(['LY6','LY33','PWR3','BUC5','T1','T2'])
for i,given in [(930008,'Fabrice'),(930009,'Hervé')]:
    person(i,given,'PAWLAK' if i==930009 else '','M')
    raw('1 FAMC @F930004@')
    if i==930009:
        raw('1 FAMS @F930009@')
        cite(['PA1','PA2'])
    cite(['LY6'])

person(930026,'Angélique','AJDNIK','F')
raw('1 FAMC @F930010@')
raw('1 FAMS @F930009@')
text_line(1,'NOTE','L’avis de 2023 cite Angélique comme belle-fille d’Herbert. Les avis de ses parents la nomment avec son époux Hervé.')
cite(['PA1','PA2','LY6'])
person(930027,'Robert','AJDNIK','M',private=False)
event('BIRT','1 JUN 1937','Merlebach',['PA3'])
event('DEAT','10 MAR 2018','Saint-Avold',['PA2','PA3'])
raw('1 FAMS @F930010@')
cite(['PA1','PA2','PA3'])
person(930028,'Sylviane','OLCZAK','F',private=False)
event('BIRT','15 SEP 1941','Blaye-les-Mines, Tarn, France',['PA4'])
event('DEAT','19 DEC 2020','Saint-Avold',['PA1','PA4'])
raw('1 FAMS @F930010@')
text_line(1,'NOTE','Écrit Olszak en 2018. L’avis de 2020 et le fichier des décès donnent Olczak.')
cite(['PA1','PA2','PA4'])

# Fratries du relevé de Merlebach. On conserve les dates de baptême à part.
collateral=[
    (930010,11,'Paul','M','6 FEB 1895','21 JAN 1943','Merlebach','KP12'),
    (930011,11,'Élisabeth','F','12 DEC 1896','2 MAY 1968','Merlebach','KP13'),
    (930012,11,'Marguerite','F','20 DEC 1901','27 AUG 1966','Sarreguemines','KP14'),
    (930013,11,'Julie','F','8 SEP 1905','21 SEP 1989','Saint-Avold','KP15'),
    (930014,22,'Pierre','M','7 APR 1863','15 DEC 1916','Merlebach','KP17'),
    (930015,22,'Suzanne','F','25 NOV 1867','27 MAR 1870','Merlebach','KP19'),
    (930016,22,'Marie','F','15 JUN 1869','1 MAR 1870','Merlebach','KP20'),
    (930017,45,'Élisabeth','F','6 FEB 1842','7 FEB 1842','Merlebach','KP21'),
    (930018,45,'Catherine','F','11 MAR 1843','','','KP22'),
    (930019,45,'Pierre','M','13 DEC 1844','','','KP23')
]
documented_children={930010,930011,930012,930019}
for i,f,given,sex,birth,death,town,ref in collateral:
    person(i,given,'VACHS' if f==45 else 'KUPPER',sex,private=False)
    refs={930010:[ref,'KPF7','BMP5','BMP6','BMP7','NK3','KAV3'],930011:[ref,'KPF8','KFM2'],930012:[ref,'KPF9','KFM9'],930013:[ref,'KP10','BMP18','KPF5'],930019:['VA5','VA6',ref]}.get(i,[ref])
    event('BIRT',birth,'Merlebach',refs)
    if death:event('DEAT',death,town,refs)
    if i==930010:
        text_line(1,'NOTE','Un Paul Kupper dirige la section de Merlebach de l’Œuvre des vieux militaires et reçoit une médaille en novembre 1938. L’adresse de 1934 concorde avec celle de Guillaume Breyer en 1937, mais les articles ne donnent pas sa filiation.')
        text_line(1,'NOTE','Le journal donne le métier de mécanicien et le titre de chevalier de l’association à ce Paul Kupper dès 1933.')
        cite(['FKU1','FKU2','FKU11','YKM3','YKM4','YKM5','RFB1','YKM11','YKM12','KUX1','KUX2','KUX18','KUX21','KUX22','KUX23'])
    if i==930013:cite(['YKM9','YKM10','YKM31','YKM32','YKM33'])
    if i==930014:
        occupation('Pâtre et journalier',[ref])
        text_line(1,'NOTE','Le relevé du décès de 1916 concorde avec le mariage de 1906 avec Madeleine Becker. Un second Pierre, peut-être son frère, a épousé Suzanne Hector et meurt en 1947.')
        cite(['KUX14','KUX16','KUX47','KUX30'])
    raw(f'1 FAMC @F{f}@')
    if i not in documented_children:raw('2 STAT challenged')
    extra_unions(i)
    if i==930013:raw('1 FAMS @F930005@')
    if i==930014:raw('1 FAMS @F930006@')
    text_line(1,'NOTE','Naissance déclarée par son père.' if i in documented_children else 'Filiation proposée par Édouard Jacobs.')
    cite(refs)
for i,f,given,surname,sex,birth,town,refs,doubt,note in other_children:
    person(i,given,surname,sex,private=False)
    if i==940002:
        event('BIRT',birth,town,['MGS0','NL1','MGS2'])
        text_line(2,'NOTE','Naissance à cinq heures du matin au n° 183, à Morgenster. Le père signe Breyer. Le registre écrit Breijer.')
    elif birth or i==940016:event('BIRT',birth,town,refs.split())
    if i in (940022,940023,940024):
        event('BAPM',{940022:'22 DEC 1664',940023:'9 OCT 1667',940024:'28 OCT 1670'}[i],town,refs.split())
    if i in (940025,940031,940032):
        event('BAPM',{940025:'7 JUN 1678',940031:'18 DEC 1661',940032:'22 APR 1675'}[i],town,refs.split())
    if i==940025:raw('1 FAMS @F940025@')
    if i==940033:event('DEAT','5 NOV 1895',town,['WX11'])
    if i==940034:
        event('DEAT','3 APR 1873',town,['WX12'])
        occupation('Journalier',['WX12'])
    if i==940035:event('DEAT','10 MAR 1888','Petite-Rosselle',['WX23'])
    if i==940013:event('BAPM','30 NOV 1718',town,['TE10'])
    if i==940015:
        event('BAPM','DEC 1754',town,['TE21'])
        occupation('Tisserand',['TE4','TE16'],'1787','Falck')
    if i in rimelin_baptisms:event('BAPM',rimelin_baptisms[i][2],town,refs.split())
    if i in rimelin_older:event('BAPM',rimelin_older[i][2],town,refs.split())
    if i==940019:event('DEAT','27 JUL 1886',town,['KG13'])
    if i==940020:event('DEAT','5 AUG 1887',town,['KG14'])
    if i==940003:event('NATU','10 SEP 1947',refs=['BJO3','BJO4','BJO5','BJO6'])
    if i==940004:
        occupation('Ouvrier mineur',['BJO7'],'1937','Freyming')
        event('NATU','1937',refs=['BJO7'])
    if i==940005:event('NATU','11 OCT 1947',refs=['BJO8','BR38'])
    if i==940003:event('DEAT','24 MAY 2000','Freyming-Merlebach',['BREI2000','BR7','BR37'])
    if i==940005:event('DEAT','10 DEC 1994','Boulay-Moselle',['BREI1994','BR7','BR38'])
    if i==940009:
        event('DEAT','7 DEC 2008','Freyming-Merlebach',['WA1','EG8'])
        # Le journal cite un homonyme possible, sans preuve de son identité.
        cite(['LYG1','LYG2','LYG5'])
    if i==940010:
        event('DEAT','24 JUL 1962','Freyming',['LY25'])
        occupation('Probablement mineur à Stiring-Wendel',['JFB1','JFB2'],'1927')
        text_line(1,'NOTE','Le journal donne le nom, l’âge et la commune d’origine de Jean, sans date de naissance complète.')
    extra_unions(i)
    raw(f'1 FAMC @F{f}@')
    if doubt:raw('2 STAT challenged')
    text_line(1,'NOTE',note)
    cite(refs.split())
    if i==940040:cite(['RM31','RM32'])
    if i in rimelin_older:cite(rimelin_older[i][4].split())
# Distinguer les actes du mariage parisien et des décès du couple.
relative_birth_refs={965039:['LIMB371','THAL522'],965044:['LIMB262'],965232:['SFW2','SF3760'],966049:['MZMPARIS','EG10'],966050:['MZMPARIS','MZM1991']}
relative_death_refs={965039:['THAL522'],965232:['SFW2','SF3760'],966049:['EG10','MZM2003'],966050:['MZM1991']}
# Réserver les deux actes de Rosselange aux faits qu’ils documentent.
for i,records in {960320:['SAL29','SAL21'],960362:['SAL31','SAL29'],960361:['SAL28','PLG2','PLG3'],
                  960364:['SAL30'],960369:['SAL35']}.items():
    relative_birth_refs[i]=relative_death_refs[i]=records
# L’acte 78 identifie les mariés et leurs parents. Pour Henri, le jour varie selon la source.
relative_birth_refs.update({
    960019:['BEX4','BEX13'],970001:['BEX13','BE1'],970096:['BE34','BE35'],970097:['BE34','BE36']
})
relative_death_refs.update({
    960019:['BE1','MV27'],970001:['BE1'],970096:['BE34'],970097:['BE36','BE34']
})
relative_birth_refs[960024]=['MV32']
relative_death_refs.update({960364:['PLG4'],960369:['PLG5']})
# Relevés de Thionville. Pour l’épouse de Jacques Michel, garder les versions de février et de mai.
relative_birth_refs.update({
    960362:['SAL31','GOU18','GOU19','GOU20'],
    968201:['GOU22','GOU23'], 968202:['GOU39','GOU4','GOU24'], 968203:['GOU26','GOU27'],
    968205:['GOU28','GOU35'], 968206:['GOU29'], 968207:['GOU30'],
    968209:['GOU5'], 968210:['GOU7'], 968211:['GOU9'], 968212:['GOU11'], 968213:['GOU12'], 968214:['GOU14'],
    968225:['GOU39','GOU53','GOU42'], 968228:['GOU55']
})
relative_death_refs.update({
    960362:['SAL31','GOU19','GOU20'],
    968201:['GOU21','GOU22'], 968202:['GOU24','GOU25'], 968203:['GOU26'], 968204:['GOU2'],
    968205:['GOU28','GOU35'], 968206:['GOU29','GOU36'], 968207:['GOU30'],
    968209:['GOU6'], 968210:['GOU8'], 968211:['GOU10'], 968213:['GOU13'], 968214:['GOU15'],
    968217:['GOU33'], 968218:['GOU34'], 968221:['GOU17'],
    968225:['GOU53','GOU42'], 968228:['GOU54']
})

relative_birth_refs.update({968229:['GOU56'],968230:['GOU57'],968231:['GOU58']})
relative_death_refs.update({
    965711:['KUX19','KUX20','YKM41','YKM42'],965718:['KUX30','KUX31'],965719:['KUX51'],965722:['KUX31','KUX32','KUX33'],
    965731:['KUX38'],965733:['KUX52','KUX53'],965734:['KUX8','KUX39'],965735:['KUX54','KUX40'],
    **{i:['KUX40'] for i in [965724,965725,965726,965727,965729]},
})
relative_death_refs.update({968229:['GOU56'],968230:['GOU38'],968231:['GOU58']})
# Isoler les sources des événements des références aux parents ou au conjoint.
for i,codes in {
    902121:['PMH46'], 960364:['SAL30','PLG4','ROS61'], 960371:['ROS49','ROS59'],
    960375:['SAL39','ROS62'], 960376:['ROS50','ROS60'], 960378:['ROS48'],
    960379:['ROS45'], 960380:['ROS47'], 960381:['ROS46'],
    **{968000+k:['ROS'+str(k)] for k in range(1,33)},
    968002:['ROS63','ROS65'], 968006:['ROS64','ROS65'], 968007:['ROS55'],
    968010:['ROS57'], 968019:['ROS71'], 968022:['ROS54'], 968023:['ROS53'],
    968027:['ROS56'], 968029:['ROS58']
}.items():
    relative_birth_refs[i]=codes
    if i!=960364:relative_death_refs[i]=codes
relative_birth_refs.update({
    969000:['GWB3','GWB5'],969001:['BWF1','BWF2'],969002:['BWF3','BWF4'],
    969004:['RWG30'],969006:['BWJ1','BWJ2'],969008:['GWB1','GWB2'],
})
relative_death_refs.update({969004:['RWG34','RWG35'],969005:['RWG38']})
baptisms_nalbach={969200: '1 FEB 1693', 969201: '12 FEB 1696', 969202: '27 OCT 1697', 969203: '5 MAR 1700', 969204: '3 NOV 1701', 969206: '5 MAR 1705', 969207: '8 MAR 1707', 969208: '22 JUN 1709', 969209: '19 NOV 1715'}
relative_birth_refs.update({
    965763:['LY115','MLE2','MGS28'],965764:['MLE2'],965765:['MLE2','MLE3'],965766:['MLE17','MLE2','MLE4'],
    965767:['MLE17','MLE26','MLE7'],965768:['MLE19'],965769:['MLE20','MLE27','MLE13'],965770:['MLE22','MLE21']
})
relative_death_refs.update({
    965764:['MLE3'],965765:['MLE3'],965766:['MLE17'],965767:['MLE17'],965768:['MLE19','MLE16'],965769:['MLE20'],965770:['MLE21','MLE22']
})
relative_birth_refs.update({965779:['HWM2','HWM4'],965780:['HWM2','HWM4']})
for sibling,record in [(965781,'HWM9'),(965782,'HWM10'),(965783,'HWM11'),(965784,'HWM12')]:
    relative_birth_refs[sibling]=['HWM2','HWM4',record]
    relative_death_refs[sibling]=[record]
relative_birth_refs.update({
    960273:['MFR36'],960274:['MFR54','MFR37'],
    965785:['BMP20','MFR4','MFR16'],965786:['BMP20','MFR21','MFR16'],
    965787:['BMP20','MFR17'],965788:['MKP1'],965789:['MKP1','MFR42'],
    965790:['MFR13','MFR14'],965791:['MFR38','MFR22'],965792:['MFR39'],965793:['MFR40'],
    965797:['MFR56'],965798:['MFR57'],965799:['MFR58'],965800:['MFR59'],
    965801:['MFR60','MFR62'],965802:['MFR61','MFR62']
})
relative_death_refs.update({960273:['MKP5','MKP6'],960274:['MFR54'],965785:['MFR4','MFR41'],965790:['MFR13']})
relative_birth_refs.update({965807:['KTC12'],965808:['KTC17','KTC7'],965809:['KTC18','KTC10']})
relative_birth_refs[965453]=['APC19','GLZ5']
relative_birth_refs[965450]=['GHC40','FTD4']
relative_death_refs[965450]=['GHC40']
relative_death_refs.update({965453:['APC19','APC20','GLZ1','GLZ2'],965808:['KTC17'],965809:['KTC18'],965811:['KTC0']})
# Les index des publications et des actes des enfants ne datent pas la naissance des parents.
relative_birth_refs.update({
    967029:['CH29','CH28'],967030:['CH30','CH28'],970027:['BE6','BE14'],970043:['BE11'],
    970044:['BEN6','BE12'],970048:['BE14'],970049:['BE14'],970104:['BEX6','BE38'],
    970106:['BE39'],970107:['BE39'],970108:['BE40'],970109:['BE40'],970113:['BE42'],
    970155:['BEN28'],970156:['BEN31'],
})
relative_death_refs.update({
    960317:['ESC12'],960318:['ESC12'],965899:['SFT246'],970027:['BE6'],970048:['BE14'],
    970104:['BE38'],970106:['BE39'],970107:['BE39'],970108:['BE40'],970113:['BE42'],
    970155:['BEN29'],970156:['BEN32'],
})
relative_birth_refs[960457]=['HAR7']
relative_death_refs[960455]=['FK143']
relative_birth_refs.update({960468:['WYP8'],960469:['WYP9'],960470:['WYP10']})
relative_birth_refs[960306]=['MZ1','MZ16']
relative_death_refs[960306]=['MZ14']
for i,refs in [(960474,['MZ7','MZ34']),(960476,['MZ35','MZ34']),(960477,['MZ43'])]:
    relative_birth_refs[i]=refs
    relative_death_refs[i]=refs
relative_death_refs.update({965909:['TYS18'],965920:['TYS30']})
relative_birth_refs.update({960055:['CRE46','CF3','CRE02'],968032:['ROS32','PPI99']})
relative_birth_refs[974280]=['PLU53']
relative_death_refs[974280]=['PLU52','PLU53']
# Chez les deux Bernard, la déclaration suit le décès d’un jour. Marguerite est déclarée le jour même.
relative_birth_refs[902107]=['PMH17','PMH18','M11']
relative_birth_refs[902136]=['PMH64','PMH17','PMH50']
relative_birth_refs[902113]=['PMH19','PMH20']
relative_death_refs[902107]=['PMT2']
relative_death_refs[902136]=['PMT1']
relative_death_refs[902135]=['PMT22']
relative_death_refs[902113]=['PMT4']
relative_birth_refs.update({
    902135:['PMT9'],902137:['PMT8'],902139:['PMH67','PMH17','PMH18'],
    974583:['PMT41','PMT9','PMT34'],974584:['PMT9'],974585:['PMT10'],974586:['PMT15'],
    974587:['PMT11'],974588:['PMT12'],974589:['PMT13'],974590:['PMT16']
})
relative_death_refs[974586]=['PMT19']
relative_death_refs[974587]=['PMT11']
relative_death_refs[974588]=['PMT17']
relative_death_refs[974589]=['PMT18']
relative_birth_refs[974596]=relative_death_refs[974596]=['PMT39','PMT40']
relative_birth_refs[974597]=['PMTV1','PMT34']
relative_birth_refs[974691]=['PMTV3','PMTV15']
relative_birth_refs.update({974603:['PMTV16','PMTV13'],974760:['PMTV11','PMTV12'],974761:['PMTV13'],974762:['PMTV15'],960305:['MZ2','MZF4']})
relative_death_refs.update({974760:['PMTV11'],960305:['MZF4','MZ2']})
relative_birth_refs[974690]=relative_death_refs[974690]=['PMTV8']
relative_birth_refs[974602]=['PMT29','PMT30']
relative_death_refs[974602]=['PMT30','PMT31']
relative_birth_refs.update({974604:['PMT45','PMT46'],974605:['PMT47','PMT48'],974606:['PMT49'],974607:['PMT53','PMT54']})
relative_death_refs.update({974604:['PMT51','PMT52','PMTJ6'],974606:['PMT50'],974607:['PMT54','PMT55']})
relative_birth_refs[902122]=['PMH47']
relative_birth_refs[960138]=['PFD23','PFD22']
relative_death_refs[960138]=['PFD23','PFD4']
relative_birth_refs.update({960223:['PFD47','PFD67','PFD12'],960168:['PFD46','PFD47']})
relative_death_refs.update({960223:['PFD67','PFD12'],960168:['PFD46'],975001:['PFD67'],975002:['PFD67']})
relative_death_refs[902121]=['PMH46','PLU11','PLU12','PLU13']
relative_death_refs.update({960055:['CF4','CRE46','CRE02'],968032:['PPI99']})
relative_birth_refs.update({
    965487:['LEA40','PPI00'],972010:['LEA40','LIV16','PPI00'],
    965471:['GEN37M','EG10'],972007:['GEN37M'],
    965077:['CJ9','DEF2','FFI52M'],965949:['CIN1996'],965466:['CIV29P','CIN1977'],
    965473:['CIV29V','CJ9','CF4'],965683:['CIV29J','LY8'],
})
relative_death_refs.update({
    965487:['PPI00'],972010:['PPI00'],
    965471:['EG10','APC6'],
    965077:['CIN1995','CF4'],965949:['CIN1996'],965466:['CIV29P','CIN1977'],
    965473:['CIV29V','CF4'],965683:['CIV29J','EML14','LY8'],
})
relative_birth_refs[974013]=['YIL6','YIL13']
relative_death_refs[974013]=['YIL13']
relative_birth_refs[968031]=['ROS31','VLW19','ICR4','ICR5','ICR6']
relative_death_refs[968031]=['ROS31']
relative_birth_refs.update({
    960040:['CJ9','HAG76','CIN1976'],960041:['CF34','HAG96','CIN1996'],967042:['HAG73','CH3','H8']
})
relative_death_refs.update({
    960040:['HAG76','CIN1976'],960041:['HAG96','CIN1996'],967042:['HAG73'],967053:['HAG73']
})
relative_birth_refs.update({974262:['MLD14','MLD15','MLD30'],974263:['MLD14'],974252:['MNC5','MNC6']})
relative_death_refs.update({974260:['MLD6','MLD4','MLD12'],974261:['MLD7','MLD9'],974262:['MLD30','MLD17'],974263:['MLD18']})
relative_birth_refs.update(parentes.kinzig.birth_refs)
relative_death_refs.update(parentes.kinzig.death_refs)
# Préserver les sources propres à chaque événement des proches.
for num,keys in {
    965758:'JTR4 JTR32',965759:'JTR4 JTR32',965749:'JTR33 JTR4',
    974200:'RUGS1 RUG1',974201:'RUGS1 RUG1',974202:'RUGS1 RUG1',
    974203:'RUGS1 RUG1',974204:'RUGS1 RUGA4 RUGP',974205:'JTR34 JTR33',
    974206:'JTR29 JTR30',974207:'JTR33',965743:'JTR4 JTR32',
    **{i:'JTR33' for i in range(974282,974290) if i not in (974285,974288)},
    974285:'JTR33 JTR34',974288:'JTR33 JTR34',
    974400:'JTR50',974402:'JTR50 JTR51',974403:'JTR50 JTR51',
    974404:'JTR51 JTR52',974406:'JTR52 JTR53',974411:'JTR52',974418:'JTR50 JTR51',974420:'JTR52 JTR51'
}.items():
    relative_birth_refs[num]=relative_death_refs[num]=keys.split()
# Les photos et la liste des pompiers ne datent pas les actes d’état civil.
for num,key in {974424: 'SF3833', 974425: 'SWG27991', 974426: 'SWG27990', 974427: 'SWG28327', 974428: 'SWG28326', 974429: 'SWG29638', 974430: 'SWG29637', 974431: 'SWG28135', 974432: 'SWG28134', 974433: 'SWG29635', 974434: 'SWG29636', 974435: 'SWG28502', 974436: 'SWG28501', 974437: 'SWG28337', 974438: 'SWG28338', 974439: 'SWG28720', 974440: 'SWG28721', 974441: 'SWG30106', 974442: 'SWG29617', 974443: 'SWG29618', 974444: 'SWG27977', 974445: 'SWG27978', 974446: 'SF3833', 974447: 'SF3833', 974448: 'SWG28547', 974449: 'SWG28548'}.items():
    relative_birth_refs[num]=relative_death_refs[num]=[key]
relative_death_refs[974204]=['RUGS1','RUGP','RUGA4']
relative_birth_refs.update({974453:['BIS8'],974465:['BIS10'],974467:['BIS11'],974468:['BIS14','BIS16']})
relative_death_refs.update({974453:['BIS8'],974465:['BIS10'],974468:['BIS14','BIS16']})
relative_birth_refs.update({974478:['BTF6'],974480:['BTF12'],974481:['BTF13'],974482:['BTF8'],974483:['PJE6'],974484:['RKX1','BREI2011','PJE18'],974485:['PJE3'],974486:['CRE02','C'],974487:['CRE02','C'],974488:['PJE16']})
relative_death_refs.update({960361:['RAX1'],974484:['RKX1','BREI2011','PJE18'],974486:['CRE02','C'],974487:['CRE02','C'],974480:['BTF12']})
relative_birth_refs.update({
    974490:['AVS3','AVR1','AVR2','AVF2'],974491:['AVR1','AVR7','AVF1'],974494:['AVR1','AVF6'],
    974500:['AVS5','AVR1','AVF3'],974501:['AVR1','AVF4'],974502:['AVE1','AVR1','AVF7'],
    974511:['AVS1','AVS15'],974503:['AVS1','AVF11','AVR2'],974504:['AVF13','AVR1'],974505:['AVF14','AVR1'],
    974506:['CBL24','CBL3','AVF24','AVF29'],974507:['CBL4','AVF24','AVF29'],974508:['AVE7','AVF21','AVF22'],
    974509:['AVE8','AVF21','AVF23'],974559:['AVE7'],974560:['AVE8'],974510:['AVE11','AVF18','AVF19','AVF20']
})
relative_death_refs.update({974490:['AVS3','AVS7'],974503:['AVS4','AVS8'],974500:['AVS5','AVS9'],974504:['AVF13','AVR1'],974505:['AVF15','AVF29']})
relative_birth_refs.update({
    966008:['RSRBOMMER','SWG6776'],974265:['MLD11'],974270:['MLD15','MLD1','MLD32','MSO3'],
    974512:['SWG30035','SWG30030'],974513:['SWG30036'],974514:['SWG30033'],
    974515:['SWG18542'],974516:['MLD1','MLD32']
})
relative_death_refs.update({974265:['MLD11'],974512:['SWG30035','SHZF'],
    974513:['SWG30036'],974514:['SWG30033']})
relative_birth_refs.update({
    965479:['CJC1','GHC45','FTD3'],965480:['GHC45_36','MRC3'],965481:['CIN1984'],
    974233:['JRF2','JRF13'],974252:['MNC5','MNC6','MNC12','MNC13'],
    974520:['BCN2','BCN4','MNC19'],974537:['BCN3','BCN14'],974538:['BCN17'],974539:['BCN16','BCN18'],974528:['MNC20','VS80']
})
relative_death_refs.update({965479:['GHC45'],965481:['CIN1984'],974233:['JRF2','JRF12'],974528:['VS80']})
relative_birth_refs.update({974549: ['AVS18', 'AVS21'], 974550: ['AVS10', 'AVS13', 'AVS11'], 974551: ['AVS15'], 974552: ['AVE1', 'AVE5'], 974553: ['AVE5'], 974554: ['AVS22'], 974555: ['AVS23', 'VS73'], 974556: ['AVS24', 'MLE18'], 974557: ['AVS25', 'ROS57'], 974558: ['AVS26', 'PPI88']})
relative_death_refs.update({974547: ['AVS1', 'AVS15'], 974548: ['AVS1', 'AVS15'], 974549: ['AVS18', 'AVS19', 'AVS20'], 974550: ['AVS13', 'AVS14'], 974555: ['AVS23', 'VS73'], 974556: ['AVS24', 'MLE18'], 974557: ['AVS25', 'ROS57'], 974558: ['AVS26', 'PPI88']})
relative_birth_refs.update({974571:['BCM19','BCM16','BCM17'],974520:['BCM1','BCN2','BCN4','MNC19'],974537:['BCM1','BCN3','BCN14']})
relative_birth_refs.update({974569:['EBL1','VDC21','EBL8'],974570:['BCM9','BCM10','VDC20'],974572:['EBL1','VDC24','EBL5']})
relative_death_refs.update({974538:['BCM1'],974571:['BCM19','BCM16','BCM17']})
relative_birth_refs.update({974264:['NYB2','NYB3','MLD14'],974517:['MLD49','MLD72'],974561:['MLD16','NYB3'],974562:['NYB3','MLD16','MLD47'],974563:['MLD43'],974564:['MLD43'],974565:['MLD43'],974566:['MLD43'],974567:['MLD50'],974568:['MLD43']})
relative_death_refs.update({974264:['MLD20'],974517:['MLD49'],974562:['MLD48'],974563:['MLD44'],974564:['MLD55'],974565:['MLD44'],974568:['MLD55'],974567:['MLD50']})
relative_birth_refs[965758]=['JTR4']
relative_birth_refs.update({974579:['MLD72','MLD76'],974580:['MLD72','MLD75'],974581:['MLD72','MLD76']})
relative_death_refs.update({974579:['MLD76'],974580:['MLD75'],974581:['MLD76']})
relative_birth_refs[974582]=['MLD72','MLD77']
relative_death_refs[974582]=['MLD76']
relative_birth_refs[974577]=['NYB3','MLD65']
relative_birth_refs[974578]=['MLD65']
relative_birth_refs[974573]=['AVE13','AVM1','AVF30']
relative_birth_refs[974574]=relative_death_refs[974574]=['AVM1']
relative_birth_refs.update({974730:['CHMZ1'],974731:['GAT3','GAT2','AVM4','AVT1','AVT2'],974732:['AVT1'],974733:['AVT2']})
relative_death_refs.update({974732:['AVT4'],974733:['AVT2','AVT5']})
relative_birth_refs.update({974750:['MLD1'],974751:['MLD1','MLD93'],974752:['MLD98']})
relative_death_refs[974752]=['MLD98','MLD99','MLD101']
relative_birth_refs.update({974710:['AVC11','AVC15'],974711:['AVC8'],974712:['AVC1','AVC28'],974714:['AVC19'],974715:['AVC21']})
relative_death_refs.update({974502:['AVC2'],974560:['AVC4','AVC5','AVC2'],974710:['AVC11','AVC14','AVC15'],974713:['AVC1'],974714:['AVC19','AVC6','AVC1']})
relative_birth_refs[974608]=['AVP9','AVP10']
relative_birth_refs.update({974770:['AVC23','AVC24'],974771:['AVC31'],974772:['GAT4','GAT1','CHMZ1'],974773:['TEIL4','GAT1','CHMZ1']})
relative_death_refs.update({974770:['AVC30'],974771:['AVC31']})
relative_birth_refs[974609]=['AVP5','AVP6','AVP4']
relative_birth_refs[974509].append('AVP13')
relative_death_refs[974509]=['AVP13','AVP7']
relative_birth_refs.update({
    974591:['AVS31'],974592:['AVS36','AVS33'],974593:['AVM4','CIN1982'],974594:['AVM5','PPI90']
})
relative_death_refs.update({
    974511:['AVS27'],974592:['AVS36'],974593:['AVM4','CIN1982'],974594:['PPI90']
})
relative_death_refs[974576]=['AVE13']
relative_birth_refs[968417]=relative_birth_refs[968418]=['SMR1']
relative_death_refs[968417]=['SHB3','SHB4']
relative_death_refs[968418]=['SMR1','SHB7','SHB15']
for child in (968420,968421,968422):relative_birth_refs[child]=['SMR1']
for child in range(968423,968426):relative_birth_refs[child]=['SHB2']
relative_birth_refs[965483]=['APC2','PCH1']
relative_birth_refs[965484]=['APC2','PCH2']
relative_birth_refs[960067]=['CF54']
relative_death_refs[960067]=['CF54','CF33','BER25','BER26','BER28']
relative_birth_refs.update({974701:['MEL1','MZ25'],974702:['MZ46','MEL5'],974704:['MEL2'],974705:['MEL2'],974706:['MEL11','MEL14']})
relative_death_refs.update({974701:['MEL1'],974702:['MEL5','MEL6'],974703:['MEL8'],974704:['MEL8'],974705:['MEL8'],974706:['MEL12']})
relative_birth_refs.update({965461:['EG8','RHO7'],965459:['STD1','CIN1974','GHC41_41'],965477:['GHC44_37','DNE3'],974780:['CIN1977'],974781:['CIN1982','RHO8'],974782:['CIN2022','RHO10']})
relative_death_refs.update({965461:['EG8'],965459:['STD1','CIN1974'],974780:['CIN1977','RHO1'],974781:['CIN1982','RHO2'],974782:['CIN2022','RHO3','DNE6','RHO6']})
relative_birth_refs.update({968201:['CHAL2'],974785:['CHAL4'],974598:['HLG1','PMTV25'],974599:['PMTV22','PMTV25'],974764:['PMTV18','PMTV31'],974790:['PMTV32','PMTV31'],974791:['PMTV32'],974792:['PMTV29'],974751:['BVA1','MLD92','MLD93'],974752:['MLD98','BVA1']})
relative_death_refs.update({968215:['CHAL1'],968217:['CHAL1'],968006:['ROS73','ROS64','ROS65'],974598:['PMTV31'],974599:['PMTV27','PMTV28'],974764:['PMTV31'],974787:['HLG2','PMTV25','PMTV26'],974792:['PMTV29','PFD11'],974751:['BVA1','MLD92']})
relative_birth_refs.update({974793:['PMTV37'],974794:['PMTV38'],974795:['PMTV39','PMTV42'],974796:['PMTV40'],974797:['PMTV42']})
relative_death_refs.update({974794:['PMTV41'],974796:['PMTV40']})
relative_birth_refs.update({965463:['KJD1','KJD2','KJD3','GHC42_36'],965464:['KJD8','GHC42_38'],965465:['KJD9','GHC42_39'],974832:['BREI1994','KJD13'],974833:['CIN1999','KJD18'],974835:['KJD19'],974836:['PPI00','KJD20']})
relative_birth_refs[965466].append('KJD10')
relative_death_refs.update({974832:['BREI1994'],974833:['CIN1999'],974836:['PPI00']})
relative_birth_refs[974796].append('JGA1')
relative_birth_refs.update({974838:['JVR1','JGA3'],974839:['JGA2','JGA1','VS80']})
relative_death_refs.update({974837:['JVR1'],974838:['JGA3'],974839:['JGA2','VS80']})
relative_birth_refs.update({974787:['HLG6','HLG20','HLG2'],974841:['HLG3','HLG4','HLG5'],974847:['HLG17'],974843:['HLG13','HLG9']})
relative_death_refs[974842]=['HLG14','HLG15','HLG16','HLG9','HLG20']
relative_birth_refs.update({
    971558:['VRG25','KGE1','KGE3'],971564:['KGE3'],971566:['KGE1'],974848:['KGE1'],974849:['KGE1','KGE2'],974850:['KGE2'],974853:['KGE2'],
    968409:['WGN1','WGN21','WGN22'],968410:['WGN5'],968411:['WGN6'],968412:['WGN8'],968413:['WGN9'],968414:['WGN4','WGN25'],
    974860:['WGN3','WGN24'],974861:['WGN10','WGN30'],974865:['WGN14'],974867:['WGN16'],974868:['WGN17'],
    974869:['WGN35'],974870:['WGN18'],974871:['BREI1994','WGN20'],974872:['WGN7']})
relative_death_refs.update({
    971558:['KGE1','KGE3'],971564:['KGE1','KGE3'],971566:['KGE1'],974848:['KGE1'],974849:['KGE1','KGE2'],974853:['KGE2'],
    968409:['WGN1'],968412:['WGN8','WGN28'],968413:['WGN9','WGN31'],974860:['WGN3','WGN24'],
    974861:['WGN10','WGN32'],974865:['WGN14','WGN34'],974868:['WGN17'],974870:['WGN18'],974871:['BREI1994','WGN20']})
relative_birth_refs[960020]=['LF6','GA2','ANNL1']
relative_birth_refs[974873]=['ANNL1']
for i in (974924,974925,974926,974927):relative_death_refs[i]=['ANNL1']
for i in (974874,974875):relative_death_refs[i]=['ANNL1']
for i in range(974876,974882):relative_birth_refs[i]=['ANNL6']
relative_birth_refs[974883]=['FNY1']
relative_birth_refs[974884]=['FNY1', 'FNY6']
relative_birth_refs[974885]=['FNY2', 'FNY6']
relative_birth_refs[974886]=['FNY2', 'FNY6']
relative_birth_refs[974887]=['FNY2', 'FNY6']
relative_birth_refs[974888]=['FNY6']
relative_birth_refs[974889]=['FNY6']
relative_birth_refs[974890]=['FNY6']
relative_birth_refs[974829]=['KMC1', 'KMC2']
relative_birth_refs[974830]=['KMC2', 'KMC1']
relative_birth_refs[974891]=['KMC3', 'KMC6']
relative_birth_refs[974892]=['KMC3']
relative_birth_refs[974893]=['KMC4']
relative_birth_refs[974894]=['KMC5', 'KMC8', 'KMC20', 'LXR21']
relative_birth_refs[974895]=['KMC5', 'LXR22']
relative_birth_refs[974896]=['KMC9', 'KMC20']
relative_birth_refs[974897]=['KMC14', 'KMC12']
relative_birth_refs[974898]=['PFD10', 'KMC13']
relative_birth_refs[974899]=['KMC17', 'KMC12']
relative_birth_refs[974900]=['ROS57']
relative_birth_refs[974901]=['KMC21']
relative_death_refs[974894]=['KMC10', 'KMC11', 'KMC20']
relative_death_refs[974898]=['PFD10']
relative_death_refs[974900]=['ROS57']
relative_death_refs[974901]=['KMC21']
relative_birth_refs[974786]=['HLG23', 'HLG20']
relative_birth_refs[974840]=['JVR3', 'JVR1', 'JVR31', 'JVR33']
relative_death_refs[974840]=['JVR33', 'JVR32', 'JVR31']
relative_birth_refs[974904]=['JVR4', 'JVR5']
relative_death_refs[974904]=['JVR4', 'JVR5']
relative_death_refs[974905]=['JVR1']
relative_death_refs[974906]=['JVR1']
relative_death_refs[974907]=['JVR12','JVR9']
# L’acte du 15 reprend la naissance d’Anne et date son décès de la veille.
relative_birth_refs[974908]=['PECN1','PECN10']
relative_death_refs[974908]=['PECN1','PECN2']
relative_death_refs[975210]=['PECN1']
relative_death_refs[975211]=['PECN1']
relative_birth_refs[974913]=['JVR8']
relative_death_refs[974912]=['HLG24']
relative_birth_refs[974909]=['HLG31','HLG32']
relative_birth_refs[974910]=['HLG33','HLG26']
relative_birth_refs[974929]=['EG4']
relative_birth_refs[974930]=['MCT1']
relative_birth_refs[974931]=['MCT1']
relative_birth_refs[974932]=['MCT1', 'MCT7']
relative_birth_refs[974933]=['MCT1', 'MCT5']
relative_death_refs[974929]=['EG4']
relative_death_refs[974930]=['MCT2']
relative_death_refs[974932]=['MCT7']
relative_birth_refs[965486]=['APC8']
relative_birth_refs[965502]=['GTD9']
relative_birth_refs[965515]=['GTD10', 'FTD9']
relative_birth_refs[965517]=['GTD13', 'FTD9']
relative_birth_refs[965522]=['GTD15', 'VPT8']
relative_birth_refs[965523]=['EG4', 'CF4']
relative_birth_refs[965524]=['GTD17', 'FTD14', 'TSC21']
relative_birth_refs[965525]=['GTD18', 'CF4']
relative_birth_refs[965526]=['PTD7', 'FTD14', 'TSC14']
relative_death_refs[965486]=['APC8', 'APC17']
relative_death_refs[965518]=['PTD4', 'PTD5']
relative_death_refs[965523]=['EG4', 'CF4']
relative_death_refs[965525]=['CF4']
relative_birth_refs[974842]=['HLG30', 'HLG29']
relative_birth_refs[974934]=['JVR10', 'JVR9', 'JVR14']
relative_birth_refs[974935]=['JVR15', 'JVR25']
relative_birth_refs[974940]=['VS73', 'PJB4']
relative_death_refs[974913]=['JVR17', 'JVR18', 'JVR13', 'JVR26']
relative_death_refs[974934]=['JVR14', 'JVR10']
relative_death_refs[974935]=['JVR25', 'JVR15']
relative_death_refs[974936]=['JVR9']
relative_death_refs[974937]=['JVR9']
relative_death_refs[974939]=['HLG28']
relative_death_refs[974940]=['VS73']
relative_birth_refs[974941]=['JVR29', 'JVR30']
relative_death_refs[974941]=['JVR29', 'JVR30']
relative_birth_refs[960293]=['CIN1996']
relative_birth_refs[974954]=['WYP25']
relative_birth_refs[974956]=['WYP26']
relative_birth_refs[974957]=['WYP27']
relative_death_refs[960293]=['CIN1996']
relative_death_refs[974942]=['BIR66']
relative_death_refs[974943]=['BIR66']
relative_birth_refs[968426]=['SHB27']
relative_birth_refs[974267]=['MLD14', 'MLD15', 'MLD1']
relative_birth_refs[965595]=['CXB1', 'BRX5']
relative_death_refs[965595]=['BRX5']
relative_birth_refs[974958]=['HLG34']
relative_birth_refs[974959]=['HLG34']
relative_birth_refs[974961]=['WYP38']
relative_birth_refs[974962]=['WYP40']
relative_birth_refs[974963]=['WYP41']
relative_death_refs[974963]=['WYP42']
relative_birth_refs[974967]=['BREI2004', 'CAV22', 'CAV24']
relative_death_refs[974967]=['BREI2004', 'CAV24']
relative_birth_refs[974968]=['FWB2', 'MLD92']
relative_death_refs[974968]=['FWB1', 'FWB2']
relative_birth_refs[965516]=['GTD11', 'ESO4', 'ESO5', 'ESO6']
relative_birth_refs[965519]=['GTD12', 'VPT9', 'VPT10', 'VPT22', 'RSP10']
relative_birth_refs[965520]=['VS80', 'RSP12', 'LVC7', 'LVC11']
relative_birth_refs[965521]=['RSP13', 'LVC8', 'LVC12', 'RSP9']
relative_birth_refs[974969]=['RSP2', 'RSP6', 'RSP7']
relative_birth_refs[974970]=['EG10', 'RSP3']
relative_birth_refs[974971]=['PFD12', 'RSP4']
relative_birth_refs[974972]=['BREI2004', 'RSP5']
relative_birth_refs[974973]=['ESO1']
relative_birth_refs[974974]=['ESO20','ESO9','ESO12','ESO16','ESO2']
relative_birth_refs[974975]=['ESO7', 'ESO3']
relative_birth_refs[974976]=['RSV17', 'RSV13', 'RSV9', 'RSV7']
relative_birth_refs[974977]=['RSV1', 'RSV14']
relative_birth_refs[974978]=['RSV15']
relative_birth_refs[974979]=['RSP8']
relative_death_refs[965520]=['VS80']
relative_death_refs[974970]=['EG10']
relative_death_refs[974971]=['PFD12']
relative_death_refs[974972]=['BREI2004']
relative_birth_refs[974980]=['JVR36', 'JVR44']
relative_birth_refs[974981]=['JVR37', 'JVR46']
relative_birth_refs[974982]=['JVR38', 'JVR39', 'JVR47']
relative_birth_refs[974983]=['JVR39', 'JVR41', 'JVR42']
relative_birth_refs[974984]=['JGM1', 'JGM3', 'JGM4']
relative_birth_refs[974985]=['JGM3']
relative_birth_refs[974986]=['JGM4']
relative_birth_refs[974987]=['HLG38']
relative_birth_refs[974988]=['HLG38']
relative_birth_refs[974989]=['HLG39']
relative_death_refs[974984]=['JGM1']
relative_death_refs[974989]=['HLG40']
relative_death_refs[974902]=['HLG41', 'HLG42', 'HLG40']
relative_death_refs[974903]=['HLG40']
relative_death_refs[974990]=['HLG37']
relative_death_refs[974991]=['HLG37']
relative_birth_refs[960286]=['BRR30', 'BJO3']
relative_birth_refs[974994]=['BJO3', 'YKM29']
relative_birth_refs[974995]=['BJO3', 'YKM27']
relative_birth_refs[974996]=['BJO3', 'BREI2003']
relative_birth_refs[974999]=['EG5']
relative_birth_refs[975000]=['YKM22']
relative_death_refs[974994]=['YKM29']
relative_death_refs[974995]=['YKM27']
relative_death_refs[974996]=['BREI2003']
relative_death_refs[974999]=['EG5']
relative_death_refs[975000]=['YKM22']
relative_birth_refs[974268]=['MLD14', 'MLD15']
relative_birth_refs[974269]=['MLD14', 'MLD15']
relative_birth_refs[975003]=['MSO2']
relative_birth_refs[967046]=['HPA1']
relative_birth_refs[967041]=['HPA6', 'CH2', 'H8']
relative_birth_refs[975004]=['HPA2', 'HPA1']
relative_birth_refs[975007]=['HPA7']
relative_birth_refs[975008]=['EG10', 'HPA8']
relative_death_refs[967046]=['H8']
relative_death_refs[967041]=['CH2', 'H8']
relative_death_refs[975004]=['HPA2']
relative_death_refs[975005]=['HPA1']
relative_death_refs[975008]=['EG10']
relative_birth_refs[975009]=['GCE7', 'GCE8']
relative_birth_refs[975010]=['JMO1']
relative_birth_refs[975013]=['JMO6']
relative_birth_refs[975014]=['JMO7']
relative_birth_refs[975015]=['JMO8']
relative_birth_refs[975016]=['JMO9']
relative_birth_refs[975017]=['JMO10']
relative_birth_refs[975019]=['JMO13']
relative_death_refs[975010]=['JMO5', 'JMO4']
relative_birth_refs[975012]=['PECN7']
relative_death_refs[975012]=['PECN7','PECN8','PECN9']
relative_death_refs[975013]=['PECN5','PECN6']
relative_death_refs[975017]=['JMO10','JMO15']
relative_death_refs[974982]=['PECN3','PECN4']
relative_birth_refs[975020]=['ABJ1', 'ABJ2']
relative_birth_refs[975021]=['ABJ3']
relative_birth_refs[960373]=['SAL33', 'MGR1']
relative_birth_refs[960382]=['SAL34', 'MGR5']
relative_birth_refs[960379]=['ROS45', 'MGR3']
relative_birth_refs[960380]=['ROS47', 'MGR6']
relative_birth_refs[960381]=['ROS46', 'MGR3']
relative_birth_refs[968027]=['ROS56', 'MGR9']
relative_death_refs[975020]=['ABJ1', 'ABJ2']
relative_death_refs[975021]=['ABJ3', 'ABJ4']
relative_death_refs[960373]=['SAL33']
relative_death_refs[960382]=['SAL34']
relative_birth_refs[975018]=['JMO12', 'JMO14']
relative_death_refs[975018]=['JMO14']
relative_birth_refs[974955]=['VKS17']
relative_birth_refs[975026]=['VKS7']
relative_birth_refs[975027]=['VKS8']
relative_birth_refs[975028]=['VKS9']
relative_birth_refs[975029]=['VKS10']
relative_birth_refs[975030]=['VKS1']
relative_birth_refs[975031]=['VKS12', 'VKS13']
relative_birth_refs[975042]=['VKS23']
relative_death_refs[974954]=['VKS6']
relative_death_refs[974955]=['VKS16']
relative_death_refs[975023]=['VKS3']
relative_death_refs[975025]=['VKS6']
relative_death_refs[975029]=['VKS11']
relative_death_refs[975036]=['VKS22']
relative_death_refs[975043]=['VKS22']
relative_birth_refs[975045]=['GAT16']
relative_birth_refs[970102]=['RVP15']
relative_birth_refs[970007]=['BE37', 'RVP17']
relative_birth_refs[970022]=['RVP5', 'RVP9', 'RVP23']
relative_birth_refs[975046]=['PPI16']
relative_birth_refs[975047]=['RVP21']
relative_death_refs[970102]=['RVP19']
relative_death_refs[975046]=['PPI16']
relative_death_refs[975047]=['RVP21']
relative_death_refs[970013]=['BEX1', 'CRE02']
relative_birth_refs[975048]=['RVP31']
relative_birth_refs[975049]=['RVP32']
relative_birth_refs[975050]=['RVP33']
relative_death_refs[975050]=['RVP34']
relative_birth_refs[974882]=['VNT10','MLD21']
relative_death_refs[974882]=['MLD21','VNT10']
relative_birth_refs[974828]=['SHB18']
relative_death_refs[974828]=['SHB19','SHB20']
relative_birth_refs.update({974822:['TGS2','TGS3'],960368:['RMK4','RMI4','SAL32'],968001:['RMK4','RMI1','ROS1'],968002:['RMK1','ROS63','ROS65'],968006:['RMK1','ROS64','ROS65','RMI9']})
relative_death_refs.update({974822:['TGS1','TGS2'],960368:['RMK3']})
relative_birth_refs.update({974800:['BFL13'],974801:['BFL14']})
relative_birth_refs.update({974802:['CBL11'],974803:['CBL23']})
relative_birth_refs.update({974804:['TEIL2'],974805:['TEIL2'],974806:['TEIL2','TFD10'],974807:['TEIL1','TFD11'],974808:['TEIL3'],
 974809:['GAT5','GAT6'],974810:['GAT7'],974811:['GAT9'],974812:['GAT9'],974813:['GAT10'],974814:['GAT10'],
 974815:['GAT11'],974816:['GAT4'],974817:['GAT17'],974818:['GAT12','GAT13'],974819:['GAT12'],974820:['GAT14','GAT15'],974821:['GAT14']})
relative_death_refs.update({974773:['TEIL4','TEIL6'],974807:['TEIL1'],974808:['TEIL5','TEIL6'],974809:['GAT6'],974810:['GAT8'],974818:['GAT13'],974820:['GAT15']})
relative_birth_refs[969358]=['BAW4','BAW17']
for i,f,doubt,g,s,sex,birth,death,job,sources,note in parentes.people:
    refs=sources.split()
    person(i,g,s,sex,private=(960025<=i<=960038 or i>=960075 and i!=960160 and not 960443<=i<=960456 and not 960460<=i<=960477 and not 960480<=i<=960526 and not 965081<=i<=965595 and not 965609<=i<=965678 and not 965710<=i<=965761 and not 969300<=i<=969689 and not 969700<=i<=969773 and not 965812<=i<=965948 and not 971500<=i<=971683
            and i not in (974928,974914,974915,974916,974917,974918,974919,974920,974921,974922,974923,974909,974910,974911,974902,974903,974855,974840,974841,974843,974844,974845,974846,974847,974829,974830,974831,974834,974835,974827,974823,974824,974825,974826,974798,974799,974786,974787,974788,974789,974783,974784,974740,974741,960319,967051,967052,974015,974016,974281,974407,974450,974451,974452,974464,974466,974471,974473,974475,974517,974519,974529,974530,974542,974543,974544,974545,974546,974575,974595,974598,974599,974600,974601,974603) and not 970118<=i<=970162 and not birth) and not death)
    if i==960281:event('NATU','1937',refs=['BJO7'])
    if i==960286:event('NATU','10 SEP 1947',refs=['BJO3','BJO4','BJO5','BJO6'])
    if i in (974591,974554):
        event('EVEN','BET 1940 AND 1944','Comté de Cook, Illinois (États-Unis)',['MFX1','MFX2','MFX3','MFX4','MFX7'])
        text_line(2,'TYPE','Enregistrement aux États-Unis')
        text_line(2,'NOTE','Index de format A, période indicative. '+('Maria Merker, année 1894.' if i==974554 else 'Johann H. Maykemper, année 1896.'))
        event('EVEN','12 JUN 1951','',['MYU6','MYU7','MFX5','MFX6','MFX7'])
        text_line(2,'TYPE','Approbation de la suspension d’expulsion par le Congrès')
        text_line(2,'NOTE','Identification très probable d’après les deux numéros et le nom de naissance de Maria. Aucune naturalisation déduite.')
    if i in (974591,974554):
        event('RESI','1937','Francfort-sur-le-Main (Allemagne)',['MYT6','MYT7','MYT8'])
        text_line(2,'NOTE','Dernière résidence indiquée sur les documents de passage en Amérique du Nord.')
        event('EVEN','12 SEP 1937','Détroit, Michigan (États-Unis)',['MYT7'] if i==974591 else ['MYT8','MYT9'])
        text_line(2,'TYPE','Passage à la frontière')
    if i in (974740,974741,974591):event('RESI','21 MAY 1918','Kreuznach (Allemagne)',['AVS31'])
    if i in (902137,902107,902113):event('RESI','14 FEB 1885','6 rue des Amandiers, Paris 20ᵉ',['PMT8'])
    if i in (968418,968424,974883) or 974884<=i<=974887:
        event('CENS','23 JUN 1870','Sheldon (New York, États-Unis)',['FNY1','FNY2'])
        text_line(2,'NOTE','Ménage 377, pages 46 et 47. Identifications probables. Le recensement ne précise pas les liens.')
    if i in (968418,968424) or 974884<=i<=974890:
        event('CENS','17 JUN 1880','Sheldon (New York, États-Unis)',['FNY6'])
        text_line(2,'NOTE','Famille 328. La colonne 8 indique la parenté avec Elizabeth. Le lien avec les Brauner de 1850 reste très probable.')
    if 974886<=i<=974889:
        event('EVEN','1880','Sheldon (New York, États-Unis)',['FNY6'])
        text_line(2,'TYPE','École dans l’année du recensement')
    if i in (974269,974882):event('RESI','8 APR 1940',parentes.MALDEN_MA,['MSO1'])
    if i in (974270,974516):event('RESI','16 APR 1940',parentes.MALDEN_MA,['MSO3'])
    if i in (967046,975004):
        event('RESI','1926','Paris 11ᵉ',['HPA3'])
        text_line(2,'ADDR','52, rue de Malte')
    if i in (965493,965494,975009):
        event('RESI','1901','Ceyzérieu (Ain)',[{965493:'GCE1',965494:'GCE2',975009:'GCE3'}[i]])
        event('RESI','1906','Ceyzérieu (Ain)',[{965493:'GCE5',965494:'GCE6',975009:'GCE7'}[i]])
    if i==975003:event('RESI','APR 1940',parentes.MALDEN_MA,['MSO2'])
    if i in (974269,974882):event('RESI','APR 1950','Malden, Massachusetts, États-Unis',['VNT1','VNT2'])
    if i in (960020,974873):event('RESI','21 SEP 1874','Sarreguemines (Moselle)',['ANNL1'])
    if i in (960019,970001):event('RESI','23 DEC 1873','Sarreguemines (Moselle)',['BEX13'])
    if i in (970096,970097):event('RESI','23 DEC 1873','Beauraing, Belgique',['BEX13'])
    if i in (902107,902113):event('RESI','31 JAN 1891','41 rue des Amandiers, Paris 20ᵉ',['PMT4'])
    if i in (974598,974599):event('RESI','MAY 1896','Écluse n° 11, Vacon (Meuse)',['PMT36','PMT34'])
    if i in (974609,974712):
        event('RESI','25 OCT 1908','Muzy (Eure)',['AVC23'])
        event('RESI','1911','L’Estrée, Muzy (Eure)',['AVC26'])
    if i in (974494,974502,974508,974802):
        event('CENS','1866','Corbeil (Essonne)',['CBL9','CBL10','CBL11','AVP11'])
        text_line(2,'NOTE','Lignes 18 à 21 de la transcription automatique, à contrôler sur image.')
    if i in (974506,974803):
        event('CENS','1906','Corbeil (Essonne)',['CBL23','CBL24'])
        text_line(2,'NOTE','Index du recensement, à contrôler sur image.')
    if i in (974772,974773,974804,974805,974730,974806):
        event('CENS','1886','La Vallée, Teillé (Loire-Atlantique)',['TEIL2'])
    if i in (974730,974731):
        event('RESI','11 MAY 1915','30 rue de Sévigné, Fougères (Ille-et-Vilaine)',['AVT1'])
        event('RESI','21 APR 1917','30 rue de Sévigné, Fougères (Ille-et-Vilaine)',['AVT2'])
    if i in (974602,974690):event('RESI','1936','15 rue Notre-Dame, Void (Meuse)',['PMTV6','PMTV7'])
    if i in (974583,974597):event('RESI','14 MAR 1901','7 rue Chambon, Void (Meuse)',['PMT29','PMT30'])
    if i in (902135,974583):
        event('RESI','20 APR 1889','21 rue Duris, Paris 20ᵉ',['PMT9'])
        event('RESI','19 JUN 1890','26 rue Duris, Paris 20ᵉ',['PMT12'])
        event('RESI','18 FEB 1893','26 rue Duris, Paris 20ᵉ',['PMT22'])
    if i in (974517,974579,974580,974581,974582):
        event('RESI','1911','Hatley, Québec, Canada',['MLD77'])
        event('RESI','1901','Hatley, Québec, Canada',['MLD72','MLD73'])
    if i in (974517,974581):
        event('EDUC','1901','Hatley, Québec, Canada',['MLD72','MLD74'])
        text_line(2,'NOTE','Dix mois d’école dans l’année, colonne 28 du tableau 1.')
    if i in (974577,974578):
        event('RESI','1950','Malden, Massachusetts, États-Unis',['MLD65'])
    if i==974577:
        raw('1 EVEN')
        raw('2 TYPE Équipe féminine de basket du lycée, identification probable')
        raw('2 DATE 1931')
        text_line(2,'PLAC','Malden, Massachusetts, États-Unis')
        text_line(2,'NOTE','L’album de la promotion 1931-A donne les noms de six joueuses. Leur équipe a remporté tous ses matchs interclasses au moment de la publication.')
        cite(['MLD56','MLD57'],2)
    if i in (974564,974566,974568):event('RESI','10 APR 1940','Revere, Massachusetts, États-Unis',['MTU3'])
    if i in (974264,974561,974563,974577):event('RESI','11 APR 1940',parentes.MALDEN_MA,['MTU1'])
    if i==974562:event('RESI','22 APR 1940',parentes.MALDEN_MA,['MTU2'])
    if i in (974563,974564,974565,974566,974568):
        event('RESI','1950','Revere, Massachusetts, États-Unis',['MLD43'])
    if i==974565:
        for year,limits,report_ref in [(2007,'250 à 500','MLD45'),(2008,'50 à 100','MLD46')]:
            raw('1 EVEN')
            raw('2 TYPE Bénévolat au Seashore Trolley Museum')
            raw('2 DATE '+str(year))
            text_line(2,'PLAC','Kennebunkport, Maine, États-Unis')
            text_line(2,'NOTE',limits+' heures déclarées dans le rapport annuel.')
            cite([report_ref],2)
    if i in (974510,974573):
        event('RESI','12 MAY 1897','Mayenne (Mayenne)',['AVM1'])
        text_line(2,'NOTE','Au Pavé Morin, dans la déclaration de naissance de leur fils Marcel.')
    if i==974510:
        raw('1 EVEN')
        raw('2 TYPE Appel au service militaire')
        raw('2 DATE 13 NOV 1894')
        text_line(2,'NOTE','Bureau d’Évreux, classe 1892, matricule 337.')
        cite(['AVE10','AVE11'],2)
    if i in (974509,974560,974609):
        if i!=974609:event('RESI','1891','Le Mesnil-sur-l’Estrée (Eure)',['AVP1','AVP6'])
        event('RESI','1896','Le Mesnil-sur-l’Estrée (Eure)',['AVP2'])
        event('RESI','1901','Le Mesnil-sur-l’Estrée (Eure)',['AVP3'])
    if i in (974494,974502,974510):
        event('RESI','1891','Saint-Germain-sur-Avre (Eure)',['AVE2'])
        if i==974494:text_line(2,'NOTE','Le recenseur signale une demande de naturalisation, sans en donner l’issue.')
        if i!=974510:
            event('RESI','1896','Saint-Germain-sur-Avre (Eure)',['AVE3'])
            event('RESI','1901','Saint-Germain-sur-Avre (Eure)',['AVE4'])
    if i in (974202,974204):
        event('RESI','1926','Engelfangen (Sarre)',['RUG26','RUG27'])
        text_line(2,'NOTE','N° 24 dans l’annuaire de 1927, état de l’automne précédent.')
    if i in (974537,974538,974539,974540,974541):
        code={974537:'VDC3',974538:'VDC4',974539:'VDC5',974540:'VDC1',974541:'VDC2'}[i]
        event('CENS','1886','Vandeléville (Meurthe-et-Moselle)',[code])
        text_line(2,'NOTE','Transcription automatique à vérifier sur la liste manuscrite, 6 M 33/544. Les âges comportent des incohérences.')
    if i in (974540,974570,974569,974541,974571,974572):
        code={974540:'VDC6',974570:'VDC7',974569:'VDC12',974541:'VDC13',974571:'VDC14',974572:'VDC15'}[i]
        event('CENS','1891','Vandeléville (Meurthe-et-Moselle)',[code])
        text_line(2,'NOTE','Foyer très probable selon le relevé SocFace. Âges à contrôler sur le manuscrit.')
    if i in (974569,974541,974571,974572):
        event('CENS','1906','Bar-le-Duc',['EBL1'])
        text_line(2,'ADDR','Rue de l’Hospice')
        text_line(2,'NOTE','Ménage 2303. Le registre donne Louise Adèle Camus, Marc Auguste et Lucien Émile. Le prénom de la mère varie selon les listes.')
    if i==974520:
        event('RESI','28 FEB 1896','Vandeléville (Meurthe-et-Moselle)',['BCN1','BCN2','BCN7','BCN10'])
        text_line(2,'NOTE','Admission à domicile pour cinq ans. Lecture probable de la commune, Vaudeléville dans le répertoire.')
        event('NATU','4 SEP 1898',refs=['BCN4','BCN6','BCN9'])
    if i==974537:
        raw('1 EVEN')
        raw('2 TYPE Réintégration dans la nationalité française')
        raw('2 DATE 4 SEP 1898')
        cite(['BCN3','BCN5','BCN8'],2)
    if i in (974520,974537):
        for an,cles in [('1901','BCM3'),('1906','BCM4'),('1911','BCM13'),('1921','BCM5'),('1926','BCM14 BCM15'),('1931','BCM6'),('1936','BCM7')]:
            event('CENS',an,'Bar-le-Duc',cles.split())
        event('RESI','4 SEP 1898','Bar-le-Duc',['BCN3' if i==974537 else 'BCN4'])
    if i in (974537,974539,974540,974541,974542):
        day,code={974537:('28 JUL 1869','BCN14'),974539:('8 MAR 1836','BCN16'),
                  974540:('9 JUN 1862','BCN14'),974541:('21 FEB 1864','BCN14'),974542:('12 MAR 1866','BCN15')}[i]
        event('BAPM',day,'Vandeléville (Meurthe-et-Moselle)',[code])
    if i==965479:
        raw('1 EVEN')
        raw('2 TYPE Médaille de bronze de la Famille française, attribution probable')
        raw('2 DATE BEF 15 FEB 1936')
        text_line(2,'PLAC',place('Haraucourt-sur-Seille'))
        text_line(2,'NOTE','Une seule annonce reprise par deux journaux. Six enfants. L’identification de Marie à Marie-Clémentine reste à vérifier.')
        cite(['MRC1','MRC2'],2)
    if i==965808:
        raw('1 EVEN')
        raw('2 TYPE Médaille de bronze de la Famille française')
        raw('2 DATE BEF 26 APR 1953')
        text_line(2,'PLAC',place('Thionville'))
        text_line(2,'NOTE','Le journal du 25 avril 1953 attribue cinq enfants à Germaine Kintzig née Crouvoisier. Identification avec la mariée de 1941 à confirmer.')
        cite(['KTC1'],2)
    if i in (965779,965780):
        event('NATU','13 DEC 1927',refs=['HWM1','HWM2','HWM3','HWM4'])
        text_line(2,'NOTE','BB/34/460, document 65, feuille 7. Dossier 38999 X 27, BB/11/10494.')
        event('RESI','13 DEC 1927','Freyming',['HWM2','HWM4'])
    if i in (965766,965768):
        event('RESI','DEC 1938',parentes.MOY_GRANDE,['MLE10','MLE11'])
        text_line(2,'NOTE',('77' if i==965766 else '93')+', cité Saint-Robert.')
    if i==965768:
        raw('1 EVEN')
        raw('2 TYPE Médaille de bronze de la Famille française')
        raw('2 DATE BEF 26 APR 1953')
        text_line(2,'NOTE','Médaille annoncée le 25 avril 1953 pour cinq enfants.')
        cite(['MLE15'],2)
    if i==965744:
        event('NATU','20 FEB 1923',refs=['JTR1','JTR2','JTR3'])
        text_line(2,'NOTE','BB/34/450, document 40, feuille 5. Dossier 42240 X 14, BB/11/6503.')
        event('RESI','20 FEB 1923','Jœuf',['JTR2','JTR3'])
    if i==965680:
        raw('1 EVEN')
        raw('2 TYPE Membre honoraire du Carnaval Club')
        raw('2 DATE FROM 1972')
        text_line(2,'PLAC',place('Puttelange-aux-Lacs'))
        cite(['EML9'],2)
    if i==967034:
        text_line(1,'NAME',g+' /GRIMM/')
        raw('2 TYPE birth')
        text_line(2,'GIVN',g)
        raw('2 SURN GRIMM')
        cite(['RZH34','CF43'],2)
    if i==965072:
        text_line(1,'NAME',g+' /KUPPER/')
        raw('2 TYPE birth')
        text_line(2,'GIVN',g)
        text_line(2,'SURN','KUPPER')
        cite(['KFM11','KFM12'],2)
    if i in parentes.married_names:
        married=parentes.married_names[i]
        text_line(1,'NAME',g+' /'+married+'/')
        raw('2 TYPE married')
        text_line(2,'GIVN',g)
        text_line(2,'SURN',married)
        cite([{965949:'CIV29P',960263:'FAM4',960268:'FAM5',960283:'BRR25',960284:'BRR32',960287:'BRX6',965596:'BRX6',965598:'BRX6',965601:'YKM13',965700:'YKM36',960242:'BRX1'}.get(i,'FAM2')],2)
    if birth:event('BIRT',*birth,relative_birth_refs.get(i,refs))
    if i==974908:text_line(2,'NOTE','Date et lieu déclarés par les fils en 1913. Seule l’année est lisible dans l’index. Vérifier la naissance à Saint-Amandin.')
    if i==975012:text_line(2,'NOTE','Année estimée d’après les 60 ans déclarés au décès. Identité à confirmer à Belfort.')
    if i==971558:event('BAPM','1 OCT 1758','Völklingen (Sarre)',['KGE3'])
    if i==960305:
        event('BAPM','4 APR 1696','Saint-Avold',['MZF4'])
        event('BURI','27 JUN 1762','Église des Augustins, Sarrelouis (Saarlouis)',['MZF4'])
    if i==974262:
        text_line(2,'NOTE','Octobre 1887 en 1900, 23 octobre 1888 au décès. Le Michigan vient des recensements.')
        occupation('Bijoutier',['MLD15'],'22 APR 1910',parentes.MALDEN_MA)
        occupation('Directeur d’hôtel',['MLD30','MLD17'],'1938')
        event('BURI','NOV 1938',parentes.MALDEN_MA,['MLD30','MLD17'])
        text_line(2,'NOTE','Holy Cross. Le certificat donne le 23 novembre, le journal annonce les obsèques le jeudi 24. Vérifier le registre du cimetière.')
        event('RESI','NOV 1938',parentes.MALDEN_MA,['MLD30'])
        text_line(2,'ADDR','198 Broadway')
    if i==974264:
        event('EVEN','21 AUG 1913','Boston, Massachusetts, États-Unis',['NYB2'])
        text_line(2,'TYPE','Déclaration d’intention')
        event('NATU','21 FEB 1916','Boston, Massachusetts, États-Unis',['NYB3','NYB4','NYB5'])
    if i in (974264,974561,974562,974577):
        event('RESI','29 SEP 1915',parentes.MALDEN_MA,['NYB3'])
    if i in (974267,974263,974750,974751):
        event('RESI','5 JAN 1920',parentes.MALDEN_MA,['MLD1','MLD89'])
    if i==974267:occupation('Repasseuse dans un atelier de cravates',['MLD1','MLD90'],'5 JAN 1920',parentes.MALDEN_MA)
    if i==974263:
        occupation('Vendeur',['MLD1','MLD90','MLD91'],'5 JAN 1920',parentes.MALDEN_MA)
        occupation('Conducteur de tramway',['MLD15'],'22 APR 1910',parentes.MALDEN_MA)
        event('RESI','10 APR 1940','Boston, Massachusetts, États-Unis',['MLD111','MLD18'])
        occupation('Concierge de pension',['MLD111','MLD112'],'10 APR 1940','Boston, Massachusetts, États-Unis')
        occupation('Vendeur de combustible',['MLD18'])
        event('EVEN',location='Camp Hancock, États-Unis',refs=['MLD18'])
        text_line(2,'TYPE','Service militaire')
        text_line(2,'NOTE','Soldat, compagnie de remplacement du 3ᵉ régiment provisoire, selon le Malden Evening News du 8 avril 1941.')
    if i==974220:text_line(2,'NOTE','Naissance à 9 h. Déclaration du père le jour même à 15 h, acte n° 46.')
    if i in (974221,974222):event('RESI','16 MAY 1831','Schwarzenholz (Sarre)',['SM1831'])
    if i==974202:event('BAPM','22 FEB 1874','Völklingen (Sarre)',['RUG1'])
    if i==965039:text_line(2,'NOTE','Vers 1686 selon l’index de Limbach. Le foyer 2996 de Thalexweiler donne seulement une naissance avant 1700.')
    if i in (965039,965044):
        event('EVEN','27 NOV 1732',refs=['THAL132'])
        text_line(2,'TYPE','Emprunt de trente thalers')
        text_line(2,'NOTE','Michael Groß prête à Nikolaus Naumann de Neipel et à son épouse Anna Catharina Traud. Notariat de Schaumburg, 2/159–162, d’après le livre de Thalexweiler.')
    if death:event('DEAT',*death,relative_death_refs.get(i,refs))
    if i==975012:text_line(2,'NOTE','Acte du 9 février, transcrit le 26 mai dans le 11ᵉ. Rapprochement très probable malgré la variante Edmond pour Édouard.')
    if i in (974450,974451):
        event('EVEN','6 SEP 1740','Bisping',['BIS1'])
        text_line(2,'TYPE',('Marraine' if i==974450 else 'Parrain')+' de Christophe Caps')
    if i==974436:
        event('EVEN','FROM 10 JUL 1984 TO 24 AUG 1989','Schwarzenholz (Sarre)',['SHZN','SWG28501'])
        text_line(2,'TYPE','Mandat local')
        text_line(2,'NOTE','Ortsvorsteher de Schwarzenholz. Identification au mari de Paulina Wolf probable.')
    if i==974285:
        event('EVEN','FROM 1 APR 1914 TO 31 MAR 1922',refs=['JTR34'])
        text_line(2,'TYPE','Scolarité')
    if i==974288:
        event('EVEN','1 APR 1916',refs=['JTR34'])
        text_line(2,'TYPE','Entrée à l’école')
    if i==965758:text_line(2,'NOTE','5 ou 25 avril selon les rubriques du même relevé. Jour à vérifier.')
    if i==902121:text_line(2,'NOTE','L’avis familial est daté du 12 janvier. L’acte de décès reste à lire pour contrôler le jour et le lieu exacts.')
    if i==965453:text_line(2,'NOTE','Acte n° 87 du 22 février 1943. Décès à 11 h au Krankenstift Scheibe.')
    if i in (965453,965807):
        event('RESI','FEB 1943','Wallisfurth (Silésie)',['GLZ1'])
        text_line(2,'NOTE','Domicile déclaré sur l’acte de décès de Jules. Aucun numéro de camp dans l’acte.')
    if i==960474:
        event('EVEN','24 APR 1776','Strasbourg',['MZ39','MZ40'])
        text_line(2,'TYPE','Lettre à Caroline Louise de Bade sur son école de dessin')
    if i==960476:
        event('EVEN','1786','Abbaye de Lichtenthal, Baden-Baden (Allemagne)',['MZ34','MZ35'])
        text_line(2,'TYPE','Entrée à l’abbaye sous le nom de sœur Rosa')
        event('EVEN','1796',refs=['MZ36'])
        text_line(2,'TYPE','Rapport sur les événements de 1796')
        text_line(2,'NOTE','LKA 11/4, cité par Pia Schindele, p. 179, note 1471. Manuscrit non consulté.')
    if i==960463:event('BAPM','29 APR 1685','Weyer (Bas-Rhin)',['WYP2'])
    if i in (960468,960469,960470):
        day,doc={960468:('29 JUL 1708','WYP8'),960469:('7 DEC 1710','WYP9'),960470:('13 APR 1713','WYP10')}[i]
        event('BAPM',day,'Schalbach',[doc])
    if i==960306:
        text_line(2,'NOTE','Ljubljana Saint-Nicolas, 01212, vue 104, p. 204. Valentinus Menzinger, pictor egregius.')
        event('WILL','9 MAR 1759',refs=['MZ19','MZ16','MZ24'])
        text_line(2,'NOTE','Transcription publiée par Stanko Vurnik, p. 123–124. Jean et Marie Melling, enfants de sa sœur, héritent à parts égales. Cankar et la Galerie nationale nomment Agnès.')
    if i==960364:text_line(2,'NOTE','Mort à 20 h. Acte n° 9 du 15 avril 1890.')
    if i==960369:text_line(2,'NOTE','Morte à 18 h. Acte n° 35 du 12 décembre 1890.')
    if i==968201:event('BAPM','21 NOV 1735','Saint-Alpin, Châlons-en-Champagne (Marne)',['CHAL2'])
    if i==974785:event('BAPM','9 DEC 1736','Saint-Alpin, Châlons-en-Champagne (Marne)',['CHAL4'])
    if i==974751:
        event('EVEN','FROM 2 NOV 1942 TO 7 DEC 1945','',['BVA1','MLD93'])
        text_line(2,'TYPE','Service militaire')
    if i==974752:
        event('EVEN','FROM 12 JAN 1953 TO 16 MAR 1978','',['BVA1'])
        text_line(2,'TYPE','Service actif dans la marine américaine')
    if i==974828:
        event('EVEN','2 JAN 1864','Sheldon (New York, États-Unis)',['SHB18','SHB20'])
        text_line(2,'TYPE','Engagement pour trois ans dans la compagnie M')
        event('EVEN','3 JUN 1864','Cold Harbor (Virginie, États-Unis)',['SHB19','SHB20'])
        text_line(2,'TYPE','Blessure')
        event('BURI',None,'Annapolis (Maryland, États-Unis)',['SHB19'])
        text_line(2,'NOTE','Le greffier donne la ville. La tombe C 964 reste probable.')
    if i==974822:
        event('RESI','1918','Lewiston (Maine, États-Unis)',['TGS3'])
        event('EVEN','28 MAY 1918','Auburn (Maine, États-Unis)',['TGS3'])
        text_line(2,'TYPE','Incorporation')
        text_line(2,'NOTE','Francis J. Bruhmuller, matricule 2723677. 10e compagnie de la 151e brigade de dépôt.')
        event('EVEN','4 DEC 1918','',['TGS3'])
        text_line(2,'TYPE','Démobilisation au nom de Frank J. Bruhmuller')
        event('BURI',None,'Togus National Cemetery, Maine, États-Unis',['TGS1','TGS2','TGS6'])
        text_line(2,'NOTE','Section U, emplacement 5028. Date d’inhumation inconnue.')
    if i==968006:
        event('EVEN','22 JAN 1944','Natzweiler-Struthof (Bas-Rhin)',['ROS66','ROS67'])
        text_line(2,'TYPE','Immatriculation au camp de Natzweiler')
        text_line(2,'NOTE','Matricule 7078 sous le prénom Lucien.')
    if i==960223:text_line(2,'NOTE','Acte n° 1175, décès à 9 h 45. Jeanne, épouse d’Auguste Rufin, habitait Saint-Ouen.')
    if i==968228:text_line(2,'NOTE','Décès à 17 h à l’hôpital. Acte n° 186 du 29 novembre 1858.')
    if i==968031:
        event('EVEN','SEP 1916','Saint-Rambert-sur-Loire (Loire)',['ICR4','ICR5'])
        text_line(2,'TYPE','Arrivée au dépôt en provenance de Russie')
        text_line(2,'NOTE','Quatrième ligne de P 13806 sous le nom d’Artissen. Le 20 novembre est la date du tampon.')
        event('EVEN','JUN 1917','Saint-Étienne (Loire)',['ICR4','ICR6'])
        text_line(2,'TYPE','Hospitalisation')
        text_line(2,'NOTE','Hôpital mixte, fracture du troisième orteil droit. P 23019 donne le numéro 25 et P 13806 le 251.')
    if i==974452:occupation(job,['BIS1'],'6 SEP 1740')
    elif i==974573:
        occupation('Tisseuse',['AVE13'],'DEC 1895','Saint-Rémy-sur-Avre (Eure-et-Loir)')
        occupation('Brodeuse',['AVM1'],'12 MAY 1897','Mayenne (Mayenne)')
    elif i==974575:occupation(job,['AVE13'],'DEC 1895','Saint-Rémy-sur-Avre (Eure-et-Loir)')
    elif i==974510:
        occupation('Typographe',['AVE2','AVE11','AVE13'])
        occupation('Imprimeur',['AVM1'],'12 MAY 1897','Mayenne (Mayenne)')
    elif i==902107:
        occupation('Cloutier',['PMH17','PMH18'])
        occupation('Journalier',['PMT17','PMT1','PMT2'],'','Paris 20ᵉ')
    elif i==902136:occupation(job,['PMT1'],'1891','Paris 20ᵉ')
    elif i==902113:occupation(job,['PMT4'],'31 JAN 1891','Paris 20ᵉ')
    elif i in (902137,974590):occupation(job,['PMT8'],'14 FEB 1885','Paris 20ᵉ')
    elif i==902135:
        occupation('Journalière',['PMT10','PMT15','PMT9','PMT13','PMT22'],'','Paris 20ᵉ')
        occupation('Vernisseuse',['PMT11','PMT12'],'','Paris 20ᵉ')
    elif i==974583:
        occupation('Découpeur',['PMT15','PMT11','PMT12','PMT13'],'','Paris 20ᵉ')
        occupation('Journalier',['PMT9'],'20 APR 1889','Paris 20ᵉ')
        occupation('Journalier',['PMT22'],'20 FEB 1893','Paris 20ᵉ')
        occupation('Manœuvre',['PMT34','PMT38'],'23 MAY 1896','Void (Meuse)')
        occupation('Manœuvre',['PMT29'],'14 MAR 1901','Void (Meuse)')
    elif i==960305:occupation(job,['MZF4'])
    elif i==974595:
        occupation('Laboureur',['PMT41'],'10 SEP 1859','Farschviller (Moselle)')
        occupation('Cultivateur',['PMT34'],'23 MAY 1896','Farschviller (Moselle)')
    elif i==974599:occupation(job,['PMTV25'],'5 NOV 1849','Luméville-en-Ornois (Meuse)')
    elif i==974764:
        occupation('Gardien de la paix',['PMTV32'],'13 JUN 1889','Paris 12ᵉ')
        occupation('Gardien de la paix',['PMTV37'],'13 FEB 1891','Paris 13ᵉ')
        occupation('Gardien de la paix',['PMTV38'],'5 DEC 1892','Paris 13ᵉ')
        occupation('Gardien de la paix',['PMTV41'],'25 JUL 1894','Paris 13ᵉ')
        occupation('Gardien de la paix',['PMTV39'],'22 NOV 1896','Paris 13ᵉ')
        occupation('Gardien de la paix',['PMTV40'],'1 APR 1901','Paris 13ᵉ')
        occupation('Journalier',['PMTV31'],'28 MAY 1910','Paris 20ᵉ')
    elif i==974798:
        occupation(job,['BFL13'],'5 MAR 1885','Moyeuvre-Grande (Moselle)')
        occupation('Mineur',['BFL14'],'22 JUN 1886','Moyeuvre-Grande (Moselle)')
    elif i==974790:
        occupation(job,['PMTV31'],'29 MAY 1910','Paris 20ᵉ')
        occupation(job,['PMTV42'],'12 AUG 1916','Paris 20ᵉ')
        occupation(job,['JGA1'],'14 AUG 1920','Paris 20ᵉ')
        occupation(job,['JGM7'],'1926','Paris 20ᵉ')
    elif i==974797:occupation(job,['PMTV42'],'12 AUG 1916','Paris 20ᵉ')
    elif i==974796:
        occupation('Mouleur',['JGA1'],'14 AUG 1920','Paris 20ᵉ')
        occupation('Mouleur',['JGM7'],'1926','Paris 20ᵉ')
        occupation('Mouleur',['JGM5'],'1931','Paris 20ᵉ')
        occupation('Concierge',['JGM6'],'1936','Paris 20ᵉ')
    elif i==974839:
        occupation('Brunisseuse',['JGA1'],'14 AUG 1920','Paris 20ᵉ')
        occupation('Ouvrière',['JGM5'],'1931','Paris 20ᵉ')
        occupation('Concierge',['JGM6'],'1936','Paris 20ᵉ')
    elif i==974982:
        occupation('Plumassière',['JMO1'],'15 DEC 1888','Paris 11ᵉ')
        occupation('Plumassière',['JVR39'],'7 JAN 1909','Paris 11ᵉ')
        occupation('Marchande de vins',['JMO12'],'29 MAR 1919','Paris 19ᵉ')
        occupation('Plumassière',['PECN3'],'25 OCT 1932','Paris 19ᵉ')
    elif i==974983:
        occupation(job,['JVR39'],'7 JAN 1909','Paris 11ᵉ')
        occupation(job,['JMO12'],'29 MAR 1919','Paris 19ᵉ')
    elif i==974954:occupation(job,['VKS6'])
    elif i==975035:
        occupation('Ouvrier',['VKS18'],'9 JUL 1765','Veckersviller')
        occupation('Manœuvre',['VKS6'],'6 FEB 1779','Veckersviller')
    elif i==975036:occupation(job,['VKS21'],'17 SEP 1731','Lutzelbourg')
    elif i==975043:occupation(job,['VKS22'])
    elif i==975020:occupation(job,['ABJ1'],'2 SEP 1974','Chalon-sur-Saône (Saône-et-Loire)')
    elif i==975021:occupation(job,['ABJ3'],'10 NOV 1954','Paris 12ᵉ')
    elif i==975010:
        occupation('Homme de peine',['JMO1'],'15 DEC 1888','Paris 11ᵉ')
        occupation('Employé',['JMO5'],'25 NOV 1906','Paris 11ᵉ')
    elif i==975011:occupation(job,['JMO1'],'15 DEC 1888','Lens (Pas-de-Calais)')
    elif i==975012:occupation(job,['PECN7'],'8 FEB 1900','Paris 12ᵉ')
    elif i==975017:
        occupation('Employée de banque',['JMO12'],'29 MAR 1919','Paris 19ᵉ')
        occupation('Mécanicienne',['JMO13'],'22 MAY 1936','Paris 19ᵉ')
    elif i==975018:occupation(job,['JMO12'],'29 MAR 1919','Paris 19ᵉ')
    elif i==975019:occupation(job,['JMO13'],'22 MAY 1936','Paris 19ᵉ')
    elif i==974984:
        occupation('Brunisseuse',['JGM3'],'7 JAN 1922','Paris 19ᵉ')
        occupation('Découpeuse',['JGM4'],'4 AUG 1934','Paris 20ᵉ')
    elif i==974985:occupation(job,['JGM3'],'7 JAN 1922','Paris 19ᵉ')
    elif i==974986:occupation(job,['JGM4'],'4 AUG 1934','Paris 20ᵉ')
    elif i==974987:event('BAPM','5 SEP 1772','Badonvilliers (Meuse)',['HLG38'])
    elif i==974988:event('BAPM','16 NOV 1772','Badonvilliers (Meuse)',['HLG38'])
    elif i==974907:
        occupation('Repasseur',['JVR36'],'29 MAR 1864','Paris 20ᵉ')
        occupation('Émouleur',['JVR37'],'11 AUG 1868','Paris 20ᵉ')
        occupation('Émouleur',['JVR38'],'17 OCT 1870','Paris 20ᵉ')
        occupation(job,['JVR12'],'13 MAY 1896','Paris 20ᵉ')
    elif i==974908:
        occupation('Journalière',['JVR37'],'11 AUG 1868','Paris 20ᵉ')
        occupation('Journalière',['JVR38'],'17 OCT 1870','Paris 20ᵉ')
        occupation(job,['JVR9'],'2 MAR 1907','Paris 20ᵉ')
        occupation(job,['PECN1'],'14 DEC 1913','Paris 11ᵉ')
    elif i==974911:
        occupation('Cabaretier',['HLG33'],'23 OCT 1799','Montigny-lès-Vaucouleurs (Meuse)')
        occupation('Manœuvre',['HLG24'],'2 MAR 1823')
    elif i==974913:occupation(job,['JVR9','JVR15'],'2 MAR 1907','Paris 20ᵉ')
    elif i==974934:
        occupation('Blanchisseuse',['JVR9'],'2 MAR 1907','Paris 20ᵉ')
        occupation('Employée des PTT',['JVR20'],'1931','Paris 20ᵉ')
    elif i==974935:occupation(job,['JVR20','JVR21'],'1931','Paris 20ᵉ')
    elif i==974936:occupation(job,['JVR10'],'30 APR 1883','Paris 11ᵉ')
    elif i==974938:occupation(job,['HLG28'],'21 DEC 1799','Demange-aux-Eaux (Meuse)')
    elif i==974840:
        occupation('Teinturier',['JMO5','JVR31'],'26 NOV 1906','Paris 11ᵉ')
        occupation('Limonadier',['PECN1'],'15 DEC 1913','Paris 11ᵉ')
        occupation('Limonadier',['JVR1'],'7 AUG 1915','Paris 20ᵉ')
        occupation('Manœuvre',['JVR33'],'13 JAN 1926','Paris 20ᵉ')
    elif i==974837:
        occupation(job,['JGA2'],'23 OCT 1896','Paris 11ᵉ')
        occupation(job,['JGM1'],'9 JUN 1899','Paris 20ᵉ')
        occupation(job,['JVR4'],'10 OCT 1901','Paris 20ᵉ')
    elif i==974838:
        occupation('Ourdisseuse',['JGA2'],'23 OCT 1896','Paris 11ᵉ')
        occupation('Ménagère',['JGM1'],'9 JUN 1899','Paris 20ᵉ')
        occupation('Tisseuse',['JVR4'],'10 OCT 1901','Paris 20ᵉ')
        occupation('Passementière',['JVR1'],'7 AUG 1915','Paris 20ᵉ')
        occupation('Passementière',['JGA3'],'20 MAY 1920','Paris 20ᵉ')
    elif i==974845:occupation(job,['HLG20'],'29 MAR 1826','Dainville-aux-Forges (Meuse)')
    elif i==974787:event('BAPM','20 FEB 1790','Dainville-aux-Forges (Meuse)',['HLG6'])
    elif i==971562:occupation(job,['KGE1'])
    elif i==971564:occupation(job,['KGE3'])
    elif i==974861:
        occupation('Berger',['WGN10'])
        occupation('Journalier',['WGN10'])
    elif i in (974862,974864,974865,974872):occupation(job,refs[:1])
    elif i==974786:
        event('BAPM','6 MAR 1782','Badonvilliers (Meuse)',['HLG23'])
        occupation('Manœuvre',['HLG41'],'1 FEB 1801','Badonvilliers (Meuse)')
        occupation('Tissier',['HLG39','HLG40'],'3 JAN 1809','Badonvilliers (Meuse)')
        occupation('Cultivateur',['HLG13'],'2 JUL 1819','Badonvilliers (Meuse)')
        occupation('Garde forestier',['HLG26','HLG24'],'11 MAR 1823','Luméville-en-Ornois (Meuse)')
        occupation('Garde forestier',['HLG14'],'27 AUG 1825','Luméville-en-Ornois (Meuse)')
        occupation('Garde forestier',['HLG20'],'29 MAR 1826','Luméville-en-Ornois (Meuse)')
        occupation('Garde forestier',['HLG17'],'12 MAY 1827','Horville (Meuse)')
        occupation('Garde forestier',['HLG1'],'8 JUN 1829','Horville (Meuse)')
        occupation('Coquetier',['HLG9'],'23 JUL 1844','Luméville-en-Ornois (Meuse)')
        occupation('Coquetier',['HLG2'],'11 MAR 1847','Luméville-en-Ornois (Meuse)')
        occupation('Manouvrier',['PMTV25'],'5 NOV 1849','Luméville-en-Ornois (Meuse)')
    elif i in (974843,974844):occupation(job,['HLG9'],'23 JUL 1844','Luméville-en-Ornois (Meuse)')
    elif i in (974788,974789):occupation(job,['PMTV25'],'5 NOV 1849','Luméville-en-Ornois (Meuse)')
    elif i==969765:occupation(job,['SFA4','SFA5','SFA9','SFA11'],'FROM 1823 TO 1829')
    elif i==974828:occupation(job,['SHB18','SHB19','SHB20'],'1864')
    elif i==974822:occupation(job,['TGS2','TGS3'],'1918')
    elif i==968006:occupation(job,['ROS73'])
    elif i==968205:occupation(job,['CHAL4'],'9 DEC 1736','Châlons-en-Champagne (Marne)')
    elif i==968215:occupation(job,['CHAL1'])
    elif i==974598:
        occupation('Sabotier',['HLG3'],'17 MAR 1850','Luméville-en-Ornois (Meuse)')
        occupation('Sabotier',['PMTV25'],'5 NOV 1849','Luméville-en-Ornois (Meuse)')
        occupation('Éclusier',['PMTV27'],'16 MAR 1901','Vacon (Meuse)')
        occupation('Sabotier',['PMTV17'],'7 JUN 1856','Mauvages (Meuse)')
        occupation('Sabotier',['PMTV18'],'11 MAY 1859','Mauvages (Meuse)')
        occupation('Sabotier',['PMTV16'],'6 NOV 1861','Mauvages (Meuse)')
        occupation('Éclusier',['PMTV1'],'27 MAY 1864','Vacon (Meuse)')
        occupation('Éclusier',['PMTV3'],'21 NOV 1866','Vacon (Meuse)')
        occupation('Éclusier',['PMTV11'],'20 JUL 1892','Vacon (Meuse)')
        occupation('Éclusier',['PMT34','PMT36'],'MAY 1896','Vacon (Meuse)')
    elif i==974603:
        occupation('Manœuvre',['PMTV13','PMTV11','PMTV12'],'1892','Vacon (Meuse)')
        occupation('Éclusier',['PMT35'],'23 MAY 1896','Mauvages (Meuse)')
    elif i==974691:occupation(job,['PMTV15'],'28 MAY 1892','Vacon (Meuse)')
    elif i==974762:
        occupation('Charron',['PMTV15'],'28 MAY 1892','Uriménil (Vosges)')
        occupation('Manœuvre',['PMT35'],'23 MAY 1896','Void (Meuse)')
    elif i in (974760,974597):
        event('EVEN','17 SEP 1892','Vacon (Meuse)',['PMTV12'])
        text_line(2,'TYPE','Reconnaissance de Marie Marguerite Garnier par sa mère Amélie Eugénie')
    elif i==974604:
        occupation('Cultivateur',['PMTJ6'],'','Void (Meuse)')
        occupation(job,['PMT51','PMT52','PMTJ6'],'29 MAR 1918','Courtemanche (Somme)')
        event('EVEN','8 MAY 1920','Montdidier (Somme)',['PMTJ6'])
        text_line(2,'TYPE','Transfert au cimetière militaire français')
        text_line(2,'NOTE','Tombe n° 874 en 1920. Emplacement actuel à vérifier.')
        event('EVEN','14 APR 1918','',['PMTJ6'])
        text_line(2,'TYPE','Citation à l’ordre de la brigade n° 33')
        text_line(2,'NOTE','Croix de guerre avec étoile de bronze selon le registre. La citation donne le 30 mars, la disparition le 29.')
    elif i==974602:
        occupation(job,['PMT28'],'1931','Void (Meuse)')
        occupation('Propriétaire cultivateur',['PMTV6'],'1936','Void (Meuse)')
    elif i==965524:
        occupation('Chauffeur d’automobile',['PTD9','TSC16'],'1926','Nancy (Meurthe-et-Moselle)')
        occupation('Chauffeur',['TSC18'],'1931','Nancy (Meurthe-et-Moselle)')
    elif i==965517:
        occupation('Jardinier',['VPT7'],'1898','Toul (Meurthe-et-Moselle)')
        occupation('Jardinier patron',['TSC5'],'1901','Toul (Meurthe-et-Moselle)')
    elif i==965518:
        occupation('Jardinière',['TSC10'],'1921','Toul (Meurthe-et-Moselle)')
        occupation('Maraîchère',['PTD4','PTD5'],'1924','Toul (Meurthe-et-Moselle)')
    elif i==965486:occupation(job,['APC8','APC17'],'1952')
    elif i==965523:occupation(job,['PTD8'],'1925','Nancy (Meurthe-et-Moselle)')
    elif i==965525:occupation(job,['PTD10'],'1926','Nancy (Meurthe-et-Moselle)')
    elif i==974516:occupation(job,['MLD32','JMS3'],'APR 1950',parentes.MALDEN_MA)
    elif i in (967046,975004):occupation(job,['HPA1'],'29 MAY 1923','Paris 4ᵉ')
    elif i in (975005,975006):
        occupation(job,['HPA2'],'30 NOV 1902','Brecé (Mayenne)')
        if i==975006:occupation(job,['HPA1'],'29 MAY 1923','Brecé (Mayenne)')
    elif i==975009:occupation('Serrurier',['GCE7'],'1906','Ceyzérieu (Ain)')
    elif i==975003:occupation(job,['MSO2'],'APR 1940',parentes.MALDEN_MA)
    elif i==974269:occupation(job,['MLD1','MLD89','MLD90','MLD91'],'JAN 1920','Malden, Massachusetts, États-Unis')
    elif i==974883:occupation(job,['FNY4','FNY5','FNY1'],'1870','Sheldon (New York, États-Unis)')
    elif i==974882:
        occupation(job,['VNT1','VNT3','MLD21'],'APR 1950','Massachusetts, États-Unis')
        event('EVEN','22 SEP 1961','',['VNT9'])
        text_line(2,'TYPE','Médaille Henry Price')
        text_line(2,'NOTE','Distinction maçonnique relatée dans la chronique du cinquantenaire de la loge, en 1976.')
    elif i in (960020,974873):occupation(job,['ANNL1'],'21 SEP 1874','Sarreguemines (Moselle)')
    elif i==974874:occupation(job,['ANNL1'],'BEF 21 SEP 1874')
    elif i in (960019,970001):occupation(job,['BEX13'],'23 DEC 1873','Sarreguemines (Moselle)')
    elif i==970096:occupation(job,['BEX13'],'23 DEC 1873','Beauraing, Belgique')
    elif i==974509:
        occupation('Ouvrière de fabrique',['AVE8'],'3 FEB 1887','Saint-Germain-sur-Avre (Eure)')
        occupation('Ouvrière d’imprimerie',['AVP6','AVP1'],'15 JUN 1891','Le Mesnil-sur-l’Estrée (Eure)')
        occupation('Brocheuse',['AVP2'],'1896','Le Mesnil-sur-l’Estrée (Eure)')
    elif i==974560:
        occupation(job,['AVE8'],'3 FEB 1887','Saint-Germain-sur-Avre (Eure)')
        occupation(job,['AVP1','AVP6'],'1891','Le Mesnil-sur-l’Estrée (Eure)')
        occupation(job,['AVP2'],'1896','Le Mesnil-sur-l’Estrée (Eure)')
        occupation(job,['AVP3'],'1901','Le Mesnil-sur-l’Estrée (Eure)')
        occupation(job,['AVC20'],'25 JUL 1903','Le Mesnil-sur-l’Estrée (Eure)')
        occupation(job,['AVC4','AVC5'],'15 AUG 1905','Le Mesnil-sur-l’Estrée (Eure)')
    elif i==974491:
        occupation(job,['CBL18'],'1886','Corbeil (Essonne)')
        occupation(job,['CBL21'],'1891','Corbeil (Essonne)')
    elif i==974501:
        occupation('Journalier',['CBL13'],'1872','Corbeil (Essonne)')
        occupation('Horloger à vérifier',['CBL17'],'1886','Corbeil (Essonne)')
    elif i==974506:
        for year,key in [(1872,'CBL15'),(1886,'CBL19'),(1891,'CBL22'),(1906,'CBL24')]:
            occupation(job,[key],str(year),'Corbeil (Essonne)')
    elif i==974803:occupation(job,['CBL23'],'1906','Corbeil (Essonne)')
    elif i in (974508,974559):
        occupation('Domestique',['AVP9'],'5 APR 1884','Dreux (Eure-et-Loir)')
        occupation('Journalière' if i==974508 else 'Journalier',['AVC11'],'17 SEP 1918','Saint-Rémy-sur-Avre (Eure-et-Loir)')
    elif i in (974609,974712):
        for day,town,ref_key in [('22 JUN 1907','Le Mesnil-sur-l’Estrée (Eure)','AVC1'),('25 OCT 1908','Muzy (Eure)','AVC23')]:
            occupation('Brocheuse' if i==974609 else job,[ref_key],day,town)
        occupation('Couturière à son compte' if i==974609 else 'Menuisier',['AVC26'],'1911','Muzy (Eure)')
    elif i==974771:occupation(job,['AVC31'],'15 JUL 1975','Paris 10ᵉ')
    elif i==974772:
        occupation('Garde-barrière',['CHMZ1'],'5 MAR 1878','Chemazé (Mayenne)')
        occupation('Chef d’équipe',['TEIL2','TEIL3'],'1886','Teillé (Loire-Atlantique)')
    elif i==974773:
        occupation(job,['TEIL1'],'26 SEP 1885','Teillé (Loire-Atlantique)')
        occupation(job,['TEIL2','TEIL3'],'1886','Teillé (Loire-Atlantique)')
        occupation(job,['TEIL4'],'2 MAR 1887','Teillé (Loire-Atlantique)')
    elif i==974710:
        occupation('Apprenti bourrelier',['AVC9'],'1906','Saint-Rémy-sur-Avre (Eure-et-Loir)')
        occupation(job,['AVC11'],'17 SEP 1918','')
        event('EVEN','17 SEP 1918','Provins (Seine-et-Marne)',['AVC11','AVC15'])
        text_line(2,'TYPE','Mort pour la France')
        text_line(2,'NOTE','Brigadier au 6ᵉ régiment de dragons. Hôpital complémentaire n° 3. Classe 1911, n° 542 au recrutement de Dreux.')
    elif i==974750:occupation(job,['MLD1','MLD90','MLD91'],'5 JAN 1920',parentes.MALDEN_MA)
    elif i==974752:
        occupation(job,['MLD98','MLD99','MLD108'])
        event('EVEN','1958','Wright-Patterson, Ohio, États-Unis',['MLD102','MLD103','MLD107','MLD98'])
        text_line(2,'TYPE','Essais préalables au programme Mercury')
        text_line(2,'NOTE','Premier groupe de quatre plongeurs selon Norm Olson. Le rapport de 1959 confirme le nombre total de douze sans donner les noms.')
        event('EVEN','1962','États-Unis',['MLD100','MLD99','MLD101'])
        text_line(2,'TYPE','Membre de la SEAL Team Two dès sa création')
        event('EVEN','JUN 1967','Little Creek, Virginie, États-Unis',['MLD108','MLD109'])
        text_line(2,'TYPE','Retour avec Prince')
        text_line(2,'NOTE','Bill joue avec son berger allemand sur la photographie publiée par DogMan, page 7.')
        event('EVEN',refs=['MLD98','MLD99'])
        text_line(2,'TYPE','Deux Purple Hearts')
    elif i==974715:occupation(job,['AVC21'],'25 JUL 1903','Le Mesnil-sur-l’Estrée (Eure)')
    elif i==974711:occupation(job,['AVC8'],'1906','Saint-Rémy-sur-Avre (Eure-et-Loir)')
    elif i==974511:occupation(job,['AVS15'],'29 JUL 1893','Sarreguemines (Moselle)')
    elif i==974551:
        occupation(job,['AVS15'],'29 JUL 1893','Sarreguemines (Moselle)')
        occupation(job,['AVS27'],'16 MAY 1913','Sarreguemines (Moselle)')
        occupation(job,['AVS31','AVS32'],'21 MAY 1918','Sarreguemines (Moselle)')
        occupation(job,['AVS33'],'30 SEP 1925','Sarreguemines (Moselle)')
    elif i in (974730,974731):
        if i==974730:occupation(job,['AVM4'],'12 DEC 1906','Fougères (Ille-et-Vilaine)')
        occupation(job,['AVT1'],'11 MAY 1915','Fougères (Ille-et-Vilaine)')
        occupation(job,['AVT2'],'21 APR 1917','Fougères (Ille-et-Vilaine)')
    elif i==974740:occupation(job,['AVS31'],'21 MAY 1918')
    elif i==974591:
        occupation('Technicien',['AVS31'],'21 MAY 1918','Sarreguemines (Moselle)')
        occupation('Ingénieur',['MFF1','MFF2','MYT2','MYT3'],'1923','Francfort-sur-le-Main (Allemagne)')
        occupation('Ingénieur',['MFF4','MFF5'],'1926','Francfort-sur-le-Main (Allemagne)')
        occupation('Ingénieur',['MFF8','MFF9','MYT5'],'1936','Francfort-sur-le-Main (Allemagne)')
        occupation('Ingénieur',['MYT6','MYT7'],'12 SEP 1937','Détroit, Michigan (États-Unis)')
    elif i==974592:occupation(job,['AVS33'],'30 SEP 1925','Sarreguemines (Moselle)')
    elif i==974264:
        occupation('Ouvrier du bois',['NYB2','NYB3'],'29 SEP 1915',parentes.MALDEN_MA)
        occupation('Travail du bois dans un arsenal de la marine',['MTU1'],'1940')
        occupation(job,['MLD19','MLD20'])
    elif i==974582:occupation(job,['MLD77'],'1911')
    elif i==974579:occupation(job,['MLD72'],'1901')
    elif i==974578:occupation(job,['MLD65','MLD67'],'1950')
    elif i==974577:occupation('Secrétaire dans les assurances',['MTU1','MTU4','MTU5'],'1940')
    elif i==974564:occupation(job,['MTU3'])
    elif i==974562:
        occupation('Peintre dans un arsenal de la marine',['MTU2'],'1940')
        occupation(job,['MLD47'],'1950')
    elif i==974563:occupation(job,['MLD43'],'1950')
    elif i==974565:occupation(job,['MLD44','MLD45','MLD46'])
    elif i==974566:occupation(job,['MTU3','MLD43','MLD44'])
    elif i in (974537,974540,974541):
        occupation('Dentellière selon le relevé',[{974537:'VDC3',974540:'VDC1',974541:'VDC2'}[i]],'1886','Vandeléville (Meurthe-et-Moselle)')
        if i==974540:occupation('Dentellière selon le relevé',['VDC6'],'1891','Vandeléville (Meurthe-et-Moselle)')
    elif i==974538:occupation('Manœuvre selon le relevé',['VDC4'],'1886','Vandeléville (Meurthe-et-Moselle)')
    elif i==974539:occupation('Manœuvrière selon le relevé',['VDC10'],'1896','Vandeléville (Meurthe-et-Moselle)')
    elif i==974570:
        occupation('Sabotier selon le relevé',['VDC7'],'1891','Vandeléville (Meurthe-et-Moselle)')
        occupation('Manœuvre',['BCM1'],'21 FEB 1898','Bar-le-Duc')
        occupation('Fondeur chez Durenne',['BCM9'],'1906','Bar-le-Duc')
    elif i==974569:
        for an,code in [('1901','BCM11'),('1906','EBL1')]:occupation('Chauffeur chez Durenne',[code],an,'Bar-le-Duc')
    elif i==974572:occupation(job,['EBL1'],'1906','Bar-le-Duc')
    elif i==974571:
        occupation('Commis de greffe civil',['BCM11'],'1901','Bar-le-Duc')
        occupation('Comptable',['BCM13','BCM16'],'1911','Bar-le-Duc')
    elif i==974568:occupation(job,['MLD55'])
    elif i==974453:occupation(job,['BIS8'])
    elif i==974221:occupation(job,['SM1831'],'16 MAY 1831','Schwarzenholz (Sarre)')
    elif i==974280:occupation(job,['PLU52'],'FROM 1969','Sarrelouis (Saarlouis)')
    elif i==968201:
        for year in (1780,1783,1785,1786):
            occupation(job,['GOU1','GOB1','GOB'+str(year)],str(year),'Valognes (Manche)' if year>=1785 else '')
            text_line(2,'NOTE','Année de l’édition. L’annuaire nomme M. Goussiez sans prénom. Lieu de garnison du régiment, présence personnelle à vérifier.')
    elif i==960280:occupation(job,['BADT1'],'JUN 1936')
    elif job:occupation(job,{
        960063:['CF41','BER2'],960067:['BER6','BER25','BER26'],960070:['CF41','BER9'],
        974425:['SWG27991'],974426:['SWG27990'],974427:['SWG28327'],974428:['SWG28326'],974430:['SWG29637'],974432:['SWG28134'],974433:['SWG29635'],974436:['SWG28501'],974438:['SWG28338'],974439:['SWG28720'],974441:['SWG30106'],974442:['SWG29617'],974444:['SWG27977'],974448:['SWG28547'],
        974404:['JTR52'],974406:['JTR52'],974408:['JTR32'],974416:['JTR52'],965759:['JTR32'],
        960138:['PFD26','PFD22'],960156:['PFD23','PFD26','PFD22','PFD47'],960157:['PFD46','PFD22'],
        960223:['PFD47'],975001:['PFD47'],975002:['PFD47'],960168:['PFD26','PFD47'],
        965469:['APC1','GEN37M'],965470:['APC1','GEN36','GEN37M','LEA40'],965471:['GEN36','GEN37M'],
        965487:['GEN36','LEA40'],972010:['LEA40'],965482:['APC2','POU31'],965483:['APC2','POU96'],965453:['GLZ1'],
        965779:['HWM2','HWM4'],965766:['MLE10','MLE11'],966050:['MZMPARIS'],960364:['PLG5'],960320:['SAL29'],902121:['PMH46','PMH48','PLU3','PLU12','PLU14','PLU20'],
        960379:['ROS45'],968009:['ROS9'],968010:['ROS10'],968024:['ROS24','ROS44'],
        968028:['ROS28'],968031:['ROS31'],968203:['GOU26'],
        960040:['CPR1','CPR6','HAG76'],967042:['HAG73'],967046:['HPA1'],
        968217:['GOU33'],968225:['GOU38'],967030:['CH28','CH14','CH15'],
        969004:['BWJ1','RWG30'],969006:['RWG7'],969008:['GWB8']
    }.get(i,refs))
    if i in (965487,965470):
        event('RESI','23 APR 1940','Paris 19ᵉ',['LEA40'])
        text_line(2,'ADDR','148, avenue Jean-Jaurès')
    if i==960040:
        raw('1 EVEN')
        text_line(2,'TYPE','Médaille militaire')
        raw('2 DATE 11 JUL 1947')
        text_line(2,'NOTE','Date du décret. La liste parue les 18 et 19 août donne le grade de gendarme, 21 ans de services et une campagne. La date de remise reste inconnue.')
        cite(['JCR17','JCR18','HAG76'],2)
    if i==967042:
        event('RESI','21 JAN 1973','Batzendorf (Bas-Rhin)',['HAG73'])
    if i==972010:
        raw('1 EVEN')
        text_line(2,'TYPE','Homologation au titre des Forces françaises de l’intérieur')
        text_line(2,'NOTE','GR 16 P 147743. Période et unité à vérifier dans le dossier.')
        cite(['LIV16'],2)
    if i in (965469,965470,965471):
        event('RESI','1 APR 1937','Paris 19ᵉ',['GEN37M'])
        text_line(2,'ADDR','148, avenue Jean-Jaurès')
    if i in (965472,965484):
        event('CENS','1926','Paris 14ᵉ',['PCH3'])
        text_line(2,'ADDR','Passage Dareau')
    if i==965484:
        occupation('Receveur de la STCRP',['PCH2'])
        event('RESI','JAN 1927','Montrouge (Hauts-de-Seine)',['PCH2'])
        text_line(2,'ADDR','30, avenue de la République')
        event('EVEN','2 SEP 1939','',['PCH2'])
        text_line(2,'TYPE','Arrivée au corps')
    if i==965483:
        occupation('Receveur',['PCH1'])
        event('RESI','13 SEP 1923','Montrouge (Hauts-de-Seine)',['PCH1'])
        text_line(2,'ADDR','30, avenue de la République')
        event('RESI','27 SEP 1926','Paris 14ᵉ',['PCH1'])
        text_line(2,'ADDR','43, rue de la Tombe-Issoire')
        event('EVEN','29 AUG 1939','',['PCH1'])
        text_line(2,'TYPE','Arrivée au corps')
    if i in (965482,965483):
        event('CENS','1926','Montrouge (Hauts-de-Seine)',['POU96','POU97'])
        text_line(2,'ADDR','30, avenue de la République')
        if i==965483:occupation('Machiniste',['POU96'],'1926','Montrouge (Hauts-de-Seine)')
        for year,source in [('1931','POU31'),('1936','POU36')]:
            event('RESI',year,'Paris 14ᵉ',[source])
            text_line(2,'ADDR','43, rue de la Tombe-Issoire')
    if i in (966048,966049):
        event('RESI','16 JUN 1934','Sainte-Marie-aux-Chênes',['MZMPARIS'])
        text_line(2,'NOTE','Domicile déclaré au mariage à Paris.')
    if i in parentes.baptisms_voelklingen:event('BAPM',parentes.baptisms_voelklingen[i],parentes.VO,refs)
    if i==968426:event('BAPM','3 OCT 1844','',['SHB27'])
    if i==974963:event('BURI','3 AUG 1725','Veckersviller',['WYP42'])
    if i==974968:
        event('BURI','25 OCT 1914','Holy Cross, Massachusetts, États-Unis',['FWB1'])
    if i==974955:event('BURI','27 APR 1764','Veckersviller',['VKS16'])
    if i==975023:event('BURI','21 OCT 1744','Veckersviller',['VKS3'])
    if i==975025:event('BURI','6 FEB 1779','Veckersviller',['VKS6'])
    if i in parentes.baptismes_schirmann:
        day,town,ref=parentes.baptismes_schirmann[i]
        event('BAPM',day,town,[ref])
    if i in parentes.see_events:
        day,town,ref=parentes.see_events[i]
        event('BAPM',day,town,ref.split())
    if i in parentes.tyrol_baptisms:
        date,source_id=parentes.tyrol_baptisms[i]
        event('BAPM',date,parentes.UMH,[source_id])
    if i in (974494,974609):event('RESI','22 JUN 1907','Saint-Rémy-sur-Avre (Eure-et-Loir)',['AVC2'])
    if i==974704:event('BAPM','22 DEC 1799','Sainte-Marie, Constantinople',['MEL2'])
    if i==974706:
        event('EVEN','30 JUN 1867','',['MEL13','MEL14'])
        text_line(2,'TYPE','Commandeur de la Légion d’honneur')
    if i==968417:event('BURI','21 AUG 1867','Cimetière Sainte-Cécile, Sheldon, État de New York',['SHB3','SHB4'])
    if i==960067:
        event('ORDN','1926','',['BER25'])
        event('BURI','','Neunkirch, Friesenheim (Bas-Rhin)',['BER28'])
        text_line(2,'NOTE','Emplacement 2-073 du cimetière de Neunkirch.')
    if i==965861:event('BURI','11 DEC 1838',parentes.VO,['SF13'])
    if i==965863:event('BURI','19 MAR 1776',parentes.VO,['SRX6'])
    if i==965871:event('BAPM','25 JUN 1772','Malstatt (Sarre)',['SRX8'])
    if i==965872:event('BAPM','1 SEP 1802','Kölln (Sarre)',['SRX8'])
    if i==965877:event('CONF','1772',parentes.VO,['SRX8','VRG46'])
    for record in parentes.voelklingen.events.get(i,()):event(*record)
    for record in parentes.teterchen_events.get(i,()):event(*record)
    for record in parentes.kinzig.events.get(i,()):event(*record)
    if i==969001:event('BAPM','14 SEP 1847',birth[1],['BWF1'])
    if i==969002:event('BAPM',*birth,['BWF3'])
    if i==969006:event('BAPM','12 NOV 1837',birth[1],['BWJ1'])
    if i==969005:event('BURI','6 APR 1849','Berghaupten, Bade, Allemagne',['RWG38'])
    if i in (969105,969109,969111,969112,969113):
        event('BAPM',*birth,[refs[1]])
    if i in baptisms_nalbach:event('BAPM',baptisms_nalbach[i],'Nalbach (Sarre)',[f'NAB{i-969199}'])
    if i==969213:event('BAPM','24 MAR 1691','Sarrelouis (Saarlouis)',['PAU23'])
    if i==969212:event('BURI',None,'Lisdorf (Sarre)',['PAU22'])
    if i==974842:event('BAPM','4 NOV 1775','Badonvilliers (Meuse)',['HLG30','HLG35'])
    if i in (974958,974959):event('BAPM','31 MAR 1774' if i==974958 else '11 APR 1774','Badonvilliers (Meuse)',['HLG34'])
    if i==974913:
        event('BURI',location='Nécropole nationale de Douaumont, Fleury-devant-Douaumont (Meuse)',refs=['JVR13','JVR27'])
        text_line(2,'NOTE','Transfert depuis le bois Fumin après identification par la plaque.')
    if i==974935:
        event('EVEN','12 APR 1918','Tribunal civil de la Seine',['JVR15'])
        text_line(2,'TYPE','Adoption par la Nation')
    if i==965098:event('BAPM','11 OCT 1742','Köllerbach (Sarre)',['SF3692'])
    if i==965150:event('BAPM','24 FEB 1747',parentes.PU,['SFK161'])
    if i==960457:event('BAPM',birth[0],birth[1],['HAR7'])
    if i in parentes.baptisms_mariaposching:event('BAPM',parentes.baptisms_mariaposching[i],parentes.MPO,[refs[0]])
    if i==960447:event('BURI','18 APR 1686',parentes.MPO,['FK135'])
    if i==965293:event('BAPM','17 FEB 1684',parentes.WA,['SF3718'])
    if i in parentes.baptisms_thalexweiler:event('BAPM',parentes.baptisms_thalexweiler[i],'Thalexweiler (Sarre)',refs)
    if i in (902117,902119,902120):
        where,when,record={902117:('Verdun, Meuse, France','26 APR 1872','PMH33'),
                           902119:('Paris 9ᵉ, France','1 JUL 1872','PMH35'),
                           902120:('Verdun, Meuse, France','26 APR 1872','PMH34')}[i]
        raw('1 EVEN')
        text_line(2,'TYPE','Option pour la nationalité française')
        raw('2 DATE '+when)
        text_line(2,'PLAC',where)
        cite([record],2)
    if i==965077:
        event('EVEN','FROM 30 AUG 1944 TO 13 SEP 1944','Haute-Marne',['FFI52M','DEF2'])
        text_line(2,'TYPE','Services homologués, maquis Max et Vivay')
        text_line(2,'NOTE','Groupe d’Auberive, n° 1633 bis, 28 août au 30 septembre 1944. Le nom de l’adjudant semble écrit Courvoisier. L. Fontaine le rattache à Juvelize. Identification probable, sans cumul des périodes.')
        cite(['FFI52A','APC22'],2)
    if i==974280:
        event('EVEN','1957','Sarrelouis (Saarlouis)',['PLU52'])
        text_line(2,'TYPE','Entrée dans le grand magasin Ludwig Pieper')
        occupation('Vice-président de la chambre de commerce et d’industrie de la Sarre',['PLU52'],'FROM 1977 TO 1993')
        for title in ('Croix du Mérite de première classe de la République fédérale d’Allemagne','Médaille d’honneur de la CCI de Sarre'):
            event('EVEN',refs=['PLU52'])
            text_line(2,'TYPE',title)
    if i==902122:
        event('EVEN','12 JAN 1938','Sarrelouis (Saarlouis)',['PLU11'])
        text_line(2,'TYPE','Annonce familiale')
        text_line(2,'NOTE','Avis daté du 12 janvier, publié le 14. Johanna Pieper née Fuhrmann annonce la mort de son mari Ludwig.')
        event('EVEN','18 JAN 1938','Sarrelouis (Saarlouis)',['PLU13'])
        text_line(2,'TYPE','Remerciements')
        text_line(2,'NOTE','Remerciements de Johanna et de sa famille publiés le 19 janvier.')
    if i==960055:
        event('EVEN','4 SEP 1946','Creutzwald',['CRE46'])
        text_line(2,'TYPE','Déclaration de naissance')
        text_line(2,'NOTE','Naissance à 4 h 50. Déclaration à 11 h par la sage-femme qui a assisté à l’accouchement.')
        event('EVEN','22 SEP 1979','Porcelette',['CRE46'])
        text_line(2,'TYPE','Mariage mentionné en marge de la naissance')
    if i==960245:event('BAPM','11 OCT 1788','Mittersheim',['MIT8'])
    if i==960254:event('BAPM','17 MAY 1701','Kuttolsheim (Bas-Rhin)',['KUT8'])
    if i==960228:event('BAPM','27 JUN 1791','Niederstinzel',['NIE3'])
    if i==960112:event('BURI','15 MAR 1967','Siewiller (Bas-Rhin)',['EP960112'])
    if i==960144:event('BURI','13 DEC 1958','Siewiller (Bas-Rhin)',['EP960144'])
    if i==960158:event('BAPM','15 APR 1730','Mittersheim',['MIT4','MIT5'])
    if i==960159:event('BAPM','14 DEC 1731','Mittersheim',['MIT6'])
    if i==960088:event('BAPM','8 NOV 1779','Siewiller (Bas-Rhin)',['SIE21'])
    if f:
        raw(f'1 FAMC @F{f}@')
        if doubt:raw('2 STAT challenged')
    extra_unions(i)
    if note:text_line(1,'NOTE',note)
    cite(refs)
person(940026,'Thomas','ANDRES','M',private=False)
event('DEAT','27 NOV 1707','Hanviller',['BT5','BT7'])
occupation('Artisan du bois',['BT7','BT5'])
text_line(1,'NOTE','Originaire d’Eisenburg dans le diocèse d’Augsbourg, il meurt vers 33 ans et laisse trois enfants.')
raw('1 FAMS @F940025@')
raw('1 FAMC @F940026@')
association(940029,'Frère',['BT7'])
association(940030,'Frère',['BT7'])
cite(['BT7','BT5','BT6'])
for i,g,s,sex,desc in [
 (940027,'Martin','ANDRES','M','Bourgeois d’Eisenburg, déjà décédé au mariage de Thomas.'),
 (940028,'Barbe','BECK','F','Mère de Thomas selon son mariage à Bitche.'),
 (940029,'Georges','ANDRES','M','Frère de Thomas, à Ormersviller en 1702.'),
 (940030,'Joseph','ANDRES','M','Frère de Thomas, à Epping en 1702.')]:
    person(i,g,s,sex,private=False)
    if i==940027:event('DEAT','BEF 27 NOV 1702',refs=['BT7'])
    if i in (940027,940028):raw('1 FAMS @F940026@')
    else:association(940026,'Frère',['BT7'])
    text_line(1,'NOTE',desc)
    cite(['BT7'])
person(930020,'Jacques','ALBRECHT','M',private=False)
text_line(1,'NOTE','Jacobs donne le 7 juillet 1895 pour son baptême à Guerting. La table de Guerting mentionne en juillet un Jakob Albrecht au n° 11. Les deux jours visibles, 15 et 17, sont postérieurs à ce baptême. Vérifier les originaux.')
event('DEAT','9 MAY 1968','Saint-Avold',['KP16'])
raw('1 FAMS @F930005@')
raw('1 FAMC @F964236@')
raw('2 STAT challenged')
extra_unions(930020)
event('BIRT','JUL 1895','Guerting',['YKM31','GUE59'])
text_line(1,'NOTE','Son petit-fils donne le 17 juillet, qui est aussi l’un des deux jours inscrits à la table de Guerting. Il lui attribue des emplois de chauffeur de taxi et de gérant d’économat. En novembre 1937, la chronique de Merlebach signale la mort de la mère du restaurateur de Saint-Avold.')
occupation('Restaurateur',['YKM9'],'AUG 1937','Saint-Avold')
text_line(1,'NOTE','En 1935, J. Albrecht reçoit les demandes de pension des invalides de guerre à Saint-Avold. Les comptes rendus du café ne donnent pas son prénom en entier.')
cite(['KUX19','KUX20','KUX70','KUX81','KUX84','KUX85','KP16','GUE59','YKM9','YKM10','YKM31','YKM32','YKM39','YKM41','YKM42','YKM43','YKM17','YKM18'])
person(930021,'Madeleine','BECKER','F',private=False)
event('BIRT','28 JUN 1867','Zwalbach (Sarre)',['KP18'])
raw('1 FAMS @F930006@')
text_line(1,'NOTE','Madeleine chez Édouard Jacobs. Les recherches sur le mariage avec Pierre en 1906 et sur la naissance d’Anne en 1908 aboutissent aussi sous les prénoms de Madeleine Hélène.')
cite(['KP18','KUX48','KUX49','KUX15'])

person(920001,'Juliette','BREYER','F',private=False)
extra_unions(920001)
event('BIRT','9 NOV 1924','Merlebach',['BR2','JBV2','AN1','AN5','JBV5'])
event('DEAT','3 JUL 2008','Creutzwald',['CIV28J','BR7','EG8','BR36'])
raw('1 FAMC @F5@')
text_line(1,'NOTE','Le décès n° 90 nomme Guillaume Breyer et Marie Kupper, et la dit veuve de Marcel Eugène Lucas.')
cite(['CIV28J','BR19','JBV2','AN1','BR2'])

person(920002,'Irène','LEYDINGER','F',private=False)
event('BIRT','1 JUN 1926','Merlebach',['CIV28I','LY45','LY8'])
event('DEAT','16 FEB 2015','Forbach',['CIV28I','LY45','LY46','IRF3','IRF1','IRF2'])
raw('1 FAMC @F6@')
raw('1 FAMS @F920002@')
raw('1 FAMS @F920003@')
occupation('Vendeuse retraitée',['CIV28I'])
text_line(1,'NOTE','Fille d’Émile Pierre Leydinger et de Rose Walter, veuve de Gauthier Frédéric Jean Hewener. Restent à comparer la naissance Walter n° 74 et la reconnaissance n° 110, à Merlebach en 1926.')
cite(['CIV28I','LY38','LY39','LY40','LY45','LY46','FI1','FI2','MH3','MH7','WLC38','WLC39','WLC40','WLC41','WLC42','WLC43'])

person(920003,'Gauthier Frédéric Jean','HEWENER','M',private=False)
event('BIRT','24 APR 1922','Freyming',['HWM2','LY41','HWM4'])
raw('1 FAMC @F964263@')
text_line(1,'NOTE','Quatrième enfant cité dans le décret du 13 décembre 1927. Les trois prénoms et la date de naissance concordent avec le fichier des décès.')
cite(['HWM1','HWM2','HWM3','HWM4'])
event('DEAT','16 FEB 1984','Freyming-Merlebach',['LY41'])
raw('1 FAMS @F920002@')
cite(['LY39','LY40','LY41'])
person(920004,'Évelyne','HEWENER','F')
occupation('Cogérante de la SCI ATE',['LY76'])
text_line(1,'NOTE','La table de Freyming comporte une Évelyne Jacqueline Anne Hewener en janvier 1949. Le mois et l’année concordent avec la cogérante. Acte à contrôler.')
cite(['LY75'])
raw('1 FAMC @F920003@')
raw('1 FAMS @F920004@')
cite(['LY46','LY76'])
person(920005,'André','THISSE','M')
occupation('Cogérant de la SCI ATE',['LY76'])
raw('1 FAMS @F920004@')
cite(['LY46','LY76'])

person(920006,'Alphonse','HÜBSCH','M',private=False)
event('BIRT','14 APR 1886','Riedseltz (Bas-Rhin)',['CH25'])
event('DEAT','FEB 1957','Wissembourg (Bas-Rhin)',['CH25'])
raw('1 FAMC @F15@')
text_line(1,'NOTE','Alfons dans le registre. La mention en marge donne son mariage avec Catherine Heisser à Riedseltz le 6 janvier 1925.')
cite(['CH25','H8','CH5'])
person(920007,'Élisabeth','HÜBSCH','F',private=False)
event('BIRT','APR 1897','Riedseltz (Bas-Rhin)',['CH26'])
raw('1 FAMC @F15@')
text_line(1,'NOTE','Déclarée le 1er mai 1897, acte n° 14. À distinguer de sa sœur Élisabeth née en août 1898.')
cite(['CH26','CH1','H8'])

for i,given,sex,birth,source,death,town,number,note in crouvoisier:
    person(i,given,'CROUVOISIER',sex,private=False)
    event('BIRT',birth,'Juvelize',[source])
    event('DEAT',death,town,['CF4'])
    text_line(2,'NOTE',f'Acte de décès n° {number}.')
    raw('1 FAMC @F14@')
    text_line(1,'NOTE',note)
    cite([source,'CF4'])
    extra_unions(i)
    if i==900101:cite(['CJ8','CIN1974'])
    if i==900102:
        occupation('Gendarme à pied',['CPR15','CPR44','PTD2','PTD3'],'20 JAN 1925','Metz')
        raw('1 EVEN')
        raw('2 TYPE Médaille militaire')
        raw('2 DATE 10 DEC 1936')
        text_line(2,'NOTE','Date du décret. Le Journal officiel du 17 décembre donne les deux prénoms, dix-sept ans de services et une campagne.')
        cite(['JCR16','JCR4','APC24'],2)
        text_line(1,'NOTE','Le tableau de concours de 1936 pour la Médaille militaire le nomme en toutes lettres. En janvier 1937, la brigade de Metz fête un gendarme Crouvoisier, très probablement Alphonse Edmond.')
        cite(['JCR4','CPR15','CPR44','CIN1984','APC23','APC24','APC25','APC26'])

# The margin repeats the father's name. The text names the child Joseph.
assert aschild[63] == 63 and 63 in links[126,127]
person(900104,'Joseph','KLEIN','M',private=False)
event('BIRT','18 MAR 1820','Riedseltz (Bas-Rhin)',['CH16'])
raw('1 FAMC @F63@')
text_line(1,'NOTE','Le corps de l’acte n° 12 le nomme Joseph. La marge donne Georges, prénom de son père. Une seule naissance a été retenue.')
cite(['CH16','CH17'])

person(940036,'Nicolas','BARTHÉLEMY','M',private=False)
occupation('Journalier',['SC26'],'26 NOV 1839','Forbach')
raw('1 FAMS @F940036@')
text_line(1,'NOTE','Élisabeth Bodot est veuve de Nicolas en septembre 1866.')
cite(['SC26','SC27','SC28','SC29'])
# Les deux frères de Marguerite Schmitt rejoignent la famille 49.
assert aschild[49]==49
for i,g,s,sex,birth,death,job,source,note in vallee.people:
    refs=source.split()
    person(950000+i,g,s,sex,private=i in (20,22,23,24,26,28))
    life_refs=[r for r in refs if r not in ('VSO22','VSO23')]
    if birth:event('BIRT',*birth,life_refs)
    if death:event('DEAT',*death,life_refs)
    if job:occupation(job,refs)
    if i in (1,8):
        raw('1 FAMC @F49@')
    for f,dad,mum,children,wed,ref in vallee.families:
        if i in (dad,mum):raw(f'1 FAMS @F{950000+f}@')
        if i in children:raw(f'1 FAMC @F{950000+f}@')
    text_line(1,'NOTE',note)
    cite(refs)
# Marguerite (9) is already in the pedigree. Distinguish the dates from
# the family chart (C) from the dates confirmed by the Merlebach registers.
assert aschild[9]==9 and links[18,19]==[9]
muller = [
    (902001,'Nicolas','DOR','M','23 MAR 1869','MD1','','',
     'Né à 5 h. Reconnu et légitimé par Pierre Müller et Marie Dor à leur mariage le 18 octobre 1872. La famille le donne pour époux d’Élisabeth Jacquemot.'),
    (902002,'Suzanne','MULLER','F','19 OCT 1874','C','','','Date familiale. Le tableau lui donne un époux du nom de Gosse.'),
    (902003,'Georges','MULLER','M','11 JAN 1876','C','','','Date familiale.'),
    (902004,'Louis','MULLER','M','4 JUN 1877','C','','','Date familiale. Époux de Catherine Gradoux selon le tableau.'),
    (902005,'Anne','MULLER','F','24 MAR 1879','C','','','Date familiale. Épouse d’Eugène Blasius selon le tableau.'),
    (902006,'Mathias','MULLER','M','12 DEC 1880','C','','','Date familiale.'),
    (902007,'Étienne','MULLER','M','NOV 1882','C','20 NOV 1882','MD5',
     'Stephan dans l’acte de décès, âgé de seize jours. La famille indique le 3 pour la naissance des jumeaux et le 19 pour le décès de ce garçon.'),
    (902008,'Marie','MULLER','F','NOV 1882','C','9 NOV 1882','MD4',
     'L’acte de décès indique sept jours. La famille la dit jumelle d’Étienne et donne le 3 novembre pour leur naissance.'),
    (902009,'Anne Marie','MULLER','F','23 FEB 1884','C','25 NOV 1896','C','Dates familiales.'),
    (902010,'Pierre','MULLER','M','21 JUL 1886','C','','','Date familiale.'),
    (902011,'Victorine','MULLER','F','1 SEP 1888','C','15 SEP 1888','MD10','La déclaration du père donne quatorze jours à l’enfant.'),
    (902012,'Élisabeth','MULLER','F','10 NOV 1890','MD6','','','Née à 21 h, douze heures avant son frère Henri.'),
    (902013,'Henri','MULLER','M','11 NOV 1890','MD6','7 APR 1911','C','Heinrich dans le registre. Né à 9 h. Décès selon la famille.'),
]
for i,first,last,sex,birth,br,death,dr,note in muller:
    person(i,first,last,sex,private=False)
    event('BIRT',birth,'Merlebach' if br!='C' else '',[br])
    if death:event('DEAT',death,'Merlebach' if dr!='C' else '',[dr])
    if i==902001:
        raw('1 EVEN')
        raw('2 TYPE Reconnaissance et légitimation')
        raw('2 DATE 18 OCT 1872')
        raw('2 PLAC Merlebach')
        cite(['MD1','MD2'],2)
    raw('1 FAMC @F9@')
    text_line(1,'NOTE',note)
    cite(['C'])

for i,first,last,sex,birth,town,death,where,refs,note in pieper:
    codes=refs.split()
    person(i,first,last,sex,private=False)
    # Les portraits, la succession commerciale et les bulletins de décès ne datent pas la naissance.
    dates=[c for c in codes if not c.startswith(('ECO','PPV','PPMOUS'))]
    if i==901001:dates=['PSG5','PSG6']
    if i==901005:dates=['C','D','PJE20']
    if i==901007:dates=['BR9','PPI83','PJB5']
    event('BIRT',birth,town,dates)
    if i==901005:
        event('DEAT',death,where,['PPM17','PJE10'])
        text_line(2,'NOTE','Identification probable d’après le faire-part et le relevé de décès.')
    elif i==901001:
        event('DEAT',death,where,['PSG5'])
        text_line(2,'NOTE','Mention portée le 29 décembre 1966 en marge de la naissance.')
    elif i==901007:event('DEAT',death,where,['PPI83'])
    elif death:event('DEAT',death,where,dates+[c for c in codes if c.startswith('PPV')])
    if i==901008:
        raw('1 EVEN')
        raw('2 TYPE Communion solennelle')
        raw('2 DATE 9 JUN 1941')
        raw('2 PLAC Merlebach')
        cite(['ECO2'],2)
    if i==901007:extra_unions(i)
    if i==901009:occupation('Couverture, plomberie et zinguerie',['ENT3','ENT7','PP9'])
    if i==901011:occupation('Viticulture',['ENT4','PP13','PPMOUS'],'1991','Moussy (Marne)')
    if i==901001:cite(['PJE8','PJE9','PJE16','PJE17','PJE19'])
    if i==901004:cite(['RKX1','PJE5','PJE6','PJE15','PJE19'])
    if i==901005:cite(['PJE10'])
    if i==901006:cite(['WRF2','WRF3','WRF8','PJE1','PJE2','PJE19'])
    for f,dad,mum,*_ in parentes.unions:
        if i in (dad,mum):raw(f'1 FAMS @F{f}@')
    if i==901012:cite(['ENT5'])
    if i in origin:raw(f'1 FAMC @F{origin[i]}@')
    for f in unions[i]:raw(f'1 FAMS @F{f}@')
    text_line(1,'NOTE',note)
    cite(codes)

for i,first,last,sex,birth,refs in sorted(recent):
    person(i,first,last,sex,nick='Dédé' if i==910022 else '')
    if birth:event('BIRT',birth,refs=refs.split())
    if i in origin:raw(f'1 FAMC @F{origin[i]}@')
    for f in unions[i]:raw(f'1 FAMS @F{f}@')
    cite(refs.split())

# Les pages 12 à 14 du livret complètent les prénoms de la fratrie.
livret = {
    900011: ('Muriel Liliane Yvette','10 MAR 1995','LV3','Acte n° 284, à 11 h 23.','16 APR 1995','Freyming-Merlebach (église Saint-Maurice)','LV5','La signature recouvre en partie le numéro de baptême, probablement 16.'),
    900001: ('Marthe Emmanuelle','8 NOV 1996','LV3','Acte n° 1440, à 9 h.','23 FEB 1997','Freyming-Merlebach (église Saint-Maurice)','LV6','Acte de baptême n° 4.'),
    900021: ('Sandrine Bernadette Marie','18 JUN 1999','LV4','Acte n° 802. L’heure semble être 11 h 52.','11 JUL 1999','Betting-lès-Saint-Avold','LV6','Le cachet ne donne pas de numéro d’acte lisible.')
}
for i,sis,job,father,sname,kids in sisters:
    other_names,birth,birth_ref,birth_note,baptism,church,church_ref,church_note=livret[i]
    person(i,sis+' '+other_names,'PIEPER','F')
    event('BIRT',birth,'Saint-Avold',[birth_ref])
    text_line(2,'NOTE',birth_note)
    event('BAPM',baptism,church,[church_ref])
    text_line(2,'NOTE',church_note)
    text_line(1,'NOTE',birth_note+' '+church_note)
    if job:occupation(job,['FAM'])
    raw(f'1 FAMS @F{i}@')
    association(1,'Frère')
    raw('1 FAMC @F1@')
    cite(['LV1','FAM','B','C'])
    person(i+1,father,sname,'M')
    raw(f'1 FAMS @F{i}@')
    cite(['FAM'])
    for j,(name,date) in enumerate(kids,i+2):
        person(j,name)
        event('BIRT',date,refs=['FAM'])
        raw(f'1 FAMC @F{i}@')
        cite(['FAM'])

for family,h,w,refs in [
    (930001,930001,930002,['LY4']),
    (930002,930005,930004,['LY51','LY9','PI1']),
    (930007,930022,930023,['PI1','LY51']),
    (930008,930022,None,['PI1','LY51']),
    (930009,930009,930026,['PA1','PA2','LY6']),
    (930010,930027,930028,['PA1','PA2']),
    (930003,930007,930006,['LY6']),
    (930004,930007,None,['LY6']),
    (930005,930020,930013,['KAV485','KAV497','KP15','KP16','YKM9','YKM10']),
    (930006,930014,930021,['KP17','KP18'])
]:
    raw(f'0 @F{family}@ FAM')
    if family in (930001,930003,930004,930007,930008,930009):raw('1 RESN privacy')
    raw(f'1 HUSB @I{h}@')
    if w:raw(f'1 WIFE @I{w}@')
    if family==930010:
        raw('1 CHIL @I930026@')
        event('MARR',refs=refs)
    elif family==930002:
        raw('1 CHIL @I930022@')
        event('MARR',refs=refs)
    elif family==930008:
        raw('1 CHIL @I930024@')
        raw('1 CHIL @I930025@')
    elif family==930004:
        raw('1 CHIL @I930008@')
        raw('1 CHIL @I930009@')
    elif family==930005:
        raw('1 CHIL @I965699@')
        event('MARR','4 AUG 1937','Saint-Avold',refs)
    elif family==930006:
        raw('1 CHIL @I965721@')
        event('MARR','24 APR 1906','Merlebach',refs+['KUX14','KUX48'])
    else:event('MARR',refs=refs)
    cite(refs)

for f,dad,mum,children,wed,ref in vallee.families:
    raw(f'0 @F{950000+f}@ FAM')
    if f in (7,8,9):raw('1 RESN privacy')
    if dad:raw(f'1 HUSB @I{950000+dad}@')
    if mum:raw(f'1 WIFE @I{950000+mum}@')
    for i in children:raw(f'1 CHIL @I{950000+i}@')
    if wed is not None:event('MARR',*wed,ref.split())
    cite(ref.split())
beauraing_order={
    970039:[975048,975049,970007,975050],
    975016:[975047,975046],
    970015:[970122,970123,970124,970027,970032],
    970060:[970154,970155,970113,970156],
}
def extra_children(f):
    children=[i for i,parents,*_ in parentes.people if f==parents]
    if f in parentes.voelklingen.order:
        order=parentes.voelklingen.order[f]
        assert sorted(children)==sorted(order)
        children=list(order)
    if f in parentes.kinzig.order:
        order=parentes.kinzig.order[f]
        assert sorted(children)==sorted(order)
        children=list(order)
    if f in beauraing_order:
        assert sorted(children)==sorted(beauraing_order[f])
        children=beauraing_order[f]
    if f==960086:
        # La fiche de Léon existait avant celles des autres enfants Mank.
        children.remove(960025)
        children.insert(5,960025)
    if f==964263:
        # Gauthier a sa propre fiche plus haut. Conserver l’ordre du décret.
        children.insert(3,920003)
    for i in children:raw(f'1 CHIL @I{i}@')
for f,dad,mum,when,where,ref in parentes.unions:
    raw(f'0 @F{f}@ FAM')
    if dad:raw(f'1 HUSB @I{dad}@')
    if mum:raw(f'1 WIFE @I{mum}@')
    if f==974642:text_line(1,'NOTE','Le décret nomme les trois enfants de Jacques et son épouse Catherine. La maternité reste à vérifier individuellement.')
    if f==960474:text_line(1,'NOTE','Date et lieu à vérifier. Le 6 février à Daxlanden selon Badische Heimat, le 6 août à Flaxlanden selon la notice alsacienne.')
    if f==960472:text_line(1,'NOTE','Le père est identifié par son métier et son hameau. Les deux actes de 1667 ne nomment pas la mère. Rien ne permet de déduire une autre union.')
    if f==964308:event('MARR',location=parentes.SEE,refs=ref.split())
    if f in (974367,974587):
        event('MARR',refs=ref.split())
        text_line(2,'NOTE','Jour et lieu à vérifier. Le décès n° 89 de Sarralbe nomme les parents de Madeleine et la dit veuve de Pierre Louis Consolini.')
    if f in (974366,974368,974379,974380,974381):
        event('MARR',refs=ref.split())
        text_line(2,'NOTE','Union proposée à vérifier dans le registre. Jour et lieu non établis.')
    if f in (974396,974397):
        text_line(1,'NOTE','Couple recensé à Bar-le-Duc. Identification de la sœur Camus à confirmer par le mariage.')
    if f==974511:
        event('MARR',refs=['AVC1'])
        text_line(2,'NOTE','Époux selon le mariage de leur fils. Date et lieu à retrouver.')
    if f in (974460,974472):
        event('MARR',refs=ref.split())
        text_line(2,'NOTE','Épouse dans le recensement de 1936. Date et lieu du mariage à retrouver.' if f==974460 else 'Époux dans l’acte de mariage de leur fille en 1819. Date et lieu de leur mariage à retrouver.')
    if f==974577:
        event('MARR',refs=ref.split())
        text_line(2,'NOTE','Époux aux naissances de 1885 et 1886. Vérifier leur identité au mariage de Falck.')
    if f==974591:event('MARR',refs=['JVR4','JVR1','JGA3'])
    if f==974611:event('MARR',location='Condat (Cantal)',refs=['JVR36','JVR37','JVR38'])
    if f==974638:event('DIV','14 NOV 1932','Tribunal civil de la Seine',['JGM3','JGM4'])
    if f==974609:event('MARR',refs=ref.split())
    if f==974593:text_line(1,'NOTE','À dix heures quarante, sans contrat de mariage. Les témoins sont Alexandre Ribemont, machiniste, et Julien Jouve, limonadier.')
    if f==974575:
        event('MARR',refs=['PMTV32','PMTV31'])
        text_line(2,'NOTE','Époux selon les actes de 1889 et de 1910. Le relevé de 1888 en Seine-Saint-Denis reste à vérifier.')
        text_line(2,'SOUR','@SJGA7@')
    if f==974572:
        event('MARR',refs=['RHO1','RHO2'])
        text_line(2,'NOTE','Époux selon les décès de 1977 et 1982. L’attribution du mariage de 1919 à ce couple dépend encore de la vérification des prénoms.')
    if f==974540:
        event('MARR',refs=['AVS31'])
        text_line(2,'NOTE','Le mariage de leur fils les dit époux. Leur propre acte reste à retrouver.')
    if f==974398:
        event('MARR',refs=['AVM1','AVE13','AVF31'])
        text_line(2,'NOTE','Époux dans l’acte du fils. L’index suggère 1896, vérifier le jour et le lieu dans le registre.')
    if f in (974386,974387):
        event('MARR',refs=ref.split())
        if f==974386:
            text_line(2,'NOTE','Piste à vérifier dans le registre des mariages de Holving en 1855.')
            cite(['AVS41'],2)
        else:
            text_line(2,'NOTE','Piste à vérifier dans le registre de Puttelange en 1882. Les deux recherches désignent la même union.')
            cite(['AVS39','AVS40'],2)
    if f in (974378,974392,974393,974395):
        event('MARR',refs=ref.split())
        text_line(2,'NOTE','Date et lieu du mariage à retrouver.')
    if f==974605:
        event('MARR',refs=['SHB17','FNY1','FNY6'])
        text_line(2,'NOTE','Mariage à confirmer. Rapprochement très probable du foyer Fountain avec le couple Fontaine et Brauner.')
    if f==974606:text_line(1,'NOTE','Les sept enfants sont reliés à leur mère selon le recensement de 1880. Aucun père déduit de la seule présence de John dix ans plus tôt.')
    if f==975016:text_line(1,'NOTE','Couple probable. La transcription de 1926 et l’index du décès de René Ernest confortent la piste. Date et lieu du mariage inconnus.')
    if f==974394:text_line(1,'NOTE','Joseph H. Patenaude se déclare le père de Delphine et de Robert en 1940. La feuille ne précise pas la filiation maternelle.')
    if f==974389:text_line(1,'NOTE','Rapprochement probable avec le couple de 1832, vérifier les prénoms de la mère.')
    if f==974369:text_line(1,'NOTE','Enfants attribués au premier mariage de Jean Jules, mère à rechercher.')
    if f==974333:event('MARR',refs=['MLD14','MLD15'])
    if f==974320:
        event('MARR',refs=['SM1831'])
        text_line(2,'NOTE','Époux lors de la déclaration du 16 mai 1831. Date du mariage inconnue.')
    if f==969127:
        event('MARR',refs=ref.split())
        text_line(1,'NOTE','Première union d’Ebert Schmitt selon l’index de Bous. Date inconnue.')
    if f==964236:raw('1 CHIL @I930020@')
    if f==967503:
        text_line(1,'NOTE','Le relevé donne les deux époux. Vérifier si Pierre est le veuf de Madeleine Frison avant de réunir les deux foyers.')
    if f in (964152,964153,964154,964195,964196,964197,964198,964199,964230,964233,964234,964235):raw('1 RESN privacy')
    if f==964078:
        raw('1 EVEN')
        raw('2 TYPE Mariage religieux')
        raw('2 DATE 13 JUL 1802')
        text_line(2,'PLAC',place(parentes.VO))
        cite(['SFK83'],2)
    if f==964040:
        event('MARB','20 JAN 1925','Metz',['CPR15','CPR44'])
        event('MARB','20 JAN 1925','Nancy',['PTD2','PTD3'])
    if f==974621:text_line(2,'NOTE','Date et lieu d’après leur petit-fils. Millésime recoupé par le relevé de mariage. Acte à vérifier.')
    if f==964165:event('MARB','17 JAN 1898','Toul',['VPT7'])
    if f==964167:event('MARB','24 APR 1925','Nancy',['PTD8'])
    if f==964168:event('MARB','20 JUL 1926','Nancy',['PTD10'])
    if f in (966101,966102):
        raw('1 EVEN')
        raw('2 TYPE Mariage religieux')
        raw('2 DATE '+('24 FEB 1844' if f==966101 else '7 JAN 1819'))
        text_line(2,'PLAC',place('Hülzweiler (Sarre)' if f==966101 else 'Thalexweiler (Sarre)'))
        cite(['RSRT374'],2)
    extra_children(f)
    if when or f in (972003,972008,972011,960081,960082,960083,964025,964043,964048,964049,964050,964063,964074,964077,964079,964152,964154,964155,964156,964157,964158,964168,964196,964197,964198,964228,964230,964234,964235,969303,969420):
        event('MARR',when,where,['BRR3','CAV22','CAV23'] if f==964008 else ref.split())
        if f==964008:
            text_line(2,'NOTE','N° 18. Date et marié dans la table, épouse identifiée par le relevé de mariage.')
            text_line(1,'NOTE','Filiation d’Iris proposée par un arbre et à contrôler dans l’acte de naissance n° 177 de Freyming en 1934.')

    if f==975002:
        text_line(2,'NOTE','Acte n° 590, 11 h 40. Autorisation du conseil d’administration de la Garde républicaine le 8 mai.')
    if f==975004:
        text_line(2,'NOTE','Année du relevé. Date complète et attribution à Hagondange à vérifier sur acte.')
    if f==974612:
        text_line(2,'NOTE','Mariage en page de gauche, vue 176. Les publications donnent aussi les parents.')
        for day in (2,9):event('MARB',f'{day} MAR 1823','Badonvilliers (Meuse)',['HLG24'])
    if f in (974588,974607):text_line(2,'NOTE','Mariage à confirmer. Millésime du relevé, lieu à vérifier sur acte.')
    if f==974608:
        event('MARR',refs=['KMC15','KMC16'])
        text_line(2,'NOTE','Mariage à confirmer. Les recherches réciproques renvoient au même relevé. Vérifier la date de naissance de l’épouse.')
    if 974359<=f<=974365:text_line(2,'NOTE','Union proposée sur relevé. Vérifier les conjoints et les filiations dans le registre.')
    if 974330<=f<=974332:text_line(2,'NOTE','Mariage à confirmer dans le registre. Date d’après un arbre publié.')
    if f==974370:text_line(2,'NOTE','Mention marginale du 1er septembre 1921 sur la naissance de Maria Margaretha Pieper. Lire Mothern après correction du lieu.')
    if when and 974598<=f<=974601:
        text_line(2,'NOTE','Mariage proposé à partir de relevés et de généalogies. Vérifier le registre.')
    if f==974602:
        text_line(2,'NOTE','À dix heures. Le père de la mariée est présent et consent. Voir aussi la mention en marge.')
    if f==974597:
        text_line(1,'NOTE','Union proposée. Deux arbres indiquent le 5 février 1811 à Völklingen. À vérifier dans DezTab 63 puis sur l’acte.')
    if when and (971700<=f<=971761 or f in (964287,964288)):
        text_line(2,'NOTE','Mariage à confirmer sur le registre. Date donnée par les relevés de Sarre.')
    if when and (968101<=f<=968112 and f!=968107 or f in (968302,968305,968306,968311) or 969421<=f<=969423):
        text_line(2,'NOTE','Mariage à confirmer sur le registre. Date proposée par les arbres en ligne.')
    if when and (f==970011 or 970047<=f<=970065):
        text_line(2,'NOTE','Mariage à confirmer sur le registre. Date proposée d’après l’index de l’état civil belge.')
    if 970047<=f<=970065:
        text_line(1,'NOTE','Parenté proposée d’après les index belges. Contrôler les actes originaux.')
    if f==964304:text_line(2,'NOTE','Le 20 mai 1674, le registre donne Marie Friedrich et un Tyrolien dont le nom se lit Vitus Bürger. Le rapprochement de ce dernier avec Veit Bircker reste hypothétique.')
    if f==964305:text_line(2,'NOTE','Mariage à confirmer pour le Sebastian baptisé en 1670. La mère du marié est nommée Maria.')
    if f==974617:text_line(2,'NOTE','Dispense de consanguinité du 29 janvier 1748 au quatrième degré égal. L’acte de mariage ne donne pas le nom de l’ancêtre commun.')
    if f==964309:text_line(2,'NOTE','Date, lieu et parents des époux lus dans le registre. Maria Margaretha semble écrit pour la mariée, également appelée Anne Marguerite dans les relevés.')
    if f==964278:text_line(1,'NOTE','Le père de ces enfants pourrait être le veuf de 1631. Sa première épouse n’est pas nommée au remariage.')
    if 964279<=f<=964297 and when:text_line(2,'NOTE','Mariage à confirmer sur le registre. Date donnée par les livres de familles de Rudolf Klein.')
    if f in (964276,964277):text_line(2,'NOTE','Mariage d’après les relevés familiaux. La date reste à vérifier dans le registre.')
    if f==969339:text_line(2,'NOTE','La table porte le 19 janvier sur les deux lignes, avec deux numéros différents.')
    if f==969340:
        event('MARR',refs=['LMW11','LMW12'])
        event('MARC','23 JUL 1903','',['LMW11','LMW12'])
        text_line(2,'NOTE','Communauté universelle, Gengenbach, registre I, p. 163. La date de la cérémonie reste inconnue.')
    if f==969349:event('MARR',refs=['WSGQ8'])
    if f==969362:text_line(2,'NOTE','Mariage à confirmer sur le registre. La date provient de l’étude de la chapelle de Hinterohlsbach.')
    if f in (969341,969342,969344,969356):text_line(2,'NOTE','Mariage à confirmer sur le registre de Gengenbach. Année et noms issus des relevés de mariage.')
    if f==969319:text_line(2,'NOTE','Mariage à confirmer sur le registre. L’année vient du relevé au nom de la mariée. Les critères de recherche ne donnent pas accès au texte intégral.')
    if f in (969307,969308,969354):text_line(2,'NOTE','Mariage à confirmer sur le registre. Le millésime est celui des relevés des deux conjoints.')
    if f==969327:text_line(2,'NOTE','Mariage à confirmer pour le Carl Brüderle remarié en 1832. L’acte de 1831 nomme ses parents, celui de 1832 indique seulement son veuvage.')
    if f==969324:text_line(2,'NOTE','Les mentions du jour divergent entre le 21 et le 24 septembre dans le même acte.')
    if 969120<=f<=969126:text_line(2,'NOTE','Mariage à confirmer sur le registre. Date proposée dans la base 51420 de GEDBAS.')
    if f==969217:text_line(2,'NOTE','Mariage à confirmer sur le registre. Vérifier le veuvage en 1693.')
    if f==968107:text_line(2,'NOTE','Table décennale de Riche, n° 1, entrées Michel et Grunwald.')
    if f==968308:
        text_line(2,'NOTE','13 ventôse an II. Anne Hentz est veuve de Pierre Marie Goussier.')
        event('DIV','24 MAR 1795','Paris',['GOU51','GOU50','GOU45','GOU39'])
        text_line(2,'NOTE','4 germinal an III. La pièce de divorce est citée dans le mariage de Metz.')
    if f==974576:
        event('DIV','29 MAR 1933','Tribunal civil de la Seine',['PMTV42'])
        text_line(2,'NOTE','Transcrit le 2 septembre 1933, selon la mention marginale du mariage.')
    if f==968309:text_line(2,'NOTE','8 pluviôse an V.')
    if f in (964239,964240) or 964244<=f<=964252:text_line(2,'NOTE','Mariage à confirmer sur le registre.')
    if f==964274:text_line(2,'NOTE','Suftgen, n° 6 de 1920, d’après l’acte de décès de Glatz. Le jour pourrait être le 19. À vérifier sur le mariage.')
    if f==964275:text_line(2,'NOTE','Lieu et année d’après l’index du mariage. Identités et filiations à vérifier dans le registre.')
    if f==964275:text_line(1,'NOTE','Le faire-part nomme Marcel et sa sœur Paulette. Le prénom de leur mère reste à vérifier.')
    if f==960086:text_line(1,'NOTE','Léon est le seul des sept dont la table de naissance nomme les parents. Les six autres filiations restent à vérifier.')
    if f==964267:text_line(1,'NOTE','Marie Joséphine Schwartz figure comme ex-conjointe au décès de Jean Pierre Mank.')
    if f==964268:text_line(1,'NOTE','Prénoms du couple proposés à partir du relevé de 1910. Nom de Barbe à établir.')
    if 964269<=f<=964271:text_line(2,'NOTE','D’après une reconstitution familiale. Contrôler le registre original.')
    if 964258<=f<=964262:event('MARR',refs=['MLE16'])
    if f==964263:
        event('MARR',refs=['HWM2','HWM4'])
        text_line(1,'NOTE','Les cinq enfants mineurs sont cités dans l’ordre du décret du 13 décembre 1927.')
    if f==964254:text_line(2,'NOTE','Le n° 183 de 1912 nomme Anne Steffen et Jakob Leidinger. L’identité du marié de 1911 avec le père d’Anna et sa naissance à Stiring-Wendel restent à vérifier.')
    if f==964255:text_line(1,'NOTE','Le journal cite le père seul, sans préciser si la mère est Anne.')
    if f==964256:
        text_line(2,'NOTE','État civil du 1er au 15 décembre 1938, paru le 20 décembre.')
        event('MARB','SEP 1938',parentes.MOY_GRANDE,['MLE9'])
        text_line(2,'NOTE','État civil du 16 au 30 septembre 1938.')
    if f==964257:text_line(1,'NOTE','Le faire-part nomme les enfants de Marcelle. Leur père n’y figure pas.')
    if f==964248:
        text_line(1,'NOTE','Le décret de naturalisation nomme Pierre Émile comme fils de Georges. Le rattachement à Victorine reste à vérifier.')
        cite(['JTR2','JTR4'])
    if f==964236:text_line(2,'NOTE','Mariage à confirmer sur le registre de Varsberg.')
    if f in (964143,964146):text_line(2,'NOTE','Mariage à confirmer pour la date et le lieu. Le décès identifie les époux ou les parents.')
    if f==964312:text_line(2,'NOTE','Guéblange-lès-Dieuze, acte n° 4.')
    if f in (964231,964232):
        text_line(2,'NOTE','Mariage à confirmer sur le registre. L’année est proposée par deux arbres.')
    if f==960087:cite(['PLG4'])
    if f==960088:cite(['PLG4','PLG5'])
    if f==966119:
        text_line(2,'NOTE','Acte n° 1147 du 15ᵉ arrondissement, à 11 h 20.')
        event('DIV',refs=['MZMPARIS'])
        text_line(2,'NOTE','Mention marginale du mariage. La date reste à déchiffrer.')
    if f==972010:
        text_line(2,'NOTE','Acte n° 522 à 11 h 05. Témoins, Léon Genin, boulanger, et Jean Chaduc, facteur. Les époux déclarent ne pas avoir fait de contrat de mariage.')
    if f==972007:
        text_line(2,'NOTE','Acte n° 343 à 11 h 55. La signature de la mariée se lit Marie Genin. Témoins, Georges Égasse et Michel Pougetoux.')
        event('MARC','19 MAR 1937','Houdan (Yvelines)',['GEN37M'])
        text_line(2,'NOTE','Contrat reçu par Mᵉ Pierre Denize, mentionné dans l’acte de mariage.')
    if f in (964145,964149,964150):
        text_line(2,'NOTE',{964145:'Acte n° 1515 à 11 h 15. Les époux et les deux témoins résident au 20, rue Bénard. Le cuisinier porte la médaille militaire et la croix de guerre. Marius Genin est voyageur. Le frère probable de Léon, serrurier à Ceyzérieu en 1906, porte le même nom. Témoin à identifier.',964149:'Acte n° 435 à 10 h.',964150:'Acte n° 436 à 10 h 05.'}[f])
    if f==964150:
        event('DIV','JUN 1936','Tribunal civil de la Seine',['APC2'])
        text_line(2,'NOTE','Mention marginale du mariage. Transcription le 4 février 1937.')
    cite(ref.split())
raw('0 @F940036@ FAM')
raw('1 HUSB @I940036@')
raw('1 WIFE @I197@')
event('MARR','26 NOV 1839','Forbach',['SC26','SC27'])
cite(['SC26','SC27'])
raw('0 @F940025@ FAM')
raw('1 HUSB @I940026@')
raw('1 WIFE @I940025@')
event('MARR','27 NOV 1702','Bitche',['BT7'])
cite(['BT7','BT5'])
raw('0 @F940026@ FAM')
raw('1 HUSB @I940027@')
raw('1 WIFE @I940028@')
raw('1 CHIL @I940026@')
cite(['BT7'])
raw('0 @F920002@ FAM')
raw('1 HUSB @I920003@')
raw('1 WIFE @I920002@')
event('MARR','18 APR 1947','Freyming',['LY39','LY40'])
cite(['LY39','LY40'])
raw('0 @F920003@ FAM')
raw('1 WIFE @I920002@')
raw('1 CHIL @I920004@')
cite(['LY46'])
raw('0 @F920004@ FAM')
raw('1 HUSB @I920005@')
raw('1 WIFE @I920004@')
event('MARR',refs=['LY46'])
cite(['LY46'])

for (dad,mum),kids in links.items():
    key=kids[0]
    raw(f'0 @F{key}@ FAM')
    if key in (1,2,3,7):raw('1 RESN privacy')
    if dad:raw(f'1 HUSB @I{dad}@')
    if mum:raw(f'1 WIFE @I{mum}@')
    if key==2:
        for i in siblings_gerard:raw(f'1 CHIL @I{i}@')
    if key==1:
        for i,*_ in sisters:raw(f'1 CHIL @I{i}@')
    if key==49:
        raw('1 CHIL @I950001@')
        raw('1 CHIL @I950008@')
    extra_children(key)
    if key==2946:
        text_line(1,'NOTE','Couple déjà marié en septembre 1642. Les deux filiations vers les Bircker d’Alsace restent proposées.')
        cite(['TYS2','TYS4','TYS16','TYS8'])
    if key==63:raw('1 CHIL @I900104@')
    if key==3:raw('1 CHIL @I930001@')
    if key==5:raw('1 CHIL @I920001@')
    if key==6:
        raw('1 CHIL @I930004@')
        raw('1 CHIL @I920002@')
        raw('1 CHIL @I930003@')
    siblings=[i for i,f,*_ in collateral+other_children if f==key]
    if key==15:siblings.extend([920006,920007])
    if key==9:siblings.append(902001)
    # Les deux Rimelin déjà dans l’ascendance reprennent leur place entre les baptêmes.
    if key in (716,1432):
        before=940041 if key==716 else 940047
        pos=siblings.index(before)
        siblings[pos:pos]=kids
    else:
        siblings.extend(kids)
    for ch in siblings:raw(f'1 CHIL @I{ch}@')
    if key==9:
        for i,*_ in muller[1:]:raw(f'1 CHIL @I{i}@')

    if key==4:
        for i in siblings_willy:raw(f'1 CHIL @I{i}@')
    if key==14:
        for i,*_ in crouvoisier:raw(f'1 CHIL @I{i}@')
    used=False
    for ch in kids:
        wed=ppl[ch].get('wedding','')
        if not wed:continue
        assert not used
        used=True
        when,_,where=wed.partition(' à ')
        event('MARR',datefr(when),where,marriage_refs.get(ch,ppl[ch]['sources']))
        if key==1:
            text_line(2,'NOTE','Mariage civil n° 73/1979 à 16 h 15. Les époux déclarent ne pas avoir fait de contrat de mariage.')
            raw('1 EVEN')
            raw('2 TYPE Mariage religieux')
            raw('2 DATE 21 JUL 1979')
            raw('2 PLAC Église Notre-Dame, cité La Chapelle')
            text_line(2,'NOTE','Le livret mentionne ND cité La Chapelle. La commune du lieu de culte reste à préciser.')
            cite(['LV5'],2)
        if ch==41:
            text_line(2,'TYPE','Mariage civil')
            event('EVEN','30 JAN 1816','Limbach (Sarre)',['YIL1','YIL2','YIL3'])
            text_line(2,'TYPE','Mariage religieux')
        if ppl[ch].get('wedding_comment'):text_line(2,'NOTE',ppl[ch]['wedding_comment'])
    if key==25:
        cite(['LY23','LY24'])
        raw('1 EVEN')
        raw('2 TYPE Mariage religieux indiqué par Bernd Gauer')
        raw('2 DATE 23 JAN 1882')
        raw('2 PLAC Schwarzenholz, Sarre, Allemagne')
        cite(['SM1405'],2)
        text_line(2,'NOTE','À confirmer au registre paroissial Kb 7 de Saint-Barthélemy.')
    if key==50:
        text_line(1,'NOTE','La filiation du marié nomme sa mère célibataire Elisabeth Mohr. Aucun père n’est indiqué.')
        cite(['SM18821','SM1405'])
    if key==51:cite(['SM18821','SM1405'])
    if key==3084:
        event('ENGA','20 FEB 1642',parentes.MPO,['FK125'])
    if key==32:
        text_line(1,'NOTE','Parents proposés de Joachim Pieper. Aucun acte familial de Lenzen ou de Rheinsberg vérifié.')
    if key==3 and not used:event('MARR',refs=['L9'])
    if key==6:
        text_line(1,'NOTE','Les décès de Lucien, Irène, Anne Rose et Émile René nomment leurs parents. Pour Pierre Jean et Hildegarde Émilie, la filiation reste à vérifier.')
        cite(['CIV28I','CIV28A','CIV28E','FI1','MH3','LY46','LY49','MH14','MH10','LMP3','LMP5'])
    if key==3:
        text_line(1,'NOTE','Le livret confirme les parents de Chantal. Nicolas nomme aussi Patrick, Emmanuel, Christiane et Murielle dans la fratrie. L’avis de Patrick cite son frère et ses sœurs.')
        cite(['FOS2','FOS1','FAM2','LY4','LY61','LV1'])
    if key==10:
        text_line(1,'NOTE','Le registre de Saint-Jean de Hamborn nomme les parents de Guillaume au baptême du 9 septembre 1897. Sa date de naissance concorde avec le dossier français de naturalisation.')
        cite(['DU4','AN1','BR4','BR5','FI21','FI22','FI23','BR29','NL1','MGS0'])
    if key==12:
        text_line(1,'NOTE','Seul le mariage du couple en 1904 est établi. Parents probables d’Émile selon les tables et les rôles dans les mariages de 1928.')
        cite(['LY1','LY73','FI18','FI19','FI20'])
    if key==13:
        text_line(1,'NOTE','Georges Walter et Anne Wussler, parents probables de Rose. Les recherches sur trois mariages convergent. La filiation reste à lire dans le mariage de 1928. La date de leur propre union est inconnue.')
        cite(['LY1','LY2','FI16','FI17','LY70','WUS1','WUS2','WUS7','WUS8'])
    if key==46:text_line(1,'NOTE','Le mariage de Nicolas et Marguerite à Eschwiller confirme le nom des parents du tailleur de pierre.')
    if key==5:
        text_line(1,'NOTE','Les actes de décès d’Yvette à Forbach et de Juliette à Creutzwald nomment Guillaume Breyer et Marie Kupper comme parents.')
        cite(['CIV28Y','CIV28J'])
    if key==7:text_line(1,'NOTE','Les actes de Dieuze nomment les parents de Marie-Thérèse Élisabeth, François Laurent et Roland Alfred. Pour Liliane, la filiation avec Joseph Crouvoisier et Élise Hubsch reste à confirmer.')
    if key==5029:text_line(1,'NOTE','Parents de Marie Merchen Manck incertains.')
    if any(ppl[k].get('fragile') for k in [dad,mum,*kids] if k):
        text_line(1,'NOTE','Filiation incertaine dans la branche de Mayeten Breinings. Vérifier la chronologie et les actes.')
    refs={1:['LV1','LV2','LV3','LV4','LV5','LV6','A','J1','B','C'],2:['LV1','B','BR3'],3:['LV1','L1','L9'],4:['C','D','PP1'],5:['BR4','BR5','MH8','MH9','BR26','MH1','MH13','YFF1','YFF2','YFF3'],6:['L9','FAMR1','LY1','LY2','LY3'],
          7:['DIE31','DIE33','DIE41','CRE46','L3','L4','L5','CJ1','CH1'],9:['MD2','MD1','MD3','MD4','MD5','MD6','MD10','C'],14:['CJ1','CJ2','CJ3','CJ4','CJ5','CJ6'],
          16:['PLJ3','PLJ4','PLG1','PLG2','PLG3'],32:['PLJ2','P7','PLJ3','P12','P13','P14'],
          63:['CH27','CH29','CH28','CH12','CH13','CH16']}.get(key)
    if refs is None:refs=[s for k in [dad,mum] if k for s in ppl[k]['sources'] if s not in ('L6','L2','L7','T1','T2')]
    cite(refs)

for family,dad,mum,children,wed,refs in pieper_families+recent_families:
    raw(f'0 @F{family}@ FAM')
    if family>=901021:raw('1 RESN privacy')
    if dad:raw(f'1 HUSB @I{dad}@')
    if mum:raw(f'1 WIFE @I{mum}@')
    for child in children:raw(f'1 CHIL @I{child}@')
    if wed is not None:event('MARR',wed,'Merlebach' if wed else '',refs.split())
    if family==910006:event('DIV',refs=['W04'])
    cite(refs.split())

for i,sis,job,father,sname,kids in sisters:
    raw(f'0 @F{i}@ FAM')
    raw('1 RESN privacy')
    raw(f'1 HUSB @I{i+1}@')
    raw(f'1 WIFE @I{i}@')
    for j in range(len(kids)):raw(f'1 CHIL @I{i+2+j}@')
    text_line(1,'NOTE','Coparents cités par Nicolas. Aucun renseignement sur un mariage.')
    cite(['FAM'])

def public_url(source):
    url=source.get('url') or ''
    return url if re.match(r'https?://(?!mail\.)',url,re.I) else ''

for code,s in src.items():
    raw(f'0 @S{code}@ SOUR')
    text_line(1,'TITL',s['title'])
    url=public_url(s)
    if url:
        text_line(1,'NOTE',url)
    elif s.get('url'):
        text_line(1,'NOTE','Pièce de correspondance familiale privée. Consulter la messagerie de Nicolas.')
    if code=='E':text_line(1,'NOTE','Compilation familiale. Les numéros d’origine diffèrent des numéros Sosa de Nicolas.')
raw('0 TRLR')

# Validate the actual serialized records, including reciprocal links and privacy.
records={}
last=0
for ln in lines:
    assert len(ln.encode('utf8'))<=248 and ln.rstrip()==ln,ln
    level=int(ln.split()[0])
    assert level<=last+1,ln
    last=level
    if ln.startswith('0 @'):
        ptr=ln.split()[1]
        assert ptr not in records
        records[ptr]=[]
    elif level and records:records[ptr].append(ln)
    if ln.startswith('2 DATE '):
        date=ln[7:]
        fields=re.split(' AND | TO ',re.sub('^(ABT|BEF|AFT|BET|FROM) ','',date))
        for value in fields:
            fmt={1:'%Y',2:'%b %Y',3:'%d %b %Y'}[len(value.split())]
            datetime.strptime(value,fmt)
for ptr,props in records.items():
    for prop in props:
        ref=re.fullmatch(r'\d+ (\w+) (@\w+@)',prop)
        if not ref:continue
        tag,dst=ref.groups()
        assert dst in records,dst
        if tag in ('HUSB','WIFE','CHIL'):
            assert ('1 '+('FAMC' if tag=='CHIL' else 'FAMS')+' '+ptr) in records[dst],(ptr,dst)
        if tag=='FAMC':assert '1 CHIL '+ptr in records[dst]
        if tag=='FAMS':assert any('1 '+t+' '+ptr in records[dst] for t in ('HUSB','WIFE'))
assert '2 SOUR @SLV1@' in records['@F1@'] and '2 SOUR @SLV5@' in records['@F1@']
assert {'1 DIV','2 DATE JUN 1936','2 SOUR @SAPC2@'} <= set(records['@F964150@'])
assert all('2 STAT challenged' not in records[f'@I{i}@'] for i in [965469,965472,965482,965485])
assert '2 STAT challenged' in records['@I965467@']
assert '2 DATE 18 OCT 1992' in records['@I1@']
for i,*_ in sisters:
    assert '2 SURN PIEPER' in records[f'@I{i}@']
    assert '2 DATE '+livret[i][1] in records[f'@I{i}@'] and '2 DATE '+livret[i][4] in records[f'@I{i}@']
    assert '1 FAMC @F1@' in records[f'@I{i}@']
    assert not any(t.startswith('1 MARR') for t in records[f'@F{i}@'])
    assert '1 RESN privacy' in records[f'@F{i}@']
    assert f'1 ASSO @I{i}@' in records['@I1@'] and '1 ASSO @I1@' in records[f'@I{i}@']
for i,_,_,_,source,*_ in crouvoisier:
    child=records[f'@I{i}@']
    assert child.count('1 FAMC @F14@')==1 and records['@F14@'].count(f'1 CHIL @I{i}@')==1
    assert f'2 SOUR @S{source}@' in child and '2 SOUR @SCF4@' in child
    assert child.count('1 BIRT')==child.count('1 DEAT')==1
for child,source in [(960050,'DIE31'),(960051,'DIE33'),(960054,'DIE41'),(960055,'CRE46')]:
    record=records[f'@I{child}@']
    assert '1 FAMC @F7@' in record and '2 STAT challenged' not in record
    assert f'1 CHIL @I{child}@' in records['@F7@']
    assert f'2 SOUR @S{source}@' in record and f'1 SOUR @S{source}@' in records['@F7@']
assert '1 OCCU Garde républicain, peloton 91' in records['@I14@']
assert '2 SOUR @SDIE41@' in records['@F7@']
assert '2 STAT challenged' in records['@I7@'] and '2 STAT challenged' not in records['@I5@']
assert {n for n,p in ppl.items() if p.get('breyer')}==set(ancestry(5,set()))-{5}
assert '2 STAT challenged' not in records['@I46@']
assert '2 DATE 25 OCT 1839' in records['@I46@']
assert '2 DATE 14 NOV 1871' in records['@F23@'] and '2 SOUR @SESC1@' in records['@F23@']
assert '2 DATE 27 DEC 1832' in records['@I369@']
assert '2 STAT challenged' not in records['@I185@'] and '2 DATE 21 MAY 1783' in records['@I185@']
assert '2 STAT challenged' not in records['@I370@']
assert '2 SOUR @SEYW5@' in records['@F185@'] and '2 SOUR @SEYW1@' in records['@F92@']
assert '2 PLAC Sarreguemines' in records['@F960050@'] and '2 DATE 8 APR 1931' in records['@F960037@']
# L’acte de Maria donne les deux événements en marge. L’homonyme de Boulay reste séparé.
assert '2 DATE 24 DEC 1966' in records['@I901001@'] and '2 PLAC Freyming' in records['@I901001@']
assert '1 DEAT' not in records['@I974488@']
assert '2 SOUR @SPSG1@' in records['@F4@'] and '2 SOUR @SPSG2@' in records['@F4@']
assert records['@F974370@'].count('1 MARR')==1 and '2 DATE 21 AUG 1921' in records['@F974370@']
assert '2 PLAC Mothern, Bas-Rhin, France' in records['@F974370@'] and '2 SOUR @SPSG5@' in records['@F974370@']
assert '2 DATE 29 JUL 1893' in records['@F974388@'] and '1 WIFE @I974511@' in records['@F974388@']
assert '1 WIFE @I974549@' in records['@F974387@'] and '1 WIFE @I974511@' in records['@F974375@']
assert '1 NATU' not in records['@I974494@'] and '1 RESI' in records['@I974494@']
assert '2 DATE 7 DEC 1868' in records['@I974509@'] and '2 DATE 2 FEB 1865' in records['@I974508@']
assert '2 DATE 1931' in records['@I974577@'] and '2 DATE 1950' in records['@I974577@']
assert '2 DATE 1950' in records['@I974578@']
assert '2 DATE 1 JUN 2012' in records['@I974565@'] and records['@I974565@'].count('2 TYPE Bénévolat au Seashore Trolley Museum')==2
for k in (974517,974581):
    assert '1 EDUC' in records[f'@I{k}@'] and '1 FAMC @F974401@' in records[f'@I{k}@']
assert '2 DATE 26 MAR 1975' in records['@I974517@'] and '1 WIFE @I974517@' in records['@F974395@']
assert {'1 OCCU Secrétaire dans les assurances','2 SOUR @SMTU4@','2 DATE 11 APR 1940'}<=set(records['@I974577@'])
assert {'1 OCCU Employée au comptoir d’un kiosque de plage','2 SOUR @SMTU3@','2 DATE 10 APR 1940'}<=set(records['@I974564@'])
assert {'2 DATE ABT 1885','2 SOUR @SRVP19@'}<=set(records['@I970102@'])
assert '2 DATE 25 MAR 1881' not in records['@I970102@']
assert '1 MARR' not in records['@F975016@']
assert all('2 STAT challenged' in records[f'@I{i}@'] for i in range(975046,975051))
assert '1 MARR' not in records['@F974394@']
assert '1 MARR Y' in records['@F974398@'] and '1 CHIL @I974574@' in records['@F974398@']
assert '2 DATE 5 APR 1884' in records['@I974608@'] and '1 CHIL @I974608@' in records['@F974390@']
assert '2 DATE 11 AUG 1903' in records['@F974530@'] and records['@F974530@'].count('1 MARR')==1
assert {'2 DATE 26 NOV 1873','2 SOUR @SGAT1@'}<=set(records['@F974570@'])
assert records['@F974570@'].count('1 MARR')==1
assert {'1 OCCU Garde-barrière','2 DATE 2 MAR 1887','2 SOUR @STEIL4@'}<=set(records['@I974773@'])
assert {'2 DATE 12 DEC 1886','2 DATE 20 APR 1887'}<=set(records['@I974808@'])
assert '2 DATE 31 JAN 1883' in records['@I974731@']
assert '2 DATE 4 MAR 1878' in records['@I974730@']
assert {'2 DATE 21 NOV 1735','2 SOUR @SCHAL2@','1 BAPM'}<=set(records['@I968201@'])
assert '2 DATE BEF 14 FEB 1735' in records['@I968217@']
assert '2 DATE 5 NOV 1849' in records['@F974410@']
assert '2 DATE 21 SEP 1825' in records['@I974599@']
assert '2 DATE 16 MAR 1850' in records['@I974841@'] and '1 DEAT' not in records['@I974841@']
assert {'2 DATE DEC 1813','2 DATE 1 OCT 1758','2 SOUR @SKGE3@'}<=set(records['@I971558@'])
assert '2 DATE 17 DEC 1813' not in records['@I971558@']
assert {'2 DATE 16 MAR 1814','1 FAMC @F971721@'}<=set(records['@I974848@'])
assert {'2 DATE 14 OCT 1916','2 DATE 19 NOV 1994','2 SOUR @SBREI1994@'}<=set(records['@I974871@'])
assert '1 FAMC @F974598@' in records['@I974860@'] and '1 FAMC @F968506@' in records['@I968414@']
assert {'2 DATE 23 FEB 1877','1 OCCU Tisseuse','2 SOUR @SJVR1@'}<=set(records['@I974838@'])
assert '2 DATE 28 FEB 1877' not in records['@I974838@']
assert records['@F974592@'].count('1 MARR')==1 and '2 DATE 7 AUG 1915' in records['@F974592@']
assert {'2 DATE 6 MAR 1782','1 BAPM','1 FAMC @F974609@'}<=set(records['@I974786@'])
assert {'1 CHIL @I974839@','1 CHIL @I974904@'}<=set(records['@F974591@'])
assert {'2 DATE 13 JAN 1742','1 BURI','2 DATE 15 JAN 1742','2 SOUR @SBIR93@'}<=set(records['@I1500@'])
assert {'1 OCCU Coquetier','1 OCCU Garde forestier','1 OCCU Manouvrier'}<=set(records['@I974786@'])
assert '2 DATE 23 JUL 1844' in records['@F974596@']
assert {'2 DATE 29 MAR 1826','2 SOUR @SHLG20@','1 HUSB @I974786@','1 WIFE @I974787@'}<=set(records['@F974573@'])
assert records['@I974787@'].count('2 DATE 20 FEB 1790')==2
assert all('2 STAT challenged' not in records[f'@I{i}@'] for i in [974787,974843])
assert '2 DATE 11 MAY 1827' in records['@I974847@'] and '2 DATE 12 MAY 1827' not in records['@I974847@']
assert {'2 DATE 27 AUG 1825','2 SOUR @SHLG14@','1 NAME Marie Anne /PESEY/'}<=set(records['@I974842@'])
assert {'2 DATE 3 DEC 1892','2 DATE 25 JUL 1894','2 SOUR @SPMTV41@'}<=set(records['@I974794@'])
assert {'1 OCCU Mouleur','1 OCCU Concierge','2 SOUR @SJGM6@'}<=set(records['@I974796@'])
assert {'1 WIFE @I974982@','2 DATE 7 JAN 1909','2 SOUR @SJVR39@'}<=set(records['@F974637@'])
assert {'1 DIV','2 DATE 14 NOV 1932','1 WIFE @I974984@'}<=set(records['@F974638@'])
assert {'2 DATE 6 JUN 1899','2 DATE 8 DEC 1969','1 FAMC @F974591@'}<=set(records['@I974984@'])
assert {'2 DATE 21 JAN 1772','2 SOUR @SHLG37@'}<=set(records['@F974624@'])
assert {'2 DATE 31 JAN 1801','2 SOUR @SHLG41@'}<=set(records['@I974902@'])
assert '1 DEAT' not in records['@I10@']
assert '2 DATE 17 NOV 1911' in records['@I960286@']
assert {'1 HUSB @I960286@','1 WIFE @I940003@','2 DATE 2 SEP 1935','1 CHIL @I974996@'}<=set(records['@F974642@'])
for who in (940003,960286):
    assert {'1 NATU','2 DATE 10 SEP 1947','2 SOUR @SBJO3@'}<=set(records[f'@I{who}@'])
assert {'1 NATU','2 DATE 11 OCT 1947','2 SOUR @SBJO8@'}<=set(records['@I940005@'])
assert '2 DATE 13 SEP 1947' in records['@I974796@']
assert {'1 HUSB @I974796@','1 WIFE @I974839@','2 DATE 14 AUG 1920'}<=set(records['@F974593@'])
assert {'1 OCCU Ourdisseuse','1 OCCU Passementière','2 DATE 20 MAY 1920'}<=set(records['@I974838@'])
assert {'1 OCCU Brunisseuse','2 DATE 1 NOV 1980','1 FAMC @F974591@'}<=set(records['@I974839@'])
assert {'2 DATE 12 AUG 1916','1 DIV','2 DATE 29 MAR 1933','2 SOUR @SPMTV42@'}<=set(records['@F974576@'])
assert {'2 DATE 4 MAR 1885','2 SOUR @SBFL13@','1 FAMC @F974577@'}<=set(records['@I974800@'])
assert {'2 DATE 22 JUN 1886','2 SOUR @SBFL14@','1 FAMC @F974577@'}<=set(records['@I974801@'])
assert {'1 ASSO @I974801@','1 ASSO @I974266@','2 DATE 22 JUN 1886','2 DATE 1 JUL 1955','2 DATE 28 MAY 1918','2 DATE 4 DEC 1918','1 BURI'}<=set(records['@I974822@'])
assert not any(v.startswith('1 FAMC') for v in records['@I974822@'])
assert {'1 ASSO @I968423@','2 DATE 13 AUG 1864','2 DATE 3 JUN 1864','2 DATE 2 JAN 1864','1 BURI'}<=set(records['@I974828@'])
assert '1 DEAT' not in records['@I968423@'] and not any(v.startswith('1 FAMC') for v in records['@I974828@'])
assert {'2 DATE 1 FEB 1903','2 SOUR @SRAX1@'} <= set(records['@I960361@'])
assert {'2 DATE 20 DEC 2011','2 SOUR @SRKX1@'} <= set(records['@I974484@'])
assert {'1 HUSB @I974827@','1 WIFE @I974484@','1 MARR Y'} <= set(records['@F974587@'])
assert '1 ASSO @I974801@' in records['@I974266@'] and '1 FAMC @F974577@' not in records['@I974266@']
for i in [974591,974554]:
    assert {'2 DATE 12 JUN 1951','2 SOUR @SMFX1@','2 SOUR @SMYU7@'}<=set(records[f'@I{i}@'])
    assert '1 NATU' not in records[f'@I{i}@']
assert '2 DATE 11 JUN 1889' in records['@I974791@']
assert '2 DATE 13 OCT 1974' in records['@I974751@']
assert '2 DATE 23 SEP 2016' in records['@I974752@']
assert '1 MARR Y' in records['@F974572@'] and '1 CHIL @I974782@' in records['@F974572@']
assert '1 DEAT' not in records['@I965477@'] and '2 DATE 1 MAR 1977' in records['@I974780@']
assert '2 DATE 26 JUL 1895' in records['@I974781@'] and '2 DATE 19 APR 1922' in records['@I974782@']
assert '1 CHIL @I974770@' in records['@F974510@'] and '1 CHIL @I974771@' in records['@F974510@']
assert '2 DATE 15 JUN 1891' in records['@I974609@'] and '1 CHIL @I974609@' in records['@F974391@']
assert '2 DATE 1 AUG 1902' in records['@I974509@'] and '1 OCCU Brocheuse' in records['@I974509@']
assert '1 OCCU Chef cuisinier' not in records['@I974574@']
assert '2 DATE 11 MAY 1897' in records['@I974574@'] and '2 DATE 18 OCT 1948' in records['@I974574@']
for number,husband,wife,day in [(974404,974591,974554,'21 MAY 1918'),(974405,974592,974557,'30 SEP 1925'),
                               (974406,974574,974593,'6 MAY 1924'),(974407,974594,974593,'9 JUN 1950')]:
    union=records[f'@F{number}@']
    assert f'1 HUSB @I{husband}@' in union and f'1 WIFE @I{wife}@' in union and f'2 DATE {day}' in union
for number in (974591,974554):
    assert '2 DATE 12 SEP 1937' in records[f'@I{number}@']
    assert '1 NATU' not in records[f'@I{number}@']
assert '1 OCCU Ingénieur' in records['@I974591@']
assert '2 DATE 15 MAY 1913' in records['@I974511@'] and '1 DEAT' not in records['@I974551@']
# Âges indiqués dans la chronique, recalculés depuis les événements exportés.
for sister,days,source in [(974556,23,'MLE18'),(974557,12,'ROS57')]:
    record=records[f'@I{sister}@']
    birth,death=[datetime.strptime(record[record.index('1 '+event)+1],'2 DATE %d %b %Y')
                 for event in ('BIRT','DEAT')]
    assert (death-birth.replace(year=birth.year+96)).days==days
    assert f'2 SOUR @S{source}@' in record[record.index('1 DEAT')+1:]
assert '2 DATE 6 MAY 1924' not in records['@I974574@']
assert '1 OCCU Brodeuse' in records['@I974573@']
assert '2 STAT challenged' not in records['@I974564@'] and '2 STAT challenged' not in records['@I974568@']
assert '1 MARR' not in records['@F13@']
for n in (205,411,412,415,823,824,1648,678,685,694,1389,1390,2710):
    assert '2 STAT challenged' in records[f'@I{n}@']
for n in (204,205):
    assert {'2 DATE 3 JAN 1797','2 DATE 23 MAY 1802','2 DATE 25 JUL 1800','2 DATE 26 JUL 1801'}.isdisjoint(records[f'@I{n}@'])
assert '2 DATE 16 MAY 1825' in records['@F102@'] and '1 CHIL @I966001@' in records['@F102@']
assert {'1 WIFE @I966048@','1 CHIL @I966049@'} <= set(records['@F966118@'])
assert not any(row.startswith(('1 HUSB','1 MARR')) for row in records['@F966118@'])
assert '2 STAT challenged' in records['@I966048@'] and '2 STAT challenged' not in records['@I966049@']
assert {'2 DATE 16 JUN 1934','2 SOUR @SMZMPARIS@','1 DIV Y'} <= set(records['@F966119@'])
assert '2 DATE 29 APR 1991' in records['@I966050@']
assert {'2 DATE 13 AUG 1859','2 SOUR @SSM18821@'} <= set(records['@I51@'])
assert '1 CHIL @I966027@' in records['@F966111@'] and '1 CHIL @I966024@' in records['@F51@']
assert sum(line.startswith('1 CHIL ') for line in records['@F966115@'])==13
assert '2 DATE 12 JAN 1844' in records['@F966101@']
assert {'1 ORDN','2 DATE 1926','2 SOUR @SBER25@'} <= set(records['@I960067@'])
assert {'1 BURI','2 DATE 21 AUG 1867','2 DATE 19 AUG 1867','2 SOUR @SSHB3@'} <= set(records['@I968417@'])
assert all('1 BAPM' not in records[f'@I{i}@'] for i in range(968423,968426))
assert all('1 DEAT' not in records[f'@I{i}@'] for i in (968423,968424,965080))
assert '2 DATE JUL 1883' in records['@I968418@']
assert '2 DATE JAN 1927' in records['@I965484@']
assert not any(line.startswith('1 HUSB ') for line in records['@F974560@'])
assert '1 CHIL @I974760@' not in records['@F974409@']
assert '2 DATE 17 SEP 1892' in records['@I974597@']
assert {'1 WIFE @I974597@','1 CHIL @I974760@'}<=set(records['@F974560@'])
assert {'2 DATE 20 JUL 1892','2 DATE 17 SEP 1892','2 DATE 24 JUL 1955','2 SOUR @SPMTV12@'}<=set(records['@I974760@'])
assert {'2 DATE 5 NOV 1861','2 SOUR @SPMTV16@'}<=set(records['@I974603@'])
assert {'2 SOUR @SGOB1785@','2 SOUR @SGOB1786@'}<=set(records['@I968201@'])
assert all('2 SOUR @SPCH3@' in records[f'@I{i}@'] for i in (965472,965484))
assert '1 BURI' in records['@I2779@'] and '1 DEAT' not in records['@I2779@']
assert '2 SURN WUSSLER' in records['@I27@']
assert '2 STAT challenged' in records['@I13@']
for child in prh_doubt:
    assert '2 STAT challenged' in records[f'@I{child}@']
assert '2 DATE 10 DEC 1705' in records['@I620@']
assert '2 DATE 8 JAN 1704' in records['@F621@']
assert {'1 HUSB @I1338@','1 CHIL @I669@','1 CHIL @I671@'} <= set(records['@F669@'])
assert '2 DATE 28 APR 1709' in records['@I334@'] and '1 BAPM' in records['@I334@']
assert '2 DATE 25 APR 1786' in records['@F83@'] and '2 DATE 7 FEB 1775' in records['@F964013@']
assert {'1 HUSB @I2700@','1 WIFE @I2701@','1 CHIL @I1350@','1 CHIL @I2775@'} <= set(records['@F1350@'])
assert {'1 HUSB @I22192@','1 WIFE @I22193@','1 CHIL @I11060@','1 CHIL @I11096@'} <= set(records['@F11060@'])
assert '1 BURI' in records['@I1349@'] and '1 BAPM' in records['@I337@']
assert '1 CHIL @I960275@' in records['@F13@']
assert '2 STAT challenged' in records['@I960275@']
for child,flag in [(12,'leydinger'),(13,'walter')]:
    assert '2 STAT challenged' in records[f'@I{child}@']
    assert {n for n,p in ppl.items() if p.get(flag)}==set(ancestry(child,set()))-{child}
assert '2 STAT challenged' not in records['@I10@']
assert '2 STAT challenged' not in records['@I5@']
assert '1 BIRT' not in records['@I1892@']
assert '2 STAT challenged' in records['@I116@']
assert all('2 STAT challenged' not in records[f'@I{i}@'] for i in (1870,1871))
assert '2 SOUR @SLRAL1@' in records['@F935@']
assert {'2 DATE 18 JAN 1882','2 DATE 23 JAN 1882','2 SOUR @SSM18821@','2 SOUR @SSM18822@','2 SOUR @SSM1405@'} <= set(records['@F25@'])
assert {'1 WIFE @I101@','1 CHIL @I50@','1 SOUR @SSM18821@'} <= set(records['@F50@'])
assert not any(row.startswith(('1 HUSB','1 MARR')) for row in records['@F50@'])
assert all('2 STAT challenged' not in records[f'@I{i}@'] for i in (25,50,51))
assert all('2 STAT challenged' in records[f'@I{i}@'] for i in (12,13,393,394,395,785,1570,3140))
assert set(ancestry(5,set())) & set(ancestry(6,set())) == {22080,22081,44162}
assert {'2 DATE BET 27 JUN 1688 AND 9 OCT 1694','2 SOUR @SBZTHE@'} <= set(records['@I6580@'])
assert {'2 DATE BEF 1683','2 SOUR @SBZTHE@'} <= set(records['@F3290@'])
assert links[22080,22081] == [11040,26324] and links[2760,2761] == [1380,2773]
assert all('2 STAT challenged' in records[f'@I{i}@'] for i in (2773,11040,26324,22081,52652))
assert paths.count(22080)==3 and '1 FAMC' not in ' '.join(records['@I105304@'])
assert '1 BIRT' not in records['@I105304@'] and '2 DATE ABT 1557' in records['@I105304@']
assert '2 DATE 9 SEP 1897' in records['@I10@'] and '2 SOUR @SDU4@' in records['@I10@']
for child in (43,192,384,716):
    assert '2 STAT challenged' in records[f'@I{child}@']
for ch in (177,354,355,708,709,710,711,1421):assert '2 STAT challenged' not in records[f'@I{ch}@']
assert '2 STAT challenged' not in records['@I1542@']
assert '1 CHIL @I930022@' in records['@F930002@']
assert '1 WIFE @I930023@' not in records['@F930008@']
for child in (691,692,1391):
    assert f'1 CHIL @I{child}@' in records['@F691@']
    assert '1 FAMC @F691@' in records[f'@I{child}@']
assert set(links[5528,5529])=={2764,5378}
assert paths.count(5528)==paths.count(5529)==4
assert all('2 STAT challenged' in records[f'@I{i}@'] for i in (5378,5379,43032,1455,2910,2911))
assert paths.count(88512)==3 and paths.count(700)==2
assert '1 MARR' not in records['@F714@']
assert '2 SURN ROHR' not in records['@I1429@']
for ch in (93,25,51,102,103,206,178,356,361,725,90,180,181,360,362,363,98,99,49,2838,337,349,350,85,86,87,171,172,173,174,342,344,345,346,347,348,677,690,692,693,695,708,709,710,1355,1382,1383,2689,2766,5532,11065,22128,354,355,177,771,2,5,6,7,9,10,11,12,14,15,21,22,24,31,39,42,43,44,45,46,48,84,89,91,96,168,169,179,183,192,336,338,358,366,367,384,385,672,676,716,732,734,768,1344,1464):
    family=records[f'@F{aschild[ch]}@']
    assert family.count('1 MARR')==1
    assert '2 DATE '+datefr(ppl[ch]['wedding'].partition(' à ')[0]) in family
    assert all(f'2 SOUR @S{code}@' in family for code in marriage_refs[ch])
assert records['@F63@'].count('1 CHIL @I900104@')==1
assert sum(line.startswith('1 CHIL ') for line in records['@F9@'])==14
assert all(records['@F9@'].count(f'1 CHIL @I{i}@')==1 for i,*_ in muller)
assert records['@I910006@'].count('1 FAMS @F910003@')==1
assert all(sum(t.startswith('1 CHIL ') for t in records[f'@F{i}@'])==4 for i in [1,2])
for child,family,proof in [(5,5,'Y'),(920001,5,'J'),(920002,6,'I'),(930004,6,'A'),(960038,6,'E'),(965679,960002,'S'),(965685,964232,'D'),(972001,960011,'G'),(972002,13,'O'),(972004,960010,'H'),(960036,972005,'M')]:
    record=records[f'@I{child}@']
    assert f'1 FAMC @F{family}@' in record and '2 STAT challenged' not in record,child
    assert f'1 CHIL @I{child}@' in records[f'@F{family}@']
    assert any('CIV28'+proof in line for line in record),child
assert {'1 HUSB @I960040@','1 CHIL @I960042@','1 CHIL @I960132@','1 CHIL @I960133@'} <= set(records['@F964038@'])
assert not any(item.startswith(('1 WIFE','1 MARR')) for item in records['@F964038@'])
assert '@F920001@' not in records and '1 WIFE @I920001@' in records['@F972001@']
added_relatives=sum(f'@I{i}@' in records for i in range(920001,920008))
added_families=sum(f'@F{i}@' in records for i in range(920001,920005))
added_relatives+=sum(f'@I{i}@' in records for i in range(930001,930029))
added_families+=sum(f'@F{i}@' in records for i in range(930001,930011))
assert (added_relatives,added_families)==(35,13)
for child in (930020,965699,965711,965712):
    assert '2 STAT challenged' in records[f'@I{child}@']
assert '1 CHIL @I965699@' in records['@F930005@']
assert '1 HUSB @I965710@' not in records['@F964238@']
assert {'1 HUSB @I974221@','1 WIFE @I974222@','1 CHIL @I974220@','1 MARR Y'} <= set(records['@F974320@'])
assert '2 DATE 16 MAY 1831' in records['@I974220@'] and not any(l.startswith('1 BIRT') for l in records['@I101@'])
assert records['@I50@'].count('2 SOUR @SSM1858@')>=2
for sosa,candidate in [(26,969303),(27,969359),(101,974220)]:
    assert f'1 ASSO @I{candidate}@' in records[f'@I{sosa}@']
    assert not any(line.startswith('1 FAMC ') for line in records[f'@I{sosa}@'])
assert {'1 HUSB @I969006@','1 WIFE @I969300@','1 CHIL @I969303@','2 DATE 10 MAR 1859'} <= set(records['@F969300@'])
assert {'1 HUSB @I969350@','1 WIFE @I969351@','1 CHIL @I969359@','2 DATE 19 AUG 1867'} <= set(records['@F969316@'])
assert '1 BIRT\n2 DATE 4 MAR 1850' in '\n'.join(records['@I969378@'])
assert '1 BAPM\n2 DATE 5 MAR 1850' in '\n'.join(records['@I969378@'])
assert {'1 CHIL @I969527@','1 CHIL @I969350@'} <= set(records['@F969317@'])
assert sum(line.startswith('1 CHIL ') for line in records['@F969317@'])==14
assert {'1 WIFE @I969377@','1 CHIL @I969531@'} <= set(records['@F969368@'])
assert not any(line.startswith(('1 MARR','1 HUSB')) for line in records['@F969368@'])
assert {'1 HUSB @I969532@','1 WIFE @I969376@','1 CHIL @I969535@','2 DATE 9 JUL 1868'} <= set(records['@F969370@'])
assert '1 BIRT\n2 DATE 8 OCT 1837' in '\n'.join(records['@I969527@'])
assert '1 BAPM\n2 DATE 9 OCT 1837' in '\n'.join(records['@I969527@'])
assert '2 STAT challenged' in records['@I960279@']
assert {'1 HUSB @I969527@','1 WIFE @I969541@','2 DATE 2 AUG 1866'} <= set(records['@F969371@'])
assert {'1 HUSB @I969546@','1 WIFE @I969547@','2 DATE 29 MAY 1816'} <= set(records['@F969374@'])
for i in range(969549,969558):assert '2 STAT challenged' in records[f'@I{i}@']
assert {'1 HUSB @I969567@','1 WIFE @I969568@','1 CHIL @I969323@'} <= set(records['@F969379@'])
assert '2 STAT challenged' in records['@I969323@']
assert '1 CHIL @I969340@' in records['@F969383@']
assert '2 STAT challenged' in records['@I969654@']
assert '1 CHIL @I969648@' in records['@F969405@'] and not any(l.startswith('1 HUSB') for l in records['@F969405@'])
assert '2 DATE 14 JUN 1849' in records['@F969375@']
assert '2 DATE 4 SEP 1822' in records['@I969329@']
# Les deux Bircker d’Alsace gardent une ascendance proposée. Le baptême concerne l’enfant de See.
assert not any(row.startswith('1 MARR') for row in records['@F2946@'])
for n in (2946,3000,6000,6001,965902):assert '1 BIRT' not in records[f'@I{n}@']
for n in (2946,3000,965905,965937,965938):assert '2 STAT challenged' in records[f'@I{n}@']
for n in range(965900,965905):assert '2 STAT challenged' not in records[f'@I{n}@']
assert {'1 BAPM','2 DATE 10 SEP 1645','2 SOUR @STYS5@','1 FAMC @F2946@'}<=set(records['@I965902@'])
assert {'1 WIFE @I965906@','2 DATE 7 JAN 1664','2 SOUR @STYS16@'}<=set(records['@F964299@'])
assert '2 SOUR @STYS9@' in records['@I6000@'] and '2 SOUR @STYS8@' in records['@I6001@']
assert '1 CHIL @I965815@' in records['@F39@']
assert '2 STAT challenged' in records['@I965815@']
assert '1 CHIL @I965832@' in records['@F964277@'] and '1 CHIL @I969436@' not in records['@F964277@']
assert '1 HUSB @I969436@' in records['@F969336@']
assert '1 CHIL @I969440@' in records['@F969337@']
for child,f in [(969364,969356),(969365,969342),(969488,969357),(969489,969356),(969512,969363),(969513,969342),(969320,969342),(969321,969341),(969322,969341),(969450,969343),(969451,969344),(969452,969345),(969453,969344),(969456,969346),(969457,969347)]:
    assert {'2 STAT challenged',f'1 FAMC @F{f}@'} <= set(records[f'@I{child}@'])
    assert f'1 CHIL @I{child}@' in records[f'@F{f}@']
assert {'1 DEAT','2 DATE 9 OCT 1814','1 BURI','2 DATE 11 OCT 1814','2 SOUR @SSKG100@'} <= set(records['@I969451@'])
assert all('1 BIRT' not in records[f'@I{i}@'] for i in [969451,969453])
for f,year in [(969307,1795),(969308,1805),(969341,1760),(969342,1759),(969344,1734),(969319,1802),(969354,1788),(969356,1760)]:
    assert f'2 DATE {year}' in records[f'@F{f}@']
    assert any(line.startswith('2 NOTE Mariage à confirmer') for line in records[f'@F{f}@'])
assert {'1 HUSB @I5408@','1 WIFE @I965841@','1 CHIL @I965842@'} <= set(records['@F964278@'])
assert {'2 DATE 12 FEB 1668','2 SOUR @SMNG68@','2 SOUR @SMNG71@','2 SOUR @SSFB283@'} <= set(records['@F1352@'])
assert '2 STAT challenged' in records['@I2704@']
assert '1 CHIL @I965842@' not in records['@F2704@']
assert '2 STAT challenged' in records['@I965842@']
assert {'1 CHIL @I965846@','1 CHIL @I965847@','1 CHIL @I965848@','1 CHIL @I2704@','1 CHIL @I965849@'} <= set(records['@F2704@'])
assert '2 DATE 22 FEB 1643' in records['@I965849@'] and '1 BIRT' not in records['@I965849@']
assert {'1 BAPM','2 DATE 16 DEC 1725','2 DATE DEC 1725','2 DATE 1776'} <= set(records['@I694@'])
assert '2 DATE APR 1718' in records['@F694@']
assert all('2 DATE 5 APR 1774' in records[key] for key in ('@F173@','@F964282@'))
assert {'1 HUSB @I969320@','1 WIFE @I969476@','2 DATE 2 DEC 1844'} <= set(records['@F969348@'])
assert {'2 DATE 29 SEP 1773','2 DATE 8 JAN 1850'} <= set(records['@I969320@'])
assert {'2 DATE 18 SEP 1784','2 DATE 21 FEB 1851','2 DATE 24 FEB 1851'} <= set(records['@I969322@'])
assert {'1 FAMC @F969341@','2 DATE 5 JAN 1824','2 SOUR @SWSGQ5@'} <= set(records['@I969464@'])
assert '2 STAT challenged' not in records['@I969464@']
assert '1 CHIL @I969468@' not in records['@F969341@']
assert {'1 CHIL @I969478@','1 CHIL @I969479@','1 CHIL @I969480@','1 CHIL @I969481@','1 CHIL @I975112@','1 CHIL @I975110@','1 CHIL @I975111@'} <= set(records['@F969312@'])
assert all('2 DATE 28 JAN 1847' in records[f'@F{n}@'] for n in (969350,969351))
assert {'1 HUSB @I969367@','1 WIFE @I969366@','1 CHIL @I969516@','2 DATE 13 AUG 1827'} <= set(records['@F969321@'])
assert {'1 HUSB @I969367@','1 WIFE @I969517@','2 DATE 27 MAY 1865'} <= set(records['@F969364@'])
assert {'2 DATE 20 JAN 1804','2 SOUR @SWHK21@'} <= set(records['@I969367@'])
assert '2 STAT challenged' not in records['@I969496@']
assert '1 BIRT' not in records['@I969364@']
for child in [969510,969511]:
    assert {'1 FAMC @F969353@','2 DATE 8 SEP 1838','2 DATE 9 SEP 1838','2 SOUR @SWHK54@'} <= set(records[f'@I{child}@'])
assert {'1 CHIL @I969523@','1 HUSB @I969477@','1 WIFE @I969465@'} <= set(records['@F969349@'])
assert all('2 DATE 25 NOV 1822' in records[f'@F{n}@'] for n in (969352,969366,969367))
assert {'2 DATE 18 MAY 1830','2 DATE 21 APR 1832','2 SOUR @SWHK92@'} <= set(records['@I969516@'])
assert '1 MARC' in records['@F969340@'] and '1 MARR Y' in records['@F969340@']
for miner in [969430,969433]:
    assert {'2 DATE 26 MAR 1925','2 SOUR @SPXR3@'} <= set(records[f'@I{miner}@'])
assert {'1 WIFE @I969000@','1 CHIL @I969001@','1 CHIL @I969002@'} <= set(records['@F969003@'])
assert not any(item.startswith(('1 HUSB','1 MARR')) for item in records['@F969003@'])
assert not any(item.startswith('1 FAMC') for item in records['@I26@'])
assert {'1 BAPM','2 DATE 14 SEP 1847','2 SOUR @SBWF1@'} <= set(records['@I969001@'])
assert {'1 BAPM','2 DATE 30 JAN 1851','2 SOUR @SBWF3@'} <= set(records['@I969002@'])
for child in range(965707,965710):
    assert not any(line.startswith('1 FAMC') for line in records[f'@I{child}@'])
    assert '1 ASSO @I965699@' in records[f'@I{child}@']
assert {'1 HUSB @I972007@','1 WIFE @I965471@','2 DATE 1 APR 1937','1 MARC','2 DATE 19 MAR 1937','2 SOUR @SGEN37M@'} <= set(records['@F972007@'])
assert {'1 HUSB @I972010@','1 WIFE @I965487@','2 DATE 23 APR 1940','2 SOUR @SLEA40@'} <= set(records['@F972010@'])
assert '2 SOUR @SLIV16@' in records['@I972010@']
for child,family,proof in [(965487,964144,'LEA40'),(972010,972011,'LEA40'),(965471,964145,'GEN37M'),(972007,972008,'GEN37M'),(965683,960003,'CIV29J'),(965473,964144,'CIV29V'),(965466,964143,'CIV29P')]:
    record=records[f'@I{child}@']
    assert {'1 FAMC @F%d@'%family, '2 SOUR @S%s@'%proof} <= set(record)
    assert '2 STAT challenged' not in record and f'1 CHIL @I{child}@' in records[f'@F{family}@']
assert {'1 HUSB @I965466@','1 WIFE @I965949@','2 DATE 27 JUL 1928','2 SOUR @SCIV29G@'} <= set(records['@F964312@'])
assert '2 DATE FROM 30 AUG 1944 TO 13 SEP 1944' in records['@I965077@']
for child in (965680,965686,965687,965688,965690,965692):
    assert '2 STAT challenged' in records[f'@I{child}@']
assert '1 WIFE @I965681@' not in records['@F964233@']
for child in range(965695,965699):
    assert not any(line.startswith('1 FAMC') for line in records[f'@I{child}@'])
    assert '1 ASSO @I965680@' in records[f'@I{child}@']
for child in range(965605,965609):
    assert not any(line.startswith('1 FAMC') for line in records[f'@I{child}@'])
    assert '1 ASSO @I960287@' in records[f'@I{child}@']
assert '1 HUSB @I965600@' not in records['@F964195@']
assert not any(x.startswith('1 WIFE') for x in records['@F964199@'])
assert {'1 HUSB @I36@','1 WIFE @I902103@','2 DATE 7 JAN 1850','2 SOUR @SPMH4@'} <= set(records['@F902101@'])
assert '1 CHIL @I18@' in records['@F18@'] and '1 CHIL @I18@' not in records['@F902101@']
assert '2 STAT challenged' in records['@I902117@'] and '2 SOUR @SPMH33@' in records['@I902117@']
assert {'2 SOUR @SPMH1@','2 STAT challenged'} <= set(records['@I72@'])
assert {'2 DATE 29 APR 1815','2 SOUR @SSAVM2@','2 SOUR @SSAVM3@'} <= set(records['@F36@'])
added_relatives+=6+len(vallee.people)+len(parentes.people)
added_families+=3+len(vallee.families)+len(parentes.unions)
for i,f,doubt,*_ in parentes.people:
    assert ('2 STAT challenged' in records[f'@I{i}@'])==doubt
    if f:assert f'1 CHIL @I{i}@' in records[f'@F{f}@']
assert '2 DATE 1644' in records['@I974281@'] and '1 BIRT' not in records['@I974281@']
assert '2 DATE OCT 1725' in records['@I974402@']
assert '1 BIRT' not in records['@I974407@']
assert '2 DATE FROM 1 APR 1914 TO 31 MAR 1922' in records['@I974285@']
assert '2 DATE APR 1959' in records['@I965758@']
assert '2 DATE 25 APR 1959' not in records['@I965758@']
assert '2 DATE 21 FEB 1898' in records['@F974382@']
assert '2 DATE 29 JUN 1934' in records['@I14@'] and '2 DATE 10 DEC 1936' in records['@I900102@']
assert records['@I974520@'].count('1 CENS')==7
assert records['@I974537@'].count('1 CENS')==8
assert all('2 SOUR @SEBL1@' in records[f'@I{i}@'] for i in [974569,974541,974571,974572])
assert all('2 SOUR @SPOU97@' in records[f'@I{i}@'] for i in [965482,965483])
assert all('1 OCCU Dentellière selon le relevé' in records[f'@I{i}@'] for i in (974537,974540,974541))
assert {'2 DATE 1890','2 SOUR @SEBL5@','1 OCCU Clerc d’huissier chez Driesbach en 1906'}<=set(records['@I974572@'])
assert '1 NATU' in records['@I974520@'] and '1 NATU' not in records['@I974537@']
assert '1 BIRT' not in records['@I974542@'] and '1 BAPM' in records['@I974542@']
for key,count in [(225,12),(935,10),(59,5),(974333,9),(974379,9),(974380,5),(974381,1)]:
    rows=[s for s in records[f'@F{key}@'] if s.startswith('1 CHIL ')]
    assert len(rows)==len(set(rows))==count,(key,rows)
assert {'2 DATE 12 FEB 1754','2 SOUR @SJRF1@'} <= set(records['@F225@'])
assert '1 ASSO @I974260@' in records['@I960024@'] and '1 FAMS @F974333@' not in records['@I960024@']
assert {'1 NATU','2 DATE 21 FEB 1916','2 DATE 2 FEB 1884','2 SOUR @SNYB4@'}<=set(records['@I974264@'])
assert '2 DATE 27 MAY 1913' in records['@I974577@'] and '2 DATE 19 AUG 1909' in records['@I974562@']
assert '2 DATE 21 NOV 1938' in records['@I974262@']
hans=records['@I974280@']
assert '2 DATE MAR 2019' in hans and not any(l.startswith('1 FAMC ') for l in hans)
assert '1 ASSO @I902121@' in hans and '2 RELA Grand-père' in hans
assert len([l for l in hans if l.startswith('1 OCCU ')])==2
assert '1 CHIL @I974200@' in records['@F43@']
assert '1 CHIL @I974202@' in records['@F974300@']
assert '1 CHIL @I974204@' in records['@F974301@']
assert '1 CHIL @I974205@' in records['@F964249@']
assert {'1 FAMC @F14@','2 SOUR @SHAG76@','2 TYPE Médaille militaire','2 DATE 11 JUL 1947','2 SOUR @SJCR17@','2 SOUR @SJCR18@'} <= set(records['@I960040@'])
assert records['@I974571@'].count('2 SOUR @SBCM19@')>=2
assert {'1 OCCU Commis de greffe civil','2 DATE 1901','2 SOUR @SBCM11@','1 OCCU Comptable','2 DATE 1911','2 SOUR @SBCM13@'}<=set(records['@I974571@'])
assert {'1 FAMC @F15@','1 FAMS @F975002@','2 SOUR @SHPA1@','1 OCCU Garde républicain'} <= set(records['@I967046@'])
assert '2 STAT challenged' not in records['@I967046@']
assert {'2 DATE 29 NOV 1902','2 DATE 28 MAR 1965','2 SOUR @SHPA2@'} <= set(records['@I975004@'])
assert {'1 HUSB @I967046@','1 WIFE @I975004@','2 DATE 29 MAY 1923','2 SOUR @SHPA1@','2 SOUR @SHPA2@'} <= set(records['@F975002@'])
assert all('2 STAT challenged' in records[f'@I{i}@'] for i in [975008,975009])
assert {'1 FAMC @F15@','2 DATE 21 JAN 1973','2 SOUR @SHAG73@'} <= set(records['@I967042@'])
assert {'1 HUSB @I967053@','1 WIFE @I967042@','1 SOUR @SHAG73@'} <= set(records['@F967521@'])
assert '1 MARR' not in records['@F967521@']
# Les trois unions d’Anne Hentz et le divorce sont des événements distincts.
for fid,day in [(968301,'27 AUG 1783'),(968308,'3 MAR 1794'),(968309,'27 JAN 1797')]:
    assert {'1 WIFE @I968202@','2 DATE '+day} <= set(records[f'@F{fid}@'])
assert {'1 DIV','2 DATE 24 MAR 1795','2 SOUR @SGOU39@'} <= set(records['@F968308@'])
assert '1 CHIL @I968228@' in records['@F968309@']
assert '2 DATE 6 AUG 1760' in records['@I968202@']
assert {'2 DATE 23 JAN 1945','2 SOUR @SROS63@'} <= set(records['@I968002@'])
assert {'2 DATE 22 JAN 1944','2 DATE 13 FEB 1945','2 SOUR @SROS66@'} <= set(records['@I968006@'])
assert {'2 DATE 6 APR 1926','2 SOUR @SROS51@','2 SOUR @SROS52@'} <= set(records['@F968107@'])
for a,b,first,second,ref in parentes.relations:
    for source,dest,role in [(a,b,first),(b,a,second)]:
        row=records[f'@I{source}@']
        assert row[row.index(f'1 ASSO @I{dest}@')+1]=='2 RELA '+role
assert not any(item.startswith(('1 WIFE','1 MARR')) for item in records['@F960013@'])
assert {'1 OCCU Secrétaire','2 DATE 22 SEP 1961','2 TYPE Médaille Henry Price','2 DATE MAY 1972'}<=set(records['@I974882@'])
assert {'2 DATE 23 JUN 1870','2 DATE 17 JUN 1880','2 SOUR @SFNY6@'}<=set(records['@I968424@'])
assert '1 DEAT' not in records['@I974883@'] and '1 DEAT' not in records['@I974899@']
assert '1 MARR' not in records['@F974606@'] and not any(l.startswith('1 HUSB') for l in records['@F974606@'])
assert sum('2 TYPE École dans l’année du recensement' in records[f'@I{i}@'] for i in range(974884,974891))==4
assert {'2 DATE 5 MAY 1906','2 DATE 16 AUG 1993','2 SOUR @SROS57@'}<=set(records['@I974900@'])
assert {'2 DATE 29 JUN 1934','2 SOUR @SJCR19@'}<=set(records['@I14@'])
assert '2 DATE 5 APR 1897' not in records['@I974882@']
assert [x for x in records['@F969435@'] if x.startswith('1 CHIL ')]==[f'1 CHIL @I{i}@' for i in parentes.kinzig.order[969435]]
assert {'2 DATE 23 APR 1836','2 DATE 25 APR 1836','2 SOUR @SSUG5@'}<=set(records['@I969780@'])
assert {'2 DATE 1 MAY 1839','2 DATE 3 MAY 1839','2 SOUR @SSUG7@'}<=set(records['@I969781@'])
assert {'2 DATE 7 AUG 1838','2 DATE 8 AUG 1838','2 SOUR @SSVL9@','1 FAMC @F969435@'}<=set(records['@I969781@'])
assert '2 DATE MAY 1896' in records['@I974268@'] and '2 DATE SEP 1899' in records['@I974269@']
assert '1 OCCU Chauffeur' in records['@I975003@'] and '1 DEAT' not in records['@I975003@']
assert '1 OCCU Employée à la tenue des comptes' in records['@I974269@']
assert {'2 DATE 20 MAY 1842','2 DATE 29 MAY 1842','1 FAMC @F969435@'}<=set(records['@I969778@'])
assert {'2 DATE 29 MAR 1826','1 FAMC @F969435@','1 FAMS @F969334@'}<=set(records['@I969347@'])
assert {'2 DATE 10 JUL 1829','2 DATE 13 JUL 1829'}<=set(records['@I969346@'])
assert '2 DATE 21 FEB 1840' in records['@I969777@']
assert '1 OCCU Affûteur d’outils' in records['@I974516@']
assert {'2 DATE APR 1893','1 OCCU Repasseuse dans un atelier de cravates','1 SOUR @SJMS5@'}<=set(records['@I974267@'])
assert all('1 DEAT' not in records[f'@I{i}@'] for i in (974876,974879,974880,974881))
assert all('1 DEAT' not in records['@I%d@'%i] for i in (974267,974928,969777))
assert '2 DATE 15 JAN 1907' in records['@F974621@']
assert '2 DATE 3 JUN 1972' in records['@I974929@']
assert {'1 MARR','2 DATE 21 DEC 1799','2 SOUR @SHLG28@'}<=set(records['@F974595@'])
assert records['@F974595@'].count('1 MARR')==1
assert {'1 BAPM','1 FAMC @F974624@','2 DATE 4 NOV 1775'}<=set(records['@I974842@'])
assert {'2 DATE 18 APR 1801','2 SOUR @SHLG31@'}<=set(records['@I974909@'])
assert {'2 DATE 7 JUN 1916','1 BURI','2 SOUR @SJVR18@'}<=set(records['@I974913@'])
assert records['@I974913@'].count('1 DEAT')==1
assert {'2 DATE 12 APR 1918','2 TYPE Adoption par la Nation','1 FAMC @F974622@'}<=set(records['@I974935@'])
assert {'1 ASSO @I974940@','2 RELA Frère probable'}<=set(records['@I901007@'])
assert {'2 DATE 21 DEC 1959','1 HUSB @I974941@','1 WIFE @I974935@','2 SOUR @SJVR15@','2 SOUR @SJVR29@'}<=set(records['@F974625@'])
assert {'2 DATE 2 SEP 1922','2 DATE 18 FEB 1990'}<=set(records['@I974941@'])
assert '1 BIRT' not in records['@I1478@']
assert {'2 DATE FEB 1704','2 SOUR @SWYP23@'}<=set(records['@I2957@'])
assert {'1 MARR','2 DATE 4 NOV 1704','2 SOUR @SWYP24@'}<=set(records['@F974629@'])
assert {'1 BAPM','2 DATE 8 DEC 1695','2 SOUR @SWYP21@'}<=set(records['@I974948@'])
assert '1 BIRT' not in records['@I974948@']
assert {'2 DATE 11 APR 1711','2 DATE 12 APR 1711','2 SOUR @SWYP27@'}<=set(records['@I974957@'])
assert {'2 DATE 3 MAR 1921','2 DATE 15 AUG 1996','2 SOUR @SCIN1996@'}<=set(records['@I960293@'])
assert {'2 DATE 15 SEP 1844','1 BAPM','2 DATE 3 OCT 1844','2 SOUR @SSHB27@'}<=set(records['@I968426@'])
assert '1 BIRT' not in records['@I974960@']
assert {'1 BAPM','2 DATE 13 NOV 1712','2 SOUR @SWYP37@'}<=set(records['@I974960@'])
assert {'2 DATE 17 MAR 1716','2 DATE 19 MAR 1716','2 SOUR @SWYP38@'}<=set(records['@I974961@'])
assert '1 BAPM' not in records['@I974962@']
assert {'1 BURI','2 DATE 3 AUG 1725','2 DATE 5 JUN 1722','2 DATE 7 JUN 1722','2 SOUR @SWYP42@'}<=set(records['@I974963@'])
assert {'1 HUSB @I974964@','1 WIFE @I974961@','2 DATE 17 JAN 1741','2 SOUR @SWYP44@'}<=set(records['@F974632@'])
assert {'1 WIFE @I974967@','2 DATE 29 MAR 1933','2 SOUR @SCAV22@','2 SOUR @SCAV23@'}<=set(records['@F964008@'])
assert {'2 DATE 5 APR 1914','2 DATE 16 OCT 2004','2 SOUR @SBREI2004@'}<=set(records['@I974967@'])
assert '2 DATE 21 OCT 1998' in records['@I974932@']
assert '1 DEAT' not in records['@I974933@']
assert '2 DATE 30 JUN 1831' in records['@I969776@']
assert {'2 DATE 21 SEP 1874','1 HUSB @I974873@','1 WIFE @I960020@','2 SOUR @SANNL1@'}<=set(records['@F974602@'])
assert {'1 OCCU Servante','2 DATE 5 JAN 1854','2 SOUR @SANNL1@'}<=set(records['@I960020@'])
assert {'2 DATE 23 DEC 1873','2 DATE 21 SEP 1874'}<=set(records['@I96@'])
assert '2 DATE 23 DEC 1873' in records['@F970001@'] and '2 SOUR @SBEX13@' in records['@F970001@']
assert '2 DATE NOV 1847' in records['@I970001@'] and '1 WIFE @I960019@' in records['@F970001@']
assert '2 DATE 27 SEP 1851' in records['@I960019@'] and '1 OCCU Ouvrière d’usine' in records['@I960019@']
assert {'2 DATE 1947','2 SOUR @SBWX1@','2 SOUR @SBWX2@','1 HUSB @I970037@','1 WIFE @I970017@'} <= set(records['@F970011@'])
assert '1 RESN privacy' in records['@I970045@']
assert not any(r.startswith('1 FAMS') for r in records['@I970144@'])
assert {'2 DATE MAR 1950','2 DATE MAR 1951','2 DATE MAR 1952','2 DATE 10 MAR 1874'} <= set(records['@I969304@'])
for fid,expected in [(970001,4),(970002,10),(970003,3),(970017,5)]:
    assert sum(x.startswith('1 CHIL ') for x in records[f'@F{fid}@'])==expected
# Les liens locaux prouvés et les rapprochements d’index ne portent pas le même statut.
assert {'2 DATE 16 JAN 1806','2 SOUR @SCH27@'} <= set(records['@F63@'])
assert {'2 DATE 29 JAN 1843','2 SOUR @SCH28@'} <= set(records['@F967519@'])
assert {'2 DATE 11 MAY 1809','2 SOUR @SCH29@','1 FAMC @F63@'} <= set(records['@I967029@'])
assert {'2 DATE 22 JAN 1810','2 SOUR @SCH30@','1 FAMC @F967520@'} <= set(records['@I967030@'])
assert {'2 DATE 31 AUG 1818','2 SOUR @SESC9@'} <= set(records['@I94@'])
assert {'1 BAPM','2 DATE 4 AUG 1792','2 SOUR @SESC10@','2 SOUR @SESC11@'} <= set(records['@I189@'])
assert {'2 DATE 2 JUL 1788','1 BAPM','2 DATE 4 JUL 1788','2 SOUR @SEYW10@'} <= set(records['@I191@'])
assert {'2 DATE 28 JUL 1828','2 SOUR @SEYW11@'} <= set(records['@I190@'])
for i in [94,189,967029,967030,960317,960318,969590,969591,969592]:
    assert '2 STAT challenged' not in records[f'@I{i}@']
for i in [379,960319,970048,970109,970113,970122,970145]:
    assert '2 STAT challenged' in records[f'@I{i}@']
assert '1 NAME Marie Anne /MEYER/' in records['@I189@']
assert '1 NAME Lorenz /SPÄTH/' in records['@I969590@']
assert '1 BIRT' not in records['@I5409@']
for family,code in [(970042,'BEN8'),(970051,'BEN11'),(970052,'BEN13'),(970053,'BEN16'),(970054,'BEN18'),(970058,'BEN25')]:
    assert [l for l in records[f'@F{family}@'] if l.startswith('2 SOUR @SBEN')]==[f'2 SOUR @S{code}@']
assert {'1 WIFE @I5409@','1 HUSB @I965899@','2 DATE 14 JAN 1655','2 SOUR @SSFT212@'} <= set(records['@F964298@'])
assert '1 MARR' not in records['@F970041@'] and '1 MARR' not in records['@F970061@']
assert [l for l in records['@F969302@'] if l.startswith('1 CHIL')] == [
    f'1 CHIL @I{i}@' for i in [969590,969591,969592,969324,969300]]
assert '1 CHIL @I970027@' in records['@F970015@'] and '1 CHIL @I970032@' in records['@F970015@']
assert '1 WIFE @I970027@' in records['@F970006@'] and '1 WIFE @I970032@' in records['@F970008@']
assert {'1 CHIL @I389@','1 WIFE @I779@','2 DATE 28 NOV 1741','2 SOUR @SHAR1@','2 SOUR @SHAR2@'}<=set(records['@F389@'])
assert {'1 CHIL @I960457@','1 WIFE @I960397@','1 HUSB @I778@'}<=set(records['@F960091@'])
for child,day,source in [(389,'6 SEP 1750','HAR3'),(960457,'31 OCT 1757','HAR7')]:
    rows=records[f'@I{child}@']
    assert '1 BAPM' in rows and rows.count('2 DATE '+day)==2 and '2 SOUR @S'+source+'@' in rows
assert {'1 BURI','2 DATE 13 FEB 1756','2 SOUR @SHAR6@'}<=set(records['@I779@'])
assert {'2 DATE 1715','1 BAPM','2 DATE 7 MAR 1715','2 SOUR @STE37@'}<=set(records['@I778@'])
assert '1 BAPM' not in records['@I779@']
assert {'1 BURI','2 DATE 30 OCT 1759','2 SOUR @SHAR8@'}<=set(records['@I778@'])
assert {'1 ENGA','2 DATE 20 FEB 1642','2 DATE FEB 1642','1 CHIL @I3084@','1 CHIL @I3098@'}<=set(records['@F3084@'])
assert {'1 BAPM','2 DATE 5 JUL 1656','2 SOUR @SFK121@'}<=set(records['@I3098@'])
assert '1 BAPM' not in records['@I3084@']
assert {'1 HUSB @I960460@','1 WIFE @I960301@','1 CHIL @I960461@','1 CHIL @I960462@','2 DATE 1707'}<=set(records['@F960460@'])
for child in (960461,960462):
    assert {'2 STAT challenged','1 SOUR @SMZ19@','1 SOUR @SMZ20@'}<=set(records[f'@I{child}@'])
assert {'1 HUSB @I6168@','1 CHIL @I960472@'}<=set(records['@F960472@'])
assert not any(r.startswith(('1 WIFE','1 MARR')) for r in records['@F960472@'])
assert {'1 HUSB @I960473@','1 WIFE @I960472@','2 DATE 24 JUL 1667','2 SOUR @SFK146@'}<=set(records['@F960473@'])
assert '2 STAT challenged' in records['@I960472@']
assert {'1 HUSB @I960474@','1 WIFE @I960475@','1 CHIL @I960476@','1 CHIL @I960477@','2 DATE 1759'}<=set(records['@F960474@'])
assert '2 STAT challenged' in records['@I960474@']
assert {'2 DATE 1786','2 DATE 1796','2 SOUR @SMZ36@'}<=set(records['@I960476@'])
assert '1 BIRT' not in records['@I1472@'] and '1 BIRT' not in records['@I960463@']
assert {'1 BAPM','2 DATE 29 APR 1685','2 SOUR @SWYP2@','2 STAT challenged'}<=set(records['@I960463@'])
assert {'1 MARR','2 DATE 1 APR 1704','2 SOUR @SWYP5@','1 CHIL @I960468@','1 CHIL @I960469@','1 CHIL @I960470@'}<=set(records['@F736@'])
assert '2 STAT challenged' in records['@I960450@']
assert {'2 DATE 25 NOV 1906','2 SOUR @SJMO5@'}<=set(records['@I975010@'])
assert '2 DATE 25 SEP 1906' not in records['@I975010@']
# Dates des décès, distinctes des déclarations et des transcriptions.
for i,day,source in [(974908,'14 DEC 1913','PECN1'),(974982,'25 OCT 1932','PECN3'),
                  (975013,'27 AUG 1889','PECN5'),(975012,'8 FEB 1900','PECN7')]:
    rows=records[f'@I{i}@']
    pos=rows.index('1 DEAT')
    assert rows[pos+1]=='2 DATE '+day and rows[pos+3]==f'2 SOUR @S{source}@'
assert '2 STAT challenged' in records['@I975012@']
assert {'1 HUSB @I975010@','1 WIFE @I974982@','2 DATE 15 DEC 1888','2 SOUR @SJMO1@'}<=set(records['@F975005@'])
assert {'1 ASSO @I975022@','2 RELA Père adoptif','2 STAT challenged','2 SOUR @SABJ1@'}<=set(records['@I975020@'])
assert '2 STAT challenged' in records['@I975021@'] and '1 ASSO @I975022@' not in records['@I975021@']
schirman_group=[records[f'@I{i}@'] for i in range(975023,975033)]
assert sum('1 BAPM' in v for v in schirman_group)==9
assert sum('1 SEX F' in v and '1 BAPM' in v for v in schirman_group)==5
assert all('1 FAMC @F974631@' in v for v in schirman_group)
assert all('1 BIRT' not in records[f'@I{i}@'] for i in (975023,975024,975025,975032))
assert records['@I975030@'].count('1 BAPM')==1 and '2 DATE 4 MAY 1753' not in records['@I975030@']
assert '2 STAT challenged' in records['@I960382@']
for child in [41,83,166,333,974004,974005,974022,974025]:
    assert '2 STAT challenged' in records[f'@I{child}@']
assert {'2 DATE 25 JAN 1816','2 DATE 30 JAN 1816','2 TYPE Mariage religieux'}<=set(records['@F41@'])
assert '2 DATE MAY 1822' in records['@I41@']
assert {'2 DATE 11 APR 1821','2 SOUR @SAPCH1@'}<=set(records['@I39@'])
assert {'2 DATE 11 APR 1962','2 SOUR @SR7@','2 SOUR @SR8@'}<=set(records['@I6@'])
assert '1 CHIL @I974021@' in records['@F974109@'] and '1 CHIL @I974021@' not in records['@F974110@']
assert {'2 DATE SEP 1916','2 DATE JUN 1917','2 SOUR @SICR5@','2 SOUR @SICR6@'}<=set(records['@I968031@'])
assert {'1 SOUR @SPPM37@','1 SOUR @SPJB1@','1 SOUR @SPJB2@','1 SOUR @SPJB3@'}<=set(records['@I901007@'])
assert not any(v.startswith('1 FAMC ') for v in records['@I901007@'])
assert {'2 DATE 12 DEC 1907','2 DATE 1954','2 SOUR @SPJE20@','2 SOUR @SPJE10@'}<=set(records['@I901005@'])
for child,born,died,source in [(974586,'30 MAY 1887','2 JUL 1887','PMT19'),(974588,'19 JUN 1890','7 SEP 1890','PMT17'),(974589,'26 JUN 1891','17 JUL 1891','PMT18')]:
    record=records[f'@I{child}@']
    assert {'1 FAMC @F974402@','2 DATE '+born,'2 DATE '+died,'2 SOUR @S'+source+'@'}<=set(record)
assert {'2 DATE 14 FEB 1669','1 HUSB @I960448@','1 WIFE @I960456@','2 SOUR @SFK144@'}<=set(records['@F960103@'])
assert '1 CHIL @I960013@' in records['@F960003@']
assert '1 CHIL @I960013@' not in records['@F6@']
assert '2 SOUR @SJO9@' in records['@I25@']
assert '2 DATE 6 FEB 1931' in records['@I25@']
assert '2 SOUR @SJ31F41@' in records['@I25@']
assert '2 SOUR @SLMP19@' in records['@I25@']
for i in documented_children:assert '2 STAT challenged' not in records[f'@I{i}@']
assert '2 DATE 19 APR 1934' in records['@F960085@']
assert '2 DATE 5 APR 1910' in records['@F960086@']
for i in [930001,960259,960260,960261]:
    assert '2 STAT challenged' not in records[f'@I{i}@']
    assert f'1 CHIL @I{i}@' in records['@F3@']
for i in [960255,960256]:assert '2 STAT challenged' in records[f'@I{i}@']
for i in [930003,*[r[0] for r in collateral if r[0] not in documented_children]]:
    assert '2 STAT challenged' in records[f'@I{i}@']
for i in [930006]:
    assert f'1 ASSO @I{i}@' in records['@I6@']
    assert '1 ASSO @I6@' in records[f'@I{i}@']
    assert f'1 CHIL @I{i}@' not in records['@F6@']
assert not any(item.startswith('1 WIFE') for item in records['@F930004@'])
for i,f,_,_,_,_,_,_,doubt,_ in other_children:
    assert ('2 STAT challenged' in records[f'@I{i}@'])==doubt
    assert f'1 CHIL @I{i}@' in records[f'@F{f}@']
for i in [*rimelin_baptisms,*rimelin_older,716,1432]:
    rec=records[f'@I{i}@']
    assert '1 BAPM' in rec and '1 BIRT' not in rec
    assert ('2 STAT challenged' in rec)==(i in (716,1432))
assert '2 DATE 1666' in records['@I1432@']
for family,ordered in [(1432,[940045,940046,1432,940047,940048,940049]),
                       (716,[940037,940038,940039,940017,940040,716,940041,940042,940043,940044])]:
    assert [line for line in records[f'@F{family}@'] if line.startswith('1 CHIL ')]==[f'1 CHIL @I{i}@' for i in ordered]
assert all('1 DEAT' not in records[f'@I{i}@'] for i in rimelin_older)
assert '2 STAT challenged' in records['@I7207@']
assert '2 STAT challenged' not in records['@I1433@']
assert {'1 SOUR @SRM14@','1 SOUR @SRM23@'} <= set(records['@F1433@'])
assert all('1 DEAT' not in records[f'@I{i}@'] for i in [940040,940041])
relatives=added_relatives+len(other_children)+1+len(recent)+len(muller)+len(pieper)+sum(2+len(kids) for *_,kids in sisters)+len(crouvoisier)
assert sum(i.startswith('@I') for i in records)==len(ppl)+relatives
assert sum(i.startswith('@F') for i in records)==len(links)+len(sisters)+len(pieper_families)+len(recent_families)+added_families
assert {i for i in records if i.startswith('@S')}=={f'@S{code}@' for code in src}

# Keep both indexes in data.js order. Counts refer to distinct Sosa records,
# not to GEDCOM events or to relatives who have no number in the pedigree.
def source_indexes():
    by_code=defaultdict(list)
    for n,p in sorted(ppl.items()):
        for code in dict.fromkeys(p['sources']):
            by_code[code].append(n)
    table=[]
    buffer=StringIO(newline='')
    writer=csv.writer(buffer,delimiter=';')
    writer.writerow(['Code','Titre','Lien public','Nombre de fiches Sosa','Numéros Sosa'])
    for code,source in src.items():
        ids=by_code[code]
        title=source['title']
        url=public_url(source)
        writer.writerow([code,title,url,len(ids),', '.join(map(str,ids))])
        label=' '.join(title.splitlines()).replace('|',r'\|')
        if url:
            target=url.replace('|','%7C').replace(' ','%20').replace('(','%28').replace(')','%29')
            label=f'[{label}]({target})'
        table.append(f'| {code} | {label} | {len(ids)} |')
    # Replace only the rows of the source table. Preserve surrounding notes,
    # other tables and the document's line endings.
    doc=MARKDOWN.read_bytes().decode('utf-8')
    header=r'^\| Code \| Source \| Fiches liées \|\r?\n\| --- \| --- \| --- \|(\r?\n)'
    match=re.search(header,doc,re.MULTILINE)
    if match is None:
        raise ValueError(f'Table des sources introuvable dans {MARKDOWN}')
    newline=match.group(1)
    start=match.end()
    end=start
    while doc.startswith('|',end):
        boundary=doc.find('\n',end)
        end=len(doc) if boundary<0 else boundary+1
    body=newline.join(table)+newline
    markdown=doc[:start]+body+doc[end:]
    csv_text=buffer.getvalue()
    rows=list(csv.reader(StringIO(csv_text,newline=''),delimiter=';'))
    assert [row[0] for row in rows[1:]]==list(src)
    assert re.findall(r'^\| (\w+) \| ',body,re.MULTILINE)==list(src)
    return csv_text.encode('utf-8-sig'),markdown.encode('utf-8')

csv_bytes,markdown_bytes=source_indexes()
DEST.parent.mkdir(exist_ok=True)
DEST.write_bytes(('\r\n'.join(lines)+'\r\n').encode('utf-8'))
CSV.write_bytes(csv_bytes)
MARKDOWN.write_bytes(markdown_bytes)
assert DEST.read_bytes().decode('utf8').splitlines()==lines
assert CSV.read_bytes()==csv_bytes and MARKDOWN.read_bytes()==markdown_bytes
print(f'{DEST.name} · {len(ppl)} fiches d’ascendance, Nicolas compris, et {relatives} proches · {len(links)+len(sisters)+len(pieper_families)+len(recent_families)+added_families} familles · {len(src)} sources')
print(f'{CSV.name} et {MARKDOWN.name} · {len(src)} sources')
print('Fiches liées à Liliane',sum(bool(p.get('hyp')) for p in ppl.values()),'Liées à Mayeten',sum(bool(p.get('fragile')) for p in ppl.values()))

from proches import publish_relatives
publish_relatives(records,ppl,src,ROOT.parent/'public'/'proches.js')
