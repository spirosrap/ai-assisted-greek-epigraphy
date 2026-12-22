# Sweep 16: Central Greece (100 target-specific attempts)

100 distinct target IDs; {'Delphi': 33, 'Boiotia': 34, 'Phokis/Lokris': 3, 'Thessaly': 30}. Regional distribution reflects shortage of fresh non-Delphi Phokis/Lokris lacunae in this normalized corpus. The searches below test candidate shapes, not physical restorations. No novel solution verified. Strongest conditional lead: IG VII 1888 C.12, five-character missing opening of a Thespian name (see PHI145376).

Run `python3 scripts/sweep16_central_greece.py /tmp/greek-epigraphy-corpus/iphi.json`. Exact nominal-width search on surviving normalized words, excluding bracketed portions with sentinels; numbers are distinct records, not individuals or stones. PHI transcriptions can differ materially from IPHI normalization; the latter loses uncertainty, sometimes supplies or drops letters and converts dash/approximate widths to runs. Each test uses context and where adjacent intact words exist tests their exact pair. The later checks below override preliminary corpus suggestions. No frequency evidence alone establishes restoration.

## CG001 — [PHI 303290](https://epigraphy.packhum.org/text/303290)
Phokis — Delphi — 186 BC? — FD 3:4.160

**Locus:** `ταλμενους και διηκουσεν επιμ[ελως] [π]ερι των κριτηριων και ψηφων των αμφικτιον[--] [περ]ι τουτων εδοξεν ουτως αποκριθηναι οτ[ι] [ου]τε αφαιρεισθαι ουτε `

**Query:** `αμφικτιον[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αμφικτιονας: 16/14 (238324, 238991, 238992, 239279, 239855, 239904, 240149, 303184); αμφικτιονες: 30/28 (238324, 239150, 239279, 239355, 239375, 239854, 240461, 240462); αμφικτιονος: 1/1 (238493); αμφικτιονων: 39/38 (238337, 239220, 239279, 239332, 239337, 239355, 239375, 239429).
- Adjacent-word test: `των αμφικτιονας`: 0 record(s); `των αμφικτιονες`: 0 record(s); `των αμφικτιονος`: 0 record(s); `των αμφικτιονων`: 28 record(s) (e.g. 238337, 239220, 239337, 239355, 239375, 239429).
- **Evaluation:** Genitive article των governs Amphictyons, so -ων preferred over nominative or accusative.

## CG002 — [PHI 239820](https://epigraphy.packhum.org/text/239820)
Phokis — Delphi — 276/5 BC? — SGDI 2699

**Locus:** `ιαδηι [-]λεω[------] πρωταρχωι [-] [------------] μεννεου αντι[-----] αριστοκλε[----] ευδη[------]ναιωι νικο[----] ο[-]κ[-]αινωι[-------------]τυδει[-----]`

**Query:** `αριστοκλε[α-ω]{4}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αριστοκλεαιος: 1/0 (148433); αριστοκλειδας: 12/5 (238331, 238481, 240800, 240893, 242037); αριστοκλειδες: 2/0 (1305, 293596); αριστοκλειδην: 2/1 (240202); αριστοκλειδης: 11/0 (4621, 6676, 79247, 80827); αριστοκλειδου: 10/0 (3980, 80825, 80827, 81518); αριστοκλειους: 16/1 (240267); αριστοκλειτωι: 1/0 (148438).
- **Evaluation:** Recipient/name list is too broken to fix case; Aristokleidas and Aristokleous both remain.

## CG003 — [PHI 303314](https://epigraphy.packhum.org/text/303314)
Phokis — Delphi — FD 3:4.285, Inv. 1048; 2237; 2233 + 2216; 6164

**Locus:** `ρατος αντιγενου κ[--] [-- β]ασεων των λιθινων νικι[α]ι θεοδοσ[ιου --] [--]ισχιλιαι τριακοσιαι τω[ι] εργολαβ[ησαντι --] [-- εις δελ]φους ιστρωι σωσιου η[`

**Query:** `[α-ω]{2}ισχιλιαι` (nominal width).
- Exact shape hits (global / regional record count; example IDs): τρισχιλιαι: 7/3 (238331, 240467, 240800).
- Adjacent-word test: `τρισχιλιαι τριακοσιαι`: 0 record(s).
- **Evaluation:** Numeric feminine plural before τριακοσιαι suggests τρισχιλιαι; lexical ἀκισχιλιαι is malformed, but amount must be checked in original account.

## CG004 — [PHI 303321](https://epigraphy.packhum.org/text/303321)
Phokis — Delphi — end 2nd c. BC — FD 3:4.41

**Locus:** `[---]ει---ειναρ---αποστ[---] [---] οι θρονιεις ιερομνημ[---] [---]θιαδα και περι του των αυ[---] [---]στειυπερεθεν---οα[---] [---]`

**Query:** `ιερομνημ[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ιερομνημονα: 6/2 (239458, 303330); ιερομνημονι: 2/1 (239354); ιερομνημοσι: 26/26 (238413, 239810, 239830, 240566, 240571, 241821, 241980, 241982).
- Adjacent-word test: `θρονιεις ιερομνημονα`: 0 record(s); `θρονιεις ιερομνημονι`: 0 record(s); `θρονιεις ιερομνημοσι`: 0 record(s).
- **Evaluation:** Hieromnemones title; dative plural may fit dispatch, whereas accusative singular needs a lost verb. No unique case.

## CG005 — [PHI 240619](https://epigraphy.packhum.org/text/240619)
Phokis — Delphi — end 4th c. BC

**Locus:** `[δε]λφοι εδωκαν ηρακλε[--]ι αριστεα αιγιναται [α]υτωι και εκγονοις προ[ξ]ενιαν προμαντειαν [ασ]υλ`

**Query:** `ηρακλε[α-ω]{2}ι` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ηρακλειαι: 12/4 (237934, 237942, 241980, 303237); ηρακλειδι: 1/0 (311856); ηρακλειοι: 3/1 (238333); ηρακλειωι: 23/5 (237934, 239876, 240609, 241265, 242032); ηρακλεωνι: 16/0 (14047, 79707, 137915, 149708).
- Adjacent-word test: `εδωκαν ηρακλειαι`: 0 record(s); `ηρακλειαι αριστεα`: 0 record(s); `εδωκαν ηρακλειδι`: 0 record(s); `ηρακλειδι αριστεα`: 0 record(s); `εδωκαν ηρακλειοι`: 0 record(s); `ηρακλειοι αριστεα`: 0 record(s); `εδωκαν ηρακλειωι`: 0 record(s); `ηρακλειωι αριστεα`: 0 record(s); `εδωκαν ηρακλεωνι`: 0 record(s); `ηρακλεωνι αριστεα`: 0 record(s).
- **Evaluation:** Recipient + father + Aiginatan dative; Herakleios/Herakleon name options, not the nominative plural.

## CG006 — [PHI 238479](https://epigraphy.packhum.org/text/238479)
Phokis — Delphi — end 4th/3rd c. BC — FD 3:5.93IV-VII

**Locus:** `αινος [------] φε[ρεκλης τλη]σια ταναγραιος σωδαμ[ος σο]αινα αργειος. κλευφαν[---] φιλις 0[ειν]αρχου αργειος. ευαιν[ετος --] πολυκ[ρατ]ης αντιωνος αργει`

**Query:** `κλευφαν[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): κλευφανεος: 2/2 (240109, 241316); κλευφανευς: 8/6 (239850, 240296, 241828, 241829, 241830, 241973); κλευφανους: 1/0 (187454); κλευφαντος: 2/0 (187603, 190919); κλευφαντου: 9/0 (186221, 186560, 186595, 190919); κλευφαντωι: 2/0 (187448, 258579).
- Adjacent-word test: `κλευφανεος φιλις`: 0 record(s); `κλευφανευς φιλις`: 0 record(s); `κλευφανους φιλις`: 0 record(s); `κλευφαντος φιλις`: 0 record(s); `κλευφαντου φιλις`: 0 record(s); `κλευφαντωι φιλις`: 0 record(s).
- **Evaluation:** Name preceding Philis Deinarchou Argive might be patronymic or separate individual. Case unresolved.

## CG007 — [PHI 303369](https://epigraphy.packhum.org/text/303369)
Phokis — Delphi — end 4th c. BC?

**Locus:** `[--] [--]-αγραφηιανει[--] [--] μαρτυρες κυλ[--] [-- 0]ολυστροτου [--] [--]μονικος 0. [--] [--]ιοολαος γ[--].`

**Query:** `[α-ω]{2}μονικος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αμμονικος: 1/0 (192200); αρμονικος: 1/0 (148451); δαμονικος: 41/1 (241482); δεμονικος: 2/0 (1305, 293596); δημονικος: 30/0 (1824, 3837, 3845, 3850); ιθμονικος: 2/0 (3937, 8211); τιμονικος: 2/0 (296438, 342943).
- **Evaluation:** Witness name nominative; Damonikos/Demonikos plausible, neither uniquely established.

## CG008 — [PHI 240550](https://epigraphy.packhum.org/text/240550)
Phokis — Delphi — ca. 250 BC?

**Locus:** `[αρχον]των ξενωνος πολυσαωνειου κυνισκου [----]οκειου αγανορος νικοβουλειου αγαθηι [τυχηι τ]αδε εκριναν οι δικασται εκ κασσ`

**Query:** `[α-ω]{4}οκειου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): πανδοκειου: 2/2 (238409, 240813).
- Adjacent-word test: `κυνισκου πανδοκειου`: 0 record(s); `πανδοκειου αγανορος`: 0 record(s).
- **Evaluation:** List of archons demands personal name genitive, not πανδοκειου (inn). Reject matching common noun.

## CG009 — [PHI 241918](https://epigraphy.packhum.org/text/241918)
Phokis — Delphi — 610-580 BC — SEG 38.415; BE 1988.no.635 — Bousquet

**Locus:** `[---]υμεδες εποιεε αργειος. ---οεαναγον τοι ------τον. τον- --.`

