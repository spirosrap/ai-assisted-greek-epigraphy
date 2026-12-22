#!/usr/bin/env python3
"""Reproduce lexical comparisons; bracket flattening is discovery only. Counts are records, not monuments."""
import json,re
import sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
C=[x for x in D if x.get('region_main')=='Cyprus']
print(f'{len(C)} Cyprus-indexed records of {len(D)} total')
Q=[
('Pasikrates',r'πασικρατ[α-ω]*',True),('two names',r'\b(?:αριστοκρατ|τιμοκρατ)[α-ω]*',True),
('Polykrateia',r'πολυκρατει[α-ω]*',True),('Theodoros Olympias',r'θεοδωρ[α-ω]*.{0,150}ολυμπιαδ[α-ω]*|ολυμπιαδ[α-ω]*.{0,100}θεοδωρ[α-ω]*',True),
('Nikagoras',r'νικαγορα[α-ω]*\s+ευπολεμ[α-ω]*',False),
('poet',r'πο[ι]?ητ[α-ω]*\s+διθυραμβ[α-ω]*',False),
('rank title',r'[α-ω]+ τ[ωο]ν πρωτων φιλων',True),
('secretaries',r'γραμματεων\s+επιστατ[α-ω]*|γραμματεων.{0,18}επιστατ[α-ω]*',False),
('artists',r'ποιητου\s+σατυρ[α-ω]*|συναγωνιστου\s+τραγικ[α-ω]*',False),
('Sidonian governor',r'σιδωνι[α-ω]*.{0,65}φρουραρχ[α-ω]*',False),
('governor',r'επι της πολεως.{0,12}φρουραρχ[α-ω]*',False),
('agoranomos',r'δις\s+αγορανομ[α-ω]*|αγορανομ[α-ω]*\s+δις',False),
('painted portrait',r'εικονα\s+γραπτ[α-ω]*.{0,35}ασπιδ[α-ω]*',False),
('gilded shield',r'ασπιδ[α-ω]*\s+περιχρυσ[α-ω]*',False),
('Kafizin',r'κλυθε\s+ιλεω[α-ω]*|ιλεως\s+και\s+ασμενως',False),
('Kafizin estate',r'κοινων[α-ω]*.{0,20}ανδροκλ[α-ω]*|ανδροκλ[α-ω]*.{0,20}κοιν[α-ω]*',True),
('Kafizin gratitude',r'πολλα\s+και\s+ευχαριστ[α-ω]*|και\s+αλλα\s+πολλα\s+ευχαριστ[α-ω]*',True),
('Seleukos son',r'θεοδωρ[α-ω]*\s+τ[α-ω]{1,2}\s+σελευκ[α-ω]*|θεοδωρ[α-ω]*\s+σελευκ[α-ω]*',False),
('Arsinoe altar',r'βωμ[α-ω]*\s+αρσινοη[α-ω]*\s+φιλαδελφ[α-ω]*',False),
('Stesagoras gymnasiarch',r'γυμνασιαρχ[α-ω]*.{0,35}στησαγορ[α-ω]*',False),
('Amathous cult',r'σαραπιδ[α-ω]*\s+ισιδ[α-ω]*\s+αφροδιτη[α-ω]*',False),
('synnaoi',r'αφροδιτη[α-ω]*\s+και\s+συνναοι[α-ω]*\s+θεοι[α-ω]*',False),
('two Cleopatras',r'κλεοπατρ[α-ω]*\s+τη[α-ω]*\s+αδελφ[α-ω]*.{0,45}κλεοπατρ[α-ω]*\s+τη[α-ω]*\s+γυναικ[α-ω]*',True),
('Kition curse',r'κεχολωμεν[α-ω]*\s+τυχοι',False),
('Kition touch',r'αν\s+τις\s+αυτην\s+αψη',False),
('royal artists',r'περι\s+τον\s+διονυσον.{0,80}τεχνιτ[α-ω]*',True),
]
Q += [
    ('Aristokrates alone',r'\bαριστοκρατ[α-ω]*',True),
    ('Timokrates alone',r'\bτιμοκρατ[α-ω]*',True),
    ('Theodoros title',r'θεοδωρον.{0,25}πρωτων φιλων.{0,40}επι σαλαμινος',False),
    ('same rank',r'\bθεοδωρον\s+των\s+πρωτων\s+φιλων',False),
    ('alternative corporate officer',r'ταμιευοντος.{0,30}συναγωνιστ|οικονομουντος.{0,30}συναγωνιστ',False),
    ('Arsinoe dative',r'\bαρσινοηι\s+φιλαδελφωι',False),
    ('common synnaoi wording',r'σαραπιδ[α-ω]*.{0,40}συνναοι[α-ω]*\s+θεοι',False),
    ('article after Aphrodite',r'αφροδιτη[α-ω]*\s+και\s+τοις\s+συνναοι[α-ω]*',False),
    ('synnaoi with article',r'σαραπιδ[α-ω]*.{0,40}και\s+τοις\s+συνναοι[α-ω]*\s+θεοι',False),
    ('synnaoi without article',r'σαραπιδ[α-ω]*.{0,40}και\s+συνναοι[α-ω]*\s+θεοι',False),
    ('Kafizin wider association',r'κοιν[οω]ν[α-ω]*\s+ανδροκλ[α-ω]*|ανδροκλ[α-ω]*\s+κοιν[οω]ν[α-ω]*',True),
]
for lab,p,cy in Q:
 out=[]
 for x in (C if cy else D):
  t=re.sub(r'[\[\](){}]','',x['text'])
  m=re.search(p,t)
  if m: out.append((x['id'],x.get('metadata',''),t[max(0,m.start()-15):m.end()+28]))
 print('\n###',lab,len(out));print(*out[:20],sep='\n')
