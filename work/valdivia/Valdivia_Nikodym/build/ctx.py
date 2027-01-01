import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
pat=re.compile(sys.argv[2]); w=int(sys.argv[3]) if len(sys.argv)>3 else 35
only=set(sys.argv[4].split(',')) if len(sys.argv)>4 else None
b=t.index('\\begin{document}'); e=t.index('\\begin{thebibliography}')
secs=[(m.start(),m.group(1)) for m in re.finditer(r'\\(?:sub)*section\{.*?\}\\label\{([^}]*)\}',t)]
ress=[(m.start(),m.group(1)) for m in re.finditer(r'\\begin\{(?:theorem|lemma|proposition|corollary|definition|remark)\}(?:\[[^\]]*\])?\\label\{([^}]*)\}',t)]
def where(pos,L):
    s='-'
    for p,l in L:
        if p<=pos: s=l
        else: break
    return s
last=None;n=0
for m in pat.finditer(t,b,e):
    s=where(m.start(),secs)
    if only and s not in only: continue
    r=where(m.start(),ress)
    if (s,r)!=last: print('## %s / %s'%(s,r)); last=(s,r)
    c=t[max(b,m.start()-w):m.end()+w].replace('\n',' ')
    print('   ',c); n+=1
print('total',n)
