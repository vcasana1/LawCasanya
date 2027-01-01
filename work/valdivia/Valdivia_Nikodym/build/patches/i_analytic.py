import re
NF=r'(?<!\\mathbb )(?<!\\mathcal )(?<!\\mathfrak )(?<!\\mathbf )(?<!\\mathsf )(?<![A-Za-z\\])'
def apply(d):
    a,b=2070,2158
    # operators: \mathcal T (T is a tree in Sections 5 and 8)
    n=d.sub(a,2112,r'_T(?![A-Za-z])',r'_{\\mathcal T}'); assert n==7,n
    n=d.sub(a,2112,NF+r'T(?![A-Za-z])',r'\\mathcal T'); assert n==12,n
    # nodes of the web: t (s is the complex variable)
    d.rep(2095,2095,"For every web $(Q_s)$ on $Q$ and assignment $s\\mapsto \\mathcal T_s$ satisfying the scalar condition on $Q_s$ at each node","For every web $(Q_t)$ on $Q$ and assignment $t\\mapsto\\mathcal T_t$ satisfying the scalar condition on $Q_t$ at each node")
    # blocks of the compact operator
    d.rep(2102,2102,"$l_j=\\log N_j$, $J_j=[N_j,N_j^2)\\cap\\NN$, $H_j=\\sum_{n\\in J_j}1/n\\ge l_j$.","$l_j=\\log N_j$ and $\\mathsf h_j=\\sum_{N_j\\le n<N_j^2}1/n\\ge l_j$.")
    d.rep(2104,2104,"\\frac{j}{H_j\\sqrt n}\\nu_j\\quad(n\\in J_j)","\\frac{j}{\\mathsf h_j\\sqrt n}\\nu_j\\quad(N_j\\le n<N_j^2)")
    d.rep(2106,2106,"The intervals are disjoint. Cauchy--Schwarz bounds the norm by $(\\sum_j j^2/H_j)^{1/2}<1$","The intervals $[N_j,N_j^2)$ are disjoint. Cauchy--Schwarz bounds the norm by $(\\sum_j j^2/\\mathsf h_j)^{1/2}<1$")
    d.rep(2106,2106,"On $|s|\\le R$ the scalar contribution from block $j$ has modulus at most $jC_E N_j^{-2j+1+2R}$","On $|s|\\le M$ the scalar contribution from block $j$ has modulus at most $jC_E N_j^{-2j+1+2M}$")
    d.rep(2108,2108,"is the harmonic average on $J_i$ of","is the harmonic average over $N_i\\le n<N_i^2$ of")
    # Rademacher tables
    d.rep(2114,2114,"Fix a positive integer $h$. For $m,n\\ge1$, $1\\le i\\le h$,","Fix a positive integer $N$. For $m,n\\ge1$, $1\\le i\\le N$,")
    d.rep(2116,2116,"d(n,i)=h(n-1)+i-1,","\\mathsf d(n,i)=N(n-1)+i-1,")
    d.rep(2117,2117,"B_m(Y)=\\#","\\mathsf B_m(Y)=\\#")
    d.rep(2119,2119,"r_{d(n,i)+1}","r_{\\mathsf d(n,i)+1}")
    d.rep(2119,2119,"of norm at most $\\sqrt h$ by orthogonality","of norm at most $\\sqrt N$ by orthogonality")
    # prop:gains: statement as two equivalences with explicit quantifiers
    d.setline(2127,"Let $\\mathsf G:[1,\\infty)\\to[1,\\infty)$ be nondecreasing and unbounded, and let $Q\\subseteq\\Sigma_X$ be a strong Nikod\\'ym set for $\\ba(\\Sigma_X)$. The following two conditions are equivalent. The first is that for each $E\\in Q$ and all sufficiently large $m$, depending on $E$, there is $\\tau=\\tau_{m,E}>0$ with")
    d.rep(2129,2129,"W(1/u)^\\theta","\\mathsf G(1/u)^\\tau")
    d.setline(2131,"The second is that for all sufficiently large $m$ there is $\\tau_m>0$ with")
    d.rep(2134,2134,"\\frac{\\log Y}{W(\\log Y)^{2\\theta_m}}","\\frac{\\log Y}{\\mathsf G(\\log Y)^{2\\tau_m}}")
    d.setline(2136,"The following two conditions are also equivalent. The first is that for each $E\\in Q$ and all sufficiently large $m$, depending on $E$, the function $D_{m,E}$ extends meromorphically to a neighbourhood of $\\tfrac12$, which is the hypothesis of the strong test of Theorem~\\CGref{thm:analytic}. The second is that for all sufficiently large $m$ there is $\\varepsilon_m>0$ with $\\mathsf B_m(Y)=O_m(Y^{1-\\varepsilon_m})$.")
    d.rep(2139,2139,"$\\sum_{j\\ge0}e^{-2j}(j+1)/(u W(1/u)^{2\\theta_m})$","$\\sum_{j\\ge0}e^{-2j}(j+1)/(u\\,\\mathsf G(1/u)^{2\\tau_m})$")
    d.rep(2141,2141,"hence $B_m(Y)\\ll_m Y^{2\\sigma}$","hence $\\mathsf B_m(Y)\\ll_m Y^{2\\sigma}$")
    # rough sets
    d.rep(2144,2144,"For a nondecreasing $J:\\NN\\to[1,\\infty)$ tending to infinity and $0<\\rho<1$ put","For a nondecreasing $g:\\NN\\to[1,\\infty)$ tending to infinity and $0<c<1$ put")
    d.rep(2146,2146,"L_J=\\{E\\in\\Sigma_X:\\exists\\theta>0,\\ \\sum_l J(l)^{2\\theta}|\\widehat E_l|^2<\\infty\\},","L_g=\\{E\\in\\Sigma_X:\\exists\\tau>0,\\ \\sum_l g(l)^{2\\tau}|\\widehat E_l|^2<\\infty\\},")
    d.rep(2147,2147,"R_{J,\\rho}=\\{E\\in\\Sigma_X\\setminus L_J:\\lambda(E)<\\rho\\}","Q_{g,c}=\\{E\\in\\Sigma_X\\setminus L_g:\\lambda(E)<c\\}")
    n=d.sub(2150,2155,r'L_J(?![A-Za-z])',r'L_g'); assert n==5,n
    n=d.sub(2150,2155,r'R_\{J,\\rho\}',r'Q_{g,c}'); assert n==3,n
    d.rep(2153,2153,"The measures $\\log(1+J(l))r_l\\lambda$ tend to zero on $L_g$ and have unbounded norm. Indeed \\CGeqref{eq:gain} holds on this family for every table with $W(t)=\\min(t^{1/4},J(\\lfloor e^{\\sqrt t}\\rfloor))$. Split at $R=\\lfloor e^{1/\\sqrt u}\\rfloor$.",
          "The measures $\\log(1+g(l))r_l\\lambda$ tend to zero on $L_g$ and have unbounded norm. Moreover \\CGeqref{eq:gain} holds on this family for every table with $\\mathsf G(t)=\\min(t^{1/4},g(\\lfloor e^{\\sqrt t}\\rfloor))$. Split at $M=\\lfloor e^{1/\\sqrt u}\\rfloor$.")
    d.rep(2153,2153,"by $O_h(u^{1/4})$ and the remaining part by $O_{h,E}(J(R)^{-\\theta})$, so exponent $\\min(1,\\theta)$ works.","by $O_N(u^{1/4})$ and the remaining part by $O_{N,E}(g(M)^{-\\tau})$, so exponent $\\min(1,\\tau)$ works.")
    d.rep(2155,2155,"Partition the square into $p>2/\\rho$ equal","Partition the square into $p>2/c$ equal")
    d.rep(2155,2155,"with $J(l_j)\\ge e^{j^2}$","with $g(l_j)\\ge e^{j^2}$")
    # the point 1/2 is written explicitly (s_j are the sums of Section 13); u_j written as 1/l_j (u_k are ultrafilters)
    d.rep(2071,2071,"Write $s_0=1/2$ and set","Set")
    d.rep(2108,2108,"Set $u_j=1/l_j$. In $\\Phi_{\\mathcal T}(s_0+u_j)-\\Phi_{\\mathcal T}(s_0+2u_j)$ the coefficient","In $\\Phi_{\\mathcal T}(\\tfrac12+1/l_j)-\\Phi_{\\mathcal T}(\\tfrac12+2/l_j)$ the coefficient")
    d.rep(2108,2108,"of $i f(u_j\\log n)$,","of $i f(\\log n/l_j)$,")
    d.rep(2108,2108,"since $1\\le u_j\\log n<2$ there","since $1\\le\\log n/l_j<2$ there")
    n=d.sub(a,b,r's_0(?![A-Za-z0-9])',r'\\tfrac12'); assert n==12,n
    assert d.count(a,b,r'(?<![A-Za-z\\])u_j')==0
    for pat in [NF+r'[TJRW](?![A-Za-z])', NF+r'H(?![A-Za-z\\])', r'\\theta', r'\\rho', r'(?<!\\mathsf )(?<![A-Za-z\\])h(?![A-Za-z])', NF+r'B_m', r'(?<!\\mathsf )(?<![A-Za-z\\])d\(n']:
        assert d.count(a,b,pat)==0,(pat,d.count(a,b,pat))
