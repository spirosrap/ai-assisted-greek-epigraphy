"""Test Attic associations fragments against normalized Greek inscriptions and current Athenian Onomasticon. Exact name length only when a counted lacuna is printed."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={
4689:[('.*','of Rhamnous.*s. διογνητοσ'),('.*','of Pallene.*s. φιλων'),('.*χοσ','s. μηνοδοτοσ')],
4662:[('.*κλησ','s. αλεξ'),('.*οδωροσ','of Kolonai')],
4648:[('.*σοσ','of Alopeke.*γναθ'),('.*σ','of Atene.*τηλεγνωτοσ')],
4703:[('.*','of Melite.*s. φιλων'),('γοργιπποσ','ευδημοσ')],
4702:[('ερμειασ','ζωπυροσ'),('αντερωσ','ζωσιμοσ'),('επιτυχοσ','ζωπυροσ')],
4700:[('διοτιμοσ|θεοφιλοσ','διοδωροσ'),('λυσανδροσ','θεωροσ')],
4714:[('αττικοσ','χαρησ'),('ζηνων','of Kydathenaion'),('τρυφων','κελαδοσ')],
4715:[('χαιρεασ','of Gargettos'),('πρειμοσ','of Rhamnous')],
4675:[('θεοφιλοσ','ιπποκρατησ'),('φιλιστιδησ','εμπεδοσ')],
4410:[('.*','s. μουσωνιοσ'),('νεκταριοσ','μουσωνιοσ')],
4404:[('συμφοροσ','of Marathon'),('.*','of Marathon.*s. .*νοσ')],
4564:[('αρχικλησ','s. ηρακλ'),('επικτασ','επαφροδιτοσ')],
4439:[('.*οσ','s. συμφερων'),('.*οσ','s. παραμονοσ')],
4933:[('μαλθακη','λεωστρατοσ'),('λεωστρατοσ','of Alopeke')],
4407:[('αριστοκλησ','διονυσιοσ'),('λεωνιδησ|επαφροδιτοσ','ευφροσυνοσ')],
4573:[('φιλα','ζωπυροσ'),('φλαμενια','αρεστοσ')],
4567:[('ιεροκλησ','s. ιερο'),('φιλων','s. σωφ'),('σμικυθοσ','s. σ')],
4412:[('.*οσ','s. νικιασ'),('[α-ω]{5}ων','s. ελιξ'),('.*ων','s. ελιξ'),('.*ησ','s. χαρμιδησ')],
4638:[('.*','of Halimous'),('.*','of Thria.*s. .*τοσ')],
4589:[('.*','of Oa.*s. λεωνιδησ'),('.*','of Diomeia.*s. τιμασιθεοσ'),('.*','of Kydathenaion.*s. θρασυλεων'),('.*','of Aixone.*s. αριστοδημοσ')],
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
  for pat in ('\\b[α-ω]+ διογνητου ραμν', '\\b[α-ω]+ φιλωνος παλλη', '\\b[α-ω]+ θρασυλεοντος κυδα', '\\b[α-ω]+ τιμασιθεου διομε', '\\b[α-ω]+ μουσωνιου', '\\b[α-ω]+ αντικλεους μελιτ', '\\b[α-ω]+ ελικος'):
   hits=[(r['id'],m.group(0)) for r in corpus if (m:=re.search(pat,r['text']))]
   print('PHI',pat,len(hits),hits[:20],sep=' | ')
