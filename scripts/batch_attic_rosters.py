"""Attic public rosters: exact strings and gap-length name candidates; bracketed supplements remain in the normalized index, so check the source."""
import sys,json,re,html,unicodedata as ud
Q={
230881:[r'\bπρωτομαχος ερμιππ[α-ω]+\b',r'\bαμεινιας λυσα[α-ω]+\b',r'\bχαρισανδρος χαρικλ[α-ω]+\b'],
230887:[r'\b[α-ω]{3}ικρατης\b',r'\b[α-ω]{3}φανης\b',r'\bαυτοβ[οου]+λος\b'],
230889:[r'\bαυτοβουλος αυτ[α-ω]+\b',r'\bδιογενης ευθυ[α-ω]+\b',r'\b[α-ω]{3}νιχος αριστοκλειδ[α-ω]+\b'],
230891:[r'\bπανταινος ευθυ[α-ω]+\b',r'\b[α-ω]{4}κλης αντιφαν[α-ω]+\b',r'\bαινεας φυγ[α-ω]+\b'],
230892:[r'\b[α-ω]{5}ιος λαμπτρ[α-ω]+\b',r'\bκωμεας\b',r'\bβλεπαιος\b',r'\bαρχεβιος.{0,45}λαμπτρ[α-ω]+\b'],
230893:[r'\bκαλλικλης γνιφ[α-ω]+\b',r'\bπρωτομαχος χιων[α-ω]+\b',r'\bονητωρ μενε[α-ω]+\b'],
230894:[r'\b[σλ]ωστρατος ολυμπιοδωρ[α-ω]+\b',r'\bαντιμενης.{0,20}αλωπεκ[α-ω]+\b',r'\bθεογενης στιβων[α-ω]+\b'],
230902:[r'\b[α-ω]{6}λεως ιππων[α-ω]+\b',r'\bκρατιστολεως ιππων[α-ω]+\b',r'\b[α-ω]{6}τος παυσιδ[α-ω]+\b',r'\b[α-ω]{6}νος θρασυμηδ[α-ω]+\b'],
230908:[r'\bμητροδοτος\b',r'\bμητροδωρος\b',r'\bβλεπυρος πειθανδρ[α-ω]+\b',r'υπηρετης μητροδ[α-ω]+'],
230910:[r'\b[α-ω]{4}πειθης αρχιν[α-ω]+\b',r'\bφιλιππος αντιφημ[α-ω]+\b',r'\bθουκριτιδης καλλι[α-ω]+\b'],
230913:[r'\b[α-ω]{2}ινιππος\b',r'\bχαρισανδρος πολυκλης\b',r'\bδοκιμος ισοκρατης τεισανδρος\b'],
230914:[r'\bαθηνοδωρος νουμηνι[α-ω]+\b',r'\bαυτοβουλος αυτοσοφ[α-ω]+\b',r'\bσωστρατος σμικυθ[α-ω]+\b'],
230917:[r'\b[α-ω]{2}κλης\b',r'\bανδροκλειδης φυσων\b',r'\bδρακαλιων\b'],
230919:[r'\b[α-ω]{5}οκλιτου\b',r'\b[α-ω]{5}ησιππου\b',r'\bευαγιων\b'],
230923:[r'\bσωστρατιδης εκφαντ[α-ω]+\b',r'\b[α-ω]+ εκφαντ[α-ω]+\b',r'\bπολυκλης εορτι[α-ω]+\b'],
230925:[r'\bθρασυλλος λεοντε[α-ω]+\b',r'\bτιμοδημος κηφισοδοτ[α-ω]+\b',r'\bθουδοσιος\b'],
230926:[r'\b[α-ω]{4}οκλης νικοκλ[α-ω]+\b',r'\b[α-ω]{3}υκλης οινοβι[α-ω]+\b',r'\b[α-ω]{4}στρατος νικοστρατ[α-ω]+\b'],
4325:[r'\bασκληπιοδοτος σωσιστρατ[α-ω]+\b',r'\bμυστικος ελευσεινι[α-ω]+\b',r'\bφιλιστειδης φιλιστειδ[α-ω]+\b'],
294731:[r'\bσωτελης νικοδ[α-ω]+\b',r'\b[α-ω]+ ασωπ[α-ω]+\b',r'\bεχεσθενης εχεσθεν[α-ω]+\b'],
4365:[r'\bελβιδι[α-ω]+ σεκουνδ[α-ω]+\b',r'\bισοχρυσος παλληνευς\b',r'\bφιλιστειδης.{0,25}κορνηλιος\b'],
}
def main():
 rows=[(r,re.sub(r'[\[\]()]','',r['text'] or '')) for r in json.load(open(sys.argv[1],encoding='utf8')) if r.get('region_main')=='Attica']
 assert len(Q)==20 and set(Q)<={r['id'] for r,t in rows}
 for id,patterns in Q.items():
  for p in patterns:
   rx=re.compile(p)
   h=[(r['id'],r['date_str'],m.group()) for r,t in rows for m in rx.finditer(t)]
   print(id,p,len({v[0] for v in h}),h[:25],sep=' | ')
def check_onomasticon(path):
 data=json.load(open(path,encoding='utf8'))
 print('ONOMASTICON',data['version'],len(data['entries']))
 matches=[]
 for e in data['entries']:
  detail=e['details']
  if 'Lamptr' not in detail: continue
  m=re.search(r'<a[^>]*>(.*?)</a>',detail)
  if not m: continue
  name=html.unescape(re.sub(r'<[^>]+>','',m[1]))
  normalized=''.join(c for c in ud.normalize('NFD',name.lower()) if not ud.combining(c))
  if re.fullmatch(r'[α-ω]{5}ιος',normalized):
   matches.append((e['id'],name,detail))
 print('Exact 8-letter -ιος matches mentioning Lamptrai:',len(matches))
 for row in matches: print(*row,sep=' | ')
if __name__=='__main__':
 main()
 if len(sys.argv)>2: check_onomasticon(sys.argv[2])
