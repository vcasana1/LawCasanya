from fw import tok
def apply(d):
    # ================= Section "One coordinate" (1135-1206)
    d.rep(1138,1138,"if there is $K\\in\\mathbb N$ with","if there is $k_0\\in\\mathbb N$ with")
    d.rep(1140,1140,"\\text{for all }k\\ge K .","\\text{for all }k\\ge k_0 .")
    # Lemma (tail): constant c_S, threshold k_S, norm of the coefficient sequence
    d.sub(1148,1167,r'K_0','k_S',expect=8)
    d.sub(1148,1150,r'\\kappa(?![A-Za-z])','c_S',expect=2)
    d.rep(1159,1159,"and $\\sigma=(\\sum a_k^2)^{1/2}$","and $\\|a\\|_2=(\\sum a_k^2)^{1/2}$")
    d.sub(1159,1167,r'\\sigma\^(\d)',r'\\|a\\|_2^\1',expect=6)
    d.sub(1159,1167,r'\\sigma(?![A-Za-z])',r'\\|a\\|_2',expect=3)
    # Lemma (compensation): A, B in place of Q, R; no letter for the functional; v_k; g_0
    d.rep(1171,1171,"Let $Q,R\\in\\mathfrak M$ with $Q\\wedge R=0$ and $R\\ne0$. There is $C\\le R$ with $Q\\vee C\\in\\mathcal G$.",
          "Let $A,B\\in\\mathfrak M$ with $A\\wedge B=0$ and $B\\ne0$. There is $C\\le B$ with $A\\vee C\\in\\mathcal G$.")
    d.rep(1175,1175,"Since $\\int_0^1m_R=\\lambda(R)>0$, there is $\\delta>0$ such that $S=\\{x:m_R(x)\\ge\\delta\\}$ has $|S|>0$. Let $\\kappa$ and $K_0$ be given by Lemma~\\CGref{lem:tail}. For $K\\ge K_0$ and a square summable sequence $(u_k)_{k\\ge K}$, put",
          "Since $\\int_0^1m_B=\\lambda(B)>0$, there is $\\delta>0$ such that $S=\\{x:m_B(x)\\ge\\delta\\}$ has $|S|>0$. Let $c_S$ and $k_S$ be given by Lemma~\\CGref{lem:tail}. For $k_0\\ge k_S$ and a square summable sequence $(v_k)_{k\\ge k_0}$, consider the map")
    d.rep(1177,1177,"\\Psi\\Big(\\sum_{k\\ge K}a_kr_k|_S\\Big)=\\sum_{k\\ge K}a_ku_k",
          "\\sum_{k\\ge k_0}a_kr_k|_S\\ \\longmapsto\\ \\sum_{k\\ge k_0}a_kv_k")
    d.rep(1179,1179,"for finitely supported $(a_k)$. By \\CGeqref{eq:tailB}, $\\Psi$ is well defined on a subspace of $L_1(S)$ and has norm at most $\\kappa^{-1}(\\sum_{k\\ge K}u_k^2)^{1/2}$.",
          "for finitely supported $(a_k)$. By \\CGeqref{eq:tailB}, it is a well defined linear functional on a subspace of $L_1(S)$ and has norm at most $c_S^{-1}(\\sum_{k\\ge k_0}v_k^2)^{1/2}$.")
    d.rep(1181,1181,"\\int_Sg\\,r_k\\,dx=u_k\\quad(k\\ge K),\\qquad\\|g\\|_\\infty\\le\\frac1\\kappa\\Big(\\sum_{k\\ge K}u_k^2\\Big)^{1/2}.",
          "\\int_Sg\\,r_k\\,dx=v_k\\quad(k\\ge k_0),\\qquad\\|g\\|_\\infty\\le\\frac1{c_S}\\Big(\\sum_{k\\ge k_0}v_k^2\\Big)^{1/2}.")
    d.rep(1183,1183,"We apply \\CGeqref{eq:moment} to $u_k=-\\int_Sr_k$ and to $u_k=-\\int_0^1m_Qr_k$.","We apply \\CGeqref{eq:moment} to $v_k=-\\int_Sr_k$ and to $v_k=-\\int_0^1m_Ar_k$.")
    d.rep(1183,1183,"and $\\int_0^1m_Qr_k$ are square summable","and $\\int_0^1m_Ar_k$ are square summable")
    d.rep(1183,1183,"and for $K$ large enough we have","and for $k_0$ large enough we have")
    d.rep(1183,1183,"Put $w=\\chi_S+g_1$ and $g=g_2+2\\varepsilon w$. Then $\\int_0^1wr_k=0$ for $k\\ge K$ and $1/2\\le w\\le3/2$ on $S$.",
          "Put $g_0=\\chi_S+g_1$ and $g=g_2+2\\varepsilon g_0$. Then $\\int_0^1g_0r_k=0$ for $k\\ge k_0$ and $1/2\\le g_0\\le3/2$ on $S$.")
    d.rep(1185,1185,"\\le\\delta\\chi_S\\le m_R,\\qquad\\int_0^1g\\,r_k\\,dx=-\\int_0^1m_Qr_k\\,dx\\quad(k\\ge K).",
          "\\le\\delta\\chi_S\\le m_B,\\qquad\\int_0^1g\\,r_k\\,dx=-\\int_0^1m_Ar_k\\,dx\\quad(k\\ge k_0).")
    d.rep(1187,1187,"so that $0\\le g\\le m_R$ everywhere. Let $C=\\{(x,y)\\in R:|\\{y'\\le y:(x,y')\\in R\\}|\\le g(x)\\}$. For each $x$ the function $y\\mapsto|\\{y'\\le y:(x,y')\\in R\\}|$ is continuous, nondecreasing, and has maximum $m_R(x)\\ge g(x)$.",
          "so that $0\\le g\\le m_B$ everywhere. Let $C=\\{(x,y)\\in B:|\\{y'\\le y:(x,y')\\in B\\}|\\le g(x)\\}$. For each $x$ the function $y\\mapsto|\\{y'\\le y:(x,y')\\in B\\}|$ is continuous, nondecreasing, and has maximum $m_B(x)\\ge g(x)$.")
    d.rep(1187,1187,"$\\int_0^1(m_Q+m_C)r_k=0$ for $k\\ge K$, so $Q\\vee C\\in\\mathcal G$.","$\\int_0^1(m_A+m_C)r_k=0$ for $k\\ge k_0$, so $A\\vee C\\in\\mathcal G$.")
    assert d.count(1135,1206,tok('K'))==0, d.count(1135,1206,tok('K'))
    assert d.count(1135,1206,r'\\kappa')==0
    # Lemma (splitting a measure): B for the generic element, nu for the singular part
    d.rep(1193,1193,"every $R\\in\\mathfrak M$ with $R\\wedge E^n=0$","every $B\\in\\mathfrak M$ with $B\\wedge E^n=0$")
    d.rep(1195,1195,"|\\eta|(R)\\le\\int_Rh\\,d\\lambda+\\varepsilon","|\\eta|(B)\\le\\int_Bh\\,d\\lambda+\\varepsilon")
    d.rep(1204,1204,"and if $R\\wedge E^n=0$ then $|\\eta|(R)=\\int_Rh\\,d\\lambda+\\zeta(R)\\le\\int_Rh\\,d\\lambda+\\varepsilon$",
          "and if $B\\wedge E^n=0$ then $|\\eta|(B)=\\int_Bh\\,d\\lambda+\\nu(B)\\le\\int_Bh\\,d\\lambda+\\varepsilon$")
    d.sub(1200,1204,r'\\zeta(?![A-Za-z])',r'\\nu',expect=5)
    # ================= Section "Two extension lemmas" (1207-1252): atoms a_iota
    d.rep(1230,1230,"Let $F_1,\\dots,F_v$ be its atoms","Let $a_1,\\dots,a_v$ be its atoms")
    d.sub(1230,1234,r'F_\\iota',r'a_\\iota',expect=6)
    d.rep(1230,1230,"By Lemma~\\CGref{lem:comp}, applied to $Q=(P(d)\\wedge a_\\iota)\\setminus R_{d,\\iota}$ and $R=R_{d,\\iota}$, there is",
          "By Lemma~\\CGref{lem:comp}, applied to the disjoint elements $(P(d)\\wedge a_\\iota)\\setminus R_{d,\\iota}$ and $R_{d,\\iota}$ in this order, there is")
    d.rep(1234,1234,"so $V(d)\\wedge F\\in\\mathcal G$ for every $F\\in\\mathbb F_d$.","so $V(d)\\wedge a\\in\\mathcal G$ for every $a\\in\\mathbb F_d$.")
    # ================= Section "The algebra under CH" (1253-1381)
    d.rep(1257,1257,"and so has the set $\\mathcal T$ of all tasks of both kinds.","and so has the set $\\mathrm{Task}$ of all tasks of both kinds.")
    d.rep(1257,1257,"be an enumeration of $\\mathcal T\\times\\omega_1$","be an enumeration of $\\mathrm{Task}\\times\\omega_1$")
    d.rep(1277,1277,"If $Q_k=\\{(x,y)\\in X:r_k(x)=1\\}$, then $Q_k^{[n]}\\in\\mathcal S\\subseteq\\mathcal A$ and $\\rho_{n,k}(Q_k^{[n]})=k/2$, so",
          "Write $\\{r_k=1\\}$ for the element $\\{(x,y)\\in X:r_k(x)=1\\}$ of $\\mathfrak M$. Then $\\{r_k=1\\}^{[n]}\\in\\mathcal S\\subseteq\\mathcal A$ and $\\rho_{n,k}(\\{r_k=1\\}^{[n]})=k/2$, so")
    # Lemma (almost disjoint families), stated for subalgebras of products
    d.rep(1282,1282,"Let $\\theta\\in\\mathrm{ba}(\\mathcal A)$ with $\\theta(A)=0$ for every $A\\in\\mathcal S$.",
          "Let $\\mathcal D_d$, $d\\in\\omega$, be Boolean algebras and let $\\mathcal D$ be a subalgebra of $\\prod_{d\\in\\omega}\\mathcal D_d$ that contains the set $\\mathcal S$ of all elements with finitely many nonzero coordinates. Let $\\theta\\in\\mathrm{ba}(\\mathcal D)$ with $\\theta(A)=0$ for every $A\\in\\mathcal S$.")
    d.rep(1284,1284,"(a) If $V_\\xi\\in\\mathcal A$, $\\xi<\\omega_1$,","(a) If $V_\\xi\\in\\mathcal D$, $\\xi<\\omega_1$,")
    d.rep(1286,1286,"(b) Let $W=(W_p)$ be a sequence of pairwise disjoint elements of $\\mathcal A$, and let $V_\\xi\\in\\mathcal A$ be given by Lemma~\\CGref{lem:second} for $W$ and $H_\\xi$, $\\xi<\\omega_1$. Then, for all but countably many $\\xi$,",
          "(b) Let $W=(W_p)$ be a sequence of pairwise disjoint elements of $\\mathcal D$. For each $\\xi<\\omega_1$ let $V_\\xi\\in\\mathcal D$ satisfy \\CGeqref{eq:second} with $H=H_\\xi$ and some integers $0\\le n_0<n_1<\\cdots$, which may depend on $\\xi$. Then, for all but countably many $\\xi$,")
    d.rep(1295,1295,"For such $\\xi$ and every $n$, Lemma~\\CGref{lem:second} gives $V_\\xi=V^n_\\xi\\vee\\bigvee\\{W_p\\wedge T_{n_p}:p\\in H_\\xi,\\ p<n\\}$, where $(n_p)_{p\\in\\omega}$ is the sequence of that lemma for $\\xi$. Since $W_p\\setminus T_{n_p}\\in\\mathcal S$,",
          "For such $\\xi$ and every $n$, \\CGeqref{eq:second} and the disjointness of the $W_p$ give $V_\\xi=V^n_\\xi\\vee\\bigvee\\{W_p\\wedge T_{n_p}:p\\in H_\\xi,\\ p<n\\}$, where $(n_p)_{p\\in\\omega}$ is the sequence for $\\xi$ and $T_m\\in\\mathcal D$ has the coordinates $0$ for $d<m$ and $1$ for $d\\ge m$. Since $W_p\\setminus T_{n_p}\\in\\mathcal S$,")
    # New lemma (disjoint humps) after the proof of the previous one
    new = r"""\end{proof}

\begin{lemma}[Disjoint humps]\label{lem:humpsplit}
Let $\mathcal D$ be a Boolean algebra and let $(\nu_j)_{j\in\omega}$ be a sequence in $\mathrm{ba}(\mathcal D)$ that is pointwise bounded on $\mathcal D$.

(a) Let $A\in\mathcal D$ with $\sup_j|\nu_j|(A)=\infty$ and let $M>0$. Then $A=A'\vee A''$ with $A'\wedge A''=0$, $|\nu_j(A')|\ge M$ for some $j\in\omega$, and $\sup_j|\nu_j|(A'')=\infty$.

(b) If $\sup_j\|\nu_j\|=\infty$, there are pairwise disjoint $W_p\in\mathcal D$ and indices $j_p\in\omega$, $p\in\omega$, such that
\begin{equation}\label{eq:W}
|\nu_{j_p}(W_p)|\ge p+1+\sum_{q<p}\sup_{j\in\omega}|\nu_j(W_q)|\qquad(p\in\omega)
\end{equation}
and
\begin{equation}\label{eq:Wtail}
\sum_{q>p}|\nu_{j_p}|(W_q)\le1\qquad(p\in\omega).
\end{equation}
\end{lemma}

\begin{proof}
(a) Let $\nu_*=\sup_j|\nu_j(A)|$, which is finite. There are $j\in\omega$ and $B\le A$ with $|\nu_j(B)|\ge M+\nu_*$, because $|\nu_j|(A)\le2\sup_{B\le A}|\nu_j(B)|$. Then $|\nu_j(A\setminus B)|\ge M$. One of $B$ and $A\setminus B$ can be taken as $A''$, since $\sup_j|\nu_j|$ is infinite on at least one of them, and the other one is $A'$.

(b) Starting from the unit and iterating (a), we get pairwise disjoint $W_p\in\mathcal D$ and indices $j_p$, $p\in\omega$, with \CGeqref{eq:W}. The sums $\sup_j|\nu_j(W_q)|$ are finite because the sequence is pointwise bounded. For each $p$ we have $\sum_q|\nu_{j_p}|(W_q)\le\|\nu_{j_p}\|<\infty$. Passing to a subsequence, which preserves \CGeqref{eq:W} after renumbering, we also get \CGeqref{eq:Wtail}.
\end{proof}"""
    assert d.get(1296)=="\\end{proof}"
    d.setline(1296,new)
    # Case 2 now applies the lemma
    assert d.get(1338).startswith("Let $A\\in\\mathcal A$ with $\\sup_j|\\theta_j|(A)=\\infty$ and let $D>0$. We claim")
    d.setline(1338,"By Lemma~\\CGref{lem:humpsplit}(b), applied to the sequence $(\\theta_j)$, there are pairwise disjoint $W_p\\in\\mathcal A$ and indices $j_p$, $p\\in\\omega$, that satisfy \\CGeqref{eq:W} and \\CGeqref{eq:Wtail} with $\\nu_j=\\theta_j$. The sequence $W=(W_p)$ is a task of the second kind with all its terms in $\\mathcal A$. For $\\xi<\\omega_1$ let $V_\\xi\\in\\mathcal A$ be given by Lemma~\\CGref{lem:second} for $W$ and $H_\\xi$. By Lemma~\\CGref{lem:boundary}(b), applied to each $\\theta_j$, there is $\\xi$ such that \\CGeqref{eq:sigma} holds for all $\\theta_j$, $j\\in\\omega$. For $p\\in H_\\xi$ we get from \\CGeqref{eq:W} and \\CGeqref{eq:Wtail}")
    assert d.get(1340).startswith("Starting from $A=1$ and iterating the claim")
    assert d.get(1348).startswith("The sequence $W=(W_p)$ is a task of the second kind")
    for i in range(1339,1349): d.setline(i,None)
    # Proposition (exceptional set): the element {r_k=1}
    d.sub(1364,1380,r"With \$Q_k\$ as in Section~\\CGref\{sub:fails\}, the element \$\(a\(d\)\\wedge Q_k\)\^\{\[d\]\}\$ belongs to \$\\mathcal A\\res a\$\. Since \$r_k=1\$ on \$Q_k\$ and",
          lambda m: "With $\\{r_k=1\\}$ as in Section~\\CGref{sub:fails}, the element $(a(d)\\wedge\\{r_k=1\\})^{[d]}$ belongs to $\\mathcal A\\res a$. Since $r_k=1$ on $\\{r_k=1\\}$ and",expect=1)
    d.sub(1364,1380,r"\\rho_\{d,k\}\\big\(\(a\(d\)\\wedge Q_k\)\^\{\[d\]\}\\big\)=k\\,\\lambda\(a\(d\)\\wedge Q_k\)=",
          lambda m: "\\rho_{d,k}\\big((a(d)\\wedge\\{r_k=1\\})^{[d]}\\big)=k\\,\\lambda(a(d)\\wedge\\{r_k=1\\})=",expect=1)
    assert d.count(1253,1381,r'Q_k')==0
