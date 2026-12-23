# Program used on 2026-12-23 to add seven PDFs to vcasana1/LIBRARY-TOTAL (commit 0a37da2) and renumber it.
# It runs on a blobless clone of the library (R), with the index files extracted to W and the new PDFs in W/new.
# Usage: python3 build.py          (builds the commit locally and prints the checks)
#        python3 build.py --push   (the same, then pushes to main)
# Incorporation of 2026-12-23 into LIBRARY-TOTAL: add 7 PDFs, renumber, update index files, commit (and push with --push).
import subprocess, re, json, hashlib, sys, os
R = '/home/claude/library-total-28oct2026'
W = '/home/claude/libwork'
def git(*a, inp=None):
    return subprocess.run(['git', '-C', R] + list(a), input=inp, capture_output=True, text=True, check=True).stdout
subprocess.run(['git', '-C', R, 'fetch', 'origin', 'main'], capture_output=True, text=True, check=True)
base = git('rev-parse', 'FETCH_HEAD').strip()
tree = [l.split('\t') for l in git('ls-tree', base).splitlines()]
tree = [(m.split()[0], m.split()[1], m.split()[2], n) for m, n in tree]
old_pdf = sorted(n for _, _, _, n in tree if n.endswith('.pdf'))
h_of = {n: h for _, _, h, n in tree}
assert all(re.fullmatch(r'\d{3}_[A-Za-z0-9_.-]+\.pdf', n) for n in old_pdf)
stem = lambda n: n[4:]
assert [stem(n) for n in old_pdf] == sorted(stem(n) for n in old_pdf), 'current order is not ASCII order'
assert [n[:3] for n in old_pdf] == ['%03d' % i for i in range(1, len(old_pdf) + 1)]

