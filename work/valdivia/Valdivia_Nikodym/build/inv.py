import re,sys,collections
t=open(sys.argv[1],encoding='utf-8').read()
b=t.index('\\begin{document}')
doc=t[b:t.index('\\begin{thebibliography}')]
# sections
secs=[(m.start(),m.group(1)) for m in re.finditer(r'\\section\{.*?\}\\label\{([^}]*)\}',doc)]
def secof(pos):
    s='abs'
    for p,l in secs:
        if p<=pos: s=l
        else: break
    return s
# math segments
math=[]
for m in re.finditer(r'\$([^$]+)\$',doc): math.append((m.start(),m.group(1)))
for m in re.finditer(r'\\begin\{(equation|align|gather|multline)\}(.*?)\\end\{\1\}',doc,re.S): math.append((m.start(),m.group(2)))
tok=re.compile(r'\\(mathcal|mathfrak|mathbb|mathsf|mathbf|mathrm|operatorname|boldsymbol|dot|widehat|underline|overline)\s*\{?\s*(\\?[A-Za-z]+)\}?|\\([A-Za-z]+)|([A-Za-z])')
inv=collections.defaultdict(lambda: collections.Counter())
skip=set('begin end label text quad qquad le ge in subseteq setminus cup cap bigcup bigcap sum prod int left right big Big bigl bigr Bigl Bigr to infty ldots cdots dots cdot times ne neq wedge vee bigvee neg triangle emptyset varnothing frac sqrt lfloor rfloor lceil rceil log exp min max sup inf lim limsup liminf forall exists restriction uparrow downarrow mapsto colon longrightarrow Longrightarrow Longleftrightarrow iff Rightarrow ll gg equiv sim otimes oplus sqcup bigsqcup binom tfrac aleph partial nolimits limits mid cat res frown upharpoonright langle rangle lVert rVert norm Vdash pm mp ast star circ bullet prime subset supset supseteq notin ni not aligned split gathered CGref CGeqref CGcite hfill qedsymbol texorpdfstring emph textbf nolinkurl href bigr bigl iota upsilon tag dfrac displaystyle'.split())
for pos,s in math:
    s=re.sub(r'\\text\{[^}]*\}','',s); s=re.sub(r'\\label\{[^}]*\}','',s); s=re.sub(r'\\CG(eq)?ref\{[^}]*\}','',s)
    sec=secof(pos)
    for m in tok.finditer(s):
        if m.group(1): k='\\%s{%s}'%(m.group(1),m.group(2))
        elif m.group(3):
            if m.group(3) in skip: continue
            k='\\'+m.group(3)
        else: k=m.group(4)
        inv[k][sec]+=1
order=['abs']+[l for _,l in secs]
short={l:str(i) for i,l in enumerate(order)}
if len(sys.argv)>2:
    for k in sys.argv[2:]:
        print(k, ' '.join('%s:%d'%(short[s],inv[k][s]) for s in order if inv[k][s]))
else:
    print(' '.join('%s=%s'%(short[l],l) for l in order))
    for k in sorted(inv,key=lambda x:(x.startswith('\\'),x.lower(),x)):
        print(k.ljust(22), ' '.join('%s:%d'%(short[s],inv[k][s]) for s in order if inv[k][s]))
