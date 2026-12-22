#!/usr/bin/env python3
"""Reproduce exploratory searches; no source texts are redistributed."""
import argparse
import json
import re

STOP = set('δε και τον την τους τας του των τοις τις τοις αθηναιων δημον δημου αθηναιους βουλης βουλην πρυτανειον πρυτανειον αυριον αυτον αυτους αυτου αυτων αυτοις ανδρα ανδρας αγαθον αγαθους αγαθος περι οπως οτι εις επαινεσαι καλεσαι ξενια δειπνον ειναι προξενον ευεργετην ταλλα κατα καθαπερ εστιν ηταν επειδη φιλοτιμιας αρετης ενεκα'.split())

def name_chains(data, window, invitation_window, stop):
    n = 0
    flagged = []
    for x in data:
        if x['region_main'] != 'Attica':
            continue
        w = re.findall(r'[α-ω]+', re.sub(r'[\[\]()]', '', x['text']))
        for i, word in enumerate(w):
            if word != 'επαινεσαι':
                continue
            for j in range(i+1, min(i+window, len(w))):
                if w[j] != 'καλεσαι':
                    continue
                for k in range(j+1, min(j+invitation_window, len(w)-1)):
                    if w[k:k+2] not in (['επι', 'ξενια'], ['επι', 'δειπνον']):
                        continue
                    n += 1
                    common = sorted(a for a in (set(w[i+1:j]) & set(w[j+1:k])) - stop if len(a) > 3)
                    if common:
                        flagged.append((x['id'], common))
    print('name chains', window, invitation_window, n, 'flagged', len(flagged), sorted(flagged))

def medon(data):
    name_chains(data, 65, 14, STOP)
    name_chains(data, 151, 18, STOP | set('πολιν πρεσβεις πρεσβευτας πρεσβες'.split()))
    flattened = [(x['id'], re.sub('[^α-ω-]', '', x['text'])) for x in data]
    for L in (25, 26, 27):
        p = re.compile(r'μεδοντ.{%d}νηραγαθ.{%d}ναιωνκα.{%d}ιεπιξενι' % (L-6, L+1-7, L-1-7))
        print('grid', L, [i for i, t in flattened if p.search(t)])
    p = re.compile(r'μεδοντ.{0,70}νηραγαθ.{0,70}ναιωνκα')
    print('relaxed grid', [i for i, t in flattened if p.search(t)])

def bounds(x):
    try:
        return int(x['date_min']), int(x['date_max'])
    except (TypeError, ValueError):
        return None

def imperial(data):
    for name, pattern in [
        ('strict', r'ανειπειν.{0,650}αναγορευσεως'),
        ('broader', r'ανειπ[ει]{1,3}ν.{0,650}αναγορευ|αναγορευ.{0,650}ανειπ[ει]{1,3}ν'),
    ]:
        p = re.compile(pattern)
        matches = [x for x in data if p.search(x['text'].replace('[','').replace(']',''))]
        dated = [bounds(x) for x in matches if bounds(x) is not None]
        print(name, 'records', len(matches), 'Attica', sum(x['region_main']=='Attica' for x in matches),
              'dated', len(dated), 'date span', min(a for a,b in dated), max(b for a,b in dated),
              'undated IDs', sorted(x['id'] for x in matches if bounds(x) is None))
    late = [x for x in data if (b := bounds(x)) and b[0] <= 500 and b[1] >= 300]
    print('300-500 overlap records', len(late), 'Attica', sum(x['region_main']=='Attica' for x in late))
    for word in ('ανειπειν', 'αναγορευσεως', 'αναγραψαι', 'αναγνωστης'):
        p = re.compile(r'(?<![α-ω])'+word+r'(?![α-ω])')
        matches = [x for x in late if p.search(x['text'].replace('[','').replace(']',''))]
        print(word, len(matches), 'Attica', [x['id'] for x in matches if x['region_main']=='Attica'],
              'all IDs', sorted(x['id'] for x in matches))

def severan(data):
    p = re.compile(r'πυθοχρηστ.{0,40}εξηγητ|εξηγητ.{0,40}πυθοχρηστ')
    matches = []
    for x in data:
        t = re.sub(r'[\[\]()]', '', x['text'])
        m = p.search(t)
        if m:
            context = t[max(0, m.start()-100):m.start()]
            matches.append((x['id'], x['region_main'], x['date_str'],
                            bool(re.search(r'κατα την (?:εξηγησιν|εισηγησιν)', context))))
    print('exegete records', len(matches))
    print('exegete matches', sorted(matches))

def dodekais(data):
    patterns = [
        r'διονυσοδωρ.{0,12}διονυσιου', r'ηροδοτ.{0,12}μουσαι',
        r'επαιν.{0,12}ευφρονι', r'ευφρονι.{0,12}φαληρ',
        r'πρωτορθ', r'πρωτοβο', r'βουπρωι?ρ', r'μηνοδωρ.{0,12}μηνοδωρ',
    ]
    normalized = [(x['id'], re.sub(r'[\[\]()]', '', x['text'])) for x in data]
    for q in patterns:
        p = re.compile(q)
        hits = sorted(i for i, t in normalized if p.search(t))
        print(q, len(hits), hits)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('corpus', help='Path to iphi.json')
    p.add_argument('--case', choices=['03', '04', '05', 'dodekais', 'all'], default='all')
    args = p.parse_args()
    with open(args.corpus, encoding='utf-8') as f:
        data = json.load(f)
    print('Corpus records', len(data))
    if args.case in ('03', 'all'):
        medon(data)
    if args.case in ('04', 'all'):
        imperial(data)
    if args.case in ('05', 'all'):
        severan(data)
    if args.case in ('dodekais', 'all'):
        dodekais(data)
