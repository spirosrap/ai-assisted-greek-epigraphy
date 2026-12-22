"""Delphic proxeny grants: council-roster search. Corpus not redistributed.
Usage: python3 scripts/batch_delphic.py /path/to/iphi.json
"""
import argparse
import json
import re

# Original target and archon normalized from I.PHI; comparators reviewed
# against PHI's actual apparatus, not inferred from normalized corpus alone.
TARGETS = {
    241857: ('ευδωρου', 'διοδωρου πλειστωνος'),
    239678: ('θεσσαλου', 'αμυντα αγαθωνος'),
    239502: ('αρισταγορα', 'χαριξενου ευθυρρητου'),
    239360: ('αρχιδαμου', 'αγαζαλου θεσσαλου'),
    238938: ('αρχιαδα', 'στρατωνος αινησιλα'),
    239464: ('ευδωρου', 'νικαρχου'),
    239097: ('καφιος', 'θηβαγορα'),
    239366: ('δαμοτιμου', 'μιμνεα'),
    239494: ('αριστιωνος', 'μαντια ευαγορα επικρατεος'),
    237999: ('ορνιχιδα', 'καλλικρατεος λυσιδαμου'),
}

LENGTHS = ('εχεκρατιδα', 'ξενωνος', 'χαρητος', 'θεοδωριδα',
           'πυθοδωρου', 'αριστομαχου', 'ερασιππου', 'αριστιωνος',
           'κλεοβουλου', 'λυσιδαμου', 'διωνος', 'διωνεος', 'αγελα',
           'συλοχου', 'ιππαρχου')

def normalized(x):
    # Brackets removed for retrieval ONLY: source apparatus preserves the
    # distinction between engraved and supplied letters.
    return re.sub(r'[\[\]()]', '', x['text'])

def search(data):
    rows = [(x, normalized(x)) for x in data if x.get('region_sub') == 'Delphi']
    print('Delphi records:', len(rows))
    for target, (archon, names) in TARGETS.items():
        pattern = re.compile(r'αρχοντος ' + archon + r'[ .]+βουλευ[οου]?οντων')
        # The exact corpus spelling βουλευοντων is usual; tolerate βουλεύοντων
        # representations with an extra vowel, then manual-check the source.
        print('\nTARGET', target, 'archon', archon, 'anchors', names)
        for x, t in rows:
            for m in pattern.finditer(t):
                tail = t[m.end():m.end()+130].split('.')[0][:100].strip()
                matching = sum(w in tail for w in names.split())
                print(x['id'], x.get('date_str', ''), 'anchors', matching, tail)
    print('\nLength and literal occurrence checks')
    for word in LENGTHS + ('ερασιπου', 'πυθοδωριος', 'δειωνος'):
        ids = [x['id'] for x,t in rows if word in t]
        print(word, 'letters', len(word), 'records', len(ids))
    # Excluded controls: exact duplicate/re-edition recovered by unique grant anchors.
    print('\nEdition checks')
    for pattern in (r'μοσχιωνι.{0,40}μυλασ',r'ολυμπιοδωρ.{0,50}σκοτουσσ',
                    r'επικρατει.{0,40}θισβ',r'τρειδου αθηναιοις',
                    r'ιπποστρατωι καλλιπ',r'αρχιδαμωι.{0,35}κνιδι',
                    r'κυδιππου.{0,50}οινο',r'ευκλει ευκλεους.{0,45}κεκροπ',
                    r'επιτελει λεωφορβιδο'):
        print(pattern, [x['id'] for x,t in rows if re.search(pattern, t)])

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('corpus')
    args = p.parse_args()
    with open(args.corpus, encoding='utf-8') as f:
        search(json.load(f))
