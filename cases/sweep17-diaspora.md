# Sweep 17: Greek diaspora, 100 damaged records

## Scope and method

100 distinct PHI targets, not 100 discoveries: Egypt/Nubia 30, Cyrenaica 7, Syria/Phoenicia/Palaestina 25, Cyprus 21, Sicily/Italy 17. Excluded every numeric ID in baseline 8ba2817cc65805fa656d03bfd3778c56d4e9ec59 cases/scripts, including comparanda; screened plausible textual duplicates against normalized text and removed obvious alternate editions within candidates. Some same-object editions may remain among comparanda; those are NOT independent observations. The Italy group follows the wider PHI region including non-Magna-Graecia locations. Cyrenaica had only seven qualifying targets under this screening, rather than forcing twenty. No new photograph readings are asserted.

Each test masks an existing bracketed reconstruction and retains adjacent intact word and visible letters. Query width is the existing editorial length ±1, not measured spacing. Regional pattern permits alternatives; global exact compares the published supplement only. Bracketed/parenthesized matter excluded from comparator matches; normalization may lose uncertainty dots, accents, linebreaks, numerals and punctuation. Counts are corpus records, not unique objects or probabilities. Individual judgments below state whether the comparison helps or remains inconclusive. These are checks of existing supplements, not blind recovery of previously undeciphered letters.

Run: `python3 scripts/sweep17_diaspora.py /tmp/greek-epigraphy-corpus/iphi.json`. 200 searches executed on the local normalized corpus; exact links below allow checking edition apparatus. Comparator excerpts are minimal normalized key phrases, not full diplomatic transcripts.

## Strongest checks and source audit

