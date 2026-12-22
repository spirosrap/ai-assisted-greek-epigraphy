#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Twenty Pontic/Paphlagonian uncertain inscription tests; normalized retrieval, not diplomatic readings."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub']=='Pontus and Paphlagonia']
Q=[
(265923,'Pharnakes spouse',r'φαρνακ[α-ω]+',1),
(265923,'married wife formula',r'κουριδι[α-ω]+\s+εμης\s+γυνεκος',0),
(265868,'Plancius Piso',r'πλανκι[α-ω]+\s+πεισων[α-ω]*',0),
(265868,'Seilius Lepidus',r'σειλι[α-ω]+\s+λεπιδ[α-ω]+',0),
(265707,'Corbulo Longus lineage',r'κορβουλων[α-ω]+\s+του\s+στατιου\s+λογγου',0),
(265707,'Leontinus alias Longus',r'λεοντειν[α-ω]+\s+τον\s+και\s+λογγον',1),
(265908,'Luppa Theodoros',r'λουππα.{0,30}θεοδωρ[α-ω]+',0),
(265908,'buried by own mother',r'ταφησα\s+γλυκερων\s+υπο\s+χιρων',0),
(265699,'paternal promise stoa',r'στοαν\s+εκ\s+της\s+πατρωας\s+επαγγελιας',0),
(265699,'own promise workshops',r'εργαστηρια\s+εξ\s+ιδιας\s+επαγγελιας',0),
(312415,'Pompeius centurion',r'πομπηι[α-ω]+\s+εξ\s+εκατονταρχιας',0),
(312415,'Sinope fine',r'κολωνεια\s+σινωπη\s+πεντακισχειλ[α-ω]+',1),
(265702,'Messaleinos archons',r'μεσσαλειν[α-ω]+',1),
(265702,'imperial ancestry Marcus',r'θεου\s+αντωνεινου\s+υιω\s+θεου\s+αδριανου',0),
(265515,'Vibius Gallus',r'ουειβι[α-ω]+\s+γαλλ[α-ω]+',0),
(265515,'coronae military awards',r'στεφανοις\s+πυργωτοις',0),
(312400,'Antix- athletic name',r'αντιξ[α-ω]+',1),
(312400,'Olympian Pythian list',r'ολυμπ[α-ω]+.{0,60}πυθι[α-ω]+',1),
(265701,'Sedatius Severianus',r'σηδατι[α-ω]+\s+σεουηριαν[α-ω]+',0),
(265701,'Flavius archon',r'περι\s+φλαουι[α-ω]+.{0,24}αρχοντων',1),
(265926,'Hermes wife Basil(e)ia',r'ερμης\s+τη\s+συνβιω',1),
(265926,'sterility curse',r'μη\s+γη\s+μη\s+θαλασ[α-ω]*\s+καρπους',0),
(265411,'Tib Claud Lepidus',r'τιβερι[α-ω]+\s+κλαυδι[α-ω]+\s+λεπιδ[α-ω]+',0),
(265411,'Rome embassy of Pontarch',r'αρχιερε[α-ω]+\s+του\s+ποντου.{0,90}ρωμης',1),
(266044,'Zeus Stratios founder',r'διι\s+στρατιω',1),
(266044,'Pomponius Candidus',r'πομπωνι[α-ω]+.{0,20}κανδιδ[α-ω]+',0),
(265612,'Alexander Philopator',r'αλεξανδρ[α-ω]+\s+φιλοπατορ[α-ω]+',1),
(265612,'wife Basilike',r'αλοχος\s+βασιλικ[α-ω]+',0),
(265406,'Titus Julius Aquila',r'τιτ[α-ω]+\s+ιουλ[α-ω]+\s+ακυλα[α-ω]*',0),
(265406,'New Aquila honor',r'νεον\s+ακυλαν',0),
(312467,'Sossios Komanon',r'κομανων\s+σοσσι[α-ω]+',0),
(312467,'Nestor son praise',r'νεστορ[α-ω]+\s+αρχεγονου',0),
(312301,'Epidemos Epielpos official',r'επι[δ]ημ[α-ω]+\s+του\s+επιελπ[α-ω]+',1),
(312301,'Lamachos Rhegion patronymic',r'λαμαχ[α-ω]+\s+ορ[α-ω]*',1),
(312466,'Rheipane next to Sarapis',r'ρειπαν[α-ω]+\s+καθαροιο\s+σαραπιδος',0),
(312466,'Amisos liberty',r'ελευθερι[α-ω]+\s+αμισοιο',0),
(265400,'Gaius Julius Aquila road',r'ακυιλ[α-ω]+\s+επαρχ[α-ω]+',1),
(265400,'consular pair',r'γαβεινι[α-ω]+\s+σεκου[α-ω]+',0),
(265621,'legion Cyrenaica senator',r'χιλιαρχ[α-ω]+\s+πλατυσημ[α-ω]+\s+λεγιων[α-ω]+\s+κυρηναικ[α-ω]+',0),
(265621,'Cornelia patronymic',r'κλαυδι[α-ω]+.{0,40}κορνηλι[α-ω]+',1),
]
print('Regional records',len(R))
for uid,label,pat,local in Q:
 hits=[]
 for a in R if local else D:
  s=re.sub(r'[\[\](){}]','',a['text']); m=re.search(pat,s)
  if m: hits.append((a['id'],s[max(0,m.start()-15):m.end()+25]))
 print(uid,label,len(hits),hits[:24])
