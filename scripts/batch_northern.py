"""Reproduce the text-index tests in cases/batch-northern.md.

Usage: python3 scripts/batch_northern.py /tmp/greek-epigraphy-corpus/iphi.json
Counts are PHI records, not independent stones; an edition can duplicate a stone.
The normalized corpus does not preserve reliable letter-position/line-length evidence.
"""
import json
import re
import sys

QUERIES = [
    (312566, "M", r"\bμεων\b"),
    (312566, "*", r"\b[α-ω]{2}εων και αλεξανδρ[α-ω]*"),
    (137789, "M", r"ει δε τις μετα το [α-ω -]{1,45}δωσ"),
    (313083, "M", r"ελ{1,2}ας.{0,60}μενανδρ|μενανδρ.{0,60}ελ{1,2}ας"),
    (313083, "M", r"\b(?:αντιγονου|επιγονου|συνγονου)\b"),
    (151426, "*", r"\bδαμηι[α-ω]{1,6}\b"),
    (151426, "*", r"\b(?:δαμιανης|δαμειανης|δαμηιανης|δαμηανης|δαμιανησ)\b"),
    (151426, "*", r"\bδαμιαν[ηι][σ]?\b"),
    (152512, "*", r"\b[α-ω]{3}χιου του φιλινου\b"),
    (152512, "M", r"\b[α-ω]{3}χιου\b"),
    (152512, "M", r"\b(?:μοσχι[α-ω]+|βακχι[α-ω]+)\b"),
    (152510, "*", r"\b[α-ω]{1,3}λος γιργαιου\b"),
    (152510, "*", r"γ[ιε]{1,2}ργαι[α-ω]*"),
    (313283, "*", r"υκιττ"),
    (313283, "*", r"υκι[τσ]{2}ο"),
    (313283, "*", r"\b(?:αγητος|κτητος)\b"),
    (313283, "M", r"\b(?:αγητος|κτητος|χρητος|κυητος)\b"),
    (312821, "M", r"εφηβαρχ[α-ω]{0,10} αντιγ"),
    (312821, "M", r"λουκι[α-ω]+ κορνηλι[α-ω]+ σωτηρ"),
    (313284, "M", r"\bευρ[υη]ν[α-ω]{2,4}\b"),
    (313284, "*", r"\bευρυνο(?:α|ος|οος|ως|μος|μα|ω)\b"),
    (312592, "M", r"\bπολεμ(?:ων|ον)[α-ω]{0,5}\b"),
    (312592, "*", r"\bπολεμ[α-ω]{2,8} χαιρειν\b"),
    (312592, "*", r"\b(?:πολεμωνι|πολεμαιωι?|πολεμιωι?)\b"),
    (313148, "*", r"\b[μδ]αντου[σς]\b"),
    (313148, "M", r"\b[μδ]αντου[σς]\b"),
]

def main():
    rows = json.load(open(sys.argv[1], encoding="utf-8"))
    rows = [(r, re.sub(r'[\[\]()]', '', r['text'] or '')) for r in rows]
    for case, region, pattern in QUERIES:
        regex = re.compile(pattern)
        hits = [(r['id'], r['date_str'], r['region_sub'], regex.search(t).group())
                for r, t in rows
                if (region == "*" or r['region_sub'] == 'Macedonia') and regex.search(t)]
        print(case, region, pattern, len(hits), hits[:60], sep=" | ")

if __name__ == "__main__":
    main()
