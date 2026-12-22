# Lycia and Pamphylia: 20 additional restoration / identification attempts

2026-12-22. No secure new reading; two strong-looking matches turn out to be previously published solutions. A third is a previously published prosopographical proposal with particularly clear independent comparison. Twenty distinct PHI targets, none of their IDs occurs in the earlier case files as checked before writing. Related editions and comparanda below are not counted as targets.

Method: use the region-specific 2,687 Lycian and 1,797 Pamphylian records from the local PHI/I.PHI corpus, retain editorial supplements as search hypotheses, strip only square brackets and parentheses. See `python3 scripts/batch_lycia_pamphylia.py --context` (40 actual queries). Counts are record counts, not independent stones. Local corpus flattening omits punctuation, some numerals/letters and line breaks; return to PHI edition for layout, uncertain letters, and exact lacunae. A null result reflects the selected corpus/orthography, not universal absence. The closest candidates were checked against original edition/commentary where accessible; not physical autopsy.

## 1. Arneai, kinship monument — [PHI 284667](https://epigraphy.packhum.org/text/284667)

Locus: `[---- οι σ]ωσιπολιος και μιδ[ας] [------]ιου ηρακλειδην σο[φιλ]ου [και ----]νιν αγαθοκλεους`. Test whether Sosipolis/Midas and Herakleides Sophilos establish the missing kin or patronymics. Both regional cross-name searches give the target alone (1 each, 0 external). The several kin named are contextually valuable but not enough to infer the six missing patronymic letters or the additional relative. No restoration.

## 2. Karain Cave, cult association — [PHI 276803](https://epigraphy.packhum.org/text/276803), ASAA 6/7 (1923/4) 551 no.7

Locus: `μαρκος κοκκηος τροιλλος θεω[---] [--- κατε]σκευασαν`. Test patronymic Θεω[---] rather than importing a common Θεόδωρος automatically. Regional exact Troillos + Theo complete search has no match; broader Θεώδωρου/Θεώφιλου/Θεώδοτου/Θέων forms yields 76 records, none establishing this father. Θεωνος fits 3 following letters, whereas Θεωδωρου has 5; the length must be verified on the edition/stone, and the known names only indicate alternatives. No selection.

## 3. Arykanda, honorific limestone fragment — [PHI 342387](https://epigraphy.packhum.org/text/342387), IK Arykanda 58

Line 4: `πολι̣τ̣ευόμενον [δὲ ἐν ταῖς κατὰ Λυκίαν πόλεσι πάσαις(?)]`; test adding καὶ. General pattern 7 records (6 other), exact δὲ καὶ ἐν form 26 records including local Arykanda 50/51 (same composite as 342379), and exact δὲ ἐν form 2 records (target and 284557). The latter honorific wording supplies direct evidence for the editor's shorter restoration; both are genuine regional formulas. Counting records cannot choose between them; the printed entire clause is lost and the physical capacity is unknown. No new reading.

## 4. Arykanda, anonymous woman — [PHI 342378](https://epigraphy.packhum.org/text/342378), IK Arykanda 51

Locus: `Ι̣Ε̣․․․․․․Ν̣[— — — — — —]ΑΣ̣Η̣Ρ̣ΑΣ̣` and lost woman's identity. The paired annual and fifth honors query gives 2 records, one other; Merimaossa daughter of Hermaios likewise 2, one other. The matching [IK Arykanda 51/50](https://epigraphy.packhum.org/text/342379) explicitly combines the blocks and identifies Apollodote, wife of Sarpedon, with the preceding phrase `ιε[ρασαμε]ν[ην δε δια βιου θε]ας ηρας`. This is an edition-level already published solution, not an independent second stone or discovery. The verb of dedication also supplied in the composite. No new claim.

## 5. Tlos, family heroon — [PHI 284505](https://epigraphy.packhum.org/text/284505)

Locus: `αυρηλιοι απελλας γ ο και [-----]ορος και απολλωνιος ο και ευτυχιανος`. Test if alias with preserved -ορος has a local comparable five-letter missing prefix or a second reference to Apellas alias. Both exact name/alias and length-constrained alias queries yield zero other records. In particular names ending -δωρος need not match the preserved -ορος; do not normalize away that distinction. No candidate survives physical confirmation.

## 6. Kibyra, epitaph — [PHI 341467](https://epigraphy.packhum.org/text/341467), IK Kibyra 388, BCH 2 (1878) 601 no.9

Locus from Collignon's copy line 5: `ΤΩΥΙΩ․ΙΚΟΣΤΟ`; editor `τῷ υἱῷ(?) [․]ΙΚΟΣΤΟ[— — — — —]`. Candidate Niko- or Eiko- family. Regional son+name search zero; NIKOST/EIKOST word search 6, including Nikostratos (283451, 283194, 283778), Eikostonos (283826), and ordinal words (283173, 276951). The exact letters ΙΚΟΣΤΟ diverge from ΝΙΚΟΣΤΡΑ-, so Nikostratos cannot be supplied without emendation. Eikostonos could match letters, but a different grammatical case or ordinal is also possible and no same-family link found. No secure name.

