#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Search twenty damaged Bithynian inscriptions. Matches are editorial text, not visible letters."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub']=='Bithynia']
Q=[
(279067,'Arbila village',r'αρβιλ[α-ω]+',1),
(279067,'gift sarcophagus',r'χαρισθεισαν\s+πυελον',1),
(279073,'child burial exception',r'επειξ[α-ω]+\s+τεκν[α-ω]+\s+ημων',1),
(279073,'Maximiana spouse',r'μαξιμιαν[α-ω]+.{0,40}συνβιω',1),
(277667,'Tatian athlete',r'τατιανος\s+μητροφ[α-ω]+',0),
(277667,'-laia games boys dolichos',r'\b[α-ω]*λαια\s+παιδων\s+δολιχον',0),
(277667,'Kyzikos Hadrian Olympia',r'κυζικ[α-ω]+\s+αδριαν[α-ω]+\s+ολυμπι[α-ω]+',0),
(277841,'distribution to gerousiasts',r'διαδοσεως\s+εκαστω\s+γερουσιαστ[α-ω]+',0),
(277841,'Onesimos son of Onesimos',r'ονησιμ[α-ω]+\s+ονησιμου',1),
(279075,'palace mortality formula',r'κοινος\s+(?:εστιν\s+)?ο\s+θανατος\s+πασιν',1),
(279075,'palatini cycle',r'παλατινων.{0,50}κυκλευσ[α-ω]+',0),
(278237,'eleven children verse',r'ενδεκα\s+ποιησασα\s+τεκν[α-ω]*',0),
(278237,'wife chaste bed',r'ουκ\s+εμιανα\s+λεχος|ουδ\s+υβρισα\s+λεκτρον',0),
(280028,'freedman of Stratocles',r'στρατοκλε[α-ω]+[\s\S]{0,25}βειθυνιαρχ[α-ω]+',1),
(280028,'army tomb fine',r'κατα\s+τοπον\s+στρατιωτ[α-ω]+',0),
(277649,'Malinon Phrygia',r'μαλιν[α-ω]+',0),
(277649,'apothecary',r'αποθ[α-ω]+\s+υιος',0),
(278220,'Gerullane daughter Ptolemaios',r'γερυλλαν[α-ω]+\s+πτολεμαιου',1),
(278220,'inalienable monument',r'μνημειον\s+κατεσκευ[α-ω]+.{0,45}ανεξοδιαστον',1),
(278044,'Attia philosopher',r'αττια\s+φιλοσοφισσα',0),
(278044,'parents greeting verse',r'ιλαθι\s+σοις\s+γενετα[α-ω]+|ειλαθι\s+σοις\s+γενετα[α-ω]+',0),
(278291,'Diomedes Zeus honor',r'διομηδ[α-ω]+.{0,25}κυδος\s+εδωκε',0),
(278291,'formula Zeus gave glory',r'ζευς\s+κυδος\s+εδωκε',0),
(278737,'Apollo with cult community',r'θεω\s+επηκοω\s+τω\s+δημω|δημω\s+απολλωνι',1),
(278737,'Tumainon community',r'τουμ[α-ω]+',1),
(279991,'life-long councillor logistes',r'κοινοβουλ[α-ω]+.{0,25}λογιστ[α-ω]+',0),
(279991,'greatest archon agora',r'αρξαντα\s+την\s+μεγιστην\s+αρχην',1),
(279239,'Twelve gods sanctuary',r'των\s+θεων\s+των\s+δυωδεκα',0),
(279239,'sacrificial hides and thighs',r'δερματα\s+και\s+τας\s+κωλεας',0),
(277686,'tetrapolis title',r'τετρακομι[α-ω]+',1),
(277686,'oenoposiarch',r'οινοποσιαρχ[α-ω]+',0),
(277693,'Naso roads',r'αντωνι[α-ω]+\s+νασων[α-ω]+',0),
(277693,'road repaired triad',r'οδους\s+επεσκευασαν',0),
(279325,'Gigigisoron village',r'γιγιγισορ[α-ω]+',0),
(279325,'Chrysomilla',r'χρυσομιλλ[α-ω]+',0),
(278832,'Trajan damaged road',r'κατεφθαρμενην\s+την\s+οδον',0),
(278832,'road from Nikomedeia',r'απο\s+νικομηδειας',1),
(279092,'Rakela village',r'ρακηλαν[α-ω]+',1),
(279092,'heir son -ixenos',r'κληρονομω\s+μου',1),
(278825,'Hadrian address',r'νεικομηδεων\s+τοις\s+αρχουσι',1),
(278825,'civic valor in decree',r'ευανδρει[α-ω]+\s+υμων',0),
]
Q += [
(277667,'Balbilleia vowel spelling',r'βαλβιλλ[α-ω]+',0),
(280028,'peace-keeping correction',r'ειρηνην\s+πρασ[α-ω]+',0),
(279991,'exact joint offices',r'κοινοβουλον\s+δια\s+βιου\s+αρξαντα',1),
(278737,'toponym as standalone word',r'\bτουμα[α-ω]+',1),
(279092,'heir ending',r'\b[α-ω]*ιχην[α-ω]+',1),
(278291,'local Diomedes persons',r'\bδιομηδ[α-ω]+',1),
]
print('Bithynia records',len(R))
for uid,label,pattern,local in Q:
 hits=[]
 for a in R if local else D:
  s=re.sub(r'[\[\](){}]','',a['text']); m=re.search(pattern,s)
  if m: hits.append((a['id'],s[max(0,m.start()-15):m.end()+25]))
 print(uid,label,len(hits),hits[:28])
