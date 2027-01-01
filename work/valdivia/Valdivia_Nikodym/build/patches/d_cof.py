from fw import tok
NF = r'(?<!\\mathbb )(?<!\\mathcal )(?<![A-Za-z\\])'
def apply(d):
    # intervals of length n+1 in sans serif
    d.sub(1394,1468,r'(?<![A-Za-z\\])J_',r'\\mathsf J_',expect=14)
    d.rep(1408,1408,"By the claim in Section~\\CGref{ssub:casetwo}, which holds in every algebra, for all $m,M\\in\\mathbb N$ there are",
          "By Lemma~\\CGref{lem:humpsplit}(a), applied $m$ times starting from $x_k$, for all $m,M\\in\\mathbb N$ there are")
    # rule and reserves
    d.rep(1442,1442,"$\\mathsf R(d,\\mathcal P)\\wedge F\\ne0$ for all $F\\in\\mathcal P$","$\\mathsf R(d,\\mathcal P)\\wedge a\\ne0$ for all $a\\in\\mathcal P$")
    d.sub(1452,1458,r'\\pi\(d,m\)',r'\\operatorname{pair}(d,m)',expect=4)
    d.sub(1456,1456,tok('F'),'a',expect=7)
    d.sub(1456,1456,tok('G'),'B',expect=7)
    # guessing on intervals: end points l_i
    d.sub(1466,1468,r'(?<![A-Za-z\\])u_',r'l_',expect=11)
    # vectors with small reserves: atoms a
    n=d.sub(1480,1480,NF+r'F(?![A-Za-z])','a',note='atoms in lem:third'); assert n==9,n
    # construction
    d.sub(1489,1501,NF+r'Q(?![A-Za-z_])','B',expect=6)
    d.rep(1501,1501,"(\\alpha_\\beta,\\delta_\\beta)","(\\alpha_\\beta,\\zeta_\\beta)")
    d.rep(1509,1509,"The elements $Q_k$ of Section~\\CGref{sub:fails} are in $\\mathfrak M_0$, so $Q_k^{[n]}\\in\\mathfrak A_0$ and $\\|\\rho_{n,k}\\|\\ge\\rho_{n,k}(Q_k^{[n]})=k/2$.",
          "The elements $\\{r_k=1\\}$ of Section~\\CGref{sub:fails} are in $\\mathfrak M_0$, so $\\{r_k=1\\}^{[n]}\\in\\mathfrak A_0$ and $\\|\\rho_{n,k}\\|\\ge\\rho_{n,k}(\\{r_k=1\\}^{[n]})=k/2$.")
    # series along almost disjoint sets
    d.sub(1512,1512,r'\\mathbb E(?![A-Za-z])',r'\\mathcal D',expect=3)
    d.sub(1512,1524,r'(?<![A-Za-z\\])Z_',r'S_',expect=8)
    d.sub(1532,1532,NF+r'Q(?![A-Za-z_])','B',expect=3)
    # lower bound for the cardinality
    d.rep(1561,1561,"Let $\\mathfrak b$ be the least cardinality of a set $\\mathcal H\\subseteq\\omega^\\omega$","Recall from Section~\\CGref{sub:threshold} that $\\mathfrak b$ is the least cardinality of a set $\\mathcal H\\subseteq\\omega^\\omega$")
    d.sub(1561,1574,r'\\mathcal F(?![A-Za-z])','Q',expect=11)
    d.rep(1568,1568,"We write $\\mathsf e_x$ for the unit mass at $x\\in\\mathbb K$. If distinct points","If distinct points")
    d.sub(1568,1572,r'\\mathsf e_',r'\\delta_',expect=4)
    d.sub(1572,1574,r'\\mathcal K(?![A-Za-z])',r'\\mathcal L',expect=3)
    d.sub(1574,1574,tok('T'),'C',expect=6)
