"""Twenty Miletos lacuna tests; python3 scripts/batch_miletos_didyma.py CORPUS."""
import json,re,collections,sys
TESTS={
351315:[r'\bαντωνιου υπο[α-ω]*ως\b',r'\bυπο[α-ω]*ως\b'],
351525:[r'\bμητρο[α-ω]+ του ερμιου\b',r'\bδαμα[ςσ] διονυσ[α-ω]+\b',r'\bεκατοδωρο[ςσ] απολλ[α-ω]+\b'],
351469:[r'\b[α-ω]{5}ειδα[ςσ]\b'],
351516:[r'\bεπι αθηναγορου\b',r'\b[α-ω]{2}νιων\b',r'\bαθηναγορου [α-ω]+\b'],
351853:[r'\bνεοπτολεμο[ςσ] θερ[α-ω]+\b',r'\bκαλλιμβροτο[ςσ] πραξ[α-ω]+\b',r'\bθερ[α-ω]{3,6}ου\b'],
351850:[r'\b[α-ω]+ γυνη τουτου αθην[α-ω]+\b',r'\bγυνη τουτου αθην[α-ω]+\b'],
351529:[r'\bλυ[α-ω]{5} του απολλωνιου\b',r'\bλυ[α-ω]{5}\b'],
351528:[r'\b[α-ω]{2}ξτου του δημη[α-ω]+\b',r'\b[α-ω]{2}ξτου\b'],
351935:[r'\b[α-ω]+ το[ν]? προφητην και αγωνοθετην\b',r'\bαυρηλιο[ςσν] πραξ[α-ω]+ μητροδωρου\b',r'\bεπι[α-ω]{4,5} εν αναγραφη\b',r'\bεν αναγραφη [α-ω]+\b'],
351854:[r'\b[α-ω]+λειδου\b'],
351535:[r'\b[α-ω]+πο[ςσ] ηγησανδρου\b',r'\bευνο[α-ω]+ απολλωνιου\b'],
351533:[r'\bουλιαδα[ςσ] τιμα[α-ω]+\b',r'\bτιμα[α-ω]{1,4}ου\b',r'\bμεσσηνευ[ςσ] [α-ω]+\b'],
351513:[r'\bθεο[α-ω]{2}η[ςσ]\b'],
351336:[r'\b[α-ω]+ρι[ςσ] δημητριου\b',r'\bνικαριον ο[α-ω]+\b'],
351731:[r'\bμηνο[ςσ] φιλ[α-ω]+\b',r'\bφιλ[α-ω]+ου\b'],
351938:[r'\bτ[α-ω]{7}ιον αρκεσιλαον\b',r'\bαρκ[α-ω]+λαο[ςσν]\b'],
352185:[r'\bκλαυδια[ςσ] δε[α-ω]{3}δο[ςσ]\b',r'\bδε[α-ω]{3}δο[ςσ]\b'],
351320:[r'\b[α-ω]*νειρεω[ςσ]\b',r'\bνηρεω[ςσ]\b'],
351532:[r'\b[α-ω]+κλεωνο[ςσ] [α-ω]+ ποσειδωνι\b',r'\bεπι στεφανηφορου [α-ω]*κλεωνο[ςσ]\b',r'\b[α-ω]{2}κλεωνο[ςσ]\b'],
352222:[r'\bαιλια αρτεμ[α-ω]+\b',r'\bαιλια[ν]? ουλπιαν[α-ω]+\b'],
}
def main():
 rows=json.load(open(sys.argv[1])); local=[x for x in rows if 'Miletos' in (x.get('metadata') or '') or 'Didyma' in (x.get('metadata') or '')]
 idx={x['id']:x for x in rows}
 for x in rows:x['norm']=re.sub(r'[\[\]()]','',x['text'])
 for id,ps in TESTS.items():
  print('\nTARGET',id,idx[id].get('metadata'),idx[id]['text'])
  for q in ps:
   r=re.compile(q)
   for label,subset in [('Miletos/Didyma',local),('global',rows)]:
    hits=collections.Counter();ids=set()
    for x in subset:
     if x['id']==id:continue
     for m in r.finditer(x['norm']):hits[m[0]]+=1;ids.add(x['id'])
    print(label,q,sum(hits.values()),len(ids),hits.most_common(16),sorted(ids)[:24])
if __name__=='__main__':main()
