# Sweep 16 — Attica: 100 damaged-document investigations

This is a reproducible corpus-screening batch, not 100 decipherments. Sources: PHI local Attica transcription and current scholarly editions for selected strong or misleading cases. The 100 explicit queries test a bounded lacuna between two consecutive lexical tokens on either side, with 1–8 intact intervening Greek words. Tokens can be incomplete in PHI (normalized words beside lost fragments); a query is a conservative diagnostic, not an assertion all four anchor words are epigraphically secure. Dashes do not give measured length. Separate one-sided comparisons test whether a joint failure reflects a common phrase or rare context. Normalized text strips brackets for retrieval and tests the bracket-bearing form separately, but does not replace checking the actual edition. Distinct PHI IDs were selected after excluding prior case/script number references at baseline 7af5b63 and approximate near-duplicates by shared 7-word sequences; distinct IDs are **not** definitive physical identity evidence. Individual source concordances are checked for candidates. Known not-Attic IG II²1098 was withdrawn from this batch and replaced with a genuine Attic monument.

Reproduce: `python3 scripts/sweep16_attica.py /tmp/greek-epigraphy-corpus/iphi.json`. Output 100 JSON lines, includes exact query anchors, 1-sided controls, and full joint hit lists with dates, examples and bracket status. 8 joint-hit targets; 92 no joint exact match. 52 have left-anchor controls and 52 right-anchor controls. Among matched targets, multiple formulas remain ambiguous; two later-edition rediscoveries and one contextual conjecture requiring review. No asserted new confirmed readings. No stone autopsy.

