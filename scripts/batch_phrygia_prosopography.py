#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Twenty damaged inscriptions: constrained exact-context query (normalized, not diplomatic)."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub'] in ('Phrygia',)]
Q=[(269710, 'Papias of Hierapolis, Stratonike and Eutychis', 'παπια[α-ω]*.{0,100}στρατονεικην', 'καταγραφομεν\\s+στρατονεικην'), (269089, 'Atia and Timotheos poetic epitaph', 'ατια.{0,80}τιμοθε[α-ω]+', 'θυγατηρ\\s+και\\s+αμμιας'), (271759, 'Aurelius Herakleides/Alexandros grave', 'αυρηλι[α-ω]+\\s+ηρακλειδ[α-ω]+.{0,100}αλεξανδρ[α-ω]+', 'γυνη\\s+αυτου\\s+αυρηλια\\s+αλεξανδρα'), (268793, 'Podistapodion Hierapolite and Chrys- spouse', 'ποδισσταποδιων', 'σοροις\\s+δυσιν\\s+και\\s+τω\\s+μεικρω'), (268963, 'Domnos husband and child names', 'δομνω\\s+τω\\s+ανδρι', 'τεκνοις\\s+δομνω'), (270122, 'Servenius Cornutus, twelve tribes of Akmoneia', 'σερουηνι[α-ω]+.{0,40}κορνουτ[α-ω]+', 'ακμωνεων\\s+δωδεκα\\s+φυλαι'), (271002, 'Apphion Petronius and spouse son of Alexander', 'απφιον\\s+πετρωνιου', 'ευμενεων\\s+βουλην'), (269659, 'Aelius Telesphoros priest of Zeus Eurydamenos', 'αιλι[α-ω]+\\s+τελεσφορ[α-ω]+', 'δειος\\s+ευρυδαμην[α-ω]+'), (271176, 'Iuventianus, Philippos Severianus religious group', 'ιουβεντιαν[α-ω]+.{0,40}φιλιππ[α-ω]+\\s+σεβηριαν[α-ω]+', 'συν\\s+τοις\\s+θιασωταις'), (268816, 'Aurelia Ammia sarcophagus fine', 'αυρηλιας\\s+αμμιας', 'προστιμον\\s+τω\\s+ταμιω\\s+δισχιλια\\s+πεντακοσια'), (273195, 'Gaius Julius soldier and Phoibe', 'ιουλι[α-ω]+.{0,50}ουετραν[α-ω]+.{0,30}κυρηναικ[α-ω]+', 'συνβιω\\s+φοιβ[α-ω]+'), (272062, 'Kallimorphos of Thyateira', 'καλλιμορφ[α-ω]+.{0,35}θυατειρην[α-ω]+', 'καλλιμορφος\\s+ο\\s+καλος'), (271219, 'Isaiah 60 quotation Jerusalem', 'φωτειζου\\s+φωτειζου\\s+ιερουσαλημ', 'βασιλεις\\s+τω\\s+φωτι\\s+σου'), (269696, 'DouImos alias Artemon son of Alexander', 'δουλος\\s+ο\\s+κε\\s+αρτεμων', 'κυρια\\s+δουλου'), (271998, 'Gargilius Antiquus dedication of gymnasium', 'γαργιλι[α-ω]+\\s+αντεικ[α-ω]+', 'καθιερωσαν\\s+το\\s+γυμνασιον'), (269721, 'Apellas of Motella and Bas(i)lis confession', 'απελλ[α-ω]+.{0,40}μοτελλην[α-ω]+', 'γυνεκος\\s+βασιλιδος'), (270933, 'Zenodotos consecrates Bianor', 'ζηνοδοτ[α-ω]+.{0,100}βιανορ[α-ω]+', 'επε?νκαλε[α-ω]+\\s+θησει\\s+εις\\s+τον\\s+φισκον'), (271422, 'Tertias mother and Menophantos', 'τερτιας\\s+η\\s+μητηρ', 'μηνοφαντω\\s+και\\s+αμμια'), (269457, 'Alexander Ammias and Ostilia spouse sister(s)', 'αλεξανδρ[α-ω]+\\s+αμμιας', 'οστιλιας\\s+γυναικαδελφ[α-ω]+'), (270106, 'Polyneikes priest Severus Alexander', 'πολυνεικης\\s+πολυνεικους', 'βωμον\\s+συν\\s+πασι\\s+τοις\\s+περιφερομενοις\\s+κιοσι')]
Q.append((270933, 'Independent Zenodotos/Meltine couple', r'ζηνοδοτ[α-ω]+.{0,90}μελτιν[α-ω]+', r'μελτιν[α-ω]+\s+και\s+ρουφειν[α-ω]+'))
print('Regional records',len(R))
for uid,label,p1,p2 in Q:
 for p in (p1,p2):
  hits=[]
  for a in D:
   s=re.sub(r'[\[\](){}]','',a['text']);m=re.search(p,s)
   if m:hits.append((a['id'],a['region_sub'],s[max(0,m.start()-10):m.end()+18]))
  print(uid,label,p,len(hits),hits[:25])
