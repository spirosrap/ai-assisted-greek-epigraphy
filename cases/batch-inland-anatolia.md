# Inland southern Anatolia: 20 restoration and identification attempts

2026-12-22. Twenty target inscriptions from the regional PHI buckets Pisidia (3,110 records), Lycaonia (1,693), and Cilicia (2,423). Isaurian texts can occur in the latter two buckets. None of the 20 IDs was present in the prior case-file text before this batch. Neither parallels nor duplicate editions count as separate attempts.

Reproduce with `python3 scripts/batch_inland_anatolia.py --context`: 40 regional regex tests and one global length-constrained name inventory. Parentheses/an editorial supplement in the normalized corpus may contain inferred text; actual PHI lineation and brackets are distinguished below. Record counts are not stone counts. No physical autopsy is claimed.

## 1. Kağilcik epitaph — [PHI 281086](https://epigraphy.packhum.org/text/281086), BCH 2 (1878) 264 no.19

Locus `-- συμμαχος και --αλιασ τατα δι[--]ιου ανδρι --λα[-]μευτω`. Try Symmachos + Tata as linked family and Tata's patronymic with 2 missing letters after δι-. Query pair 1 record (target alone); exact patronymic shape 0. Common guesses such as Διονυσίου have too many letters for that reported lacuna; local evidence cannot identify the honorand. No proposed solution.

## 2. Seleukeia, archers — [PHI 285800](https://epigraphy.packhum.org/text/285800), CIG 9216

