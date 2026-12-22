# Chios contextual and prosopographic investigation — 20 distinct damaged texts

Baseline 1f1b9c0207cd36f1f41f9513075b03a963e714ff. Selection confined to PHI region Chios. All 20 target IDs absent from baseline cases/scripts; obvious alternate editions compared separately, not counted as new objects. This is a research screening, **not 20 decipherments**. No newly certain restored letters or verified novelty. No photograph of the target stones independently read in this pass. Current online editions consulted for strongest examples; other notes rely on corpus transcriptions and stated dates.

Corpus: 178,551 PHI records; flattened unaccented text. Queries remove brackets/parentheses and the undeciphered character marker 0 only for matching, preserve spacing unless explicit optional space; hence match counts include editorial supplements, duplicate editions, and sometimes textual variants. Query zero is not exhaustive negative on ancient spelling. Run `python3 scripts/batch_chios_contextual.py --context`. 40 exact regex tests across regional and whole corpus.

## 1. [PHI 246391](https://epigraphy.packhum.org/text/246391) — undated in corpus

> εδοξεν τοις εν ψυροις π[ρεσβυτε]ροις ο πολεμαρχος ενεκλ[ης] γοργιου φιλοκαισαρ ιπεν ο συνπας ο κοσμος ευρ[η]κεν την του κυριου θεου [νε]ρωνος δεσποτιαν ημε[-].

- `ενεκλης γοργιου local 1 246391 global 1`
- `ψυροις.{0,80}πολεμαρχ[α-ω]* local 2 246581,246391 global 2`

The damaged name Enekles son of Gorgios is the polemarch proposing a decree at Psyra. Name pair unique; independent 246581 honors another polemarch in same place (Dikion), not evidence for the exact missing letters or common officeholder.

## 2. [PHI 246422](https://epigraphy.packhum.org/text/246422) — undated in corpus

> [επ]εμεληθ[η] [τη]ς κατασκευ[ης] μηνοφιλο[ς] [ηρ]ακλειτου γεναρχης α γιι χωραι.

- `μηνοφιλος ηρακλειτου local 1 246422 global 1`
- `γεναρχης local 1 246422 global 1`

Menophilos Herakleitou, genarches, appears only here with this exact title and patronymic. Reconstructing the final alpha/land formula from this one witness is unjustified; exact title exceptional but not newly identified.

## 3. [PHI 246437](https://epigraphy.packhum.org/text/246437) — undated in corpus

