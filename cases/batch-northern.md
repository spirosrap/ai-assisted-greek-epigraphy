# Northern Greek inscriptions: 11 independent reading attempts

These investigations test published uncertain readings, not undiscovered inscriptions. Primary transcriptions were inspected in the linked PHI editions; where a later edition or the original scholarly article was available, that was compared too. The 178,551-record PHI text index contains 5,552 Macedonia records. Queries are reproduced by `python3 scripts/batch_northern.py /tmp/greek-epigraphy-corpus/iphi.json`. Searches use the index's normalized texts (brackets and parentheses removed); a hit is a **record**, not necessarily a separate stone. A negative hit is not absence of a historical name. Neither a corpus search nor a grammatically likelihood-ranked reading establishes a new decipherment. No new photographs, squeeze or autopsy were available.

## N01 — Epanomi, a fragmentary family epitaph (PHI 312566, SEG 48.799)

[Earlier edition](https://epigraphy.packhum.org/text/312566); [later reedition SEG 59.665](https://epigraphy.packhum.org/text/364892). Second century AD. The earlier reading gives a fragmentary Agathokles-form father's name and a child's uncertain `[— —]μ̣εων` next to Alexandros in a dedication to their father. The later edition supplies [Ἀγ]αθοκλε<ῖ>νι and reads `καὶ [— —]εων`, not a secure mu.

**Test:** Is a name ending ΜΕΩΝ attested in contemporary Macedonia? Exact token μεων gives two records: the target and [IG X.2.1 137455](https://epigraphy.packhum.org/text/137455), Thessalonike, second/third century AD, Μέων Ἡρακλέωνος. A search for short -εων names immediately preceding καὶ Ἀλέξανδρ- gives no complete match.

**Outcome:** Μέων is a real contemporary regional alternative, but the later edition removes the uncertain mu, and Λέων or another name ending -εων remain possible. Unknown lost length and name identity prevent a restoration. The father's reading is already published, not our discovery.

## N02 — Thessalonike, lost sarcophagus penalty (PHI 137789, IG X.2.1 602)

[Edition](https://epigraphy.packhum.org/text/137789), second/third century AD. Zosime's inscription refers to a ληνός and a penalty in a damaged clause: εἰ δέ τις μετὰ τὸ [— — — —]ο̣ν, δώσι τ[ῷ — — — —].

**Test:** Search the distinctive introductory words before δώσι, rather than all possible tomb penalties. There are three Macedonia records: target, [137653](https://epigraphy.packhum.org/text/137653), and [137751](https://epigraphy.packhum.org/text/137751). Both comparanda use the fiscal beneficiary τῷ ταμίῳ/ταμείῳ; 137751 independently has ληνόν as well.

**Outcome:** τ[ῷ ταμίῳ] (orthography uncertain) is an evidence-backed restoration candidate for the beneficiary. The preceding lost verb and amount are not established. Other beneficiaries exist elsewhere, and the text is too broken to promote the candidate to a reading.

## N03 — Pydna, Beroian family dedication (PHI 313083, SEG 50.623)

[Edition](https://epigraphy.packhum.org/text/313083), early second century AD. The patronymic of a Beroian man survives only as -όνου, followed by his wife Hellas and their son Menandros.

**Test:** Search the two distinctive surviving family names together in either order. The single regional match is the target. Search candidate genitives Ἀντιγόνου, Ἐπιγόνου and Συγγόνου: 57 regional records, including [149709](https://epigraphy.packhum.org/text/149709), second century AD, Ἐπιγόνου, and [137604](https://epigraphy.packhum.org/text/137604), first/second century AD, Ἀντιγόνου.

**Outcome:** Two comparably dated name forms are compatible; no matching family identifies which one occurred. The endings alone are insufficient, and dashes do not guarantee exact length. Stop rather than pick the more frequent name.

## N04 — Edessa, wife of a linen merchant (PHI 151426, RIChrM 33)

[Edition](https://epigraphy.packhum.org/text/151426), fifth/sixth century AD; [later edition](https://epigraphy.packhum.org/text/363495), which reports that the monument is missing. The wife appears in the genitive after τῆς συμβίου αὐτοῦ, with traces ΔαμηΙ̣[— —] (the later reading is Δα-Μ̣ΗΙ[— — —]).

**Test:** Test whether a Damianē name-family can explain the surviving syllables and grammatical case. δαμηι- matches just a much earlier Rhodian token, not an exact parallel. Genitives δαμιανης/δαμειανης and variants give two records in Ionia; the broader nominative search produces six records, including [167636](https://epigraphy.packhum.org/text/167636), sixth-century Odessos (Thrace), Δαμιανή, wife of a wax seller.

**Outcome:** The late-antique feminine name Δαμιανή and genitive Δαμιανῆς are genuine; the corresponding spelling of the Edessan form as Δαμηι[ανῆς] remains unproved and orthographically awkward. The two merchant wives are not identified as the same person. No stone survives to inspect the eta/iota.

## N05 — Anthemous, a Hellenistic archon's name (PHI 152512, Macedonian Institutions II 68)

[Edition](https://epigraphy.packhum.org/text/152512), c. 200–166 BC; [earlier edition](https://epigraphy.packhum.org/text/152406), which already suggests Μοσχίου or Βακχίου. The surviving text is [․․․]χίου τοῦ Φιλίνου.

**Test:** No complete match for the three-letter-prefix χίου followed by τοῦ Φιλίνου in the global index. Five Macedonia records have three-letter-prefix χίου as a full token, but cult titles and unrelated names are included. The broader candidate-name search finds ten records, including [149611](https://epigraphy.packhum.org/text/149611), 122/121–112/111 BC, Βάκχιος, and later genitives of that name. Μοσχ- hits include distinct names Μοσχίνη and Μοσχίων, not an exact Μόσχιος identification.

**Outcome:** Βάκχιος is a locally attested name, and a relatively close Hellenistic example supports that existing editorial alternative. Neither father's name nor locality is independently matched. A corpus preference is not decisive; no new restoration.

## N06 — Amphipolis, a secretary with an uncommon patronymic (PHI 152510, Macedonian Institutions II 65)

[Edition](https://epigraphy.packhum.org/text/152510), c. 200–166 BC. A partly missing secretary appears as [— —]λος Γιργαί[ου].

**Test:** Exact completed -λος plus Γιργαίου yields no global match. A broader search γ[ιε]{1,2}ργαι- gives three records: the target; [252250](https://epigraphy.packhum.org/text/252250), a Miletus inscription with the Cretan immigrant name Σῶσος Γιργαίου; and [199951](https://epigraphy.packhum.org/text/199951), second-century BC Crete, Γιργαιω.

**Outcome:** The uncommon patronymic has a meaningful Cretan association in the extant corpus. This is an interesting possible clue to the name's distribution, not a claim about this secretary's origin or family. Σῶσος is incompatible with the preserved -λος, so the immigration record is specifically rejected as an identity match.

## N07 — Pydna curse tablet I (PHI 313283, SEG 52.617 I)

[Edition](https://epigraphy.packhum.org/text/313283), fourth century BC; [Curbera and Jordan, *Curse Tablets from Pydna*, pp. 110–111](https://komvos.edu.gr/sites/default/files/bibliography/files/curbera-jordan_2003.curse_tablets_from_pydna.pdf). The editors themselves did not have the original in hand and doubt the reading ]ΥΚΙΤΤΟ[; they also suggest Ἄγητος or Κτῆτος for a different incomplete name [1–2]ητος on the same tablet.

**Test:** υκιττ and the relaxed two-letter test υκι[τσ]{2}ο return only the damaged target, not a known independent name. The two editorial alternatives Ἄγητος/Κτῆτος yield 29 global records, including a Κτῆτος on Delos in 301 BC. Neither exact name is present in the Macedonia normalized search; broader -ητος name-like matches include Χρητος and Κυητος from Roman Macedonia.

**Outcome:** No text-index reason to repair the disputed letters. The already suggested Κτῆτος is chronologically possible elsewhere, but cannot be selected from this evidence. Both damaged names are one attempted tablet, not two independent cases.

## N08 — Beroia, a damaged ephebarch's name (PHI 312821, SEG 50.577)

[Edition](https://epigraphy.packhum.org/text/312821), 235/236 AD. The official's name after ἐφηβαρχοῦντος begins Ἀντι̣γ̣[․․].

**Test:** The relevant grammatical case is genitive; Ἀντιγόνου requires four further letters after Ἀντιγ-, Ἀντιγένους five. The two visible missing-letter markers therefore fail as literal full-name completions unless abbreviation or faulty length estimate is involved. Searching the official title with Ἀντιγ- finds only the target in Macedonia. An independent search for the associated official's name Lucius Cornelius Soter likewise finds only this record.

**Outcome:** An abbreviation such as an abbreviated Antigonos form is a possibility, but no second dated record establishes the official. Do not silently replace a two-letter gap with four or five.

## N09 — Pydna curse tablet II (PHI 313284, SEG 52.617 II)

[Edition](https://epigraphy.packhum.org/text/313284), fourth century BC; [Curbera and Jordan, pp. 111–112](https://komvos.edu.gr/sites/default/files/bibliography/files/curbera-jordan_2003.curse_tablets_from_pydna.pdf). A second physically distinct tablet contains Εὐρυν[— — —]; original editors offer several feminine and masculine completions.

**Test:** Full regional names beginning Εὐρυν- with two to four following characters give two records: [153321](https://epigraphy.packhum.org/text/153321), Edessa, c. 200–150 BC, Εὐρυνόα, and [137437](https://epigraphy.packhum.org/text/137437), first century AD, Εὐρυνόμῳ. Candidate-form search globally gives ten records, including masculine Εὐρύνοος in Epirus (324942) and feminine Εὐρυνόα in late-third-century BC Thessaly (296858).

**Outcome:** Εὐρυνόα is a real neighboring regional feminine name, and the tablet's female-rich name list provides an additional contextual reason to include it among leading candidates (already proposed by the editors). Male names are independently attested, so the alternative is not unique. No new decisive decipherment.

## N10 — Pella, addressee of Philip V's letter (PHI 312592, SEG 48.818)

[Edition](https://epigraphy.packhum.org/text/312592), 221–197 BC; [later edition](https://epigraphy.packhum.org/text/363617), with βασιλεὺς Φίλιππος Πολεμ[․c.3․․] χαίρειν.

**Test:** Recipient in a greeting takes the dative. Πολεμ[ῶνι] and Πολεμ[αίῳ] both provide three letters; Πολεμ[ίῳ] supplies two. The Macedonia search for Πολέμων-related forms gives 12 records, including Πολέμων in [152413](https://epigraphy.packhum.org/text/152413), second century BC. Exact candidate datives give 16 records globally, including [240266](https://epigraphy.packhum.org/text/240266) (Delphi, c. 208 BC), Πολέμωνι, contemporaneous with the letter; Πολεμαίῳ also occurs independently. No complete name + χαίρειν matching the target is indexed.

**Outcome:** Πολεμ[ῶνι] passes syntax, approximate length, and regional/chronological name tests. The similarly constrained Πολεμ[αίῳ] means the evidence is non-unique. No identity of letter recipient or novel restoration is established.

## N11 — Eleutheroupolis, uncertain initial of a woman's name (PHI 313148, SEG 51.816)

[Edition](https://epigraphy.packhum.org/text/313148), second century AD. Alternatives are [Μ(?)]αντοῦς and [Δ(?)]αντοῦς.

**Test:** Exact full-token search for Μαντοῦς / Δαντοῦς gives nine global records: six Δαντοῦς records in Delphi, plus three Μαντοῦς records (target, [149567](https://epigraphy.packhum.org/text/149567), Beroia second/third century AD, and 285163 Cilicia). The two regional matches are both Μαντοῦς, though one is necessarily the target. The independent Beroia example belongs to approximately the same period.

**Outcome:** A positive, contemporary, Macedonian parallel supports the edition's Μ alternative over Δ. This is the strongest constrained comparison of the batch, not a discovery: global Δαντοῦς is independently attested, the alternatives are already recorded, and one local parallel cannot prove a letter. A photograph or squeeze could adjudicate the initial.

## Batch decision

Eleven independent inscriptions attempted. Most useful cases to retain as candidates for image/edition comparisons: N11 (two-letter-choice discrimination by regional name evidence), N02 (specific same-city formula parallel), N06 (rare patronymic distribution), N10 (dative plus approximate physical length). N09 provides supporting evidence for an existing suggestion; N04 is a weaker possible name-family match. None establishes a genuinely new decipherment; none should be released as a correction without additional direct evidence. No contact was made.
