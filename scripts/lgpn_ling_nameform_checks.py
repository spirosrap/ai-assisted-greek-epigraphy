"""Sensitivity checks against public LGPN-Ling taxonomy (not a person-level or regional corpus).
Pass original XML downloaded from:
https://lgpn-ling.huma-num.fr/exist/rest/db/apps/lgpn-ling-data/data/taxonomies/names.xml
No download or redistribution is performed by this script.
"""
import re
import sys
import unicodedata as ud
import xml.etree.ElementTree as ET

def normalise(s):
    # NFKD also deals with separately typed spacing Greek breathings. Retain
    # actual alphabetic signs, including digamma, rather than silently erase them.
    return ''.join(c for c in ud.normalize("NFKD", s.lower())
                   if ud.category(c).startswith("L")).replace("ς", "σ")

QUERIES = {
    "AF15_exact_three_prefix": r"[α-ω]{3}ανθα",
    "AF15_exact_three_or_four_prefix": r"[α-ωϝ]{3,4}ανθα",
    "Hypaipa_nominative_equivalent": r"ον[α-ω]{5}ροσ",
    "Samos_nominative_equivalent": r"[α-ω]{2}λ[α-ω]{2}λαοσ",
    "Tegea_uncertain_third_letter": r"[α-ω]{3}τοριδασ",
    "Thyrrheion_exact_two_prefix": r"[α-ω]{2}καινετοσ",
    "Amphissa_exact_two_prefix": r"[α-ω]{2}ιδαμασ",
    "Amphissa_relax_iota": r"[α-ω]{3}δαμασ",
    "Locri_nominative_options": r"μελανευσ|μελανησ|πελλανευσ|πελανευσ|πελληνευσ",
    "Thespiai_epichoric_omega": r"[α-ω]{5}[οω]νδασ",
}

def main():
    rows = ET.parse(sys.argv[1]).getroot().findall("name")
    print("Taxonomy name entries:", len(rows))
    for label, pattern in QUERIES.items():
        print("\n" + label, pattern)
        for row in rows:
            name = row.findtext("nameform") or ""
            if not name or any(c in name for c in "[]?(){}<>"):
                continue
            if re.fullmatch(pattern, normalise(name)):
                period = row.find("period")
                print(name, "attestations", row.findtext("attestations"),
                      "gender codes", [v.text for v in row.findall("gender")],
                      "period", period.attrib if period is not None else None)

if __name__ == "__main__":
    main()
