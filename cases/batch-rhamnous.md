# Rhamnous: twelve constrained reading attempts (22 December 2026)

These are 12 distinct inscriptions, not 12 discoveries. The exercise tests specific uncertainties in published editions against comparative epigraphic language, local names, chronology, grammar and available letter counts. It does not propose new editions or claim to have inspected stones or photographs. Most readings remain unresolved. AIO's [April 2, 2026 publication list](https://www.atticinscriptions.com/browse/bypublicationdate/2026-4-2/) is the starting point; each item links to the individual edition/Greek transcription and, where identified, a PHI comparator.

## Method

Reproduce the lexical searches using `python3 scripts/batch_rhamnous.py /path/to/iphi.json`. The working input is the 178,551-record I.PHI normalized dataset; the corpus is not distributed here. The script reports hits by PHI ID and short matched context. Counts are counts of database records, **not** distinct stones: older editions frequently duplicate inscriptions. Searches are bounded regexes, not exhaustive morphological searches. The bracket-excluded mode suppresses bracketed/parenthesized passages, but the normalized database is not a diplomatic image transcription; absence of brackets does not guarantee secure surviving letters. Restored-inclusive matches and restored comparators are explicitly marked as weak evidence. A zero result is therefore not a proof of absence. Each item below is a distinct test of an unresolved reading, date, identity or restoration.

## 1. I Rhamnous 6 — Kleochares' title and Kineas