Locus `παραστατηκον -νιδιανης και αβαντ[---] και δρακοντιου στρατιωτου σαγιτ[τ]αριων`. Exact soldier/archer link gives target only. Abant- name query finds six others, among them [285799](https://epigraphy.packhum.org/text/285799), same CIG/LBW numbers, with `μιδιανης και αβαντ[ος] και 0[ρα]κοντιου` and editorial restoration of the archers. This recovers an already published alternate edition, not an independent link. No novelty.

## 3. Ariassos, imperial dedication — [PHI 345417](https://epigraphy.packhum.org/text/345417)

Locus `[--]θεον οι. [----] μεγαν η βουλη και ο δημος εκ χρηματων διοτιμου σαμου`. Diotimos patronymic = 4 records (281124, 345420, 345418 besides target), but 281124 and 345420 are alternate editions of his own honorific base. 345418 explicitly names Severus Alexander as a funded honorand, with same date 231–233. [Oxford thesis on Ariassos](https://ora.ox.ac.uk/objects/uuid%3A533c8eb5-99a1-4444-9e32-1354d7700566/files/m747b5aa59d5bd7371cb8bf16caa6ce1f#page=122) already connects the dedications and Diotimos's later career. Exact great-god phrase only target; same donor does not prove missing deity/emperor in this stone. No new identification.

## 4. Trebenna, freedman family tomb — [PHI 281865](https://epigraphy.packhum.org/text/281865)

Locus `[---]νιος λυ[----]υνος τροκονδου κλλευθετομενος`; wife Arteme. Pair Trokondas + Arteme yields 18 records including 17 others, multiple distinct family configurations (280599, 282601, 280649). Narrow freedman+genealogy query zero. The common local names are not enough to infer one man's name or legal status beyond the published transcription. No restoration.

## 5. Termessos, Mollianos and Hermaios — [PHI 345947](https://epigraphy.packhum.org/text/345947), Epigr. Forsch. III (1994) 22.17

Locus `μαρκω αυρηλιω ερμαιω σωα[----]`. Mollianos Demetrios Mousion family query only target; Hermaios patronymic beginning Σωα- zero. Do not silently substitute Σωά[νθου] or alter published letters to Σωσ-. No secure name.

## 6. Ariassos, testamentary donation — [PHI 281126](https://epigraphy.packhum.org/text/281126), BCH 16 (1892) 430.61bis

Locus `μετα και αρτεμει[-------] της αδελφης αυτου`, sister of the anonymous husband. Arteme and sister query 9 records, 8 unrelated contexts. Exact financial loan phrase retrieves target plus [IK Central Pisidia 119](https://epigraphy.packhum.org/text/345423), which reads Artemeis daughter of Toliamoas, 150 denarii toward libation bowl, and has same overall wording. The latter is a newer edition of this same record, not an independent witness; strong already-published resolution of old lacuna. No novelty.

## 7. Ariassos, honorific decree for Hoplon — [PHI 281127](https://epigraphy.packhum.org/text/281127)

Locus `ευ[νουν τη] πατριδι παραφυλαξαντα τε και [---α]ντα επιφανως και πολλα δι[---] τη πολει`. Exact name and patronymic gives 4 records: 281129, 281130, and [345425](https://epigraphy.packhum.org/text/345425). The last is updated edition, same BCH no.62, reading `τῇ ἑαυτοῦ πατρίδι ... ἄ̣ρ̣ξ̣α̣ντα ... διὰ γένου̣ς̣`. The two other stones independently show Hoplon sponsored games, not the exact missing office formula. Published correction recovered, not new.

## 8. Termessos, freedman tomb — [PHI 280946](https://epigraphy.packhum.org/text/280946)

Locus `[---]ας μανεους τερβημιος γεγονως ιερεως διονυσου οπλητος οβρωλαμου απελευθερος`. Patron Opletes son of Obrolamos only target; Obrolamos independently also only target. No way to fix the deceased's first name or connect to the priest's family. Local indigenous names make generic Greek guesses unreliable.

## 9. Laodicea Combusta, horse physician — [PHI 274025](https://epigraphy.packhum.org/text/274025), MDAI(A) 13 (1888) 250.50

Lines 4–7 `ΠΑΤΟΙΚΙΟΥϹ ἱππ- / [ι]ατροῦ νου- / μέρου Οὐτ- / [— — —]`. Test specific military unit name with preserved Out-. Regional horse vet + numerus and unit Out- both only target. [Published study of Lycaonian Christianity](https://www.academia.edu/102993142/Early_Christianity_in_Lycaonia_and_Adjacent_Areas) identifies Bibianus Patricius as veterinarian serving in a numerus; no secure unit supplied in that discussion. Do not infer unit from mere similarity (e.g. Latin names beginning Ut-); lack of securely read ending means no solution.

## 10. Termessos, Aurelius Elpidephoros — [PHI 346327](https://epigraphy.packhum.org/text/346327), SEG 57.1524

Line 6 `[․․․]δ̣οτῃ καὶ τοῖς` in sarcophagus text; wife of Elpidephoros son of Kondion. Exact family name search only target. Dative containing exactly three initial missing letters and following -δοτη: Aurelia + pattern gives one regional 275184 (Θεοδότη, Tyriaion). Global exact word shape inventory: Θεοδότη 65 records, Θεϋδότη 6, Θεωδότη 3, Διοδότη 5, Ἰσιδότη 11, Ἡροδότη 3, Ηνωδότη 1, Ἡρωδότη 1 in normalized alphabet, including some non-names. Crucially, Θεοδότη is attested in **the same city** [280864](https://epigraphy.packhum.org/text/280864), where Aurelia Pythias alias Theodote is another man's wife. Not evidence that the two women are identical; rather, direct local onomastic support. Regional spelling Θεϋδότη appears in same poem's two editions at Hierapolis-Kastabala (285678/285679); competitors not excluded by length. The most plausible hypothesis is `[Θεο]δ̣οτῃ` (three letters and feminine dative). PHI still leaves three gaps; [2007 edition's contents](https://austriaca.at/3532-6toc) confirms page 143 but the relevant commentary/plate was not inspected. **Previously proposed candidate** (the 2007 printed apparatus and figure have since been inspected; see ninth-sweep follow-up). Not a new reading.

## 11. Termessos, priest Asklepiodotos and Sande — [PHI 282603](https://epigraphy.packhum.org/text/282603)

Locus `αυρηλια σανδη κενδηβιου μενι[---] προενειμενη αυτου γυναικι`. Sande Kendebios and Kendebios+Meni- both return target alone. No way to determine whether Meni- extends an additional ancestral patronymic; deceased spouse status is already clear. No reading.

## 12. Sagalassos, wrestler Attalos — [PHI 281900](https://epigraphy.packhum.org/text/281900), IGR 3.361

Locus `κλαρεια τιβεριου κλαυδιου κλαυδιου [δαρει]ου υιου κυρεινα πεσον[---]`. Name search and games+Claudius query both target plus [SEG 45.1760](https://epigraphy.packhum.org/text/345966), same stone. Newer edition reads the ancestor's name instead as Ἰ̣λ̣ά̣ρ̣χ̣ου and Πε̣ί̣σ̣ω̣ν̣ο̣ς̣ Κ̣υ̣ρ̣ε̣ί[να]. This is an already-published correction, with doubtful letters still, not a novel proposed reading.

## 13. Sagalassos, mausoleum of Severianus Neon — [PHI 346223](https://epigraphy.packhum.org/text/346223), SEG 57.1418

Line 2 `Αἰλία ΟΥ[— — — — — — —]`. Severianus Neon query = 4 records, including 345983 earlier same monument; this earlier edition supplied Οὐ[λπιανή]. Independent [345982](https://epigraphy.packhum.org/text/345982), same city/era, gives Publia Aelia Ulpiana Noe, while 282612 honors Neon. [Excavation report](https://interactive.archaeology.org/sagalassos/field07/macellum3.html) explicitly identifies her subsequent marriage to Neon, already known from dedications and mausoleum. Seven remaining letters fit λπιανη (6) with possible other text but not whole name; do not supply Noe in tested lacuna without spacing. No novelty.

## 14. Savatra, Germanichianos's wife — [PHI 275428](https://epigraphy.packhum.org/text/275428)

Locus `αυρ. νε[-----]νης ... γερμανειχιανω`. Rare Germanichianos name exact query only target. Wife Nε- + five letters + -νης under Aurelius nomen yields zero. Uncertain inflection may indicate another segmentation; do not substitute a popular name. No solution.

## 15. Kelbessos, dedication — [PHI 346169](https://epigraphy.packhum.org/text/346169), SEG 53.1613

Locus closing line `ἀρχοντε|ύοντος Τρ(οκονδου) βʹ Πιλλα(κοου) Ἁρμοτείμου`. Exact family sequence gives two others: [SEG 57.1451](https://epigraphy.packhum.org/text/346254), same site c.180 AD, honoring Trokondas **τρίς** son of Pillakoas Harmoteimos, husband of Amenna daughter of Moles Arteimos and father of Molaneisa; [SEG 57.1628](https://epigraphy.packhum.org/text/346431), Bayat, preserves Trokondas Pillakoas in architrave. The βʹ vs τρίς is important: likely same family, but cannot collapse generations. Amenna-of-Moles search yields 346254 alone; Moles in the dedication has another partly lost genealogy, so relation not proved. Current SEG already expands abbreviations for the magistrate, and original Çelgin 2003 commentary not inspected. Family link plausible, no new definitive identity.

## 16. Anazarbos region, boy Tarkondimotos — [PHI 286826](https://epigraphy.packhum.org/text/286826), AS 2 (1950) 142.24

Locus `[--]αμων και στρα[τ]ονικη ταρκονδιμοτον τον εαυτων υιον`. Exact pairing mother and son only target, partner with two missing letters before -amon zero. Possible names ending -άμων are not diagnostic; missing first letters and regional clan relation unproved. No reading.

## 17. Antioch Pisidia, empiric chief physician — [PHI 282262](https://epigraphy.packhum.org/text/282262), TAPA 57 (1926) 226.52

Locus `διο[γενια]νω εμπε[ιρικ]ω αρχια[τρω ---]`. Rare empiric physician title and name+physician each give target only. No external person or patronymic to test the damaged dedication. No new expansion.

## 18. Trebenna, Aur. Kopa- — [PHI 282128](https://epigraphy.packhum.org/text/282128), Mon.Ant. 23 (1914) 216.153

Locus `αυρηλιος κοπα[--]πω ... αυρηλια ερμαστα θεμισωνος`. Wife with identified father gives target only; complete Kopa- ending -po under same nomen no hits. Unreliable to restore without confirming the unusual local name's last letter. No reading.

## 19. Sagalassos, Gallienus and Saloninus — [PHI 281879](https://epigraphy.packhum.org/text/281879), IGR 3.355

Locus `[και ---] σαλωνει[ν---] [---]το λαμπροτατο [---] συναγωγεως`. Test competing title λαμπρότατος vs ἐπιφανέστατος in region: only target. The imperial family does not fix the damaged title or the exact dedicant. [Talloen's cult study](https://www.researchgate.net/profile/Peter-Talloen/publication/301820001_Talloen_P_2015_Cult_in_Pisidia_Religious_Practice_in_Southwestern_Asia_Minor_from_Alexander_the_Great_to_the_Rise_of_Christianity_Studies_in_Eastern_Mediterranean_Archaeology_10_Turnhout/links/5a8574180f7e9b2c3f50bc07/Talloen-P-2015-Cult-in-Pisidia-Religious-Practice-in-Southwestern-Asia-Minor-from-Alexander-the-Great-to-the-Rise-of-Christianity-Studies-in-Eastern-Mediterranean-Archaeology-10-Turnhout.pdf#page=196) confirms coinage of Saloninus at Sagalassos, no specific corroboration of this damaged line. No new reading.

## 20. Anazarbos, late-antique tomb of daughters — [PHI 312220](https://epigraphy.packhum.org/text/312220)

Locus `θυγατε[--] ρες φλαβιου νιγρινου δια αρχι[--] σχολης τριτης κολεοντι`. First test Flavius Nigrinus and third schola (1 hit, target); second tests compounds αρχι- followed by numbered schola (0). Might represent an official or military association but neither complete construction nor Nigrinus is identified in this sample; do not make up a rank. No restoration.

## Result

20 attempts, 40 targeted regional queries, one all-corpus lexical inventory. Five duplicate-edition or already-published readings/identity links recovered, including Hoplon's revised honorific text, Attalos's revised sponsor genealogy, and Neon wife's identification. Strongest **open** candidate is Θεοδότη at Termessos 346327, with a regional spelling inventory and same-city comparator 280864; still unverified against the 2007 edition and monument. Proposed identity links at Kelbessos distinguish the βʹ and τρίς generations, so neither can be equated by name alone. No secure novel decipherment.

### Ninth-sweep follow-up: Termessos proposal already published

The complete original Austrian Academy publication Iplikçioğlu–Çelgin–Çelgin, *Epigraphische Forschungen in Termessos und seinem Territorium IV* (2007), [pp. 143–144, no. 70](https://www.austriaca.at/0xc1aa5572%200x0016b04d.pdf#page=100), and its [figure 77](https://www.austriaca.at/0xc1aa5572%200x0016b052.pdf#page=41) have now been retrieved and visually inspected. **The line 6 apparatus explicitly offers [Διο]δότῃ and [Θεο(ω)]δότῃ as possibilities.** Our specific Θεοδότη candidate was therefore already considered in the first edition. The editors specify an approximate three-letter gap, note that Elpidephoros is apparently not otherwise known (footnote 273 compares a distinct, uncertain Elpidephoros sarcophagus), and record the find in 1995 in necropolis E10, squeeze inventory T229. Figure 77 is a close-up of the actual inscription (its scale label matches T229). The limestone tabula is heavily weathered; at available reproduction quality we cannot discriminate the initial strokes or justify rejecting the editorial alternative. The separately consulted printed Greek name index p. 302 does not list a Θεοδότη entry, illustrating why an index can omit tentative supplements. **Remove this from the potentially novel shortlist and retain it as an independent recovery of a published conjecture**, with separate local name attestation as supporting context only.
