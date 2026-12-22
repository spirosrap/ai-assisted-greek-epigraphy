# Sweep 17 — southern and northern Anatolia: 100 damaged targets

Baseline 8ba2817cc65805fa656d03bfd3778c56d4e9ec59. All 100 target IDs absent from baseline mention inventory; no exact normalized text shared with a previously mentioned ID. Regions use dataset categories. Count is 100 targeted damaged records, not 100 decipherments. Alternate editions encountered are comparators, not extra attempts.

Reproduce: python3 scripts/sweep17_anatolia.py /tmp/greek-epigraphy-corpus/iphi.json. 200 exact context/name searches, exit 0. Bracket/whitespace stripping is for matching alone, not proof of visibility; dashes preserved. Counts are records not separate stones.

## Primary-edition checks

- **Kibyra 283572:** [BCH 2 (1878) 599 no.6](https://epigraphy.packhum.org/text/283572) conjectures long civic association and golden crown, leaves father’s patronymic and son’s name incomplete. Later [I.Kibyra 47 (341131)](https://epigraphy.packhum.org/text/341131) explicitly cites that BCH record and describes a round altar. It reads Apollonios son of Polydeukos and sons Troilos/Polydeukes, without early crown and extra associations. [Harland AGRW 9657](https://philipharland.com/greco-roman-associations/funerary-honors-by-roman-businessmen-for-apollonios-i-bce-i-ce/) translates this reading; [Kileci 2024](https://dergipark.org.tr/en/download/article-file/3669919#page=6) lists Troilos at I.Kibyra47 among local examples. Troilos does not fit the older printed -ιος ending; later edition supersedes rather than simply fills earliest reconstruction. Not new.
- **Elaioussa-Sebaste 285811:** [LBW1464](https://epigraphy.packhum.org/text/285811) has garbled verb phrase and final lacuna. [Heberdey-Wilhelm Reisen 63,137 (285413)](https://epigraphy.packhum.org/text/285413) gives coherent rule (while alive owner may place whomever he wishes), same fines 300+300, and Aphia wife at end. Older καί vs later δέ is revised reading, not simple supplement. Wife name already published.
- **Nikaia 277945:** [I.Iznik223](https://epigraphy.packhum.org/text/277945) and [SEG30.1434](https://epigraphy.packhum.org/text/279803) cross-reference. Peek GVAK (1980) 24 conjectures opening greeting, Egypt as homeland, Hades not daemon. Remain supplements, not independent visible reading.
- **Arykanda 342358:** [I.Arykanda31](https://epigraphy.packhum.org/text/342358) separates two clipped lines from example expansion naming league high priest/secretary. Rare Perpendyberis comparators 283839,284682,342449 support regional family name, not specific officeholder.
- **Syedra 285521:** [Heberdey-Wilhelm 143,239](https://epigraphy.packhum.org/text/285521) unknown winner and supplied quadrennial competition context. Independent [143,238 (285520)](https://epigraphy.packhum.org/text/285520) names Konon, boys’ boxing, second running; same married sponsors Zoilos Chrestos and Diodoriane Theodora. Other exemplars include pankration. Cannot infer missing winner, event or iteration.
- **Kios 277716:** [I.Kios37](https://epigraphy.packhum.org/text/277716) Kyrillos, mid-third century and wife Severa. [I.Kios77](https://epigraphy.packhum.org/text/277755) fourth-century other official, same Herakleotis tribe, wife Demetria, and broad family burial clause. Candidate καὶ τοῖς πᾶσιν ἡμῶν plausible grammar but cannot adopt without exact space or data; fines and families differ.
- **Pisidia 282465:** [I.Central Pisidia158 (345462)](https://epigraphy.packhum.org/text/345462) same AS10 (1960) 77,130 / SEG19.860, dated after 212 (older target labels 2nd c). Alternative reading Πολυηρα̣ι̣α̣ Λαγον uncertain. Companion 345461 supports Artemeisia agonothete, not personal name restoration.
- **Amaseia 265996:** [St.Pont.III107[2] (265997)](https://inscriptions.packhum.org/text/265997), JRS16 (1926) 207 no.2 / SEG4.731, alternative same golden horse/purple honor; later L. Cornelius Lentulus Gaetulicus and Corneliana Prisca daughter of Zenon mostly conjectural. Not grounds for replacing either reading without physical evidence.

## Individual attempts

### Lycia (15 targets)

#### 1. PHI 284129 — [edition](https://inscriptions.packhum.org/text/284129)
Date:  Rom. Imp. period.
Damaged text: [------] [------] [---]-[--] [σε]ξτος φλα[ο]υιος ανδρονεικος αρχιερευς λυκιων.

**Question:** Lost opening likely honorific sponsor or office, exact priest's name and Lycia office test for separate attestation.

- φλαουιος ανδρονεικος: 1 records (1 local); other displayed IDs: none.
- ανδρονεικος αρχιερευς λυκιων: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 2. PHI 341114 — [edition](https://inscriptions.packhum.org/text/341114)
Date:  Rom. Imp. period.
Damaged text: [ο δ]ημος ετειμησεν [ορ]εστην ορθαγορου [του] ορεστου φιλοπατρι[δος ---]ται.

**Question:** Triple generation more discriminating than Orestes alone; test for remaining office/title.

- ορεστην ορθαγορου: 1 records (1 local); other displayed IDs: none.
- ορθαγορου του ορεστου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 3. PHI 342419 — [edition](https://inscriptions.packhum.org/text/342419)
Date:  Rom. Imp. period.
Damaged text: [------] [--]-ωσ[---] [--]ησικλεο[υς γυ]μνασιαρχουσα συν τω ανδρι μακεδονι εκ των ιδιων ανεθηκεν.

**Question:** Joint gymnasiarchy and husband's name constrain unknown woman and father ending -esikleous.

- γυμνασιαρχουσα συν τω ανδρι: 1 records (1 local); other displayed IDs: none.
- ανδρι μακεδονι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 4. PHI 284878 — [edition](https://inscriptions.packhum.org/text/284878)
Date:  Roman period.
Damaged text: [------]ηος ο και παππιων διοτιμου [δις] [ολυμπηνος τ]ον τυμβον κατεσκευασα εαυτω [και] [τη γυναικι α]υρηλια αμμαρουτι τη και απφιω [ολυμπηνη τη θυγατ]ρι λευκιου και τεκνοις ετερω [δε ουδενι η ο βι]ασαμενος ε[κτεισει --------].

**Question:** Rare double names test shared spouses; missing husband's first name and tomb penalty.

- παππιων διοτιμου: 1 records (1 local); other displayed IDs: none.
- αμμαρουτι τη και απφιω: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 5. PHI 283208 — [edition](https://inscriptions.packhum.org/text/283208)
Date:  Rom. Imp. period.
Damaged text: [--- σ]οτηριανου του υιου μου λητω επη[κο]ω ευχην α[νεθ]ηκα.

**Question:** Son Soterianos and vow to Leto Epekoos; missing petitioner is not implied by cult.

- σοτηριανου του υιου μου: 1 records (1 local); other displayed IDs: none.
- λητω επηκοω ευχην: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 6. PHI 284559 — [edition](https://inscriptions.packhum.org/text/284559)
Date: not supplied in local corpus.
Damaged text: καδυανδεων η βουλη ετειμησεν φιλωταν ατταλου καδυανδεα ανδρα καλον και αγαθον γενομενον προ[γονων επισημων --] [----------].

**Question:** Father-son and ethnic distinguish honorand; civic honor may constrain missing benefaction.

- φιλωταν ατταλου: 1 records (1 local); other displayed IDs: none.
- καδυανδεα ανδρα καλον: 3 records (3 local); other displayed IDs: 284551, 284554.

**Result:** Other Kadyanda demotic honors support formula only, not same Philotas or missing ancestry.

#### 7. PHI 341238 — [edition](https://inscriptions.packhum.org/text/341238)
Date:  Rom. Imp. period.
Damaged text: [---]λητος κλαυδια παυλεινη [---] θυγατρι εκγονη ιδια [-- ε]νεκεν.

**Question:** Rare conjunction daughter-granddaughter may resolve identity of honoree, but relation not just a name.

- κλαυδια παυλεινη: 1 records (1 local); other displayed IDs: none.
- θυγατρι εκγονη ιδια: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 8. PHI 284945 — [edition](https://inscriptions.packhum.org/text/284945)
Date:  Roman period.
Damaged text: [τ]ο[ν] τ[υμβο]ν το[υτον ---] [τη πρ]οκατοιχ[ο]μενη θυγατρι αιλια νασ[---- και ενγο]νοις και ο κεινη[σ]ας τινα [κ]η[δευθεν τ]α ισοισει ολ[υ]ν[π]ην[ων πο]λι [ - ων] [ο] ελενξας ληνψετε το τριτον.

**Question:** Ailia Nas- and Olynpene city penalty; check exact stem and variant place name.

- θυγατρι αιλια νασ: 1 records (1 local); other displayed IDs: none.
- ολυνπηνων πολι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 9. PHI 283608 — [edition](https://inscriptions.packhum.org/text/283608)
Date: not supplied in local corpus.
Damaged text: ευτυχη υπερεχι. τερμησσεων των προς οινοανδοις η βουλη και ο δημος και η γερουσια ετειμησεν ανδριαντος αναστασει τον αξιολογωτατον λυκιαρχην λογιστην και της ημετερας πολεως τιβεριον κλαυδιον [---].

**Question:** Two offices and specific city delimit lost Claudian cognomen.

- λυκιαρχην λογιστην: 1 records (1 local); other displayed IDs: none.
- τερμησσεων των προς οινοανδοις.*κλαυδιον: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 10. PHI 283572 — [edition](https://inscriptions.packhum.org/text/283572)
Date: not supplied in local corpus.
Damaged text: [ο δημος και οι πολιτευομενοι ρωμ]αιοι ενταυθα [και οι πραγματευομε]νοι ρω[μαι]οι ε[τ]ειμη[σ]αν απολλω[νιον ------] υιο[ν] [χρυσω στεφανω -----] ----ιος και πολυδευκης απολλωνιω τω πατρι μνημης ενεκεν.

**Question:** Polydeukes son of Apollonios and Roman association; distinguish unrelated Roman honors.

- πολυδευκης απολλωνιω: 3 records (3 local); other displayed IDs: 283692, 341131.
- πολιτευομενοι ρωμαιοι.*απολλωνιον: 1 records (1 local); other displayed IDs: none.

**Result:** Two later versions of same altar, not separate corroboration. I.Kibyra 47 reads Polydeukos father and Troilos son, rejects earlier long civic and crown reconstruction.

#### 11. PHI 283798 — [edition](https://inscriptions.packhum.org/text/283798)
Date: not supplied in local corpus.
Damaged text: [α--- μο]λεους τρεβε[νδατης] κα[τεσκευασε τον] τ[υμβον ε]αυτω και τη γυναικ[ι ----] ερμαιου φα[σ]η[λ]ειτ[ι]δι εαυτοις μ[ονοις].

**Question:** Trebenna ethnic plus Phaselis woman of Hermaios; missing spouses' personal names.

- τρεβενδατης: 1 records (1 local); other displayed IDs: none.
- ερμαιου φασηλειτιδι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 12. PHI 284184 — [edition](https://inscriptions.packhum.org/text/284184)
Date:  Roman period.
Damaged text: αυρηλιος αλεξανδρος αππατιωνος του αλεξανδρου ξανθι[ος] ιερασαμεν[ος] πατρωου θεου ξανθου τον ανδριαν[τα ---] [-----].

**Question:** Triple genealogy and Xanthos cult are meaningful constraints on missing dedicatory action.

- αλεξανδρος αππατιωνος: 1 records (1 local); other displayed IDs: none.
- πατρωου θεου ξανθου: 4 records (4 local); other displayed IDs: 284182, 284183, 284185.

**Result:** Four records use ancestral Xanthos cult title; no second record names same three-generation line.

#### 13. PHI 342358 — [edition](https://inscriptions.packhum.org/text/342358)
Date:  2nd c. AD?.
Damaged text: ερπενδυβεριος [---] [---]ος λυκιων του [κοινου ---] [επι του δεινος του 0]ερπενδυβεριος [αρχιερεος των σεβαστων και γραμματε]ος λυκιων του [κοινου -----].

**Question:** Unusual Lycian name and league office test related magistrate; name repetition alone must not infer identity.

- ερπενδυβεριος: 4 records (4 local); other displayed IDs: 283839, 284682, 342449.
- ερπενδυβεριος.*λυκιων: 1 records (1 local); other displayed IDs: none.

**Result:** Other Perpendyberis attestations name women or relative line, no secure identity; primary edition gives only example expansion.

#### 14. PHI 284283 — [edition](https://inscriptions.packhum.org/text/284283)
Date:  Rom. Imp. period.
Damaged text: [επι αρχιερεως των] σεβαστων σεξτου ου[----] [δογματι της μητροπ]ολεος του λυκιων εθν[ους] [της κρατιστης πο]λεος ημων κλαυδια τι[----] [------ εκ των κατα] διαθηκην απολειφθεν[των] [αυτη υπο ----- κλα]υδιανου του ευεργε[του της πολεος].

**Question:** Two persons and testamentary context target lost priest's cognomen and Claudia identity.

- αρχιερεως των σεβαστων σεξτου ου: 1 records (1 local); other displayed IDs: none.
- κλαυδια τι.*κλαυδιανου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 15. PHI 284456 — [edition](https://inscriptions.packhum.org/text/284456)
Date:  late 1st/early 2nd c. AD?.
Damaged text: [----------] [----- υιον του] δικαιοδ[οτου λουκιου] νερατι[ου πρισκου] τλωεων η [βουλη και η γε]ρουσια.

**Question:** Known jurist/governor family context may recover missing honorand, but multiple sons possible.

- νερατιου πρισκου: 1 records (1 local); other displayed IDs: none.
- δικαιοδοτου λουκιου νερατιου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

### Pamphylia (5 targets)

#### 16. PHI 314105 — [edition](https://inscriptions.packhum.org/text/314105)
Date:  ca. 50-100 AD?.
Damaged text: [-νια μαρ]κου θυγατηρ λευκιωι λικιννιωι ρουφωι α[---] [λικιννιαι] λευκιου θυγατρι και μαρκωι αντωνιω[ι ---] [--- μ]νημης χαριν.

**Question:** Licinius Rufus and Antonius co-dedicatory family relations test lost wife's name.

- λευκιωι λικιννιωι ρουφωι: 1 records (1 local); other displayed IDs: none.
- λευκιου θυγατρι και μαρκωι αντωνιωι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 17. PHI 276900 — [edition](https://inscriptions.packhum.org/text/276900)
Date:  1st-2nd c. AD .
Damaged text: --- [γυμνα]σι[αρχουντος] --ειου φλαου[ιου ---] --ν παυλιναν ε--- --αν ανδριαντι ε[κ των ι]διων οι απο γυμνα[σιων] οι περι φλαουιον σωσιπα[τρον] και περι κλαυδιον υρρον [και ---] περι ξενοκλεα δημαρ[χου] και οι περι φηρεαν αφροδ[α] και οι περι δημητριον αρε[τα] αρετης ενεκεν.

**Question:** Gymnasium association multiple officers; possible missing gymnasiarch.

- φλαουιον σωσιπατρον: 1 records (1 local); other displayed IDs: none.
- κλαυδιον υρρον.*ξενοκλεα: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 18. PHI 350898 — [edition](https://inscriptions.packhum.org/text/350898)
Date: not supplied in local corpus.
Damaged text: [----- ενεικησεν] [κοσμων την εαυτου πατ]ριδα μαρκος αυρηλιος ευτυχιανος ευτυχης σιδητης ανδρων πυγμην λαβων αθλον το τε θεμα και τον ανδριαντα συν τη βασει ασκησαντος και προθυμησαμενου του πατρος αυτου ζωσιμου.

**Question:** Athlete and trainer father joint exact identity, lost competition.

- ευτυχιανος ευτυχης σιδητης: 1 records (1 local); other displayed IDs: none.
- ευτυχης σιδητης.*ζωσιμου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 19. PHI 275983 — [edition](https://inscriptions.packhum.org/text/275983)
Date: not supplied in local corpus.
Damaged text: ονωτε---ευκτου--- λευκιου ο γυμνασ[ιαρχος] δια βιου και ιερευς ου[εσπασιανου ---] ------ και ---.

**Question:** Lifetime gymnasiarch and priest of Vespasian, lost first name.

- ιερευς ουεσπασιανου: 2 records (1 local); other displayed IDs: 256985.
- λευκιου ο γυμνασιαρχος: 1 records (1 local); other displayed IDs: none.

**Result:** Other priest of Vespasian is not from same region.

#### 20. PHI 275976 — [edition](https://inscriptions.packhum.org/text/275976)
Date:  2nd c. AD.
Damaged text: [η βου]λη και ο δημ[ος ετειμη]σεν αυρ. ουαριανον [παν]ταυχον τον αξιο[λογω]τατον αρχιατρον ασ[κλη]πιαδιον τον δε ανδρια[ν]τα ανεστησαν αυρ[αν]ταυχιανη νενα και αυ[ρ]. [πανταυχιανη -------] ---.

**Question:** Rare name and physician's associates may clarify broken dedicator second name.

- ουαριανον πανταυχον: 1 records (1 local); other displayed IDs: none.
- ταυχιανη νενα: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

### Pisidia (20 targets)

#### 21. PHI 280212 — [edition](https://inscriptions.packhum.org/text/280212)
Date: not supplied in local corpus.
Damaged text: [η] πατρις [---]ητα δις οβριμ[οτου] οσβαρου ιερεα αρεως [εφ η] [ετε]λεσθη το γυ[μνασι]αρχια επι της [--] [---]ωνος ουιτασι[--] λατωνος προβουλιας.

**Question:** Priest and local gymnasiarch context, patronymic variants.

- οβριμοτου οσβαρου: 1 records (1 local); other displayed IDs: none.
- ιερεα αρεως.*λατωνος: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 22. PHI 281939 — [edition](https://inscriptions.packhum.org/text/281939)
Date: not supplied in local corpus.
Damaged text: βαβεις πανταλεοντος αμφιο[νι ---] καστορος τω ανδρι και μνησιθεω αμφε[ιονος τω υιω και] καστωρ αμφειονος βαβει τη μητρι.

**Question:** Repeated family members identify relationship, missing Amphion's exact patronymic.

- βαβεις πανταλεοντος: 1 records (1 local); other displayed IDs: none.
- καστωρ αμφειονος: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 23. PHI 346336 — [edition](https://inscriptions.packhum.org/text/346336)
Date:  after 212 AD .
Damaged text: αυρηλιος ερμιανος ναρκ[ισς-- την σωματοθηκην εαυτω και τη γυναικι αυτου] αυρηλια ολυμπιαδι και [----- και ω αν βου]ληθη επ[ιταφηναι ο ερ]μιανος η οι κληρ[ονο]μοι αυτου ετερω δε ουδενι εξεσται επι ο πειρασας εκτεισει τω ιερωτατω ταμιω.

**Question:** Hermianos and wife Olympias burial agreement; missing co-beneficiary.

- ερμιανος ναρκισ: 1 records (1 local); other displayed IDs: none.
- ερμιανος.*αυρηλια ολυμπιαδι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 24. PHI 281735 — [edition](https://inscriptions.packhum.org/text/281735)
Date: not supplied in local corpus.
Damaged text: ζω[σιμ]ος --- εποιησ[ε --- τη] θυγατρι μνημ[ης χαριν].

**Question:** Father Zosimos and female recipient formula, test local date/name.

- ζωσιμος.*θυγατρι: 7 records (1 local); other displayed IDs: 138260, 150780, 199426, 262752, 273208, 274504.
- εποιησε.*θυγατρι μνημης χαριν: 2 records (1 local); other displayed IDs: 275615.

**Result:** Zosimos and daughter phrase is common, no same family/patronymic.

#### 25. PHI 280957 — [edition](https://inscriptions.packhum.org/text/280957)
Date: not supplied in local corpus.
Damaged text: [-----------------] τη γυναικι αυτου αυρηλια χρωματιω τη και αυξανουση εφεσια αλλω δε ουδενι εξεσται επενθαψαι επει ο πειρασας τι τουτων εκτεισει τω ιερωτατω ταμειω πεντακισχειλια.

**Question:** Wife's rare alias and ethnic distinguish husband; tomb penalty not personal evidence.

- χρωματιω τη και αυξανουση: 1 records (1 local); other displayed IDs: none.
- αυξανουση εφεσια: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 26. PHI 281915 — [edition](https://inscriptions.packhum.org/text/281915)
Date: not supplied in local corpus.
Damaged text: κλ. πομπωνιο[ς ---] ζων εαυτω και τη [γυ]ναικι αυτου τατιρας και τη θυγατρι αυτων αρτεμεισια το ηεριον κατεσκευασεν μονοις.

**Question:** Pomponius plus Tatiras and daughter Artemisia; missing cognomen.

- πομπωνιος.*τατιρας: 1 records (1 local); other displayed IDs: none.
- τατιρας.*θυγατρι.*αρτεμεισια: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 27. PHI 281525 — [edition](https://inscriptions.packhum.org/text/281525)
Date:  Rom. Imp. period .
Damaged text: [-----]οσκα[---------] [---] και γαιος [---] [μετ]α γυναικ[ος μηνι ασκ]αηνω ε[υχην].

**Question:** Vow to Men Askaenos and spouse, query name+ritual but missing precise identities.

- γαιος.*μηνι ασκαηνω: 6 records (6 local); other displayed IDs: 281335, 281364, 281475, 281479, 281569.
- μετα γυναικος μηνι ασκαηνω: 4 records (4 local); other displayed IDs: 281432, 281462, 281504.

**Result:** Six Gaios/Men matches and four vow formulas overlap only in ritual language.

#### 28. PHI 281393 — [edition](https://inscriptions.packhum.org/text/281393)
Date:  Rom. Imp. period .
Damaged text: [----] τειμοθ[εος] [μετ]α γυναικος [και τεκν]ων τε[κμορευσας] [μηνι α]σκ[αηνω] [ευχην].

**Question:** Ritual formula and Timotheos; test missing father's name.

- τειμοθεος.*τεκμορευσας: 1 records (1 local); other displayed IDs: none.
- μετα γυναικος και τεκνων τεκμορευσας: 4 records (4 local); other displayed IDs: 281355, 281356, 281455.

**Result:** Four tekmoreusas + spouse/children formula parallels support rite, not Timotheos.

#### 29. PHI 281025 — [edition](https://inscriptions.packhum.org/text/281025)
Date: not supplied in local corpus.
Damaged text: αυρηλιος ερμαιος τροκονδου την σωματοθηκην [εαυτω και] γυναικι αυτου τυχη μονοις αλλω δε ουδενι ε[ξ]ον [-------] επιθαψαι τινα επι ο πειρασας εκτεισει τω [--------].

**Question:** Trokondas patronymic and wife Tyche; identify next tomb clause.

- ερμαιος τροκονδου: 9 records (9 local); other displayed IDs: 280120, 280315, 280572, 281863, 281864, 282310, 346363, 346404.
- γυναικι αυτου τυχη μονοις: 1 records (1 local); other displayed IDs: none.

**Result:** Nine Hermaios Trokondas records include different wives, ethnic and generations; no other match with Tyche.

#### 30. PHI 282465 — [edition](https://inscriptions.packhum.org/text/282465)
Date:  2nd c. AD .
Damaged text: αυρηλια πολυη[ρ---] αρτεμεισια η αξιολογωτατη αγων[οθετις] δι αιωνος τον ανδριαντα ανεστ[ησεν] εκ των ιδιων του γενομενου αυτη[ς] αδελφου του της αριστης μνημ[ης] αυρηλιον πολυηρωτα--- λαγον.

**Question:** Rare names and perpetual agonothete sister; missing male name segmentation.

- πολυηρωτα: 1 records (1 local); other displayed IDs: none.
- πολυηρ.*αρτεμεισια: 4 records (4 local); other displayed IDs: 282464, 345461, 345462.

**Result:** Later same-stone 345462 changes reading of Polyer... Lagos; separate 282464/345461 confirms woman's status, not full name.

#### 31. PHI 280931 — [edition](https://inscriptions.packhum.org/text/280931)
Date: not supplied in local corpus.
Damaged text: [-]ουβαλλος ο και α[--]ριστος απελευθερος και παροικος [την] σωματοθηκην εαυ[τω και] τη γυναικι αυτου [------]ιν αλλω δε ου[δενι εξε]σται επιθαψε [τινα επ]ει εκτεισει διι σολυμει β.

**Question:** Freedman/paroikos and alias, not necessarily same person in another epitaph.

- ουβαλλος ο και: 1 records (1 local); other displayed IDs: none.
- απελευθερος και παροικος: 15 records (15 local); other displayed IDs: 280319, 280320, 280363, 280398, 280486, 280589, 280624, 280895.

**Result:** Freedman and resident formula widely attested, no second alias or spouse.

#### 32. PHI 281034 — [edition](https://inscriptions.packhum.org/text/281034)
Date: not supplied in local corpus.
Damaged text: -------- δου τη γυν[α]ικι αυτου και αφια τη θυγατρι μονοις [-----] μετα δε το διαβιωσαι ουδεις επισβιασηται επει αποτεισε[ι] εις το ιερωτατο[ν] ταμειον.

**Question:** Aphia daughter and tomb prohibition; missing parents.

- αφια τη θυγατρι μονοις: 1 records (1 local); other displayed IDs: none.
- μετα δε το διαβιωσαι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 33. PHI 346392 — [edition](https://inscriptions.packhum.org/text/346392)
Date:  shortly after 212 AD .
Damaged text: τιτος αυρηλιος αγαθη[μερος -------------]------απολεαυ[-]ε[--] την σωματοθηκ[ην τ]ω προενειμενω αυτου ανεψιω τροκονδα και τω φιλ[ω] μου αυρηλιω επικτητω μαρκελλου και τη γυναικι αυτου πυθιαδι μονοις ετερω δε ουδενι εξεστε επιθαψε τινα επει δωσει τω ταμειω β. [--------].

**Question:** Named friend and wife's name, cousin Trokondas; identify lost kin/sequence.

- αυρηλιω επικτητω μαρκελλου: 1 records (1 local); other displayed IDs: none.
- τροκονδα.*πυθιαδι: 4 records (4 local); other displayed IDs: 280369, 281008, 281031.

**Result:** Other Trokondas/Pythias matches are spouses or children of different named people; reject same identity.

#### 34. PHI 281009 — [edition](https://inscriptions.packhum.org/text/281009)
Date: not supplied in local corpus.
Damaged text: ιερευσαμενος ερμαιου κατεσκευασεν [σω]ματοθηκην εαυτω και τη γυναικι αυτου μαρθα ορεστου ονιαλιος ετερω δε ουδενι εξεσται επικηδευσαι επει εκτεισει [ο πειρασας] προστειμου διι σολυμει [-] και θεα αρτεμιδι [-- και] θεα βησσιδι [ ---].

**Question:** Woman Martha daughter of Orestes and special divine fine clause, missing husband.

- μαρθα ορεστου: 1 records (1 local); other displayed IDs: none.
- διι σολυμει.*θεα βησσιδι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 35. PHI 280705 — [edition](https://inscriptions.packhum.org/text/280705)
Date: not supplied in local corpus.
Damaged text: μειδιας ερμαιου τροκονδου οα τροκονδου τ[η] γυναικι και εαυτω μον[οις] ο δε ανυξας μεθ ημας εκτεισει τω και[σαρο]ς ταμειω [---].

**Question:** Meidias' rare lineage and wife's patronymic Trokondas, missing woman's name or penalty.

- μειδιας ερμαιου τροκονδου: 1 records (1 local); other displayed IDs: none.
- τροκονδου.*γυναικι και εαυτω: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 36. PHI 282067 — [edition](https://inscriptions.packhum.org/text/282067)
Date: not supplied in local corpus.
Damaged text: υπερ ευχης ματ[--- και] της συνβιου αυτ[ου - -] μαυσεος ερμου[ - -].

**Question:** Mauseos family and vow formula target names before lacuna.

- μαυσεος ερμου: 1 records (1 local); other displayed IDs: none.
- υπερ ευχης.*συνβιου: 7 records (1 local); other displayed IDs: 139454, 254953, 267405, 268868, 269288, 269844.

**Result:** Other vow/spouse phrase mostly outside Pisidia; joint name not repeated.

#### 37. PHI 281827 — [edition](https://inscriptions.packhum.org/text/281827)
Date:  Rom. Imp. period .
Damaged text: [--- μαξιμιανειο]υ αγωνος θεμιδο[ς ---] [---] θεμιονεικα[---] [---]κα υιος θεοδο[τος ---] ---.

**Question:** Competition and father Theodotos, missing athlete name.

- μαξιμιανειου αγωνος θεμιδος: 1 records (1 local); other displayed IDs: none.
- θεμιονεικα.*θεοδο: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 38. PHI 281416 — [edition](https://inscriptions.packhum.org/text/281416)
Date:  Rom. Imp. period .
Damaged text: [----]ωνιος [----]ειου υιος [τεκ]μορευσας [μη]νι ασκαηνω ευχην.

**Question:** Vow to Men formula can support omitted verbs but not personal names.

- υιος.*τεκμορευσας: 8 records (8 local); other displayed IDs: 281358, 281368, 281404, 281417, 281435, 281453, 281514.
- τεκμορευσας μηνι ασκαηνω: 20 records (20 local); other displayed IDs: 281341, 281355, 281366, 281379, 281380, 281381, 281382, 281383.

**Result:** Local vow formula confirms ritual, not missing name.

#### 39. PHI 281945 — [edition](https://inscriptions.packhum.org/text/281945)
Date: not supplied in local corpus.
Damaged text: [αναβουρεων ο δημος ---]ν τουλιανδου ιερεα εξ ιερεων μηνος ασκαηνου τον εα[υ]των [φι]λοπατριν κ[αι ευεργετην].

**Question:** Priest ancestor and unusual hereditary hereditary priesthood formula.

- τουλιανδου ιερεα: 1 records (1 local); other displayed IDs: none.
- ιερεα εξ ιερεων μηνος ασκαηνου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 40. PHI 282653 — [edition](https://inscriptions.packhum.org/text/282653)
Date: not supplied in local corpus.
Damaged text: ευξανν θυγατερα αρσα κενδημαρ[ου] του αρσα ανεστησ[εν ------] νεικηνκαικα[---] αρσας κενδημαρο[υ του] αρσα ο πατηρ αυτης.

**Question:** Father Arsas and daughter unknown, rare lineage and victory phrase.

- αρσα κενδημαρου: 1 records (1 local); other displayed IDs: none.
- αρσας κενδημαρου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

### Cilicia (20 targets)

#### 41. PHI 285578 — [edition](https://inscriptions.packhum.org/text/285578)
Date:  23 BC-14 AD .
Damaged text: [----------] καθιερωθη [---] [--- αυτοκρατορος] καισαρος θεου [υιου σεβαστου ---].

**Question:** Augustan titulature determines candidate emperor, missing dedicated object.

- αυτοκρατορος καισαρος θεου υιου: 57 records (1 local); other displayed IDs: 137214, 137313.
- καθιερωθη.*καισαρος θεου: 1 records (1 local); other displayed IDs: none.

**Result:** Imperial divine filiation pan-regional; no exact monument/dedicator.

#### 42. PHI 285803 — [edition](https://inscriptions.packhum.org/text/285803)
Date: not supplied in local corpus.
Damaged text: [---]ηα[---] παυλου του ταπινου πρεσβυτερου υιου του της μακαριας την μνημην αθανασιου.

**Question:** Paul presbyter and Athanasios/Athanasia memorial phrase; lost dedicator.

- παυλου του ταπινου πρεσβυτερου: 1 records (1 local); other displayed IDs: none.
- μακαριας την μνημην αθανασιου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 43. PHI 285383 — [edition](https://inscriptions.packhum.org/text/285383)
Date: not supplied in local corpus.
Damaged text: σωμ[ατο]θηκι [δ]ια[φερ]ον θαλλο[υ υιο]υ προταβ[----] χαρκοτ[υπ]ου και τ[ης γυναικος κτλ ].

**Question:** Rare office/occupation and family identifies possible father -protab-.

- θαλλου υιου προταβ: 1 records (1 local); other displayed IDs: none.
- χαρκοτυπου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 44. PHI 285235 — [edition](https://inscriptions.packhum.org/text/285235)
Date:  491-518 AD.
Damaged text: -----------α--------------στερεθη------ [-------αρ]χειν τοις πα[λαι ------] [--- αυτοκρα]τωρ καισαρ φλαουιος αν[αστασιος ---] ------- απονεμηθεντα πα------ [------ πρ]οσοδον συνιστανα[ι ------] [------ επ]αρχιων καθα[ρως ------] ---------- τοις γ------.

**Question:** Anastasius fiscal order fragment, check precise revenues verb.

- καισαρ φλαουιος αναστασιος: 3 records (1 local); other displayed IDs: 245606, 245607.
- προσοδον συνισταναι: 1 records (1 local); other displayed IDs: none.

**Result:** Other Anastasius titles not same fiscal phrase.

#### 45. PHI 285153 — [edition](https://inscriptions.packhum.org/text/285153)
Date: not supplied in local corpus.
Damaged text: μαρκος αυρηλιος νεων [ουετρα]νος λεγιωνος β παρθεικ[ης και] αυρηλια μα[τ]ιν ινδειν γ[αμβρον] και αυρηλιος --ιλυ[---]ν υιον αυτου και αυρη[λιαν --]αλιν πενθραν αυτου ανε[στησαν --]ουδηικουκουν μνη μη[ς χαριν].

**Question:** Legion II Parthica veteran and wife Matin Indein; missing relatives.

- νεων ουετρανος λεγιωνος: 1 records (1 local); other displayed IDs: none.
- ματιν ινδειν: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 46. PHI 285811 — [edition](https://inscriptions.packhum.org/text/285811)
Date: not supplied in local corpus.
Damaged text: πλωτεινος υγεινου κατεσκευασεν [εαυτω] σορον λιθινην τοπω κεβατεω ζων δ ενανχ[ος εβ]ουληθη οησηι μετα δε τον θανατον αυτου τεθησεται η θυγατηρ αυτου μονη ε[ι δε] τις θησει τινα δωσει τω φισκω δηναρια [τριακ]ο[σ]ια και τη πολει τριακοσια τεθησετα[ι κα]ι [---].

**Question:** Plotinus Hygeinos and rare locality, daughter's name and burial clause.

- πλωτεινος υγεινου: 2 records (2 local); other displayed IDs: 285413.
- τοπω κεβατεω: 2 records (2 local); other displayed IDs: 285413.

**Result:** Later Heberdey-Wilhelm 63.137 gives Aphia wife and revised burial clause. Edition recovery not independent.

#### 47. PHI 286316 — [edition](https://inscriptions.packhum.org/text/286316)
Date: not supplied in local corpus.
Damaged text: σοματωθηκη δηαφεροντα ιανουτος θυγατρος μαριας και γεωργιου [--]0[-]ιρ [---------].

**Question:** Family and late tomb inscription, missing last name.

- ιανουτος θυγατρος: 1 records (1 local); other displayed IDs: none.
- μαριας και γεωργιου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 48. PHI 286370 — [edition](https://inscriptions.packhum.org/text/286370)
Date: not supplied in local corpus.
Damaged text: σωματωθ[ηκη ιρηνης --- και ι]ωαννου υιου μακ[----]πονλ[--] ου κληρωνωμου ιρηνης της πρωγεγραμμενης.

**Question:** John and Irene inheritance phrase determine relation but not lost father.

- ιωαννου υιου μακ: 1 records (1 local); other displayed IDs: none.
- κληρωνωμου ιρηνης: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 49. PHI 285876 — [edition](https://inscriptions.packhum.org/text/285876)
Date: not supplied in local corpus.
Damaged text: [ χαμοσο]ριν ρ[------] καλκαριου κ[αι της] θυγατρος α[υτου σμα]ραγδης.

**Question:** Craft/trade name and daughter Smaragde; recover paternal name if linked witness.

- καλκαριου: 1 records (1 local); other displayed IDs: none.
- θυγατρος αυτου σμαραγδης: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 50. PHI 311796 — [edition](https://inscriptions.packhum.org/text/311796)
Date:  1st-2nd c. AD.
Damaged text: [----] κλαυδιον νανια η συμβιος και οι υιοι αυτου μνημης [χαριν].

**Question:** Nania commemorates Claudius; missing nomen/cognomen.

- κλαυδιον νανια: 1 records (1 local); other displayed IDs: none.
- νανια η συμβιος: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 51. PHI 285521 — [edition](https://inscriptions.packhum.org/text/285521)
Date: not supplied in local corpus.
Damaged text: [ο δεινα νεικησας ---] [θεμιδος τετραετηρικης] [ φιλοτειμηθεισης και] [επιτελεσθε ισης υπο] [αυρ. ζωιλου χρηστου του] αξιολο[γωτατου και] αυρ. διοδ[ω]ριαν[ης θεο]δωρ[ας τη]ς γυναικ[ος] [α]υ[τ]ο[υ της αξ]ιολογωτ[α]τ[η]ς [ε]ξ ιδιων χρηματων αγ[ω]νοθετουντος [α]υτου του φιλοτειμου.

**Question:** Couple financing contest, missing athlete and precise festival.

- ζωιλου χρηστου: 5 records (5 local); other displayed IDs: 285428, 285520, 285522, 285523.
- διοδωριανης θεοδωρας: 5 records (5 local); other displayed IDs: 285428, 285520, 285522, 285523.

**Result:** Four companion copies of same festival sponsorship: distinct winners/events including Konon boys’ boxing; no missing athlete from sponsor alone.

#### 52. PHI 286941 — [edition](https://inscriptions.packhum.org/text/286941)
Date: not supplied in local corpus.
Damaged text: σεργης υιος 0[α]υλου ωλυμπιου ευχαριστων του [-------] του αγιου παντελεημο[νος υπερ της] ειασεος και της οιγηασε[ως ------- τ]ον αγιον τοπον τουτον επο[ιησεν -----] της ειστωας ταυτης οντος παρα[--------] του ευλαβεστατου αναγνωστου κα[---------]ς ει[ς τ]ο εργον τουτο.

**Question:** Christian donor and father Paul Olympios, missing saint-healing clause.

- σεργης υιος: 1 records (1 local); other displayed IDs: none.
- αυλου ωλυμπιου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 53. PHI 286770 — [edition](https://inscriptions.packhum.org/text/286770)
Date:  MAMA III, p. 6 .
Damaged text: αυτοκρατωρ καισαρ ουεσπασιανος σεβαστος πατηρ πατριδος υπατος το η αυτοκρατωρ τιτος καισαρ σεβαστου υιος υπατος το 0 τειμηται [-----------] την γεφυραν κατεσκευασαν εκ δημοσιων δια λ οκταουιου μεμορος πρεσβευτου και αντιστρατηγου υπατου αποδεδειγμενου.

**Question:** Imperial bridge construction and governor distinguish date and missing title count.

- οκταουιου μεμορος: 1 records (1 local); other displayed IDs: none.
- γεφυραν κατεσκευασαν εκ δημοσιων: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 54. PHI 285898 — [edition](https://inscriptions.packhum.org/text/285898)
Date: not supplied in local corpus.
Damaged text: [-----]ιος 0[---] -δην [τ]ον πατερα και αβαν την μητερα και ναν την γυναικα και αβαν την θυγατερα και βρε φος αυτης και χρισαπιαν τον θειον και πατερα και ναν την αδερφην και μητερα.

**Question:** Unusual kinship bundle with names Nana/Aba, missing deceased and repeated relatives.

- χρισαπιαν τον θειον: 1 records (1 local); other displayed IDs: none.
- αβαν την μητερα και ναν: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 55. PHI 285473 — [edition](https://inscriptions.packhum.org/text/285473)
Date: not supplied in local corpus.
Damaged text: [0 ]. α[υρ. λ]ιεις ινδακου κατεσκευασεν εαυτη και ευμενει τω ανδρι αυτης και τεκνοις αυτων μεχρι εγγονους και [νυμφ]ας ος αν δε α[λλον] [επεμβαλη] α[ποδωσει -------] λισα-------- δηναρια εχι [δε] και την σεληνην κεχολωμενην.

**Question:** Personal name plus lunar curse, broken penalty.

- λιεις ινδακου: 1 records (1 local); other displayed IDs: none.
- την σεληνην κεχολωμενην: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 56. PHI 285302 — [edition](https://inscriptions.packhum.org/text/285302)
Date:  100 BC.
Damaged text: [-----] ουαλεριον μαρκου υιον ----------------------------- [μαλλω]των ο δημος τον ευερ[γετην] [και σωτ]ηρα κα[ι] π[α]τρων[α] της [π]ο[λεως].

**Question:** Valerius son of Marcus and Mallos civic honor, missing cognomen/cursus.

- ουαλεριον μαρκου υιον: 1 records (1 local); other displayed IDs: none.
- μαλλωτων ο δημος: 5 records (5 local); other displayed IDs: 285301, 285620, 285621, 285623.

**Result:** Five Mallos honors, not same Valerius son of Marcus.

#### 57. PHI 285303 — [edition](https://inscriptions.packhum.org/text/285303)
Date:  2nd c. AD.
Damaged text: [γαιον ιου]λιον γαιου υιον [-------τ]αουιανον τεσσα[ρων αν]δρων χειλιαρχον πλα[τυση]μον λεγεωνος κεραυ[νοφ]ορου και λεγεωνος [σκυ]θικης ο[ι ι]ερεις της αθηνας [της] μαγα[ρσιας το]ν εαυτων πολειτην.

**Question:** Dual legions and Magarsian Athena, missing Roman personal nomen.

- λεγεωνος κεραυνοφορου: 2 records (1 local); other displayed IDs: 279984.
- λεγεωνος σκυθικης.*μαγαρσιας: 1 records (1 local); other displayed IDs: none.

**Result:** Thunderbolt legion independent witness elsewhere, not joint dual-legion Athena dedication.

#### 58. PHI 285698 — [edition](https://inscriptions.packhum.org/text/285698)
Date: not supplied in local corpus.
Damaged text: ο δημος ο ιεροπολιτων νουμεριον λουσιον νουμεριου υιον κορνηλια νωμεντανον επαρχον τεχνειτων ευσεβη και φιλοτειμον προς την αθη[ναν] και τα αναθηματα [---] [---]ου απο το[υ δ]ημο[υ ---] ---.

**Question:** Exact tria nomina and tribe test civic patron, missing last dedication phrase.

- νουμεριον λουσιον: 1 records (1 local); other displayed IDs: none.
- κορνηλια νωμεντανον: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 59. PHI 286752 — [edition](https://inscriptions.packhum.org/text/286752)
Date: not supplied in local corpus.
Damaged text: γερμανος ιουστου το ηρωον κατασκευασεν εκ των ιδιων εαυτω και τοις κληρονομοις αυτου και του αδελφου μου και τη γυναικ[ι -----].

**Question:** Germanos Ioustos tomb-ownership clause and wife's missing name.

- γερμανος ιουστου: 1 records (1 local); other displayed IDs: none.
- κληρονομοις αυτου και του αδελφου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 60. PHI 285851 — [edition](https://inscriptions.packhum.org/text/285851)
Date: not supplied in local corpus.
Damaged text: [--------] δια ταυτα τιμηθεντα [--------]μου και ιερωσυνη ευετη[ριας και ανδρια]ντων αναστασεσιν [εκ του] δημοσιου.

**Question:** Priest of prosperity and statues public funds, missing honorand.

- ιερωσυνη ευετηριας: 1 records (1 local); other displayed IDs: none.
- ανδριαντων αναστασεσιν: 7 records (1 local); other displayed IDs: 239246, 248943, 259542, 260719, 264424, 345095.

**Result:** Public statues phrase elsewhere but no same priesthood.

### Bithynia (20 targets)

#### 61. PHI 279715 — [edition](https://inscriptions.packhum.org/text/279715)
Date: not supplied in local corpus.
Damaged text: --- [-----]σου αδελφω και μαρκια θεοκλεως συνβιω γλυκυτατω δημοφιλω μνημης χαριν.

**Question:** Marcia daughter of Theocles and Demophilos spouse; unknown brother.

- μαρκια θεοκλεως: 1 records (1 local); other displayed IDs: none.
- δημοφιλω μνημης: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 62. PHI 278741 — [edition](https://inscriptions.packhum.org/text/278741)
Date:  2nd-3rd c. AD.
Damaged text: προυστηνην αν[ε]θηκε φοιβη τατ[α]δος θυγατηρ κ[αι] [ε]λπιδος υπερ τη[ς υγ]εινου σωτηρια[ς και] παραμονης κα[ι ---]δος και υπερ θεσπιο[υ] και αλεξανδριδου [και] οικου αυτων και υπερ [των] κορομανηνων παντω[ν] των θυσιαζοντων εις το ιερον.

**Question:** Multiple beneficiaries of cult prayer, missing beneficiary names.

- φοιβη ταταδος: 1 records (1 local); other displayed IDs: none.
- κορομανηνων παντων: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 63. PHI 278225 — [edition](https://inscriptions.packhum.org/text/278225)
Date:  2nd c. AD?.
Damaged text: [--- κατεσ]κεουασεν ζων και φρον[ων εαυτω και ---] [---]του συνβιω ζησαση ε[τη ---] [ει δε τις σκυλη δωσε]ι προστειμου τη [π]ο[λει - ---].

**Question:** Epitaph fine and damaged wife's age/name, no unique owner based on formula.

- συνβιω ζησαση: 6 records (3 local); other displayed IDs: 277878, 278409, 188319, 266139, 289211.
- σκυλη δωσει προστειμου: 2 records (2 local); other displayed IDs: 278223.

**Result:** Several wives' life-span/fine formulae; local examples don't constrain name/age.

#### 64. PHI 278224 — [edition](https://inscriptions.packhum.org/text/278224)
Date:  1st-2nd c. AD.
Damaged text: σουσος υψαιου ιερο[--- κατεσκευ]ασε το μνημειον εαυ[τω και ---] βαθυλλου τη ε[αυτου γυναικι ζη]σαση ετη κ[αι ---] τω εφεστ[ι]ω τ[ω υιω μου] ζησαν[τι ε]τω[ν ---].

**Question:** Sousos Hypsaios and son Ephestios with wife's patronymic Bathyllos.

- σουσος υψαιου: 1 records (1 local); other displayed IDs: none.
- βαθυλλου.*εφεστιω: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 65. PHI 279110 — [edition](https://inscriptions.packhum.org/text/279110)
Date: not supplied in local corpus.
Damaged text: --ος παλλαδιανος [--- εθηκα την πυελον εμ]αυτ[ω] και τη γυναικι μο[υ] --------------------------- [----------- τεκ]νοις μο[υ ---------] ---------------------- ---------------------------.

**Question:** Name and sarcophagus family formula, missing first name and wife.

- παλλαδιανος.*πυελον: 1 records (1 local); other displayed IDs: none.
- παλλαδιανος.*γυναικι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 66. PHI 277896 — [edition](https://inscriptions.packhum.org/text/277896)
Date: not supplied in local corpus.
Damaged text: χρηστος θρασωνος ζων εαυτω και τη [γυναικι ---] [ζ]ησα[ση ετη ---].

**Question:** Chrestos patronymic Thras on, wife's unknown name.

- χρηστος θρασωνος: 1 records (1 local); other displayed IDs: none.
- θρασωνος.*γυναικι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 67. PHI 277716 — [edition](https://inscriptions.packhum.org/text/277716)
Date:  mid-3rd c. AD.
Damaged text: αυρηλιος κυριλλ[ο]ς κιανος φυλαρχος [φυλης] ηρακλεωτιδο[ς] ζων εαυτω το μ[νημει]ον κατεσκευ[α]σα και τη γλυκυτα[τη μου] [γυναικι αυρη]λια σεουηρα και [---] [------- ει] δε τις ετερον [επενβαλη] [σωμα δωσει] προ[στιμ]ου τω τ[αμειω -].

**Question:** Kianos tribal chief and wife Severa contextual constraint, missing burial clause.

- κυριλλος κιανος: 1 records (1 local); other displayed IDs: none.
- φυλης ηρακλεωτιδος: 2 records (2 local); other displayed IDs: 277755.

**Result:** Second Kios phylarch epitaph names wife Demetria and different father. Broad beneficiary formula possible but no numerical fine or identity.

#### 68. PHI 278800 — [edition](https://inscriptions.packhum.org/text/278800)
Date:  2nd-3rd c. AD.
Damaged text: --- [--- κατεσκευα]σεν εαυτω κ[αι τη γλυκυ]τατη θυγατρι μ[ου τοις δε] [λ]οιποις απαγ[ορευω]. --- ---.

**Question:** Daughter tomb exclusion formula, missing name not recoverable from generic.

- γλυκυτατη θυγατρι μου: 3 records (1 local); other displayed IDs: 287449, 342449.
- λοιποις απαγορευω: 20 records (1 local); other displayed IDs: 166687, 288496, 288638, 288641, 288660, 288690, 288857, 288867.

**Result:** Other daughter formula unrelated regions, no name evidence.

#### 69. PHI 277688 — [edition](https://inscriptions.packhum.org/text/277688)
Date:  84-96 AD.
Damaged text: [---]μαι[--------] [-- ευ]εργετην [-----] [---] ολυμπ[ιον ----] [---]ρον και[------] [---] και ιερεα [----] [---] και κτισ[την της πολεως] [---]πρωτον[-------] [---] δομιτια[νου καισαρος] [σεβασ]του γερ[μανικου ---] [ευερ]γετου [-------].

**Question:** Domitianic civic benefactor and founder; test lost office/name.

- ολυμπ.*δομιτιανου καισαρος: 1 records (1 local); other displayed IDs: none.
- κτιστην της πολεως.*δομιτιανου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 70. PHI 279074 — [edition](https://inscriptions.packhum.org/text/279074)
Date: not supplied in local corpus.
Damaged text: αυρ. παυλεινα ζωσα εαυτη τη[ν σορον κα]τεσκευασα και τη θυγατρι μ[ου αυ]ρ παυλα και προκ[λω α]λεξανδρω και βου[λομαι] μετα το [ημας τεθ]ηναι ετερον μηδενα τεθην[αι ει δ]ε τις π[αρα ταυτα ποιησ]ει δωσει προστειμου τω ιερω[τ]ατω ταμ[ειω --- και] τη πολει.

**Question:** Pa ul eina daughter Paula plus Proklos Alexandros; missing penalty and relationships.

- παυλεινα.*παυλα: 1 records (1 local); other displayed IDs: none.
- προκλω αλεξανδρω: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 71. PHI 279467 — [edition](https://inscriptions.packhum.org/text/279467)
Date: not supplied in local corpus.
Damaged text: αρχεδημος μενισκου αριστωνι πενθερω και νια πενθερα και αφια η θυγατηρ αυ[των ---] ---.

**Question:** Archedemos Meniskos and wife's parents Ariston/Nia; lost final dedication.

- αρχεδημος μενισκου: 1 records (1 local); other displayed IDs: none.
- αριστωνι πενθερω: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 72. PHI 279038 — [edition](https://inscriptions.packhum.org/text/279038)
Date: not supplied in local corpus.
Damaged text: --- [------------ το μν]ημειον κατεσκευασεν [εαυτω και τη γυναικι --- και] μαρκω τω υιω και τοις εκγονοις [---------------]ω διοφαντω προαποθανουσι. [χαιρετ]ε.

**Question:** Marcus son and Diophantos predeceased; missing parents' identities.

- μαρκω τω υιω: 3 records (1 local); other displayed IDs: 241038, 281725.
- διοφαντω προαποθανουσι: 1 records (1 local); other displayed IDs: none.

**Result:** Marcus son common, not co-occurring with Diophantos on same tomb.

#### 73. PHI 278905 — [edition](https://inscriptions.packhum.org/text/278905)
Date: not supplied in local corpus.
Damaged text: αγαθη τυχη. αντιπατρος ζιελ[ου] εθηκα την τ[ραπεζαν μετα - - της γυναικος μου] και ασκληπιοδοτου του αδελφου μου στρατιω[του --- και ---] και των συνγενεων θεοις θρακι[οις ---].

**Question:** Antipatros ZIEL- and soldier brother Asklepiodotos, missing wife.

- αντιπατρος ζιελ: 1 records (1 local); other displayed IDs: none.
- ασκληπιοδοτου του αδελφου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 74. PHI 279398 — [edition](https://inscriptions.packhum.org/text/279398)
Date: not supplied in local corpus.
Damaged text: [---]ω πονπειω ρουφ[---] [--- αν]τωνιανη γυνη αυτο[υ ---] [---]ν υιοι αυτου ννι[---].

**Question:** Pompeius Ruf- with wife Antoniana and sons, broken nominative case.

- πονπειω ρουφ: 1 records (1 local); other displayed IDs: none.
- αντωνιανη γυνη: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 75. PHI 278331 — [edition](https://inscriptions.packhum.org/text/278331)
Date: not supplied in local corpus.
Damaged text: φιλων βασιλου ζων εαυτω [κ]αι τη ιδια [γυναικι ---] ---.

**Question:** Philon father Basilos, missing wife/year.

- φιλων βασιλου: 1 records (1 local); other displayed IDs: none.
- βασιλου.*ιδια γυναικι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 76. PHI 278293 — [edition](https://inscriptions.packhum.org/text/278293)
Date:  Rom. Imp. period.
Damaged text: ασκληπιοδοτος αριστωνο[ς ζη]σας ετη εχει δε συν ε[αυτω] υιον μηνοδοτο[ν ---] [---]η-νγ-μ[---].

**Question:** Asklepiodotos Aristonos and son Menodotos, lost age.

- ασκληπιοδοτος αριστωνος: 1 records (1 local); other displayed IDs: none.
- υιον μηνοδοτον: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 77. PHI 277995 — [edition](https://inscriptions.packhum.org/text/277995)
Date: not supplied in local corpus.
Damaged text: -ο-να ασσκληπιοδο[τ]ου --ιναλ--ινκγκονος ανδρι γλυκυτατω την στηλην εκκ [τ]ων ιδιω[ν] ανεστησα συ[ν τεκνοις -]αμεν[- και -]ε[-]λ[---]. χαιρε παροδε[ι]τα.

**Question:** Wife patronymic Asklepiodotos and stele dedication, lost names.

- ασσκληπιοδοτου: 3 records (3 local); other displayed IDs: 278837, 279007.
- ανδρι γλυκυτατω την στηλην: 2 records (1 local); other displayed IDs: 281657.

**Result:** Rare Asklepiodotos spelling and husband-stele phrase not joint identities.

#### 78. PHI 277775 — [edition](https://inscriptions.packhum.org/text/277775)
Date: not supplied in local corpus.
Damaged text: ακα μηνακωντος θυγατηρ γ[υνη δε] μενεστου ζω[σα ---].

**Question:** Aka daughter Menakon and wife Menestos, remaining clause unknown.

- ακα μηνακωντος: 2 records (2 local); other displayed IDs: 278083.
- μηνακωντος.*μενεστου: 2 records (2 local); other displayed IDs: 278083.

**Result:** 278083 identical alternate edition.

#### 79. PHI 279361 — [edition](https://inscriptions.packhum.org/text/279361)
Date: not supplied in local corpus.
Damaged text: αλβιανος ευτυχης [ζ]ων αυτω και γυναικι λαμ[---].

**Question:** Albianos Eutyches wife Lam-, missing name.

- αλβιανος ευτυχης: 1 records (1 local); other displayed IDs: none.
- ευτυχης.*γυναικι λαμ: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 80. PHI 277945 — [edition](https://inscriptions.packhum.org/text/277945)
Date: not supplied in local corpus.
Damaged text: [-------]ιετει[---] [------]μακαιπα[---] [---------]0[---] [---] παις εμολα χθονα την[δε] [δαιμω]ν αρπασε μ ενθα γαμω [δομο]ν εσχον εζησα τ εικος ε[τη] [ο π]οσεις θαψε με και θυγατηρ.

**Question:** Metrical childhood, marriage and burial by husband/daughter, broken narrative.

- παις εμολα χθονα: 2 records (2 local); other displayed IDs: 279803.
- ποσεις θαψε με και θυγατηρ: 2 records (2 local); other displayed IDs: 279803.

**Result:** SEG30.1434 repartitions same text and proposes Egyptian homeland, Hades instead of daimon; not independent, supplements not letters.

### Pontus and Paphlagonia (17 targets)

#### 81. PHI 265459 — [edition](https://inscriptions.packhum.org/text/265459)
Date: not supplied in local corpus.
Damaged text: [αυρη]λι[ος φ]ιλοκυρι[ος κατεστησα] την [πυ]ελο[ν εαυτω] κ[αι τη γυναικι] μου [--- α]υρ[ηλια αντω]νεινη. και μετα το τεθηναι [ημας ο]ς [α]ν [α]ν[οιξη] την πυ[ε]λον δω[σε]ι τω φισκ[ω] [πεντ]ακις χειλια.

**Question:** Philokyrios and wife Antonine; personal-name correspondence test.

- φιλοκυριος: 12 records (1 local); other displayed IDs: 141070, 188653, 247899, 251251, 269243, 280905, 280906, 283451.
- αντω νεινη: 10 records (2 local); other displayed IDs: 265204, 141387, 264464, 267132, 275122, 279739, 350988.

**Result:** Other Philokyrios/Antonine separately named, not coupled.

#### 82. PHI 265673 — [edition](https://inscriptions.packhum.org/text/265673)
Date: not supplied in local corpus.
Damaged text: --- [--- κατε]σκευασεν και κυριλλη τη θυμηρεστατη γυναικι.

**Question:** Rare endearment Κυρίλλη, missing husband.

- κυριλλη τη θυμηρεστατη: 1 records (1 local); other displayed IDs: none.
- θυμηρεστατη γυναικι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 83. PHI 265934 — [edition](https://inscriptions.packhum.org/text/265934)
Date:  193/4 AD.
Damaged text: --- [--- ζησας καλ]ως και αμεμπτως ε[τ]εσιν ενθα κιμαι μαρκελλα η γυνη μνημης χαριν τω ανδρι ετους.

**Question:** Wife Marcella, husband missing name and age.

- μαρκελλα η γυνη: 1 records (1 local); other displayed IDs: none.
- αμεμπτως ετεσιν ενθα κιμαι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 84. PHI 265511 — [edition](https://inscriptions.packhum.org/text/265511)
Date: not supplied in local corpus.
Damaged text: [---]ογενης χρηστου σιμιοκηνιδι τη ιδια γυναικι ανεστησα την στηλην μνημης χαριν και τοις παραγουσι χαιρειν.

**Question:** Rare female name and father's/man's name terminal -ogenes.

- σιμιοκηνιδι: 1 records (1 local); other displayed IDs: none.
- χρηστου σιμιοκηνιδι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 85. PHI 312458 — [edition](https://inscriptions.packhum.org/text/312458)
Date:  1st-2nd c. AD .
Damaged text: [---] [---] εαυτω εθηκα κ[αι] τη γυναικι μο[υ] πλωτια σανκτ[α].

**Question:** Plotia Sancta wife's name; check alternate source duplication.

- πλωτια σανκτα: 2 records (2 local); other displayed IDs: 266361.
- γυναικι μου πλωτια: 2 records (2 local); other displayed IDs: 266361.

**Result:** 266361 exact alternate text.

#### 86. PHI 265996 — [edition](https://inscriptions.packhum.org/text/265996)
Date:  Rom. Imp. period.
Damaged text: [---]αιτου[---] εφιππ[ιοις χ]ρυσοις [τετει]μημενο[ν και π]ορφυρα κ[ορνηλιο]ν πρεισκ[ον --]ος τον [αυτου] υιο[ν ---] [-]ξι[---] ---.

**Question:** Cornelius Priscus and golden horse gear honor; missing father and office.

- κορνηλιον πρεισκον: 3 records (1 local); other displayed IDs: 283254, 349066.
- εφιππιοις χρυσοις: 2 records (2 local); other displayed IDs: 265997.

**Result:** 265997 competing edition; golden horse/purple motif but Cornelianus/Prisca vs Cornelius Priscus and son's name disputed.

#### 87. PHI 265821 — [edition](https://inscriptions.packhum.org/text/265821)
Date:  Rom. Imp. period.
Damaged text: [---] [απο προγονων βασιλ]εων τετραρχω[ν] [στεφα]νηφορων αγω[νοθετων αρ]χιερεων μαρ[κον ------]ιον αντων[εινον] ---.

**Question:** Genealogy royal/tetrarch ancestry and Marcus Antoninus, missing intermediate nomen.

- βασιλεων τετραρχων: 1 records (1 local); other displayed IDs: none.
- τετραρχων.*αντωνεινον: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 88. PHI 312501 — [edition](https://inscriptions.packhum.org/text/312501)
Date:  1st-2nd c. AD .
Damaged text: [---]ε ερμωνος χ[ρηστε χαιρε] [η συμβιος αυτου] αρια πρειμα ε[αυτης ανδρι] [---]σιον αμφ[ιπολειτη].

**Question:** Husband Hermonos son and wife Aria Prima, rare Amphipolis ethnic.

- ερμωνος.*αρια πρειμα: 2 records (2 local); other displayed IDs: 266301.
- αρια πρειμα.*αμφιπολειτη: 2 records (2 local); other displayed IDs: 266301.

**Result:** 266301 same inscription, Amphipolis case ending variant.

#### 89. PHI 265206 — [edition](https://inscriptions.packhum.org/text/265206)
Date: not supplied in local corpus.
Damaged text: ωλιαν πυθιαδα την παντα αριστην ιουλιου πυθαγορου του φιλοσοφου θυγατερα την επωνυμο[ν] βασιλειαν βασιλευσασαν [---].

**Question:** Pythias daughter philosopher Pythagoras, ceremonial queen, missing institution.

- ωλιαν πυθιαδα: 1 records (1 local); other displayed IDs: none.
- πυθαγορου του φιλοσοφου: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 90. PHI 265824 — [edition](https://inscriptions.packhum.org/text/265824)
Date: not supplied in local corpus.
Damaged text: λουκιου αντωνιου [---] και αντωνιας θεοδωρας υιος [--] μηνων εννεα.

**Question:** Mother Antonia Theodora and father Lucius Antonius, deceased child age nine months, missing name.

- αντωνιας θεοδωρας: 1 records (1 local); other displayed IDs: none.
- λουκιου αντωνιου.*θεοδωρας: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 91. PHI 312492 — [edition](https://inscriptions.packhum.org/text/312492)
Date:  1st-2nd c. AD? .
Damaged text: [---- υ]ποβρυχιος κει[--ται διο]νυσιου υιος [---]ν καλλιππου [---]υα κροκαλαις [---- α]πορραισας θεληαδος αυραις ----.

**Question:** Drowned child poetic context, father Dionysios and Kallippos, missing metrical names.

- υποβρυχιος: 1 records (1 local); other displayed IDs: none.
- κροκαλαις.*θεληαδος: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 92. PHI 265794 — [edition](https://inscriptions.packhum.org/text/265794)
Date:  145-161 AD .
Damaged text: [αυτ]οκρατορι καισ[α]ρι θεου αδριανου υιω θεου τραιανου υιω[ν]ω θεου νερουα εγγονω [τιτω αι]λιω αδριανω αντω[ν]εινω ευσεβει σεβαστω [α]ρχιερει μεγιστω δη[μ]αρχικης εξουσιας [υ]πατω το πατρι πατριδος ιερο[καισαρεω]ν κομανεων [πολις] [---] [---]συν.

**Question:** Antoninus Pius honor for Comana, missing tribunic and closing title.

- ιεροκαισαρεων κομανεων: 3 records (3 local); other displayed IDs: 265320, 265321.
- αδριανω αντωνεινω.*κομανεων: 1 records (1 local); other displayed IDs: none.

**Result:** Comana title earlier/later; no transfer of νεωκόρος/ἄσυλος or titulature.

#### 93. PHI 265597 — [edition](https://inscriptions.packhum.org/text/265597)
Date: not supplied in local corpus.
Damaged text: αλεξανδρος λικινιου και καλη η συνβιος αυτου λικινιω τω πατρι και κουλα τη μητρι [εστ]ησαν το ση[μ]α [μνημ]ης χαρι[ν]. ο δε τ[εχνιτης ---].

**Question:** Alexander father Licinius and mother Koula; sculptor's missing name.

- αλεξανδρος λικινιου: 1 records (1 local); other displayed IDs: none.
- λικινιω τω πατρι και κουλα: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 94. PHI 265583 — [edition](https://inscriptions.packhum.org/text/265583)
Date: not supplied in local corpus.
Damaged text: [ενθαδ] ιουλιανον [β]ουλης κηρυκα γεραιον θαψ αλοχος κεδνη ιουλλα ποσιν φιλον [ος] [τ]ε[σ]σαρας αυτολιπων υι[ου]ς [ε]πι το[ισ]δε θυγατρ[ας] ο[-----]0[-]ασηλ[-] θ[------]σιον.

**Question:** Iulianus council herald, Ioulla and four sons/daughters; missing children.

- ιουλιανον.*βουλης κηρυκα: 1 records (1 local); other displayed IDs: none.
- ιουλλα ποσιν φιλον: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 95. PHI 265902 — [edition](https://inscriptions.packhum.org/text/265902)
Date: not supplied in local corpus.
Damaged text: χρυσος τη ιδια γυναικι βασιλισση συνβιωσαση αυτω σε[μν]ως [τε κ]ε α[μ]ε[μ]π[τως ---] ---.

**Question:** Chrysos wife Basilissa, missing age/life details.

- χρυσος τη ιδια γυναικι: 1 records (1 local); other displayed IDs: none.
- γυναικι βασιλισση: 2 records (1 local); other displayed IDs: 271645.

**Result:** Other Basilissa wife outside local region.

#### 96. PHI 266012 — [edition](https://inscriptions.packhum.org/text/266012)
Date:  Rom. Imp. period.
Damaged text: [--- τ]ου συνζυγος 0[ε]ιλατο[ιο] νοσος με κατ[ε]κτανε [κ]αυτον αν[ει]λ[ε]ν παυλι[ν]α βικτοριω τω ανδρι εκ των [ιδ]ιω[ν] μνημης χαριν [---].

**Question:** Paulina Victor husband, metrical death narrative, broken opening.

- παυλινα βικτοριω: 1 records (1 local); other displayed IDs: none.
- βικτοριω τω ανδρι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 97. PHI 265915 — [edition](https://inscriptions.packhum.org/text/265915)
Date: not supplied in local corpus.
Damaged text: --- [--- φιλτατην] εν γυναιξιν αυρηλιαν τερτυλλαν φιλανδριας κλεος αε[ι]ραμενην τιβ. κλαυδιος φ-----ινος ταυρισκου ---.

**Question:** Aurelia Tertulla ideal wife, husband Tib Claudius F- inos son Tauriskos, missing nomen.

- αυρηλιαν τερτυλλαν: 1 records (1 local); other displayed IDs: none.
- φιλανδριας κλεος: 2 records (1 local); other displayed IDs: 322270.

**Result:** Other phrase Syrian Mawia 425 AD, unrelated woman.

### Cappadocia (3 targets)

#### 98. PHI 287122 — [edition](https://inscriptions.packhum.org/text/287122)
Date: not supplied in local corpus.
Damaged text: ν[---]ας ιασονος [σ]ων και φρονων [ε]αυτω ανεστησα [κ]αι [-]ανακη τη γυναικει ζωση και φρονουση και λαομεδοντι τω υιω μνημης χαριν.

**Question:** Iason patronymic and son Laomedon, wife Anake?, missing father's own name.

- ιασονος.*λαομεδοντι: 1 records (1 local); other displayed IDs: none.
- γυναικει.*λαομεδοντι: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

#### 99. PHI 287111 — [edition](https://inscriptions.packhum.org/text/287111)
Date: not supplied in local corpus.
Damaged text: [---]ιας απο[λ]λωνιου ζων εαυτω και κυριλλη τη γυναικι ζωση [κ]αι απολλωνιω τω χρηστω υιω.

**Question:** Father Apollonios, wife Kyrille and son Apollonios, missing man's first name.

- απολλωνιου.*κυριλλη: 2 records (1 local); other displayed IDs: 223986.
- κυριλλη.*απολλωνιω: 1 records (1 local); other displayed IDs: none.

**Result:** Other Apollonios/Kyrille outside region, no secure identity.

#### 100. PHI 287113 — [edition](https://inscriptions.packhum.org/text/287113)
Date: not supplied in local corpus.
Damaged text: αριαραθης αγιου α[-----------] την εαυτου γυναικ[α -----]ω[-]αν α[-----]μ[--------].

**Question:** Ariarathes Agios and wife dedication, incomplete woman's name and verb.

- αριαραθης αγιου: 1 records (1 local); other displayed IDs: none.
- αριαραθης.*γυναικ: 1 records (1 local); other displayed IDs: none.

**Result:** Both exact constraints lead only to target; no independent corpus witness for missing element. Retain gap.

## Triage
No verified novel decipherment. Strongest matches are known editorial revisions or contextual corroboration with useful false-match controls involving shared ritual/local offices. Physical inspection, full apparatus, exact spacing and specialist review remain necessary.
