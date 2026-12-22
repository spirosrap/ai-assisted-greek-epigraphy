#!/usr/bin/env python3
"""Reproduce the Levantine inscription lexical tests. Flattened editorial brackets, records not stones."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x.get('region_sub') in ['Syria and Phoenicia','Arabia','Palaestina','Arabian Peninsula']]
print(len(R))
Q=[
(320258,'periodeutes',r'κωσμ[α-ω]*.{0,25}περιοδευτ[α-ω]*',True),
(320258,'bishop Photinos',r'επισκοπ[α-ω]*\s+ημων\s+φωτιν[α-ω]*',True),
(320265,'archidiacon Julian',r'ιουλιαν[α-ω]*\s+αρχιδιακ[α-ω]*',True),
(320265,'priest Samakon',r'σαμακων[α-ω]*',False),
(305804,'Lycurgos dedication',r'θεωι?\s+λυκουργ[α-ω]*',True),
(305804,'veteran legio',r'ουετραν[α-ω]*\s+απο\s+λεγ[α-ω]*',True),
(314610,'Charax caravan',r'χαρακ[α-ω]*.{0,25}συνοδι[α-ω]*|συνοδι[α-ω]*.{0,40}χαρακ[α-ω]*',True),
(314610,'Zabdeath son Zabdelas',r'ζαβδεαθ[α-ω]*\s+ζαβδελ[α-ω]*',True),
(320188,'gave spirit',r'εδωκεν\s+το\s+πνευμα\s+τω\s+θεω',False),
(320188,'saw grandchildren',r'ειδων\s+υιους\s+υιων',False),
(304980,'Sebaste peace',r'υπερ\s+της\s+σεβαστης\s+ειρηνης',True),
(304980,'Xerxes Chaireos',r'ξερξ[α-ω]*\s+χαιρε[α-ω]*',True),
(321916,'mosaic basilica',r'εψιφισεν\s+την\s+βασιλικην',True),
(321916,'all belongings',r'παντων\s+των\s+αυτου\s+υπαρχοντων',True),
(246191,'foundation of Arabia',r'καταστασεως\s+της\s+επαρχιας\s+αραβιας',True),
(246191,'bishop double epithet',r'ευσεβεστατου\s+και\s+αγιωτατου\s+επισκοπου',True),
(319520,'mosaic ornate',r'δαψιλει\s+ψηφωσει',False),
(319520,'priest and caretaker',r'πρεσβυτερ[α-ω]*\s+και\s+παραμον[α-ω]*',True),
(246193,'gate psalm',r'αυτη\s+η\s+πυλη\s+του\s+κυριου',False),
(246193,'Jacob psalm',r'αγαπα\s+κυριος\s+τας\s+πυλας',False),
(243997,'Trinity formula',r'εν\s+ονοματι\s+πατρος\s+και\s+υιου\s+και\s+αγιου\s+πνευματος',True),
(243997,'Makedonios notary',r'μακεδονι[α-ω]*.{0,45}νοταρι[α-ω]*',True),
(319339,'Zeus saviour priests',r'διος\s+ολυμπιου\s+και\s+θεων\s+σωτηρων',False),
(319339,'hieromnemon surname',r'ιερομνημ[α-ω]*\s+διοδοτ[α-ω]*',False),
(321842,'well in well',r'λακκος\s+εν\s+λακκω',False),
(321842,'laborers',r'(?:προσενεγκοντων|καρποφορησαντων)\s+και\s+κοπωθεντων',True),
(304931,'Mucianos brother',r'μουκιαν[α-ω]*\s+αδελφ[α-ω]*',True),
(304931,'sons grandsons',r'υιων\s+και\s+υιωνων\s+και\s+εγγονων',True),
(321520,'archon of Mesene',r'αρχοντα\s+μαισην[α-ω]*',False),
(321520,'Palmyrene merchants Charax',r'ενπορ[α-ω]*\s+παλμυρην[α-ω]*.{0,20}χαρακ[α-ω]*',True),
(322238,'Basilica Ares',r'βασιλικ[α-ω]*\s+αρεως',False),
(322238,'Malchos Mokimos',r'μαλχ[α-ω]*\s+μοκιμ[α-ω]*',True),
(245697,'curtain construction',r'κορτιν[α-ω]*\s+εκ\s+θεμελιων',False),
(245697,'Justinian construction',r'ιουστινιαν[α-ω]*.{0,50}μητροπολιτ[α-ω]*',True),
(246155,'tomb term',r'ταφειμα',False),
(246155,'sacred boundary',r'ιερον\s+τερμα',False),
(245692,'Bostra imperial generosity',r'φιλοχριστ[α-ω]*.{0,35}δεσποτ[α-ω]*.{0,45}ιουστινι[α-ω]*',True),
(245692,'John Procopius',r'ιωανν[α-ω]*.{0,100}προκοπι[α-ω]*',True),
(305128,'race events',r'διαυλον\s+και\s+οπλιτ[α-ω]*',False),
(305128,'Alexandrian Hadrian',r'αλεξανδρευς\s+αδριαν[α-ω]*',False)]
Q += [
(320258,'regional periodeutes',r'περιοδευτ[α-ω]*',True),
(320258,'Photinos stem',r'φωτιν[α-ω]*',True),
(320188,'spirit to God',r'\bπνευμα\s+τωι?\s+θεωι?\b',False),
(246191,'province establishment',r'καταστασεως\s+της\s+επαρχιας',True),
(321916,'mosaic verb',r'εψ[ιη]φισεν\s+την\s+[α-ω]+',True),
(245697,'curtain word',r'κορτιν[α-ω]*',False),
(321842,'alternatives broad',r'καρποφορ[α-ω]*.{0,35}κοπωθ[α-ω]*|προσενεγκ[α-ω]*.{0,35}κοπωθ[α-ω]*',True),
]
for id,lab,p,reg in Q:
 out=[]
 for x in (R if reg else D):
  t=re.sub(r'[\[\](){}]','',x['text']);m=re.search(p,t)
  if m: out.append((x['id'],x.get('metadata',''),t[max(0,m.start()-16):m.end()+25]))
 print('\n###',id,lab,len(out)); print(*out[:16],sep='\n')
