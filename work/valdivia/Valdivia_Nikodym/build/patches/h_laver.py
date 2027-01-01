import re
NF=r'(?<!\\mathbb )(?<!\\mathcal )(?<!\\mathfrak )(?<!\\mathbf )(?<![A-Za-z\\])'
def apply(d):
    a,b=2013,2069
    # ground model: the letter of Section 19
    n=d.sub(a,b,r'\$V\$',r'$\\mathbf M$'); assert n==7,n
    # leaves
    n=d.sub(a,b,r'\\Lambda(?![A-Za-z])',r'\\Xi'); assert n==3,n
    # the sets of measures attached to the leaves
    n=d.sub(a,b,NF+r'M_t(?![A-Za-z])',r'\\mathcal V_t'); assert n==5,n
    d.rep(2062,2062,"\\in M_{t_i}$","\\in\\mathcal V_{t_i}$")
    # remainder elements: B (R is the ring of Section 2)
    n=d.sub(a,b,NF+r'R_k(?![A-Za-z])',r'B_k'); n+=d.sub(a,b,NF+r'R_\{k\+1\}',r'B_{k+1}'); n+=d.sub(a,b,NF+r'R_1(?![0-9])',r'B_1')
    assert n==9,n
    n=d.sub(a,b,NF+r'R(?![A-Za-z_])',r'B'); assert n==5,n
    # the bound of (20.3) is not written with the letter of the remainders
    d.rep(2044,2044,"|b_k|\\le B_k:=k+2^k\\sum_{1\\le i<k}q_iN_i,\\qquad q_k=(k+1)B_k+1 .","|b_k|\\le p_k:=k+2^k\\sum_{1\\le i<k}q_iN_i,\\qquad q_k=(k+1)p_k+1 .")
    # the real bound D
    d.rep(2027,2027,"for any $q$, $D>0$ and $\\mathcal E$","for any $q$, $M>0$ and $\\mathcal E$")
    d.rep(2029,2029,"|\\nu_l(A_l)|>D,","|\\nu_l(A_l)|>M,")
    d.rep(2031,2031,"with value greater than $D+1$ in modulus","with value greater than $M+1$ in modulus")
    d.rep(2031,2031,"has modulus greater than $D$ and is recorded","has modulus greater than $M$ and is recorded")
    d.rep(2048,2048,"use \\CGeqref{eq:laverlarge} with $D=k+1$","use \\CGeqref{eq:laverlarge} with $M=k+1$")
    # pieces of the partition of omega: O_s (D_s is the block at node s of Section 9)
    d.rep(2060,2060,"writing $D_\\varnothing=\\omega$ and $D_s=D_{s^\\frown0}\\sqcup D_{s^\\frown1}$.","writing $O_\\varnothing=\\omega$ and $O_s=O_{s^\\frown0}\\sqcup O_{s^\\frown1}$.")
    d.rep(2060,2060,"coloured in $D_{x\\res k}\\setminus D_{x\\res(k+1)}$","coloured in $O_{x\\res k}\\setminus O_{x\\res(k+1)}$")
    # designated nodes: t(i) (t_p are the integers of the intervals I_p)
    n=d.sub(a,b,r'(?<![A-Za-z\\])t_\{a\(k\)\}',r't(a(k))'); assert n==2,n
    n=d.sub(a,b,r'(?<![A-Za-z\\])t_([ik0])(?![A-Za-z0-9])',r't(\1)'); assert n==8,n
    d.rep(2042,2042,"any $|\\nu_h^i|(A_l^k)\\ge2^{-k}$ for $1\\le i<k$, $h<q_i$.","any $|\\nu_u^i|(A_l^k)\\ge2^{-k}$ for $1\\le i<k$, $u<q_i$.")
    # fibres written with the map a; set of successful steps S
    d.rep(2036,2036,"and every fibre $J_i=a^{-1}(i)$ infinite.","and every fibre $a^{-1}(i)$ infinite.")
    d.rep(2051,2051,"For fixed $i,h$ the paths missing the generic filter at every step $k\\ge h$ in $J_i$ form","For fixed $e,n$ the paths missing the generic filter at every step $k\\ge n$ in $a^{-1}(e)$ form")
    d.rep(2051,2051,"whose successful steps $I$ meet every $J_i$ infinitely often","whose successful steps $S$ meet every $a^{-1}(i)$ infinitely often")
    d.rep(2051,2051,"At steps $k\\in I$ the elements","At steps $k\\in S$ the elements")
    d.rep(2057,2057,"For $k\\in I$ we have","For $k\\in S$ we have")
    n=d.sub(2060,2062,r'I\\cap J_i',r'S\\cap a^{-1}(i)'); assert n==4,n
    for pat in [NF+r'[VRIJ](?![A-Za-z])', r'\\Lambda', NF+r'D(?![A-Za-z_])', NF+r'D_[s\\{]', NF+r'M_', r'(?<![A-Za-z\\])t_', r'(?<![A-Za-z\\])h(?![A-Za-z])']:
        assert d.count(a,b,pat)==0,(pat,d.count(a,b,pat))
