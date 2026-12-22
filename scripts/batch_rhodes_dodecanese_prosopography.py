#!/usr/bin/env python3
"""Targeted name/office/gap tests in Rhodes and southern Dodecanese."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus));R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_sub')=='Rhodes and S. Dodecanese']
Q=[
(138547,'Leon Aristarchos',r'λεων αρισταρχου'),
(138547,'Damokrates Leon',r'δαμοκρατης λεοντος'),
(138554,'Damokrates Nikostratos',r'δαμοκρατευς του νικοστρατου'),
(138554,'Athena Nike gods',r'αθαναι νικαι και τοις αλλοις θεοις'),
(138563,'Mnasimbrote Damagoras',r'μνασιμβροτη δαμαγορα'),
(138563,'Mnasimbrote wife',r'γυναικος μνασιμβροτης'),
(138652,'Samiades Samiadeus',r'σαμιαδης σαμιαδευς'),
(138652,'adoptive Sosigenes',r'υοθεσιαν δε σωσιγενευς'),
(138655,'Alexandros Sosou Askalonites',r'αλεξανδρον σωσου ασκαλωνιταν'),
(138655,'Pleron Antiochene',r'πληρωνος αντιοχεα'),
(138679,'Parmenis Daemon daughter',r'παρμενιδος.{0,40}δαημων'),
(138679,'Kleino mother',r'κλεινω ματηρ'),
(138702,'Poseidoniasts Asklepiasts',r'ποσειδανιασταν και ασκλαπιασταν'),
(138702,'Thallos Syra',r'θαλλους συρας'),
(139023,'Theudoros Physkios',r'θευδωρου φυσκιου'),
(139023,'wife Kleonis',r'γυναικος αυτου κλεωνιδος'),
(139194,'Verania Nikassa',r'ουηρανια νεικασσα'),
(139194,'daughter adoption Kratidas',r'θυγατροποιιαν δε κρατιδα'),
(139280,'Hippikon Timapolis',r'ιππικων τιμαπολιος'),
(139280,'priest Apollo Erethimios',r'ιερευς απολλωνος ερεθιμιου'),
(139316,'Letodoros Letodorou',r'λητοδωρος λητοδωρου'),
(139316,'Timasagoras Timostratos',r'τιμασαγορας τιμοστρατ'),
(139389,'Tharsagoras Sosipatros',r'θαρσαγορας σωσιπατρου'),
(139389,'adoptive Anaxagoras',r'υοθεσιαν δε αναξαγορα'),
(139435,'Thrasylokhos father',r'θρασυλοχος θρασυλοχου'),
(139435,'Onomastos Polykrates',r'ονομαστος πολυκρατευς'),
(139481,'Timagoras Timagorou',r'τιμαγορας τιμαγορα'),
(139481,'Arkhokrates Simias',r'αρχοκρατευς.{0,30}σιμια'),
(139486,'Kharidamos Apollonios',r'χαριδαμος απολλωνιου'),
(139486,'Kharidamos son Dionysios',r'χαριδαμος διονυσιου'),
(139512,'Aelius Ant- Palaiopolites',r'αιλιον αντι[α-ω-]* παλαιοπολειταν'),
(139512,'Menestratos friend founder',r'μενεστρατος τον φιλον και κτητορα'),
(139549,'Leandros Kallikrates',r'λεανδρον καλλικρατευς'),
(139549,'Lindian Athena dedication by son',r'υπερ του πατρος αθαναι λινδιαι'),
(139563,'Zosimos Sarios',r'ζωσιμος σαριος'),
(139563,'Euphrosynos Sosipolis',r'ευφροσυνος.{0,35}σωσιπολις'),
(189897,'Samothrakiasts Nikostrateion',r'σαμοθραικιασταν νικο[ ]?στρατειων'),
(189897,'ship companions trierarch',r'συνστρατευσαμενων υπο τριηραρχον'),
(190973,'Timokrates Hegemon adoption',r'τιμοκρατευς του αγημονος καθ υοθεσιαν δε λυσιστρατου'),
(190973,'Timokrates father/adoptive broad',r'τιμοκρατ[α-ω]* αγημονος καθ υοθεσιαν δε λυσιστρατ'),
]
for target,label,pat in Q:
 hits=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
 print(target,label,len(hits),','.join(str(x['id']) for x,m in hits if x['id']!=target))
 if a.context:
  for x,m in hits[:12]:print(' ',x['id'],x.get('metadata',''),m)
