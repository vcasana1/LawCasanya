from fw import tok
def apply(d):
    # ---- Introduction
    d.rep(437,437,"even ordinary detection forces equality with the full algebra. Theorems~\\CGref{thm:jordan} and~\\CGref{thm:localj} give a cardinal calculation and identify both local control ideals.",
          "even ordinary detection forces equality with the full algebra. Theorem~\\CGref{thm:jordan} proves this, Corollary~\\CGref{cor:jcard} gives the cardinal calculation and Theorem~\\CGref{thm:localj} identifies both local control ideals.")
    d.rep(450,450,"We do not know whether there is such a model, and the construction does not give a counterexample in ZFC alone.",
          "The existence of such a model is not decided here, and the construction does not give a counterexample in ZFC alone.")
    d.rep(458,458,"A Boolean algebra $\\mathcal C$ has the Grothendieck property if every weak* convergent sequence in $\\mathrm{ba}(\\mathcal C)$ converges weakly.",
          "A Boolean algebra $\\mathcal A$ has the Grothendieck property if every weak* convergent sequence in the space $\\mathrm{ba}(\\mathcal A)$ of bounded finitely additive real measures on $\\mathcal A$ converges weakly.")
    # ---- old Section 2: conventions, table removed, branch letter, generic measures
    d.rep(467,467,"We use $\\omega=\\{0,1,\\ldots\\}$ and identify $n$ with $[0,n)$. A ring of sets","A ring of sets")
    d.rep(467,467," Table~\\CGref{tab:symbols} lists the symbols with a fixed meaning.","")
    for i in range(469,516): d.setline(i,None)          # the old Table 1 (rebuilt in the list of symbols)
    d.sub(465,636,r'\\lambda(?![A-Za-z])',r'\\mu',expect=17,note='generic measures mu (def, local)')
    d.sub(527,550,r'\\beta(?![A-Za-z])','x',expect=4,note='branch letter')
    # ---- Section "From principal ideals": node letter, quotient map, extensions
    d.sub(564,594,r'\\mathcal N(?![A-Za-z])',r'\\mathcal M',expect=9,note='node')
    d.rep(611,611,"let $q:\\A\\to\\A/I$ be the quotient map","let $\\pi:\\A\\to\\A/I$ be the quotient map")
    d.rep(617,617,"$q(Q)$","$\\pi(Q)$",expect=2)
    d.rep(619,619,"Images and intersections with $I$ commute","Images under $\\pi$ and intersections with $I$ commute",expect=1)
    d.sub(617,617,r'\\gamma_j',r'\\nu_j',expect=3)
    d.rep(625,625,"If this subset is nonmeagre for every $\\varpi$, then $\\A$ has $\\sN$. The hypothesis is unnecessary for $\\sN$.",
          "If this subset is nonmeagre in the measure algebra of $\\varpi$ for every $\\varpi$, then $\\A$ has $\\sN$. The converse fails.")
    d.rep(630,630,"of radius $r>0$","of radius $\\varepsilon>0$")
    d.rep(630,630,"of measure less than $r$","of measure less than $\\varepsilon$")
    d.rep(630,630,"of mass at least $r/2$","of mass at least $\\varepsilon/2$")
    d.rep(634,634,"For failure of necessity take the Jordan algebra","For the failure of the converse take the Jordan algebra")
    # ---- Section "Where a counterexample can occur"
    d.rep(688,688,"to every $\\sigma\\in2^{<\\omega_1}$","to every $s\\in2^{<\\omega_1}$")
    d.rep(688,688,"$V_\\sigma\\subseteq V$","$V_s\\subseteq V$")
    # ---- Fubini sums
    d.sub(692,761,r'\\lambda(?![A-Za-z])',r'\\mu',expect=11)
    d.sub(692,761,r'\\Delta(?![A-Za-z])',r'\\mathfrak J',expect=14)
    d.rep(745,745,"q(A)=\\{k:A_k\\in u_k\\}","\\pi(A)=\\{k:A_k\\in u_k\\}")
    d.rep(747,747,"since $q(A)\\subseteq","since $\\pi(A)\\subseteq")
    d.rep(747,747,"and $q(X_S)=S$","and $\\pi(X_S)=S$")
    d.rep(747,747,"on $I$ along $q$.","on $I$ along $\\pi$.")
    # ---- Density zero
    d.sub(762,796,r'\\lambda(?![A-Za-z])',r'\\mu',expect=3)
    d.rep(788,788,"Let $p\\in\\St(\\unit K)$ be the ultrafilter","Let $x_\\infty\\in\\St(\\unit K)$ be the ultrafilter")
    d.rep(788,788,"we have $x_k\\ne p$","we have $x_k\\ne x_\\infty$")
    d.rep(790,790,"\\delta_{x_k}-\\delta_p","\\delta_{x_k}-\\delta_{x_\\infty}")
    d.rep(793,793,"$\\rho\\mapsto\\rho(\\{p\\})$","$\\rho\\mapsto\\rho(\\{x_\\infty\\})$")
    d.rep(793,793,"equals $|q(A)\\cap n|/n$, with $q$ as in","equals $|\\pi(A)\\cap n|/n$, with $\\pi$ as in")