[AIO Greek](https://atticinscriptions.com/inscription/IRhamn/6?text_type=greek) · [PHI 308992](https://epigraphy.packhum.org/text/308992), 263/2 BC.

After the name and patronymic of Kleochares, compare a deme official (δήμαρχος, eight letters) with an ambassador (πρέσβυς, seven). Both words fit the variable-length reconstruction. No independent Attic bracket-excluded matches were found for the queried title/election/demotai combinations; civic sacrifice and distribution context favor the demarch as in the edition, but are not dispositive. For partially supplied Κινέα[ς], five bracket-excluded Attic records include duplicates and unrelated names; the dated expanded search finds a near-contemporary Kineas son of Alketas, an Egyptian games victor in 267 BC ([PHI 223534](https://epigraphy.packhum.org/text/223534)), but his Thessalian affiliation does not establish identity with a Piraeus official. **Outcome:** neither title nor identification can be securely improved.

## 2. I Rhamnous 16 — unnamed son of Lysitheos

[AIO Greek](https://atticinscriptions.com/inscription/IRhamn/16?text_type=greek) · [PHI 309003](https://epigraphy.packhum.org/text/309003), approximately 260–230 BC.

The proposer ends in `…ης Λυσιθέου Ῥαμν…`. Eleven bracket-excluded patronymic records include two editions of this stone; other named candidates have incompatible demotics (e.g. Theodoros of Trikorynthos) or chronology. The local Lysitheos son of Diokles, on the commission of 235/4 BC ([PHI 309004](https://epigraphy.packhum.org/text/309004)), is a plausible family connection but supplies no son's name; the [Athenian Onomasticon](https://athnames.org/L-O.html) lists the two Rhamnous records separately. **Outcome:** no secure restoration; geographical and name evidence narrow candidate identities, not kinship.

## 3. I Rhamnous 2 — appointment formula / Asklepiades' title

[AIO Greek](https://atticinscriptions.com/inscription/IRhamn/2?text_type=greek), approximately 260–255 BC.

The appointment clause retains Apollonios, traces of κα[τασταθείς] and Asklepiades' name; the actual official title is lost. The broad appointment/guarding query yields [IG II² 469, PHI 2687](https://epigraphy.packhum.org/text/2687) (306/5 BC), with partially restored appointment wording and guarding Euripos. The fort-guard stem query yields 21 Attic records, including I Rhamnous 17 ([PHI 309004](https://epigraphy.packhum.org/text/309004)), where a king appoints officers responsible for fort and inhabitants. The narrower superintendent/fort query found no bracket-excluded hit. **Outcome:** appointment to a military responsibility is consistent with the lexical evidence; no recovered title or second crown.

## 4. I Rhamnous 423 — what the pirates did

[AIO Greek](https://atticinscriptions.com/inscription/IRhamn/423?text_type=greek), SEG 48.115, 41.63, 70.52, approximately 74/3–63 BC.

The disrupted clause includes `διὰ τὰς γε[…]` and `ὑπὸ τῶν πειρατῶν`; test an attack noun in the accusative plural: ἐφόδους, καταδρομάς, ἐπιδρομάς (7, 10, 9 letters). The exact broad γενομεν… pirate phrase returns no corpus hit. A pirate/attack stem proximity search returns two comparators: an incursion with restored ἔφοδον ([PHI 75681](https://epigraphy.packhum.org/text/75681), late second century BC) and Delian plunder with partially restored καταδρομῆς ([PHI 215561](https://epigraphy.packhum.org/text/215561), third century BC). Both lexical families are historically and grammatically plausible, but the gap has no established width in this test; neither comparator is secure enough to select a reading. Separately, the petition-to-council formula matches 16 Attic records, including singular petition in 52/1 BC ([PHI 3266](https://epigraphy.packhum.org/text/3266)), already noted by the editor. **Outcome:** testable lexical shortlist, not a decipherment.

## 5. I Rhamnous 418 — unidentified Trikorynthian commissioner

[AIO Greek](https://atticinscriptions.com/inscription/IRhamn/418?text_type=greek), SEG 51.115, possibly before 229 BC.

Attempt to identify the missing commissioner immediately before the surviving end of the Trikorynthian demotic. Query for Demokratēs of Rhamnous gives no independent exact match; the Kleoboulos/Eitea query produces two editions of one later funerary record ([PHI 309279](https://epigraphy.packhum.org/text/309279), I Rhamnous 289). A local commission record ([PHI 294364](https://epigraphy.packhum.org/text/294364), PAE 1984 A, ca. 225 BC per dataset) has another Trikorynthian among Eitea and Rhamnous names, but his name is also incomplete. Sixty-five bracket-excluded Attic demotic hits cannot bridge this missing identity. **Outcome:** a plausible related institutional context, no identification or new reading. PHI 294364 was inspected through normalized corpus text rather than a live edition/photo.

## 6. I Rhamnous 54 — who invited the honorands to sacrifice?

[AIO](https://www.atticinscriptions.com/inscription/IRhamn/54) · [PHI 309041](https://epigraphy.packhum.org/text/309041), approximately 225–175 BC.

The issuing body is uncertain; the invitation clause contains the spelling καλῖν. The invitation/sacrifice query finds three records, two of this same stone. The independent example [I Rhamnous 59, PHI 309046](https://epigraphy.packhum.org/text/309046) is a local association for Sarapis and Isis (ca. 220–210 BC), showing that invitation to sacrifices can be issued by a non-deme body. A Nemesis/priest/sacrifice query also finds five records, including duplicate editions of the garrison-related I Rhamnous 31. **Outcome:** the invitation wording does not by itself distinguish deme, soldiers or another association; the particular spelling has no independent counterpart in this search.

## 7. I Rhamnous 56 — commander and eager-service formula

[AIO](https://www.atticinscriptions.com/inscription/IRhamn/56) · [PHI 309043](https://epigraphy.packhum.org/text/309043), late third–early second century BC.

The proposed phrase `[πρόθυμοι] ὄντες δια…` was tested against conventional service formulae. No bracket-excluded hit for the full phrase; only the target in an expanded restored-inclusive query, and one broader Attic comparator ([PHI 293763](https://epigraphy.packhum.org/text/293763), ca. 410 BC) in a differently inflected clause. Five cross-corpus commander/soldier hits include three editions of the target plus Delphi's ca. 208 BC commanders Menodoros and Athenodoros ([PHI 240263](https://epigraphy.packhum.org/text/240263), [PHI 240265](https://epigraphy.packhum.org/text/240265)). **Outcome:** institutional vocabulary is independently attested, but the specific phrase, campaign and unit are not recovered.

## 8. I Rhamnous 14 — was Diomedes' demotic repeated?

[AIO](https://www.atticinscriptions.com/inscription/IRhamn/14) · [PHI 309001](https://epigraphy.packhum.org/text/309001), 301/0 BC per revised chronology.

At the end of line 8 Diomedes son of Diodoros is named; an uncertain following line may repeat the demotic Pteleasios. Exact restored-inclusive three-name query returns two editions of the same text, not an independent person. The first eight lines of the printed reconstruction count approximately 33,32,33,33,32,30,29,30 letters (not measured stone widths). The reconstructed following line without demotic has 30 letters; insertion of Pteleasios plus the whole crown formula raises it to 40. But a version with demotic and crown formula continued onto next line has 32 letters before the break. **Outcome:** the expanded one-line reconstruction is unattractive; a repeated demotic with a line break remains viable, so the apparent length pressure does not decide the question.

## 9. I Rhamnous 405 — Onesimides or Aisimides?

[AIO Greek](https://atticinscriptions.com/inscription/IRhamn/405?text_type=greek), ca. 267 BC uncertain.

The patronymic admits alternatives Ὀνησιμίδου / Αἰσιμίδου. Ten bracket-excluded Attic name hits include three editions of one local Rhamnous text (I Rhamnous 167, [PHI 309156](https://epigraphy.packhum.org/text/309156), after 229 BC); all local evidence favors Onesimides, whereas Aisimides occurs outside this locality. The Kephisokleides/Sostratos proximity query also finds three editions of I Rhamnous 13 plus an earlier councillor record. **Outcome:** supports the editor's local-name preference for Onesimides, but the later occurrence may be another generation; it does not establish identity or a physical fragment join.

## 10. I Rhamnous 5 — sent from or departing Eretria?

[AIO](https://www.atticinscriptions.com/inscription/IRhamn/5) · [PHI 308991](https://epigraphy.packhum.org/text/308991), approximately 267 BC uncertain.

After Eretria the verb preserves a prefix and may be ἀποσταλείς or ἀποδημήσας. Both are ten letters, so simple line-length estimation gives no preference. Two searches with Eretria/place-of-origin before the competing stems return only this target. Delphi's commander text ([PHI 240263](https://epigraphy.packhum.org/text/240263), ca. 208 BC) does independently use military dispatch idiom, while Rhamnous 17 ([PHI 309004](https://epigraphy.packhum.org/text/309004)) links the local command with Eretria. **Outcome:** dispatch is plausible in context; neither grammar nor the corpus establishes the lost verb.

## 11. I Rhamnous 408 — which archon Kimon?

[AIO 3531 Greek](https://www.atticinscriptions.com/inscription/AIO/3531?text_type=greek), SEG 50.160/51.109; 288/7 or 236/5 BC.

The alternatives hinge on the heading and the provisioning vocabulary σιταρχίας. Only two bracket-excluded Attic sitarchia records were recovered, both editions of the same 285–280 BC text ([PHI 347841](https://epigraphy.packhum.org/text/347841)); this is already cited by the editor. A restored-inclusive initial θεοί search in Rhamnous finds 11 records, including the partly supplied heading of I Rhamnous 48 ([PHI 309035](https://epigraphy.packhum.org/text/309035), later third-century date) and a later local example ([PHI 309048](https://epigraphy.packhum.org/text/309048), 106/5 BC, corpus text only). **Outcome:** the early provisioning parallel is meaningful but one instance; the heading is not demonstrably exclusive to the early date. No secure choice of archon.

## 12. I Rhamnous 52 — conventional support phrase or over-restoration?

[AIO](https://www.atticinscriptions.com/inscription/IRhamn/52) · [PHI 309039](https://epigraphy.packhum.org/text/309039), SEG 49.152, approximately 225–205 BC.

Test the incomplete phrase about acting on every occasion and those requiring help. The exact stem proximity queries for παντὶ καιρῶι and δεομένοις or disposition language find only this target. I Rhamnous 59 ([PHI 309046](https://epigraphy.packhum.org/text/309046)) uses a related combination of public/private good disposition and usefulness when someone calls on the honorand. That is a semantic parallel with its own restorations, not an exact matching lacuna. **Outcome:** supports the general honorific meaning without supplying the wording or determining the issuing body.

## Bottom line

12 distinct stones tested, zero verified new readings. The strongest checkable results: the paired attack nouns for 423 point to actual ancient diction; the sacrifice-invitation parallel for 54 rules out treating that formula alone as specific to a deme; the line-length test for 14 shows why the extra demotic cannot simply be ruled out; the invocation search for 408 cautions against making a typical heading an exclusive chronological diagnostic. These are reviewable constraints on proposed restorations, not discoveries of previously unrecognized letters. Images, surface geometry, fuller editions and independent specialist examination would be required to elevate a candidate.
