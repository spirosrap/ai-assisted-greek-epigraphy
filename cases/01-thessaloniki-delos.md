# Case 01 — Thessaloniki–Delos diplomatic message

**Status:** known-answer demonstration, not an unseen evaluation or novel reading.  
**Run date:** 22 December 2026.

## Source and question

[PHI 152498 / Hatzopoulos, Mac. Inst. II 50](https://epigraphy.packhum.org/text/152498), cross-referenced as IG XI,4 1053 and IG X,2 1 1028, dates to ca. 240–230 BCE. The message comes from Thessaloniki and was found on Delos. It addresses the Delian council and people.

We removed the known city name, Θεσσαλονικέων (13 letters), without telling the model the intended answer. This is a controlled demonstration of text restoration and retrieval, although the inscription already exists in the underlying corpus.

## Exact input

Ithaca web interface, temperature 1.0, fixed-length mask (13 question marks), restoration, contextualisation and attribution:

```text
η πολις ????????????? δηλιων τηι βουληι και τωι δημωι χαιρειν. παραγενομενου βουλωνος του παρ υμων αποσταλεντος πρεσβευτου και τα τε ψηφισματα αποδοντος δι ων ετετιμηκειτε
```

This is a normalized fragment of the published Greek text. Accents and breathing marks are omitted.

## Observations

- The first five restoration candidates for the gap were: και ο δημος ο; τωι δημωι τωι; και δημωι τωι; τωι δημωι των; και δημωι των.
- **The known word was absent from the top 20.**
- The parallel search returned PHI 63536 (Delos), PHI 152498 (Macedonia), and PHI 138217 (Macedonia) as the first three records. They reproduce the same opening, not three independent witnesses.
- Ithaca's mean chronological prediction was 213 BCE, and its modal decade was 210–200 BCE, later than the source's 240–230 BCE range.

## Conclusion

Despite failing to generate the known restoration, the parallel-search component retrieved the documented answer. This is an example of why a generated reconstruction should be distinguished from evidence retrieval. It is not evidence that the system recovered a previously unknown inscription or established historical novelty.

Related: [Case 02](02-aio-3709.md).
