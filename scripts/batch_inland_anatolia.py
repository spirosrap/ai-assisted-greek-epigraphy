#!/usr/bin/env python3
"""Search regional PHI records for testable identity or formula hypotheses."""
import argparse,re,json
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus))
R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x['region_sub'] in ('Pisidia','Lycaonia','Cilicia')]
Q=[
(281086,'Symmachos and Tata family',r'συμμαχ[α-ω]*.{0,50}τατα|τατα.{0,50}συμμαχ'),
(285800,'Drakontios archer',r'δρακοντι[α-ω]*.{0,40}σαγ[ιει]+τ'),
(345417,'Diotimos son of Samos',r'διοτιμ[α-ω]* σαμου'),
(281865,'Trokondas and Arteme',r'τροκονδ[α-ω]*.{0,100}αρτεμει'),
(345947,'Mollianos son Demetrios Mousion',r'μολλιαν[α-ω]* δημητριου|δημητριου μουσιωνος'),
(281126,'benefactor with sister Arteme',r'αρτεμει[α-ω]*.{0,55}αδελφ[α-ω]*'),
(281127,'Hoplōn son Xenon',r'οπλων[α-ω]* ξενωνος'),
(280946,'Opletes son of Obrolamos',r'οπλητ[α-ω]* οβρωλαμ'),
(274025,'horse doctor in military unit',r'ιππιατρ[α-ω]*.{0,25}νουμερ'),
(346327,'Elpidephoros son Kondion',r'ελπιδηφορ[α-ω]* κονδιωνος'),
(282603,'Sande daughter Kendebios',r'σανδ[α-ω]* κενδηβιου'),
(281900,'Attalos son Neon of Demetrios',r'ατταλ[α-ω]* νεωνος δημητριου'),
(346223,'Flavius Severianus Neon',r'σεουηριαν[α-ω]* νεων[α-ω]*'),
(275428,'Germanichianos spouse',r'γερμαν[ει]+χιαν[α-ω]*'),
(346169,'Trokondas son Pillakoos Harmoteimos',r'τροκονδ[α-ω]* πιλλακο[α-ω]*|πιλλακο[α-ω]* αρμοτειμου'),
(286826,'Tarkondimotos and Stratonike',r'στρατονικ[α-ω]*.{0,40}ταρκονδιμ|ταρκονδιμ[α-ω]*.{0,40}στρατονικ'),
(282262,'empiric chief physician',r'εμπ[ει]+ρικ[α-ω]* αρχιατρ'),
(282128,'Hermasta daughter Themison',r'ερμαστα θεμισωνος'),
(281879,'Saloninus title',r'σαλων[ει]+ν[α-ω]*.{0,45}λαμπροτατ'),
(312220,'Flavius Nigrinus school third',r'φλαβι[α-ω]* νιγριν[α-ω]*|σχολης τριτης'),
]
Q += [
(281086,'Tata patronymic Di--ios',r'τατα δι[α-ω]{2}ιου'),
(285800,'Abant name candidate',r'\bαβαντ[α-ω]+'),
(345417,'exact imperial title great god',r'θεον.{0,35}μεγαν.{0,35}βουλη και ο δημος'),
(281865,'freedman with Trokondas/Arteme exact',r'τροκονδ[α-ω]*.{0,35}ελευθε[α-ω]*.{0,110}αρτεμει'),
(345947,'Hermaios patronym Soa-',r'ερμαι[α-ω]* σωα[α-ω]+'),
(281126,'financial loan formula',r'εις εκδανισμον εδωκεν'),
(281127,'Hoplōn administrative guarding',r'οπλων[α-ω]* ξενωνος.{0,110}παραφυλαξ'),
(280946,'Obrolamos family',r'οβρωλαμ[α-ω]*'),
(274025,'unit name Out- after numerus',r'νουμερ[α-ω]* ουτ[α-ω]*'),
(346327,'three-letter prefix wife -dote',r'αυρηλια [α-ω]{3}δοτη\b'),
(282603,'Kendebios and Menis name',r'κενδηβ[α-ω]*.{0,25}μενι'),
(281900,'Klareia sponsor Claudius',r'κλαρει[α-ω]*.{0,45}κλαυδι'),
(346223,'Aelia Ulpiana woman',r'αιλια[α-ω]* ουλπιαν[α-ω]*'),
(275428,'wife name N--nes',r'αυρ[α-ω]*[ .]+νε[α-ω]{5}νης'),
(346169,'Moles of family named in other base',r'αμενν[α-ω]* μολε[α-ω]* αρτειμου'),
(286826,'regional partner name ending amon',r'[α-ω]{2}αμων και στρατονικ'),
(282262,'Diogenianos as physician',r'διογενιαν[α-ω]*.{0,70}ιατρ'),
(282128,'Aurelius Kop- ending po',r'αυρηλι[α-ω]* κοπα[α-ω]*πω'),
(281879,'Saloninus highest status',r'σαλων[ει]+ν[α-ω]*.{0,45}(επιφανεστατ|λαμπροτατ)'),
(312220,'chief of numbered school',r'αρχι[α-ω]* σχολης (?:πρωτης|δευτερας|τριτης|τεταρτης)'),
]
for ident,label,pat in Q:
 x=next(i for i in D if i['id']==ident)
 h=[]
 for y,t in R:
  m=re.search(pat,t)
  if m:h.append((y['id'],t[max(0,m.start()-30):m.end()+30]))
 print(ident,label,repr(pat),'hits',len(h),'other',len([z for z in h if z[0]!=ident]),'IDs',','.join(str(z[0]) for z in h[:40]))
 if a.context:
  print(' TARGET',x['metadata'],x['text'][:800])
  for z in h[:20]:print(' ',*z)
# All-corpus length constraint and competing spellings, not a name-frequency prior.
from collections import defaultdict
alts=defaultdict(set)
for x in D:
 t=re.sub(r'[\[\]()]','',x['text'])
 for m in re.finditer(r'\b([α-ω]{3}δοτη)\b',t):
  alts[m.group(1)].add((x['id'],x['region_sub']))
for name,items in sorted(alts.items()):
 print('346327 exact-three-letter prefix global',name,'records',len(items),
       'regional',[(i,r) for i,r in sorted(items) if r in ('Pisidia','Lycaonia','Cilicia')])
