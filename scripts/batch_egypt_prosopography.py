#!/usr/bin/env python3
"""Targeted prosopography checks on Egyptian and Nubian epigraphic damage."""
import argparse,json,re
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus));R=[(x,re.sub(r'[\[\]()]','',x['text'])) for x in D if x.get('region_sub')=='Egypt and Nubia']
Q=[
(216693,'Arouerios provenance',r'αρουηρι[α-ω]*.{0,40}μουχεντ'),
(216693,'Tapiomis Harpaetis',r'ταπιωμι[α-ω]*.{0,35}αρπαητ'),
(217441,'Paul son Theophilos both presbyters',r'παυλ[α-ω]*.{0,45}πρεσβυτερ[α-ω]* υιος θεοφιλου πρεσβυτερ'),
(217441,'Jacob martyr',r'ιακωβ[α-ω]* μαρτυρ'),
(217745,'bishop Apa Kallinikos',r'επισκοπ[α-ω]* απα καλλινικ'),
(217745,'tower renewal',r'ανενεωθη ο πυργος'),
(217982,'Valerius Apollinarius procurator',r'ουαλερι[α-ω]* απολλιναρι[α-ω]* επιτροπ'),
(217982,'Marcus Aurelius Severus beneficiarius',r'μαρκο[α-ω]* αυρηλι[α-ω]* σεουηρ[α-ω]*.{0,35}βενεφικιαρ'),
(218105,'Harpokration name',r'αρποχρατιων'),
(218105,'Isis myrionymos and Serapis',r'σαραπιδι και εισιδι μυριωνυμ'),
(218124,'ship cargo priest',r'ιερεω[α-ω]* γομου'),
(218124,'Poursepmounes',r'πουρσεπμουν'),
(218131,'Publius Apuleius Valens',r'ποπλι[α-ω]* αποληι[α-ω]* ουαλεντ'),
(218131,'Thracian or Theban cohort cavalry',r'χωρτης θηβαιων τυρμης'),
(218140,'Valerius C- centuria Livios',r'ουαλερι[α-ω]* κε.{0,9}ρρα εκατονταρχιας λιβι'),
(218140,'Agrippa centuria Antonius',r'αγριππ[α-ω]* εκατονταρχιας αντωνι'),
(218166,'Verecundus soldier',r'ουερηκουνδ[α-ω]* στρατιωτ'),
(218166,'Gaius Numicius',r'γαι[α-ω]* [α-ω]*υμικι'),
(218218,'Julius Crispus',r'ιουλι[α-ω]* κρισπ'),
(218218,'turma Mochlos',r'τυρμης μοχλου'),
(218232,'Valerius Apollinarius',r'ουαλερι[α-ω]* απολλιναρ'),
(218232,'unit Lusitanians',r'σπιρης λουσιταν'),
(218277,'second Thracian cohort',r'β θρακων'),
(218277,'Diodoros soldier',r'διωδωρ[α-ω]* στρ'),
(218284,'Domitian/Nerva Valerius',r'ουαλερ[α-ω-]*.{0,65}καιασλουτ'),
(218284,'Nerva year at Mandoulis',r'μανδουλ[α-ω]*.{0,65}ετους νερου'),
(218301,'Antonius Valerianus father Longus',r'αντωνι[α-ω]* ουαλεριαν[α-ω]*.{0,35}αντωνι[α-ω]* λονγ'),
(218301,'Athēnarios',r'αθηναρι[α-ω]*'),
(218322,'decurions Commagene',r'δεκουρειων.{0,45}κομμαγην'),
(218322,'writer Perentius soldier',r'περεντι[α-ω]* στρατιωτ'),
(218324,'Lucius -entius Campanus',r'λουκι[α-ω]* [α-ω-]*εντι[α-ω]*.{0,25}καμπαν'),
(218324,'Campanus and Antonios',r'καμπαν[α-ω]* και αντων'),
(218544,'Sosandros Aitolos',r'σωσανδρ[α-ω]* αιτωλ'),
(218544,'ilarch and hipparch',r'ιλαρχ[α-ω]* και ιππαρχ'),
(219143,'Horos and Tearthos brothers',r'ωρου και τεαροως αδελφ'),
(219143,'palace selected machimoi',r'περι αυλην επιλεκτων μαχιμ'),
(220534,'Milesian son of Theophrastos',r'[α-ω-]*θεος θεοφραστου μιλησι'),
(220534,'Didymeus Helios Apollo',r'διδυμε[α-ω]* ηλιον απολλων'),
(226889,'Ammonios son commander',r'αιος αμμωνιου των διαδοχων'),
(226889,'command of district',r'φρουραρχ[α-ω]* τον τοπον'),
]
for i,label,pat in Q:
 hits=[(x,m.group()) for x,t in R if (m:=re.search(pat,t))]
 print(i,label,len(hits),','.join(str(x['id']) for x,m in hits if x['id']!=i))
 if a.context:
  for x,m in hits[:18]: print(' ',x['id'],x.get('metadata',''),m)
