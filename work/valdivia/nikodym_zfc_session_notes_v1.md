# (N), (sN) and (wN): ZFC results of the chat session of 20–21 December 2026

**Status.** Results obtained by Claude in a chat session with the author (project "Möbius Total"), written here from the session record. Each item gives the statement and the idea of the proof; the full arguments were given in the chat. **Nothing here has been independently reviewed, and novelty was checked only against the papers named.** The forcing theorem of the same session is in `nikodym_laver_proof_v1.md`. The state of the question of Valdivia is in `valdivia_status_v1`; these notes do not use the constructions of `nikodym_strong_v5`, and the remarks of 21 December on Question 6.6 of Sobota–Zdomskyy at the end of `nikodym_laver_proof_v1.md` are superseded by that report.

**Notation.** $\mathcal A$ is a Boolean algebra, $L(\mathcal A)$ the space of simple functions with the supremum norm, $\mathrm{ba}(\mathcal A)$ its dual. Nikodym sets, (N), (sN), (wN) as in Sobota–Żuchowski, arXiv:2510.19744, Def. 5.6–5.8. For an ideal $I$ of sets the properties refer to the ring $I$. $\mathcal Z$ is the ideal of sets of density zero. For ideals $I,J$ on $\omega$, $I\otimes J=\{A\subset\omega\times\omega:\{k:A_k\notin J\}\in I\}$, where $A_k$ is the column $k$.

## 1. Equivalent form

**1.1.** $\mathcal A$ has (sN) if and only if $L(\mathcal A)$ is suprabarrelled.
*Idea.* $\Delta$ is a Nikodym set iff $\mathrm{span}\{\chi_B:B\in\Delta\}$ is dense and barrelled (Ferrando–López-Alfonso–López-Pellicer, doi:10.2298/FIL1908409F). An increasing cover of $L(\mathcal A)$ by subspaces $E_n$ gives the cover $\Delta_n=\{B:\chi_B\in E_n\}$ of $\mathcal A$, and a space with a dense barrelled subspace is barrelled.

## 2. Ideals of sets

**Theorem 2.1.** Let $I$ be an ideal of subsets of a set (closed under subsets). If $I$ has (N), then $I$ has (sN), and so does the algebra $I\cup I^*$.
*Idea.* Let $(\Delta_n)$ be an increasing cover of $I$ without Nikodym members, with witnesses $(\mu^n_j)_j$. Put $H_n=\{B\in I:\sup_j\sup_{B'\subset B}|\mu^n_j(B')|<\infty\}$ and $J_m=\bigcap_{n\ge m}H_n$; these are ideals. For $B\in I$ the theorem of Valdivia for the $\sigma$-algebra $\wp(B)$ gives $B\in J_m$ for some $m$, so $I=\bigcup_mJ_m$. If $J_m=I$ for some $m$, the witnesses of level $m$ are bounded at every element of $I$, against (N). Otherwise there are $\{0,1\}$-valued measures $\nu_m\neq0$ on $I$ vanishing on $J_m$, and $(m\nu_m)$ contradicts (N).
*Remarks.* The same proof works for rings all of whose traces $\{A\in R:A\subset B\}$ have (sN). It does not give (wN). For P-ideals, (N), (sN) and (wN) are equivalent by Sobota–Żuchowski, Theorem 5.11.

## 3. Three-space property and localization

**Theorem 3.1.** Let $I$ be an ideal of $\mathcal A$. If the ring $I$ has (sN) and $\mathcal A/I$ has (sN), then $\mathcal A$ has (sN).
*Idea.* For a cover $(\Delta_n)$ of $\mathcal A$, some $\Delta_n\cap I$ is a Nikodym set for $\mathrm{ba}(I)$ and some image of $\Delta_n$ is one for $\mathrm{ba}(\mathcal A/I)$. A sequence bounded at each element of $\Delta_n$ is then bounded on $I$; write $\mu_j=\mu_j^I+\lambda_j$ with $\mu_j^I$ concentrated on the open subset of the Stone space given by $I$ and $\lambda_j$ a measure on $\mathcal A/I$; $(\mu_j^I)$ is bounded in norm, so $(\lambda_j)$ is bounded at each element of the image of $\Delta_n$.
*Consequences.* If $\mathcal A$ has (N) and not (sN) and $I$ is an ideal with (sN), then $\mathcal A/I$ has (N) and not (sN). Not decided: unions of chains of ideals with (sN); the same statement for (wN).

**Theorem 3.2.** Let $\mathcal A$ have (N). Then $\mathcal L=\{B\in\mathcal A:\mathcal A|_B\text{ has (sN)}\}$ is an ideal, and $\mathcal A$ has (sN) iff $1\in\mathcal L$. If $\mathcal A$ does not have (sN), the set of points of the Stone space without a clopen neighbourhood in $\mathcal L$ is closed, non-empty and has no isolated point.
*Idea.* Finite unions by Theorem 3.1. For an isolated point $x$ of that set take a clopen neighbourhood $U$ all of whose clopen subsets missing $x$ are in $\mathcal L$, and repeat the proof of Theorem 2.1 in $\mathcal A|_U$ with the maximal ideal of $x$; in the second case use $\nu_m=\delta_{y_m}-\delta_x$.

## 4. Ideals on $\omega\times\omega$

**4.1.** For every proper ideal $J$ on $\omega$, $\mathrm{Fin}\otimes J$ does not have (N). *Witness:* $\mu_n(B)=n\,(\delta_{u_n}(B_n)-\delta_{u_{n+1}}(B_{n+1}))$ with $u_k$ an ultrafilter on the column $k$ disjoint from $J$.

