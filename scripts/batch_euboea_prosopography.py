#!/usr/bin/env python3
"""Targeted personnel and civic vocabulary in Euboean damaged texts."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus));R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_sub')=='Euboia']
Q=[
(80123,'Euaenetos harbour guards',r'ευαινετου λιμενοφυλακες'),
(80123,'Aristōn herald',r'κηρυξ αριστων'),
(80128,'Eukleite mother of children',r'ευκλειτει τεκνων μητρι'),
(80128,'Eusebeion spring',r'ευσεβειων κρηνης'),
(80135,'Dionysos Demotelēs priest',r'ιερεα διονυσου δημοτελους'),
(80135,'Eudoridai clan',r'γενους των ευδωριδων'),
(80726,'Kharidamos Philippos',r'χαριδαμος φιλιππου'),
(80726,'Kharidamos Demarkhos',r'χαριδαμος δημαρχου'),
(80813,'ransom captives',r'τους τα αιχμαλωτα λυσοντας'),
(80813,'council and archons',r'εις την βουλην.{0,30}τοις αρχουσι'),
(80875,'Polemon Macedonia',r'πολεμωνα.{0,90}μακηδονιην'),
(80875,'Macedonia spear',r'δουρι μακηδονιην'),
(81499,'Neiandros homonym',r'νειανδρος νειανδρου'),
(81499,'Learchos Miltiades',r'λεαρχος μιλτιαιου'),
(81507,'Theophrastos Tryphon',r'θεοφραστος τρυφων'),
(81507,'Philostratos Demeas',r'φιλοστρατος.{0,25}δημεας'),
(81514,'Damon Athenion',r'δαμων αθηνιωνος'),
(81514,'Serapis Isis Anubis',r'σαραπιδι ισιδι ανουβιδι'),
(81517,'Xenariste Arkheos',r'ξεναριστη αρχιου'),
(81517,'granddaughter Xenariste',r'θυγατριδην ξεναριστην'),
(81531,'Antipatros Abantis honor',r'αβαντιας εικονα.{0,35}αντιπατρου'),
(81531,'Egertean Chalcidian',r'εγητος χαλκιδεως'),
(81762,'Kleonymos Kleopatra',r'κλεωνυμος κλεοπατρ'),
(81762,'Nikadas Apellas',r'νικαδας απελλας'),
(81780,'Lysanias Korilos',r'λυσανιας κωριλου'),
(81780,'Artemis Enodia',r'αρτεμιδι ενοδιαι'),
(81819,'Nearchos Eupolis',r'νεαρχος ευπολις'),
(81819,'council Phanobios',r'βουλη φανοβιον'),
(81830,'equal virtue parents',r'εκ δισσων γονεων αρετην'),
(81830,'legion fifty',r'πεντηκοντα της λεγεωνος'),
(81832,'Soteros bronze worker',r'σωτηρον χαιρωνεα χαλκεοτεχνην'),
(81832,'Aidepsos ground',r'αιδηψου δαπεδον'),
(80670,'Philoxenos Aristogeiton',r'φιλοξενος αριστογειτονος'),
(80670,'Demosthenes of Lamia',r'οκλης δημοσθενους λαμιευς'),
(80721,'Oropiades Biottos',r'ωρωπιαδης βιοττου'),
(80721,'Demokrite Kallistratos',r'δημοκριτην καλλιστρ'),
(80854,'boys choregos Dionysos',r'λης παισι χορηγησας ανεθηκε διονυσ'),
(80854,'Theban flute player',r'ιας θηβαιος ηυλει'),
(80832,'Paramonos Petraion Kritodemos',r'παραμονος.{0,30}πετρος.{0,25}κριτοδη'),
(80832,'Kritodemos Tamynai',r'κριτοδη[α-ω]*.{0,30}ταμυνηθεν'),
]
for target,label,pat in Q:
 hits=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
 print(target,label,len(hits),','.join(str(x['id']) for x,m in hits if x['id']!=target))
 if a.context:
  for x,m in hits[:12]:print(' ',x['id'],x.get('metadata',''),m)
G=[
(80670,'-okles Demosthenes Lamia exact',r'\b[α-ω]*οκλης δημοσθενους λαμιευς'),
(81514,'Damon son Athenion',r'\bδαμων αθηνιωνος\b'),
(81780,'Lysanias Korilos',r'\bλυσανιας κωριλου\b'),
(81832,'Soteros Chaeronean',r'σωτηρ[α-ω]* χαιρωνε'),
(81531,'Egetos Chalkideus',r'εγητος χαλκιδε'),
(80128,'Eusebeion phrase',r'ευσεβειων κρηνης'),
(81499,'Learchos son Miltiades',r'λεαρχος μιλτιαιου'),
]
for target,label,pat in G:
 hits=[(x,m.group()) for x in D if (m:=re.search(pat,re.sub(r'[\[\]()]','',x['text'])))]
 print('global',target,label,len(hits),','.join(str(x['id']) for x,m in hits))
 if a.context:
  for x,m in hits[:15]:print(' ',x['id'],x.get('metadata',''),m)
