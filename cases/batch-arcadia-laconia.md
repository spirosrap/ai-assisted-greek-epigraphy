# Mainland Arcadia and Laconia — 20 additional damaged inscriptions

Twenty distinct PHI target records from mainland Arcadia and Laconia, excluding all numeric IDs already appearing in existing case/script files. No new decipherment is claimed. Core sources are Kolbe's IG V.1 (1913) and Hiller von Gaertringen's IG V.2 (1913). [BBAW publication catalogue](https://ig.bbaw.de/de/publikationen) lists both fascicles but no digital-text/full-scan link there for these volumes; PHI's digital diplomatic texts were inspected where available. The regional comparison includes Arcadia and PHI's Laconia-and-Messenia region restricted to records expressly labelled Lakonike; records whose metadata lack the label are not counted locally. Corpus strips editorial brackets and accents and sometimes punctuation, numerals and uncertain spaces; token counts are not counts of independent inscriptions. Dashes generally indicate lacunae without strictly measured length; dots denote counted spaces where verified. Run `python3 scripts/batch_arcadia_laconia.py /tmp/greek-epigraphy-corpus/iphi.json`.

## AL01 — PHI 32708, [IG V.2 corpus](https://epigraphy.packhum.org/text/32708), Lykaion
[--]ελιδας ἀνέ[θεκε Διὶ κ]αὶ Ἀθάναι. Exact two-letter prefix returns two global tokens of Ἀγελίδας; no regional hit. Crucially PHI 266259 and 312301 are both editions of **the same Sinope inscription** (AJA 1905 312 no.40; REA 1901); thus only one independent ancient attestation, not two. The dedication formula has no duplicate exact pairing. If gap count is two, Agelidas fits, but unknown physical size and absent local support make a weak candidate; source live unavailable.

## AL02 — PHI 32177, [IG V.2 164](https://epigraphy.packhum.org/text/32177), Tegea, first century BCE
Ἀριστόδαμος Σ[—], then Διογένης Εὐαμερ․ν․Ις(?). Aristo-damos plus S- following word: five tokens globally, incl. Sotakou, Soterida, Symmacho and Seleukos; sole labelled regional match [IG V.1 210 (PHI 30560)](https://epigraphy.packhum.org/text/30560), first century BCE, Ἀριστόδαμος Σαλ̣ιά̣ρχου in Spartan roster. This fits chronology and initial sigma but the Tegean record lacks a measured edge and there is no reason to identify two men. Possible Saliarchou; no completion. Diogenes + Euamer… no matching pair.

## AL03 — PHI 32049, [IG V.2 42](https://epigraphy.packhum.org/text/32049), Tegea, third century BCE
Fragmented name roster. ․․η̣τορί[δας — —] is exactly two missing letters before eta, rho–iota and already restored das. **[Ἀγ]ητορίδας** is the sole normalized global match (four records), including local PHI 31720 and [Tit. Cam. 24, PHI 193316](https://epigraphy.packhum.org/text/193316) ca.255 BCE, where Ἁγητορίδας Φιλοκράτευς is unbracketed. [Tit. Cam. 46 PHI 193340](https://epigraphy.packhum.org/text/193340) ca.193 BCE also has unbracketed Ἁγητορίδας Ἀκέστορος, and PHI 138585 first century BCE. Local [IG V.1 1295 PHI 31720](https://epigraphy.packhum.org/text/31720), Oitylos before 196 BCE, has [Ἀγ]η̣τορίδ̣α[ς], thus **already restored**, not independent physical proof of the missing AG. These independent Rhodian readings and appropriate era support the candidate strongly, not person identity; Tegean eta is uncertain. Other broken name …έων Ε… and Phlegon Eu… do not yield useful paired comparisons. Check original IG plate and any Tegea re-edition before asserting novelty.

## AL04 — PHI 32513, [IG V.2 corpus](https://epigraphy.packhum.org/text/32513), Kyllene, fourth/third century BCE
σπλαγγηλα Πολύνικος Λυσιδίκη [----]αρες. Four-prefix pattern has 525 global tokens/253 records, chiefly τεσσαρες, τετταρες but also Ἐπιχάρες, Λεοχάρες and others. Such a count cannot determine whether remaining letters are a name or numeral in sacrificial context, and no exact Polunikos Lusidike pair elsewhere. Four letters approximate; no reconstruction.

## AL05 — PHI 32578, [IG V.2 430](https://epigraphy.packhum.org/text/32578), Phigalea
Face a [—]θίων ἱε[—]; face b Ἀρ[τεμ—?]. Search [prefix]θίων plus ἱε… gives independent PHI 248195 Πυθίων ἱερόσκοπος once globally, no regional pair. Πυθίων is a sensible name but two prefix letters, unlike a putatively single dash; physical width unknown. Others (Ξανθίων, Ἀγαθίων) are attested and longer. Artemis on the other face is editorially tentative; cannot infer cult from uncertain profession. No secure restoration.

## AL06 — PHI 32179, [IG V.2 166](https://epigraphy.packhum.org/text/32179), Tegea
[— —]τ̣οτέλης. Exactly two prefix letters no corpus hit; unrestricted prefix 144 hits/125 records (142 Aristoteles, two spelling variants), locally seven hits six records. Ἀριστοτέλης requires four initial letters ΑΡΙΣ rather than nominal two. Dashes unmeasured and tau uncertain; cannot promote the high-frequency fallback as a physical fit. No result.

## AL07 — PHI 32645, [IG V.2 497](https://inscriptions.packhum.org/text/32645), Teuthis, first/second century CE
Damaged Ἀριστοκρα[τ- οἱ Ἀριστο]τέλευς. Test two plausible segmentations: name + intervening word + father yields zero hits; direct Ἀριστοκράτης Ἀριστοτέλευς yields one independent [Tit. Cam. 106 PHI 193420](https://epigraphy.packhum.org/text/193420), Kamiros third century BCE (lines 19–20 fully preserved), far older and not necessarily same syntax as target's editorial plural. Pair attested but no identity. No basis to alter the published grammatical conjecture; direct name-pair remains only a linguistic comparison.

## AL08 — PHI 31413, [IG V.1 1006](https://epigraphy.packhum.org/text/31413), Apollo Hyperteleatas sanctuary
Ἀπολλώνιος [— —]κ̣λέους Ἐ[πιδαύριος…]. Exact two-letter prefix coupled with Apollonios zero. Wider prefix 18 hits/17 records globally incl. Hierokleous, Agathokleous, Ktesikleous, Philokleous, Herakleous. Common names have more than two missing letters; broken edge and kappa doubtful, so no preference. Formula naming Apollo editorially supplied; no new cult identification.

## AL09 — PHI 31452, [IG V.1 1045](https://epigraphy.packhum.org/text/31452), Apollo Hyperteleatas sanctuary
[— —]έανδρος ἱερεὺς Ἀπόλλωνος Ὑπερτελεάτο[υ]. Exact two-prefix shape yields 122 hits/115 records globally (119 Κλέανδρος, 3 Ἐτέανδρος); seven regional records all Kleandros. Independent preserved examples [IG V.1 49 PHI 30389](https://epigraphy.packhum.org/text/30389) Sparta first-century BCE and [IG V.2 44 PHI 32051](https://epigraphy.packhum.org/text/32051) Tegea second-century BCE, [IG V.2 55 PHI 32062](https://epigraphy.packhum.org/text/32062) Tegea second-century CE. No named priest pairing elsewhere. **Κλέανδρος** fits two nominal positions and local usage, but Eteandros also fits, count unmeasured, not identity. No plate.

## AL10 — PHI 31442, [IG V.1 1035](https://epigraphy.packhum.org/text/31442), Apollo Hyperteleatas sanctuary
Εὐπ̣[— —]ιο̣[ς πυροφό]ρος. Global exact shape gives 28 tokens/22 records = 26 Εὐπόλιος, 2 Εὐπίθιος (both one Aphrodisias text [PHI 257067](https://epigraphy.packhum.org/text/257067), clearly nominative). Importantly many Eupolios tokens are actually genitive of Eupolis, e.g. [PHI 183873](https://epigraphy.packhum.org/text/183873) Satyros Eupolios, not nominative. It is unsafe to choose a priest's nominative by token frequency. Eupithios attested but remote and no same cult/title pair. No local hits. No confident completion.

## AL11 — PHI 31481, [IG V.1 1074](https://epigraphy.packhum.org/text/31481), Apollo Hyperteleatas sanctuary
[— — —]κιος ἱερεύ[ς Ἀπόλλωνος…]. Exact three-prefix before KIOS + priest yields one global, [PHI 28836 IG IV².1 398](https://epigraphy.packhum.org/text/28836), Epidauros late second century CE? Λεύκιος ἱερεύς. **Λεύκιος** fits nominal three lost letters and the profession, neighboring Peloponnese; not proof since other Roman nomina can end -kios and no Apollo pairing. Physical length/dating unverified; not the same priest.

## AL12 — PHI 31483, [IG V.1 1076](https://epigraphy.packhum.org/text/31483), Apollo Hyperteleatas sanctuary
[— — —]νικος ἱερεὺς Ἀ[πόλλωνος…]. No exact three-prefix name plus priest tokens globally. E.g. Εὔνικος requires two letters before nikos, Φιλόνικος four. Numerous names with -νικος fit broader unmeasured dashes; neither priority nor priest identity without physical evidence. Distinct catalogue number from other sanctuary fragments.

## AL13 — PHI 31084, [IG V.1 715](https://epigraphy.packhum.org/text/31084), Sparta fourth century BCE
[—]όθεος Βοιώτιος· χαῖρε. One prefix only yields zero tokens worldwide. Longer compound names such as Δωρόθεος (three letters before OTHEOS) or Τιμόθεος (three) fit lexical ending if dash unmeasured, but exact ethnic pairs absent. Do not force one-letter completion or infer Boeotian identity from unrelated Dorotheoi. No result.

## AL14 — PHI 31155, [IG V.1 corpus](https://epigraphy.packhum.org/text/31155), Roman Sparta
[----]κράτεια [χαῖρε] ἔτη βιώσ[ασα]. Four-prefix lexical search has 161 global tokens/131 records (Σωσικράτεια 39, Μενεκράτεια 23, Φιλοκράτεια 15, many more), one labelled regional Timokrateia PHI 30980. Broader greeting pairs include Menekrateia twice, Sōsikrateia once. Several legitimate feminine names fit; do not prefer the regional hapax without period/stone confirmation. Original unavailable.

## AL15 — PHI 30968, [IG V.1 corpus](https://epigraphy.packhum.org/text/30968), Roman Sparta
ἡ πόλις Ἰουλίαν Ν[----]σωνος ... mother/father genitive and honorific virtues. Exact four missing letters before -σωνος yields no word hits globally, not just pair. The stone may preserve a Latin cognomen in Greek transcription with variable loss, or a different reading of sigma. No evidence to invent patronymic; live original unavailable.

## AL16 — PHI 30969, [IG V.1 606](https://epigraphy.packhum.org/text/30969), Roman Sparta
Aurelia Teimokrateia, ritual office θοι〚․〛[ν]αρμόστριαν, εἰς Ἀρ〚․․〛-<ε>ίας?; editors give alternative Ἀρείας and Ἀρ․α̣ιας?. Erasure marks are not simple lacunae; literal normalized two-letter insertion yields only unrelated ἀρωνείας and ἀρητείας outside region, no repeated office+deity pairing. Ares-related goddess epithet is contextually conceivable, but editors already conjecture Areias and the marks demand script/reading check. No new identification.

## AL17 — PHI 30640, [IG V.1 284](https://epigraphy.packhum.org/text/30640), Sparta reign of Hadrian
[ἐπὶ πατρονόμο]υ Ἑρμο[γένους τοῦ Γλύ]κ̣ωνος; co-ephebe [— — — — — — —]ικου [Ἀριστοστ]έ̣λου̣[ς]. Two name-like genitives may be lineage, seven-prefix form plus Aristostelous has no match, and the full patro-nomos/patronymic pair also absent exact. The preserved tail -ικου does not distinguish many names (e.g. an -nikos name may take longer prefix). Existing restoration of eponym not new; no co-ephebe recovered.

## AL18 — PHI 30543, [IG V.1 corpus](https://epigraphy.packhum.org/text/30543), Sparta
Name fragments [--]οδαμου, [--]ικρατιδα, [--]εονικου. Exact first tail yields 14 global occurrences (Ἰσοδάμου six, Ἡροδάμου three, other forms), only regional [IG V.2 43 PHI 32050](https://epigraphy.packhum.org/text/32050), Tegea second century BCE, preserved Π̣ε̣ισίας Ἰσοδάμου. Middle tail exact gives only Ἐπικρατίδα globally (16 tokens/14 records), final tail Κλεονίκου 26 vs Ἐτεονίκου seven. Neither regional match confirms local Spartan name, and all counts depend on uncertain lengths. Three qualified alternatives, no full person or list reconstruction.

## AL19 — PHI 30545, [IG V.1 corpus](https://epigraphy.packhum.org/text/30545), Sparta
Broken name roster … Ἀγαθάνορος; … Ἀριστοκράτεος. First patronymic pair gives no labelled regional hits, 23 global incl. Ἀντίφιλον three and Ἐπάγαθος twice; contains ordinary words. Second pair five regional hits including Δαμοκλῆς twice and Ἀρίστων once (e.g. [PHI 30560](https://epigraphy.packhum.org/text/30560), Spartan first century BCE). Not sufficient because the broken prefixes are wholly lost and number of names unclear. No supplement.

## AL20 — PHI 31755, [IG V.1 corpus](https://epigraphy.packhum.org/text/31755), Leuktra
Honorific inscription for Gorgias, son of Γα[--]λθου; exact two-character interpolation and whole person pair zero global. Could be a transcribed Roman or Greek name, but gaps/doubtful spacing prevent reconstruction. The surviving statement praises conduct and acts after death, no independent family record. Original unavailable; no secure reading.

## Outcome
Twenty attempted: seven Arcadian and thirteen Laconian. Strongest AL03 Agetoridas with exact measured two-letter gap and independently complete Hellenistic parallels (local attestation already restored); AL09 Kleandros with seven regional tokens but unmeasured gap and alternatives; AL11 Leukios supported by separately preserved priest form, not same cult. AL01 detects duplicate editions masquerading as independent attestations. AL10 is a counterexample to picking most frequent token without grammar. No novelty/physical verification; no coverage claim for modern re-editions.

### Broader letter test of AL03

The eta on line a.9 is doubtful, not secure. Expanding the query to three letters before -τορίδας gives 15 hits in 15 records (four Agetoridas, ten Onatoridas, one Nestoridas; some duplicate editions). In particular [IG V.2 41, B.60 (PHI 32048)](https://epigraphy.packhum.org/text/32048) from fourth-century BCE Tegea prints Ὀνατορ̣[ίδας], with the prefix ΟΝΑ intact but the suffix restored. [The separate Kos epitaph of Nestoridas](https://epigraphy.packhum.org/text/319001) preserves the complete rare name. The local Onatoridas comparator is especially damaging to a uniqueness claim if the doubtful eta in IG V.2 42 is actually alpha. We retain Agetoridas as a conditional reading, not a new shortlisted restoration. [BBAW squeeze inventory](https://ig.bbaw.de/de/abklatsche/ig-v-laconia-messenia-arcadia/ig-v-2-arcadia) explicitly lists impressions for IG V 2, 42 fragments a and b, but no digitized image was accessible there. Inspect the trace before choosing.
