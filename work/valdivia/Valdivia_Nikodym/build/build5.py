# Assemble Valdivia_Nikodym_v4.tex from work.tex: canonical hover preamble (pdfcomment) + regenerated tooltips.
import re, sys
sys.path.insert(0,'/home/claude/correctpool/tools')
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
bd = t.index('\\begin{document}')
pre, body = t[:bd], t[bd:]

# ---------- flattening (conv of correctpool/tools/retip.py, with the paper's macros expanded first)
def conv(x):
    x = re.sub(r'\\label\{[^}]*\}', '', x)
    x = re.sub(r'\\CGcite(?:\[([^\]]*)\])?\{([^}]*)\}', lambda m: '[%s%s]' % (m.group(2), (', '+m.group(1)) if m.group(1) else ''), x)
    x = re.sub(r'\\CG(?:eq)?ref\{([^}]*)\}', r'[\1]', x)
    x = re.sub(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', r'[\1]', x)
    x = re.sub(r'\\(?:begin|end)\{[^}]*\}', ' ', x)
    for a, b in [(r'\\sN(?![A-Za-z])', '(sN)'), (r'\\wN(?![A-Za-z])', '(wN)'), (r'\\N(?![A-Za-z])', '(N)'), (r'\\G(?![A-Za-z])', '(G)'),
                 (r'\\PiB\{([^{}]*)\}', r'Pi^0_\1'), (r'\\SiB\{([^{}]*)\}', r'Sigma^0_\1'), (r'\\unit\s*\{?([A-Za-z])\}?', r'\1^+'),
                 (r'\\NN(?![A-Za-z])', 'N'), (r'\\JJ(?![A-Za-z])', 'J'), (r'\\Pow(?![A-Za-z])', 'P'), (r'\\dens(?![A-Za-z])', 'dens'),
                 (r'\\res(?![A-Za-z])', ' restricted to '), (r'\\cat(?![A-Za-z])', ' followed by '), (r'\\ww(?![A-Za-z])', 'W'),
                 (r'\\(?:mathcal|mathfrak|mathbb|mathsf|mathbf|mathrm|operatorname|boldsymbol|emph|textbf|text)(?![A-Za-z])', ''),
                 (r'\\(?:left|right|big|Big|bigl|bigr|Bigl|Bigr|qquad|quad|,|;|!|:)(?![A-Za-z])', ' '), (r'\\ ', ' '),
                 (r'\\\{', '('), (r'\\\}', ')'), (r'\\\|', '||'), (r'\\%', ' percent ')]:
        x = re.sub(a, b, x)
    x = re.sub(r'\\["\'`^~=.]\s*\{?([A-Za-z])\}?', r'\1', x)
    x = re.sub(r'\\[kcvuH]\s*\{([A-Za-z])\}', r'\1', x)
    x = re.sub(r'\{\\([lLoO])\}', r'\1', x)
    x = re.sub(r'\\([lLoO])(?![A-Za-z])', r'\1', x)
    for _ in range(3):
        x = re.sub(r'\\[td]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}', r'(\1)/(\2)', x)
    x = re.sub(r'\\tfrac12', '1/2', x)
    x = x.replace('$', '').replace('\\\\', ' ').replace('~', ' ')
    x = re.sub(r'\\([A-Za-z]+)', r' \1 ', x)
    x = x.replace('\\', '').replace('{', '').replace('}', '')
    x = x.replace('#', '').replace('%', '').replace('&', ' ')
    x = ' '.join(x.split())
    x = re.sub(r' ([,.;:)\]])', r'\1', x); x = re.sub(r'([(\[]) ', r'\1', x); x = re.sub(r' ?_ ?', '_', x); x = re.sub(r' ?\^ ?', '^', x)
    return x
def esc(x, lim=900):
    if len(x) > lim:
        x = x[:lim].rsplit(' ', 1)[0] + ' ...'
    return x.replace('_', '\\_').replace('^', '\\textasciicircum{}')

ENVS = 'theorem|lemma|proposition|corollary|definition|remark'
tips = []
seen = set()
for m in re.finditer(r'\\label\{([^}]*)\}', body):
    lb = m.group(1); k = m.start()
    if lb in seen: raise SystemExit('duplicate label '+lb)
    seen.add(lb)
    # section-like?
    sm = None
    for s in re.finditer(r'\\(section|subsection|subsubsection)\{((?:[^{}]|\{[^{}]*\})*)\}\s*\\label\{%s\}' % re.escape(lb), body):
        sm = s
    if sm:
        tips.append((lb, '%s: %s' % (sm.group(1).capitalize(), conv(sm.group(2))))); continue
    cm = re.search(r'\\caption\{((?:[^{}]|\{[^{}]*\})*)\}\s*\\label\{%s\}' % re.escape(lb), body)
    if cm:
        tips.append((lb, 'Table: %s' % conv(cm.group(1)))); continue
    best = None
    for e in re.finditer(r'\\begin\{(%s|equation|align|gather|multline)\}(\[(?:[^\[\]]|\[[^\]]*\])*\])?' % ENVS, body[:k]):
        env = e.group(1)
        end = body.find('\\end{%s}' % env, e.end())
        if end > k: best = (env, (e.group(2) or '')[1:-1], body[e.end():end])
    if best is None: raise SystemExit('label without environment: '+lb)
    env, title, txt = best
    if env in ENVS.split('|'):
        head = env.capitalize() + ((' - ' + conv(title)) if title else '')
        tips.append((lb, '%s: %s' % (head, conv(txt))))
    else:
        tips.append((lb, 'Equation: %s' % conv(txt)))
tiplines = ['\\expandafter\\gdef\\csname CGTip@%s\\endcsname{%s}' % (lb, esc(tx)) for lb, tx in tips]

# ---------- bibliography tooltips
bibs = []
bb = body[body.index('\\begin{thebibliography}'):body.index('\\end{thebibliography}')]
items = re.split(r'\\bibitem\{', bb)[1:]
for it in items:
    key, rest = it.split('}', 1)
    rest = re.sub(r'\\href\{[^}]*\}\{([^}]*)\}', r'\1', rest)
    rest = re.sub(r'\\doi\{([^}]*)\}', r'doi:\1', rest)
    rest = re.sub(r'\\url\{([^}]*)\}', r'\1', rest)
    bibs.append((key, conv(rest)))
biblines = ['\\expandafter\\gdef\\csname CGBib@%s\\endcsname{%s}' % (k, esc(v)) for k, v in bibs]

# ---------- preamble
a = pre.index('\\usepackage[pagebackref=true,unicode]{hyperref}')
b = pre.index('\\makeatother', pre.rindex('CGBib@')) + len('\\makeatother')
head_new = r'''\usepackage[pagebackref=true,unicode]{hyperref}
\usepackage{bookmark}
\usepackage{array}
\usepackage{pdfcomment}

% Hover previews for internal references and citations (no layout change).
\makeatletter
\let\CG@origref\ref
\let\CG@origeqref\eqref
\newcommand{\CG@gettip}[1]{\@ifundefined{CGTip@#1}{Reference: #1}{\csname CGTip@#1\endcsname}}
\DeclareRobustCommand{\CGref}[1]{\pdftooltip{\CG@origref{#1}}{\CG@gettip{#1}}}
\DeclareRobustCommand{\CGeqref}[1]{\pdftooltip{\CG@origeqref{#1}}{\CG@gettip{#1}}}
\makeatother

\hypersetup{
  colorlinks=false,
  pdfborder={0 0 1},
  linkbordercolor={1 0 0},
  citebordercolor={0 0.3 1},
  urlbordercolor={0 0.6 0.6},
  filebordercolor={0 0.6 0.6},
  linktoc=all,
  bookmarksnumbered=true,
  bookmarksopen=true,
  bookmarksopenlevel=1,
  pdfstartview=FitH,
  pdftitle={Valdivia's question and webs of Nikodym sets},
  pdfauthor={Víctor Casaña-Giner},
  pdfsubject={Boolean algebras, finitely additive measures and uniform boundedness},
  pdfkeywords={Nikodym property, increasing web, Boolean algebra, bounded finitely additive measure, Borel filter, Jordan measurability, Sacks forcing}
}
% Back-references in the bibliography.
\renewcommand*{\backref}[1]{}
\renewcommand*{\backrefalt}[4]{%
  \ifcase #1 %
    \relax
  \or
    \ (Cited on p.~#2.)%
  \else
    \ (Cited on pp.~#2.)%
  \fi}
\newcommand{\doi}[1]{\href{https://doi.org/#1}{\nolinkurl{doi:#1}}}

% In \cite[note]{key} the note (e.g. a section number) is linked too.
\makeatletter
\let\CG@origcite\cite
\renewcommand*{\cite}[2][]{\def\CG@citekey{#2}%
  \ifx\relax#1\relax\CG@origcite{#2}\else\CG@origcite[#1]{#2}\fi}
\def\@cite#1#2{{\@citestyle[\citeform{#1}\if@tempswa, \hyper@link{cite}{cite.\CG@citekey}{#2}\fi]}}
\newcommand{\CG@getbib}[1]{\@ifundefined{CGBib@#1}{Reference: #1}{\csname CGBib@#1\endcsname}}
\newcommand{\CG@citeplain}[1]{\pdftooltip{\cite{#1}}{\CG@getbib{#1}}}
\newcommand{\CG@citeopt}[2][]{\pdftooltip{\cite[#1]{#2}}{\CG@getbib{#2}}}
\DeclareRobustCommand{\CGcite}{\@ifnextchar[{\CG@citeopt}{\CG@citeplain}}
% one line per label and per reference:
''' + '\n'.join(tiplines) + '\n' + '\n'.join(biblines) + '\n\\makeatother'
pre_new = pre[:a] + head_new + pre[b:]
open(out, 'w', encoding='utf-8').write(pre_new + body)
print('labels', len(tips), 'bib', len(bibs), 'max tip', max(len(x[1]) for x in tips))
