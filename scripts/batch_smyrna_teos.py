#!/usr/bin/env python3
"""Test twenty independent Smyrna/Erythrai lacunae against PHI normalized text."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus));R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_sub')=='Ionia']
Q=[
(251554,'sacrificial shoulder tongue',r'ωμοπατη[α-ω]*.{0,35}γλωσσ'),
(251554,'snout and flank',r'ρυγχ[α-ω]* και πλευρ'),
(251556,'arbitration correction',r'διορθωμα.{0,65}δικαστ'),
(251556,'lawsuits and counterpleas',r'δικων και παραγραφων'),
(251559,'calendar Agneion',r'αγνηιων[α-ω]*'),
(251559,'Ionians and Aeolians',r'ιωσι και αιολε'),
(251576,'Telesidromos father',r'τελεσιδρομ[α-ω]* θευδωρ'),
(251576,'ruling officials',r'στρατηγων πρυτανεων εξεταστ'),
(251583,'Metrodoros Poseidonios',r'μητροδωρ[α-ω]* ποσειδωνι'),
(251583,'announcement officials',r'αναγγελιας.{0,35}επιμηνι'),
(251599,'defend and protect',r'αμυν[α-ω]* και αλεξ'),
(251599,'oath Apollo ending',r'απολλων.{0,45}ευορκ'),
(251602,'Demeter Thesmophoros other deity',r'δημητρ[α-ω]* θεσμοφορ'),
(251602,'spring and aqueduct',r'πηγην του υδατος.{0,80}υδραγωγ'),
(251610,'lampadarch -philos father',r'[α-ω]*φιλος φαννοθεμι'),
(251610,'father Phannothemis',r'φαννοθεμι[α-ω]*'),
(251641,'Hermogenes other patronymic',r'ερμογενης [α-ω]+ου'),
(251641,'Tharsylos son Tharsylos',r'θαρσυλ[α-ω]* θαρσυλ'),
(251695,'Zosime priestess',r'ζωσιμ[α-ω]*.{0,30}ιερει'),
(251695,'Demeter Thesmophoros and Herse',r'θεσμοφορ[α-ω]* και ερσ'),
(255434,'Gaius Julius military career',r'γαιον ιουλιον.{0,160}λεγιωνος'),
(255434,'Claudius Metrodoros',r'κλαυδι[α-ω]* μητροδωρ'),
(255529,'Minucius Eutaktos',r'μινουκι[α-ω]* ευτακτ'),
(255529,'Minucius family',r'μινουκι[α-ω]*'),
(255578,'Gnaeus Optatus',r'γναι[α-ω]* οπτατ'),
(255578,'Sextilia',r'σεξτιλι[α-ω]*'),
(255606,'Fonteius',r'φοντηι[α-ω]*'),
(255606,'Matidia Soteira',r'ματιδι[α-ω]* σωτειρ'),
(255632,'Homeric gerousia',r'ομηρει[α-ω]* γερουσι'),
(255632,'fine paid to gerousia',r'αποδωσει.{0,60}γερουσι'),
(255666,'Theodoros son Papias',r'θεοδωρ[α-ω]* παπιου'),
(255666,'Theodoros called Matrodoros',r'θεοδωρ[α-ω]*.{0,45}καλουμεν[α-ω]* ματροδωρ'),
(255676,'Titinius Falerna',r'τιτινι[α-ω]*.{0,35}φαλερνα'),
(255676,'Titinius family',r'τιτινι[α-ω]*'),
(255701,'Letois tribe',r'φυλης λητωιδος'),
(255701,'behind polyandrion',r'οπισω του πολυανδριου'),
(255701,'fine to young men',r'φισκω.{0,20}τοις νεοις'),
(255709,'-nikos son Glykon',r'[α-ω]*νικος γλυκων'),
(255709,'workshop upper stories',r'εργαστηριον.{0,80}υπερωα'),
(255893,'autonomy and no garrison',r'αυτονομιαν.{0,45}αφρουρη'),
(255893,'democracy autonomy',r'δημοκρατιαν.{0,55}αυτονομιαν'),
]
for target,label,pat in Q:
 hits=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
 print(target,label,len(hits),','.join(str(x['id']) for x,m in hits if x['id']!=target))
 if a.context:
  for x,m in hits[:12]:print(' ',x['id'],x.get('metadata',''),m)
# Independent exact three-letter prefix inventory at IEry 81 l.15.
from collections import Counter
print('IEry 81 three-letter prefix names in Ionia:')
print(Counter(s for x,t in R for s in set(re.findall(r'\b[α-ω]{3}φιλος\b',t))))
print('IEry only:')
print(Counter(s for x,t in R if (x.get('metadata') or '').startswith('IEry') for s in set(re.findall(r'\b[α-ω]{3}φιλος\b',t))))
