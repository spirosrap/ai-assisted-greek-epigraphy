# Delphi: ten genuine lacuna tests using council rosters

2026-12-22. These are ten *attempts*, not ten decipherments. The targets are distinct records of Delphic decrees with uncertain readings in the PHI editions. This is an AI-assisted comparative reading exercise, not an edition of the stones or a claim of priority. None of these ten stones was independently examined in photographs or squeezes. Names supplied in other editions may themselves be conjectural; we distinguish them below.

## Method

The local I.PHI snapshot (`/tmp/greek-epigraphy-corpus/iphi.json`) contains 4,159 Delphi records. The reproducible query `python3 scripts/batch_delphic.py /tmp/greek-epigraphy-corpus/iphi.json` retrieves rosters headed by the same archon, ranks shared named councillors and checks normalized letter lengths and exact spelling frequencies. The normalized text is a search index only: the link to the diplomatic edition is controlling for brackets, dots, suffixes and question marks. A hyphen run does not impose a secure letter count. Where counts are printed as dots we compare those counts but do not equate them with independently measured stone widths. Recurrence of an archon's name does not establish the same year or board, and dates in PHI are sometimes approximate or conflicting. Different honorands establish distinct grants but not necessarily independent stones, editors or reconstructions. All ten target PHI edition pages were checked directly; a few supporting records were available only in the corpus and are marked as such.