ARX = 'https://arxiv.org/abs/'
G = 'Nikodým y pregunta de Valdivia (2026-12-23)'
NEW = [  # (source file, stem, autor, año, título, fuente, nota, descripción para INDEX)
 ('1209.0177v1.pdf', 'Koszmider-Shelah_2013_Independent_Families_Boolean_Algebras_Separation_Properties.pdf',
  'Piotr Koszmider, Saharon Shelah', '2013', 'Independent families in Boolean algebras with some separation properties', ARX + '1209.0177v1',
  'Versión de arXiv v1 (2-9-2012). Publicado en Algebra Universalis 69 (2013), 305–312, doi:10.1007/s00012-013-0227-2 (datos de Crossref).',
  'P. Koszmider, S. Shelah, *Independent families in Boolean algebras with some separation properties* (2013), 7 pág. Algebra Universalis 69, 305–312, doi:10.1007/s00012-013-0227-2; versión de arXiv v1. Familias independientes de cardinal continuo en álgebras con propiedades de separación débiles. Ficha: ' + ARX + '1209.0177'),
 ('1409.0102v1.pdf', 'Nygaard_2014_Uniform_Boundedness_Deciding_Sets_Question_of_Valdivia_withdrawn.pdf',
  'Olav Nygaard', '2014', 'Uniform boundeness deciding sets, and a question of M. Valdivia', ARX + '1409.0102v1',
  'Versión de arXiv v1 (30-8-2014). Retirado por su autor en la v2 (19-7-2015) por una laguna que no pudo cerrar, según la ficha de arXiv. No usar como autoridad. El título de la primera página dice «boundeness» (sic).',
  'O. Nygaard, *Uniform boundeness deciding sets, and a question of M. Valdivia* (2014), 5 pág. Preprint de arXiv, v1. **Retirado por su autor** en la v2 (19-7-2015) por una laguna; no usar como autoridad. Ficha: ' + ARX + '1409.0102'),
 ('1909.09387v1.pdf', 'Sobota-Zdomskyy_2019_Convergence_of_Measures_in_Forcing_Extensions.pdf',
  'Damian Sobota, Lyubomyr Zdomskyy', '2019', 'Convergence of measures in forcing extensions', ARX + '1909.09387v1',
  'Versión de arXiv v1 (20-9-2019). Publicado en Israel J. Math. 232 (2019), 501–529, doi:10.1007/s11856-019-1872-8. Leído en la sesión del 21-12-2026 (secciones 3–6).',
  'D. Sobota, L. Zdomskyy, *Convergence of measures in forcing extensions* (2019), 22 pág. Israel J. Math. 232, 501–529, doi:10.1007/s11856-019-1872-8; versión de arXiv v1. Teorema 5.3: tras un forcing propio con la propiedad de Laver que conserva no magros los reales del modelo base, toda álgebra σ-completa del modelo base tiene la propiedad de Vitali–Hahn–Saks; Corolarios 5.4 y 6.3 (Sacks, Miller, Silver). Ficha: ' + ARX + '1909.09387'),
 ('2105.12467v1.pdf', 'Sobota-Zdomskyy_2023_Minimally_Generated_Boolean_Algebras_Nikodym_Property.pdf',
  'Damian Sobota, Lyubomyr Zdomskyy', '2023', 'Minimally generated Boolean algebras and the Nikodym property', ARX + '2105.12467v1',
  'Versión de arXiv v1 (26-5-2021). Publicado en Topology Appl. 323 (2023), 108298, doi:10.1016/j.topol.2022.108298 (datos de Crossref). Leído en la sesión del 21-12-2026 (secciones 2, 3 y 6).',
  'D. Sobota, L. Zdomskyy, *Minimally generated Boolean algebras and the Nikodym property* (2023), 23 pág. Topology Appl. 323, 108298, doi:10.1016/j.topol.2022.108298; versión de arXiv v1. Teorema 3.1: con ◇ hay un álgebra minimalmente generada con la propiedad de Nikodým. Preguntas 6.6 y 6.7 sobre la propiedad fuerte de Nikodým. Ficha: ' + ARX + '2105.12467'),
 ('2110.04568v3.pdf', 'Sobota-Zdomskyy_2024_Convergence_of_Measures_After_Adding_a_Real.pdf',
  'Damian Sobota, Lyubomyr Zdomskyy', '2024', 'Convergence of measures after adding a real', ARX + '2110.04568v3',
  'Versión de arXiv v3 (6-12-2022). Publicado en Arch. Math. Logic 63 (2024), 135–162, doi:10.1007/s00153-023-00888-0, en línea el 11-8-2023 (datos de Crossref). Contenido no cotejado.',
  'D. Sobota, L. Zdomskyy, *Convergence of measures after adding a real* (2024), 24 pág. Arch. Math. Logic 63, 135–162, doi:10.1007/s00153-023-00888-0; versión de arXiv v3. Según el resumen: añadir un real de Cohen, no escindido o aleatorio quita las propiedades de Nikodým y de Grothendieck a toda álgebra infinita del modelo base; resultado análogo para un real dominante y la de Nikodým. Contenido no cotejado. Ficha: ' + ARX + '2110.04568'),
 ('2510.19744v2.pdf', 'Sobota-Zuchowski_2025_Nikodym_Grothendieck_Properties_Boolean_Algebras_Rings_Ideals.pdf',
  'Damian Sobota, Tomasz Żuchowski', '2025', 'The Nikodym and Grothendieck properties of Boolean algebras and rings related to ideals', ARX + '2510.19744v2',
  'Preprint de arXiv, v2 (30-4-2026); primera versión del 22-10-2025. Leído en la sesión del 21-12-2026 (Definiciones 5.6–5.8, Teorema 5.11, Pregunta 8.3).',
  'D. Sobota, T. Żuchowski, *The Nikodym and Grothendieck properties of Boolean algebras and rings related to ideals* (2025), 50 pág. Preprint de arXiv, v2. Definiciones 5.6–5.8 (conjuntos de Nikodým, propiedades fuerte y web); Teorema 5.11: para P-ideales las tres propiedades equivalen; Pregunta 8.3. Ficha: ' + ARX + '2510.19744'),
 ('2403.07484v2.pdf', 'Zuchowski_2025_Nikodym_Property_and_Filters_on_omega.pdf',
  'Tomasz Żuchowski', '2025', 'The Nikodym property and filters on ω', ARX + '2403.07484v2',
  'Versión de arXiv v2 (16-4-2024). Publicado en Arch. Math. Logic 64 (2025), 705–735, doi:10.1007/s00153-024-00964-z (datos de Crossref). Contenido no cotejado.',
  'T. Żuchowski, *The Nikodym property and filters on ω* (2025), 24 pág. Arch. Math. Logic 64, 705–735, doi:10.1007/s00153-024-00964-z; versión de arXiv v2. Contenido no cotejado. Ficha: ' + ARX + '2403.07484'),
]
new_stems = [x[1] for x in NEW]
assert not set(new_stems) & set(map(stem, old_pdf)), 'already present'
info = {}
for src, st, *_ in NEW:
    p = os.path.join(W, 'new', src); b = open(p, 'rb').read()
    pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', p], capture_output=True, text=True).stdout).group(1))
    blob = subprocess.run(['git', '-C', R, 'hash-object', '-w', p], capture_output=True, text=True, check=True).stdout.strip()
    info[st] = dict(sha=hashlib.sha256(b).hexdigest(), pages=pages, blob=blob)
