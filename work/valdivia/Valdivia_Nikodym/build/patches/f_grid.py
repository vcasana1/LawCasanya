from fw import tok
def apply(d):
    d.rep(1810,1810,"A family $Q$ is norming if $\\sup_{A\\in Q}|\\eta(A)|\\ge c\\|\\eta\\|$ for every real measure and some $c>0$ independent of the measure. Every increasing cover",
          "Norming sets were defined in Section~\\CGref{sub:size}. Every increasing cover")
    d.rep(1821,1821,"relative to $\\lambda=\\sum_{k=1}^m|\\nu_{d,k}|$","relative to $\\mu=\\sum_{k=1}^m|\\nu_{d,k}|$")
    d.rep(1824,1824,"^{1/2}d\\lambda","^{1/2}d\\mu")
    d.sub(1829,1829,r'\\lambda_\{nj\}',r'\\mu_{nj}',expect=2)
    d.rep(1829,1829,"for any infinite $D\\subseteq\\omega$ the family on which $\\sup_{n\\in D,j}","for any infinite $S\\subseteq\\omega$ the family on which $\\sup_{n\\in S,j}")
    d.rep(1831,1831,"indexed by all sign vectors $s\\in\\{-1,1\\}^n$","indexed by all sign vectors $\\epsilon\\in\\{-1,1\\}^n$")
    d.rep(1831,1831,"Give each pair mass $s_j/(n2^n)$.","Give each pair mass $\\epsilon_j/(n2^n)$.")
    # statement of the theorem
    d.rep(1834,1834,"Let $E_k\\subseteq\\St(\\A)$ be finite, $M_k=|E_k|\\to\\infty$, and $\\lambda_k=","Let $E_k\\subseteq\\St(\\A)$ be finite, $|E_k|\\to\\infty$, and $\\mu_k=")
    d.rep(1834,1834,"Suppose at least $bM_k$ weights are at least $a/M_k$ for fixed","Suppose at least $b|E_k|$ weights are at least $a/|E_k|$ for fixed")
    d.rep(1834,1834,"Let $\\mathcal F_k$ be indicators on $E_k$ including $1$.","Let $Q_k$ be a set of indicators on $E_k$ including $1$.")
    d.rep(1834,1834,"one can choose $f_j\\in\\mathcal F_k$ and real $u_j$ satisfying","one can choose $f_j\\in Q_k$ and real $v_j$ satisfying")
    d.rep(1836,1836,"\\sum_{j=1}^m u_j f_j","\\sum_{j=1}^m v_j f_j")
    d.rep(1837,1837,"\\sum_{j=1}^m|u_j|\\le C","\\sum_{j=1}^m|v_j|\\le C")
    d.rep(1839,1839,"\\max_{f_1,\\ldots,f_4\\in\\mathcal F_k}|\\lambda_k(f_1f_2f_3f_4)|","\\max_{f_1,\\ldots,f_4\\in Q_k}|\\mu_k(f_1f_2f_3f_4)|")
    # proof
    d.rep(1842,1842,"Write $M=M_k$,","Write $M=|E_k|$,")
    d.rep(1844,1844,"On $T=\\{x:p_x\\ge a/M\\}$,","On $S'=\\{x:p_x\\ge a/M\\}$,")
    d.rep(1844,1844,"$|\\sum_T e_x\\chi_A(x)|\\ge\\gamma m_0$","$|\\sum_{S'} e_x\\chi_A(x)|\\ge\\gamma m_0$")
    d.rep(1844,1844,"If $R$ counts the traces of $\\mathcal F_k$ on $T$, this gives","If $N$ counts the traces of $Q_k$ on $S'$, this gives")
    d.rep(1846,1846,"((16n^2+3)R)^n","((16n^2+3)N)^n")
    d.rep(1848,1848,"Thus $R\\ge\\exp(c m_0)$","Thus $N\\ge\\exp(c m_0)$")
    d.rep(1848,1848,"gives $R\\le\\sum_{j\\le v}","gives $N\\le\\sum_{j\\le v}")
    d.rep(1848,1848,"we obtain $S\\subseteq T$ of size at least $\\alpha M$ for some $\\alpha>0$","we obtain $S\\subseteq S'$ of size at least $b'M$ for some $b'>0$")
    d.rep(1850,1850,"take $b_w\\in2\\mathcal F_k-1$","take $b_w\\in2Q_k-1$")
    d.rep(1850,1850,"and $\\lambda_i'=\\sum_x","and $\\mu_i'=\\sum_x")
    d.rep(1850,1850,"For fixed $f\\in\\mathcal F_k$, let $s_i$ be the sign of $\\lambda_i'(f)$,","For fixed $f\\in Q_k$, let $\\epsilon_i$ be the sign of $\\mu_i'(f)$,")
    d.rep(1850,1850,"$\\prod_i(1+r s_i w_i^1w_i^2w_i^3)$, $0<r\\le1$.","$\\prod_i(1+\\kappa\\epsilon_i w_i^1w_i^2w_i^3)$, $0<\\kappa\\le1$.")
    d.rep(1852,1852,"\\mathbb E_r\\prod_{l=1}^3g_x(w^l)","\\mathbb E_\\kappa\\prod_{l=1}^3g_x(w^l)")
    d.rep(1853,1853,"r^{|U|}\\left(\\prod_{i\\in U}s_i\\right)","\\kappa^{|U|}\\left(\\prod_{i\\in U}\\epsilon_i\\right)")
    d.rep(1854,1854,"+r\\sum_i s_i C_{ix}^3+R_x .","+\\kappa\\sum_i\\epsilon_i C_{ix}^3+\\operatorname{rem}_x .")
    d.rep(1856,1856,"Parseval gives $|R_x|\\le r^2$. Integrate against $f\\lambda_k$.","Parseval gives $|\\operatorname{rem}_x|\\le\\kappa^2$. Integrate against $f\\mu_k$.")
    d.rep(1856,1856,"Thus $r\\sum_i|\\lambda_i'(f)|\\le54\\delta+r^2$. Take $r=\\sqrt\\delta$.","Thus $\\kappa\\sum_i|\\mu_i'(f)|\\le54\\delta+\\kappa^2$. Take $\\kappa=\\sqrt\\delta$.")
    d.rep(1858,1858,"Put $B=4/\\alpha$. At least $\\alpha M/2$ indices $i$ satisfy both $\\sum_x C_{ix}^2\\le B$ and $\\sum_x p_x C_{ix}^2\\le B/M$, since the two sums over $i$ are at most $M$ and $1$. Denote these indices by $I$. Then $\\|\\lambda_i'\\|\\le B/M$ and",
          "At least $b'M/2$ indices $i\\in S$ satisfy both $\\sum_x C_{ix}^2\\le4/b'$ and $\\sum_x p_x C_{ix}^2\\le4/(b'M)$, since the two sums over $i$ are at most $M$ and $1$. Denote the set of these indices by $S_*$. Then $\\|\\mu_i'\\|\\le4/(b'M)$ and")
    d.rep(1858,1858,"Choose $L$ with $B\\sqrt{B/L}\\le a/4$.","Choose $L$ with $(4/b')\\sqrt{4/(b'L)}\\le a/4$.")
    d.rep(1858,1858,"with error $a/(8B)$ therefore has $\\lambda_i'$-value","with error $ab'/32$ therefore has $\\mu_i'$-value")
    d.rep(1858,1858,"using $\\sum_i|\\lambda_i'(f)|\\le55\\sqrt\\delta$","using $\\sum_i|\\mu_i'(f)|\\le55\\sqrt\\delta$")
    d.rep(1862,1862,"\\sum_{i\\in I}\\prod_{l=1}^q","\\sum_{i\\in S_*}\\prod_{l=1}^q")
    d.rep(1864,1864,"put $u_i=\\prod_{l<q}D_{il}(A_l)$. The measures $(M\\sqrt\\delta)^{-1}\\sum_{i\\in I}e_i u_i(\\delta_i-\\delta_{y_{i,q}})$",
          "put $z_i=\\prod_{l<q}D_{il}(A_l)$. The measures $(M\\sqrt\\delta)^{-1}\\sum_{i\\in S_*}e_i z_i(\\delta_i-\\delta_{y_{i,q}})$")
    d.rep(1864,1864,"is at least $\\sum_i u_i$,","is at least $\\sum_i z_i$,")
    d.rep(1864,1864,"it contradicts $|I|\\ge\\alpha M/2$.","it contradicts $|S_*|\\ge b'M/2$.")
    d.rep(1867,1867,"in the rectangular example let $S=s_j$ and index the other signs, for each $j$, by $R_u$ with $u\\in2^m$. For a branch $z$ with digits starting at one define on grid $m$ the indicator $(1+R_{z|m}S^{z_{m+1}})/2$.",
          "in the rectangular example denote the other signs, for each $j$, by $\\epsilon'_u$ with $u\\in2^m$. For a branch $z$ with digits starting at one define on grid $m$ the indicator $(1+\\epsilon'_{z\\res m}\\epsilon_j^{z_{m+1}})/2$.")
    d.rep(1867,1867,"and conditioning on $S$ gives zero","and conditioning on $\\epsilon_j$ gives zero")
    # the real bound of the maxima is not written with the letter of the point masses
    d.rep(1842,1842,"bounded by $\\delta_k\\downarrow0$, $0<\\delta_k\\le1$. Write $M=|E_k|$, $\\delta=\\delta_k$.","bounded by $h_k\\downarrow0$, $0<h_k\\le1$. Write $M=|E_k|$, $h=h_k$.")
    n=d.sub(1856,1864,r'\\sqrt\\delta(?![A-Za-z_])',r'\\sqrt h'); assert n==5,n
    n=d.sub(1856,1864,r'\\delta(?![A-Za-z_])',r'h'); assert n==2,n
    assert d.count(1840,1866,r'\\delta(?![A-Za-z_])')==0
    for pat in [r'\\lambda', r'\\alpha', r'\\mathcal F', tok('R'), tok('B'), tok('I'), tok('T'), r'M_k', r'(?<![A-Za-z\\])u_[ij]', r'(?<![A-Za-z\\])s_[ij]']:
        assert d.count(1809,1868,pat)==0,(pat,d.count(1809,1868,pat))