**Query:** `[α-ω]{3}υμεδες` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ευρυμεδες: 1/0 (27723); πολυμεδες: 2/1 (241909).
- Adjacent-word test: `ευρυμεδες εποιεε`: 0 record(s); `πολυμεδες εποιεε`: 1 record(s) (e.g. 241909).
- **Evaluation:** Known sculptor [Πολ]υμέδες from inscription on Delphi kouros, reported by official Digital Delphi museum; alternatives in index not a new discovery.
- **Source recheck:** [Digital Delphi museum](https://www.e-delphi.gr/en-gb/museum/selectedexhibits/thekouroiofdelphikleobisandbitonorthedioscuroi.aspx) attributes the signature to Polymedes; also PHI241909 is the alternate edition of this statue. Reject as novelty.

## CG010 — [PHI 239313](https://epigraphy.packhum.org/text/239313)
Phokis — Delphi — 106 BC — SIG(3) 711E

**Locus:** `[κανηφοροι αιδε εκ --]ντιδων [---] αβρωνος [----]λωνιου πα[-----] δαμε[----] μηνι[----] αθην[----]ου απο[----]ωνος λα[----]ου`

**Query:** `[α-ω]{4}λωνιου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): απολλωνιου: 1764/33 (238077, 238339, 239292, 239294, 239295, 239306, 239307, 239331); αρολλωνιου: 1/0 (252415).
- Adjacent-word test: `αβρωνος απολλωνιου`: 0 record(s); `αβρωνος αρολλωνιου`: 0 record(s).
- **Evaluation:** Apolloniou fits father-name genitive, but list of kanephoroi is damaged and not unique identity.

## CG011 — [PHI 239718](https://epigraphy.packhum.org/text/239718)
Phokis — Delphi — 300-250 BC

**Locus:** `θ[ε]ο[ι]. [δε]λφοι εδωκαν πολυ[---]ωι δωροθεου βοιωτιωι [εχ θ]ισβαν αυτωι και εκγονοις προξενιαν προμαντ[ε]`

**Query:** `πολυ[α-ω]{3}ωι` (nominal width).
- Exact shape hits (global / regional record count; example IDs): πολυζυγωι: 1/0 (63784); πολυξενωι: 18/6 (238420, 238698, 240766, 240845, 242029, 303294); πολυτιμωι: 1/0 (42424).
- Adjacent-word test: `εδωκαν πολυζυγωι`: 0 record(s); `πολυζυγωι δωροθεου`: 0 record(s); `εδωκαν πολυξενωι`: 1 record(s) (e.g. 238698); `πολυξενωι δωροθεου`: 0 record(s); `εδωκαν πολυτιμωι`: 0 record(s); `πολυτιμωι δωροθεου`: 0 record(s).
- **Evaluation:** Three nominal missing letters favour Polyxenos in index, but Oxford PNAW gives Poly[s]tratos, son of Dorotheos, Thisbe, FD III.3:103. Reject width-based restoration.
- **Source recheck:** Live FD III 3:103 confirms three dots. [PNAW](https://proxenies.csad.ox.ac.uk/representatives/search/V1-55655/V3b-43035/V1-55660/n/a/N/N/A/n/a/limit%3A100/page%3A34/sort%3AProxenosCity.title/) gives Poly[s]tratos. That would use five letters in Polu[strat]ōi, conflicting with the PHI nominal width but potentially a newer reading. A different source edition must be checked; no proposed change.

## CG012 — [PHI 238160](https://epigraphy.packhum.org/text/238160)
Phokis — Delphi — 3rd c. BC — SEG 18.253 — Daux

**Locus:** `υθογενη[ς] [θ]ευξεν[ος] θευξεν[ος] τελων φυλακ[---].`

**Query:** `φυλακ[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): φυλακαις: 4/1 (239489); φυλακηον: 1/0 (353731); φυλακιας: 1/0 (284733); φυλακιδα: 3/0 (28533, 296524, 301297); φυλακινη: 1/0 (207765); φυλακιων: 1/0 (183370); φυλακτον: 1/0 (326462); φυλακτωρ: 2/0 (216931, 227905).
- Adjacent-word test: `τελων φυλακαις`: 0 record(s); `τελων φυλακηον`: 0 record(s); `τελων φυλακιας`: 0 record(s); `τελων φυλακιδα`: 0 record(s); `τελων φυλακινη`: 0 record(s); `τελων φυλακιων`: 0 record(s); `τελων φυλακτον`: 0 record(s); `τελων φυλακτωρ`: 0 record(s).
- **Evaluation:** After Telon in a list may be genitive or personal name, Phylak- stems can also be common noun. No secure preference.

## CG013 — [PHI 238328](https://epigraphy.packhum.org/text/238328)
Phokis — Delphi — stoich. — 362/361 BC

**Locus:** `δραχμα[--] [---]μος [- αρ]κας [---]ει [επι αντιχαρευς αρχοντος] [τας ηρινας πυλα`

**Query:** `δραχμα[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δραχμαιν: 1/0 (381); δραχμαις: 36/2 (239436, 303323); δραχμαων: 5/0 (146569, 314936, 326897, 327218).
- **Evaluation:** Money entry; dative drachmais and other inflections; stoichedon width useful but missing verb.

## CG014 — [PHI 238059](https://epigraphy.packhum.org/text/238059)
Phokis — Delphi — Daux

**Locus:** `[α π]ολις των [δελφων -----] [---]τολαου αιτ[ωλον -----] [αρετ]ας ενεκε[ν και ευεργεσιας] [τας ει]ς το ιερο[ν `

**Query:** `[α-ω]{3}τολαου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): κριτολαου: 59/24 (237976, 239635, 239764, 239988, 240006, 240062, 240068, 240092); πιστολαου: 2/2 (238413, 240844); πρατολαου: 8/0 (30444, 30832, 30858, 30887); πρωτολαου: 1/0 (80826).
- **Evaluation:** Aitolian honorand kinship; Kritolaou/Pistolaou plausible genitives. Search adjacent ethnic, not identity from frequency.

## CG015 — [PHI 344026](https://epigraphy.packhum.org/text/344026)
Phokis — Delphi — ca. 340 BC — BCH 23 (1899) 538, 25 — BCH 83 (1959) 153, C — SEG 18.202

**Locus:** `[------] [------]κριτου [ο δημο]ς ο αθηνα[ιων ο ε]ς σαμωι σ[τεφαν]ον χρυσο[υν αρι]στειον τ[ωι`

**Query:** `[α-ω]{6}κριτου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ανθεμοκριτου: 4/0 (3741, 4802, 32301, 234309); αριστοκριτου: 55/3 (254311, 254392, 344353); ελεστοκριτου: 1/0 (62834); ονειροκριτου: 2/0 (64550, 64551).
- **Evaluation:** Honorary Athenian decree in Samos; genitive Aristokritou fits but many alternatives and missing given name.

## CG016 — [PHI 241813](https://epigraphy.packhum.org/text/241813)
Phokis — Delphi

**Locus:** `[---]ου[---] [---]τολαου το[υ ---] [---του σ]ωσιπατρου επ[ι τοισδε απεδοτο φιλων ---] [--- τ]ω`

**Query:** `[α-ω]{3}τολαου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): κριτολαου: 59/24 (237976, 239635, 239764, 239988, 240006, 240062, 240068, 240092); πιστολαου: 2/2 (238413, 240844); πρατολαου: 8/0 (30444, 30832, 30858, 30887); πρωτολαου: 1/0 (80826).
- **Evaluation:** Manumission initial official names, genitive Kritolaou/Pistolaou both fit.

## CG017 — [PHI 239419](https://epigraphy.packhum.org/text/239419)
Phokis — Delphi — ca. 120 BC

**Locus:** `κατα τον νομον μνασιας τιμοκρατεος λιλαιευς. α ωνα παρα [τον α]ρχοντα [--]οξενον και εν τωι ιερωι του απολλωνος [του] πυθιου. μαρτυροι οι ιερεις του α`

**Query:** `[α-ω]{2}οξενον` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ηροξενον: 1/0 (173225); θεοξενον: 10/6 (238361, 239331, 239924, 239926, 240420, 240817); προξενον: 629/31 (238113, 238114, 238744, 238745, 238748, 239112, 239150, 239166).
- Adjacent-word test: `ηροξενον και`: 0 record(s); `θεοξενον και`: 0 record(s); `προξενον και`: 156 record(s) (e.g. 112, 179, 2247, 2324, 2582, 3128).
- **Evaluation:** παρα τον αρχοντα demands accusative male name, not προξενον title; Theoxenon plausible since independently attested archon, date remains critical.
- **Source recheck:** Live FD III 2:125 lines 1 and 10 preserve the same two missing letters before -oxenou/-oxenon; explicitly **archon of Lilaia**, not Delphi. Delphi Theoxenos (165 BCE) does not establish the Lilaia archon identity. No independent exact Lilaia eponym found.

## CG018 — [PHI 303225](https://epigraphy.packhum.org/text/303225)
Phokis — Delphi — 262/261 or 266/265 BC? — FD 3:4.357 — SEG 13.351; SEG 18.241

**Locus:** `ομνημονουντων αι[τ]ωλων μενεστα μαχωνος πετραι[ου νικ]ολαου νικανορος [--]ατινου βοιωτων ευωνδα ποιμε[νδα αθηναιων ευθυδικου ιστιαιεων αντι]φωντος δελ`

**Query:** `[α-ω]{2}ατινου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ερατινου: 1/0 (219469); κρατινου: 62/4 (238443, 240568, 241467, 303281); ρρατινου: 1/1 (242020).
- Adjacent-word test: `νικανορος ερατινου`: 0 record(s); `ερατινου βοιωτων`: 0 record(s); `νικανορος κρατινου`: 0 record(s); `κρατινου βοιωτων`: 0 record(s); `νικανορος ρρατινου`: 0 record(s); `ρρατινου βοιωτων`: 0 record(s).
- **Evaluation:** Aitolian hieromnemones list, father-name Kratinou likely; 240560 is parallel edition of this very document, not independent attestation.

## CG019 — [PHI 238455](https://epigraphy.packhum.org/text/238455)
Phokis — Delphi — stoich. 37? — 322 BC — FD 3:5.80

**Locus:** `υλαιαι ε]πι μεγακλεος ταλαντα δυ[ο μναι ------- στατη]ρες δεκα οβολος χαλκεο[-] [---------------- π]εντεδραχμα χρυσεα π [--------------- εν] μναις δε`

**Query:** `χαλκεο[α-ω]{1}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): χαλκεοι: 2/2 (238456, 238464); χαλκεον: 16/2 (238405, 240812); χαλκεος: 14/0 (29030, 166242, 167445, 281890); χαλκεου: 3/0 (190250, 283285, 284385).
- Adjacent-word test: `οβολος χαλκεοι`: 0 record(s); `οβολος χαλκεον`: 0 record(s); `οβολος χαλκεος`: 0 record(s); `οβολος χαλκεου`: 0 record(s).
- **Evaluation:** After οβολος singular masculine nominative, χαλκεος better than frequent accusative χαλκεον.

## CG020 — [PHI 240252](https://epigraphy.packhum.org/text/240252)
Phokis — Delphi — ca. 226 BC — SGDI 2568

**Locus:** `ου τιμοθεου φιλλ[εα] [αι]τωλιωνος αλεξανδρου πυρρινου σωτιωνος [----] [-]νιωνος λυσιμβου υβριστα [--]οκλεος χιων νικ[-----] δελφων μνασωνος βαβυλου. `

**Query:** `[α-ω]{1}νιωνος` (nominal width).
- No intact nominal-width token after stricter bracket filtering.
- **Evaluation:** Roster contains genitives. Partial -νιωνος not enough for identity; search separate patronymic after Hybristas.

## CG021 — [PHI 241609](https://epigraphy.packhum.org/text/241609)
Phokis — Delphi — ca. 150-140 BC

**Locus:** `καλλικρατης διοδωρου [------] και ιδιωται σωκλης τιμοκριτος χαριξενος [-----]μενεος βαβυλος ανδρομενεος [τιμ]οχαρης λυκος.`

**Query:** `[α-ω]{5}μενεος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αλεξιμενεος: 1/0 (32707); ανδρομενεος: 21/14 (238030, 239539, 239631, 241355, 241391, 241430, 241593, 241603); δεινομενεος: 8/1 (238366); ερητυμενεος: 1/1 (239335); καλλιμενεος: 3/1 (241266); πειθιμενεος: 2/2 (239855, 303272); πυλαιμενεος: 1/0 (12501); στησιμενεος: 15/15 (239472, 239536, 239544, 240985, 240989, 240996, 241004, 241030); ταυρομενεος: 1/0 (343382); χαιρομενεος: 1/0 (185568).
- Adjacent-word test: `χαριξενος αλεξιμενεος`: 0 record(s); `αλεξιμενεος βαβυλος`: 0 record(s); `χαριξενος ανδρομενεος`: 0 record(s); `ανδρομενεος βαβυλος`: 0 record(s); `χαριξενος δεινομενεος`: 0 record(s); `δεινομενεος βαβυλος`: 0 record(s); `χαριξενος ερητυμενεος`: 0 record(s); `ερητυμενεος βαβυλος`: 0 record(s); `χαριξενος καλλιμενεος`: 0 record(s); `καλλιμενεος βαβυλος`: 0 record(s); `χαριξενος πειθιμενεος`: 0 record(s); `πειθιμενεος βαβυλος`: 0 record(s); `χαριξενος πυλαιμενεος`: 0 record(s); `πυλαιμενεος βαβυλος`: 0 record(s); `χαριξενος στησιμενεος`: 0 record(s); `στησιμενεος βαβυλος`: 0 record(s); `χαριξενος ταυρομενεος`: 0 record(s); `ταυρομενεος βαβυλος`: 0 record(s); `χαριξενος χαιρομενεος`: 0 record(s); `χαιρομενεος βαβυλος`: 0 record(s).
- **Evaluation:** Harixenos father genitive; adjacent Babylos Andromeneos raises kinship possibility but cannot identify family.

## CG022 — [PHI 240579](https://epigraphy.packhum.org/text/240579)
Phokis — Delphi — 171 or 169 BC — SEG 31.542[a]; BE 1982.191 — Bosquet — BCH 105.407-416

**Locus:** `ιστασθαι περι δε αυτων τ[---] [------ -] ημετερωι και [---] του δημου πυλαι[---].`

**Query:** `πυλαι[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): πυλαιαις: 2/2 (238359, 240816); πυλαισιν: 1/0 (243849).
- Adjacent-word test: `δημου πυλαιαις`: 0 record(s); `δημου πυλαισιν`: 0 record(s).
- **Evaluation:** After demou, Pylai- likely relates Amphictyonic meeting or community; forms not distinguished.

## CG023 — [PHI 240626](https://epigraphy.packhum.org/text/240626)
Phokis — Delphi — 2nd c. BC — SGDI 2660

**Locus:** ` ταλ]λα οσ[α και τοις αλλοις] [προξενοις και ε]υεργεται[ς της πολιος] [------]ιππωι εσχατιωνος κε[ιωι] [δελφοι εδ]ωκαν αυτωι και εκγον[οις προξενιαν προμ`

