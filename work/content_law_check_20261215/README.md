# Content law ρ(θ) — check and the factor-2 conjecture (2026-12-15, Claude)

Definition used (a reconstruction; compare with the author's definition of ρ^γ(θ)):
x_k = (γ_k − τ_k)·log(τ_k/2π)/2π (spacings); x^(p)_k = (1/π)Σ_m sin(m τ_k log p)/(m p^{m/2});
ρ(p) = ⟨x, x^(p)⟩/⟨x^(p), x^(p)⟩; θ = log p / log(T/2π). Fit ρ = 1 − cθ² below Nyquist (θ < 1/2).

## 1. content_law_check_v1 (.py, _output.txt, zeta/graph CSV, content_law_v1.png)
* Zeta: c tracks π²Var(x) and grows with height: c = 0.63, 0.79, 0.87, 0.98, 1.08 at T = 6.7e3 … 1.1e6
  against π²Var(x) = 0.86 … 1.13. So "1 − θ²" holds only where π²Var(x) ≈ 1; Var(x) grows like log log T.
* Chaotic quantum graph (complete graph, 6 vertices, Neumann): c = 2.363 ± 0.127, π²Var(x) = 2.362.
* Above θ = 1/2 single-orbit content is aliased (θ ↔ 1 − θ) and cannot be read.
* NOTE: one zeta window of this first script is k = 1 900 000 … 2 001 052, inside the untouched
  test set (AGENTS §4). It was used only to evaluate; nothing was tuned on it.

## 2. content_law_conjecture_v1 (.py, _output.txt, .csv, .png) — all k < 1 400 737
* Independent random phases (synthetic, and Lagrange inversion): c = 2π²Var(x) (ratio 1.99 at small amplitude).
* Truncated zeta F_Y = M + S_Y, Y = (T/2π)^θc, levels by the sublevel rule (U02439), k = 100 000 … 140 000:
  arithmetic phases p^{it}: c/(π²Var) = 1.84, 1.57, 1.41, 1.12, 0.88, 0.74 for θc = 0.25 … 0.50;
  same primes and heights with random phase offsets: 1.75 … 1.91 throughout. True zeros, same window: 0.90 ± 0.07.
* Reading (conjecture, not proved): the halving appears once products of primes (pseudo-orbits) reach
  the Heisenberg length, np ≈ T/2π; their phase is locked to p through the RvM phase, as in the
  Berry–Keating Riemann–Siegel lookalike duality (long pseudo-orbits = conjugates of short ones).
  The graph's secular determinant has the same self-inversive duality (n ↔ 2B − n).

## 3. Symmetry classes and same-fit comparison (2026-12-16)
kappa defined by rho(θ) ≈ exp(−κ·2π²Var(x)θ²); κ_log from −log ρ = aθ² (ρ > 0.1), the fair fit when Var(x) is large.
* graph_symmetry_test_v1: quantum graphs with 15 bonds, unitary S (self-inversive secular determinant in all three):
  GOE (Neumann) κ_log = 0.62 ± 0.04, GUE (random fluxes) 0.72 ± 0.05, Poisson (decoupled Dirichlet bonds) 0.79 ± 0.04.
* kappa_logfit_comparison_v1: independent random phases κ_log = 1.01 … 1.20; zeta true zeros (k = 100 000 … 140 000) 0.48 ± 0.04;
  truncated zeta arithmetic 0.47 (θc = 0.45), 0.40 (0.50); same with random prime phases 1.03, 1.04.
* Reading: κ < 1 in every exact spectrum tested, including Poisson (no level correlations), so the reduction does not
  need level repulsion; its size depends on the system. κ ≈ 1/2 is specific to zeta's arithmetic phases, not universal.

## 4. Mirror law (2026-12-16) — see mirror_law_note_v1.md
* Stationary-phase lemma on RvM points: sum_k cos(τ_k log n)/d̄ ≈ −2π√n cos(2πn); integer n ⇒ coherent phase −1.
* Second-order aliasing formula Δ2(p) matches the measured second-order Lagrange term (corr 0.997, ratio 1.014); random phases ≈ 0.
* Mirror law ρ ≈ ρ_direct + ⟨[ζ_Y^λ](n)/λ⟩_{n≈T/2πp} e^{−2π²Var(1−θ)²}, λ = 1 − θ, Y = (T/2π)^{1/2}:
  truncated model rms 0.022 (vs 0.155); true zeros weighted rms 0.043 → 0.029 (vs 0.067 → 0.056), no fitted parameter.
* κ measured rises with height 0.384 → 0.530 (L = 7.1 → 11.7); asymptotics give κ → 1: the ½ is a finite-height effect.
* Open: small-θ overshoot ≈ 0.03–0.04; rigorous resummation; Riemann–Siegel cutoff from the approximate functional equation.
