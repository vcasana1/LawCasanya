def apply(d):
    sym=open('/home/claude/v4/parts/symbols.tex',encoding='utf-8').read().rstrip('\n')
    cur=d.L[465-1]
    assert cur.startswith('\\section{Notation and boundedness on rings}'),cur
    d.setline(465,sym+'\n\n'+cur)
    # trace map: tr (tau is an exponent in Sections 10, 21 and 22)
    n=d.sub(585,590,r'\\tau\(Q\)',r'\\operatorname{tr}(Q)'); assert n==3,n
    d.rep(590,590,"Applying $\\tau$ gives a web on $R$","Applying $\\operatorname{tr}$ gives a web on $R$")
    # density: only dens (d is the coordinate of Part B)
    d.rep(764,764,"for $A\\subseteq\\omega$, write $d(A)$ for the limit when it exists, and put","for $A\\subseteq\\omega$, and put")
    d.rep(843,843,"We have $d(\\NN_i)=2^{-i-1}$ and $d(\\bigcup_{i\\ge r}\\NN_i)=2^{-r}$.","We have $\\dens(\\NN_i)=2^{-i-1}$ and $\\dens(\\bigcup_{i\\ge r}\\NN_i)=2^{-r}$.")
    # glued control words left by earlier replacements
    n=d.sub(415,2479,r'\\inQ(?![A-Za-z])',r'\\in Q'); n+=d.sub(415,2479,r'\\inC(?![A-Za-z])',r'\\in C'); assert n==8,n
    n=d.sub(415,2479,r'\\unit\\mathfrak J',r'\\unit{\\mathfrak J}'); assert n>0,n
