# -*- coding: utf-8 -*-
"""Match constrained local PHI Greek phrases and optional relational Onomasticon patterns.
Usage: python3 script.py corpus.json onomasticon.json
Brackets stripped for search only; compare printed editions to establish surviving letters."""
import json,re,sys,html,unicodedata
def norm(t):
 return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('ς','σ')
Q={5103: ('ιερευς ηρω.? αρχηγετ', '(?=.*ιερευς)(?=.*δημοτων)(?=.*στρατιωτων)'),
5128: ('γενους.{0,15}[α-ω]{3}νειδων', 'θεοδοσι.*διου.*λακιαδ'),
5439: ('τον προσκειμενον οικον', 'ιερευς.*κηφισιευς'),
5477: ('ιερεως δημαγεν', 'καλλικρατης θεοφιλ'),
5844: ('λικιννιος φιρμο', 'πυρφορος.{0,30}ακροπολεως'),
6233: ('συμφερουσα ερμι', 'εισιδικος.{0,30}ολυμπιοδωρος'),
6381: ('δημαρχος αριστιωνος', 'αθηναι πολι[αα]δι.{0,60}γυναικα'),
6726: ('ιερεως.{0,30}ερμοτιμ', 'ερμοτιμου.{0,20}ιερευ'),
6727: ('ιερεως αισχρωνιδ', 'ευθυδημο.{0,15}αντικλε'),
6729: ('πραξιτελου.{0,10}ιμαρχου', 'ιερεως πραξιτελ'),
6733: ('επαμεινον', 'σιμυλο.{0,15}νικοστρατου'),
6999: ('λακρατειδης σωστρατου', 'θεου και θεας και ευβουλεω'),
7266: ('θεαγγελο.{0,15}ιερεως', 'τραπεζα.{0,40}κοσμουσιν'),
230258: ('κλεισθενους αθμο', 'παραλου.{0,90}στεφαν'),
230804: ('αρτεμιδος της ταυροπολ', 'νεμειν.{0,30}μεριδ.{0,50}ιεροποι'),
236366: ('απολλωνος του ζωστηρος', 'λογισασθαι τοις δημοταις'),
237883: ('μεραρχαι.{0,35}αντικλειους', 'ανειπειν αμαρυσιων'),
291032: ('λεωνιδη.{0,15}νικοκρατ', 'φιλων παρμενιωνος'),
291053: ('αθηνοδωρος αριστοβουλου', 'σμικυθος ιπποδαμαντος'),
292122: ('ιερευς σαραπιδος', 'ιερευς αγνης θεου')}
O={5128: ('θεοδοσιοσ', 'of Lakiadai .*διoυσ|of Lakiadai .*διοσ'),
5439: ('.+', 'of Kephisia .*priest'),
5477: ('καλλικρατησ', 'θεοφιλοσ'),
6233: ('συμφερουσα', 'Marathon'),
6381: ('δημαρχοσ', 'Paiania'),
6726: ('.+', 'ερμοτιμοσ'),
6733: ('επαμεινων', 'Probalinthos'),
6999: ('διονυσια', 'Ikarion|Ikaria'),
230258: ('.+', 'of Athmonon .*κλεισθενησ'),
291032: ('λεωνιδησ', 'of Phlya .*νικοκρατησ'),
291053: ('αθηνοδωροσ|σμικυθοσ', 'αριστοβουλοσ|ιπποδαμασ'),
292122: ('α[α-ω]{4}ησ|θεα[α-ω]{5,7}', 'of (Thorikos|Angele) ')}
def main():
 x=json.load(open(sys.argv[1])); a=json.load(open(sys.argv[2]))['entries']
 att=[(e['id'],norm(e['text']).replace('[','').replace(']',''),e['date_str']) for e in x if e['region_main']=='Attica']
 index=[]
 for e in a:
  s=html.unescape(re.sub('<[^>]+>','',e['details']))
  index.append((e['id'],norm(s.split(' ')[0]),norm(s),s))
 assert len(Q)==20
 for i,qs in Q.items():
  for q in qs:
   r=[(j,d) for j,t,d in att if re.search(norm(q),t)]
   print(i,q,len(r),r[:40],sep=' | ')
  if i in O:
   n,d=O[i]
   r=[(j,s) for j,m,t,s in index if re.fullmatch(norm(n),m) and re.search(norm(d),t)]
   print(i,'INDEX',len(r),r[:15],sep=' | ')
if __name__=='__main__':main()
