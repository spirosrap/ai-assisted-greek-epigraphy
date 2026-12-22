"""Test Attic civic fragments against normalized Greek inscriptions and current Athenian Onomasticon. Exact name length only when a counted lacuna is printed."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={
3122:[('φιλο[α-ω]{3}σ','.*'),('.+','of Probalinthos.*s. αριστομαχοσ'),('.*','of Trikorynthos.*s. λυσιπονοσ')],
2823:[('επ.*','of Acharnai.*s. θεοφανησ')],
2375:[('.*σ','of Phyle.*s. ευφρων'),('δεξιθεοσ','of Hamaxanteia')],
2639:[('.*κλησ','Amphipolis.*σωταιροσ'),('δημοφιλοσ','of Acharnai')],
2771:[('λυσανιασ','s. νικ'),('.*','s. θεοδωροσ')],
2765:[('φανο.*','.*'),('διογνητοσ','of Erchia')],
2995:[('.*','of Kondyle'),('φιλοξεν.*','.*')],
3121:[('.*','s. μοτελησ'),('κλεαρχοσ','σωσιστρατοσ'),('σιμαλοσ','.*')],
2565:[('νικοστρατοσ','of Kollytos'),('φιλεασ','αντιγενησ')],
3254:[('.*θενησ','of Kothokidai.*s. κλεινιοσ'),('.*','of Kothokidai.*κλεινιοσ')],
2984:[('.*','of Euonymon.*kosmet|of Euonymon.*κοσμητ')],
3132:[('.*','of Phrearrhioi.*archon|of Phrearrhioi.*archon')],
3168:[('σω.*σ','of Phlya'),('αλκιμοσ','διφιλοσ')],
3234:[('δεξιχαρισ','s. φι'),('στρατιοσ','of Phegaia')],
3209:[('.*','of Lamptrai.*s. .*ανιασ'),('απολλοφανησ','of Pergase'),('καλλων','of Sypalettos.*αντιπατροσ')],
2953:[('.*','of Lamptrai.*s. .*ρατησ')],
2320:[('.*κλησ','of Erchia.*hipparch|of Erchia.*ιππαρχ'),('δημοχαρησ','of Paiania')],
2327:[('.*ησ','of Paiania.*epistat'),('νικοστρατοσ','of Pallene.*φιλοστρατοσ')],
2640:[('π.*','Histiaia.*διοφαντοσ|Histiaia.*διοφαντησ')],
3273:[('.*κρατησ','αγνων'),('.*','of Erchia.*σιμαλιων'),('θεοξενιδησ','απολλοδωροσ|ασκληπιοδωροσ')],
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
  for pat in ('\\b[α-ω]+ αριστομαχου προβαλ', '\\b[α-ω]+ θεοφανους αχαρν', '\\b[α-ω]+ ευφρονος φυλασ', '\\b[α-ω]+ κλεινιου κοθωκ', '\\b[α-ω]+ [α-ω]+ανιου λαμπτρ', '\\b[α-ω]+ διοφαντου ιστιαι', '\\b[α-ω]+ [α-ω]+ρατους λαμπτρ'):
   hits=[(r['id'],m.group(0)) for r in corpus if (m:=re.search(pat,r['text']))]
   print('PHI',pat,len(hits),hits[:20],sep=' | ')
