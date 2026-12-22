"""Test Attic votive fragments against normalized Greek inscriptions and current Athenian Onomasticon. Exact name length only when a counted lacuna is printed."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={
6924:[('[α-ω]{10}οσ','of Kydathenaion.*s. καλλιπποσ'),('.+','of Kydathenaion.*s. καλλιπποσ')],
6689:[('κρατινοσ','Otryne'),('φαιδριπποσ','.*')],
5790:[('μενεκλειδησ','θεοφημοσ'),('σ[α-ω]+','of Acharnai.*f. .*|of Acharnai.*d. .*μενεκλειδ')],
7197:[('ιππολοχιδησ','θρασυμηδησ'),('συμενοσ','.*')],
6317:[('σωσικρατεια','.*'),('αλκετησ','ευαγιων'),('φιλια','ευαγιων')],
235518:[('.+','of Otryne.*s. απολλοδωροσ'),('απολλοδωροσ','of Otryne')],
6315:[('σατυροσ','ηφαιστιοσ'),('κρατεια','Agryle'),('ηφαιστιοσ','σατυροσ')],
291695:[('[α-ω]{11}','of Paiania.*s. απολλοδωροσ'),('.+','of Paiania.*s. απολλοδωροσ')],
6937:[('μνησικλησ','επικρατησ'),('[α-ω]{6}','of Amphitrope|of Amphitrope?')],
290895:[('επιγενησ','of Acharnai'),('[α-ω]{4}οσ','s. αριστειδησ')],
4565:[('καλλιμαχοσ','of (Halai|Halimous|Halai|Alopeke)'),('φιλιπποσ','of Pa|of Pallene'),('μενιπποσ','of P')],
6990:[('στησικρατησ','.*'),('ηρακλειδησ|ηρακλειτοσ','ζακορ|zakor')],
5448:[('.*ησ','of Gargettos.*s. ερμογενησ'),('ερμογενησ','of Gargettos'),('.*','of Marathon.*s. δημητριοσ')],
6691:[('αλεξιμ.*','of Cholargos')],
6155:[('[α-ω]{8}|[α-ω]{5}ιοσ','of Besai.*s. θεοφιλοσ|of Besa.*s. θεοφιλοσ'),('θεοπειθησ','θεοφιλοσ'),('θεοφιλοσ','of Besa')],
6126:[('ηγησιασ','ηγησιπποσ'),('λυσιασ','of Erchia'),('λυσιασ','ηγησιασ')],
6905:[('καλαιδησ','.*'),('λυτιδησ|λυτισ','.*')],
290988:[('λακρατειδησ','of Paiania'),('λακρατειδησ','.*')],
6657:[('δηλοφανησ','of Cholargos'),('λυσιμαχη','δηλοφανησ'),('.*','d. δηλοφανησ'),('φανοστρατοσ','of Cholargos')],
235514:[('τιμοκρατησ','s. τιμο'),('ευξενοσ','of Thorai'),('γνιφωνιδησ','σημιων')],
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
  for pat in ('τιμοκρατης τιμο[α-ω]+','αλεξιμ[α-ω]+ χολαργ','[α-ω]+ απολλοδωρου παιανι','[α-ω]+ απολλοδωρου οτρυν','[α-ω]+ καλλιππου κυδαθην','δηλοφανης','λακρατειδης [α-ω]+ παιανι'):
   hits=[(r['id'],m.group(0)) for r in corpus if (m:=re.search(pat,r['text']))]
   print('PHI',pat,len(hits),hits[:20],sep=' | ')
