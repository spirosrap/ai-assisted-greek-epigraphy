# Rhodes and Kos: 10 uncertain inscriptions and one independently rediscovered published solution

Primary editions linked below were inspected. The reproducible search script is `python3 scripts/batch_dodecanese.py /tmp/greek-epigraphy-corpus/iphi.json`. Corpus scope: 178,551 records, 4,957 Rhodes and southern Dodecanese, 4,487 Kos and Calymna. Record counts include duplicate editions. The normalized index can lose alternatives and individual letter-size notation. Modern editions and precise gap lengths overrule index matches. These are textual checks, not stone autopsies.

## D01 — Lindos, early votive dedication (PHI 190723, Lindos II 30)

[Primary edition](https://epigraphy.packhum.org/text/190723), c. 400 BC. The damaged name is Ιππα̣․․․ε̣τίμου; editor already proposes Ἱππᾶ̣[ς Ἀρχ]ε̣τίμου(?). The dedication to Athena and artist Aleuas are clear.

**Test:** Search exact Ἀρχετίμου locally and combinations with Ἱππα- globally. Both return zero complete matches. The distinctive signature Ἀλεύας ἐποίησεν has only the target locally. The printed suggestion gives a grammatical nominative followed by a genitive patronymic, but fits the three dots only if the nominative's final sigma requires a separate letter position.

**Result:** No independent support for the existing name restoration; no competing exact-length local combination established. Do not infer identity from the known artist.

## D02 — Kos, incomplete Roman burial boundary (PHI 317970 / IG XII 4.3.2729)

[EF 204](https://epigraphy.packhum.org/text/317970), Marmaroto, first century BC/AD. The man is named Ποπλίου / ․․ίου τοῦ [Πο]- / [π]λίου Πτ[ολε]- / μαίου. [Modern IG edition](https://epigraphy.packhum.org/text/357866) still prints two missing letters and interprets the second Publius as the father. Older [Maiuri NSER 506](https://epigraphy.packhum.org/text/186375) read υἱοῦ instead; this is an important alternative, not a proven initial restoration.

**Test:** Search Ποπλίου + exactly two letters followed by -ίου + τοῦ Ποπλίου Πτολεμαίου: one global record, [EF 711](https://epigraphy.packhum.org/text/318367), Platani, first century BC. This is a physically different gray-marble round altar, not the damaged boundary slab. Lines 5–6 name Πόπλιος Σήϊος, son of Πόπλιος, with cognomen Ptolemaios. [Modern IG 1293](https://epigraphy.packhum.org/text/356324) confirms the name; [Berlin academy digital edition](https://telota.bbaw.de/ig/digitale-edition/inschrift/IG%20XII%204%2C%203%2C%201293) confirms the translation. Bosnakis and Hallof, ZPE 224 (2022), [pp. 152ff](https://www.academia.edu/107523805/Dimitris_Bosnakis_Klaus_Hallof_Eine_Spendeliste_von_%CE%A6%CE%99%CE%9B%CE%9F%CE%9A%CE%91%CE%99%CE%A3%CE%91%CE%A1%CE%95%CE%A3_aus_Kos_ZPE_224_2022_107_184), discuss this family and attest widespread local Seii, but this checked passage does not identify the damaged boundary owner.

**Result:** Proposed Ποπλίου [Ση]ΐου τοῦ Ποπλίου Πτολεμαίου. On the modern interpretation the man on the altar could be the father's generation; it is **not** an exact same-person match (the syntax of the damaged inscription names a son of Publius Ptolemaios, the altar names Publius Seius Ptolemaios son of Publius). Distinct monuments, same island, plausible chronological overlap, exact two-letter fit and the rare full father-name combination provide a substantive lead. The modern editions retain dots; no proof the family is identical, no exclusion of another nomen or the earlier υἱοῦ reading, and no comprehensive novelty claim. The modern IG apparatus/physical readings and Tsouli's 2013 thesis remain the next checks.

**Source-location follow-up:** the Berlin-Brandenburg Academy's [squeeze catalogue](https://ig.bbaw.de/de/abklatsche/ig-xii-insulae-maris-aegaei-praeter-delum/ig-xii-4-cos-calymna-insulae-milesiae) explicitly lists IG XII 4, 3, 2729. Tsouli's [2013 thesis](https://www.didaktorika.gr/eadd/handle/10442/33274) includes catalogue no. 653 (target) and no. 918 (comparison), as cited by the IG records; it describes the illustrated monuments in Part C. The public reader returned HTTP 403 from this environment; the downloadable PDF requires registration. Neither photo nor squeeze was inspected, so the reading remains a textual hypothesis. No external request was sent.

## D03 — Kos, Roman nomen with uncertain initial (PHI 318571 / IG XII 4.3.2724)

[EF 809](https://epigraphy.packhum.org/text/318571) reads Μαάρκου ․πινίου δημ[άρ]χου. The [modern IG edition](https://epigraphy.packhum.org/text/357861) revises the interpretation to Marcus Epinius (or Spinius) Deimachos, first century BC, rather than a demarchos.

**Test:** Exact Greek forms Ἐπινίου, Σπινίου and their nominatives found zero in the index globally. Relaxed initial + πινι- matches 27 Kos records but each is an unrelated Ἐπίνικος-family or similar form with different final consonants; none independently establishes the nomen.

**Result:** The modern personal-name interpretation supersedes the earlier apparent office. The E/S choice remains unresolved by corpus evidence; wrong office-based restoration explicitly rejected.

## D04 — Rhodes, father of a Brykountian woman (PHI 192616, SEG 27.473)

[Edition](https://epigraphy.packhum.org/text/192616), first century BC/early first century AD. Agorakles son of Apollodotos is described as Carpathiopolite; wife's inscription Συρία[ς] ․․․․․κῶνος Βρυκουντίσσας.

**Test:** Exactly five Greek letters before κωνος yields 46 global records, none Rhodian; named examples include Καλλίκωνος, Ἀθηνίκωνος and Τεισίκωνος. Complete name preceding Βρυκουντίσσας has zero matches, and husband Agorakles + Apollodotos appears only in the target.

**Result:** Several plausible patronymics fit the five-letter deficit; no evidence favors a specific one. Most hits are repeated Delphic references, not regional name-frequency information. No identity or immigration conclusion.

## D05 — Kos, association's lost cult title (PHI 208093 / IG XII 4.3.2778)

[Older edition](https://epigraphy.packhum.org/text/208093), [modern edition](https://epigraphy.packhum.org/text/357917), Platani, second/first century BC?. Boundary marker of an association with missing title ending -στᾶν and patron/leader ending Διονυσίῳ.

**Test:** θιάσου + word ending -σταν returns 23 Kos records; title + τῶν σύν returns 31. Among those is [NSER 492](https://epigraphy.packhum.org/text/186361), an independent Kos inscription designating a θίασος Βακχιαστᾶν τῶν σὺν Εὐμηλιοδώρωι. Exact title + τῶν σὺν Διονυσίωι returns zero globally.

**Result:** Βακχιαστᾶν is a real local association name, but so are many others (e.g. Ἀπολλωνιαστᾶν and Ἀθαναϊστᾶν); Dionysios here is in a personal leader formula, not necessarily the association's god. Therefore do not infer Bacchic cult solely from a theophoric name. The newer edition's additional lacuna before Dionysios further weakens the inference. A useful alternative, not selected.

## D06 — Lindos, fragment below a priestly dedication (PHI 190925, Lindos II 214)

[Edition](https://epigraphy.packhum.org/text/190925), 158 BC. A damaged separate line below the priest's dedication reads [— —]Ι̣․ι̣μ̣ο̣ς̣ Διομέν[ε]υ̣[ς — — —].

**Test:** If the first two lacuna markers represent two letters, the first name pattern is XXΙXΙΜΟΣ. Exactly one complete Rhodian name in the index has that form: Φαίδιμος in [189906](https://epigraphy.packhum.org/text/189906), early first century BC. A proposed name + Διομένευς combination is unattested globally.

**Result:** [Φα]ί[δ]ιμος is a possible name supported by an independent regional example, but the dates differ, the left lacuna is not exact, and the lower line may not be a sculptor's signature. No identification, no claim of novelty.

## D07 — Rhodes, judges and -οδοσίαν (PHI 193200, Suppl. Epig. Rodio 25a)

[Edition](https://epigraphy.packhum.org/text/193200); [associated editorial record 25](https://epigraphy.packhum.org/text/193199), both Hellenistic and referring to SEG 47.1255. The damaged legal noun ends -οδοσίαν amid a text referring to judges and proper conduct.

**Test:** Eighteen global records contain full words ending -οδοσίαν: distinct candidates include δικαιοδοσίαν (exercise of justice), ἐργοδοσίαν, μισθοδοσίαν, προδοσίαν and others. The legal-context parallel is particularly strong in [SEG 47.744[1]](https://epigraphy.packhum.org/text/297355), a Hellenistic Thessalian decree for Mylasan judges. The local judges + ὁσίως search finds just 25 and 25a; they are related editorial records, not an independent confirmation.

**Result:** [δικαι]οδοσίαν is a contextual leading candidate, strengthened by the broader lacuna visible in related record 25. Need actual physical gap and syntactic context before choosing it; the original associated record and SEG 47.1255 need a specialist comparison. Counted once, not twice.

## D08 — Lindos, broken name in family dedication (PHI 190901, Lindos II 196)

[Edition](https://epigraphy.packhum.org/text/190901), dated 168 BC by Archokrates son of Pythagoras. The dedicator's broken name reads [— —]τ̣․λέω[ν] followed by a patronymic and children.

**Test:** Regional token search for surviving -τXλεων yields one record: Ἀντιλέων in [IG XII.1 46](https://epigraphy.packhum.org/text/138581), c. 68 BC. Explicit Ἀντιλέων/Πανταλέων search similarly finds only that hit. Ἀντιλέων fits two initial letters, and Πανταλέων would require three before tau.

**Result:** [Ἀν]τ[ι]λέω[ν] is a locally attested letter-compatible candidate, but a Rhodian list a century later establishes the name, not the person. Missing patronymic and uncertain initial length prevent a determination.

## D09 — Lindos, broken sculptor's signature (PHI 190893, Lindos II 188)

[Edition](https://epigraphy.packhum.org/text/190893), c. 200–170 BC. Signature is [— —] Σι̣․․․ώνιος ἐποίησε, preceded by a partly reconstructed athletic victory.

**Test:** Two local -ώνιος + signature matches: target and [Lindos II 74](https://epigraphy.packhum.org/text/190770), c. 277 BC, Τέχνων Σιδώνιος. Wider search Σικυώνιος or Σιδώνιος followed by ἐποίησε gives nine global records, including [I.Oropos 415](https://epigraphy.packhum.org/text/180601), c. 250–225 BC, Thoinias of Sikyon. Σιδώνιος has only one letter between Ι and Ω; Σικυώνιος has two, neither fits the three printed positions literally. The apparent Isthmian chariot-victory pairing in the index is only the target and partly restored.

**Result:** Ethnic-name candidates are attested in sculpture signatures, but neither complies with literal gap length. Reject both as firm completions; the century-long gap additionally precludes a simple identification with Technon.

## D10 — Kos, missing cognomen in family epitaph (PHI 318604, EF 842)

[Edition](https://epigraphy.packhum.org/text/318604), Roman Imperial period. Aulus Cominius's cognomen/associated name reads ․ΙΛ․․․ίου; another Aulus Cominius Bassus is named on the same altar.

**Test:** Exact token pattern XΙΛXXXΙΟΥ yields two regional records, both Φιλιννίου, dated c. 180 BC and late third century BC. The Cominius surname appears only in the target locally; no global combination of that surname with a pattern-matched name was found.

**Result:** Φιλιννίου is a formal letter-count match but chronologically remote and not shown to be a Roman-period cognomen in this family. We cannot select the name. No inferred identification with Bassus.

## Extra known-answer control — Hagesagore daughter of Lysistratos (PHI 193549)

[Edition](https://epigraphy.packhum.org/text/193549), second century BC as indexed. The honorand's name survives as ․․․․α․γόρην Λυσιστράτου, honored by Lindos, Ialysos and Kamiros. Initial corpus search for names ending -γόρην independently found [193157](https://epigraphy.packhum.org/text/193157), which actually names Ἁγησαγόρην Λυσιστράτου honored by Lindos. Exact father-name pair is unique in the normalized regional index. The literal isolated dot between alpha and gamma complicates the match.

**Novelty check:** Paul A. Iversen, *Lunisolar Calendars, the Antikythera Mechanism, the Halieia of Rhodes*, [p. 63 n. 131](https://ejournals.epublishing.ekt.gr/index.php/eulimene/article/download/32837/24949#page=34), independently published precisely this restoration before this study, explicitly arguing the apparent extra space should be ignored. He also discusses chronological complications. Thus this is a successful rediscovery and useful methodological control, **not a novel finding and not included in the ten uncertain inscriptions**.

## Batch result

Ten genuinely uncertain inscription targets, one extra known-answer control. The strongest research candidate is D02's Seius-name and possible father connection. It is more closely constrained than a merely similar name, but remains unverified and should be subjected to specialist novelty and physical-letter checks before any claim. D07 and D08 offer useful ranked candidates, D03 shows why editions matter, and the remaining loci are unresolved. No new decipherment is certified.

### Fifth-sweep follow-up: D02 is a confirmed retrospective recovery, not a novel hypothesis

The [Berlin-Brandenburg Academy digital edition of IG XII 4, 3, 2729](https://telota.bbaw.de/ig/digitale-edition/inschrift/IG%20XII%204,%203,%202729) supplies both the squeeze and the printed edition image. We downloaded and directly inspected both on 22 December 2026. The printed apparatus explicitly says Segre considered the short name **[Ση]ΐου** when correcting Maiuri's υἱοῦ (line 3). Therefore our earlier corpus-based candidate exactly reproduces a published hypothesis; the 2016 editors knowingly retained the gap. The [squeeze](https://digilib.bbaw.de/digilib/Scaler?mo=clip&fn=%2Fprojects%2Fig%2Fsqueezes%2FIG_XII_4_3%2F2729%2FIG_XII_4_3-NR_2729.jpg) was inspected at 1800 × 1207 pixels (public CC BY 4.0 image, BBAW). Line 3's left edge is physically damaged: the vertical Ι and following ΟΥ are visible, but no reliable Σ or Η strokes can be discriminated in the missing area. The two-letter estimate is consistent with the published apparatus, not evidence of a particular pair of letters. The [printed edition image](https://digilib.bbaw.de/digilib/Scaler?mo=clip&fn=%2Fprojects%2Fig%2Finscriptions%2FIG-XII-4-3-2729%2Fassets%2FIG-XII-4-3-2729_editio01.jpg) specifies inventory E 884, found in 1915 at Marmaroto, height 0.19 m, width 0.24 m, thickness 0.15 m, letters 0.02 m. Neither the squeeze nor the apparatus establishes the proposed family identification. Downgrade D02 from novelty candidate to a useful independent retrieval/edition control; no new target counted. Images linked, not redistributed.
