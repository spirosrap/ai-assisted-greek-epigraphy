#!/usr/bin/env python3
"""Twenty Aeolian/Mysian damaged inscriptions; normalized exact context retrieval, not diplomatic transcription."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub'] in ('Aeolis','Mysia Kaikos, Pergamon','Mysia','Mysia Upper Kaikos / Lydia')]
Q=[
(268220,'Tiberius earthquake twelve cities',r'κτιστη[α-ω]+\s+ενι\s+καιρω.{0,30}δωδεκα\s+πολεων',0),
(268220,'Julian ancestry',r'θεου\s+σεβαστου\s+υιο[α-ω]*\s+θεου\s+ιουλιου',1),
(268223,'Servilius Isauricus',r'σερουιλι[α-ω]+.{0,30}ισαυρικ[α-ω]+',0),
(268223,'governor restoration',r'ανθυπατ[α-ω]+\s+αποκατεστ[α-ω]+',1),
(268222,'Pythes Lysagoras',r'πυθε[α-ω]+\s+λυσαγορ[α-ω]+',1),
(268222,'Dionysus beneficent will',r'διονυσιω\s+τω\s+ονασιμω',0),
(268240,'Aigai archive',r'αιγαις\s+αρχειον',0),
(268240,'Roman treasury fine',r'αιραριον\s+δημου\s+ρωμαιων',0),
(268255,'Metellus Crete',r'καικιλι[α-ω]+\s+μετελλ[α-ω]+.{0,30}κρητ[α-ω]+',0),
(268255,'entrusted general',r'ενεχειρισεν.{0,30}ηγωι',1),
(268276,'Kyme proxeny Anaxilaos',r'αναξιλαω',1),
(268276,'honors local formula',r'δικαις\s+προδικοις\s+και\s+οττι\s+κε',0),
(268289,'Appuleius Varilla',r'απποληι[α-ω]+.{0,55}ουαριλλ[α-ω]+',0),
(268289,'Quinctilia wife',r'κοινκτιλι[α-ω]+.{0,65}γυναικ[α-ω]+',0),
(268328,'Asklepiodora Apoll-',r'ασκληπιοδωρ[α-ω]+\s+απ[οω]λλ[α-ω]*',1),
(268328,'Asklepiodora local',r'ασκληπιοδωρα',1),
(268376,'Athenion sculptor',r'αθηνιων\s+επο[ιηε][εηι]',0),
(268376,'Menophila cult',r'μηνοφιλα\s+ιερεις',0),
(268762,'Menodoros Par(m)eneites',r'μηνοδωρ[α-ω]+.{0,40}παρμενειτ[α-ω]+',0),
(268762,'bequest gerousia',r'απολιπον[α-ω]+\s+κατα\s+διαθηκην\s+τη\s+γερουσια',0),
(303046,'Saturninus mining procurator',r'σατορνιν[α-ω]+.{0,150}μεταλλων',0),
(303046,'paper procurator',r'χαρταρεας\s+εν\s+αλεξανδρεια',0),
(303055,'Flavius Asklepiades',r'φλ[. ]+ασκληπιαδ[α-ω]+',1),
(303055,'priest sons',r'των\s+υων\s+φλ',1),
(288605,'Cornelius Niger',r'κορνηλι[α-ω]+\s+νιγερ',1),
(288605,'Cyzicene imperial games',r'ιερησατο\s+καισαρος\s+και\s+επετελεσε\s+τους\s+αγωνας',0),
(289486,'Aelia Eutychia and Onesimos',r'ευτυχια.{0,30}ονησιμω',1),
(289486,'farm tomb provision',r'μεταπτωσιν\s+εσται\s+ο\s+αγρος',0),
(303033,'Claudius Paullinus',r'κλαυδι[α-ω]+\s+παυλειν[α-ω]+',0),
(303033,'Antioch colony philosopher',r'φιλοσοφ[α-ω]+\s+αντιοχε[α-ω]+\s+της\s+κολωνειας',0),
(301594,'Temnos and Pergamon mutual taxation',r'ταμνιτ[α-ω]+.{0,50}περγαμ[α-ω]+',1),
(301594,'reverse reciprocal taxes',r'περγαμ[α-ω]+\s+εν\s+ταμνω',1),
(289666,'Myrine Syrian',r'μυρινης\s+γενει\s+συρας',0),
(289666,'liberation spouse',r'ανδρι\s+αυτης.{0,15}απελευθερω',1),
(303112,'P Aelius Nikon',r'αιλι[α-ω]+.{0,18}νεικων[α-ω]*',1),
(303112,'Asklepios dedication Nikon',r'ασκληπι[α-ω]+\s+σωτηρι.{0,60}νεικων[α-ω]*',1),
(316646,'Iulius Sextus prophy(l)ax',r'ιουλι[α-ω]+\s+σεξτον.{0,22}προφυλακα',0),
(316646,'Sextus Julius patronymic',r'σεξτ[α-ω]+\s+ιουλι[α-ω]+',1),
(288494,'Claudius Alus imperial freedman',r'κλαυδι[α-ω]+\s+σεβαστου\s+απελευθερ[α-ω]+\s+αλυ[α-ω]+',0),
(288494,'Artemis Baiane',r'αρτεμιδ[α-ω]+\s+σεβαστη\s+βαιιανη',0),
]
print('Regional records',len(R))
for uid,label,pat,local in Q:
 hits=[]
 for a in R if local else D:
  s=re.sub(r'[\[\](){}]','',a['text']);m=re.search(pat,s)
  if m:hits.append((a['id'],s[max(0,m.start()-15):m.end()+25]))
 print(uid,label,len(hits),hits[:20])