**Query:** `[α-ω]{6}ιππωι` (nominal width).
- Exact shape hits (global / regional record count; example IDs): κρατησιππωι: 2/0 (207552, 283107); ποσειδιππωι: 1/1 (239820).
- Adjacent-word test: `κρατησιππωι εσχατιωνος`: 0 record(s); `ποσειδιππωι εσχατιωνος`: 0 record(s).
- **Evaluation:** Dative name before Eschationos Keios. Poseidippos has local match, Kratesippos globally; PNAW retains [-]ippos and no confirmed identity.
- **Source recheck:** Live FD III 4:402 V.1 uses six unmeasured dashes, not six dots. Oxford [PNAW](https://proxenies.csad.ox.ac.uk/representatives/search/n/N/V1-55655/N/V1-7826/limit%3A100/page%3A2/sort%3AProxenosCity.title/direction%3Aasc) keeps [-]ippos. No known complete Eschationos pair recovered.

## CG024 — [PHI 239818](https://epigraphy.packhum.org/text/239818)
Phokis — Delphi — ca. 262 BC — SGDI 2523

**Locus:** `λο[υ] [επειδη -----]γ-λ οδαρος και [---]τελης θεοτελεος και [---]λιος λ[--]νιδα και [-]υ[--]ων κλεομαχου και νικοδα[μος -]λαιδα και λλ[---]μενικ[-]σγ`

**Query:** `λ[α-ω]{2}νιδα` (nominal width).
- Exact shape hits (global / regional record count; example IDs): λεονιδα: 1/0 (276263); λεωνιδα: 29/4 (238150, 238151, 238712, 239335).
- Adjacent-word test: `λεονιδα και`: 0 record(s); `λεωνιδα και`: 3 record(s) (e.g. 150228, 239335, 349646).
- **Evaluation:** Leonidas genitive Doric plausible after missing male name, Leonidas spelling variant possible.

## CG025 — [PHI 240356](https://epigraphy.packhum.org/text/240356)
Phokis — Delphi — 4th c. BC

**Locus:** `-- κ]αλλιχορο[ς ---] [---]ον καλλικ[---] [---]ρας βασιλ[---] [-- κ]αι εκγον[---].`

**Query:** `εκγον[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): εκγονιου: 1/0 (345019); εκγονιων: 2/0 (259594, 345238); εκγονοις: 781/382 (237973, 238083, 238099, 238111, 238124, 238130, 238139, 238164); εκγονονς: 1/0 (200649); εκγονους: 387/21 (238629, 238670, 238671, 238744, 238745, 238748, 239128, 239172).
- **Evaluation:** Descendants phrase; accusative ekgonous or dative ekgonois depends on lost governing verb.

## CG026 — [PHI 239898](https://epigraphy.packhum.org/text/239898)
Phokis — Delphi — 1st/2nd c. AD?

**Locus:** `πολ[---] κανονχρο[-----------] [----] εινδια[------]σ[--------------] [---]αυτον προμ[α]ντειαν [ενκτησιν γας και] [οι]κιας και οσα [τ]οις χρησ[τοις αν`

**Query:** `[α-ω]{3}αυτον` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ακλαυτον: 2/0 (168354, 188881); αυσαυτον: 8/6 (241223, 241233, 241239, 241484, 241614, 242027); αυταυτον: 1/0 (27633); ενιαυτον: 543/8 (239353, 239367, 241286, 241614, 242027, 242032, 242069, 242070); τοιαυτον: 1/0 (264114).
- **Evaluation:** Chronological or honorific formula; ενιαυτον and local αυσαυτον both fit text fragment; no conclusion.

## CG027 — [PHI 303269](https://epigraphy.packhum.org/text/303269)
Phokis — Delphi — 213-208 BC — FD 3:4.128

**Locus:** `[αγω]νοθετουντος δε[---]του του [δαμ]οσθενεος αιτωλου [εκ -----]ς ιερο[μνη]μονουντων αιτωλων γλαυ`

**Query:** `δε[α-ω]{3}του` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δεβελτου: 1/0 (170339); δελιωτου: 1/0 (276034); δερκετου: 2/0 (3846, 7841); δεςποτου: 1/0 (175841); δεσποτου: 75/1 (237919); δεψιστου: 1/0 (220733).
- Adjacent-word test: `δεβελτου του`: 0 record(s); `δελιωτου του`: 0 record(s); `δερκετου του`: 0 record(s); `δεςποτου του`: 0 record(s); `δεσποτου του`: 0 record(s); `δεψιστου του`: 0 record(s).
- **Evaluation:** Agonothete genitive, father Damosthenes and Aitolian origin provide test; 240257 duplicates same text.

## CG028 — [PHI 238306](https://epigraphy.packhum.org/text/238306)
Phokis — Delphi — SEG 41.514 — Bousquet

**Locus:** `[--]φρονα ισιον.`

**Query:** `[α-ω]{2}φρονα` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ευφρονα: 3/0 (146688, 177754, 266944); σωφρονα: 79/9 (239609, 239960, 240766, 240937, 241003, 241224, 241460, 241638).
- Adjacent-word test: `ευφρονα ισιον`: 0 record(s); `σωφρονα ισιον`: 0 record(s).
- **Evaluation:** Accusative name Sophrona or Euph rona; Ision next may indicate dedication but article unknown.

## CG029 — [PHI 238042](https://epigraphy.packhum.org/text/238042)
Phokis — Delphi — stoich.? — 350-300 BC — Daux

**Locus:** `---]ντι [------] αθαναιω[ι] [----- τ]οις αμφικ[τυ-----]σιν [------]τι χαιρι[------] τωι ιερω[ι] [------] ος κα[-] [------τ]ου ιερο[υ] [-------]ντ[--].`

**Query:** `χαιρι[α-ω]{6}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): χαιριγενεος: 2/1 (240156); χαιριγενους: 3/0 (3414, 295076, 344037); χαιριμενους: 4/0 (3926, 4621, 5079, 230914); χαιριππιδαν: 2/0 (75890, 343903); χαιριππιδης: 2/0 (78226, 80830); χαιριππιδος: 1/0 (189878); χαιριωνιδης: 4/0 (2555, 180481, 237840, 347195).
- Adjacent-word test: `χαιριγενεος τωι`: 0 record(s); `χαιριγενους τωι`: 0 record(s); `χαιριμενους τωι`: 0 record(s); `χαιριππιδαν τωι`: 0 record(s); `χαιριππιδης τωι`: 0 record(s); `χαιριππιδος τωι`: 0 record(s); `χαιριωνιδης τωι`: 0 record(s).
- **Evaluation:** Potential name or civic honorific form; genitive Chairigeneos not automatically compatible with surrounding dative words.

## CG030 — [PHI 240971](https://epigraphy.packhum.org/text/240971)
Phokis — Delphi — 2nd c. BC — SEG 33.428 — Mulliez — BCH 107.1983.434-437,2

**Locus:** `τυρ[οι οι τε ιε]ρει[ς του] απολλ[ωνος ---- και ο νεωκορος] ατει-σιδας πα[---]τος 0[--------------] πατρων θρασε[α ----].`

**Query:** `πα[α-ω]{3}τος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): παθαντος: 1/0 (222760); παθοντος: 6/2 (239600, 241457); παναιτος: 2/2 (238477, 240891); παπουτος: 1/0 (222159); παροντος: 75/8 (239265, 239765, 240530, 241039, 241055, 241522, 241592, 241727); πατουτος: 1/0 (216587); πατσητος: 2/0 (217748, 228036).
- **Evaluation:** Witness/neokoros list after At eisidas; likely father-name Panaitos rather than participle παροντος but missing punctuation and case uncertain.

## CG031 — [PHI 238476](https://epigraphy.packhum.org/text/238476)
Phokis — Delphi — 3rd c. BC

**Locus:** `δικ[----] αιτω[λων --] μυνν[ιων --] ιωνων [--] τιμαν[---] δελφω[ν --].`

**Query:** `τιμαν[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): τιμανδρα: 2/1 (239943); τιμανδρε: 1/0 (31693); τιμανδρο: 1/0 (3834); τιμανδρω: 1/0 (324491); τιμανθει: 2/0 (80122, 322841); τιμανθην: 2/0 (230797, 284198); τιμανθης: 9/0 (28592, 63874, 63885, 79500); τιμανθος: 1/0 (108); τιμανθου: 8/0 (3751, 62647, 62681, 63867).
- **Evaluation:** Regional roster after Ionians, Timanthes or Timandras options; name case depends on lost inflection.

## CG032 — [PHI 238334](https://epigraphy.packhum.org/text/238334)
Phokis — Delphi — 357 BC? — FD 3:5.5; SIG(3) 240F

**Locus:** `ε[πιδαυριου] αριστοδαμου [--------]. φλειησιοι δρ[αχμας ------] ηνικε πασικ[----]. κορινθιοι [δραχμας χιλιας] τετρακο[σιας ------] εξ [ηνικε -------] [`

**Query:** `πασικ[α-ω]{4}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): πασικαιου: 1/0 (215970); πασικλεει: 1/0 (62525); πασικλεης: 1/0 (230798); πασικλεια: 3/0 (146074, 326534, 344015); πασικλειν: 1/0 (146688); πασικλεος: 7/1 (239636); πασικλευς: 3/0 (246420, 262337, 282988); πασικρατα: 6/0 (138248, 138249, 207810, 296090); πασικρατη: 7/0 (183004, 183479, 266533, 266646); πασικριτα: 2/0 (145717, 314416).
- Adjacent-word test: `ηνικε πασικαιου`: 0 record(s); `ηνικε πασικλεει`: 0 record(s); `ηνικε πασικλεης`: 0 record(s); `ηνικε πασικλεια`: 0 record(s); `ηνικε πασικλειν`: 0 record(s); `ηνικε πασικλεος`: 0 record(s); `ηνικε πασικλευς`: 0 record(s); `ηνικε πασικρατα`: 0 record(s); `ηνικε πασικρατη`: 0 record(s); `ηνικε πασικριτα`: 0 record(s).
- **Evaluation:** Account after ηνικε requires nominative agent, Pasiklees nominative rather than more frequent genitive Pasikleos. Compare older account edition before claiming.

## CG033 — [PHI 303187](https://epigraphy.packhum.org/text/303187)
Phokis — Delphi — 4th c. BC — IG II² 1127

**Locus:** `[------]0[---] -- -- [----- εκ]αστα [------] τοις αμ[------]σι η το ι[ερον κατ τος νομος] η τα γεγρ[αμμενα τοι]ς αμφικτ[ιοσιν ------`

**Query:** `αμ[α-ω]{6}σι` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αμβροσιησι: 1/0 (255183); αμυζονευσι: 1/0 (256823); αμφικτιοσι: 7/7 (239355, 239436, 241821, 303197, 303253, 303300, 303323); αμφικτυοσι: 16/14 (240568, 240571, 241982, 241983, 241984, 241985, 241986, 303231).
- Adjacent-word test: `τοις αμβροσιησι`: 0 record(s); `τοις αμυζονευσι`: 0 record(s); `τοις αμφικτιοσι`: 4 record(s) (e.g. 239436, 241821, 303253, 303323); `τοις αμφικτυοσι`: 14 record(s) (e.g. 240568, 240571, 241982, 241983, 241984, 241985).
- **Evaluation:** Same text later retains αμφικτ[ιοσιν], hence earlier dative likely Amphiktyosi/Amphiktiosi; spelling unresolved.

## CG034 — [PHI 145939](https://epigraphy.packhum.org/text/145939)
Boiotia — Thebai — Rom. Imp. period

**Locus:** `ργειν] [τ]ην δημοσ[ιαν και την] ιεραν γην [ποπ]λιος αι[λιο]ς ιασι[--] [--]μοκριτος ροξενιδου [αρι]στο[κ]λης φιλλ[ε]ου [--] - ος μν[ασ]ικλεους [πρ]οκλειδ`

**Query:** `[α-ω]{2}μοκριτος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δαμοκριτος: 50/13 (145232, 145922, 146323, 146329, 146339, 180228, 314982, 314993); δεμοκριτος: 2/0 (80247, 80248); δημοκριτος: 27/1 (315012); ερμοκριτος: 2/0 (80285, 284866); τεμοκριτος: 1/0 (241024); τιμοκριτος: 148/3 (145928, 146325, 146696).
- Adjacent-word test: `δαμοκριτος ροξενιδου`: 0 record(s); `δεμοκριτος ροξενιδου`: 0 record(s); `δημοκριτος ροξενιδου`: 0 record(s); `ερμοκριτος ροξενιδου`: 0 record(s); `τεμοκριτος ροξενιδου`: 0 record(s); `τιμοκριτος ροξενιδου`: 0 record(s).
- **Evaluation:** Male personal name before Roxenidou, local Damokritos/T imokritos both valid.

## CG035 — [PHI 180603](https://epigraphy.packhum.org/text/180603)
Boiotia — Oropos (Skala) — Amphiareion — ca. 240-180 BC — IG VII 403 + 498 + 501 — Petrakos, Epigraphika tou Oropou (1980) 25, 10 — SEG 31.452

**Locus:** `[επικρα]της αρχιπ[που] [----]οκριτος νικομ[αχου] [----]οστρατος [----] [-----]το[------] [------------].`

**Query:** `[α-ω]{4}οστρατος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αγαθοστρατος: 8/0 (7723, 11798, 75847, 78649); βουλοστρατος: 4/0 (3133, 230664, 231008, 347527); δεινοστρατος: 7/0 (4558, 10168, 79467, 138581); ερατοστρατος: 3/0 (3977, 230915, 230932); νεικοστρατος: 39/2 (145887, 146814); τειμοστρατος: 1/0 (76171); φειδοστρατος: 7/0 (4737, 8825, 190745, 230960); χαρμοστρατος: 1/0 (347608); χρυσοστρατος: 4/0 (138581, 193322, 262176, 282943).
- **Evaluation:** Name list nominative, Neikostratos local spelling one candidate; Deino/A gatho alternatives outside region.

## CG036 — [PHI 315003](https://epigraphy.packhum.org/text/315003)
Boiotia — Thespiai — 2nd c. BC — ArchEph (1936) Chr., 33, 200 — BCH 82 (1958) 165, 17 — SEG 22.392

**Locus:** `νους] παραμονος παραμονου διοκλης καλλια εισ[ι---] καλλικλης ευημερου [----]οστρατου διονυσιο[ς ---].`

**Query:** `[α-ω]{4}οστρατου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αγαθοστρατου: 10/0 (4339, 7723, 64024, 75847); δεινοστρατου: 2/0 (4161, 190745); κλαιοστρατου: 1/0 (195659); κληνοστρατου: 8/0 (138581, 140113, 222338, 308701); νεικοστρατου: 53/2 (145160, 146322); νειλοστρατου: 1/0 (247056); πειθοστρατου: 1/0 (192142); τειμοστρατου: 1/0 (192282); φειδοστρατου: 11/0 (3926, 5109, 28505, 192144); χρυσοστρατου: 6/0 (190688, 193309, 193313, 193315).
- Adjacent-word test: `ευημερου αγαθοστρατου`: 0 record(s); `ευημερου δεινοστρατου`: 0 record(s); `ευημερου κλαιοστρατου`: 0 record(s); `ευημερου κληνοστρατου`: 0 record(s); `ευημερου νεικοστρατου`: 0 record(s); `ευημερου νειλοστρατου`: 0 record(s); `ευημερου πειθοστρατου`: 0 record(s); `ευημερου τειμοστρατου`: 0 record(s); `ευημερου φειδοστρατου`: 0 record(s); `ευημερου χρυσοστρατου`: 0 record(s).
- **Evaluation:** Genitive father before Dionysios; Neikostratou local and other genitives plausible.

