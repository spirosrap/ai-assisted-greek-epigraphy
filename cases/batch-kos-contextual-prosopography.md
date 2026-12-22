# Kos contextual and prosopographic investigation — 20 distinct damaged texts

Baseline 35da0781086dddca866b2a0fcb562020480c3e47. Selection confined to PHI region Cos and Calymna. All 20 target IDs absent from baseline cases/scripts; obvious alternate editions compared separately, not counted as new objects. This is a research screening, **not 20 decipherments**. No newly certain restored letters or verified novelty. No photograph of the target stones independently read in this pass. Current online editions consulted for strongest examples; other notes rely on corpus transcriptions and stated dates.

Corpus: 178,551 PHI records; flattened unaccented text. Queries remove brackets/parentheses and the undeciphered character marker 0 only for matching, preserve spacing unless explicit optional space; hence match counts include editorial supplements, duplicate editions, and sometimes textual variants. Query zero is not exhaustive negative on ancient spelling. Run `python3 scripts/batch_kos_contextual_prosopography.py --context`. 40 exact regex tests across regional and whole corpus.

## 1. [PHI 185589](https://epigraphy.packhum.org/text/185589) — 3rd c. BC

> [εδο]ξε ται βουλαι [θε]οδωρον θεο[γ]νιος αθηναιον [π]ροξ[εν]ον ημεν τας π[ολ]ιος τας κωιω[ν κ]αι αυτον και εκγονος ημεν δε αυτοις ες [κ]ων εσπλουν και εκπλουν και εμ πολεμωι και εν ειρηναι ασυλει και ασπονδει και αυτοις και χρημασιν.

- `θεοδωρον θεο ?γνιος local 2 185589,349591 global 2`
- `θεο ?γν[α-ω]* αθηναι local 2 185589,349591 global 2`

The named Athenian's damaged father's name is Θεό[γ]νιος; exact name plus ethnic searches return this decree and its newer edition IG XII.4.1 20 (349591), not independent proof. Restoration already published; no further patronymic secured. See https://epigraphy.packhum.org/text/185589.

## 2. [PHI 185859](https://epigraphy.packhum.org/text/185859) — 1st c. AD

> [ο δαμος ετειμασεν] [τον με]μοναρχηκοτ[α το δευτερο]ν λευκιον κοσσ[ινιον] [λευκι]ου υιον βασσ[ον ιερη ασκλαπιου και] υγιειας [---] [------------].

- `λευκιον κοσσινιον local 1 185859 global 1`
- `κοσσιν[α-ω]*.{0,20}βασσ[α-ω]* local 5 350395,185869,186017,185859,350573 global 5`

The pair Κοσσ[ίνιον] Βάσσ[ον] is supported by two independent family honors: IG XII.4.2 823 (350395=185869), a base for the son of Bassus (50–100 AD), and IG XII.4.2 999 (350573=186017), the mother's monument (1–50 AD), names Bassus Valerianus and his priesthood of Asklepios Caesar. Distinct objects and compatible family, not authority to extend the broken priesthood or supply an epithet. See https://epigraphy.packhum.org/text/350395 and https://epigraphy.packhum.org/text/350573; the modern honor for target is IG XII.4.2 1057, not a new finding.

## 3. [PHI 185648](https://epigraphy.packhum.org/text/185648) — 4th/3rd c. BC

> [γν]ωμα [προσταταν αλεξαν]δρον σφακιω[νος προξ]ενον και ευερ[γεταν ημεν] τας πολιος τα[ς κωιων και εκγ]ονους ημεν δε [αυτοις εσπ]λουν και εκπλ[ουν εμ πολεμωι] [και ε]ν ειραναι [ασυλει και] [ασπονδ]ει α[υτοις και χρημασι].

- `αλεξανδρον σφακιωνος local 1 185648 global 1`
- `σφακιων local 2 185648,349595 global 3`

Only the suffix -δρον and Σφακίω[νος] survive in the honoree's name. Later IG XII.4.1 24 (=349595) expressly leaves four letters before -δρον plus 4–5 for an ethnic after patronymic, withdrawing Segre's [Ἀλέξαν]δρον. Corpus exact Alexander pair only matches old edition, hence cannot recover father/son independently. https://epigraphy.packhum.org/text/349595.

## 4. [PHI 185699](https://epigraphy.packhum.org/text/185699) — 3rd c. BC

> [ε]δοξε ται βουλα[ι και τωι δαμωι] [γνω]μα προστ[αταν επειδη] πανταινος 0[----- ευνο]υς ε[στι -------] [-----------].

