# Research protocol

The project explores a collaborative research workflow, not automated authority over ancient history.

- **Sources:** identify texts by stable inscription identifiers, cite editor, edition and date; distinguish findspot, attributed place and provenance.
- **Uncertainty:** preserve visible text/uncertain letters, conjectural restorations and lacuna lengths separately. Space characters in a model output do not necessarily correspond to a physical letter cell in an ancient inscription.
- **Controls:** start with masked known text, compare top-ranked predictions against the documented answer, and explicitly identify when the original inscription is in the retrieval corpus. Known-answer controls are not evidence of unseen-text generalization.
- **Audit:** log normalized input, model interface, temperature, predictions, retrieved IDs, and actual observed evidence. Compare multiple runs only with clear controlled differences. A retrieval of the same record in several editions is not independent corroboration.
- **Validation:** require relevant textual parallels and, where possible, visual constraints or specialist examination. Use hypotheses as hypotheses.
- **Novelty:** search earlier editions and literature before suggesting a new reading or connection. Do not infer novelty from a failed search.
- **Rights and credit:** cite [Ithaca's research paper](https://www.nature.com/articles/s41586-022-04448-z), relevant epigraphic editions and corpus provenance. Check [model and dataset usage terms](https://github.com/google-deepmind/predictingthepast) before distributing data, model assets or reused images. This repository only contains original notes, brief normalized excerpts of ancient texts, source links and observed outputs.
