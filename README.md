# AI-assisted Greek epigraphy

An independent exploratory research log by Spiros Raptis, using AI to investigate ancient Greek inscriptions. The aim is to find plausible new readings or overlooked connections between inscriptions, and test them against surviving letters, photographs and scholarly editions.

## Why this is interesting

Thousands of years ago, people carved laws, financial agreements, prayers and ordinary records into stone. Many of those inscriptions survive only in fragments. A missing word can change our understanding of a whole document. Can AI help us find the missing pieces of this historical puzzle?

We are experimenting with **Ithaca**, Google DeepMind's model for restoring, dating and attributing ancient Greek inscriptions. It can also retrieve similar inscriptions from a corpus. These are different tasks: a plausible prediction is not necessarily correct, and finding a documented parallel can be more informative than generating text.

## Current status — 22 December 2026

**316 distinct uncertain-inscription investigations completed on 22 December 2026** (63 + 51 + 51 + 51 + 100 across five sweeps), plus known-answer controls and a supplementary dating test (not counted). The task was to make at least 50 evidence-tested attempts, not to claim 50 decipherments. We tested proposed letters, missing names, formulae, identifications, and interpretations; some cases have candidate completions and others have useful negative results. **No new epigraphic reading or historical discovery is established.**

| Case | What we tested | Outcome |
|---|---|---|
| [Thessaloniki–Delos diplomatic inscription](cases/01-thessaloniki-delos.md) | Hide a known city name | Generative restoration missed the known word; retrieval found the exact source. |
| [AIO 3709: a damaged agricultural lease](cases/02-aio-3709.md) | Examine an unresolved potential month name, compare readings and test a known rental clause | No month in the two exploratory restoration lists; the control also missed its known month but retrieved the source. Published photograph inspected, letter not independently resolved. |
| [SEG 70.39: honorand Medon?](cases/03-medon.md) | Search for repeated names and inscription layout across 178,551 corpus records | Two broader formula parallels found; neither resolves the name or exact formula. |
| [AIUK 4.7 no. 4: possible imperial letter](cases/04-imperial-letter.md) | Test chronological distribution of proposed proclamation language | 54 exact-form records; no securely dated late-antique match located. Supports editorial caution, not a new reading. |
| [Agora XVI 340: Severan decree](cases/05-severan-exegete.md) | Search for civic decisions following the advice of a Pythian interpreter | One independent Delphic comparandum, in two editions; no decision between competing restorations. |
| [Delphic Dodekais, four inscription cases](cases/06-09-dodekais.md) | Test three personal identifications and one disputed ritual word | Same-year councillor candidate for Dionysodoros; possible family links; one lexical comparison reinforces existing emendation. No identification established. |
| [Two Marathon-list fragments](cases/10-11-marathon-fragments.md) | Photograph and letter-group comparison against the known names | Neither matches the full preserved sequence. The letters do not determine new names. |

### First research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Initial cases and further Delphi/Marathon comparisons (cases 02–11) | 10 | Individual case notes above |
| Rhamnous decrees | 12 | [Batch notes](cases/batch-rhamnous.md) |
| Attic leases and property records | 10 | [Batch notes](cases/batch-attic-leases.md) |
| Delphi council rosters | 10 | [Batch notes](cases/batch-delphic.md) |
| Northern Greece and Macedonia | 11 | [Batch notes](cases/batch-northern.md) |
| Funerary inscriptions | 10 | [Batch notes](cases/batch-funerary.md) (plus one dating check) |
| **First sweep total** | **63** | |

### Second research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Attic assembly, honorary and citizenship decrees | 10 | [Batch notes](cases/batch-attic-decrees.md) |
| Delos inventories and accounts | 10 | [Batch notes](cases/batch-delos.md) |
| Crete treaties and laws | 11 | [Batch notes](cases/batch-crete.md) |
| Rhodes and Kos | 10 | [Batch notes](cases/batch-dodecanese.md) |
| Boeotia and Thespiai | 10 | [Batch notes](cases/batch-boeotia.md) |
| **Second sweep total** | **51** | |
| **First two sweeps** | **114** | |

Each of the five additional scripts was executed successfully on the same 178,551-record snapshot. Duplicate editions are comparators, not additional targets. One extra Dodecanese published-restoration control was excluded. The totals count attempted investigations (not independent discoveries); some uncertainties turn out to have been resolved or discussed in printed commentary not visible in the searchable transcription.

