"""Twenty genuine northern Anatolian damaged readings. Usage: python3 scripts/batch_northern_anatolia.py iphi.json."""
import argparse,collections,json,re
TESTS={
278195:[r'\bδη[α-ω]ονος\b',r'\bευανδρος δη[α-ω]+\b'],
278976:[r'\bπα[α-ω]{2}ου\b',r'\bτιτθα [α-ω]+\b'],
278053:[r'\bκο[α-ω]{4}πωλης\b',r'\bκο[α-ω]+πωλ[α-ω]+\b'],
277951:[r'\bρου[α-ω]+ριαν\b',r'\bρου[α-ω]+ρια\b'],
279423:[r'\bβαλια[α-ω]+\b',r'\bειενκιμ[α-ω]+\b'],
280045:[r'\bταον[α-ω]+νη\b',r'\bλονγε[α-ω]+\b'],
279300:[r'\bαν[α-ω]{3}ετιου\b',r'\bαν[α-ω]+ετιου\b',r'\bτερτια [α-ω]+\b'],
278554:[r'\b[α-ω]{3}πω\b',r'\bαιλιω [α-ω]+πω\b',r'\bαιλιω σωσιβιω\b'],
342669:[r'\bελ[α-ω]{2}ωρος\b',r'\bπετρωνιος [α-ω]+\b'],
266891:[r'\bταυρο[α-ω]{2}τηνος\b',r'\bταυρο[α-ω]+την[α-ω]+\b'],
266734:[r'\bκικ[α-ω]ου\b',r'\bκωμης κικ[α-ω]+\b'],
268072:[r'\bευ[α-ω]{2}μις\b',r'\bευ[α-ω]+μις\b'],
267454:[r'\b[α-ω]λι[α-ω]ανασου\b',r'\bακυλας [α-ω]+\b',r'συστηματο[ςσ] κηπουρων'],
266798:[r'\bδι[α-ω]{2}δι\b',r'\bδι[α-ω]+δι τη [α-ω]+ θυγατρι'],
279150:[r'\bλακκην[α-ω]+\b',r'προστειμου τη πολει',r'\bλακκην[α-ω]+ [α-ω]+\b'],
265458:[r'\bλι[α-ω]{2}ου\b',r'\bδωμειτιος [α-ω]+\b'],
266091:[r'\bαυ[α-ω]{2}δος\b',r'\bιουλιος αυ[α-ω]+\b'],
265446:[r'\bαν[α-ω]{2}νιος\b',r'\bφαρνακης [α-ω]+\b'],
265342:[r'\bχα[α-ω]ουων\b',r'\bταριταρ[α-ω]+\b'],
266167:[r'\bελεθ[α-ω]δος\b',r'\bελε[α-ω]+δος\b',r'\bφλορεντιαν[α-ω]+\b'],
}
def main():
 p=argparse.ArgumentParser();p.add_argument('corpus');args=p.parse_args()
 rows=json.load(open(args.corpus,encoding='utf8'));idx={x['id']:x for x in rows}
 for x in rows:x['norm']=re.sub(r'[\[\]()]','',x['text'])
 regions={r:[x for x in rows if x.get('region_sub')==r] for r in ('Bithynia','Galatia','Pontus and Paphlagonia')}
 for id,patterns in TESTS.items():
  x=idx[id]; print('\nTARGET',id,x.get('metadata'),x['text'])
  for q in patterns:
   reg=x['region_sub']
   for name,data in [(reg,regions[reg]),('All',rows)]:
    rx=re.compile(q); c=collections.Counter(); ids=set()
    for y in data:
     for m in rx.finditer(y['norm']):c[m[0]]+=1;ids.add(y['id'])
    print(name,q,sum(c.values()),len(ids),c.most_common(25),sorted(ids)[:30])
if __name__=='__main__':main()
