#!/usr/bin/env python3
"""Contextual checks of damaged inscriptions; restores no letters by itself."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus))
def norm(s): return re.sub(r'[\[\]()]','',s).replace('0','')
R=[(x,norm(x['text'])) for x in D]
REGION='Lesbos, Nesos, and Tenedos'
Q=[(74635, 'λευκων και οι παιδες', 'εξηκοστην απλην'),
 (74652, 'αλκιφρονι απολλωνιω', 'σμυρναιοισι ευεργεταισι'),
 (74665, 'πραξιδαμαντος', 'παιωνακτ'),
 (74676, 'ποταμωνα λεσβωνακτος', 'υπολαμψιος|απολαμψιος'),
 (74745, 'ματροφαειω θεογενειω', 'γνωσανορος ματροφαειω'),
 (74748, 'ονησιφορος αθηναιου', 'ματροβιος'),
 (74754, 'νικοκλειος και ιμερια', 'νικοκλη τον παιδα'),
 (74767, 'αρτεμιδι θερμια ευακοω', 'υδραγωγειον'),
 (74771, 'δομιτια σεκουνδα', 'νεικασις'),
 (74773, 'φλωρου αντιου', 'πυθιων διογενους'),
 (74775, 'ισιδωρος αφροδισιου', 'σαραπιδι.{0,30}ισιδι'),
 (74776, 'πομπηιος λυκαων', 'συμβιου φοιβης'),
 (74893, 'κλαυδιαν δαδα', 'γαιω.{0,30}ευεργετα παιδα'),
 (74894, 'αυδιαν μελικ', 'ποταμωνος υιω'),
 (74901, '[α-ω]*ομπηιον μακρεινον', 'νεον θεοφανην'),
 (74903, 'πομπηιαν αγριπινιλλαν', 'μαρκω πομπηιω μακρεινω'),
 (74917, 'λογγον διονυσοδωρον', 'ερμολαου το'),
 (74928, 'ηρακλειδαν ηρακλειδα', 'αγαθημερου του ποπλιου στρατονεικου'),
 (75233, 'κυδαρεταν ταν τειμη', 'πραξιλαω τω ευδαμω|μελαντα τω πραξιλαω'),
 (75483, 'αυλου τετρηνιου', 'θυγατηρ σεξτου')]
for target,p1,p2 in Q:
 print('TARGET',target)
 for pat in [p1,p2]:
  match=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
  hits=[(x,m) for x,m in match if x['region_sub']==REGION]
  print('  ',pat,'local',len(hits),','.join(str(x['id']) for x,m in hits),'global',len(match))
  if a.context:
   for x,m in hits[:20]:print('    ',x['id'],x['date_str'],x['text'][:320])
