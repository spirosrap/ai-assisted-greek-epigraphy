# Cyclades contextual and prosopographic investigation — 20 distinct damaged texts

Baseline 35da0781086dddca866b2a0fcb562020480c3e47. Selection confined to PHI region Cyclades, excl. Delos. All 20 target IDs absent from baseline cases/scripts; obvious alternate editions compared separately, not counted as new objects. This is a research screening, **not 20 decipherments**. No newly certain restored letters or verified novelty. No photograph of the target stones independently read in this pass. Current online editions consulted for strongest examples; other notes rely on corpus transcriptions and stated dates.

Corpus: 178,551 PHI records; flattened unaccented text. Queries remove brackets/parentheses and the undeciphered character marker 0 only for matching, preserve spacing unless explicit optional space; hence match counts include editorial supplements, duplicate editions, and sometimes textual variants. Query zero is not exhaustive negative on ancient spelling. Run `python3 scripts/batch_cyclades_contextual_prosopography.py --context`. 40 exact regex tests across regional and whole corpus.

## 1. [PHI 77268](https://epigraphy.packhum.org/text/77268) — undated in corpus

> καλλεας ε[πικτητου] επιστατη[ς γενομενος της] του προσσκ[ηνιου κατασκευης] μουσ[αις].

- `καλλε[α-ω]* επικτητου local 2 77268,77275 global 2`
- `επιστ[α-ω]*.{0,55}προσσκηνιου local 1 77268 global 1`

Distinct Naxian civic honor IG XII.5 59 (77275, 2nd/3rd c. AD) reads Κ[αλλέα]ν Ἐπικτήτου, complementing the theater dedication's Καλλέας Ἐ[πικτήτου]. Unique paired name search in normalized corpus, but both are partly restored. The nominative and accusative agree, and preserved pieces complement; possible same benefactor, not a new restoration until apparatus checked. https://epigraphy.packhum.org/text/77275 and https://epigraphy.packhum.org/text/77268.

## 2. [PHI 77274](https://epigraphy.packhum.org/text/77274) — undated in corpus

> η βουλη και ο δημος ο ναξιων τον [--- αν]θ[υπ]ατον κασιανο[ν] [τον ημων] πατρωνα και εν πολλοις της πολεως ευεργετην επι πρυτ[α]νεως 0 αυρ. επικτ[η]του τ[ο ].

- `ανθυπατον κασιανον local 1 77274 global 1`
- `επικτητου local 5 77268,77704,77274,77275,322521 global 151`

Kassianos proconsul and prytanis Epiktetos are preserved incompletely. Other Epiktetos hits range over distinct texts, including Kalleas patronymic in 77268 and 77275; these do not establish same man or reconstruct missing gentilicum. No exact second proconsul honor.

## 3. [PHI 77293](https://epigraphy.packhum.org/text/77293) — undated in corpus

> κτησιπυλη αθηνιδος και στρατονικ[η] χρηστοι χαιρετε.

- `κτησιπυλη αθηνιδος local 1 77293 global 1`
- `στρατονικη local 3 77293,78614,78540 global 257`

Ktesipyle Athenidos and Stratoni[ke] form female names on epitaph. Other Stratoni[ke] hits include queen in statutory context (78614) and isolated name (78540), neither establishes person; existing ending plausible morphologically, not independently recovered.

## 4. [PHI 77311](https://epigraphy.packhum.org/text/77311) — undated in corpus

> χαριτιου τας φλ. ε[ρω]τος θυγα[τρος] και του ανδρος αυτας αντερωτος του φιλωνος.

- `χαριτιου τας φλ. ερωτος local 1 77311 global 1`
- `αντερωτος του φιλωνος local 1 77311 global 1`

Charition daughter of Flavius Eros and spouse Anteros son of Philon are distinctive names; both exact strings occur only in target. No restoration beyond the editor's Eros, no independent link.

