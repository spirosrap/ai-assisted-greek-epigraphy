# AI-assisted Greek epigraphy

An independent exploratory research log by Spiros Raptis, using AI to investigate ancient Greek inscriptions. The aim is to find plausible new readings or overlooked connections between inscriptions, and test them against surviving letters, photographs and scholarly editions.

## Why this is interesting

Thousands of years ago, people carved laws, financial agreements, prayers and ordinary records into stone. Many of those inscriptions survive only in fragments. A missing word can change our understanding of a whole document. Can AI help us find the missing pieces of this historical puzzle?

We are experimenting with **Ithaca**, Google DeepMind's model for restoring, dating and attributing ancient Greek inscriptions. It can also retrieve similar inscriptions from a corpus. These are different tasks: a plausible prediction is not necessarily correct, and finding a documented parallel can be more informative than generating text.

## Current status — 23 December 2026

**2,616 distinct investigations completed across seventeen sweeps, with 102 reproducible search and cross-check scripts successfully executed.** We have recovered several suggestions and identifications independently that were already published by specialists. We have also narrowed several genuine uncertainties. **Ten potentially novel restoration loci remain, plus two concrete potential catalogue reconciliations. No novel reading or historical discovery has yet been verified.**

The counts represent examined inscriptions, not successful restorations or 2,616 separate Ithaca inference runs. The initial experiments used the Ithaca interface; subsequent sweeps primarily used reproducible corpus searches, comparison with scholarly editions, and manual/AI-assisted evidence assessment. Known-answer controls, duplicate editions, and extra follow-ups are excluded from the total. The searchable corpus contains 178,551 records; records are not necessarily distinct artifacts, and some include editorial reconstructions.

**Latest finding (23 December): exact rediscovery of a published restoration.** In the Delphic manumission contract of Phalakra, we independently proposed Ἀρισ[τογέν]ης Νικέα Λιλαιεύς by matching the damaged guarantor’s name, father and home city across two other inscriptions. The [1983 archival photograph](cases/delphi-cid-v-296-photo.md) could not resolve the eroded letters. The Aristotle University of Thessaloniki library supplied entry 296 of Mulliez’s 2019 critical edition; p. 265, line 10 contains precisely our supplement, credited in the apparatus to C. Wendel’s earlier prosopographical work. This is a positive validation of the method, **not a novel reading**. The public PHI transcription still retains the gap, illustrating why later critical editions are indispensable. The candidate has moved from the novelty shortlist to the independently recovered results; investigations and script counts are unchanged.

