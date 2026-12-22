#!/usr/bin/env python3
"""Read-only PHI regional checks; restorations retained as search candidates."""
import argparse,json,re,pathlib
p=argparse.ArgumentParser();p.add_argument('corpus',nargs='?',default='/tmp/greek-epigraphy-corpus/iphi.json');p.add_argument('--context',action='store_true');a=p.parse_args()
D=json.load(open(a.corpus))
Q=[
(284667,'Sosipolis and Midas family',r'σωσιπολι[α-ω]*.{0,40}μιδ[α-ω]*|μιδ[α-ω]*.{0,40}σωσιπολι'),
(276803,'Troillos father beginning Theo',r'τρο[ι]λλ[α-ω]* θεο[α-ω]+'),
(342387,'regional reciprocal citizenship clause',r'πολιτευομεν[α-ω]*.{0,60}λυκιαν πολεσι'),
(342378,'annual and fifth honours',r'κατ ετος τειμ[α-ω]*.{0,100}πεμπτ[α-ω]* τειμ'),
(284505,'alias ending oros for Apellas',r'απελλα[α-ω]*.{0,16}ο και [α-ω]*ορος'),
(341467,'son with name ending ikostos',r'τω υιω [α-ω]*ικοστο[α-ω]*'),
(283914,'competition of logographers',r'λογογραφ[α-ω]*.{0,30}αγων'),
(342423,'great grandmother tomb admission',r'προμαμμ[α-ω]*'),
(342437,'half fine collection wording',r'πραξεως ουσης παντι τω βουλομενω.{0,45}επι τω ημισει'),
(342351,'Trajan baths with Simplex',r'ιουλι[α-ω]* μαρειν[α-ω]*.{0,20}σ[ιυ]νπλικ'),
(283451,'Nikandros patronym beginning Thra',r'νεικανδρ[α-ω]* θρα[α-ω]+'),
(276631,'gold and silversmith',r'αργυροκοπ[α-ω]*.{0,100}χρυσ[α-ω]*'),
(283653,'Mannous son of Thoas',r'μανου[α-ω]* θοαντος'),
(283874,'Pixodaros tenth of commerce',r'δεκατην της εμπο[α-ω]*'),
(283684,'three and a half distribution',r'διανομ[α-ω]*.{0,40}τρια ημισυ'),
(341276,'fine payment to lord',r'του κυριου.{0,30}χειλια πεντακοσια'),
(283137,'Epaphra market officer',r'επαφρα[α-ω]*.{0,60}αγορανομ'),
(313915,'son of Eumelos ending odoros',r'[α-ω]*οδωρος ευμηλου'),
(284051,'Lissai decree in reign of Ptolemy',r'λισσ[α-ω]*.{0,100}πτολεμαι'),
(314052,'triple victory and ancestral games',r'τρι[α-ω]*.{0,40}νεικησαντα.{0,100}πατριον'),
]
Q += [
(284667,'Herakleides son of Sophilos',r'ηρακλειδ[α-ω]* σοφιλου'),
(276803,'local alternative Theo patronymics',r'\bθεω(?:δωρου|φιλου|δοτου|ν[α-ω]*)\b'),
(342387,'formula including kai',r'πολ[ει]+τευομεν[α-ω]* δε και εν ταις κατα λυκιαν πολεσι'),
(342378,'Merimaous son of Hermaios',r'μεριμα[α-ω]* ερμαιου'),
(284505,'five letters before oros alias',r'ο και [α-ω]{5}ορος\b'),
(341467,'son Nikostos or Eikostos',r'\b[νε]ικοστ[α-ω]*\b'),
(283914,'Asklepiades son of Tlepolemos',r'ασκληπιαδ[α-ω]* του τληπολεμου'),
(342423,'Macedom family in Arykanda',r'αυρηλι[α-ω]* μακεδο[α-ω]*'),
(342437,'fine payable sacred goddess',r'οφειλησ[α-ω]*.{0,30}ιερας θεου'),
(283451,'short Thra name',r'\bθρα[α-ω]{2}\b'),
(283653,'Mannoudis and Gēdis',r'μανουδ[α-ω]*|γηδι[α-ω]*'),
(283874,'commercial tax broad (including split)',r'δεκατην.{0,12}εμ ?πο'),
(283684,'wife Ammias alias Tertia',r'αμμια[α-ω]*.{0,28}τερτια'),
(341276,'local Flavia Hygeia',r'φλαβια[α-ω]* υγεια[α-ω]*'),
(283137,'candidate Epaphras with Herm- name',r'ερμ[α-ω]*.{0,35}επαφρα'),
(284051,'Lissa with Ptolemy title (whether initial letter S/P)',r'λισσ[α-ω]*.{0,100}[πσ]τολεμαι'),
(314052,'candidate τρ[ις or ιτον] victory in wrestling',r'τρι[α-ω]*.{0,25}νεικησαν[α-ω]*.{0,40}παλαι'),
]
Q += [
(314052,'crown labels kata stasin, krisin, lexin or lektin',r'κατα (?:στασιν|κρισιν|λεξιν|λεκτιν)'),
(342437,'half fine with explicit infinitive in gap',r'παντι τω βουλομενω (?:πραττειν|ελεγχειν|ενδεικνυσθαι|μηνυειν|εισπραττειν) επι τω ημισει'),
(342387,'without kai exact alternative',r'πολ[ει]+τευομεν[α-ω]* δε εν ταις κατα λυκιαν πολεσι'),
]
for ident,label,pat in Q:
 target=next(x for x in D if x['id']==ident)
 hits=[]
 for x in D:
  if x['region_sub'] not in ('Lycia','Pamphylia'):continue
  t=re.sub(r'[\[\]()]','',x['text'])
  m=re.search(pat,t)
  if m:hits.append((x['id'],t[max(0,m.start()-30):m.end()+30]))
 print(ident,label,repr(pat),'hits=',len(hits),'other=',len([h for h in hits if h[0]!=ident]),'IDs=',','.join(str(h[0]) for h in hits[:30]))
 if a.context:
  print('  TARGET',target['metadata'],target['text'][:800])
  for h in hits[:15]:print('  ',*h)
