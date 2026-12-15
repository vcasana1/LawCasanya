# Mirror law for the prime content of zero displacements (note v1, 16 Dec 2026)

Status labels: **[DED]** derived here, **[MEAS]** measured (program `mirror_law_v1.py`, output `mirror_law_v1_output.txt`), **[OPEN]** not proved.

## Notation
* $M(t)=\frac{t}{2\pi}\log\frac{t}{2\pi e}+\frac78$, $M(\tau_k)=k-\frac12$; $\bar d(t)=M'(t)=\frac{1}{2\pi}\log\frac{t}{2\pi}$; $L=\log(T/2\pi)$.
* $x_k=(\gamma_k-\tau_k)\,\bar d(\tau_k)$ (spacings); $\sigma^2=\operatorname{Var}(x)$.
* $w_n=\Lambda(n)/\log n$; $g_p(t)=\frac1\pi\sum_m \frac{\sin(mt\log p)}{m\,p^{m/2}}$; $\theta=\log p/L$.
* Content $\rho(p)=\langle x,g_p(\tau)\rangle/\langle g_p(\tau),g_p(\tau)\rangle$ over a window $W=[T_1,T_2]$ of RvM points.
* $\kappa$ defined by $\rho\approx e^{-\kappa\,2\pi^2\sigma^2\theta^2}$.

## 1. Stationary-phase lemma on RvM points [DED, MEAS]
By Poisson summation over $k$ and stationary phase at $t^*=2\pi n$,
$$\sum_{\tau_k\in W}\frac{\cos(\tau_k\log n)}{\bar d(\tau_k)}=-2\pi\sqrt n\,\cos(2\pi n)+\text{(edge and lower-order terms)},\qquad 2\pi n\in W .$$
The phase is $2\pi n-\frac{11\pi}{4}$ plus the stationary $\frac{\pi}{4}$, i.e. $e^{i(2\pi n+\pi)}$. For **integer** $n$ it is $-1$ for every $n$: products of primes alias coherently onto the RvM lattice. Measured: $-706.9, -745.6$ against $-700.3, -743.9$; non-integer $n$ gives $515.6$ against $509.3$.

## 2. Lagrange expansion and the second-order aliasing formula [DED, MEAS]
In the truncated model $F=M-G$, $G=\sum_{n\le Y}\frac{w_n}{\pi\sqrt n}\sin(t\log n)$, the levels satisfy $x=G(\bar k+x)$, so
$x=\sum_{r\ge1}\frac1{r!}D_u^{r-1}[G^r]$ ($u=M(t)$). Direct (non-aliased) terms give the independent-phase result $e^{-2\pi^2\sigma^2\theta^2}$ ($\kappa=1$). The sum frequencies $\log(ab)$ with $2\pi abp\in W$ alias onto $p$ by the lemma, and at second order
$$\Delta^{(2)}_p=\frac{1}{4\pi^2 D_p}\sum_{\substack{a,b\le Y\\ 2\pi abp\in W}}w_aw_b\log(ab),\qquad D_p=\langle g_p,g_p\rangle .$$
Measured against the second-order Lagrange term: correlation 0.9973, mean ratio 1.014; with random prime phases the same term averages −0.003.

## 3. Mirror law (all orders) [DED heuristically, MEAS]
Summing the aliased all-plus products of every order, $\sum_r\frac{\lambda^{r-1}}{r!}w^{*r}(n)=\frac1\lambda[\zeta_Y^{\lambda}](n)$ with $\lambda=\log n/L\approx1-\theta$, and each aliased term is dephased at its dual frequency $2\pi(1-\theta)$:
$$\boxed{\rho(\theta)\approx\rho_{\rm direct}(\theta)+\Big\langle\frac{[\zeta_Y^{\lambda}](n)}{\lambda}\Big\rangle_{n\in W/2\pi p}\,e^{-2\pi^2\sigma^2(1-\theta)^2}},\qquad Y=(T/2\pi)^{1/2}.$$
* Truncated model, no fitted parameter: rms(arith − model) = 0.022, rms(arith − random) = 0.155.
* True zeros with $\rho_{\rm direct}=e^{-2\pi^2\sigma^2\theta^2}$ and the Riemann–Siegel cutoff $Y=(T/2\pi)^{1/2}$: weighted rms 0.043 → 0.029 against 0.067 → 0.056 for the direct term alone, over $T=7.7\cdot10^3\ldots7.9\cdot10^5$.
* Without the cutoff ($Y=\infty$) the mirror term overshoots by about 0.15: long primes above $\sqrt{t/2\pi}$ are not independent of the short ones (Riemann–Siegel duality), so they must not be counted again.

## 4. Consequence: the ½ is a finite-height effect [DED asymptotics, MEAS trend]
With $\sigma^2\sim\frac{1}{2\pi^2}\log\log T$, the direct term is $(\log T)^{-\theta^2}$; the mean of the coefficients of $\zeta^{\lambda}$ near $X$ is $\asymp(\log X)^{\lambda-1}$ (Selberg–Delange), so the mirror term is $\asymp(\log T)^{-\theta-(1-\theta)^2}$. Their ratio is $(\log T)^{-(1-\theta)}\to0$: **$\kappa\to1$ as $T\to\infty$** for every fixed $\theta<1$.
Measured $\kappa$ rises monotonically: 0.384, 0.424, 0.458, 0.484, 0.500, 0.523, 0.530 for $L=7.10\ldots11.74$; $1-\kappa\sim L^{-0.52}$ (fit). The model rises too (0.171 … 0.464), $1-\kappa\sim L^{-0.86}$.

## 5. What is open [OPEN]
1. Small-$\theta$ bias: the mirror term overshoots by ≈ 0.03–0.04 at $\theta<0.15$ in both the truncated model and the true zeros, which is why the model $\kappa$ lies below the measured one. Candidate causes: the Gaussian dephasing factor at the dual frequency, edge effects of the window, the use of one $\lambda$ per prime.
2. A rigorous version needs: convergence (or a truncated, explicit-error version) of the Lagrange resummation; the Riemann–Siegel cutoff justified from the approximate functional equation; the Gaussian dephasing factor replaced by the actual characteristic function of $x$.
3. Quantum graphs ($\kappa_{\log}$: GOE 0.62, GUE 0.72, Poisson 0.79) presumably follow the same mechanism with the self-inversive duality $n\leftrightarrow 2B-n$ of $\det(I-S)$; not derived.

## 6. Relation to Berry–Keating
The mirror term is the content carried by pseudo-orbits (products of primes) of length $L-\log p$, i.e. the dual partners of the orbit $p$ across the Heisenberg length. Berry and Keating's Riemann–Siegel lookalike states that long pseudo-orbits are the conjugates of the short ones; the lemma of §1 is the arithmetic form of that phase locking ($e^{2\pi i n}=1$), and §3 measures its imprint on individual level positions.