## CG037 — [PHI 146342](https://epigraphy.packhum.org/text/146342)
Boiotia — Hyettos — undated

**Locus:** `εμ πελτο[φορας -- επ]αμινωνδαο ξενοκρα[τεις --- σω]σικλεις σωσικλειος [------]κρατιος βιοττεις με[-- --- λ]ευκιναο σωκρα[τεις] [--- καφισ]οδωρος πολιου[ρει`

**Query:** `[α-ω]{6}κρατιος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αριστοκρατιος: 2/2 (146300, 146323).
- Adjacent-word test: `σωσικλειος αριστοκρατιος`: 0 record(s); `αριστοκρατιος βιοττεις`: 0 record(s).
- **Evaluation:** Hyettos service roster, Aristokratios genitive after Sosikleis? Previous father Sosikleios already complete, so name might not be intact despite apparent width.

## CG038 — [PHI 314973](https://epigraphy.packhum.org/text/314973)
Boiotia — Thespiai — end 3rd c. BC — IG VII 1750

**Locus:** `εγραψαντο α[πειλθειοντες ες των] [εφειβω]ν εν τα ταγματα λεον[-- - -] [-]αματριω ευαρχος δαματρ[ιω - - -] [- -]ων αντιωνος σωτηρος λεον[-- - -] [---] `

**Query:** `[α-ω]{1}αματριω` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δαματριω: 42/29 (143982, 143984, 143990, 143996, 144001, 144002, 145221, 146224).
- Adjacent-word test: `δαματριω ευαρχος`: 0 record(s).
- **Evaluation:** Patronymic Damatriō fits and following same stone Euarchos Damatriō supports dialect, not individual identity.

## CG039 — [PHI 146797](https://epigraphy.packhum.org/text/146797)
Boiotia — Orchomenos — undated

**Locus:** `[--]οκλιδας [--]ικλια.`

**Query:** `[α-ω]{2}οκλιδας` (nominal width).
- Exact shape hits (global / regional record count; example IDs): διοκλιδας: 1/1 (144401); θεοκλιδας: 2/1 (314966).
- **Evaluation:** Nominative Dioklidas/Theoklidas both fit, next name damaged.

## CG040 — [PHI 145920](https://epigraphy.packhum.org/text/145920)
Boiotia — Thebai — shortly bef. 350 BC

**Locus:** ` αριστηχμο[ς] [-----------]ος πτοιλλε επιστ[-] [--- --------] χαριδας αριστογ[--] [--- ---------] υπατοδορος 0[-] [---- --------- καλ]λιστον[ικιος ----`

**Query:** `αριστογ[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αριστογεν: 1/0 (3851).
- Adjacent-word test: `χαριδας αριστογεν`: 0 record(s).
- **Evaluation:** Genitive patronymic following Charidas may continue beyond dash gap; no full word assumption.

## CG041 — [PHI 326748](https://epigraphy.packhum.org/text/326748)
Boiotia — Tanagra — 6th/5th c. BC — BCH 84 (1960) 592, 7

**Locus:** `αθανοδο[--].`

**Query:** `αθανοδο[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αθανοδορο: 1/0 (214436); αθανοδοτα: 1/1 (144223); αθανοδοτω: 1/1 (143996).
- **Evaluation:** Bare name Athanodoto/Athanodoros stem; inscription terminal damage lacks case.

## CG042 — [PHI 180924](https://epigraphy.packhum.org/text/180924)
Boiotia — Oropos (Skala) — undated — IG VII 459

**Locus:** `[--]στοκλης.`

**Query:** `[α-ω]{2}στοκλης` (nominal width).
- Exact shape hits (global / regional record count; example IDs): μαστοκλης: 1/0 (199827); πιστοκλης: 6/1 (328865).
- **Evaluation:** Pistokles and Mastokles candidates; no additional context on damaged object.

## CG043 — [PHI 329014](https://epigraphy.packhum.org/text/329014)
Boiotia — Thespiai — ca. 250-200 BC (Vottéro) — IG VII 2066

**Locus:** `παραμον[-] χρη[στ-] [χαιρε].`

**Query:** `παραμον[α-ω]{1}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): παραμονα: 46/12 (145038, 145104, 145105, 145557, 146675, 146848, 314318, 327121); παραμονε: 12/9 (145558, 145890, 146370, 146516, 146517, 146778, 327300, 327320); παραμονη: 20/1 (326901); παραμονο: 1/0 (152683); παραμονω: 30/10 (145108, 145237, 145623, 145650, 314986, 314987, 327300, 328228).
- **Evaluation:** Grave formula χρηστ- χαιρε requires vocative; Παραμονε if masculine, Παραμονα if feminine. 145555 duplicate.

## CG044 — [PHI 147069](https://epigraphy.packhum.org/text/147069)
Boiotia — Plataiai — undated

**Locus:** `οκιμιος [-- παιδας ι]σθμικους δολιχο[ν] παρθενο[----] ηα περι[---] τ[----] [---]ου [----] λυσι[-----].`

**Query:** `παρθενο[α-ω]{4}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): παρθενοισιν: 2/0 (188790, 314419); παρθενοκλης: 13/3 (145936, 145938, 180616); παρθενοπαιω: 4/0 (187927, 200821, 280444, 282262); παρθενοπεος: 1/0 (280808).
- **Evaluation:** Victors list likely personal name Parthenokles, not the common noun about maidens; no matching patronymic.

## CG045 — [PHI 145228](https://epigraphy.packhum.org/text/145228)
Boiotia — Thespiai — mid-3rd/2nd c. BC

**Locus:** `--] [-- --]ριτος αμφικλειος φιλ[----] [---] ιππω[ν] σωστρατω σω[----] [----]ικλειος λλ [--]ς ξα[νθ--] [-----] ι ιιι[-----] [---] [-------] [---------] [-`

**Query:** `[α-ω]{4}ικλειος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αγασικλειος: 2/1 (146579); θερσικλειος: 1/0 (238481); καλλικλειος: 8/8 (146325, 146331, 146336, 314372, 326643, 326924, 326929, 328842); μαντικλειος: 2/0 (148098, 193678); μνασικλειος: 8/8 (146297, 146300, 146302, 146724, 146902, 147679, 314392, 327258); πραξικλειος: 1/0 (75480).
- **Evaluation:** Genitive list: Mnasikleios and Kallikleios local equal-frequency, no unique reading.

## CG046 — [PHI 144999](https://epigraphy.packhum.org/text/144999)
Boiotia — Tanagra — undated

**Locus:** `[--]κρατεις.`

**Query:** `[α-ω]{2}κρατεις` (nominal width).
- Exact shape hits (global / regional record count; example IDs): εγκρατεις: 2/0 (254182, 343772); λακρατεις: 1/1 (327407); σωκρατεις: 14/14 (144889, 146215, 146229, 146332, 146339, 146690, 146697, 147755).
- **Evaluation:** Boeotian name Sokrateis preferred to enkrateis adjective, but bare fragment.

## CG047 — [PHI 315052](https://epigraphy.packhum.org/text/315052)
Boiotia — Thespiai — ca. 150-160 AD — BCH 19 (1895) 341,16 & 373,24 + Laographia 7.1923.177,1 — SEG 3.334, 54.522

**Locus:** `τος ο και νεικανωρ κωος ποιητης εις μουσας [ζω]σιμος τρυφωνος αργειος [--]μοφανης βρο[μι]ου θε[σ]πιευς [ραψωδ]ος [-----]νου υπαταιος [πυθα]υλης [------`

**Query:** `[α-ω]{2}μοφανης` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αμμοφανης: 2/0 (216904, 227906); δαμοφανης: 21/0 (28532, 28533, 238359, 239633); δεμοφανης: 2/0 (195322, 318645); δημοφανης: 20/1 (180539); ερμοφανης: 3/0 (79472, 228737, 288053); σαμοφανης: 1/0 (28502); τιμοφανης: 7/0 (10699, 77832, 251642, 254228).
- Adjacent-word test: `αργειος αμμοφανης`: 0 record(s); `αργειος δαμοφανης`: 0 record(s); `αργειος δεμοφανης`: 0 record(s); `αργειος δημοφανης`: 0 record(s); `αργειος ερμοφανης`: 0 record(s); `αργειος σαμοφανης`: 0 record(s); `αργειος τιμοφανης`: 0 record(s).
- **Evaluation:** Ethnic Thespieus masculine nominative, Damophanes/Demophanes/Timophanes all plausible; father Bromios key.

## CG048 — [PHI 145230](https://epigraphy.packhum.org/text/145230)
Boiotia — Thespiai — mid-3rd/2nd c. BC

**Locus:** `αριστοκριτο[ς -]λ[-]ιω απολ[λ]οδ[ωρος] [-- πρ]ατιας αριστωνος πραξιων καλλιππ[----] [---]τος τελεσιαο χαιρεας ιονουσιω [-----] [--]εις διωνος αριστων θει`

**Query:** `καλλιππ[α-ω]{4}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): καλλιππιανη: 3/0 (281114, 281115, 345434); καλλιππιδαι: 2/0 (28471, 335345); καλλιππιδαν: 1/1 (327040); καλλιππιδας: 8/2 (146931, 327498); καλλιππιδες: 1/0 (486); καλλιππιδην: 2/0 (3777, 291040); καλλιππιδης: 7/0 (12515, 78680, 80826, 153120); καλλιππιδου: 10/0 (8029, 80669, 80826, 183873); καλλιππωνος: 1/1 (146301).
- Adjacent-word test: `πραξιων καλλιππιανη`: 0 record(s); `πραξιων καλλιππιδαι`: 0 record(s); `πραξιων καλλιππιδαν`: 0 record(s); `πραξιων καλλιππιδας`: 0 record(s); `πραξιων καλλιππιδες`: 0 record(s); `πραξιων καλλιππιδην`: 0 record(s); `πραξιων καλλιππιδης`: 0 record(s); `πραξιων καλλιππιδου`: 0 record(s); `πραξιων καλλιππωνος`: 0 record(s).
- **Evaluation:** After Praxion father genitive, Kallipponos possible vs nominative Kallippidas; length drops if genitive Kallippidou.

## CG049 — [PHI 326918](https://epigraphy.packhum.org/text/326918)
Boiotia — Hyettos (Ag. Athanasios) — ca. 205-200 BC — IG VII 2812 — R. Étienne - D. Knoepfler, Hyettos de Béotie (1976) 87, 3

**Locus:** `ρας μνασινος πολιο[υ]κλειος καφισιων αριστογιτονος αριστιων θιοφανιος ι[--]κλεις αντανδριδαο πιθ[ι]ουλλος δωροθιω ειροδαμος ειροδαμω πασωνδας πουθοδωρ`

**Query:** `ι[α-ω]{2}κλεις` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ιμοκλεις: 2/2 (145958, 327258).
- Adjacent-word test: `θιοφανιος ιμοκλεις`: 0 record(s); `ιμοκλεις αντανδριδαο`: 0 record(s).
- **Evaluation:** Hyettos military roster nominative dialect -kleis; Imokleis lexical hit. Only published name parallels, not identification.
- **Source recheck:** Live SEG26.504 has uncertain Ι̣ and Κ̣ and 2–3 letters. The two exact index hits are both editions of IG VII 2463, actually [Τ]ιμοκλεῖς with supplied T lost by dataset normalization; not evidence for independent Imokleis. Three-letter alternatives Iarokleis and Ippokleis occur. Older IG VII 2812 (PHI146326) reads different name entirely, Hermaiondas. Reject exact-width singleton.

## CG050 — [PHI 145233](https://epigraphy.packhum.org/text/145233)
Boiotia — Thespiai — undated

**Locus:** `[----] φι[-- ονασ]ικρατεος κ[--] [-- ο]νασικρατεος αριστοβιος καβωιαο [--]ικλεις μειλοτιμω απελλεας ευνικω [κα]λλιξενος τενωνος επιτελεις δαμοσθε[ν]εο`

**Query:** `[α-ω]{2}ικλεις` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αρικλεις: 1/1 (314969); υψικλεις: 1/0 (264977).
- Adjacent-word test: `καβωιαο αρικλεις`: 0 record(s); `αρικλεις μειλοτιμω`: 0 record(s); `καβωιαο υψικλεις`: 0 record(s); `υψικλεις μειλοτιμω`: 0 record(s).
- **Evaluation:** Nominative before Meilotimo genitive; Arikleis and Hypsikleis alternatives.

## CG051 — [PHI 327005](https://epigraphy.packhum.org/text/327005)
Boiotia — Orchomenos (Skripou) — undated — Chiron 6 (1976) 32, 28 — P. Roesch, Teiresias. App., Epigr. (1977) 23, 51

**Locus:** `[-----] [-----] [----]αμων 0[----] [---α]ο ασωποκ[---] [----]λος κλει[---].`

**Query:** `ασωποκ[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ασωποκλει: 1/0 (42818); ασωποκλης: 4/1 (146141).
- **Evaluation:** Asopokles fits but remaining phrase too broken for case; not unique name identity.

## CG052 — [PHI 180374](https://epigraphy.packhum.org/text/180374)
Boiotia — Oropos (Skala) — Amphiareion — ca. 240-180 BC — IG VII 284

**Locus:** `λουσιν τηι πολει ωρωπιων δεδοχθαι τωι δημωι [αλεξινο]ν και στιβανδρον θε[--]ωρου καρυστιους προξενους ειναι αυτους και εκγονους [τη]ς πολεως ωρωπιων κ`

**Query:** `θε[α-ω]{2}ωρου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): θεοδωρου: 638/16 (146322, 146689, 146715, 146742, 146891, 146903, 147654, 147671); θευδωρου: 121/0 (28318, 28525, 42414, 42423); θεωδωρου: 15/0 (151596, 166247, 171080, 219211).
- Adjacent-word test: `στιβανδρον θεοδωρου`: 0 record(s); `θεοδωρου καρυστιους`: 0 record(s); `στιβανδρον θευδωρου`: 0 record(s); `θευδωρου καρυστιους`: 0 record(s); `στιβανδρον θεωδωρου`: 0 record(s); `θεωδωρου καρυστιους`: 0 record(s).
- **Evaluation:** Karystian father of Stibandros: Oxford PNAW I.Oropos 189 gives Theōros, not frequent Theodoros. Length-only search fails; check newer Petrakos edition and independent IG XII Suppl.127.
- **Source recheck:** [PNAW I.Oropos 189](https://proxenies.csad.ox.ac.uk/representatives/search/V1-7826/NA/N/n/a/63193/V3b-43035/V3b-43035/V1-55655/limit%3A100/page%3A18/sort%3AProxenosCity.title/direction%3Aasc) gives Theōros, which cannot be generated by filling the two-dash lacuna as two characters. Illustration of why dash counts not measured.

## CG053 — [PHI 144015](https://epigraphy.packhum.org/text/144015)
Boiotia — Tanagra — 4th/3rd c. BC

**Locus:** `[--]κος αργιω[νιος] [--]λιαδας κοιραταδαο [ξε]νοκλιδας ανδρομαχιος διοτιμος διοδωριος αγιας διοδωριο`

**Query:** `[α-ω]{2}λιαδας` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δαλιαδας: 4/2 (144016, 144064); πηλιαδας: 2/0 (6763, 292008); φαλιαδας: 1/0 (297540); χιλιαδας: 4/0 (153445, 200623, 201342, 257592).
- Adjacent-word test: `δαλιαδας κοιραταδαο`: 0 record(s); `πηλιαδας κοιραταδαο`: 0 record(s); `φαλιαδας κοιραταδαο`: 0 record(s); `χιλιαδας κοιραταδαο`: 0 record(s).
- **Evaluation:** Name before Koiratadao father; Daliadas best local morphology, Pel iadas also possible.

## CG054 — [PHI 327548](https://epigraphy.packhum.org/text/327548)
Boiotia — Orchomenos (Skripou) — ca. 250-225 BC — SEG 30.450B, ll. 1-4, 14 — J.M. Fossey, Epigraphica Boeotica I (1991) 78, VII

**Locus:** `[--]ν πραξι[-------------] [--]ινωνος ξενων θιο[---------] [----]ο δαματριχος επικρατιδα[ο] [----]δων-α---α`

**Query:** `[α-ω]{2}ινωνος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δεινωνος: 35/0 (9686, 31925, 32330, 43046); θοινωνος: 6/3 (146234, 146906, 314364); κοινωνος: 2/0 (272857, 349481); κρινωνος: 6/1 (327407); ξεινωνος: 2/0 (148157, 243040).
- Adjacent-word test: `δεινωνος ξενων`: 0 record(s); `θοινωνος ξενων`: 0 record(s); `κοινωνος ξενων`: 0 record(s); `κρινωνος ξενων`: 0 record(s); `ξεινωνος ξενων`: 0 record(s).
- **Evaluation:** Krinonos or Thoinonos father-name, fragment no secure immediate given name.

## CG055 — [PHI 327139](https://epigraphy.packhum.org/text/327139)
Boiotia — Akraiphia — Ptoion: Sanct. of Apollo Ptoios (Perdikovrysi) — 4th c. BC? — BCH 104 (1980) 79, 16

**Locus:** `αθανοδ[---] απολλων[ι].`

**Query:** `αθανοδ[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αθανοδορο: 1/0 (214436); αθανοδοτα: 1/1 (144223); αθανοδοτω: 1/1 (143996); αθανοδωρα: 7/7 (144224, 146390, 146421, 146600, 314289, 327270, 328564); αθανοδωρω: 22/20 (145221, 145911, 146224, 146225, 146302, 146334, 146341, 146581).
- **Evaluation:** Dedication to Apollo; Athanodora likely nominative feminine versus Athanodoro genitive; verb missing.

## CG056 — [PHI 314991](https://epigraphy.packhum.org/text/314991)
Boiotia — Thespiai — 2nd/1st c. BC — BCH 70 (1946) 483,12

**Locus:** `οντος αλεξανδρου δαμων κλεαινετου αριστων κλεαινετου κρατεισ[ι]κριτος [-]ιμωνος [το]υ ομολω[ιχου] σιμιας ιερωνος καρπος αριστωνος σωσικρατης φιλοξενο`

**Query:** `[α-ω]{1}ιμωνος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): γιμωνος: 1/0 (167918); διμωνος: 1/0 (80642); ειμωνος: 2/0 (140986, 301256); κιμωνος: 12/1 (180539); μιμωνος: 1/0 (78177); σιμωνος: 114/11 (145877, 146324, 146325, 146328, 146333, 146336, 314968, 326916); τιμωνος: 156/30 (143695, 144001, 144002, 145232, 145240, 146326, 146331, 146332); χιμωνος: 1/0 (217963).
- **Evaluation:** Father-name after Krateisikritos, then του Omoloichou grandfather. Timonos/Simonos both fit.

## CG057 — [PHI 329273](https://epigraphy.packhum.org/text/329273)
Boiotia — Thespiai or Plataiai? [found at Thebes] — ca. 245-230 BC — cf. R. Étienne - D. Knoepfler, Hyettos de Béotie (1976) 283-284, with n. 51 (prov.)

**Locus:** `ισκω απε[γρ]αψανθο ικατι ετεες [----]χος αγαμεδεος [----]εγει ιππαρχω [----]γενεις στεφαν[ω] [----]γων υπατιαο [----κ]ρατεις τελεσωνο[ς] [------] πιθωνδ`

**Query:** `[α-ω]{4}γενεις` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αντιγενεις: 19/15 (145923, 146228, 146294, 146295, 146346, 146687, 146696, 146697); ενδογενεις: 6/0 (239420, 239472, 240747, 241348); επειγενεις: 1/0 (276179); ερμογενεις: 2/1 (314970); κλεογενεις: 2/0 (148098, 193678); οικογενεις: 7/0 (43495, 240992, 241225, 241297); πεδαγενεις: 1/1 (314971); περιγενεις: 1/1 (146713); τιμογενεις: 1/1 (146337).
- Adjacent-word test: `ιππαρχω αντιγενεις`: 0 record(s); `ιππαρχω ενδογενεις`: 0 record(s); `ιππαρχω επειγενεις`: 0 record(s); `ιππαρχω ερμογενεις`: 0 record(s); `ιππαρχω κλεογενεις`: 0 record(s); `ιππαρχω οικογενεις`: 0 record(s); `ιππαρχω πεδαγενεις`: 0 record(s); `ιππαρχω περιγενεις`: 0 record(s); `ιππαρχω τιμογενεις`: 0 record(s).
- **Evaluation:** Ephebe list male nominative next father Stephano, Antigeneis and Timogeneis plausible.

## CG058 — [PHI 146586](https://epigraphy.packhum.org/text/146586)
Boiotia — Lebadeia — undated

**Locus:** `[--- διδυ]μμωνο[ς ----] [--- ευπ]ολεμο[υ ----] [-----]οδοτου [-----] [-----]ναο[------] [-----]ρι[-]θο[-----] [-----]κ[--------] [`

**Query:** `[α-ω]{5}οδοτου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αμμωνοδοτου: 1/0 (140734); απολλοδοτου: 104/5 (146715, 180511, 180512, 315022, 315039); δικαιοδοτου: 5/0 (259566, 284397, 284458, 284482); καρνεοδοτου: 2/0 (220852, 268504); κηφισοδοτου: 19/0 (3851, 3926, 4161, 9242); κλειτοδοτου: 1/0 (65089); πλουτοδοτου: 2/0 (143345, 330264); χρησμοδοτου: 1/0 (272540); χριστοδοτου: 1/0 (151492).
- **Evaluation:** Genitive fragment Apollodotou local, other theophoric names remain.

## CG059 — [PHI 146295](https://epigraphy.packhum.org/text/146295)
Boiotia — Kopai — ca. 250-200 BC

**Locus:** `υκοδωρος πυμε[νιδα]ο ικκων ησχιναο ερμων ευχειριδαο [ησ]χινης ιππωνος [-----]νιωνος γλ[-- ξ]ενοφανειος καλλιας φηνιδαο σατυρος αντιγωνος μνασαρχιδας πουθ`

**Query:** `[α-ω]{5}νιωνος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αδριανιωνος: 1/0 (4304); βουφονιωνος: 11/0 (62620, 62665, 62667, 62686); θεαγενιωνος: 2/0 (184558, 185502); μελεινιωνος: 1/0 (304002); παρμενιωνος: 103/4 (144019, 146696, 146697, 326856); στεφανιωνος: 4/0 (142773, 250326, 262746, 295159); τυρρανιωνος: 1/0 (248302).
- Adjacent-word test: `ιππωνος αδριανιωνος`: 0 record(s); `ιππωνος βουφονιωνος`: 0 record(s); `ιππωνος θεαγενιωνος`: 0 record(s); `ιππωνος μελεινιωνος`: 0 record(s); `ιππωνος παρμενιωνος`: 0 record(s); `ιππωνος στεφανιωνος`: 0 record(s); `ιππωνος τυρρανιωνος`: 0 record(s).
- **Evaluation:** Roster genitive Parmenionos local candidate, but preceding Hipponos already father; cannot parse whole entry.

## CG060 — [PHI 145376](https://epigraphy.packhum.org/text/145376)
Boiotia — Thespiai — stoich. — 424 BC

**Locus:** `ομενες εμμονος ασοπιος σαον σαυκρατες γυλις καφισοθρα[σ]ες ιπποκριτος [-----]ονδας αντανοριδας ανφικρατες οινιας ευχοριδας πολυσστροτος εργον κρινολαος `

**Query:** `[α-ω]{5}ονδας` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αεσχρονδας: 1/1 (144029).
- Adjacent-word test: `ιπποκριτος αεσχρονδας`: 0 record(s); `αεσχρονδας αντανοριδας`: 0 record(s).
- **Evaluation:** Stoichedon Thespian list: Aeschrondas proper name, exact length compatible with list. Needs photograph and separate attestation rather than automatic completion.
- **Source recheck:** Live IG VII 1888 C.12 shows five missing letters; newer [I.Thesp 485](https://epigraphy.packhum.org/text/328353) still has five dots. Comparator PHI144029 is an unrelated Tanagra inscription. Its archaic Aeschrondas spelling is independently discussed in [Brugmann, Comparative Grammar, p.116](https://upload.wikimedia.org/wikipedia/commons/4/42/Cornell_University_Library_digitization_%28IA_cu31924087937805%29.pdf#page=116) and [Meyer, Griechische Grammatik, p.177](https://upload.wikimedia.org/wikipedia/commons/9/90/Griechische_Grammatik_%28IA_gri_33125000757100%29.pdf#page=199), dating the comparator to the old alphabet, already fifth century. The geographic, chronological, onomastic and printed-width conditions align; proposed [ΑΕΣΧΡ]ΟΝΔΑΣ is a worthwhile **conditional** hypothesis (ΑΙΣΧΡ- also plausible as spelling). No claim of novelty or stone verification; later LGPN, BE/SEG and photograph must be checked.
- **Independent taxonomy and edition audit:** the five printed dots are an editorial width in a stoichedon text. The institutional open Roesch corpus currently supplies fascicles covering entries 1–483; no. 485 is beyond those files ([ASGLE catalogue](https://www.asgle.org/online-epigraphical-corpora/)). Live PHI 328353 confirms the literal mask, but original apparatus and photograph remain unchecked. LGPN-Ling taxonomy, with normalization of omega to epichoric omicron, gives nine matching ten-letter name forms (five-letter prefix plus ΟΝΔΑΣ): Ἀριστώνδας, Ἀεσχρώνδας, Καλλιώνδας, Σκιρφώνδας, Ἑρμαϊώνδας, Ἠσχριώνδας, Ἀρεσκώνδας, Στιλβώνδας, Ἑρμαιώνδας. The listed periods for most alternatives are later; Σκιρφώνδας is recorded in 413 BCE (Thucydides 7.30), and his specific bearer was not the man on this list. Ἑρμαϊώνδας has an attestation range beginning 428 BCE, but the explicit aspiration sign in this archaic monument may require an extra slot. The five-letter match is therefore not unique across all Greek names; the exact Tanagra epigraphic spelling and fifth-century attestation are positive comparative evidence only. The target uses local spelling variants, including AI elsewhere; [ΑΙΣΧΡ]ΟΝΔΑΣ is also possible. No dated identity is inferred, and the Tanagra PHI record itself is undated. This is a new conditional locus for review, not a confirmed reading.

## CG061 — [PHI 180550](https://epigraphy.packhum.org/text/180550)
Boiotia — Oropos (Skala) — Amphiareion — 322-304 BC — ArchEph (1892) 53, 85-86 — SEG 31.458

**Locus:** `[αρι]στοβ[ου]λος τα[--]ευς αμ[φιαραωι].`

**Query:** `τα[α-ω]{2}ευς` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ταρσευς: 38/2 (144020, 180713); ταταευς: 1/0 (282155).
- **Evaluation:** Ethnic Tar seus (Tarsos) plausible with Aristoboulos and Amphiar aos dedication; Ta ta eus also fits letter pattern, check official edition.

## CG062 — [PHI 327107](https://epigraphy.packhum.org/text/327107)
Boiotia — Orchomenos (Skripou) — 3rd c. BC — BCH 19 (1895) 165, 4 — Chiron 10 (1980) 171, 9 — P. Roesch, Teiresias. App., Epigr. (1980) 13, 43

**Locus:** `γ[ελος ---] [----]ος ευκλε[-----] [-- ομολω]ιχος αρξ[----] [----]νιαο θιοκλ[----] [--- διω]νουσιος κ[---] [--- δαμ]ατριχω βα[κχ--] [-----]ος παντ[----]`

**Query:** `θιοκλ[α-ω]{4}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): θιοκλειδα: 1/0 (28665); θιοκλιδαο: 1/1 (146299).
- **Evaluation:** Boeotian genitive Theoklidao vs other name endings; partially missing preceding name.

## CG063 — [PHI 327101](https://epigraphy.packhum.org/text/327101)
Boiotia — Orchomenos (Skripou) — bef. mid 3rd c. BC — Chiron 10 (1980) 165, 6B — P. Roesch, Teiresias. App., Epigr. (1980) 6, 14 — cf. SEG 42.415

**Locus:** `ρος [----] [σ]τυβραξ βρατωνο[ς] [α]ντιμαχος με[----] αμων ασκλ[απ---] [--]μιχος 0[----] [---------].`

**Query:** `[α-ω]{2}μιχος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): λαμιχος: 2/0 (28500, 32043); σαμιχος: 16/16 (145245, 145261, 145376, 145436, 146294, 146581, 146881, 314344).
- **Evaluation:** Nominative Samichos preferred locally; Lamichos exists outside region.

## CG064 — [PHI 145924](https://epigraphy.packhum.org/text/145924)
Boiotia — Thebai — late 4th/3rd c. BC

**Locus:** `[---]--[--]ω ζ ο [-] [--]νος [--]ωνδαο [-]αρχιδας αναξανδριδαο -ελων αλεξιμαχιος που[θ]οδωρος σπενδωνιος καφ`

**Query:** `[α-ω]{2}ωνδαο` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αρωνδαο: 2/2 (314378, 314381); σαωνδαο: 3/3 (146724, 329277, 329306).
- **Evaluation:** Genitive father Arondao/Saondao both fit, no given name.

## CG065 — [PHI 146361](https://epigraphy.packhum.org/text/146361)
Boiotia — Hyettos — undated

**Locus:** `[---]ιναια [--]σιαλια.`

**Query:** `[α-ω]{3}ιναια` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αιγιναια: 5/1 (143604); μυριναια: 4/0 (12421, 12422, 192048, 232002); τεριναια: 1/0 (12899).
- **Evaluation:** Two isolated feminine names/adjectives; Aiginaia candidate but not unique.

## CG066 — [PHI 145200](https://epigraphy.packhum.org/text/145200)
Boiotia — Thespiai — 197-159 BC?

**Locus:** `ιριλειοε-[-------------------] [----]ω αρχοντος [-------------------] [-----]πιδαο ουε[-------------------] [-----]ωρας επιδε[ι ο βασιλευς ------- διατε`

**Query:** `[α-ω]{5}πιδαο` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ανθιππιδαο: 1/1 (326963); αντιππιδαο: 1/1 (146710); ευπομπιδαο: 2/2 (146300, 329306).
- **Evaluation:** After archon formula genitive Eupompidao, Antippidao, Anthippidao alternatives; lost governing context.

## CG067 — [PHI 327675](https://epigraphy.packhum.org/text/327675)
Boiotia — Haliartos (Kastri Maziou) — mid 3rd c. BC — BCH 121 (1997) 95-101

**Locus:** `ικο [---------] [------]γενειος [--]ων θαρσινιος [--δ]ωρος ολυμπιχιος [--]κριων αμευσιωνιος [φι]λοτιμος ευαρχιδαο [ομο]λωιχος πτωιοδωριος [--]ενος αρ`

**Query:** `[α-ω]{2}κριων` (nominal width).
- Exact shape hits (global / regional record count; example IDs): λοκριων: 4/1 (314988); μικριων: 2/2 (314966, 326911); σωκριων: 1/0 (337297).
- Adjacent-word test: `ολυμπιχιος λοκριων`: 0 record(s); `λοκριων αμευσιωνιος`: 0 record(s); `ολυμπιχιος μικριων`: 0 record(s); `μικριων αμευσιωνιος`: 0 record(s); `ολυμπιχιος σωκριων`: 0 record(s); `σωκριων αμευσιωνιος`: 0 record(s).
- **Evaluation:** Name before Ameusionios, Mikrion nominative likely; Lokriōn ethnonym genitive plural clashes. Sokrion alternative.

## CG068 — [PHI 43667](https://epigraphy.packhum.org/text/43667)
Lokris, W. — Amphissa — 2nd c. BC-1st c. AD

**Locus:** `καλλενικα. ολυμπου. αγησανδρο[-]. ξενανθου. κλεως. καλλικρατεος. δαμοτιμου. τιμησιλα. θεαγενεος. πυθων`

**Query:** `αγησανδρο[α-ω]{1}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αγησανδρον: 1/0 (32018); αγησανδρος: 48/1 (42920); αγησανδρου: 72/3 (42260, 42464, 42918).
- **Evaluation:** Amphissa list alternates nominatives and genitives; before Xenanthou suggests Agesandros nominative, but preceding Olympou might already patronymic.

## CG069 — [PHI 42107](https://epigraphy.packhum.org/text/42107)
Phokis — Elateia

**Locus:** `φρασι[---] επι δαμασ[---].`

**Query:** `φρασι[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): φρασιδαο: 1/0 (314969); φρασιδας: 1/0 (28524); φρασιλας: 2/0 (62754, 177916); φρασιλλα: 1/0 (15518); φρασιλλω: 2/0 (326913, 326924).
- Adjacent-word test: `φρασιδαο επι`: 0 record(s); `φρασιδας επι`: 0 record(s); `φρασιλας επι`: 0 record(s); `φρασιλλα επι`: 0 record(s); `φρασιλλω επι`: 0 record(s).
- **Evaluation:** Name on fragment dated by eponym Damas-. Frasidas/Frasillas plausible nominatives; no secure case.

## CG070 — [PHI 42218](https://epigraphy.packhum.org/text/42218)
Lokris, E. — Opous — 1st c. BC

**Locus:** `στεφανωσαι αυτ]ον χρυσωι στ[εφανω ---] [---] περι της αποστολ[ην ---] [---]δωρον αμεινια και σω--- [---] επ αρετηι κ[α]ι ν-[---].`

**Query:** `[α-ω]{3}δωρον` (nominal width).
- Exact shape hits (global / regional record count; example IDs): διοδωρον: 51/0 (3248, 3456, 3559, 3976); εμιδωρον: 1/0 (258448); ηροδωρον: 7/0 (2865, 3271, 63190, 171261); θεοδωρον: 71/0 (3116, 3775, 3831, 6510); θευδωρον: 6/0 (185752, 187418, 241253, 251691); θεωδωρον: 1/0 (269565); ισιδωρον: 12/0 (76843, 137339, 173195, 224354); τριδωρον: 1/0 (247075); υθοδωρον: 2/0 (77330, 303024).
- Adjacent-word test: `διοδωρον αμεινια`: 0 record(s); `εμιδωρον αμεινια`: 0 record(s); `ηροδωρον αμεινια`: 0 record(s); `θεοδωρον αμεινια`: 0 record(s); `θευδωρον αμεινια`: 0 record(s); `θεωδωρον αμεινια`: 0 record(s); `ισιδωρον αμεινια`: 0 record(s); `τριδωρον αμεινια`: 0 record(s); `υθοδωρον αμεινια`: 0 record(s).
- **Evaluation:** Decree honorand accusative -doron, Theodoron or Diodoron etc., next Am einia may be separate honorand.

## CG071 — [PHI 148322](https://epigraphy.packhum.org/text/148322)
Pelasgiotis — Pherai (Velestino) — undated — cf. Béquignon, Rech. arch. à Phères (1937) 76,414

**Locus:** `ος] [απο ------------] νικοκλεαιοι 0[--]ειο [--------------]κλιαιο[ι] μενεστρατ[-] [------------- με]νουνεια [α]πο μεν[ουνος] [--------------------] απο`

**Query:** `μενεστρατ[α-ω]{1}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): μενεστρατα: 3/1 (207762); μενεστρατε: 1/0 (288943); μενεστρατη: 14/0 (3794, 7873, 8571, 14598); μενεστρατο: 5/0 (2361, 6642, 62525, 230880); μενεστρατω: 3/0 (177902, 264248, 314386).
- **Evaluation:** Community names in list and name Menestrata? Form may be truncated across edge; uncertain.

## CG072 — [PHI 207559](https://epigraphy.packhum.org/text/207559)
Thessalia (Magnesia) — Pagasai (Soros) — early 4th c. BC — McDevitt 194

**Locus:** `[---]οκρατεις.`

**Query:** `[α-ω]{3}οκρατεις` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αστοκρατεις: 2/2 (149231, 207020); αυτοκρατεις: 3/1 (297540); δαμοκρατεις: 3/2 (148433, 296426); ιπποκρατεις: 4/3 (148098, 149231, 193678); νικοκρατεις: 4/2 (148433, 297540); ξενοκρατεις: 5/2 (148098, 193678); πυθοκρατεις: 2/2 (148098, 193678); τιμοκρατεις: 8/0 (145232, 146696, 146710, 147065); φιλοκρατεις: 9/2 (148098, 193678).
- **Evaluation:** Bare name with local dialect suffix -krateis; many same-width forms, no selection.

## CG073 — [PHI 193809](https://epigraphy.packhum.org/text/193809)
Thessalia (Perrhaibia) — Gonnoi — ca. 180-160 BC — ArchEph (1912) 62, 90 + (1913) 51, 181

**Locus:** `-] [---]οιο---σ--οντ[-----] [----]ονιαλ αν τυχω[σι ---] [---]εγ-ον-ωι κριτολα[----] [----]τα-λιδυοχθερς[----] [----]ουται απολλωνος [---] [-----]ταμι---ν`

**Query:** `κριτολα[α-ω]{4}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): κριτολαειος: 2/2 (148433, 296580).
- **Evaluation:** Gonnoi fragment; Kritolaeios Thessalian genitive fits, but prior word not readable and no person link.

## CG074 — [PHI 297027](https://epigraphy.packhum.org/text/297027)
Thessalia (Pelasgiotis) — Larisa — Nikaia (= anc. Chalke?) — Hellenistic period — ArchEph (1930) 103, 1 — McDevitt 322 — Diethnes synedrio gia ten archaia Thessalia (1992) 384, 2

**Locus:** `[--]ρανα περ τας κορας ποτει[δουνι] [ι]μψιου ονεθεικ[--].`

**Query:** `ονεθεικ[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ονεθεικαν: 1/1 (149237).
- **Evaluation:** Dedication on behalf of daughters, one/two donors uncertain. ονεθεικαν plural attested in Thessaly; check lost name ending.

## CG075 — [PHI 148517](https://epigraphy.packhum.org/text/148517)
Pelasgiotis — Larisa — 4th/3rd c. BC

**Locus:** `ει[δ]α[ς] προμαχιε[ιος] ονεθεικε. σατυρος απολλο[δ--] εποησε. σατυρος απολλοδ[--] εποησε.`

**Query:** `απολλοδ[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): απολλοδοτ: 2/0 (247543, 343962); απολλοδωρ: 2/0 (3751, 230949).
- Adjacent-word test: `σατυρος απολλοδοτ`: 0 record(s); `απολλοδοτ εποησε`: 0 record(s); `σατυρος απολλοδωρ`: 0 record(s); `απολλοδωρ εποησε`: 0 record(s).
- **Evaluation:** Sat yros artist signature repeats same damaged patronymic; reconstructed letters cannot be counted as complete independent names.

## CG076 — [PHI 149092](https://epigraphy.packhum.org/text/149092)
Magnesia — Demetrias: Volos — [Magnes. League] — 1st c. BC (and later?) — cf. Corrigenda p. XVI

**Locus:** `τον κα[----] [- αδ]ωροδοκητον ε[αυτον] [και κ]ατα κοινον δια[φυλαξας] [--]νομενων τοις [----] ων εισφερειν. [εδοξε το]ις συνεδροις [τοις] [μαγνητ]ων σω`

**Query:** `[α-ω]{2}νομενων` (nominal width).
- Exact shape hits (global / regional record count; example IDs): γενομενων: 44/3 (148127, 193631, 207551); γινομενων: 46/1 (193890).
- Adjacent-word test: `γενομενων τοις`: 0 record(s); `γινομενων τοις`: 0 record(s).
- **Evaluation:** Genitive plural participle γενομενων/γινομενων both grammatical; temporal contrast requires preceding text.

## CG077 — [PHI 148020](https://epigraphy.packhum.org/text/148020)
Achaia Phthiotis — Thebai — undated

**Locus:** `[--]σιπολις.`

**Query:** `[α-ω]{2}σιπολις` (nominal width).
- Exact shape hits (global / regional record count; example IDs): λυσιπολις: 3/0 (1306, 149479, 293776); νησιπολις: 1/0 (313387); σοσιπολις: 1/0 (329448); σωσιπολις: 31/3 (148009, 207558, 296120).
- **Evaluation:** Bare name Sosipolis preferred regionally; Lysipolis also fits.

## CG078 — [PHI 148276](https://epigraphy.packhum.org/text/148276)
Magnesia — Pagasai — undated — cf. Corrigenda p. XIII

**Locus:** `[---]σιγενου ηρως χαιρε.`

**Query:** `[α-ω]{3}σιγενου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): μνασιγενου: 2/1 (296865); μνησιγενου: 1/0 (80826); ονασιγενου: 1/0 (78072); ονησιγενου: 1/0 (320117).
- Adjacent-word test: `μνασιγενου ηρως`: 0 record(s); `μνησιγενου ηρως`: 0 record(s); `ονασιγενου ηρως`: 0 record(s); `ονησιγενου ηρως`: 0 record(s).
- **Evaluation:** Hero farewell formula, preceding genitive may be patronymic Mnasigenou, Onasigenou/O nesigenou also fit.

## CG079 — [PHI 148317](https://epigraphy.packhum.org/text/148317)
Pelasgiotis — Skotoussa — Arnautli — undated

**Locus:** `[--]μοκρατη αρκεσιλαου. ηρως χαιρε.`

**Query:** `[α-ω]{2}μοκρατη` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δαμοκρατη: 12/0 (30854, 30934, 171211, 187494); δημοκρατη: 4/1 (149285); ερμοκρατη: 6/0 (252871, 263921, 283406, 288979); τιμοκρατη: 13/0 (28109, 81077, 190972, 191011).
- Adjacent-word test: `δαμοκρατη αρκεσιλαου`: 0 record(s); `δημοκρατη αρκεσιλαου`: 0 record(s); `ερμοκρατη αρκεσιλαου`: 0 record(s); `τιμοκρατη αρκεσιλαου`: 0 record(s).
- **Evaluation:** Hero greeting after father's name Arkesilaou; accusative/vocative form? Timokrate/Demokrate/Damokrate plausible.

## CG080 — [PHI 304527](https://epigraphy.packhum.org/text/304527)
Thessalia (Pelasgiotis) — Tempe — late Hellenistic period — McDevitt 641

**Locus:** `[απλ]ουνι πυθιου ακριβεια [---]ιγενεια γυνα ονεθεικε.`

**Query:** `[α-ω]{3}ιγενεια` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αντιγενεια: 3/1 (296811); αρχιγενεια: 1/0 (341178); εισιγενεια: 1/0 (9210); ειφιγενεια: 1/0 (189157).
- Adjacent-word test: `ακριβεια αντιγενεια`: 0 record(s); `αντιγενεια γυνα`: 0 record(s); `ακριβεια αρχιγενεια`: 0 record(s); `αρχιγενεια γυνα`: 0 record(s); `ακριβεια εισιγενεια`: 0 record(s); `εισιγενεια γυνα`: 0 record(s); `ακριβεια ειφιγενεια`: 0 record(s); `ειφιγενεια γυνα`: 0 record(s).
- **Evaluation:** After Akriveia, wife designation γυνα means patronymic or additional name in dialect; Antigeneia attested, other forms possible.

## CG081 — [PHI 148143](https://epigraphy.packhum.org/text/148143)
Hestiaiotis — Metropolis — undated

**Locus:** `ης υ[----]φρων θερσωνο[ς] [--- σ]αων θεοδω[ρου] υθωνος [---] [-----]ς λυκομηδ[--] [------]οσ[----].`

**Query:** `λυκομηδ[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): λυκομηδει: 1/0 (62940); λυκομηδην: 6/0 (63941, 149565, 260459, 260492); λυκομηδης: 36/0 (4296, 9424, 14485, 28524); λυκομηδος: 2/0 (49, 230835); λυκομηδου: 7/0 (4180, 62921, 62922, 62941).
- **Evaluation:** Lykomedes name stem, patronymic or nominative undecidable.

## CG082 — [PHI 194001](https://epigraphy.packhum.org/text/194001)
Thessalia (Perrhaibia) — Gonnoi — Kondylos (Zesti) — 1st/2nd c. AD

**Locus:** `ς υπαγε ν- [------]ανιγινην την πε[------] το μικρον ση[μα -----]ιινε φιλιππο[-] [-------]ετην εφυγεν [-------]ν παρεις [--] [--------]ρασηνς[---] [--`

**Query:** `φιλιππο[α-ω]{1}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): φιλιπποι: 4/3 (148433, 149231, 296532); φιλιππον: 78/4 (148897, 148927, 296034, 296816); φιλιππος: 474/19 (147819, 147876, 148089, 148098, 148384, 148433, 148674, 148745); φιλιππου: 534/28 (147813, 147876, 147933, 148304, 148323, 148386, 148486, 148844).
- **Evaluation:** Epitaph narrative, Philippou or Philippos; missing governing verb prevents selection.

## CG083 — [PHI 207053](https://epigraphy.packhum.org/text/207053)
Thessalia (Perrhaibia) — Gonnoi — undated — McDevitt 503

**Locus:** `[------- ταγευοντ]ω[ν ------] [-]ιμωνος [---] [--] του [-----] [---]ιω[νος ---] [---]α το[υ ---] [------]του.`

**Query:** `[α-ω]{1}ιμωνος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): γιμωνος: 1/0 (167918); διμωνος: 1/0 (80642); ειμωνος: 2/0 (140986, 301256); κιμωνος: 12/0 (3511, 5239, 79267, 80830); μιμωνος: 1/0 (78177); σιμωνος: 114/4 (193852, 296437, 296791, 296792); τιμωνος: 156/1 (207614); χιμωνος: 1/0 (217963).
- **Evaluation:** Eponym list at Gonnoi, one-letter prefix Simonos or Timonos both fit father genitive. Nearby titles and individual names remain missing.