> [γ]υμνασιαρχων [- εν τωι] [επι μενετου 0[-] σωκρατου ερι[-].

- `επι μενετου local 1 246437 global 1`
- `σωκρατου ερι local 1 246437 global 1`

A gymnasiarch text dated by Menetes; possible names after Sokrates are not recovered by exact parallel; both queries unique. The ambiguous marker 0 must remain unresolved.

## 4. [PHI 246448](https://epigraphy.packhum.org/text/246448) — undated in corpus

> μητικλος μειδω κλεισιππος αριστεος εοπαθιδης αντιοχου διονυσαγορας πασιου λυκουργος μητροβιου εοπολεμος διονυσιου ηρογενης παταικου ζωπυρ[ο]ς αθηναιου ηρακλεωτης απε[λλου].

- `αρ[ι]*στεος local 2 246814,246448 global 23`
- `ηρακλεωτης απελλου local 1 246448 global 1`

Roster has exact Herakleotes son of Apelles only here; the regional Aristeos comparison 246814 is different genealogy. No direct witness for alternative Apell- name or an ethnic identification.

## 5. [PHI 246451](https://epigraphy.packhum.org/text/246451) — undated in corpus

> -ν γε εστιν δε των χ[ορηγησαντων τα] ονοματα ταυ[τα] λιππος εικαρος [-] ιουλιος ορε[στης -] ευημερος [-] γραφικος [-] [φ]ιλογερω[ν -] [α]σκληπ[ιαδης -] ανδρικ[ος -] φιλλε[υς -] [-]λιτ[-] [--]ο[-] [-].

- `γρα[φ]ικος local 1 246451 global 21`
- `ιουλιος ορεστης local 1 246451 global 1`

The partly restored Julia/Julios Orestes and Graphikos donor name are individually rare, but exact pairing only here and global Graphikos uses need not be names. Missing donor patronymics remain open.

## 6. [PHI 246457](https://epigraphy.packhum.org/text/246457) — undated in corpus

> [χα]λαζων ισχυλιδαι κυλλιδαι οι πυθοδωρου οι μητροδωρου οι ματριος οι αρχελεω οι διοσκουριδου οι παρμενισκου.

- `χαλαζων ισχυλιδαι local 1 246457 global 1`
- `κυλλιδαι local 1 246457 global 1`

Damaged [Χα]λάζων, Ischylidai, and Kyllidai form a group list with names of adherents; normalized conjunction unique. No independent attestation of the first group's spelling, so the supplied two letters remain editorial.

## 7. [PHI 246458](https://epigraphy.packhum.org/text/246458) — undated in corpus

> τ[οττ]ε[ιδων] πρεσβωνοι οι αοτοκρατου οι βερτιος νεμωνιδαι θεοσκοπιδαι οι φιλισκου οι απολλοδωρου οι αγαθανορος οι εκατεος τοττειδ[ων] δευτερων.

- `τοττειδων local 2 246458,246459 global 2`
- `θεοσκοπιδαι local 1 246458 global 1`

Separate 246459 consists of the incomplete group name τοττει[δων], corroborates stem but also restored; no further context. Theoskopidai only target; a clan name plausible but no new restoration. Physical relation of short tag to target not established.

## 8. [PHI 246464](https://epigraphy.packhum.org/text/246464) — undated in corpus

> λυντηριω[ν] ος τριτη επι δεκαδος ζα[ν]ι ολυμπιωι και αγυαιαι κυανοψιωνος διχο[μη]νιη πα[νι ----] οσιον[-----] δεκα[τη ----] -ροκ[-------] υτ[-------].

- `λυ ντηριων|λυντηριων local 2 246464,246465 global 6`
- `ζανι ολυμπιωι και αγυαιαι local 1 246464 global 1`

Month Lunterion and cult Zeus Olympios/Agyaia; 246465 is independent Klytidai ritual decree containing month stem, not matching cult dedication. Calendar corroborates month not lost rituals; no restoration of Pan's sacrifice.

## 9. [PHI 246475](https://epigraphy.packhum.org/text/246475) — undated in corpus

> [-]αχου αφροδιτηι στ[ρατειαι] [-ω]ν [-]ου [-] [-ο]υ [-]ς [-] φωκιων σωτου ζηνοδοτος θεομνηστου αριστομαχος αναξευς φιλινος σιμωνος ηροφ[-] δημ[-] απολλω[-] ερμωνακτος [- ο δη]μος εστεφ[α]ν[ωσεν -].

- `ζηνοδοτος θεομνηστου local 1 246475 global 1`
- `αριστομαχος αναξευς local 1 246475 global 1`

Zenodotos Theomnestou and Aristomachos Anaxeus unique, in damaged Aphrodite Strateia dedication. Cannot fill first name, office, or surviving Heroph- from unrelated stem.

## 10. [PHI 246510](https://epigraphy.packhum.org/text/246510) — undated in corpus

> ηριδαν[ος εποιη]σε ε[---- αρτε]μησια α[ν]δ[ρωνα]κτος [ανεθηκε ηρα]κλει και αθηνα.

- `ηριδανος local 1 246510 global 5`
- `αρτεμησια ανδρωνακτος local 1 246510 global 1`

Sculptor Heridanos and Artemesia Andronaktos exact pair unique. Global Heridanos hits may denote river or other names; no independent identification or justified extension into broken dedication to Herakles/Athena.

## 11. [PHI 246517](https://epigraphy.packhum.org/text/246517) — undated in corpus

> αλκαιος δημητριου και νικηρατος αλκαιου τα τεθεντα υφ αυτων αθλα τοις νικωσι των εφηβων εν τωι [α]γωνι των ερμαιων [ερ]μει και ηρακλει.

- `αλκαιος δημητριου local 1 246517 global 1`
- `νικηρατος αλκαιου local 1 246517 global 2`

Adjacent Alkaios Demetriou and Nikeratos Alkaiou make parent-child interpretation plausible; global second patronymic hit alone not grounds to identify a family beyond explicit names. Games and deities supplied in part; no additional letters recovered.

## 12. [PHI 246524](https://epigraphy.packhum.org/text/246524) — undated in corpus

> [α]ριστ[ο]δημος αριστανακτο[ς] [φα]νιον ονησανδρου --εμ--- την θυγατερα.

- `αριστοδημος αριστανακτος local 1 246524 global 1`
- `φανιον ονησανδρου local 1 246524 global 1`

Aristodemos son of Aristanax and Phanion daughter of Onesandros honor a daughter whose name is missing; unique name pair, cannot recover her name from naming conventions.

## 13. [PHI 246527](https://epigraphy.packhum.org/text/246527) — undated in corpus

> [α]θηνης ηρακλε[-] την εαυτου αβαθε[-] ερμαρχου μητρι αρ[-].

- `αθηνης ηρακλε local 1 246527 global 1`
- `ερμαρχου μητρι local 1 246527 global 1`

Athenes Herakle- and mother of Hermarchos constrain kinship but not missing feminine name after abathe-. Both exact patterns unique; avoid speculation about the patronymic.

## 14. [PHI 246559](https://epigraphy.packhum.org/text/246559) — undated in corpus

> πουπ[λι]ον αιλιον πουπλιου αιλ[ιο]υ υιον σερ[γ]ια λυ[σι]μαχον.

- `πουπλιου αιλιου υιον local 1 246559 global 1`
- `σεργια λυσιμαχον local 1 246559 global 1`

Publius Aelius son of Publius and Sergia tribe Lysimachos exact normalized strings unique. Roman citizen's tribe constrains formula but does not give independent support for the partly restored cognomen.

## 15. [PHI 246562](https://epigraphy.packhum.org/text/246562) — undated in corpus

> [επι] πρυτανεως [του] [σ]τεφανηφορου δ[ημο]χαρους οι ναυκληροι κ[αι οι] επι του λιμενος εργ[ασται] στεφανουσι ξενοφ[υλακας] τους αρχοντας χρυ[σωι στε]φανωι απολλωνιδην [-------] θεοδωρον φιλων[ος σωσι]γενην σωσιγεν[ους αρετης] ενεκεν.

- `στεφανηφορου δημοχαρους local 1 246562 global 1`
- `σωσιγενην σωσιγενους local 1 246562 global 2`

Prytany of [Demo]chares and Sosigenes son of Sosigenes; MDAI(A) 1888 no.10a (Chios 173) marks given name with a question mark and c.7 letters missing after Apollonides. Related maritime honors in SEG 17.382 and CAPInv 1887 already recognized; no exact Demokhares pair elsewhere. https://epigraphy.packhum.org/text/246562 and https://assocgr.saxo.sc.ku.dk/GR/viewing.php?id=1887&view=resultassoc.

## 16. [PHI 246575](https://epigraphy.packhum.org/text/246575) — undated in corpus

> η [βουλη και ο δημος] τον αρτεμα του φιλονιδου του ιερεως του μεγαλου και στρατηγου εκγονον. η βουλη και ο δη[μος] ετειμησαν καπιτω[λιον] αρτεμαν κυπαρισ[σιεα] ησαντος του γενο[υς ].

- `αρτεμα του φιλονιδου local 1 246575 global 1`
- `καπιτωλιον αρτεμαν local 1 246575 global 1`

Artemas son of Philonides and inscribed Capitolios Artemas appear in same edition; no independent matching formula. The grandfather priest and general does not establish additional lost generation; the name phrase is already supplied.

## 17. [PHI 246581](https://epigraphy.packhum.org/text/246581) — undated in corpus

> οι κατοικουντες εν ψυροις στεφανουσιν [τ]ον πολεμαρχον 0[ικ]ιωνα [- της τ] ε[υ]σεβε[ια]ς [ε]νεκεν τ[ης] εις τους θεους και τ[ης εις τους ανθρωπ]ους ασυνκρ[ιτ]ου περι πα[ντ]α αρετης.

- `ψυροις στεφανουσιν local 1 246581 global 1`
- `πολεμαρχον [α-ω]*ικιωνα local 1 246581 global 1`

Psyra residents honor polemarch D[ik]ion. 246391 is separate decree with Enekles as polemarch, confirming institution/place but not candidate Dikion or missing patronymic. No independently matching exact name.

## 18. [PHI 246584](https://epigraphy.packhum.org/text/246584) — undated in corpus

> [οι - κ]αι οι χειροτεχναι [στεφανουσι τον αρξαντα τω]ν κατα την αγο[ρ]αν [- νει]λεα νειλεως και τους συν[αρχοντας αυτου -] θεομνηστον διο[δωρου] [- αρετη]ς ενεκεν και δικαι[οσυνης ].

- `νειλεα νειλεω[ς]? local 3 246590,246584,246583 global 4`
- `θεομνηστον διοδωρου local 1 246584 global 1`

Independent Chios 192 (246583, IG XII.8 16; found Lemnos, attributed Chios) supplies Neileas son of Neileas by adoption / natural son of Pamphilos, same agora office and navarch. Chios 199 (246590, SEG 17.382 B) another honor with this restored navarch. These three witnesses strongly support [-Νει]λέα in Chios 193 but Robert already argued linkage in 1929, 1933; CAPInv 1888/1924 explicitly identifies him and acknowledges uncertain restoration. Theomnestos Diodorou remains uncorroborated and patronymic conjectural in original. Sources https://epigraphy.packhum.org/text/246583, https://epigraphy.packhum.org/text/246584, https://epigraphy.packhum.org/text/246590, https://ancientassociations.ku.dk/assoc/viewing.php?id=1888&view=resultassoc and https://www.persee.fr/doc/bch_0007-4217_1933_num_57_1_2830. Known regional linkage, not discovery.

## 19. [PHI 246689](https://epigraphy.packhum.org/text/246689) — undated in corpus

> λουκιος μουνατιδιος ευδαιμων πτολεμα[ι]ευς κειται λιβυ[ς ].

- `μουνατιδιος ευδαιμων local 1 246689 global 1`
- `λιβυ[α-ω]*.{0,20}πτολεμαιευς|πτολεμαιευς.{0,20}λιβυ[α-ω]* local 2 246690,246689 global 2`

Chios 298 (CIG 2243) and neighboring Chios 299 (CIG 2244, 246690) two distinct epitaphs of Roman-named Libyans of Ptolemais. Paired ethnic unique in corpus; second text editor emends several letters, not wholly independent physical reading. Different gentilicium/cognomen; potential migrant context only, not same individual or new restoration. https://epigraphy.packhum.org/text/246689 and https://epigraphy.packhum.org/text/246690.

## 20. [PHI 246607](https://epigraphy.packhum.org/text/246607) — undated in corpus

> [κ]αρπολογοι οι αρξ[αντες επι] σημυλου απολλοδ[ωρος -] δωρου μενεσθευς 0[--------] [α]πολλοδωρος ερμο[-] [--]ονικου ευι[-].

- `σημυλου απολλοδωρος local 1 246607 global 1`
- `μενεσθευς local 2 246433,246607 global 82`

Fruit tax collectors under Semylos, Apollodoros, Menestheus. Menestheus appears separately 246433 but with no preserved shared patronymic in query; no confidence linking personnel, nor any new names at list breaks.
