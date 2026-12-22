#!/usr/bin/env python3
"""Reproducible limited corpus tests for uncertain Rhamnous texts, Dec 2026."""
import json,re,sys
from collections import Counter
records=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
def clean(t):
    return re.sub(r'[\[\]()]','',t)
def physical(t):
    return re.sub(r'\[[^\]]*\]|\([^)]*\)', '#',t)
def hits(p, *, region=None, physical_only=False, max_count=20):
    regex=re.compile(p)
    found=[]
    for x in records:
        if region and x['region_main']!=region:continue
        t=(physical if physical_only else clean)(x['text'])
        m=regex.search(t)
        if m:
            found.append((x['id'],x.get('region_sub'),x.get('date_str'),t[max(0,m.start()-15):m.end()+15]))
    print(p, 'bracket-excluded' if physical_only else 'restored-inclusive',len(found),found[:max_count])
def att(p,**kw): return hits(p,region='Attica',**kw)

# IRhamn 6: role and named Kineas in a Piraeus context
att(r'δημαρχ.{0,35}αιρεθ.{0,20}δημοτ',physical_only=True)
att(r'πρεσβ.{0,35}αιρεθ.{0,20}δημοτ',physical_only=True)
att(r'κιν(?:ε|η)α(?:ς|ν|ου)\b',physical_only=True,max_count=30)
# IRhamn 16: proposer son of Lysitheos
att(r'\b[α-ω-]+\s+λυσιθεου\b',physical_only=True,max_count=30)
att(r'ακες και εφοδ',max_count=20)
# IRhamn 2: wording of fort command / appointed by
att(r'κατασταθ.{0,50}φυλακ.{0,20}φρουρι',max_count=20)
att(r'επιμελητ.{0,30}φρουρι',physical_only=True,max_count=20)
# IRhamn 423: destruction by pirates
hits(r'γενομεν.{0,40}υπο των πειρατ',max_count=20)
hits(r'πειρατ.{0,75}κατεφθαρ|κατεφθαρ.{0,75}πειρατ',max_count=20)
# IRhamn 418: other explicit commission names and Trikorynthos
att(r'δημοκρατ.{0,12}ραμνουσ',max_count=20)
att(r'κλεοβουλ.{0,12}ειτεα',max_count=20)
att(r'τρι(κ|κο)ρυσ',physical_only=True,max_count=30)
# IRhamn 54: invite to sacrifices of Nemesis
att(r'καλ(?:ει|ι)ν\b.{0,35}θυσι',max_count=20)
att(r'θυσ.{0,60}νεμεσ.{0,45}ιεροποι',max_count=20)
# IRhamn 56: soldier commanders + eager-to-serve phrase
hits(r'ξεναγ.{0,70}στρατιωτ',max_count=20)
att(r'προθυμοι οντες διατελ',physical_only=True,max_count=20)
# IRhamn 14: name/demotic repeated in honor
att(r'διομηδ.{0,12}διοδωρ.{0,12}πτελε',max_count=20)
att(r'επιμεμεληται ραμνουσιων',max_count=20)
# IRhamn 405: patronymic alternative
att(r'\b(?:ονη|αι)σιμιδ[α-ω]+\b',physical_only=True,max_count=50)
att(r'κηφισοκλειδ.{0,12}σωστρατ',max_count=20)
# IRhamn 5: travel / being sent
att(r'ερετρι[α-ω]*.{0,12}απο(?:σταλ|δημησ)',max_count=20)
hits(r'εκ της [α-ω]+ιας απο(?:σταλ|δημησ)',max_count=20)
# IRhamn 408: sitarchia, and formula for distribution
att(r'σιταρχι[α-ω]*',physical_only=True,max_count=30)
att(r'σιταρχι.{0,20}κομιζ|κομιζ.{0,20}σιταρχι',max_count=20)
# Follow-up comparisons (same corpus; limited patterns, not exhaustive morphology)
att(r'κατασταθ.{0,60}φυλακ')
att(r'παρακαλ[α-ω]* την βουλην επιχωρησ[α-ω]*')
att(r'φυλακ.{0,25}φρουρι',max_count=30)
hits(r'πειρατ[α-ω]*.{0,80}(?:εφοδ|επιδρομ|επιθεσ|καταδρομ)|(?:εφοδ|επιδρομ|επιθεσ|καταδρομ)[α-ω]*.{0,80}πειρατ')
att(r'προθυμ[α-ω]+.{0,10}οντες.{0,10}διατελ')
att(r'εν παντι καιρωι.{0,70}δεομεν|δεομεν.{0,70}εν παντι καιρωι')
att(r'ευν[α-ω]* εαυτον.{0,50}καιρωι')
att(r'προθυμ[α-ω]*.{0,20}διατελ',max_count=23)

# Narrow chronology and location checks.
for label,p,selector,transform in (
    ('Attic Kineas (date overlaps -320 to -230)',r'κιν(?:ε|η)α(?:ς|ν|ου)\b',
     lambda x:x['region_main']=='Attica' and x['date_min'] not in (None,'') and x['date_max'] not in (None,'') and int(x['date_min'])<=-230 and int(x['date_max'])>=-320,clean),
    ('All regions Kineas (date overlaps -320 to -230)',r'κιν(?:ε|η)α(?:ς|ν|ου)\b',
     lambda x:x['date_min'] not in (None,'') and x['date_max'] not in (None,'') and int(x['date_min'])<=-230 and int(x['date_max'])>=-320,clean),
    ('Rhamnous Lysitheos',r'λυσιθε[α-ω]+',
     lambda x:'rhamnous' in str(x['region_sub']).lower(),clean),
    ('Rhamnous restored-inclusive initial theoi',r'^\s*θεοι\b',
     lambda x:'rhamnous' in str(x['region_sub']).lower(),clean),
):
    rx=re.compile(p)
    found=[(x['id'],x['date_str'], transform(x['text'])[max(0,m.start()-15):m.end()+15]) for x in records if selector(x) and (m:=rx.search(transform(x['text'])))]
    print(label,len(found),found)
