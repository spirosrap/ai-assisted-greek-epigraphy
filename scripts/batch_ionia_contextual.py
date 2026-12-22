#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact normalized contextual tests, not diplomatic readings."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub'] in ('Ionia',)]
Q=[(251927,
  'Eleutherion spouse of Zosimos Athenaios spondaules',
  'ελευθεριον\\s+γυναικαν\\s+ζωσιμου',
  'ζωσιμου\\s+αθηναιου\\s+σπονδαυλου'),
 (255002, 'Gaius Claudius Pompeius and Valerius Licinnianus', 'κλαυδιου\\s+πομπηιου', 'κλαυδιου\\s+ουαλεριου\\s+λικιννιανου'),
 (351926, 'Tiberius Claudius Demetrios of Philomelos', 'κλαυδιον\\s+φιλομηλου\\s+υιον', 'κυρεινα\\s+δημητριον\\s+μιλησιον'),
 (351887, 'Dasumius and Flavius Solidus', 'λουκιου\\s+δασουμμιου', 'φλαβ[ι]ου\\s+σολιδου'),
 (247404, 'Granianus Ambibius Macer and mother Ulpiane', 'γρανιανος\\s+αμβιβιος\\s+μακερ', 'αμβιβιας\\s+ουλπιανης'),
 (295032, 'Parians colony oracle, Iulius Zotycho(s), Reginus Alexander', 'ιουλιου\\s+ζωτιχου', 'ιουλιου\\s+ρηγεινου\\s+αλεξανδρου'),
 (252794, 'Gemellus grave public honors', 'γεμελον.{0,20}αξιωματων', 'η\\s+γερουσια\\s+ετειμησαν.{0,30}γεμελον'),
 (248491, 'Hadrian, Avitus Lollianus and L Mindius secretary', 'αουιτου\\s+λολλιανου', 'λουκιου\\s+μινδιου'),
 (248453,
  'Teian dedication Ephesos, T Claudius Aristion',
  'κλαυδιου\\s+αριστιωνος',
  'αρχιερεως\\s+της\\s+ασιας\\s+τιβεριου\\s+κλαυδιου'),
 (250022, 'Marcus Eppius tomb with wife -tyche', 'μαρκου\\s+εππιου', 'τιχης\\s+μηνιδος'),
 (295127,
  'Herakleotae, Ulpius Artemidoros and Claudius Asklepides',
  'ουλπιου\\s+αρτεμιδωρου',
  'θεσπιωδουντος\\s+τι[. ]+κλ[. ]+ασκληπιδου'),
 (252492, 'Aeliane Theodote and games Didymeia Kommodeia', 'αιλιανη\\s+θεοδοτη', 'διδυμειων\\s+κομοδειων'),
 (249927, 'Cyrilla spouse of hymn singer, linen workers', 'αυρηλιας\\s+κυριλλης', 'συνεργασια\\s+των\\s+λινυφων'),
 (248973, 'Lucius Calpurnius city patron and embassy', 'λευκιον\\s+καλπορνιον\\s+λευκιου', 'πατρωνευσαντα\\s+της\\s+πολεως'),
 (248341,
  'Titus Flavius Valens, Frontinus, Faustina',
  'φλαουιου\\s+ουαλεντος.{0,40}φλαουιου\\s+φροντεινου',
  'φλαουιας\\s+φαυστεινης\\s+της\\s+θυγατρος'),
 (247528, 'Kleopatra and Claudius Diogenes Didymeia', 'κλαυδιου\\s+διογενους\\s+αγωνοθετ[α-ω]+', 'προφητιδι\\s+του\\s+διδυμεως'),
 (255105, 'Domitian and Junius Caesennius Paetus road', 'ιουνιου\\s+καισεννιου\\s+παιτου', 'τας\\s+οδους\\s+εποιησεν'),
 (252868, 'Vibia wife of Publius Flavius Hermokrates', 'φλαουιον\\s+ερμοκρατην\\s+βοιωνιον', 'ερμοκρατην.{0,20}φιλοσοφον'),
 (247323, 'Hyainos son of Dimagoros architect, grandfather Enekles', 'υαινος\\s+διμαγορου', 'ενεκλεους\\s+αρχιερεως'),
 (256589, 'Paresia daughter of Rufus, Alexandros and Graptos', 'παρησια\\s+ρουφο[α-ω]+', 'συμβιος\\s+μου\\s+γραπτος')]
print('Regional records',len(R))
S=[(a,re.sub(r'[\[\](){}]','',a['text'])) for a in D]
for uid,label,p1,p2 in Q:
 for pat in (p1,p2):
  hits=[]
  for a,s in S:
   m=re.search(pat,s)
   if m:hits.append((a['id'],a['region_sub'],s[max(0,m.start()-10):m.end()+18]))
  print(uid,label,pat,len(hits),hits[:16])