### D01. SGDI II 2651 — council member after Pleiston
[Target PHI 241857](https://epigraphy.packhum.org/text/241857), 220–200 BC; proxeny for Olympiodoros of Skotoussa. The archon is partly supplied as Eudoros. Preserved Diodoros and Pleiston are followed by a gap and Amphion. Query Eudorou + Diodorou + Pleistonos yields the same trio Diodoros/Pleiston/Echekratidas in four distinct grants: [240123](https://epigraphy.packhum.org/text/240123) (Chios), [240124](https://epigraphy.packhum.org/text/240124) (Thelpousa), [239371](https://epigraphy.packhum.org/text/239371) (Athens), [239372](https://epigraphy.packhum.org/text/239372) (Thesprotia). The third grant and the Chian text include partial restorations; 239372 has all three names. The comparison dates cluster around 215 BC. Other grants under Eudoros, e.g. [239001](https://epigraphy.packhum.org/text/239001), have different councils.

**Test result:** Ἐχεκρατίδα (10 letters) is a strong comparative candidate. The lacuna width is not specified and the fourth councillor Amphion is absent from the three-member parallels. It is not unique, and we cannot establish a new reading without the stone and commentary.

### D02. FD III 3:80[2] — missing Thessalos councillor
[Target PHI 239678](https://epigraphy.packhum.org/text/239678), ca. 270–269 BC?; Epikrates son of Diodoros, Boeotian of Thisbe. The archon Thessalos is partially restored; the final roster includes a gap before partially supplied Amyntas and Agathon. [238111](https://epigraphy.packhum.org/text/238111), 270/69 BC?, another grant to an Erythraian, has the same archon and board Agathon, Iatadas, Kriton, Amyntas, Aristokrateus (several supplied letters). Corpus-only 241832 repeats Agathon/Kriton/Amyntas, but its displayed date is 240–230 BC. A different board under Thessalos is also attested.

**Test result:** Κρίτωνος (8 letters), Ἰατάδα and Ἀριστοκράτευς are comparative candidates. The common names do not determine the missing name, count or order. No unique supplement; Kriton is only a lead.

### D03. FD III 2:203 — seven missing letters
[Target PHI 239502](https://epigraphy.packhum.org/text/239502), 277 or 276 BC. The council under Aristagoras has secure Χαριξένου and Εὐθυρρήτου framing seven missing letters written as four dots then three. [240628](https://epigraphy.packhum.org/text/240628), FD III 4:403 IX, includes Charixenos, Xenon, Theodoridas, Chares (entirely supplied), Euthyrrhetos (partly restored). [241967](https://epigraphy.packhum.org/text/241967), Syll.³ 404, 276 BC, securely supplies independent evidence for Charixenos, Xenon and Theudoridas as names in the board.

**Test result:** Ξένωνος and Χάρητος each occupy seven letters, divided ΞΕΝΩ/ΝΟΣ or ΧΑΡΗ/ΤΟΣ. Theodoridas in the form Θεοδωρίδα has nine letters and cannot occupy that seven-dot slot. Prefer Xenon as a hypothesis because its attestation is stronger than that of Chares. No unique completion.

### D04. FD III 2:71 — roster match rejected by surviving suffix
[Target PHI 239360](https://epigraphy.packhum.org/text/239360), ca. 250 BC; Hippostratos son of Kallippides. Board under Archidamos has six missing letters followed by **ιος**, then Agazalos and Thessalos. Candidate Πυθοδώρου is suggested by the same archon plus two colleagues in corpus-only 238782; [240628](https://epigraphy.packhum.org/text/240628) VIII,j also offers a heavily restored Pythodoros.

**Test result:** Πυθοδώρου has nine letters, matching six plus three in length, but ends ΡΟΥ rather than the preserved ΙΟΣ. Across the snapshot the normalized spelling πυθοδωρου occurs as a literal string in 28 records, πυθοδωριος in zero records. Reject Pythodoros as a direct supplement under the current reading; do not alter preserved letters to fit a roster. No replacement proposed.

### D05. FD III 1:301 — Aristomachos, tenable full name
[Target PHI 238938](https://epigraphy.packhum.org/text/238938), 273/2 BC; Archidamos of Knidos. Archias heads a lacuna supplied as Ἀρι plus eight missing letters and Στράτων with surviving -ος, alongside secure Ainesilas. The distinct Pythokles grant [238937](https://epigraphy.packhum.org/text/238937), FD III 1:300, has partly surviving Ἀρι and eight missing letters, plus Straton's more secure suffix and Ainesilas. [240325](https://epigraphy.packhum.org/text/240325), FD III 4:180 (Peparethian honorand), offers a roster with Ἀριστομάχου (largely restored first portion, suffix mostly secure), Ainesilas, Straton. Other Archias boards do not match this trio.

**Test result:** Ἀριστομάχου is eleven letters, exactly eight after ΑΡΙ, and satisfies both roster anchors. Among this batch's strongest candidates: a cross-record completion, not an independently established restoration. The three distinct grants have correlated editorial histories and dates; check Bousquet/FD commentary and images before asserting novelty. A second pass directly checked all three live PHI editions: 238937 preserves Ἀρι, while 240325 preserves the end -άχου; the supplied middle portion does not constitute an independently preserved full name.

### D06. FD III 2:166 — tempting combined restoration one letter too long
[Target PHI 239464](https://epigraphy.packhum.org/text/239464), ca. 215 BC. Eudoros archon; two damaged councillor names end in ... / ...ίωνος, followed by Nikarchos. The first row starts E plus three dots and the next row has nine dots before ΙΩΝΟΣ. [239001](https://epigraphy.packhum.org/text/239001), FD III 1:355, has Eudoros and Ἐρασ[ίππου, Ἀριστίωνος, Νικάρχου] (most of this supplied).

**Test result:** ERAS fills the first row, but ΙΠΠΟΥ (five letters) plus ΑΡΙΣΤ (five before ΙΩΝΟΣ) demands ten letters in the second row, not nine. Single-pi ΕΡΑΣΙΠΟΥ would fit, but normalized ερασιπου appears in zero records versus 29 for ερασιππου in the snapshot. Neither silent shortening nor assuming a dot miscount is justified. Reject exact supplement pending physical measurement; comparative hypothesis only.

### D07. FD III 1:437[2] — nine missing letters plus υ
[Target PHI 239097](https://epigraphy.packhum.org/text/239097), 331/0 BC; Magnes son of Hierokles of Syracuse. Archon Kaphios is uncertain, Thebagoras partly restored; following councillor has nine missing letters and surviving υ, broken below. [239064](https://epigraphy.packhum.org/text/239064), FD III 1:408[2], 330–326 BC, supplies Kaphios and a roster containing Thebagoras, Kleoboulos and Lysidamos (partly restored portions).

**Test result:** Κλεοβούλου has ten letters, precisely nine plus Υ. Λυσιδάμου has nine and cannot satisfy that exact count. Kleoboulos is a testable hypothesis if the printed dots represent the physical width; dates are close but not identical and the archon itself is tentative. A second pass checked both live PHI editions and located [Bousquet’s original publication, BCH 64–65, 1940–41, pp. 144–145](https://www.persee.fr/doc/bch_0007-4217_1940_num_64_1_2663), but did not access the relevant page text or stone photograph. In 239064 the name begins with preserved Κλεοβού-, whereas Kaphios and the start of Thebagoras are supplied. Check the original edition and stone. No definitive reading.

### D08. FD III 2:77 — three candidates satisfy same width and suffix
[Target PHI 239366](https://epigraphy.packhum.org/text/239366), 242 BC; Eukles son of Eukles, Athenian. Damotimos heads a board with four missing letters followed by ΝΟΣ, then Mimneas. [240371](https://epigraphy.packhum.org/text/240371), FD III 4:210, ca. 240 BC, has Ξένωνος followed by Mimneas, Archias, Damon, Lyson (with some supplied names). [240297](https://epigraphy.packhum.org/text/240297), FD III 4:156, 247 or 243 BC, has the same names reordered.

**Test result:** Ξένωνος, Λύσωνος, and Δάμωνος all have seven letters and end ΝΟΣ. Order makes Xenon the leading hypothesis, but the reordered board proves that sequence cannot decide the question. No unique supplement.

### D09. FD III 2:195 — complementary name fails seven-dot test
[Target PHI 239494](https://epigraphy.packhum.org/text/239494), ca. 265 BC; lost honorand. Under Aristion the printed supplement puts Euagoras before seven dots and Epikrates after them. [239362](https://epigraphy.packhum.org/text/239362), FD III 2:73, lists Aiakidas/Epikrates/Mantias/Euagoras; corpus [238964](https://epigraphy.packhum.org/text/238964) repeats the four names with significant restoration. [240644](https://epigraphy.packhum.org/text/240644), FD III 4:414, dated 276/5 BC, lists Euagoras, Aiakidas, Mantias, Dion and Epikrates.

**Test result:** Δίωνος occupies six letters, not seven. Alternative spellings διωνεος and δειωνος are absent from the snapshot. The chronological metadata differ by roughly a decade; the seven dots and date cannot be corrected simply by importing Dion. This is a failed exact restoration, with a useful comparative lead.

### D10. BCH 63 (1939) 147[2] — five-letter name following Lysidamos
[Target PHI 237999](https://epigraphy.packhum.org/text/237999), 4th/3rd BC; Epiteles son of Leophorbidos of Eretria, stoichedon 14–15. Archon Ornichidas supplied, Kallikrateus partly restored, Lysidamos supplied in part; five missing letters follow the surviving ου before the broken lower edge. [238229](https://epigraphy.packhum.org/text/238229), Vatin BCH 105 (1981) 445 D,2, a different grant to Boeotos, gives the same archon and board Charixenos, Kallikrates, Hipparchos, Lysidamos, Agelas, Sylochos with several restorations. Corpus-only 238767 repeats related names. Corpus 238090 appears to be another edition of the target, so is not independent evidence.

**Test result:** Ἀγέλα is five letters and follows Lysidamos exactly in the comparator. It is a plausible complete-name hypothesis, but the earlier line breaks show names can span rows: a longer name could begin here and continue below. No unique reading.

## Duplicate-edition negative controls (NOT part of the ten)

The roster search also surfaced old lacunae already supplied by later editions: FD III 1:133 ([238724](https://epigraphy.packhum.org/text/238724) vs [238725](https://epigraphy.packhum.org/text/238725), revised Bousquet 1966, archon Sylochos and Peisitheos); FD III 1:110 ([238698](https://epigraphy.packhum.org/text/238698) vs [238699](https://epigraphy.packhum.org/text/238699), Amphikrateus); and [238720](https://epigraphy.packhum.org/text/238720) vs [238721](https://epigraphy.packhum.org/text/238721), corrected ethnic and board. These are useful controls illustrating why retrieved parallels and older transcriptions cannot be counted as new solutions.

## Summary

Ten distinct uncertain targets underwent actual roster/length/suffix tests. D01, D03, D05, D07 and D10 are promising comparative completions, D02 and D08 are nonunique candidate sets, D04/D06/D09 fail literal checks. No secure new reading or proven priority. D05 and D07 are especially suitable for a next-pass edition/squeeze check; D04 and D06 demonstrate the importance of testing preserved letters and exact dot counts *after* finding a plausible parallel. A source-critical bibliography and physical readings remain necessary.
