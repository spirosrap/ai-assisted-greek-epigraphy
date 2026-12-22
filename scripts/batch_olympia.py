"""Olympia cult roster comparisons. Usage: python3 scripts/batch_olympia.py corpus.json.
Normalized search is not a diplomatic edition. Counts are records, not independent stones.
"""
import argparse,json,re

CASES={
    213879:[r'φιλικων ολυμπιοδωρου',r'μικκιας αλεξιωνος'],
    213870:[r'λεωνιδας',r'πολυχαρης',r'κλειδουχοι?'],
    213884:[r'εξηγητ[ηα][ςρ] [α-ω-]+',r'κανιος ρουφος',r'μαρκου'],
    213908:[r'λουκιος διος',r'θηριων διος',r'θεοδοσιος αντιοχου'],
    213917:[r'υγεινος',r'αλφειος σοφωνος',r'ευπορος διος'],
    213924:[r'ευφ[α-ω-]*',r'βεγετος',r'πυθιων'],
    213932:[r'υπατιανος',r'υγεινος',r'σηδατος'],
    213885:[r'ιαμος φιλικωνος',r'επιμελητης [α-ω-]+'],
    213900:[r'[π0]ολυκαρπος',r'ωραριος σαβ[ε]?ινος',r'πυθιων πυθιωνος'],
    213925:[r'[α-ω]+ ολυμπου',r'βιβουλλιος φαυστεινιανος',r'σοσ+ιος στεφανος'],
}
FOCUS={213879:[213879,213880,213881,213884],213870:[213862,213866,213868,213870],
213884:[213884,213887,213888,213889,213890],213908:[213907,213908,213909],
213917:[213911,213912,213915,213917,213926,213927],213924:[213923,213924,213925,213927,214944],
213932:[213912,213915,213917,213926,213927,213932],213885:[213881,213884,213885,213888,213889,213890],
213900:[213895,213897,213900],213925:[213895,213897,213900,213925,213926,213927]}

def norm(s):return re.sub(r'[\[\]()]','',s)

def main():
    p=argparse.ArgumentParser();p.add_argument('corpus');a=p.parse_args()
    rows={r['id']:r for r in json.load(open(a.corpus,encoding='utf8')) if r.get('region_sub')=='Elis'}
    print('Elis records',len(rows))
    for i,queries in CASES.items():
        print('\nTARGET',i)
        for q in queries:
            hits=[(j,re.search(q,norm(x['text']))) for j,x in rows.items()]
            hits=[(j,m) for j,m in hits if m]
            print(q,len(hits),sorted(j for j,_ in hits))
            for j,m in hits:
                if j in FOCUS[i]:
                    t=norm(rows[j]['text'])
                    print(j,rows[j]['date_str'],t[max(0,m.start()-60):m.end()+100])
    print('Olympiad dates (AD)')
    for n in range(239,243):print(n,4*n-779,4*n-775)
    for n in range(250,260):print(n,4*n-779)
if __name__=='__main__':main()
