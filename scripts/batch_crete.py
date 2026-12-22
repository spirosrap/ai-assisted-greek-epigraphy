#!/usr/bin/env python3
"""Cretan-inscription lexical tests. Search both restored and surviving text.
Read each candidate against its critical edition before drawing conclusions.
"""
import json
import re
import sys
from pathlib import Path

QUERIES = {
    "Malla: no desertion": r"προλειψ[α-ω]*\s+ουτ[ε]?\s+εν\s+πολεμωι\s+ουτ[ε]?\s+εν\s+(?:ειρην|ιρην)[α-ω]*",
    "Malla: no collusion": r"κακοτεχνησ[α-ω]*",
    "Gortyna: gods": r"ιστιαν.{0,30}αγοραιον|αγοραιον.{0,40}πολιοχον",
    "Gortyna: alternate god sequence": r"αγοραιον.{0,100}πυτιον",
    "Diktynnaion: same friend/enemy": r"φιλον και εχθρον τον αυτον|φιλον και πολεμιον τον αυτον",
    "Diktynnaion: friend/enemy then apo": r"φιλον και εχθρον.{0,50}απο",
    "Gortyna: vote alternatives": r"ψαφιδδονσι|ψαφιξανσι",
    "Gortyna: juridical formula": r"απροδικον.{0,15}απαρβολον",
    "Gortyna: days": r"προδεκατον",
    "Lato: rights": r"μετεχ[α-ω]*.{0,30}θινων.{0,20}ανθρωπινων",
    "Lato: all mortal/immortal": r"θνατων και αθανατων|αθανατων και θνατων",
    "Lato: public/private": r"εγκτησιν.{0,30}δημο[α-ω]*.{0,20}ιδι[α-ω]*",
    "Lyttos: self/property/kin": r"αυτος και χρηια και γενος",
    "Lyttos: destruction": r"εξολλυσθαι.{0,50}χρηια",
    "Praisos: assembly": r"εκκλησιας κυριας γενομ[α-ω]*",
    "Praisos: proposal": r"κοσμου γνωμα",
    "Water law: synonyms": r"\b(?:απατον|ενδικον)\s+[εη]μεν",
    "Water law: prior warning": r"προ\s?ειπαντ",
    "Axos: fertility oath": r"μητε γαν.{0,140}(?:τικτ|τεκ)",
    "Axos: exact oath wording": r"γυναικας τικτεν κατα νομον",
    "Praisos/Lyttos treaty": r"συνθηκαν.{0,45}χωραν|συνθηκαν.{0,45}πολεμην",
    "Praisos/Lyttos campaigning": r"απο\s+χωρας\s+(?:παντι|υι)",
}

def main():
    data = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/greek-epigraphy-corpus/iphi.json").read_text())
    rows = [(x, re.sub(r"[\[\](){}]", "", x["text"])) for x in data if x.get("region_sub") == "Crete"]
    print(f"{len(rows)} Cretan-indexed records of {len(data)} total")
    for label, p in QUERIES.items():
        hits = [(x, m, t) for x,t in rows if (m := re.search(p,t))]
        print(f"{label}: {len(hits)} records")
        for x,m,t in hits:
            print(f"  PHI{x['id']}: {x.get('metadata','')}: {t[max(0,m.start()-18):m.end()+18]}")

if __name__ == "__main__":
    main()
