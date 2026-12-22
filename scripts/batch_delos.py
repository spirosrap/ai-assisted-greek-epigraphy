"""Reproducible Delos inventory/administrative formula search.
python3 scripts/batch_delos.py /tmp/greek-epigraphy-corpus/iphi.json

Corpus normalized search is not a diplomatic edition. Dashes are not
automatically a fixed number of missing letters. Check PHI for every target.
"""
import argparse
import json
import re
import unicodedata

CASES = {
    63865: (r'κωιων αλλην (?:[α-ω]+|-+) ως ποδιαιαν', [63865,63874,63858,63885,63848]),
    63858: (r'σκυφους δυο', [63858,63838,63867,63864,63876,63884,63885]),
    62835: (r'σκυφον ευκρατου', [62835,62918,62922,62921]),
    63877: (r'οφθαλμοι (?:δυο )?επι σανιδιου αναθημα', [63877,63878,63879]),
    63874: (r'ηρακλειδου αλλην', [63874,63844,63885]),
    63885: (r'σιμμια(?: του)?', [63885,63874,63844,63876,62766,62782]),
    62859: (r'λοιπον συντελεσαντι', [62859,62925,62923,62922]),
    62878: (r'την δευτεραν (?:[α-ω]+|-+) κελευοντος αρχιτεκτονος', [62878,62883,62921]),
    63878: (r'θυμιατηριον εχον ωταρια δυο', [63878,63867,63864,63876,63885]),
    63368: (r'παντων και (?:[α-ω]+|-+) και γης', [63368,63078,63024,63123,63135]),
}

def normalize(text):
    text = re.sub(r'[\[\]()]', '', text)
    return re.sub(r' +', ' ', unicodedata.normalize('NFC', text))

def main():
    p = argparse.ArgumentParser()
    p.add_argument('corpus')
    args = p.parse_args()
    with open(args.corpus, encoding='utf-8') as f:
        rows = {r['id']: r for r in json.load(f) if r.get('region_sub') == 'Delos'}
    print('Delos records:', len(rows))
    for target, (pattern, selected) in CASES.items():
        print('\nTARGET', target, pattern)
        all_matches = []
        for id, row in rows.items():
            text = normalize(row['text'])
            matches = list(re.finditer(pattern, text))
            if matches:
                all_matches.append(id)
            if id in selected:
                print(id, row['date_str'], 'hits', len(matches))
                for m in matches[:4]:
                    print(text[max(0,m.start()-75):m.end()+180])
        print('All records matching:', len(all_matches), sorted(all_matches)[:80])

if __name__ == '__main__':
    main()
