import re
NF=r'(?<!\\mathbb )(?<!\\mathcal )(?<!\\mathfrak )(?<!\\mathbf )(?<!\\mathsf )(?<![A-Za-z\\])'
def apply(d):
    a,b=2159,2296
    # web and chosen families
    d.rep(2167,2167,"For every web $(\\Gamma_s)$ on $\\mathcal R$","For every web $(Q_s)$ on $\\mathcal R$")
    d.rep(2169,2169,"H_r=\\Gamma_{(l_1,\\ldots,l_r)}\\cap","\\mathcal R_r=Q_{(l_1,\\ldots,l_r)}\\cap")
    d.rep(2170,2170,"\\qquad H_0=\\mathcal R .","\\qquad \\mathcal R_0=\\mathcal R .")
    d.rep(2183,2183,"with its successive $\\Gamma$-children and","with its successive children in the web and")
    d.rep(2186,2186,"Fix any one $H=H_r$.","Fix any one $Q=\\mathcal R_r$.")
    # shift, ultrafilters, minimal set
    d.rep(2175,2175,"define the continuous shift $T$ by $A\\in Tq$ if and only if $\\{j:j+1\\in A\\}\\in q$.","define the continuous shift $\\operatorname{sh}$ by $A\\in\\operatorname{sh}(y)$ if and only if $\\{j:j+1\\in A\\}\\in y$.")
    d.rep(2175,2175,"forward invariant set $K$. Every forward orbit in $K$ is dense since its closure is invariant. Fix $p\\in K$ and put","forward invariant set $\\mathsf K$. Every forward orbit in $\\mathsf K$ is dense since its closure is invariant. Fix $y_0\\in\\mathsf K$ and put")
    d.rep(2177,2177,"\\pi_p(A)_t=\\mathbf 1_{\\{A\\in T^tp\\}},\\qquad \\mathcal R=\\pi_p[\\Pow(\\omega)].","\\pi_{y_0}(A)_t=\\mathbf 1_{\\{A\\in\\operatorname{sh}^t(y_0)\\}},\\qquad \\mathcal R=\\pi_{y_0}[\\Pow(\\omega)].")
    d.rep(2179,2179,"relatively clopen set $U$ in $K$. A finite subcover of $(T^{-j}U)_{j\\ge0}$","relatively clopen set $U$ in $\\mathsf K$. A finite subcover of $(\\operatorname{sh}^{-j}U)_{j\\ge0}$")
    d.rep(2179,2179,"Modulo any $q\\ge1$, $p$ selects one residue class. Translating a periodic pattern by that residue before applying $\\pi_p$ recovers the pattern.","Modulo any $q\\ge1$, $y_0$ selects one residue class. Translating a periodic pattern by that residue before applying $\\pi_{y_0}$ recovers the pattern.")
    d.rep(2181,2181,"Pull back a web along $\\pi_p$.","Pull back a web along $\\pi_{y_0}$.")
    d.rep(2291,2291,"by the residue selected by $p$ modulo $q_l$","by the residue selected modulo $q_l$ by the ultrafilter $y_0$ of \\CGeqref{eq:wordlift}")
    # tables
    n=d.sub(a,b,r'x_\{d\(n,i\)\}',r'x_{\\mathsf d(n,i)}'); assert n==4,n
    n=d.sub(a,b,NF+r'B_m(?![A-Za-z])',r'\\mathsf B_m'); assert n==7,n
    # the fixed family
    n=d.sub(2186,2296,r'x\\in H(?![A-Za-z_\'])',r'x\\in Q'); assert n==7,n
    d.rep(2207,2207,"one word in $H$ attains","one word in $Q$ attains")
    d.rep(2216,2216,"cover $H$ by the last possible index","cover $Q$ by the last possible index")
    # isolated derivatives
    n=d.sub(2221,2234,NF+r'J_m(?![A-Za-z])',r'A_m'); assert n==6,n
    # windows
    d.setline(2242,"The following two conditions are equivalent. The first is that for each $x\\in Q$ and all sufficiently large $m$, depending on $x$, the sequence $U_{m,j}(x)$ converges as $j\\to\\infty$. The second is that for all sufficiently large $m$ we have $\\sum_{b_{m,n}>0}p_{m,j}(n)\\to0$ as $j\\to\\infty$.")
    d.rep(2245,2245,"bounded below by $\\epsilon>0$","bounded below by $\\varepsilon>0$")
    d.rep(2245,2245,"below $\\epsilon/4$","below $\\varepsilon/4$")
    d.rep(2245,2245,"and $h$ times that mass","and $N$ times that mass, where $N$ is the number of columns in \\CGeqref{eq:table}")
    d.rep(2253,2253,"at most $h \\mathsf B_m(2Y_{m,j})/(2Y_{m,j})$","at most $N\\mathsf B_m(2Y_{m,j})/(2Y_{m,j})$")
    d.rep(2265,2265,"O_{m,x}(2^{-j\\theta_{m,x}})$ for some $\\theta_{m,x}>0$","O_{m,x}(2^{-j\\tau_{m,x}})$ for some $\\tau_{m,x}>0$")
    # oscillation
    d.rep(2278,2278,"O_m(x)&=\\limsup_j","\\operatorname{osc}_m(x)&=\\limsup_j")
    d.rep(2280,2280,"d_m=\\limsup_j","\\overline d_m=\\limsup_j")
    d.setline(2283,"For every $\\varepsilon>0$ one Toeplitz word $x\\in\\mathcal R$ satisfies $\\operatorname{osc}_m(x)\\ge S_m-\\varepsilon$ for every $m$. In particular $\\overline d_m\\le\\sup_{x\\in\\mathcal R}\\operatorname{osc}_m(x)=S_m\\le2N\\overline d_m$, where $N$ is the number of columns in \\CGeqref{eq:table}. For $c_Q=\\inf_{\\|\\nu\\|=1}\\sup_{x\\in Q}|\\nu(x)|>0$ there is a nonempty finite $Q'\\subseteq Q$ such that")
    d.rep(2285,2285,"\\max_{y\\in H'}O_m(y)\\ge c_H(S_m-\\eta)","\\max_{x\\in Q'}\\operatorname{osc}_m(x)\\ge c_Q(S_m-\\varepsilon)")
    d.rep(2289,2289,"Choose $\\delta>0$ with $(4h+2)\\delta<\\eta$.","Choose $\\delta>0$ with $(4N+2)\\delta<\\varepsilon$.")
    n=d.sub(2289,2289,r'2hY_\{m,j\}',r'2NY_{m,j}'); assert n==2,n
    d.rep(2289,2289,"the loss is at most $2h\\delta$","the loss is at most $2N\\delta$")
    d.rep(2293,2293,"Finally $c_H>0$ by","Finally $c_Q>0$ by")
    d.rep(2293,2293,"the closed absolutely convex hull of $H$ contains the ball of radius $c_H$ by Hahn--Banach. Take the common word with error $\\eta/2$ and approximate $c_H x$ within $c_H\\eta/(4h)$ by a finite absolutely convex combination from $H$. Each $O_m$ extends to a seminorm bounded by $2h$ times",
          "the closed absolutely convex hull of $Q$ contains the ball of radius $c_Q$ by Hahn--Banach. Take the common word with error $\\varepsilon/2$ and approximate $c_Q x$ within $c_Q\\varepsilon/(4N)$ by a finite absolutely convex combination from $Q$. Each $\\operatorname{osc}_m$ extends to a seminorm bounded by $2N$ times")
    for pat in [NF+r'[HKJ](?![A-Za-z])', NF+r'T(?![A-Za-z]|_\{m,j\})', r'\\Gamma', r'\\theta', r'\\eta(?![A-Za-z])', r'\\epsilon', r'(?<!\\mathsf )(?<![A-Za-z\\])h(?![A-Za-z])', r'(?<![A-Za-z\\])p(?![A-Za-z_])', NF+r'O_m\(x\)', r'(?<!\\overline )(?<![A-Za-z\\])d_m']:
        assert d.count(a,b,pat)==0,(pat,d.count(a,b,pat))
