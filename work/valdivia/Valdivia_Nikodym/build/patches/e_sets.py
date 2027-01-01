from fw import tok
NF = r'(?<!\\mathbb )(?<!\\mathcal )(?<![A-Za-z\\])'
def apply(d):
    # ================= Hilbert space example (1579-1605)
    d.rep(1581,1581,"Its family $\\Phi$ plays the role","Its family $\\Upsilon$ plays the role")
    d.rep(1581,1581,"A subset $B$ of a Banach space $Y$ is called \\emph{uniform boundedness deciding} if every subset of the dual space $Y^*$ that is pointwise bounded on $B$ is norm bounded.",
          "A subset $B$ of a Banach space is called \\emph{uniform boundedness deciding} if every subset of the dual space that is pointwise bounded on $B$ is norm bounded.")
    d.sub(1583,1604,tok('Y'),r'\\mathbb H',expect=11)
    d.sub(1585,1585,r'\\Phi(?![A-Za-z])',r'\\Upsilon',expect=2)
    d.sub(1585,1604,r'(?<![A-Za-z\\])Z_',r'\\mathbb H_',expect=11)
    d.sub(1585,1604,r'(?<![A-Za-z\\])Z(?![A-Za-z_])',r'\\mathbb H_\\infty',expect=7)
    d.rep(1604,1604,"The dual of a dense subspace $G$ of","The dual of a dense subspace $E$ of")
    d.rep(1604,1604,"Hence $G$ is barrelled","Hence $E$ is barrelled")
    # ================= Nikodym sets in a sigma-algebra (1606-1714)
    d.rep(1608,1608,"A Nikod\\'ym set $\\Delta$ for $\\mathrm{ba}(\\mathcal A)$ is called a \\emph{strong Nikod\\'ym set} if every increasing sequence of sets with union $\\Delta$ has a term that is a Nikod\\'ym set for $\\mathrm{ba}(\\mathcal A)$.",
          "A family $Q\\subseteq\\mathcal A$ that has $\\sN$ in the sense of Definition~\\CGref{def:web}, with $\\mathrm{ba}(\\mathcal A)$ as the ambient space, is called a \\emph{strong Nikod\\'ym set} for $\\mathrm{ba}(\\mathcal A)$.")
    d.rep(1617,1617,"We use the notation $Q^{[d]}$, $\\eta^d$, $T_n$ and $\\mathcal S$ of Section~\\CGref{sec:notationB} for Borel sets","We use the notation $B^{[d]}$, $\\eta^d$, $T_n$ and $\\mathcal S$ of Section~\\CGref{sec:symbols} for Borel sets")
    d.rep(1630,1630,"and take the value $k/2$ at $Q_k^{[n]}$ with $Q_k=\\{(x,y)\\in X:r_k(x)=1\\}$.","and take the value $k/2$ at $\\{r_k=1\\}^{[n]}$, where $\\{r_k=1\\}$ is now the Borel set $\\{(x,y)\\in X:r_k(x)=1\\}$.")
    d.rep(1632,1632,"The proof of Lemma~\\CGref{lem:boundary} uses only that $\\mathcal A$ contains $\\mathcal S$, that the $W_p$ are disjoint, and \\CGeqref{eq:second}. So its two parts hold for $\\Sigma$ in place of $\\mathcal A$ and for elements $V_\\xi\\in\\Sigma$ of the forms used below.",
          "Identifying $A\\in\\Sigma$ with the sequence $(A(d))_{d\\in\\omega}$, the algebra $\\Sigma$ is the product of countably many copies of the algebra of Borel subsets of $X$. So Lemma~\\CGref{lem:boundary} applies to $\\mathcal D=\\Sigma$.")
    d.rep(1640,1640,"and indices $j_p$ with \\CGeqref{eq:W}, and after passing to a subsequence also with \\CGeqref{eq:Wtail}.","and indices $j_p$ with \\CGeqref{eq:W}, and after passing to a subsequence also with \\CGeqref{eq:Wtail}, both for $\\nu_j=\\theta_j$.")
    d.sub(1646,1646,tok('P'),'B',expect=2)
    d.rep(1651,1651,"An \\emph{increasing web} in a set $\\Delta$ is a family $(\\Delta_\\sigma)$ of subsets of $\\Delta$, indexed by the finite sequences $\\sigma$ in $\\omega$, such that $\\Delta_\\emptyset=\\Delta$ and, for every $\\sigma$, the sets $\\Delta_{\\sigma^\\frown n}$, $n\\in\\omega$, increase to $\\Delta_\\sigma$. The set $\\Delta\\subseteq\\mathcal A$ is a \\emph{web Nikod\\'ym set} for $\\mathrm{ba}(\\mathcal A)$ if for every increasing web in $\\Delta$ there is an infinite sequence in $\\omega$ such that $\\Delta_\\sigma$ is a Nikod\\'ym set for all its finite initial segments $\\sigma$. Every web Nikod\\'ym set is a strong Nikod\\'ym set.",
          "A family $Q\\subseteq\\mathcal A$ that has $\\wN$ in the sense of Definition~\\CGref{def:web}, with $\\mathrm{ba}(\\mathcal A)$ as the ambient space, is called a \\emph{web Nikod\\'ym set} for $\\mathrm{ba}(\\mathcal A)$. Every web Nikod\\'ym set is a strong Nikod\\'ym set.")
    # Lemma (category): family Q, double subscripts, subsets S of omega, closed sets C, open sets U
    d.sub(1665,1673,r'\\Delta(?![_^A-Za-z])','Q',expect=4)
    d.rep(1685,1685,"on $\\Delta=\\Delta^{(2)}$ hold","on $Q=\\Delta^{(2)}$ hold")
    d.sub(1689,1708,r'n_\{p-1\}','m_{p-1}',expect=1)
    d.sub(1689,1708,r'n_p','m_p',expect=16)
    d.rep(1689,1689,"we can choose $n_0<n_1<\\cdots$ and","we can choose $m_0<m_1<\\cdots$ and")
    d.rep(1704,1704,"Let $n_0<n_1<\\cdots$ be such indices, $n_0\\ge n_*$.","Let $m_0<m_1<\\cdots$ be such indices, $m_0\\ge n_*$.")
    n=0
    n+=d.sub(1665,1709,r'\\eta\^\{([^}]*)\}_j',r'\\eta_{\1,j}')
    n+=d.sub(1665,1709,r'\\eta\^n_j',r'\\eta_{n,j}')
    n+=d.sub(1665,1709,r'\\eta_j\^\{([^}]*)\}',r'\\eta_{\1,j}')
    n+=d.sub(1665,1709,r'\\eta_j\^n',r'\\eta_{n,j}')
    assert n==35, n
    assert d.count(1665,1709,r'\\eta_j\^')==0
    assert d.count(1665,1709,r'\\eta\^')==0
    d.sub(1665,1673,r'x\^n_j',r'x_{n,j}',expect=4)
    d.sub(1665,1673,tok('Z'),'S',expect=20)
    d.sub(1669,1673,r'(?<![A-Za-z\\])F_',r'C_',expect=8)
    d.sub(1673,1673,r'(?<![A-Za-z\\])G_',r'U_',expect=4)
    d.sub(1665,1673,r'\\inQ',r'\\in Q',expect=3)
    d.rep(1669,1669,"\\bigcup_MF_{n,M}","\\bigcup_MC_{n,M}")
    d.sub(1673,1673,r'\\bigcap_qG_q',r'\\bigcap_qU_q',expect=2)
    d.sub(1695,1695,tok('Z'),'S',expect=4)
    d.rep(1676,1676,"Lemma~\\CGref{lem:norming} and its proof hold for countably many coordinates with any indexing. So for $\\theta\\in\\mathrm{ba}(\\Sigma_2)$ and $B\\in\\Sigma_2$ there is a smooth set $V\\subseteq B$ with $|\\theta(V)|\\ge|\\theta|(B)/4$. For $D\\subseteq\\omega$ put $X_D=D\\times\\omega\\times X$.",
          "A bijection of $\\omega\\times\\omega$ with $\\omega$ carries $\\Sigma_2$ onto $\\Sigma$ and the smooth sets onto the sets all of whose sections are balanced. So, by Lemma~\\CGref{lem:norming}, for $\\theta\\in\\mathrm{ba}(\\Sigma_2)$ and $B\\in\\Sigma_2$ there is a smooth set $V\\subseteq B$ with $|\\theta(V)|\\ge|\\theta|(B)/4$. For $S\\subseteq\\omega$ put $X_S=S\\times\\omega\\times X$.")
    d.rep(1679,1679,"For the extensions $\\sigma$ of $(n,m)$ let $\\Delta_\\sigma=\\Delta_{n,m}$. This is an increasing web in $\\Delta^{(2)}$.","For the extensions $s$ of $(n,m)$ let $\\Delta_s=\\Delta_{n,m}$. This is a web on $\\Delta^{(2)}$.")
    d.rep(1712,1712,"For algebras we do not know, even under the continuum hypothesis, whether the strong Nikod\\'ym property implies the web Nikod\\'ym property.",
          "For algebras the results of this paper do not decide, even under the continuum hypothesis, whether the strong Nikod\\'ym property implies the web Nikod\\'ym property.")
    # ================= Graded products (1715-1808)
    d.sub(1744,1744,r'Q_d','P_d',expect=5)
    d.rep(1744,1744,"The proof of Lemma~\\CGref{lem:boundary}(a) uses only $\\mathcal S\\subseteq\\mathcal A_{\\mathrm{gr}}$ and gives $\\xi$ with $\\theta_j(V_\\xi)=0$ for all $j$.",
          "Lemma~\\CGref{lem:boundary}(a), applied to $\\mathcal D=\\mathcal A_{\\mathrm{gr}}$ and to each $\\theta_j$, gives $\\xi$ with $\\theta_j(V_\\xi)=0$ for all $j$.")
    d.rep(1750,1750,"Let $\\sup_js_j<\\infty$. The argument of Section~\\CGref{ssub:casetwo} up to \\CGeqref{eq:Wtail} is valid in every algebra. It gives pairwise disjoint $W_p\\in\\mathcal A_{\\mathrm{gr}}$ and indices $j_p$ with \\CGeqref{eq:W} and \\CGeqref{eq:Wtail}.",
          "Let $\\sup_js_j<\\infty$. Then $|\\theta_j(A)|\\le|\\eta_j(A)|+s_j$ and $\\|\\theta_j\\|\\ge\\|\\eta_j\\|-s_j$, so $(\\theta_j)$ is pointwise bounded on $\\mathcal A_{\\mathrm{gr}}$ and $\\sup_j\\|\\theta_j\\|=\\infty$. Lemma~\\CGref{lem:humpsplit}(b), applied to $(\\theta_j)$, gives pairwise disjoint $W_p\\in\\mathcal A_{\\mathrm{gr}}$ and indices $j_p$ with \\CGeqref{eq:W} and \\CGeqref{eq:Wtail} for $\\nu_j=\\theta_j$.")
    d.rep(1754,1754,"The proof of Lemma~\\CGref{lem:boundary}(b) uses only \\CGeqref{eq:second}, the disjointness of the $W_p$ and $\\mathcal S\\subseteq\\mathcal A_{\\mathrm{gr}}$. So \\CGeqref{eq:sigma} holds for some $\\xi$ and all $\\theta_j$, and \\CGeqref{eq:casetwo} gives a contradiction.",
          "By Lemma~\\CGref{lem:boundary}(b), applied to $\\mathcal D=\\mathcal A_{\\mathrm{gr}}$, \\CGeqref{eq:sigma} holds for some $\\xi$ and all $\\theta_j$, and \\CGeqref{eq:casetwo} gives a contradiction.")
    d.sub(1774,1797,r'\\mathcal F(?![A-Za-z])','Q',expect=7)
    d.sub(1774,1797,tok('J'),'C',expect=10)
    d.rep(1797,1797,"then, as in the last paragraph of its proof, the element $C$ obtained for $\\eta\\in\\mathrm{ba}(\\mathcal D_d)$ is in $\\mathcal G^d_{d-q_0}$.",
          "then the complements of the elements $A_i$ are in $\\mathcal G^d_{d-q+1}$, the meets of $l$ elements chosen among the $A_i$ and their complements are in $\\mathcal G^d_{d-q+1+\\lceil\\log_2l\\rceil}$, and the element $C$ obtained for $\\eta\\in\\mathrm{ba}(\\mathcal D_d)$, which is a join of at most $2^l$ of these meets, is in $\\mathcal G^d_{d-q+1+\\lceil\\log_2l\\rceil+l}\\subseteq\\mathcal G^d_{d-q_0}$.")
