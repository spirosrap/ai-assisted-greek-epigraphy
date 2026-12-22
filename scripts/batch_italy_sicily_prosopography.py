#!/usr/bin/env python3
"""Twenty damaged Italian and Sicilian texts: local and western corpus comparisons."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus));R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_sub') in ('Italy, incl. Magna Graecia','Sicily, Sardinia')]
Q=[
(177631,'Titus Caesar titulature',r'τιτον καισαρα ουεσπασιανου'),
(177631,'censor agonothetes',r'τειμητην.{0,35}αγωνοθετην'),
(177650,'governor Pannonia',r'αντιστρατηγωι εν [α-ω0]*αννονιαι'),
(177650,'military ala cavalry',r'ανια ιππεων'),
(177652,'legio I Italica tribune',r'χειλιαρχ[α-ω]* λεγεωνος α ιταλικ'),
(177652,'Julia Augusta and architects',r'ιουλιαι σεβαστηι.{0,80}επαρχον τεκτον'),
(177670,'Philadelphia and Nikopolis athletes',r'φιλαδελφευς.{0,60}νεικοπολειτης'),
(177670,'pancration in games',r'πανκρατιον.{0,35}φιλαδελφ'),
(336223,'Elaneas and Charyllidas',r'ελανεα.{0,35}χαρυλλιδ'),
(336223,'Noila Tasina',r'νουιλ[α-ω]*.{0,40}ταισιν'),
(140504,'Dionysos and Semele',r'διονυσου και σεμελ'),
(140504,'priest Ariston',r'ιερατευοντος.{0,35}αριστωνος'),
(140508,'Herakleios Poseidios eponym',r'ηρακλειου του ποσειδιος'),
(140508,'Nikasion Philistos',r'νικασιων φιλιστου'),
(140509,'Damokles Artemon',r'δαμοκλης αρτεμωνος'),
(140509,'Herakleidas Herakleida',r'ηρακλειδας ηρακλειδα'),
(140559,'hierapolos and Philodamos',r'ιεραπολου.{0,45}φιλοδαμου'),
(140559,'Philokrates son Ariston',r'φιλοκρατ[α-ω]* του αριστω'),
(140578,'Septimius dedication palaistra',r'σεπτιμι[α-ω]*.{0,35}παλαιστραν'),
(140578,'dedication and Flavius',r'καθιερωσαντος.{0,15}φλαουι'),
(140581,'Flavius philosopher colonia',r'φιλοσοφ[α-ω]* απο κολωνειας'),
(140581,'Flavian colony Ait-',r'φλαουιας αιτ'),
(140600,'Domitius Latronianus corrector',r'ομιτιου λατρωνιανου.{0,45}επανορθωτ'),
(140600,'goodwill and kindness',r'ευνοιας πειραθεντες.{0,45}χρηστοτητος'),
(140717,'Aurelius Eutyches Cyzicus',r'αυρηλιος ευτυχης.{0,90}κυζικος'),
(140717,'Cyzicus common homeland',r'κυζικος ην μια πασι πατρις'),
(140778,'Aurelia Clodiana partner',r'αυρηλια κλωδια[α-ω]*.{0,20}σ[υ]ν?μβιος'),
(140778,'clean land and tomb building',r'χωραν καθαραν.{0,60}κοιτωνα'),
(140780,'Achilles Stratonike parents',r'αχιλ[ ]?λευς στρατονικη'),
(140780,'Aelius Achilles father',r'αιλις αχιλευς πατη'),
(175704,'Apollonios and Nymphon',r'απολλωνι[α-ω]*.{0,45}νυμφων'),
(175704,'Sosis Arist- proxenos',r'σωσις αρισ[α-ω-]*.{0,35}προξενος'),
(301173,'Sopatros and tongue',r'σοπατρ[α-ω]*.{0,40}γλοσ'),
(301173,'Phrynis',r'φρυνι[α-ω]*.{0,30}αβαρι'),
(329534,'Archedamos Aristodamos',r'αρχεδαμο αριστοδαμον'),
(329534,'Sosias Archonidas Sosias',r'σοσιας.{0,15}αρχονιδα σοσιας'),
(332331,'Aulus Matius Sextus',r'αυλου ματιου σεστου'),
(332331,'Quintus Oppius Kanakis',r'κοιντος οππις κανακις'),
(332879,'Nonius carpenter',r'νωνιος πι[α-ω-]* τεκτων'),
(332879,'fatal pillar and fate',r'ανειλε κιων και μοιρα'),
]
for target,label,pat in Q:
 hits=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
 print(target,label,len(hits),','.join(str(x['id']) for x,m in hits if x['id']!=target))
 if a.context:
  for x,m in hits[:15]:print(' ',x['id'],x.get('metadata',''),m)
# Global candidate tests, not restricted to western corpus. Exact word
# boundaries avoid nouns that merely contain the same substring.
G=[
(336223,'Melanes / Melaneus',r'\bμελαν(?:ης|ευς|εα|εος|εως|ην)\b'),
(336223,'Pellaneus / Pelleneus',r'\bπελλ[αη]νε(?:υς|α|ως|ος)\b'),
(336223,'Maryllis or Marylla names',r'\bμαρυλ[α-ω]+\b'),
(140581,'Flavian colony',r'κολωνει[α-ω]* φλαουι[α-ω]*'),
(177650,'Pannonian governor exact spelling',r'αντιστρατηγωι εν [α-ω0]*αννονιαι'),
(177652,'I Italica tribune exact spelling',r'χειλιαρχ[α-ω]* λεγεωνος α ιταλικ'),
(332879,'Nonius Pi-',r'\bνωνι[α-ω]* [πφ]ι[α-ω]+\b'),
]
for target,label,pat in G:
 hits=[(x,m.group()) for x in D if (m:=re.search(pat,re.sub(r'[\[\]()]','',x['text'])))]
 print('global',target,label,len(hits),','.join(str(x['id']) for x,m in hits))
 if a.context:
  for x,m in hits[:20]:print(' ',x['id'],x.get('metadata',''),m)
