#!/usr/bin/env python3
"""Comparative queries for uncertain Boeotian readings, not a diplomatic transcription."""
import json,re,sys
xs=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
region='Megaris, Oropia, and Boiotia'
def clean(t):return re.sub(r'[\[\]()]','',t)
def masked(t):return re.sub(r'\[[^\]]*\]|\([^)]*\)', '#',t)
def check(label,p,local=False,strict=True,limit=30):
    r=re.compile(p)
    results=[]
    for x in xs:
        if local and x['region_sub']!=region:continue
        t=(masked if strict else clean)(x['text'])
        if (m:=r.search(t)):
            results.append((x['id'],x['region_sub'],x['date_str'],t[max(0,m.start()-8):m.end()+12]))
    print(label,p,'bracket-excluded' if strict else 'restored-inclusive',len(results),results[:limit])
check('327250 proposer',r'\b[α-ω]+τας τιμολαω\b',True,False)
check('327250 patronymic',r'\b[α-ω]+ τιμολαω\b',True,True)
check('327250 sixth day outgoing vs incoming',r'εκτη (?:απιοντος|ισταμενου|εσιοντος)',True,True)
check('327250 outgoing date general',r'\b(?:εκτη|πεμπτη|εβδομη) απιοντος\b',True,False)
check('327248 archon',r'στροτ[α-ω]+ αρχοντος',True,False)
check('327248 name stem',r'\bστροτ[α-ω]+\b',True,True)
check('327248 Polyxenos',r'πολυξεν[α-ω]+ [α-ω]+ ελεξε',True,True)
check('316190 exact Dauppos/Daiippos',r'\bδ(?:α|αϊ|αι|αυ)ι?ππ[α-ω]+\b',False,True)
check('316190 Perinthian',r'περινθι[α-ω]+',True,True)
check('314885 Aristophanes/Phanoteus',r'αριστοφαν[α-ω]+.{0,35}φαν[οω]τει',False,False)
check('314885 local Louson',r'λουσων[α-ω]* αρχιλλ[α-ω]+',True,True)
check('314886 Hiaroteles',r'ιαροτελ[α-ω]+',True,True)
check('314886 possible Lam- patronymics',r'\bλαμ[α-ω]{5,7}\b',True,True,limit=50)
check('314890 Glaukon son of Dias',r'γλαυκ[α-ω]+ (?:διαο|διου|διαιου|διαιω|διαιος|διαι[α-ω]+)\b',False,True)
check('314890 Glaukon exact',r'γλαυκ[α-ω]+ διαο',False,False)
check('314893 three-letter prefix -onos archon',r'\b[α-ω]{3}ωνος αρχοντος\b',True,True)
check('314893 archon plus Panamos',r'\b[α-ω]{3}ωνος αρχοντος μεινος παναμω\b',True,True)
check('314903 seven-letter proposer ending -stos',r'\b[α-ω]{4}στος γλαυκω\b',True,True)
check('314903 any son of Glaukos local',r'\b[α-ω]+ γλαυκω\b',True,True)
check('314975 Kteisias',r'\bκ[τ]εισι[α-ω]+\b',True,True)
check('314975 Eubolidas',r'ευβωλιδα[α-ω]*',True,True)
check('314975 Asopodotos',r'ασωποδοτ[α-ω]+',True,True)
check('314894 Theos- heading',r'θεοσ[α-ω]+ αρχοντος',True,True)
check('314894 Theos- names',r'\bθεοσ[α-ω]+\b',True,True,limit=40)
check('314903 possible restored Ar(i)stos / Chrestos locally',r'\b(?:αριστος|χρηστος|χρειστος|κρατιστος|κρατιστ[α-ω]+)\b',True,True)
check('314894 Theosdotos variants whole corpus',r'\bθεοσ(?:δ|ζ)οτ[α-ω]+\b',False,True)
check('314894 other candidate archon spelling Theodotos',r'\bθεοδοτω αρχοντος\b',True,True)
check('314894 archons with Theos- in restored-inclusive corpus',r'θεοσ[α-ω]+ αρχοντος',False,False)
check('314885 Aristophanes in Phokis local metadata',r'\bαριστοφαν[α-ω]+\b',False,True,limit=150)
check('314894 invocation THEOS before archon',r'^\s*θεος\.?\s+[α-ω]+ αρχοντος\b',True,True,limit=50)
check('314894 invocation THEOS before archon restored inclusive',r'^\s*θεος\.?\s+[α-ω]+ αρχοντος\b',True,False,limit=50)
