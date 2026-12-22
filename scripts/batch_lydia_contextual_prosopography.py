#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact normalized contextual retrieval; conjectural letters remain conjectural."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub']=='Lydia']
Q=[(264208, 'Saturneilos son of Tryphon, wife Paula', 'σατορνειλος\\s+τρυφωνος', 'παυλα\\s+τη\\s+συνβιω'),
 (348053, 'Diomedes son; Korakoenian community', 'ειτον\\s+διομηδους', 'κορακοην[α-ω]+'),
 (277117, 'Attalos and Tryphaina temple donors', 'ατταλος.{0,100}τρυφαινα', 'τρυφαινα\\s+η\\s+θυγατηρ'),
 (348052, 'Aulus Julius Aneiketos, Herakleot youth', 'αυλον\\s+ιουλιον\\s+ανεικητον', 'ταρκυτιου\\s+ευφημου'),
 (263770, 'Apphia spouse or child vow', 'απφια.{0,30}μαχου.{0,20}υπερ', 'ητειθεισ[α-ω]+'),
 (263410, 'Chares son of Chares and liberation', 'χαρης\\s+χαρητος', 'εις?\\s+ελευθεριαν.{0,80}συντροφος'),
 (348871, 'Stratoneike daughter of Hermogenes son', 'ερμογενου\\s+στροτανεικην', 'επιγενης\\s+την\\s+εαυτου\\s+γυναικαν'),
 (264394, 'Julianus son of Julianus Solon Germanus', 'ιουλιανου\\s+σολωνος\\s+γερμανου', 'πατρος\\s+ειρηναρχου\\s+και\\s+δεκαπρωτου'),
 (264141, 'Claudius Prokles mother Bassa and imperial slave', 'κλαυδι[α-ω]+\\s+προκλη[α-ω]*', 'κλαυδια\\s+βασσα\\s+μητηρ'),
 (264381, 'Diadochos and Hermonassa', 'διαδοχ[α-ω]+.{0,140}ερμωνασσ[α-ω]+', 'ερμωνασσ[α-ω]+.{0,80}αρχιερ[α-ω]+'),
 (264756, 'Marcus Antonius Bagoas', 'μαρκ[α-ω]+\\s+αντωνι[α-ω]+\\s+βαγω[α-ω]+', 'ζωιλου\\s+του\\s+βακχιου'),
 (264232,
  'Adoptive Stratoneikos and foster relatives',
  'απολλωνιος\\s+και\\s+αφφιας\\s+στρατονεικον',
  'μενανδρος\\s+και\\s+στρατονεικη'),
 (264743, 'Vibius Varus and patronal famine intervention', 'ουειβι[α-ω]+.{0,35}ουαρ[α-ω]+', 'σειτοδηας\\s+κριθων'),
 (348718, 'Hermogenes, father-in-law Hermokrates', 'ερμοκρατης\\s+τον\\s+πενθερον', 'ερμοκρατης\\s+τον\\s+παππον'),
 (277264, 'Ammia Alexander daughter and Zeuxis', 'αμμια\\s+αλεξανδρου\\s+ζευξιδ[α-ω]+', 'ζευξις\\s+και\\s+μαρκ[α-ω]+'),
 (264531,
  'Claudia Eutychia, son Patroklos and Strategis',
  'πατροκλω\\s+και\\s+γυναικι\\s+αυτου\\s+στρατηγιδι',
  'μαρκελλω\\s+τω\\s+ανδρι\\s+της\\s+θυγατρος'),
 (264451, 'Perellius Aurelius Alexandros', 'περηλι[α-ω]+\\s+αυρ[. ]+αλεξανδρ[α-ω]+', 'αρχιερεα\\s+του\\s+συμπαντος\\s+ξυστου'),
 (264080, 'Marcus son of Romaios and wives Philippe/Laodike', 'μαρκος\\s+ρωμαιου', 'φιλιππη\\s+τη\\s+γυναικι'),
 (263661, 'Gaius Julius Aneiketos, Tyche', 'γαιος\\s+ιουλιος\\s+ανεικητος', 'ιουλιας\\s+τυχης\\s+της\\s+συνβιου'),
 (348962, 'Servilius and physician Damokrates', 'δαμοκρατ[α-ω]+\\s+ιατρ[α-ω]+\\s+των\\s+σεβαστων', 'κλαυδι[α-ω]+\\s+δαμοκρατ[α-ω]+')]
print('Regional records',len(R))
S=[(a,re.sub(r'[\[\](){}]','',a['text'])) for a in D]
for uid,label,p1,p2 in Q:
 for pat in (p1,p2):
  hits=[]
  for a,s in S:
   m=re.search(pat,s)
   if m:hits.append((a['id'],a['region_sub'],s[max(0,m.start()-10):m.end()+18]))
  print(uid,label,pat,len(hits),hits[:16])
