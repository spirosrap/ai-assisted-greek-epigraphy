#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact normalized contextual tests, not diplomatic readings."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub'] in ('Mysia', 'Mysia Kaikos, Pergamon')]
Q=[(303052, 'Archias son of Asklepiades hereditary priest', 'αρχιαν\\s+ασκληπιαδου', 'δια\\s+γενους\\s+ιερεα\\s+του\\s+ασκληπιου'),
 (302159,
  'Diogenes daughter priestess Myrto and Moschion',
  'διογενους\\s+θυγατερα\\s+και\\s+μυρτους',
  'μοσχιον.{0,40}νικηφορου\\s+αθηνας'),
 (301914, 'Archias hereditary priest and decree', 'αρχιαν\\s+τον\\s+δια\\s+γενους\\s+ιερεα', 'αρχιαν\\s+τον\\s+ιερεα\\s+ασκληπιου'),
 (302158, 'Metrodora priestess of Athena', 'μητροδωραν\\s+θυγατερα', 'μητροδωρας\\s+αρετην'),
 (302148, 'Mother -pia of Cornelius philosopher', 'κορνηλιου\\s+του\\s+φιλοσοφου', 'ιερειαν\\s+μητρος\\s+της\\s+βασιλειας'),
 (302176,
  'Priestess daughter of Flavia high priestess',
  'φλαουιας.{0,30}αρχιερειας\\s+ασιας',
  'γενομενην\\s+της\\s+νικηφορου\\s+και\\s+πολιαδος\\s+αθηνας'),
 (303042,
  'T Claudius Nikomedes son of Nikomedes',
  'κλαυδι[α-ω]+\\s+νικομηδ[α-ω]+\\s+υιον\\s+νικομηδ[α-ω]+',
  'στρατηγων\\s+των\\s+περι.{0,25}κλαυδιαν[α-ω]+'),
 (301977,
  'Gymnasiarch Menophilos and Asklepiodoros',
  'μηνοφιλου\\s+υπογυμνασιαρχ[α-ω]+',
  'ασκληπιοδωρου\\s+του\\s+ασκληπιοδωρου\\s+ερμει'),
 (302263, 'Aulus Julius Aneiketos and grandmother Onesime', 'αυλος\\s+ιουλιος\\s+ανεικητος', 'μαμμηι\\s+ονησιμηι'),
 (316996, 'Demetrios Diogenes honor mother Philotera', 'δημητριος\\s+διογενης\\s+οι\\s+υιοι', 'φιλωτεραν\\s+τημ\\s+μητερα'),
 (316346, 'Sarcophagus, -dora and brother', 'ανδρι\\s+κλ.{0,30}δωρα\\s+και\\s+ο\\s+αδελφος', 'υποσοριον\\s+και\\s+την\\s+εκβασμωσιν'),
 (316625,
  'Diodoros son of Herois archpriest Nikephoria',
  'διοδωρον\\s+ηρωιδο[α-ω]+\\s+πας\\s+παρον',
  'γυμνασιαρχ[α-ω]+\\s+εν\\s+τοις\\s+εννεακαιεικοστοις'),
 (302056, 'Trajan and Otacilius Senekion magistrates', 'οτακιλιου\\s+σενεκιωνος', 'αλβεινιου\\s+βασσου\\s+σεμπρωνιανου'),
 (288378, 'Doctor Menodoros/Otakilios and daughter Glykonis', 'απολλωνιδου\\s+του\\s+και\\s+οτακιλιου', 'γλυκωνιδι\\s+τη\\s+θυγατρι'),
 (302184, 'Claudia Alkimilla wife of Celer', 'κλαυδιαν.{0,40}αλκιμιλλαν', 'κελερος\\s+του\\s+αρχιερεως'),
 (302147,
  'Phila daughter of Menandros priestess of Meter Basileia',
  'φιλαν\\s+μενανδρου\\s+την\\s+ιερειαν',
  'μητρος\\s+της\\s+βασιλειας'),
 (289744, 'Menophanes and Dellia Antonia daughter Apphia', 'μηνοφανης\\s+και\\s+δελλια\\s+αντωνια', 'θυγατερα\\s+απφιαν'),
 (289584, 'Aurelius Onesimos/ Alexandros Zeus Kersoullos', 'ονησιμος\\s+φιλωνος', 'διος\\s+κερσουλλου'),
 (289475, 'Two Stratonikes, mother/daughter(?) grave', 'στρατονικη\\s+μητροδωρου', 'στρατονικη\\s+ασκληπιονος'),
 (289759, 'Meidias son of Germanos and wife Apphia, Zeus Pandemos', 'μειδιας\\s+γερμανου', 'κλεανδρου\\s+και\\s+δημοσθενους')]
Q.append((302263, 'Aulus Aneiketos case-spanning control', r'αυλ[οω][σςν]?\s+ιουλι[οω][σςν]?\s+ανεικητ[οω][σςν]?', r'γαι[οω][σςν]?\s+ιουλι[οω][σςν]?\s+ανεικητ[οω][σςν]?'))
print('Regional records',len(R))
S=[(a,re.sub(r'[\[\](){}]','',a['text'])) for a in D]
for uid,label,p1,p2 in Q:
 for pat in (p1,p2):
  hits=[]
  for a,s in S:
   m=re.search(pat,s)
   if m:hits.append((a['id'],a['region_sub'],s[max(0,m.start()-10):m.end()+18]))
  print(uid,label,pat,len(hits),hits[:16])