### Third research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Euboea (Eretria) | 10 | [Batch notes](cases/batch-euboea.md) |
| Olympia sanctuary staff rosters | 10 | [Batch notes](cases/batch-olympia.md) |
| Cyprus | 10 | [Batch notes](cases/batch-cyprus.md) |
| Black Sea Greek inscriptions | 11 | [Batch notes](cases/batch-black-sea.md) |
| Thessaly | 10 | [Batch notes](cases/batch-thessaly.md) |
| **Third sweep total** | **51** | |
| **First three sweeps** | **165** | |

All five additional scripts ran successfully. The 51 new targets have distinct PHI identifiers; the regional groups do not overlap the previous sweeps. Later editions and published alternative readings were checked when available; a candidate recovered from a known source is not a new discovery.

### Fourth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Ionia (Miletos and Priene) | 10 | [Batch notes](cases/batch-ionia.md) |
| Caria | 10 | [Batch notes](cases/batch-caria.md) |
| Egypt | 11 | [Batch notes](cases/batch-egypt.md) |
| Sicily and Magna Graecia | 10 | [Batch notes](cases/batch-western-greek.md) |
| Aeolis and Mysia | 10 | [Batch notes](cases/batch-aeolis-mysia.md) |
| **Fourth sweep total** | **51** | |
| **All four sweeps** | **216** | |

Reproducible corpus comparisons and checks against editions were performed for all five groups. An extra control from Messina was excluded: an already-published fragment join recovers the merchant's epitaph. Earlier literature and duplicate editions remain decisive controls.

### Fifth research sweep

| Research group | Distinct uncertain targets | Record |
|---|---:|---|
| Lycia and Pamphylia | 20 | [Batch notes](cases/batch-lycia-pamphylia.md) |
| Phrygia and Lydia | 20 | [Batch notes](cases/batch-phrygia-lydia.md) |
| Levant and Arabia | 20 | [Batch notes](cases/batch-levant.md) |
| Northern Aegean islands | 20 | [Batch notes](cases/batch-north-aegean.md) |
| Western mainland Greece | 20 | [Batch notes](cases/batch-western-mainland.md) |
| **Fifth sweep total** | **100** | |
| **All five sweeps** | **316** | |

**Selected evidence and remaining candidates:**

- **Hypaipa, SEG 57.1168 (PL17):** a funerary inscription for a painter has a second fostered person's damaged name. Ὀν[ησιφό]ρῳ fits the five missing letters and has two regional exact-name parallels; other names fit too. The original plate and apparatus must be inspected before proposing a new reading.
- **Thasos, SEG 17.422 (NA12):** another local fragment IG XII.8 303 appears to preserve complementary parts of Apollodoros son of Kyknos. Both published texts contain supplements; the relationship may already be known or editorially circular. The underlying photographs and commentary are needed.
- **Balboura (PHI 283684):** a distinct local inscription supports the identification of the deceased through the wife's double name. The proposed connection remains unverified against the full published commentary.
- **Thyrrheion, IG IX.1² 2:243:** [Ἀλυ]πήτου fits both the missing letters and regional name evidence. Direct inspection of the printed apparatus shows it was already considered alongside [Ἀγα]πήτου. **Stratos, IG IX.1² 2:393:** Φοι[τιανός] has exact-length regional support; the printed apparatus leaves it incomplete and discusses the role of guarantors versus a secretary. The stone was not located by the editor, and neither reading is verified.
- **Perge, Palmyra and Aigion:** targeted searches recovered previously published personal-name restorations or identifications from separate monuments. In particular Rizakis (2008), citing Holleaux, explicitly identifies the Thespian hostage Nikias son of Korrinadas with a later land commissioner; our independent search reproduces the connection. These are useful controls, not discoveries.
- **Evron (SEG 37.1516):** a damaged priest's name, Samakon, is complete on a separate mosaic dated about 27 years later. Meimaris and collaborators already print the proposed restoration; the identification is not a discovery.
- **Kos follow-up:** the Academy's public squeeze and printed edition for IG XII 4.3.2729 were retrieved and directly inspected. The exact name [Ση]ΐου is already in Segre's conjecture, cited in the 2016 apparatus. Lost letters cannot be distinguished from the squeeze; remove this from the novelty shortlist.
- **Iasos follow-up:** the first publication and exact photographic figure reference for I.Iasos 217 were located; the two nine-letter regional ethnics remain possibilities. Another donor on the same block uses the shorter single-sigma Mylasian spelling, so the approximate gap length alone cannot decide. The figure itself remains uninspected.

