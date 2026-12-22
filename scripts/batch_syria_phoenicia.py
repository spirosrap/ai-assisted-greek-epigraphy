#!/usr/bin/env python3
"""Constrained PHI searches, plus optional 2026 Palmyra public inscription metadata cross-checks."""
import json,re,sys,unicodedata,zipfile,xml.etree.ElementTree as ET
xs=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
S='Syria and Phoenicia'
def norm(t,strict=False):
 return re.sub(r'\[[^\]]*\]|\([^)]*\)', '#',t) if strict else re.sub(r'[\[\]()]','',t)
cache=[(x,norm(x['text']),norm(x['text'],True)) for x in xs]
def check(label,p,region=None,strict=False,limit=30):
 r=re.compile(p);out=[]
 for x,inc,exc in cache:
  if region and x['region_sub']!=region:continue
  t=exc if strict else inc
  if (m:=r.search(t)):out.append((x['id'],x['region_sub'],x['date_str'],t[max(0,m.start()-10):m.end()+15]))
 print(label,p,'bracket-excluded' if strict else 'restored-inclusive',len(out),out[:limit])
check('304890 Nourbel and Oghel',r'νουρβηλ[α-ω]+.{0,55}ογηλ[α-ω]+')
check('304890 Magere- tribe',r'μαγερ[ηε][α-ω]+',S)
check('304933 Zenobios Asthoros',r'ζηνοβι[α-ω]+ ασθωρ[α-ω]+')
check('304933 Theodoros Agrippa Marcellus',r'θεοδωρ[α-ω]+ αγριππ?[α-ω]+ του μαρκελλ[α-ω]+')
check('304919 Haddoudanes Alaisa',r'αδδουδαν[α-ω]+ και αλαισ[α-ω]+')
check('304919 founders and descendants',r'εκτισαν [α-ω]+ και [α-ω]+.{0,20}εγγονοις',S)
check('304886 Neboumaios Thaimisamsos',r'νεβουμαι[α-ω]+ θαιμισαμσ[α-ω]+')
check('304886 convoy wording',r'ανακομισ[α-ω]+ την συνοδιαν',S)
check('304883 Yaddai Thaimarsa',r'ιαδδαι[α-ω]+ θαιμαρσ[α-ω]+')
check('304883 Phorath and Vologesias',r'φοραθ[α-ω]+.{0,20}[ο]?[υ]?[ο]λογ[α-ω]+',S)
check('304911 Saedos Barathes',r'σαεδ[α-ω]+ βαραθ[α-ω]+')
check('304911 tomb chamber construction',r'το σπηλαιον του ταφαι?ωνος ωρυξεν',S)
check('304905 Salmallathos Malichos',r'σαλμαλλαθ[α-ω]+ μαλιχ[α-ω]+')
check('304905 lifetime of father formula',r'επι του πατρος',S,True)
check('304929 Eutyches Agaios',r'ευτυχ[α-ω]+ αγγαι[α-ω]+')
check('304929 Hermias brother and Maenas',r'ερμει[α-ω]+ αδελφ[α-ω]+.{0,95}μαενα',S)
check('304916 Rephabolos Atheakabos',r'ρεφαβωλ[α-ω]+ αθηακαβ[α-ω]+')
check('304916 alias Nebouzabados',r'επικαλουμεν[α-ω]+ νεβουζαβαδ[α-ω]+',S)
check('304917 freedwoman Thaimi Akme Antiochos',r'θαιμ[ηι][α-ω]* απελευθερ[α-ω]+.{0,30}ακμης αντιοχ[α-ω]+')
check('304917 Antiochos called Olaiphos',r'αντιοχ[α-ω]+ του και ολαιφ[α-ω]+')
check('322051 Odaenathos genealogy',r'οδαιναθ[α-ω]+ αιραν[α-ω]+ [ο]υαβαλλαθ[α-ω]+')
check('322051 Atheakabos Oghel alias Kora',r'αθηακαβ[α-ω]+ ογηλ[α-ω]+.{0,50}κωρα')
check('322053 Neses Nebouzabados',r'νεσ[ηε][α-ω]* νεβουζαβαδ[α-ω]+')
check('322053 eight-column stoa',r'στοαν των οκτω κ[ε]?[ι]ονων',S)
check('245029 Gracchus testament',r'διαθηκη[α-ω]* ποβλιου γραχχι[α-ω]+')
check('245029 Gracchus family spelling',r'γρα[κχ]+[α-ω]+',S,True)
check('242544 Madbachos and Selamanes',r'μαδβαχ[α-ω]+ και σελαμαν[α-ω]+')
check('242544 Androneikos Menandros',r'ανδρονεικ[α-ω]+ μενανδρ[α-ω]+')
check('242550 Omnos Theodotos',r'[α-ω]*ομνου του θεοδοτ[α-ω]+')
check('242550 Candide and enclosure renewal',r'κανδ[ι]δ[α-ω]+.{0,40}επικτισ[α-ω]+|περιβολου τοιχ[α-ω]+',S)
check('245009 Apollonios Apolinarios alias',r'απολλωνι[α-ω]+ ο και απολλ?ιναρι[α-ω]+')
check('245009 Segna Aradios',r'σεγνα αραδι[α-ω]+')
check('244058 Quintus Anatius',r'κοιντ[α-ω]+ ανατι[α-ω]+')
check('244058 Stellatina Rufus and Paulus',r'στ[εη]λλατειν[α-ω]+ ρουφ[α-ω]+|στ[εη]λλατειν[α-ω]+ παυλ[α-ω]+',S)
check('242633 Sybabas Barechbelos',r'συβαβ[α-ω]+ βαρεχβηλ[α-ω]+')
check('242633 Bernicianos Alexandros',r'βερνικιαν[α-ω]+ αλεξανδρ[α-ω]+')
check('242564 Neikandros Gaios',r'νεικανδρ[α-ω]+.{0,25}γαιος νεικανδρ[α-ω]+',S)
check('242564 Nestor Barachos',r'νεστωρ βαραχ[α-ω]+',None)
check('243882 Ioannes Azizos, brother Paulos',r'αζιζ[α-ω]+.{0,30}παυλ[α-ω]+',S)
check('243882 fortress salvation epithet',r'φρουριον σωτηριας επαλξ[α-ω]+',None)
# Optional metadata workbook: Steding et al., CC BY 4.0, https://doi.org/10.5281/zenodo.18934260.
# It lists names and aliases but NOT inscription transcriptions. No row equals independent attestation by itself.
def plain(t):
 return ''.join(c.casefold() for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
def rows(path):
 n={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
 with zipfile.ZipFile(path) as z:
  ss=[''.join(s.itertext()) for s in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',n)]
  for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//m:row',n):
   out={}
   for c in r:
    v=c.find('m:v',n)
    if v is None: continue
    out[re.sub(r'\d','',c.attrib['r'])]=ss[int(v.text)] if c.attrib.get('t')=='s' else v.text
   yield out
if len(sys.argv)>2:
 rr=list(rows(sys.argv[2]))[1:]
 for label,p in [('Neboumaios and Thaimisamsos',r'(nebo|nabu|nebu|nbw).{0,45}(taim|thaim|taym)'),('Yaddai Thaimarsa',r'(yadda|iadda).{0,40}(taim|thaim|taym)'),('Malchos Mokimos',r'(malik|malk|malch).{0,40}(moqim|mokim|muqim)'),('Hairan and Abgar',r'(hairan|hairan).{0,30}(abgar|abger)'),('Odaenathos',r'(odainat|odenat|odainath|odaenat|odainat|odainath)'),('Haddoudanes Alaisa',r'(hadd|haddu|addu).{0,40}(alais|alays)'),('Nourbel Oghel',r'(nurbel|nurbel|nourbel).{0,40}(og|ag)')]:
  hits=[{c:r.get(c) for c in ['A','B','E','F','G','Q','BE']} for r in rr if re.search(p,plain(r.get('BE','')))]
  print('METADATA',label,len(hits),hits[:20])