## CG084 — [PHI 296681](https://epigraphy.packhum.org/text/296681)
Thessalia (Pelasgiotis) — Atrax — early 2nd c. BC — SEG 35.498 — BE (1988) 710 (B. Helly)

**Locus:** `[-]ιουσα μελ[-]νος ηρακλει υωμ[--].`

**Query:** `μελ[α-ω]{1}νος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): μελανος: 84/1 (207841); μελωνος: 8/1 (147931).
- Adjacent-word test: `μελανος ηρακλει`: 0 record(s); `μελωνος ηρακλει`: 0 record(s).
- **Evaluation:** Melanos/ Melonos genitives both plausible before Herakles dedication; dialect/genitive morphology unresolved.

## CG085 — [PHI 296302](https://epigraphy.packhum.org/text/296302)
Thessalia (Achaia Phthiotis) — Thebai (Nea Anchialos) — Rom. Imp. period — PAAH (1972) 45, 1 — Phoenix 30 (1976) 156-158

**Locus:** ` ασ[-------------] αμανδ[----------] ρετικ[-----------] στρατηγουντος ελλανο[----] κατα τους ν[ομους -------] μευπαυτι[----------] τησ ρουφον αγ[-------`

**Query:** `ελλανο[α-ω]{4}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ελλανομαχα: 1/1 (296258).
- Adjacent-word test: `στρατηγουντος ελλανομαχα`: 0 record(s); `ελλανομαχα κατα`: 0 record(s).
- **Evaluation:** στρατηγουντος requires genitive officeholder, candidate nominative Ellanomacha may not fit unless dialect genitive; reject automatic match.

## CG086 — [PHI 148662](https://epigraphy.packhum.org/text/148662)
Pelasgiotis — Larisa — 3rd c. BC

**Locus:** `[-]ικαιος ευδαμειος.`

**Query:** `[α-ω]{1}ικαιος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δικαιος: 107/6 (148965, 193623, 194044, 207969, 296288, 297540); νικαιος: 44/5 (193637, 193890, 193932, 296120, 296290).
- Adjacent-word test: `δικαιος ευδαμειος`: 0 record(s); `νικαιος ευδαμειος`: 0 record(s).
- **Evaluation:** Patronymic Eudameios, nominative Dikaios or Nikaios.

## CG087 — [PHI 149305](https://epigraphy.packhum.org/text/149305)
Perrhaibia — Azoros: Elasson — 14/13 BC

**Locus:** `----] [---] απο υιρυονουακλε[---- ο] [απηλευ]θερωμενος [απο --------] [---]πατρου εδωκεν τη πολ[ει --] [δηναρι]α ικοσι δυο ημυσυ. [ταμιευο]ντος της πολ`

**Query:** `[α-ω]{3}πατρου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): σουπατρου: 1/1 (149231).
- Adjacent-word test: `σουπατρου εδωκεν`: 0 record(s).
- **Evaluation:** Manumission releases from owner, after απο requires genitive personal name. S op atrou if three letters but unknown line width.

