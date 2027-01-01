import re
from fw import tok
NF=r'(?<!\\mathbb )(?<!\\mathcal )(?<!\\mathfrak )(?<!\\mathbf )(?<![A-Za-z\\])'
def apply(d):
    # forcing coordinates: \delta -> \beta (ordinals below \mathfrak k)
    n=d.sub(1877,1894,r'\\delta(?![A-Za-z])',r'\\beta')
    n+=d.sub(1902,1902,r'\\delta(?![A-Za-z])',r'\\beta')
    assert n==41,n
    assert d.count(1869,1950,r'\\delta(?![A-Za-z])')==0
    # lem:humps
    d.rep(1915,1915,"and with $e_k=1\\setminus\\bigvee_{i<k}x_i$ we suppose","and with $a_k=1\\setminus\\bigvee_{i<k}x_i$ we suppose")
    d.rep(1917,1917,"|\\dot\\theta_j|(e_k)=\\infty","|\\dot\\theta_j|(a_k)=\\infty")
    d.rep(1919,1919,"disjoint elements $z_u\\le e_k$ of $\\mathbb C$, and integers $g_u\\in\\omega$, $N_u\\in\\mathbb N$","disjoint elements $z_u\\le a_k$ of $\\mathbb C$, and integers $j_u\\in\\omega$, $N_u\\in\\mathbb N$")
    d.rep(1921,1921,"\\Big(e_k\\setminus\\bigvee_{v\\le u}z_v\\Big)","\\Big(a_k\\setminus\\bigvee_{v\\le u}z_v\\Big)")
    d.rep(1921,1921,"\\|\\dot\\theta_{g_u}\\|\\le N_u","\\|\\dot\\theta_{j_u}\\|\\le N_u")
    d.rep(1924,1924,"put $e'=e_k\\setminus\\bigvee_{v<u}z_v$","put $a'=a_k\\setminus\\bigvee_{v<u}z_v$")
    d.rep(1928,1928,"By the claim in Section~\\CGref{ssub:casetwo}, which holds in every algebra, and by \\CGeqref{eq:stepu} for $u-1$ (by \\CGeqref{eq:rest} if $u=1$), there are in the extension $m$ disjoint elements below $e'$ at which some $\\dot\\theta_j$ is as large as we want. Hence there are $\\mathbf r'\\le\\mathbf r_{u-1}\\langle\\varsigma_u\\rangle$, an integer $D$, disjoint $w_1,\\dots,w_m\\le e'$ in $\\mathbb C$, indices $h_1,\\dots,h_m\\in\\omega$ and",
          "By \\CGeqref{eq:stepu} for $u-1$ (by \\CGeqref{eq:rest} if $u=1$) and by Lemma~\\CGref{lem:humpsplit}(a), applied $m$ times in the extension to the algebra $\\mathbb C$, there are in the extension $m$ disjoint elements below $a'$ at which some $\\dot\\theta_j$ is as large as we want. Hence there are $\\mathbf r'\\le\\mathbf r_{u-1}\\langle\\varsigma_u\\rangle$, an integer $M$, disjoint $w_1,\\dots,w_m\\le a'$ in $\\mathbb C$, indices $j'_1,\\dots,j'_m\\in\\omega$ and")
    d.rep(1930,1930,"\\le D,\\qquad|\\dot\\theta_{h_i}(w_i)|\\ge D+k+3,\\quad\\|\\dot\\theta_{h_i}\\|\\le N_u","\\le M,\\qquad|\\dot\\theta_{j'_i}(w_i)|\\ge M+k+3,\\quad\\|\\dot\\theta_{j'_i}\\|\\le N_u")
    d.rep(1932,1932,"Put $w_0=e'\\setminus\\bigvee_{1\\le i\\le m}w_i$.","Put $w_0=a'\\setminus\\bigvee_{1\\le i\\le m}w_i$.")
    d.rep(1932,1932,"is a finite partition of $e'$.","is a finite partition of $a'$.")
    d.rep(1932,1932,"with $|\\dot\\theta_{g_v}|(w_i)>2^{-u}$.","with $|\\dot\\theta_{j_v}|(w_i)>2^{-u}$.")
    d.rep(1932,1932,"Put $z_u=w_i$ and $g_u=h_i$. For each $\\varsigma$ we have $w_{i(\\varsigma)}\\le e'\\setminus z_u$,","Put $z_u=w_i$ and $j_u=j'_i$. For each $\\varsigma$ we have $w_{i(\\varsigma)}\\le a'\\setminus z_u$,")
    d.rep(1934,1934,"forces to be equal to $g_u$, $u\\le L$.","forces to be equal to $j_u$, $u\\le L$.")
    d.rep(1934,1934,"forces $|\\dot\\theta_{g_u}|(z_v)\\le2^{-v}$","forces $|\\dot\\theta_{j_u}|(z_v)\\le2^{-v}$")
    d.rep(1936,1936,"|\\dot\\theta_{g_u}(x_k)|-\\sum_{i<k}|\\dot\\theta_{g_u}(x_i)|\\ge|\\dot\\theta_{g_u}(z_u)|-D-\\sum_{v>u}2^{-v}","|\\dot\\theta_{j_u}(x_k)|-\\sum_{i<k}|\\dot\\theta_{j_u}(x_i)|\\ge|\\dot\\theta_{j_u}(z_u)|-M-\\sum_{v>u}2^{-v}")
    for pat in [NF+r'D(?![A-Za-z_])', r'(?<![A-Za-z\\])e(?![A-Za-z])', r'(?<![A-Za-z\\])g_', r'(?<![A-Za-z\\])h_']:
        assert d.count(1907,1939,pat)==0,(pat,d.count(1907,1939,pat))
    # thm:sacks and its lemmas
    d.rep(1969,1969,"$\\int_Rh\\,d\\lambda$ is defined for $R\\in\\mathfrak M$","$\\int_Bh\\,d\\lambda$ is defined for $B\\in\\mathfrak M$")
    d.rep(1972,1972,"such that $|\\eta|(R)\\le\\int_Rh\\,d\\lambda+\\varepsilon$ for all $n\\in\\mathbb N$ and all $R\\in\\mathfrak M$ with $R\\wedge E^n=0$.","such that $|\\eta|(B)\\le\\int_Bh\\,d\\lambda+\\varepsilon$ for all $n\\in\\mathbb N$ and all $B\\in\\mathfrak M$ with $B\\wedge E^n=0$.")
    d.rep(1976,1976,"Then $|\\varphi(A)-\\varphi(B)|\\le n\\lambda(A\\triangle B)$ for $A,B\\in\\mathfrak M$.","Then $|\\varphi(A)-\\varphi(A')|\\le n\\lambda(A\\triangle A')$ for $A,A'\\in\\mathfrak M$.")
    d.rep(1976,1976,"for the distance $\\lambda(A\\triangle B)$,","for the distance $\\lambda(A\\triangle A')$,")
    n=d.sub(1978,1978,r'\\zeta(?![A-Za-z])',r'\\nu'); assert n==4,n
    d.rep(1982,1982,"and $\\rho_{n,k}(Q_k^{[n]})=k/2$.","and $\\rho_{n,k}(\\{r_k=1\\}^{[n]})=k/2$.")
    n=d.sub(1984,1989,r'\\gamma(?![A-Za-z])',r'\\alpha'); assert n==10,n
    d.rep(1995,1995,"The proof of Lemma~\\CGref{lem:boundary} is valid in $\\mathbf M[\\mathbb G]$ for $\\theta\\in\\mathrm{ba}(\\mathcal A)$ and for families $(V_\\xi)_{\\xi<\\omega_1}$ in $\\mathcal A$, since $\\omega_1$ is preserved.",
          "Lemma~\\CGref{lem:boundary} applies in $\\mathbf M[\\mathbb G]$ to $\\mathcal D=\\mathcal A$ and to the family $(H_\\xi)_{\\xi<\\omega_1}$ of $\\mathbf M$, which is still indexed by $\\omega_1$ because $\\omega_1$ is preserved.")
    d.rep(1999,1999,"Then for $d\\in I_e$, $l\\in\\mathbb N$ and $R\\in\\mathfrak M$","Then for $d\\in I_e$, $l\\in\\mathbb N$ and $B\\in\\mathfrak M$")
    d.rep(2001,2001,"R\\wedge E^l_d=0\\quad\\Longrightarrow\\quad|\\eta^d_{j_e}|(R)\\le\\int_Rg_d\\,d\\lambda+2\\cdot2^{-d}.","B\\wedge E^l_d=0\\quad\\Longrightarrow\\quad|\\eta^d_{j_e}|(B)\\le\\int_Bg_d\\,d\\lambda+2\\cdot2^{-d}.")
    assert d.count(1951,2012,r'(?<![A-Za-z\\])R(?![A-Za-z_])')==0, d.count(1951,2012,r'(?<![A-Za-z\\])R(?![A-Za-z_])')
    assert d.count(1951,2012,r'\\gamma|\\zeta\\wedge|Q_k')==0
