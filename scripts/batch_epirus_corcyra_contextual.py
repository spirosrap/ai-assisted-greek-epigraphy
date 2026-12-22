#!/usr/bin/env python3
"""Constrained PHI comparisons for twenty epirus_corcyra damaged inscriptions."""
import json,re,sys
xs=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/greek-epigraphy-corpus/iphi.json'))
S=['Epirus']
def norm(t,strict=False):
 return re.sub(r'\[[^\]]*\]|\([^)]*\)', '#',t) if strict else re.sub(r'[\[\]()]','',t)
cache=[(x,norm(x['text']),norm(x['text'],True)) for x in xs]
def check(label,p,region=None,strict=False,limit=30):
 r=re.compile(p);out=[]
 for x,inc,exc in cache:
  if region and x['region_sub'] not in region:continue
  t=exc if strict else inc
  if (m:=r.search(t)):out.append((x['id'],x['region_sub'],x['date_str'],t[max(0,m.start()-10):m.end()+15]))
 print(label,p,'bracket-excluded' if strict else 'restored-inclusive',len(out),out[:limit])
check("315432 pair 1",'αρχι[α-ω]+ εσσυρι[α-ω]+',S)
check("315432 pair 2",'των ατεκνων νομον',S)
check("315591 pair 1",'ξενυλ[α-ω]+.{0,25}ξερμω',S)
check("315591 pair 2",'ξερμω.{0,35}ελευθερ[α-ω]+',S)
check("194168 pair 1",'σωτων σωτωνος',S)
check("194168 pair 2",'φιλομηλ[α-ω]+ λυσι[α-ω]*',S)
check("315593 pair 1",'παρμην[α-ω]*.{0,20}ζωπυρ[α-ω]+',S)
check("315593 pair 2",'κρανειου.{0,60}μαρτυρ[α-ω]+',S)
check("194353 pair 1",'[δ0]ατων ανθρωπισκ[α-ω]+',S)
check("194353 pair 2",'φιλιστιδ[α-ω]+ φιλιστιων[α-ω]+',S)
check("308129 pair 1",'αλεξανδρ[α-ω]+.{0,45}βαχχ[α-ω]*',S)
check("308129 pair 2",'προστατ[α-ω]+ μολοσσων',S)
check("194596 pair 1",'νικαρχ[α-ω]+ σαμ[α-ω]+',S)
check("194596 pair 2",'αριστοδαμ[α-ω]+ ξενων[α-ω]+',S)
check("194408 pair 1",'μελισσ[α-ω]+ επικρατε[α-ω]+',S)
check("194408 pair 2",'κορκυραι[α-ω]+ εποιησ[α-ω]+',S)
check("308170 pair 1",'θρασων[α-ω]+ κελαιθ[α-ω]+',S)
check("308170 pair 2",'σωσιπατρ[α-ω]+ σωσιπατρ[α-ω]+',S)
check("308164 pair 1",'σαβυρτι[α-ω]+',S)
check("308164 pair 2",'ονοπερν[α-ω]+ καρτατ[α-ω]+',S)
check("315531 pair 1",'τιμανωρ κεφαλ[α-ω]+',S)
check("315531 pair 2",'στρατων δοκιμ[α-ω]+',S)
check("194530 pair 1",'κλεανδρ[α-ω]+.{0,10}πραυγι[α-ω]+',S)
check("194530 pair 2",'εδοθη πολιτ[α-ω]+',S)
check("194283 pair 1",'πραυγαι[α-ω]+ πραυγισσ[α-ω]+',S)
check("194283 pair 2",'πραυγιμμ[α-ω]+ βοι[α-ω]+',S)
check("315376 pair 1",'ανδρονικ[α-ω]+ του φιλιππ[α-ω]+',S)
check("315376 pair 2",'ποθοδων του θεου',S)
check("315474 pair 1",'νικαν[α-ω]+ ευνομ[α-ω]+',S)
check("315474 pair 2",'σιμακ[α-ω]+ σωσανδρ[α-ω]+',S)
check('308168 Molossian Kephalos',r'προσ?στατ[α-ω]+ μολοσσων κεφαλ[α-ω]+',S)
check('308168 Cheradros witnesses',r'πελεων χεραδρ[α-ω]+|δαμοιτ[α-ω]+ [π0]εραδρ[α-ω]+',S)
check('308141 prytanis Philippos',r'φιλιππ[α-ω]+ πρυτανι[α-ω]+',S)
check('308141 Nikon priestly roster',r'νικαρχ[α-ω]+ λεοντισκ[α-ω]+|σιλαν[α-ω]+ παυσων[α-ω]+',S)
check('194198 Syaitas Eukheiros',r'συαιτ[α-ω]+ ευχειρ[α-ω]+',S)
check('194198 Eurylochos pair',r'ευρυλοχ[α-ω]+ ευρυλοχ[α-ω]+',S)
check('194775 Damen Gonasinos',r'δαμην γοναισιν[α-ω]+',S)
check('194775 Artemis or Hermes Apollo',r'φοιβε.{0,40}ερμαν',S)
check('315432 Archias intact',r'αρχι[α-ω]+ εσσυρι[α-ω]+',S,True)
check('308170 Thrasōn Kelaithos intact',r'θρασων[α-ω]+ κελαιθ[α-ω]+',S,True)
check('315474 Simakos intact',r'σιμακ[α-ω]+ σωσανδρ[α-ω]+',S,True)
check('194283 Praug- name variant',r'πραυγι[α-ω]+',S,True)
check('308135 Nikanor of Kassope',r'νικαν[α-ω]+.{0,30}κασσωπ[α-ω]+',S)
check('308135 Epirote koinon with Nikanor',r'κοινον των απειρωταν.{0,30}νικαν[α-ω]+',S)
