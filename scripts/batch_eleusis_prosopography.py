"""Test Eleusinian fragments against normalized Greek inscriptions and current Athenian Onomasticon. Exact name length only when a counted lacuna is printed."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={
346526:[('αθηνοδωροσ','γο[α-ω]{3,7}'),('γο[α-ω]{5}','αθηνοδωροσ')],
346532:[('ευθ.*','Eleusis'),('.*θων','Eleusis.*ευθ'),('[α-ω]{2,3}ξιαδησ','Paiania'),('ευθ[α-ω]+','of Eleusis')],
346724:[('μενεδημοσ','ιερεια|priest|ιερευ|Eleusis')],
346888:[('διονυσιοσ|διονυσοδωροσ','κλ.*|claudius')],
346651:[('.*ημοσ','Myrrhinous.*συμμαχοσ'),('.*ιοσ','Agnous.*λυσιστρατοσ'),('.*ξιαδησ','Paiania.*αλεξιοσ'),('.*ιχιδησ','Rhamnous'),('[α-ω]{2,3}ξιαδησ','Paiania'),('.*ιχιδησ','τυχιχ|τυχιχιδ')],
346686:[('.*διοσ','Melite.*επιγενησ'),('αριστομαχοσ','Melite.*σθενελοσ'),('ηρακλειτοσ','Halimous.*δημοστρατη')],
346902:[('λυσιστρατη','Kerameis|Kerameikos'),('πο[α-ω]+','λυσιστρατη')],
346525:[('δωροθεοσ','Eleusis'),('.*μαχοσ','Eleusis.*δωροθεοσ')],
229690:[('[α-ω]{5}μαχοσ','ξενοκλησ'),('φαιναρετη','λεο'),('βοιδιον','.*')],
346928:[('.*','ιουνιοσ.*hieroph|ιουνιοσ.*ιεροφαντ'),('φ[α-ω]+','κορνηλια.*ιουν')],
346684:[('κρατησ','of Marathon'),('.*δησ','Marathon.*κρατησ')],
346690:[('θεοδωροσ','χαρικλησ'),('.*','Phyle.*παυσανιασ'),('[α-ω]{6}σ','s. αγαθοκλησ'),('.*','s. παυσανιασ')],
346721:[('δημ.*','Anaphlystos')],
346858:[('.*δησ|.*δουσ','Hamaxanteia')],
346904:[('φλαβιανοσ','Kephisia.*ουιψαν'),('λαιλιανη','αιολιων')],
346907:[('θρασυλλοσ','Cholleidai'),('λαοδαμεια','κλειτοσ')],
346708:[('γονο.*','ιεροφαντ|hierophant'),('γονο.*','.*')],
346586:[('νικοκρατησ','χαρησ'),('[α-ω]{4}χαρησ','νικοκρατησ')],
347005:[('λ[α-ω]{4}','κλ[.]? λ|κλαυδιοσ λ|claudius'),('λ[α-ω]+','κλ[.]? λ.*archon|κλαυδιοσ λ.*archon')],
347010:[('επαφροδιτοσ','gymn|γυμνασ')],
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
  for pat in ('τυ[α-ω]ιχιδ','τυ[α-ω]{0,2}ιχιδ','αρβιρος','[α-ω]+ξιαδης αλεξι','[α-ω]+ημος συμμαχ','αθηνοδωρος γο','νικοκρατ[α-ω]+ [α-ω]+χαρης'):
   hits=[(r['id'],m.group(0)) for r in corpus if (m:=re.search(pat,r['text']))]
   print('PHI',pat,len(hits),hits[:20],sep=' | ')
