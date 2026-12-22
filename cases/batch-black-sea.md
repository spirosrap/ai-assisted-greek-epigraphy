# Greek Black Sea inscriptions: eleven independent attempts

Scope: the 178,551-record normalized PHI corpus, especially 3,687 North Shore of the Black Sea records and 8,456 Thrace/Lower Danube records (including 2,842 Scythia Minor records). Search reproducibility: `python3 scripts/batch_black_sea.py /tmp/greek-epigraphy-corpus/iphi.json`. Counts are edition records, not stones. Brackets and parentheses are removed by the query script, not the original text's letter-position apparatus. The source edition and physical layout have priority. Only candidate readings and negative tests are reported; no new stone inspection or specialist verification.

## B01 — Odessos, alias of a married man (PHI 168074, IGBulg I² 170)

[Edition](https://epigraphy.packhum.org/text/168074), undated. Dionysios son of Herodes is said to be also called Α․․․ε̣λων, beside his wife Philiste daughter of Hestiaios.

**Test:** Global exact-length ΑXXXΕΛΩΝ gives one lexical hit ασυτελων (349843), not shown to be a personal name. Relaxed regional A + one to five letters + ελων gives three hits (αγελων, αμπελων, αγγελων), none a securely matching alias. The two family-name queries together recover only the target locally.

**Result:** A name like Ἀπέλλων or Ἀρχέλων cannot be supplied by ignoring the number of letters and treating uncertain epsilon as definite. No independent family or exact alias match.

## B02 — Istros, female statue repairer and unclear addressee (PHI 172850, IScM I 183)

[Edition](https://epigraphy.packhum.org/text/172850), c. AD 200–250. The first line reads [Ἀρεί]α Φλ․․ηνειω γυνὴ ἐπεσκεύα[σα] τὸ ἄγαλμα.

**Test:** A word beginning ΦΛ + two letters + ΗΝΕΙΩ yields no match globally; a relaxed ΦΛ followed by one to seven letters and ην- also yields no regional match. The statue repair phrase in first person with γυνή returns only the target locally.

**Result:** A place-derived or personal epithet such as Φλαβηνείῳ is morphologically conceivable but unattested by this search. The first-person ending also constrains the syntax, which may involve a woman speaking of her repair, rather than the name of the god. Do not force a known divine epithet into the broken text.

## B03 — Anchialos, dedication to Zeus Hypsistos (PHI 168393, IGBulg I² 371)

[Edition](https://epigraphy.packhum.org/text/168393), undated, cross-references IGBulg V 5131 and 5678. The dedicator Πολυ․ρος offers thanks for his children and himself.

**Test:** Exactly one letter between Πολυ- and -ρος gives no regional hit; the nine global records include Πολύαρος (151772 and others) and Πολύωρος (80822), as well as ordinary words. The distinctive divine-title phrase yields only the target locally.

**Result:** Πολύαρος and Πολύωρος fit the physical one-letter uncertainty and independently exist as names, but no same-region connection or date was established. Later corpus commentary for the two cross-references remains unchecked; no selection.

## B04 — Istros, first Pontarch's lost cognomen (PHI 310422, IScM I 207 / SEG 48.970)

[Earlier edition](https://epigraphy.packhum.org/text/172874) printed Μ(άρκου) Οὐλ(πίου) Ἀρτεμιδώρου; [Nawotka's revised text](https://epigraphy.packhum.org/text/310422) has [—]λώρου, first Pontarch and son of the city. [Full 1998 autopsy article, pp. 107–108](https://www.uni-koeln.de/phil-fak/ifa/zpe/downloads/1998/120pdf/120107.pdf), explicitly says that the surviving letter is lambda (not delta), compares letter shapes on the stone, estimates 7–9 missing letters around the Roman nomen and cognomen, and favors leaving the name unrestored. An earlier tentative suggestion was Ὑπάφλωρος, known to him in a late literary source only.

**Test:** Regional Ulpius + Artemidoros/Florus search gives six Artemidoros records; independent [IScM I 137](https://epigraphy.packhum.org/text/172803) actually names a Pontarch M. Ulpius Artemidoros. This is why identification is tempting, but it cannot overcome the preserved lambda. The global -λωρου full-token search gives 41 records. Restricting Nawotka's seven name forms to the region gives only three (Φλώρου in 168592 and 170810; Πυλώρου in 183915, mid-second/early-third century AD). Ὑπαφλωρ- yields no match globally in this index.

**Result:** Independent evidence supports the existence of another Pontarch Artemidoros but not his identification with the first Pontarch. Short names Φλῶρος and Πύλωρος are attested in the region but would not straightforwardly fill the longer reconstructed gap under the usual nomen abbreviation. The tentative long name Ὑπάφλωρος still lacks indexed epigraphic support. The revised uncertainty is a real historical issue, not merely a missing letter; no new resolution. The original article already reached the provisional conclusion.

## B05 — Mesambria, unknown husband's name (PHI 168342, IGBulg I² 339(4))

[Edition](https://epigraphy.packhum.org/text/168342), second century BC. Hadista appears as the wife of ․․․Ι̣αί̣ο̣υ.

**Test:** Exactly three letters before ΙΑΙΟΥ yields 61 regional hits across both Black Sea corpus divisions, mostly Ἑστιαίου/Ἱστιαίου, including [IScM I 26](https://epigraphy.packhum.org/text/172692), a second-century BC priest Ἑστιαῖος son of Mikkalion in nearby Istros. A recorded Ἀκτιαίου comparator in [185305](https://epigraphy.packhum.org/text/185305), second/first century BC Pantikapaion, may refer instead to a month; not a safe personal-name comparator. The wife-name plus a complete matching genitive does not appear elsewhere.

**Result:** [Ἑστ]ιαίου fits all three missing letters plus the surviving sequence and a contemporary regional personal name. Ἱστιαῖος/Ἑστιαῖος variant spelling prevents an exact choice (the first three letters are absent); counts are heavily influenced by amphora stamps and repeated names. No proof of the husband's identity; useful next reading candidate only.

## B06 — Myrmekion, neaniskarch's fragmentary monument (PHI 183602, CIRB 870)

[Edition](https://epigraphy.packhum.org/text/183602), late second/third century AD. Reads [— — Χρησ]τίωνος and a neaniskarch, plus [— — —]․όδημον.

**Test:** Χρηστίωνος yields 25 regional records, many approximately contemporary; not a unique father. Exact full accusative names ending -οδημον yields one regional hit, Ἀριστόδημον in [CIRB 1262](https://epigraphy.packhum.org/text/184004), second-century AD Tanais, in a different association's membership list.

**Result:** Ἀριστόδημον is a syntactically possible regional name but the left extent of the fragment is unspecified, the context is not a confirmed office match, and other endings may exist outside the corpus. No prosopographical identification or restoration.

## B07 — Olbia, broken strategoi list (PHI 184310, IosPE I² 117)

[Edition](https://epigraphy.packhum.org/text/184310), second/third century AD?. The fragment lists strategoi with partially restored patronymics [Π]οντικοῦ, [Μ]ανιάγου, [Κα]σάγου and [Κ]ουνοῦ; most given names are lost.

**Test:** Exact complete given name + Μανιάγου / Κασάγου pairs in the regional index give seven records, including target's placeholder. [IosPE I² 86](https://epigraphy.packhum.org/text/184279), independent approximately second-century Olbian strategoi dedication under Achilles son of Demetrios, names Πουρθάκης Μανιάγου. This is the only complete matching Μανιάγου pair in the index. For Κασάγου, independent Olbian magistrates are explicitly distinct: Γάιος ([IosPE I² 85](https://epigraphy.packhum.org/text/184278)), Κάσκηνος ([IosPE I² 116](https://epigraphy.packhum.org/text/184309); independently attested also as a priest in [IosPE I² 141](https://epigraphy.packhum.org/text/184334)), and Ἀρσηούαχος ([IosPE I² 82](https://epigraphy.packhum.org/text/184275)). No complete pairing of both patronymics within 60 indexed characters is independently recovered.

**Result:** Πουρθάκης is a meaningful candidate for the missing given name before [Μ]ανιάγου: same city, same office, chronologically overlapping and an uncommon exact patronymic. However the given name is completely lost, the patronymic's initial is restored, and a shared patronymic does not establish identity. The next colleague's father's name is explicitly non-unique. A targeted scholarship lookup did not establish that the proposed Πουρθάκης restoration is already published, but this is not a comprehensive prosopographical novelty search. Retain as a candidate for checking the original edition's layout/commentary and an independent specialist, not as text inserted into the inscription.

**Fourth-sweep countercheck:** [IosPE I² 96](https://epigraphy.packhum.org/text/184289) has a different attestation of the name Μανίαγος, a son of Posideios and a strategos, dated 193–211 CE. He could be the father of a later magistrate without that magistrate necessarily being the Πουρθάκης known from no. 86. The name is also studied by Dieter Weber (2003), as discussed in [his scholarly profile](https://api.pageplace.de/preview/DT0400.9783447395793_A50106807/preview-9783447395793_A50106807.pdf#page=19); no identity resolution follows from etymology. The [1916 source volume has an online bibliographic record](https://www.library.chersonesos.org/showtome.php?lang=en&section_code=4&tome_code=8), but the relevant page did not open in this pass. This weakens any inference from rarity alone; the proposed given name remains a non-unique, testable possibility.

## B08 — Olbia, fragment of uncertain monument (PHI 185038, I.Olbia 75)

[Edition](https://epigraphy.packhum.org/text/185038), second century BC. The editor tentatively reads ἀνεψιωνος? and next line ․σαρηος before ἐπεμελήθη.

**Test:** Global ἀνεψιων- search returns nine records, the only -ωνος being the damaged target; the others have ἀνεψιῶν, a genitive plural kinship term rather than necessarily a personal-name stem. The regional complete -σαρηος pattern produces no hits.

**Result:** The tentative -ωνος ending cannot be converted into a securely attested name; a kinship phrase seems possible but the syntax is too truncated. No specific restoration.

## B09 — Kozyrka near Olbia, disputed ostrakon (PHI 340412, SEG 52.742)

[Edition](https://epigraphy.packhum.org/text/340412), mid-fourth century BC. The uncertain line includes ․ΡΛΥΚ with a vacant space after, and is followed by names in the accusative Πάσικον, Κοκονακον, Δημοκρά.

**Test:** Global exact ρλυκ has one hit, target; full regional name forms from following lines also recover only the target. This motivates a possible two-name abbreviation instead of assuming a single unknown name. [Tokhtas'ev's original 2002 paper](https://www.bibliotheca-classica.org/sites/default/files/tokhtasjev_7.pdf) and [later scholarly review, no. 56](https://www.academia.edu/5056779/_Nouvelles_%C3%A9tudes_d_%C3%A9pigraphie_grecque_pontique_I_Tyras_Nikonion_et_Olbia_Analele_Universit%C4%83%C5%A3ii_din_Craiova_seria_Istorie_15_2010_1_7_36) explicitly discuss the unusual short names; the latter suggests this same segmentation and reads the text as possible curse.

**Result:** No independent corpus-based name completion; the segmentation is already a published possibility. Even the curse genre is qualified by the editors. No new solution.

## B10 — Tomis, honorific title and possible city name (PHI 173202, IScM II 103)

[Edition](https://epigraphy.packhum.org/text/173202), mid-second to early-third century AD. The title ὁ υἱὸς τῆς πόλεω[ς] is clear, but Τ[όμεω]ς(?) is an editorial suggestion next line amid missing words.

**Test:** Spacing-tolerant local search for the exact title recovers the target only (indexed letters of υἱός are broken by spaces). Exact Τόμεως returns 23 regional entries across several relevant Roman dates, e.g. IScM II 96-era comparanda; the word is an available local genitive, not an identification of the missing recipient.

**Result:** The printed Τ[όμεω]ς is linguistically and geographically reasonable, but no second complete formula supplies what comes before it or establishes the individual's identity. Candidate confirmed plausible, not proved.

## B11 — Olbia, athlete's victory inscription (PHI 184351, IosPE I² 158)

[Edition](https://epigraphy.packhum.org/text/184351), second/third century AD?. Face a: [ὁ δεῖνα — —]․έος ἐνείκ[α — —] καὶ δίσκον. Face b begins another fragmentary thanksgiving.

**Test:** The obvious hypothesis is that δίσκον denotes discus and the preceding event was another contest (e.g. ἅλμα or ἀκόντιον), not a personal name. Exact regional καὶ δίσκον returns target alone; full preceding word + καὶ δίσκον returns zero globally. The conjunction demands coordination but does not distinguish among events.

**Result:** The victory formula is compatible with several athletic events; no independent precise continuation or physical gap evidence. Stop rather than arbitrarily select an event.

## Result

Eleven distinct historical inscriptions with uncertain loci. The strongest candidate is B07, an uncommon same-office and same-city name pair, and B05 provides an exact-length regional personal-name candidate. B04 is a particularly informative negative result about the difference between sound corpus-based identity conjecture and decisive physical-letter evidence. None is established as a new decipherment.
