#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact normalized contextual retrieval; conjectural letters remain conjectural."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub']=='Caria']
Q=[(345200, 'Julius Marinus legate and Kaunian honor', 'ιουλι[α-ω]+\\s+μαρειν[α-ω]+', 'φαβια\\s+υιον\\s+του\\s+ιουλιου'),
 (260679,
  'Gaius Julius Julianus hereditary priest',
  'γαιον\\s+ιουλιον\\s+γαιου\\s+υον\\s+φαβια\\s+ιουλιανον',
  'ιερ[α-ω]+\\s+διονυσου\\s+απο\\s+προγονων'),
 (260686, 'Tiberius Claudius Atianos', 'κλαυδι[α-ω]+\\s+ατιαν[α-ω]+', 'ιδιον\\s+αδελφον\\s+ανεθηκεν'),
 (353714,
  'Marcus Aurelius Artemidoros priest Hekate',
  'αρτεμιδωρ[α-ω]+\\s+ιερεα\\s+της\\s+επιφανεστατης\\s+θεας',
  'εκατης.{0,40}αγορανομ[α-ω]+'),
 (261758,
  'Artemidoros son of Leon, priestess Dionysios daughter',
  'αρτεμιδωρος\\s+λεοντος\\s+κολιοργευς',
  'αρτεμιδωρου\\s+του\\s+αρτεμιδωρου\\s+του\\s+λεοντος'),
 (257407, 'Gnaeus Pollius Zenon, Meltine', 'πολλιος\\s+γνεου\\s+πολλιου\\s+καλλισστου', 'μελτινην\\s+την\\s+γυναικα\\s+μου'),
 (345105, 'Perdikian roster, Agreophon Hermonax', 'αγρεοφων\\s+ερμωνακτος', 'περδικιαθεν\\s+αρτεμιδωρος\\s+βασιλειδ[α-ω]+'),
 (345071, 'Aristandros Monoossos Eriphos Eukles', 'μονοοσσο[α-ω]+\\s+εριφ[α-ω]+', 'ευκλ[α-ω]+\\s+μηνοδωρ[α-ω]+'),
 (257488, 'Flavius Quintilius Eros Monaxios governor', 'κυιντιλι[α-ω]+\\s+ερως\\s+μοναξι[α-ω]+', 'απο\\s+κρηταρχων'),
 (262584, 'Nonnous son of Arrisios Koli.org.', 'νοννους\\s+αρρισιος', 'λεων\\s+ιεροκηρυξ'),
 (260033, 'Olympichos general of Seleukos', 'ολυμπιχ[α-ω]+.{0,30}σελευκ[α-ω]+\\s+στρατηγ[α-ω]+', 'ιερεως\\s+διος\\s+οσογω'),
 (265177, 'Menandros economy official, Philemonieion contest', 'μενανδρ[α-ω]+\\s+του\\s+οικονομου', 'ποπιλιον\\s+αγελαον'),
 (260197, 'Adopted son of Plesippos priest Zeus Karios', 'αντιπατρου\\s+κατα\\s+δε\\s+υιοθεσιαν', 'πλησιππου\\s+ιερευς'),
 (260424, 'Nikandros Menippos Loboldeus, daughter Julia key-bearer', 'νεικανδρου\\s+του\\s+μενιππου', 'ιουλιας\\s+της\\s+νει?κανδρου'),
 (261920, 'Tatianos and Aristonike, Mamalos', 'τατιανος.{0,40}αριστονικη', 'μαμαλον\\s+ιεροκωμητις'),
 (257896,
  'Neikias boy wrestler, father Pausanias',
  'νεικιαν\\s+παιδα.{0,35}παυσανιου',
  'παυσανιου\\s+του\\s+παυσανιου.{0,30}παυσανιου\\s+του\\s+επιγονου'),
 (261468, 'Female priests with stephanephoros roster', 'τερτια\\s+οφελλια\\s+νεμεριου', 'καλλιοπη\\s+απολλωνιου\\s+του\\s+αθηναγορου'),
 (345244, 'Menekrates Iatrokles estate tomb', 'μενεκρατης\\s+ιατροκλεους\\s+του\\s+μενεκρατους', 'μενεκρατει\\s+αγρεοφωντι'),
 (258349,
  'Marcus Aurelius ... son of Pythes, wife Zotike',
  'ζωτικης\\s+αριστοδημου\\s+του\\s+τρυφερου',
  'ηρακλεωτων\\s+δηναρια\\s+πεντακοσια'),
 (353620, 'Claudia daughter of Claudius Aetion key-bearer', 'κλαυδι[α-ω]+\\s+αετιων[α-ω]+', 'θυγατερα\\s+κλειδοφορησασαν')]
print('Regional records',len(R))
S=[(a,re.sub(r'[\[\](){}]','',a['text'])) for a in D]
for uid,label,p1,p2 in Q:
 for pat in (p1,p2):
  hits=[]
  for a,s in S:
   m=re.search(pat,s)
   if m:hits.append((a['id'],a['region_sub'],s[max(0,m.start()-10):m.end()+18]))
  print(uid,label,pat,len(hits),hits[:16])
