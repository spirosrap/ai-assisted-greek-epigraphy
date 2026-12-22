# coding: utf-8
"""100 exact contextual prosopography tests for Attica (sweep 17).
N: headword missing, given second word and demotic/ethnic.
F: patronymic missing or damaged, known headword and origin.
D: origin missing, known headword and patronymic.
Input PHI corpus and Athenian Onomasticon.
Genitive-to-nominative variants deliberately broad; substring matches in
index require manual relationship and sex/date validation. No length
inference from dashes. Brackets flagged in corpus hits; no match is proof."""
import sys,re,json,html,unicodedata as u,collections
Q = {10744: ['N', 'αλεξανδρου', 'απολλωνιατης', 'ι.*σ', 'Apollonia', 'man'],
11360: ['N', 'ζηνοδοτου', 'ιοπιτης', '.*', 'Ioppe|Joppa', 'man'],
12133: ['N', 'ιππαρχου', 'μιλησια', '.*ηριασ', 'Miletos', 'woman'],
9096: ['N', 'συμμαχου', 'λευκονοευς', '.*', 'Leukonoion', 'man'],
10875: ['N', 'σελευκου', 'δαμασκηνος', '.*', 'Damaskos|Damascus', 'man'],
8416: ['N', 'ικεσιου', 'ερμειος', '.*', 'Herm(os|eios)', 'man'],
9252: ['N', 'μεναλκου', 'μυρρινουσιος', '.*', 'Myrrhinous', 'man'],
9130: ['N', 'διονυσιου', 'μαραθωνιος', '.*', 'Marathon', 'man'],
9115: ['N', 'απολλωνιου', 'μαραθωνι', '.*', 'Marathon', 'man'],
8425: ['N', 'δημαρχου', 'εροιαδης', '.*σ', 'Eroiadai', 'man'],
11792: ['N', 'αγαθεινου', 'μιλησια', '.*', 'Miletos', 'woman'],
12933: ['N', 'σκοπελου', 'τυριος', '.*', 'Tyros|Tyre', 'man'],
12715: ['N', 'ζωπυρου', 'σεριφιος', '.*', 'Seriphos', 'man'],
9921: ['N', 'ευθυδικου', 'τρικορυσιος', '.*', 'Trikorynthos', 'man'],
9841: ['N', 'φανοστρατο', 'στειριευς', '.*λειδησ', 'Steiria', 'man'],
12688: ['N', 'πτολεμαιου', 'σαμοθραιξ', '.*', 'Samothrake|Samothrace', 'man'],
9894: ['N', 'λυσικλειδου', 'σφηττιος', '.*', 'Sphettos', 'man'],
8817: ['N', 'δερκιππου', 'κοθωκιδης', 'ω.*σ', 'Kothokidai', 'man'],
8584: ['N', 'αγορου', 'θορικιω', '.*', 'Thorikos', 'man'],
10677: ['N', 'σελευκου', 'αντιοχευς', '.*', 'Antioch', 'man'],
12103: ['N', 'ηρωιδου', 'μιλησια', '.*', 'Miletos', 'woman'],
12659: ['N', 'θεοπομπου', 'σαλαμινια', '.*', 'Salamis', 'woman'],
12739: ['N', 'θεοδωρου', 'σιδωνια', '.*', 'Sidon', 'woman'],
11556: ['N', 'ευπορου', 'κυρηναιος', '.*', 'Kyrene|Cyrene', 'man'],
10847: ['N', 'απολλωνιου', 'βυζαντιος', 'σ.*οσ', 'Byzantion', 'man'],
12670: ['N', 'φιλαδελφου', 'σαλαμινιος', '.*', 'Salamis', 'man'],
12603: ['N', 'αυλου', 'ρωμαιος', '.*', 'Rom(e|an)', 'man'],
8532: ['N', 'φιλισκου', 'ευωνυμευς', '.*', 'Euonymon', 'man'],
9388: ['N', 'αφροδεισιου', 'παιανιευς', '.*', 'Paiania', 'man'],
9565: ['N', 'διονυσιου', 'πεντεληθεν', '.*', 'Pentele', 'man'],
9202: ['N', 'ευκαρπου', 'μελιτευς', '.*', 'Melite', 'man'],
11056: ['N', 'ερασινου', 'ηρακλεωτις', 'ε.*', 'Herakleia', 'woman'],
11132: ['N', 'λευκιου', 'ηρακλεωτης', '.*', 'Herakleia', 'man'],
11906: ['N', 'ερμοδωρου', 'μιλησια', 'γ.*η', 'Miletos', 'woman'],
9818: ['N', 'χαριου', 'σουνιεως', '.*λισ', 'Sounion', 'woman'],
9167: ['N', 'τιμοθεου', 'μαραθωνιος', '.*οδημοσ', 'Marathon', 'man'],
11477: ['F', 'καλλιστω', 'ευωνυμεως', '.*ου', 'Euonymon', 'woman'],
9568: ['F', 'γαλατεια', 'περγασηθε', '.*', 'Pergase', 'woman'],
10754: ['F', 'ισιδοτος', 'αραδιος', '.*', 'Arados', 'man'],
10781: ['F', 'αρσαμης', 'αρμενιος', '.*τητου', 'Armenia', 'man'],
12669: ['F', 'τρυφη', 'σαλαμινια', '.*κλεουσ', 'Salamis', 'woman'],
9685: ['F', 'σωκρατιδης', 'προσπαλτιος', '.*', 'Prospalta', 'man'],
9732: ['F', 'πολεμων', 'ραμνουσιος', '.*πειθου', 'Rhamnous', 'man'],
12047: ['F', 'ευσεβης', 'μειλησιος', '.*', 'Miletos', 'man'],
9733: ['F', 'στρατοκλης', 'ραμνουσιος', '.*ωσ', 'Rhamnous', 'man'],
9684: ['F', 'συντροφος', 'προσπαλτιος', '.*', 'Prospalta', 'man'],
9321: ['F', 'κλεαριστη', 'οηθεν', '.*', 'Oe', 'woman'],
11969: ['F', 'ειρηνη', 'ειλησια', '.*κλεουσ', 'Miletos', 'woman'],
11996: ['F', 'επιγονη', 'μιλησια', '.*', 'Miletos', 'woman'],
12524: ['F', 'ανδρεας', 'περινθιος', '.*', 'Perinthos', 'man'],
11987: ['F', 'ωρος', 'μιλησιος', '.*κλεουσ', 'Miletos', 'man'],
11617: ['F', 'πυθοκρατη', 'λαοδικεως', 'ρα.*ου', 'Laodikeia', 'woman'],
10318: ['F', 'σαραπιας', 'αγκυρανη', 'σ.*ονοσ', 'Ankyra', 'woman'],
12477: ['F', 'φιλινος', 'ολυνθιος', '.*', 'Olynthos', 'man'],
10510: ['F', 'απολλωνιος', 'αντιοχευς', '.*δοντοσ', 'Antioch', 'man'],
12267: ['F', 'ολυμπος', 'μειλησιος', '.*σχιου', 'Miletos', 'man'],
10934: ['F', 'πυρρα', 'εφεσια', '.*εου', 'Ephesos', 'woman'],
12471: ['F', 'κηφισοδωρος', 'ολυνθιος', '.*δοσ', 'Olynthos', 'man'],
8794: ['F', 'φρυνιων', 'κηφισιευς', '.*', 'Kephisia', 'man'],
10014: ['F', 'καλλιστιον', 'φηγουσιου', '.*δημου', 'Phegous', 'woman'],
11914: ['F', 'γναθαινα', 'μιλησια', '.*γενου', 'Miletos', 'woman'],
11109: ['F', 'εισιδωρα', 'ηρακλεωτις', 'δημ.*ου', 'Herakleia', 'woman'],
12577: ['F', 'ευνους', 'πτολεμαιευς', '.*ωνοσ', 'Ptolemais', 'man'],
12413: ['F', 'δωρημα', 'μιτυληναια', '.*', 'Mytilene', 'woman'],
9979: ['F', 'θρασυβουλη', 'φαληρεως', '.*δωρου', 'Phaleron', 'woman'],
8537: ['F', 'ολης', 'ευωνυμευς', '.*στρατου', 'Euonymon', 'man'],
292950: ['N', 'ακταιο', 'πειραιεως', '.*', 'Peiraieus', 'woman'],
11389: ['N', 'απολλωνιδου', 'καρυστιος', '.*σων', 'Karystos|Carystos', 'man'],
8315: ['N', 'αισχινου', 'φηγουσιου', '.*', 'Phegous', 'woman'],
7231: ['N', 'φιλλακου', 'αιτωλος', '.*οκλησ', 'Aitolia', 'man'],
236407: ['N', 'ξανθιου', 'θημακευς', '.*δωροσ', 'Thymak|Themak', 'man'],
293118: ['N', 'νικητου', 'ραμνουσιος', '.*', 'Rhamnous', 'man'],
293130: ['N', 'ζωπυρου', 'μειλησιος', '.*οσ', 'Miletos', 'man'],
290639: ['N', 'νουμηνιου', 'αμισηνος', 'ηφαιστ.*', 'Amisos', 'man'],
8302: ['N', 'λυσανιου', 'δειραδιωτης', '.*', 'Deiradiotai', 'man'],
231418: ['N', 'θρασωνιδου', 'αιθαλιδου', '.*', 'Aithalidai', 'woman'],
231632: ['N', 'ητροδωρου', 'παιανιεως', '.*', 'Paiania', 'woman'],
236821: ['N', 'αριστοδικου', 'παρωιος', '.*', 'Paros', 'man'],
236556: ['N', 'αριστονικου', 'μιλησια', '.*νη', 'Miletos', 'woman'],
236542: ['N', 'λευκιου', 'ηρακλεωτης', '.*ησ', 'Herakleia', 'man'],
231577: ['N', 'ερμολαου', 'λαμπτρευς', '.*ενοσ', 'Lamptrai', 'man'],
291676: ['N', 'μητροδωρου', 'συπαληττιον', '.*', 'Sypalettos', 'man'],
231601: ['N', 'θεοδωρου', 'κυδαθηναιεως', '.*αρετη', 'Kydathenaion', 'woman'],
231589: ['N', 'αντικρατου', 'μαραθωνιου', '.*', 'Marathon', 'woman'],
4683: ['N', 'επαινετου', 'κηφισιευς', '.*', 'Kephisia', 'man'],
8534: ['N', 'φιλωνος', 'ευωνυμεως', '.*η', 'Euonymon', 'woman'],
8694: ['N', 'επιχαρος', 'κεφαληθεν', '.*', 'Kephale', 'man'],
8831: ['N', 'θεαγγελου', 'εκ κοιλης', '.*', 'Koile', 'man'],
8838: ['N', 'μοιραγενου', 'εκ κοιλης', '.*η', 'Koile', 'woman'],
8822: ['N', 'μνησιμαχου', 'κοθωκιδου', '.*', 'Kothokidai', 'uncertain'],
9316: ['N', 'μητροφανους', 'οηθεν', '.*α', 'Oe', 'woman'],
9072: ['N', 'αριστιωνος', 'λευκονοευς', '.*', 'Leukonoion', 'man'],
9271: ['N', 'βακχιου', 'εκ μυρρινουντης', '.*', 'Myrrhinoutta', 'man'],
9264: ['N', 'χαρμαντιδου', 'μυρρινουσιου', '.*', 'Myrrhinous', 'man'],
9726: ['N', 'κηφισοκλεους', 'ραμνουσιου', '.*', 'Rhamnous', 'woman spouse'],
9059: ['N', 'φιλομηλου', 'λαμπτρεως', '.*χη', 'Lamptrai', 'woman'],
12512: ['N', 'διογενου', 'περγαμηνου', '.*', 'Pergamon', 'woman spouse'],
12635: ['F', 'αριστοκλης', 'σαλαμινιος', 'ε.*', 'Salamis', 'man'],
13515: ['D', 'δαμασιστρατη', 'πολυκλειδου', '.*', 'Athens', 'woman'],
11948: ['N', 'διονυσιου', 'μιλησιου', '.*', 'Miletos', 'uncertain']}
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
def clean(t):
 return ' '.join(re.sub(r'[^α-ω\- ]',' ',norm(t).replace('[','').replace(']','')).split())
