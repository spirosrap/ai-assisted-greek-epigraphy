# Sicily and Magna Graecia: ten uncertain inscriptions and an extra solved control

The ten cases below are **distinct physical inscriptions** in Sicily and southern mainland Italy. Normalized PHI search covers 178,551 records; the W filter includes 5,365 Italy (including Magna Graecia) and 4,041 Sicily/Sardinia records. These are broad administrative regions, not all Magna Graecia; close comparanda were checked against their editions where accessible. Run `python3 scripts/batch_western_greek.py /tmp/greek-epigraphy-corpus/iphi.json`. Counts are records, not independent monuments. The normalized index suppresses some alternatives and archaic spelling distinctions. Dots and uncertain letter positions were checked in each primary PHI text. No direct autopsy or certified new reading.

## W01 — Elea/Velia, first name in family epitaph (PHI 301240, I.Velia 39)

[Edition](https://epigraphy.packhum.org/text/301240), third/second century BC. The first deceased is named ․․․․․π̣-/άτου, followed by Simias and Sosybios.

**Test:** Global exact five letters + ΠΑΤΟΥ gives one full token Ῥατουπάτου, in [MAMA VII 37](https://epigraphy.packhum.org/text/275090) from Phrygia, not a valid Italian family comparison. Relaxed regional token search yields only ἀνθυπάτου, a later Roman title and wrong context. Exact surviving family-name pair in either order recovers only the target.

**Result:** No constrained local name fits. Many familiar names ending -πάτρου require a missing rho which the edition does not report, so these cannot be advanced as literal completions. The Phrygian name is evidence of a possible pattern, not a candidate worth adopting.

## W02 — Morgantina, possible financial decree (PHI 336177, SEG 49.1317,4)

[Edition](https://epigraphy.packhum.org/text/336177), undated brick fragment. The tentative restoration includes [ὃ]ς δὲ τ[ῶν πολιτᾶν] / [χρείαν εἶχε δια]φόρου.

**Test:** Exact whole proposed phrase χρείαν εἶχε διαφόρου returns only the target. The more general χρείαν ... διαφόρου search returns three global results; two are genuine independent civic financial formulae: [IG V.2 511](https://epigraphy.packhum.org/text/32659), Thisoa, describes a city needing money, and [IG XII.9 900A](https://epigraphy.packhum.org/text/81486), Chalkis c. 200–150 BC, describes a city needing funds to buy grain. Both use the same uncommon collocation in a fiscal rather than indifferent/diverse sense.

**Result:** This is substantive cross-genre linguistic evidence for the editor's conjectural financial interpretation; it supports διαφόρου as money or funds in that construction. It does not establish every missing word, or even whether individual citizens rather than the community are involved. No new reading.

## W03 — Selinous, lead tablet with abbreviated names (PHI 340342, Bettarini Defixiones 27)

[Edition](https://epigraphy.packhum.org/text/340342), c. 500–450 BC, sanctuary of Malophoros. [Earlier edition](https://epigraphy.packhum.org/text/301178) records the same object. Two of the name abbreviations are ℎΥΨ.; others include ℎΙΣΤΙΑ. and ℎΙΣΤΙ.

**Test:** Regional ΥΨ- expansions yield nine records, most much later titles or ordinary words. The sole date-and-city close example is ℎύψας on a Selinous coin [IGASMG I² 55](https://epigraphy.packhum.org/text/301156), c. 467 BC; this is a river name, not independently confirmed as a person's name. ΙΣΤΙ- search gives 23 regional records, including [Bettarini Defixiones 26](https://epigraphy.packhum.org/text/340341), same sanctuary and date range but physically different tablet, naming ℎιστίαρχος. A further different curse tablet [340329](https://epigraphy.packhum.org/text/340329) independently attests it again, if the attributed Selinous provenance holds.

**Result:** Histiarchos is a local contemporaneous personal-name expansion of the two ΙΣΤΙ- abbreviations, not uniquely recoverable; Histiaios and other names are possible, and the repeated abbreviated forms need not name one person. Hupsas is the local lexical comparator for ΥΨ- but cannot be promoted to a personal name. No demonstrated identification.

## W04 — Morgantina, unexplained brick graffito (PHI 336174, SEG 49.1317,1)

[Edition](https://epigraphy.packhum.org/text/336174), undated, physically different from W02. The fragment gives conjectural [Ἡ]ρακλέος and [(?)Παλ]άθαι Διενύσιος.

**Test:** Exact ΠΑΛΑΘΑΙ / ΔΙΕΝΥΣΙΟΣ search returns only two records globally: target and an Achaemenid-era Iranian record containing the unrelated spelling παλαθαι. Relaxed -αθαι followed by ΔΙ... returns only target in Italy/Sicily.

**Result:** The name Dionysios might explain Διενύσιος as an irregular spelling, but neither the surrounding word nor the grammatical relationship is established by a parallel; the Iranian hit is not useful. No independent support for the conjectural place/name Παλ-.

## W05 — Metapontion, father of boxer from Taras (PHI 329642, SEG 4.79)

[Earlier edition](https://epigraphy.packhum.org/text/329642), fourth/third century BC; [Moretti revision, SEG 34.1005](https://epigraphy.packhum.org/text/331274), c. 350–300 BC. The newer text supplies boxing as the event and preserves a father-name Μν[․․․․․ο]υ.

**Test:** Regionally only one full ΜΝ + five letters + ΟΥ match (187640, Roman-region Mνησιθέου; exact provenance/edition not checked), while globally there are 228. Explicit Doric-compatible Μνασίππου and Μνασάρχου both fit exactly; 23 global records attest these forms, including [207238](https://epigraphy.packhum.org/text/207238), Thessaly, c. 350–300 BC, Μνασάρχου. The victory-formula search Πυθοῖ καὶ Νεμέαι hits only two editions of this same stone.

**Result:** Multiple exact-length names remain; the newer revision's πὺξ should not be overridden by the old speculative Isthmian location. A compatible name is not evidence of who the individual was. No independent Tarentine athlete's father identification.

## W06 — Catania, hexametric honor for Severus (PHI 316200, IMC Catania 24)

[Edition](https://epigraphy.packhum.org/text/316200), late third/fourth century AD; [earlier IG XIV 502](https://epigraphy.packhum.org/text/140817). The city set up an honor for the agonothete Severus, then gives ὄφρα καὶ ἐσομένοισι / [—]․․․ΟΣΝΖΕΙ̣ βρο̣ / [τοῖσιν ...].

**Test:** The introductory phrase (with optional doubled sigma) has two global records: target and [PHI 141541](https://epigraphy.packhum.org/text/141541), undated epitaph for Telesilla, whose index ends with ὄφρα καὶ ἐσσομένοισι τεὸν κλέος ἄφθιτον εἴη (primary web edition unavailable). The specific ἐσομένοισι ... βροτοῖσιν pairing is unique to this target. The comparator gives a poetic fame/memory purpose, but its different surviving words cannot literally fill the Catanian traces.

**Result:** A commemoration-of-fame reading is contextually natural and supported by an independent indexed verse; no proposed complete hexameter is justified against the extant ΟΣΝΖΕΙ sequence. No metrical solution or new decipherment.

## W07 — Selinous, fragmentary personal name in curse tablet (PHI 340319, Bettarini Defixiones 4)

[Edition](https://epigraphy.packhum.org/text/340319), mid-fifth century BC. A partially damaged proper name reads [— —]․ι̣όνδ<α>ς, on a retrograde lead tablet.

**Test:** Regional full-name endings -ιονδας yield one independent record, [SEG 36.856](https://epigraphy.packhum.org/text/331413), Selinous c. 475–450 BC, another curse tablet giving Διόνδας(?) Piakios. Global search yields four additional names/records from Boeotia (e.g. Ἑρμαιόνδας, Στιόνδας and Χιλιόνδας in normalized forms). The shared city's near-contemporary curse context is an unusually close match.

**Result:** Διόνδας is a regional, contemporaneous, same-inscription-genre candidate for the broken name if the uncertain preceding letter was delta. However the comparator is itself marked uncertain, and the target has a left lacuna which could be part of a longer name. No same-person claim. This merits further checking of both lead tablets' photos and the specialist commentary.

**Edition follow-up:** Brugnone and Motta, [Italia Epigrafica Digitale, Sicilia (2017), record EDR155809](https://www.academia.edu/49104825/_A_Brugnone_D_Motta_Italia_Epigrafica_digitale_vol_9_Sicilia_2017), item 1649, still prints an unresolved prefix to the name, citing Bettarini 2005 pp. 25–27, no. 4, plate 4 and identifies Palermo Museum inventory 42573. The edition uses a different direction convention for the writing and explicitly marks the name as incomplete. The full [Bettarini corpus](https://iris.uniroma1.it/handle/11573/181559) has no attached file at its institutional catalogue; no physical photo consulted. This identifies a precise source for a future image check, not an established name.

## W08 — Akragas, alleged sanctuary prohibition (PHI 336052, SEG 49.1266,8)

[Edition](https://epigraphy.packhum.org/text/336052), Hellenistic reddish tile near the temple of Concordia. Proposed prose prohibits someone passing a boundary near a temple, followed by a possible penalty clause; several parts are marked doubtful.

**Test:** Exact παρά τὸν ὅρον, τοῦ ναοῦ βαινέτω, and the disputed ending ἀδικείσηται ἀζημίως each return only the target globally. The broader μηδείς ... ναοῦ and exact ἀζημίως likewise yield only target in the normalized corpus. Thus these are not independently recovered stock phrases in the searched orthography.

**Result:** No corpus evidence that the editor's suggested clause is conventional. Negative search is not evidence against a locally unusual rule or against variant spelling. The broken syntax and pre-firing inscription medium require contextual examination, not an invented legal formula.

## W09 — Akragas, archaic woman's disputed name (PHI 329470, IGASMG II² 88)

[Edition](https://epigraphy.packhum.org/text/329470), late sixth century BC, tufa block, personal name in genitive [․․]․το͂ς of daughter of Anchemachos. Existing alternatives [Φιλ]το͂ς(?) and [Φιν]το͂ς(?). [Manganaro revision](https://epigraphy.packhum.org/text/336044), early fifth century BC, instead reads [(?)Κλ]ετο͂ς, referring to the same monument.

**Test:** ΦΙΛΤΟΣ / ΦΙΝΤΟΣ / ΚΛΕΤΟΣ yields six global records including a particularly close archaic formula on a cup from Kamiros, [Tit.Cam.179](https://epigraphy.packhum.org/text/193510), c. 490–470 BC: Φιλτός ἠμι τᾶς καλᾶς ... (same possessive formula structure with the feminine owner). Other ΦΙΛΤΟΣ records may be the masculine name Philtos and cannot be treated as female genitives. ΦΙΝΤΩ exact nominative is indexed once, [334620](https://epigraphy.packhum.org/text/334620), Meligunìs Lipára 11,1 (2001) p. 180, Φιντώ χαῖρε; the full edition and date were not accessible. The local ΚΛΕΤΟΣ match is the same Akragas stone's revised edition, not an independent example.

**Result:** Φιλτώ has strong independent archaic formula/name support in the eastern Aegean, Φιντώ has a western island comparator but unverified date, and the later stone-specific reading Κλετώ would take precedence if its physical traces are confirmed. Thus the comparative test does not settle the name. No new reading.

## W10 — Selinous?, final name on Würzburg curse tablet (PHI 340329, Bettarini Defixiones 14)

[Edition](https://epigraphy.packhum.org/text/340329), c. 500–450 BC, attributed to Selinous. The final name is damaged with traces Ἀτ-όδας in the normalized index. [Original SEG 39.1021](https://epigraphy.packhum.org/text/331993) reads Ἀτό̣φδας and offers Ἀ<ν>τό̣φδας(?); [later readings in SEG 43.631(2)](https://epigraphy.packhum.org/text/332707) are editions of the same lead lamina.

**Test:** Candidate strings ἀτοφδας, ἀντοφδας, ἀτοδας, ἀντοδας, ἀτποδας yield two matching records globally, both editions of this tablet. Broader regionally attested -οδας endings return only unrelated lexical forms (e.g. πόδας). This is not an independent name attestation.

**Result:** No text-index support for a specific spelling or linguistic identity of this highly unusual name; do not force it into a familiar Greek name, particularly when the provenance itself is questioned.

## Extra solved control — Messina merchant (PHI 333757, SEG 31.835)

[Partial text](https://epigraphy.packhum.org/text/333757) contains an unclear sequence following the merchant's origin and ἐνθάδε. Exact global ἔμπορος ... ἐνθάδε produces three records, all of one physical text, including [I.Messina 95,34](https://epigraphy.packhum.org/text/313666), whose edition explicitly joins IG XIV 419 and 420 and reads Τυχαίων ἐνθάδε [κείμ]αι. This is a useful demonstration that edition/fragment joins can recover an apparent lacuna missed by index-only work. It is **already published**, and not counted among the ten uncertain targets.

## Result

Ten uncertain physical inscriptions; most useful follow-up W07 (same-city, same-date, same-genre name candidate, albeit both readings uncertain), W09 (independent archaic naming formula and local nominative support), and W02 (two genuinely independent fiscal-language comparanda). No established new reading. W01, W04, W08 and W10 exemplify why moving on is preferable to speculation. No contact, no commit.
