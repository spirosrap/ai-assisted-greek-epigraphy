# Attic leases, deme and property records: ten targeted attempts (2026-12-22)

Ten different original inscriptions, not ten copies of a corpus record. Each has an actual disputed reading, restoration, identification or interpretation. These are exploratory AI-assisted comparisons of editions, not new autopsies or accepted restorations. No claim of novelty or decipherment is made. The best outputs are a few specific independently attestable comparanda; the remaining tests are inconclusive.

## Reproduction

Run from the repository root:

```sh
python3 scripts/batch_attic_leases.py /tmp/greek-epigraphy-corpus/iphi.json --context
```

The local corpus contained 178,551 I.PHI records. The script removes brackets/parentheses, searches the existing normalized lowercase Greek, and restricts region to Attica where indicated. Counts are **records**, not necessarily independent stones; different editions and editorial restorations can appear as matches. Uncertain letters, digits, accent normalization, word boundaries, truncation and spelling variants can cause misses. A zero is an exact query result, not a proof of unattestation. Source links below identify the editions or records; restorations must be distinguished from preserved letters. All regexes and matching IDs are printed by the script.

## 1. Teithras, SEG 24.151 — who can end the lease?

[Greek edition and apparatus, AIO](https://www.atticinscriptions.com/inscription/SEG/24151?text_type=greek), EM 12566.1, ca. 350–325 BCE. The wartime damage clause allows payment of half the produce, followed by a damaged condition and release from the tenancy (ll. 18–21). The alternatives are Pernin's wish/choice interpretation and Papazarkadas's refusal interpretation (see note 1). Both can end in -ηται.

**Test:** search release-from-lease language and conditional verbs close to leasing/payment/release vocabulary. The first query returns only PHI 292108 (an older edition of this same inscription, not independent support). The second returns [IG I³ 84, PHI 86](https://epigraphy.packhum.org/text/86), 418/7 BCE: an independent lease uses a wish condition for planting additional olive trees, not ending tenancy.

**Result:** the choice conditional is demonstrably possible in lease language, but the parallel concerns a different action and cannot discriminate the competing letters or legal consequences. No new reading.

## 2. Acharnai, IG II² 1206 — an unsold/unleased theatre?

[Greek edition, AIO](https://atticinscriptions.com/inscription/IGII2/1206?text_type=greek), EM 7748. The decree (ll. 8–9) has proposed restoration ἄπρατον, understood of a theatre not leased out; the edition expresses uncertainty. Literal unsold and unleased are distinct senses.

**Test:** exact searches for ἄπρατ-, ἄμισθ- and ἀμίσθωτ- forms. Fifteen records globally; ἄπρατ- in Attica returns two dual editions (232616, 232847) of one other text, [Agora XIX L8, PHI 232616](https://epigraphy.packhum.org/text/232616), c. 330 BCE, concerning public/tribal property. It is not a theatre rental, but confirms the word in a property setting. The separate [Delian inscription ID 104(32)](https://epigraphy.packhum.org/text/62565) uses ἀμίσθωτος as an unleased-property term. The latter neuter form ἀμίσθωτον requires nine letters against seven for ἄπρατον (ἄμισθον also seven, but broader meanings include unpaid/free: PHI 191461, 282471).

**Result:** independent archaic/classical property vocabulary makes the published candidate linguistically credible; it does not establish its meaning here or exact stone spacing. Potential reviewer comparandum; no new proposed letters.

## 3. Eleusis, IG I³ 5 / CGRN 8 — Dolichos as a recipient?

[Greek edition and apparatus, AIO](https://atticinscriptions.com/inscription/CGRN/8?text_type=greek), E553, ca. 500–470 BCE. Line 5 proposed Δ[ολί]χο̣ι (von Prott); Clinton does not accept this as secure. The interpretation depends in part on Eleusinian athletic versus Mysteries ritual context.

**Test:** 16 Attic records matching Dolichos-like forms; 12 with athletic-cult enagonios/telesidrom- vocabulary. Examples [PHI 5406](https://epigraphy.packhum.org/text/5406) and [4355](https://epigraphy.packhum.org/text/4355) attest the long race in Eleusinian athletics. PHI 294723 and 950 attest Hermean athletic cult vocabulary, including a sacrificial-calendar context; AIO already cites the corresponding calendar among its parallels.

**Result:** race and cult context fit an athletic festival. A race noun is not evidence of the divine/personal recipient Dolichos, and no independent secure identification emerged. Negative discrimination result, not a new reading.

## 4. Piraeus, IG II² 2498 — terms for repairing a house

[Greek edition, AIUK 4.3A no. 2](https://www.atticinscriptions.com/inscription/AIUK43A/2?text_type=greek), BM 1785,0527.9. Lines 23–24 specify a house as roofed and upright when delivered, then partly restored return terms and a substantially damaged next clause.

**Test:** the narrow query for roofed/upright adjective proximity returns exactly two Attic records: target 4739 and [PHI 309169, Rhamnous IG II² 2493+2494](https://epigraphy.packhum.org/text/309169), 339/8 BCE. The latter independently requires return of a roofed/upright house as received. Five records match broader terms. Rhamnous is a comparison only, not another target in this batch.

**Result:** unusually close independent legal parallel supports the received house-repair interpretation and restoration direction. The longer next gap remains open; its syntax/space cannot be supplied from this formula alone. Prior specialist knowledge of the parallel has not been ruled out.

## 5. Halai Aixonides, SEG 49.143 — decree or statue?

[Greek edition, AIO](https://www.atticinscriptions.com/inscription/SEG/49143?text_type=greek), Piraeus Museum 7246, third century BCE. Fragment preserves the terminus of a genitive and conjunction at l. 3, with alternative decree/statue restorations (ψηφίσματος / ἀγάλματος), and the Halai demotic below.

**Test:** both narrow and broader proximity queries for these nouns followed by καί and a Halai demotic give zero. Without the demotic, there are six Attic records: five candidates with decree vocabulary (290114, 291915, 308994, 309042, 309046, including duplicate editions) generally involving inscription and erection; one statue record ([Teithras, PHI 292110](https://epigraphy.packhum.org/text/292110)) concerning stewardship and enlargement.

**Result:** both alternatives have viable constructional parallels, but no same-deme discriminant; relative raw counts cannot establish the lost noun. Lack of line-width/genre data prevents preference. No new reading.

## 6. Piraeus, IG II² 2623 — boundary of what?

[Greek edition, AIO](https://atticinscriptions.com/inscription/IGII2/2623?text_type=greek), EM 10163, ca. 400–300 BCE. Line 3 ends -ας with 3–4 missing letters. The edition weighs land, marketplace (later rejected by Lambert on space grounds) and house interpretations; γᾶς would be unexpected in Attic prose.

**Test:** a broad boundary-marker query finds 165 records. A tight ὅρος + optional ethnicon + property genitive query finds 93, 92 with οἰκίας and one with ἀγορᾶς, the target's older edition 230407. Restricting to an expressed genitive of people leaves only the target. Secure [PHI 232502](https://epigraphy.packhum.org/text/232502) is a marketplace horos in different syntax, missed by the tight search. Housing records are often mortgage horoi, not public boundaries. Candidate lost stems χωρ, οικι and αγορ have respectively 3, 4, 4 letters, but letter widths cannot be inferred from count alone.

**Result:** house is familiar horos vocabulary, not evidence of this particular restoration; marketplace evidence depends on an existing restoration and cannot override the physical objection. No change to edition.

## 7. Athenian sanctuary restoration decree, IG II² 1035 — lost archon name

[AIO edition, Greek and commentary](https://www.atticinscriptions.com/inscription/AIO/2439?text_type=greek), fragments EM 13280, 8134, 8135; [PHI 292404](https://epigraphy.packhum.org/text/292404). Line 30 preserves an archon name ending in -komedes, and existing archon chronology narrows candidate dates (see edition note 1).

**Test:** explicit -komedes near archon vocabulary gives three Attic records. The target is one; 6021 and 292714 refer instead to the second-century CE archon Lykomedes, too late. Broader name query gives 30 records (including Nikomedes and similar names; 4698, 7009). Name attestation alone does not equate an individual with the office.

**Result:** no independent chronologically compatible archon found. The known suffix is not enough to identify the historical officeholder. No new identification.

## 8. Myrrhinous, IG II² 1183 — dates of the Plerosia festival

[AIO Greek edition](https://atticinscriptions.com/inscription/IGII2/1183?text_type=greek), EM 7744+7745. Lines 32–34 provisionally restore the fifth for a sacrifice to Zeus and seventh for meat distribution. The editor notes the problematic two-day interval.

**Test:** global Plerosia query yields just two records: the target 3398 and [IG II² 1177, PHI 3392](https://epigraphy.packhum.org/text/3392), which mentions the festival but does not provide a resolving date. The narrower Attic query testing meat distribution plus fifth/sixth/seventh vocabulary finds only 3398. The target's normalized corpus transcription includes the restored fifth and seventh together; treating it as independent confirmation would be circular.

**Result:** date correction cannot be inferred from a second attestation, and without measured layout or physical traces no alternate date can be secured. The temporal problem is real, but not solved by imagining a more convenient calendar.

## 9. Eleusis, I.Eleusis 176 — rare construction vocabulary

[Edited Greek, PHI 346636](https://epigraphy.packhum.org/text/346636); [AIO commentary](https://www.atticinscriptions.com/inscription/IEleus/176), ca. 330 BCE. The fragmented lease includes an uncertain technical description of doors, including proposed συνδρομάδες καταρρακτοί; the exact mechanism/translation is at issue.

**Test:** literal door-term query finds seven global records. Two are editions of the target (346636, 4741); other independent matches include [IG I³ 422](https://epigraphy.packhum.org/text/436) (414 BCE) juxtaposing a sawn door and a syndromad door, and [PHI 3849](https://epigraphy.packhum.org/text/3849) specifying a single-leaf door. Peloponnesian 28540/28548 similarly contain single-opening language. 187885 is a non-door false positive.

**Result:** independent inventory contrasts support a two-leaf door interpretation of syndromad as a distinct type; no independent secure katarraktos door appeared under this pattern. A practical comparison for the technical terminology, but not a determination of the mechanism or new stone reading.

## 10. Kytherros, IG II² 2496 — what was the kopron?

[Edited Greek, PHI 4737](https://epigraphy.packhum.org/text/4737); [AIO/Russo commentary](https://atticinscriptions.com/inscription/Russo/d61), NM 1477, later fourth century BCE. The leased property includes an outbuilding associated with a kopron; interpretation as a dungheap versus a waste-disposal pit matters for the physical layout.

**Test:** kopron query gives 11 global records; important independent comparison [PHI 232586](https://epigraphy.packhum.org/text/232586) (also 235807, same formula/possibly duplicate) explicitly pairs kopron with an outbuilding in a security inscription. [IG II² 2742](https://epigraphy.packhum.org/text/4993) similarly pairs a house and kopron, but includes restoration. PHI 2597 uses kopron in a damaged urban dumping regulation. Thasos PHI 322832 contains an editorially restored lexical occurrence, and the older corpus reading in 79913 should not be assumed independently secure. Personal-name identification query for Eukrates/Exekias yields only the target when the correct normalized spelling is used.

**Result:** independent property-document language pairing the same two nouns is a useful lead for distinguishing a designated or independently valuable installation from generic loose refuse; it does not establish whether this was a pit, heap or other facility. Not a new translation.

## Outcome and limitations

- 10 distinct uncertain inscriptions tested with reproducible queries.
- Most promising independent comparisons: Piraeus roofed/upright return formula (case 4), rare Eleusinian door terminology (case 9), and kopron + small building property formula (case 10). Acharnai case 2 has a weaker property-language comparison.
- Zero new accepted readings or claimed discoveries. No image-based letter readings or microscopic layout checks were undertaken. Editorial uncertainties that cannot be resolved from text alone stay open.
- The exact query results are useful negative evidence and a basis for further specialist/source review; they are not a literature-exhaustive claim of novelty or absence.
