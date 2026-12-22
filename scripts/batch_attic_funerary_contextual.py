# -*- coding: utf-8 -*-
"""Test context-bound name and kinship possibilities against the Athenian Onomasticon and inspect candidate citations. No implicit gap length."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={8895: [('.+', 'Krioa.*λαμαχοσ|Krio.*λαμαχοσ')],
8664: [('.+', 'Kerameis.*εξηκεστοσ|Kerame.*εξηκεστοσ')],
8854: [('φιλιστη', 'Kollytos'), ('θουκριτοσ', 'φιλιστη')],
9196: [('τατιον', 'ξενιοσ'), ('δικαιοσ', 'Melite')],
9814: [('ολυμπιχοσ', 'Sounion')],
9633: [('στρατοκλησ', 'Potamos')],
9357: [('.*σ', 'of Oion .*s\. λυκων')],
9030: [('.*', 'Lamptrai.*λουκιλλιοσ')],
8927: [('ευχθονιοσ', 'Kydathenaion')],
9754: [('θυμοχαρησ', 'Semachidai')],
10144: [('ασκληπιασ', 'Cholargos'), ('ατταλοσ', 'ασκληπιασ')],
8674: [('η.*', 'Kerame.*νικανδροσ'), ('.*λα', 'φανιοσ')],
9231: [('χρυσοθεμισ', 'Melite'), ('[α-ω]{3}ροσ', 'of Pallene ')],
10977: [('.+', 'Herakleia.*αντιγονοσ')],
11062: [('.*νε.*σ', 'Herakleia.*ερμιασ')],
11846: [('.+', 'Miletos.*απολλωνιοσ')],
12355: [('.+', 'Miletos.*φαρνακησ|Miletos.*φαρνακοσ')],
12034: [('.+', 'Miletos.*ευβουλιδησ')],
12961: [('.+', 'Chalkis.*απολλοδωροσ')],
10226: [('μενεκρατεια', 'νικοφων'), ('νικοφων', 'μενεκρατεια'), ('τιμοκρατησ', 'μενεκρατεια')]}
def main():
 A=json.load(open(sys.argv[1]))['entries']
 rows=[]
 for e in A:
  s=html.unescape(re.sub('<[^>]+>','',e['details']))
  name=re.split(r' of | from ',s,maxsplit=1)[0].split()[0] if s.split() else ''
  rows.append((e['id'],norm(name),norm(s),s))
 assert len(Q)==20
 for i,qs in Q.items():
  for np,dp in qs:
   h=[(a,s) for a,n,t,s in rows if re.fullmatch(norm(np),n) and re.search(norm(dp),t)]
   print(i,np,dp,len(h),h[:15],sep=' | ')
if __name__=='__main__':main()
