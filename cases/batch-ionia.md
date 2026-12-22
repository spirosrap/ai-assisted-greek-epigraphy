# Ionia: ten further uncertain records from Miletos and Priene (2026-12-22)

Ten distinct Ionic original documents (seven Milesian sacred laws/decrees and three Prienian inscriptions), not ten alternate corpus editions. No previous target in this group. The work checks specific uncertainties with the edited Greek text, parallel evidence, and published scholarship where accessible. No autopsy or novel decipherment is claimed.

Reproduction:

```sh
python3 scripts/batch_ionia.py /tmp/greek-epigraphy-corpus/iphi.json --context
```

Same 178,551-record corpus. Local searches restrict `region_sub == "Ionia"`. The script runs 31 queries, printing regexes, hit counts and IDs. It removes brackets and parentheses but preserves gaps: a match may itself be an editorial supplement. Multiple editions of one stone are not independent evidence. Search absence is conditional on the corpus, normalization and pattern; the initial searches that miss the target owing to morphology are retained, with corrected variants.

## 1. Milet VI.3 1217 — cake, ox, and the relationship of three fragments

[Edited Greek PHI 352008](https://epigraphy.packhum.org/text/352008?bookid=881&location=1874), early Classical period. Three non-joining fragments with boustrophedon writing may represent one or two texts. Fragment a includes a cake, ox and proposed imperative bringing; fragment b contains a separate partially restored injunction to bring whatever amount is wished. The apparent similarity is not evidence that the fragments join.

**Test:** the cake with injunction proximity and exact bring-as-much-as-wished searches each give only the two editions (352008/252106). The broader Ionic cake search gives five records, of which two are these editions, two are unrelated personal names (249739/249950), and [PHI 252114](https://epigraphy.packhum.org/text/252114), the Molpoi regulation at Miletos, uses a related cake term in a sacrificial provision. The cake vocabulary is independently compatible with the sacred setting.

**Outcome:** no independent matching injunction to bridge the fragments, no evidence of their arrangement or exact provenance. One target counted, not three.

## 2. Milet VI.3 1218 — half-hekte and cult attribution

[Greek PHI 352009](https://epigraphy.packhum.org/text/352009), 437/6 BCE, stoich. 23. Lines 6–7 have heavily restored Poseidon Helikonios; line 13 preserves most of a half-hekte measure without the measured substance.

**Test:** cult-name proximity gives 13 Ionic records, including the two target editions and multiple editions of later Prienian documents. The exact attribution is secure independently in [IK Priene 177, PHI 352498](https://epigraphy.packhum.org/text/352498) and 352499 dedications; [PHI 352467](https://epigraphy.packhum.org/text/352467), the sale of priesthood, has the name supplied and therefore is not independent letter evidence. The global half-hekte search finds 68 records; eight Ionic records, including both target editions. The independently preserved [IK Priene 144](https://epigraphy.packhum.org/text/352465), ca. 130 BCE, and [IK Priene 145](https://epigraphy.packhum.org/text/352466), second century BCE, specify flour/grain measure for cakes in animal sacrifice. Other local instances involve distributions or prices.

**Outcome:** worship of this divinity and half-hekte as a sacrificial cake ingredient are independently documented possibilities. No evidence establishes the measured substance here or the later clause's missing wording. The 23-column width constrains future restoration, not a reason to fill an unknown 11-letter interval arbitrarily.

## 3. Milet VI.3 1219 — technical sacrificial vocabulary

[Greek PHI 352010](https://epigraphy.packhum.org/text/352010), ca. 400 BCE, stoich. 18; LSAM 44/CGRN 39. The portions due to priests include the obscure ἀπόλοχον, l.8, and uncertain final terms for what is due from strangers, l.16. The word is preserved rather than a supplied name, but its technical interpretation is not clear.

**Test:** the literal apoloch- query returns just the two editions 252108/352010; there is no independent lexical match under that pattern. Regional giblets/kidney/tongue query returns five records, including both target editions, two editions of the Dionysos text 1222, and the independent [Milet I.7 204, PHI 252118](https://epigraphy.packhum.org/text/252118), AD 14–50, a contract for Asklepios with similar organ portions. The parallel does not have apolochon. See [Carbon's study of priestly perquisites](https://www.academia.edu/34584851/2017_Meaty_Perks_Epichoric_and_Topological_Trends) for the established interpretation of neighboring bowel/blood terminology.

**Outcome:** sacrificial vocabulary has strong local continuity, but this rare term has no independent lexical parallel in the test. The parallels do not supply the damaged foreign-sacrifice provisions. No novel translation.

## 4. Milet VI.3 1221 — meaning of the ōrē

[Greek PHI 352012](https://epigraphy.packhum.org/text/352012), ca. 300 BCE, LSAM 46. The text regulates sacrificial cuts; ōrē occurs alongside loin, and a replacement thigh may be provided. Its exact anatomical meaning is debated (tail or a related cut). The cult is Apollo; the particular epithet is not preserved securely.

**Test:** global proximity of ōrē to loin and to thigh each returns exactly two records (252111/352012), both this inscription. No independent text containing the same portion combination emerged. The later Milesian [1222 corpus comparator](https://epigraphy.packhum.org/text/352013) concerns a different cult and lists other portions. [Carbon's discussion, 2017](https://www.academia.edu/34584851/2017_Meaty_Perks_Epichoric_and_Topological_Trends) expressly treats the tail interpretation as uncertain.

**Outcome:** the target itself distinguishes ōrē and thigh in its replacement language; this provides no independent proof of an anatomical identification. We do not settle the ambiguity by assigning it a modern cut.

## 5. Milet VI.3 1222 — sacrificial cut, opening clause and procession

[Greek PHI 352013](https://epigraphy.packhum.org/text/352013), 276/5 BCE, LSAM 48/CGRN 138. At l.17–18 the existing text supplies ek- before tetmēmenon; opening l.2 differs between editions ([pasēs] vs [orgia]); the endpoint of the festival procession at l.23 is lost.

**Test:** the kotylēdona-cutting query gives three Ionic records, two target editions plus the independent [Milet I.7 204B, PHI 252118](https://epigraphy.packhum.org/text/252118), where the bare verb tetmēmenon is preserved with the same technical phrase. The global opening alternatives query returns only the two competing target editions 252112 and 352013. The festival procession query gives four records: target pair and a different Prienian priesthood in two editions (253092/352465), supporting a comparable Dionysiac procession but not its terminus.

**Outcome:** remove the unsupported ek- as a hypothesis consistent with independent local formula and space at line end. This is **already argued by Jan-Mathieu Carbon (2021)** in [Two Studies on the Epigraphy of Sacrificial Butchery](https://www.academia.edu/112698260/2021_Two_Studies_on_the_Epigraphy_of_Sacrificial_Butchery), who explicitly explains the unnecessary prefix and physical line spacing. This is a successful reproduction of a published correction, not a discovery. Opening supplement and procession endpoint unresolved.

## 6. Milet VI.3 1224 — where was the new cult decree published?

[Greek PHI 352015](https://epigraphy.packhum.org/text/352015), ca. 300–250 BCE, blocks now missing. Lines 12–16 partly restore instructions for inscribing the decree on a temple jamb along with an earlier decree about establishing an uncertain sanctuary and an oracle. Neither temple name nor cult identity is firm.

**Test:** exact regional temple-jamb phrase returns four records: the target, [Milet VI.3 1030, PHI 351821](https://epigraphy.packhum.org/text/351821) (late third century BCE), and [Milet VI.3 1040, PHI 351831](https://epigraphy.packhum.org/text/351831) (ca. 158 BCE) plus its alternate edition 252115. The second independent document is from Myus and preserves the jamb formula; the first has the word partly restored and a proposed Apollo Termintheos designation. Thirteen Ionic searches for the responsible wall-builders with architect include multiple other decrees, e.g. 252142 and 252146, demonstrating the general civic publication formula and preventing inference of a unique temple. The collection-and-five-staters query gives only the target.

**Outcome:** the independent Myus physical inscription is useful direct evidence for the restored publication formula. It does not identify the sanctuary as Apollo Termintheos; that is not a unique civic publication practice. No new temple name or deity proposed.

## 7. Milet VI.3 1225 — response to consultation on Artemis Skiris collections

[Greek PHI 352016](https://epigraphy.packhum.org/text/352016), before 234/3 BCE?, LSAM 47; [Louvre catalogue](https://collections.louvre.fr/en/ark:/53355/cl010276620). Lines 10–15 summarize the city's question about adopting the Skiridai proposal or retaining the current collection procedure; the deity's answer is lost.

**Test:** exact rare pair of cult epithets gives two records, both target editions (252113,352016). The initial and widened searches for consultation + collection mistakenly captured only the singular form, missing the plural agerseis; the corrected pattern returns the two editions. The formula introducing the divine answer likewise returns only these two Ionic records under this literal orientation. The scholarly [Inventory of Ancient Associations](https://ancientassociations.ku.dk/assoc/viewing.php?id=1045&view=resultassoc) explicitly describes the group and the two possible options but notes uncertainty about their responsibilities.

**Outcome:** no independent repetition or preserved answer. Neither a positive response to the Skiridai proposal nor its rejection can be safely inferred. The corrected morphological test illustrates why a false-negative corpus result should be debugged before interpretation.

## 8. Priene / IK 111 (older I.Priene 52) — city of origin of visiting judges

[Older Greek PHI 252904](https://epigraphy.packhum.org/text/252904), [revised Greek PHI 352432](https://epigraphy.packhum.org/text/352432), five surviving lines. The older edition tentatively read a Hy-…-pians demotic and Meniskos son of Attalos; the newer edition reads the city as Hydisos and the patronym begins Ap-. Its dating is revised to ca. 150–100 BCE.

**Test:** broad Hydis- pattern gives 31 worldwide records, including unrelated word/name stems. Exact demotic ending gives three records: the target's new edition, PHI 261198, and [Mylasa 401, PHI 261214](https://epigraphy.packhum.org/text/261214), an honorific monument which explicitly preserves the Hydiseans demotic alongside other Carian communities. The candidate patronym query returns three Ionic records, two are false proximity matches referring to entirely different individuals, and the third is the target's older restored edition. The alternative patronym shape query behaves the same way.

**Outcome:** the independent demotic demonstrates feasibility, and [Charles Crowther, *Hydisos in Caria*, 2005](https://www.cambridge.org/core/journals/anatolian-studies/article/abs/hydisos-in-caria/D5894DD16D83896D3855A6EFBAB208D2) already provided the positive textual identification and redating. We replicate the plausibility check, not the discovery. The specific father's name remains unresolved on the preserved trace.

## 9. Priene / IK 2 — birthday procession and motion of generals

[Greek PHI 352375](https://epigraphy.packhum.org/text/352375), ca. 286/5 BCE?, decree of divine honors for Lysimachos. Line 2 has partially conjectured proposal by generals; l.22 restores the procession as held on the king's birthday. Neither missing sequence is independently read from the block.

**Test:** local proposal-by-generals formula gives 17 records, including the target editions 252940/352375 and other local decrees such as [PHI 252941](https://epigraphy.packhum.org/text/252941), where the formula is preserved, and [IK Priene 47, PHI 352418](https://epigraphy.packhum.org/text/352418), where it is supplied; restricting to a king near the phrase leaves the two target editions only. Royal birthday query gives 20 worldwide records, including duplicates of major Egyptian decrees and independent Hellenistic examples such as [PHI 200307](https://epigraphy.packhum.org/text/200307), where the city decrees annual sacrifice and race on the royal birthdays. The contexts do not establish Lysimachos-specific ritual details.

**Outcome:** both restoration types are historically credible. The global royal-cult parallels suggest the ceremony, but no independent date or exact Prienian wording is recovered.

## 10. Priene / IK 3 (older I.Priene 15) — name of Lysimachos' general

[Older Greek PHI 253013](https://epigraphy.packhum.org/text/253013), later edition [PHI 352376](https://epigraphy.packhum.org/text/352376), ca. 286 BCE. Line 11 preserves the beginning Sō- of a general's name, completed tentatively as Sosthenes. The royal response also has partially restored political/geographic context.

**Test:** literal Sosthenes + general query gives only the two editions; wider So- names in genitive explicitly preceding the title again give only these editions. Eight Ionic Sosthenes-name matches without title include later personal names or patronyms, not a confirmed contemporary general. The revised dating of the documents depends on more evidence than the partially restored name; the [discussion of the royal archive by Sherwin-White](https://www.cambridge.org/core/journals/journal-of-hellenic-studies/article/abs/ancient-archives-the-edict-of-alexander-to-priene-a-reappraisal/8DB4A9D26A54979052231B150E9D1BF0) raises separate restoration and historical questions about the Pedieis/Magnesians.

**Outcome:** no independent secure identification found. A name match elsewhere in Ionia without a title and compatible date cannot establish the identity.

## Summary

10 new original targets, 31 reproducible searches, zero new accepted decipherments. The strongest source-backed check is the Milesian sacrificial-cut phrase (case 5), independently replicated but published by Carbon already. Cases 6 and 8 demonstrate temple-jamb and demotic parallels; case 2 adds independent local ritual usage of the half-hekte. The genuinely unresolved candidates stay open, and no raw count is represented as a new reading.