These are 100 further actual investigations, not 100 successful readings. The five new groups exclude previous targets and their scripts preserve the specific search tests. No new reading has been established.

**Leading comparisons from the fourth sweep:**

- **Iasos, I.Iasos 217:** two regional place-of-origin names (ethnics), Κρυασσεύς and Μυλασσεύς, fit a five-letter estimated gap preceding preserved -σεύς; neither can be assigned to the donor without additional evidence. Crowther's published catalogue also leaves this ethnic incomplete.
- **Selinous, Bettarini Defixiones 4:** a partly lost name on a curse tablet may be Διόνδας, found in another approximately contemporary curse tablet from the same city. The comparator is itself uncertain, and the missing left edge may hide a longer name. The modern catalogue identifies the exact artifact and relevant published plate.
- **Philae 41:** a separate contemporary-region inscription explicitly confirms a strategist's combined Pathyrite and Latopolite jurisdictions, supporting the proposed lost district but not the official's identity.
- **Miletos VI.3 1222:** an alternative reading of a sacrificial regulation follows the same formula elsewhere in the city. Carbon published this correction in 2021; independent reproduction is a methodological check, not novelty.
- **Antinooupolis, SEG 27.1031:** the distinctive proposed imperial title identifying Augustus with Zeus Eleutherios is independently attested in a Dandara dedication from the same regnal year (18). Bingen had already published the restoration.
- **Kyme, SEG 47.1658:** a different local decree attests the same two names in reversed father/son order, supporting the plausibility of one existing restoration only; this is not a genealogical identification.

**Additional follow-ups on previous sweeps:** the actual photograph and current personal-name catalogue for the Attic stele ending -μώ do not favor Δαμώ over the editors' more common alternatives; the damaged area is lost. For Olbia, another contemporary magistrate named Maniagos provides an alternative father-name context. For Atrax, the complete commentary is in the printed 2016 corpus; no freely readable copy was found. These results reduce certainty rather than inflate the shortlist.

**Leading candidates and comparisons from the third sweep:**

- **Olbia, IosPE I² 117 (B07):** a lost magistrate's given name stands before the partly preserved father-name Maniagos. A separate same-city magistrate dedication, IosPE I² 86, explicitly names Πουρθάκης Μανιάγου. Same office, unusual father-name and roughly overlapping dates give a specific identity hypothesis; no name letters survive in the target and the adjacent father's name is not unique.
- **Olympia, IvO 112 (O05):** two other sanctuary rosters contain the same two sacred flute players, followed by Euporos son of Dios (Εὔπορος Διός). The damaged third name may match, but the tiny surviving trace and line width need examination. Both names preceding the gap are partially supplied.
- **Atrax, I.Atrax 17:** an independent local dedication names Alexandros son of Thrasylochos, apparently fitting the approximate gap and the tentatively restored patronymic in a civic decree. A specialist study confirms the actual family and period, not the proposed identification. A distinctive Phalanna decree also supports one of the competing city names.
- **Eretria, Eretria XI 312.17:** an independent Iasos record provides a grain donation with the same quantity, one thousand medimnoi of wheat. It supports the proposed commodity without establishing it.
- **Salamis, Salamine XIII 77:** the proposed 12-letter official title was already published by Mitford, alongside an equally long alternative dependent on the uncertain provenance. The full 1987 commentary was located and checked. This is a retrospective reproduction, not novelty.

**Leading candidates and useful comparative results from the second sweep:**

- **Kos, IG XII 4.3.2729 ([D02](cases/batch-dodecanese.md))**: a Roman family name is missing two letters before -ίου. Κos's independent family altar IG XII 4.3.1293 names Publius Seius Ptolemaios, a plausible father of the burial-boundary owner; [Ση]ΐου fits both missing letters. Maiuri's older reading υἱοῦ is an important alternative. The Academy’s printed apparatus explicitly attributes this exact conjecture to Segre. The squeeze was inspected during the fifth sweep and cannot distinguish the missing letters. This is a retrospective recovery, not novelty; family identity is unproved.
- **Delos, ID 1442 (DE04)**: the missing donor Κτησίππου is recorded in precisely the same sequence of votive offerings in ID 1443 and 1444. Van Straten already connected the votive eyes across these registers in 1981. The specific missing name, physical extent and original apparatus remain to be checked; the registers may share antecedents.
- **Delos, ID 1450 (DE06)**: an earlier inventory with the same neighbouring donors suggests Simmias the Macedonian; the ethnic is partly restored and a patronymic remains an alternative.
- **Gortyna, IC IV 73**: independent contemporary Gortyn laws attest the legal predicate ἄπατον ἔμεν, strengthening one of two existing restorations of a water-regulation clause. The disputed letters are lost, so the choice is not established.
- **Tanagra, SEG 32.485B**: another Tanagra proxeny decree preserves the same month and sixth departing day, strengthening an existing tentative calendar restoration.
- **Sounion, IG I³ 8**: one independent maritime and sacred-finance inscription gives a rare proposed harbour-fee term, supporting comparison rather than establishing the damaged letters.

