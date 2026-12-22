# Sweep 16: Aegean contextual inscriptions — 100 screened inscription records

25 each Chios, Lesbos/Nesos/Tenedos, Rhodes/S. Dodecanese, Kos/Calymna collection. Baseline 7af5b6388649d9731165fd612e8f69103da4865a; all target IDs absent from baseline cases/scripts, even as comparanda. Alternate editions found in queries are not counted as separate targets. Selection records actual damaged passages; some PHI collections include objects of uncertain findspot. No fresh archaeological object inspection; no verified new decipherments. Primary published transcriptions and independent material/scholarly evidence consulted for leading examples below. These are 100 **screening attempts**, not 100 solved inscriptions.

Corpus 178,551 records. Two target-specific normalized regex searches each (200 total), both locally and globally. Normalization strips brackets/parentheses/uncertain 0 marker for matching only; includes editorial supplements, variant editions, and homonyms, not intrinsically independent surviving text. Run `python3 scripts/sweep16_aegean.py --context`. All regional hit IDs recorded; global totals reflect the regex, not exhaustive variant searches.

**Worth checking:** 246542 corpus date blank, putative consular dating 148 CE independently corroborated; 246537 paired Theodotos names, 138550 Agesipolis pair and 138589 Timokleidas pair are tentative prosopographic leads. 185830 independent named roster verifies the already published praenomen Quintus. 74769 and 185861 are rediscoveries of existing corrected texts, not novel repairs.

## Chios

### 1. [PHI 246404](https://epigraphy.packhum.org/text/246404) — undated in corpus

> [ν]ομους [- επει]δη εν π[-] [ε]δοξεν [-] ωνεοδ[-] δημωι α[-] ενδεκα [-] [π]ασαις σ[-] εαν δε μη [-] ειναι τας μ[-] τον βωμ[ον -] [ν]ας.

**Problem:** Broken decree: altar and eleven, not enough to supply official or rule.