## 5. [PHI 77312](https://epigraphy.packhum.org/text/77312) — undated in corpus

> τιβεριωι κλαυδιωι κυρεινα[ι] γεμε[λλ]ω τ[η]ν στηλην.

- `τιβεριωι κλαυδιωι κυρειναι local 1 77312 global 1`
- `γεμελλω local 1 77312 global 9`

Tiberius Claudius of Quirina tribe, Gemellus; dative survives with medial lacuna. Other global Gemellus forms without matching tribal identification are not evidence. Cannot distinguish individual from homonyms.

## 6. [PHI 77317](https://epigraphy.packhum.org/text/77317) — undated in corpus

> χα[ρ]ητος και ηρ[ω]δου και σελευκου και πολχρου. διογενου και αμμωνιου. προκλος προκλου και αλεξανδρου και [ζ]ωσιμου. συ---.

- `πολχρου local 1 77317 global 1`
- `προκλος προκλου local 1 77317 global 1`

Three faces list names; rare spelling Πολχρου and Proklos Proklou only here. No basis to normalize Polychronos or infer missing final Su-; original IG XII.5 101 confirms faces and break https://epigraphy.packhum.org/text/77317.

## 7. [PHI 77330](https://epigraphy.packhum.org/text/77330) — undated in corpus

> [--- επαινεσαι τον δημον τον] [αθηναιων κ]αι [το]υς αμ[φι]κ[τι]ονα[ς ε]υπολεμον ευθυ[μ]ενιδου μυρρινουσιον φανο[μ]αχον χαρμιδου σουνιεα υθοδωρον αχαρνεα χαιρ[ημο]να αναφλυσ[τι]ον οτι αν[δ]ρες αγαθο[ι εγενοντο περι] [τον δημον τον παριων ---].

- `ευπολεμον ευθυμενιδου local 1 77330 global 1`
- `φανομαχον χαρμιδου local 1 77330 global 1`

Athenian Amphictyons appear in damaged Parian honor. Eupo(le)mos Euthymenides Myrrhinousios and Phanomachos Charmides Sounieus exact pairing unique. No independent Attic name evidence in corpus under normalized patterns; keep supplements open, including Chair[emo]n.

## 8. [PHI 77333](https://epigraphy.packhum.org/text/77333) — 4th c. BC

> θε[οι]. βοτων ει[πε επειδη] κομαι[ος ο εν 0]εμενιωι [οικεων] [α]νηρ αγ[αθος γεγ]εν]η[τ]α[ι περι τημ] [πολ]ιν -------- ----------.

- `βοτων ειπε local 1 77333 global 1`
- `κομαι[α-ω]*.{0,10}εμενιωι local 1 77333 global 1`

Bōton proposes Komaios resident at damaged -emenion. Exact lexical pairing unique; no independent address or ethnic. The initial 0 encodes uncertain character, not permission to insert any geographic name.

## 9. [PHI 77338](https://epigraphy.packhum.org/text/77338) — 4th c. BC

> [---- και] [προσοδον προς την βουλην και τον δημ]ον εαν [τινος δεητα]ι πρωτωι με[τα τα ιερα]. [της αναγρ]αφης επε[μεληθη ---]σθενης τα[μιας].

- `[α-ω]*σθενης ταμιας local 1 77338 global 1`
- `πρωτωι μετα τα ιερα local 22 78174,77327,78363,78188,78610,77251,78365,78367,78366,77340,77205,78056,77206,314542,77215,77338,78190,78185,323415,78187,78186,78192 global 146`

The lost treasurer name -sthenes occurs only in that grammatical pattern. Privilege first after sacred business is shared in 21 other regional records; it can support legal formula but neither select name nor recover remaining line.

## 10. [PHI 77355](https://epigraphy.packhum.org/text/77355) — 1st c. BC

> αρχοντος αρχε[λ]αου γυμνασιαρχουντος σωταιρου ανδρας σταδιον απολλωνιεια δειφανης -- παιδας σταδιον νεομηδης προσθενου λαμπαδι ενικα τελεσιππος τεισαρχου.

