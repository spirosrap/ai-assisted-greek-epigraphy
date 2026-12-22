#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Constraint tests on 20 Roman/Latium/Aquileia Greek damaged records."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub']=='Italy, incl. Magna Graecia' and re.search(r'Roma(?:\b|:)|Lanuvium|Ardea|Portus|Aquileia',x.get('metadata',''))]
Q=[
(178699,'Jewish peace formula',r'εν\s+ειρηνη\s+η\s+κοιμησις\s+σου',1),
(178699,'Claudios name and office',r'κλαυδιος.{0,40}πατηρ',1),
(141434,'metrical father phrase',r'πατερων\s+πατερας',0),
(141434,'last gifts',r'λοισθια\s+δωρα',0),
(329730,'Veleda',r'βεληδ[α-ω]+',0),
(329730,'Rhine dwellers',r'ρηνοποτ[α-ω]+',0),
(188437,'weeping parents',r'πανδακρυτ[α-ω]+\s+γονε[α-ω]+',0),
(188437,'Myron parents',r'μυρων.{0,35}γονει[α-ω]*',1),
(187664,'Severus Arabicus Adiabenicus',r'αραβικ[α-ω]+.{0,40}αδιαβηνικ[α-ω]+',0),
(187664,'Septimius benefactor',r'σεουηρ[α-ω]+.{0,90}σωτηρα\s+και\s+ευεργετην',1),
(188543,'Bassus Pomponius',r'πομπωνι[α-ω]+\s+βασσ[α-ω]+',0),
(188543,'corrector Italy',r'επανορθωτ[α-ω]*\s+παση[ς]?\s+ιταλιας',0),
(187670,'Laodicea titles',r'λαοδικε[α-ω]+\s+των\s+προς\s+τω\s+λυκω\s+νεωκορ[α-ω]+',0),
(187670,'Rhodon and Kollegas',r'αντιπατρ[α-ω]+\s+ροδων[α-ω]*|αντιπατρ[α-ω]+\s+κολληγ[α-ω]+',0),
(189139,'Tantalos lament',r'τανταλ[α-ω]+\s+κολαζ[α-ω]+',0),
(189139,'children wealth',r'περι\s+τεκνα\s+πλουσι[α-ω]+',0),
(175807,'husband and children sorrow',r'ανδρι\s+τε\s+και\s+τοκεε[α-ω]+',0),
(175807,'Zenaïs Maximos',r'ιουλια\s+ζηναιδ[α-ω]+|ιουλιος\s+μαξιμος',1),
(187717,'station of Tralles',r'στατιων[α-ω]+.{0,45}τραλλιαν[α-ω]+',0),
(187717,'Galene benefactor',r'γαληνη\s+απο\s+θεμελιων',0),
(187702,'Faustos host of Rome',r'φαυστ[α-ω]+.{0,35}ξ(ε|ει)νοδοκ[α-ω]+',0),
(187702,'Faustos hunting',r'θηρομαχ[α-ω]+',1),
(188974,'Satyros fidelity',r'πιστιν\s+ορας\s+σατυροιο',0),
(188974,'house of masters',r'οικον\s+δεσποτεων',0),
(332249,'double Straton and Numenios',r'νουμηνι[α-ω]+\s+του\s+νουμηνι[α-ω]+\s+στρατων[α-ω]+\s+του\s+στρατων[α-ω]+',0),
(332249,'Seleucia city titulature',r'σελευκε[α-ω]+\s+εν\s+πειεριαι',0),
(188845,'Tarsian Hermokrates',r'ερμοκρατ[α-ω]+.{0,50}ταρσ[α-ω]*',0),
(188845,'servant of Muses formula',r'μουσαων\s+θεραπων',0),
(334086,'Arabian Chababa',r'χαβαβ[α-ω]+',0),
(334086,'infant mother Thamare',r'θαμαρ[α-ω]+',0),
(178553,'Jewish rest with just',r'μετα\s+των\s+δικαιων\s+η\s+κοιμησις\s+σου',0),
(178553,'Zotikos archon',r'ζωτικος\s+αρχων',1),
(189025,'four years metaphor',r'κυκλους\s+πισυρων\s+λυκαβαντων',0),
(189025,'six lunar cycles',r'μηνης\s+ιερης\s+εξ',0),
(188060,'Felix centenarius',r'αυρηλι[α-ω]+\s+φηλικ[α-ω]+.{0,60}κεντηναρι[α-ω]+',0),
(188060,'trophon sexagenarius',r'σεξαγηναρι[α-ω]+.{0,25}τροφ[α-ω]*',0),
(189319,'Pactumeius Nikostratos',r'πακτουμει[α-ω]+\s+νικοστρατ[α-ω]+',0),
(189319,'exceptions in tomb prohibition',r'πλην\s+του\s+εμου\s+η',0),
(330862,'Apamene village formula',r'ορων\s+απαμεων',0),
(330862,'Thalasios ethnic',r'θαλασι[α-ω]+.{0,60}συρ[α-ω]+',0),
]
Q += [
(188060,'administrative salaries',r'κεντηναρι[α-ω]+\s+δουκηναρι[α-ω]+|σεξαγηναρι[α-ω]+',1),
(188060,'procurator of nourishment',r'τροφ[α-ω]+.{0,20}επιτροπ[α-ω]+|επιτροπ[α-ω]+.{0,20}τροφ[α-ω]+',0),
(189319,'relative restrictions',r'πλην\s+του\s+εμου|εκτος\s+του\s+ιδιου\s+γενους',0),
(330862,'M initial Apamean villages',r'κωμης\s+μ[α-ω]+\s+ορων\s+απαμεων',0),
(188845,'logoi cashier',r'λογοις\s+ταμιει[α-ω]+',0),
(178553,'other Augusta congregation',r'ζωτικος\s+αρχων\s+αυγουστησιων',1),
]
print('Roman diaspora regional records',len(R))
for uid,label,pattern,local in Q:
 hits=[]
 for a in R if local else D:
  s=re.sub(r'[\[\](){}]','',a['text']); m=re.search(pattern,s)
  if m: hits.append((a['id'],s[max(0,m.start()-15):m.end()+25]))
 print(uid,label,len(hits),hits[:24])
