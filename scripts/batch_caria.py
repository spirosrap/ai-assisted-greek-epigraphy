"""Iasos/Caria uncertain-name and ethnicity tests. Usage: python3 scripts/batch_caria.py corpus.json.
Queries count literal normalized occurrences; records and editorial reconstructions are not independent witnesses.
"""
import argparse,collections,json,re
TESTS={
 258959:[r'\bσωσιβιο[ςυ] (?:του )?[α-ω]+'],
 258957:[r'\bποσειδιππο[ςυ] (?:του )?[α-ω]+',r'\bποσειδιππο[ςυ] (?:του )?αν[α-ω]+'],
 258985:[r'\bιπποκρατης [α-ω]+',r'\bιπποκρατης διονυσ[α-ω]+',r'\bδιονυσι[α-ω]+\b'],
 258937:[r'\bερμωνακτ[οα][α-ω]* του [α-ω-]+'],
 258960:[r'\bπ[α-ω]{3}της\b',r'\b[α-ω]+ θευδοτου\b'],
 258972:[r'\b[α-ω]+ του ειρηναιου του λεπτινου',r'\b[α-ω]+ (?:του )?απολλοδωρου\b',r'\b[α-ω]+ (?:του )?ειρηναιου\b'],
 259010:[r'\bμενοιτιος δημητριου',r'\b[α-ω]{5}σευς\b',r'\bμυλασευς\b',r'\bδιονυσιος [α-ω]{5}νου\b'],
 258866:[r'\bαυτοφιλο[ςν] παυσι[α-ω-]*',r'\bπαυσικ[α-ω-]+'],
 258908:[r'\bαστυνομο[ςυ] (?:του )?[α-ω-]+',r'απολλωνος του μετα [α-ω]+'],
 258938:[r'\b[α-ω]{5}φιλου\b',r'\b[α-ω]{5}φιλου (?:του )?αρτεμ[α-ω]+'],
}
def main():
 p=argparse.ArgumentParser();p.add_argument('corpus');a=p.parse_args()
 rows=json.load(open(a.corpus,encoding='utf8'))
 caria=[x for x in rows if x.get('region_sub')=='Caria']
 iasos=[x for x in caria if (x.get('metadata') or '').startswith('IIasos')]
 print('Caria',len(caria),'I.Iasos',len(iasos),'all',len(rows))
 for x in rows:x['norm']=re.sub(r'[\[\]()]','',x['text'])
 for id,patterns in TESTS.items():
  print('\nTARGET',id,next((x['metadata'] for x in iasos if x['id']==id),'?'))
  for q in patterns:
   for name,data in [('Iasos',iasos),('Caria',caria),('All',rows)]:
    n=collections.Counter();ids=set()
    for x in data:
     for m in re.finditer(q,x['norm']):
      n[m[0]]+=1;ids.add(x['id'])
    print(name,q,'occurrences',sum(n.values()),'records',len(ids),'forms',n.most_common(20),'IDs',sorted(ids)[:30])
if __name__=='__main__':main()
