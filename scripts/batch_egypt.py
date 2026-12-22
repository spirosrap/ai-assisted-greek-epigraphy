#!/usr/bin/env python3
"""Reproduce Egyptian inscription lexical tests; bracket flattening is discovery only."""
import json,re,sys
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
E=[x for x in D if x.get('region_main')=='Egypt, Nubia and Cyrenaïca' and x.get('region_sub')=='Egypt and Nubia']
print(f'{len(E)} Egypt and Nubia records of {len(D)} total (Cyrenaica excluded)')
Q=[
('trees',r'εκκοπτειν.{0,55}δενδρ[α-ω]*',False),
('self blame',r'εαυτ[α-ω]*\s+αιτιασ[α-ω]*',False),
('royal orders',r'διοικηται.{0,15}στρατηγ[α-ω]*.{0,20}συντεταχ[α-ω]*',True),
('Tryphaina',r'κλεοπατρ[α-ω]*\s+τ[α-ω]*\s+και\s+τρυφαιν[α-ω]*',True),
('full royal pairing',r'πτολεμαι[α-ω]*.{0,25}βασιλισσ[α-ω]*\s+κλεοπατρ[α-ω]*\s+τ[α-ω]*\s+και\s+τρυφαιν[α-ω]*',True),
('cavalry',r'το τεταγμενον.{0,30}αρσινοιτ[α-ω]*.{0,20}ιππει[α-ω]*',True),
('Augustus titulature',r'θεου υιου σεβαστου διο[ςζ]\s+ελευθεριου',False),
('Augustus variant',r'καισαρ[α-ω]*.{0,40}διος ελευθεριου',True),
('Archistolistes prophet',r'αρχιστολιστ[α-ω]*\s+και\s+προφητ[α-ω]*',True),
('district cluster',r'ομβιτ[α-ω]*.{0,60}παθυριτ[α-ω]*',True),
('Lato and Tentyris',r'λατοπολιτ[α-ω]*\s+και\s+τεντυριτ[α-ω]*',True),
('Horos military',r'ωρος\s+ωρου\s+χιλιαρχ[α-ω]*',False),
('under command',r'οι υπ\s+αυτους\s+τεταγμενοι\s+στρατιωται',False),
('Arensnouphis temple',r'αρενσνουφ[α-ω]*',True),
('Herakles association',r'συνοδωι\s+του\s+ηρακλειους',False),
('council formula',r'δημωι\s+πρυτανεων\s+γνωμη',False),
('Dioteles priest',r'ιερεως\s+διοτελ[α-ω]*',False),
('Dorieus name',r'\bδωριεως\b',True),
('Akoris Nile water',r'νεον\s+υδωρ',True),
('Akoris joy',r'μετα πασης χαρας και ηλαρι[α-ω]*',True),
('Syene patronymic',r'παχομπελαι[α-ω]*',True),
('Syene god',r'χνουβ[α-ω]*\s+θεωι?\s+μεγιστ[α-ω]*',True),
('Syene Serapion',r'επι\s+σεραπιωνος',True),
('Harpaktes Hierax',r'αρβακτ[α-ω]*\s+και\s+ιερακ[α-ω]*',True),
('Soteres paired',r'ιερακ[α-ω]*.{0,25}σωτηρ[α-ω]*|σωτηρ[α-ω]*.{0,25}ιερακ[α-ω]*',True),
('Hestia Pantheos',r'ηστι[α-ω]*\s+πανθε[α-ω]*|εστι[α-ω]*\s+πανθε[α-ω]*',False),
('pantheoi pious',r'πανθε[α-ω]*\s+και\s+ευσεβ[α-ω]*',False),
('Aristomnes',r'αριστομν[α-ω]*',False),
('royal propylon',r'πτολεμαι[α-ω]*.{0,35}φιλοπατορ[α-ω]*\s+φιλαδελφ[α-ω]*.{0,30}προπυλ[α-ω]*',True),
('Ptolemy epithets',r'πτολεμαι[α-ω]*.{0,20}φιλοπατορ[α-ω]*\s+φιλαδελφ[α-ω]*',True),
]
Q += [
('Diodoros as commander',r'διοδωρ[οω][α-ω]*\s+ηγεμ[α-ω]*',True),
('Diodoros as civic honorand',r'διοδωρ[οω][α-ω]*\s+η πολ[α-ω]*',True),
('Pathyrite-Latopolite cluster',r'παθυριτ[α-ω]*.{0,80}λατοπολ[α-ω]*',True),
('Ombite-Elephantine cluster',r'ομβιτ[α-ω]*.{0,120}ελεφαντιν[α-ω]*',True),
('patronymic -odotou',r'\b[α-ω]+οδοτου\b',True),
('Arensnouphis spellings',r'αρ[εη]σ?νουφ[α-ω]*|αρενσνουφ[α-ω]*',True),
('Harbaktes spellings',r'αρβακτ[α-ω]*|αρπακτ[α-ω]*',True),
('Aristomenous normalized',r'αριστομενους',True),
]
for lab,p,egy in Q:
 out=[]
 for x in (E if egy else D):
  t=re.sub(r'[\[\](){}]','',x['text'])
  m=re.search(p,t)
  if m:out.append((x['id'],x.get('metadata',''),t[max(0,m.start()-15):m.end()+25]))
 print('\n###',lab,len(out));print(*out[:25],sep='\n')
