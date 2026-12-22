#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Twenty Pisidian epigraphic tests; regional and global corpus, flattened editorial brackets."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub'] in ['Pisidia','Pamphylia']]
Q=[
(280206,'Valianus Neon family',r'ουαλιαν[α-ω]+\s+νεων[α-ω]*',1),
(280206,'first priest of Termessos',r'πρωτου\s+απο\s+αιωνος',1),
(281736,'Pappa double ethnic',r'τιβεριοπολειτ[α-ω]+\s+των\s+και\s+παππην[α-ω]+',0),
(281736,'Trajan legate',r'πρεσβευτ[α-ω]+\s+και\s+αντιστρατηγ[α-ω]+\s+αυτοκρατορος\s+νερουα\s+τραιαν[α-ω]+',0),
(281873,'Rhodoneion promoter',r'δρακαιναν[α-ω]+\s+ροδωνιαν[α-ω]+',1),
(281873,'Perga and Sagalassos athlete',r'περγαι[α-ω]+\s+και\s+σαγαλασσ[α-ω]+',0),
(282176,'Plouristreus',r'πλουριστρ[α-ω]+',0),
(282176,'Menneas patronymic',r'μεννεα[α-ω]+\s+ζωτικ[α-ω]+',1),
(282638,'Plancius Magnianus family',r'πλαγκι[α-ω]+\s+μαγνιαν[α-ω]+',1),
(282638,'temple officiant office',r'αρχιεροθυτ[α-ω]+',0),
(281686,'embassy to Trajan',r'πρεσβευσαντα\s+προς\s+θεον\s+τραιανον',0),
(281686,'entire people of territory',r'ολω\s+τω\s+πληθει\s+της\s+χωρας',0),
(282364,'Papos Menneas',r'παπ[α-ω]+\s+μεννε[α-ω]+\s+παπ[α-ω]+',1),
(282364,'Lysinian logistes',r'ουλπι[α-ω]+.{0,20}πεισων[α-ω]+',0),
(281678,'Nana Demeter priestess',r'σεπτιμιαν[α-ω]+\s+ναν[α-ω]+',1),
(281678,'Maecius Toesianus',r'μαικι[α-ω]+\s+τουησιαν[α-ω]+',1),
(280179,'Hermaiskos embassy',r'ερμαισκ[α-ω]+\s+ερμαιου',1),
(280179,'joint probouloi',r'οι\s+ιδιοι\s+συνπροβουλ[α-ω]+',1),
(346248,'Piamosselis',r'πιαμοσσελ[α-ω]+',0),
(346248,'honor and placement',r'εικονι\s+χαλκη\s+και\s+χρυσω\s+στεφανω',0),
(282587,'Rhodope Stephanos dog',r'ροδοπη\s+δακρυσ[α-ω]+|κυων\s+στεφανος',0),
(282587,'dog buried as person',r'ως\s+ανθρωπον\s+εθαψεν',0),
(346276,'Heracles initiates dog shrine',r'μυσται\s+ηρακλεους|κυνειον',1),
(346276,'Artemas Thoas genealogies',r'αρτειμ[α-ω]+\s+θοαντος|θοας\s+αρτειμου',1),
(280224,'Plato Simonides',r'πλατων\s+σιμωνιδου',1),
(280224,'Sekounde Plato',r'σεκουνδ[α-ω]+\s+πλατωνος',1),
(282769,'Theodoros Nikomachos',r'θεοδωρ[α-ω]+\s+νειχομαχ[α-ω]+',1),
(282769,'temple founder and xoanon',r'συν\s+τω\s+ξοανω\s+και\s+τοις\s+αγαλμασι',0),
(282190,'joint wreath wrestling',r'συσστεφανωθεντ[α-ω]+\s+ανδρων\s+παλην',0),
(282190,'Aruntius Gaianus',r'αρουντι[α-ω]+\s+γαιαν[α-ω]+',1),
(281117,'Dil(i)trianus Arteimas',r'αρτειμιαν[α-ω]+\s+διλιτριαν[α-ω]+',1),
(281117,'Troilos Trokondas',r'τρωιλ[α-ω]+\s+τροκονδ[α-ω]+',1),
(282436,'dyandria bath',r'πενταετηρι[α-ω]+\s+δυανδριαν',1),
(282436,'Kretopolis bath',r'κρητωπολει\s+βαλανειου',0),
(282634,'Magniane Motoxaris',r'μαγνιαν[α-ω]+\s+μοτοξαρ[α-ω]+',1),
(282634,'Caesareion Kesbeleion',r'καισαρει[α-ω]+\s+κεσβελει[α-ω]+',1),
(281883,'Klarian and Rhodoneian festival',r'κλαρει[α-ω]+\s+και\s+ροδωνει[α-ω]+',1),
(281883,'Ouareia',r'ουαρει[α-ω]+',1),
(281882,'Kollegas Longille',r'κολληγα[α-ω]*.{0,30}λονγιλλ[α-ω]+',1),
(281882,'Cornelius Proclus governor',r'κορνηλι[α-ω]+\s+προκλ[α-ω]+',0),
]
Q += [
(282176,'ethnic variants',r'πλουριστρ[α-ω]+|προυρειστρ[α-ω]+',0),
(282634,'festival title orthographic variants',r'κεσβελ[α-ω]+',1),
(282638,'sibling and full name',r'μαγνιαν[α-ω]+\s+αιλιαν[α-ω]+\s+αρρι[α-ω]+\s+περικλ[α-ω]+',1),
(282587,'owner tomb',r'ροδοπη\s+την\s+σωματοθηκην',1),
(281883,'Sagalassos festival list',r'κλαρ[α-ω]+\s+και\s+ουαρε[α-ω]+',1),
(281736,'named Quadratus Bassus at Trajan date',r'κουαδρατ[α-ω]+\s+βασσ[α-ω]+|βασσ[α-ω]+\s+κουαδρατ[α-ω]+',0),
]
Q += [(282634,'Antonineia comparison',r'αντωνινει[α-ω]+\s+αγων[α-ω]+',0)]
print('Regional records',len(R))
for uid,label,pat,local in Q:
 hits=[]
 for a in R if local else D:
  s=re.sub(r'[\[\](){}]','',a['text']); m=re.search(pat,s)
  if m: hits.append((a['id'],s[max(0,m.start()-15):m.end()+25]))
 print(uid,label,len(hits),hits[:24])