## CG088 — [PHI 194039](https://epigraphy.packhum.org/text/194039)
Thessalia (Perrhaibia) — Gonnoi? — ca. 150-100 BC

**Locus:** `[---]οβουλα σιμμυλου.`

**Query:** `[α-ω]{3}οβουλα` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αυτοβουλα: 1/1 (296735); κλεοβουλα: 2/0 (241324, 241574); νικοβουλα: 9/1 (296791); ροδοβουλα: 1/0 (139371).
- Adjacent-word test: `αυτοβουλα σιμμυλου`: 0 record(s); `κλεοβουλα σιμμυλου`: 0 record(s); `νικοβουλα σιμμυλου`: 0 record(s); `ροδοβουλα σιμμυλου`: 0 record(s).
- **Evaluation:** Feminine name before Simmylou father; Nikoboula, Autoboula and Kleoboula alternatives.

## CG089 — [PHI 193707](https://epigraphy.packhum.org/text/193707)
Thessalia (Thessaliotis) — Pharsalos — early 4th c. BC — RPh 35 (1911) 301, 50 — Polemon 1 (1929) 221, 426a

**Locus:** ` πολ]υαλκος μινδυειος ιππι[ας] [--ιος θ]εορδοτος φιλιππειος αρχελ[--] [-----]ορειος αρτιξ αρτικιδαιος [-----]λειος.`

