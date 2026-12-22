# -*- coding: utf-8 -*-
"""Test context-bound name and kinship possibilities against the Athenian Onomasticon and inspect candidate citations. No implicit gap length."""
import json,re,sys,unicodedata as u,html
def norm(s):
 return ''.join(c for c in u.normalize('NFD',s.lower()) if not u.combining(c)).replace('ς','σ')
Q={4201: [('.*οκλησ', 'Miletos'), ('.*τοσ', 'Miletos.*ευδημοσ')],
4204: [('[α-ω]{3}οκρατησ', 'of Rhamnous ')],
4206: [('.+', 'Athmonon.*στεφανοσ')],
4208: [('.+', 'Acharnai.*αλεξανδροσ')],
4211: [('.*αι.*', 'Marathon.*ξυστοσ')],
4213: [('.*ων', 'Athmonon.*θεοδωροσ'), ('.+', 'θεομνηστοσ')],
4214: [('.+', 'Bambotadai.*δωσιθεοσ')],
4226: [('.+', 'Marathon.*[α-ω]+κλησ.*kosmet'), ('ευ.*μοσ', 'αποληξισ')],
4231: [('.+', 'Philadai.*διονυσιοσ')],
4234: [('.+', 'Kydathenaion.*(?:φλ\.|φλαβ)')],
4238: [('.+', 'σμαραγδοσ'), ('.+', 'σπενδων')],
4240: [('.*νησ', 'κελσοσ'), ('.*οσ', 'θεοδωρητοσ')],
4262: [('.+γενησ', 'σωζων'), ('σωζων', '[α-ω]+γενησ')],
4289: [('[α-ω]{6}σ', 'Gargettos.*δημητριοσ'), ('.*αχοσ', 'Lamptrai')],
4382: [('.*χοσ','διονυσιοσ'), ('αθηναιοσ','διονυσιοσ')],
4328: [('.+', 'εισιδοτοσ.*grammat|εισιδοτοσ.*γραμματ')],
4369: [('εισιδωροσ|μοσχοσ', 'θεοδ.*'), ('ευβουλοσ','επ') ],
4379: [('.*αλησ', 'Phlya'), ('.*πασ', 'ευημεροσ'), ('.*ιοσ', 'πρειμοσ')],
4389: [('.+', 'Acharnai.*αβασκαντοσ'), ('.+', 'Oe.*απολλωνιοσ')],
4394: [('.*σ', 'θρασυνων'), ('.*οσ', 'ευτυχησ')]}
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
