"""Publish relatives and their family links from the validated GEDCOM records."""
import json
import re

MONTHS = dict(zip("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(),
                  "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()))

def date_text(value):
    translations = {**MONTHS, 'ABT':'vers','BEF':'avant','AFT':'après','BET':'entre','AND':'et','FROM':'de','TO':'à'}
    text=' '.join(translations.get(token,token) for token in value.split())
    return re.sub(r'\b1 (?=(?:%s)\b)'%'|'.join(MONTHS.values()),'1er ',text)

def event_data(rows,tag):
    inside=False
    data={}
    for line in rows:
        if line.startswith('1 '):
            inside=line.split()[1]==tag
        elif inside and line.startswith(('2 DATE ','2 PLAC ')):
            data[line[2:6]]=line[7:]
    # The GEDCOM keeps the German name, the site shows the French one.
    place=data.get('PLAC','').replace('Saarlouis, Sarre, Allemagne','Sarrelouis (Saarlouis)')
    return date_text(data.get('DATE','')),place

def field(rows,tag):
    return next((x[len(tag)+1:] for x in rows if x.startswith(tag+' ')),'')

def references(rows):
    return list(dict.fromkeys(x.split()[-1][2:-1] for x in rows if re.match(r'^\d+ SOUR @S',x)))

def publish_relatives(records,ancestors,sources,path):
    people={}
    families=[]
    challenged=[]
    parish={}
    for key,lines in records.items():
        if not key.startswith('@I'):continue
        n=int(key[2:-1])
        if '2 STAT challenged' in lines:challenged.append(n)
        for tag,keyname in [('BAPM','baptism'),('BURI','burial')]:
            date,place=event_data(lines,tag)
            if date or place:
                parish.setdefault(n,{}).update({keyname:date,keyname+'Place':place})
        if n in ancestors:continue
        merged=[]
        for line in lines:
            if line.startswith('2 CONC '):merged[-1]+=line[7:]
            else:merged.append(line)
        born,bp=event_data(merged,'BIRT')
        died,dp=event_data(merged,'DEAT')
        # Le livret documente les dates complètes de la fratrie adulte.
        # La règle sur l’année seule reste inchangée pour leurs enfants.
        if '1 RESN privacy' in lines and not died and n not in (900011,900001,900021):
            born=born.split()[-1] if born else ''
        note=' '.join(s[7:] for s in merged if s.startswith('1 NOTE '))
        # Un intitulé par métier sur la fiche. Le GEDCOM conserve chaque attestation datée.
        occupation=' · '.join(dict.fromkeys(s[7:] for s in merged if s.startswith('1 OCCU ')))
        p=dict(id=n,given=field(merged,'2 GIVN'),surname=field(merged,'2 SURN'),
               sex=field(merged,'1 SEX'),born=born,bp=bp,died=died,dp=dp,occupation=occupation,note=note,sources=references(lines))
        for pos,line in enumerate(merged):
            if line=='2 TYPE birth':
                p['birthName']=field(merged[pos+1:pos+3],'2 SURN')
            if line=='2 TYPE married':
                p['marriedName']=field(merged[pos+1:pos+3],'2 SURN')
        assert p['given'] or p['surname']
        assert set(p['sources'])<=set(sources)
        people[n]=p
    for key,lines in records.items():
        if not key.startswith('@F'):continue
        def members(tags):
            return [int(s.split()[-1][2:-1]) for s in lines if s.startswith(tags)]
        adults=members(('1 HUSB ','1 WIFE '))
        children=members('1 CHIL ')
        if not any(n in people for n in adults+children):continue
        date,town=event_data(lines,'MARR')
        if any(s.startswith('2 NOTE Mariage à confirmer') for s in lines):
            date = (date+' · ' if date else '')+'à confirmer'
        families.append(dict(id=int(key[2:-1]),adults=adults,children=children,
            married=any(s.startswith('1 MARR') for s in lines),wedding=' · '.join(filter(None,[date,town])),
            sources=references(lines)))
        # Pour ces ménages, l’identité du conjoint elle-même est proposée.
        if (key in {'@F974588@','@F974605@','@F974607@','@F974608@','@F974330@','@F974331@','@F974332@','@F964310@','@F964304@','@F964305@','@F964278@','@F964283@','@F964239@','@F964240@','@F969216@','@F969217@','@F969327@'}
                or 970047<=int(key[2:-1])<=970065
                or 974597<=int(key[2:-1])<=974601 or 971700<=int(key[2:-1])<=971761 or 969421<=int(key[2:-1])<=969423 or int(key[2:-1]) in (2778,1389,694,964287,964288,*range(974359,974369),*range(974371,974382),*range(974383,974387),974396,974397,974389,969428,969429)
                or 969343<=int(key[2:-1])<=969347 or 964244<=int(key[2:-1])<=964254 or 969120<=int(key[2:-1])<=969126):
            families[-1]['uncertainCouple']=True
        # Ne présenter un divorce dans la chronologie que si sa date est lisible.
        divorce,place=event_data(lines,'DIV')
        if divorce:families[-1]['divorce']=' · '.join(filter(None,[divorce,place]))
    covered={n for f in families for n in f['adults']+f['children']}
    # ASSO préserve les générations intermédiaires inconnues et les liens proposés.
    associations=[]
    for key,lines in records.items():
        if not key.startswith('@I'):continue
        origin=int(key[2:-1])
        for pos,line in enumerate(lines):
            if not line.startswith('1 ASSO @I'):continue
            other=int(line.split()[-1][2:-1])
            if not (origin>=960001 or other>=960001):continue
            role=field(lines[pos+1:pos+2],'2 RELA')
            assert role and (other in people or other in ancestors)
            associations.append([origin,other,role])
            covered.update((origin,other))
    # Les frères sont cités comme tels, sans attestation des deux parents communs.
    siblings=[[940026,940029],[940026,940030]]
    covered.update(i for pair in siblings for i in pair)
    assert set(people)<=covered<=set(people)|set(ancestors)
    # Sibling leads without assigning additional parents.
    possible=[[6,930006]]
    result=dict(associations=associations,siblings=siblings,parish=parish,people=people,families=families,challenged=challenged,possible=possible)
    path.write_text('const entourage='+json.dumps(result,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
