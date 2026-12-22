#!/usr/bin/env python3
"""Cypriot personnel and biscriptal dedications: targeted corpus comparisons."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus));R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_main')=='Cyprus']
Q=[
(208450,'Demetrian royal bodyguard',r'δημητριεα.{0,45}αρχισωματοφυλακ'),
(208450,'bodyguard island command',r'αρχισωματοφυλακ[α-ω]* και επι της νησου'),
(208454,'Onesi- former strategoi',r'ονησι[α-ω-]*.{0,60}εστρατηγηκ'),
(208454,'secretary of polis',r'γραμματευς της πολεως'),
(208509,'Aurelius Heliodoros',r'μαρκ[α-ω]* αυρηλι[α-ω]* ηλιοδωρ'),
(208509,'Aurelius Timon',r'μαρκ[α-ω]* αυρηλι[α-ω]* τιμων'),
(208553,'Philotimos son',r'φιλοτειμ[α-ω]* του υιου'),
(208553,'Aurelia Heliodora sister',r'αυρηλια[α-ω]* ηλιοδωρ[α-ω]* της αδελφ'),
(208676,'dedication on strophinx',r'εστησεν εις τον στροφιγγα'),
(208676,'Onesagoras Philounios and sibling Nymph',r'ονησαγορ[α-ω]* φιλουνι[α-ω]*.{0,60}νυμφηι αδελφ'),
(208699,'Menekrates potter',r'κεραμευς μενεκρατης'),
(208699,'Kyrnetic levy',r'απο της κυρνητικης'),
(208747,'tribion this',r'τριβιον τοδε'),
(208747,'Cypriot alternate script formula',r'ονααγορας ο φιλωνιυ'),
(208751,'twenty-fourth year',r'τεταρτω κας εικοστωι ετει'),
(208751,'Cypriot Onasagoras barber',r'ονασαγορας φιλωνιυ κωρου'),
(208814,'Zenon flax partnership',r'ζηνονος κοινονιας τον λινον'),
(208814,'flax and seeds',r'τον λινον και των σπερματων'),
(208880,'Androklos tithe',r'ανδροκλου δεκατηφορ'),
(208880,'water jar award',r'υδριον τοδε εμη και αλλα πολλα τιμης'),
(209079,'Nikandros governor',r'νικανδρον.{0,65}στρατηγ'),
(209079,'around Salamis province',r'περι σαλαμινα.{0,35}ταπολεως'),
(209084,'Dionysios Aigibios',r'διονυσι[α-ω]* αιγιβι'),
(209084,'civil strategos',r'πολιτικον στρατηγ'),
(209107,'Sulpicius Pancles Veranianus',r'σουλπικι[α-ω]* παγκλε[α-ω]* ουηρανιαν'),
(209107,'Flavia Kratera',r'φλαυια κρατερ'),
(209115,'procurator Upper Pannonia',r'επιτροπον επαρχειας [α-ω0]*αννονιας της ανω'),
(209115,'inheritance procurator',r'επιτροπον κληρονομιων'),
(209120,'Ceionia Callisto Attike',r'κειωνιαν καλλιστω αττικην'),
(209120,'Flavius high priest',r'φλαουιου φι[α-ω-]* αρχιερασαμ'),
(303828,'Apollonios also Plous',r'απολλωνιου τον και πλουν'),
(303828,'Epicurean philosopher lifetime high priest',r'φιλοσοφον επικουρειον αρχιερεα'),
(303834,'Teucer son Rhodokles',r'τευκρ[α-ω]* τιβεριου κλαυδιου ροδοκλε'),
(303834,'Claudius Rhodokles',r'τιβερι[α-ω]* κλαυδι[α-ω]* ροδοκλε'),
(310821,'Xenophon governor chief priest',r'ξενοφωντ[α-ω]*.{0,60}αρχιερε'),
(310821,'Andromachos son',r'ανδρομαχ[α-ω]* ο υιος αυτου'),
(313612,'Veilius Maturus',r'ουειλι[α-ω]* ματουρ'),
(313612,'Marcus Veilius governor',r'μαρκ[α-ω]* ουειλι[α-ω]*.{0,40}στρατηγ'),
(340965,'Onesagoras Nikios wife',r'ονησαγορας.{0,25}νικιου'),
(340965,'Helikousa village',r'κωμης ελικουσης'),
]
for target,label,pat in Q:
 hits=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
 print(target,label,len(hits),','.join(str(x['id']) for x,m in hits if x['id']!=target))
 if a.context:
  for x,m in hits[:16]:print(' ',x['id'],x.get('metadata',''),m)
# Broader controls for names/epithet variants; all are Cypriot unless marked global.
for target,label,pat,rows in [
(208509,'Timon dialect spelling plus Heliodora',r'τειμων[α-ω]* και ηλιοδωρ',R),
(208553,'Heliodora stem',r'ηλιοδωρ[α-ω]*',R),
(303834,'Rhodokles stem',r'ροδοκλε[α-ω]*',R),
(310821,'Andromachos stem',r'ανδρομαχ[α-ω]*',R),
(340965,'Mykero- epithet',r'\bμυκηρ[α-ω]*',[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D]),
(208699,'Menekrates vs Menekrates eta',r'\bμεν[εη]κρατη[α-ω]*',R),
]:
 hits=[(x,m.group()) for x,t in rows if (m:=re.search(pat,t))]
 print('control',target,label,len(hits),','.join(str(x['id']) for x,m in hits))
 if a.context:
  for x,m in hits[:20]:print(' ',x['id'],x.get('metadata',''),m)
