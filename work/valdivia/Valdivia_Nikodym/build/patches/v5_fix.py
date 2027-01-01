import re
def apply(d):
    N=len(d.L)
    # Lemma 13.2: the supremum is a number, not written with the letter of the measures
    d.rep(1366,1366,"(a) Let $\\nu_*=\\sup_j|\\nu_j(A)|$, which is finite.","(a) Let $c=\\sup_j|\\nu_j(A)|$, which is finite.")
    d.rep(1366,1366,"with $|\\nu_j(B)|\\ge M+\\nu_*$,","with $|\\nu_j(B)|\\ge M+c$,")
    # Lemma 11.3: the function given by Hahn--Banach is not written with the letter of the final function g
    d.rep(1231,1231,"there is $g\\in L_\\infty(S)$ with","there is $g_*\\in L_\\infty(S)$ with")
    d.rep(1233,1233,"\\int_Sg\\,r_k\\,dx=v_k\\quad(k\\ge k_0),\\qquad\\|g\\|_\\infty\\le","\\int_Sg_*\\,r_k\\,dx=v_k\\quad(k\\ge k_0),\\qquad\\|g_*\\|_\\infty\\le")
    # Theorem 18.2: bound of the coefficients Gamma (C_{ix} are the correlations); number of traces m_1 (N is the number of columns of the arrays)
    d.rep(1897,1897,"there exist $m,C$ such that","there exist $m,\\Gamma$ such that")
    d.rep(1900,1900,"\\sum_{j=1}^m|v_j|\\le C .","\\sum_{j=1}^m|v_j|\\le\\Gamma .")
    d.rep(1907,1907,"$m,C\\le n$ for every $k\\ge n$","$m,\\Gamma\\le n$ for every $k\\ge n$")
    d.rep(1907,1907,"If $N$ counts the traces of $Q_k$ on $S'$,","If $m_1$ counts the traces of $Q_k$ on $S'$,")
    d.rep(1909,1909,"((16n^2+3)N)^n","((16n^2+3)m_1)^n")
    d.rep(1911,1911,"Thus $N\\ge\\exp(c m_0)$","Thus $m_1\\ge\\exp(c m_0)$")
    d.rep(1911,1911,"gives $N\\le\\sum_{j\\le v}","gives $m_1\\le\\sum_{j\\le v}")
    # Lemma 14.1: the auxiliary integer l
    d.rep(1481,1481,"be an integer $N$ such that $\\mathbb C_N$ contains","be an integer $l$ such that $\\mathbb C_l$ contains")
    d.rep(1481,1481,"with $\\|\\nu_j\\|\\le N$ have values","with $\\|\\nu_j\\|\\le l$ have values")
    # Theorem 22.2: the radius sigma_m (R is the ring, R_d are elements)
    n=d.sub(2260,2285,r'(?<![A-Za-z\\])R_m(?![A-Za-z])',r'\\sigma_m'); assert n==7,n
    # Theorem 20.1: reserved indices F_k (D_i are the integer bounds of Lemma 14.1 and Lemma 19.3)
    d.rep(2099,2099,"Let $D_k$ be the set of reserved indices.","Let $F_k$ be the set of reserved indices.")
    d.rep(2101,2101,"\\bigvee_{l\\notin D_k,\\ l<q_k}","\\bigvee_{l\\notin F_k,\\ l<q_k}")
    d.rep(2105,2105,"Enlarge $D_k$ to $b_k$","Enlarge $F_k$ to $b_k$")
    # Theorem 16.4 and Theorem 17.1(b): the covers are not written as the sets (13.2)
    n=d.sub(1742,1742,r'\\Delta_n(?![\^A-Za-z])',r'\\Delta^{(2)}_n'); n+=d.sub(1742,1742,r'\\Delta_\{n,m\}',r'\\Delta^{(2)}_{n,m}'); n+=d.sub(1742,1742,r'\\Delta_s(?![A-Za-z])',r'\\Delta^{(2)}_s'); assert n==7,n
    n=d.sub(1801,1801,r'\\Delta_n(?![\^A-Za-z])',r'\\Delta^{\\mathrm{gr}}_n'); assert n==3,n
    # Section 15: sequences in ell_2 are written a=(a_k) (u_k are the ultrafilters of (6.5))
    d.rep(1648,1648,"\\Upsilon=\\{u\\in\\ell_2(\\mathbb N):\\sup_{k\\in\\mathbb N}k|u_k|<\\infty\\}","\\Upsilon=\\{a\\in\\ell_2(\\mathbb N):\\sup_{k\\in\\mathbb N}k|a_k|<\\infty\\}")
    # name of Frolik
    d.rep(827,827,"Fr\\'ol\\'ik sum theorem","Frol\\'ik sum theorem")
    # list of symbols
    d.rep(415,700,"$a_{m,n,i},\\ \\mathsf d(n,i)$ & Arrays with entries in $\\{-1,0,1\\}$, index of an entry & \\CGeqref{eq:table}\\\\",
          "$N,\\ a_{m,n,i},\\ \\mathsf d(n,i)$ & Number of columns and entries in $\\{-1,0,1\\}$ of the arrays, index of an entry & \\CGeqref{eq:table}\\\\")
    d.rep(415,700,"$\\Delta^\\Sigma_n,\\ \\Delta^\\Sigma,\\ \\Delta^{(2)}$ & The sets \\CGeqref{eq:sigmasets} and \\CGeqref{eq:deltatwo} & \\S\\CGref{sec:sets}\\\\",
          "$\\Delta^\\Sigma_n,\\ \\Delta^\\Sigma,\\ \\Delta^{(2)}$ & The sets \\CGeqref{eq:sigmasets} and \\CGeqref{eq:deltatwo} & \\S\\CGref{sec:sets}\\\\\n$\\Delta^{(2)}_n,\\ \\Delta^{(2)}_{n,m},\\ \\Delta^{(2)}_s$ & Nodes of the web on $\\Delta^{(2)}$ & Thm.~\\CGref{thm:web}\\\\")