## 7. Telmessos, victorious logographer — [PHI 283914](https://epigraphy.packhum.org/text/283914)

Locus: `[--------]ν ου[----] [τελ]μησσεα νεικ[ησαντα] [τον] των λογογραφων αγ[ωνα]`. Try identifying an athlete/rhetor through local contest and presiding Asklepiades son of Tlepolemos. Both paired searches give only target (1 each); no external local name association. No identity or expansion.

## 8. Arykanda, tomb of Marcus Aurelius Makedon — [PHI 342423](https://epigraphy.packhum.org/text/342423)

Locus: `προμαμμ[ην ------------ ενταφ]ηναι και την γυναικα μου αυρηλιαν ο[-----]ολι`. Test uncommon kinship term and family name. Regional προμαμμ- = 3 records, 2 parallels (284806, 283843), both other kinship contexts, no detail of admission. Aurelius Makedon query 1 other (284910, Olympos) names an employer of a slave rather than a wife; unrelated person possible, different city, no cognomen evidence. No identifying restoration.

## 9. Arykanda, sarcophagus of Nanne — [PHI 342437](https://epigraphy.packhum.org/text/342437), IK Arykanda 124

Lines 5–6 `[𐆖 — — — — — — τῆς πρ]άξεως οὔσης παντὶ τῷ βου- / [λομένῳ — — — — — ἐ]πὶ τῷ ἡμίσει`. The collection/right-to-half formula occurs in four other local records (283452, 283413, 283774, 283474); they place ἐπὶ immediately after βουλομένῳ. Tested extra verbs πράττειν/ἐλέγχειν/ἐνδείκνυσθαι/μηνύειν/εἰσπράττειν; zero examples in that exact position. The published target's extra lacuna may leave room for one, but the external formula argues against assuming one. The amount and goddess details also unresolved: exact formula `οφειλησ- ... ιερας θεου` gives target alone. Need left-wall dimensions/letter spacing to see whether shorter clause is physically possible. No novel restoration claimed.

## 10. Arykanda, imperial baths — [PHI 342351](https://epigraphy.packhum.org/text/342351)

Locus: `[-----] ιουλιου [---] [-------]ιου σ[---]`. Editor already restores Lucius Julius Marinus Caecilius Simplex. Tested full name; 3 records including external 283257 and 283179, both preserve the accusative full name of the officeholder. Confirms onomastic match. This was already a published supplement; no new information asserted about the dedication, missing numerals or bath rebuilding.

## 11. Sura, cult of Apollo — [PHI 283451](https://epigraphy.packhum.org/text/283451), Reisen II 46.84

Line 10 `Νείκανδρος [Θ]ρα[— —]`. Test paired patronymic and four/five-letter Θρα- candidate. No complete regional paired match and no local four/five-character Thra word in searched shape. Common longer names beginning Θρα- may fit if lacuna extent differs, but the initial theta itself is restored. Do not infer identity or add a common Θρασ- name without stone evidence.

## 12. Perge, silversmith list — [PHI 276631](https://epigraphy.packhum.org/text/276631), IvPerge 11:133.58

