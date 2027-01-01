import sys
src,dst=sys.argv[1],sys.argv[2]
t=open(src,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60])
    t=t.replace(a,b)
rep("Manuel Valdivia asked whether the Nikod\\'ym property implies its strong form for every algebra of sets.",
    "In 2013 Manuel Valdivia asked whether the Nikod\\'ym property implies its strong form for every algebra of sets.")
rep("Valdivia posed the implication $\\N\\Rightarrow\\sN$ for arbitrary algebras in \\CGcite[Problem~1]{Valdivia2013}.",
    "Valdivia posed the implication $\\N\\Rightarrow\\sN$ for arbitrary algebras in 2013 \\CGcite[Problem~1]{Valdivia2013}.")
new=r"""
\begin{proposition}[The exceptional set of the algebra]\label{prop:exceptional}
Assume the continuum hypothesis and let $\mathcal A$ be the algebra of Section~\CGref{sub:construction}. In the notation of \CGeqref{eq:exception}, $L_{\sN}=L_{\wN}=\mathcal S$. Consequently $E_{\sN}=E_{\wN}$ is the set of all ultrafilters of $\mathcal A$ that contain no element of $\mathcal S$, which is a copy of $\St(\mathcal A/\mathcal S)$. It is a nonempty closed set without isolated points, and each of its nonempty relatively open subsets has at least $2^{\aleph_1}$ points.
\end{proposition}

\begin{proof}
Let $a\in\mathcal S$. Only finitely many coordinates $a(d)$ are nonzero. Since $\mathcal S$ is an ideal of $\mathfrak B$ contained in $\mathcal A$, the algebra $\mathcal A\res a$ consists of all $b\in\mathfrak B$ with $b\le a$. It is isomorphic to the product of the finitely many algebras $\mathfrak M\res a(d)$ with $a(d)\ne0$, and for $a=0$ it has one element. This product is a complete Boolean algebra. By L\'opez-Pellicer's theorem \CGcite[Theorem~3.1]{LopezPellicer1997} and the representation in the proof of Corollary~\CGref{cor:sigmacomplete}, it has $\wN$, hence $\sN$. Thus $\mathcal S\subseteq L_{\wN}\subseteq L_{\sN}$.

Let $a\in\mathcal A\setminus\mathcal S$. The sets $\Delta_n\cap(\mathcal A\res a)$, with $\Delta_n$ as in \CGeqref{eq:cover}, increase to $\mathcal A\res a$. Fix $n\in\omega$ and choose $d\ge n$ with $a(d)\ne0$. For $k\in\mathbb N$ let $\rho_{d,k}$ be the measure of \CGeqref{eq:rho} at the coordinate $d$, restricted to $\mathcal A\res a$. If $A\in\Delta_n$ and $A\le a$, then $A(d)\in\mathcal G$, so $\rho_{d,k}(A)=0$ for all large $k$. With $Q_k$ as in Section~\CGref{sub:fails}, the element $(a(d)\wedge Q_k)^{[d]}$ belongs to $\mathcal A\res a$. Since $r_k=1$ on $Q_k$ and $r_k=-1$ on its complement,
\begin{equation}\label{eq:exceptional}
\rho_{d,k}\big((a(d)\wedge Q_k)^{[d]}\big)=k\,\lambda(a(d)\wedge Q_k)=\frac k2\Big(\lambda(a(d))+\int_{a(d)}r_k(x)\,d\lambda(x,y)\Big).
\end{equation}
The functions $(x,y)\mapsto r_k(x)$, $k\in\mathbb N$, are orthonormal in $L_2(X,\lambda)$, so the integral in \CGeqref{eq:exceptional} tends to $0$ as $k\to\infty$ by Bessel's inequality. As $\lambda(a(d))>0$, the right-hand side is unbounded in $k$, and the norms of the measures $\rho_{d,k}$ in $\mathrm{ba}(\mathcal A\res a)$ are unbounded. Hence $\Delta_n\cap(\mathcal A\res a)$ is not a Nikod\'ym set for $\mathrm{ba}(\mathcal A\res a)$. This holds for every $n\in\omega$, so $\mathcal A\res a$ does not have $\sN$, that is, $a\notin L_{\sN}$. Therefore $L_{\sN}\subseteq\mathcal S$, and the three sets are equal.

By \CGeqref{eq:exception}, $E_{\sN}=E_{\wN}$ is the set of all ultrafilters of $\mathcal A$ that contain no element of $\mathcal S$. The quotient map from $\mathcal A$ onto $\mathcal A/\mathcal S$ identifies them with the ultrafilters of $\mathcal A/\mathcal S$, and this identification is a homeomorphism of $\St(\mathcal A/\mathcal S)$ onto a closed subset of $\St(\mathcal A)$. By Sections~\CGref{sub:fails} and~\CGref{sub:holds}, $\mathcal A$ has $\N$ and does not have $\sN$, so it does not have $\wN$ either. The remaining assertions follow from Theorem~\CGref{thm:perfect} and Corollary~\CGref{cor:size}.
\end{proof}
"""
anchor="\\section{The cofinality of the null ideal}\\label{sec:cof}"
rep(anchor,new.lstrip("\n")+"\n"+anchor)
tipa="\\expandafter\\gdef\\csname CGTip@sec:cof\\endcsname{"
tips=("\\expandafter\\gdef\\csname CGTip@prop:exceptional\\endcsname{Proposition The exceptional set of the algebra Assume the continuum hypothesis and let A be the algebra of Section . In the notation of , L sN =L wN = S . Consequently E sN =E wN is the}\n"
      "\\expandafter\\gdef\\csname CGTip@eq:exceptional\\endcsname{Equation rho d,k ((a(d) wedge Q k) d )=k lambda(a(d) wedge Q k)= frac k2 ( lambda(a(d))+ int a(d) r k(x) ,d lambda(x,y)).}\n")
rep(tipa,tips+tipa)
open(dst,'w',encoding='utf-8').write(t)
