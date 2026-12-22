#!/usr/bin/env python3
"""Corpus checks for ten Ionian inscriptions. Read-only I.PHI input, no redistribution."""
import argparse,json,re
p=argparse.ArgumentParser()
p.add_argument("corpus",default="/tmp/greek-epigraphy-corpus/iphi.json",nargs="?")
p.add_argument("--context",action="store_true",help="Print local matching context for independent checks")
a=p.parse_args()
D=json.load(open(a.corpus))
N=[(x,re.sub(r'[\[\]()]','',x["text"])) for x in D]
# (label, regular expression, Attica only)
Q=[
 ("1217: cake offering injunction",r'πλακ[οω][α-ω]*.{0,45}(φερετ|θεληι)|(?:φερετ|θεληι).{0,45}πλακ[οω]',False),
 ("1217: bring as much as one wishes",r'φερετ[α-ω]*.{0,25}οσ[αο][α-ω]* αν θελ',False),
 ("1218: Helikonios cult",r'ποσειδ[α-ω]*.{0,20}ελικωνι|ελικωνι[α-ω]*.{0,20}ποσειδ',True),
 ("1218: half-hekte measure orthography",r'[ηι]μι[εη]κτ[α-ω]*',False),
 ("1219: apolochon",r'\bαπολοχ[α-ω]*\b',False),
 ("1219: giblets and tongue",r'(σπλαγχνα|νεφρον).{0,65}γλ[ωα]σσ',True),
 ("1221: ore and loin",r'οσφ[υι][α-ω]*.{0,22}\bωρη[α-ω]*\b|\bωρη[α-ω]*\b.{0,22}οσφ',False),
 ("1221: ore and substitute thigh",r'κωλη[α-ω]*.{0,30}ωρη|ωρη[α-ω]*.{0,30}κωλη',False),
 ("1222: kotyle and cutting",r'κοτυληδ[α-ω]*.{0,12}(εκ)?τετμημεν',True),
 ("1222: katagogia and procession endpoint",r'καταγωγι[α-ω]*.{0,140}μεχρι|καταγωγι[α-ω]*.{0,50}διονυσ',False),
 ("1224: publication on temple jamb",r'παρασταδ[α-ω]* του ναου|παρασταδ[α-ω]*.{0,30}να[ωο]υ',True),
 ("1224: agersis and five staters",r'αγερσι[α-ω]*.{0,25}στατηρα[α-ω]* πεντε',False),
 ("1225: rare cult epithet",r'βουληφορ[α-ω]*.{0,20}σκιρ|σκιρ[α-ω]*.{0,20}βουληφορ',False),
 ("1225: god consulted about collections",r'(ερωτα[α-ω]*|θεοπροπ[α-ω]*).{0,110}αγε[ρρ]σι|αγερσι[α-ω]*.{0,110}(ερωτα|θεοπροπ)',True),
 ("Priene 111: Hydisos city wording",r'υδισ[α-ω]*',False),
 ("Priene 111: Meniskos patronym candidates",r'μενισκ[α-ω]*.{0,20}(ατταλ|απολλ|απελ)',True),
 ("Priene 2: general motion formula",r'γνωμη στρατηγων.{0,28}(βασιλ|λυσιμαχ)',True),
 ("Priene 2: royal birthday",r'γενεθλι[α-ω]*.{0,30}(βασιλ|λυσιμαχ)|λυσιμαχ[α-ω]*.{0,30}γενεθλι',False),
 ("Priene 3: Sosthenes general",r'σωσθεν[α-ω]*.{0,25}στρατηγ|στρατηγ[α-ω]*.{0,25}σωσθεν',False),
 ("Priene 3: alternate generals with So- prefix",r'\bσω[α-ω]+ους του στρατηγου|\bσω[α-ω]+ου του στρατηγου',True),
]
Q.extend([
 ("1217: regional cake ritual",r'πλακ[οω][α-ω]*',True),
 ("1218: regional half-hekte specific",r'[ηι]μι[εη]κτ[α-ω]*',True),
 ("1225: wider oracle and collections",r'(ερωτ[α-ω]*|θεοπροπ[α-ω]*).{0,220}αγε[ρρ]σι|αγερσι[α-ω]*.{0,220}(ερωτ|θεοπροπ)',True),
 ("Priene 111: precise Hydisos demotic",r'\bυδι[σζ][α-ω]*(?:εων|ιτης|ειται|ιται|εας|ιτη|εα|εσιν)\b',False),
 ("Priene 111: Meniskos exact patronym shape",r'\bμενισκ[α-ω]* α[πτ][α-ω]{1,5}λ[α-ω]*\b',True),
 ("Priene 2: local proposal by generals",r'γνωμη στρατηγων',True),
 ("Priene 3: Sosthenes without title",r'σωσθεν[α-ω]*',True),
])
Q.extend([
 ("1225: corrected collections inflections",r'(ερωτ[α-ω]*|θεοπροπ[α-ω]*).{0,220}αγερσ[ει]|αγερσ[ει][α-ω]*.{0,220}(ερωτ|θεοπροπ)',True),
 ("1225: god gave oracular response",r'ο θεος εχρησε',True),
 ("1224: specialists responsible for inscription",r'τειχοποι[α-ω]*.{0,25}αρχιτεκτον',True),
 ("1222: alternative opening orgia vs whole city",r'(πολεως πασης|πολεως οργια) μη εξειναι ωμοφαγ',False),
])
for label,pat,attica in Q:
    r=re.compile(pat)
    hits=[]
    for x,t in N:
        if attica and x["region_sub"]!="Ionia":continue
        m=r.search(t)
        if m:
            hits.append((x,t,m))
    print(f"\n{label} | regex={pat} | Ionia={attica} | records={len(hits)}")
    print("IDs", sorted(x['id'] for x,t,m in hits))
    if a.context:
        for x,t,m in hits[:80]: print(x['id'],x['region_main'],x['date_str'],t[max(0,m.start()-65):m.end()+65])
