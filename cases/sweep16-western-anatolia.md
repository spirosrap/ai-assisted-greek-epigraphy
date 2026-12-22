# Sweep 16 — western Anatolia: 100 damaged targets

Baseline 7af5b6388649d9731165fd612e8f69103da4865a. Five geographic groups of 20 target records, all target IDs absent from baseline case/script mention inventory. These are corpus-based contextual attempts, not 100 decipherments. Alternate editions identified in querying are treated as comparanda and never added to target count. Some records are also extensive editorial reconstructions: bracket removal in searching does not establish visibility. No claim of epigraphic novelty, no direct autopsy.

Reproduce: `python3 scripts/sweep16_western_anatolia.py /tmp/greek-epigraphy-corpus/iphi.json`. 200 explicit tests, using longest literal prefilter and exact regular expression with whitespace and bracket marks removed, preserving dashes. Hits include target itself and alternate editions. Counts are corpus records, not independent stones. Negative exact matches do not establish impossibility.

## Strongest source-checked outcomes

- **Milet VI,3 1429 (352223)**: [lineated edition](https://epigraphy.packhum.org/text/352223) gives only clipped letters in the actual lines and proposed expanded readings separately. [I.Didyma 330 (252465)](https://epigraphy.packhum.org/text/252465) has the full rare combination of hydrophoros of Artemis Pythia, lifelong priestess of Artemis Boulaia and loutrophoros of Great Gods Kabeiroi, borne by Iulia Artemo. It supports the *formula*, not a person: the damaged base has conjectural Iounia, and no known line width. Herda 2013 pp.78–79 discusses Iulia Artemo in [published archaeological study](https://old.ifea-istanbul.net/Rencontres2011/Rencontres_2011_L.pdf#page=90); not new identification.
- **Pergamon IvP II 498 (302163)**: [primary lineation with two versions](https://epigraphy.packhum.org/text/302163) has unknown woman and broken Iulia clause. [IvP II 497 (302162)](https://epigraphy.packhum.org/text/302162) explicitly calls Julia a shared-throne goddess, Nea Nikephoros, daughter of Germanicus Caesar, in the same local dual priesthood, dated 37–39 CE. This supplies a plausible continuation [Γερμανικοῦ Καίσαρος θυγατρός] of the first edition’s Julia cult designation, but twenty-plus letters do not safely fit its eleven printed dashes without metrology (unmeasured dashes may be schematic). The comparator is Otacilia Faustina, not secure identity for the unknown priestess. The alternative version has different syntax and the name Julia is itself incomplete. No new restored text claimed.
- **Thyateira TAM V,2 967 (264397)**: [primary edition](https://epigraphy.packhum.org/text/264397) has two disconnected fragments; its second already prints descent from five high priests and λογ[— —]. [TAM V,2 966 (264396)](https://epigraphy.packhum.org/text/264396) is the bakers’ separate honor, supplies full parents C. Julius Hippianus and Cornelia Secunda, both Asian high priests; grandfather Fl. Moschios and ancestors Flavii Hippianus and Tatia; the same honorand’s lifelong high priesthood. This confirms family/office in a different monument, not exact phrase order or the missing λογ- title. Candidate λογιστοῦ/λογιστήν requires grammar, a line fit, and further evidence; no insertion.
- **Didyma 374 (247447)**: [primary text](https://epigraphy.packhum.org/text/247447) identifies two daughters of a Minnion but names incomplete. [Günther et al., DAI publication](https://publications.dainst.org/books/dai/catalog/view/2102/2894/5480#page=109) already treats the concurrent hydrophoros offices; [Louvre object](https://collections.louvre.fr/ark:/53355/cl010276614) includes another named Minnion with patronymic Aristeos. Distinct demotics are documented in [Didyma 362](https://epigraphy.packhum.org/text/247356) and [Didyma 352](https://epigraphy.packhum.org/text/247346); no choice of daughter names.
- **Caria Aphrodisias 211 (257090)**: dedicator matches 257133 in full family chain, but [Roueché ALA 4](https://insaph.kcl.ac.uk/ala2004/inscription/eAla004.html) and [commentary I.10](https://insaph.kcl.ac.uk/ala2004/narrative/sec-I.html) explicitly note this same man supervised inscription 5. Honorand traditionally Valerian’s son and Gallienus’s brother, but first name remains broken; his family relationship dates joint reign, does not supply praenomen. Not novel.
- **Kaunos I.Kaunos138 (345203)**: [later edition](https://epigraphy.packhum.org/text/345203) explicitly references [older Kaunos36 (259574)](https://epigraphy.packhum.org/text/259574); same lost statue-base fragment. No independent confirmation. **Ammia** 348697: [SEG55.1290](https://epigraphy.packhum.org/text/348697) reports marble stele lower right, now missing; confirms the name ending -enes and mother Meltine, not the paternal name. **Helikon** 353545: [I.Priene101 col.3](https://epigraphy.packhum.org/text/253123) explicitly cross-references IK Priene 58; duplicate edition overlap must not count as separate witness.
- **Hadrian** 351890: [Milet VI,3 1099](https://inscriptions.packhum.org/text/351890) already restores consul III, imperator II in damaged opening; these digits absent from normalized local corpus. No new reading.

## Individual cases

### Ionia (20 targets)

#### 1. PHI 351890
[Edition](https://inscriptions.packhum.org/text/351890);  135-138 AD.

**Damaged edition (normalized corpus):** `αυτοκρ[ατορα καισαρα θεου τραιανου παρθικου] υιον θεο[υ νερουα υιωνον τραιανον αδριανον] σεβασ[τον αρχιερεα μεγιστον δημαρχικης] εξου[σιας το -- υπατον το αυτοκρατορα το] πατ[ερα πατριδος ολυμπιον πανελληνιον πανιωνιον ---------------].`

- `τραιανου παρθικου.*αδριανον`: 97 records, 15 same-region; other displayed IDs: 248716, 248718, 248719, 248725, 252336, 252420, 252421, 252422.
- `αδριανον.*πανελληνιον πανιωνιον`: 2 records, 2 same-region; other displayed IDs: 252336.

Missing tribunician number and honorific end. The full parallel supplies public benefactor formula but fixed titles do not determine regnal number; primary Milet VI,3 1099 gives consul III and imperator II in supplement, not inferred newly.

#### 2. PHI 250019
[Edition](https://inscriptions.packhum.org/text/250019); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[- την λ]ηναν [επ]οησ[ε]ν εππια κουαρτα γυναικι ιδια μνηας χαριν γατα-[-] [ε]αν δε τα [τ]εκνα μ--[--] ους συνε-[---] αντ ελευθ[ερ-] ζωσ[ιν].`

- `εππια κουαρτα`: 1 records, 1 same-region; other displayed IDs: none.
- `κουαρτα.*τεκνα`: 2 records, 1 same-region; other displayed IDs: 259148.

The broken descendants clause cannot be recovered by Eppia Quarta; another Quarta with children is merely homonym. Keep missing permissions open.

#### 3. PHI 352223
[Edition](https://inscriptions.packhum.org/text/352223);  late 2nd/3rd c. AD.

**Damaged edition (normalized corpus):** `[---]0[----] [---]νδι[---] [---]οφο[---] [---]νιαν[---] [---]δο[----] [--- τ]η[ν υδροφορον της πυθιης αρτεμιδος] [και ιερεια]ν δι[α βιου ----------] [και λουτρ]οφο[ρον μεγαλων θεων καβειρων] [--- ιου]νιαν [-----------].`

- `υδροφορον.*λουτροφορον`: 2 records, 2 same-region; other displayed IDs: 252465.
- `λουτροφορον μεγαλων θεων καβειρων`: 2 records, 2 same-region; other displayed IDs: 252465.

Candidate lifelong priesthood of Artemis Boulaia by the rare triple-office sequence in 252465; printed alternate restoration, not visible text. See detailed source note.

#### 4. PHI 251931
[Edition](https://inscriptions.packhum.org/text/251931); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `ευστολιος [με]μοριον ηρμ-[-] [---] μετα γυναικι και παιδιων.`

- `ευστολιος.*μεμοριον`: 1 records, 1 same-region; other displayed IDs: none.
- `μεμοριον.*γυναικι και παιδιων`: 1 records, 1 same-region; other displayed IDs: none.

Eustolios plus memorial and family formula is unique. The broken Herm- personal element cannot be identified.

#### 5. PHI 351882
[Edition](https://inscriptions.packhum.org/text/351882);  late Hellenistic period.

**Damaged edition (normalized corpus):** `μενεκλε[-----------------] τησθες[-----------------] θυγατριδου[ν ------------ πρεσβευ]σαντα εις ρωμ[ην προς την συγκλητον περι του πο]λειτικου συνστ[ηματ]ος κα[ι τειμηθεντα υπο του] [δημου ε]ικονι χρυσηι.`

- `μενεκλε.*θυγατριδου`: 1 records, 1 same-region; other displayed IDs: none.
- `πρεσβευσαντα εις ρωμην.*πολειτικου συνστ`: 1 records, 1 same-region; other displayed IDs: none.

Embassy to Rome and polity language constrains public honor, not Menecles genealogy; exact pair unique.

#### 6. PHI 248929
[Edition](https://inscriptions.packhum.org/text/248929); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `αγαθηι τυχηι [η] βουλη και ο δημο[ς] ετειμησεν ιουλιαν αυρηλιαν αλεξανδραν την λαμπαδαρχισσαν θυγατερα αυρηλιου αλεξανδρου φιλοσεβαστου ταβουλαριου [-----] [-]ινη[-].`

- `ιουλιαν αυρηλιαν αλεξανδραν`: 1 records, 1 same-region; other displayed IDs: none.
- `αλεξανδρου φιλοσεβαστου ταβουλαριου`: 1 records, 1 same-region; other displayed IDs: none.

The daughter and father with tabularius role are unique; neither query resolves residual -ινη- or office suffix.

#### 7. PHI 351895
[Edition](https://inscriptions.packhum.org/text/351895);  reign of Ant. Pius.

**Damaged edition (normalized corpus):** `[η πρωτη της ιωνιας] [ωκισμενη και μητροπολις πολλων και μεγαλω]ν [πολεων εν τε] [τω ποντω και] τη [αιγυπτω και] [πολλαχου τ]ης [οικουμενης] [πολις μιλ]ητο[ς] [αυτοκρατ]ορα κ[αισαρα θεου] [αδριανου] υιον [θεου τραιανου] [παρθικου] υιω[νον θεου νερουα] [εγγονον ---------].`

- `μητροπολις πολλων και μεγαλων πολεων`: 16 records, 16 same-region; other displayed IDs: 252424, 252425, 252426, 252428, 252431, 252500, 351897, 351976.
- `αδριανου.*τραιανου.*νερουα.*εγγονον`: 15 records, 4 same-region; other displayed IDs: 252424, 252426, 351894, 151100, 168662, 170005, 265523, 269668.

Imperial genealogy is Antoninus Pius template but titles vary. The Milesian municipal epithet is formulaic and cannot select missing closing titles.

#### 8. PHI 351314
[Edition](https://inscriptions.packhum.org/text/351314);  Rom. Imp. period.

**Damaged edition (normalized corpus):** `[--- ιο]υλιος [----]ου υιος [----]α σαβι[ν---]λητος.`

- `ιουλιος.*υιος.*σαβιν`: 1 records, 1 same-region; other displayed IDs: none.
- `σαβιν.*λητος`: 3 records, 1 same-region; other displayed IDs: 231184.

Test Sabin- with Julius father-son and final -letos; other hits are not same family. No supplement of the patronymic.

#### 9. PHI 251937
[Edition](https://inscriptions.packhum.org/text/251937); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `το αν[----]ν δι[α]φερι ια[-]ρ[-]ηζι ωνισιανωσμ αιωχα ει και της γυναικος αυτου στρατονει κης.`

- `στρατονει κης`: 18 records, 4 same-region; other displayed IDs: 249083, 255494, 256508, 150228, 152318, 207171, 207172, 264426.
- `γυναικος αυτου στρατονει`: 1 records, 1 same-region; other displayed IDs: none.

Stratonike common with many unrelated occurrences; no second record pairs her with husband. Corrupt male sequence remains.

#### 10. PHI 351951
[Edition](https://inscriptions.packhum.org/text/351951);  2nd c. AD.

**Damaged edition (normalized corpus):** `[----------]τωνι[-------] [--- κατα τα γραφεντ]α ψηφ[ισματα ----] [----- υιον της π]ολεως [-------] [-------- της] γερο[υσιας -----].`

- `υιον της πολεως.*γερουσιας`: 1 records, 1 same-region; other displayed IDs: none.
- `κατα τα γραφεντα ψηφισματα`: 5 records, 5 same-region; other displayed IDs: 247209, 247526, 252418, 351887.

Civic decree formula and gerousia: the latter joint phrase is unique. Name/office cannot be transferred from the Trajan dedication.

#### 11. PHI 247498
[Edition](https://inscriptions.packhum.org/text/247498); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[-----]ομενοι ευ[ανδριδ]ην ακεσων[ιδου] τον γραμματε[α] [του] θεου ταμιευσα[ντα ευ]σεβως μεν προ[ς] [το θ]ειον με[γα]λοψ[υχως] δε προς τας π[αρα]πρασ[ει]ς παρεσχε[τ]ο δικαιος δε και προνο[ου]μενος της [του] τοπου με[γ]αλειο[τη] τος.`

- `ευανδριδην ακεσωνιδου`: 1 records, 1 same-region; other displayed IDs: none.
- `γραμματεα.*μεγαλοψυχως`: 3 records, 1 same-region; other displayed IDs: 283902, 284795.

The existing restored names Euandrides/Akesonides do not recur and therefore do not confirm missing sponsors despite civic secretary parallels.

#### 12. PHI 247264
[Edition](https://inscriptions.packhum.org/text/247264); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `η βουλη και ο δ[ημος] ετειμησεν τι[---] ιον αρτεμων[α] [σ]εβηρον νεικ[ησαντα λαμπ]αδα τ[ην].`

- `αρτεμωνα.*σεβηρον`: 1 records, 1 same-region; other displayed IDs: none.
- `νεικησαντα λαμπαδα`: 3 records, 3 same-region; other displayed IDs: 247241, 247265.

Torch race phrase has local parallels but Artemon Severus does not. No full nomen for Τι[...]ιον.

#### 13. PHI 247266
[Edition](https://inscriptions.packhum.org/text/247266); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `η βουλη και ο δημος ετειμησαν τον αμφιθαλε[α των] μεγαλων διδυμει[ων κ]ομμοδειων υγι [νον -----]ο ν ρ ουφι[νον -]βη[--- [-].`

- `αμφιθαλεα.*κομμοδειων`: 2 records, 2 same-region; other displayed IDs: 247234.
- `υγινον.*ρουφινον`: 1 records, 1 same-region; other displayed IDs: none.

Other amphithales at the Didymeia confirms contest role; not named Hyginos/Rufinus. Incomplete personal name cannot be filled by festival.

#### 14. PHI 247313
[Edition](https://inscriptions.packhum.org/text/247313); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `προφητης [---------] ς φιλιδου εν δε τωι αυτωι εν[ιαυτωι υδρο] φορει η θυγατηρ αυτου χρυσωι.`

- `φιλιδου.*χρυσω`: 1 records, 1 same-region; other displayed IDs: none.
- `υδρο φορει η θυγατηρ αυτου`: 1 records, 1 same-region; other displayed IDs: none.

Same-year daughter hydrophoros Chryso and Philides pairing unique. No basis for unknown prophet's first name.

#### 15. PHI 353545
[Edition](https://inscriptions.packhum.org/text/353545);  ca. 100 BC? .

**Damaged edition (normalized corpus):** `[------]ακιδου [------] [κατα την διαθη]κην [------] ηροστρατιδα ελικωντος ο υιος δημητριος ελικωντα λυ[κομηδου] ο υιος λυκομ[ηδης] κατα την δημ[ητριου] του αδελφου δ[ιαθηκην].`

- `ελικωντα λυκομηδου`: 2 records, 2 same-region; other displayed IDs: 253123.
- `δημητριος ελικωντα`: 1 records, 1 same-region; other displayed IDs: none.

The overlapping PHI253123 repeats the Helikon-Lykomedes will clause and is not independent. First missing testator remains.

#### 16. PHI 248825
[Edition](https://inscriptions.packhum.org/text/248825); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `λευκιον αντωνιον μαρκου υιον [ταμιαν κ]αι αντιστρατηγον πατρων[α και ευεργετην της] αρτεμιδος και της πολεως τε[-------]τη[----- τ]ους ιερους νομ[ους - καθαρως κ]αι δικαι[ως -].`

- `λευκιον αντωνιον μαρκου υιον`: 2 records, 1 same-region; other displayed IDs: 264799.
- `αντωνιον.*αντιστρατηγον.*αρτεμιδος`: 1 records, 1 same-region; other displayed IDs: none.

Roman consul-name homonym outside Ionia does not corroborate quaestor/propraetor career. Verb introducing sacred laws remains unknown.

#### 17. PHI 247447
[Edition](https://inscriptions.packhum.org/text/247447); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[- και -] [----]η αυται υδρ[οφορησαν] θυγατερε[ς -------] [----]ι μιννιων[ος του αριστεο]υ προφητευ[οντος --] [-----] μοναι και πρω[ται] [επι στ]εφανηφορου μ[ιννιωνος] του αριστεου.`

- `μιννιωνος του αριστεου`: 3 records, 3 same-region; other displayed IDs: 247357, 247425.
- `υδροφορ.*θυγατερ.*μιννιων`: 1 records, 1 same-region; other displayed IDs: none.

Prophet Minnion has multiple records; father name and office legitimate comparison, but distinct homonymous Minnions and missing daughters' names remain.

#### 18. PHI 295105
[Edition](https://inscriptions.packhum.org/text/295105);  184/5 AD .

**Damaged edition (normalized corpus):** `προφητης πυθιου [απολλωνος] και ιερευς των παιδω[ν και αγωνοθε]της των δειων [κλ]εο[ξενειων αγω]νων και χοραγ[ος ---] σεβηριανος.`

- `κλεοξενειων αγω`: 7 records, 7 same-region; other displayed IDs: 295230, 295233, 295235, 295236, 295238, 295239.
- `προφητης πυθιου.*σεβηριανος`: 2 records, 2 same-region; other displayed IDs: 295104.

Kleoxeneian festival office tests the proposed cult but Seb erianus compound sequence unique; lost connecting titles unresolved.

#### 19. PHI 247526
[Edition](https://inscriptions.packhum.org/text/247526); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[η βουλη και ο δημος] [ετειμησαν -] [---ο]ν παμφιλον διονυ[σιου] [τ]αμιευσαντα εν πασ[ι φιλ]οτειμως και ποιησαντα [ ποισαντα] παρ εαυτου την εαυτου προγονον λαιλιαν ανχαρηνην υδροφορον της πυθιης αρτεμιδος κατα τα γραφεντα ψηφισμα τα.`

- `παμφιλον διονυσιου`: 1 records, 1 same-region; other displayed IDs: none.
- `λαιλιαν ανχαρηνην`: 1 records, 1 same-region; other displayed IDs: none.

Pamphilos Dionysiou and ancestor Lailia Ancharene unique; no extra personal name or genealogical detail from matching dedication.

#### 20. PHI 247426
[Edition](https://inscriptions.packhum.org/text/247426); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[υδρ]οφ[ορος αρτεμιδο]ς πυθ[ιης η ιερεια] δια βιου τ[ης επι πυρ]γοις αρτε[μιδος αφρο]δεισια διο[--- επι προ]φητου κα[----------] δος θυγα[τηρ -------] και μητρο[ς --------] καλλινικ[ης].`

- `αφροδεισια διο`: 1 records, 1 same-region; other displayed IDs: none.
- `πυθιης.*πυργοις.*καλλινικ`: 1 records, 1 same-region; other displayed IDs: none.

Hydrophoros with lifetime Artemis Pyrgois office and Kallinike cannot identify missing mother/prophet; joint constraint unique.

### Mysia Kaikos, Pergamon (20 targets)

#### 21. PHI 316926
[Edition](https://inscriptions.packhum.org/text/316926);  end 2nd-1st c. BC .

**Damaged edition (normalized corpus):** `[ο δ]ημος ετιμησ[εν] [----]εκρατους ελαιτη[ν ---] [---ο]υ υιου κρασσου ε[---] [δια τε την ιδιαν αυτου] αρετην και δια τη[ν του πατρος] [--- εις το]ν δημον ευν[οιαν ---].`

- `εκρατους ελαιτην`: 1 records, 1 same-region; other displayed IDs: none.
- `ελαιτην.*κρασσου`: 1 records, 1 same-region; other displayed IDs: none.

Elaites plus Crassus father-son pair unique; -ekrates termination not enough to choose personal name.

#### 22. PHI 302239
[Edition](https://inscriptions.packhum.org/text/302239); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[------δο]ς ------δος ------ υιος [------ καδμ]ηιδος [------ καδμ]ηιδος [------ καδμ]ηιδος [------ ασκληπι]αδος ------δος [------δο]ς.`

- `καδμηιδος.*ασκληπιαδος`: 12 records, 12 same-region; other displayed IDs: 316436, 316753, 316812, 316881, 316885, 316897, 316898, 316899.
- `καδμηιδος.*καδμηιδος`: 11 records, 11 same-region; other displayed IDs: 301970, 316433, 316812, 316823, 316897, 316901, 316959, 316960.

Kadmeis/Asklepias tribal labels recur in rosters and distinguish order but not the missing several names.

#### 23. PHI 303053
[Edition](https://inscriptions.packhum.org/text/303053); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[-----------] [ασκληπιαδης] ο δια γε[νους ιερευς το]υ σωτη[ρος ασκληπιο]υ.`

- `ασκληπιαδης ο δια γενους`: 1 records, 1 same-region; other displayed IDs: none.
- `ασκληπιαδης.*σωτηρος ασκληπιου`: 2 records, 2 same-region; other displayed IDs: 316881.

Rare Asklepiades hereditary priest formula already supplied in edition; second name+deity witness does not uniquely identify the lost nomen.

#### 24. PHI 302164
[Edition](https://inscriptions.packhum.org/text/302164);  Roman period?.

**Damaged edition (normalized corpus):** `[--------]0[-------] [---- γενομε]νην [ιερειαν της] [νικηφορου και] πολ[ιαδος αθηνας] [--------]-θ[-------].`

- `νικηφορου και πολιαδος αθηνας`: 17 records, 17 same-region; other displayed IDs: 302015, 302159, 302162, 302163, 302167, 302169, 302173, 302174.
- `γενομενην ιερειαν της νικηφορου`: 4 records, 4 same-region; other displayed IDs: 302166, 302168, 302190.

Athena titles are widespread locally among priestesses; missing name not inferable among 17 records; formula is only support.

#### 25. PHI 302174
[Edition](https://inscriptions.packhum.org/text/302174);  ca. 1st c. AD?.

**Damaged edition (normalized corpus):** `η βουλ[η και ο δημος] ε[τιμησεν] τυλλια[ν ------ τυλλιου θυγατερα] χρυσ[ιππου την ιερειαν της νι]κηφορ[ου και πολιαδος αθηνας] επιτε[λεσασαν την ιερωσυνην ευ]σεβ[ως και αξιως της θεου].`

- `τυλλιου.*χρυσ ιππου`: 1 records, 1 same-region; other displayed IDs: none.
- `τυλλι.*χρυσιππ`: 1 records, 1 same-region; other displayed IDs: none.

Tullia plus Chrysippos survives as partly restored cluster; no corroborating independent record of cognomen.

#### 26. PHI 302163
[Edition](https://inscriptions.packhum.org/text/302163);  ca. 37-39 AD? .

**Damaged edition (normalized corpus):** `[ο δημος] ετιμ[ησεν θυγατερα] ιερε[ιαν της νικηφορου και πολιαδος αθηνας και] ιουλια[ς νεας νικηφορου -----------] αν[αστρεφομενην καλως -------------] -----[-- θυγατερα] ιερε[ως θεου και] ιουλια[ς ---------] αν[αστρεφομενην ----].`

- `νικηφορου και πολιαδος αθηνας και ιουλια`: 2 records, 2 same-region; other displayed IDs: 302162.
- `ιουλιας νεας νικηφορου`: 1 records, 1 same-region; other displayed IDs: none.

Rare paired cult matches Otacilia Faustina's independent honor, but she is not necessarily this woman. Iulia's genealogy possible; two printed versions and no names survive.

#### 27. PHI 302111
[Edition](https://inscriptions.packhum.org/text/302111);  aft. ca. 109 AD .

**Damaged edition (normalized corpus):** `[γαιον αντιον αυλ]ον ιουλ[ιον] [αυλου υιον κουα]δρατον [δις] [υπατον ανθυπατον] ασιας [---].`

- `αντιον αυλον ιουλιον`: 16 records, 11 same-region; other displayed IDs: 302098, 302100, 302101, 302102, 302103, 302106, 302112, 302113.
- `αυλου υιον κουαδρατον`: 9 records, 9 same-region; other displayed IDs: 302098, 302100, 302101, 302102, 302103, 302106, 302112, 317094.

Quadratus imperial cursus repeats; known identity independent of missing additional honor. Do not impose later offices or assume parallel edition is independent.

#### 28. PHI 303151
[Edition](https://inscriptions.packhum.org/text/303151);  bef. 114 AD.

**Damaged edition (normalized corpus):** `[η βουλη] και ο δ[ημος ετειμησεν] [τιβεριον] κλ. παυ[λεινον κλαυδιου] [λουπιανου] υον ανδ[ρος καλου καγαθου κα]ι πρυτα[νεως -------] [--- κ]αι τας α[λλας αρχας και λειτουργιας -------------].`

- `παυλεινον κλαυδιου λουπιανου`: 1 records, 1 same-region; other displayed IDs: none.
- `λουπιανου.*πρυτανεως`: 2 records, 2 same-region; other displayed IDs: 302220.

Paulinus son of Lupianus exact pairing unique; Lupianus prytanis elsewhere supports father's office but no remaining text.

#### 29. PHI 288229
[Edition](https://inscriptions.packhum.org/text/288229); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `αυτοκρατορι καισαρι μαρκω αντωνιω γορδιανω ευσεβει ευτυχει σεβαστω αρχιερει μεγιστω δημαρχικης εξουσιας πατρι πατριδος υπατω ανθυπατω επι ανθυπ[α]του λ[--] [-----].`

- `γορδιανω.*ανθυπατου λ`: 1 records, 1 same-region; other displayed IDs: none.
- `γορδιανω.*επι ανθυπατου`: 1 records, 1 same-region; other displayed IDs: none.

Gordian+proconsul combined unique, L- initial too little to choose governor.

#### 30. PHI 303027
[Edition](https://inscriptions.packhum.org/text/303027);  mid-3rd c. AD.

**Damaged edition (normalized corpus):** `αγαθη τυχη. φλ. ρανιον πωλλιωνα [φλ]αβια[ν]ον [τ]ον [ιε]ρ[εα και] αγωνοθετην του σωτηρος ασκληπιου τον ομωνυμον και φιλτατον υιον [--------].`

- `ρανιον πωλλιωνα`: 1 records, 1 same-region; other displayed IDs: none.
- `πωλλιωνα.*σωτηρος ασκληπιου`: 1 records, 1 same-region; other displayed IDs: none.

Ranius Pollio described as homonymous son; father may have same praenomen/nomen/cognomen, but lost dedicator not established.

#### 31. PHI 302063
[Edition](https://inscriptions.packhum.org/text/302063);  Rom. Imp. period.

**Damaged edition (normalized corpus):** `[σ]εβαστου και του ι --[-] τον ανδριαντα εκ των ιδιω[ν] [αν]δρων ο [---] τρο[--].`

- `ανδριαντα εκ των ιδιω`: 14 records, 1 same-region; other displayed IDs: 170226, 173159, 248583, 249321, 264404, 266466, 267128, 269958.
- `ανδριαντα εκ των ιδιων`: 14 records, 1 same-region; other displayed IDs: 170226, 173159, 248583, 249321, 264404, 266466, 267128, 269958.

Honorific statue-funded formula very common; ambiguous -τρο- not enough for official's name.

#### 32. PHI 302128
[Edition](https://inscriptions.packhum.org/text/302128);  Roman period.

**Damaged edition (normalized corpus):** `[-------- εφηβαρχησαντα τον επι] [ πρυ]τανεως ενιαυτον γυμνασ[ιαρχουντος] [------ο]υ ποπλιου υιου βασσου υπογυμ[νασιαρχουντος] του πολεμωνος.`

- `ποπλιου υιου βασσου`: 3 records, 3 same-region; other displayed IDs: 288343, 302129.
- `βασσου υπογυμνασιαρχουντος`: 3 records, 3 same-region; other displayed IDs: 288343, 302129.

Both Bassus and Polemon's son exact office pair recurs in related ephebic records; missing name persists in 302129 and 288343. Count neither as independent restoration.

#### 33. PHI 302048
[Edition](https://inscriptions.packhum.org/text/302048);  reign of Claudius .

**Damaged edition (normalized corpus):** `τιβ[εριον] καισ[αρα σε]βαστ[ου υιον] --[---] τιβ[εριον] καισ[αρα σε]βαστ[ον --]--[---] τιβ[εριον κλαυδιον] καισ[αρα σε]βαστ[ον -------]--[---].`

- `τιβεριον καισαρα σεβαστου υιον`: 2 records, 1 same-region; other displayed IDs: 255037.
- `τιβεριον κλαυδιον.*καισαρα`: 60 records, 1 same-region; other displayed IDs: none.

Tiberian titulature parallels are common; chronology and sequence statues might constrain but not complete missing trailing status.

#### 34. PHI 302285
[Edition](https://inscriptions.packhum.org/text/302285);  Roman period.

**Damaged edition (normalized corpus):** `[------------]μηδου [μεν θυγατηρ -]ς δε γυνη. [χαιρ]ε.`

- `μηδου.*θυγατηρ.*δε γυνη`: 6 records, 1 same-region; other displayed IDs: none.
- `θυγατηρ.*δε γυνη.*χαιρε`: 14 records, 1 same-region; other displayed IDs: 143630, 183278, 215729, 263970, 267713, 267731, 267743, 267749.

Daughter-wife epitaph recurring; father's -μηδου has multiple candidates and no secure husband.

#### 35. PHI 316754
[Edition](https://inscriptions.packhum.org/text/316754); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `-------------------ων ---------------ις διοκληου [του --- οι εγκριθεντες εις τ]ον ενιαυτον του [πρυτανεως και ιερεως αθ]ηναιου του με[--- γυμνασιαρχου δε μη]τροδωρου [του --- υπογυμνασιαρχου δ]ε κλ ---.`

- `διοκληου.*μητροδωρου`: 3 records, 2 same-region; other displayed IDs: 316885, 350024.
- `αθηναιου.*μητροδωρου.*υπογυμνασιαρχου`: 1 records, 1 same-region; other displayed IDs: none.

Ephebic roster officer Athenaios and Metrodoros pair unique. Other Diokles/Metrodoros matches don't specify same office/year.

#### 36. PHI 316341
[Edition](https://inscriptions.packhum.org/text/316341);  2nd c. AD? .

**Damaged edition (normalized corpus):** `η βου[λη και ο δημος ετιμησεν] ακ[-----] υιο[ν ----------] τον ε[αυτου σωτηρα] και [ευεργετην].`

- `τον εαυτου σωτηρα και ευεργετην`: 21 records, 7 same-region; other displayed IDs: 302032, 302036, 302037, 302038, 302039, 302073, 148535, 180635.
- `ακ.*υιον.*σωτηρα και ευεργετην`: 14 records, 1 same-region; other displayed IDs: 145323, 179236, 180636, 182752, 182755, 183779, 264342, 280141.

Saviour-benefactor common across region; Ak- initial can't establish honorand.

#### 37. PHI 301953
[Edition](https://inscriptions.packhum.org/text/301953);  21 BC or shortly after .

**Damaged edition (normalized corpus):** `αυτοκρατωρ καισαρ θεου υιο[ς] σεβαστος τας [--- αθηναι].`

- `αυτοκρατωρ καισαρ θεου υιος`: 27 records, 3 same-region; other displayed IDs: 301954, 301955, 199050, 213856, 217882, 217883, 227089, 227090.
- `θεου υιος σεβαστος τας`: 1 records, 1 same-region; other displayed IDs: none.

Augustus titulature is frequent but final τας [..] a different clause; no secure cult/building restoration.

#### 38. PHI 316752
[Edition](https://inscriptions.packhum.org/text/316752); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `επι πρυτανεως και ιερεως μηνοφ[α]ντου [του μην]ογενου παιδονομουντων δε --- του αθηναι[ου κ]αι απολλα [του ------- οι εγκριθεντες] εις τους [εφηβους εις τον ενιαυτον τον επι πρυτανεως και ιερεως ---] ---.`

- `μηνοφαντου του μηνογενου`: 1 records, 1 same-region; other displayed IDs: none.
- `μηνοφαντου.*παιδονομουντων`: 1 records, 1 same-region; other displayed IDs: none.

Menophantos Menogenou + paidonomoi unique; names of co-officials cannot be retrieved.

#### 39. PHI 302120
[Edition](https://inscriptions.packhum.org/text/302120);  Roman period .

**Damaged edition (normalized corpus):** `0[---]υ[-------- ιερεα] δια [γ]ενους [χιλιαρχον δε και] κυρηναικης [λεγεωνος αμφοτερ]ων γυμνασ[ιαρχησαντα των γυ]μνασιων σπ[ουδαιως και προ]νοησαντα τ[ης νεων τε και εφη]βων αγωγης [και παιδειας νο]μιμως και φ[ιλοδοξως ----].`

- `κυρηναικης λεγεωνος αμφοτερων`: 1 records, 1 same-region; other displayed IDs: none.
- `χιλιαρχον.*γυμνασιαρχησαντα`: 1 records, 1 same-region; other displayed IDs: none.

Military tribune of Cyrenaica and gymnasiarch combined unique; missing first legion and name unknown.

#### 40. PHI 302141
[Edition](https://inscriptions.packhum.org/text/302141); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[η γερουσι]α ετιμησεν [---------]ενους υιον κορνηλια[νον γενομενον ιερεα τιβεριο]υ κλαυδιου καισαρο[ς σεβαστου] [καλως τελεσαντα] την ιερ[ωσυνην].`

- `κορνηλιανον γενομενον ιερεα`: 1 records, 1 same-region; other displayed IDs: none.
- `κορνηλιανον.*κλαυδιου καισαρος`: 1 records, 1 same-region; other displayed IDs: none.

Cornelianus priest of Claudius uniquely attested in queried corpus; incomplete -enous patronymic unresolved.

### Caria (20 targets)

#### 41. PHI 262902
[Edition](https://inscriptions.packhum.org/text/262902); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[και]σα[ρα] δρουσ[ον γερμ]ανι[κ]ον [σ]ε[β]αστο[ν] [αρχ]ιερεα με[γιστον] [δημ]αρχικης [εξουσιας] [το - - αυ]τοκρα[τορα το -] [ο δη]μος [καισαρεω]ν τρ[αλλιανων -] [-----]αμ[-] [-----]αν[-] [----]ατ[-].`

- `δρουσον γερμανικον σεβαστον`: 1 records, 1 same-region; other displayed IDs: none.
- `καισαρεων τραλλιανων`: 10 records, 9 same-region; other displayed IDs: 262906, 262922, 262949, 262953, 262960, 262976, 262977, 262978.

Claudius emperor nomen supported by Drusus Germanicus; Tralles civic title survives elsewhere, but exact imperial count uncertain.

#### 42. PHI 262652
[Edition](https://inscriptions.packhum.org/text/262652); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[---]ικος δηιδαμιη τη γυναικι [μνειας] χαριν ητις κειται εν τη σορω [και υ]γιαινοντι υω.`

- `δηιδαμιη τη γυναικι`: 1 records, 1 same-region; other displayed IDs: none.
- `δηιδαμιη.*υγιαινοντι`: 1 records, 1 same-region; other displayed IDs: none.

Deidamia wife with Hygianon son unique; lost husband -ikos cannot be established.

#### 43. PHI 283094
[Edition](https://inscriptions.packhum.org/text/283094);  reign of Domitian? .

**Damaged edition (normalized corpus):** `αυτοκρατορα κα[ισαρα] ουεσπασιανου [[υιον δομετιανον ---]] σεβαστον το κοινον το ιδυμιων τον παντων ανθρωπων σωτηρα και ευεργε[ταν] ευχαριστιας ενεκα τας εις αυτον θεοις.`

- `το κοινον το ιδυμιων`: 2 records, 2 same-region; other displayed IDs: 262181.
- `ιδυμιων.*σωτηρα και ευεργεταν`: 2 records, 2 same-region; other displayed IDs: 262181.

Domitian erased title compared against same koinon dedication; recognition of erasure not license to determine longer lost wording.

#### 44. PHI 259565
[Edition](https://inscriptions.packhum.org/text/259565); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[ο δημος ο καυνιων ετειμησεν] [χρυσω στεφαν]ω και εικονι [χαλκη διον]υσιαν αγρεοφων[τος του ----]οτου καυνιαν [πατρος και] προγονων στε [φανηφορω]ν και ενδοξων ι[ερασαμενη]ν των σεβαστων [σεμνως και] φιλοτειμως αλι [---------]νην αρετης ενε[κεν και ευν]οιας τη[ς εις αυ]τον.`

- `διονυσιαν αγρεοφων`: 2 records, 2 same-region; other displayed IDs: 345207.
- `αγρεοφων.*καυνιαν`: 2 records, 2 same-region; other displayed IDs: 345207.

Another text with Dionysia Agreophon is probable edition overlap; family honors plausible but honor term missing.

#### 45. PHI 259616
[Edition](https://inscriptions.packhum.org/text/259616); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `τουτο το ηροιον [- του -] και γυναικος αυτου [----]ετ[-] και τεκνων αυτων ος αν δε [ετερον τινα] θη δωσι τη γερουσια πεν[τακοσια ].`

- `ηροιον.*γυναικος αυτου.*τεκνων αυτων`: 2 records, 2 same-region; other displayed IDs: 345250.
- `ηροιον.*δωσι τη γερουσια πεντακοσια`: 2 records, 2 same-region; other displayed IDs: 345250.

Tomb penalty 500 to gerousia repeated; monetary formula does not identify spouse or owner.

#### 46. PHI 345203
[Edition](https://inscriptions.packhum.org/text/345203);  late reign of Hadrian/reign of Ant. Pius .

**Damaged edition (normalized corpus):** `ο δημος ο καυν[ιων και η βου]λη ετειμησεν τιτ[ον φλαουιον] τιτου φλαουιου τι[τιανου υιον] κυρεινα μεττιανο[ν ----] [------------].`

- `φλαουιου τιτιανου`: 4 records, 3 same-region; other displayed IDs: 259574, 345204, 223669.
- `κυρεινα μεττιανον`: 2 records, 2 same-region; other displayed IDs: 259574.

Older Kaunos36 and I.Kaunos138 are same now-lost base; repeated name is edition duplication, not confirmation of missing offices.

#### 47. PHI 353716
[Edition](https://inscriptions.packhum.org/text/353716);  prob. Roman period .

**Damaged edition (normalized corpus):** `ο δη[μος και η βουλη] και η [ιερα γερουσια] στε[φανουσιν ιερεα] διον[υσιον και την γυναι]κα σ[---- ανδρα] αγα[θον γενομενον]. ο δη[μος και η βουλη] και η [ιερα γερουσια ε]στε[φανωσαν ιερεα] διον[υσιον και τεθη]κασ[ι την στηλην και το] αγα[λμα αυτου].`

- `ιερεα διονυσιον.*γυναι`: 1 records, 1 same-region; other displayed IDs: none.
- `διονυσιον.*στηλην και το αγα λμα`: 1 records, 1 same-region; other displayed IDs: none.

Two honor versions on target name Dionysios; no other independent text identifies wife's S- name.

#### 48. PHI 353648
[Edition](https://inscriptions.packhum.org/text/353648);  Roman period .

**Damaged edition (normalized corpus):** `[ιερευς εξ επ]ανγε[λιας θρασυμ]αχος [--- κω]ραζευς [-----]ου αν[-] [-----] και -[-].`

- `θρασυμ αχος`: 48 records, 4 same-region; other displayed IDs: 261744, 262211, 283056.
- `θρασυμαχος.*κωραζευς`: 1 records, 1 same-region; other displayed IDs: none.

Thrasymachos occurs widely, but associated Korazeus only this item. Father's name unresolved.

#### 49. PHI 353599
[Edition](https://inscriptions.packhum.org/text/353599);  Hellenistic period? .

**Damaged edition (normalized corpus):** `[---] ιερεως [---] [-- το]υς και [----] [---]ρος νεα[νισκ--] [-- τ]ους 0[αναμαρεας --] [---]ο[------].`

- `νεανισκ.*αναμαρεας`: 1 records, 1 same-region; other displayed IDs: none.
- `νεανισκ.*παναμαρεας`: 0 records, 0 same-region; other displayed IDs: none.

Explicit Panamarean ethnic hypothesis tested; absence under normalized literal Π vs digit 0 is inconclusive; no name or priest recovered.

#### 50. PHI 345249
[Edition](https://inscriptions.packhum.org/text/345249);  Rom. Imp. period .

**Damaged edition (normalized corpus):** `[-----]κης της κα[ι --- γυναικος απολλ]ωνιανου ε[----- θυγατρος δ]ε καικιλι[ου ------] [---------------].`

- `γυναικος απολλωνιανου`: 2 records, 2 same-region; other displayed IDs: 259614.
- `θυγατρος δε καικιλιου`: 2 records, 2 same-region; other displayed IDs: 259614.

Repeated wife Apollonianos and Caecilius father sequence suggests overlap; no additional constraints to fill woman's cognomen.

#### 51. PHI 262810
[Edition](https://inscriptions.packhum.org/text/262810); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `παπυλος ξουθου απολλωνιαν αρισ[τ]ολεου του ν[----]σσου την εαυτου γυναικα σωφροσυνης και ευνοιας ενεκεν.`

- `παπυλος ξουθου`: 1 records, 1 same-region; other displayed IDs: none.
- `απολλωνιαν αριστολεου`: 1 records, 1 same-region; other displayed IDs: none.

Papylos son of Xouthos plus wife Apollonia Aristoleos is unique; ancestor beginning N and ending ssos not recoverable.

#### 52. PHI 260196
[Edition](https://inscriptions.packhum.org/text/260196); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[-]κου[---] [- υ]περ μυ[λ]ασεω[ν] ενιππου ιερευ[ς] [-ο]υ του απολλωνιου [-]ινου φιλιππος αρε[-]εας αντιγονου [- ιε]ρεις απολλωνιος [-] απολλωνιος αισ[-] ουλιαδου αισχινης [-]τεου φιλοκλης [-] πυ[-].`

- `ενιππου ιερευ`: 2 records, 2 same-region; other displayed IDs: 353701.
- `ουλιαδου αισχινης`: 1 records, 1 same-region; other displayed IDs: none.

Priest of riding group formula elsewhere, but Ouliades Aischines unique; missing personal names cannot transfer.

#### 53. PHI 257291
[Edition](https://inscriptions.packhum.org/text/257291); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[η γε]ρουσια ετει[μησεν] και μετηλ[λακχοτ]α αιλιον κλαυδιον [- α]γαθημερου [υιον -] ζησαντα [καλως και ε]ναρετως [τειμηθεντα] υπο τε [της γερουσιας ε]πι [τω -------] [και υπο του δημου] [επι τω -----].`

- `αιλιον κλαυδιον.*αγαθημερου`: 1 records, 1 same-region; other displayed IDs: none.
- `αγαθημερου.*γερουσιας`: 2 records, 1 same-region; other displayed IDs: 248319.

Aelius Claudius son of Agathemeros unique; other Agathemeros gerousia record not enough to fill honor rationale.

#### 54. PHI 345246
[Edition](https://inscriptions.packhum.org/text/345246);  Rom. Imp. period? .

**Damaged edition (normalized corpus):** `[------] [-- κ]αι ζωτικον [τον πο]θητοτατον [υιον τ]ελευτη[σαντα]ς επι της [ξενης] μνημης χα[ριν].`

- `ζωτικον.*ποθητοτατον`: 2 records, 2 same-region; other displayed IDs: 259611.
- `τελευτησαντας επι της ξενης`: 2 records, 2 same-region; other displayed IDs: 259611.

Zotikos beloved son and death abroad exact two records likely parallel editions, not newly recovered siblings.

#### 55. PHI 257495
[Edition](https://inscriptions.packhum.org/text/257495); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[-] [- τ]ου οικου του[του -] [-]λιλ[---] περι φλαουιον επιφα[νιον -] [- ε]ρμιαν ο[ικ]ειοι βικτορος τ[-] [- λα]μ επαρχ[---]τ[----]ιιλι[-] [-]λισαν [-]ιαφωιι.`

- `φλαουιον επιφανιον`: 1 records, 1 same-region; other displayed IDs: none.
- `οικειοι βικτορος`: 1 records, 1 same-region; other displayed IDs: none.

Flavius Epiphanios and Victor's household both unique here; missing official/personal elements not secure.

#### 56. PHI 257090
[Edition](https://inscriptions.packhum.org/text/257090); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[η πολις] [-----]ον λι[κιννιο]ν ουα[λεριαν]ον υι[ον και α]δελ[φον τω]ν σεβα[στων τ]ον εαυ[τ]ης ευεργετην προνοησαμενου της αναστασεω[ς] του αξιολογωτατου αντωνιου νεικομαχου του πατρος του πρωτου αρχοντος αντωνιου κλαυδιου νεικομαχου αρχιερεων εκγονου.`

- `αντωνιου νεικομαχου`: 7 records, 7 same-region; other displayed IDs: 257094, 257095, 257133, 257392, 265152, 265153.
- `αντωνιου κλαυδιου νεικομαχου`: 2 records, 2 same-region; other displayed IDs: 257133.

Nikomachos ancestors recur locally, yet imperial honorand lost nomen determined by chronology only with source; no extra restoration.

#### 57. PHI 353635
[Edition](https://inscriptions.packhum.org/text/353635);  Roman period .

**Damaged edition (normalized corpus):** `[ιερευς] [αριστειδης] [θευδωρου κολιοργευς] [-----] [---- συνεφιλοτιμουντο οι υιοι αυτ]ου αρισ[τει]δης αριστειδου του θευδωρου ιεροκλης αριστειδου του θευδωρου λιοργεις.`

- `αριστειδης θευδωρου κολιοργευς`: 1 records, 1 same-region; other displayed IDs: none.
- `ιεροκλης αριστειδου του θευδωρου`: 1 records, 1 same-region; other displayed IDs: none.

Aristeides and Hierokles family forms repeated internally; comparative query no external evidence for missing offices or sponsor.

#### 58. PHI 257902
[Edition](https://inscriptions.packhum.org/text/257902); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `ο δημος ετειμησεν σολωνα ατταλου φιλον πρωτον [α]νεντα σειτ[ου] υπερ πα[--------------] [--]οθεσιν.`

- `σολωνα ατταλου`: 1 records, 1 same-region; other displayed IDs: none.
- `φιλον πρωτον ανεντα σειτ`: 1 records, 1 same-region; other displayed IDs: none.

Solon Attalos honor grain-release action unique. Missing beneficiary and occasion cannot transfer from broad grain decrees.

#### 59. PHI 345137
[Edition](https://inscriptions.packhum.org/text/345137);  Rom. Imp. period.

**Damaged edition (normalized corpus):** `[---------] ζησαντα σωφρονως και σεμνως και αναλογουντως τη ιδια αξια ιερατευσαντα δε και νεικης και διος ολυμπιου σικελια αγρεοφωντος καυνια και καλυνδια τον εαυτης υιον θεοις.`

- `σικελια αγρεοφωντος`: 1 records, 1 same-region; other displayed IDs: none.
- `νεικης και διος ολυμπιου`: 1 records, 1 same-region; other displayed IDs: none.

Agreophon daughter Sicily and priest of Victory/Zeus unique; missing son's name not shared.

#### 60. PHI 264926
[Edition](https://inscriptions.packhum.org/text/264926);  1st c. AD?.

**Damaged edition (normalized corpus):** `φαμιλιας μονομαχων και καταδικων τιβεριου κλαυδιου παυλεινου αρχιερεως υου τι[β]εριου κλαυδιου [---.`

- `φαμιλιας μονομαχων και καταδικων`: 1 records, 1 same-region; other displayed IDs: none.
- `κλαυδιου παυλεινου αρχιερεως`: 2 records, 1 same-region; other displayed IDs: 341088.

Gladiator familia phrase unique; two Claudian Paulinus high-priest hits not adequate to determine father's nomen.

### Lydia (20 targets)

#### 61. PHI 264036
[Edition](https://inscriptions.packhum.org/text/264036); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `--- τον υιον συτεας τον πρ[ο]γονον οι συνγενεις τον συν[γενη ---].`

- `συτεας τον προγονον`: 1 records, 1 same-region; other displayed IDs: none.
- `συτεας.*συνγενεις`: 1 records, 1 same-region; other displayed IDs: none.

Syteas kinship pair unique; no identity for missing son or ancestor.

#### 62. PHI 264397
[Edition](https://inscriptions.packhum.org/text/264397); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `αγαθηι τυχηι. ταβειρηνοι ετειμησαν και ανεθηκαν εκ των ιδιων γ ιο[υλι]ον ιουλιανον τατιανον [ασια]ρχην αγωνοθετ[ην ---] [--- απογονον] αρχιερεων [και] λογ[--] ευεργετην της κατοι[κιας].`

- `ιουλιανον τατιανον`: 2 records, 2 same-region; other displayed IDs: 264396.
- `ταβειρηνοι.*ιουλιανον`: 1 records, 1 same-region; other displayed IDs: none.

Independent bakers' honor identifies parents and priesthood of same Iulianus Tatianus; lost offices or genealogical phrase plausible, but same man's other dedication not same wording.

#### 63. PHI 348697
[Edition](https://inscriptions.packhum.org/text/348697);  Rom. Imp. period .

**Damaged edition (normalized corpus):** `[ ετους -]ζ μηνος [0--] [-----]ενης 0[0--] [---- κ]αι μελτινη [η γυνη αυ]του αμμιαν [την εαυ]των θυγατε[ρα] [ ε]τειμ[ησαν].`

- `μελτινη.*αμμιαν`: 3 records, 2 same-region; other displayed IDs: 263700, 270931.
- `μελτινη.*θυγατερα`: 5 records, 4 same-region; other displayed IDs: 277523, 348426, 348728, 285436.

Meltine/Ammia pairing has near identical 348426 and unrelated Ammianos hits; duplicates and masculine names cannot identify husband.

#### 64. PHI 277459
[Edition](https://inscriptions.packhum.org/text/277459);  132/133 AD .

**Damaged edition (normalized corpus):** `ετους μηνος υπερβερταιου μενανδριωνα τελευτησαντα -[---] ετειμησαν τιτος φλ. γλυκων και μενανδρος εβενου ο πατηρ αυτου συν τη μ[η]τρι αυτου θετιδι.`

- `μενανδριωνα.*γλυκων`: 1 records, 1 same-region; other displayed IDs: none.
- `μενανδρος εβενου`: 1 records, 1 same-region; other displayed IDs: none.

Menandrion, Glykon and Menandros Ebenos combination unique; missing age/date cannot be extrapolated.

#### 65. PHI 348694
[Edition](https://inscriptions.packhum.org/text/348694);  Rom. Imp. period .

**Damaged edition (normalized corpus):** `[---- και] τυρανις ν [--- τον ε]ατων υιον [και --- τ]ον αδελφον [και η γυν]η λικιννια.`

- `τυρανις.*λικιννια`: 1 records, 1 same-region; other displayed IDs: none.
- `τυρανις.*υιον`: 1 records, 1 same-region; other displayed IDs: none.

Tyrannis/Likinnia family cluster unique; unnamed son and brother remain.

#### 66. PHI 264391
[Edition](https://inscriptions.packhum.org/text/264391); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `αγα[θ]ηι τυ[χ]ηι. μοσχιανου φιλον υιο[ν] αγωνοθετης ο σεκ[ουν]δος αρχιατρου τ[ιμα πολ]λακις ερμοφι[λον αρχια]τρων πατερος 0[-------] θειου κ[α]ι αδελφου [τερψι]βροτοιο πατρης λ[-------] τε γυης [--]παν[-------]οιο γενο[υ]ς κλ[---] ---.`

- `μοσχιανου φιλον υιον`: 1 records, 1 same-region; other displayed IDs: none.
- `ερμοφιλ.*αρχιατρων`: 1 records, 1 same-region; other displayed IDs: none.

Poetic physician genealogy Hermophilos has no second record with same father/uncle pair; unknown lines remain.

#### 67. PHI 264582
[Edition](https://inscriptions.packhum.org/text/264582); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[---]ος ευτε[---] [---]ου γυναικι κ [---] [--- εξουσιαν εχον]τος αλλο πτωμα [επεμβαλειν ---] [--- θυ]ατειρηνων πολει δηναρια α[ ---] [--- ανθυπατω] πωλλιωνι μηνος ξανδικο[υ ---].`

- `πωλλιωνι μηνος ξανδικου`: 1 records, 1 same-region; other displayed IDs: none.
- `θυατειρηνων.*ανθυπατω`: 5 records, 5 same-region; other displayed IDs: 264482, 264515, 264573, 264581.

Pollion month Xandikos not repeated; local proconsular formula alone cannot determine missing owner/date.

#### 68. PHI 349374
[Edition](https://inscriptions.packhum.org/text/349374);  139/140 AD .

**Damaged edition (normalized corpus):** `[ετους ρ] μ[η]νος υ[π]ε[ρβ]ετε[ου] [----]ς ολυμπικου υιος [ετων --- π]οιησαντος την στηλ[ην] [και το μ]νημειον ολυμπικου του [πατρο]ς χαιρε.`

- `ολυμπικου υιος`: 1 records, 1 same-region; other displayed IDs: none.
- `ολυμπικου του πατρος`: 1 records, 1 same-region; other displayed IDs: none.

Olympikos father and son relationship unique; no basis to identify the deceased son's name or lost age.

#### 69. PHI 264350
[Edition](https://inscriptions.packhum.org/text/264350);  49? BC.

**Damaged edition (normalized corpus):** `αγαθη τυ[χη]. η βουλη και ο δημος ετειμησαν εικονων και ανδριαντων αναθεσει εν τοις επισημοτατοις της πολεως τ[ο]ποις λ αντωνιον [μαρκου] [υιον ---].`

- `εικονων και ανδριαντων αναθεσει`: 1 records, 1 same-region; other displayed IDs: none.
- `λ αντωνιον μαρκου`: 1 records, 1 same-region; other displayed IDs: none.

Lucius Antonius son of Marcus local exact unique; incomplete honorand cognomen not recovered.

#### 70. PHI 263464
[Edition](https://inscriptions.packhum.org/text/263464); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[---]σοις φ[---] τη δε ιερ[---] ρης ενθαδε [--- ε]τειμησεν δ[---] ιερευς απο[---]δης φιλανδ[ριας ε]νεκε[ν].`

- `ιερευς απο.*φιλανδριας`: 1 records, 1 same-region; other displayed IDs: none.
- `ιερευς.*φιλανδριας`: 1 records, 1 same-region; other displayed IDs: none.

Philandria and priest in same context unique; no secure priest-name expansion.

#### 71. PHI 348151
[Edition](https://inscriptions.packhum.org/text/348151);  129-27 BC.

**Damaged edition (normalized corpus):** `επι ιερεως της [ρωμης ----] του μενεκρατου [------] μηνος ενβολιμο[υ ------] ηροστρατος ηροστ[ρατου --].`

- `μενεκρατου.*μηνος ενβολιμο`: 1 records, 1 same-region; other displayed IDs: none.
- `ηροστρατος ηροστρατου`: 2 records, 1 same-region; other displayed IDs: 256571.

Herostratos son of Herostratos occurs locally again; epigraphic occurrence different, cannot determine unnamed priest of Rome.

#### 72. PHI 349067
[Edition](https://inscriptions.packhum.org/text/349067);  late 2nd/early 3rd c. AD .

**Damaged edition (normalized corpus):** `[-----παρ]θι[κον μεγιστον γης] και θαλασσης [δεσ]ποτην η δ[-]υ[-]ετ[--] κατοικια χαρισαμενου ε[ις] την του ανδριαν[τος] αναστασιν αλεξα[νδρ]ου ερμιππου τ[ου] [----ο]υ σ[-].`

- `αλεξανδρου ερμιππου`: 1 records, 1 same-region; other displayed IDs: none.
- `γης και θαλασσης.*κατοικια`: 1 records, 1 same-region; other displayed IDs: none.

Alexander son Hermippos unique with imperial dedication; residence and emperor's name lost; Parthikos title not unique.

#### 73. PHI 263923
[Edition](https://inscriptions.packhum.org/text/263923); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `μεγας [μην] πετραειτης [-------- βα]σιλευων και μ[εγαλη θεων] μητηρ ταζη[νη. --------]κος τατιαν[ου --------]μην εποιησ[α ---------] απελεγχθ[εις υπο των αν]τιδικων νυ[ν ιλασαμενος] μετα υιου [εστηλλογρα]φησα τας δ[υναμεις ---]. ετους σ[-- μηνος -------]ου.`

- `μην πετραειτης`: 1 records, 1 same-region; other displayed IDs: none.
- `μητηρ ταζηνη`: 2 records, 2 same-region; other displayed IDs: 263870.

Meter Tazene local cult recurs; Men Petraeites unique. Neither confirms petitioner Tatianos' son or date.

#### 74. PHI 349505
[Edition](https://inscriptions.packhum.org/text/349505);  2nd c. AD .

**Damaged edition (normalized corpus):** `[------] ολιγων επακουσον παροδιτα ου γαρ αντιπαλος εδαμεν με τον αθλιον ουδ εδυνατο. ει δε νοσω προδο[θ]εις υπο μυρης ωδε εφονευθην ογδον πυκτευσας εσχα τελος θανατου τουτ ε[φ]ερεν στεφανω προς φιλαδελφεων αστυ κατελθειν. συνφερουσα στεφανω τω ιδιω ανδρι μνειας χαριν.`

- `ογδον πυκτευσας`: 1 records, 1 same-region; other displayed IDs: none.
- `φιλαδελφεων αστυ`: 1 records, 1 same-region; other displayed IDs: none.

Boxer eighth bout and Philadelphia pairing alone unique; no independent name. Metrical opening may constrain words but cannot choose text.

#### 75. PHI 263702
[Edition](https://inscriptions.packhum.org/text/263702);  244/5 AD.

**Damaged edition (normalized corpus):** `[ε]τους μηνος ξανδικου --. [κο]σμος και ιουλια το γλ[υκυτα]τον τεκνον τροφι[μον] [ζη]σαντα ετη και ---- [---]ς ο αδελφος και 0----[--] ο πατρως μετα των [ιδιων] [μν]ειας χαριν ετειμησ[αν].`

- `κοσμος και ιουλια`: 1 records, 1 same-region; other displayed IDs: none.
- `κοσμος.*τροφ[ιιο]μον`: 1 records, 1 same-region; other displayed IDs: none.

Kosmos and Ioulia unique with foster child; missing age/kin remain.

#### 76. PHI 348819
[Edition](https://inscriptions.packhum.org/text/348819);  Rom. Imp. period .

**Damaged edition (normalized corpus):** `[---------] ερμωνια[-- οι θρεψαν]τες ηρακλειδης ακυλεινα οι κυριοι ιουλιανος την συντροφον φρουκτος αμμιας την θυγατερα νεικηφορος τελεσφορος τελεσφορια φροντις φρουκτος την αδελφην οι συνγενεις χαιρε.`

- `ηρακλειδης ακυλεινα`: 1 records, 1 same-region; other displayed IDs: none.
- `φρουκτος αμμιας`: 1 records, 1 same-region; other displayed IDs: none.

Herakleides/Aquileina and Fructus/Ammias exact group unique; broken first subject not safely inferred.

#### 77. PHI 349053
[Edition](https://inscriptions.packhum.org/text/349053);  2nd c. AD .

**Damaged edition (normalized corpus):** `[-----] [β]ουλη [τιτον] φλαουιον αρχελαον κλαυδιανον υπατικον επιμεληθεντος της αναστασεως γλυκωνος παπιου αυτου βουλαρχου.`

- `φλαουιον αρχελαον κλαυδιανον`: 1 records, 1 same-region; other displayed IDs: none.
- `γλυκωνος παπιου`: 2 records, 2 same-region; other displayed IDs: 349054.

Glykon Papias also named with son in separate honor, both civic office roles. Does not determine missing dedicator.

#### 78. PHI 277542
[Edition](https://inscriptions.packhum.org/text/277542);  129-27 BC .

**Damaged edition (normalized corpus):** `[επι ιερεως ---]ρου----ο---χε[---] κ[------]σ το μ[η]νος ολωου μοσχιον πανταινετου γυνη δε μηνοφαντου ετων.`

- `μοσχιον πανταινετου`: 1 records, 1 same-region; other displayed IDs: none.
- `πανταινετου.*μηνοφαντου`: 1 records, 1 same-region; other displayed IDs: none.

Moschion daughter Pantainetos paired Menophantos; no second match, missing priest/year unresolved.

#### 79. PHI 263905
[Edition](https://inscriptions.packhum.org/text/263905); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[---] ετειμη[σαν ---] [---ο]υ τον ιερη δια βιου και αμ[μιον την] συνβιον [α]υτου την ιερε[ιαν δια τε] την ις το[υ]ς θεους υπε[ρ] [των σεβ]αστων ευ[σεβ]ειαν και τη[ν] [---]ια εκαστο[-] αυτων καλο[συνην].`

- `αμμιον.*συνβιον.*ιερειαν`: 1 records, 1 same-region; other displayed IDs: none.
- `ιερη δια βιου και αμμιον`: 1 records, 1 same-region; other displayed IDs: none.

Ammion lifelong-priest couple exact no comparator; husband's patronymic remains damaged.

#### 80. PHI 348377
[Edition](https://inscriptions.packhum.org/text/348377);  late Hellentistic-early Rom. Imp. period? .

**Damaged edition (normalized corpus):** `αρτεμιδωρος διονυσιου ο δ[ι]α γενο[υς] ιερευς ι[ι] σαβαζιωι με[τ]α [----- των κ]ατοικουντων εν κιδουκ[ωμη σ]ωτηρι[ας ενεκεν].`

- `αρτεμιδωρος διονυσιου`: 13 records, 2 same-region; other displayed IDs: 264679, 167918, 167919, 173032, 173642, 183873, 254928, 257028.
- `σαβαζιωι.*κιδουκωμη`: 1 records, 1 same-region; other displayed IDs: none.

Artemidoros Dionysiou numerous homonyms; unique Sabazios/Kidoukome link precludes importing name detail.

### Phrygia (20 targets)

#### 81. PHI 272654
[Edition](https://inscriptions.packhum.org/text/272654); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `η βουλη [και] ο [δημος ετειμησεν δη]μητριον [--- φι]λοτειμως [---] και αγνως και [δικαιως και] εν ταις λοιπαις λειτουργιαις ευχρηστον περι την πατριδα αναστησαντων τον ανδριαντα των νεων.`

- `δημητριον.*εν ταις λοιπαις λειτουργιαις`: 1 records, 1 same-region; other displayed IDs: none.
- `αναστησαντων τον ανδριαντα των νεων`: 1 records, 1 same-region; other displayed IDs: none.

Demetrios and statue set up by young men unique; loss concerns office performed, not name. No contextual restoration.

#### 82. PHI 271404
[Edition](https://inscriptions.packhum.org/text/271404); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[---]---[---] φυλης αργιαδος της αυτης και τα τεκνα αυτω εαυτω και τοις προκεκηδευμενοις υιοις τατιανω και χρυσερωτι και δημητριω και τω ζωντι αλεξανδρω [π] αφιω και τη νυνφη ει δε τις ετερος επιχειρησι θησι εις το ταμιον.`

- `τατιανω και χρυσερωτι`: 1 records, 1 same-region; other displayed IDs: none.
- `δημητριω και τω ζωντι αλεξανδρω`: 1 records, 1 same-region; other displayed IDs: none.

Tatianos/Chryseros/Demetrios/Alexandros cluster unique; no additional family identity for tomb owner.

#### 83. PHI 272044
[Edition](https://inscriptions.packhum.org/text/272044);  end 2nd-3rd c. AD .

**Damaged edition (normalized corpus):** `[- ]. σεξ[τιον ---]λον παπε[---] και θειον κα[--- συν]κλητικου και [αρχιερεα] και αγωνοθετην [της --] πεντετηριδος τ[ων μεγαλ]ων αγωνων διων κ[ομμοδει]ων ιερων εισελα[στικων] [εις π]ασαν την οικο[υμενην] [---]ρος[-]ατον[---] [---]ρεμματικ[---] [---] τικι[---] 0 αυρ[---] ---.`

- `αγωνων διων κομμοδειων`: 1 records, 1 same-region; other displayed IDs: none.
- `κομμοδειων ιερων εισελαστικων`: 1 records, 1 same-region; other displayed IDs: none.

Zeus Kommodeia contest exact phrase unique; cannot recover Sextius cognomen or festival iteration.

#### 84. PHI 270914
[Edition](https://inscriptions.packhum.org/text/270914); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[--- τ]α τεκνα αυτων. αγαθων κε τροφημος ετειμησαν τους [εαυτω]ν γονεις μνημης χαριν.`

- `αγαθων κε τροφημος`: 1 records, 1 same-region; other displayed IDs: none.
- `αγαθων.*τροφημος.*γονεις`: 1 records, 1 same-region; other displayed IDs: none.

Agathon/Trophimos parents honor unique; no evidence to identify the parents or lost children clause.

#### 85. PHI 272492
[Edition](https://inscriptions.packhum.org/text/272492); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[γαιον αντιστιον γα]ιου υιον ουετερα [---] τον πατρωνα [μηνοφιλος αττ]αλου και φιλισκος και [διοκλης διοκλ]εους μητροπολιτα[ι].`

- `αντιστιον γαιου υιον ουετερα`: 1 records, 1 same-region; other displayed IDs: none.
- `φιλισκος.*διοκλης διοκλεους`: 2 records, 1 same-region; other displayed IDs: 241976.

Antistius Vetera honor and Philiskos/Diokles companions; another pairing outside region no proof identity. No extra office recovered.

#### 86. PHI 269113
[Edition](https://inscriptions.packhum.org/text/269113);  220-230 AD.

**Damaged edition (normalized corpus):** `αππα δημητρ[ιω ανδρι κε εαυτη] ζωσα κε τα τεκνα αυτω[ν ---] κε αρισταγορας ετιμησα[ν τους εαυτων γονεις] μνημης χαριν.`

- `αππα δημητριω`: 1 records, 1 same-region; other displayed IDs: none.
- `αππα.*αρισταγορας`: 1 records, 1 same-region; other displayed IDs: none.

Appa/Demetrios and Aristagoras family cluster unique; missing child cannot be supplied.

#### 87. PHI 272297
[Edition](https://inscriptions.packhum.org/text/272297); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `ηβουληκαιοδη[---] πραγματευομε[---] ετειμησανκδαυδ[---] θεστουθυγατερα[---] ραναρχιερειαντης[---] καγαιουιουλιουα[---] τορνεινουαρχιερε[---] σιασαρετησενε[---] ειστονδημον[----] επιμεληθεντο[---] θεσεωστικλαυ[---] κορνηλιο[---].`

- `τορνεινουαρχιερε`: 2 records, 2 same-region; other displayed IDs: 272298.
- `καγαιουιουλιουα`: 2 records, 2 same-region; other displayed IDs: 272298.

272298 presents same wording in fuller edition including Claudia, Hermotheistos and Saturninus; duplicate likely, not independent. Original residual name remains.

#### 88. PHI 270537
[Edition](https://inscriptions.packhum.org/text/270537);  ca. 140-150? AD.

**Damaged edition (normalized corpus):** `[---] σωτηριχω ανδρι μνη[μης] χαριν και απολλωνιδης αδελφος.`

- `σωτηριχω ανδρι`: 1 records, 1 same-region; other displayed IDs: none.
- `σωτηριχω.*απολλωνιδης`: 1 records, 1 same-region; other displayed IDs: none.

Soterichos and Apollonides his brother uniquely paired; no wife name.

#### 89. PHI 272795
[Edition](https://inscriptions.packhum.org/text/272795); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `κασυιοσυγθι[---]νω υιω ζωντ[ι ---] ζωντι [---]γυδησηρωυω μνημης χαριν.`

- `κασυιοσυγθι`: 1 records, 1 same-region; other displayed IDs: none.
- `γυδησηρωυω`: 1 records, 1 same-region; other displayed IDs: none.

Neither rare unspaced string occurs elsewhere. Segmentation itself uncertain; do not invent a father or second son.

#### 90. PHI 269558
[Edition](https://inscriptions.packhum.org/text/269558);  2nd-3rd c. AD.

**Damaged edition (normalized corpus):** `[κα]ι ο αυτο[ς] σωσθεν[ης --- και τους ανδριαν[τας --- κατεσκευασε[ν -----.`

- `σωσθενης.*ανδριαντας`: 1 records, 1 same-region; other displayed IDs: none.
- `αυτος σωσθενης`: 1 records, 1 same-region; other displayed IDs: none.

Sosthenes and statues exact unique; broken verb object and statue recipients unavailable.

#### 91. PHI 269836
[Edition](https://inscriptions.packhum.org/text/269836); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `ερως συν γυναικι τρυφερα μενανδρω [---] [---] [--- μνη]μης χαριν.`

- `ερως συν γυναικι τρυφερα`: 1 records, 1 same-region; other displayed IDs: none.
- `τρυφερα μενανδρω`: 1 records, 1 same-region; other displayed IDs: none.

Eros with wife Tryphera and Menandros unique; latter relationship not established.

#### 92. PHI 272180
[Edition](https://inscriptions.packhum.org/text/272180); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `ετειμησεν 0[ι]τος φλαουιος αιθων φλαουιαν ελικην γυναικα δια ν--- φλαουι[ου ---].`

- `φλαουιος αιθων`: 1 records, 1 same-region; other displayed IDs: none.
- `φλαουιαν ελικην`: 1 records, 1 same-region; other displayed IDs: none.

Flavius Aithon wife Flavia Helike exact single record; missing Flavius additional name.

#### 93. PHI 270378
[Edition](https://inscriptions.packhum.org/text/270378);  aft. 161 AD.

**Damaged edition (normalized corpus):** `[---] αυρηλιον [---] ριον ευτυχους νεωκορον του διος και ιερεα διονυσου δια βιου.`

- `ευτυχους νεωκορον`: 1 records, 1 same-region; other displayed IDs: none.
- `νεωκορον του διος και ιερεα διονυσου`: 1 records, 1 same-region; other displayed IDs: none.

Lifetime priest of Dionysos and Zeus neokoros exact unique; unknown Aurelius name.

#### 94. PHI 272585
[Edition](https://inscriptions.packhum.org/text/272585);  114 AD .

**Damaged edition (normalized corpus):** `λουκιος γυν[αι]κι ιδια σεμνοτατη γεννηθειση ετους. ζησασα γνησιως υους υπερ γης απολιπουσ[α] τεσσαρας και θυγατερα ετελευτησεν ετους. τατια θυγ[ατηρ και --- και αδει]μαντος.`

- `σεμνοτατη γεννηθειση`: 1 records, 1 same-region; other displayed IDs: none.
- `τατια θυγατηρ.*αδειμαντος`: 1 records, 1 same-region; other displayed IDs: none.

Loukios wife's childbirth and four sons/daughter context unique; missing dates, daughter's other sibling not established.

#### 95. PHI 271298
[Edition](https://inscriptions.packhum.org/text/271298); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `[η βουλη και ο δημος ετειμησαν ---] αρρουντιον πριμι[γενην] δια τε την ευνοιαν ην δια παντος παρεσχηται τη πολει και δια τας φιλοδοσιας αυτου εργεπιστατησαντος βουβαλου μνασεου του μνασεου.`

- `αρρουντιον πριμιγενην`: 1 records, 1 same-region; other displayed IDs: none.
- `βουβαλου μνασεου`: 1 records, 1 same-region; other displayed IDs: none.

Arruntius Primigenes and Boubalos Mnaseos unique; monument type/honor details unknown.

#### 96. PHI 269801
[Edition](https://inscriptions.packhum.org/text/269801);  3rd c. AD.

**Damaged edition (normalized corpus):** `αυρηλια τατιον [-------] ευμενειτις κατεσκευασεν το ηρωον εαυτη και τω ανδρι αυτης ευτυχη και ει τινι αν ζωσα συνχωρησει ει δε μετα την τελευτην μου εαν τις επιχιρησει τινα επισενενκειν εσται αυτω προς τον θεον.`

- `τατιον.*ευμενειτις`: 1 records, 1 same-region; other displayed IDs: none.
- `ευμενειτις.*ανδρι αυτης ευτυχη`: 1 records, 1 same-region; other displayed IDs: none.

Aurelia Tation Eumeneitis with Eutyches husband unique; no missing patronymic.

#### 97. PHI 269209
[Edition](https://inscriptions.packhum.org/text/269209);  ca. 205-215 AD.

**Damaged edition (normalized corpus):** `ερμης απολλα τατια συνβιω και εαυτω ετι ζων επο[ιησεν και] τεκνοις αωροις διονυσιω και αττικω [και ----] και αλε[ξανδ]ρος τ[ο]υς εαυτου γονεις ο υιο[ς] και τους αδελφους ετειμησεν μνημης χαριν.`

- `ερμης απολλα`: 1 records, 1 same-region; other displayed IDs: none.
- `διονυσιω και αττικω`: 1 records, 1 same-region; other displayed IDs: none.

Hermes Apollas and deceased Dionysios/Attikos unique; Alexander's brother names not inferable beyond those stated.

#### 98. PHI 269142
[Edition](https://inscriptions.packhum.org/text/269142);  250-300 AD?.

**Damaged edition (normalized corpus):** `[σ]αλλιος και ζωσιμος κε κυριλλα α[δ]ελ[φ]ω [----------] κε τοις γονευσι [----] τα τεκνα αυτου [κε -----] συνβιος [μνη]μ[ης χαριν].`

- `σαλλιος και ζωσιμος`: 1 records, 1 same-region; other displayed IDs: none.
- `ζωσιμος κε κυριλλα`: 1 records, 1 same-region; other displayed IDs: none.

Sallios, Zosimos, Kyrilla exact group unique; unnamed brother/parent remain.

#### 99. PHI 273278
[Edition](https://inscriptions.packhum.org/text/273278);  Rom. Imp. period.

**Damaged edition (normalized corpus):** `[---]ς αντωνιος χειλων τη εαυτου [συνβιω ---] [--- μνημ]ης χαριν και εαυτω ζων και [φρονων ---].`

- `αντωνιος χειλων`: 1 records, 1 same-region; other displayed IDs: none.
- `χειλων τη εαυτου συνβιω`: 1 records, 1 same-region; other displayed IDs: none.

Antonius Chilon epitaph and wife unique; her name not recovered.

#### 100. PHI 271251
[Edition](https://inscriptions.packhum.org/text/271251); date not supplied in local corpus.

**Damaged edition (normalized corpus):** `αυξανουσα τροφιμω ανδρι κε μυρισμω κε τροφιμιανη τεκνοις κε εαυτη ετι ζωσα εποιησεν κε τα τεκνα [αυτ]ων τροφιμος ανουα[ρα ---] ανουαρα ζωτικος [--]ανε[---] πατρωνι ζωτικω μν[ημης χαριν. κε] ζω[τι]κος κε αυξανουσ[α --]μιοι[--] τρ[ο]φιμω πατ[ρι] [---] δαφνη μητ[ρι].`

- `αυξανουσα τροφιμω`: 1 records, 1 same-region; other displayed IDs: none.
- `μυρισμω κε τροφιμιανη`: 1 records, 1 same-region; other displayed IDs: none.

Auxanousa Trophimos and Myrismos Trophimiane group unique; incomplete Anouara household terms not safe to fill.

## Result
100 damaged target records investigated with two context-specific tests apiece; no verified novel decipherment. Especially useful negative controls included rare linked offices and genealogy, and separation of existing supplements from actual letter evidence. This round is a triage record, not publication-ready new epigraphy; originals, full apparatus, exact spacing, wear and independent specialists remain needed.
