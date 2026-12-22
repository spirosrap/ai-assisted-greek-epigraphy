"""Test Roman ephebic fragments against normalized Greek inscriptions and current Athenian Onomasticon. Exact name length only when a counted lacuna is printed."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={
4230:[(r'[α-ω]{5}νησ',r'kestroph|κεστροφ'),(r'σωστρατοσ',r'Pallene.*νικιασ')],
4256:[(r'[α-ω]{5}ωνιοσ',r'εμπορικ'),(r'[α-ω]{3}μοσ',r'θεοδοσι.*|Peiraieus.*θεοδοσ'),(r'φιλων',r'επει|Epieikidai.*αριστονικ')],
4257:[(r'[α-ω]{3}τατοσ',r'Berenikidai'),(r'[α-ω]{3}τατοσ',r'αβρων'),(r'διονυσιοσ',r'Berenikidai.*αβρων')],
4259:[(r'.*δησ',r'Gargettos.*gymn|Gargettos.*γυμνασ'),(r'ζωσιμοσ',r'Athmonon.*ζωιλοσ')],
4264:[(r'.+',r'Epieikidai.*2027'),(r'αφροδισιοσ',r'Athmonon.*2027')],
4265:[(r'ισιδωροσ',r'(Kolon|Kollytos).*φιλοξενοσ'),(r'φιλαθηναιοσ',r'2028'),(r'ευτυχιδησ',r'εμπορικ')],
4268:[(r'αθηναγορασ',r'ονησιμοσ|ονασοσ|ονησιφοροσ'),(r'διοδοτοσ',r'απολλωνιοσ|απολλοδωροσ')],
4271:[(r'διονυσιοσ',r'αρχέλαοσ'),(r'νεικομαχοσ|νικομαχοσ',r'Eupyridai')],
4272:[(r'.*εροσ',r'Miletos.*αρτεμων'),(r'υγεινοσ',r'Miletos.*αργειοσ'),(r'ευημεροσ',r'Miletos.*ζωιλοσ')],
4273:[(r'ζωπυροσ',r'Agryle'),(r'προσδοκιμοσ',r'2036')],
4275:[(r'ευγραμμοσ',r'επικτητοσ'),(r'ερμιασ',r'Marathon.*τρυφων')],
4279:[(r'.*δωροσ',r'Lamptrai'),(r'[α-ω]{5}δωροσ',r'Lamptrai'),(r'απολλωνιοσ',r'Kephisia.*2042'),(r'ασκληπιαδησ',r'αυλακιων')],
4301:[(r'[α-ω]{5}οσ',r'λυκισκοσ'),(r'.*ασ',r'δωροθεοσ'),(r'ευβουλοσ',r'λυκισκοσ')],
4303:[(r'[α-ω]{6}λησ',r'ονασοσ'),(r'επαφροδιτοσ|επαφροδειτοσ',r'ονασοσ'),(r'αφροδισιοσ',r'κυδαθ|Kydathenaion.*εισιδοτοσ')],
4306:[(r'[α-ω]{7}νιοσ',r'εποριστοσ|ευποριστοσ'),(r'.*οσ',r'Leukonoion.*ισιδωροσ'),(r'ισιδωροσ',r'Leukonoion.*αφθονητοσ')],
4310:[(r'.*ογενησ',r'Athmonon'),(r'ευοδοσ',r'δορυφοροσ'),(r'λυκανων',r'2073')],
4311:[(r'[α-ω]{4}οσ',r'2074'),(r'αρτεμων|στεφανοσ',r'ευτακτοσ')],
4312:[(r'.+',r'Trikorynthos.*ευνομοσ'),(r'θεμιστοκλησ',r'Halai.*2075'),(r'φιλοκρατησ',r'Halai.*ιουν')],
4331:[(r'.+',r'Euonymon.*παραμονοσ'),(r'.+',r'Anagyrous.*μουσαιοσ'),(r'.+',r'Kephisia.*συμφοροσ')],
4336:[(r'ευφραντιδησ',r'επιτυγχανων'),(r'φιλομουσοσ',r'ευτυχιδησ'),(r'θεοτιμοσ',r'αβασκαντοσ')],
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
if __name__=='__main__':main()
