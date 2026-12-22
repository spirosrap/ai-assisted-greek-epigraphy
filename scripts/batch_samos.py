"""Twenty direct lacuna tests in Samos/Ikaria. Usage: python3 scripts/batch_samos.py iphi.json."""
import argparse,collections,json,re
TESTS={
344480:[r'\b[α-ω]+δωρος [α-ω]+υσιμαχου\b',r'\b[α-ω]{2}υσιμαχου\b'],
343891:[r'\bηγησιας [α-ω]+στρατου\b',r'\b[α-ω]+λισ[α-ω]ος μελαιν[α-ω]+\b'],
343990:[r'\bπαρμενιων [α-ω]+λλωνος\b',r'\bνικανωρ φιλοκρατου[ςσ]\b',r'\bερμολεω[ςσ] [α-ω]+του\b'],
343940:[r'\b[α-ω]{2}λ[α-ω]{2}λαου\b',r'\b[α-ω]+λαου του αθηνοδωρου\b',r'\bδ[α-ω]{3}οκρατης\b',r'\bδιοδ[α-ω]{2}ος\b'],
344648:[r'\bμελι[α-ω]+ [α-ω]+ογενους\b',r'\bμελι[α-ω]+\b',r'\b[α-ω]+ογενους\b'],
344471:[r'\b[α-ω]*κον[α-ω]ιδου\b',r'\bθεοδοτος [α-ω]+\b'],
344641:[r'\bνικιας αριστ[α-ω]+\b',r'\bνικιας [α-ω]+\b'],
344047:[r'\bυψηχιδ[α-ω]+ διοδ[α-ω]+\b',r'\bδιοδ[α-ω]+ου\b'],
344090:[r'\bπυθο[α-ω]+\b',r'\b[α-ω]+κλειας τειμα[α-ω]+\b'],
344086:[r'\bσωσιβιου του [α-ω]+βιου\b',r'\bσωσιβιος [α-ω]+\b',r'\bαρχεπολι[α-ω]+\b',r'\b[α-ω]+ην αρχεπολιος\b'],
345001:[r'\b[α-ω]{3}λκ[α-ω]{2}\b',r'\bηγεστρατου γυναικος\b',r'\bτιμησιλεω[ςσ]?\b'],
345011:[r'\b[α-ω]{3,4}νεικη\b',r'\b[α-ω]+νεικη επιχαρμου\b',r'\bεπαγαθου νο[α-ω]+\b'],
344486:[r'\b[α-ω]{5}υν[α-ω]{2}\b',r'\bδεκμε αυλιε\b'],
344525:[r'\b[α-ω]{2}ρις νου[α-ω]+\b',r'\b[α-ω]+ρις νου[α-ω]+\b'],
344105:[r'\bχα[α-ω]{4}ανου\b',r'\bαριστομενη[ςσ]? χα[α-ω]+\b'],
344103:[r'\b[α-ω]+υσιμαχον\b',r'καισαρεια [α-ω]+'],
343961:[r'\bελπιστο[ςσ] απο[α-ω]+\b',r'\bηνιοχος ηγησιππου\b',r'\bευοδος αμ[α-ω]+\b'],
344529:[r'\bκλε[α-ω]{6} θεοφαντου\b',r'\bκλε[α-ω]+ θεοφαντου\b',r'\bκλε[α-ω]{6}\b'],
344242:[r'\b[α-ω]+στου θυγατερα μαρκου ουλπιου',r'\bουλπιου ηροφιλου\b',r'\bηροφιλου του αρχιερε[α-ω]+\b'],
344467:[r'\bδυναμις μνη[α-ω]+\b',r'\bμνη[α-ω]+\b'],
}
def main():
 p=argparse.ArgumentParser();p.add_argument('corpus');args=p.parse_args()
 rows=json.load(open(args.corpus,encoding='utf8'));idx={x['id']:x for x in rows}
 local=[x for x in rows if x.get('region_sub')=='Samos']
 for x in rows:x['norm']=re.sub(r'[\[\]()]','',x['text'])
 for id,ps in TESTS.items():
  print('\nTARGET',id,idx[id].get('metadata'),idx[id]['text'])
  for q in ps:
   for name,data in [('Samos/Ikaria',local),('All',rows)]:
    rx=re.compile(q);c=collections.Counter();ids=set()
    for x in data:
     for m in rx.finditer(x['norm']):c[m[0]]+=1;ids.add(x['id'])
    print(name,q,sum(c.values()),len(ids),c.most_common(20),sorted(ids)[:35])
 print('Composite five-letter gap, 344648: candidate combinations of separate attested lexical strings, not personal pair witnesses')
 for name,data in [('Samos/Ikaria',local),('All',rows)]:
  tokens=set(w for x in data for w in re.findall(r'[α-ω]+',x['norm']))
  first=sorted(w for w in tokens if re.fullmatch(r'μελι[α-ω]{1,4}',w))
  last=sorted(w for w in tokens if re.fullmatch(r'[α-ω]{1,4}ογενους',w))
  print(name,[(a,b) for a in first for b in last if len(a)-4+len(b)-7==5])

if __name__=='__main__':main()
