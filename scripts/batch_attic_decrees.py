#!/usr/bin/env python3
"""Corpus checks for ten Attic decrees. Read-only I.PHI input, no redistribution."""
import argparse,json,re
p=argparse.ArgumentParser()
p.add_argument("corpus",default="/tmp/greek-epigraphy-corpus/iphi.json",nargs="?")
p.add_argument("--context",action="store_true",help="Print local matching context for independent checks")
a=p.parse_args()
D=json.load(open(a.corpus))
N=[(x,re.sub(r'[\[\]()]','',x["text"])) for x in D]
# (label, regular expression, Attica only)
Q=[
 ("Courtier: retinue of kings",r'διατριβ[α-ω]* παρα τοις βασιλευ|παρα τοις βασιλευ.{0,75}διατριβ',False),
 ("Courtier: named pair after kings",r'βασιλευ[α-ω]* αντιγον[α-ω]* και δημητρ',True),
 ("Asklepiodoros: Euthykrates Aphidna",r'ευθυκρατ[α-ω]*.{0,28}αφιδν|αφιδν[α-ω]*.{0,28}ευθυκρατ',True),
 ("Asklepiodoros: chairman Euthykrates",r'επεψηφιζ[α-ω]*.{0,15}ευθυκρατ',True),
 ("Prytany: piously formula",r'ευσεβως εχηι.{0,90}(θεους|δημον)',True),
 ("Prytany: gods and people",r'τα προς τους θεους και εις τον δημον',True),
 ("Euonymon: competing officials and proedria",r'(δημαρχ[α-ω]*|ταμι[α-ω]*) .{0,60}προεδρια',True),
 ("Euonymon: Kleides with deme",r'κλειδ[α-ω]*.{0,40}ευωνυμ|ευωνυμ[α-ω]*.{0,40}κλειδ',False),
 ("Ikarion: competing name and deme",r'(νεαι[α-ω]*|τολμαι[α-ω]*|σωσιγεν[α-ω]*|χαιριγεν[α-ω]*).{0,45}ικαρι|ικαρι[α-ω]*.{0,45}(νεαι[α-ω]*|τολμαι[α-ω]*|σωσιγεν[α-ω]*|χαιριγεν[α-ω]*)',True),
 ("Ikarion: crop and ritual contexts",r'κωμ[ωο][α-ω]*.{0,80}καρπ|καρπ[α-ω]*.{0,80}κωμ[ωο]',False),
 ("Sounion: epibatikon",r'επιβατικ',False),
 ("Sounion: purification noun",r'ε[χξ]σαγισ|εξαγισ',False),
 ("Halikyai: ethnicon",r'αλικυ[α-ω]*|ελυμ[α-ω]*',False),
 ("Halikyai: treaty formula",r'(φιλιαν και χ?συμμαχιαν).{0,45}(χ?συγκειμεν|εγεσται)',True),
 ("Citizenship: vote then scrutiny",r'ψηφον.{0,100}δοκιμασια[α-ω]* της πολιτεια',True),
 ("Citizenship: first assembly formula",r'προεδρευειν εν τωι δημωι εις την πρωτην εκκλησιαν.{0,90}',True),
 ("Grain: established price",r'καθισταμεν[α-ω]* τιμ[α-ω]*',False),
 ("Grain: official grain price comparanda",r'σιτ[α-ω]*.{0,45}τιμης|τιμης.{0,45}σιτ[α-ω]*',True),
 ("Akamantis: same stele formula ephebic",r'εφ ης γεγραπται το ψηφισμα|εφηβ[α-ω]*.{0,60}μολων',True),
 ("Akamantis: earliest ephebic decrees",r'κοσμητης των εφηβων|περι τους εφηβους',True),
]
Q.extend([
 ("Halikyai: exact locality plus Elymians",r'αλικυ[α-ω]*.{0,60}ελυμ|ελυμ[α-ω]*.{0,60}αλικυ',False),
 ("Halikyai: exact locality",r'\bαλικυ[α-ω]*',False),
 ("Prytany: comparable pious conduct",r'παντα.{0,30}ευσεβ[α-ω]*.{0,80}θεους|ευσεβ[α-ω]*.{0,25}προς τους θεους',True),
 ("Euonymon: demarch regularly in office",r'δημαρχ[α-ω]*.{0,35}αει δημαρχ[α-ω]*.{0,50}προεδρι|προεδρι[α-ω]*.{0,50}δημαρχ[α-ω]*.{0,35}αει δημαρχ',True),
 ("Citizenship: agenda formula and grant",r'πρωτην εκκλησιαν.{0,160}(χρηματισαι περι τουτων|προσαγαγειν).{0,220}αθηναιον',True),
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