stems = sorted(list(map(stem, old_pdf)) + new_stems)
assert len(stems) == len(set(stems))
num = {s: '%03d' % (i + 1) for i, s in enumerate(stems)}
newname = lambda s: num[s] + '_' + s
mp = {n: newname(stem(n)) for n in old_pdf}
moved = [(o, n) for o, n in mp.items() if o != n]
pat = re.compile('|'.join(re.escape(n) for n in sorted(old_pdf, key=len, reverse=True)))
sub = lambda s: pat.sub(lambda m: mp[m.group(0)], s)
rd = lambda f: open(os.path.join(W, f), encoding='utf-8').read()
out = {}
# --- REFERENCIAS, PENDIENTES
for f in ('REFERENCIAS_TP-v13.md', 'PENDIENTES_DOI_TP-v13.txt'):
    out[f] = sub(rd(f))
# --- FUENTES.json
fu = json.loads(rd('FUENTES.json'))
for e in fu:
    assert e['archivo'] in mp, e['archivo']; e['archivo'] = mp[e['archivo']]
for src, st, autor, anio, titulo, fuente, nota, desc in NEW:
    fu.append({'archivo': newname(st), 'sha256': info[st]['sha'], 'autor': autor, 'año': anio, 'título': titulo, 'fuente': fuente, 'grupo': G, 'nota': nota + ' Título, autores y sello de arXiv comprobados en la primera página.', 'páginas': info[st]['pages']})
out['FUENTES.json'] = json.dumps(fu, ensure_ascii=False, indent=2) + '\n'
# --- INDEX.md
ix = sub(rd('INDEX.md')).split('\n')
n_old, n_new = len(old_pdf), len(stems)
h = ix[2]
a = '**22 de diciembre de 2026.** %d PDF numerados del 001 al %d' % (n_old, n_old)
assert h.count(a) == 1
ix[2] = h.replace(a, '**23 de diciembre de 2026.** %d PDF numerados del 001 al %d' % (n_new, n_new)) + ' La incorporación del 23-12-2026 (7 referencias sobre la propiedad de Nikodým y la pregunta de Valdivia), con sus desplazamientos, está en [CAMBIOS_2026-12-23.md](CAMBIOS_2026-12-23.md).'
for i, l in enumerate(ix):  # number column of the tables
    m = re.match(r'^\|(\s*)(\d{3})(\s*)\|(.*)$', l)
    if m:
        f = re.search(r'(\d{3})_[A-Za-z0-9_.-]+\.pdf', m.group(4)); assert f, l
        ix[i] = '|%s%s%s|%s' % (m.group(1), f.group(1), m.group(3), m.group(4))
molto = newname('Molto_1981_Uniform_Boundedness_Exhausting_Additive_Set_Function_Spaces.pdf')
mi = [i for i, l in enumerate(ix) if l.startswith('- `' + molto + '`')]
assert len(mi) == 1
molto_line = ix.pop(mi[0])
cat = ix.index('## Catálogo canónico de archivos')
ins = ix.index('## Incorporación del 23 de noviembre de 2026')
bul = sorted(['- `%s` — %s' % (newname(st), desc) for _, st, _, _, _, _, _, desc in NEW] + [molto_line])
sec = ['## 24. Propiedad de Nikodým, espacios tonelados y pregunta de Valdivia (incorporación del 2026-12-23)', '',
       'Motivo: la pregunta de Valdivia (¿la propiedad de Nikodým implica la fuerte?) y los artículos del autor en `LawCasanya/work/valdivia`. Los siete PDF nuevos son versiones de arXiv; título, autores y sello de arXiv comprobados en la primera página; revista y DOI tomados de arXiv y de Crossref. La entrada de Moltó (incorporada el 21-12-2026) se ha traído aquí desde la sección 8.', '']
sec += bul + ['',
       'Citados en esta línea y sin PDF en la biblioteca (no accesibles como PDF abierto desde la sesión del 23-12-2026): Sobota–Zdomskyy, *The Nikodym property in the Sacks model*, doi:10.1016/j.topol.2017.08.005; Sobota, *The Nikodym property and cardinal characteristics of the continuum*, doi:10.1016/j.apal.2018.07.003; Ferrando–López-Alfonso–López-Pellicer, doi:10.2298/FIL1908409F; Ferrando–López-Pellicer, doi:10.1007/BF01446926; Drewnowski–Paúl (2000), https://eudml.org/doc/42434; López-Alfonso–López-Pellicer–Moll-López–Sánchez-Ruiz, doi:10.3390/math10152660; Valdivia, doi:10.1007/s13398-012-0081-7; Kąkol–Kubiś–López-Pellicer–Sobota, cap. 21, doi:10.1007/978-3-031-76062-4_21.', '']
