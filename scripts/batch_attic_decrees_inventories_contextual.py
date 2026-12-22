# -*- coding: utf-8 -*-
"""Match constrained local PHI Greek phrases and optional relational Onomasticon patterns.
Usage: python3 script.py corpus.json onomasticon.json
Brackets stripped for search only; compare printed editions to establish surviving letters."""
import json,re,sys,html,unicodedata
def norm(t):
 return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('ς','σ')
Q={2578: ('αντιφων κοροιβου', 'αρχεστρατος αθμονευς'),
2772: ('[α-ω]+κλειδου του στρατηγου', 'νεαιος'),
2909: ('σμικρον φιλινου', 'διι τωι σωτηρι και τηι αθηναι'),
3001: ('ζωιλος ζωιλου φλυευς', 'λυκινος νικωνος'),
3136: ('μετα φαναρχιδην', 'προκλης περι'),
3172: ('βακχυλος φιλωνιδου', 'στρατων αντιμαχου'),
3223: ('θεοδοτος θεοδοτου κηφισ', 'αναξικρατους ελευσιν'),
3253: ('λαχων ιερευς ασκληπιου', 'μυρρινουσιος.{0,45}συμπροεδροι'),
3285: ('ιερα τα εν γαργηττιωι', 'τας δαπανας οι πρυτανεις'),
3352: ('πολεμου και ειρηνης και κατα γην', 'αληοι.{0,15}πολιτειαν'),
3701: ('ταμιαι.{0,30}αναξικρατους', 'μελανωπωι στεφανου'),
3703: ('εφεσιοι αριστειον τηι αθηναι', 'στεφανος.{0,25}τον δημον τον αθηναιων'),
3710: ('ταμιων.{0,30}κτησικλεους', 'κοσμον τον κανηφορικον'),
3712: ('εκ της τεφρας εξε', 'χρυσωτης.{0,20}ελαβεν'),
3714: ('ελλειπουσων.{0,30}αρχοντα αργυρ', 'ταμιαις.{0,20}ηγημονος'),
3723: ('ακρωτηριω δυο', 'πεπλο.{0,30}θυμελ'),
3747: ('περιποικιλον εμ πλαισιωι', 'αριστη δημοστρατου'),
3753: ('νικησου.{0,30}οφθαλμοι', 'ειρηνης κνημη'),
3754: ('ευφραγορα.{0,30}μηνοφιλο', 'ηδυλη δραχμ'),
3886: ('τειχοποιοι οι επι δημοστρατο', 'μισθω θαρσια')}
O={2578: ('αρχεστρατοσ', 'of Athmonon'),
2772: ('.*κλησ', 'strategos|general'),
3001: ('λυκινοσ|ζωιλοσ', 'νικων|φλυ'),
3136: ('προκλησ', 'περι[α-ω]+'),
3172: ('.+', 'of Kephisia .*φιλων\\b|of Eleusis .*φιλωνιδησ'),
3223: ('.+', 'of Eleusis .*αναξικρατησ|of Halai .*χαραιχοσ'),
3701: ('νικοτελησ', 'secretary'),
3710: ('.+', 'of Halai .*μελησιοσ'),
3747: ('αριστη', 'δημοστρατοσ'),
3886: ('θαρσιασ', '.*')}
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