**Retrospective checks against printed commentary:** first-sweep Delphi D05 recovered Daux's existing tentative Ἀριστομάχου in his 1943 chronology (G7, Archiadas rather than Archias); D07 exactly rediscovered the missing councillor name in Daux's 1954 footnote, which also shows that the two reconstructed rosters were editorially linked. This is a successful retrospective test, not novelty. For IThesp 21 in the second sweep, the proposed standalone invocation ΘΕΟΣ was already considered by Roesch, who preferred an archon-name opening because no other local proxeny decree has such an invocation. These cases illustrate why older apparatus and commentary must be checked before claiming discoveries.

**Most promising candidates from the first sweep still requiring deeper checks:**

- **Eleutheroupolis, SEG 51.816 (N11)**: a Beroian inscription of approximately the same period independently attests the disputed name form Μαντοῦς; that favors, but cannot prove, the M alternative over D.
- **Thessalonike, IG X.2.1 602 (N02)**: two contemporary local formula parallels suggest a treasury as the recipient of a tomb penalty; the end of the clause is missing.
- **Attic funerary Polla, IG II² 11883a**: a distinct inscription in Metropolis has the corresponding daughter-of-Quintus form, lending support to one of the existing name interpretations.
- **Attic funerary IG II² 11134**: Δαμώ is a third four-letter candidate for a name ending -μώ, alongside the editors’ Δημώ and Τιμώ. A contemporary epitaph of a Herakleian woman confirms the name in Attica, but the published photograph cannot distinguish the proposed names; the onomasticon favors the more common editorial options. Lower-priority hypothesis, not a new reading.
- **Dodekais, F.Delphes III 2:61 (case 06)**: a man named Dionysodoros appears in a councillor list from the same archonship, with two members also present in the delegation. The patronymics and deme are insufficient for an identification; the damaged spaces need inspection.

The highest-value next work is checking the remaining shortlisted candidates against original editions, measurements, photos/squeezes, and specialist prosopographical work, particularly the Delos donor-name supplement, the Olbian magistrate and Olympia roster (the Kos conjecture is already published); no new reading should be published without those checks.

The next useful question is whether retrieval across an inscription corpus, combined with independent visual and historical constraints, can reveal a connection not already identified in the literature. We will distinguish hypotheses, sources, negative results and independently checkable evidence.

## Method

1. Pin the edition, date, exact locus and reason for uncertainty.
2. Separate visible letters, uncertain traces and editorial conjecture.
3. Record exact AI inputs, settings, output rankings and retrieved records.
4. Compare against a known-answer control and relevant published parallels.
5. Check predictions against photographs or squeezes (impressions of the carved text), layout and historical context.
6. Call a reading new only after checking earlier scholarship. Invite specialist review when there is a concrete, reproducible finding.

See [research protocol](PROTOCOL.md) and [reproducible corpus search](scripts/README.md). This is a research notebook, not a validated edition of any inscription.

## Sources and credit

- Assael et al., [Restoring and attributing ancient texts using deep neural networks](https://www.nature.com/articles/s41586-022-04448-z), *Nature* (2022).
- [Ithaca interactive interface](https://predictingthepast.com/ithaca) and [Predicting the Past repository](https://github.com/google-deepmind/predictingthepast).
- [I.PHI processed corpus project](https://github.com/sommerschield/iphi).
- [Packard Humanities Institute Greek Inscriptions](https://epigraphy.packhum.org/).
- [Attic Inscriptions Online](https://www.atticinscriptions.com/).
- [Krateros at the Institute for Advanced Study](https://albert.ias.edu/communities/d0bded61-66b7-4f14-aa5d-ba45d9dcf31a).

Individual editions and figures are credited on the case pages. We link to sources rather than redistributing their images or datasets. AI assisted the search, experiment design and documentation. The findings remain subject to checking by specialists.
