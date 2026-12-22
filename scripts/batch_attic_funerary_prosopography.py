"""Test Attic funerary fragments against normalized Greek inscriptions and current Athenian Onomasticon. Exact name length only when a counted lacuna is printed."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={
12178:[('κραναη','στρατων'),('.*λυιοσ','.*')],
12187:[('.*λισ','of Caria, Miletos.*d. λεωνιδησ'),('.*λισ','Miletos.*λεωνιδησ')],
10223:[('.*η','d. κηφισοδοτοσ'),('.*η','d. κηφισοδοροσ')],
9584:[('.*','of Perithoidai.*s. νουφραδησ'),('.*','of Potamos.*s. απολλωνιδησ')],
9744:[('δημοφιλοσ','Thorikos'),('.*','of Rhamnous.*m. δημοφιλοσ|of Rhamnous.*w. δημοφιλοσ')],
10418:[('.*','Alexandria.*s. νικανδροσ')],
13918:[('ευμαχοσ','σιβυρτιοσ'),('σιβυρτιοσ','.*')],
10961:[('α.*ισ','Herakleia.*δεξιπποσ'),('.*','Herakleia.*d. δεξιπποσ')],
9432:[('.*','of Paiania.*s. νικανδροσ'),('νικανδροσ','of Paiania')],
10008:[('μηνοδοτοσ','of Phegaia|of Phegaieis'),('απολλωνια','Sardis.*ατταλοσ')],
12437:[('.*ενησ','Neapolis.*αμεινιοσ'),('αμεινιοσ','Neapolis')],
12998:[('πολυδαμασ','.*'),('[α-ω]{4}μαχοσ','πολυδαμασ')],
10235:[('φιλ.*','d. διονυσιοσ.*m. κλειτομαχοσ'),('κλειτομαχοσ','.*')],
10779:[('.*ια','Arkadia.*αμφιαναξ|Arcadia.*αμφιαναξ'),('αμφιαναξ','.*')],
11311:[('[α-ω]{3}ανθα','Thebai|Thebes|Boiotia'),('[α-ω]{2}λικρατησ','Thebai|Thebes')],
9781:[('α.*ιοσ','of Sounion.*s. κλεοκρατησ'),('τιμοκλεια','ιεροκλειδησ')],
12590:[('σωτειρα','δαμαρετοσ'),('νικομαχοσ','σωτειρα')],
9024:[('καλλινικη|καλλινεικη','φιλωτασ'),('.*','καικιλι.*καλλιν')],
12035:[('[α-ω]{4}δωρα','Miletos.*ευημεροσ'),('ευποροσ','Miletos.*φιλιπποσ')],
9999:[('φορυσκοσ','αριστοκλησ'),('αριστ.*','of Phaleron.*s. αριστοκλησ')],
}
def main():
 A=json.load(open(sys.argv[1]))['entries']
 rows=[]
 for e in A:
  s=html.unescape(re.sub('<[^>]+>','',e['details']))
  name=re.split(r' of | from ',s,maxsplit=1)[0].split()[0] if s.split() else ''
  rows.append((e['id'],norm(name),norm(s),s))
 assert len(Q)==20
 for i,qs in Q.items():
  for np,dp in qs:
   h=[(a,s) for a,n,t,s in rows if re.fullmatch(norm(np),n) and re.search(norm(dp),t)]
   print(i,np,dp,len(h),h[:15],sep=' | ')
if __name__=='__main__':
 main()
 if len(sys.argv)>2:
  corpus=json.load(open(sys.argv[2]))
  for pat in ('κραναη στρατων','[α-ω]+ απολλωνιδου ποταμι','[α-ω]+ νικανδρου αλεξανδρ','[α-ω]+ νικανδρου [α-ω]*παιανι','[α-ω]+ αμεινιου νεαπολιτ','πολυδαμας [α-ω]+μαχου','[α-ω]+ αμφιανακτος αρκαδ','[α-ω]+ κλεοκρατους σουνι','[α-ω]+ ευημερου μιλησι','φορυσκος αριστοκλεους',r'\b[α-ω]{3}ανθα\b',r'\b[α-ω]{2,3}λικρατεος\b',r'\b[α-ω]+(?:η|α) κηφισοδωρου\b'):
   hits=[(r['id'],m.group(0)) for r in corpus if (m:=re.search(pat,r['text']))]
   print('PHI',pat,len(hits),hits[:20],sep=' | ')