**Theorem 4.2 (fibres).** Let $I$ be an ideal on a set $T$, $(N_k)_{k\in T}$ disjoint sets, and $R$ a ring of subsets of $\bigsqcup N_k$, closed under subsets, whose elements have support in $I$; let $R_S=R\cap\wp(\bigsqcup_{k\in S}N_k)$. If $I$ has (wN) and every $R_S$, $S\in I$, has (wN), then $R$ has (wN). The same holds for (sN) and for (N).
*Idea.* For $\Delta\subset R$ let $I(\Delta)$ be the set of $S\in I$ for which $\Delta\cap R_S$ is a web Nikodym set. If $I(\Delta)$ is a Nikodym set for $\mathrm{ba}(I)$ then $\Delta$ is one for $\mathrm{ba}(R)$ (use $\nu_n(S)=\mu_n(A_n\cap N_S)$). Adaptation of the last step of Example 5.6 of Drewnowski–Paúl (2000), eudml.org/doc/42434.
*Applications.* $\mathcal Z\otimes\{\emptyset\}$ has (wN) and is not a P-ideal; the ideal of Example 5.6 of Drewnowski–Paúl has (wN).

**Theorem 4.3.** If $I$ and $J$ are P-ideals on $\omega$ with (N), then $I\otimes J$ has (wN), and it is not a P-ideal.
*Idea.* $\emptyset\otimes J$ is a P-ideal with (N) (Drewnowski–Paúl, Theorem 3.5), so $(\emptyset\otimes J)\oplus I$ has (wN) by Theorem 3.3 of Ferrando–López-Alfonso–López-Pellicer; then transfer as in Theorem 4.2. Iterated products such as $(\mathcal Z\otimes\mathcal Z)\otimes\mathcal Z$ are not covered.

**4.4.** $\mathcal Z\otimes\mathcal Z$ has (N) (by Theorem 4.3; $\mathcal Z$ is a P-ideal with (wN) by Remark 3.4 of Ferrando–López-Alfonso–López-Pellicer), is Borel and is not $F_{\sigma\delta}$.
*Idea.* Let $h(u)$ contain the multiples of $2^{|u\cap m|}$ in $[2^m,2^{m+1})$, so $h(u)\in\mathcal Z$ iff $u$ is infinite. The continuous map $\Phi(y)_k=h(y_0\cup\dots\cup y_k)$ satisfies $\Phi(y)\in\mathcal Z\otimes\mathcal Z$ iff some $y_k$ is infinite, and that set is $\Sigma^0_3$-complete. **The completeness was cited from memory (Kechris, Section 23.A) and not checked.** If it holds, the dual filter answers Question 8.3 of Sobota–Żuchowski (a Borel filter that is not $F_{\sigma\delta}$ whose algebra has the Nikodym property) in the affirmative.

## 5. Constraints on an algebra with (N) and without (sN)

Let $(\Delta_n)$ be an increasing cover without Nikodym members, with witnesses $(\mu^n_j)_j$, $\sup_j\|\mu^n_j\|=\infty$, and $c_n(B)=\sup_j|\mu^n_j(B)|$.
- **5.1.** $\mathrm{span}\{\chi_B:B\in\Delta_n\}$ is dense for all large $n$.
- **5.2.** For large $n$, $\mu^n_j/\|\mu^n_j\|\to0$ at every element of $\mathcal A$ along every subsequence with $\|\mu^n_j\|\to\infty$; so witnesses that are multiples of differences of point masses are excluded.
- **5.3.** For every $g:\omega\to(0,\infty)$ and every $m$, the set $\{B\in\Delta_m:\sup_{n\ge m}c_n(B)/g(n)<\infty\}$ is not a Nikodym set (witnesses $\mu^n_j/g(n)$). The same holds along every infinite set of levels.
- **5.4.** For large $n$ the classes $\{B:\chi_B\in\mathrm{span}\,\chi_{\Delta_n}\}$ are closed under complements and disjoint unions and cannot be closed under intersections. Three explicit product designs were tried and do not have (N): exact Fourier degree, exact level in product blocks, level with a density tolerance.

Compare Proposition "Rows of measures" and Theorem "Graded products" of `valdivia_status_v1`.

## 6. A criterion of Baire category

**(M)** For every Radon probability $\nu$ on the Stone space, the image of $\mathcal A$ in the measure algebra of $\nu$ is not meagre.
**6.1.** (M) implies (N) and (sN).
*Idea.* Take $\nu$ dominating all the witnesses. The sets $\{a:\sup_j|\mu^n_j(a)|\le m\}$ are closed in the measure algebra and cover the image of $\mathcal A$, so one of them contains a ball; then the witnesses of that level are bounded on all elements of small $\nu$-measure, hence bounded in norm up to finitely many atoms, and the density 5.1 removes the atoms.
**6.2.** The algebra of Jordan measurable sets does not satisfy (M), so (M) is not necessary. It was not decided whether every $\sigma$-algebra satisfies (M).

## 7. Sources read during the session

- Moltó, doi:10.1017/S0308210500015419, read in full: rings with property (f) have (sN) (Corollary 1.2 and Remark 1). Deduced in the session: the subsequential completeness property implies (f), and (f) implies $|\mathcal A|\ge2^{\aleph_0}$.
- Ferrando–López-Alfonso–López-Pellicer (Lemmas 3.1, 3.2, Theorem 3.3) and Drewnowski–Paúl (Theorem 3.5, Example 5.6): read on screen, not downloaded.
- Sobota–Żuchowski, arXiv:2510.19744 (Theorem 5.11, Question 8.3); Sobota–Zdomskyy, arXiv:1909.09387 and arXiv:2105.12467.