assert ins < cat
ix = ix[:ins] + sec + ix[ins:]
cat = ix.index('## Catálogo canónico de archivos')
names = [newname(s) for s in stems]
ix = ix[:cat + 1] + [''] + ['- [%s](%s)' % (n, n) for n in names] + ['']
out['INDEX.md'] = '\n'.join(ix)
# --- CAMBIOS
c = ['# Cambios del 23 de diciembre de 2026', '',
     'Se incorporan siete referencias sobre la propiedad de Nikodým y la pregunta de Valdivia y se renumera la biblioteca completa por orden alfabético ASCII del nombre sin número.', '',
     '- Antes: %d PDF; después: %d PDF.' % (n_old, n_new),
     '- Los siete archivos son versiones de arXiv descargadas de arxiv.org; título, autores y sello de arXiv comprobados en la primera página; datos de revista y DOI de arXiv y Crossref.',
     '- Se actualizaron `INDEX.md` (nueva sección 24, a la que se traslada la entrada de Moltó desde la sección 8; columna «Número» de las tablas; catálogo), `FUENTES.json` y las referencias cruzadas de `REFERENCIAS_TP-v13.md`.',
     '- Solo se ha hecho en GitHub; la copia local del autor se actualiza al sincronizar con `main`.', '',
     '## Archivos nuevos', '', '| Archivo | Procedencia | Páginas | SHA-256 |', '|---|---|---:|---|']
for src, st, autor, anio, titulo, fuente, nota, desc in NEW:
    c.append('| `%s` | %s | %d | `%s` |' % (newname(st), fuente, info[st]['pages'], info[st]['sha']))
c += ['', '## Desplazamientos', '', '| Archivo anterior | Archivo nuevo |', '|---|---|'] + ['| `%s` | `%s` |' % (o, n) for o, n in moved] + ['']
out['CAMBIOS_2026-12-23.md'] = '\n'.join(c)
# --- verification on the final contents
S = set(names)
assert len(names) == n_new == n_old + 7 and [n[:3] for n in names] == ['%03d' % i for i in range(1, n_new + 1)]
catn = re.findall(r'^- \[([^\]]+)\]\(\1\)$', out['INDEX.md'][out['INDEX.md'].index('## Catálogo canónico de archivos'):], flags=re.M)
assert catn == names, 'catalogue mismatch'
tok = re.compile(r'(?<![A-Za-z0-9_.-])\d{3}_[A-Za-z0-9_.-]+\.pdf')
rep = {}
for f in ('INDEX.md', 'FUENTES.json', 'REFERENCIAS_TP-v13.md'):
    rep[f] = sorted({t for t in tok.findall(out[f]) if t not in S})
body = out['INDEX.md'][:out['INDEX.md'].index('## Catálogo canónico de archivos')]
nosec = [n for n in names if n not in body]
for l in out['INDEX.md'].split('\n'):
    m = re.match(r'^\|\s*(\d{3})\s*\|(.*)$', l)
    if m: assert re.search(r'(\d{3})_', m.group(2)).group(1) == m.group(1)
print('base', base[:7], '| PDF', n_old, '->', n_new, '| renombrados', len(moved))
print('nuevos:', ', '.join(num[s] for s in new_stems), '| Molto ->', molto[:3])
print('citados que no existen:', rep)
print('PDF sin mención fuera del catálogo:', len(nosec))
# --- tree and commit
ent = []
for mode, typ, hh, n in tree:
    if n.endswith('.pdf'): ent.append((mode, typ, hh, mp[n]))
    elif n in out: pass
    else: ent.append((mode, typ, hh, n))
for st in new_stems: ent.append(('100644', 'blob', info[st]['blob'], newname(st)))
for f, s in out.items():
    hh = subprocess.run(['git', '-C', R, 'hash-object', '-w', '--stdin'], input=s.encode('utf-8'), capture_output=True, check=True).stdout.decode().strip()
    ent.append(('100644', 'blob', hh, f))
assert len(ent) == len(tree) + 7 + 1 and len({e[3] for e in ent}) == len(ent)
t = git('mktree', '--missing', inp=''.join('%s %s %s\t%s\n' % e for e in ent)).strip()
env = dict(os.environ, GIT_AUTHOR_NAME='Claude', GIT_AUTHOR_EMAIL='noreply@anthropic.com', GIT_COMMITTER_NAME='Claude', GIT_COMMITTER_EMAIL='noreply@anthropic.com')
msg = 'Add seven Nikodym references and renumber library to %d\n\nNew section 24 in INDEX.md (Nikodym property, question of Valdivia); FUENTES.json, REFERENCIAS_TP-v13.md and the catalogue updated; renumbering map in CAMBIOS_2026-12-23.md.' % n_new
cm = subprocess.run(['git', '-C', R, 'commit-tree', t, '-p', base, '-m', msg], capture_output=True, text=True, check=True, env=env).stdout.strip()
print('commit', cm[:7], 'tree', t[:7])
open(os.path.join(W, 'last_commit'), 'w').write(cm)
if '--push' in sys.argv:
    r = subprocess.run(['git', '-C', R, 'push', 'origin', cm + ':refs/heads/main'], capture_output=True, text=True)
    print('push rc', r.returncode, (r.stderr.strip().splitlines() or [''])[-1])
