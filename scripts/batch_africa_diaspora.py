#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cyrenaica and other North Africa: local and global literal/grammar queries.
Editorial brackets flattened, not visibility; results count records, not monuments."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub']=='Cyrenaica' or x['region_main']=='North Africa']
Q=[
(324412,'Hera priestess entries',r'ιππονεικα\s+ζευξιμαχω|καλλιβωλα\s+δαμοφανευς|αισχρα\s+αυτ[α-ω]*|αισχρα\s+αυγ[α-ω]*',1),
(324412,'other Theupropa',r'θευπροπα',1),
(324413,'Zeus temple',r'ναον\s+τω\s+διος',1),
(324413,'Zeus seven-letter epithets',r'\bδιος\s+[α-ω]{7}\b',1),
(324439,'children formula',r'ες\s+τα\s+(?:παιδια|τεκνα)\s+αυτων',1),
(324439,'artist names',r'λυων[α-ω]*|μεδοντος',1),
(324471,'delegates',r'θεαροι\s+ες\s+δελφ[α-ω]*',1),
(324471,'Philokomos and Euryptolemos',r'φιλοκωμ[α-ω]*|ευρυπτολεμ[α-ω]*',1),
(324101,'road construction',r'την\s+οδον\s+εποιησεν',0),
(324101,'assigned unit',r'καταλεχθ[α-ω]*',1),
(324462,'psalm clause',r'απο\s+κοπριας\s+ανυψ[α-ω]*',0),
(324462,'royal continuation',r'καθισ[α-ω]*\s+.*μετα\s+βασιλε[α-ω]*',0),
(324515,'purification',r'αγνισμον\s+και\s+καθαρμον',0),
(324515,'release from pain',r'απαλλαγ[α-ω]*\s+των\s+πονων',0),
(324492,'nomophylakes dedication',r'απολλωνα\s+νομιον',1),
(324492,'metrical adjective',r'περικαλλ[α-ω]*\s+αγαλμ[α-ω]*',0),
(324446,'Postumius Optatus',r'ποστομι[α-ω]+\s+οπτατ[α-ω]+',1),
(324446,'priest epithet',r'ιαρευς\s+απολλωνος\s+καλλιετευς',1),
(324495,'Philiskos',r'φιλισκ[α-ω]+\s+ιασον[α-ω]+',1),
(324495,'gymnasiarch list',r'γυμνασιαρχεντας',1),
(324721,'Mego and father',r'αντωνι[α-ω]*\s+μεγ[α-ω]+|βωλακλ[α-ω]*',1),
(324721,'imperial vow',r'νικ[α-ω]*\s+και\s+διαμον[α-ω]*',1),
(324022,'temple Artemis',r'αρταμιτος\s+ναον',1),
(324022,'Faunilla',r'φαυνιλλ[α-ω]*|τω\s+απολλωνος\s+προσοδων',1),
(324436,'royal children',r'θεους\s+φιλοπατορας\s+και\s+τα\s+τεκνα\s+αυτων',1),
(324436,'Boiskos',r'βοισκ[α-ω]*',1),
(324443,'ephors',r'εφοροι\s+οι\s+εφ',1),
(324443,'horologion',r'ωροσκοπιον',0),
(324641,'Euphranor family',r'ευφρανορ[α-ω]*\s+ετων',1),
(324641,'Philemon',r'φιλημων\s+ετων',1),
(323915,'Dioscorus family',r'κανουληια\s+κλαυδιανη',1),
(323915,'first phrase',r'διοσκορ[α-ω]+.{0,100}διοσκορ[α-ω]+',1),
(189511,'Origenes nicknamed Athenodoros',r'ωριγεν[α-ω]*\s+ο\s+και\s+αθηνοδωρ[α-ω]*',1),
(189511,'Protarche daughter',r'θυγατρι\s+πρωταρχη',1),
(323926,'Servius office',r'σερουιος.{0,22}οχοος',1),
(323926,'columns and lamps',r'στυλους\s+συν\s+λυχνοις',1),
(189826,'father Euripides',r'ευριπιδ[α-ω]*',1),
(189826,'young lament',r'ολιγω\s+χρονω\s+τω\s+βιω',0),
(189753,'Hermias mother',r'ερμειας.{0,85}μητ[α-ω]*\s+αθην[α-ω]*',1),
(189753,'age six months',r'ενιαυτ[α-ω]*\s+εξ\s+μηνων',1)
]
Q += [
(324471,'seven-letter names ending -nes',r'\b[α-ω]{4}νης\b',1),
(324413,'possible seven-letter Zeus epithets',r'\b(?:διος|διι|ζηνι)\s+(?:ολυμπι[α-ω]+|σωτηρ[α-ω]+|αμμων[α-ω]+|πανθει[α-ω]+)',1),
(324721,'N(e)ike formula',r'νει?κ[α-ω]*\s+και\s+(?:αιωνιας\s+)?διαμον[α-ω]*',1),
(324443,'name prefix triples',r'φιλοξην[α-ω]*|τελεσικρατ[α-ω]*|αγησιστρατ[α-ω]*',1),
(323926,'Heron goldsmith candidate',r'\bηρων\b|\bχρυσοχο[α-ω]+',0),
(323926,'Heron in local corpus',r'\bηρων\b|\bχρυσοχο[α-ω]+',1),
]
print('Regional records',len(R))
for uid,label,pattern,local in Q:
 hits=[]
 for a in R if local else D:
  s=re.sub(r'[\[\](){}]','',a['text']); m=re.search(pattern,s)
  if m: hits.append((a['id'],s[max(0,m.start()-15):m.end()+20]))
 print(uid,label,len(hits),hits[:30])