**Query:** `[α-ω]{5}ορειος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αγειτορειος: 1/1 (297540); αντανορειος: 1/1 (148433); νικατορειος: 1/1 (207337); παρηγορειος: 1/0 (274976).
- Adjacent-word test: `αγειτορειος αρτιξ`: 0 record(s); `αντανορειος αρτιξ`: 0 record(s); `νικατορειος αρτιξ`: 0 record(s); `παρηγορειος αρτιξ`: 0 record(s).
- **Evaluation:** Thessalian genitive adjective patronymic -oreios, Ag eitoreios, N ikatoreios, Antanoreios competing.

## CG090 — [PHI 193880](https://epigraphy.packhum.org/text/193880)
Thessalia (Perrhaibia) — Gonnoi — late 3rd c. BC — ArchEph (1913) 38, 167

**Locus:** `[-----------] [--------]ε[--] [-------]ιιιο[-] [------] δημητρ[-] [----]οι εκκ του ηρακ[-] [----]ξωτορειου προς [-- απεδε]ιξα το εκ πλε`

**Query:** `δημητρ[α-ω]{1}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): δημητρα: 28/0 (2315, 3476, 62665, 79171); δημητρη: 2/0 (183687, 244821); δημητρι: 221/6 (148180, 148491, 207041, 207584, 297460, 324911).
- **Evaluation:** Demetri- alone, possible dative deity Demetri or personal name continuing.