Locus `[---] του χρυσου[---] ζωτικου`. Test gold-worker compound after recurrent silversmith titles. Local phrase search yields 2 records, target and [IK Perge 476](https://epigraphy.packhum.org/text/314201), which already has `του χρυσου[ργου] ζωτικου`. Same Lanckoronski-Petersen no.43, not an independent witness. Recovering χρυσοῦργος is a published edit; no novelty.

## 13. Lagbe, family monument — [PHI 283653](https://epigraphy.packhum.org/text/283653), BCH 24 (1900) 330(1)

Locus `[— — —]ΙΙΝΑΚΙ καὶ Γηδι Αρτειμου τῆι νύμφηι`. Try to identify missing dative personal name through Maneous/Manoudis son of Thoas and Gedis. Both regional searches (1 each, target only) do not connect those unusual names to another family monument. In fact the stone itself may repeat the father's name with indigenous inflection; no basis to assign a wife or son to the gap. No reading.

## 14. Xanthos, Pixodaros's grant — [PHI 283874](https://epigraphy.packhum.org/text/283874), TAM I 45

Locus `δεκάτην τ̣ῆς̣ ἐμ̣ πο̣[— — — —]`. Test ἐμπορίας, a commercial tithe, matching 4 letters after πο; raw exact regex no matches because flattened split εμ πο, broader split-aware pattern retrieves target only. The Oxford [CHANGE monetary-inscription record](https://change.csad.ox.ac.uk/inscriptions/item/item-11.249) describes a grant of a tithe; published discussion [Religion and cultural conservatism in Lycia](https://www.academia.edu/92314703/Religion_and_cultural_conservatism_in_Lycia_Xanthos_and_the_Letoon) already treats it as a commercial tax. No new proposal; an image of the Lycian side is not a view of the Greek break, so no physical check claimed.

## 15. Balboura, fragmentary benefactor — [PHI 283684](https://epigraphy.packhum.org/text/283684), CIG 4380i[2], SEG 28.1217

Locus at damaged head `--- και λσ[---] λκλ[---]` and spouse `Ἀμμίας τῆς κ̣α̣[ὶ] / [Τερ]τίας Ἑρμαίου`; use her name and its rare dual form to test identity. Distribution query only target; spouse query gives 3 including 283683 (earlier edition of same text) and **independent** [Reisen II 185.240](https://epigraphy.packhum.org/text/283539), where Stephanos twice/son of Stephanos dedicates to his own wife Ammia daughter of Hermaios Antonios alias Tertia, mentioning joint imperial priesthood. Strong support for naming the anonymous benefactor Stephanos, but this other stone is the scholarly edition adjacent to CIG 4380i and the older record already restores Antonios: no novelty established. Verify Anc.Soc. 8 (1978) original discussion before presenting as new; actual head remains unread. 

## 16. Kibyra, Flavia Hygeia burial — [PHI 341276](https://epigraphy.packhum.org/text/341276)

Locus `[------- δ]ε ετερον θειναι εν [-------]τον του κυριου [---- χειλ]ια πεντακοσια`. Test same woman or similar sovereign treasury fine. Both searches (Flavia Hygeia, lord + 1500) yield target only. A reference to imperial fisc is plausible but recipient and number not determined by exact same-phrase parallel. No restoration.

## 17. Boubon, market officers' dedication — [PHI 283137](https://epigraphy.packhum.org/text/283137)

Locus `[---------] και ερμ[----------] [ε]παφρα βουβωνει[ς αγορα]νομησαντες`. Test Epaphras plus another Herm- name for a known pair. Both Epaphra+agoranom- and Herm-+Epaphra regional queries give target only. This is a religious civic gift, but no epigraphic basis to select among Hermaios/Hermogenes etc. The lacuna may include patronymics or additional offices. No new identification.

## 18. Perge area (attributed Lyrboton Kome), Apollo Elaibarios altar — [PHI 313915](https://epigraphy.packhum.org/text/313915), IK Perge 178

Line 5 explicitly `[․․]όδωρος Εὐμήλου`. Regional query -odoros Eumelou gives target and exactly one other [IK Perge 177](https://epigraphy.packhum.org/text/313914), a mid-2nd-century AD Apollo dedication by councilor Διόδωρος Εὐμήλου. The two missing letters ΔΙ, identical father, chronological match, regional match, and shared cult make this a particularly convincing candidate. **But it is not new:** Sencer Şahin, *Studien zu den Inschriften von Perge II*, EA 25 (1995), p. 3, document 2, [actual commentary](https://www.academia.edu/1076844/Studien_zu_den_Inschriften_von_Perge_II_Der_Gesandte_Apollonios_und_seine_Familie), draws this very connection and proposes Δι- and possible identification. He could not relocate the small altar in Antalya Museum and notes the uncertain original provenance (reported Isinda, argued nearer Perge/Varsak). No image confirmation, no novelty; independent computational reproduction of a published hypothesis.

## 19. Lissa decree — [PHI 284051](https://epigraphy.packhum.org/text/284051)

Locus `[ε]πειδη καλ[----] στολε[μ]αιο[υ σ]ω[τηρ]ος επ[----]`. Test whether Ptolemy Soter-era context supplies honorand or function. Query using expected πτολεμαι gives zero; allowing literal normalized σ gives only target. Search has no power to refine the missing clause, and the royal title itself does not identify the honorand. No reading.

## 20. Perge, wrestler Caius Firmius Prosdektos — [PHI 314052](https://epigraphy.packhum.org/text/314052), IK Perge 317

Lines 4–6 `Τ̣ρ̣[․․․․]Τ̣Α̣[— — —] / νει̣[κήσαντα — — πα]- / λ[αί]σαν[τα — — τὴν πά]-`. Test τρι- victory wording with wrestling; both broad variants give zero records. Bare τρίς does not fill the shape ending ΤΑ without other material. For three wreath labels, the third reads λέκτιν with editorial λέξιν?; first two are tentative στάσιν? κρίσιν?. Local exact label alternatives yield target only, no parallel; not enough to emend. No secure event name or label.

## Result and next practical step

20 attempts, 40 reproducible queries. Three prior readings/proposals recovered or corroborated (Arykanda 51/50 joint text; Perge 476 correction; Şahin 1995's Diodoros identification), with independent confirmation of an already printed name in Arykanda baths. The Balboura spouse linkage is strong, but the references make it likely already discussed. The shorter Arykanda Nanne fine formula is externally attested, not a new letter reading; original left-wall dimensions are decisive. No new accepted or claimed-novel decipherment. Priority if obtaining primary materials: photograph/measure Arykanda 124 and inspect revised CIG 4380i discussion (Anc.Soc. 8 (1978), 170 no.2), rather than assigning high confidence from the normalized corpus.
