#!/usr/bin/env python3
"""Corpus checks for ten Attic inscriptions. Read-only I.PHI input, no redistribution."""
import argparse,json,re
p=argparse.ArgumentParser()
p.add_argument("corpus",default="/tmp/greek-epigraphy-corpus/iphi.json",nargs="?")
p.add_argument("--context",action="store_true",help="Print local matching context for independent checks")
a=p.parse_args()
D=json.load(open(a.corpus))
N=[(x,re.sub(r'[\[\]()]','',x["text"])) for x in D]
# (label, regular expression, Attica only)
Q=[
 ("Teithras: release from lease",r'απ[ηε]λλ?αχ.{0,45}μισθωσ|απολυ.{0,45}μισθωσ|μισθωσ.{0,45}απ[ηε]λλ?αχ|μισθωσ.{0,45}απολυ',True),
 ("Teithras: wish/refuse conditions",r'εα[νμ] (δε )?(βουλ|βολ|αρν).{0,60}(μισθ|αποδιδ|απαλλ|απολυ)',True),
 ("Acharnai: unleased or unsold adjectives",r'\b(απρατ[οω][νς]?|αμισθ[οω][νς]?|αμισθωτ[οω][νς]?)\b',False),
 ("Acharnai: sold and unsold objects",r'\bαπρατ[αοω][νς]?\b',True),
 ("Eleusinia: Dolichos name",r'\bδ[οω]λιχ[οω][ισνυ]?\b',True),
 ("Eleusinia: athletic cult names",r'εν[α]γωνι|τελεσιδρομ',True),
 ("Piraeus: roofed/standing house",r'στεγ[οω].{0,55}ορθ|ορθ.{0,55}στεγ[οω]|οικια.{0,60}στεγ',True),
 ("Halai: -matos kai near deme",r'(ψηφισματος|αγαλματος) και.{0,140}αλαιεω',True),
 ("Halai: -matos kai broad",r'(ψηφισματος|αγαλματος) και',True),
 ("Horos: property genitives",r'\b[ηh]?ορος.{0,40}\b(χωρας|αγορας|οικιας|γας|γης)\b',True),
 ("Horos: Piraean spelling",r'\b[ηh]?ορος.{0,15}πειραι?εων',True),
 ("Assembly: archon -komedes",r'(?:αρχοντος|αρχοντι|αρχον).{0,55}\b[α-ω]*κομηδ(?:ους|ε[ιη]|ης)\b|\b[α-ω]*κομηδ(?:ους|ε[ιη]|ης)\b.{0,55}αρχον',True),
 ("Assembly: name ending -komedes in Attica",r'\b[α-ω]*κομηδ(?:ους|ε[ιη]|ης)\b',True),
 ("Myrrhinous: Plerosia",r'πληροσι',False),
 ("Myrrhinous: meat distributions/sacrifice dates",r'(?:νεμ|διανεμ).{0,35}κρεα.{0,70}(?:εβδομ|πεμπτ|εκτ)|κρεα.{0,70}(?:εβδομ|πεμπτ|εκτ)',True),
 ("Eleusis: door vocabulary",r'συνδρομαδ|καταρρακτ|μονοθυρ',False),
 ("Kytherros: kopron",r'κοπρων',False),
 ("Kytherros: Eukrates/Exekias",r'ευκρατ.{0,14}εξεκι|εξεκι.{0,14}ευκρατ',False),
]
Q.extend([
 ("Piraeus: exact roof phrase",r'στεγουσαν.{0,30}ορθην|ορθην.{0,30}στεγουσαν',True),
 ("Halai: broad proximity",r'(ψηφισματος|αγαλματος).{0,12}και.{0,300}αλαι',True),
 ("Horos: tight property formula",r'(?:^| )ορος (?:[α-ω0-]+εων )?(χωρας|αγορας|οικιας|γας|γης)(?: |[.]|$)',True),
 ("Horos: genitive of people",r'(?:^| )ορος [α-ω0-]+εων (?:χωρας|αγορας|οικιας|γας|γης)(?: |[.]|$)',True),
 ("Kytherros: name with correct eta",r'ευκρατ.{0,12}εξηκι|εξηκι.{0,12}ευκρατ',True),
])
for label,pat,attica in Q:
    r=re.compile(pat)
    hits=[]
    for x,t in N:
        if attica and x["region_main"]!="Attica":continue
        m=r.search(t)
        if m:
            hits.append((x,t,m))
    print(f"\n{label} | regex={pat} | Attica={attica} | records={len(hits)}")
    print("IDs", sorted(x['id'] for x,t,m in hits))
    if a.context:
        for x,t,m in hits[:80]: print(x['id'],x['region_main'],x['date_str'],t[max(0,m.start()-65):m.end()+65])
