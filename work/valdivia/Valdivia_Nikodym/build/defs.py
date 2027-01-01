import re,sys,collections
t=open(sys.argv[1],encoding='utf-8').read()
b=t.index('\\begin{document}'); e=t.index('\\begin{thebibliography}')
doc=t[b:e]
cuts=[(m.start(),m.group(0)) for m in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|definition|remark)\}(\[[^\]]*\])?(\\label\{[^}]*\})?|\\(sub)*section\{[^}]*\}(\\label\{[^}]*\})?',doc)]
for i,(p,h) in enumerate(cuts):
    q=cuts[i+1][0] if i+1<len(cuts) else len(doc)
    lab=re.search(r'\\label\{([^}]*)\}',h); lab=lab.group(1) if lab else h[:30]
    body=doc[p:q]
    d=collections.defaultdict(set)
    for m in re.finditer(r'(?:[Ll]et|[Pp]ut|[Ss]et|[Ww]rite|[Dd]efine|[Tt]ake|where|and|with|Choose|choose|Fix|fix)\s+\$((?:\\[A-Za-z]+\s*)?[A-Za-z](?:\'|_\{[^{}$]*\}|_[A-Za-z0-9]|\^\{[^{}$]*\})*)\s*(?::=|=)\s*([^$]{1,40})',body):
        sym=re.sub(r'\s','',m.group(1)); rhs=re.sub(r'\s','',m.group(2))
        d[sym].add(rhs[:25])
    bad={k:v for k,v in d.items() if len(v)>=2}
    if bad: print(lab,'::',' | '.join('%s = %s'%(k,' ;; '.join(sorted(v))) for k,v in bad.items()))
