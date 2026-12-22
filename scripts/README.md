# Reproducing corpus searches

Python 3.8+; standard library only. The corpus is not included in this repository.

Obtain I.PHI from the public resource linked by [Google DeepMind's Predicting the Past project](https://github.com/google-deepmind/predictingthepast), whose underlying inscription source is PHI (Packard Humanities Institute); see [I.PHI project](https://github.com/sommerschield/iphi).

```sh
mkdir -p data
curl -L https://storage.googleapis.com/ithaca-resources/models/iphi.json -o data/iphi.json
shasum -a 256 data/iphi.json
python3 scripts/corpus_search.py data/iphi.json
```

The file used on 22 December 2026 contains 178,551 records (216,735,767 bytes). SHA-256:
`9b3173637b7e31871fd1ee94c0509a185af1d6482ed322cb16c439825c35c4c3`.

Use `--case 03`, `--case 04`, `--case 05`, `--case dodekais`, or `--case marathon` to repeat individual searches. Output contains only counts, query fragments and record identifiers. Data licensing and institutional credits belong to the respective source providers. The corpus contains editorial restorations and duplicate editions; searches are exploratory filters, not automated decipherments.


## Extended sweep

Reproduce the five batch query families:

```sh
python3 scripts/batch_rhamnous.py data/iphi.json
python3 scripts/batch_attic_leases.py data/iphi.json
python3 scripts/batch_delphic.py data/iphi.json
python3 scripts/batch_northern.py data/iphi.json
python3 scripts/batch_funerary.py data/iphi.json
```

Each batch note documents its own normalization and query limits. The printed counts may include multiple editions or supplied text, never necessarily distinct stones. Each target inscription was counted once regardless of the number of queries or comparator occurrences.

## Second sweep

```sh
python3 scripts/batch_attic_decrees.py data/iphi.json
python3 scripts/batch_delos.py data/iphi.json
python3 scripts/batch_crete.py data/iphi.json
python3 scripts/batch_dodecanese.py data/iphi.json
python3 scripts/batch_boeotia.py data/iphi.json
```

All five scripts ran successfully on the same snapshot. See the paired case notes for the precise target, candidate, competing readings and limits. Published-comparison checks distinguish existing supplementary readings from discoveries.

## Third sweep

```sh
python3 scripts/batch_euboea.py data/iphi.json
python3 scripts/batch_olympia.py data/iphi.json
python3 scripts/batch_cyprus.py data/iphi.json
python3 scripts/batch_black_sea.py data/iphi.json
python3 scripts/batch_thessaly.py data/iphi.json
```

All five completed successfully on the same pinned corpus. The case notes flag modern corrections, alternative editions, possible forgeries, definite published prior proposals, and unresolved physical evidence.

## Fourth sweep

```sh
python3 scripts/batch_ionia.py data/iphi.json
python3 scripts/batch_caria.py data/iphi.json
python3 scripts/batch_egypt.py data/iphi.json
python3 scripts/batch_western_greek.py data/iphi.json
python3 scripts/batch_aeolis_mysia.py data/iphi.json
```

The five regional scripts use the same pinned corpus. Case notes identify actual uncertainties, successful and unsuccessful comparative tests, and published corrections or proposals that should not be counted as discoveries.

## Fifth sweep

```sh
python3 scripts/batch_lycia_pamphylia.py data/iphi.json
python3 scripts/batch_phrygia_lydia.py data/iphi.json
python3 scripts/batch_levant.py data/iphi.json
python3 scripts/batch_north_aegean.py data/iphi.json
python3 scripts/batch_western_mainland.py data/iphi.json
```

Each group tests twenty distinct genuinely uncertain targets, excludes earlier targets, and distinguishes literal search matches from secure independent attestations. Where an older or updated edition supplies the same proposed reading, it is a retrospective comparison, not novelty. Inspection of the Kos squeeze and printed apparatus is documented in the existing Dodecanese case note.

## Sixth sweep

```sh
python3 scripts/batch_inland_anatolia.py data/iphi.json
python3 scripts/batch_northern_anatolia.py data/iphi.json
python3 scripts/batch_africa_diaspora.py data/iphi.json
python3 scripts/batch_cyclades.py data/iphi.json
python3 scripts/batch_peloponnese.py data/iphi.json
```

All five passed a fresh execution on the pinned snapshot. Twenty targets per group, with no repeated target ID across the five groups or the prior committed case notes. The two Cycladic stale-index controls are excluded from the total. Primary source availability and physical evidence are documented separately from lexical counts.

## Seventh sweep

```sh
python3 scripts/batch_aphrodisias.py data/iphi.json
python3 scripts/batch_samos.py data/iphi.json
python3 scripts/batch_roman_diaspora.py data/iphi.json
python3 scripts/batch_attic_sanctuaries.py data/iphi.json
python3 scripts/batch_macedonia_thrace.py data/iphi.json
```

All five scripts reran successfully on the same pinned snapshot. Twenty distinct targets in each group, with mapped IDs checked against prior case notes. The paired notes record the actual searches, accessible images and inspected editions; failed source retrievals and non-independent edition duplicates are explicitly distinguished. Revised assessments of Syros and Olympia are follow-ups, not additional targets.

## Eighth sweep

```sh
python3 scripts/batch_ephesos.py data/iphi.json
python3 scripts/batch_miletos_didyma.py data/iphi.json
python3 scripts/batch_bithynia.py data/iphi.json
python3 scripts/batch_attic_rosters.py data/iphi.json
python3 scripts/batch_argolid_corinthia.py data/iphi.json
```

All five scripts executed successfully after the batch was complete. The 100 distinct target IDs do not appear in preceding case notes. For the independent Attic onomasticon test, download the publicly offered [JSON snapshot](https://athnames.org/onomasticon_current.json), version 20260803, and pass it as a second argument:

```sh
python3 scripts/batch_attic_rosters.py data/iphi.json data/onomasticon_current.json
```

This returned 17 eight-letter -ιος entries mentioning Lamptrai; the contemporary alternative Charisios demonstrates why a singleton direct-demotic regex is not a uniqueness result. The third-party dataset itself is not redistributed in this project.

## Ninth sweep

```sh
python3 scripts/batch_smyrna_teos.py data/iphi.json
python3 scripts/batch_delphi_manumissions.py data/iphi.json
python3 scripts/batch_pisidia_pamphylia.py data/iphi.json
python3 scripts/batch_kos_rhodes.py data/iphi.json
python3 scripts/batch_attic_ephebes.py data/onomasticon_current.json
```

The last script tests the independent public [Athenian Onomasticon dataset](https://athnames.org/onomasticon_current.json) (version 20260803), rather than running a PHI corpus search. The paired case note records each PHI target and relevant distinct inscriptions. One record appeared earlier as a comparator only; all 100 are new targets. The Termessos and Iasos original-edition follow-ups are not counted as additional targets.

## Tenth sweep

```sh
python3 scripts/batch_egypt_prosopography.py data/iphi.json
python3 scripts/batch_chios_lesbos_troas.py data/iphi.json
python3 scripts/batch_cilicia_cappadocia.py data/iphi.json
python3 scripts/batch_lower_danube.py data/iphi.json
python3 scripts/batch_eleusis_prosopography.py data/onomasticon_current.json data/iphi.json
```

The Eleusinian script uses the 20260803 Athenian Onomasticon snapshot and PHI corpus in that order. The 100 unique targets were checked against all earlier case notes. The case files report negative searches, edition supersessions and independent comparanda separately from potential new readings. The Delos and Chios primary-edition follow-ups were not counted as extra targets.


## Eleventh sweep

```sh
python3 scripts/batch_italy_sicily_prosopography.py data/iphi.json --context
python3 scripts/batch_arcadia_laconia.py data/iphi.json
python3 scripts/batch_pontos_paphlagonia.py data/iphi.json
python3 scripts/batch_attic_votives.py data/onomasticon_current.json data/iphi.json
python3 scripts/batch_syria_phoenicia.py data/iphi.json data/Palmyra_Public_Inscriptions.xlsx
```

The Attic script uses the 20260803 [Athenian Onomasticon](https://athnames.org/onomasticon_current.json) snapshot. The last script accepts the 2026 Palmyra workbook from [Zenodo](https://doi.org/10.5281/zenodo.18934260) as an optional second argument and runs seven additional metadata searches; the workbook (SHA-256 `31f9418106f002db8f6cb0d15481df6fb3b19d864a4ecaa8042303e3875512fb`) is not redistributed. All five scripts ran successfully. The 100 distinct targets were checked against prior committed case notes and scripts, and the case notes separate independent comparanda, duplicate editions, previously published work and uncertain candidates.


## Twelfth sweep

```sh
python3 scripts/batch_cyprus_prosopography.py data/iphi.json --context
python3 scripts/batch_crete_prosopography.py data/iphi.json
python3 scripts/batch_pergamon_mysia_prosopography.py data/iphi.json
python3 scripts/batch_attic_funerary_prosopography.py data/onomasticon_current.json data/iphi.json
python3 scripts/batch_boiotia_prosopography.py data/iphi.json
```

All five scripts independently reran successfully, using the same pinned corpus and, for the Attic batch, the 20260803 Onomasticon snapshot. All 100 target IDs are distinct and absent from prior committed case notes and scripts. The source-edition and photo checks, including independent alternatives to corpus-only results, are detailed in the case files.


## Thirteenth sweep (200 targets)

```sh
python3 scripts/batch_attic_civic_prosopography.py data/onomasticon_current.json data/iphi.json
python3 scripts/batch_attic_associations_prosopography.py data/onomasticon_current.json data/iphi.json
python3 scripts/batch_delphi_civic_prosopography.py data/iphi.json
python3 scripts/batch_olympia_epidauros_prosopography.py data/iphi.json
python3 scripts/batch_rhodes_dodecanese_prosopography.py data/iphi.json --context
python3 scripts/batch_euboea_prosopography.py data/iphi.json --context
python3 scripts/batch_phrygia_prosopography.py data/iphi.json
python3 scripts/batch_lycia_pamphylia_prosopography.py data/iphi.json
python3 scripts/batch_macedonia_prosopography.py data/iphi.json
python3 scripts/batch_thessaly_prosopography.py data/iphi.json
```

Ten scripts, each documenting twenty distinct target records. Attic scripts use the 20260803 Onomasticon snapshot. All 200 targets are unique, in the pinned PHI corpus, and absent from the previous committed case notes and scripts.

### Independent name-form sensitivity checks (no additional targets)

Download the public LGPN-Ling taxonomy from [its source](https://lgpn-ling.huma-num.fr/exist/rest/db/apps/lgpn-ling-data/data/taxonomies/names.xml) and verify the snapshot, SHA-256 `abd2bbb1d60460a6708b690f04cde800bb42f3a44492fb78f17e846185abf66e`:

```sh
python3 scripts/lgpn_ling_nameform_checks.py data/names.xml
```

See [the cross-check](../cases/lgpn-ling-nameform-cross-check.md) for what the taxonomy does and does not establish. The XML is not redistributed.


## Fourteenth sweep (200 targets)

```sh
python3 scripts/batch_aitolia_akarnania_contextual.py data/iphi.json
python3 scripts/batch_lokris_phokis_contextual.py data/iphi.json
python3 scripts/batch_kos_contextual_prosopography.py data/iphi.json --context
python3 scripts/batch_cyclades_contextual_prosopography.py data/iphi.json --context
python3 scripts/batch_lydia_contextual_prosopography.py data/iphi.json
python3 scripts/batch_caria_contextual_prosopography.py data/iphi.json
python3 scripts/batch_attic_ephebic_contextual.py data/onomasticon_current.json
python3 scripts/batch_attic_funerary_contextual.py data/onomasticon_current.json
python3 scripts/batch_thrace_danube_contextual.py data/iphi.json
python3 scripts/batch_north_black_sea_contextual.py data/iphi.json
```

All ten scripts reran successfully on the pinned snapshots; all 200 target record IDs are distinct and absent from the previous committed case notes and scripts. The Attic scripts use the 20260803 Athenian Onomasticon index. The earlier LGPN-Ling script was expanded and rerun for the Thyrrheion and Amphissa conditional name-form comparisons, with the printed critical apparatus independently inspected. These are not added target counts.


## Fifteenth sweep (200 targets)

```sh
python3 scripts/batch_chios_contextual.py data/iphi.json --context
python3 scripts/batch_lesbos_tenedos_contextual.py data/iphi.json --context
python3 scripts/batch_boiotia_contextual.py data/iphi.json
python3 scripts/batch_delphi_manumission_contextual.py data/iphi.json
python3 scripts/batch_ionia_contextual.py data/iphi.json
python3 scripts/batch_mysia_pergamon_contextual.py data/iphi.json
python3 scripts/batch_peloponnese_contextual.py data/iphi.json
python3 scripts/batch_epirus_corcyra_contextual.py data/iphi.json
python3 scripts/batch_attic_demes_contextual.py data/iphi.json data/onomasticon_current.json
python3 scripts/batch_attic_decrees_inventories_contextual.py data/iphi.json data/onomasticon_current.json
```

All ten scripts reran successfully on the pinned snapshots, including the 20260803 Athenian Onomasticon index for the two Attic groups. All 200 unique target IDs were checked against earlier committed cases and scripts. Original-source follow-ups to Iasos and Stratos do not increase the count.

## Sixteenth sweep (500 targets)

```sh
python3 scripts/sweep16_aegean.py data/iphi.json
python3 scripts/sweep16_central_greece.py data/iphi.json
python3 scripts/sweep16_western_anatolia.py data/iphi.json
python3 scripts/sweep16_attica.py data/iphi.json
python3 scripts/sweep16_west_north.py data/iphi.json
```

All five ran successfully and were independently rerun. Each contains 100 explicit target IDs and targeted searches; corresponding case headings match these IDs exactly. No repeated PHI IDs or exact normalized target-text collisions were found within the 500. The prior-case check found one unrelated numeric Persée article URL suffix (3133), not a PHI reference. The existing LGPN-Ling script was expanded and rerun for the Thespiai epichoric omega/omicron comparison; the taxonomy is not a person-level database. Neither name frequency nor a printed gap establishes missing letters.

## Seventeenth sweep (500 targets)

```sh
python3 scripts/sweep17_islands.py data/iphi.json
python3 scripts/sweep17_central_greece.py data/iphi.json
python3 scripts/sweep17_anatolia.py data/iphi.json
python3 scripts/sweep17_attica.py data/iphi.json data/onomasticon_current.json
python3 scripts/sweep17_diaspora.py data/iphi.json
```

All five scripts were independently rerun. The Attic script uses the 20260803 Athenian Onomasticon index; the other four use the pinned PHI corpus. Source checks in the individual case files distinguish original apparatus, later editions, and independent inscription comparanda. No search count or editorial gap alone is a decipherment.

The 500 target IDs were independently compared with their case headings, the pinned corpus and the preceding committed notes/scripts. One normalized duplicate in Attica was replaced and the revised script rerun. No exact normalized-text collisions or prior-ID overlaps remain within the counted set.
