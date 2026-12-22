#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cilicia/Cappadocia twenty independent targets; bracket-flattened retrieval only."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
R=[x for x in D if x['region_sub'] in ['Cilicia','Cappadocia']]
Q=[
(285626,'Dionysios Deis-prefix',r'διονυσι[α-ω]+\s+δεισ[α-ω]*',0),
(285626,'Germanicus imperial cult festival',r'γερμανικ[α-ω]+\s+και\s+αγωνοθετ[α-ω]+',0),
(286846,'Moutes Kestroi',r'\bμουτ[α-ω]+',1),
(286846,'promised denarii dedication',r'δηναριων\s+α\s+υπεσχετο',0),
(286885,'Ptolemy Berenike Hermes Heracles',r'πτολεμαι[α-ω]+.{0,70}βερενικ[α-ω]+.{0,50}ερμει\s+ηρακλει',0),
(286885,'Meas Greek name',r'\bμεας\b',1),
(285143,'Tarsos metropolis title',r'ταρσος\s+η\s+πρωτη\s+και\s+μεγιστη\s+και\s+καλλιστη',0),
(285143,'Tarsos sole civic offices',r'τετειμημενη\s+μονη\s+δημιουργιαις',0),
(285625,'Nikios father Nikios',r'νικιου\s+του\s+νικιου',1),
(285625,'Aigeai Zeus Polieus',r'διι\s+πολιει',1),
(285547,'Mosetes patronymic',r'μωσητ[α-ω]+',0),
(285547,'priestess City Fortune',r'αρχιερασαμεν[α-ω]+\s+της\s+τυχης',0),
(285595,'operarii association',r'συνεργι[α-ω]+\s+των\s+οπεραριων',0),
(285595,'Metereine name stem',r'μητερειν[α-ω]+',1),
(285226,'Aelius Titianus Lucianus',r'αιλι[α-ω]+\s+τιτιαν[α-ω]+\s+λουκιαν[α-ω]+',0),
(285226,'Titianus siblings',r'αιλι[α-ω]+\s+τιτιαν[α-ω]+',1),
(285193,'Moutes alias Mousaios',r'μουτ[α-ω]+\s+μισι[α-ω]+',1),
(285193,'Zeus Megas priest',r'ιερασαμεν[α-ω]+\s+διος\s+μεγαλ[α-ω]+',1),
(285144,'Alexander Tarsian titles',r'αλεξανδριανη.{0,65}ταρσος',1),
(285144,'Tarsos whole metropolis sequence',r'μητροπολις\s+των\s+επαρχειων\s+κιλικιας\s+ισαυριας\s+λυκαονιας',0),
(286128,'Eusabbatius Menandros',r'ευσαν?βατι[α-ω]+\s+μενανδρου',0),
(286128,'Matrona alias Photios',r'ματρων[α-ω]+.{0,20}φωτι[α-ω]+',1),
(285321,'Metereine Mousaios',r'μητερειν[α-ω]+\s+μουσ[α-ω]+',1),
(285321,'Philippos priest Zeus Hera',r'φιλιππ[α-ω]+.{0,45}διος\s+και\s+της\s+ηρας',0),
(285916,'Trokoarbas and Trokongiles',r'τροκοαρβασ[α-ω]+|τροκονγιλ[α-ω]+',1),
(285916,'Tarkyaris Nasos',r'ταρκυαρ[α-ω]+.{0,45}νασ[α-ω]+',1),
(285911,'Zenophanes third generation',r'ζηνοφαν[α-ω]+\s+ζηνοφαν[α-ω]+',1),
(285911,'Trebemis Olbean',r'τρεβεμ[α-ω]+',1),
(287078,'Mithratokhmes Ariobarzanes',r'μιθρατωχμ[α-ω]+.{0,75}αριοβαρζαν[α-ω]+',1),
(287078,'victorious goddess priest',r'ιερε[α-ω]+\s+της\s+νικηφορου\s+θεας',1),
(287065,'Irrius Fronto Neratius Pansa',r'ιρρι[α-ω]+\s+φροντ[α-ω]+\s+νερατι[α-ω]+\s+πανσ[α-ω]+',0),
(287065,'prytanis Mitra Appa',r'μιτρα\s+αππα',1),
(287316,'Atezoas Dryenes',r'ατηζ[α-ω]+\s+δρυηνου',1),
(287316,'gymnasiarch list',r'αναγραφην\s+γυμνασιαρχων',0),
(287077,'Mithratokhmes Iazemis',r'μιθρατωχμ[α-ω]+\s+ιαζημι[α-ω]+',1),
(287077,'Kataonia commander',r'στρατηγ[α-ω]+\s+καταονι[α-ω]+',1),
(285310,'Marion Dioskurides',r'μαριον[α-ω]*\s+διοσκουριδ[α-ω]+',1),
(285310,'Dionysos Kallikarpos',r'καλλικαρπ[α-ω]+\s+διονυσ[α-ω]+',0),
(285570,'Psalm gate',r'αυτη\s+η\s+πυλη\s+του\s+κυριου',1),
(285570,'Kronides patronymic',r'κρονιδ[α-ω]+',1),
]
print('regional records',len(R))
for uid,label,pat,local in Q:
 hits=[]
 for a in R if local else D:
  s=re.sub(r'[\[\](){}]','',a['text']); m=re.search(pat,s)
  if m: hits.append((a['id'],s[max(0,m.start()-15):m.end()+25]))
 print(uid,label,len(hits),hits[:24])
