"""Corpus tests for twenty actual lacunae in Phrygia/Lydia. Usage: python3 scripts/batch_phrygia_lydia.py iphi.json."""
import argparse,collections,json,re
TESTS={
272668:[r'\b[α-ω]+ιππον μενανδρου\b',r'\b[α-ω]{4}ιππον\b'],
272442:[r'\bμενελαον [α-ω]+τιμου\b',r'\b[α-ω]{4}οτιμου\b'],
270889:[r'\bδιονυσιου [α-ω]{2}νους\b',r'\b[α-ω]+νους θυγατερα\b',r'\b[α-ω]{2}νους θυγατερα\b'],
271822:[r'εισοι?σει τω ταμειω',r'εισοι?σει τω ταμειω [α-ω]+'],
272548:[r'\bσωσο[α-ω]{2}λης\b',r'\bσωσο[α-ω]+λης γλυκωνος\b',r'\bσωσιτελ[α-ω]+\b'],
272777:[r'\bδημοσθενης [α-ω]+ πατρι\b',r'\bδη[α-ω]+τω\b',r'\bδη[α-ω]+ω πατρι\b'],
272097:[r'\bαν[α-ω]{2}ος ο αδελφος\b',r'\bαν[α-ω]{2}ος\b'],
271173:[r'\bφιλιππου τετουνι[α-ω]+\b',r'\bτετουνι[α-ω]+\b',r'\bφιλ[α-ω]+ του γραμματεως\b'],
264321:[r'\bλυ[α-ω]ιου\b',r'\bλυ[α-ω]ιον\b'],
270651:[r'\bαπολλωνιος και αλεξανδρος και ονησιμος\b',r'\bονησιμος απολλ[α-ω]+\b'],
264369:[r'\bμηθυ[α-ω]{2}ου\b',r'\bμηθ[α-ω]+\b',r'\bαρτεμιδωρ[α-ω]+ μηθυ[α-ω]+\b'],
348898:[r'\bαμμιον σιμωνος\b',r'\bαμμιον [α-ω]+ η και [α-ω]+\b',r'\bμα[α-ω]{3}\b'],
349061:[r'\bμε[α-ω]{2}ουκιου\b',r'\bμενουκι[α-ω]+\b',r'\b[α-ω]+ουκιου αρτεμιδωρου\b'],
264044:[r'\bκο[α-ω]{2}ο[σς]\b',r'\bμενεκρατου επικλην\b'],
264098:[r'\bμητροδωρος [α-ω]+νικου\b',r'\bπλουτ[α-ω]+στρατου\b',r'\b[α-ω]+νικου\b'],
348405:[r'\bερμης ανδρο[α-ω]+ου\b',r'\bανδρο[α-ω]+ου\b'],
348832:[r'\bον[α-ω]{5}ρω\b',r'\bτελεσφοριαν[α-ω]+\b'],
263406:[r'\bολυμπ[α-ω]+\b',r'\bσερουειλι[α-ω]+\b'],
349013:[r'\b[α-ω]+ος μαξιμιλλιανος ανθυπατος\b',r'μαξιμιλλιανος ανθυπατος'],
264269:[r'\bιουλ[α-ω]{3}νος\b',r'\bηλιοδωρα\b'],
}
def main():
 p=argparse.ArgumentParser();p.add_argument('corpus');args=p.parse_args()
 rows=json.load(open(args.corpus,encoding='utf8'))
 groups={r:[x for x in rows if x.get('region_sub')==r] for r in ('Phrygia','Lydia')}
 indexed={x['id']:x for x in rows}
 for x in rows:x['norm']=re.sub(r'[\[\]()]','',x['text']).replace('σ','σ')
 for id,ps in TESTS.items():
  x=indexed[id]; print('\nTARGET',id,x.get('metadata'),x['text'])
  for q in ps:
   for label,data in [(x['region_sub'],groups[x['region_sub']]),('all',rows)]:
    n=collections.Counter();ids=set()
    for y in data:
     for m in re.finditer(q,y['norm']):
      n[m[0]]+=1;ids.add(y['id'])
    print(label,q,sum(n.values()),len(ids),n.most_common(20),sorted(ids)[:30])
if __name__=='__main__':main()