- `πανταινος local 3 349615,350024,185699 global 20`
- `πανταιν[α-ω]*.{0,60}προξεν local 0  global 2`

Pantaineinos/Pantainos is preserved as Πανταῖνος, but following ethnic/status lost. 349615 is alternate edition; 350024 a different long name roster, no patronymic or proxeny match. No identity or ethnic recovered.

## 5. [PHI 185716](https://epigraphy.packhum.org/text/185716) — 2nd/1st c. BC

> επι μοναρχου χρηστιωνος μην[ος] [υακ]ινθιου. γνωμη του κοινου [των περι τον 0]ιονυσον τ[εχνιτων των επι] [ιωνιας και] ελλη[σποντου ---] [--------------].

- `μοναρχου χρηστιωνος local 2 185716,349695 global 2`
- `τεχνιτων των επι ιωνιας και ελλησποντου local 3 185716,349822,185587 global 3`

The technitai association in the broken decree is independently attested in Sulla's letter (349822=185587, 81 BC). 349695 is same decree, restoring association with Dionysos Kathegemon and competitors; later supplemental wording is pre-existing and not confirmed from the target stone here.

## 6. [PHI 185718](https://epigraphy.packhum.org/text/185718) — 1st c. AD

> [επι] μοναρχου κλαυδιου [χαρ]μυλου μηνος αγριανιου [εδο]ξε τω δαμω τω φυξιω[τα]ν γνωμην αγορευσαντο [δαμ]αρχοι ισ[ο]κρα[της -] [-----------].

- `κλαυδιου χαρμυλου local 2 349689,185718 global 2`
- `δαμαρχοι ισοκρατης local 2 349689,185718 global 2`

Claudius [Χαρ]mylos and damarch Isokrates are consistent in same monument IG XII.4.1 118 (349689); no other person with exact combination, so neither the preceding damarch restoration nor second name inferred independently. https://epigraphy.packhum.org/text/185718.

## 7. [PHI 185728](https://epigraphy.packhum.org/text/185728) — 1st c. BC

> [----- σωσι]κλη[ς] σω[σι]κλεους δι[φ]ιλος ασ[κ]ληπιαδης προσηνης [--]θυωνος. πο[------] [-]χεν[--] μενων[--] [--]στ[--].

- `σωσικλης σωσικλεους local 2 185728,350063 global 3`
- `προσηνης [α-ω]*θυωνος local 1 350063 global 1`

Critical difference: newer IG XII.4.2 493 (=350063) explicitly reads Προσήνης Θύωνος (no missing prefix), and gives Diphilos and Asklepiades as homonyms β΄, not a father/son double name. Thus reject completion of [--]θυωνος by taking arbitrary compound names; existing modern correction, not novel. https://epigraphy.packhum.org/text/350063.

## 8. [PHI 185750](https://epigraphy.packhum.org/text/185750) — 3rd c. AD

> [------------] [--]ιιων[-- τ]ου προκα[θηγε]μονος θε [υ] ασκληπ[ιου] την αναστασιν τ[ου ανδρι]αντος ποιησαμενου του πατρος αυτου ποσειδ ωνιο[υ --] σωτηρ[------] [--------].

- `πατρος αυτου ποσειδ ?ωνιου local 1 185750 global 1`
- `προκαθηγεμονος θε[ο ]*υ ασκληπιου local 1 185750 global 1`

Father Poseidonios and cult title of Asklepios constrain syntax and office. The exact phrase occurs only in this broken Roman-period statue text, with internal word split; no second monument supplies the missing honoree.

## 9. [PHI 185759](https://epigraphy.packhum.org/text/185759) — 3rd c. BC

> [επι νεωποιου 0]ημητριου το[υ] [δεινος μηνος] ανθεστηρ[ιωνος] [--- εδοξε τηι] εκκλησιαι [επειδη ο δεινα ασκ]ληπιανακτ[ος] [--------]ημαρ[--] [-------------].

- `νεωποιου [α-ω]*ημητριου local 1 185759 global 1`
- `ασκληπιανακτ[α-ω]* local 1 185759 global 1`

The damaged newpoios Demetrios and -Asklepi-anaktos are unique in these literal combinations. Father names not recoverable; the 0 placeholder is not a theta/delta reading.

## 10. [PHI 185765](https://epigraphy.packhum.org/text/185765) — 4th c. BC