- `αρχοντος αρχελαου local 1 77355 global 11`
- `νεομηδης προσθενου local 1 77355 global 1`

Archon Archelaos and gymnast Sōtairos date winners; name Neomedes son of Prosthenes unique. Independent instances of Archelaos elsewhere do not identify him; cannot restore missing patronymic of Deiphanes.

## 11. [PHI 77356](https://epigraphy.packhum.org/text/77356) — undated in corpus

> [αρχ]οντος ----του [γυ]μνασιαρχουντος - --ου τουσδε τους α[γωνας] --ρατων αισχρωνος [εστεφανωθ]η ανδρας στ[αδιον] [ανδρα]ς δολιχον και - [-- και παλ]η[ν --].

- `[α-ω]*ρατων αισχρωνος local 1 77356 global 1`
- `ανδρας σταδιον local 2 77356,77355 global 29`

Winner suffix -raton son of Aischron and contest andras stadion; parallel 77355 confirms event terminology only, no common winner name. Reject arbitrary [St]raton or [So]straton lacking traces.

## 12. [PHI 77360](https://epigraphy.packhum.org/text/77360) — IG XII,5 Add. p. 309

> 0 αυρ. [θ]ρασυξενου του παρων[ος αρχοντος] τιτος ουαριος διονυσιος νεικαδ[ου υιος] το ----ηριον [ε]κ των ιδιων ---.

- `θρασυξενου του παρωνος local 1 77360 global 1`
- `ουαριος διονυσιος local 1 77360 global 2`

Damaged Thrasyxenos son of Paron and T. Varius Dionysios are rare paired forms; only target in region, no independent constraint for -ērion building or missing inscription.

## 13. [PHI 77362](https://epigraphy.packhum.org/text/77362) — undated in corpus

> [- εφηβων] [κτη]σιμενους γλαυκου επινεικου φιλοχαρους αχιλλεως πρωτου αθηνοδωρου καρπου αγαπωμενου [φ]ιλαδελφου φιλοτεχνου και των π[α]ιδ[ων] [--]ωνος ορπιλιου [ηρ]α[κ]λει[δ]ο[υ].

- `κτησιμενους γλαυκου local 1 77362 global 1`
- `επινε[ιη]κου φιλοχαρους local 1 77362 global 1`

Ktesimenes son of Glaukos and Epineikos son of Philocharos are exact unique names; roster of ephebes. No constraint to recover uncertain trailing -onos or identify Herakleides separately.

## 14. [PHI 77365](https://epigraphy.packhum.org/text/77365) — undated in corpus

> [------- καλ]λισστας δεκα[τευσας] -- μικκιαδης φοιβ[ωι ακερσεκομηι]. μικκι[αδηι τοδ αγαλ]μα καλ[ον εργασμενον υιο] αρχερμο σο[φ]ιεισιν ηεκηβο[λε δεξαι ανασσα] [τ]ωι χιωι μελα[ν]ος πατρωιον ασ[τυ λιποντι].

- `μικκιαδη[α-ω]* local 2 77365,322619 global 6`
- `αρχερμο local 1 77365 global 6`

Mikkiades appears in later 322619, the same Parian Pythion dedication (first epigram), not an independent attestation. IG XII.5 147 contains Archermos and Chian origin; known published discussion already distinguishes dedicator from sculptor. https://inscriptions.packhum.org/text/77365 and https://www.treccani.it/enciclopedia/mikkiades_%28Enciclopedia-dell%27Arte-Antica%29/. No new artist identification.

## 15. [PHI 77377](https://epigraphy.packhum.org/text/77377) — undated in corpus

> [-- ηπ]ια δω[ρ]α ουτ[ε --] [-- αι]πυ μενωνος κο[υ]ρο[ν -] [-- θεο]ις ασκληπιωι [υγε]ιαι [τε].