def stems(g):
 g=norm(g);v={g}
 for tail,replacements in [('ου',['οσ','ασ','ησ','ουσ']),('ουσ',['ησ','οσ']),('οσ',['οσ','ησ','ων','ηρ']),('ονοσ',['ων']),('ιδου',['ιδησ','ιδασ']),('ους',['ησ']),('εωσ',['ευσ']),('ο',['οσ','ησ']),('ωνοσ',['ων']),('ατοσ',['ασ','ατησ'])]:
  if g.endswith(tail):v.update(g[:-len(tail)]+x for x in replacements)
 return v
def main():
 x=[e for e in json.load(open(sys.argv[1])) if e['region_main']=='Attica']
 a=json.load(open(sys.argv[2]))['entries']
 ix=[]
 for e in a:
  s=html.unescape(re.sub('<[^>]+>','',e['details']))
  ix.append((e['id'],norm(s.split(' ')[0]),norm(s),s))
 inv=collections.defaultdict(list); lookup={}
 for e in x:
  j=e['id'];t=clean(e['text']);lookup[j]=e
  for token in set(t.split()):
   inv[token].append((j,t))
 for i,(mode,n,d,m,loc,sex) in Q.items():
  n,d,m,loc=map(norm,(n,d,m,loc))
  if mode=='N':
   p=r'(?<![α-ω])([α-ω]+) '+re.escape(n)+' '+re.escape(d)+r'(?![α-ω])'
   cand=inv[n];v=stems(n)
   # family mention marked in index; broader relation including spouse, parent;
   # a mention alone is not kinship in desired direction.
   ip=[(j,name,s) for j,name,t,s in ix
      if re.fullmatch(m,name) and re.search(r'\b(?:'+loc+r')\b',t)
      and any(re.search(r'(?<![α-ω])'+re.escape(w)+r'(?![α-ω])',t) for w in v)]
  elif mode=='F':
   p=r'(?<![α-ω])'+re.escape(n)+r' ([α-ω]+) '+re.escape(d)+r'(?![α-ω])'
   cand=inv[n];ip=[(j,name,s) for j,name,t,s in ix if name==n and re.search(r'\b(?:'+loc+r')\b',t)]
  else:
   p=r'(?<![α-ω])'+re.escape(n)+' '+re.escape(d)+r' ([α-ω]+)(?![α-ω])'
   cand=inv[n];ip=[(j,name,s) for j,name,t,s in ix if name==n and any(re.search(r'(?<![α-ω])'+re.escape(w)+r'(?![α-ω])',t) for w in stems(d))]
  # Direct kinship tags, separate from broad index search. Their relation
  # semantics are index conventions, not claims that person and monument match.
  related=[]
  for j,name,t in ip:
   if mode=='N':
    tags='s' if sex=='man' else 'd' if sex=='woman' else 's|d'
    if re.search(r'(?<![a-z])(?:'+tags+r')\. (?:[α-ω]+ )?(?:'+ '|'.join(map(re.escape,sorted(v)))+r')(?![α-ω])',norm(t)):related.append((j,name,t))
   elif mode=='F':
    if re.search(r'(?<![a-z])(?:s|d)\. [α-ω]',norm(t)):related.append((j,name,t))
  hits=[]
  for j,t in cand:
   if j==i:continue
   for z in re.finditer(p,t):
    if not re.fullmatch(m,z[1]):continue
    # raw match status, punctuation collapsed but editorial signs retained
    raw=' '.join(re.sub(r'[^α-ω\[\]\- ]',' ',norm(lookup[j]['text'])).split())
    hits.append((j,lookup[j]['date_str'],z[1],z.group() in raw))
  print(json.dumps({'id':i,'mode':mode,'given':n,'origin':d,'partial':m,'role':sex,'date':lookup[i]['date_str'],'corpus':hits,'index':ip,'direct_relations':related},ensure_ascii=False))
if __name__=='__main__':
 assert len(Q)==100
 main()
