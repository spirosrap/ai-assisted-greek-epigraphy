# Cyprus: ten alphabetic Greek inscription restoration tests

22 December 2026. Ten distinct objects, all alphabetic Greek passages. No syllabic inscription is attempted as an undeciphered text. Search the local 178,551-record I.PHI corpus, 4,056 records indexed under Cyprus, with `python3 scripts/batch_cyprus.py /tmp/greek-epigraphy-corpus/iphi.json`. Counts concern records (including duplicate editions), not people or independent monuments. The brackets are flattened only for candidate discovery; claims about actual letters are checked against the critical editions linked below. No autopsy or clear stone photographs were available. These are exploratory tests; none is an established new reading.

## 1. Kourion: Pasikrates and his son -okrates

[SEG 46:1740, PHI 304429](https://epigraphy.packhum.org/text/304429), Apollo Hylates sanctuary, ca. mid-third century BCE or shortly after. L. 2 preserves -ΟΚΡΑΤΗΣ ὁ υἱός, with two actual editorial alternatives [Ἀριστ]οκράτης or [Τιμ]οκράτης. The older [I.Kourion 31](https://epigraphy.packhum.org/text/208437) is the same monument, now augmented with two joining fragments, not a second witness.

**Test:** Seven normalized Cyprus records match Pasikrat- (various genders and inflections); none other identifies a son bearing either candidate name. Aristokrat- occurs in 35 Cyprus-indexed records and Timokrat- in 15, including stamp/imported material and restorations. Independent primary texts confirm both are plausible local names: [I.Kourion 54](https://epigraphy.packhum.org/text/208461) attests Aristokrat- in a later family's dedication, whereas the contemporary third/fourth-century BCE [SEG 20:308e](https://epigraphy.packhum.org/text/303479), Voni, explicitly names a father Timokrates. The possible Timokrates in later I.Kourion 92 is itself restored and was not counted as secure support. The proposed missing prefixes have different lengths, five vs three letters, so an actual left-edge measurement could distinguish them.

**Outcome:** Both names are real; local frequency cannot read a different stone, and the grid is not measured. No decision between them.

## 2. Palaipaphos: unnamed daughter of Theodoros and Olympias

[ABSA 56 (1961) 31,82, PHI 310843](https://epigraphy.packhum.org/text/310843), 123–118 BCE. On a broken statue base, Θεοδ- and Ὀλ- survive, but [Πολυκράτειαν(?)] is wholly conjectural. The governor's titles and family are partly supplied.

**Test:** The exact Polykrateia stem yields two Cyprus records: the target and [SEG 20:304](https://epigraphy.packhum.org/text/303471), Voni. The latter also restores [Πολυ]-; therefore it is not an independently complete attestation of that precise name in Cyprus. The more reliable family test is the adjacent statue base [ABSA 56 (1961) 30,80](https://epigraphy.packhum.org/text/310841), a different dedication in honour of Olympias, wife of Theodoros, and Salamis PHI 209072. The corpus gives three records pairing Theodoros/Olympias within 150 characters, including the target. [ABSA 56 (1961) 31,83](https://epigraphy.packhum.org/text/310844) independently names Theodoros son of Seleukos and substantially preserves the royal kinsman and governor titles.

**Outcome:** The parental reconstruction is strongly corroborated, but the daughter's proposed personal name is not independently established by the other incomplete Polykrateia. The two levels must remain separate. No new name restored.

## 3. Salamis: Nikagoras, a poet with two lost titles

[Salamine XIII 95 (I.Salamis 5), PHI 209088](https://epigraphy.packhum.org/text/209088), ca. 114–107 BCE. L. 3 names Nikagoras son of Eupolemos; l. 4 has c.8–9 missing letters before τῶν πρώτων φίλων and l. 5 c.9–10 letters before καὶ ποητὴν διθυράμβων.

**Test:** The exact normalized name/patronymic pair and poet-of-dithyrambs formula occur only in this target across the corpus, so do not bootstrap a curriculum vitae from them. The corpus returns nine Cyprus records with the Dionysiac technicians' association formula, including the target. [ABSA 56 (1961) 5,5](https://epigraphy.packhum.org/text/310764) independently attest the association's Cyprus secretariat and an honour for Isidoros. Eleven Cyprus records match a word followed by the first-friends designation (different persons, many partly supplied). These matches identify a court rank and association, not Nikagoras's missing professions. A full line-width-aware search would also need to account for abbreviations.

**Outcome:** The recovered context explains why the missing titles could be military/court or artistic offices; there is no defensible specific fill. A tempting claim that the same name appears elsewhere as a poet is not supported by the exact search. No new reading.

## 4. Nea Paphos: treasurer or manager of the Dionysiac guild?

[SEG 6:813, PHI 303380](https://epigraphy.packhum.org/text/303380), second century BCE. L. 5–7 preserve part of a list of officials and artistic specialities; near συναγωνιστοῦ τραγικοῦ, the post is missing. [SEG 13:586](https://epigraphy.packhum.org/text/303381) proposes οἰκονομοῦντος(?), while S. Aneziri's later [SEG 44:1232](https://epigraphy.packhum.org/text/303382), ZPE 104 (1994), p. 194, proposes ταμιεύοντος. All three sources are editions of this same stone. They also revise the identification of the honoree and the officers.

**Test:** Exact search for γραμματέων followed by ἐπιστάτην in the corpus gives the original (very conjectural) transcription only. Search for the two competing office verbs preceding συναγωνιστ- yields solely the two competing editions; neither can independently prove itself. A search for the satyr-poet and tragic assistant formula recovers only the three target records. The independently attested Cyprus association in [ABSA 56 (1961) 5,5](https://epigraphy.packhum.org/text/310764) confirms that it appointed officials; it does not name this one.

**Outcome:** No corpus match settles the administrative post; the Aneziri discussion is traceable but its full commentary was not examined. Distinguish later editorial improvements from observed letters. No claimed correction.

## 5. Kourion: unknown Sidonian military benefactor

[I.Kourion 32, PHI 208438](https://epigraphy.packhum.org/text/208438), ca. 235 BCE. Lines 5–7 preserve -ς Σιδώνιος and -ὶ τῆς πόλεως, followed after a lost word by praise. The edition supplies [φρούραρχος] as the post.

**Test:** Only this target matches Sidonian followed closely by phrouarchos. Searching the title without the ethnic yields two records: target and [ArchPap 13 (1939) 18,7, PHI 310894](https://epigraphy.packhum.org/text/310894), late-third century BCE?, a distinct Cypriot base of an Achaian officer. The latter preserves ἐξ Αἰγίου, ὁ ἐπὶ τῆς [πόλεως] γενόμενος φρούραρχ[ος]. Its visible military title and partial syntax are directly complementary to the missing title in the Kourion inscription; note the different ordering of γενόμενος.

**Outcome:** An unusually close independent same-period Cypriot formula strengthens the [φρούραρχος] restoration. It cannot recover the missing Sidonian's name. This is corroboration of the published restoration, not discovery of a person.

## 6. Kourion: a painted portrait in a gilded shield

[I.Kourion 77, PHI 208484](https://epigraphy.packhum.org/text/208484), ca. 30–1 BCE?. L. 4–7 have χρυσῶι στε-, then εἰκό-, the Apollo sanctuary, and visible περιχρύσωι. The edition supplies a gold crown and εἰκό[να γραπτὴν ... ἐν ἀσπιδίωι]. The earlier role [ἐπιλεχθέντα δὶς ἀγορα?]νόμον is also uncertain.

**Test:** Three records globally match the painted-image plus shield pattern after flattening brackets. Two are independent Kourion decrees, [I.Kourion 34](https://epigraphy.packhum.org/text/208440) (mid-second century BCE) and [SEG 27:962bis, I.Kourion 76](https://epigraphy.packhum.org/text/303658) (first century CE). The latter, lines 10–11, preserves εἰκόνα γραπτὴν ἐν [ἀσπιδίωι ἐ]πιχρύσωι. A distinct decree in Caria, [Iasos 19, PHI 258873](https://epigraphy.packhum.org/text/258873), lines 14–15, explicitly preserves the whole phrase εἰκόνα γραπτὴν ἐν ἀσπίδι ἐπιχρύσῳ. The target does not match this exact pattern because of intervening sanctuary wording. Its legible περιχρύσωι is different from ἐπιχρύσωι: do not overwrite those letters. Seven corpus records contain a nearby agoranomos/double-term wording, mostly later and geographically unrelated; no independent corroboration for the exact whole proposed participle.

**Outcome:** Strong evidence for the painted portrait and shield as a regional honorific formula, with a real lexical distinction of the gilding adjective. The two-term-office restoration is less secure. No identity or new reading established.

## 7. Kafizin: a difficult alphabetic dedication to the Nymph

[Nymphaeum 291, PHI 208924](https://epigraphy.packhum.org/text/208924), 225–218 BCE. The alphabetic text addresses the Nymph and preserves Ἀνδρόκλου κόμη[ς?], a personal/account context and a broken gratitude expression πό[λλα καὶ ...]. The opening κλῦθε ἵλεως [κ]α[ὶ ἀσμενῶς?] is conjectural in part.

**Test:** The exact opening occurs only in this stone. Six local records have neighbouring Androklos and association/koinon- forms, five outside the target; examples include [Nymphaeum 218](https://inscriptions.packhum.org/text/208851), which refers to Androklos' association and linen in its alphabetic Greek face (the association words are partly restored), and [Nymphaeum 276](https://epigraphy.packhum.org/text/208909), whose restoration is likewise questioned. Four records have the gratitude phrase πολλὰ καὶ εὐχάριστα / καὶ ἄλλα πολλὰ εὐχάριστα, including target and three other Kafizin pieces. In [Nymphaeum 285](https://epigraphy.packhum.org/text/208918), εὐχάριστα is proposed as an example within the gap, not observed; the other local records are useful discovery leads, not sufficient to certify this exact reading.

**Outcome:** Formula and economic setting are consistent with other dedications from the assemblage. But dependence on recurring editorial restorations is substantial; no independent proof of ἀσμενῶς or the long supplement near the end. No syllabic text was deciphered in this test.

## 8. Salamis: missing c.12-letter title of Theodoros son of Seleukos

[Salamine XIII 77, PHI 209070](https://epigraphy.packhum.org/text/209070), before 131 BCE in the edition. Its first two lines are extensively restored: [Θεόδωρον, τῶν πρώτων φίλων καὶ .... c.12 ....] / [τὸν Σελεύκου ...]. Thus the proposed name/rank/father themselves are not legible evidence from this stone and the inference below must be conditional on that identification.

**Test:** Four corpus records have the name Theodoros followed immediately by the First Friends rank; one distinct monument, [SEG 13:589, PHI 303402, line 2](https://epigraphy.packhum.org/text/303402), a statue base from Marion-Arsinoe honouring the same proposed person while his father Seleukos was governor, actually preserves τῶν πρώτων φίλων καὶ ἐπὶ Σαλαμῖνος. It then gives another longer secretariat title and his father. The exact short title ἐπὶ Σαλαμῖνος is twelve letters without a space or accents: ΕΠΙ (3), ΣΑΛΑΜΙΝΟΣ (9). It fits the recorded approximately 12-letter lacuna immediately after καί without requiring further rearrangement. Nine records have the name paired with Seleukos in the broader named-person search, including related monuments and duplicate editions. [Salamine XIII 78](https://epigraphy.packhum.org/text/209071), separately, actually names Theodoros son of Seleukos, though not the short title. His priestly title on PHI 310830 is a further reminder that he held several positions.

**Candidate (conditional) and decisive literature check:** The independently reconstructed [ἐπὶ Σαλαμῖνος] alternative is **already published**. The complete editor's commentary on [Salamine XIII, p. 39](https://www.persee.fr/doc/salam_0000-0000_1987_cat_13_1?pageId=T1_39), retrieved during the team audit, explicitly reports Mitford's alternatives [ἐπὶ τῆς πόλεως] if the block originated in Salamis and [ἐπὶ Σαλαμῖνος] if it is from Lapethos. Both phrases contain twelve letters (3+3+6 and 3+9). The museum provenance is unspecified, while stone/engraving suggest possible origin in Salamis. Thus the independent matching title in SEG 13:589 corroborates one already-published option, but cannot choose between them; the other may better fit a Salamis origin. The fully restored identification further limits certainty.

**Literature guard:** [OGIS 155 translation and note](https://attalus.org/docs/ogis/s155.html) confirms his command of Salamis while Seleukos was governor. Historical discussion of the relevant offices also exists in the [Bavarian Academy's digitized study, p. 30](https://publikationen.badw.de/en/007458579/007458579.pdf#page=30). The title is a known historical office, and the proposed supplement was already published. This is successful independent reproduction of an existing scholarly alternative, not a new contribution.

## 9. Marion-Arsinoe: what object was dedicated to Arsinoe?

[ArchPap 13 (1939) 29, PHI 310899](https://epigraphy.packhum.org/text/310899), after 270 BCE?. The marble block preserves part of -ιλαδέλφωι; the edition conjectures [βωμὸν(?) Ἀρσινόηι Φ] and two patronymics around other damaged lines.

**Test:** The exact βωμὸν + Arsinoe Philadelphos string and gymnasiarch + Stesagoras each appear only in the target. Ten corpus records match Arsinoe Philadelphos in the dative; two Cyprus-indexed records include this and a distinct tax-law PHI 303396, where the relevant phrase is itself a long conjecture. Independent physical analogues are [I.Kourion 56](https://epigraphy.packhum.org/text/208463) and [ABSA 56 (1961) 8,13](https://epigraphy.packhum.org/text/310772), both inscribed with the genitive Ἀρσινόης Φιλαδέλφου, the latter classified as a possible altar. Thus the cult and object class are directly regionally attested but the specific accusative dedication formula is not.

**Outcome:** An altar is plausible, but the block's function and the two missing personal names cannot be proven from the textual parallels or from uncertain object descriptions. A photograph and dimensions could help.

## 10. Amathous: include the definite article with the associated gods?

[SEG 38:1501, PHI 304063](https://epigraphy.packhum.org/text/304063), 142–118 BCE. A limestone block is dedicated to Sarapis, Isis, Aphrodite, and possibly associated temple gods. Lines 1–2 have Ἀφροδίτη[ι καὶ] / [συννάοι]ς θεοῖς; Bingen's alternate edition, [SEG 38:1501[1], PHI 304064](https://epigraphy.packhum.org/text/304064), inserts καὶ τοῖς. Both ΑΦΡΟΔΙΤΗΙ ending and the article lie in the gap; the latter also proposes the father's name extension on the next line.

**Test:** Exact triple Sarapis–Isis–Aphrodite occurs only in the two records of this stone. In a broader global search for Sarapis within forty characters of synnaoi theoi, 39 corpus records match. In 38 of them the phrase includes καὶ τοῖς συννάοις θεοῖς; the single article-free instance is the older target itself. The 38 include the Bingen edition, duplicates and later (predominantly Roman Imperial) dedications. An actual independent expression of this cult formula from late Hellenistic/early Roman Egypt is PHI 216069; another, [Pan du désert 69](https://epigraphy.packhum.org/text/219385), is later, and its article is itself restored. Ten Cyprus records have the sister/wife Cleopatras' title formula, supporting the royal context; [PHI 310832](https://epigraphy.packhum.org/text/310832), Palaipaphos, clearly preserves it.

**Outcome:** A clear linguistic preference for Bingen's article insertion in the searched formula, albeit with genre and chronological confounding. Because the associated gods' name, article, and other letters are missing, corpus frequency cannot certify the restored phrase or fit it to the damaged line without dimensions. The competing reading already exists; not a newly discovered restoration.

## Triage

The most concrete independent reconstruction is #8 (ἐπὶ Σαλαμῖνος; same-man precise title and matching 12 letters), but the full commentary confirms it was already published with an equally long competing alternative. The closest result is therefore a reproduction/verification of scholarship, not a novel restoration. #5 and #6 directly validate regional diplomatic/honorific vocabulary, and #10 gives a reproducible comparative argument for an existing alternative. #1 distinguishes actual alternative names but lacks a measured grid; #2 exposes a partially restored comparison rather than overstating it. The remaining cases either constrain restoration weakly or recover no specific missing word. Ten targets tested, zero established new readings.