- **Palaipaphos, 341074:** [SEG 56:1833](https://epigraphy.packhum.org/text/341074) identifies pink marble statue base; [ABSA 42 (1947) 225,10a](https://epigraphy.packhum.org/text/310882) / [SEG 56:1832](https://epigraphy.packhum.org/text/341073) is a distinct white marble base, with the same married pair Crispus and Licinnia Modesta intact. The two comparator identifiers refer to one object, not two witnesses. Existing prosopographical reading verified, no novelty.
- **Palmyra 304792:** the damaged Airanos patronymic is corroborated by the Aramaic version on the same monument, PAT 1397 (Inv. X.81), translated and discussed in John F. Healey, *Aramaic Inscriptions and Documents of the Roman Period* (2009), pp. 150–151, [accessible text](https://dokumen.pub/aramaic-inscriptions-and-documents-of-the-roman-period-9780191554841-9780199252565.html). The Aramaic explicitly names Ḥayran Abgar. This is bilingual confirmation, not independent new reading. [304828](https://epigraphy.packhum.org/text/304828) is a distinct 157 CE honor erected by merchants from Scythia; other caravan honors in [Fox and Lieu, Palmyra inscriptions, p.34](https://warwick.ac.uk/fac/arts/classics/intranets/students/modules/ancientglobalhistory/seminars/palmyra_inscriptions.pdf#page=34) independently corroborate Iaraios / Airanos / Abgar genealogy. Do not infer identity of every Airanos.
- **Northern Syria 321477:** [SEG 20:336](https://epigraphy.packhum.org/text/321477) has village Kaproliabon and 297 date. A different village threshold in corpus 305970 repeats Julius Sabinus and the censitor title. Cosentino, *Boundary Marks and Space Organization in Early Byzantine Epigraphy* (2016), p.97, cited by [2022 article, note 66](https://www.tandfonline.com/doi/full/10.1080/09503110.2022.2097993), confirms established interpretation. No inference that he is the similarly named Egyptian censitor. Primary edition [305972](https://epigraphy.packhum.org/text/305972) from Borj Abdalu confirms boundary wording with separate village.
- **Cyrene 324124:** comparator [SEG 9:274](https://epigraphy.packhum.org/text/324123) reads priest Ioulios and first year of Diocletian conjecturally. This makes the reading plausible within same sanctuary dossier, but target direct web edition did not open; no verified separate-object identification.
- **Kamarina 331918:** [SEG 39:999](https://epigraphy.packhum.org/text/331918) gives Θεότ[ι]μος Λαμίσκου, guarantor; [SEG 39:996](https://epigraphy.packhum.org/text/331915) gives fully intact same name and father among different guarantors. [I.Sicily ISic030051](https://kingsdigitallab.github.io/corpus-building/inscription/ISic030051) corroborates the latter inventory 8013, lead sheet, distinct contract. Dates in PHI broad ranges differ, so same individual not established. Caution: I.Sicily ISic030055 search cross-reference lists PHI 331918 but describes different Manganaro number (Kam. V instead of IV) and other names; do not treat this as an independent witness or rely on the identifier link without resolving discrepancy.
- **Kafizin 208755:** exact name + occupation confirmed as known dossier in [Cahiers du Centre d’Études Chypriotes 51 (2021), p.111](https://journals.openedition.org/cchyp/pdf/733#page=14), and [Cahiers du Centre Gustave Glotz (2025), p.351](https://edizionicafoscari.unive.it/media/pdf/article/cahiers-du-centre-gustave-glotz/2025/1/art-10.30687-CG-9999-8882-2025-01-014.pdf#page=7). Many vases repeat wording, and orthographic variance remains.

Several original edition web pages could not be retrieved; for those, only the normalized PHI reading and the linked source identifier are cited. No claim of independent autopsy. No verified novel decipherment in this sweep.

## Egypt (30)

### [223202](https://epigraphy.packhum.org/text/223202) — 210/9 BC

- Damaged locus: `[τ]ου δημητριου`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,2}ου\ δημητριου(?![α-ω])`; 2 record(s): [223627](https://epigraphy.packhum.org/text/223627) `υιου δημητριου` (5th/6th c. AD); [221918](https://epigraphy.packhum.org/text/221918) `του δημητριου` (undated).
- Global exact restored phrase: 140 record(s), not deduplicated.
- **Assessment (existing restoration check):** Genitive article fits Nikostratos son of Demetrios; another transcription in same record repeats intact wording, so internal evidence only. Late comparator υιου is no proof of original spelling.

### [221924](https://epigraphy.packhum.org/text/221924) — 200 AD

- Damaged locus: `εγενετο στολιστη[ς]`.
- Regional completion query: `(?<![α-ω])εγενετο\ στολιστη[α-ω]{1,2}(?![α-ω])`; 3 record(s): [223157](https://epigraphy.packhum.org/text/223157) `εγενετο στολιστης` (200 AD); [221925](https://epigraphy.packhum.org/text/221925) `εγενετο στολιστην` (200 AD); [223158](https://epigraphy.packhum.org/text/223158) `εγενετο στολιστης` (198-211 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Stolistes title is independently attested with same verb, but accusative comparator cautions against inferring syntax from spellings. Subject favors nominative.

### [226941](https://epigraphy.packhum.org/text/226941) — 286 AD

- Damaged locus: `θρ[ησκ]ευοντος προσεδρευοντος`.
- Regional completion query: `(?<![α-ω])θρ[α-ω]{2,4}ευοντος\ προσεδρευοντος(?![α-ω])`; 1 record(s): [226950](https://epigraphy.packhum.org/text/226950) `θρησκευοντος προσεδρευοντος` (305 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** 286 and 305 Nile-flood festival records share gods, rite and priestly formula; unusually strong parallel across different rulers/dates. Existing supplement.

### [219722](https://epigraphy.packhum.org/text/219722) — 6th c. AD?

- Damaged locus: `καθοσιωμενου α[π]ο`.
- Regional completion query: `(?<![α-ω])καθοσιωμενου\ α[α-ω]{1,2}ο(?![α-ω])`; 1 record(s): [226806](https://epigraphy.packhum.org/text/226806) `καθοσιωμενου απο` (6th c. AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Official titulature permits απο followed by rank; independent phrase alone cannot identify damaged office.

### [227298](https://epigraphy.packhum.org/text/227298) — 84/5 AD

- Damaged locus: `δομιτιανου σεβαστ[ο]υ`.
- Regional completion query: `(?<![α-ω])δομιτιανου\ σεβαστ[α-ω]{1,2}υ(?![α-ω])`; 1 record(s): [222811](https://epigraphy.packhum.org/text/222811) `δομιτιανου σεβαστου` (89 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Domitian's name after emperor nomen requires genitive Sebastou; comparison with 222811 supports standard title, not the damaged personal names.

### [220765](https://epigraphy.packhum.org/text/220765) — Ptolemaic period

- Damaged locus: `πτολεμαιος ασκλ[ηπιαδου]`.
- Regional completion query: `(?<![α-ω])πτολεμαιος\ ασκλ[α-ω]{6,8}(?![α-ω])`; 1 record(s): [222159](https://epigraphy.packhum.org/text/222159) `πτολεμαιος ασκληπιαδου` (138/7 BC).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Ptolemaios son of Asklepiades attested separately; list membership and broad Ptolemaic date not enough for same person.

### [219900](https://epigraphy.packhum.org/text/219900) — 210 AD

- Damaged locus: `σαραπιωνος ουετραν[ου]`.
- Regional completion query: `(?<![α-ω])σαραπιωνος\ ουετραν[α-ω]{1,3}(?![α-ω])`; 1 record(s): [228156](https://epigraphy.packhum.org/text/228156) `σαραπιωνος ουετρανου` (222? 226? AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Sarapion as veteran fits nominative context elsewhere but here genitive required; confirm only common personal-name/title pair, not identity.

### [227488](https://epigraphy.packhum.org/text/227488) — 2nd/3rd c. AD

- Damaged locus: `[αυ]ρηλιος διοσκορος`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,3}ρηλιος\ διοσκορος(?![α-ω])`; 1 record(s): [222676](https://epigraphy.packhum.org/text/222676) `αυρηλιος διοσκορος` (Rom. Imp. period).
- Global exact restored phrase: 5 record(s), not deduplicated.
- **Assessment (existing restoration check):** Aurelius Dioscoros comparator supports nomen; target's additional Helladios/Akoreites and sister require their own evidence. Similar editions not counted as targets.

### [219252](https://epigraphy.packhum.org/text/219252) — after 116 AD

- Damaged locus: `[ε]υκαρποις τερπομενη`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,2}υκαρποις\ τερπομενη(?![α-ω])`; 1 record(s): [217006](https://epigraphy.packhum.org/text/217006) `ευκαρποις τερπομενη` (after 116 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Fertility wording fits Isis poetic praise; similar poetic collocation does not give following lines.

### [218703](https://epigraphy.packhum.org/text/218703) — 2nd c. AD?

- Damaged locus: `κυρ[ι]ου σεραπιδος`.
- Regional completion query: `(?<![α-ω])κυρ[α-ω]{1,2}ου\ σεραπιδος(?![α-ω])`; 1 record(s): [221935](https://epigraphy.packhum.org/text/221935) `κυριου σεραπιδος` (undated).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Lord Sarapis title in dedications supports genitive adjective after παρὰ; no identification of petitioner.

### [218287](https://epigraphy.packhum.org/text/218287) — 144 AD

- Damaged locus: `ειτυραιων ιππ[ικης]`.
- Regional completion query: `(?<![α-ω])ειτυραιων\ ιππ[α-ω]{3,5}(?![α-ω])`; 1 record(s): [218289](https://epigraphy.packhum.org/text/218289) `ειτυραιων ιππικης` (144 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** The Ituraean mounted unit is independently attested in nearby 218289, same unit epithet rather than individual soldier.

### [343607](https://epigraphy.packhum.org/text/343607) — 176-179 AD

- Damaged locus: `καισαρων [μαρ]κου`.
- Regional completion query: `(?<![α-ω])καισαρων\ [α-ω]{2,4}κου(?![α-ω])`; 1 record(s): [220737](https://epigraphy.packhum.org/text/220737) `καισαρων μαρκου` (161-169 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Co-imperial titulature Marcus Aurelius and Commodus fixes Μάρκου grammatically; do not undo intentional erasure of Commodus.

### [227135](https://epigraphy.packhum.org/text/227135) — 20/21 AD

- Damaged locus: `[δι]ονυσιος δωριωνος`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,3}ονυσιος\ δωριωνος(?![α-ω])`; 1 record(s): [224121](https://epigraphy.packhum.org/text/224121) `διονυσιος δωριωνος` (undated).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Dionysios Dorianos exact name/patronymic in 224121, but bare name and undated comparator cannot establish same donor.

### [219466](https://epigraphy.packhum.org/text/219466) — 180-193 AD

- Damaged locus: `κομμοδου καισα[ρος]`.
- Regional completion query: `(?<![α-ω])κομμοδου\ καισα[α-ω]{2,4}(?![α-ω])`; 1 record(s): [215930](https://epigraphy.packhum.org/text/215930) `κομμοδου καισαρος` (180 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Commodus Caesar genitive independently attested; dream-banquet narrative and dedicator remain separate.

### [227111](https://epigraphy.packhum.org/text/227111) — 120 AD

- Damaged locus: `υπομνηματισ[μ]ων μαρκιου`.
- Regional completion query: `(?<![α-ω])υπομνηματισ[α-ω]{1,2}ων\ μαρκιου(?![α-ω])`; 1 record(s): [220002](https://epigraphy.packhum.org/text/220002) `υπομνηματισμων μαρκιου` (120 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Official memorandum plural genitive preceding Marcius Moesiacus; compare institutional form, not personal identity.

### [223279](https://epigraphy.packhum.org/text/223279) — 1st c. BC

- Damaged locus: `βακχιος βακ[χ]ιου`.
- Regional completion query: `(?<![α-ω])βακχιος\ βακ[α-ω]{1,2}ιου(?![α-ω])`; 1 record(s): [343603](https://epigraphy.packhum.org/text/343603) `βακχιος βακχιου` (1st c. BC).
- Global exact restored phrase: 9 record(s), not deduplicated.
- **Assessment (existing restoration check):** Bakchios son of Bakchios already written intact immediately before damaged occurrence; could denote another man or repeated list entry, not novelty.

### [217929](https://epigraphy.packhum.org/text/217929) — 199/200 AD

- Damaged locus: `ιουλιας δομν[η]ς`.
- Regional completion query: `(?<![α-ω])ιουλιας\ δομν[α-ω]{1,2}ς(?![α-ω])`; 4 record(s): [226761](https://epigraphy.packhum.org/text/226761) `ιουλιας δομνης` (193-214 AD); [218077](https://epigraphy.packhum.org/text/218077) `ιουλιας δομνης` (193-214 AD); [219900](https://epigraphy.packhum.org/text/219900) `ιουλιας δομνας` (210 AD); [217986](https://epigraphy.packhum.org/text/217986) `ιουλιας δομνας` (210 AD).
- Global exact restored phrase: 8 record(s), not deduplicated.
- **Assessment (existing restoration check):** Julia Domna genitive written in both α and η spellings regionally; retain edition rather than imposing uniform orthography.

### [229368](https://epigraphy.packhum.org/text/229368) — 765 AD

- Damaged locus: `απεδρα [ο]δηνη`.
- Regional completion query: `(?<![α-ω])απεδρα\ [α-ω]{1,2}δηνη(?![α-ω])`; 1 record(s): [222735](https://epigraphy.packhum.org/text/222735) `απεδρα οδηνη` (1157 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Prayer formula where sorrow and grief flee (Isaiah 35:10/51:11, liturgical adaptation) makes initial omicron secure; not a new Christian text.

### [227277](https://epigraphy.packhum.org/text/227277) — 163 AD

- Damaged locus: `κα[ι] ευμενη`.
- Regional completion query: `(?<![α-ω])κα[α-ω]{1,2}\ ευμενη(?![α-ω])`; 1 record(s): [225133](https://epigraphy.packhum.org/text/225133) `και ευμενη` (163 AD).
- Global exact restored phrase: 4 record(s), not deduplicated.
- **Assessment (existing restoration check):** και ευμενη describes favorable deity in prayer; same-word witnesses may be related, context supports conjunction only.

### [226730](https://epigraphy.packhum.org/text/226730) — 113-117 AD

- Damaged locus: `[ε]πι μαρκωι`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,2}πι\ μαρκωι(?![α-ω])`; 1 record(s): [222661](https://epigraphy.packhum.org/text/222661) `επι μαρκωι` (187/8 AD).
- Global exact restored phrase: 3 record(s), not deduplicated.
- **Assessment (existing restoration check):** Epi Markoi with dative prefect name is conventional; named Rutilius Lupus extension requires chronology.

### [225167](https://epigraphy.packhum.org/text/225167) — undated

- Damaged locus: `πατρι[κι]ος μεγαρα`.
- Regional completion query: `(?<![α-ω])πατρι[α-ω]{1,3}ος\ μεγαρα(?![α-ω])`; 1 record(s): [225745](https://epigraphy.packhum.org/text/225745) `πατρικιος μεγαρα` (undated).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Patrikios spelling comparator is a signature with Megaraios; damaged poem says Megara and exact relationship uncertain.

### [227444](https://epigraphy.packhum.org/text/227444) — 116-108 BC

- Damaged locus: `ερμηι ηρα[κλει]`.
- Regional completion query: `(?<![α-ω])ερμηι\ ηρα[α-ω]{3,5}(?![α-ω])`; 1 record(s): [215862](https://epigraphy.packhum.org/text/215862) `ερμηι ηρακλει` (2nd/1st c. BC).
- Global exact restored phrase: 6 record(s), not deduplicated.
- **Assessment (existing restoration check):** Hermes and Herakles appear together in dedications; joint invocation plausible, not identification of the Ptolemaic dedicators.

### [223999](https://epigraphy.packhum.org/text/223999) — 4th c. AD

- Damaged locus: `ατρης ω[ρ]ιονος`.
- Regional completion query: `(?<![α-ω])ατρης\ ω[α-ω]{1,2}ιονος(?![α-ω])`; 1 record(s): [223996](https://epigraphy.packhum.org/text/223996) `ατρης ωριονος` (324 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Atris Orionos occurs in same guild list tradition (324 comparator); verify whether repeated visit/list, not infer unique person from fragment alone.

### [223923](https://epigraphy.packhum.org/text/223923) — 117-138 AD

- Damaged locus: `παντα κοσ[μον]`.
- Regional completion query: `(?<![α-ω])παντα\ κοσ[α-ω]{2,4}(?![α-ω])`; 1 record(s): [222489](https://epigraphy.packhum.org/text/222489) `παντα κοσμον` (undated).
- Global exact restored phrase: 4 record(s), not deduplicated.
- **Assessment (existing restoration check):** Panta kosmon has many meanings; Zeus Kasios context constrains phrase but not adjacent text.

### [227495](https://epigraphy.packhum.org/text/227495) — 2nd c. BC

- Damaged locus: `εχων διατ[ελει]`.
- Regional completion query: `(?<![α-ω])εχων\ διατ[α-ω]{3,5}(?![α-ω])`; 1 record(s): [219511](https://epigraphy.packhum.org/text/219511) `εχων διατελει` (ca. 145 or ca. 143? BC).
- Global exact restored phrase: 218 record(s), not deduplicated.
- **Assessment (existing restoration check):** Honorary formula ἣν/ἧς ἔχων διατελεῖ supported by comparator; recipient remains unidentified.

### [224369](https://epigraphy.packhum.org/text/224369) — undated

- Damaged locus: `δη[μ]ητριος ειπα`.
- Regional completion query: `(?<![α-ω])δη[α-ω]{1,2}ητριος\ ειπα(?![α-ω])`; 1 record(s): [217026](https://epigraphy.packhum.org/text/217026) `δημητριος ειπα` (Rom. Imp. period?).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Formula Δημήτριος εἶπα in verse is awkward but attested; normalize cautiously; no proof of poet's identity.

### [227101](https://epigraphy.packhum.org/text/227101) — 216 AD

- Damaged locus: `αη[ττητων] στρατοπεδων`.
- Regional completion query: `(?<![α-ω])αη[α-ω]{5,7}\ στρατοπεδων(?![α-ω])`; 2 record(s): [219834](https://epigraphy.packhum.org/text/219834) `αηττητων στρατοπεδων` (232 AD); [217951](https://epigraphy.packhum.org/text/217951) `αηττητων στρατοπεδων` (232 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Invincible camps title of Julia Domna has independent titulature parallels; restoration local, no support for erased imperial names.

### [219513](https://epigraphy.packhum.org/text/219513) — ca. 135? BC

- Damaged locus: `φρουραρχος φιλ[ων]`.
- Regional completion query: `(?<![α-ω])φρουραρχος\ φιλ[α-ω]{1,3}(?![α-ω])`; 2 record(s): [226881](https://epigraphy.packhum.org/text/226881) `φρουραρχος φιλων` (205-180 BC); [219511](https://epigraphy.packhum.org/text/219511) `φρουραρχος φιλων` (ca. 145 or ca. 143? BC).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Two other garrison records attest φρούραρχος Φίλων; 219511 has different named cavalry officer and date, check whether same Philon before connecting.

### [218543](https://epigraphy.packhum.org/text/218543) — 105 BC

- Damaged locus: `ηρακλειδου απ[ολλω]νιος`.
- Regional completion query: `(?<![α-ω])ηρακλειδου\ απ[α-ω]{3,5}νιος(?![α-ω])`; 2 record(s): [218667](https://epigraphy.packhum.org/text/218667) `ηρακλειδου απολλωνιος` (80-69 BC); [343600](https://epigraphy.packhum.org/text/343600) `ηρακλειδου απολλωνιος` (80/79 BC).
- Global exact restored phrase: 4 record(s), not deduplicated.
- **Assessment (existing restoration check):** Paired names Herakleides and Apollonios match other lists; adjacent list order is not a shared patronymic without punctuation.

### [227964](https://epigraphy.packhum.org/text/227964) — 134 AD

- Damaged locus: `στρατηγος ερ[μωνθειτου]`.
- Regional completion query: `(?<![α-ω])στρατηγος\ ερ[α-ω]{8,10}(?![α-ω])`; 2 record(s): [227939](https://epigraphy.packhum.org/text/227939) `στρατηγος ερμωνθειτου` (122 AD); [219096](https://epigraphy.packhum.org/text/219096) `στρατηγος ερμωνθειτου` (122 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Strategos of Hermonthite and Latopolite district is compatible with other Memnon visits; separate date/name needed for identity.

## Cyrenaica (7)

### [324487](https://epigraphy.packhum.org/text/324487) — 185-192 AD

- Damaged locus: `αυτοκρατορα κα[ισα]ρα`.
- Regional completion query: `(?<![α-ω])αυτοκρατορα\ κα[α-ω]{2,4}ρα(?![α-ω])`; 1 record(s): [324488](https://epigraphy.packhum.org/text/324488) `αυτοκρατορα καισαρα` (195-199 AD).
- Global exact restored phrase: 349 record(s), not deduplicated.
- **Assessment (existing restoration check):** Accusative opening title of Commodus is replicated in nearby dedication 324488; no need to conjecture missing royal title from scratch.

### [324711](https://epigraphy.packhum.org/text/324711) — 54-55 AD

- Damaged locus: `τιβεριου [και]σαρος`.
- Regional completion query: `(?<![α-ω])τιβεριου\ [α-ω]{2,4}σαρος(?![α-ω])`; 1 record(s): [324201](https://epigraphy.packhum.org/text/324201) `τιβεριου καισαρος` (56 AD).
- Global exact restored phrase: 81 record(s), not deduplicated.
- **Assessment (existing restoration check):** Tiberius Caesar appears in dynastic formula for Nero; comparator supports genitive rather than synchronism of governors.

### [324034](https://epigraphy.packhum.org/text/324034) — 1st c. AD

- Damaged locus: `τιβεριου κλαυδι[ου]`.
- Regional completion query: `(?<![α-ω])τιβεριου\ κλαυδι[α-ω]{1,3}(?![α-ω])`; 1 record(s): [324027](https://epigraphy.packhum.org/text/324027) `τιβεριου κλαυδιου` (180 AD).
- Global exact restored phrase: 366 record(s), not deduplicated.
- **Assessment (existing restoration check):** Tiberius Claudius common in citizenship family names; local list comparator 324027 later, not same generation.

### [324731](https://epigraphy.packhum.org/text/324731) — 1st half of 74 AD

- Damaged locus: `πατρι[δο]ς υπατος`.
- Regional completion query: `(?<![α-ω])πατρι[α-ω]{1,3}ς\ υπατος(?![α-ω])`; 1 record(s): [324017](https://epigraphy.packhum.org/text/324017) `πατριδος υπατος` (71 AD).
- Global exact restored phrase: 7 record(s), not deduplicated.
- **Assessment (existing restoration check):** Pater patriae followed by consul is attested title; emperor's identity depends on date and legate Agrippinus, not generic rank.

### [324482](https://epigraphy.packhum.org/text/324482) — 2nd c. BC (a) and 1st/2nd c. AD (b)

- Damaged locus: `α[γαθ]ος δαιμων`.
- Regional completion query: `(?<![α-ω])α[α-ω]{2,4}ος\ δαιμων(?![α-ω])`; 1 record(s): [324042](https://epigraphy.packhum.org/text/324042) `αγαθος δαιμων` (103 AD).
- Global exact restored phrase: 16 record(s), not deduplicated.
- **Assessment (existing restoration check):** Agathos Daimon invocation fits ritual rule and Isis dedication; comparator validates formula but target has two chronological layers.

### [324124](https://epigraphy.packhum.org/text/324124) — 284 AD?

- Damaged locus: `ιερευς [ιου]λιος`.
- Regional completion query: `(?<![α-ω])ιερευς\ [α-ω]{2,4}λιος(?![α-ω])`; 1 record(s): [324123](https://epigraphy.packhum.org/text/324123) `ιερευς ιουλιος` (284 AD?).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** SEG 9:274 (324123) also records priest Ioulios entering in first year of Diocletian; strong potential shared priest, separate entry; already proposed.

### [324041](https://epigraphy.packhum.org/text/324041) — 2nd c. AD

- Damaged locus: `αυτους [κ]αι`.
- Regional completion query: `(?<![α-ω])αυτους\ [α-ω]{1,2}αι(?![α-ω])`; 1 record(s): [324205](https://epigraphy.packhum.org/text/324205) `αυτους και` (501 AD).
- Global exact restored phrase: 237 record(s), not deduplicated.
- **Assessment (existing restoration check):** Pronoun αυτους in poetic context supported elsewhere, but no meaningful new restoration beyond conjunction.

## Syria (25)

### [321481](https://epigraphy.packhum.org/text/321481) — 297 AD

- Damaged locus: `μαξιμιαν[ου] σεββ`.
- Regional completion query: `(?<![α-ω])μαξιμιαν[α-ω]{1,3}\ σεββ(?![α-ω])`; 3 record(s): [319595](https://epigraphy.packhum.org/text/319595) `μαξιμιανος σεββ` (3rd/4th c. AD); [321482](https://epigraphy.packhum.org/text/321482) `μαξιμιανου σεββ` (297 AD); [321480](https://epigraphy.packhum.org/text/321480) `μαξιμιανου σεββ` (297 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Genitive Maximianou agrees with plural Augusti; alternative nominative record has different syntax.

### [304792](https://epigraphy.packhum.org/text/304792) — 135 AD

- Damaged locus: `[αιρ]ανου υιος`.
- Regional completion query: `(?<![α-ω])[α-ω]{2,4}ανου\ υιος(?![α-ω])`; 3 record(s): [319534](https://epigraphy.packhum.org/text/319534) `φεσανου υιος` (564/5 AD); [304786](https://epigraphy.packhum.org/text/304786) `αιρανου υιος` (150-160 AD); [314608](https://epigraphy.packhum.org/text/314608) `αιρανου υιος` (135 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Airanos patronymic in another Palmyra military honor 304786; Fesanou alternative from a different text is also matched, so retain prosopographic distinction.

### [244822](https://epigraphy.packhum.org/text/244822) — undated

- Damaged locus: `ισχυ[ρος] αγιος`.
- Regional completion query: `(?<![α-ω])ισχυ[α-ω]{2,4}\ αγιος(?![α-ω])`; 4 record(s): [242391](https://epigraphy.packhum.org/text/242391) `ισχυρως αγιος` (563/4 AD); [243979](https://epigraphy.packhum.org/text/243979) `ισχυρος αγιος` (562/3 AD); [244808](https://epigraphy.packhum.org/text/244808) `ισχυρος αγιος` (undated); [242827](https://epigraphy.packhum.org/text/242827) `ισχυρος αγιος` (undated).
- Global exact restored phrase: 7 record(s), not deduplicated.
- **Assessment (existing restoration check):** Trisagion formula requires ἅγιος ἰσχυρός parallel to ἅγιος ἀθάνατος; variant adverb not plausible here.

### [321771](https://epigraphy.packhum.org/text/321771) — 455 or 470 AD

- Damaged locus: `[αρχιε]πισκοπου ημων`.
- Regional completion query: `(?<![α-ω])[α-ω]{4,6}πισκοπου\ ημων(?![α-ω])`; 3 record(s): [322160](https://epigraphy.packhum.org/text/322160) `αρχιεπισκοπου ημων` (483 AD); [242695](https://epigraphy.packhum.org/text/242695) `αρχιεπισκοπου ημων` (544 AD); [321798](https://epigraphy.packhum.org/text/321798) `χωροεπισκοπου ημων` (557/8 AD).
- Global exact restored phrase: 6 record(s), not deduplicated.
- **Assessment (existing restoration check):** Archbishop vs chorepiskopos both attested in ecclesiastical mosaic dedications, both match suffix. No unambiguous title without letter spacing.

### [321477](https://epigraphy.packhum.org/text/321477) — 297 AD

- Damaged locus: `λαμπροτα[τ]ου κηνσειτορος`.
- Regional completion query: `(?<![α-ω])λαμπροτα[α-ω]{1,2}ου\ κηνσειτορος(?![α-ω])`; 1 record(s): [305970](https://epigraphy.packhum.org/text/305970) `λαμπροτατου κηνσειτορος` (296/7 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Kafr Lab boundary dated 297, Kaprokenon comparator 305970 dates 296/7 with same official Julius Sabinus; distinct villages make meaningful independent title confirmation.

### [322117](https://epigraphy.packhum.org/text/322117) — 189/190 AD

- Damaged locus: `[τ]ον ανδριαντα`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,2}ον\ ανδριαντα(?![α-ω])`; 1 record(s): [245328](https://epigraphy.packhum.org/text/245328) `τον ανδριαντα` (undated).
- Global exact restored phrase: 133 record(s), not deduplicated.
- **Assessment (existing restoration check):** Accusative article with statue matches donor-dedication syntax but no donor identification.

### [319714](https://epigraphy.packhum.org/text/319714) — 217 BC

- Damaged locus: `θ[ε]ων ευεργετων`.
- Regional completion query: `(?<![α-ω])θ[α-ω]{1,2}ων\ ευεργετων(?![α-ω])`; 1 record(s): [322293](https://epigraphy.packhum.org/text/322293) `θεων ευεργετων` (217-204 BC).
- Global exact restored phrase: 57 record(s), not deduplicated.
- **Assessment (existing restoration check):** Dynastic genitive gods Euergetai fits Philopator genealogy and Berenike; corroboration of standard title only.

### [304805](https://epigraphy.packhum.org/text/304805) — 198-211 AD

- Damaged locus: `λουκ[ι]ον σεπτιμιον`.
- Regional completion query: `(?<![α-ω])λουκ[α-ω]{1,2}ον\ σεπτιμιον(?![α-ω])`; 1 record(s): [306681](https://epigraphy.packhum.org/text/306681) `λουκιον σεπτιμιον` (undated).
- Global exact restored phrase: 42 record(s), not deduplicated.
- **Assessment (existing restoration check):** Imperial nomen Lucius Septimius in Palmyrene honor is secure; comparison to other honor does not identify co-dedicators.

### [242575](https://epigraphy.packhum.org/text/242575) — 285-305 AD

- Damaged locus: `σεββαστων [κ]αι`.
- Regional completion query: `(?<![α-ω])σεββαστων\ [α-ω]{1,2}αι(?![α-ω])`; 1 record(s): [305972](https://epigraphy.packhum.org/text/305972) `σεββαστων και` (undated).
- Global exact restored phrase: 4 record(s), not deduplicated.
- **Assessment (existing restoration check):** Plural Augusti and following Caesars corresponds to tetrarchic titulature; orthography σεββαστων stays as edited.

### [319651](https://epigraphy.packhum.org/text/319651) — 130/29 BC

- Damaged locus: `[δημητρ]ιου σωτηρος`.
- Regional completion query: `(?<![α-ω])[α-ω]{5,7}ιου\ σωτηρος(?![α-ω])`; 1 record(s): [243228](https://epigraphy.packhum.org/text/243228) `δημητριου σωτηρος` (162-150 BC).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Demetrius Soter in Seleucid genealogy matches standard title; identify father by dynastic context not same-word comparison alone.

### [304922](https://epigraphy.packhum.org/text/304922) — undated

- Damaged locus: `υιωνοις α[ρσε]σι`.
- Regional completion query: `(?<![α-ω])υιωνοις\ α[α-ω]{2,4}σι(?![α-ω])`; 1 record(s): [304920](https://epigraphy.packhum.org/text/304920) `υιωνοις αρσεσι` (undated).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Arsesi restricts tomb beneficiaries to male grandsons; 304920 parallel legal language supports this existing restriction.

### [245322](https://epigraphy.packhum.org/text/245322) — 70-80 AD

- Damaged locus: `[επαρ]χον σπειρης`.
- Regional completion query: `(?<![α-ω])[α-ω]{3,5}χον\ σπειρης(?![α-ω])`; 1 record(s): [304786](https://epigraphy.packhum.org/text/304786) `επαρχον σπειρης` (150-160 AD).
- Global exact restored phrase: 21 record(s), not deduplicated.
- **Assessment (existing restoration check):** Cohort prefect title is corroborated by another military career inscription; identity of fragmentary officer not determined.

### [243834](https://epigraphy.packhum.org/text/243834) — undated

- Damaged locus: `[ιωανν]ης δομνου`.
- Regional completion query: `(?<![α-ω])[α-ω]{4,6}ης\ δομνου(?![α-ω])`; 1 record(s): [243829](https://epigraphy.packhum.org/text/243829) `ιωαννης δομνου` (w/ Add. p. 358).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Ioannes son of Domnos occurs in neighboring dedication; exact pair useful but date and findspot need check.

### [319813](https://epigraphy.packhum.org/text/319813) — late Roman period

- Damaged locus: `οβοδα [μνησ]θη`.
- Regional completion query: `(?<![α-ω])οβοδα\ [α-ω]{3,5}θη(?![α-ω])`; 1 record(s): [319812](https://epigraphy.packhum.org/text/319812) `οβοδα μνησθη` (late Roman period).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Invocation Zeus Obodas plus imperative μνήσθη matches local pilgrims' language; comparator does not identify pilgrim.

### [304873](https://epigraphy.packhum.org/text/304873) — 19, 17 AD

- Damaged locus: `ν[αο]υ βηλου`.
- Regional completion query: `(?<![α-ω])ν[α-ω]{1,3}υ\ βηλου(?![α-ω])`; 1 record(s): [314526](https://epigraphy.packhum.org/text/314526) `ναου βηλου` (19 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Temple of Bel at Palmyra explicitly attested; confirm cult building reference, not assume same construction date or donor.

### [242888](https://epigraphy.packhum.org/text/242888) — 1st half 2nd c. AD

- Damaged locus: `τροπη εαρ[ινη]`.
- Regional completion query: `(?<![α-ω])τροπη\ εαρ[α-ω]{2,4}(?![α-ω])`; 1 record(s): [243095](https://epigraphy.packhum.org/text/243095) `τροπη εαρινη` (5th-6th c. AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Earini spring turning-point matched in another calendrical text; paired winter solstice strengthens reading.

### [321449](https://epigraphy.packhum.org/text/321449) — 360 AD

- Damaged locus: `θεας λευκοθεα[ς]`.
- Regional completion query: `(?<![α-ω])θεας\ λευκοθεα[α-ω]{1,2}(?![α-ω])`; 1 record(s): [306681](https://epigraphy.packhum.org/text/306681) `θεας λευκοθεας` (undated).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Leucothea genitive local cult attestation supports restoration; date differs from imperial honor comparator.

### [305972](https://epigraphy.packhum.org/text/305972) — undated

- Damaged locus: `ανεσταθ[ησαν] οροι`.
- Regional completion query: `(?<![α-ω])ανεσταθ[α-ω]{3,5}\ οροι(?![α-ω])`; 2 record(s): [305973](https://epigraphy.packhum.org/text/305973) `ανεσταθησαν οροι` (undated); [321480](https://epigraphy.packhum.org/text/321480) `ανεσταθησαν οροι` (297 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Boundary establishment expression attested in other tetrarchic territorial stones; village different, no duplicate.

### [320063](https://epigraphy.packhum.org/text/320063) — shortly after 70 AD

- Damaged locus: `τιβεριου κλαυδιο[υ]`.
- Regional completion query: `(?<![α-ω])τιβεριου\ κλαυδιο[α-ω]{1,2}(?![α-ω])`; 2 record(s): [244863](https://epigraphy.packhum.org/text/244863) `τιβεριου κλαυδιου` (123 AD); [319052](https://epigraphy.packhum.org/text/319052) `τιβεριου κλαυδιου` (238-244 AD).
- Global exact restored phrase: 366 record(s), not deduplicated.
- **Assessment (existing restoration check):** Tiberius Claudius common imperial nomen; military career cannot be reconstructed from nomen alone.

### [319535](https://epigraphy.packhum.org/text/319535) — 6th c. AD

- Damaged locus: `σημα κατ[αθεσεως]`.
- Regional completion query: `(?<![α-ω])σημα\ κατ[α-ω]{6,8}(?![α-ω])`; 2 record(s): [319513](https://epigraphy.packhum.org/text/319513) `σημα καταθεσεως` (616 AD); [319067](https://epigraphy.packhum.org/text/319067) `σημα καταθεσεως` (616 AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Sema katatheseos formal Christian burial wording; matched regional epitaphs support supplied type of deposit.

### [304828](https://epigraphy.packhum.org/text/304828) — 157 AD

- Damaged locus: `αβγαρου υ[ιο]ν`.
- Regional completion query: `(?<![α-ω])αβγαρου\ υ[α-ω]{1,3}ν(?![α-ω])`; 3 record(s): [304830](https://epigraphy.packhum.org/text/304830) `αβγαρου υιον` (157 AD); [314611](https://epigraphy.packhum.org/text/314611) `αβγαρου υιον` (157 AD); [304829](https://epigraphy.packhum.org/text/304829) `αβγαρου υιον` (157 AD).
- Global exact restored phrase: 3 record(s), not deduplicated.
- **Assessment (existing restoration check):** Abgar's son and Iaraios family in several Palmyrene caravan honors; use distinct dedication dates rather than counting overlapping editions.

### [244115](https://epigraphy.packhum.org/text/244115) — undated

- Damaged locus: `αγιος αθανα[τος]`.
- Regional completion query: `(?<![α-ω])αγιος\ αθανα[α-ω]{2,4}(?![α-ω])`; 8 record(s): [242391](https://epigraphy.packhum.org/text/242391) `αγιος αθανατωος` (563/4 AD); [243979](https://epigraphy.packhum.org/text/243979) `αγιος αθανατος` (562/3 AD); [321503](https://epigraphy.packhum.org/text/321503) `αγιος αθανατος` (undated); [242711](https://epigraphy.packhum.org/text/242711) `αγιος αθανατος` (undated); [244808](https://epigraphy.packhum.org/text/244808) `αγιος αθανατος` (undated); [242827](https://epigraphy.packhum.org/text/242827) `αγιος αθανατος` (undated); [242558](https://epigraphy.packhum.org/text/242558) `αγιος αθανατος` (473 AD); [244101](https://epigraphy.packhum.org/text/244101) `αγιος αθανατος` (undated).
- Global exact restored phrase: 13 record(s), not deduplicated.
- **Assessment (existing restoration check):** Trisagion holy immortal epithet virtually fixed by preceding lines; recover formula, not unique discovery.

### [245239](https://epigraphy.packhum.org/text/245239) — undated

- Damaged locus: `ευξ[αμ]ενος ανεθηκεν`.
- Regional completion query: `(?<![α-ω])ευξ[α-ω]{1,3}ενος\ ανεθηκεν(?![α-ω])`; 4 record(s): [322266](https://epigraphy.packhum.org/text/322266) `ευξαμενος ανεθηκεν` (321/322 AD); [340672](https://epigraphy.packhum.org/text/340672) `ευξαμενος ανεθηκεν` (1st-3rd c. AD); [340670](https://epigraphy.packhum.org/text/340670) `ευξαμενος ανεθηκεν` (late 1st-3rd c. AD); [245186](https://epigraphy.packhum.org/text/245186) `ευξαμενος ανεθηκεν` (undated).
- Global exact restored phrase: 41 record(s), not deduplicated.
- **Assessment (existing restoration check):** Euxamenos anetheken fits masculine donor and vow; multiple independent witnesses, no new name.

### [322267](https://epigraphy.packhum.org/text/322267) — 166/167 AD

- Damaged locus: `κατα [χρησμ]ον`.
- Regional completion query: `(?<![α-ω])κατα\ [α-ω]{4,6}ον(?![α-ω])`; 4 record(s): [242797](https://epigraphy.packhum.org/text/242797) `κατα πολεμον` (w/ Add. p. 684); [304878](https://epigraphy.packhum.org/text/304878) `κατα καιρον` (140-161 AD); [314609](https://epigraphy.packhum.org/text/314609) `κατα καιρον` (145-146 AD); [243522](https://epigraphy.packhum.org/text/243522) `κατα παντον` (undated).
- Global exact restored phrase: 24 record(s), not deduplicated.
- **Assessment (existing restoration check):** Kata chresmon fits following θεῶν and oracular dedication, unlike 'kata kairon' temporality; corpus lacks exact regional parallel in intact text, so cautious.

### [319701](https://epigraphy.packhum.org/text/319701) — 4th c. AD

- Damaged locus: `[ευχομ]ενος εποιησεν`.
- Regional completion query: `(?<![α-ω])[α-ω]{4,6}ενος\ εποιησεν(?![α-ω])`; 2 record(s): [243574](https://epigraphy.packhum.org/text/243574) `ευξαμενος εποιησεν` (w/ Add. p. 357); [243569](https://epigraphy.packhum.org/text/243569) `ευξαμενος εποιησεν` (w/ Add. p. 357).
- Global exact restored phrase: 0 record(s), not deduplicated.
- **Assessment (existing restoration check):** Εὐχόμενος is repeatedly intact within target; outside comparators use εὐξάμενος, plausible alternative aorist but internal anaphora favors present. Existing supplement test.

## Cyprus (21)

### [209093](https://epigraphy.packhum.org/text/209093) — 9/8 BC

- Damaged locus: `δικαιοσυνης χα[ριν]`.
- Regional completion query: `(?<![α-ω])δικαιοσυνης\ χα[α-ω]{2,4}(?![α-ω])`; 1 record(s): [312239](https://epigraphy.packhum.org/text/312239) `δικαιοσυνης χαριν` (18/17 BC?).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Honor of proconsul for integrity and justice standard genitive + χάριν; no identity recoverable.

### [303813](https://epigraphy.packhum.org/text/303813) — 192-190 BC

- Damaged locus: `κλεοπατραν [θεο]υς`.
- Regional completion query: `(?<![α-ω])κλεοπατραν\ [α-ω]{2,4}υς(?![α-ω])`; 1 record(s): [329319](https://epigraphy.packhum.org/text/329319) `κλεοπατραν θεους` (193/2-184/3 BC).
- Global exact restored phrase: 6 record(s), not deduplicated.
- **Assessment (existing restoration check):** Royal couple Ptolemy and Cleopatra as gods Epiphaneis tightly constrains θεούς; parallel formula not evidence of same honorand.

### [323945](https://epigraphy.packhum.org/text/323945) — early 3rd c. AD

- Damaged locus: `αφροδειτη παφι[α]`.
- Regional completion query: `(?<![α-ω])αφροδειτη\ παφι[α-ω]{1,2}(?![α-ω])`; 4 record(s): [303435](https://epigraphy.packhum.org/text/303435) `αφροδειτη παφια` (81 AD?); [310879](https://epigraphy.packhum.org/text/310879) `αφροδειτη παφια` (197 AD?); [323942](https://epigraphy.packhum.org/text/323942) `αφροδειτη παφια` (196/197 AD?); [311514](https://epigraphy.packhum.org/text/311514) `αφροδειτη παφιαι` (LGPN I (1987), p. 427 (date)).
- Global exact restored phrase: 3 record(s), not deduplicated.
- **Assessment (existing restoration check):** Paphian Aphrodite dedication locally abundant; iota variant does not warrant rewriting diplomatic spelling.

### [209135](https://epigraphy.packhum.org/text/209135) — 123 AD?

- Damaged locus: `παρθικου υ[ι]ω`.
- Regional completion query: `(?<![α-ω])παρθικου\ υ[α-ω]{1,2}ω(?![α-ω])`; 1 record(s): [209136](https://epigraphy.packhum.org/text/209136) `παρθικου υιω` (ca. 129/130 AD).
- Global exact restored phrase: 12 record(s), not deduplicated.
- **Assessment (existing restoration check):** Hadrian's descent from deified Trajan Parthicus requires υἱῷ; neighboring 209136 confirms titulature, not unique restoration.

### [209028](https://epigraphy.packhum.org/text/209028) — 116/117 AD

- Damaged locus: `γε[ρ]μανικος δακικος`.
- Regional completion query: `(?<![α-ω])γε[α-ω]{1,2}μανικος\ δακικος(?![α-ω])`; 1 record(s): [208518](https://epigraphy.packhum.org/text/208518) `γερμανικος δακικος` (114 AD).
- Global exact restored phrase: 3 record(s), not deduplicated.
- **Assessment (existing restoration check):** Trajan's Germanicus Dacicus title sequence matches reign dates and repaired gymnasium dedication.

### [208504](https://epigraphy.packhum.org/text/208504) — 222 AD?

- Damaged locus: `ευτυχη σεβ[ασ]τον`.
- Regional completion query: `(?<![α-ω])ευτυχη\ σεβ[α-ω]{1,3}τον(?![α-ω])`; 1 record(s): [208503](https://epigraphy.packhum.org/text/208503) `ευτυχη σεβαστον` (211/212 AD).
- Global exact restored phrase: 65 record(s), not deduplicated.
- **Assessment (existing restoration check):** Septimius Severus designated deified father/grandfather; title Sebastos corroborated by another imperial inscription rather than fixing missing line.

### [303635](https://epigraphy.packhum.org/text/303635) — 5th c. AD

- Damaged locus: `τ[ε]κνων αυτων`.
- Regional completion query: `(?<![α-ω])τ[α-ω]{1,2}κνων\ αυτων(?![α-ω])`; 1 record(s): [303427](https://epigraphy.packhum.org/text/303427) `τεκνων αυτων` (163-152 BC).
- Global exact restored phrase: 104 record(s), not deduplicated.
- **Assessment (existing restoration check):** Prayer for servants of God and their children gives genitive plural τέκνων; comparator only formula.

### [319141](https://epigraphy.packhum.org/text/319141) — 104-88 BC?

- Damaged locus: `[πτολ]εμαιου θεου`.
- Regional completion query: `(?<![α-ω])[α-ω]{3,5}εμαιου\ θεου(?![α-ω])`; 1 record(s): [311255](https://epigraphy.packhum.org/text/311255) `πτολεμαιου θεου` (late 2nd c. BC).
- Global exact restored phrase: 22 record(s), not deduplicated.
- **Assessment (existing restoration check):** Ptolemy Theos Soter dynastic formula corroborated; exact numbered king depends on chronology.

### [341074](https://epigraphy.packhum.org/text/341074) — ca. 50-1 BC

- Damaged locus: `λικιν[νιας] μοδεστας`.
- Regional completion query: `(?<![α-ω])λικιν[α-ω]{3,5}\ μοδεστας(?![α-ω])`; 2 record(s): [341073](https://epigraphy.packhum.org/text/341073) `λικιννιας μοδεστας` (ca. 50-1 BC); [310882](https://epigraphy.packhum.org/text/310882) `λικιννιας μοδεστας` (late 1st c. BC?).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** SEG 56:1833 pink marble base; white marble SEG 56:1832 identifies Licinnia Modesta as wife of Crispus. Distinct object, same family; old and new editions of comparator counted once.

### [209110](https://epigraphy.packhum.org/text/209110) — Flavian period

- Damaged locus: `κλαυδιο[ν] τιβεριου`.
- Regional completion query: `(?<![α-ω])κλαυδιο[α-ω]{1,2}\ τιβεριου(?![α-ω])`; 2 record(s): [311295](https://epigraphy.packhum.org/text/311295) `κλαυδιον τιβεριου` (late 1st c. AD); [312237](https://epigraphy.packhum.org/text/312237) `κλαυδιον τιβεριου` (Flavian period?).
- Global exact restored phrase: 19 record(s), not deduplicated.
- **Assessment (existing restoration check):** Tiberius Claudius as patronymic nomen widely attested; Pankles Veranianus family details need separately matched inscription.

### [209103](https://epigraphy.packhum.org/text/209103) — I.Salamis p. 132, d

- Damaged locus: `σερουιον σο[υλπικιον]`.
- Regional completion query: `(?<![α-ω])σερουιον\ σο[α-ω]{7,9}(?![α-ω])`; 3 record(s): [311094](https://epigraphy.packhum.org/text/311094) `σερουιον σουλπικιον` (Flavian period?); [209102](https://epigraphy.packhum.org/text/209102) `σερουιον σουλπικιον` (I.Salamis p. 132, b); [209101](https://epigraphy.packhum.org/text/209101) `σερουιον σουλπικιον` (Flavian period).
- Global exact restored phrase: 4 record(s), not deduplicated.
- **Assessment (existing restoration check):** Servius Sulpicius Pankles attested in adjacent statue honors; confirms Roman nomen, but comparator object distinction checked only from corpus.

### [303487](https://epigraphy.packhum.org/text/303487) — 1st/2nd c. AD

- Damaged locus: `πατηρ πατριδο[ς]`.
- Regional completion query: `(?<![α-ω])πατηρ\ πατριδο[α-ω]{1,2}(?![α-ω])`; 2 record(s): [208515](https://epigraphy.packhum.org/text/208515) `πατηρ πατριδος` (101 AD); [208518](https://epigraphy.packhum.org/text/208518) `πατηρ πατριδος` (114 AD).
- Global exact restored phrase: 75 record(s), not deduplicated.
- **Assessment (existing restoration check):** Patēr patridos is conventional title; fragmentary preceding name not constrained by it.

### [209032](https://epigraphy.packhum.org/text/209032) — 3rd c. BC

- Damaged locus: `αυτης κα[ι]`.
- Regional completion query: `(?<![α-ω])αυτης\ κα[α-ω]{1,2}(?![α-ω])`; 2 record(s): [341029](https://epigraphy.packhum.org/text/341029) `αυτης και` (early 8th c. AD); [303375](https://epigraphy.packhum.org/text/303375) `αυτης και` (4th/3rd c. BC).
- Global exact restored phrase: 139 record(s), not deduplicated.
- **Assessment (existing restoration check):** Female donor's αὐτῆς and καί followed by children is standard vow; article cannot recover missing text.

### [324922](https://epigraphy.packhum.org/text/324922) — ca. 200-150 BC

- Damaged locus: `φιλαγαθιας [ε]νεκεν`.
- Regional completion query: `(?<![α-ω])φιλαγαθιας\ [α-ω]{1,2}νεκεν(?![α-ω])`; 3 record(s): [310852](https://epigraphy.packhum.org/text/310852) `φιλαγαθιας ενεκεν` (114-107 BC); [310856](https://epigraphy.packhum.org/text/310856) `φιλαγαθιας ενεκεν` (114-107 BC); [310838](https://epigraphy.packhum.org/text/310838) `φιλαγαθιας ενεκεν` (131-127 BC).
- Global exact restored phrase: 6 record(s), not deduplicated.
- **Assessment (existing restoration check):** Philagathias eneken appears in similar Ptolemaic civic honors; not enough to assign the anonymous governor.

### [319159](https://epigraphy.packhum.org/text/319159) — 211/212 AD

- Damaged locus: `[κα]ισαρος μαρκου`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,3}ισαρος\ μαρκου(?![α-ω])`; 3 record(s): [319232](https://epigraphy.packhum.org/text/319232) `καισαρος μαρκου` (293/294 AD); [311097](https://epigraphy.packhum.org/text/311097) `καισαρος μαρκου` (222?-235 AD); [304392](https://epigraphy.packhum.org/text/304392) `καισαρος μαρκου` (293 AD).
- Global exact restored phrase: 45 record(s), not deduplicated.
- **Assessment (existing restoration check):** Caesar Marcus Aurelius Antoninus title fits Geta as brother, dating to 211/212; keep uncertain erasures.

### [303840](https://epigraphy.packhum.org/text/303840) — 78/79 AD?

- Damaged locus: `αφρ[ο]δειτηι παφιαι`.
- Regional completion query: `(?<![α-ω])αφρ[α-ω]{1,2}δειτηι\ παφιαι(?![α-ω])`; 3 record(s): [311509](https://epigraphy.packhum.org/text/311509) `αφροδειτηι παφιαι` (2nd c. AD?); [312263](https://epigraphy.packhum.org/text/312263) `αφροδειτηι παφιαι` (late 1st/early 2nd c. AD); [323944](https://epigraphy.packhum.org/text/323944) `αφροδειτηι παφιαι` (early 3rd c. AD).
- Global exact restored phrase: 3 record(s), not deduplicated.
- **Assessment (existing restoration check):** Dative Aphrodite Paphia spelling supported in dedication series; cannot infer governor's whole name.

### [209096](https://epigraphy.packhum.org/text/209096) — Rom. Imp. period

- Damaged locus: `τειμης χαρ[ιν]`.
- Regional completion query: `(?<![α-ω])τειμης\ χαρ[α-ω]{1,3}(?![α-ω])`; 3 record(s): [312280](https://epigraphy.packhum.org/text/312280) `τειμης χαριν` (cf. BE (1951) p. 205, 236); [311299](https://epigraphy.packhum.org/text/311299) `τειμης χαριν` (1st/2nd c. AD); [311301](https://epigraphy.packhum.org/text/311301) `τειμης χαριν` (mid 2nd c. AD).
- Global exact restored phrase: 77 record(s), not deduplicated.
- **Assessment (existing restoration check):** Teimes charin honors Gaius Julius Nidas, standard close; no new personal names.

### [324926](https://epigraphy.packhum.org/text/324926) — late 3rd c. BC?

- Damaged locus: `αυτου [τ]ην`.
- Regional completion query: `(?<![α-ω])αυτου\ [α-ω]{1,2}ην(?![α-ω])`; 3 record(s): [208541](https://epigraphy.packhum.org/text/208541) `αυτου την` (mid/end 3rd c. AD?); [208542](https://epigraphy.packhum.org/text/208542) `αυτου την` (mid/end 3rd c. AD?); [208534](https://epigraphy.packhum.org/text/208534) `αυτου την` (mid/end 3rd c. AD?).
- Global exact restored phrase: 106 record(s), not deduplicated.
- **Assessment (existing restoration check):** His wife daughter of Karpion requires accusative feminine article; comparator only grammatical.

### [208755](https://epigraphy.packhum.org/text/208755) — 224/223 BC

- Damaged locus: `στροφιγγι ον[ησαγορα]ς`.
- Regional completion query: `(?<![α-ω])στροφιγγι\ ον[α-ω]{6,8}ς(?![α-ω])`; 9 record(s): [208887](https://epigraphy.packhum.org/text/208887) `στροφιγγι ονησαγορας` (225-218 BC); [208777](https://epigraphy.packhum.org/text/208777) `στροφιγγι ονησαγορας` (225-218 BC); [208771](https://epigraphy.packhum.org/text/208771) `στροφιγγι ονησαγορας` (225-218 BC); [208795](https://epigraphy.packhum.org/text/208795) `στροφιγγι ονησαγορας` (225-218 BC); [208750](https://epigraphy.packhum.org/text/208750) `στροφιγγι ονησαγορας` (221/220 BC); [208861](https://epigraphy.packhum.org/text/208861) `στροφιγγι ονησαγορας` (225-218 BC); [208849](https://epigraphy.packhum.org/text/208849) `στροφιγγι ονααγορας` (225-218 BC); [208900](https://epigraphy.packhum.org/text/208900) `στροφιγγι ονααγορας` (223/222 BC); [208916](https://epigraphy.packhum.org/text/208916) `στροφιγγι ονησαγορας` (224/223 BC).
- Global exact restored phrase: 7 record(s), not deduplicated.
- **Assessment (existing restoration check):** Strophinx sanctuary inscriptions repeatedly name Onasagoras Philouniou, but Onaagoras variant exists; same donor series, not independent reading of exact vowels.

### [208447](https://epigraphy.packhum.org/text/208447) — 221-205 BC

- Damaged locus: `απολλωνι υλ[ατηι]`.
- Regional completion query: `(?<![α-ω])απολλωνι\ υλ[α-ω]{3,5}(?![α-ω])`; 9 record(s): [208515](https://epigraphy.packhum.org/text/208515) `απολλωνι υλατηι` (101 AD); [208467](https://epigraphy.packhum.org/text/208467) `απολλωνι υλατη` (ca. 250 BC); [208551](https://epigraphy.packhum.org/text/208551) `απολλωνι υλατηι` (ca. 100-110 AD); [208456](https://epigraphy.packhum.org/text/208456) `απολλωνι υλατηι` (ca. 190 BC?); [208457](https://epigraphy.packhum.org/text/208457) `απολλωνι υλατηι` (ca. 190 BC?); [208518](https://epigraphy.packhum.org/text/208518) `απολλωνι υλατηι` (114 AD); [208530](https://epigraphy.packhum.org/text/208530) `απολλωνι υλατη` (ca. 110 AD?); [208527](https://epigraphy.packhum.org/text/208527) `απολλωνι υλατη` (99/100 AD?); [208532](https://epigraphy.packhum.org/text/208532) `απολλωνι υλατηι` (late 2nd/early 3rd c. AD).
- Global exact restored phrase: 8 record(s), not deduplicated.
- **Assessment (existing restoration check):** Apollo Hylates cult locally ubiquitous; dative form and sanctuary pairing support restored epithet.

### [312232](https://epigraphy.packhum.org/text/312232) — early reign of Ant. Pius?

- Damaged locus: `[αγα]θη τυχη`.
- Regional completion query: `(?<![α-ω])[α-ω]{2,4}θη\ τυχη(?![α-ω])`; 9 record(s): [311121](https://epigraphy.packhum.org/text/311121) `αγαθη τυχη` (undated); [303876](https://epigraphy.packhum.org/text/303876) `αγαθη τυχη` (1st c. AD); [208739](https://epigraphy.packhum.org/text/208739) `αγαθη τυχη` (221/220 BC); [208759](https://epigraphy.packhum.org/text/208759) `αγαθη τυχη` (223/222 BC); [303403](https://epigraphy.packhum.org/text/303403) `γαθη τυχη` (Roman period); [311271](https://epigraphy.packhum.org/text/311271) `αγαθη τυχη` (early 2nd c. BC); [208899](https://epigraphy.packhum.org/text/208899) `αγαθη τυχη` (223/222 BC); [208533](https://epigraphy.packhum.org/text/208533) `γαθη τυχη` (2nd/3rd c. AD?); [208888](https://epigraphy.packhum.org/text/208888) `αγαθη τυχη` (223/222 BC).
- Global exact restored phrase: 974 record(s), not deduplicated.
- **Assessment (existing restoration check):** Initial good fortune formula fits fragmentary decree; not enough to reconstruct purpose or date.

## Italy (17)

### [141032](https://epigraphy.packhum.org/text/141032) — ca. 500-911 AD?

- Damaged locus: `μηνι [οκ]τωβριω`.
- Regional completion query: `(?<![α-ω])μηνι\ [α-ω]{1,3}τωβριω(?![α-ω])`; 3 record(s): [140448](https://epigraphy.packhum.org/text/140448) `μηνι οκτωβριω` (undated); [140423](https://epigraphy.packhum.org/text/140423) `μηνι οκτωβριω` (undated); [140456](https://epigraphy.packhum.org/text/140456) `μηνι ωκτωβριω` (undated).
- Global exact restored phrase: 12 record(s), not deduplicated.
- **Assessment (existing restoration check):** October month on church dedication in Naples: other late texts give October with both ο and ω spelling, stone decides variant.

### [316301](https://epigraphy.packhum.org/text/316301) — ca. 350-550 AD

- Damaged locus: `θαλασση[ν] πλοιθυνον`.
- Regional completion query: `(?<![α-ω])θαλασση[α-ω]{1,2}\ πλοιθυνον(?![α-ω])`; 1 record(s): [331213](https://epigraphy.packhum.org/text/331213) `θαλασσην πλοιθυνον` (early Byzantine period).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Sea and sailing magical phrase exact elsewhere, but same ritual tradition may copy models; not evidence for missing magical names.

### [331918](https://epigraphy.packhum.org/text/331918) — 3rd/2nd c. BC

- Damaged locus: `θεοτ[ι]μος λαμισκου`.
- Regional completion query: `(?<![α-ω])θεοτ[α-ω]{1,2}μος\ λαμισκου(?![α-ω])`; 1 record(s): [331915](https://epigraphy.packhum.org/text/331915) `θεοτιμος λαμισκου` (2nd/1st c. BC).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Theotimos son Lamiskos attested in separate property list 331915, dates differ; rare pair but no same-man assertion without closer chronology.

### [329618](https://epigraphy.packhum.org/text/329618) — late 2nd/early 1st c. BC

- Damaged locus: `τεσ[σαρα]κοντα εξακοσια`.
- Regional completion query: `(?<![α-ω])τεσ[α-ω]{3,5}κοντα\ εξακοσια(?![α-ω])`; 1 record(s): [140739](https://epigraphy.packhum.org/text/140739) `τεσσαρακοντα εξακοσια` (undated).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Tessarakonta hexakosia matches financial number list; no proof same amount unless arithmetic totals balance.

### [340010](https://epigraphy.packhum.org/text/340010) — 3rd c. BC

- Damaged locus: `[ν]ητα δευτερα`.
- Regional completion query: `(?<![α-ω])[α-ω]{1,2}ητα\ δευτερα(?![α-ω])`; 1 record(s): [331920](https://epigraphy.packhum.org/text/331920) `νητα δευτερα` (2nd/1st c. BC).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Loan contract calendar uses νήτα δευτέρα (waning month) in other documents; precise ordinal form supports restoration.

### [333402](https://epigraphy.packhum.org/text/333402) — 256 AD

- Damaged locus: `ακυλειησιω[ν] πολεως`.
- Regional completion query: `(?<![α-ω])ακυλειησιω[α-ω]{1,2}\ πολεως(?![α-ω])`; 1 record(s): [334057](https://epigraphy.packhum.org/text/334057) `ακυλειησιων πολεως` (256 AD).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Aquileia city name already intact later in target, plus outside civic title supports internal repetition, not novelty.

### [330075](https://epigraphy.packhum.org/text/330075) — ca. 600-550 BC

- Damaged locus: `ογδοαν αποτε[ι]σατο`.
- Regional completion query: `(?<![α-ω])ογδοαν\ αποτε[α-ω]{1,2}σατο(?![α-ω])`; 1 record(s): [331812](https://epigraphy.packhum.org/text/331812) `ογδοαν αποτεισατο` (ca. 600-550 BC).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Payment formula 'pay an eighth' appears in parallel archaic text; ordinal tax provision supported but alternate editions omitted.

### [177621](https://epigraphy.packhum.org/text/177621) — early 2nd c. AD

- Damaged locus: `ιδιοις τεκ[νοις]`.
- Regional completion query: `(?<![α-ω])ιδιοις\ τεκ[α-ω]{3,5}(?![α-ω])`; 1 record(s): [188394](https://epigraphy.packhum.org/text/188394) `ιδιοις τεκνοις` (undated).
- Global exact restored phrase: 13 record(s), not deduplicated.
- **Assessment (existing restoration check):** With own children plural dative common; Cumaean clan dedication context confirms grammatical choice.

### [336167](https://epigraphy.packhum.org/text/336167) — undated

- Damaged locus: `πεντε λι[τραι]`.
- Regional completion query: `(?<![α-ω])πεντε\ λι[α-ω]{3,5}(?![α-ω])`; 1 record(s): [140736](https://epigraphy.packhum.org/text/140736) `πεντε λιτραι` (undated).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Five litrai accounting formula ordinary; totals cannot be derived solely from lexical match.

### [332117](https://epigraphy.packhum.org/text/332117) — ca. 450 AD

- Damaged locus: `κυριε το[υ]`.
- Regional completion query: `(?<![α-ω])κυριε\ το[α-ω]{1,2}(?![α-ω])`; 1 record(s): [331464](https://epigraphy.packhum.org/text/331464) `κυριε του` (ca. 772 AD).
- Global exact restored phrase: 5 record(s), not deduplicated.
- **Assessment (existing restoration check):** Prayer μνήθητι Κύριε τοῦ δούλου needs genitive article; corpus comparator, no person's name recovered.

### [331952](https://epigraphy.packhum.org/text/331952) — 3rd c. BC

- Damaged locus: `μηνος α[πελλ]αιου`.
- Regional completion query: `(?<![α-ω])μηνος\ α[α-ω]{3,5}αιου(?![α-ω])`; 1 record(s): [332331](https://epigraphy.packhum.org/text/332331) `μηνος απελλαιου` (late 1st c. BC/early 1st c. AD).
- Global exact restored phrase: 130 record(s), not deduplicated.
- **Assessment (existing restoration check):** Apellaios month at Tauromenion in dated transaction; another local calendar month occurrence supports restoration, not exact year.

### [331455](https://epigraphy.packhum.org/text/331455) — 79-96 AD

- Damaged locus: `μηνος αρ[τεμ]ισιου`.
- Regional completion query: `(?<![α-ω])μηνος\ αρ[α-ω]{2,4}ισιου(?![α-ω])`; 1 record(s): [141500](https://epigraphy.packhum.org/text/141500) `μηνος αρτεμισιου` (undated).
- Global exact restored phrase: 59 record(s), not deduplicated.
- **Assessment (existing restoration check):** Artemisios month on Tyrian voyage to Puteoli fits eastern calendar; comparator from Italy not same port/date.

### [331329](https://epigraphy.packhum.org/text/331329) — 2nd/1st c. BC

- Damaged locus: `μονημ παντ[ω]ς`.
- Regional completion query: `(?<![α-ω])μονημ\ παντ[α-ω]{1,2}ς(?![α-ω])`; 1 record(s): [332317](https://epigraphy.packhum.org/text/332317) `μονημ παντως` (2nd/1st c. BC).
- Global exact restored phrase: 1 record(s), not deduplicated.
- **Assessment (existing restoration check):** Pantōs adverb fits verse context; independent poetic phrase but metre and stone needed for true alternatives.

### [332329](https://epigraphy.packhum.org/text/332329) — late 1st c. BC/early 1st c. AD

- Damaged locus: `πα[ρα] παιδεσσι`.
- Regional completion query: `(?<![α-ω])πα[α-ω]{1,3}\ παιδεσσι(?![α-ω])`; 2 record(s): [332328](https://epigraphy.packhum.org/text/332328) `παρα παιδεσσι` (late 1st c. BC/early 1st c. AD); [332335](https://epigraphy.packhum.org/text/332335) `παρα παιδεσσι` (late 1st c. BC/early 1st c. AD).
- Global exact restored phrase: 2 record(s), not deduplicated.
- **Assessment (existing restoration check):** Para paides(s)i cult formula in closely related local texts; could represent multiple entries of same sanctuary, not different institution.

### [329615](https://epigraphy.packhum.org/text/329615) — late 2nd/early 1st c. BC

- Damaged locus: `τρεις [τρια]κοντα`.
- Regional completion query: `(?<![α-ω])τρεις\ [α-ω]{3,5}κοντα(?![α-ω])`; 7 record(s): [140739](https://epigraphy.packhum.org/text/140739) `τρεις πεντηκοντα` (undated); [140740](https://epigraphy.packhum.org/text/140740) `τρεις τριακοντα` (undated); [140743](https://epigraphy.packhum.org/text/140743) `τρεις ογδοηκοντα` (undated); [140742](https://epigraphy.packhum.org/text/140742) `τρεις τριακοντα` (undated); [175715](https://epigraphy.packhum.org/text/175715) `τρεις τριακοντα` (late 2nd/early 1st c. BC); [140736](https://epigraphy.packhum.org/text/140736) `τρεις πεντηκοντα` (undated); [140735](https://epigraphy.packhum.org/text/140735) `τρεις πεντηκοντα` (undated).
- Global exact restored phrase: 3 record(s), not deduplicated.
- **Assessment (existing restoration check):** Treis triakonta vs pentekonta/ogdoekonta all fit observed endings; accounts need totals/stone to distinguish, no choice based on hits alone.

### [340336](https://epigraphy.packhum.org/text/340336) — ca. 500-450 BC

- Damaged locus: `γλοςσα απεστ[ραμμενα]`.
- Regional completion query: `(?<![α-ω])γλοςσα\ απεστ[α-ω]{6,8}(?![α-ω])`; 1 record(s): [340335](https://epigraphy.packhum.org/text/340335) `γλοςσα απεστραμμεν` (early 5th c. BC).
- Global exact restored phrase: 0 record(s), not deduplicated.
- **Assessment (existing restoration check):** Repeated 'glossa apestrammena' in curse/legal text plus comparator supports participle; variant endings require stone/the syntax of case.

### [337442](https://epigraphy.packhum.org/text/337442) — 2nd c. AD

- Damaged locus: `υ[στερ]ον αλλα`.
- Regional completion query: `(?<![α-ω])υ[α-ω]{3,5}ον\ αλλα(?![α-ω])`; 1 record(s): [177656](https://epigraphy.packhum.org/text/177656) `υμετερον αλλα` (cf. I.Napoli II, p. 141).
- Global exact restored phrase: 0 record(s), not deduplicated.
- **Assessment (existing restoration check):** Usteron conjecture has only different regional completion ὑμέτερον, incompatible syntax, so no independent confirmation.



## Kamarina catalogue cross-reference follow-up (same counted target)

Direct inspection of the current primary source XML confirms the discrepancy:

| Record | Manganaro 1989 reference | PHI ID in XML | Corresponding PHI text |
|---|---|---|---|
| [ISic030054](https://github.com/ISicily/ISicily/blob/master/inscriptions/ISic030054.xml) | p. 194, Kam. IV | 331918 | [SEG 39.999, PHI 331918](https://epigraphy.packhum.org/text/331918), including Theotimos son of Lamiskos |
| [ISic030055](https://github.com/ISicily/ISicily/blob/master/inscriptions/ISic030055.xml) | p. 195, Kam. V | 331918 | [SEG 39.1000, PHI 331919](https://epigraphy.packhum.org/text/331919), including Philagros and the fragmentary Nik- name |

The current XML of both records gives museum inventory 8020, but different published text and item numbers. The shared PHI ID is inconsistent with the two distinct Manganaro references and text content: 030054 matches 331918, while 030055 appears to require 331919. This is a concrete database cross-reference correction proposal, not a claim about whether fragments share an accession or object, nor an epigraphic reading.

**Extended identifier audit (22 December 2026):** the two primary XML files also share every other populated external identifier: TM 698771, EDR 153035 and EDCS 71000201. EDH is blank in both. The GitHub XML blob SHAs checked were `60adf8d0a5b2bc130bd21744a2123b67d8277578` (030054) and `51bca7698252c48a27d497260a52602a0bec86dc` (030055). These shared identifiers warrant review but have **not** been shown to be wrong. The appropriate scope of the proposed correction is PHI only.

**Short correction report for editorial review (not submitted):** ISic030055 cites Manganaro 1989, p. 195, Kam. V, but its PHI ID currently points to 331918 (SEG 39.999, Kam. IV), which instead matches ISic030054. PHI 331919 (SEG 39.1000, Kam. V) preserves the corresponding fragmentary Philagros and Nik- names. Could the editors confirm whether 030055 should point to PHI 331919? TM, EDR and EDCS are also shared with 030054; no replacement values are proposed. Both XML records list museum inventory 8020, whose relationship to the objects is not established by this check.

The [I.Sicily contribution guidance](https://isicily.org/how-to/#how-to-contribute-to-isicily) provides a direct written correction route through its editor, Jonathan Prag, and describes acknowledgement of contributors. An editorial response is still required. No editor has been contacted about this case; no additional target count.
