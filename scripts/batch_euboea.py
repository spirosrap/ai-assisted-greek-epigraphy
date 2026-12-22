#!/usr/bin/env python3
"""Corpus checks for ten Euboean inscriptions. Read-only I.PHI input, no redistribution."""
import argparse,json,re
p=argparse.ArgumentParser()
p.add_argument("corpus",default="/tmp/greek-epigraphy-corpus/iphi.json",nargs="?")
p.add_argument("--context",action="store_true",help="Print local matching context for independent checks")
a=p.parse_args()
D=json.load(open(a.corpus))
N=[(x,re.sub(r'[\[\]()]','',x["text"])) for x in D]
# (label, regular expression, Attica only)
Q=[
 ("Crown: Alexandrian drachmas after 500",r'πεντακοσι[α-ω]* αλεξανδρει[α-ω]* δραχμ',False),
 ("Crown: 500 drachma crown",r'στεφαν[α-ω]* απο πεντακοσι[α-ω]*.{0,35}δραχμ',True),
 ("Mnesimachos: preserved name ending",r'\b[α-ω]{0,5}ησιμαχ[α-ω]*\b',True),
 ("Mnesimachos: exact names",r'\b(μνησιμαχ|κτησιμαχ|ονησιμαχ|θρασησιμαχ)[α-ω]*\b',True),
 ("Histiaia: -iaieis ethnic candidates",r'\b[α-ω]*ιαιεις\b',True),
 ("Histiaia: benefactor ethnic",r'ιστιαιει[α-ω]*.{0,50}(αγαθ|φιλοτιμ)|αγαθ[α-ω]*.{0,50}ιστιαιει',False),
 ("Kratesikles: personal name and patronym",r'κρατησικλ[α-ω]*.{0,25}χαρτιων|χαρτιων[α-ω]*.{0,25}κρατησικλ',False),
 ("Kratesikles: Chartion independent name",r'\bχαρτιων[α-ω]*\b',False),
 ("Drakon: potential honorand in Euboia",r'\bδρακων\b|\bδρακοντος\b',True),
 ("Drakon: demotic ending -lethen",r'\b[α-ω]*ληθεν\b',True),
 ("Dioskourides: patronymic",r'\b[α-ω]+ν διοσκουριδου\b|\b[α-ω]+ς διοσκουριδου\b',True),
 ("Dioskourides: all names worldwide",r'\bδιοσκουριδου\b',False),
 ("Grain: thousand medimnoi",r'μεδιμν[α-ω]* χιλι[α-ω]*|χιλι[α-ω]* μεδιμν',False),
 ("Grain: exactly wheat & thousand medimnoi",r'πυρ[ωο][α-ω]*.{0,18}(μεδιμν[α-ω]* χιλι[α-ω]*|χιλι[α-ω]* μεδιμν)',False),
 ("Epiteles: personal name & patronym",r'επιτελ[α-ω]*.{0,20}λεωφορβ|λεωφορβ[α-ω]*.{0,20}επιτελ',False),
 ("Epiteles: -tides and possible patronym",r'\b[α-ω]+τιδης γ[α-ω]{2,5}εου\b',True),
 ("IG 241: Kleon son of Kleochares",r'κλεων κλεοχαρ|κλεοχαρης κλεων',True),
 ("IG 241: Kleochares and district demotic",r'κλεοχαρ[α-ω]*.{0,25}(ταμ|αφαρ)|(?:ταμ|αφαρ)[α-ω]*.{0,25}κλεοχαρ',True),
 ("IG 191: citizen or officer oath",r'(ομοσαι|ομνυ[α-ω]*).{0,70}(πολιτ[α-ω]*|αρχο[α-ω]*) (παντα[α-ω]*|παντ[α-ω]*)',True),
 ("IG 191: officials and citizenship antecedent",r'(πολιτας|αρχους|αρχοντας) παντας',True),
]
Q.extend([
 ("Crown: currency in any amount",r'αλεξανδρει[α-ω]*.{0,12}δραχμ|δραχμ[α-ω]*.{0,12}αλεξανδρει',True),
 ("IG 191: global oath ALL citizens or officials",r'(ομοσαι|ομνυ[α-ω]*).{0,40}(πολιτ[α-ω]*|αρχο[α-ω]*) παντα[α-ω]*',False),
 ("Kratesikles: variant stem and spacing",r'χαρ\s*τι[ωο]\s*ν',False),
 ("Drakon: other demotics possible",r'\b(?:αιγλ|αιγαλ|ιστλ|σπλ)[α-ω]*ηθεν\b',True),
])
for label,pat,attica in Q:
    r=re.compile(pat)
    hits=[]
    for x,t in N:
        if attica and x["region_sub"]!="Euboia":continue
        m=r.search(t)
        if m:
            hits.append((x,t,m))
    print(f"\n{label} | regex={pat} | Euboia={attica} | records={len(hits)}")
    print("IDs", sorted(x['id'] for x,t,m in hits))
    if a.context:
        for x,t,m in hits[:80]: print(x['id'],x['region_main'],x['date_str'],t[max(0,m.start()-65):m.end()+65])