> εδοξε ται βο[υλαι] και ται εκκλη[σιαι] ιππολοχος ε[ιπε] [λε]ωστρατωι 0[--] [---------].

- `ιππολοχος ειπε local 2 349574,185765 global 2`
- `λεωστρατωι local 1 185765 global 1`

Honorific decree with proposer Hippolochos; IG XII.4.1 3 (=349574) retains [-]stratos, not old [Λε]ωστρατωι. This is a prior withdrawal, confirms search should not accept Leostratos as secure. Left/back preserved; no exact letter measurement in this analysis. https://epigraphy.packhum.org/text/349574.

## 11. [PHI 185792](https://epigraphy.packhum.org/text/185792) — 4th/3rd c. BC

> [εδοξε τ]αι βουλαι κα[ι] [ται εκκλ]ησιαι γνωμα [προστα]ταν υβλησι[ον ----]ωνος αλικαρ[νασση πρ]οξενον ημεν [-------]σ[-] [---------].

- `υβλησιον local 2 349588,185792 global 2`
- `υβλησι[α-ω]* local 2 349588,185792 global 26`

The rare name Ὑβλήσιον (Halikarnassian honorand) repeats only in the same monument's later edition 349588 regionally. No independent match for the lost patronymic, even despite global stem hits.

## 12. [PHI 185793](https://epigraphy.packhum.org/text/185793) — early 3rd c. BC

> [επι μοναρχου] πυθο[δωρου μηνος --] [ο δεινα] αρετα[κριτου ειπεν επειδη] [-----]ς πυθωνακ[τ]ος προξεν[ος] [εων τας π]ολιος εν τ[ε τ]οις προτερ[ον] [χρονοις ε]υνους ε[ων] διετελει τω[ι δαμωι ---------------].

- `μοναρχου πυθοδωρου local 1 185793 global 1`
- `πυθωνακτος local 2 185793,349596 global 20`

Pythodoros monarchical date and Pythonax patronymic constrain the decree. 349596 is alternate edition; no exact joint named person beyond target. No basis to reconstruct missing honoree or proposer.

## 13. [PHI 185799](https://epigraphy.packhum.org/text/185799) — 2nd c. BC

> [αρισ]τολαος αριστου [α]ντιοχευς [αρι]στεας [αρι]στολαου [αν]τιοχευς νικανδ[ρο]ς ονητορος σολευς ακεστος δαμοκρινευς ροδιος [αμε]ινιας διωνος [αχ]αιος εγ δυμας.

- `αριστεας αριστολαου local 2 350036,185799 global 2`
- `ακεστος δαμοκρινευς local 2 350036,185799 global 2`

Aristéas son of Aristolaos, Antiochian, paired with preceding Aristolaos son of Aristos gives an internal family hypothesis. 350036 = modern IG XII.4.2 466, same roster; Akestos Damokrineus confirms duplicate. No independent name proof. https://epigraphy.packhum.org/text/185799.

## 14. [PHI 185800](https://epigraphy.packhum.org/text/185800) — cf. KFF p. 136

> [-----]ς [-----] [----]ου 0 [-----] [-----] 0 [-----] [α]ρχοντος του πα[----] δαμασιλα του ο[-----] σωσου του τιμ[------] χοροκλεους του [-----] μηδειου του καρμ[----] [β]ασιλεννου του βα[σιλεννου] [φε]ιδωνος του φε[ιδωνος] [θα]ρσυμαχο[υ] τ[ου ---].

- `βασιλεννου του βασιλεννου local 2 350051,185800 global 2`
- `χοροκλεους local 2 350051,185800 global 3`

Basilennos son of Basilennos and Chorokles intersect only in 350051, the later edition of same list. Rare repeated patronymic cannot repair adjacent father names; inspect original width before proposing.

## 15. [PHI 185814](https://epigraphy.packhum.org/text/185814) — ca. 300-250 BC

> εδοξε ται βουλαι και ται [ε]κκλησιαι γνωμ[α] προσταταν επειδ[η ι]ων μενιππου 0[ιος] ευλογει [----] εμ ποησηι [--------].

- `ιων μενιππου local 5 317807,349589,186452,185814,319028 global 9`
- `μενιππου [α-ω]*ιος local 3 349589,185814,319028 global 33`

Two distinct objects produce deceptively strong exact pairing: Ion son of Menippos on the early 3rd-century BC decree (349589=319028=target), and the Cappadocian epitaph (317807=186452=IG XII.4.3 2179, 2nd/1st c. BC). IG XII.4.1 18 explicitly reads Χ[ῖος], calls the honoree a poet from Chios. Date and ethnic disprove the simple identity inference, not a new restoration. https://epigraphy.packhum.org/text/349589 and https://epigraphy.packhum.org/text/357304.

