"""
content_law_conjecture_v1.py  (15 Dec 2026)

Why is the content law rho(theta) ~ 1 - c theta^2 governed by c ~ pi^2 Var(x)
and not by the random-phase (Lagrange inversion) value c = 2 pi^2 Var(x)?

Tests (all levels with index k < 1 400 737; gamma_k only to evaluate):
 1. Synthetic spectra, unit density, independent random phases: c/(pi^2 Var) -> 2.
 2. Truncated zeta quantization F_Y = M(t) + S_Y(t), Y = (T/2pi)^theta_c, levels by the
    sublevel rule x_k = a + meas{F < k - 1/2} (U02439), regressed on the first-order
    displacement of each prime p <= Y:
      - arithmetic phases p^{it}            (as in zeta)
      - random offsets p^{it} e^{i phi_p}   (same heights, same primes, same amplitudes)
    scanned over theta_c.
 3. True zeros in the same window (reference).
Content of prime p: rho_p = <x, x^(p)>/<x^(p),x^(p)>, x^(p)_k = (1/pi) sum_m sin(m tau_k log p)/(m p^{m/2}).
Fit: rho_p = 1 - c theta_p^2 (weights <x^(p),x^(p)>), theta_p = log p/log(T/2pi).

Usage: python content_law_conjecture_v1.py /path/to/LawCasanya/data
Output: printed table and content_law_conjecture_v1.csv
"""
import sys, csv
import numpy as np

def primes_upto(P):
    s = np.ones(P + 1, bool); s[:2] = False
    for i in range(2, int(P ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]

def M(t):
    return t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8

def fit_c(xx, regs):
    th = np.array([r[0] for r in regs]); de = np.array([r[1] @ r[1] for r in regs])
    nu = np.array([xx @ r[1] for r in regs]); r = nu / de
    c = np.sum(de * th ** 2 * (1 - r)) / np.sum(de * th ** 4)
    se = np.sqrt(xx.var() / np.sum(de * th ** 4))
    return c, se

def synthetic(A, J=60, K=60000, dt=0.01, seed=7):
    rng = np.random.default_rng(seed)
    th = rng.uniform(0.03, 0.47, J); l = 2 * np.pi * th; ph = rng.uniform(0, 2 * np.pi, J)
    u = np.arange(-3, K + 3, dt); Nt = np.zeros_like(u)
    for l_, p_ in zip(l, ph): Nt += A * np.sin(l_ * u + p_)
    kk = np.arange(0, K); xk = -3 + dt * np.searchsorted(np.sort(u + Nt), kk) - kk
    regs = [(t_, -A * np.sin(l_ * kk + p_)) for t_, l_, p_ in zip(th, l, ph)]
    c, se = fit_c(xk, regs)
    return c, se, xk.var()

def truncated(g, tau, k0, k1, theta_c, offsets, seed=1, dt=0.004):
    rng = np.random.default_rng(seed)
    Tk = tau[k0:k1]; Tm = np.exp(np.mean(np.log(Tk)))
    Y = (Tm / (2 * np.pi)) ** theta_c; LH = np.log(Tm / (2 * np.pi))
    a = tau[k0] - 3.0; b = tau[k1 - 1] + 3.0; t = np.arange(a, b, dt)
    S = np.zeros_like(t); regs = []
    for p in primes_upto(int(Y)):
        lp = np.log(p); ph = rng.uniform(0, 2 * np.pi) if offsets else 0.0
        m = 1; fk = np.zeros_like(Tk)
        while p ** m <= Y:
            S += np.sin(m * (lp * t + ph)) / (m * p ** (m / 2))
            fk += np.sin(m * (lp * Tk + ph)) / (m * p ** (m / 2)); m += 1
        regs.append((lp / LH, fk / np.pi))
    F = M(t) - S / np.pi
    lev = a + dt * np.searchsorted(np.sort(F), np.arange(k0, k1) + 1 - 0.5)
    xx = (lev - Tk) * np.log(Tk / (2 * np.pi)) / (2 * np.pi)
    c, se = fit_c(xx, regs)
    return c, se, xx.var(), Y

def true_zeros(g, tau, k0, k1, thmax=0.45):
    Tk = tau[k0:k1]; Tm = np.exp(np.mean(np.log(Tk))); LH = np.log(Tm / (2 * np.pi))
    xx = (g[k0:k1] - Tk) * np.log(Tk / (2 * np.pi)) / (2 * np.pi); regs = []
    for p in primes_upto(int(np.exp(thmax * LH))):
        lp = np.log(p); fk = np.zeros_like(Tk)
        for m in range(1, 7):
            a = 1.0 / (m * p ** (m / 2))
            if a < 1e-4 and m > 1: break
            fk += a * np.sin(m * lp * Tk)
        regs.append((lp / LH, fk / np.pi))
    c, se = fit_c(xx, regs)
    return c, se, xx.var()

if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '.'
    g = np.fromfile(d + '/zeross.bin', '<f8'); tau = np.fromfile(d + '/zLamb.bin', '<f8')
    rows = []
    print('1. Synthetic, independent random phases (unit density)')
    for A in (0.02, 0.04, 0.06):
        c, se, v = synthetic(A)
        q = c / (np.pi ** 2 * v); rows.append(('synthetic_random', A, '', q, se / (np.pi ** 2 * v), v))
        print(f'   A={A}: Var={v:.4f}  c/(pi^2 Var)={q:.2f}')
    k0, k1 = 100000, 140000
    print(f'2. Truncated zeta, k={k0}..{k1}, sublevel levels')
    for thc in (0.25, 0.30, 0.35, 0.40, 0.45, 0.50):
        c, se, v, Y = truncated(g, tau, k0, k1, thc, False)
        qa = c / (np.pi ** 2 * v); rows.append(('truncated_arithmetic', thc, int(Y), qa, se / (np.pi ** 2 * v), v))
        qr = []
        for sd in (1, 2):
            c2, se2, v2, _ = truncated(g, tau, k0, k1, thc, True, seed=sd)
            qr.append(c2 / (np.pi ** 2 * v2))
            rows.append(('truncated_random', thc, int(Y), qr[-1], se2 / (np.pi ** 2 * v2), v2))
        print(f'   theta_c={thc:.2f} Y={Y:.0f}: arithmetic {qa:.2f}+-{se/(np.pi**2*v):.2f}   random {qr[0]:.2f} {qr[1]:.2f}')
    c, se, v = true_zeros(g, tau, k0, k1)
    rows.append(('true_zeros', '', '', c / (np.pi ** 2 * v), se / (np.pi ** 2 * v), v))
    print(f'3. True zeros same window: c/(pi^2 Var)={c/(np.pi**2*v):.2f}+-{se/(np.pi**2*v):.2f}')
    with open('content_law_conjecture_v1.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['case', 'parameter', 'Y', 'c_over_pi2Var', 'se', 'Var_x'])
        w.writerows(rows)
