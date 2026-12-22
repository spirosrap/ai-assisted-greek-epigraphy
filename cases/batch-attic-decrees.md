# Attic honorary, citizenship and Assembly decrees: ten further targeted attempts (2026-12-22)

This is a second independent Attic sweep, excluding the ten earlier lease/property cases and previously studied original documents. Ten different stones (or fragment groups comprising one inscription each) are the targets. Two are honorary deme decrees, one is a tribal honorary decree, and seven are Council/Assembly decrees. The comparison corpus can contain other documents previously explored: these are not counted again. No accepted new decipherment, autopsy, or claim of novelty.

## Reproduce

```sh
python3 scripts/batch_attic_decrees.py /tmp/greek-epigraphy-corpus/iphi.json --context
```

The same 178,551-record PHI normalized corpus is searched. The script removes brackets and parentheses, preserves gap marks, matches lowercase Greek, and prints regexes, region filters, counts and matching IDs. Multiple editions of a target are never independent confirmation. A corpus result including editorial supplements is a hypothesis, not new evidence from the stone; inspect the linked edition before making any historical inference. No search has exhaustive morphological coverage.

## 1. IG II³ 1 1043 — which Macedonian kings?

[AIO translation and uncertainty](https://atticinscriptions.com/inscription/IGII31/1043), [Greek PHI 347956](https://epigraphy.packhum.org/text/347956), NM 12226, c. 260–240 BCE according to IG II³. Line 5 has the preserved construction of someone staying with/at the court of certain persons; their identity as Antigonos and Demetrios is highly speculative. Older editions date it before 301 BCE, so the restoration cannot itself settle the date.

**Test:** court formula gives 11 global records; exact named pair after kings gives four Attic records, three belonging to the target's editions (2781, 293388, 347956), and independent [PHI 2689](https://epigraphy.packhum.org/text/2689). A Samian formula, [IG XII.6 1:28, PHI 343789](https://epigraphy.packhum.org/text/343789), dates to 306–301 BCE, but the royal names there are partially restored and the full clause is not preserved. Other court formulas (2710, 290849) illustrate that naming both kings was not inherent in the construction.

**Result:** the court construction is credible but no independent 260–240 BCE evidence for this particular pair/name or alternate candidate was established. The dated earlier comparanda illustrate the danger of inferring the exact kings from the formula. No new restoration.

## 2. IG II³ 1 418 — identifying the chair of Asklepiodoros' honorary decree

[AIO](https://atticinscriptions.com/inscription/IGII31/418), [Greek PHI 347275](https://epigraphy.packhum.org/text/347275), EM 2743, ca. 340–320 BCE. Line 2 of the stoichedon-31 text preserves the end of the presiding official's name, -krates, with a gap where Euthykrates of Aphidna has been proposed. Dating to 337/6 depends on that suggestion.

**Test:** twelve Attic records match Euthykrates and Aphidna nearby; nine put the name immediately after the voting official clause. Of these, 235428/237824 are alternate editions of the target. Independent [PHI 347181](https://epigraphy.packhum.org/text/347181) and [347182](https://epigraphy.packhum.org/text/347182) are the two decrees with this presiding name dated 337/6 and already cited by AIO. The later [PHI 347217](https://epigraphy.packhum.org/text/347217), 328/7 BCE, independently names him among men receiving honors, so date inference from a name alone is unsafe. The candidate Εὐθυ- requires four letters in the preserved-name lacuna, but absence of enough demotic letters prevents uniqueness.

**Result:** reproduces the rationale for the published dating and confirms a plausible lifetime span. It is not a new identification and cannot resolve the incomplete primary text.

## 3. IG II³ 1 1036 — piety and service clause in the prytany decree

[AIO](https://www.atticinscriptions.com/inscription/IGII31/1036), [Greek PHI 347949](https://epigraphy.packhum.org/text/347949) and [Agora XV 110](https://epigraphy.packhum.org/text/230981), ca. 250–240 BCE. The uncertain restoration at the close of decree 2, following the treasurer Demagenes' management, connects pious conduct towards the gods to the civic people.

**Test:** exact verbal wording and gods/people connective each match only two records, both editions of this inscription. Broader piety language returns 167 Attic records. Near-contemporary [PHI 347933](https://epigraphy.packhum.org/text/347933), 244/3 BCE, separates piety towards the gods from love of honor toward Council and People; [347942](https://epigraphy.packhum.org/text/347942), 234/3 BCE, similarly uses the conventional distinction.

**Result:** conventional language supports the general juxtaposition but does not prove the unusually specific reconstructed verbal phrase. The exact matches are circular; no discriminant or new reading.

## 4. Euonymon SEG 57.125 — what office did the honorand hold?

[Greek edition and alternatives](https://atticinscriptions.com/inscription/AIO/2551?text_type=greek), AIO 2551, late fourth century BCE. The fragmentary honorand's name ends -kleides; line 6 could identify him as demarch or treasurer. Later lines concern proedria. A presumed Ktesikleides of Euonymon is already suggested from the Samian cleruch lists.

**Test:** broad officials/proedria search gives 22 records; recurrent-demarch formula gives eight records representing four apparent other documents, including [IG II² 1193 PHI 3408](https://epigraphy.packhum.org/text/3408) l. 23, [PHI 230251](https://epigraphy.packhum.org/text/230251), and PHI 3402/3409. They show the demarch calling an honorand to privileged seating. The alternatives τὸν δήμαρχον and τὸν ταμίαν have 11 and 9 letters respectively in the proposed supplement, but the precise width of the break is not established from the published text. Twelve global matches for -kleid- near Euonymon include the cleruch, [PHI 254297](https://epigraphy.packhum.org/text/254297), and non-candidate names adjacent to the demotic; the name cannot be chosen by the raw count.

**Result:** the proedria clause concerns the demarch administering a previously granted privilege, which does not imply he is also its recipient; both proposed offices remain viable. The independent exact recurrent-demarch phrase supports the later clause, not the earlier title. No new letters.

## 5. Ikarion SEG 22.117 — Neaios or Tolmaios, and the crop clause

[Greek edition and alternatives](https://atticinscriptions.com/inscription/AIO/2550?text_type=greek), AIO 2550, EM 13319, ca. 350–325 BCE, [older Greek PHI 291908](https://epigraphy.packhum.org/text/291908). Line 1 ends in -aios and -igenous; alternative honorand names include Neaios and Tolmaios, and patronyms Sosigenes/Chairigenes. Line 3's damaged text may mention a revel (komos) in connection with good crops.

**Test:** six Attic records match these names near Ikarion: the target with supplied Sosigenes (291908), [PHI 3844](https://epigraphy.packhum.org/text/3844) Neaios of Ikarion in the naval records, [PHI 4912](https://epigraphy.packhum.org/text/4912) Archestrate daughter of Tolmaios, 2547/237830 Agasias son of Chairigenes of Ikarion (same decree), and a false match involving an archon name (3738). All plausible prior names identified in commentary thus remain viable; the corpus does not connect either patronym to either honorand. Global crop/revel proximity results are just two false matches, PHI 4339 (personal-name list) and 5028 (place/chorus name in a Roman property text). The target's distorted k-m- spelling is not captured by this search.

**Result:** independent name evidence confirms ambiguity, and the proposed ritual/crop relationship lacks an independent exact parallel in this test. This is a failed discrimination rather than a new suggestion.

## 6. Sounion IG I³ 8 — harbour dues or a different -ikon?

[AIO commentary](https://www.atticinscriptions.com/inscription/IGI3/8), [Greek PHI 8](https://epigraphy.packhum.org/text/8), EM 4215, ca. 460–450 BCE. Line 6 retains -ikon; ἐπιβατικόν (a fee perhaps for marines) is a very uncertain supplement. The nearby harbour and cargo-fee provisions motivate the semantic hypothesis.

**Test:** literal epibatik- query gives only the target and [IG I³ 133, PHI 136](https://epigraphy.packhum.org/text/136), post 434/3 BCE, on shipmasters/merchants and sacred revenues. Its l. 7 is partly supplemented, but l. 20 independently preserves the distinctive stem nearly in full and its surrounding language concerns collection of money. A second query tests the obscure exagisis word at ll. 22–24: 11 global results, ten other records being lexical relatives (mostly precious metal or condemned persons), not the noun itself.

**Result:** the later independently preserved term in a closely analogous maritime/sacred-financial decree is a concrete reason to retain the proposed word for testing, but it neither establishes the lost letters nor its precise function as a marine fee. The exagisis noun remains unsupported by an independent match.

## 7. Halikyai IG I³ 12 — was the ally Elymian?

[AIO](https://atticinscriptions.com/inscription/IGI3/12), [Greek PHI 12](https://epigraphy.packhum.org/text/12), EM 6806a, ca. 418/7–416/5 BCE in AIO (older PHI date ca. 433/2). The supplement after ἐλ- identifies the Halikyaians as Elymians, an ethnic assignment which is disputed, and the relation to the treaty with Egesta on the same stele is uncertain.

**Test:** broad ethnicon search is noisy (105 records). The exact locality prefix gives two global hits, both editions of the same target (12, 291324); the alternate edition 291324 omits the Elymian supplement and has a differently reconstructed treaty formulation. Combining locality and ethnic prefix returns only the edition with the supplement; the alliance-and-existing-terms phrase also returns only 12. This is direct evidence that treating the modern completion as attestation would be circular.

**Result:** the corpus does not give an independent ethnic identification or exact treaty terms. Reject using the supplemented match as proof of the ethnic attribution; no new name or treaty terms.

## 8. IG II³ 1 962 — reconstructing the missing citizenship decree transition

[AIO](https://atticinscriptions.com/inscription/IGII31/962), [Greek PHI 2936](https://inscriptions.packhum.org/text/2936) and later edition PHI 347875, 286–262 BCE. This fragment group has unknown lines missing after the first assembly's presiding-official clause and before the praise/citizenship formula.

**Test:** 43 Attic records contain the same presiding-official opening. Three also have a vote/agenda formulation followed shortly by Athenian citizenship language: 2756 and 233016/347781. The latter two represent the same grant to Philokles of Sidon c. 286 BCE. Its formula proceeds to conducting business, presenting the Council recommendation, praising the honorand and crowning him before granting citizenship. Six records match the later vote-to-scrutiny wording; these reduce to the target plus two other inscriptions across alternate editions (2865/347766; 3022/347887).

**Result:** two independently comparable transitions suggest the plausible **order of clauses**, including a motion and praise/crown before citizenship. This is only an outline of missing content, not a supplement; award amounts, exact formula, line count and honorand name remain indeterminate.

## 9. IG II² 400 — meaning of the established grain price

[AIO](https://www.atticinscriptions.com/inscription/IGII2/400), [Greek PHI 2618](https://inscriptions.packhum.org/text/2618), EM 7199, ca. 320–319 BCE. In ll. 7–8 the promised grain price is the established price, which may refer to a market price or a publicly set price; the editor flags the ambiguity.

**Test:** exact phrase returns two records globally: target and [SEG 43.21 PHI 229768](https://epigraphy.packhum.org/text/229768), 302/1 BCE. The latter is a restoration of [IG II² 499, PHI 2717](https://epigraphy.packhum.org/text/2717), whose alternate restoration supplies a price described as being good/favorable. The broader grain/price proximity query finds 2717 only. Both alternatives depend upon the same small trace in that second inscription.

**Result:** no independently preserved occurrence of the exact price phrase with a clearly specified price-setting mechanism. The grain context fits either market or administrative interpretation; the apparent exact parallel is another editor's hypothesis. No new reading or resolution.

## 10. Akamantis SEG 23.78 — chronology of dual tribal decrees

[AIO commentary and competing archon restorations](https://www.atticinscriptions.com/inscription/SEG/2378); [Greek PHI 230818](https://epigraphy.packhum.org/text/230818), older edition. One decree mentions Nikophemos 361/0 BCE; the other honors an ephebic supervisor Autolykos. Line 13 might name Ktesikles in 334/3 or an earlier archon, and l. 25 may refer to the older decree under Molon or Ktesikles. AIO explicitly leaves chronology open.

**Test:** three records match the specific same-stele/ephebic-Molon formula; all are duplicate editions of the target (230818, 237510, 291975). Forty-nine Attic records match broader ephebic-supervisor or ephebes-care wording. The apparent early date 361/0 in the returned corpus is assigned to these same target editions; decisive early independent testimony cannot be inferred from them. The many later records are useful evidence of the institution's vocabulary, not dates for its origin. A third-century or Roman instance, for example PHI 290769, cannot date the earlier decree. The broken final sigma can fit both names in genitive; estimates of missing line length need a physical edition/photograph rather than corpus string lengths.

**Result:** the specific match is circular, and the broader query cannot validate an anomalously early supervisor. This independently exposes why the corpus metadata must not resolve the disputed chronology. No new dating.

## Summary

10 new distinct original targets tested, no accepted new reading or claimed discovery. Most promising substantive comparanda are the independent Sounion maritime/sacred finance description with epibatikon (case 6), the exact recurrent-demarch formula in Eleusis (case 4, supporting only the seating clause), and the parallel citizenship transitions (case 8, constraining the order but not the letters). Several cases illustrate a recurring methodological warning: multiple corpus editions can give a false impression of independent evidence. The written record distinguishes this from genuine primary comparison.
