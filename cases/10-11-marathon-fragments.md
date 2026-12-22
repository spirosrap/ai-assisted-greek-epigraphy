# Cases 10–11 — Two fragments of a Marathon casualty-list monument

**Status:** No name or physical join established. Two independently photographed fragments tested against the preserved list and early Attic text.

The December 2026 AIO release describes [SEG 56.431 (Astros 586)](https://www.atticinscriptions.com/inscription/SEG/56431) and [SEG 56.432 (Astros 587)](https://www.atticinscriptions.com/inscription/SEG/56432) as parts of a casualty list, possibly for the same tribe as [Axon 4.1.2](https://atticinscriptions.com/inscription/Axon/412) or another tribe. The letters alternate positions between rows in a checkerboard layout. This is an identification problem, not an assumption of a join.

Sources: Giorgia Proietti, [La memoria delle guerre persiane in età imperiale](https://www.scuoladiatene.it/images/documents/estratti%202012/Proietti.pdf), *ASAA* XC, 2012, pp. 98, 105 fig. 8a–b, includes the names of the main stele and photographs of the two fragments. Both photos were inspected at enlarged size. For the small fragments' published line-by-line transcription, see [Inschriften in Wohnhäusern 1](https://www.academia.edu/104639491/Inschriften_in_Wohnh%C3%A4usern_1), p. 637, entries 22b–c, citing Steinhauer. The underlying Steinhauer edition has not been accessed directly; the short line groups are therefore secondary transcriptions tested as hypotheses. The exact letters on both eroded edges could not independently be certified from the photographs.

## 10. Astros 586 (seven rows)

The secondary transcription gives groups `Ι / ΑΝ / ΡΙ / ΤΕ / ΦΑΓ / ΚΙ / Ο`. The photo makes the staggered layout recognizable but is too eroded to resolve all edge letters, particularly the last mark in ΦΑΓ. Test each possible set of seven consecutive names from the main stele, requiring each group to appear as a substring in its corresponding name, even without requiring a common horizontal alignment. No full match; at most three of seven rows match in this generous test. In the independent corpus, restrict Attic record date bounds to those overlapping 520–450 BCE and search the literal group `φαγ`. Only one token, σφαγει (PHI 292202), was retrieved; not a personal-name attestation. This is not proof that no such name existed, especially given uncertain traces, archaic orthography and incomplete data.

**Conclusion:** no evidence for overlapping the known sequence of names. It could belong to the lost continuation or to another stele.

## 11. Astros 587 (five rows)

Test the secondary row groups `Γ / ΘΙ / ΟΓ / Σ / Ε` against the same main stele. No full match; at most three of five rows match even without horizontal constraints. In the early Attic corpus, `θι` appears in 56 distinct tokens across 94 record/token incidences, `ογ` in 34 tokens across 78 incidences. The clusters are short/common and give numerous possible names or non-names including name-like forms with -γενες and -γειτον-; no unique reconstruction. Independent physical inspection is needed. The photo is too small and eroded for a safe new reading of its strokes.

## Reproduce

`python3 scripts/corpus_search.py data/iphi.json --case marathon`. The main-list check uses Proietti's diplomatic forms normalized for accent and case; it deliberately does NOT enforce equal horizontal offsets, so no complete match means no complete match under that stricter rule for the tested letter groups and fully preserved names. It does not test an unknown continuation or a different tribe. Apparent numerical dates in the corpus are only screening metadata.