## S16A001 — PHI 3213
[Edition](https://epigraphy.packhum.org/text/3213), med. s. II a.. Target context: `υ[τοις --------------- δεχεσθαι] τε τον αγωνα καθαπε[ρ επαγγελλουσιν μεγαλοπολιται -------] αποστελλειν θεωρο----------------------- και νυν δε παλιν απε[----------`. Exact two-anchor query: `επαγγελλουσιν μεγαλοπολιται … αποστελλειν θεωρο`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A002 — PHI 3328
[Edition](https://epigraphy.packhum.org/text/3328), date not supplied by local corpus. Target context: ` αμελειν δοξω επιστελλω υ[μιν οστις υμων ----] [φυγην] κατεγνωκοτων καταστειχοι ---------------- υ τειμωρια και υπογυον υπο το[υ -------------] [-- επ]εσταλκοτος `. Exact two-anchor query: `κατεγνωκοτων καταστειχοι … υ τειμωρια`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A003 — PHI 3799
[Edition](https://epigraphy.packhum.org/text/3799), fin. s. IV a.. Target context: `[τ]αδ επραθη εδα[φη ---] ατιμητα οντα ----- ξενοκλεους αντιγενους σημ[αχιδου -] πολυκλεους τεισιππου ευω[νυμεως -] λυσισ`. Exact two-anchor query: `ατιμητα οντα … ξενοκλεους αντιγενους`.
Separate controls: left 1 other editions; right 1 other editions. Left example [PHI 232674](https://epigraphy.packhum.org/text/232674) (fin. s. IV a.): `ταδ επραθη εδαφη ---------- ατιμητα οντα ------------- ξενοκλεους αντιγενους σημαχιδου --- πολυκλεους τει`. Right example [PHI 232674](https://epigraphy.packhum.org/text/232674) (fin. s. IV a.): `ταδ επραθη εδαφη ---------- ατιμητα οντα ------------- ξενοκλεους αντιγενους σημαχιδου --- πολυκλεους τεισιππου ευωνυμεως ---- λυσιστρατου αλ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A004 — PHI 3166
[Edition](https://epigraphy.packhum.org/text/3166), date not supplied by local corpus. Target context: `ουληι και τωι δημωι] διοχαρης αρτεμιδωρου βε[ρενικιδης ειπεν επειδη ------] μενανδρος περγαμηνος τ ------------------ παρα τωι βασιλει ευμενει δ[ιατριβ`. Exact two-anchor query: `ειπεν επειδη … μενανδρος περγαμηνος`.
Separate controls: left 806 other editions; right 1 other editions. Left example [PHI 99](https://epigraphy.packhum.org/text/99) (412/1 a.): `αισχυλος εγραμματευε κηφισοδωρος επεστατε καλλιας ηρχε μενετελης ειπεν επειδη ευρυτιων και ο πατηρ αυτο ποταμοδωρος και οι προγονοι αυτων προξ`. Right example [PHI 347564](https://epigraphy.packhum.org/text/347564) (190/89 BC): `ι τωι δημωι διοχαρης αρτεμιδωρου βερενικιδης ειπεν επειδη ------ μενανδρος περγαμηνος ---------------- παρα τωι βασιλει ευμενει --------------- --γαθι`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A005 — PHI 3275
[Edition](https://epigraphy.packhum.org/text/3275), c. 100 a.. Target context: `τωι δικαστηριωι ποησεσθ[αι --------] --- ψηφισματι τον δε γραμματεα ------------- δοκιμαζομενους τους θεσμοθε[τας -----------] [- π]ολιτογραφιας ακολουθως τ`. Exact two-anchor query: `δε γραμματεα … δοκιμαζομενους τους`.
Separate controls: left 33 other editions; right 0 other editions. Left example [PHI 43](https://epigraphy.packhum.org/text/43) (c. 435-427 a.): `------------------ ----- καταθεναι εμ πολει ---------------- τον δε γραμματεα τες βολες αναγραφσαι ----------------- ---------- αργυριον κ----`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A006 — PHI 3685
[Edition](https://epigraphy.packhum.org/text/3685), c. 320 a.. Target context: `-] ----- ιας κυδαθη θ ---------------------- [---- αφι]δναιος φρασιας [--- παρεδοσαν ταμιαις τοις επι νεαιχμου αρχοντος --] [--- και συ]ναρχουσιν π`. Exact two-anchor query: `δναιος φρασιας … παρεδοσαν ταμιαις`.
Separate controls: left 0 other editions; right 6 other editions. Right example [PHI 3591](https://epigraphy.packhum.org/text/3591) (undated): `- οηθεν διοδοτο --- -- ---- --- αιγιλιεως οις ------ εγραμματευε παρεδοσαν ταμιαις τοις επι αριστοκρατος αρχοντος σωκρατει λαμπτρει φιλιππωι ------`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A007 — PHI 3877
[Edition](https://epigraphy.packhum.org/text/3877), date not supplied by local corpus. Target context: `μωι και ει τι [αλλο ευρεθη --------------] [παρεδοσαν] τοις αμφικτυοσιν [------ και συναρχουσι τοις επι νικοκρατους] αρχοντος και τωι ---------------`. Exact two-anchor query: `τοις αμφικτυοσιν … και συναρχουσι`.
Separate controls: left 0 other editions; right 5 other editions. Right example [PHI 3741](https://epigraphy.packhum.org/text/3741) (undated): `ις τοις επι θουδημου αρχοντος εις τον παρθενωνα κλεοτιμωι ατηνει και συναρχουσι και παρεδοσαν επισταταις τοις επι αριστοδημου αρχοντος λυσιαι αχ`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A008 — PHI 2785
[Edition](https://epigraphy.packhum.org/text/2785), fin. s. IV a.. Target context: `οι πα[τερες αυτων πασιν αθηναιοις δεδωκ]ασιν πολιτειαν εμ πριηνει ------------- πολιτευομενοις προς τον δ[ημον οπως δ αν παντες ειδωσιν οτι επισ]ταται απο`. Exact two-anchor query: `εμ πριηνει … πολιτευομενοις προς`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A009 — PHI 3404
[Edition](https://epigraphy.packhum.org/text/3404), date not supplied by local corpus. Target context: `ης εις] τον δημον τον ελευσινιων επ[αινεσαι δε και τον σωφρονιστην αυτων ---] αρετης ενεκα και επιμελειας [της εις τον δημον και στεφανωσαι χρυσω`. Exact two-anchor query: `σωφρονιστην αυτων … αρετης ενεκα`.
Separate controls: left 4 other editions; right 429 other editions. Left example [PHI 237511](https://epigraphy.packhum.org/text/237511) (334/3 BC): `αι στεφανωσαι θαλλου στεφανωι εκαστον αυτων επαινεσαι δε και τον σωφρονιστην αυτων αδειστον αντιμαχου αθμονεα και στεφανωσαι θαλλου στεφανωι επειδα`. Right example [PHI 2325](https://epigraphy.packhum.org/text/2325) (undated): `υν και εν τωι προσθεν χρονωι επαινεσαι τον δημον τομ μυτιληναιων αρετης ενεκα της ες τον δημον τον αθηναιων και ειναι προσοδον αυτοις εαν του `. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A010 — PHI 3560
[Edition](https://epigraphy.packhum.org/text/3560), c. 28/9 p.. Target context: `ω[ι -----] [---- λ]ουκιω δομιτιω ακ ------- [--- τοις] κατασταθισι υπο ------------- ντες αμφοτερων ------------ αμφιαραον δικαι ------- [--- του τ]αμιευσ`. Exact two-anchor query: `κατασταθισι υπο … ντες αμφοτερων`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A011 — PHI 2961
[Edition](https://epigraphy.packhum.org/text/2961), init. s. III a.. Target context: `---------- η τελευτησαντα[ς] [----- λεγων και πρα]ττων διατελει οπως ---------- πολιν ελευθεραν και [--------- δ]ημοκρατιαν ων εν τει --------- ι μεγι`. Exact two-anchor query: `διατελει οπως … πολιν ελευθεραν`.
Separate controls: left 1 other editions; right 3 other editions. Left example [PHI 347846](https://epigraphy.packhum.org/text/347846) (285-280 BC?): `τους --------------- η τελευτησαντας --------- λεγων και πραττων διατελει οπως ------------- την πολιν ελευθεραν και -------------- δημοκρατιαν`. Right example [PHI 2675](https://epigraphy.packhum.org/text/2675) (undated): `ων απαντων σωτηριας δια παντος του βιου παρεχων και υπερ του την πολιν ελευθεραν ειναι και αυτονομον πασηι μηχανηι αγωνιζομενος δι οπερ εξαιτησαν`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A012 — PHI 3292
[Edition](https://epigraphy.packhum.org/text/3292), c. 120 p.. Target context: `ιδωρος πολεμω[ν] αριστοβο[υλος] κλ σωτειμ[ος] διοδοτος διφιλος απ -------------- ειρηναιος αχιλλευς διονυσιο[ς] ρα[μνουσιοι] φειδιας λεοντειχος κλ χαροπε[`. Exact two-anchor query: `διφιλος απ … ειρηναιος αχιλλευς`.
Separate controls: left 1 other editions; right 0 other editions. Left example [PHI 231194](https://epigraphy.packhum.org/text/231194) (c. 120 p.): `ριστοβουλος --------- κλ σωτειμος --------- διοδοτος ----------- διφιλος απ---------- ---------------- ---------------- ---------------- ---`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A013 — PHI 3293
[Edition](https://epigraphy.packhum.org/text/3293), c. 120 p.. Target context: `ν αλλων απαντωι των κατα την] πρυτανειαν ων [αυτοις οι νομοι προσεταττον -------] λειπειν εις τη[------------------- κα]τ ετος τας -----------------`. Exact two-anchor query: `νομοι προσεταττον … λειπειν εις`.
Separate controls: left 19 other editions; right 0 other editions. Left example [PHI 3381](https://epigraphy.packhum.org/text/3381) (undated): `γευς αιρεθεις ιερποιος επεμεληθη καλως και φιλοτιμως ων αυτωι οι νομοι προσεταττον παντων τας τε θυσιας απασας τεθυκεν τοις θεοις ας καθηκεν υπερ τ`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A014 — PHI 2988
[Edition](https://epigraphy.packhum.org/text/2988), date not supplied by local corpus. Target context: `λαιδ[ης ------ --]στρατος κηττιος φιλιω[ν --- ------]ς θεοφιλος αιξωνευς [------ εδοξεν τηι βουληι] και τωι δημ[ωι].`. Exact two-anchor query: `θεοφιλος αιξωνευς … εδοξεν τηι`.
Separate controls: left 2 other editions; right 296 other editions. Left example [PHI 291459](https://epigraphy.packhum.org/text/291459) (262/1 BC): `ος φιλαιδης ---------- --στρατος κηττιος φιλιων------ -------ιος θεοφιλος αιξωνευς`. Right example [PHI 10](https://epigraphy.packhum.org/text/10) (undated): `εδοξεν τηι βοληι και τωι δημωι ακαμαντις επρυτανευε -νασιππος εγραμματευε ν`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A015 — PHI 3184
[Edition](https://epigraphy.packhum.org/text/3184), c. 130 a.. Target context: `παντων σταδιον -- ης εργοχαρου ακαμαντιδος φυλης. [ανδ]ρας σταδιον --- κλεωνος αιγειδος φυλης. [παιδας] διαυλον της πρωτης ηλικια[ς] -- ας ευθ`. Exact two-anchor query: `ρας σταδιον … κλεωνος αιγειδος`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A016 — PHI 3146
[Edition](https://epigraphy.packhum.org/text/3146), c. init. s. II a.?. Target context: `-------------- ει ιδιαι ευνους ω[ν --------] [------ α]θηναιων εκαστ ---------------- εαυτου αγαθει τυχει δεδ[οχθαι τει βουλει τους λαχοντας πρ]οεδρους ει`. Exact two-anchor query: `θηναιων εκαστ … εαυτου αγαθει`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A017 — PHI 3186
[Edition](https://epigraphy.packhum.org/text/3186), date not supplied by local corpus. Target context: `νοιαν παρα τε ατταλ[ωι -----------------] τα κοινα της πολεως κατ ---------------- εκτενη αγωνιστην εαυτ[ον παρεσκευασατο των της πολεως συμφε]ροντων ουτε`. Exact two-anchor query: `πολεως κατ … εκτενη αγωνιστην`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A018 — PHI 3345
[Edition](https://epigraphy.packhum.org/text/3345), init. s. II a.. Target context: `λοον [------- το αγρυ]ριον ιν αμερ[α]ις τρισιν ταις δε περιοικοις ιν ----------- ον πρασσοντας ταις συνθηκαις ταις των συμ[μαχων - ειμεν δε προξε]νον`. Exact two-anchor query: `περιοικοις ιν … ον πρασσοντας`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A019 — PHI 3749
[Edition](https://epigraphy.packhum.org/text/3749), date not supplied by local corpus. Target context: `εμ[ενος ---- προς τω]ι τοιχωι αστατος χ[ρυς --------]0 αντι τουτου ---------- χρυσους σταθμον [------- επι --]ου ιερεως χρυσιου σ[υμμεικτου σταθμ. ε`. Exact two-anchor query: `αντι τουτου … χρυσους σταθμον`.
Separate controls: left 1 other editions; right 3 other editions. Left example [PHI 234113](https://epigraphy.packhum.org/text/234113) (343/2 BC): `-------- αντι τουτου - ------- χρυσους σταθμον - --- επι --ου ιερεως χρυσιου σταθμον `. Right example [PHI 3761](https://epigraphy.packhum.org/text/3761) (undated): `ι δακτυλιος α ξενοκλεα ανεθηκεν σταθμον τουτων δακτυλιος απειρων χρυσους σταθμον ασπιδισκη χρυση και δακτυλιος χρυσους απυρον χρυσιον αργυριωι δε`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A020 — PHI 3756
[Edition](https://epigraphy.packhum.org/text/3756), date not supplied by local corpus. Target context: `θακη ολκη δδ κεφαλαι ας 0 ---- [--- ανεθηκεν] ολκη ιιι κτησω τυπους -------------- φιλιππης τυποι π[εντε -----].`. Exact two-anchor query: `κτησω τυπους … φιλιππης τυποι`.
Separate controls: left 1 other editions; right 1 other editions. Left example [PHI 234118](https://epigraphy.packhum.org/text/234118) (215/4 BC): `ν μαλθακη ολκη δδ κεφαλαι ας η---- -------------------- ολκη ιιι κτησω τυπους--------- ---------------------- φιλιππης τυποι πεντε ------`. Right example [PHI 234118](https://epigraphy.packhum.org/text/234118) (215/4 BC): `---------- ολκη ιιι κτησω τυπους--------- ---------------------- φιλιππης τυποι πεντε ------`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A021 — PHI 2755
[Edition](https://epigraphy.packhum.org/text/2755), fin. s. IV a.. Target context: ` εν στηληι λιθινηι και στησαι εν εκατερωι [τον τα]μιαν τους δημαρχους --- την αναλωμα --- εν των ιδιωλ --- κοινωι ---------.`. Exact two-anchor query: `τους δημαρχους … την αναλωμα`.
Separate controls: left 2 other editions; right 0 other editions. Left example [PHI 346604](https://epigraphy.packhum.org/text/346604) (IG II² 204 w. Add. p. 659): `ην φυλακην της χωρας κεχειροτονημενον και τους περιπολαρχους και τους δημαρχους και την βουλην την αει βουλευουσαν και των αλλων αθηναιων τομ βο`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A022 — PHI 2775
[Edition](https://epigraphy.packhum.org/text/2775), date not supplied by local corpus. Target context: `ι ----] [- επειδαν] δε ο ενιαυτος εξ[ηκηι ---] ----- ς προγραφειν εις ----------- ωι ενιαυτωι αρχον[τας ----] [--- ε]πιμεληθηναι των ε ------- [--- `. Exact two-anchor query: `προγραφειν εις … ωι ενιαυτωι`.
Separate controls: left 1 other editions; right 3 other editions. Left example [PHI 237526](https://epigraphy.packhum.org/text/237526) (ca. 305/4 BC): `ι ουδεμιαι ------- --- επειδαν δε ο ενιαυτος εξηκηι---- -------ς προγραφειν εις ---------- --------ωι ενιαυτωι αρχοντας ----- ------- επιμεληθην`. Right example [PHI 237526](https://epigraphy.packhum.org/text/237526) (ca. 305/4 BC): `ο ενιαυτος εξηκηι---- -------ς προγραφειν εις ---------- --------ωι ενιαυτωι αρχοντας ----- ------- επιμεληθηναι των ε-------- ------ στεφανω`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A023 — PHI 3151
[Edition](https://epigraphy.packhum.org/text/3151), c. init. s. II a.. Target context: `---------- επ]οησατο δε και τα συ[μφεροντα τωι] [δημωι περι πλειστου --- επεμεληθη δε και της των] σωματων υγιειας --------------------- του`. Exact two-anchor query: `περι πλειστου … επεμεληθη δε`.
Separate controls: left 26 other editions; right 32 other editions. Left example [PHI 2917](https://epigraphy.packhum.org/text/2917) (undated): `--------------- οπως αν ουν και ο δημος φαινηται εμ παντι καιρωι περι πλειστου ποιουμενος τους -------------- και χαριν αποδιδους εκαστοις αξια`. Right example [PHI 2705](https://epigraphy.packhum.org/text/2705) (undated): `εικνυμενος ην ειχε προς τε την βουλην και τον δημον τον αθηναιων επεμεληθη δε και της αναγραφης των νομων οπως αν εκτεθωσι παντες οι νενομομοθ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A024 — PHI 3215
[Edition](https://epigraphy.packhum.org/text/3215), med. s. II a.. Target context: `----------] ----- ποιησασθ[αι -------- ινα τουτων συντ]ελουμενων π ------------------ εσεως τυγχανον [της οφειλομενης αυτωι απο]δοχης και επισημασ[ιας μηκε`. Exact two-anchor query: `ελουμενων π … εσεως τυγχανον`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A025 — PHI 3272
[Edition](https://epigraphy.packhum.org/text/3272), post med. s. I a.. Target context: `---- των κατοι]κουντων εν λημν[ωι -------------------] σιου γενομενης --------------------- θηχησεως ως α ---------------------- ομοειδη χωραν ---------------`. Exact two-anchor query: `σιου γενομενης … θηχησεως ως`.
Separate controls: left 1 other editions; right 0 other editions. Left example [PHI 230382](https://epigraphy.packhum.org/text/230382) (late 1st c. BC): `ας ---- ειπεν --------- των οικουντων εν λημνωι ---------------- σιου γενομενης ----------------- θηχησεωσωσα---------------- ομοειδη χωραν ----`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A026 — PHI 3294
[Edition](https://epigraphy.packhum.org/text/3294), date not supplied by local corpus. Target context: `ς παλαιοις της πολε[ως νομοις -----------------] εν [α]σιαι κεινουμενων ---------------------- εν μηδενα αλλ απειν[αι ----------------------]ν το[ν] πρυτανιν [`. Exact two-anchor query: `σιαι κεινουμενων … εν μηδενα`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A027 — PHI 3556
[Edition](https://epigraphy.packhum.org/text/3556), med. s. I a.?. Target context: `ειου [αρχοντος] -------- χαρου λαμπτρεως [------ επειδ]η απολλωνιδης -------- επι θεοξενου αρχον[τος ------ ε]μφυτον εχων τον [-------- θ]εον οσι`. Exact two-anchor query: `η απολλωνιδης … επι θεοξενου`.
Separate controls: left 0 other editions; right 7 other editions. Right example [PHI 233167](https://epigraphy.packhum.org/text/233167) (187/6 a.): `θεοι επι θεοξενου αρχοντος επι της ερεχθειδος δεκατης πρυτανειας ηι βιοτελης λευκι`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A028 — PHI 2641
[Edition](https://epigraphy.packhum.org/text/2641), date not supplied by local corpus. Target context: `ν δημον τον αθη]ναιων και εν τ[ηι σιτοδειαι προεδανεις]ε χρηματα [------ χρησιμον εαυτον παρα]σχομε[νος ----------] ---------------ομ ---------`. Exact two-anchor query: `ε χρηματα … χρησιμον εαυτον`.
Separate controls: left 1 other editions; right 32 other editions. Left example [PHI 347285](https://epigraphy.packhum.org/text/347285) (ca. 340-300 BC): `ς εστι περι τον δημον τον αθηναιων και εν τ------ ---------------ε χρηματα --------- ----------- παρασχομενος --------- ----------------ομ-`. Right example [PHI 2500](https://epigraphy.packhum.org/text/2500) (undated): ` τωι δημωι τωι αθηναιων και εν τοις αλλοις τοις της πολεως αγωσι χρησιμον εαυτον παρασκευαζων διατετελεκεν εμ παντι καιρωι και πολλους των πολιτω`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A029 — PHI 3312
[Edition](https://epigraphy.packhum.org/text/3312), init. aet. imp.. Target context: `-ατηι μητ[ε --------] ταυτης ελληνι ------- ρωμαιους τα τε ------- η ιδια τωι σημην[αντι ----] μαρτιων ε[ν] αθ`. Exact two-anchor query: `ταυτης ελληνι … ρωμαιους τα`.
Separate controls: left 0 other editions; right 1 other editions. Right example [PHI 229770](https://epigraphy.packhum.org/text/229770) (125 AD): `ληνικηι διαθηκηι καν ελληνα βουλωνται καν ρωμαιον αιρεισθαι ωστε ρωμαιους τα τελη μη μονους εχειν οσα υμιν διεταξατο και υμων τωι σχολαρχη ιδ`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A030 — PHI 3386
[Edition](https://epigraphy.packhum.org/text/3386), s. II a.. Target context: `-- ημο-ο[-------- του] [ασκληπιου και τ]ης υγιει[ας ευ]σεβειας ε -------------- επιχυσιν γοργου ιερεως μ --------- [--- ινα τουτ]ων συντελουμεν[ω]ν φα`. Exact two-anchor query: `σεβειας ε … επιχυσιν γοργου`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A031 — PHI 3447
[Edition](https://epigraphy.packhum.org/text/3447), fin. s. IV a.. Target context: `]ενους και τας τε θυ[σιας --------] [------ δη]μου του αθηναιων και ------------------- ν ευφροσυνον ον ---------------------- και τον νεω[κορον --------] `. Exact two-anchor query: `αθηναιων και … ν ευφροσυνον`.
Separate controls: left 429 other editions; right 0 other editions. Left example [PHI 94](https://epigraphy.packhum.org/text/94) (416/5 a.): `ρτωνιον επαινεσαι οτι δοκει ε ναι ανηρ αγαθος περι τημ πολιν την αθηναιων και αναγραψαι αυτον εστηληι λιθινηι προξενογ και ευεργετην αθηναιων `. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A032 — PHI 3029
[Edition](https://epigraphy.packhum.org/text/3029), c. med. s. III a.. Target context: ` [λιθινηι το δε αναλωμα το] ε[ι]ς την αναγρα[φην] [και την αναθεσιν -------] μερισαι τον επ[ι] [τηι διοικησει ---------------].`. Exact two-anchor query: `την αναθεσιν … μερισαι τον`.
Separate controls: left 182 other editions; right 311 other editions. Left example [PHI 2752](https://epigraphy.packhum.org/text/2752) (fin. s. IV a.): `--------------------- στησαι εν ακροπολει εις δε την ποιησιν και την αναθεσιν της στηλης δουναι τον ταμιαν του δημου δραχμας εκ των εις τα κατ`. Right example [PHI 2518](https://epigraphy.packhum.org/text/2518) (undated): ` λιθινει και στησαι εν ακροπολει εις δε την αναγραφην της στηλης μερισαι τον ταμιαν δραχμας εκ των εις τα κατα ψηφισματα αναλισκομενων τωι δη`. Joint: 73 occurrences, 10 distinct fillers. `της στηλης` ([231088](https://epigraphy.packhum.org/text/231088), no brackets in normalized match); `και την αναγραφην της στηλης` ([233096](https://epigraphy.packhum.org/text/233096), no brackets in normalized match); `της στη λης` ([233098](https://epigraphy.packhum.org/text/233098), no brackets in normalized match); `της εικονος και της στηλης` ([347432](https://epigraphy.packhum.org/text/347432), no brackets in normalized match);

The current edition [IG II³ 1 1349](https://epigraphy.packhum.org/text/347644), ca.190 BC, already supplies τῆς στήλης. This is an independently rediscovered *formula*, not newly read letters. The target is a right fragment of a white marble stele; both anchor words are themselves supplied in the old edition. Some other candidates rearrange the standard inscription/erection phrase. No novel proposed text.

## S16A033 — PHI 3072
[Edition](https://epigraphy.packhum.org/text/3072), date not supplied by local corpus. Target context: `της σουν[ιευς ------] [τι]μοκλης αχαρνε[υς ------] [χα]ρης αφιδναιος ------ εδοξεν τει βουλ[ει και τωι δημωι --] ---οι---- φιλοθ[η]ρ[ος -----`. Exact two-anchor query: `ρης αφιδναιος … εδοξεν τει`.
Separate controls: left 0 other editions; right 185 other editions. Right example [PHI 37](https://epigraphy.packhum.org/text/37) (447/6 a.): `εδοξεν τει βολει και τοι δεμοι --------- επρυτανευε --------ος εγραμματευε `. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A034 — PHI 3265
[Edition](https://epigraphy.packhum.org/text/3265), ante med. s. I a.. Target context: `[ης στεφανωι -----] [------- ευσεβειας ενεκα τ]ης προς τους θεους -------------- την συναγωγην αγ ------------------ αριστοκλεους και ------------ [-`. Exact two-anchor query: `τους θεους … την συναγωγην`.
Separate controls: left 251 other editions; right 3 other editions. Left example [PHI 2355](https://epigraphy.packhum.org/text/2355) (undated): `--------------------- αι τα ιερα κ------------------------- προς τους θεους -------------------- αργυριον ο επα----------------------- - ιδρ`. Right example [PHI 237801](https://epigraphy.packhum.org/text/237801) (ca. 183/2-148 BC): `εκα της εις το γενος και της προς τους θεους ---------------- -- την συναγωγην α ----------------- --- αριστοκλεους και τ--------------- θυσιας`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A035 — PHI 3289
[Edition](https://epigraphy.packhum.org/text/3289), init. aet. imp.. Target context: `ινουσιν τη βουλη τον ταμιαν ον αυτοι ειλοντο θεαγην απολλωνιου οηθεν τας τε [θ]υσιας τεθυ[κεναι τοι]ς θεοις οις π[α]τριον ην εκ των ιδιων ευσεβω[ς] και π[ολυτελως και προς] εαυτους προσενηνεχθαι λαμπρως και φιλαγα[θως και -------------]λημν[------ ε]χοντες προς τον ανδρ[α] παρακ[αλουσι την βουλην επιχωρησαι ποιησασθαι] αυτου γραπτης εικονος α[ναθεσιν εν οπλωι επιχρυσωι εν τωι πτολε]μαιω γυμνασιωι κα[ι] ε[πιγραψαι ταδε οι πρυτανεις και οι αεισι]τοι οι επι κοτυος αρ[χοντος τον εαυτων ταμιαν θεαγην απολλωνι]ου οηθεν αρετης εν[εκα και φιλοτιμιας της εις εαυτους προσηκει δε] τη βουληι δια παν[τος τιμαν τους καλους και αγαθους ανδρας] [δεδοχθαι τη βουλη επαινεσαι τον ταμιαν θεαγην απο]λλωνιου οηθεν ------------------------- ους ασκησι και [στεφανωσαι αυτον θαλλου στεφανωι ωι πατριον ε]στι`. Exact two-anchor query: `λλωνιου οηθεν … ους ασκησι`.
Separate controls: left 0 other editions; right 1 other editions. Right example [PHI 231176](https://epigraphy.packhum.org/text/231176) (p. ante 19 p.): `νεσαι τον ταμιαν θεαγην απολλωνιου οηθεν ------------------------ους ασκησι και στεφανωσαι αυτον θαλλου στεφανωι ωι πατριον εστιν στεφανουν `. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A036 — PHI 3321
[Edition](https://epigraphy.packhum.org/text/3321), post 131 p.. Target context: `-------- τουτο αυτο απο ------------ ς νομοθετουμενα ------ [------- αγω]να παρ υμειν νενικη[κοτας ------ ε`. Exact two-anchor query: `αυτο απο … ς νομοθετουμενα`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A037 — PHI 3323
[Edition](https://epigraphy.packhum.org/text/3323), date not supplied by local corpus. Target context: `- αναθειναι ------] [----------- ας] προτομας καλουσιν και συνμετρους ------------------ ι συνοδων εισκομιζειν ενθα αν βο[υλ ------] -------------- στημα`. Exact two-anchor query: `και συνμετρους … ι συνοδων`.
Separate controls: left 1 other editions; right 0 other editions. Left example [PHI 291503](https://epigraphy.packhum.org/text/291503) (178/9, 182/3 AD): `οιησεσθε ανδριαντας οιους κοινοτερον οι πολλοι προτομας καλουσιν και συνμετρους αυτας εκτελεσετε τας τετταρας ισας ως ραδιον ειναι εν ταις εορτα`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A038 — PHI 3557
[Edition](https://epigraphy.packhum.org/text/3557), med. s. I a.. Target context: `- αποδοσει τ ------------ λα και τιμια ----------- ων. αναγραψαι δε -------- λευκιον και το η ----- [-- απολ]λωνος και των μο[υσων ---] [---- σ`. Exact two-anchor query: `αναγραψαι δε … λευκιον και`.
Separate controls: left 944 other editions; right 0 other editions. Left example [PHI 57](https://epigraphy.packhum.org/text/57) (c. 430 a.): `λα καθαπερ τηι βοληι την δε προξενιαν ε ναι και τοις ----- παισι αναγραψαι δε ---------`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A039 — PHI 3627
[Edition](https://epigraphy.packhum.org/text/3627), date not supplied by local corpus. Target context: `ρατος κ[υθηρριος ------------------------ε]υς αμειψι[α]ς θορικιος [----- ρατο εροιαδης --]ης τελεσαρχο αφ[ι]δναιος 0[-------- δορκεως δεκελει`. Exact two-anchor query: `ς θορικιος … ρατο εροιαδης`.
Separate controls: left 4 other editions; right 0 other editions. Left example [PHI 237522](https://epigraphy.packhum.org/text/237522) (333/2-324/3 BC): `οσπαλτιος ------- αγνουσιος ---------ους χολαργευς ------- κρατους θορικιος ---------κεφαληθεν ---------ους χολαργευς --------- σφηττιος ---`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A040 — PHI 3700
[Edition](https://epigraphy.packhum.org/text/3700), fin. s. IV a.. Target context: ` ανεθη[κεν --] [------- α]νδρου γυνη ε--- [--------- ε]πι δημοσιαι ---------- ους αργυρους --------- ν αργυρου[ν ---] ---------- υ χαλ[κο---] ---`. Exact two-anchor query: `πι δημοσιαι … ους αργυρους`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A041 — PHI 2754
[Edition](https://epigraphy.packhum.org/text/2754), s. IV a.. Target context: `κ -------- [δημ]ο[ν τ]ο[ν α]θη[ν]αιω[ν ---] [------- τ]ην αναγραφην ------ τον ταμιαν του [δημου --] κατα τον νομο[ν -----] ------------.`. Exact two-anchor query: `ην αναγραφην … τον ταμιαν`.
Separate controls: left 0 other editions; right 676 other editions. Right example [PHI 2243](https://epigraphy.packhum.org/text/2243) (p. ante 387/6 a.): ` τογ γραμματεα της βολης εν ακροπολει ες δε την αναγραφην δονα ι τον ταμιαν εικοσι δραχμας`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A042 — PHI 3061
[Edition](https://epigraphy.packhum.org/text/3061), med. s. II a.. Target context: `τουσιν παρ]εξουσιν εκ των -------- [κ]αι κατασκευωσι[ν τωι θεωι -----] λιβανωτιδα και [------ ως καλλι]στα και επιγρα[ψαντες αναθησουσιν τωι`. Exact two-anchor query: `τωι θεωι … λιβανωτιδα και`.
Separate controls: left 45 other editions; right 1 other editions. Left example [PHI 2993](https://epigraphy.packhum.org/text/2993) (undated): `προς τους θεους ευσεβειαν την τε θυσιαν εθυσεν καλως και ευσεβως τωι θεωι και την τραπεζαν εκοσμησεν καλως και φιλοτιμως και την παννυχιδα`. Right example [PHI 347446](https://epigraphy.packhum.org/text/347446) (223/2 BC): `παρεξουσιν εκ των --------- και κατασκευωσιν --------------- και λιβανωτιδα και φιαλην τωι θεωι ως καλλιστα και επιγραψαντες αναθησουσιν επ αντι`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A043 — PHI 3115
[Edition](https://epigraphy.packhum.org/text/3115), date not supplied by local corpus. Target context: `αι. ανειπειν δε τον στεφανον τουτον] και την αναθε[σιν της εικονος --------------] ερμαιων τωι [αγωνι -------------------] ιππαρχειωι οπ[ως δ αν ουν `. Exact two-anchor query: `της εικονος … ερμαιων τωι`.
Separate controls: left 44 other editions; right 2 other editions. Left example [PHI 2728](https://epigraphy.packhum.org/text/2728) (undated): `τοις αγωσιν οις η πολις τιθησιν της δε ποιησεως του στεφανου και της εικονος και της αναγορευσεως επιμεληθηναι τον επι τει διοικησει αναγραψα`. Right example [PHI 291480](https://epigraphy.packhum.org/text/291480) (187/6 BC): `ον και την αναθεσιν της εικονος -------------------------------- ερμαιων τωι ------------------------------------ προς τωι ιππαρχειωι οπως δε`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A044 — PHI 3126
[Edition](https://epigraphy.packhum.org/text/3126), date not supplied by local corpus. Target context: `ατρωι μικιων [------ ειπεν ---------------] δον εις τα σιτωνικα τ ---------------------- τρεις ανδρας ε[ξ] αθηναιων [απαντων ---------------] -τασι της σιτω`. Exact two-anchor query: `σιτωνικα τ … τρεις ανδρας`.
Separate controls: left 1 other editions; right 66 other editions. Left example [PHI 347614](https://epigraphy.packhum.org/text/347614) (175/4 BC): `--- εν τωι θεατρωι μικιων ----- ειπεν ----------------δον εις τα σιτωνικα τ---------- χειροτονησαι δε τον δημον ηδη τρεις ανδρας εξ αθηναιων`. Right example [PHI 2865](https://epigraphy.packhum.org/text/2865) (undated): `και αριστογειτονα και τους σωτηρας χειροτονησαι δε και τον δημον τρεις ανδρας εξ αθηναιων απαντων οιτινες επιμελησονται της ποησεως της εικονο`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A045 — PHI 3133
[Edition](https://epigraphy.packhum.org/text/3133), c. 200 a.. Target context: `φιλοτιμως αγαθηι τυχηι δεδο]χθαι τει βουλ[ει επαινεσαι τον ταμιαν ---------] επαινεσαι δε και [τον γραμματεα --------- επαι]νεσαι δε και τον ι[ε`. Exact two-anchor query: `τον ταμιαν … επαινεσαι δε`.
Separate controls: left 676 other editions; right 343 other editions. Left example [PHI 2243](https://epigraphy.packhum.org/text/2243) (p. ante 387/6 a.): ` τογ γραμματεα της βολης εν ακροπολει ες δε την αναγραφην δονα ι τον ταμιαν εικοσι δραχμας`. Right example [PHI 50](https://epigraphy.packhum.org/text/50) (440-432 a.): `ις ος ----------------------- ειπε τα μεν αλλα καθαπερ νικομαχος επαινεσαι δε και περικλει και παραλοι και χσανθιπποι και τοις υεσιν απαναλισκ`. Joint: 40 occurrences, 17 distinct fillers. `των στρατιωτικων` ([3248](https://epigraphy.packhum.org/text/3248), no brackets in normalized match); `το δημου εκ των κατα ψηφισματα αναλισκομενων δραχμας` ([2300](https://epigraphy.packhum.org/text/2300), editorial brackets present); `του δημου τωι γραμματει της βουλης δραχμας` ([2325](https://epigraphy.packhum.org/text/2325), editorial brackets present); `του δημου` ([2343](https://epigraphy.packhum.org/text/2343), editorial brackets present);

The live old edition [IG II² 913](https://epigraphy.packhum.org/text/3133), l.2, has a missing treasurer's name, not a title. Current [IG II³ 1 1232](https://epigraphy.packhum.org/text/347527), 210–201/0 BC, supplies Ἡγησίαν Εὐωνυμέα, supported by the first listed prytanis (col. I). The l.3 secretary is also restored as Sopatros of Lamptrai using the first name there. Generic treasury formula candidates are inappropriate at this locus. Published restoration verified; no novelty.

## S16A046 — PHI 3282
[Edition](https://epigraphy.packhum.org/text/3282), date not supplied by local corpus. Target context: `---- ναλα ------------- αιδιω [-------- καθ ον δηπ]οτε τροπον ηιο ------------- κοινοις αλλα και [---------- πρυτα]νειαν μεχρι της [-------- επι απ`. Exact two-anchor query: `τροπον ηιο … κοινοις αλλα`.
Separate controls: left 0 other editions; right 1 other editions. Right example [PHI 230382](https://epigraphy.packhum.org/text/230382) (late 1st c. BC): `α ιδιωτ-------- ----------------οτε τροπον ηρο- ---------------- κοινοις αλλα και ----------------νειαν μεχρι της -------------- επι αποληιξιδ`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A047 — PHI 3305
[Edition](https://epigraphy.packhum.org/text/3305), date not supplied by local corpus. Target context: `α -------------- ου δηλος δε εσ[τιν --------] [-- κ]αι ευεργετων τ -------------- ευεργετης ε ---------------- ν παρα του ------------ [--- κα]ι παρ`. Exact two-anchor query: `ευεργετων τ … ευεργετης ε`.
Separate controls: left 1 other editions; right 0 other editions. Left example [PHI 230389](https://epigraphy.packhum.org/text/230389) (aft. 132 AD): `ην ημετεραν πολιν αριζηλως και πολλα- κις ο βασιλευς αυξανων και ευεργετων τ----ολ--πων ετι την -------- ευεργετησε---- λαμβανων υπερ -- ----`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A048 — PHI 3428
[Edition](https://epigraphy.packhum.org/text/3428), s. IV a.. Target context: `------- στεφανον και κοσμον -- τους βωμους και ξυλα -- ταις αρχουσαις ----- παρα των τρικωμων --- αργυριου 0 δραχμ --- τον τρικωμαρχ[ον --]`. Exact two-anchor query: `ταις αρχουσαις … παρα των`.
Separate controls: left 0 other editions; right 58 other editions. Right example [PHI 2262](https://epigraphy.packhum.org/text/2262) (undated): `υμβαλλεσθαι της βολης οτι δοκει τηι βοληι δεχεσθαι την συμμαχιαν παρα των χαλκιδεων τυχηι αγαθηι καθα επαγγελλονται οι χαλκιδης ομοσαι δε `. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A049 — PHI 3457
[Edition](https://epigraphy.packhum.org/text/3457), s. III a.?. Target context: `------- τους ι]εροποιους νεμειν τ -------------- ν της ηγεμονος σχυ ------------- ελοντας τα γερα ---------------.`. Exact two-anchor query: `ηγεμονος σχυ … ελοντας τα`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A050 — PHI 3460
[Edition](https://epigraphy.packhum.org/text/3460), date not supplied by local corpus. Target context: `αι της επικοσ[μησεως της] τραπεζης εμερισεν δε και εις τον οινον ------ ευτην δραχμας οκτω εποησεν δε και ------ ε[α]υτου και εμερισεν το αγ`. Exact two-anchor query: `τον οινον … ευτην δραχμας`.
Separate controls: left 1 other editions; right 0 other editions. Left example [PHI 3584](https://epigraphy.packhum.org/text/3584) (ante 178 p.): `η ποιων η φιλοτειμουμενος καταβαλλων μηνιαιαν την ορισθεισαν εις τον οινον φοραν εαν δε μη πληροι ειργεσθω της στιβαδος και ευτονειτωσαν οι`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A051 — PHI 3062
[Edition](https://epigraphy.packhum.org/text/3062), date not supplied by local corpus. Target context: `----- το]ις στρατευομε [νοις ------------------------] εφ ηγεμονιας [----------------- κοινηι τε τει πο]λει και ιδι [αι -------------------------------`. Exact two-anchor query: `εφ ηγεμονιας … κοινηι τε`.
Separate controls: left 1 other editions; right 19 other editions. Left example [PHI 347454](https://epigraphy.packhum.org/text/347454) (217/6 BC): ` ---------------------ις στρατευομε----------------------------- εφ ηγεμονιας ------------------ κοινει τε τει πολει και ιδιαι ---------------`. Right example [PHI 2619](https://epigraphy.packhum.org/text/2619) (undated): `επειδη ο δεινα ευνους ων διατελει -------- αθηναιοις κοινηι τε οτι αν δυνηται αγαθον ποων τον δημον τον αθηναιων και τους αφικν`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A052 — PHI 3110
[Edition](https://epigraphy.packhum.org/text/3110), date not supplied by local corpus. Target context: `δημωι ------] σουνιευς ειπεν υπερ ων απαγγελλ[ουσιν οι πρυτανεις της ---] δος υπερ των θυσιων ων [ε]θυον τα τ[ε προ των εκκλησιων τωι απο`. Exact two-anchor query: `πρυτανεις της … δος υπερ`.
Separate controls: left 381 other editions; right 4 other editions. Left example [PHI 2403](https://epigraphy.packhum.org/text/2403) (undated): `------------ --- αμ βουλωνται τος δε πρυτανεις της οινηιδος δουναι την ψηφον περι αυτων εν τηι πρωτηι εκκλησιαι ειν`. Right example [PHI 231045](https://epigraphy.packhum.org/text/231045) (undated): `ι ---- σουνιευς ειπεν υπερ ων απαγγελλουσιν οι πρυτανεις της --- δος υπερ των θυσιων ων εθυον τα τε προ των εκκλησιων τωι απολλωνι τωι προ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A053 — PHI 3175
[Edition](https://epigraphy.packhum.org/text/3175), ante 159 a.. Target context: `ικνυμενος και κα --------- [-------------- ευμ]ενη και φιλοτιμον ε -------------------- ι προτερον νεωστι ---------- [-------------- α]ποσταλεις των κοιν`. Exact two-anchor query: `φιλοτιμον ε … ι προτερον`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A054 — PHI 3220
[Edition](https://epigraphy.packhum.org/text/3220), post med. s. II a.. Target context: `ξεν τει [βουλει] --νιεαις φιλοκρατ[ους --- ειπεν] υπερ ων απαγγελλει --------- υπερ των θυσιων ων ε[θυσεν τ--- και] τει ειρηνηι γεγονεναι [τα `. Exact two-anchor query: `ων απαγγελλει … υπερ των`.
Separate controls: left 31 other editions; right 202 other editions. Left example [PHI 2993](https://epigraphy.packhum.org/text/2993) (undated): `τηι βουληι και τωι δημωι κραναος κτησιφωντος βησαιευς ειπεν περι ων απαγγελλει ο ιερευς του ασκληπιου περι της θυσιας ης εθυεν τωι ασκληπιωι κα`. Right example [PHI 268](https://epigraphy.packhum.org/text/268) (c. 420 a.): `νο τος αρχοντας οι αν αρχωσι το αργυριο το ες την ατελειαν τελεν υπερ των δημοτων και ες τα ιερα τα κοινα εν οσοισιν εστιωνται πλωθης οινο`. Joint: 12 occurrences, 6 distinct fillers. `ο δημαρχος ο ελευσινιων` ([3169](https://epigraphy.packhum.org/text/3169), no brackets in normalized match); `αριστοφανης ο υος της ιερειας της αγλαυρου` ([293642](https://epigraphy.packhum.org/text/293642), no brackets in normalized match); `ο αρχων` ([3149](https://epigraphy.packhum.org/text/3149), editorial brackets present); `ο ιερευς του ασκληπιου` ([3196](https://epigraphy.packhum.org/text/3196), editorial brackets present);

Live [IG II² 1000](https://epigraphy.packhum.org/text/3220), l.5, is a decree after mid-II BC concerning sacrifices to Eirene and an unnamed other deity. Multiple office formulas fit the left/right context; that does not identify reporter. Compare scholarly [discussion of the reported sacrifices](https://www.academia.edu/83795782/New_Aspects_of_Religion_in_Ancient_Athens), which describes the priest of an unknown god. The specific reporter needs separate ritual/line-length evidence; no new reading.

## S16A055 — PHI 3333
[Edition](https://epigraphy.packhum.org/text/3333), date not supplied by local corpus. Target context: `]ιταις απασι τον κ ---- ν ρυπαρον τοις οι [---- π]αντα ενοχλωσι τη ---- αμενην την ον [---- ει]ρημενοις --- ατλ-ο ------ ιενον απ ----- ν`. Exact two-anchor query: `ενοχλωσι τη … αμενην την`.
Separate controls: left 1 other editions; right 1 other editions. Left example [PHI 292227](https://epigraphy.packhum.org/text/292227) (ca. 209/210 AD): `------ ---------------ν ρυπαρον τοις οικ---- ------------- παντα ενοχλωσι τη ----- -----------------αμενην την ον------ --------------- ειρημ`. Right example [PHI 292227](https://epigraphy.packhum.org/text/292227) (ca. 209/210 AD): `ς οικ---- ------------- παντα ενοχλωσι τη ----- -----------------αμενην την ον------ --------------- ειρημενοις --------- ------------------`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A056 — PHI 3340
[Edition](https://epigraphy.packhum.org/text/3340), aet. imp.. Target context: `ι των αθη[νων --] --- ημιν την μεγαλ[ην ----] [ο εμο]ς πατηρ τουτων --------- ηλικιας η πολις. --- αιδ εις αθηναι θη[σεως η πριν πολις] [-- τ]`. Exact two-anchor query: `πατηρ τουτων … ηλικιας η`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A057 — PHI 3410
[Edition](https://epigraphy.packhum.org/text/3410), post med. s. IV a.. Target context: `ν τωι δη[μωι]. ευκαδμιδης ειπε ----------------- ν και τοις ηρωσιν ---------------- τα δοξαντα θυσιαν ---------------- υμενων των αγαθων [---------- `. Exact two-anchor query: `τοις ηρωσιν … τα δοξαντα`.
Separate controls: left 7 other editions; right 25 other editions. Left example [PHI 3250](https://epigraphy.packhum.org/text/3250) (undated): `υφ εαυτων εις τα γυμνασια φιλοπονιαν --------------------------- τοις ηρωσιν υπερ της πολεως ευτακτως και ευσχημονως ---------------------- τ`. Right example [PHI 2330](https://epigraphy.packhum.org/text/2330) (undated): ` θεοις και ταις σεμναις θεαις εαν συνενειγκηι αθηναιων τωι δημωι τα δοξαντα περι της συμμαχιας θυσιαν και προσοδον ποιησασθαι τελουμενων του`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A058 — PHI 3564
[Edition](https://epigraphy.packhum.org/text/3564), med. s. II p.. Target context: `ευς μελπομενο[υ --------] [---------------- ο]υν α δει τοις αττικοις ----------------------- ους κατα δυ[ναμ]ιν ------- [----------------- ε]ξαιρεσιν ποιο[υ`. Exact two-anchor query: `τοις αττικοις … ους κατα`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A059 — PHI 3568
[Edition](https://epigraphy.packhum.org/text/3568), s. II p.. Target context: `του κηρυκος ---------------- ιερεως της ομ[πνιας δημητρος -- του διος] του ελευθεριου --------`. Exact two-anchor query: `του κηρυκος … ιερεως της`.
Separate controls: left 9 other editions; right 2 other editions. Left example [PHI 3319](https://epigraphy.packhum.org/text/3319) (c. 117-138 p.): `ουτους ει μενοιεν μη πειθομενοι αποδοσθωσαν οι αργυροταμιαι μετα του κηρυκος τας υποθηκας εχοντων αυτας εξουσιαν λυσασθαι εξηκοντα ημερων πρω`. Right example [PHI 292870](https://epigraphy.packhum.org/text/292870) (2nd c. AD): `-----ντος ιερεως της ομονοιας των ελληνων και του ελευθεριου διος ιουλ θεμισωνος του `. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A060 — PHI 3681
[Edition](https://epigraphy.packhum.org/text/3681), c. 330 a.?. Target context: `---- το με]ν σιδηρουν το δε χ[αλκουν -------] [ο]ν και οβελισκω πα ---------- αι σιδηραι κατεαγυ[α]ι ---------- α[σ]πιδες δυο η μεν λε[υκη η δε`. Exact two-anchor query: `οβελισκω πα … αι σιδηραι`.
Separate controls: left 0 other editions; right 1 other editions. Right example [PHI 3873](https://epigraphy.packhum.org/text/3873) (med. s. IV a.): `ε - ---------- κεραιδιον επιδρ-ν -------- τουτων κατεαγ ---------αι σιδηραι -- σιδηραι σ- ------------ ς θωρακιο ---------- καδοι πιττινοι -`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A061 — PHI 3806
[Edition](https://epigraphy.packhum.org/text/3806), init. s. III a.. Target context: `ε --------- ανασαξι]μον στηλην εχον ερμαιικον εν το[ις εδαφεσι τοις ------ ωι γειτων] βορρα. καμινος δημοφιλου και ου αν [μετεχηι κοινου --`. Exact two-anchor query: `εδαφεσι τοις … ωι γειτων`.
Separate controls: left 19 other editions; right 26 other editions. Left example [PHI 3800](https://epigraphy.packhum.org/text/3800) (p. post 348/7 a.): `-----η σιμος διοδωρου παιαν --------------- επι θρασυμωι εν τοις εδαφεσι τοις ---------------- ερμαικον επι θρασυμωι ----------------- ωι γε β`. Right example [PHI 3456](https://epigraphy.packhum.org/text/3456) (undated): `ρρινουσιος και το κοινον δυαλεων την σακινην καλουμενην ετη δεκα ωι γειτων βορραθεν κηπος νοτοθεν ολυμπιοδωρου χωριον ηλιου ανιοντος οδος δ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A062 — PHI 2612
[Edition](https://epigraphy.packhum.org/text/2612), date not supplied by local corpus. Target context: `[οεδρευειν εις την πρωτην εκκλησιαν] προσαγαγε[ιν τους πρεσβεις των ------------] προς τον δημον [και χρηματισαι περι αυτων γνωμ]ην δε ξυνβαλλεσθ`. Exact two-anchor query: `πρεσβεις των … προς τον`.
Separate controls: left 23 other editions; right 342 other editions. Left example [PHI 2367](https://epigraphy.packhum.org/text/2367) (undated): `ς προξενους και ευεργετας του δημο το αθηναιων επαινεσαι δε τους πρεσβεις των αθηναιων τος πεμφθεντας και τος πρεσβεις τος εκ των συμμαχων και`. Right example [PHI 34](https://epigraphy.packhum.org/text/34) (448/7 a.): `ς οφελετο ο γραφσαμενος τεν τιμεν εαν φευγει τεν δε γραφεν ε ναι προς τον πολεμαρχον μενι γαμελιονι εαν δε τις αμφισβετει ----------------`. Joint: 2 occurrences, 2 distinct fillers. `θηβαιων` ([347880](https://epigraphy.packhum.org/text/347880), no brackets in normalized match); `τηνιων` ([2684](https://epigraphy.packhum.org/text/2684), editorial brackets present);

Two different ethnics (Tenians and Thebans) fit generic embassy formula. The first is supplied, the second survives in another document. Neither implies that embassy is the same. Do not substitute an ethnic without geopolitical/date evidence.

## S16A063 — PHI 3081
[Edition](https://epigraphy.packhum.org/text/3081), fin. s. III a.. Target context: `------ ντος του δημου [του αθηναιων ------ του κοινου] των βοιωτων ---------------- τας δικας --------------- των λαμιεων [----------- παραγενομ]ενο`. Exact two-anchor query: `των βοιωτων … τας δικας`.
Separate controls: left 2 other editions; right 26 other editions. Left example [PHI 2463](https://epigraphy.packhum.org/text/2463) (init. s. IV a.?): ` στρατηγοι οπως μηδ υφ ενος αδικωνται ειναι δε πασι τοις φευγοσι των βοιωτων την ατελειαν το μετοικιου καλεσαι δε και επι ξενια τος μετα ----`. Right example [PHI 10](https://epigraphy.packhum.org/text/10) (undated): `τι αμ μεν αθηνησι ξυμβολαιον γενηται προς φασηλιτων τινα αθηνησι τας δικας γιγνεσθαι παρα τωι πολεμαρχωι καθαπερ ιοις και αλλοθι μηδε αμο τ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A064 — PHI 3290
[Edition](https://epigraphy.packhum.org/text/3290), init. aet. imp.. Target context: `δ[ημος] [καισαρ]ι σεβαστωι πραττεσθα[ι --] --- ων ταις εναις τιμαις ------ εται την μεν δωδεκατ[ην] ---- γενεθλιον εορταζει[ν --] [-- απο]`. Exact two-anchor query: `εναις τιμαις … εται την`.
Separate controls: left 1 other editions; right 1 other editions. Left example [PHI 233286](https://epigraphy.packhum.org/text/233286) (22/1 a.): `κρατορι καισαρι σεβαστωι πραττεσθαι ----------- ---------ων ταις εναις τιμαις γ------------ ---------εται την μεν δωδεκατην βοηδρομιωνος καισα`. Right example [PHI 233286](https://epigraphy.packhum.org/text/233286) (22/1 a.): `----------- ---------ων ταις εναις τιμαις γ------------ ---------εται την μεν δωδεκατην βοηδρομιωνος καισαρος γενεθλιον εορταζειν θυσιαις `. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A065 — PHI 3334
[Edition](https://epigraphy.packhum.org/text/3334), init. s. III p.?. Target context: `]νιουν προφασει χρησαμ[ενος --] [του ρω]μαιων αιραριου και εξεστω ------ ην ποιουσι την τειμην εις -- [--- προς ε]με εισηγησαμενον ε -----`. Exact two-anchor query: `και εξεστω … ην ποιουσι`.
Separate controls: left 5 other editions; right 2 other editions. Left example [PHI 4740](https://epigraphy.packhum.org/text/4740) (undated): `ισθωσις και στερεσθω των ξυλων και του κεραμου και των θυρωματων και εξεστω τοις οργεωσι μισθουν οτωι αν βουλωνται εαν δε τις εισφορα γινητα`. Right example [PHI 233287](https://epigraphy.packhum.org/text/233287) (s. I p.): `χρησαμε νος -------- του ρωμαιων αιραριου και εξεστω ------------ην ποιουσι την τειμην εις ------------- εμε εισηγησαμενων ε ---------------`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A066 — PHI 3563
[Edition](https://epigraphy.packhum.org/text/3563), init. aet. imp.. Target context: `[--- ει]πεν δεδοχθαι λ --------- ευανθους ο καθ[εστως ---] [--- ζω]πυρος ως νομιζετ[αι ----] ---- `. Exact two-anchor query: `δεδοχθαι λ … ευανθους ο`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A067 — PHI 3675
[Edition](https://epigraphy.packhum.org/text/3675), c. 340 a.. Target context: `]ο[υ οι επι --- αρχοντος --- και] συναρχοντες τ[αμιαις τοις επι --- αρχοντος ουκ οντα] εν τηι παραδοσ[ει ηι αυτοι παρελαβον ------] α τ`. Exact two-anchor query: `τοις επι … αρχοντος ουκ`.
Separate controls: left 52 other editions; right 3 other editions. Left example [PHI 392](https://epigraphy.packhum.org/text/392) (404/3 a.): ` τττ ηη--- επι της οινειδος εκτης πρυτανευοσης ------ ---------- τοις επι της οινειδος αρχοσιν ες τ-ν --------------------------------- --`. Right example [PHI 3693](https://epigraphy.packhum.org/text/3693) (undated): ` ------ στεφανοι χρυσοι ους προσπαρεδοσαν ταμιαι οι επι αρχιππου αρχοντος ουκ επιγραψαντες ουτε τον αρχοντα εφ ου ανετεθησαν ουτε τον αναθεντα`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A068 — PHI 2517
[Edition](https://epigraphy.packhum.org/text/2517), date not supplied by local corpus. Target context: `-------- εις δε αναγραφην της στηλης δουναι τον ταμιαν του δημου --- δραχμας εκ τω]ν εις τ[α κατα ψηφισματα αναλισκομενων] τωι δημωι ο`. Exact two-anchor query: `του δημου … δραχμας εκ`.
Separate controls: left 1176 other editions; right 250 other editions. Left example [PHI 2323](https://epigraphy.packhum.org/text/2323) (undated): `αιων και τος συμμαχους ειναι δε συμμαχος αυτον και τους εκγονους του δημου του αθηναιων ες τον αει χρονον επι τοισδε εαν τις ιηι επι την χω`. Right example [PHI 2240](https://epigraphy.packhum.org/text/2240) (undated): `πολει ες δε την αναγραφην δοναι τος ταμιας των της θεο τριακοντα δραχμας εκ των δεκα ταλαντων καλεσαι δε πα--------ον και επι ξενια ες το πρ`. Joint: 31 occurrences, 9 distinct fillers. `δουναι εις την αναγραφην` ([2438](https://epigraphy.packhum.org/text/2438), editorial brackets present); `εικοσι` ([2494](https://epigraphy.packhum.org/text/2494), editorial brackets present); `ταμιας` ([2505](https://epigraphy.packhum.org/text/2505), editorial brackets present); `δδδ` ([2614](https://epigraphy.packhum.org/text/2614), editorial brackets present);

Many numeral or amount expressions occur in otherwise matching decrees, but all joint examples contain at least one editorial bracket. Honorary expenditure is not a constant and a formula does not identify the lost amount.

## S16A069 — PHI 2728
[Edition](https://epigraphy.packhum.org/text/2728), date not supplied by local corpus. Target context: `ιοικ[ησει αναγραψαι δε τοδε το ψηφι]σμα τον γρ[αμματεα του δημου εν στηληι λ]ιθινει και [στησαι εν ακροπολει εις δε τη]ν αναγραφη[ν της στηλης δουναι τον ταμια]ν του δημου [---- δραχμας εκ των εις τα κατα] ψηφισματ[α αναλισκομενων τωι δημωι].`. Exact two-anchor query: `του δημου … δραχμας εκ`.
Separate controls: left 1176 other editions; right 250 other editions. Left example [PHI 2323](https://epigraphy.packhum.org/text/2323) (undated): `αιων και τος συμμαχους ειναι δε συμμαχος αυτον και τους εκγονους του δημου του αθηναιων ες τον αει χρονον επι τοισδε εαν τις ιηι επι την χω`. Right example [PHI 2240](https://epigraphy.packhum.org/text/2240) (undated): `πολει ες δε την αναγραφην δοναι τος ταμιας των της θεο τριακοντα δραχμας εκ των δεκα ταλαντων καλεσαι δε πα--------ον και επι ξενια ες το πρ`. Joint: 31 occurrences, 9 distinct fillers. `δουναι εις την αναγραφην` ([2438](https://epigraphy.packhum.org/text/2438), editorial brackets present); `εικοσι` ([2494](https://epigraphy.packhum.org/text/2494), editorial brackets present); `ταμιας` ([2505](https://epigraphy.packhum.org/text/2505), editorial brackets present); `δδδ` ([2614](https://epigraphy.packhum.org/text/2614), editorial brackets present);

Same recurrent financial formula as 2517, but distinct target document. Different amounts occur, so the lost numerical value cannot be recovered by majority vote.

## S16A070 — PHI 2847
[Edition](https://epigraphy.packhum.org/text/2847), s. IV a.. Target context: `--- αποντο βασι ------ αιον και ποτ ------ ναιον οι πο νει ------ εν[-]με[-]ων των εν `. Exact two-anchor query: `αποντο βασι … αιον και`.
Separate controls: left 0 other editions; right 1 other editions. Right example [PHI 291908](https://epigraphy.packhum.org/text/291908) (ca. 330 BC): `εν τωι μεθ εαυτον δημαρχωι θουκυδιδει τωπεηον------- επαινεσαι --αιον και στεφανωσαι χρυσωι στεφανωι απο δραχμων αρετης ενεκα και δικαιοσυ`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A071 — PHI 2892
[Edition](https://epigraphy.packhum.org/text/2892), date not supplied by local corpus. Target context: `------------- ς της φαλλαγ[ωγιας ----------------]α ην της αυτου ------------------ σκευην και επ------------------ τος χρειαμ π[αρεχ ---------------`. Exact two-anchor query: `της αυτου … σκευην και`.
Separate controls: left 6 other editions; right 1 other editions. Left example [PHI 6657](https://epigraphy.packhum.org/text/6657) (med. s. IV a.): `φανοστρατος --- δηλοφανης ανεθηκε χολαργευς εικονα τηνδε της αυτου θυγατρος --- ευξαμενης λυσιμαχηι γαρ μητρι --------- χειρα μεγας`. Right example [PHI 347802](https://epigraphy.packhum.org/text/347802) (278/7 BC): `της φαλλαγωγιας ----------------λην της αυτου -------------------σκευην και επ-------------------τος χρειαμ παρεχ-------------------τος της `. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A072 — PHI 3264
[Edition](https://epigraphy.packhum.org/text/3264), ante med. s. I a.. Target context: `-------- επετελεσεν ----------------- οπως λαβωσι ---------------- εν τωιδε τωι ψηφισματι λ ----------- μενων προνοει[σθαι -------`. Exact two-anchor query: `οπως λαβωσι … εν τωιδε`.
Separate controls: left 0 other editions; right 6 other editions. Right example [PHI 2425](https://epigraphy.packhum.org/text/2425) (undated): `λ -δε-- α --- ωι εν τωι θαργελιωνι μηνι και απαγειν ---- παρα τα εν τωιδε τωι ψηφισματι γεγραμμενα και αλλο αγαθον οτι αν δυνηται -- το δε`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A073 — PHI 3346
[Edition](https://epigraphy.packhum.org/text/3346), med. s. II a.. Target context: `------- ως μηδεις ----------------- σι ψαφισμα βουλ[ας] σμινθι[ου ---] ----- αθηναιων κατασταντες ε -`. Exact two-anchor query: `ως μηδεις … σι ψαφισμα`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A074 — PHI 3465
[Edition](https://epigraphy.packhum.org/text/3465), post med. s. IV a.. Target context: ` φοιτωντας οταν ο [------------- αναγραψαι δε] τοδε το ψηφισμα ι ------------------ χοντι τοις φυλετ[αις -------------- τα ονομα]τα των λαμπαδη[φορων`. Exact two-anchor query: `ψηφισμα ι … χοντι τοις`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A075 — PHI 3558
[Edition](https://epigraphy.packhum.org/text/3558), med. s. I? a.. Target context: `αι τοις λ -------- ι κυριας επειδ[η ---] ---- ονο- τηι δεκατηι κ ---------- νος θυσιαν ----------- εστιν -----.`. Exact two-anchor query: `δεκατηι κ … νος θυσιαν`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A076 — PHI 3571
[Edition](https://epigraphy.packhum.org/text/3571), s. II/III p.. Target context: `γονο[ις ----] --- νε μεν πρεσβ[ειαν την ----] ---- να- τουτων υ ------------ σου μνησθην --------- μαλλον η δικαιον η -------- ος ην και η του `. Exact two-anchor query: `τουτων υ … σου μνησθην`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A077 — PHI 3576
[Edition](https://epigraphy.packhum.org/text/3576), med. s. IV a.. Target context: `ιει -------- ---ε-αεξεμ ------- --στου οιος τ[----- σκ]ελος δεξιον ------ του οιος τω[ν -----] ματων θυομενω[ν -----] ου αμ βοληται ο[ιος`. Exact two-anchor query: `ελος δεξιον … του οιος`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A078 — PHI 2686
[Edition](https://epigraphy.packhum.org/text/2686), date not supplied by local corpus. Target context: `λυ[βδ ---] ---- ου 0 ταλαντων ποη[ς ----] --- προς την χρειαν τ ---------- κριους και πυργ[ους ------] --- ους τοπους εκ ------------ σκευασ`. Exact two-anchor query: `χρειαν τ … κριους και`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A079 — PHI 3288
[Edition](https://epigraphy.packhum.org/text/3288), fin. s. I a.. Target context: `ν επι --- αρχοντος δια την επιμελειαν και φρονη]σιν ην εσχεν τιο ------------------- νικανωρ α -----------------------.`. Exact two-anchor query: `εσχεν τιο … νικανωρ α`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A080 — PHI 3301
[Edition](https://epigraphy.packhum.org/text/3301), init. s. III p.. Target context: `ην [-- ε]νγεινεσθαι -- ν μηδενος -- ν των γεωρ[γ -] -- λιν συνκτη --- εισης αυ [- πολ]ιτων εις την -- δημος ο α[θη -] -- ν υποπειπτε[`. Exact two-anchor query: `λιν συνκτη … εισης αυ`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A081 — PHI 3310
[Edition](https://epigraphy.packhum.org/text/3310), med. s. I a.. Target context: `ιρημ[ενων -----] ---------- τετευχεν ----------------- υην πεποιη ---------------- υμων τον δ -------------- ιωμενον και ------ [-------- γ]εγραφα`. Exact two-anchor query: `υην πεποιη … υμων τον`.
Separate controls: left 0 other editions; right 1 other editions. Right example [PHI 230108](https://epigraphy.packhum.org/text/230108) (98/7 BC): ` ----------- ----υ ην πεποιηνται επιμελειαν --------- ---------- υμων τον δ----------- -------- τιμωμενον και ----------- ---- το αντιγραφ`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A082 — PHI 3422
[Edition](https://epigraphy.packhum.org/text/3422), fin. s. IV a.?. Target context: ` ------- η ιε]ρεια αναθηματα αν[εθηκεν τηι αθηναι] τηι ιππιαι τη ----------- ην κοιτον [------------- α]ργυ[ρ]-.`. Exact two-anchor query: `ιππιαι τη … ην κοιτον`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A083 — PHI 3514
[Edition](https://epigraphy.packhum.org/text/3514), c. 230 a.. Target context: ` επι σο[υν]ιου [εις δε την αναγραφην και την] αναθεσιν της στηλης [και την ποιησιν των στ]εφανων μερισαι το γ[ε]νομε[νον αναλωμα τον δημαρ]χον εκ του κοινου ελε[σθαι] δε [δυο ανδρας οιτινες] επιμελησονται της [αν]α[γορευσεως των στεφαν]ων και της αναθεσεως της στηλης --------- θεν οιδε ειρεθησαν εχεστρατος [--- κηφισ]οδοτος χολλειδης. αθην`. Exact two-anchor query: `της στηλης … θεν οιδε`.
Separate controls: left 617 other editions; right 0 other editions. Left example [PHI 2297](https://epigraphy.packhum.org/text/2297) (undated): `ηφισμα τον γραμματεα της βολης εν ακροπολει εις δε την αναγραφην της στηλης δοναι τον ταμιαν ------`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A084 — PHI 3521
[Edition](https://epigraphy.packhum.org/text/3521), fin. s. III a.?. Target context: `------------ ν επιμελ[ειται ---------------] ------- ι των προσκ ------------------------- εμους τοι ------------------------- ηθεισιν οπο ----------------`. Exact two-anchor query: `των προσκ … εμους τοι`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A085 — PHI 2697
[Edition](https://epigraphy.packhum.org/text/2697), date not supplied by local corpus. Target context: `[-- συ]νετρ[ιηραρχ ------ ανηλωκως εκ] των ιδιων ----------- και τοις συμ[μαχοις ---- επ αναξικρατ]ους αρχοντος εις τας ----`. Exact two-anchor query: `των ιδιων … και τοις`.
Separate controls: left 163 other editions; right 499 other editions. Left example [PHI 2397](https://epigraphy.packhum.org/text/2397) (undated): `---------------α-ο --------------- --------- αθηναιων περι δε των ιδιων -------- -------- δημου του αθηναιων πενψα --------- -----------`. Right example [PHI 6](https://epigraphy.packhum.org/text/6) (ante 460 a.): ` ακοσια απλει τα δε η εκοσια διπλει σπονδας ειναι τοισι μυστεσιν και τοις εποπτεισιν και τοις ακολουθοισιν και χρεμασιν τον οθνειον και αθ`. Joint: 1 occurrences, 1 distinct fillers. `του κοσμητου διετελεσαν πειθαρχουντες αυτωι τε` ([235559](https://epigraphy.packhum.org/text/235559), no brackets in normalized match);

Live [IG II² 479](https://epigraphy.packhum.org/text/2697) 305/4 BC describes a benefactor's naval/military expenses. The sole matching PHI235559 instead concerns ephebes in 116/5 BC, their director's own expenses and compliance with trainers. The historical actors and grammar differ. Explicitly reject the match.

## S16A086 — PHI 2769
[Edition](https://epigraphy.packhum.org/text/2769), date not supplied by local corpus. Target context: ` -------- -ν και τους αλλους τ[ους -------] τας εν τει πολει τηι --------- ονος του παρ αντιγο[νου ------] το και διεσωισεν κα --------- [`. Exact two-anchor query: `πολει τηι … ονος του`.
Separate controls: left 7 other editions; right 3 other editions. Left example [PHI 230094](https://epigraphy.packhum.org/text/230094) (307-301 BC): `ρχεν--- - -ν και τους αλλους των πολιτων τους ενοικουντας εν τει πολει τηι --------------------- ----- ονος του παρ αντιγονου -------------`. Right example [PHI 4213](https://epigraphy.packhum.org/text/4213) (undated): `ου -------ως παιδοτριβουντος θεομνηστου --------ς ηγεμονος ------ονος του θεοδωρου αθμονεως οπλομαχου ----ου του νικιου ------εεως γραμματ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A087 — PHI 3143
[Edition](https://epigraphy.packhum.org/text/3143), c. init. s. II a.. Target context: `ουλης εις τον δημον οτι δοκει τηι βουληι επαι]ν[ε]σ[αι τον δεινα --------- ς ενεκεν και] [ευ]νο[ιας της προς τον δημον τον αθηναιων δεδοσθ`. Exact two-anchor query: `τον δεινα … ς ενεκεν`.
Separate controls: left 18 other editions; right 0 other editions. Left example [PHI 2663](https://epigraphy.packhum.org/text/2663) (undated): `τον δεινα οιναιον η βουλη και ο δημος`. Joint: zero bounded full-phrase matches. Only one flank recurs; cannot bridge the gap. No restoration established.

## S16A088 — PHI 3524
[Edition](https://epigraphy.packhum.org/text/3524), c. fin. s. III a.. Target context: `[---- χειροτονηθει]ς δε και στρατηγος [---------- ε]πι την χωραν την [παραλιαν --------] κατα την χωραν ------------- τους επι καλ[- αρχοντος ------- πεφρ]οντικεν ------------------`. Exact two-anchor query: `την χωραν … τους επι`.
Separate controls: left 97 other editions; right 181 other editions. Left example [PHI 2262](https://epigraphy.packhum.org/text/2262) (undated): `ενος παρα τα δογματα των συμμαχων εαν δε τις ιηι επι πολεμωι επι την χωραν -----------`. Right example [PHI 2425](https://epigraphy.packhum.org/text/2425) (undated): `φο-- οροντου προς το----οπο---χων οι φ --------- τους θεσμοθετας τους επι καλλιμαχου αρχοντος --- βουλεον α χοδιο ----- αθηναιων η των συμ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A089 — PHI 3300
[Edition](https://epigraphy.packhum.org/text/3300), s. II/III? p.. Target context: `[επι ---]μου αρχ[οντος -----] ------ ων εν αστει ---------- να κοινα τ ------- [τοις θε]οις τωι τε ελ[ευθεριωι διι] [και --`. Exact two-anchor query: `εν αστει … να κοινα`.
Separate controls: left 162 other editions; right 1 other editions. Left example [PHI 6](https://epigraphy.packhum.org/text/6) (ante 460 a.): `μυστας τος ελευσινι --- -ενος εν τει αυλει εντος το ηιερο τος δε εν αστει ------- - εν τοι ελευσινιοι τον επι τοι βομοι ιερεα και τον φαιδ`. Right example [PHI 233293](https://epigraphy.packhum.org/text/233293) (203 p.?): `ι -----μου αρχοντος -------- --------ων εν αστει -------- -------να κοινα τ---------- -- θεοις τωι τε ελευθεριωι διι και --- ------ιωι και`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A090 — PHI 4158
[Edition](https://epigraphy.packhum.org/text/4158), date not supplied by local corpus. Target context: ` του δημου] [ερεχθ]ηιδος [θεοξ]ενος [ευ]ωνυμευς αρινος κηφισιευς χαρικλειδης --- αιγειδος αριστομηδης κολλυτευς υπερειδης κολλυτε[υς] χαριδημ[ος] αλ[α]ιε[υς`. Exact two-anchor query: `κηφισιευς χαρικλειδης … αιγειδος αριστομηδης`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A091 — PHI 4466
[Edition](https://epigraphy.packhum.org/text/4466), c. 230 p.. Target context: `--- [α]θηνοδω[ρ]ος λεωνιδης νυνφας ---- υποσωφρονισται ζωσιμος ξενοφων γενεθλις επαγαθος ευτυχος νεικηφορος ---- αρχα`. Exact two-anchor query: `λεωνιδης νυνφας … υποσωφρονισται ζωσιμος`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A092 — PHI 4636
[Edition](https://epigraphy.packhum.org/text/4636), post med. s. IV a.. Target context: `ος κλεοξενος ευθυδημος ναυστρατος κλεανδρος ραμνουσιοι αριστογενης λαχης [---] καλλιστρατος προκλης θεαγγελος.`. Exact two-anchor query: `αριστογενης λαχης … καλλιστρατος προκλης`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A093 — PHI 4049
[Edition](https://epigraphy.packhum.org/text/4049), init. s. III p.. Target context: `αζην] διονυσιος πιστου --- αφροδεισιος ηλιοδωρο[υ ---] ζωπυρος ηρακλεωνος --- αιλιος δημοσθενης ---.`. Exact two-anchor query: `ζωπυρος ηρακλεωνος … αιλιος δημοσθενης`.
Separate controls: left 1 other editions; right 1 other editions. Left example [PHI 231331](https://epigraphy.packhum.org/text/231331) (init. s. III p.): `ων ευμενους αζην διονυσιος πιστου ---- αφροδεισιος ηλιοδωρου --- ζωπυρος ηρακλεωνος ---- αιλιος δημοσθενης ----`. Right example [PHI 231331](https://epigraphy.packhum.org/text/231331) (init. s. III p.): `ος πιστου ---- αφροδεισιος ηλιοδωρου --- ζωπυρος ηρακλεωνος ---- αιλιος δημοσθενης ----`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A094 — PHI 4681
[Edition](https://epigraphy.packhum.org/text/4681), c. 140 a.. Target context: `-] ευαγιων αλκετου κ[οθωκιδης] δημεας δημεου αλα[ιευς] σωσικρατης ελλανδρου --- σφαιρος αργαιου ο ---.`. Exact two-anchor query: `σωσικρατης ελλανδρου … σφαιρος αργαιου`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A095 — PHI 3980
[Edition](https://epigraphy.packhum.org/text/3980), fin. s. IV a.. Target context: `ρμαντιδο[υ] [κ]ονθυλιδα[ι] χαιρεας μελησιππου οαθεν -- οδημος δεικιρου ------ πρασιεις αριστοκλης αριστοκλειδου --χαρ---ρυς αγγελεις θεογενης ερ[γ]οφιλο`. Exact two-anchor query: `οδημος δεικιρου … πρασιεις αριστοκλης`.
Separate controls: left 2 other editions; right 2 other editions. Left example [PHI 230918](https://epigraphy.packhum.org/text/230918) (c. 330 a.): `τρατου ετεανδρος αρμαντιδου κονθυλιδαι χαιρεας μελησιππου οαθεν -οδημος δεικιρου πρασιεις αριστοκλης αριστοκλειδου --αυχαρ--ρυς ------- αγγελεις `. Right example [PHI 230918](https://epigraphy.packhum.org/text/230918) (c. 330 a.): ` αρμαντιδου κονθυλιδαι χαιρεας μελησιππου οαθεν -οδημος δεικιρου πρασιεις αριστοκλης αριστοκλειδου --αυχαρ--ρυς ------- αγγελεις θεογενης εργοφιλου μ`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A096 — PHI 4057
[Edition](https://epigraphy.packhum.org/text/4057), c. 210 p.. Target context: `---- ς στ[ρ]ατωνος ---- δοτος [--- κ]λυμενο[ς] [-- απα]τουριος ελεσφορος --- λειδης αβασκαντου -- λ αττικος [κο]ιντος [ατ]τικος αφροδεισιου -- πινδαρ`. Exact two-anchor query: `τουριος ελεσφορος … λειδης αβασκαντου`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A097 — PHI 4062
[Edition](https://epigraphy.packhum.org/text/4062), date not supplied by local corpus. Target context: `- κλεους - ανας - ιου - του - σιγε - αιευς - χιδου επι αρχοντος κασιανου ----- στρατηγουντος επι τα ο[πλα ----] οι πρυτανεις της αδριαν[ιδος φυλης τειμ`. Exact two-anchor query: `αρχοντος κασιανου … στρατηγουντος επι`.
Separate controls: left 5 other editions; right 81 other editions. Left example [PHI 4465](https://epigraphy.packhum.org/text/4465) (undated): `--- ρω επι αρχοντος κασιανου - ο κοσμητης των εφηβων ----- αντ ---`. Right example [PHI 3271](https://epigraphy.packhum.org/text/3271) (undated): ` επι --- αρχοντος ενιαυτω καταπεπτωκοτ -------------- επι ηρωδου στρατηγουντος επι τους οπλειτας ---- αρχοντος ενιαυτω κα ------------------- ου πα`. Joint: zero bounded full-phrase matches. Both flanks recur independently but never jointly with the tested intervening span; no constrained filler. No restoration established.

## S16A098 — PHI 4267
[Edition](https://epigraphy.packhum.org/text/4267), date not supplied by local corpus. Target context: `ευοδος αφροδεισιου νεικητης αριστοκλεους αλεξανδρος ος αττικιων εραστου ------ ελευσινιου ζωσιμος διονυσιος αττικιων δημυλας ηρας ζωσιμας ειρηναις παραμ`. Exact two-anchor query: `αττικιων εραστου … ελευσινιου ζωσιμος`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A099 — PHI 4269
[Edition](https://epigraphy.packhum.org/text/4269), date not supplied by local corpus. Target context: `δια βιου αλκιδα[μος και -------- τειμη]σαντες ανεθεσαν γυμνασιαρχος ιουνιος [-------- γυμνασιαρχος ο δεινα βερε]νεικιδης γυμνασιαρχος αντωνιος απολλων[----`. Exact two-anchor query: `γυμνασιαρχος ιουνιος … γυμνασιαρχος ο`.
Separate controls: left 0 other editions; right 0 other editions. Joint: zero bounded full-phrase matches. Neither exact flank recurs elsewhere; no lexical comparator in tested corpus. No restoration established.

## S16A100 — PHI 291989
[Edition](https://epigraphy.packhum.org/text/291989), 327/6 BC. Target context: `------ παιδων ενικα ------ αιξωνευς εχορηγει [--- οπο]υντιος εδιδασκεν εγεατης ηυλει ηγη[μ]ων ηρ[χ]`. Exact two-anchor query: `παιδων ενικα … αιξωνευς εχορηγει`.
Separate controls: left 19 other editions; right 1 other editions. Left example [PHI 5302](https://epigraphy.packhum.org/text/5302) (undated): `οινηις παιδων ενικα απολλοδωρος πασιωνος αχαρνευς εχορηγει λυσιαδης αθηναιος εδιδασκ`. Right example [PHI 5303](https://epigraphy.packhum.org/text/5303) (med. s. IV a.): `κεκροπις παιδων ενικα κτησιππος χαβριου αιξωνευς εχορηγει δα-- ηυλει`. Joint: 1 occurrences, 1 distinct fillers. `κτησιππος χαβριου` ([5303](https://epigraphy.packhum.org/text/5303), editorial brackets present);

**Review lead, not a restoration.** Live [SEG 23:104](https://epigraphy.packhum.org/text/291989), 327/6 BC; [IG II³ 4 464](https://epigraphy.packhum.org/text/359992) leaves the choregos name blank, reconstructs Kekropis as winning tribe, and identifies two joined pieces from a white-marble tripod base. [AIO](https://atticinscriptions.com/inscription/AgelidisWeihgeschenke/59) explains that the surviving demotic Aixone implies Kekropis. The sole other exact formula hit is [IG II² 3040](https://epigraphy.packhum.org/text/5303), now [IG II³ 4 465](https://epigraphy.packhum.org/text/359993), ca.330–325 BC, a *distinct* Pentelic-marble architrave block from the south Acropolis wall. It reads Ktesippos son of Chabrias as victorious sponsor of Kekropis' boys, and supplies Aixone demotic. Same competition, overlapping date, same deme and same tribe constrain the conjecture. However, [a scholarly publication hosted by Ca' Foscari University, p.81 n.96](https://iris.unive.it/retrieve/3d474c42-12a3-4566-883c-927e1e7cc52c/956134-1194858.pdf#page=82) explicitly treats 327/6 as excluded from Ktesippos's possible victory dates, considering it occupied by another victor. That is contrary to the conjecture, though the quoted exclusion itself does not supply the anonymous name. Current editions distinguish physical monuments and do not claim same victor. Need to check SEG 26.215, precise original dimensions and rationale for excluding 327/6; absence of a measured missing name and possibility of two different years prevent treating this as recovered. AIO separately gives possible director and pipe-player candidates, already published: no claim of novelty for those.

**Original-copy follow-up (root review):** C. Wordsworth's second edition (1837), [printed p. 141, actual page scan](https://archive.org/details/athensatticajour00word/page/n174/mode/2up), was visually checked. His red/black presentation supplies portions of the letters and gives no demotic for Ktesippos; he records the first two letters ΔΑ in the following name. The demotic in modern IG II³ 4 465 is editorial, supported by the known family, not a second independently preserved location marker. AIO identifies the epistyle as now lost and notes its full monument cannot be reconstructed. Neither the 1837 copy nor current editions establish the 327/6 date or a physical link to the extant tripod base. The rival chronological assumption is explicitly in Alessandro Maggio's doctoral thesis, not a direct reading of a different sponsor. This remains a conditional contextual hypothesis, not a new restoration or an excluded possibility proved false.
