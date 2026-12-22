#!/usr/bin/env python3
"""Contextual checks of damaged inscriptions; restores no letters by itself."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus))
def norm(s): return re.sub(r'[\[\]()]','',s).replace('0','')
R=[(x,norm(x['text'])) for x in D]
REGION='Cyclades, excl. Delos'
Q=[(77268, 'καλλε[α-ω]* επικτητου', 'επιστ[α-ω]*.{0,55}προσσκηνιου'),
 (77274, 'ανθυπατον κασιανον', 'επικτητου'),
 (77293, 'κτησιπυλη αθηνιδος', 'στρατονικη'),
 (77311, 'χαριτιου τας φλ. ερωτος', 'αντερωτος του φιλωνος'),
 (77312, 'τιβεριωι κλαυδιωι κυρειναι', 'γεμελλω'),
 (77317, 'πολχρου', 'προκλος προκλου'),
 (77330, 'ευπολεμον ευθυμενιδου', 'φανομαχον χαρμιδου'),
 (77333, 'βοτων ειπε', 'κομαι[α-ω]*.{0,10}εμενιωι'),
 (77338, '[α-ω]*σθενης ταμιας', 'πρωτωι μετα τα ιερα'),
 (77355, 'αρχοντος αρχελαου', 'νεομηδης προσθενου'),
 (77356, '[α-ω]*ρατων αισχρωνος', 'ανδρας σταδιον'),
 (77360, 'θρασυξενου του παρωνος', 'ουαριος διονυσιος'),
 (77362, 'κτησιμενους γλαυκου', 'επινε[ιη]κου φιλοχαρους'),
 (77365, 'μικκιαδη[α-ω]*', 'αρχερμο'),
 (77377, 'μενωνος', 'ηπια δωρα'),
 (77378, 'αντιφανου του θρασωνιδου', 'αγαλλιων και παμφιλα'),
 (77380, 'ημητριος λατιμου', 'δημυνα'),
 (77388, 'θεοφρων διφανου', 'διφανου'),
 (77430, 'θοαντος γοργος', 'τρεφελεω'),
 (77496, 'πραξικλεους γυναικα', 'αγριππεινης σεβαστης')]
for target,p1,p2 in Q:
 print('TARGET',target)
 for pat in [p1,p2]:
  match=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
  hits=[(x,m) for x,m in match if x['region_sub']==REGION]
  print('  ',pat,'local',len(hits),','.join(str(x['id']) for x,m in hits),'global',len(match))
  if a.context:
   for x,m in hits[:20]:print('    ',x['id'],x['date_str'],x['text'][:320])
