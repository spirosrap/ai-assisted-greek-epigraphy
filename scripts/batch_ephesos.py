#!/usr/bin/env python3
"""Targeted Ephesos text restoration checks in the Ionian PHI corpus."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus));R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_sub')=='Ionia']
Q=[
(256084,'Marios Septimios Marion',r'μαρι[α-ω]* σεπτιμι[α-ω]* μαριων'),
(256090,'procurator Epirus and Cappadocia',r'επαρχειας ηπειρου.{0,75}καππαδοκιας'),
(255957,'Pyrilampes son Echedamas',r'πυριλαμπ[α-ω]* εχεδαμαντ'),
(255980,'gerousia claims owed debts',r'οφειλομεν[α-ω]*.{0,30}γερουσια'),
(255981,'envoys Agathenor Menodotos',r'αγαθηνωρ μηνοδοτ'),
(255995,'Mandrylos son -enos',r'μανδρυλ[α-ω]* [α-ω]*ενου'),
(256091,'sacrificial allocations to sacred house',r'ιερω οικω.{0,45}ιερονεικ'),
(255940,'Aphrodisiasts association',r'κοινον των αφροδισιαστ'),
(255983,'gerousia envoy Nicaea',r'συντυχ[α-ω]* μοι εν νεικαια'),
(256124,'Xanthos Pasikrates friend',r'ξανθ[α-ω]*.{0,85}πασικρατ'),
(256119,'Mithridates Modesta couple',r'μιθριδατ[α-ω]*.{0,30}μοδεστα'),
(255969,'Eurydemos son Orsippos',r'ευρυδημ[α-ω]* ορσιππ'),
(256079,'Priscus tabularius fostermother',r'πρεισχ[α-ω]* ταβλαρι'),
(255951,'Charites five citizens',r'χαιριτ[α-ω]*.{0,40}πολιτα[α-ω]* πεντε'),
(256121,'Sambathios son Ioudas',r'σαμ[βπ]αθ[α-ω]* ιουδα'),
(255992,'Ouliades and Aratos',r'ουλιαδ[α-ω]*.{0,45}αρατ[α-ω]*'),
(255984,'Germanicus envoy Tiberius Claudius',r'γερμανικ[α-ω]*.{0,110}τιβερι[α-ω]* κλαυδι'),
(255963,'Phauidas with Arsinoe',r'φαυιδ[α-ω]*.{0,50}αρσινοη'),
(256128,'hemp workers tomb care',r'κανναβαρ[α-ω]*.{0,35}συνεργασ'),
(256076,'Tatianus Demostratus governor Crete',r'τιτιαν[α-ω]* δημοστρατ[α-ω]*.{0,40}κρητης'),
]
Q += [
(256084,'Marion lifetime festival games',r'μαριων[α-ω]*.{0,80}αγωνοθετ'),
(256090,'procurator Noricum',r'επιτροπ[α-ω]*.{0,180}νωρικ'),
(255957,'Agasippos Eudamos',r'αγασιππ[α-ω]* ευδαμου'),
(255980,'privileges and gerousia debts',r'τειμια και φιλανθρωπα.{0,80}οφειλομεν'),
(255981,'Protogenes Heracleides envoys',r'πρωτογενης ηρακλειδης σωπατρ'),
(255995,'Mandrylos Polyxenos',r'μανδρυλ[α-ω]*.{0,20}πολυξεν'),
(256091,'female benefactor father gymnasium',r'φιλοδοξ[α-ω]*.{0,50}γυμνασιαρχ'),
(255940,'Aphrodisiasts gratitude formula',r'αφροδισιαστ[α-ω]*.{0,160}χαριτ'),
(255983,'title envoy Nicaea',r'πρεσβευτ[α-ω]*.{0,125}νεικαια'),
(256124,'seal in Ephesos archive',r'εκσφραγισμα απετεθη εις τα εφεσιων αρχει'),
(256119,'Mithridates Claudius family',r'κλαυδι[α-ω]* μιθριδατ'),
(255969,'court envoy useful private and public',r'παρα τωι βασιλει.{0,75}κοινηι.{0,30}ιδιαι'),
(256079,'Priscus tabularius name spelled alternatively',r'πρεισ[κχ][α-ω]* ταβ[ο]?λαρι'),
(255951,'granted five citizens',r'πολιτας πεντε ελευθερ'),
(256121,'Jewish half tomb formula',r'ημιμορι[α-ω]*.{0,50}ιουδε'),
(255992,'Aratos son Aratos and Helikon',r'αρατ[α-ω]* αρατου.{0,40}ελικων'),
(255984,'Germanicus civic envoy Ephesian',r'γερμανικ[α-ω]*.{0,100}πρεσβευτ'),
(255963,'Phauidas patronym Aris-',r'φαυιδ[α-ω]* αρισ[α-ω]*'),
(256128,'Attalos son Alexander with hemp trade',r'ατταλ[α-ω]* αλεξανδρου.{0,80}κανναβαρ'),
(256076,'Antonius Bareios priest',r'αντωνι[α-ω]* βαρηι[α-ω]*.{0,40}ιερ'),
]
Q += [
(255957,'Pyrilampes any -damantos patronymic',r'πυριλαμπ[α-ω]*.{0,20}δαμαντ'),
(256128,'Attalos as father with -leinos son',r'[α-ω]+λεινου ατταλου'),
(256128,'regional -leinos names',r'\b[α-ω]+λεινου\b'),
(255969,'royal court proxeny shared phrasing',r'διατριβ[α-ω]* παρα τωι βασιλει'),
(256121,'Sambathios Jewish testimony broad',r'σαμβαθ[α-ω]*.{0,70}ιουδ'),
(255963,'Arsinoe court patronym/name',r'παρ αρσινοη[α-ω]*'),
]
for ident,label,pat in Q:
 x=next(i for i in D if i['id']==ident);h=[]
 for y,t in R:
  m=re.search(pat,t)
  if m:h.append((y['id'],y.get('metadata',''),t[max(0,m.start()-25):m.end()+25]))
 print(ident,label,repr(pat),'hits',len(h),'other',len([z for z in h if z[0]!=ident]),'IDs',','.join(str(z[0]) for z in h[:40]))
 if a.context:
  print(' TARGET',x.get('metadata',''),x['text'][:700])
  for z in h[:12]:print(' ',*z)
