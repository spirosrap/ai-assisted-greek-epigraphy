#!/usr/bin/env python3
"""IAph2007 source loci tested against regional PHI; records may be duplicate editions."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus))
R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_sub')=='Caria']
Q=[
('12.705','Athenagoras son of Athenagoras Eumachos',r'αθηναγορ[α-ω]* αθηναγορ[α-ω]* του ευμαχου'),
('12.705','Papias alias ending ppon',r'παπι[α-ω]* τον και [α-ω]*ππον'),
('3.4','Zenon with Euthymos/Eudamos patronym',r'ζηνων[α-ω]* ευ(?:θυμ|δαμ)[α-ω]*'),
('3.4','Zenon of Agathas',r'ζηνων[α-ω]* του αγαθα'),
('8.11','Pyrrhic contest or dancer',r'πυρρ[ιυ][χκ][α-ω]*'),
('8.11','Aurelius Sym- performers',r'αυρ[α-ω]*[ .]+συμ[α-ω]*.{0,35}(νικη|ορχη|πυρρ)'),
('8.233','Milon and Hermias sons Milon',r'μιλων[α-ω]* και ερμια[α-ω]* οι μιλωνος'),
('8.233','dedication construction word after Milon',r'οι μιλωνος.{0,35}(εκ των ιδιων|εργ[α-ω]*|εποιησ|ανεθηκ)'),
('1.187','Septimius Chares Aineios',r'σεπτιμι[α-ω]* χαρ[α-ω]* αινει[α-ω]*'),
('1.187','Flavius Diogenes Hypselos genealogy',r'φλαουι[α-ω]* διογεν[α-ω]* υψηλ[α-ω]*'),
('11.60','Apollonios Marcianus Asiarch',r'απολλωνι[α-ω]* μαρκιαν[α-ω]*.{0,55}ασιαρχ'),
('11.60','Philemonieia games',r'φιλημονι[α-ω]*'),
('8.270','Jordanes funerary poetic wording',r'απο φυτλη[α-ω]*|κρυοεσσα'),
('8.270','death snatching epithet',r'ωκυ[α-ω]*.{0,30}ηρπασ'),
('15.5','gold ounces two fine',r'χρυσου (?:ουγκια[α-ω]*|ουνκια[α-ω]*) δυο'),
('15.5','denying burial without my consent',r'βουληθειη ενθαψαι.{0,40}δωσει'),
('11.104','Dionysios Papylos',r'διονυσι[α-ω]* παπυλ[α-ω]*'),
('11.104','Zeus Nineudios',r'δι[οα][α-ω]* νινευδ[α-ω]*'),
('2.110','Antonius Priscus governor',r'αντωνι[α-ω]* πρισκ[α-ω]*.{0,35}ηγεμ'),
('2.110','governor in metropolis formula',r'ηγεμ[α-ω]* εν τη μητροπολ'),
('1.131','Helladios governor',r'ελλαδι[α-ω]*.{0,40}ηγεμον|ηγεμον[α-ω]*.{0,40}ελλαδι'),
('1.131','Carians set statue in return',r'καρες.{0,20}στη[α-ω]*.{0,20}αμειβ'),
('1.107','priests crown vs crown priests',r'στεφανουσιν οι.{0,45}ιερ'),
('1.107','crown with local ethnic',r'στεφανουσι[α-ω]*.{0,30}αφροδισι'),
('1.154','temple formula around metha',r'μεθα.{0,35}αφροδει|αφροδει[α-ω]*.{0,35}μεθα'),
('1.154','dedication goddess and demos',r'αφροδ[ει]+τ[α-ω]*.{0,30}δημ[α-ω]*'),
('8.407','epic phrase civil strife',r'εμφυλιον δηριν|ενφυλιον δηριν|ολεσιπτολ'),
('8.407','governor eulogy drives out strife',r'δηριν.{0,25}εξελασ'),
('8.905','service place term',r'κονητρ[α-ω]*|διακονητρ[α-ω]*'),
('8.905','holy city Christian epithet',r'πολεω[α-ω]*.{0,20}χριστου'),
('13.149','Hypsikles Adrastos',r'υψικλε[α-ω]* αδραστ[α-ω]*'),
('13.149','7th tenure with Hypsikles',r'στεφανηφορ[α-ω]*.{0,25}υψικλε|υψικλε[α-ω]*.{0,35}στεφανηφορ'),
('12.303','Menodotos son Alexander',r'μενοδοτ[α-ω]* αλεξανδρου|μηνοδοτ[α-ω]* αλεξανδρου'),
('12.303','alias Asios or Dios',r'\b(?:ασιος|διος|σιος) χαιρε'),
('8.262','name near saint',r'ερμι[α-ω]*.{0,50}τον αγιον'),
('8.262','dedication to saint',r'τον αγιον [α-ω]*'),
('8.256','Hadrian Olympios Sebastos',r'ολυμπ[ιει]+[α-ω]*.{0,30}σεβαστ'),
('8.256','Zeus Megistos Olympios',r'δι[ιι]+.{0,45}μεγιστ[α-ω]*.{0,25}ολυμπ'),
('8.263','holy footprints mortuary',r'τα ιχνη των αγι|τα ιχνη των αγε'),
('8.263','Parakletos judgement day',r'παρακλ[α-ω]*.{0,40}ημερ[α-ω]* κρ[ει]+σεως'),
]
Q += [
('12.705','Papias any alias',r'παπι[α-ω]*.{0,20}(?:τον|ο|του) και'),
('12.705','locally attested -ippos names',r'\b[α-ω]+ιππ[οω][νς]\b'),
('12.303','global-shape nodotos in Caria',r'\b[α-ω]{2}νοδοτος\b'),
('12.303','candidate Asios in Caria',r'\bασι[οω][α-ω]*\b'),
('1.187','Chares family in Caria',r'χαρ[α-ω]* αινει[α-ω]*'),
('13.149','Hypsikles nearby Adrastos with arbitrary patronym span',r'υψικλε[α-ω]*.{0,30}αδραστ|αδραστ[α-ω]*.{0,30}υψικλε'),
('8.256','Olympios Hadrian irrespective spelling',r'(?:ολυμπ[α-ω]*.{0,45}αδριαν|αδριαν[α-ω]*.{0,45}ολυμπ)'),
]
for no,label,pat in Q:
 hits=[]
 for x,t in R:
  m=re.search(pat,t)
  if m:hits.append((x['id'],x.get('metadata',''),t[max(0,m.start()-25):m.end()+25]))
 print(no,label,repr(pat),'hits=',len(hits),'IDs=',','.join(str(h[0]) for h in hits[:40]))
 if a.context:
  for h in hits[:16]:print(' ',*h)
