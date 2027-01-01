# per unit (result + its proof, or free text of a (sub)section): letters that occur in more than one form
import re,sys,collections
t=open(sys.argv[1],encoding='utf-8').read()
b=t.index('\\begin{document}'); e=t.index('\\begin{thebibliography}')
doc=t[b:e]
# units: split at theorem-like begins and at \section/\subsection
cuts=[(m.start(),m.group(0)) for m in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|definition|remark)\}(\[[^\]]*\])?(\\label\{[^}]*\})?|\\(sub)*section\{[^}]*\}(\\label\{[^}]*\})?',doc)]
units=[]
for i,(p,h) in enumerate(cuts):
    q=cuts[i+1][0] if i+1<len(cuts) else len(doc)
    lab=re.search(r'\\label\{([^}]*)\}',h); units.append((lab.group(1) if lab else h[:30],doc[p:q]))
def maths(s):
    out=[]
    for m in re.finditer(r'\$([^$]+)\$',s): out.append(m.group(1))
    for m in re.finditer(r'\\begin\{(equation|align|gather|multline)\}(.*?)\\end\{\1\}',s,re.S): out.append(m.group(2))
    return out
tf=r'(?:\\(mathcal|mathfrak|mathbb|mathsf|mathbf|mathrm|operatorname|dot|widehat|overline|underline)\s*\{?\s*)?'
rx=re.compile(tf+r'(\\(?:alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|kappa|lambda|mu|nu|xi|pi|varpi|rho|sigma|varsigma|tau|phi|varphi|chi|psi|omega|Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega)(?![A-Za-z])|(?<![A-Za-z\\])[A-Za-z](?![A-Za-z]))\}?\s*(_\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|_[A-Za-z0-9*]|_\\[A-Za-z]+)?')
skipcmd=set('text label CGref CGeqref CGcite begin end qquad quad left right big Big bigl bigr Bigl Bigr'.split())
def kind(sub):
    if not sub: return 'bare'
    s=sub[1:].strip('{}')
    s=re.sub(r'\s','',s)
    if re.fullmatch(r'[0-9]+',s): return 'num'
    if re.fullmatch(r'\\(xi|zeta|alpha|beta)(_.*)?|\\xi_[a-z0-9]+',s): return 'ord'
    return 'idx:'+s
sel=set(sys.argv[2:]) 
for lab,body in units:
    forms=collections.defaultdict(collections.Counter)
    for s in maths(body):
        s=re.sub(r'\\(text|label|CGref|CGeqref|operatorname|mathrm)\{[^}]*\}','',s)
        s=re.sub(r'\\CGcite(\[[^\]]*\])?\{[^}]*\}','',s)
        for m in rx.finditer(s):
            face=m.group(1) or ''; let=m.group(2)
            if face in ('mathrm','operatorname'): continue
            forms[(face,let)][kind(m.group(3))]+=1
    rows=[]
    for (face,let),c in sorted(forms.items()):
        if sel and let not in sel: continue
        ks=list(c)
        # interesting: bare plus indexed, or >=2 different index kinds reduced to index-letter classes
        cls=set()
        for k in ks:
            if k=='bare': cls.add('bare')
            elif k=='num': cls.add('num')
            elif k=='ord': cls.add('ord')
            else:
                x=k[4:]
                cls.add('i' if re.fullmatch(r"[a-z]('|_[a-z0-9]|\+1|-1)?(\([a-z]\))?",x) else 'o:'+x[:10])
        if len(cls)>=2 and not (cls<={'bare','i','num'} and let.islower() and len(let)==1 and let in 'xyzwuvabcfgtspqkmnljidehr'):
            rows.append('%s%s{%s}'%(('\\'+face+' ') if face else '',let,', '.join('%s'%k.replace('idx:','_') for k in ks)))
    if rows: print(lab,'::',' | '.join(rows))
