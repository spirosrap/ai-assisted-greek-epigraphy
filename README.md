# AI-assisted Greek epigraphy

An independent exploratory research log by Spiros Raptis, using AI to investigate ancient Greek inscriptions. The aim is to find plausible new readings or overlooked connections between inscriptions, and test them against surviving letters, photographs and scholarly editions.

## Why this is interesting

Thousands of years ago, people carved laws, financial agreements, prayers and ordinary records into stone. Many of those inscriptions survive only in fragments. A missing word can change our understanding of a whole document. Can AI help us find the missing pieces of this historical puzzle?

We are experimenting with **Ithaca**, Google DeepMind's model for restoring, dating and attributing ancient Greek inscriptions. It can also retrieve similar inscriptions from a corpus. These are different tasks: a plausible prediction is not necessarily correct, and finding a documented parallel can be more informative than generating text.

## Current status — 22 December 2026

**Exploratory. No new epigraphic reading or historical discovery is claimed.**

| Case | What we tested | Outcome |
|---|---|---|
| [Thessaloniki–Delos diplomatic inscription](cases/01-thessaloniki-delos.md) | Hide a known city name | Generative restoration missed the known word; retrieval found the exact source. |
| [AIO 3709: a damaged agricultural lease](cases/02-aio-3709.md) | Examine an unresolved potential month name, compare readings and test a known rental clause | No month in the two exploratory restoration lists; the control also missed its known month but retrieved the source. Published photograph inspected, letter not independently resolved. |
| [SEG 70.39: honorand Medon?](cases/03-medon.md) | Search for repeated names and inscription layout across 178,551 corpus records | Two broader formula parallels found; neither resolves the name or exact formula. |
| [AIUK 4.7 no. 4: possible imperial letter](cases/04-imperial-letter.md) | Test chronological distribution of proposed proclamation language | 54 exact-form records; no securely dated late-antique match located. Supports editorial caution, not a new reading. |
| [Agora XVI 340: Severan decree](cases/05-severan-exegete.md) | Search for civic decisions following the advice of a Pythian interpreter | One independent Delphic comparandum, in two editions; no decision between competing restorations. |
| [Delphic Dodekais, four inscription cases](cases/06-09-dodekais.md) | Test three personal identifications and one disputed ritual word | Same-year councillor candidate for Dionysodoros; possible family links; one lexical comparison reinforces existing emendation. No identification established. |
| [Two Marathon-list fragments](cases/10-11-marathon-fragments.md) | Photograph and letter-group comparison against the known names | Neither matches the full preserved sequence. The letters do not determine new names. |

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
