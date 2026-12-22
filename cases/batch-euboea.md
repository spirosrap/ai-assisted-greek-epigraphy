# Euboea: ten new Eretrian readings and identification tests (2026-12-22)

Ten distinct Eretrian original documents (eight decrees, one military/name register, one contract). Their preserved letters, historical interpretations or identity remain uncertain. We tested these against other regional/global inscriptions and against the primary edition's reasoning. No new accepted reading is claimed.

Reproduce with:

```sh
python3 scripts/batch_euboea.py /tmp/greek-epigraphy-corpus/iphi.json --context
```

This uses the same normalized PHI snapshot (178,551 records); regional restriction is `region_sub == "Euboia"`, not the much broader Aegean classification. Brackets/parentheses alone are removed, so tentative modern supplements are retrieved alongside genuine text. Exact searches cannot demonstrate exhaustive absence. IDs refer to editions, not necessarily different stones. The primary book is Denis Knoepfler, *Eretria XI: Décrets érétriens de proxénie et de citoyenneté* ([open PDF](https://www.esag.swiss/wp-content/uploads/2021/02/Eretria_XI.pdf)). All source links following refer to ancient edited text or scholarly commentary. The script records 24 queries.

## 1. Eretria XI 54.3 / SEG 51.1108 — monetary denomination of a gold crown

[Greek edition PHI 309394](https://epigraphy.packhum.org/text/309394), c. 330–320 BCE. Lines 4–6 have conjectured distributive wording for multiple honorands and a putative crown valued at 500 Alexandrian drachmas. The number begins with preserved pent-, and Alexandreianōn is supplied.

**Test:** literal global search for 500 Alexander drachmas gives just the target. Local crown-and-500 query and local currency/drachma query likewise yield only 309394. Thus using the phrase as proof that local officials routinely called this denomination Alexandrian would be circular. The hypothesis is chronologically possible near Alexander's time, but the dating itself is uncertain and not an independent guarantee.

**Outcome:** no independent local denomination parallel under these patterns; the currency supplement and exact amount allocation remain unconfirmed.

## 2. Eretria XI 64.4 / SEG 51.1103 cf. — Mnesimachos or a different -esimachos?

[Greek PHI 309395](https://epigraphy.packhum.org/text/309395); [primary edition p.64](https://www.esag.swiss/wp-content/uploads/2021/02/Eretria_XI.pdf#page=65). c. 330 BCE. Lines 2–3 preserve the latter part of an honorand's name, -ēsimachon. Mnesimachos is a conjecture; the upper fragment is now lost and its letters are known through older documentation.

**Test:** six Euboean records have the relevant stem ending, including other names such as Hegesimachos (80822) and Iesimachos (80826). Four match the narrower candidate list, including an explicitly secure Mnesimachos as father of Apellas of Klazomenai in [IG XII.9 208, PHI 80789](https://epigraphy.packhum.org/text/80789), c. 300–250 BCE. A second Eretrian document 80808 preserves a Mnesimachos patronym and proxeny context. Chalcis PHI 81539 is later. The prefixed mn- takes two letters; alternative longer or shorter stems require estimating the lost interval, and no exact line width was reconstructed.

**Outcome:** exact independent local proxeny context makes the proposed name plausible; no linkage of the earlier honorand to the later father of Apellas is established. The identity remains open.

## 3. Eretria XI 118.6 / SEG 51.1110 — Histiaian benefactors?

[Greek PHI 309398](https://epigraphy.packhum.org/text/309398), [primary edition pp.118–121](https://www.esag.swiss/wp-content/uploads/2021/02/Eretria_XI.pdf#page=119). Late fourth century BCE. Line 2 preserves part of a plural ethnic; Histiaieis is supplied. The editor discusses the political and federal relationships of the two cities and cautions on the stone's damaged edges.

**Test:** the local suffix -iaieis gives three results: target 309398, 80830 in a name register, and [PHI 80788](https://epigraphy.packhum.org/text/80788) (294–288 BCE) explicitly contrasting calendar practices of Chalcis, Histiaia and Eretria. No independent search hit matches Histiaians as benefactors in the same formula. The relationship is historically possible but the edition itself already marshals stronger historical arguments.

**Outcome:** the local ethnic spelling is securely independently attested; this does not identify these honorands. No new ethnicity or letters established.

## 4. Eretria XI 127.8 / IG XII.9 217+229 — Kratesikles, Ktesikles, or another name; from Messene?

[Greek PHI 309402](https://epigraphy.packhum.org/text/309402) and [older Greek PHI 80798](https://epigraphy.packhum.org/text/80798), early third century BCE. Lines 2 and 9 have damaged personal name but Chartion's patronym preserved. The older edition supplies Ktesikles, the newer Kratesikles. The ethnic is unknown on the stone.

**Test:** exact name-patronym search gives only the target. Chartion alone and a spelling/space variant search yield precisely two records, both editions of the same target. These must not be treated as two people. The [primary edition p.132 and n.158](https://www.esag.swiss/wp-content/uploads/2021/02/Eretria_XI.pdf#page=133) in fact identifies an independent Chartion in a third-century priest list from the agora of Messene, SEG XXIII 210, and observes that Messenios fits the nine-character ethnic lacuna. It also admits Thalesikles as a possible name. That independent inscription was not located by our PHI query, so the zero independent matches are a coverage limitation, not an argument against the published inference.

**Outcome:** the editor's rare-patronym and width reasoning is stronger than the corpus alone. We reproduce the conflicting name restorations and identify the precise source missing from the corpus search. No new Messene identification is claimed.

## 5. Eretria XI 134.9 / SEG 51.1112 — Drakon and the proposer's deme

[Greek PHI 309403](https://epigraphy.packhum.org/text/309403), [primary edition pp.134–135](https://www.esag.swiss/wp-content/uploads/2021/02/Eretria_XI.pdf#page=135), ca. 300 BCE. New fragment l.1 has partly preserved demotic ending -lēthen and Delta-Rho-Alpha of the honorand's name. The editor considers Aigale (among several alternative demes) and Drakon, explicitly noting other personal names beginning Dra- and a possible Koan Macedonian officer.

**Test:** exact Euboean Drakon nominative/genitive matches two records, the target and [IG XII.9 1255, PHI 81846](https://epigraphy.packhum.org/text/81846), Drakon son of Kriton from Karystos. The edition explicitly flags the latter as a possible forgery; it must not be treated as secure independent name evidence. The -lethen local demotic query gives five records. Three independent records use Aigale-type forms, including [IG XII.9 191, PHI 80772](https://epigraphy.packhum.org/text/80772); 80794 has an uncertain/stem-different form. A narrower alternative-demotic query gives four records, three non-target, but abbreviations and differing spellings create false negatives. The name query does not test all Dra- derivatives, so cannot assign relative likelihood.

**Outcome:** Aigale is a credible established local deme, but the remaining ending matches other possible local names. The only other exact regional Drakon hit is insecure as evidence because of the forgery warning; no independent secure regional identity emerged. No new proposer or honorand.

## 6. Eretria XI 323.19 / IG XII.9 238 — son of Dioskourides

[Greek PHI 309413](https://epigraphy.packhum.org/text/309413), ca. 250–150 BCE, stone lost. Line 5 has a final nu of the honorand's accusative name and patronym Dioskouridou; his name and ethnic are missing.

**Test:** narrow adjacent nominative/accusative ending plus Dioskouridou in Euboea yields two records: target and PHI 81613, Eucheiros son of Dioskourides. The worldwide exact patronym occurs in 247 records; the narrow local result is not a frequency proof. Eucheiros' accusative Eucheiron would fit the preserved final nu, but the other record's chronology/ethnicity are not established here and the stone's lost length is unknown. 81613 was inspected as corpus text; independent online page was unavailable at lookup.

**Outcome:** Eucheiros is a weak *candidate name to reject or check*, not an asserted new reading or historical identity. The patronym is too common, especially given the lost ethnic and possible non-Euboean origin.

## 7. Eretria XI 312.17 / SEG 51.1118 — the thousand medimnoi were wheat?

[Greek PHI 309411](https://epigraphy.packhum.org/text/309411?bookid=773&location=1819), ca. 250–200 BCE. Line 2 preserves a quantity of one thousand medimnoi; both the commodity wheat and verb of conveyance are supplied.

**Test:** 19 global records match a thousand medimnoi in either word order (including some numerical false positives). Four have wheat nearby: 309411 (target), 252154/351814 (two editions of the same Mylasa-related decree), and [Iasos 93, PHI 258950](https://epigraphy.packhum.org/text/258950), 195/190 BCE. The latter securely records annual carriage of 1,000 Attic medimnoi of wheat for the city, in the letter of Laodike. In the Mylasa-related formula grain is imported; the precise verb differs from the target conjecture.

**Outcome:** the Iasos comparison is unusually close in commodity, quantity and civic import context, providing a reason to retain wheat as a testable candidate. A medimnos measures other dry goods too and no letters of the conjectured commodity survive, so the comparison does not uniquely resolve it.

## 8. Eretria XI 123.7 / SEG 51.1111 — unknown honorand with -tides ending

[Greek PHI 309401](https://epigraphy.packhum.org/text/309401), [primary edition p.123](https://www.esag.swiss/wp-content/uploads/2021/02/Eretria_XI.pdf#page=124), early third century BCE. The decree's proposer Epiteles son of Leophorbides is partially restored, but the honorand has a damaged personal name ending -tides and an uncertain patronym. The source estimates roughly 33 stoichedon positions and describes faint possible traces inside a crown.

**Test:** the global exact proposer-name/patronym proximity gives two records: target and [Delphi BCH 63 (1939) 147[2], PHI 237999](https://epigraphy.packhum.org/text/237999), an independent proxeny grant to Epiteles son of Leophorbides of Eretria. This Delphi stone was an earlier batch's target on a **different** question (archon/board); it is not counted again. The [primary edition p.125](https://www.esag.swiss/wp-content/uploads/2021/02/Eretria_XI.pdf#page=126) already uses this identification, so we deliberately do not claim discovery. A restrictive local query using the preserved -tides and tentative G---eou patronym pattern returns no records.

**Outcome:** independently reproduced known proposer identification; the actual honorand remains unidentified. No new candidate meeting these particular trace constraints emerged.

## 9. IG XII.9 241 — which district did Kleon son of Kleochares belong to?

[Greek PHI 80822](https://epigraphy.packhum.org/text/80822), late fourth century BCE. At l.68 (Wallace's l.94), the editor restores Aphareuthen after Kleon son of Kleochares. William Wallace's independent squeeze-based study [*The Demes of Eretria*, p.122 n.16](https://www.ascsa.edu.gr/uploads/media/hesperia/146955.pdf#page=9) argues for Tamynai instead and a different grouping of military districts.

**Test:** the reciprocal father/son name-pair query finds two local documents, target 80822 and [IG XII.9 249, PHI 80830](https://epigraphy.packhum.org/text/80830): face B l.260 records Kleochares son of Kleon under the clear Tamynai heading at l.241. This is precisely Wallace's already published proposed family connection. A separate proximity query finds the target's restored Aphareuthen and [IG XII.9 246, PHI 80827](https://epigraphy.packhum.org/text/80827) where another man, Amphias son of Kleochares, is listed under an Aphareuthen demotic. This is a different individual, not proof of the target's family. It illustrates competing family-name associations and why the district and chronology arguments matter more than a bare name.

**Outcome:** reproduced Wallace's concrete father/son comparison and verified the actual district heading instead of relying on proximity alone. The neighboring Tamynai and other district entries support testing his restoration, but neither descent nor the exact lost demotic is proved. New discovery not claimed.

## 10. IG XII.9 191 — all citizens or officials swore the oath?

[Greek PHI 80772](https://epigraphy.packhum.org/text/80772), late fourth century BCE. The draining contract of Chairephanes, face A ll.42–43, has traditionally been restored as all the citizens (politās pantās) swearing. [Wallace, *Demes*, p.125](https://www.ascsa.edu.gr/uploads/media/hesperia/146955.pdf#page=11) objects that this is one letter too long based on squeeze/layout and that the surviving membership register seems too small for the whole citizen body, preferring an officials-style supplement.

**Test:** local oath/proposed names query and simple noun+all query both return only the target. Global oath search gives two records: target and [IMT Skam/NebTäler 389, PHI 287869](https://epigraphy.packhum.org/text/287869), Skepsis, 311/310 BCE, whose ll.43–45 independently include the all-citizens wording in an oath to an externally transmitted peace arrangement. The verb there is partly supplemented but the citizen and all designations are present. Politās (seven letters) versus archous (six) is consistent with Wallace's one-letter complaint; the source's measured width is stronger than corpus string length. The surviving text's arrangement also references annual oaths by ephebes, which does not by itself determine the scope of the initial oath.

**Outcome:** the contemporary Skepsis civic oath proves the construction is plausible in treaty/contract contexts but cannot overcome the explicit physical constraint or define who signed in Eretria. Wallace's alternative remains credible, and no new restoration is asserted.

## Summary

10 new distinct original targets attempted. Concrete independent leads are the rare wheat-and-exact-quantity comparison (case 7) and the contemporary all-citizens oath (case 10), both limited by lost letters and/or layout. The known independent Epiteles identification and Wallace's reciprocal-name/district reconstruction were replicated, not discovered. Cases 4 and 8 are especially instructive about why corpus absence cannot replace a current source search and why already published solutions must be attributed.

No provisionally guessed name has been promoted to a decipherment, and no new claim of originality is made.
