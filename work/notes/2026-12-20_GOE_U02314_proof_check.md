# Check of the proof of the first assertion of U02314 (limit spectral distribution of the Möbius Gram matrix)

**Status.** Written from the record of a chat session (Claude, 20 December 2026). The proof that was checked is the one the author pasted in that chat; it refers to *Theorems and Proofs* v19 (U02314 at line 273647 and U02315 at line 273729 of `Theorems_and_Proofs_v19.tex`; the exact inverse is U02293, line 271664). The `.tex` file was not opened in the session. Not independently reviewed.

**Objects.** $C_N(r,m)=\mathbf 1_{m\mid r+1}-\mathbf 1_{m\mid r}$ for $1\le r<N$, $2\le m\le N$ (the exact inverse of the Möbius surface operator), $d=N-1$, $Q_N=C_N^{T}C_N$. The spectral distribution of the Gram matrix is the image of that of $Q_N$ under $x\mapsto1/x$.

**Statement checked.** The empirical spectral distribution of the exact Gram matrix converges weakly to a probability measure on $(0,\infty)$.

## Steps verified

1. $S\,C_N=D$, with $S$ the matrix of partial sums and $D$ the divisibility matrix; hence $\det C_N=1$ and $\det Q_N=1$.
2. Truncation to the columns $m\ge N/L$: the truncated matrix $\tilde C$ has $\|\tilde C\|^2\le4L^2$, so the spectrum of $\tilde Q=\tilde C^{T}\tilde C$ lies in $[0,4L^2]$.
3. Moments of $\tilde Q$ by closed walks. Each entry has a unique type $(a,\delta)$; integrality leaves a single residue class; the words whose affine map is not the identity contribute $O(1)$. For fixed $L$ the moments converge, and the limit $F_L$ is determined by them because the support is bounded.
4. Return to the full matrix by the rank inequality: the distribution functions of $Q_N$ and $\tilde Q$ differ by at most $1/L+O(1/N)$. The limits $F_L$ are therefore uniformly Cauchy in $L$ and converge to a distribution function $F$.
5. No mass at $0$ or at $\infty$. By Hadamard's inequality and $(Q_N)_{mm}\le2N/m$,
$$\frac1d\log\det(I+Q_N)\le\frac1d\sum_{m=2}^{N}\log\Big(1+\frac{2N}{m}\Big)\le1+\log3,$$
using $\log(1+2N/m)\le\log3+\log(N/m)$ and $\sum_{m\le N}\log(N/m)=N\log N-\log N!\le N-1$. With $\det Q_N=1$ this gives: the fraction of eigenvalues below $a<1$ is at most $(1+\log3)/\log(1/a)$, and the fraction above $A$ is at most $(1+\log3)/\log(1+A)$. So $F$ is a probability distribution on $(0,\infty)$, and $x\mapsto1/x$ transfers the statement to the Gram matrix.

## Correction

The pasted text justified the convergence of the $F_L$ by "compact support gives tightness". That is not a valid reason, because the supports $[0,4L^2]$ grow with $L$. The convergence follows from the uniform Cauchy property of step 4, and tightness from step 5.

## Not verified, not proved

* The rank inequality was cited as Theorem A.44 of Bai–Silverstein, *Spectral Analysis of Large Dimensional Random Matrices* (2nd ed., 2010). The book was not opened.
* Second assertion of U02314 (a positive $C^1$ density): not proved; the argument does not exclude atoms.
* U02315 (local GOE statistics): no proof. As recorded in the session, without a new check of the sources: the known proofs of universality use the randomness of the entries (three-step strategy of Erdős–Yau), the conjecture of Bohigas–Giannoni–Schmit is open, arithmetic surfaces give Poisson-type statistics (Luo–Sarnak), and nothing was found on the local statistics in the bulk for matrices of Redheffer type.
* Direction proposed in the session (speculative): a trace formula over the affine words different from the identity, the diagonal approximation of Berry, and the number variance at mesoscopic scales.

**Literature.** Fourteen references on local universality, quantum chaos and deterministic matrices were added to LIBRARY TOTAL on 2026-12-20 (section 23 of its `INDEX.md`).