## 16. [PHI 185815](https://epigraphy.packhum.org/text/185815) — 1st c. BC

> [-----------] [---------]ον[-] [--------]ας[--]α ημητριου [----]νιος αντιπατρου [----]δοτος ματρο[δωρου] φιλοπ[α]τρις το β αθηνιππος σωκρατους νικομηδης μητροδωρου φιλοπατρις [νι]κιας γ του καλλι[σ]τρατου φιλοπα[τρις -----] [----------].

- `δοτος ματροδωρου local 1 185815 global 1`
- `νικιας γ του καλλιστρατου local 1 185815 global 1`

Broken -dotos Matrodorou and Nikias III son of Kallistratos are unique paired strings; possible names like Theudotos/Apollodotos not selected. No letter-count evidence to distinguish candidates.

## 17. [PHI 185816](https://epigraphy.packhum.org/text/185816) — 2nd c. BC

> [---------] οοιλ[-----] απολλοδ[-----] εκατωνυ[μος ---] σωστρατ[ος ----] [θ]ευκλης [----] [θε]υδοτος [----] [---]ητ[----] [---------].

- `εκατωνυμος local 7 350024,187448,350045,187375,185816,185592,350049 global 18`
- `θευδοτος local 27 186221,350026,186552,350031,350024,186595,185659,349649,349675,229591,350133,349935,185811,317879,349641,185816,349646,185627,350049,185785,208318,186599,350007,229506,349779,186238,349630 global 77`

Hekatonymos son of Prytanis occurs as Milesian in Kalymna civic texts (187448,187375), and 350045=185592 roster (300–250 BC in later edition). Target is early 2nd c. BC (350049 duplicate), exact Hekatonymos without patronymic. Could be repeated name, not same person or restored father's name; chronological mismatch decisive against identification without more.

## 18. [PHI 185832](https://epigraphy.packhum.org/text/185832) — 1st c. BC/1st c. AD

> [-----]ρατης μοσχ[ιωνος --] [-- μοσχιω]ν μοσχιωνο[ς ---] [------]υεπιου φιλ[ημονος] [------ ι]ππιας φιλη[μονος] [--------]ων [---------]ς του [---] [---------------].

- `ρατης μοσχιωνος local 1 185832 global 4`
- `μοσχιων μοσχιωνος local 1 185832 global 9`

Two adjacent entries end -rates Moschionos and Moschion Moschionos. Exact paired names unique regionally; global matches lack local/time bridge. No proof for prefix or familial relation beyond explicit patronymics.

## 19. [PHI 185846](https://epigraphy.packhum.org/text/185846) — 1st c. BC

> [χαι]ρυλος νικομαχου νεωτερος [παιδο]νομων υπερ τας των [παιδων] υγειας και ευταξιας [διι αλσει]ωι και αθανα αλσεια.

- `χαιρυλος νικομαχου local 2 185846,350167 global 2`
- `παιδονομων υπερ τας των παιδων υγειας local 2 185846,350167 global 2`

Chairylos son of Nikomachos junior and the health-of-boys paidonomos formula repeat in 350167 only, same stone. Existing restoration [Χαι]ρύλος is not independent; no proof of identity outside this dedication.

## 20. [PHI 185850](https://epigraphy.packhum.org/text/185850) — ca. 84-81 BC?

> [μιλησι]ων οι στρατευσαμενοι [εν τηι] αφρακτωι ναυαρχουν[τος απ]ελλειους του λεον[τισκο]υ τριηραρχουντος δε [-----]ου του παιωνιου επι[πλου] δε δημητριου του [----]ονικου γραμμα[τεω]ς δε δωσιθεου [του α]ναξιλεω απολ[λωνι] διδυμει σωτηρι.

- `απελλειους του λεοντισκου local 2 185850,350136 global 2`
- `δωσιθεου του αναξιλεω local 2 185850,350136 global 2`

The naval commanders Apelleus Leontiskos and Dositheos Anaxileos are same stone in 350136 (IG XII.4.2 566, wider 150–50 BC date). Segre's target specifies 5 lost letters before -ου for trierarch and 4 for -ονίκου; no independent occurrence of commander pair. No restoration of the names or narrower date possible. https://epigraphy.packhum.org/text/185850.