- `ωνεοδ local 1 246404 global 1`
- `τον βωμον local 1 246404 global 634`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 2. [PHI 246454](https://epigraphy.packhum.org/text/246454) — undated in corpus

> μητιχος εορυδικος φιλιστης φανοδικο[ς] ιθων αθηνιχος.

**Problem:** Names and paired patronymics, test list identity.

- `μητιχος εορυδικος local 1 246454 global 1`
- `φιλιστης φανοδικος local 1 246454 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 3. [PHI 246468](https://epigraphy.packhum.org/text/246468) — undated in corpus

> [υπερ βασιλ]εως πτολεμαι[ου] [και βασιλισσ]ης αρσινοης.

**Problem:** Co-regent formula with both names, test dating specificity.

- `βασιλεως πτολεμαιου local 1 246468 global 407`
- `βασιλισσης αρσινοης local 1 246468 global 47`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 4. [PHI 246483](https://epigraphy.packhum.org/text/246483) — undated in corpus

> [-]σκαις[-] [- φ]υσει δε -[-] [ιερ]εις κατα γεν[ος -] απολλωνος π[υθιου -] και ευχαριστ[ηριον -].

**Problem:** Look for priestly hereditary group in cult honor; no genos name assumed.

- `ιερεις κατα γενος local 1 246483 global 1`
- `απολλωνος πυθιου local 1 246483 global 81`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 5. [PHI 246484](https://epigraphy.packhum.org/text/246484) — undated in corpus

> θεοις [-] απολλω[νι -] κατα επιτ[αγην] κοιντος [-] τιανος κ[-] τια και τι[-] συνκαθιε[ρωσαν] το κρηπιδ[ωμα ].

**Problem:** Building dedication by Quintus and partners, test rare formula.

- `κοι[ν]τος.{0,20}τιανος local 1 246484 global 5`
- `συνκαθιερωσαν.*κρηπιδωμα local 1 246484 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 6. [PHI 246512](https://epigraphy.packhum.org/text/246512) — undated in corpus

> [ε]υκ[ρ]ιτος [η]ρακλ[ει] και διονυσωι ε[υχην ].

**Problem:** Personal name and two cult recipients.

- `ευκριτος.{0,20}ηρακλει local 1 246512 global 2`
- `ηρακλει και διονυσωι local 1 246512 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 7. [PHI 246519](https://epigraphy.packhum.org/text/246519) — undated in corpus

> [α]υλος τυλλιος α[-] γυμνασιαρχησα[ς] ερμηι και ηρακλε[ι ].

**Problem:** Broken cognomen in Roman gymnasiarch dedication.

- `αυλος τυλλιος local 1 246519 global 1`
- `γυμνασιαρχησας ερμηι και ηρακλει local 1 246519 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 8. [PHI 246537](https://epigraphy.packhum.org/text/246537) — undated in corpus

> [-]ον θεοδο[τος] [- θε]οδοτου ο νεωτε[ρος] [- βω]μον θεοις πασι.

**Problem:** Repeated patronymic and junior status.

- `θεοδοτος.{0,20}θεοδοτου local 2 246537,246439 global 18`
- `ο νεωτερος.{0,20}βωμον local 1 246537 global 1`

Chios 149 (https://epigraphy.packhum.org/text/246537) prints father [Θε]οδότου?; independent Chios 57 CIG2214 (https://epigraphy.packhum.org/text/246439) names Θεόδοτος Θεοδότου, winner of wrestling among older ephebes. Exact pair local elsewhere only there; compatible onomastics substantiate candidate but junior qualifier and unknown chronology prevent identity.

### 9. [PHI 246542](https://epigraphy.packhum.org/text/246542) — undated in corpus

> [-] φαιανιος σαβεινος ανεθηκεν βελλικωι ορκουατωι και σαλουι[ωι] [ι]ουλιανωι υπατοις.

**Problem:** Consular pair and dedicant, seek independent dating.

- `φαιανιος σαβεινος local 1 246542 global 1`
- `βελλικωι ορκουατωι και σαλουιωι ιουλιανωι local 1 246542 global 1`

The consular pair is independently attested by a Roman brick dated 148 CE, Louvre Cp5879 https://collections.louvre.fr/en/ark:/53355/cl010267128 and G. Camodeca ZPE112 (1996), p236, https://www.uni-koeln.de/phil-fak/ifa/zpe/downloads/1996/112pdf/112235.pdf (CIL XVI95). Thus precise year 148 CE (ordinary consulship) can be assigned to the corpus's undated record on the printed reading. Known consular synchronism, not newly deciphered letters; target primary page inaccessible in this pass, no autopsy.

### 10. [PHI 246551](https://epigraphy.packhum.org/text/246551) — undated in corpus

> τον αυτοκρατορ[α] γαιον ιουλιον γαιο[υ] υιον καισαρα αρχιερεα υπατον κ[α]ι δικτατορα το δευτερον ευεργετην οντα κ[α]ι σ[ωτηρα] [π]α[ντων των ελληνων ].

**Problem:** Title and ordinal fix imperial identity/date, not missing formula.

- `καισαρα αρχιερεα υπατον local 1 246551 global 1`
- `δικτατορα το δευτερον local 1 246551 global 3`

Julius Caesar as dictator for second time constrains 48–47 BCE title window, but precise date requires full titulature; no independent local record, do not fill ethnic/praise letters.

### 11. [PHI 246554](https://epigraphy.packhum.org/text/246554) — undated in corpus

> [η] φιλοσ[ε]βασ[τ]ο[ς γερου]σια [τ]ο[ν μεγι]σ[τον] θ[εον και] σωτ[ηρα] της οι[κ]ουμενης αυτοκρατορος θεου υιον [-------]ν αυτοκρατορα [νερουαν] τραιανον καισαρα.

**Problem:** Title of gerousia and emperor, lost epithet.

- `φιλοσεβαστος γερουσια local 1 246554 global 6`
- `νερουαν τραιανον καισαρα local 1 246554 global 28`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 12. [PHI 246567](https://epigraphy.packhum.org/text/246567) — undated in corpus

> ο δημος ε[σ]τησεν νικησαντα θεοφανια [π]αιδας πυγμην ρωμαια τα εγ κω ηραια τα εν αργει σωτηρια τα εν δελφοις θεοφανια ανδρας εφεσεια αγενειους.

**Problem:** Competition sequence, athlete unnamed.

- `θεοφανια παιδας πυγμην local 1 246567 global 1`
- `θεοφανια ανδρας εφεσεια local 1 246567 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 13. [PHI 246569](https://epigraphy.packhum.org/text/246569) — undated in corpus

> [-] [ετειμη]σαν διο[γενην] θεομνιδος [εικ]ονι χαλκηι.

**Problem:** Bronze statue and damaged name pairing.

- `διογενην θεομνιδος local 1 246569 global 1`
- `εικονι χαλκηι local 1 246569 global 126`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 14. [PHI 246602](https://epigraphy.packhum.org/text/246602) — undated in corpus

> [ιερ]οποιος καθ ο εισηγησ[ατο αυτ]ος ψηφισμα και εκυρωσεν εκ των ιδιων κατεσκευασ[ε] [τ]α δεκα βαθρα τω δημω.

**Problem:** Unusual ten steps/platforms, not automatically another construction.

- `κατεσκευασε τα δεκα βαθρα local 1 246602 global 1`
- `ιεροποιος καθ ο εισηγησατο local 1 246602 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 15. [PHI 246603](https://epigraphy.packhum.org/text/246603) — undated in corpus

> [-]εκαιν[ις]εν και την εισαγωγην των υδατων εποιησατο ε[ις τα]ς [της] πολεως χρηας και την κρηνην ανεθηκεν εκ των ιδιων τ[-].

**Problem:** Imported water supply and fountain dedication.

- `εισαγωγην των υδατων local 1 246603 global 1`
- `κρηνην ανεθηκεν local 1 246603 global 2`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 16. [PHI 246608](https://epigraphy.packhum.org/text/246608) — undated in corpus

> [-------- οι αρξαντες εν] [τ]ωι [επι του - στεφα]νηφο[ρου ενιαυτωι τιβε]ριος κλ[αυδιος ---------] δου θε[ο- του -] ασκλ[ηπιαδης του -] γαιος [---------------] [--]ο[-].

**Problem:** Office date and Claudian fragment; no exact patronymic.

- `στεφανηφορου ενιαυτωι τιβεριος local 1 246608 global 1`
- `ασκληπιαδης του local 1 246608 global 3`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 17. [PHI 246611](https://epigraphy.packhum.org/text/246611) — undated in corpus

> απολλωνιος απολλωνιου στεφανηφορος [απ]οδειχθεις εις τον ενιαυτον τον μετα στεφανηφορον βασιλεα ροιμηταλκην εδωκεν τω δημω δωρεαν της στεφανηφοριας εις σ[ιτ]ου ωνην δραχμας μυριας.

**Problem:** Rare monarch and grain donation.

- `στεφανηφορον βασιλεα ροιμηταλκην local 1 246611 global 1`
- `εις σιτου ωνην δραχμας μυριας local 1 246611 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 18. [PHI 246614](https://epigraphy.packhum.org/text/246614) — undated in corpus

> [-] ανδρειου 0[-]ιας[-] [-]ν η προσοδος υπαρ[χ -] [κατασκε]υην χρυσων τε και αργυ[ρων] [σκευ]ων των ανατεθησομε[νων] [τοις θε]οις.

**Problem:** Gold and silver ritual vessels, syntax only.

- `σκευων των ανατεθησομενων local 1 246614 global 1`
- `χρυσων τε και αργυρων local 1 246614 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 19. [PHI 246638](https://epigraphy.packhum.org/text/246638) — undated in corpus

> [--]αλτ[εω]ν α[πο] της τριτης στη[λ]ης εχρι ταοτης [τ]ης στηλης.

**Problem:** Unclear word stem alongside third stele, avoid filling uncertainty.

- `της τριτης στηλης local 1 246638 global 1`
- `αλτεων local 1 246638 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 20. [PHI 246661](https://epigraphy.packhum.org/text/246661) — undated in corpus

> [ερμη - ατλαν]τιδος εκγονε μα[ιας] [-] γυμνασιων [- αμφι παρ]ασταδι τηιδε [- α]ρετας [-ομε]νος μετ ομηρ[ον] [- ε]πηλθε πο[λιν ].

**Problem:** Metrical Hermes address, compare context rather than force poem.

- `τιδος εκγονε μαιας local 1 246661 global 1`
- `γυμνασιων.*ομηρον local 1 246661 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 21. [PHI 246662](https://epigraphy.packhum.org/text/246662) — undated in corpus

> [αγ]αθοκληας τοδε ση[μ ητις ξε]νε ευσεβες ουσα βαινει φ[ερσεφο ν]ας κυανεον θαλαμον τεκ[να τε] κνων ελιπεν και ανδρα φιλο[στορ] γουντα κληρονομον παντω[ν και] χρυσηον στεφανον.

**Problem:** Personal name and Persephone death motif.

- `αγαθοκληας local 1 246662 global 3`
- `κυανεον θαλαμον local 1 246662 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 22. [PHI 246666](https://epigraphy.packhum.org/text/246666) — undated in corpus

> εσλη[ς] τοτο γυναικος οδον παρα τηνδε το σημα λεωφορον ασπασιης εσ[τ]ι καταπθιμ[εν]ης οργης δ α[ντ] αγαθης ευω[πι]δης τοδε μν[η]μα αυτη επεστησεν το παρακοιτις εην.

**Problem:** Epitaph spouse and name.

- `ευωπιδης local 1 246666 global 3`
- `παρα τηνδε το σημα local 1 246666 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 23. [PHI 246692](https://epigraphy.packhum.org/text/246692) — undated in corpus

> ιερ[ον] ζανος φαντηρος καταιβατεω εονικο[ς] [σ]υρηκοσ[ιος ].

**Problem:** Unusual Zeus cult title and restored ethnic.

- `ζανος φαντηρος local 1 246692 global 1`
- `καταιβατεω local 1 246692 global 2`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 24. [PHI 246742](https://epigraphy.packhum.org/text/246742) — undated in corpus

> δωρις τω [εαυτ]ης ανδρι δι[οδ]ωρω χρηστ[ε] χαιρε.

**Problem:** Female commemorator and husband's name.

- `δωρις τω εαυτης ανδρι local 1 246742 global 1`
- `ανδρι διοδωρω local 1 246742 global 2`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 25. [PHI 246788](https://epigraphy.packhum.org/text/246788) — undated in corpus

> [απ]ολλωνιδης απολλωνιδου του μεγωνος ο προτερον χρηματιζων τιμανδρος ονησικρατου μεγωνι ηρωνι πλουτοδοτηι.

**Problem:** Former name and adopted cult patronymic.

- `απολλωνιδης απολλωνιδου του μεγωνος local 1 246788 global 1`
- `τιμανδρος ονησικρατου local 1 246788 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

## Lesbos, Nesos, and Tenedos

### 26. [PHI 74643](https://epigraphy.packhum.org/text/74643) — undated in corpus

> -ιδε[----]ον τοις [εξ]ετασταις οναλισκοντας στατηρας εξηκοντα πομπευην δε και βουθυτην πρυτανιν διδωσθαι δε απο τω[ν εξ]ηκον[τα στατηρων -----].

**Problem:** Sixty stater expense, ritual offices.

- `εξετασταις οναλισκοντας στατηρας εξηκοντα local 1 74643 global 1`
- `βουθυτην πρυτανιν local 1 74643 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 27. [PHI 74661](https://epigraphy.packhum.org/text/74661) — IG XII,Suppl. p. 6

> κατ αξιαν τοι[ς] στροτα[γοις προθεμε]ναι τω δαμω.

**Problem:** Fragmentary decree, administrative formula.

- `τοις στροταγοις local 8 75495,75353,74661,323510,74642,74641,75466,75489 global 12`
- `προθεμεναι τω δαμω local 1 74661 global 1`

Seven other regional instances of dialect στραταγός confirm generic office; unique second phrase precludes specific tie. Short supplement not counted as a new reading.

### 28. [PHI 74675](https://epigraphy.packhum.org/text/74675) — undated in corpus

> ----- [στ]ησαμεν[---] τοις δε ανδρεσ[σι --- αυ]τοκρατορος εις [---] εοισας αυτω [--- ευ]τακτον διετηρει [---]ο σπουδας και [προθυμιας ουδεν ελλειπων ---] των ερετρ[ιεων ---].

**Problem:** Unknown honorand linked to Eretria if reading correct.

- `ευτακτον διετηρει local 1 74675 global 1`
- `των ερετριεων local 1 74675 global 7`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 29. [PHI 74710](https://epigraphy.packhum.org/text/74710) — undated in corpus

> [--- ε]πειδη πο[ταμων λεσβωνακτος ---] --- αποδειξεις π[οιουμενος ---] [--- εαυτον παρε]χομενος επι τηι ------ αν[δ]ρος ---[---].

**Problem:** Statesman Potamon name and public service.

- `ποταμων λεσβωνακτος local 6 74818,74710,74689,74684,74697,74683 global 6`
- `αποδειξεις ποιουμενος local 1 74710 global 4`

Other Potamon records 74689/74684/74697/74683/74818 confirm named local statesman; distinct decrees, not missing sentence. Exact honor formula unique locally.

### 30. [PHI 74729](https://epigraphy.packhum.org/text/74729) — undated in corpus

> ------------- τα υπα τας βολ[λας] [--- τ]α εισω πολει προς τ[α -] --- ταν εριβοιαν ταν [--] [--- τα]ς προαροσιας το[---] ---σεν και εθυρωσε[ν] --- τω ζοννυσω τω [--- αφ]ροδειταν ορθρου [--- κ]αι μαιμακτηρσι τα[-].

**Problem:** Ritual calendar and autumn sacrifices.

- `τας προαροσιας local 1 74729 global 1`
- `μαιμακτηρσι local 1 74729 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 31. [PHI 74733](https://epigraphy.packhum.org/text/74733) — undated in corpus

> θεος. τυχα αγαθα. ο κε θελη θυην επι τω βωμ[ω] τας αφροδιτας τας πειθως και τω ερμα θυετω [----------] ιρηιον οττι κε θελη και ερσεν και θηλυ πλ[α]γ χοι[ρω] και ορνιθα ο[τ]τι[να κε θελη]. --------------.

**Problem:** Persuasion cult, sacrificial exclusion.

- `αφροδιτας τας πειθως και τω ερμα local 1 74733 global 1`
- `πλαγ χοιρω local 1 74733 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 32. [PHI 74750](https://epigraphy.packhum.org/text/74750) — undated in corpus

> -σ----ος----μων--- -ραμ--- [σ]εκουν[δος ---] οπλιο[ς ---] το κοιν[ον ---] ματροδω[ρ]ο[ς ---] [γ]ν πομ[πηιος ---] [α]ργεντο----κιλνος--- [δομε]στιχος -----ροσγα---.

**Problem:** Fragmentary roster with Roman nomen and names.

- `ματροδωρος local 2 74750,75338 global 21`
- `γν πομπηιος local 1 74750 global 1`

Regional Matrodoros 75338 is not a second pairing to Gn. Pompeius; no independent fragment join.

### 33. [PHI 74752](https://epigraphy.packhum.org/text/74752) — undated in corpus

> [αρτεμι]δι ---σια[ς] [---ει]ος [--- τον πα]ιδα [---]--[-].

**Problem:** Votive for child, personal names missing.

- `αρτεμιδι.*τον παιδα local 1 74752 global 1`
- `αρτεμιδι.{0,30}σιας local 1 74752 global 5`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 34. [PHI 74755](https://epigraphy.packhum.org/text/74755) — undated in corpus

> [---]ναξ κ-[---] [απο]λλωνι. [ ---ο]υς εποησε.

**Problem:** Cult and maker inscription, no full name.

- `ναξ.*απολλωνι local 2 75480,74755 global 224`
- `απολλωνι.*εποιησε local 0  global 90`

75480 is a different Apollo formula, broad regex spans text; second pattern fails even on target because suffix is separated. No candidate.

### 35. [PHI 74769](https://epigraphy.packhum.org/text/74769) — undated in corpus

> [μεγαλ]α θεω αρτεμιδι θε[ρμ]ια ομονοια τε[λ]εσφορος συμ[φ]ορω και φλ. τυχα [τ]αν χαλκιαν εικο[ν]α κατταν επιτα[γα]ν και χρηματισ[μ]ον αυτας οντε[θει]κοντες και το [τας θε]μιδος παν---------.

**Problem:** Divine title and votive name pair.

- `αρτεμιδι θερμια ομονοια local 2 322710,74769 global 2`
- `ομονοια τελεσφορος local 2 322710,74769 global 2`

Alternate joined edition SEG 26.891 (https://epigraphy.packhum.org/text/322710) explicitly joins IG XII.2 108+109, R. Hodot EAC5 (1976) 32. Changes [μεγάλ]α θέω to [Ζ]αθέῳ; extends ending to Aphrodite and shoe-workers' joint dedication. This is a prior published repair and join, not new. Older print https://epigraphy.packhum.org/text/74769.

### 36. [PHI 74778](https://epigraphy.packhum.org/text/74778) — undated in corpus

> ηρακλειδας διονυσικλη ιερατευσαις ασκλαπιω χαριστηρι[ον].

**Problem:** Priest's name and relationship.

- `ηρακλειδας διονυσικλη local 1 74778 global 1`
- `ιερατευσαις ασκλαπιω local 1 74778 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 37. [PHI 74786](https://epigraphy.packhum.org/text/74786) — undated in corpus

> θεω υψιστω 0 αιλιος αρριανος αλεξανδρος βουλευτης δακιας κολωνειας ζερμιζεγ[ε]θουσης ευχη[ν] ανεθηκεν.

**Problem:** Dacian councilor and place.

- `αιλιος αρριανος αλεξανδρος local 1 74786 global 1`
- `κολωνειας ζερμιζεγεθουσης local 1 74786 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 38. [PHI 74794](https://epigraphy.packhum.org/text/74794) — undated in corpus

> [---]0-[---] [--- πα]τρωιον [--- ει]ρανας και [---]ων δοτη[ρα].

**Problem:** Peace-giver deity fragment; test later edition.

- `πατρωιον.*ειρανας local 1 74794 global 1`
- `ειρανας και.*δοτηρα local 2 74795,74794 global 2`

74795 is same object (IG XII Suppl. p18), already offers Δί[α πα]τρώιον and [ἐά]ων; no separate witnesses, no new repair.

### 39. [PHI 74799](https://epigraphy.packhum.org/text/74799) — undated in corpus

> διοφαντος και [α]σ[κ]ληπιοδωρος και τετρηνιος και θοας.

**Problem:** Two names plus unusual grouping.

- `διοφαντος και ασκληπιοδωρος local 1 74799 global 1`
- `τετρηνιος και θοας local 1 74799 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 40. [PHI 74800](https://epigraphy.packhum.org/text/74800) — undated in corpus

> ιονυς---ωουσα-λ---ζετ-- πονπηιο[υ 0]υρω[ν]ος θυγατη[ρ ιε]ρεια πνιστ[ι]ας.

**Problem:** Uncertain female priestess's father.

- `πονπηιου.{0,15}υρωνος local 1 74800 global 1`
- `θυγατηρ ιερεια πνιστιας local 1 74800 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 41. [PHI 74804](https://epigraphy.packhum.org/text/74804) — undated in corpus

> γναιω πο[μπ]ηιω γναιω υιω μεγαλω αυτοκρατορι σωτηρι και ευεργε[τα] [και κτιστα τας πολιος].

**Problem:** Known honor formula for Pompey; distinguish bases vs copies.

- `πομπηιω γναιω υιω μεγαλω local 2 75388,74804 global 2`
- `σωτηρι και ευεργετα και κτιστα local 3 74823,74827,74804 global 3`

75388 exact name/parentage and other Pompey monuments 74823,74827 share the honor formula. Roman general identity is already accessible; no support for any more lost words.

### 42. [PHI 74816](https://epigraphy.packhum.org/text/74816) — 2 BC-14 AD

> [αυτ]οκρατορι καισαρι [θεω] υιω σεβα[στω πα]τρι τας πατριδος.

**Problem:** Augustan titulature and paternal epithet.

- `καισαρι θεω υιω σεβαστω local 1 74816 global 1`
- `πατρι τας πατριδος local 1 74816 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 43. [PHI 74818](https://epigraphy.packhum.org/text/74818) — 27 BC-14 AD

> [ποτ]αμων λεσ[βων]ακτος ο δια [βιου ιερευς ---] θεω σεβαστω [κ]αισα[ρ]ι.

**Problem:** Named lifetime priest, incomplete title.

- `ποταμων λεσβωνακτος local 6 74818,74710,74689,74684,74697,74683 global 6`
- `δια βιου ιερευς local 1 74818 global 28`

Potamon's name corroborated in unrelated honors including 74710, but lifetime priest wording appears only here in region; deity/title gap not filled by matching person alone.

### 44. [PHI 74832](https://epigraphy.packhum.org/text/74832) — undated in corpus

> γαιω καισαρι και λευκιω καισαρι τοι[ς] παιδεσσι τω σεβαστω θεω καισαρος αγιμονεσσι τ[α]ς νεοτατος. μαρκω αγριππα θεω [σ]ωτηρι και κτιστα τας πολιος και τω παιδι αυτω μαρκω αγριππα παιδοπαιδι δε τω σεβαστω.

**Problem:** Multiple honors to Augustan princes, and Agrippa's son.

- `αγιμονεσσι τας νεοτατος local 1 74832 global 1`
- `μαρκω αγριππα παιδοπαιδι local 2 74834,74832 global 2`

74834 has Agrippa and grandson of Augustus, same royal kinship formula, separate record only if support verified. The title may fill known parallel, no novel repair.

### 45. [PHI 74874](https://epigraphy.packhum.org/text/74874) — 38-41 AD

> [γαιον καισαρα] σεβαστον αυτοκρατ[ορα] [γερ]μανικον [πατερα πατριδ]ος διης ο ιρευς --- [--- και αγ]ωνοθετας αυτ[οκρατορος καισαρος δι]ος ολυμπι[ω σεβαστω].

**Problem:** Gaius titles and honorand's priestly role.

- `γερμανικον πατερα πατριδος local 1 74874 global 3`
- `καισαρος διος ολυμπιω local 1 74874 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 46. [PHI 74892](https://epigraphy.packhum.org/text/74892) — undated in corpus

> [ο δαμος] [---------- αρισ]τονι[κω ----------] τερω[---------- αρε]τας ε[νεκα και ευνοιας τας ες] αυτο[ν].

**Problem:** Unclear name before honor formula.

- `αριστονικω local 1 74892 global 20`
- `αρετας ενεκα και ευνοιας τας ες local 1 74892 global 56`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 47. [PHI 74908](https://epigraphy.packhum.org/text/74908) — 138-161 AD

> α βολλα και ο δαμος φλ. πουπλικι αν νικομα χιδα βα ταν παιδα διννο μαχ[ω] και 0[ρ]οκλας των ευεργε ταν και απο προγονων ευεργεταν και κτισταν τας πολιος αμμεων ταν δι αιωνος πρυτανιν αρετας ενεκα παισας.

**Problem:** Female lifetime prytany, patronymic and mother.

- `πουπλικι.{0,20}νικομα.{0,20}χιδα local 1 74908 global 1`
- `διννο.{0,20}μαχω local 1 74908 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 48. [PHI 74914](https://epigraphy.packhum.org/text/74914) — undated in corpus

> αγαθα τυχα. [α] βολλα και ο δαμος λαιλιον κλ. ρουφον τον ειρεα και αρχειρεα και αγωνοθεταν και πα[να]γυριαρχαν τας θερμιακας παναγυριος ευσεβηας μεν τας προ[ς τοι]ς θεοις φιλοτιμ[ιας δ]ε προς ταν πατριν.

**Problem:** Exact civic cult career and name.

- `λαιλιον κλ. ρουφον local 1 74914 global 1`
- `παναγυριαρχαν τας θερμιακας local 6 74920,74918,74919,74917,74914,74915 global 6`

Several other Thermia festival honor inscriptions 74915/74917/74918/74919/74920 show the same priestly career titles; 74917 and 74918 are variant editions, the others not automatically identical. No missing personal details inferred.

### 49. [PHI 74925](https://epigraphy.packhum.org/text/74925) — undated in corpus

> αγαθα τυχα. α βολλα και ο δαμος ετειμασσεν αυρ. α[ρτ]εμιδωρον τω μεναιω βολλευταν αγωνοθετησαντα και πανηγυριαρχησαντα ενδοξως και φιλοτειμως.

**Problem:** Honor of Aurelius Artemidoros with patronymic.

- `αρτεμιδωρον τω μεναιω local 1 74925 global 1`
- `αγωνοθετησαντα και πανηγυριαρχησαντα local 1 74925 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 50. [PHI 74932](https://epigraphy.packhum.org/text/74932) — undated in corpus

> [----ο]ν τον πατερα [--- θεαν ε]υε[τ]ηριαν σεβαστ[αν] -------- επιταγα ------- βιω [α]υτων.

**Problem:** Heavily broken imperial cult honor.

- `θεαν ευετηριαν σεβασταν local 1 74932 global 1`
- `ευετηριαν local 1 74932 global 10`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

## Rhodes and S. Dodecanese

### 51. [PHI 138535](https://epigraphy.packhum.org/text/138535) — Corrigenda, p. 206 (G. Kaibel)

> τον εστω δε τω[ι δρασαντι δικη εκ] [τ]ων θεων ο δε δουλ[ος μαστιγουσθ]ω.

**Problem:** Legal sanction, test known text variants.

- `εστω δε τωι δρασαντι δικη local 1 138535 global 1`
- `ο δε δουλος μαστιγουσθω local 2 138535,138534 global 3`

138534 contains expanded text and same sanction, correction/related fragment in Corrigenda; not an independent witness. No old duplicate targeted elsewhere.

### 52. [PHI 138541](https://epigraphy.packhum.org/text/138541) — undated in corpus

> περικλης παιωνιου διοδοτος [ι]ατροκλεους εκαταιος αντιγενους αθηναιος αθηναιο[υ] θεοκλης κλεανακτος γραμματευς αριστιδης αρτε[μι]δωρου υπηρεται [ι]ασων επιγονος ιασονος θευδας.

**Problem:** Committee roster, damaged patronymic.

- `περικλης παιωνιου local 1 138541 global 1`
- `διοδοτος ιατροκλεους local 1 138541 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 53. [PHI 138542](https://epigraphy.packhum.org/text/138542) — cf. Corrigenda, p. 206

> [-]--[---------- σαρ]απιος στρατιππος. ασ[κλαπιου απο]λλοδοτος β ιστανιος. ηρακλευ[ς κ]αθ υ δαιφρονος. αριστομε[νευς ---] [--]ς του μοιωνιδ[ευς νεοπολ]ιτας. κορυβαντω[ν] [θεων σ]αμ[ο]θρακω[ν ---].

**Problem:** Cult list, possible membership associations.

- `σαραπιος στρατιππος local 1 138542 global 1`
- `κορυβαντων.*σαμοθρακων local 1 138542 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 54. [PHI 138550](https://epigraphy.packhum.org/text/138550) — undated in corpus

> [----------] πετ[--------]ναγο[ρα] μενεστρατος εξακε[στου] αγησιπολις αγησιπο[λιος] καθ υοθεσιαν δε αγεμαχου. αγησιαναξ κλε[ι]νι[α] κλειτανωρ σωκρατ[ευς] αριστοκριτος ιερων[ος].

**Problem:** Adoption names in roster.

- `μενεστρατος εξακεστου local 1 138550 global 1`
- `αγησιπολις αγησιπολιος local 2 193039,138550 global 2`

Independent SEG43.526 193039, c100 BCE, names Ἁγησίπολις Ἁγησιπόλιος Βράσιος as kyrios of Pantakleia. Target IG XII.1 16 undated names same pair with adoptive father Agemachos, no demotic survives. Rare paired coincidence plausible relationship or identical citizen but not proof; official editions https://epigraphy.packhum.org/text/138550 and https://epigraphy.packhum.org/text/193039. Do not insert Brasios.

### 55. [PHI 138551](https://epigraphy.packhum.org/text/138551) — undated in corpus

> [--------] [----]λιος[--] [-] παγια. τιμοθ[εος] [εξ]ακεστου [νεττ]ιδας [καθ] υο[θεσιαν δε --] [----------].

**Problem:** Adopted name, test family with other list.

- `τιμοθεος εξακεστου local 1 138551 global 1`
- `νεττιδας local 14 190531,192155,190970,192154,138746,191463,138551,190977,139309,190211,139442,191145,193545,193594 global 19`

Several Nettidai attestations support clan/demotic vocabulary; another new target 138550 has different Menestratos Exakestou, not same father proven; no additional personal identity.

### 56. [PHI 138552](https://epigraphy.packhum.org/text/138552) — undated in corpus

> [--]ρος[-------------] [αν]θης διονυσιου θυσ[σανουντιος] κρα[τ]ιδας αριστωνος [λ]αδα[ρμ]ιο[ς] σις[----------------] διονυσιος ονασιωνος καλλικρατης αρχελαου.

**Problem:** Two personal names and demotics.

- `ανθης διονυσιου θυσσανουντιος local 1 138552 global 1`
- `κρατιδας αριστωνος local 1 138552 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 57. [PHI 138556](https://epigraphy.packhum.org/text/138556) — undated in corpus

> [---]τοφανης [του δεινος] [αθ]αναι [υ]περδεξια[ι και δι υπερδεξιωι].

**Problem:** Cult recipient and missing dedicant.

- `αθαναι υπερδεξιαι local 1 138556 global 3`
- `δι υπερδεξιωι local 1 138556 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 58. [PHI 138557](https://epigraphy.packhum.org/text/138557) — cf. Corrigenda, p. 207

> αλιω και 0[--] τιτος φ[λαυιος] δαμαγορα υ[ιος κυρει]να δαμαγορα[ς] [δ]ας και τιτος [φλαυι]ος δαμαγορ[α του] δαμαγορα υιο[ς κυρει]να δαμαγορα[ς] δας καθ αν ε[νεδε]ξαντο μετ[α τον] σεισμον ε[υχαν]. [θ]εοι[ς].

**Problem:** Earthquake dedication, same named beneficiaries.

- `τιτος φλαυιος δαμαγορα local 1 138557 global 1`
- `μετα τον σεισμον ευχαν local 1 138557 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 59. [PHI 138560](https://epigraphy.packhum.org/text/138560) — late 4th c. BC

> νικασικρατης μνασιδωρο[υ] ασκληπιω[ι] τωι εν κενχρεαι[ς] ταις εν αργει και υγιειαι.

**Problem:** Argive sanctuary and dedicant.

- `νικασικρατης μνασιδωρου local 1 138560 global 1`
- `ασκληπιωι τωι εν κενχρεαις local 1 138560 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 60. [PHI 138562](https://epigraphy.packhum.org/text/138562) — 3rd c. BC

> [αρι]στοκλεια [αγ]εστρατου [γυ]να δε κλεα [του] διοπειθευς [δα]ματρι.

**Problem:** Dedication family, two name pairs.

- `αριστοκλεια αγεστρατου local 1 138562 global 1`
- `κλεα του διοπειθευς local 1 138562 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 61. [PHI 138565](https://epigraphy.packhum.org/text/138565) — undated in corpus

> [δογματι του κοινου] [των διοσαταβυρι]ασταν των τας πολ[ι]ος δουλων ευλιμενος γραμματευς [δα]μοσιος ιερατευ[σας] διος αταβυριου [υπερ] των κυριων ρο[διων α]νεθηκε δι α [ταβυριω] τους βους [χαριστηρ]ιον.

**Problem:** Slave association and civic dedicatory formula.

- `ευλιμενος γραμματευς local 1 138565 global 1`
- `των κυριων ροδιων local 1 138565 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 62. [PHI 138569](https://epigraphy.packhum.org/text/138569) — undated in corpus

> ζηνοδοτος κυδνου ο περγαιος ευεργετα[ς] ανεθηκε σωτηριασταν ηρ[ωιστα]ν τωι κοινωι.

**Problem:** Pergaios benefactor, association name.

- `ζηνοδοτος κυδνου local 1 138569 global 1`
- `σωτηριασταν ηρωισταν local 1 138569 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 63. [PHI 138570](https://epigraphy.packhum.org/text/138570) — undated in corpus

> κρατιππος ζηνοδοτου κυανιτας πανα[θ]ηναισταις και ηρακλεισταις κοινωι.

**Problem:** Association membership and patronymic.

- `κρατιππος ζηνοδοτου local 1 138570 global 1`
- `κυανιτας παναθηναισταις local 1 138570 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 64. [PHI 138571](https://epigraphy.packhum.org/text/138571) — 121-117 BC

> [βασιλεα πτολε]μαιον θεον φιλοπατορα [βασιλεως πτολ]εμαιου και βασιλισσα[ς] [κλεοπατρας] θεων ευεργεταν.

**Problem:** Dynastic epithets and names.

- `βασιλεα πτολεμαιον θεον φιλοπατορα local 1 138571 global 5`
- `θεων ευεργεταν local 3 138572,138571,192007 global 4`

Ptolemaic dynastic epithet known; related 138572/192007 refer to royal benefactors, do not identify exact missing queen names beyond old editor.

### 65. [PHI 138574](https://epigraphy.packhum.org/text/138574) — 63-65 AD

> [σ]εβαστην ποπαιαν σαβειν[αν] [τα]ν γυναικα του αυτοκρατορο[ς] [νερ]ωνος κλαυδιου καισαρος [σεβ]αστου γερμανικου [ο δ]ημος καθιερωσεν.

**Problem:** Roman empress title and relationship.

- `ποπαιαν σαβειναν local 1 138574 global 1`
- `νερωνος κλαυδιου καισαρος local 3 192283,192282,138574 global 49`

Nero's titles are independently common and constrain queen's date; 192282/192283 are other titles; no new restoration.

### 66. [PHI 138589](https://epigraphy.packhum.org/text/138589) — cf. Corrigenda, p. 207

> τιμοκλειδας τιμαγορα [τ]αμιευσας κα[ι] [-------].

**Problem:** Treasurer and father, break at next office.

- `τιμοκλειδας τιμαγορα local 4 138581,139278,138589,193179 global 4`
- `ταμιευσας και local 3 193361,190223,138589 global 6`

Priest list 139278=193179 (Suppl Epig Rodio 5b, https://epigraphy.packhum.org/text/193179), line22 names Timokleidas son of Timagoras Sibythios; annual entries around 43/42 BCE based on numbered list XIX 45/44. Earlier independent citizen list 138581 dated c68 BCE already in baseline comparison. Plausible same career treasurer/priest but target 138589 undated, no demotic or extra title asserted; page inaccessible, no novelty claim.

### 67. [PHI 138590](https://epigraphy.packhum.org/text/138590) — 1st c. BC

> [-] ι[-]τιμον αλεξιμενευς καθ υοθεσιαν δε λινδωνος κλαρωταν γενομενον των δικασταν και αστυνομησαντα και [ε]πισταταν γενομενον των παιδων [και] αγωνοθετησαντα.

**Problem:** Adoptive father and judicial official.

- `τιμον αλεξιμενευς local 1 138590 global 1`
- `υοθεσιαν δε λινδωνος local 1 138590 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 68. [PHI 138594](https://epigraphy.packhum.org/text/138594) — reign of Domitian

> [τι]τον φλαυιον [-]--[-]--ενειον επιτροπον αυτοκρατορος καισαρος [[δομειτιανου]] σεβαστου γερμανικου ευνοιας ενεκα θεοις.

**Problem:** Roman procurator's broken cognomen and erased emperor.

- `τιτον φλαυιον local 11 191204,191207,191203,191202,191201,138618,138594,193244,138600,193585,191193 global 14`
- `επιτροπον αυτοκρατορος καισαρος local 1 138594 global 7`

Titus Flavius nomen common in region, distinct offices including athlete 138618; exact procurator wording only here. Erased Domitian known but no secure cognomen.

### 69. [PHI 138596](https://epigraphy.packhum.org/text/138596) — undated in corpus

> ο δαμος ο ροδιων φ[ι]λοκρατην αγητοριδα ιερατευσαντα αθανας πολιαδος και διος πολιεως θεοις.

**Problem:** Named priest and family.

- `φιλοκρατην αγητοριδα local 1 138596 global 1`
- `ιερατευσαντα αθανας πολιαδος local 3 192008,138596,192164 global 3`

192008/192164 share Athena Polias priestly language, no Philokrates Agētoridas elsewhere. Cult formula cannot select name.

### 70. [PHI 138599](https://epigraphy.packhum.org/text/138599) — undated in corpus

> θευγενη λεοντο[ς] ιερη αλιου χωτις θευγενευς τον πατερα ειρηναιος και [θε]υγενης ιασονος [--------].

**Problem:** Family name and Helios priest.

- `θευγενη λεοντος local 1 138599 global 1`
- `χωτις θευγενευς local 1 138599 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 71. [PHI 138602](https://epigraphy.packhum.org/text/138602) — undated in corpus

> νικοκλη αριστοκ[λευς] [---] και ιερατευσαντα τυχας [---] και ιεροθυτησαντα [---] απολλωνος πυθαεως [ο δεινα] νεαρ[χου].

**Problem:** Father and cult offices.

- `νικοκλη αριστοκλευς local 1 138602 global 1`
- `ιερατευσαντα τυχας local 1 138602 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 72. [PHI 138606](https://epigraphy.packhum.org/text/138606) — undated in corpus

> [τον δεινα του δεινος] χοραγησαντα τ[ρ]αγωιδοις και νικασαντα αλεξανδρεια και διονυσια θεοις.

**Problem:** Tragic contest donor/athlete name missing.

- `χοραγησαντα τραγωιδοις local 3 191461,138606,192850 global 3`
- `νικασαντα αλεξανδρεια και διονυσια local 4 191461,192008,138606,192850 global 4`

191461 and 192850 contain exact two contest clauses but longer biographies with differing named kin. Neither guarantees same unnamed choregos; formula repeated precisely, a negative result for identification.

### 73. [PHI 138610](https://epigraphy.packhum.org/text/138610) — undated in corpus

> [ε]υκλης νικατορος [ν]ικασας αλιεια [πα]ιδας παλαν.

**Problem:** Wrestling winner, missing letters in name.

- `ευκλης νικατορος local 1 138610 global 1`
- `αλιεια παιδας παλαν local 3 138609,138610,191437 global 3`

138609/191437 wrestling contest wording repeated; no regional exact winner's pair. No distinct personal corroboration.

### 74. [PHI 138618](https://epigraphy.packhum.org/text/138618) — Roman period

> ο δαμος ο ρ[οδιων] τιτον φλαυιον αρ-[---] [το]υρπ[ιλιανον ---] [νικασαντα] [ δο]λιχον [ παι]δας δολιχ[ον] [ παιδ]ας δολιχ[ον].

**Problem:** Runner with Roman family name.

- `τιτον φλαυιον αρ local 2 138618,193244 global 2`
- `τουρπιλιανον local 1 138618 global 1`

193244 contains Titus Flavius Ar- but no exact Turpilianus in normalized query. Possible variant of same object/athletic honor; conservatively count as same pending apparatus, no independent name evidence.

### 75. [PHI 138620](https://epigraphy.packhum.org/text/138620) — 1st c. AD

> α βουλα ρουφ[ον ---] ροδιων κωμωδον λα[μπρον εκ] παραδοξου στεφαν[ωθεντα] ιερους αγωνας ωσ[περ τας] ις την υποκρισιν ακριβε[ιας ως τας] των ηθων σεμνοτητο[ς ενεκεν].

**Problem:** Comedic actor and honor.

- `κωμωδον λαμπρον εκ παραδοξου local 1 138620 global 1`
- `των ηθων σεμνοτητος local 1 138620 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

## Cos and Calymna

### 76. [PHI 185611](https://epigraphy.packhum.org/text/185611) — 3rd c. BC

> [---------------] [------ με]τ[ου]σιαν πα[ντων] [ων και οι αλ]λοι αλικαρνασσ[εις μετεχουσιν ει]σγραφηναι δε αυ[τους] [εις φυλην] ην αν βουλων[ται ταυτα] [ειν]αι αυτοις και εκγ[ονοις].

**Problem:** Grant in damaged decree found island; ethnic status.

- `μετουσιαν παντων local 5 349748,185611,349680,195632,195621 global 22`
- `αλλοι αλικαρνασσεις μετεχουσιν local 1 185611 global 1`

Other civic grants 349748/349680/195632/195621 attest metousia language; one damaged Halikarnassian pair only target. Physical provenance not asserted beyond regional corpus collection.

### 77. [PHI 185621](https://epigraphy.packhum.org/text/185621) — 3rd/2nd c. BC

> [δαμοκρι]τος θευτιμιδα φιλινος αρατιδα [νοσσυλος].

**Problem:** Roster with three names, third missing.

- `δαμοκριτος θευτιμιδα local 2 185621,185620 global 2`
- `φιλινος αρατιδα local 5 317973,186596,229582,349722,185621 global 5`

185620 same object; Hallof/Habicht Chiron28 (1998) 133 n106 explicitly proposes [Νοσσύλος(?)] after Philinos. Independent Nisyros decree IG XII.4.1 151 (349722=229582) ca250–200 BCE names Philinos Aratidas a Koan benefactor; 186596 dated 202/201 likewise and 317973 short entry. Supports Philinos name, not missing Nossylos. https://epigraphy.packhum.org/text/185621 and https://epigraphy.packhum.org/text/349722. Already scholar's restoration.

### 78. [PHI 185645](https://epigraphy.packhum.org/text/185645) — 1st c. BC

> [--------] [β]αιβιου σ[---] επιψηφισα[μενου] τιβεριου κλ[αυδιου] νεικαγορα [---] ουιου κλωδ[---] [----]ψηπειι[--] [----]νμης[--] [----]πρασσ[--] [----]υμο[---] [--------].

**Problem:** Official motion, broken Roman names.

- `τιβεριου κλαυδιου νεικαγορα local 2 350696,185645 global 2`
- `επιψηφισαμενου local 1 185645 global 39`

350696 is later edition with same named official and context; preserve missing other names. No independent comparator.

### 79. [PHI 185661](https://epigraphy.packhum.org/text/185661) — 3rd/2nd c. BC

> [---------] κα[ι εμ πολεμωι και εν] ειραν[αι ασυλει και] ασπο[νδει και αυτοις] και χρ[ημασι].

**Problem:** Proxeny formula lacks names.

- `ειραναι ασυλει και ασπονδει local 39 185648,185661,349600,349614,186587,186586,349607,349613,349610,185658,349611,185763,229586,319040,185600,229585,187370,185782,185635,185591,187391,186298,349581,349595,185696,349594,349621,349609,349582,185695,349593,208055,349579,185685,349586,349592,185732,349584,349585 global 39`
- `ασπονδει και αυτοις και χρημασι local 33 185661,349600,349614,186587,186586,349607,349613,349610,185658,349611,185763,229586,319040,185589,229585,185782,185635,185591,349595,185696,349594,349609,349582,349593,208055,349579,185685,349586,349592,185732,349584,349591,349585 global 33`

Many formula parallels, 39 and 33 regionally. Neither selects grant recipient or independently determines document identity; old formula is not new restoration.

### 80. [PHI 185671](https://epigraphy.packhum.org/text/185671) — 3rd c. BC

> [ο δεινα -] ειπε σω[--] [-----]ιδος κ[αι] [----]ξενου 0[-] [--- πρ]οξενος [ημεν τας πο]λιος τα[ς] [κωιων και αυτ]ος και [εκγονος ημεν] δε αυ[τοις και εσπλου]ν κ[αι εκπλουν ---].

**Problem:** Proxeny names lost.

- `ιδος και.*ξενου local 4 349606,186595,185671,349646 global 26`
- `προξενος ημεν τας πολιος local 2 349606,185671 global 4`

349606 alternate, not 349605=185599 which grants to Asklepiodotos Macedonian and is separate. Exact common formula cannot determine two lost names here.

### 81. [PHI 185695](https://epigraphy.packhum.org/text/185695) — 4th/3rd c. BC

> [----------] [----- η]μεν π[ροξενους τας π]ολιος τα[ς κωιων αυτο]υς και εγγο[νους] [ημεν δε αυτ]οις εσπλουν [και εκπλουν κα]ι εμ πολεμω[ι] [και εν ειραναι ασ]υλει και [ασπονδει ------].

**Problem:** Plural proxeny grant, uncertain parties.

- `προξενους τας πολιος local 2 349581,185695 global 10`
- `αυτους και εγγονους local 5 187394,185781,349581,185695,349578 global 17`

349581 exact alternate edition, other plural proxeny formula independent but not identity. Already printed supplement.

### 82. [PHI 185702](https://epigraphy.packhum.org/text/185702) — 4th c. BC

> [-------] και η πολις υπεθεν[το] [--------]φωνδει [--------]ων [--------]ου μισθωμα [-- εν τηι αγο]ρηι τηι ιχθυοπω[λιδι] [--------]σουεχ[------] [-----------------].

**Problem:** Fish market rent, civic contract.

- `αγορηι τηι ιχθυοπωλιδι local 1 185702 global 1`
- `μισθωμα local 7 185702,208011,349918,185823,185809,349913,185724 global 53`

Other regional hit(s) 185724, 185809, 185823, 208011, 349913, 349918 do not provide an established matching pair; without corroborating date, grammatical context and physical edition comparison, no restoration follows.

### 83. [PHI 185738](https://epigraphy.packhum.org/text/185738) — 1st c. BC

> [-------- τοι] στ[ρατ]αγοι αποδοσθ[ων] ταν ιερωσυναν. ο δε πρια[μ]ενος αλειτουργητος ε[στω] [πασας λει]τουργιας [---] [-----------] [---]ιτασαλ[---].

**Problem:** Lease/sale of priesthood with exemption.

- `στραταγοι αποδοσθων ταν ιερωσυναν local 2 185738,349899 global 2`
- `αλειτουργητος εστω local 5 185738,308370,349884,349880,349899 global 5`

349899 alternate, other contracts 349884/349880/308370 show exemption wording only; no exact same office or amount.

### 84. [PHI 185747](https://epigraphy.packhum.org/text/185747) — shortly bef. 302/301 BC

> [-- κατα την ομολογιαν] τωμ πολεων και κατα το δια[γραμμα]. αριστ[εραι ------ απο] των ορων της κολωφονιας απο του ταφου του.

**Problem:** Border/territorial agreement, missing landmark.

- `των ορων της κολωφονιας local 1 185747 global 1`
- `κατα την ομολογιαν τωμ πολεων local 1 185747 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 85. [PHI 185821](https://epigraphy.packhum.org/text/185821) — 1st c. AD

> [μη αντ]λωντ[ω] [τουτου] του υδα[τος α]πο βου[ριννας] αχρι [πολι]ως.

**Problem:** Water regulation and source place.

- `απο βουριννας αχρι πολιως local 1 185821 global 1`
- `μη αντλωντω local 1 185821 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 86. [PHI 185825](https://epigraphy.packhum.org/text/185825) — Rom. Imp. period

> [----------------] [----------]κα[-----] [--------- δ]ευτερα κα[ι -] [----------]κισχιλια πεν[τακοσια ----]ου αυτων α[--------- το]ν αγωνα των [----------] γενεσιον αυ[των].

**Problem:** Fragmentary funding and games.

- `κισχιλια πεντακοσια local 1 185825 global 4`
- `τον αγωνα των.*γενεσιον local 1 185825 global 1`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 87. [PHI 185828](https://epigraphy.packhum.org/text/185828) — 1st c. AD

> [ιερωσυνα]ς ασκλ[απιου] [και σεβα]στου και[σαρος επηγ]ορασε μαρ[κος] [-----]ου υιος λα[--] [δραχμω]ν μυριων [----] [----]οντι[-----] [------------].

**Problem:** Priesthood purchase price and unknown buyer.

- `ιερωσυνας ασκλαπιου και σεβαστου καισαρος local 1 185828 global 1`
- `δραχμων μυριων local 1 185828 global 4`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 88. [PHI 185830](https://epigraphy.packhum.org/text/185830) — 1st c. AD

> [---------] [--]ιτοδικ[---]ο [--]ιεν δικαιον κατα [--]μητοπλυνοτε [--]πος τουτο δε το [-- κ]αισιος μαγνος [--] περι τουτου τον [--] κλαυδιος τιβερι[ος] [---------].

**Problem:** Legal/civic fragment Roman names.

- `καισιος μαγνος local 4 185830,350043,185795,349838 global 4`
- `κλαυδιος τιβερι local 3 185830,350042,349838 global 27`

IG XII.4.1 268 (349838) joins ED10(c), ED260(f), ED268(e) as water-management law, dated 50–100 CE. Roster IG XII.4.2 473 (350043=185795) names Quintus Caesius Magnus intact in same period; the modern edition already supplies him in l5. Strong corroboration for praenomen, no other name resolved. https://epigraphy.packhum.org/text/349838 and https://epigraphy.packhum.org/text/350043.

### 89. [PHI 185833](https://epigraphy.packhum.org/text/185833) — Rom. Imp. period

> [---------] [---------]0 [---------]στη [---------]παλ [----- πλειστ]ονικ[ης -------]ης [---------]ποιη [--------] σταδι[ον ------ α]φιξι[ς] [----------]ο [----------] [------] [--]αι βικι[ρ]ιος κυρος πλιστονεικης.

**Problem:** Athlete's victory title and uncertain name.

- `βικιριος κυρος local 1 185833 global 1`
- `πλιστονεικης local 2 185833,350522 global 2`

350522 other wording with exact plistonikes is candidate alternate; no independently matching Vikarios Kyros. Do not infer equal identity just from victory title.

### 90. [PHI 185834](https://epigraphy.packhum.org/text/185834) — ca. 400-350 BC

> [ε]δοξε ται [εκκλησιαι] [ε]πι προστ[αταν -----] [-] φιλεωνι[δα ------ κλεω]ναιο μη[------] [-----------].

**Problem:** Early decree and personal name/month.

- `φιλεωνιδα local 1 185834 global 1`
- `κλεωναιο local 1 185834 global 17`

No independent regional match for either exact constraint. The damaged wording remains unresolved; global loose matches, if any, do not establish identity or support an exact restoration.

### 91. [PHI 185835](https://epigraphy.packhum.org/text/185835) — 1st c. BC

> αρμενισκος β του πλατων[ος] [π]αιδονομων υπερ τας των παι[δ]ων σωτηριας και ευταξιας [διι α]λσηωι και αθανα αλσηαι.

**Problem:** Paidonomos and cult.

- `αρμενισκος β του πλατωνος local 2 185835,350166 global 2`
- `παιδονομων υπερ τας των παιδων σωτηριας local 1 185835 global 1`

350166 exact alternate, not 185846 or 350167 (different paidonomos Chairylos Nikomachou). Shared health formula independent support only for wording.

### 92. [PHI 185840](https://epigraphy.packhum.org/text/185840) — 2nd c. BC

> φιλοκλης πυθοκλ[ε]ους νικασας φιλοπ[ο]νιαι το τεθεν αθλ[ον] [ε]ρμαι και ηρακλει.

**Problem:** Athletic award exact title and name.

- `φιλοκλης πυθοκλεους local 2 185840,350165 global 2`
- `νικασας φιλοπονιαι local 2 185840,350165 global 2`

350165 same document, exact name and prize terms, not independent.

### 93. [PHI 185847](https://epigraphy.packhum.org/text/185847) — 1st/2nd c. AD

> αγαθα τυχα α βουλα και ο δαμος [ε]τειμασεν ποπλιον ουηδι[ον ---------].

**Problem:** Roman honoree name truncated.

- `ποπλιον ουηδιον local 2 185847,350448 global 20`
- `α βουλα και ο δαμος ετειμασεν local 5 185847,350394,350396,350495,350448 global 10`

350448 alternate, more Publius Vedius globally and multiple civic honors, cognomen not selected.

### 94. [PHI 185848](https://epigraphy.packhum.org/text/185848) — 2nd c. BC

> [ζ]ωιλος τημενο[υ] παιδονομων υπερ τας των παιδων υγιεια[ς] και ευταξιας ερμει και ηρακλει.

**Problem:** Paidonomos and boys' health formula.

- `ζωιλος τημενου local 2 185848,350160 global 2`
- `παιδονομων υπερ τας των παιδων υγιειας local 6 350169,308376,186029,350159,185848,350160 global 6`

350160 alternate; several distinct paidonomos dedications to different gods confirm boys' health phrase, not name.

### 95. [PHI 185852](https://epigraphy.packhum.org/text/185852) — 2nd c. AD

> λουκιος α[ντ]ων[ιν]ος επαφροδειτος ισιδι και σεραπει ευχην.

**Problem:** Roman cult dedication, name partially restored.

- `λουκιος αντωνινος επαφροδειτος local 1 185852 global 1`
- `ισιδι και σεραπει ευχην local 2 185852,350131 global 2`

350131 cult dedication with variant text, exact restored name only target; no more personal data.

### 96. [PHI 185861](https://epigraphy.packhum.org/text/185861) — 1st c. BC

> [α]σκληπι[ω] [αυλο]ς οφελλ[ιος] [νικω]ν ιατρο[κλευς] [--]ρια ισιδω[ρου] [ανε]θηκαν.

**Problem:** Multiple donors, name restoration.

- `νικων ιατροκλευς local 1 185861 global 1`
- `αυλος οφελλιος local 6 186518,349698,350075,318068,185653,185861 global 7`

Important published change: older Segre EV28 (185861, https://epigraphy.packhum.org/text/185861) prints [Νίκω]ν Ἰατρο[κλεῦς]; IG XII.4.2 505 (350075, https://epigraphy.packhum.org/text/350075) reads [---]ν ἰατρὸ[ς καί], and [---]ρία Ἰσιδώ[ρα] rather than father Isidoros. Thus do not claim Nikon son of Iatrokles, restored as named physician and woman Isidora in modern text. Other Aulus Ofellius fragments do not establish missing cognomen; this is a known correction, not new.

### 97. [PHI 185865](https://epigraphy.packhum.org/text/185865) — 2nd/1st c. BC

> [ηρακ]λειτος αγητορ[ος μοναρχος] [και ι]εροποιοι ευτηριδ[ας του δεινος] [νι]κιας λεωνιδα αγητω[ρ του δεινος] αισχυλος ηρακλειτου 0[-- του δεινος] ταν ευετηριαν [θεοις].

**Problem:** Monarch and priestly team.

- `ηρακλειτος αγητορος local 2 350178,185865 global 2`
- `αισχυλος ηρακλειτου local 2 350178,185865 global 2`

350178 later edition of same monument, exact names support duplicate identification; no independently identified third priest.

### 98. [PHI 185866](https://epigraphy.packhum.org/text/185866) — 1st c. BC

> [--]κλην αγαθο[κ]λευς [--]ης ισιδωρου και [--]θη θευδοτου [και --]ος τροφ[ι]μ[ου] [----------].

**Problem:** Healing donor list, incomplete names.

- `κλην αγαθοκλευς local 2 185866,350567 global 2`
- `ης ισιδωρου και local 2 185866,350567 global 3`

350567 exact modern re-edition, no independent evidence for name prefixes.

### 99. [PHI 185868](https://epigraphy.packhum.org/text/185868) — reign of Hadrian

> αυτ[οκρατορα] καισ[αρα θεου] τραια[νου παρθι]κου υιον [θεου νερ]ουα υιω[νον] τραιανον [αδριανον] σεβαστον [αρχιερεα] μεγιστον [δημαρχι]κης εξου[σιας το -] [υ]πατον [το - πατε]ρα πατριδο[ς ---].

**Problem:** Hadrian titulature, lost numerals.

- `τραιανου παρθικου υιον local 6 185868,350475,350477,350476,350473,185870 global 83`
- `νερουα υιωνον τραιανον local 4 185868,350474,350477,350473 global 77`

350474 exact later edition, other similar imperial honors 350477/350473/185870 not automatically duplicates; lack regnal numerals remains decisive for precise date.

### 100. [PHI 185883](https://epigraphy.packhum.org/text/185883) — 3rd c. AD

> [μαρκος αυ]ρηλιος [--]μενος [κ]ωος κηρυξ παραδοξος [κ]απιτωλιονεικης περιοδονεικης [νικω]ν και αλλοις [αγ]ωσι πλιστοις.

**Problem:** Herald victor, fragmentary Greek cognomen.

- `κωος κηρυξ παραδοξος local 2 185883,350524 global 2`
- `καπιτωλιονεικης περιοδονεικης local 2 185883,350524 global 2`

350524 exact later edition, known paired titles, no separate name recovery.