The latest 500-case sweep also found a reproducible cross-reference discrepancy in I.Sicily’s XML and reinforced the Thespian name-gap investigation. See the [seventeenth sweep](#seventeenth-research-sweep).

## Methodology update — 28 December 2026

A small, fixed-sample masking pilot tested whether independently sourced name candidates could recover the spelling of known personal names. It compared a deterministic frequency ranking with a contextual ranking; it did **not** measure Ithaca's restoration accuracy or establish historical identities.

- Four of the 12 masked answers were absent from the candidate inventory. Among the 11 non-control cases, the initial top-five counts were 4/11 for frequency and 5/11 for context. An audit identified editorially supplied occurrences that affected ranking; after removing those occurrences, both rankings reached 5/11. This sensitivity check is not a comprehensive corrected benchmark, and the small convenience sample does not demonstrate a reliable contextual advantage.
- Both saved ranking runs were independently reproduced. Reproducibility is not the same as independence: alternate editions of the same object, editorial restorations, later attestations and contextual attributions potentially derived from a held-out inscription can contaminate the evidence. An answer-key-blind ranking program also does not establish that a pretrained language model has never seen the answer.
- Future tests should use systematically selected, held-out objects, an explicit source and edition concordance, preserved editorial markup, independently sourced contextual attributes, a closed evidence-only baseline and active leakage controls. Candidate coverage and ranking accuracy should be reported separately.

The practical conclusion is that these tools can generate spelling shortlists for expert review, but we have not established a dependable improvement over a simple frequency baseline, or verified a new decipherment. Plausible names remain hypotheses until the physical and scholarly evidence supports them.

### Follow-up systematic test — 28 December 2026

A second, pre-specified experiment used raw [I.Sicily EpiDoc editions at a pinned revision](https://github.com/ISicily/ISicily/tree/baab6679196e9281716de86af73a26c43d681041), not the normalized I.PHI corpus or a pretrained language model. It held out 367 eligible name forms across 213 conservatively grouped inscription clusters. The frequency-only and contextual rankers used the same evidence-only candidate inventory.

| Outcome (all 367 cases) | Frequency | Context |
|---|---:|---:|
| Correct spelling in candidate pool | 47 | 47 |
| First place (secondary endpoint) | 23 | 30 |
| Top five (primary endpoint) | 47 | 47 |

**The primary endpoint shows no improvement.** Candidate coverage was the main constraint: 320 answers were absent, 153 cases had no candidates, and the median pool contained just one candidate. The secondary first-place improvement is a possible signal, not a validated performance advantage.

The frozen results and paired uncertainty calculation were reproduced in a separate audit. That audit identified imperfect object grouping (both over-merging and under-merging), a normalization-order issue affecting 23 accepted occurrences including four held-out cases, and a cyclic-shuffle control that left context unchanged for all nine discordant first-place cases. No direct answer leakage was established; nevertheless the object split and associated uncertainty require repair. Place-only ranking matched full context on first-place correctness, and randomized tie handling attenuated the gain. Further case-level permutations were exploratory, not preregistered cluster-level validation. No corrected scores have been claimed for the identified normalization or grouping defects.

The next step is to improve coverage using independently attested names, establish an object-level edition concordance, and freeze consistent normalization and a stronger cluster-level control before evaluating a fresh holdout. This is a methodological experiment, not a new inscription reading or an assessment of Ithaca's general accuracy. The case-level data and detailed audit remain private.

### Coverage-first transfer test (later on 28 December 2026)

A new fixed sample of 275 Sicilian name forms, one per conservative dependency family, tested whether independently attested names from another region improve candidate coverage. The eligibility rules now admit strictly legible complete word wrappers, normalize Greek consistently before casefolding, and distinguish support-level grouping from weaker links used to block potentially dependent records from opposite sides of the split. The previously scored holdout families were excluded from fresh target selection. This is a retrospective experiment on known public material, not an unseen-source model benchmark.

The expanded inventory combined the revised I.Sicily training evidence with 1,033 screened edition-surface attestations from Catherine Dobias-Lalou and collaborators' 2024 [IGCyr2/GVCyr2 dataset](https://doi.org/10.6092/unibo/amsacta/7796), [second critical edition](https://doi.org/10.60760/unibo/igcyrgvcyr2) (consulted 2026). Authority-list headwords, supplied text and normalized person/name references were not used as attestations.

| Outcome (same 275 targets) | Sicily only | Sicily + Cyrenaica |
|---|---:|---:|
| Correct spelling in candidate pool (primary endpoint) | 52 | 57 |
| Frequency top one / top five | 30 / 49 | 29 / 50 |
| Place-context top one / top five | 31 / 48 | 34 / 49 |

**Five previously unavailable spellings were recovered, but 218 remained unavailable.** Coverage increased from 18.9% to 20.7% (+1.82 percentage points; descriptive paired bootstrap interval +0.36 to +3.64 points). Expansion added 313 case-candidate slots, including 308 distractors. The median candidate pool still contained one name. The location-based secondary result is worth investigating: in 200 pre-specified metadata permutations over the sampled families, none reached the observed expanded-context first-place count of 34. The top-five comparison did not demonstrate a contextual advantage. These are bounded corpus results, not validated general restoration performance.

The revised identity checks joined previously identified same-support examples and separated a known bibliography-year collision; the frozen experiment replayed byte-for-byte, with separate source and numerical checks. Unencoded object aliases, incomplete editorial markings and retrospective metadata can still undermine independence. The most promising next step is to improve coverage through geographically relevant, inscription-backed name attestations, while recording the added distractors and keeping source-object independence explicit. No new decipherment has been verified. Detailed case data and local audit files remain private.

## Potentially novel contributions — awaiting specialist review

**We have generated plausible candidate readings for real, damaged inscriptions that we have not found stated in the sources examined so far.** These are potentially novel *proposals*, not verified novel discoveries. The prior-publication search is incomplete, especially where the full original commentary or later corpora are unavailable. The searchable transcription alone cannot establish novelty.

Ten particularly concrete candidate loci for specialist assessment are:

| Proposed contribution | What is new in our investigation | Novelty and verification boundary |
|---|---|---|
| [Hypaipa, SEG 57.1168](cases/batch-phrygia-lydia.md): Ὀν[ησιφό]ρῳ | A five-letter supplement for a foster child's damaged name, with two matching regional attestations of the name. | No exact proposal located in the checked sources; the 2007 chapter is identified but access is gated, and the plate has not been inspected. The LGPN-Ling name taxonomy independently supplies eleven matching nominative forms, subject to inflection/date/geography; it is not person-level evidence. |
| [Stratos, IG IX.1² 2:393](cases/batch-western-mainland.md): Φοι[τιᾶνος] | A genitive ethnic designation with two regional comparanda and a third-century Delphic parallel fitting the estimated gap. | The original printed apparatus inspected leaves it incomplete and debates the person's role. An exhaustive later-literature check and physical verification are lacking. |
| [Iasos, I.Iasos 217](cases/batch-caria.md): Κρυασσεύς / Μυλασσεύς | A constrained shortlist of regional ethnics for a donor whose origin is missing. | Crowther's catalogue leaves the donor unidentified. Neither candidate is unique; the original photo and text are now visually checked, but the worn block cannot resolve the proposed ethnic. Further editions and a modern close-up are needed. |
| [Delos, ID 1442](cases/batch-delos.md): Κτησίππου | A proposed donor-name supplement based on the same gift sequence in two later inventories. | Limited previews of Dürrbach–Roussel (1935), pp. 148 and 173, leave the donor unresolved and already cross-reference the three inventories. Bruneau (1970) and Van Straten (1981) identify the recurring offerings. Full apparatus, RICIS scope and physical fit remain unverified; an archival/editorial face-label discrepancy prevents measuring the gap from the available photo. See the [28 December audit](cases/batch-delos.md#28-december-2026-bounded-source-audit). |
| [Samos, IG XII 6.1.178](cases/batch-samos.md): [Κα]λ̣[λι]λάου | Rare nine-letter name fits the dots and preserved suffix of a festival organizer; one unbracketed comparator from Delphi (196 BC). | The printed IG apparatus and BBAW image were inspected: no such proposal in that apparatus, but the worn image cannot settle the letters. The 1999 article and later scholarship need checking. |
| [Athens, Agora XV 21 (AR05)](cases/batch-attic-rosters.md): [Ἀρχέβ]ιος / [Χαρίσ]ιος | Two documented fourth-century men of Lamptrai fit a five-letter gap before ΙΟΣ in a civic list. Archebios is attested in dated Athenian records before and after the estimated date. | Stroud's original 1972 edition and current AIO leave this line unrestored. The complete 2026 Athenian Onomasticon reveals Charisios as a genuine competing candidate, with his contemporaneous Samian cleruchic council service a caveat. A museum-supplied archival photograph appears to be a distinct view but does not discriminate between the supplements; no new squeeze is possible due to the stone's condition. Neither reading is established. [30 December evidence status](cases/batch-attic-rosters.md#30-december-2026--museum-source-access-update). |
| [Delphi, FD III.2 170 (DM03)](cases/batch-delphi-manumissions.md): Ἄγω[ν Ἀριστίωνος] | A ten-letter father-name candidate for a witness; two independent documents dated c. 130–129 BC name Agon son of Aristion as a witness under the same priests. | In the older text the missing area could contain a separate witness rather than a patronymic. The 2019/2022 CID V critical edition and stone/squeeze are not checked; no prior proposal ruled out. |
| [Athens, IG II² 2095 (AE19)](cases/batch-attic-ephebes.md): [Τελεσφόρος] | A wholly lost personal name before the partially preserved father's name Symphoros of Kephisia. A separate roster of AD 169/70 identifies Telesphoros with this father and deme; another matching father/deme supports a possible cohort link. | No physical gap measurement or surviving personal-name letters. A later same-father/deme Philippos is also known. The target is a fragmentary name list, not a securely dated cohort; the linked catalogue and Onomasticon do not supply the proposed name for this line. |
| [Athens, Theban woman's epitaph, IG II² 8891 (AF15)](cases/batch-attic-funerary-prosopography.md): [Τιμ]άνθα / [Μελ]άνθα | Two conditional three-letter prefixes: the Assos name Timantha is attested as feminine in the third century BCE; a fifth/early-fourth-century BCE Boeotian block at Kreusis prints Melantha with a doubtful final alpha; its grammatical interpretation and gender remain uncertain. | Ginestí Rosell's 2012 autopsy and photographs (figs. 72–73, inspected) leave the name incomplete; PHI prints three dots but physical width is not established. Longer Kydrantha also exists. No matched person, no new reading established. |
| [Thespiai, IG VII 1888 C.12 = IThesp 485 (CG060)](cases/sweep16-central-greece.md#cg060--phi-145376): [ΑΕΣΧΡ]ΟΝΔΑΣ / [ΑΙΣΧΡ]ΟΝΔΑΣ | The war-dead list retains ΟΝΔΑΣ with five printed missing positions; the archaic Tanagra attestation of the first spelling is a regional fifth-century comparator. | The 1883 original facsimile and Roesch's full 2009 apparatus confirm the five-position printed gap; the current IG VII² 3, 2019 edition dates the separate Tanagra-area comparator to the fifth century BCE. LGPN-Ling yields nine matching forms under epichoric omicron/omega equivalence. Actual stone/squeeze remain unchecked. No unique name or identity, novelty unestablished. |

**What would count as a contribution?** A specialist can evaluate these proposals against the original stone, squeeze or photograph, letter placement, dialect and grammar, archaeological context, independent parallels, and all relevant editions. Two separate questions must be answered: (1) is the reconstruction justified by the evidence, and (2) has anyone already published it? A confirmed previously unknown reading or connection could become a new contribution; a confirmed known proposal is a positive methodological check, not novelty. Two focused questions were sent to the relevant editorial teams on 22 December 2026; neither a confirmed new reading nor a confirmed catalogue correction has been established. The source texts and reproducible searches are provided so a reviewer need not rely on an AI prediction.

## Additional evidence for a published conjecture

**[Locri, SEG 47.1483](cases/batch-italy-sicily-prosopography.md): a rare name on a curse tablet.** D’Amore’s 1997 paper (p. 96, n. 8) questioned whether the proposed M-name [Μ]ελανέα had appropriate historical attestations beyond the material she knew. A separate mid-third-century BCE civic decree from [Kyme, IK 7, line 12](https://epigraphy.packhum.org/text/268277) preserves the relevant name stem in a prytanis’s genitive, Μελάνεο[ς]. This is an independent historical name-form comparator, not a new decipherment or proof of the original nominative, nor evidence of the same person. The 2010 Oxford LGPN V.A name index explicitly lists Μελανεύς. Lazzarini and Poccetti (2018, pp. 243–245, no. 9) still leave both name forms open and report that the tablet has gone missing; the 2019 discussion reproduces the 2013 edition without filling the initials. The full 1999 and 2013 apparatus and LGPN individual entry remain to be checked. The comparison’s priority is unestablished. This is separate from the ten potentially novel loci and the two catalogue reconciliations.

## Catalogue corrections and duplicate records

This is a separate contribution category: correcting scholarly data links and metadata is useful even without deciphering a new letter. Two concrete potential reconciliations are documented for the relevant database editors; neither is counted among the ten tentative reading loci.

| Case | Evidence and proposed review |
|---|---|
| **Fayoum, Louvre MND 856 / Ma 4979 — likely duplicate association records** | Both [CAPInv. 73](https://assocgr.saxo.sc.ku.dk/CAPI/viewing.php?id=73&view=resultassoc) and [CAPInv. 1914](https://ancientassociations.ku.dk/assoc/viewing.php?id=1914&view=resultassoc) cite TM 6544 and refer to the same inscription, yet give different locations, military-title readings (*laarches* vs *ilarches*) and certainty about an association. The [Louvre catalogue](https://collections.louvre.fr/ark:/53355/cl010278459) and [Oxford CPI 257 (2025)](https://cpi.csad.ox.ac.uk/CPI-II/CPI-257.html) support Fayoum and *ilarches*. Ask the Inventory editors whether these distinct database identifiers should be linked or reconciled. Same-object evidence is checkable now; whether to merge or amend records remains their decision. [Full case](cases/batch-egypt-prosopography.md). |
| **Kamarina, I.Sicily ISic030055 — apparently incorrect PHI cross-reference** | Both current [ISic030054 XML](https://github.com/ISicily/ISicily/blob/master/inscriptions/ISic030054.xml) (Manganaro 1989, Kam. IV) and [ISic030055 XML](https://github.com/ISicily/ISicily/blob/master/inscriptions/ISic030055.xml) (Kam. V) link PHI 331918. PHI [331918 / SEG 39.999](https://epigraphy.packhum.org/text/331918) is Kam. IV and matches 030054; [331919 / SEG 39.1000](https://epigraphy.packhum.org/text/331919) is Kam. V and matches 030055’s names/text. Recommend reviewing 030055’s PHI link (331919 in place of 331918). Both XML files report inventory 8020; shared inventory is not proof of duplicate text. No editor acceptance yet. [Detailed case](cases/sweep17-diaspora.md). |

**Previously published corrections located in older corpus records (not new discoveries):**

- **Bechet amphora, SEG 49.1021:** a 2023 autopsy supersedes the older Euphranor/Eukrates reading with Euanor/Damokrates III; two distinct stamps support the revised date and eponym/month pairing. [Lower Danube notes](cases/batch-lower-danube.md).
- **Meydancık Kalesi, PHI 286885:** Brixhe's 1989 revised text, reproduced in Fischer-Bovet (2023), identifies Meas son of Molesis, an Aspendian lampadarch. The earlier record is still fragmentary; inconsistent SEG reference numbers need checking. [Cilicia notes](cases/batch-cilicia-cappadocia.md).

[Prepared specialist questions and official feedback routes](cases/review-queries.md) for the catalogue case and the Athenian roster. Both specific questions (catalogue reconciliation and Athenian roster) were emailed to the relevant editors on 22 December 2026. No editor acceptance of either proposal has been established. The 30 December museum response improves source access for the Athenian roster without resolving its reading. For CG17-006, the modern edition has resolved the priority question; no specialist request for novelty verification is necessary. The separate Delphi Agon patronymic candidate still awaits its own edition check.

## Most promising unresolved candidates

Ordered by the strength and specificity of the available evidence and the practical value of a next check, not by numerical confidence. Brackets indicate missing or supplied letters, never letters we claim to have read from the stone.

| Priority / inscription | Candidate | Why it is interesting | What remains to check |
|---|---|---|---|
| **1. [Delos, ID 1442 (DE04)](cases/batch-delos.md)** | **Κτησίππου** (Ktesippos), donor of votive eyes | Two later inventories preserve the same donor in the same unusually specific sequence of gifts. | The 1935 edition already cross-references the inventory passages. The [EFA photographs](https://doi.org/10.34816/efa.archives.1135555) may not use the edition's face designations; neither is registered to B.28. Check the complete apparatus and correct face before assessing the gap; registers may share a source. |
| **2. [Hypaipa, SEG 57.1168 (PL17)](cases/batch-phrygia-lydia.md)** | **Ὀν[ησιφό]ρῳ** (Onesiphoros), foster child | Fits the five missing letters; both exact Lydian name matches have this form. The neighbouring name Elpidephoros lends a suggestive thematic parallel. | Eleven matching name forms in the [LGPN-Ling sensitivity check](cases/lgpn-ling-nameform-cross-check.md) make lexical uniqueness untenable. Inspect Herrmann–Malay 2007, no. 101, including its original photograph and commentary. |
| **3. [Olympia, IvO 112 (O05)](cases/batch-olympia.md)** | **Εὔπορος Διός**, sacred flute player | Two lists give the same two preceding flute players followed by Euporos son of Dios; IvO 110 preserves the three names. | The [original 1896 facsimile and commentary](https://api.onb.ac.at/iiif/image/v3/131FB500/uk4nGb4ncnBE1Qvd/full/max/0/default.jpg) have now been inspected: 107 and 110 were already the editors’ basis for the reconstructed roster. No next-line letters can support the specific name. Lower priority; possible extrapolation, not a decipherment. |
| **4. [Iasos, I.Iasos 217 (CA07)](cases/batch-caria.md)** | **Κρυασσεύς** or **Μυλασσεύς**, donor's place of origin | Both fit the approximate five-letter gap before -σεύς; regional examples support each. Another donor on the same block has the shorter Μυλασεύς spelling. | The original photo (ASAA 45–46, fig. 45) and transcription have now been inspected. The worn block and original blank ethnic do not settle the gap. Migeotte (1993) places the entry at the lower right and cautions about its date; a detailed close-up or squeeze is needed. |
| **5. [Balboura, SEG 28.1217](cases/batch-lycia-pamphylia.md)** | **Στέφανος**, unnamed benefactor | A distinct local dedication by Stephanos names the same unusually specific wife, Ammia alias Tertia, daughter of Hermaios, in an imperial priesthood context. | Read the 1978 publication and check the damaged head. The connection may already be known; no physical reading is established. |
| **6. [Thasos, SEG 17.422 (NA12)](cases/batch-north-aegean.md)** | **Ἀπολλόδωρος Κύκνου**, official | Another Thasian text appears to preserve complementary parts of the same rare name/patronymic combination. | Both records include supplements. Check original editions for circular dependence and assess adjacent officers, dates and surviving traces. |
| **7. [Atrax, I.Atrax 17](cases/batch-thessaly.md)** | **Ἀλεξάνδρωι**, beneficiary of a decree | An independent dedication attests Alexandros son of Thrasylochos, a prominent local family of the right period. | Patronymic is conjectural; compare the 2016 corpus apparatus and actual fragment width. The city attribution (Phalanna/Pelinna) is also unresolved. |
| **8. [Stratos, IG IX.1² 2:393](cases/batch-western-mainland.md)** | **Φοι[τιᾶνος]**, ethnic designation | Fits the approximate missing letters and two regional attestations. The printed apparatus inspected so far leaves the word incomplete. | Only ΦΟΙ is secure. The role of the person is debated and the editor could not locate the stone; compare earlier and later editions. |
| **9. [Olbia, IosPE I² 117 (B07)](cases/batch-black-sea.md)** | **Πουρθάκης Μανιάγου**, magistrate | A separate local list names a strategos with the matching uncommon patronymic in an overlapping period. | Given name is entirely lost; another Maniagos is documented. Check original apparatus, chronology and prosopography rather than transferring an identity. |

Sixth-sweep follow-up:

- **[Termessos, SEG 57.1524](cases/batch-inland-anatolia.md): prior conjecture recovered.** [Θεο]δότῃ fits the approximately three missing letters, but direct inspection of the 2007 printed edition now confirms the authors explicitly proposed it alongside [Διο]δότῃ. The original figure 77 is too weathered to choose. Removed from the novelty shortlist, retained as a methodological cross-check.
- **[Syros, IG XII.5 712,84](cases/batch-cyclades.md): candidate rejected.** The 2000 re-edition (Kiourtzian no. 117) instead reads Isidoros son of Apikrantios of Gyaros. A published concordance explicitly connects these records. Our earlier Eunomios proposal had been based on an obsolete transcription; it is removed from the novelty shortlist.

**Seventh-sweep follow-up:** Samos IG XII 6.1.178 offers the tentative rare name Καλλιλάου in line 2 and Δεινοκράτης in line 7; the printed apparatus also offers the shorter Δημοκράτης for line 7. The public image is too worn to decide. A separate [Thessaloniki donor/victor comparison](cases/batch-macedonia-thrace.md) corroborates an existing reconstructed rare name (Baebius Terraeus Neikostratos) from a dated local victor list rather than establishing a new reading.

**Eighth-sweep follow-up:** Agora XV 21 adds a new candidate locus after an exact-gap text test, original-edition check, and a full independent name-index search. The latter uncovered a viable alternative that the first corpus query missed. For Miletos VI.2 800, [Σέ]ξ̣του is a secondary exact-shape lead under the name-text constraints, but the original commentary and plate are still needed. The Delos hypothesis has been narrowed further: Bruneau's 1970 discussion already links the same inventory objects, and names Ktesippos from the later list. A subsequent 28 December source audit found the cross-references already in the 1935 printed commentary; the missing name itself remains a conjecture of unestablished priority.

**Ninth-sweep follow-up:** two additional candidate loci (Delphi Agon/Aristionos and Athens Telesphoros/Symphoros) and one reclassification (Termessos Theodote was already proposed). The main shortlist increases from seven to eight. Iasos's exact location on the architectural block and broader dating were established from Migeotte's full study; the physical gap remains unresolved.

Other candidates, including the [Macedonian name Mantous](cases/batch-northern.md), [the Thessaloniki tomb penalty](cases/batch-northern.md) and the [Selinous curse tablet](cases/batch-western-greek.md), remain in the linked notes. Prioritization is provisional and can change after examining primary material.

## Independently recovered results already in scholarship

These are positive checks of the **search and evidence-comparison method**, not discoveries. Some published readings are secure; others are conjectures. Recovering a previously proposed conjecture does not prove it correct.

| Inscription | Result recovered independently | Published evidence and status |
|---|---|---|
| **[Delphi, CID V.1 no. 296 / SGDI II 1747 (CG17-006)](cases/delphi-cid-v-296-photo.md)** | **Ἀρισ[τογέν]ης Νικέα Λιλαιεύς**, guarantor of Phalakra’s liberation contract | Mulliez (2019), p. 265, l. 10 prints the identical restoration and credits Wendel in the apparatus. Two independently retrieved inscriptions provided the exact name, father and city before the modern edition was inspected. **Published restoration independently recovered; not novel, and not directly confirmed on the eroded stone.** |
| **[Thyrrheion, IG IX 1², 2, 251 (AA15)](cases/batch-aitolia-akarnania-contextual.md)** | **[Ἀλ]καίνετος**, with Νικαίνετος and Δικαίνετος as alternatives | The [1957 apparatus](https://digilib.bbaw.de/digilib/Scaler?mo=clip&fn=%2Fprojects%2Fig%2Finscriptions%2FIG-IX-12-2-251%2Fassets%2FIG-IX-12-2-251_editio01.jpg) explicitly credits Rhomaios (1916) for the first and Klaffenbach for the other two. Our exact local and global queries reproduced all three. The squeeze was inspected; missing letters are not resolved. **Previously published conjectures independently recovered, not novelty.** |
| **[Kos, IG XII 4.3.2729 (D02)](cases/batch-dodecanese.md)** | **[Ση]ΐου** (Seius), a two-letter supplement | Segre's exact conjecture is cited in the 2016 [printed apparatus](https://telota.bbaw.de/ig/digitale-edition/inschrift/IG%20XII%204,%203,%202729). We inspected both the original squeeze and the edition image: the missing letters are not distinguishable. **Prior conjecture confirmed; reading and family identity still unproved.** |
| **[Aigion / Thespiai, Rizakis Achaïe III 118 and IThesp 62](cases/batch-western-mainland.md)** | The hostage Nikias son of Korrinadas and later land commissioner | Rizakis (2008), citing Holleaux, explicitly gives the same identification. **Published identification independently reproduced.** |
| **[Perge, PHI 313915](cases/batch-lycia-pamphylia.md)** | Diodoros son of Eumelos | Separate altar preserves the name; Şahin (1995) already proposes the identification. **Published suggestion reproduced.** |
| **[Delphi, D07](cases/batch-delphic.md)** | **Κλεοβούλου**, missing councillor's name | Daux's 1954 footnote explicitly supplies this name in the target. The two lists were already editorially connected. **Prior restoration recovered.** |
| **[Delphi, D05](cases/batch-delphic.md)** | **Ἀριστομάχου**, possible councillor | Daux's 1943 chronology explicitly gives the tentative restoration. **Existing conjecture reproduced, not solved.** |
| **[Miletos, VI.3 1222](cases/batch-ionia.md)** | Alternative reading of a sacrificial regulation | Exact formula comparison independently reproduces Carbon's 2021 correction. **Published correction recovered.** |
| **[Antinooupolis, SEG 27.1031](cases/batch-egypt.md)** | Augustus's distinctive imperial titulature | A separate Dandara dedication from the same regnal year supports the restoration; Bingen published it earlier. **Prior restoration corroborated.** |
| **[Evron, SEG 37.1516](cases/batch-levant.md)** | **Σαμάκωνος**, priest Samakon | The name is complete on a later local mosaic; Meimaris et al. already print the restoration in their chronology. **Published reading independently recovered.** |
| **[Thyrrheion, IG IX.1² 2:243](cases/batch-western-mainland.md)** | **[Ἀλυ]πήτου**, possible patronymic | The [original printed apparatus](https://telota.bbaw.de/ig/digitale-edition/inschrift/IG%20IX%201%C2%B2,%202,%20243) explicitly considers this alongside [Ἀγα]πήτου. **Existing alternative recovered; choice not established.** |
| **[Hermione and Nauplia, IG IV 720 and 672](cases/batch-argolid-corinthia.md)** | Marcus Aurelius Rufus son of Rufus, recurring rare combined civic-career description | Rizakis–Zoumbaki, *Roman Peloponnese I* (2001), ARG 53, groups both inscriptions under one individual. The published index text was located; official PDF images inaccessible. **Previously published identification independently recovered.** |
| **[Prusias, IK 91](cases/batch-bithynia.md)** | Correction of the peace-keeping phrase | A. Martin's 1987 correction, indexed in PHI 279916, already gives the relevant reading. **Published correction recovered, not a new reading.** |
| **[Termessos, SEG 57.1524](cases/batch-inland-anatolia.md)** | **[Θεο]δ̣ότῃ**, a missing wife's name | Original 2007 [printed edition, no. 70, p. 144](https://www.austriaca.at/0xc1aa5572%200x0016b04d.pdf#page=100) explicitly offers this and [Διο]δότῃ. [Figure 77](https://www.austriaca.at/0xc1aa5572%200x0016b052.pdf#page=41) was directly inspected; too worn to discriminate. **Prior conjecture recovered; not a verified reading.** |

Additional sixth-sweep cross-checks of existing supplements: [Cyrene's Hera priestess roster](cases/batch-africa-diaspora.md) repeats six name/patronymic pairs in a separate list, and a separate Lepcis Magna dedication preserves the same household. [Tegea, Sparta and Megalopolis](cases/batch-peloponnese.md) supply matching civic officials and related annual records. These comparisons support existing readings; none is presented as a novel reconstruction.

**Published resolution located in a stale corpus entry (not independently predicted):** the old Naxos Artemis boundary stone SEG 25.937 was solved by Angelos Matthaiou in 2023 as Δολομεδείας, a previously unknown cult epithet, through repeated autopsy ([published article](https://grammateion.gr/sites/grammateion.gr/files/articles/grammateion_12_2023_49-52_0.pdf)). Our search found the paper, not the reading independently. This and a later-corrected Tenian epitaph are excluded from the 100 new uncertain targets.

This is why a corpus match is only the beginning. The Kos and Phalakra examples are particularly useful: the searchable Greek transcriptions left gaps open, while the printed apparatuses revealed that Segre and Wendel had made the same respective suggestions. Without inspecting the latter, we might have mistaken an independent rediscovery for a new contribution.

## Research log

| Sweep | New targets | Cumulative |
|---|---:|---:|
| Initial cases, Rhamnous, Attic leases, Delphi, Northern Greece, funerary inscriptions | 63 | 63 |
| Attic decrees, Delos, Crete, Rhodes/Kos, Boeotia | 51 | 114 |
| Euboea, Olympia, Cyprus, Black Sea, Thessaly | 51 | 165 |
| Ionia, Caria, Egypt, Sicily/Magna Graecia, Aeolis/Mysia | 51 | 216 |
| Lycia/Pamphylia, Phrygia/Lydia, Levant, Northern Aegean, western mainland Greece | 100 | 316 |
| Inland and Northern Anatolia, Cyrenaica/North Africa, Cyclades, Peloponnese | 100 | 416 |
| Aphrodisias, Samos/Ikaria, Roman diaspora, Attic sanctuaries, Macedonia/Thrace | 100 | 516 |
| Ephesos, Miletos/Didyma, Bithynia, Attic rosters, Argolid/Corinthia/Achaia | 100 | 616 |
| Smyrna/Erythrai, Delphi manumissions, Pisidia/Pamphylia, Attic ephebes, Kos/Rhodes | 100 | 716 |
| Egypt/Nubia, Chios/Lesbos/Troas, Cilicia/Cappadocia, Eleusis, Lower Danube | 100 | 816 |
| Southern Italy/Sicily, Arcadia/Laconia, Pontos/Paphlagonia, Attic votives, Syria/Phoenicia | 100 | 916 |
| Cyprus, Crete, Aeolis/Mysia/Pergamon, Attic funerary, Boiotia | 100 | 1,016 |
| Attic civic and associations, Delphi, Olympia/Epidauros, Rhodes, Euboea, Phrygia, Lycia/Pamphylia, Macedonia, Thessaly | 200 | 1,216 |
| Aitolia/Akarnania, Lokris/Phokis, Kos, Cyclades, Lydia, Caria, Attic ephebic and funerary, Thrace/Danube, northern Black Sea | 200 | 1,416 |
| Chios, Lesbos/Tenedos, Boiotia, Delphi manumissions, Ionia, Mysia/Pergamon, Peloponnese, Epirus/Corcyra, Attic demes, Attic decrees/inventories | 200 | 1,616 |
| Aegean, central Greece, western Anatolia, Attica, western and northern Greece | 500 | 2,116 |
| Aegean islands, central Greece, Anatolia, Attica, diaspora | 500 | **2,616** |

[Browse all case notes](cases/) · [Reproduce the search tests](scripts/README.md) · [Research protocol](PROTOCOL.md)

<details>
<summary>Detailed sweep-by-sweep record, original cases and follow-up findings</summary>

| Case | What we tested | Outcome |
|---|---|---|
| [Thessaloniki–Delos diplomatic inscription](cases/01-thessaloniki-delos.md) | Hide a known city name | Generative restoration missed the known word; retrieval found the exact source. |
| [AIO 3709: a damaged agricultural lease](cases/02-aio-3709.md) | Examine an unresolved potential month name, compare readings and test a known rental clause | No month in the two exploratory restoration lists; the control also missed its known month but retrieved the source. Published photograph inspected, letter not independently resolved. |
| [SEG 70.39: honorand Medon?](cases/03-medon.md) | Search for repeated names and inscription layout across 178,551 corpus records | Two broader formula parallels found; neither resolves the name or exact formula. |
| [AIUK 4.7 no. 4: possible imperial letter](cases/04-imperial-letter.md) | Test chronological distribution of proposed proclamation language | 54 exact-form records; no securely dated late-antique match located. Supports editorial caution, not a new reading. |
| [Agora XVI 340: Severan decree](cases/05-severan-exegete.md) | Search for civic decisions following the advice of a Pythian interpreter | One independent Delphic comparandum, in two editions; no decision between competing restorations. |
| [Delphic Dodekais, four inscription cases](cases/06-09-dodekais.md) | Test three personal identifications and one disputed ritual word | Same-year councillor candidate for Dionysodoros; possible family links; one lexical comparison reinforces existing emendation. No identification established. |
| [Two Marathon-list fragments](cases/10-11-marathon-fragments.md) | Photograph and letter-group comparison against the known names | Neither matches the full preserved sequence. The letters do not determine new names. |

### First research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Initial cases and further Delphi/Marathon comparisons (cases 02–11) | 10 | Individual case notes above |
| Rhamnous decrees | 12 | [Batch notes](cases/batch-rhamnous.md) |
| Attic leases and property records | 10 | [Batch notes](cases/batch-attic-leases.md) |
| Delphi council rosters | 10 | [Batch notes](cases/batch-delphic.md) |
| Northern Greece and Macedonia | 11 | [Batch notes](cases/batch-northern.md) |
| Funerary inscriptions | 10 | [Batch notes](cases/batch-funerary.md) (plus one dating check) |
| **First sweep total** | **63** | |

### Second research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Attic assembly, honorary and citizenship decrees | 10 | [Batch notes](cases/batch-attic-decrees.md) |
| Delos inventories and accounts | 10 | [Batch notes](cases/batch-delos.md) |
| Crete treaties and laws | 11 | [Batch notes](cases/batch-crete.md) |
| Rhodes and Kos | 10 | [Batch notes](cases/batch-dodecanese.md) |
| Boeotia and Thespiai | 10 | [Batch notes](cases/batch-boeotia.md) |
| **Second sweep total** | **51** | |
| **First two sweeps** | **114** | |

Each of the five additional scripts was executed successfully on the same 178,551-record snapshot. Duplicate editions are comparators, not additional targets. One extra Dodecanese published-restoration control was excluded. The totals count attempted investigations (not independent discoveries); some uncertainties turn out to have been resolved or discussed in printed commentary not visible in the searchable transcription.

### Third research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Euboea (Eretria) | 10 | [Batch notes](cases/batch-euboea.md) |
| Olympia sanctuary staff rosters | 10 | [Batch notes](cases/batch-olympia.md) |
| Cyprus | 10 | [Batch notes](cases/batch-cyprus.md) |
| Black Sea Greek inscriptions | 11 | [Batch notes](cases/batch-black-sea.md) |
| Thessaly | 10 | [Batch notes](cases/batch-thessaly.md) |
| **Third sweep total** | **51** | |
| **First three sweeps** | **165** | |

All five additional scripts ran successfully. The 51 new targets have distinct PHI identifiers; the regional groups do not overlap the previous sweeps. Later editions and published alternative readings were checked when available; a candidate recovered from a known source is not a new discovery.

### Fourth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Ionia (Miletos and Priene) | 10 | [Batch notes](cases/batch-ionia.md) |
| Caria | 10 | [Batch notes](cases/batch-caria.md) |
| Egypt | 11 | [Batch notes](cases/batch-egypt.md) |
| Sicily and Magna Graecia | 10 | [Batch notes](cases/batch-western-greek.md) |
| Aeolis and Mysia | 10 | [Batch notes](cases/batch-aeolis-mysia.md) |
| **Fourth sweep total** | **51** | |
| **All four sweeps** | **216** | |

Reproducible corpus comparisons and checks against editions were performed for all five groups. An extra control from Messina was excluded: an already-published fragment join recovers the merchant's epitaph. Earlier literature and duplicate editions remain decisive controls.

### Fifth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Lycia and Pamphylia | 20 | [Batch notes](cases/batch-lycia-pamphylia.md) |
| Phrygia and Lydia | 20 | [Batch notes](cases/batch-phrygia-lydia.md) |
| Levant and Arabia | 20 | [Batch notes](cases/batch-levant.md) |
| Northern Aegean islands | 20 | [Batch notes](cases/batch-north-aegean.md) |
| Western mainland Greece | 20 | [Batch notes](cases/batch-western-mainland.md) |
| **Fifth sweep total** | **100** | |
| **All five sweeps** | **316** | |

**Selected evidence and remaining candidates:**

- **Hypaipa, SEG 57.1168 (PL17):** a funerary inscription for a painter has a second fostered person's damaged name. Ὀν[ησιφό]ρῳ fits the five missing letters and has two regional exact-name parallels; other names fit too. The original plate and apparatus must be inspected before proposing a new reading.
- **Thasos, SEG 17.422 (NA12):** another local fragment IG XII.8 303 appears to preserve complementary parts of Apollodoros son of Kyknos. Both published texts contain supplements; the relationship may already be known or editorially circular. The underlying photographs and commentary are needed.
- **Balboura (PHI 283684):** a distinct local inscription supports the identification of the deceased through the wife's double name. The proposed connection remains unverified against the full published commentary.
- **Thyrrheion, IG IX.1² 2:243:** [Ἀλυ]πήτου fits both the missing letters and regional name evidence. Direct inspection of the printed apparatus shows it was already considered alongside [Ἀγα]πήτου. **Stratos, IG IX.1² 2:393:** Φοι[τιᾶνος] has exact-length regional support; the printed apparatus leaves it incomplete and discusses the role of guarantors versus a secretary. The stone was not located by the editor, and neither reading is verified.
- **Perge, Palmyra and Aigion:** targeted searches recovered previously published personal-name restorations or identifications from separate monuments. In particular Rizakis (2008), citing Holleaux, explicitly identifies the Thespian hostage Nikias son of Korrinadas with a later land commissioner; our independent search reproduces the connection. These are useful controls, not discoveries.
- **Evron (SEG 37.1516):** a damaged priest's name, Samakon, is complete on a separate mosaic dated about 27 years later. Meimaris and collaborators already print the proposed restoration; the identification is not a discovery.
- **Kos follow-up:** the Academy's public squeeze and printed edition for IG XII 4.3.2729 were retrieved and directly inspected. The exact name [Ση]ΐου is already in Segre's conjecture, cited in the 2016 apparatus. Lost letters cannot be distinguished from the squeeze; remove this from the novelty shortlist.
- **Iasos follow-up:** the first publication and exact photographic figure reference for I.Iasos 217 were located; the two nine-letter regional ethnics remain possibilities. Another donor on the same block uses the shorter single-sigma Mylasian spelling, so the approximate gap length alone cannot decide. The figure itself remains uninspected.

These are 100 further actual investigations, not 100 successful readings. The five new groups exclude previous targets and their scripts preserve the specific search tests. No new reading has been established.

### Sixth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Inland southern Anatolia | 20 | [Batch notes](cases/batch-inland-anatolia.md) |
| Northern Anatolia | 20 | [Batch notes](cases/batch-northern-anatolia.md) |
| Cyrenaica and other North Africa | 20 | [Batch notes](cases/batch-africa-diaspora.md) |
| Cyclades and southern Aegean | 20 | [Batch notes](cases/batch-cyclades.md) |
| Eastern/southern Peloponnese | 20 | [Batch notes](cases/batch-peloponnese.md) |
| **Sixth sweep total** | **100** | |
| **All six sweeps** | **416** | |

The 100 target IDs are distinct and absent from the preceding committed case notes. All five new scripts independently reran successfully. Existing supplements were corroborated through the Cyrene priestess and Lepcis household records, the Tegea and Sparta name comparisons, and the Megalopolis annual wall-repair lists. Northern Anatolia produced several plausible name completions and an occupational-term countercheck against recent scholarship. Two already-solved Cycladic controls are explicitly excluded. The Delos archival photograph and Thasian family-name follow-up concern old targets and are not additional investigations. No new decipherment established.

### Seventh research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Aphrodisias | 20 | [Batch notes](cases/batch-aphrodisias.md) |
| Samos and Ikaria | 20 | [Batch notes](cases/batch-samos.md) |
| Roman Greek diaspora | 20 | [Batch notes](cases/batch-roman-diaspora.md) |
| Attic sanctuaries | 20 | [Batch notes](cases/batch-attic-sanctuaries.md) |
| Macedonia and Thrace | 20 | [Batch notes](cases/batch-macedonia-thrace.md) |
| **Seventh sweep total** | **100** | |
| **All seven sweeps** | **516** | |

All five additional scripts independently reran successfully on the same corpus. The Aphrodisias edition identifiers and PHI identifiers, including the mapped Aphrodisias IDs, were checked against the earlier target notes. Published photographs/squeezes were directly inspected where accessible, not assumed legible. Examples:

- **Samos (SM04):** Καλλιλάου is an exact-shape but rare candidate for the festival organizer. The printed edition and public BBAW image are now checked. Δεινοκράτης fits another lacuna, but the apparatus explicitly suggests Δημοκράτης, warning against mechanically equating every dot with a mandatory missing letter.
- **Thessaloniki:** a separate victor catalogue dated 252/253 gives the reconstructed donor's very rare name; this corroborates a prior supplement, not a new reading.
- **Aphrodisias:** six physical images/squeezes were inspected; no decisive new strokes emerged. A long family name and cult title already had published commentary.
- **Rome/Latium:** multiple editions of the Veleda oracle are one artifact, and the source of the Faustus chronological correction was located. Neither is new evidence for a decipherment.
- **Attica:** updated AIO commentary displaced an older reconstructed demonym/name in an image-linked dedication; alternative names remain unresolved.
- **Earlier candidates re-audited:** the Syros name proposal is explicitly contradicted by the 2000 re-edition, identified via published concordance. The Olympia 1896 original drawing and commentary were retrieved, and show the editors already used the comparison rosters; the surviving fragment cannot substantiate the extrapolated name.

### Eighth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Ephesos | 20 | [Batch notes](cases/batch-ephesos.md) |
| Miletos and Didyma | 20 | [Batch notes](cases/batch-miletos-didyma.md) |
| Bithynia | 20 | [Batch notes](cases/batch-bithynia.md) |
| Attic public rosters | 20 | [Batch notes](cases/batch-attic-rosters.md) |
| Argolid, Corinthia and Achaia | 20 | [Batch notes](cases/batch-argolid-corinthia.md) |
| **Eighth sweep total** | **100** | |
| **All eight sweeps** | **616** | |

All five scripts independently reran successfully. The 100 IDs were checked against every prior committed case note and are distinct. Findings:

- **Athens:** an original five-slot lacuna in the Lamptrai roster permits Archebios, but a second search of all 74,813 records in the 2026 Athenian Onomasticon uncovered Charisios, a second contemporary eight-letter name. Two compatible candidates with dated independent attestation, not an established identification.
- **Miletos:** Sextus fits two missing letters before ΞΤΟΥ in a 47/46 BC religious association record. Older transcription confirms the gap; no paired name/father, original apparatus or decisive photo. Secondary candidate only.
- **Ephesos:** direct original article/plate examination shows an attractive apparent physical join was already tentatively discussed in 1991, and a nearby decree by a different hand is not its continuation.
- **Bithynia:** a published correction at Prusias and a bilingual road-inscription comparison provide useful tests: the parallel confirms the general clause but its imperial numeral differs, so it cannot simply be copied.
- **Hermione/Nauplia:** our compelling common-name and career comparison was already published in the 2001 regional prosopography. Reclassified as a rediscovery, not novelty.
- **Prior shortlist:** the complete Delian cult chapter (Bruneau 1970) confirms the object comparison and gives Ktesippos from the later list, but does not supply the name in the damaged target. Hypaipa's original chapter is now precisely located but is login-gated. No confirmed original decipherment yet.

### Ninth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Smyrna and Erythrai | 20 | [Batch notes](cases/batch-smyrna-teos.md) |
| Delphi manumission transactions | 20 | [Batch notes](cases/batch-delphi-manumissions.md) |
| Pisidia and Pamphylia | 20 | [Batch notes](cases/batch-pisidia-pamphylia.md) |
| Attic ephebic and athletic records | 20 | [Batch notes](cases/batch-attic-ephebes.md) |
| Kos and Rhodes | 20 | [Batch notes](cases/batch-kos-rhodes.md) |
| **Ninth sweep total** | **100** | |
| **All nine sweeps** | **716** | |

All five new scripts were rerun. One new target (PHI 4230) had appeared previously only as a comparative record, not a target; no target ID was repeated across the nine sweeps. The Delphi transactions are distinct documents, not necessarily distinct architectural blocks.

- **Delphi:** Agon son of Aristion is independently attested under the same priests in two close-dated witness lists; the ten-letter gap could be a patronymic or a different witness. The modern CID V corpus remains unchecked. Candidate locus added.
- **Attic ephebes:** separately inscribed AD 169/70 roster records Telesphoros son of Symphoros of Kephisia. It supplies a strong candidate for a completely missing name in another list with compatible chronology. A second matching father/deme exists, although prior scholars already related that father. No physical name-width constraint; candidate locus added.
- **Smyrna and Erythrai:** general Hermogenes with proposed father Hermogenes has an independent name and office comparator, but revised dating and duplicate-copy complexities prevent a secure association. Louvre photograph of a Smyrna inscription shows the right-edge loss.
- **Pisidia:** distinct Tymandos dedication supports the rare Plouristr- ethnic stem; another Termessos monument corroborates a priest's daughter and son-in-law, and a Selge family dedication corroborates a long restored name. No uniquely established new reading.
- **Kos and Rhodes:** five printed IG editions and a high-resolution squeeze were inspected. The squeeze shows that the geographical supplement in IG XII4.1.5 is a prior conjecture, not surviving letters. Local name and patronymic comparisons from dated civic lists corroborate several existing suggestions.
- **Previous shortlist:** actual Termessos 2007 apparatus and photograph now checked: Θεοδότη was already proposed. Removed from potential novelty. The Iasos 1993 study supplies an exact stone location and wider dating, but no restored ethnic.

### Tenth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Egyptian and Nubian personnel and dedications | 20 | [Batch notes](cases/batch-egypt-prosopography.md) |
| Chios, Lesbos, and Troas | 20 | [Batch notes](cases/batch-chios-lesbos-troas.md) |
| Cilicia and Cappadocia | 20 | [Batch notes](cases/batch-cilicia-cappadocia.md) |
| Eleusinian prosopography | 20 | [Batch notes](cases/batch-eleusis-prosopography.md) |
| Lower Danube, Scythia Minor, Moesia and Dacia | 20 | [Batch notes](cases/batch-lower-danube.md) |
| **Tenth sweep total** | **100** | |
| **All ten sweeps** | **816** | |

The 100 distinct PHI target IDs were checked against all earlier case notes; none occurred in them. No additions or withdrawals from the eight strongest restoration candidates. One new, separate catalogue correction candidate was documented.

- **Egypt:** one likely duplicate CAPInv association with conflicting metadata, cross-checked against the official Louvre catalogue and 2025 Oxford translation. Two devotional graffiti by a cavalryman named Crispus with the same two brothers support a probable family linkage; different units and missing chronology caution against transferring names or identifying his horse.
- **Chios:** the original 1913 edition confirms the six-slot personal-name gap before -τος Ἀντιμάχου, but dates it to the late third century BCE. The independent Rhodian comparator Eukleitos son of Antimachos is dated c. 100–68 BCE. Thus the same-person hypothesis fails chronologically; a name-shape candidate alone is not promoted to the shortlist. Clodius and Archiades remain weaker, conditional name completions.
- **Cilicia:** the later edition already supplies the missing patronymic, origin and office of Meas. Independent comparanda corroborate known civic titles and priestly offices without establishing newly deciphered names.
- **Eleusis:** an uncommon ΤΥ?ΙΧΙΔΟΥ pattern has no literal match; the closest attested Boeotian form requires additional letters. The proposed Claudius Lysiades has an independently attested civic role but exceeds the apparent width. Both remain unpromoted.
- **Lower Danube:** 2023 examination of the Bechet amphora supersedes an older conjecture; corrected stamps have independently attested parallels. Newer editions also correct other records and expose alternate editions as duplicate evidence.
- **Delos follow-up:** the exact RICIS 202/0428 reference has been identified; digital retrieval failed for it and neighbouring controls. Roussel's 1915 study supplies independent known donor and gift evidence but not the particular lost name in ID 1442. Current candidate remains tentative.

### Eleventh research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Southern Italy and Sicily | 20 | [Batch notes](cases/batch-italy-sicily-prosopography.md) |
| Arcadia and Laconia | 20 | [Batch notes](cases/batch-arcadia-laconia.md) |
| Pontos and Paphlagonia | 20 | [Batch notes](cases/batch-pontos-paphlagonia.md) |
| Attic votives and dedications | 20 | [Batch notes](cases/batch-attic-votives.md) |
| Syria and Phoenicia | 20 | [Batch notes](cases/batch-syria-phoenicia.md) |
| **Eleventh sweep total** | **100** | |
| **All eleven sweeps** | **916** | |

All five new scripts reran successfully, including the 2026 Palmyra dataset and Athenian Onomasticon comparisons. All 100 target IDs are distinct and absent from prior committed case notes and scripts. No new reading is established, and the eight-candidate shortlist is unchanged.

- **Locri:** primary 1997 paper and photograph examined; an independent Hellenistic name-form comparator from Kyme strengthens a published hypothesis. Novelty of the comparison requires a further literature check.
- **Tegea:** Agetoridas fits two missing positions before doubtful eta; two complete Rhodian examples support that name. Expanding the search to allow the doubtful letter to be alpha uncovers local Onatoridas in another Tegean list (partially restored) and remote Nestoridas. The BBAW inventory lists squeezes for the target; no digital image inspected. No exclusive reading.
- **Pontos/Paphlagonia:** inspected Mitford's and Bean's printed editions, separating competing restorations from apparent corroboration in duplicate records. Bilingual Latin confirms Carnuntum as origin without settling the precise lost Greek phrase.
- **Athens:** Kalaides of Xypete is independently supported by the matching father and deme, but Paschidis already linked him in 2008. Two possible hoplite-general family leads have unresolved chronological or source problems.
- **Palmyra:** the new open 2026 dataset ([DOI 10.5281/zenodo.18934260](https://doi.org/10.5281/zenodo.18934260)) helps recover already-published bilingual name readings and suggests two possible family clusters spanning generations. Neither genealogy nor a new supplementation is established.
- **Delphi follow-up (not counted as a new target):** another decree places Agon son of Aristion and Teison together as councillors; their co-service does not resolve the lost patronymic in FD III.2 170. The printed modern entry is still needed.

### Twelfth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Cyprus | 20 | [Batch notes](cases/batch-cyprus-prosopography.md) |
| Crete | 20 | [Batch notes](cases/batch-crete-prosopography.md) |
| Aeolis, Mysia and Pergamon | 20 | [Batch notes](cases/batch-pergamon-mysia-prosopography.md) |
| Attic funerary prosopography | 20 | [Batch notes](cases/batch-attic-funerary-prosopography.md) |
| Boiotia | 20 | [Batch notes](cases/batch-boiotia-prosopography.md) |
| **Twelfth sweep total** | **100** | |
| **All twelve sweeps** | **1,016** | |

All five new scripts reran successfully. All 100 target IDs are distinct and absent from the preceding committed notes and scripts. One conditional restoration locus added to the review shortlist; no new reading established.

- **Theban epitaph in Athens:** three estimated missing letters before -άνθα; an independently published Assos female name Τιμάνθα fits. Root retrieved Ginestí Rosell's actual 2012 photos, showing upper-left loss and worn inscription, not enough to measure the gap precisely. Further study found a closer Boeotian comparator Μελάνθα on I.Thespies 595, omitted by the PHI exact query and published after the regional name index. Its gender/grammar needs checking; both conditional prefixes remain, with a longer-gap alternative.
- **Cyprus:** modern IG XV 2.325 revises the Golgoi dedication and uncertain Aphrodite epithet. Kafizin digraphic editions corroborate several established readings. These are source synchronization and verification, not new readings.
- **Crete:** Hylleis was initially the only exact three-letter tribe-name match at Lato, but the original lacuna is unmeasured; the modern institutional index already considers that possibility and Baldwin Bowsky's 1989 prosopography supports Echanoreis instead. Not promoted.
- **Pergamon/Mysia:** independently attested priestly father–son pair and architect Nikon suggest constrained leads; exact family generation and identity remain uncertain. Kyme's missing corporate name was proposed previously.
- **Boiotia:** independent same-city records corroborate Timodamos son of Euthoinos and Epenetos son of Herakon; a modern correction identifies Agrippas as Caesarean. Other family-pair comparisons remain unverified.
- **Locri follow-up:** directly checked the Oxford LGPN V.A name-index entry, confirming Μελανεύς is indexed in coastal Asia Minor. The person-level record remains inaccessible; no claim that the comparison is novel.

### Thirteenth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Attic civic records | 20 | [Batch notes](cases/batch-attic-civic-prosopography.md) |
| Attic association and financial records | 20 | [Batch notes](cases/batch-attic-associations-prosopography.md) |
| Delphi civic decrees and official lists | 20 | [Batch notes](cases/batch-delphi-civic-prosopography.md) |
| Olympia and Epidauros | 20 | [Batch notes](cases/batch-olympia-epidauros-prosopography.md) |
| Rhodes and southern Dodecanese | 20 | [Batch notes](cases/batch-rhodes-dodecanese-prosopography.md) |
| Euboea | 20 | [Batch notes](cases/batch-euboea-prosopography.md) |
| Phrygia | 20 | [Batch notes](cases/batch-phrygia-prosopography.md) |
| Lycia and Pamphylia | 20 | [Batch notes](cases/batch-lycia-pamphylia-prosopography.md) |
| Macedonia | 20 | [Batch notes](cases/batch-macedonia-prosopography.md) |
| Thessaly | 20 | [Batch notes](cases/batch-thessaly-prosopography.md) |
| **Thirteenth sweep total** | **200** | |
| **All thirteen sweeps** | **1,216** | |

The 200 target identifiers were checked for uniqueness, corpus membership, and absence from the preceding committed notes and scripts. Ten separate search scripts support these investigations. The name-taxonomy cross-check and three further source follow-ups on earlier loci are not extra targets. The selected records contain missing or uncertain text, and individual notes distinguish duplicate editions, conjectures and independent comparanda.

- **Attic associations, IG II² 2453 (AA01):** a lost personal name before the patronymic Diognetos of Rhamnous may be Diogeiton, independently documented in the Athenian Onomasticon and ID 1505 on Delos. The index and corpus date that comparator slightly differently (147/6 versus 146/5 or 145/4 BCE). The target’s broad late-second-century dating and entirely absent personal name prevent an identification. A secondary follow-up, not a new restoration locus.
- **Rhodes, PHI 138652 and 190458:** the uncommon double father/adoptive-father pairing of Samiades and Sosigenes recurs in a family dedication and naval list; the naval entry actually preserves only the beginnings of the two names, not the patronymic or adoption formula. The apparent match could reflect a previously supplied reading based on the family text, so the 1932 edition and 1933 correction must be checked before claiming independence.
- **Phrygia, PHI 270933:** an alternate transcription (270932) conjectures a wife named Meltine. A separate monument, SEG 28.1127 (271405), records Aurelius Zenodotos and wife Meltine; MAMA XI P172 confirms the distinct monument. This corroborates the *previously proposed* name, not the same couple or the damaged text. Competing readings, other bearers and physical fit remain unresolved.
- **Delphi, PHI 238013:** the name Philutas is no new comparative finding: Bousquet and Daux discussed the Pellanian comparator in 1940/1, and Bousquet’s 1977 correction on p. 462 explicitly reads Philuta rather than Archyta in FD III.4 403 VIII. The original paper and the later printed correction were checked. No new reading in the target.
- **Euboea, Macedonia, Thessaly:** Cairns’s previously published fragment join recovers names in an older Euboean text; independent deeds corroborate Olynthian names; later editions correct name readings and dates at Hypata and Atrax. Chronologically incompatible matches were rejected rather than promoted.
- **Lycia/Pamphylia, Attic civic, Olympia/Epidauros:** additional precise institutional, athletic, family and roster parallels include already published identifications and plausible alternatives; missing letters and uncertain dates were not converted into asserted readings.
- **Earlier-candidate recheck:** [LGPN-Ling taxonomy](cases/lgpn-ling-nameform-cross-check.md) gives eleven matching nominative patterns for Hypaipa (instead of the much smaller exact inflected-text shortlist); Kallilaos is the sole matching nine-letter headword for Samos under the assumed pattern. The taxonomy is not exhaustive and does not establish identities, region, or editorial independence. The Theban and Tegean alternatives remain open, and the 2017 Stratos study does not settle the damaged ethnic.

No new high-priority candidate is added merely because a name matches; nine potentially novel loci and the separate catalogue reconciliation remain under review.

### Fourteenth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Aitolia and Akarnania | 20 | [Batch notes](cases/batch-aitolia-akarnania-contextual.md) |
| Lokris and Phokis (excluding Delphi) | 20 | [Batch notes](cases/batch-lokris-phokis-contextual.md) |
| Kos | 20 | [Batch notes](cases/batch-kos-contextual-prosopography.md) |
| Cyclades (excluding Delos) | 20 | [Batch notes](cases/batch-cyclades-contextual-prosopography.md) |
| Lydia | 20 | [Batch notes](cases/batch-lydia-contextual-prosopography.md) |
| Caria | 20 | [Batch notes](cases/batch-caria-contextual-prosopography.md) |
| Attic ephebic lists | 20 | [Batch notes](cases/batch-attic-ephebic-contextual.md) |
| Attic funerary records | 20 | [Batch notes](cases/batch-attic-funerary-contextual.md) |
| Thrace and Danube | 20 | [Batch notes](cases/batch-thrace-danube-contextual.md) |
| Northern Black Sea | 20 | [Batch notes](cases/batch-north-black-sea-contextual.md) |
| **Fourteenth sweep total** | **200** | |
| **All fourteen sweeps** | **1,416** | |

All 200 new target IDs were checked against the pinned corpus and previous committed notes and scripts. All ten new scripts executed successfully and independently reran. The extended name-form sensitivity checks and follow-ups for old candidates are not counted as new targets.

- **Thyrrheion, IG IX 1², 2, 251 (AA15):** our independent corpus query suggested [Ἀλ]καίνετος from a contemporary local roster naming the same seer, with Νικαίνετος and Δικαίνετος as other exact-length possibilities. The original 1957 printed critical apparatus, retrieved and inspected, explicitly credits Rhomaios (1916) for [Ἀλ]καίνετος and Klaffenbach for the two alternatives. This is a particularly direct positive retrospective test of the method. The archival squeeze is worn and broken; the two different fathers preclude equating the two known men. All three are *published conjectures*, not a discovery.
- **Amphissa, IG IX 1², 3, 758 (LP07):** Iphidamas appears to be the only exact PHI name match, but the original 1968 apparatus is based on Jamot's handwritten copy; the stone was sought unsuccessfully in 1933 and the two-letter gap and letter Μ are editorial. Oxford LGPN-Ling adds an archaic exact-form alternative and eight name forms when the doubtful iota is relaxed. The 1968 text does not explicitly propose Iphidamas, but the evidence does not justify promoting it to the main shortlist.
- **Naxos and Paros:** Kalleas son of Epiktetos is a possible connection between the Naxian theatre dedication and a civic crown inscription; both names have editorially supplied sections. The Diphanes comparison uses the actual published Parian relief from the Museum of Cycladic Art. Neither identification establishes a new reading. **Kos:** later IG editions withdraw older supplied names and confirm established family relationships, including Bassus.
- **Lydia and Caria:** independent records confirm a married pair Diadochos and Hermonassa but disqualify two tempting same-name identifications of their unnamed son. The apparent Julian name restoration in an Aphrodisian gate erasure was already proposed; the original apparatus was checked. The damaged physician title at Blaundos has competing published interpretations.
- **Thrace/Danube and northern Black Sea:** Makarov's 2015 physical fragment join at Chersonesos identifies Xenon son of Timotheos where an older text was uncertain. A seemingly compelling sequential name match elsewhere fails against a later corrected edition. Independent building inscriptions corroborate already published names at Tanais; a separate Olbian inscription corroborates two restored name/patronymic pairs; a bilingual record confirms a Greek name from its Latin counterpart. Prior scholarship and duplicate-text dependencies are distinguished.
- **Attic ephebic and funerary lists:** multiple generations of similarly named families and dating conflicts prevent restoration of the lost names. A joined composite already accounts for two consecutive names.
- **Earlier-candidate rechecks:** the 1987 regional LGPN I forward index does not list Kallilaos in the relevant interval; it predates the 1999 publication of the Samian name fragment, so is not proof of absence. Direct visual inspection of I.Thespies 595 corrects a prior OCR interpretation: the final alpha of the comparative name is doubtful and the capital letters below it are a facsimile, not a second line. Timantha remains the stronger exact-shape female comparator; Melantha remains conditional. The nine-locus shortlist is unchanged.

No verified novel decipherment. All source checks are linked in the case notes, and comparison-only results are retained separately from the principal review candidates.

### Fifteenth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Chios | 20 | [Batch notes](cases/batch-chios-contextual.md) |
| Lesbos and Tenedos | 20 | [Batch notes](cases/batch-lesbos-tenedos-contextual.md) |
| Boiotia | 20 | [Batch notes](cases/batch-boiotia-contextual.md) |
| Delphi manumissions | 20 | [Batch notes](cases/batch-delphi-manumission-contextual.md) |
| Ionia | 20 | [Batch notes](cases/batch-ionia-contextual.md) |
| Mysia and Pergamon | 20 | [Batch notes](cases/batch-mysia-pergamon-contextual.md) |
| Peloponnese | 20 | [Batch notes](cases/batch-peloponnese-contextual.md) |
| Epirus, Corcyra and Illyria | 20 | [Batch notes](cases/batch-epirus-corcyra-contextual.md) |
| Attic demes and religious records | 20 | [Batch notes](cases/batch-attic-demes-contextual.md) |
| Attic decrees and inventories | 20 | [Batch notes](cases/batch-attic-decrees-inventories-contextual.md) |
| **Fifteenth sweep total** | **200** | |
| **All fifteen sweeps** | **1,616** | |

All 200 new target IDs are in the pinned corpus, unique and absent from earlier committed notes and scripts. Ten separate search scripts support these investigations. Follow-ups on Iasos and Stratos are not counted as new targets.

- **Mysia/Pergamon:** we independently linked the uncommon name Aulus Iulius Aneiketos on two separate monuments (Pergamon tomb and Kula-area honour, AD 123/4). A search of the literature located Thonemann's 2022 discussion of precisely this comparison, including the tentative estates/kinship hypothesis. The publisher citation and indexed passage were checked; the entire chapter was not accessible. This independently reproduces a scholarly hypothesis, not a discovery.
- **Ionia:** the Klaros officials' names and a lost prytanis look promising against two independent delegations, but a third inscription with the same three officials gives a different prytanis. A concrete negative control on assuming identical rosters imply identical personnel. Macer's genealogy and Teian recutting already appear in the literature.
- **Delphi/Boiotia:** Polyzalos and Perikalos fit the printed mask in SGDI II 1765, but Baunack’s original apparatus documents further stone damage and a discrepant older copy; he already considered compounds in -καλος. The mask is editorial, not secure physical evidence; neither name is promoted. Another apparent council match is contradicted by a nine-letter name versus a six-dot gap and different dating. Later editions resolved or revised several Boiotian entries, not new readings.
- **Chios/Lesbos:** published Neileas identity, independent Artemis epithet comparanda, and a reciprocal family-name comparison around Eresos. The latter does not justify restoring the erased name or establishing relatedness; several later editions corroborate older conjectures.
- **Peloponnese and Epirus/Corcyra:** independent Spartan gymnasiarch inscriptions corroborate a restored co-official's name. At Butrint a distinct inscription gives the same Archias son of Essyrios, but a different office; whole-roster transfer is rejected. Several witness-name comparisons support earlier restorations rather than establish new ones.
- **Attic demes and inventories:** later editions recover names including Konon son of Kleisthenes and Diokles son of Diokles. A separate same-year decree corroborates the published Bakchylos son of Philonides restoration. An older apparent personal name in an inventory is corrected to an ear belonging to Nike, as already established by Aleshire. No new reading.
- **Earlier-candidate follow-ups:** the original Iasos 1969 figure 45 and transcription no. 47 are finally visually checked via the public embedded reader: the initial edition leaves the ethnic wholly blank, while no. 45 on the same block has the single-sigma Mylasian form. The reproduction is too worn to measure the gap or confirm letters. Stratos' proposed Φοι[τιᾶνος] is correctly accented as a genitive, and a third-century Delphic decree supplies a third comparison with the same official-list usage, but the preceding personal name is conjectural and the target's stone remains missing.

No new high-priority candidate is added solely on the strength of a name-shape match. Nine provisional restoration loci and one possible catalogue reconciliation remain under review.

### Sixteenth research sweep

| Region / document group | New targets | Detailed cases |
|---|---:|---|
| Aegean (Chios, Lesbos/Tenedos, Rhodes and Kos) | 100 | [Case notes](cases/sweep16-aegean.md) |
| Central Greece (Boiotia, Delphi, Thessaly and Phokis/Lokris) | 100 | [Case notes](cases/sweep16-central-greece.md) |
| Western Anatolia (Ionia, Mysia, Caria, Lydia, Phrygia) | 100 | [Case notes](cases/sweep16-western-anatolia.md) |
| Attica (civic records, inventories, rosters and dedications) | 100 | [Case notes](cases/sweep16-attica.md) |
| Western and northern Greece (Peloponnese, Epirus, Macedonia, Thrace) | 100 | [Case notes](cases/sweep16-west-north.md) |
| **Sixteenth sweep total** | **500** | |
| **All sixteen sweeps** | **2,116** | |

All five new scripts were independently rerun successfully. The 500 explicitly listed target IDs are present in the pinned corpus, unique across the five groups and absent as PHI IDs from earlier committed notes and scripts. They all have corresponding individual case entries. Known alternate editions are comparanda, not new targets; distinct record IDs do not guarantee distinct physical stones. This enlarged pass mixes unresolved-lacuna screening and retrospective checks of editorial supplements rather than claiming 500 independent decipherments.

- **Thespiai (new conditional review locus):** [IG VII 1888 C.12](cases/sweep16-central-greece.md#cg060--phi-145376) is a name on a war memorial, traditionally dated 424 BCE. Two editions preserve the same five-position mask before ΟΝΔΑΣ. The regional comparator ΑΕΣΧΡΟΝΔΑΣ fits the archaic alphabet and printed width; independent taxonomy and dialect checks reveal alternatives, and the original apparatus and photograph were not yet inspected in this sweep. Added as the tenth tentative locus, not a discovery.
- **Attica:** a lost sponsor's name in a 327/6 BCE Dionysia dedication might be Ktesippos son of Chabrias, but a scholarly thesis explicitly excludes that year for his recorded victory. The original 1837 copy of the lost comparison inscription was visually inspected; it has no preserved Aixone demotic and no date. No restoration promoted.
- **Aegean:** an undated Chios corpus entry supplies consular names independently corresponding to 148 CE, a known dating rather than new chronology. Separate personal-name and office comparisons show plausible connections but not identity; later Kos and Lesbos editions contain already-published corrections.
- **Western Anatolia:** the rare joint priestly titles in Miletos/Didyma, a Pergamon dual cult and Thyateiran high-priestly family genealogy were corroborated via separate inscriptions. Missing text and name identity are not recoverable solely from these parallels.
- **Western/northern Greece:** independent Spartan honorific texts and Butrint manumissions corroborate existing name and title restorations. A matched Leukopetra pair shares the same AD 239 date and officials, confirming published context. A Thracian family comparison recovers a previously published correction of a Roman prefect's identity.
- **Previous-locus follow-ups, not counted as new targets:** Locri's 2018 and 2019 publications leave the incomplete name unresolved and the former reports the tablet missing; the 1999 and 2013 critical apparatus still need checking. The digital RICIS search returns 27 Delos entries but none for the relevant ID 1442 record, so the printed 2005 entry remains needed. Sardis catalogue no. 671 supplies a separate foster-family naming comparison for Hypaipa without forcing the proposed name.

Ten tentative restoration loci, one possible catalogue reconciliation and the Locri name-form comparator remain separate categories. No verified new decipherment or confirmed priority.

### Seventeenth research sweep

| Region / document group | New targets | Detailed cases |
|---|---:|---|
| Aegean islands (Crete, Cyclades, Delos, Euboea, Samos) | 100 | [Case notes](cases/sweep17-islands.md) |
| Central Greece (Delphi, Boiotia, Thessaly) | 100 | [Case notes](cases/sweep17-central-greece.md) |
| Anatolia (Lycia, Pamphylia, Pisidia, Cilicia, Bithynia, Pontos, Cappadocia) | 100 | [Case notes](cases/sweep17-anatolia.md) |
| Attica (damaged names, demotics, family relations) | 100 | [Case notes](cases/sweep17-attica.md) |
| Diaspora (Egypt, Cyrenaica, Syria, Cyprus, Italy/Sicily) | 100 | [Case notes](cases/sweep17-diaspora.md) |
| **Seventeenth sweep total** | **500** | |
| **All seventeen sweeps** | **2,616** | |

All 500 target IDs match the individual case headings, are present in the pinned corpus, and do not occur as IDs in the previous committed case/script baseline. A normalized duplicate pair in Attica was detected and one record replaced; no exact normalized-text collisions remain among the 500. Distinct corpus records are not a guarantee of distinct physical artifacts.

- **Delphi:** Ἀρισ[τογέν]ης Νικέα Λιλαιεύς in SGDI II 1747 was an especially informative review candidate: exact estimated gap, patronymic, city, period, and two independent attestations (SGDI II 1700 and 1793). **23 December follow-up:** [the modern CID V.1 edition prints this exact restoration and credits Wendel](cases/delphi-cid-v-296-photo.md). Reclassified as independent rediscovery, not novelty. A separate official-roster comparison gives a conditional date for an undated manumission, not a new text.
- **Kamarina:** two corresponding I.Sicily XML files and PHI editions provide directly checkable evidence of a likely incorrect cross-reference, distinct from decipherment. No editor was contacted during this sweep.
- **Thespiai (follow-up, not a new target):** the 1883 facsimile confirms the surviving letters and five missing positions as drawn; the 2009 apparatus identifies Thebes Museum inventory 2017 and archival squeeze range BE00204–212. The modern Berlin IG edition confirms the regional fifth-century comparator. Actual squeeze inspection and prior literature remain necessary.
- **Other regions:** the Samian name/patronymic pairs and Attic family parallels provide conditional identity leads, not unique restorations; Anatolian and diaspora source checks recover already-published readings and corroborate extant texts. No additional reading is promoted merely on frequency or similarity.

The sweep initially brought the tentative list to eleven loci; the 23 December Delphi edition check reduces the current list to ten. Two catalogue reconciliation candidates and the previously published Locri conjecture’s name-form comparator remain separate. No verified new decipherment or confirmed priority.

**Leading comparisons from the fourth sweep:**

- **Iasos, I.Iasos 217:** two regional place-of-origin names (ethnics), Κρυασσεύς and Μυλασσεύς, fit a five-letter estimated gap preceding preserved -σεύς; neither can be assigned to the donor without additional evidence. Crowther's published catalogue also leaves this ethnic incomplete.
- **Selinous, Bettarini Defixiones 4:** a partly lost name on a curse tablet may be Διόνδας, found in another approximately contemporary curse tablet from the same city. The comparator is itself uncertain, and the missing left edge may hide a longer name. The modern catalogue identifies the exact artifact and relevant published plate.
- **Philae 41:** a separate contemporary-region inscription explicitly confirms a strategist's combined Pathyrite and Latopolite jurisdictions, supporting the proposed lost district but not the official's identity.
- **Miletos VI.3 1222:** an alternative reading of a sacrificial regulation follows the same formula elsewhere in the city. Carbon published this correction in 2021; independent reproduction is a methodological check, not novelty.
- **Antinooupolis, SEG 27.1031:** the distinctive proposed imperial title identifying Augustus with Zeus Eleutherios is independently attested in a Dandara dedication from the same regnal year (18). Bingen had already published the restoration.
- **Kyme, SEG 47.1658:** a different local decree attests the same two names in reversed father/son order, supporting the plausibility of one existing restoration only; this is not a genealogical identification.

**Additional follow-ups on previous sweeps:** the actual photograph and current personal-name catalogue for the Attic stele ending -μώ do not favor Δαμώ over the editors' more common alternatives; the damaged area is lost. For Olbia, another contemporary magistrate named Maniagos provides an alternative father-name context. For Atrax, the complete commentary is in the printed 2016 corpus; no freely readable copy was found. These results reduce certainty rather than inflate the shortlist.

**Leading candidates and comparisons from the third sweep:**

- **Olbia, IosPE I² 117 (B07):** a lost magistrate's given name stands before the partly preserved father-name Maniagos. A separate same-city magistrate dedication, IosPE I² 86, explicitly names Πουρθάκης Μανιάγου. Same office, unusual father-name and roughly overlapping dates give a specific identity hypothesis; no name letters survive in the target and the adjacent father's name is not unique.
- **Olympia, IvO 112 (O05):** two other sanctuary rosters contain the same two sacred flute players, followed by Euporos son of Dios (Εὔπορος Διός). The damaged third name may match, but the tiny surviving trace and line width need examination. Both names preceding the gap are partially supplied.
- **Atrax, I.Atrax 17:** an independent local dedication names Alexandros son of Thrasylochos, apparently fitting the approximate gap and the tentatively restored patronymic in a civic decree. A specialist study confirms the actual family and period, not the proposed identification. A distinctive Phalanna decree also supports one of the competing city names.
- **Eretria, Eretria XI 312.17:** an independent Iasos record provides a grain donation with the same quantity, one thousand medimnoi of wheat. It supports the proposed commodity without establishing it.
- **Salamis, Salamine XIII 77:** the proposed 12-letter official title was already published by Mitford, alongside an equally long alternative dependent on the uncertain provenance. The full 1987 commentary was located and checked. This is a retrospective reproduction, not novelty.

**Leading candidates and useful comparative results from the second sweep:**

- **Kos, IG XII 4.3.2729 ([D02](cases/batch-dodecanese.md))**: a Roman family name is missing two letters before -ίου. Κos's independent family altar IG XII 4.3.1293 names Publius Seius Ptolemaios, a plausible father of the burial-boundary owner; [Ση]ΐου fits both missing letters. Maiuri's older reading υἱοῦ is an important alternative. The Academy’s printed apparatus explicitly attributes this exact conjecture to Segre. The squeeze was inspected during the fifth sweep and cannot distinguish the missing letters. This is a retrospective recovery, not novelty; family identity is unproved.
- **Delos, ID 1442 (DE04)**: the missing donor Κτησίππου is recorded in precisely the same sequence of votive offerings in ID 1443 and 1444. The 1935 editors already cross-referenced these inventory passages (p. 173); Bruneau (1970) and Van Straten (1981) connected the recurring votive eyes. The specific missing name, physical extent, full apparatus and photographic face identification remain unresolved; the registers may share antecedents.
- **Delos, ID 1450 (DE06)**: an earlier inventory with the same neighbouring donors suggests Simmias the Macedonian; the ethnic is partly restored and a patronymic remains an alternative.
- **Gortyna, IC IV 73**: independent contemporary Gortyn laws attest the legal predicate ἄπατον ἔμεν, strengthening one of two existing restorations of a water-regulation clause. The disputed letters are lost, so the choice is not established.
- **Tanagra, SEG 32.485B**: another Tanagra proxeny decree preserves the same month and sixth departing day, strengthening an existing tentative calendar restoration.
- **Sounion, IG I³ 8**: one independent maritime and sacred-finance inscription gives a rare proposed harbour-fee term, supporting comparison rather than establishing the damaged letters.

**Retrospective checks against printed commentary:** first-sweep Delphi D05 recovered Daux's existing tentative Ἀριστομάχου in his 1943 chronology (G7, Archiadas rather than Archias); D07 exactly rediscovered the missing councillor name in Daux's 1954 footnote, which also shows that the two reconstructed rosters were editorially linked. This is a successful retrospective test, not novelty. For IThesp 21 in the second sweep, the proposed standalone invocation ΘΕΟΣ was already considered by Roesch, who preferred an archon-name opening because no other local proxeny decree has such an invocation. These cases illustrate why older apparatus and commentary must be checked before claiming discoveries.

**Most promising candidates from the first sweep still requiring deeper checks:**

- **Eleutheroupolis, SEG 51.816 (N11)**: a Beroian inscription of approximately the same period independently attests the disputed name form Μαντοῦς; that favors, but cannot prove, the M alternative over D.
- **Thessalonike, IG X.2.1 602 (N02)**: two contemporary local formula parallels suggest a treasury as the recipient of a tomb penalty; the end of the clause is missing.
- **Attic funerary Polla, IG II² 11883a**: a distinct inscription in Metropolis has the corresponding daughter-of-Quintus form, lending support to one of the existing name interpretations.
- **Attic funerary IG II² 11134**: Δαμώ is a third four-letter candidate for a name ending -μώ, alongside the editors’ Δημώ and Τιμώ. A contemporary epitaph of a Herakleian woman confirms the name in Attica, but the published photograph cannot distinguish the proposed names; the onomasticon favors the more common editorial options. Lower-priority hypothesis, not a new reading.
- **Dodekais, F.Delphes III 2:61 (case 06)**: a man named Dionysodoros appears in a councillor list from the same archonship, with two members also present in the delegation. The patronymics and deme are insufficient for an identification; the damaged spaces need inspection.

The highest-value next work is checking the remaining shortlisted candidates against original editions, measurements, photos/squeezes, and specialist prosopographical work, particularly the Delos donor-name supplement, the Olbian magistrate, the Samos festival organizer and the Hypaipa foster child (the Olympia extrapolation is now lower priority and the Kos conjecture is already published); no new reading should be published without those checks.

The next useful question is whether retrieval across an inscription corpus, combined with independent visual and historical constraints, can reveal a connection not already identified in the literature. We will distinguish hypotheses, sources, negative results and independently checkable evidence.

</details>

## Method

1. Pin the edition, date, exact locus and reason for uncertainty.
2. Separate visible letters, uncertain traces and editorial conjecture.
3. Record exact AI inputs, settings, output rankings and retrieved records.
4. Compare against a known-answer control and relevant published parallels.
5. Check predictions against photographs or squeezes (impressions of the carved text), layout and historical context.
6. Call a reading new only after checking earlier scholarship. Invite specialist review when there is a concrete, reproducible finding.

See [research protocol](PROTOCOL.md) and [reproducible corpus search](scripts/README.md). This is a research notebook, not a validated edition of any inscription.

## Sources and credit

- Assael et al., [Restoring and attributing ancient texts using deep neural networks](https://www.nature.com/articles/s41586-022-04448-z), *Nature* (2022).
- [Ithaca interactive interface](https://predictingthepast.com/ithaca) and [Predicting the Past repository](https://github.com/google-deepmind/predictingthepast).
- [I.PHI processed corpus project](https://github.com/sommerschield/iphi).
- [Packard Humanities Institute Greek Inscriptions](https://epigraphy.packhum.org/).
- [Attic Inscriptions Online](https://www.atticinscriptions.com/).
- [Oxford Lexicon of Greek Personal Names, LGPN-Ling](https://www.lgpn.ox.ac.uk/lgpn-ling) (name-form taxonomy; not a person-level identification source).
- [Krateros at the Institute for Advanced Study](https://albert.ias.edu/communities/d0bded61-66b7-4f14-aa5d-ba45d9dcf31a).

Individual editions and figures are credited on the case pages. This repository contains original exploratory notes and search scripts, limited cited excerpts and query strings, and links to source editions; it does not redistribute the I.PHI, Onomasticon or LGPN-Ling datasets, Ithaca model weights, or source photographs and scans. The I.PHI processing code is Apache-2.0 licensed; that does not automatically grant rights over underlying third-party editions or images. Consult each source’s usage terms before redistributing those materials. AI assisted the search, experiment design and documentation. This is independent work, not an official project of the source institutions. The findings remain subject to checking by specialists.