- `μενωνος local 1 77377 global 156`
- `ηπια δωρα local 1 77377 global 1`

Broken -Menonos with healing votive; exact ἤπια δῶρα and Menonos only in target locally. The generic therapeutic offering cannot identify who the youth was, nor supply lost poetic words without metrical inspection.

## 16. [PHI 77378](https://epigraphy.packhum.org/text/77378) — undated in corpus

> αγ[α]λλιων και παμφιλα υπερ του υιου αντιφανου του θρασωνιδου ασκληπιωι και υγειαι.

- `αντιφανου του θρασωνιδου local 1 77378 global 1`
- `αγαλλιων και παμφιλα local 1 77378 global 1`

Agallion and Pamphila jointly dedicate for Antiphanes son of Thrasonides to Asklepios and Hygieia. Exact names occur nowhere else; existing supplement [α] of Agallion lacks independent evidence.

## 17. [PHI 77380](https://epigraphy.packhum.org/text/77380) — undated in corpus

> ημη[τρ]ιος λατ[ι]μου υπερ του πε[δι]ου δημυνα ασκλη[π]ιω υπατεω [ευ]χην.

- `ημητριος λατιμου local 1 77380 global 1`
- `δημυνα local 1 77380 global 1`

Damaged Demetrios Latimos and child Demyna; exact spelling unique in regional/global normalized search, no basis to emend Latimos to Latinus merely because Roman-era names occur.

## 18. [PHI 77388](https://epigraphy.packhum.org/text/77388) — undated in corpus

> [θεοφρ]ων διφανου και θεοδω[ρα --] υπερ των υιων διφανου [και --]ρου ασκληπιωι και [υγειαι].

- `θεοφρων διφανου local 1 77388 global 1`
- `διφανου local 2 77416,77388 global 2`

A distinct Parian votive of Hora daughter of Diphanes (77416), preserved and catalogued by Museum of Cycladic Art, independently supplies same rare patronymic. The fragmentary Asklepieion text has [Θεοφρ]ων son of Diphanes and his own son Diphanes; a possible family connection to Hora is not established: target date is unspecified and cult sites differ. Museum records Hora 1st c. BC–1st c. AD, inscription from Eileithyia sanctuary at Kounados. https://cycladic.gr/en/anathimata/. Target discussed already in CAPInv-associated publication https://philipharland.com/greco-roman-associations/list-of-contributions-by-women-in-an-association-ca-200-bce/; novelty unverified, no letters newly read.

## 19. [PHI 77430](https://epigraphy.packhum.org/text/77430) — 4th c. BC

> ------ [θοα]ν[τ]ος γοργος τρεφελεω μεγακλειδ[ης]. μεγακλει[δεος]. τιμαιθο[ς] [με]γ[α]σ[θενεος].

- `θοαντος γοργος local 1 77430 global 1`
- `τρεφελεω local 1 77430 global 2`

Thoas? genitive [Θόα]ν[τ]ος followed by Gorgos and Megakleides in name roster. Exact pairing unique. Rare Trefeleos stem also appears globally but no matching father-son set; never treat supplied letters as observed.

## 20. [PHI 77496](https://epigraphy.packhum.org/text/77496) — IG XII,5 Add. p. 312

> [η βουλη] και ο δημος [---- πρ]αξικλεους γυναικα δε [----ο]υ την ιερειαν δια βιου [θεας αγριπ]πεινης σ[εβ]αστης [επ]ι τε τ[η] [εις τον οικο]ν των σεβαστων ευσε[βεια και τη εις την πατριδα ευνοια].

- `πραξικλεους γυναικα local 1 77496 global 1`
- `αγριππεινης σεβαστης local 1 77496 global 1`

Honor for priestess of Agrippina Augusta has patronymic -Praxi(k)leous and husband -ou. Exact paired phrases unique; formula does not determine name. The name-restoration and priesthood are editorial, not independently established.
