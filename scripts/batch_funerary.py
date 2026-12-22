#!/usr/bin/env python3
"""Reproduce lexical tests in cases/batch-funerary.md using local I.PHI JSON.
Editorial brackets intentionally flattened for discovery, not as proof of letters.
Records are editions, not necessarily distinct objects. Only the corpus is scanned.
"""
import collections
import json
import re
import sys
from pathlib import Path

QUERIES = [
    ("Polla + Quint-", r"πωλλ[α-ω]*\s+κοιντ[α-ω]*", False),
    ("Asklep- + Apollophan-", r"ασκληπ[α-ω]*\s+απολλοφαν[α-ω]*", False),
    ("Polla wife", r"πωλλ[α-ω]*.{0,45}γυνη", True),
    ("Mousonia stem", r"μουσωνια[α-ω]*", False),
    ("Mousonia exact", r"\bμουσωνια\b", False),
    ("Mouson/Mousaios and Gargettos", r"μουσωνι.{0,15}γαργηττ|μουσαι.{0,15}γαργηττ", True),
    ("Eupolemos fixed grid", r"\b[α-ω]{4}λεμος\b", True),
    ("demotic fixed grid", r"\b[α-ω]{5}ασιος\b", True),
    ("Pteleas + Eupolemos", r"πτελεασ[α-ω]*\s+ευπολεμ[α-ω]*", True),
    ("father grid", r"\b[α-ω]{5}ιδος\b", True),
    ("Achilleos", r"\bαχιλλεως\b", True),
    ("Kephaleos", r"\bκεφαλεως\b", True),
    ("Kephaleos old spelling", r"\bκεφαλεος\b", True),
    ("Archagora", r"αρχαγορ[α-ω]*", True),
    ("short -mo forms", r"\b[α-ω]{2}μω\b", True),
    ("farewell hapantes", r"χαιρετε\s+απαντ[α-ω]*", False),
    ("heart laid low", r"κηρ\s+εδαμ[α-ω]*", False),
    ("pitiless death", r"τανηλεγ[α-ω]*\s+θανατ[α-ω]*", False),
    ("honouring the council", r"βουλ[ηε][α-ω]*\s+τε\s+γεραιρ[α-ω]*", False),
    ("legitimate children", r"τεκνα\s+γνησι[α-ω]*", False),
    ("terpnon echein", r"τερπνον\s+εχειν", False),
    ("death universal", r"θανειν.{0,12}πασ[α-ω]*", False),
    ("Anochi stem", r"ανοχι[α-ω]*", False),
    ("Marisene", r"μαρισην[α-ω]*", False),
]


def main():
    data = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/greek-epigraphy-corpus/iphi.json").read_text())
    print(f"{len(data)} records")
    rows = [(x, re.sub(r"[\[\](){}]", "", x["text"])) for x in data]
    for label, pattern, attica in QUERIES:
        hits, tokens = [], collections.Counter()
        for x, t in rows:
            if attica and x["region_main"] != "Attica":
                continue
            matches = list(re.finditer(pattern, t))
            if matches:
                hits.append(str(x["id"]))
                tokens.update(m.group() for m in matches)
        print(f"{label}: {len(hits)} records, {len(tokens)} forms, {sum(tokens.values())} occurrences")
        print("  IDs: " + ", ".join(hits))
        if len(tokens) <= 50:
            print("  forms:", dict(tokens))


if __name__ == "__main__":
    main()