## CG091 — [PHI 297151](https://epigraphy.packhum.org/text/297151)
Thessalia (Pelasgiotis) — Larisa — ca. 100-50 BC — IG IX,2 1232 — La Thessalie (1994) 301-306 (Kontogiannis)

**Locus:** `απο 0[εν]εδημου του ορθολαου και φιλωτερας της [ευβι]οτου ερικινιεων. [-]ιφιλος ευπορου απο ευπορου του βιωνο[ς ---]ερις και νικασιων και μυστα απο α`

**Query:** `[α-ω]{1}ιφιλος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): διφιλος: 70/5 (148098, 148157, 148247, 148707, 193678).
- Adjacent-word test: `διφιλος ευπορου`: 0 record(s).
- **Evaluation:** Diphilos Euporou plus grandfather Bionos; one-letter restoration Diphilos fits and independent regional matches are name-level only.
- **Source recheck:** Live SEG44.450 line 17 has [— —]- at preceding line-end, so the visible one dot is not a complete name-width. Wider query gives 12 spellings including Antiphilos and Pasiphilos. Older IG IX,2 1232 PHI149236 same stone; excluded as separate target. No unique restoration.

## CG092 — [PHI 296053](https://epigraphy.packhum.org/text/296053)
Thessalia (Ainis) — Hypata — undated — IG IX,2 14d, ll. 1-4(5), separate text — BCH 48 (1924) 362, h (G. Daux, P. de la Coste-Messelière)

**Locus:** `αλε[ξ---] ελεν[---] ευφρον[--] αρχελα[---] κραναηα[---].`

**Query:** `αρχελα[α-ω]{3}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αρχελαδου: 2/2 (148375, 296454); αρχελαεις: 1/0 (31194); αρχελαιδα: 5/1 (148052); αρχελαιδι: 3/0 (265783, 266185, 287447); αρχελαιος: 1/0 (172860).
- **Evaluation:** Personal name Archela- forms multiple; list of fragments lacks case.

## CG093 — [PHI 147923](https://epigraphy.packhum.org/text/147923)
Achaia Phthiotis — Kophi — 185-180 BC — cf. Corrigenda p. IX

**Locus:** `----]ι[--] [-----] [-----]α το α[ργ]υ[ρ]ι[ον --] [----]σαντον και οις εποιησ[--] [κατα] διανοησιν εδωκε το εκ του [νο]μου στατηρας. [στρ]ατηγουντος πα`

**Query:** `εποιησ[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): εποιησαμ: 1/0 (332527); εποιησαν: 343/6 (148136, 148925, 193648, 207407, 296868, 296886); εποιησας: 3/0 (217720, 295473, 348664); εποιησεν: 648/3 (148567, 207551, 296886).
- Adjacent-word test: `οις εποιησαμ`: 0 record(s); `οις εποιησαν`: 1 record(s) (e.g. 188394); `οις εποιησας`: 0 record(s); `οις εποιησεν`: 0 record(s).
- **Evaluation:** Singular εποιησεν fits preceding/following εδωκε, not plural εποιησαν; syntax promising but not proof.

## CG094 — [PHI 193691](https://epigraphy.packhum.org/text/193691)
Thessalia (Thessaliotis) — Pharsalos — ca. 250-200 BC — IG IX,2 247

**Locus:** `υ [---------]ογενειου [--]0[--]0 εμπεδιουνειου [--]ιχαιου αγειτορειου [--]νιππου παναιρειου.`

**Query:** `[α-ω]{2}νιππου` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αινιππου: 1/1 (328332); μενιππου: 217/3 (148386, 148445, 148491); φανιππου: 8/0 (9626, 79346, 79467, 79478).
- Adjacent-word test: `αγειτορειου αινιππου`: 0 record(s); `αινιππου παναιρειου`: 0 record(s); `αγειτορειου μενιππου`: 0 record(s); `μενιππου παναιρειου`: 0 record(s); `αγειτορειου φανιππου`: 0 record(s); `φανιππου παναιρειου`: 0 record(s).
- **Evaluation:** Thessalian father surname Menippou or Ainippou; 148111 parallel same text not independent.

## CG095 — [PHI 207237](https://epigraphy.packhum.org/text/207237)
Thessalia (Perrhaibia) — Pythoion — late 4th c. BC — McDevitt 1065

**Locus:** `]ρ ονικος λ[υ]σιου [κα]ρκ[ι]νος βουπλαγου [ανδ]ρονικος κ[α]ρκινου [υ] [--]ελαος παυσανιου [παυ]σανιας φιλιππου [--]ας αντιπατρου [--]ς αρναγου [--]ς `

**Query:** `[α-ω]{2}ελαος` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αγελαος: 31/1 (147910); ενελαος: 2/0 (2328, 288736); εχελαος: 2/0 (42921, 42922).
- Adjacent-word test: `αγελαος παυσανιου`: 0 record(s); `ενελαος παυσανιου`: 0 record(s); `εχελαος παυσανιου`: 0 record(s).
- **Evaluation:** Macedonian-style roster Agelaos Pausaniou preferred; other -elaos names possible.

## CG096 — [PHI 296633](https://epigraphy.packhum.org/text/296633)
Thessalia (Pelasgiotis) — Larisa — ca. 200 BC — SEG 34.559 — BE (1988) 741 (B. Helly)

**Locus:** `[---]κρατα καλυδουνεια κατ το ενυπ[νιον ονεθ]ει[κε].`

**Query:** `[α-ω]{3}κρατα` (nominal width).
- Exact shape hits (global / regional record count; example IDs): επικρατα: 1/1 (148343).
- Adjacent-word test: `επικρατα καλυδουνεια`: 0 record(s).
- **Evaluation:** Feminine name in dream dedication Kalydouneia; Epikrata plausible but may have wider gap.
- **Source recheck:** Live SEG34.559[1] and older [SEG34.559](https://epigraphy.packhum.org/text/296632) both have estimated c.3–4 rather than exact three. The exact-three hit Επικρατα is independent Pherai IG IX,2 433 PHI148343; four-letter variants include Damokrata, Nikokrata, Pasikrata. Conditional shortlist only.

## CG097 — [PHI 296288](https://epigraphy.packhum.org/text/296288)
Thessalia (Pelasgiotis) — Larisa — ca. 200-190 BC — IG IX,2 1014 — Demetrias I (1976) 159, C (C. Habicht)

**Locus:** `θραιας [----] [-- πελεθ]ρα ικατιεννεα [----] [----]ε δικαιος κρο[---] [-----]πεμπε σ[----] [-----]πβασα[------] [------]0[--------] [---------------].`

**Query:** `[α-ω]{5}πεμπε` (nominal width).
- Exact shape hits (global / regional record count; example IDs): ικατιπεμπε: 2/2 (296286, 333516).
- **Evaluation:** Land measurement account πελεθρα ικατιεννεα supports ικατιπεμπε (twenty-five) in Thessalian spelling.

## CG098 — [PHI 148126](https://epigraphy.packhum.org/text/148126)
Thessaliotis — Kierion (Pyrgos Kieriou) — 2nd c. BC

**Locus:** `[στραταγ]ε[οντος -]θοντος [----] κιαρι[--] [------]ρω----ρκεω[--]ων ησαν χρησιμοι [-- τοις εντυγ]χανουσιν και τη`

**Query:** `κιαρι[α-ω]{2}` (nominal width).
- Exact shape hits (global / regional record count; example IDs): κιαριοι: 2/2 (148123, 193634).
- **Evaluation:** Kierion civic decree; nominative plural Kierioi fits plural ησαν χρησιμοι if same subject.

## CG099 — [PHI 296251](https://epigraphy.packhum.org/text/296251)
Thessalia (Magnesia) — Demetrias — 3rd c. BC — BCH 93 (1969) 694, 4 — AION 42 (1982) 79, 26 (Phoen. text)

**Locus:** `[α]σκλαπιαδας [--]οκλεους [σιδ]ωνιος ιερευς.`

**Query:** `[α-ω]{2}οκλεους` (nominal width).
- Exact shape hits (global / regional record count; example IDs): διοκλεους: 210/1 (296877); θεοκλεους: 74/2 (148200, 324751); ιμοκλεους: 2/1 (297470); ιροκλεους: 1/0 (258164); ισοκλεους: 4/0 (75806, 76005, 77847, 322564); νεοκλεους: 17/0 (3420, 4555, 7931, 28526); προκλεους: 35/0 (3177, 3851, 4670, 9605); υθοκλεους: 1/0 (171894); υψοκλεους: 10/0 (62570, 62583, 62597, 62623).
- **Evaluation:** Bilingual epitaph published as Asklapiadas of Sidon son of Diokles, Oxford exhibit confirms; not novel. Father could also fit Theokleous by width alone.
- **Source recheck:** Live SEG25.681 line 2 still has unmeasured dashes; [Oxford Classics exhibition](https://www.classics.ox.ac.uk/painted-tombstones-demetrias) names father Diokles, so this is an already recognised interpretation, not a new discovery.

## CG100 — [PHI 297100](https://epigraphy.packhum.org/text/297100)
Thessalia (Pelasgiotis) — Atrax — 2nd c. BC — SEG 43.262 — A. & M. Kontogiannis, per litt. to SEG

**Locus:** `[--]οκρατης ιολαου.`

**Query:** `[α-ω]{2}οκρατης` (nominal width).
- Exact shape hits (global / regional record count; example IDs): αμοκρατης: 7/0 (4606, 43526, 138581, 193294); διοκρατης: 1/0 (295143); ημοκρατης: 4/1 (207233); ηροκρατης: 2/0 (251608, 339957); θεοκρατης: 1/0 (266171); ιμοκρατης: 5/1 (148143); ιποκρατης: 1/0 (10174); ισοκρατης: 32/0 (2885, 3541, 4296, 4621); λεοκρατης: 1/0 (339204); νεοκρατης: 1/0 (4254).
- Adjacent-word test: `αμοκρατης ιολαου`: 0 record(s); `διοκρατης ιολαου`: 0 record(s); `ημοκρατης ιολαου`: 0 record(s); `ηροκρατης ιολαου`: 0 record(s); `θεοκρατης ιολαου`: 0 record(s); `ιμοκρατης ιολαου`: 0 record(s); `ιποκρατης ιολαου`: 0 record(s); `ισοκρατης ιολαου`: 0 record(s); `λεοκρατης ιολαου`: 0 record(s); `νεοκρατης ιολαου`: 0 record(s).
- **Evaluation:** Atrax name before Iolaou; Isokrates/Timokrates etc. depending gap measurement, no unique choice.

### Sweep 17 follow-up to CG060 (not an additional target)

The modern Berlin-Brandenburg Academy edition [IG VII² 3, 2019](https://telota.bbaw.de/ig/digitale-edition/inschrift/IG%20VII%C2%B2%203%2C%202019), concordance IG VII 550, was located by exact Greek full-text search. It dates the separate Andritsa/Eleon limestone dedication to the fifth century BCE and prints the dedicator Αἐσχρόνδας with his father's name incomplete. This removes the earlier dependency on a dated grammar quotation for the comparator's date and spelling.

The full [Roesch IThesp fasc. IX (2009), printed pp. 3–5](https://www.hisoma.mom.fr/sites/hisoma.mom.fr/files/img/production-scientifique/IT%20IX%20%282009%29.pdf#page=10) was located on HiSoMA (the ASGLE mirror covers only the first eight fascicles). It confirms the five dots on stela C line 12 without proposing a name, identifies the stone as Thebes Museum inventory 2017, gives dimensions (height 92 cm, width 41–43 cm, thickness 16 cm, letters 2–2.4 cm), and lists the archive squeezes for the nine stelae collectively as BE00204–212. The exact squeeze number for C is not assigned in this entry; the listed reference numbers (100,39/35,31) and carnet 6 also provide retrieval leads. The modern editor records two distinct engraving groups and possible different workshops/recutting, not a certain historical date.

Most importantly, the earliest published facsimile is freely available: [P. Stamatakis, PAE for 1882 (published 1883), plate A, PDF p. 102](https://www.archetai.gr/images/pdfs/praktika/Publ_PRAKTIKA_1882.pdf#page=102), with excavation report pp. 71–72 (PDF pp. 69–70). Direct visual inspection of the plate's stela γ shows the fracture across lower left, the surviving ΟΝΔΑΣ on line 12, and five missing letter positions as drawn in the aligned columns. No initial letters are shown. The drawing supports the editorial width and confirms the damage was already present in the earliest record. It is not a photograph or independent physical measurement. The 2009 apparatus gives no named alternative; the 1883 plate and fifth-century modern Tanagra edition now support a well-defined conjecture. Actual stone/squeeze and later literature still required; no verified restoration.

### Archive access follow-up (22 December 2026)

The holding institution's [Boeotian Archives project description](https://thespies.mom.fr/node/33) confirms that the Roesch collection of Boeotian squeezes and photographs was digitized. Its [project-specific contacts page](https://www.mom.fr/roesch/index/contact) names Isabelle Pernin as scientific lead for the Roesch archive. The next precise retrieval question is which of BE00204–212 corresponds to stele C of IThesp 485 (Thebes Museum inv. 2017, line 12), and whether that digitized squeeze or its photographs can be consulted remotely. The individual scan and exact squeeze ID were not located. No enquiry has been sent and no physical evidence or candidate status changes.
