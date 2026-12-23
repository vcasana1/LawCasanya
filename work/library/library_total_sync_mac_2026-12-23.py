#!/usr/bin/env python3
"""Synchronisation of the author's local folder "LIBRARY TOTAL" (Mac) with
vcasana1/LIBRARY-TOTAL main, 2026-12-23.

What was done, in this order:
  1. Checked that the folder was exactly at the state of library commit
     563f289 (573 PDF; same list of names; same SHA-256 of INDEX.md,
     FUENTES.json, REFERENCIAS_TP-v13.md and PENDIENTES_DOI_TP-v13.txt).
  2. Copied into the folder, under their final names, the 8 PDF that were
     missing (Poveda and the seven references of 2026-12-23), the four index
     files of main, CAMBIOS_2026-12-22.md, CAMBIOS_2026-12-23.md and AGENTS.md.
  3. Ran this program inside the folder. It renames the PDF so that the
     numbers are again consecutive in ASCII order of the name without number.
     Two passes (temporary names, then final names) to avoid collisions.
     Nothing is deleted.
  4. Checked: 581 PDF, list of names identical to main, SHA-256 of the text
     files identical to main, and the 91 files listed in FUENTES.json have the
     SHA-256 recorded there.

Usage, from inside the folder and after step 2:
    python3 library_total_sync_mac_2026-12-23.py
The program stops without changing anything unless the folder holds exactly
581 numbered PDF with distinct names and none of the 8 new files would move.
The code below is the code that was run (labels of the printed lines in
Spanish, as in the output file).
"""
import os,re,hashlib
pdf=sorted(f for f in os.listdir('.') if f.endswith('.pdf'))
assert len(pdf)==581, len(pdf)
assert all(re.fullmatch(r'\d{3}_[A-Za-z0-9_.-]+\.pdf',f) for f in pdf)
assert not [f for f in os.listdir('.') if f.startswith('__tmp__')]
stems=sorted(f[4:] for f in pdf); assert len(set(stems))==581
num={s:'%03d'%(i+1) for i,s in enumerate(stems)}
mv=[(f,num[f[4:]]+'_'+f[4:]) for f in pdf if f!=num[f[4:]]+'_'+f[4:]]
new8=['342_Koszmider','438_Nygaard','472_Poveda','520_Sobota','521_Sobota','522_Sobota','523_Sobota','577_Zuchowski']
assert not [a for a,b in mv if any(a.startswith(x) for x in new8)], 'a new file would move'
open(os.path.expanduser('~/library_rename_map_2026-12-23.tsv'),'w').write(''.join(a+'\t'+b+'\n' for a,b in mv))
for a,b in mv: os.rename(a,'__tmp__'+b)
for a,b in mv: os.rename('__tmp__'+b,b)
names=sorted(f for f in os.listdir('.') if f.endswith('.pdf'))
print('renombrados',len(mv),'| PDF',len(names),'| contiguos',[n[:3] for n in names]==['%03d'%i for i in range(1,len(names)+1)])
print('Hpost',hashlib.sha256(('\n'.join(names)+'\n').encode()).hexdigest())
print('temporales restantes',len([f for f in os.listdir('.') if f.startswith('__tmp__')]))
