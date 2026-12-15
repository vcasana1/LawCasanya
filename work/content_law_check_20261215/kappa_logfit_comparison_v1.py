"""
kappa_logfit_comparison_v1.py  (16 Dec 2026)

Same-fit comparison of kappa in rho(theta) ~ exp(-kappa 2 pi^2 Var(x) theta^2):
kappa_q from 1 - c theta^2, kappa_log from -log rho = a theta^2 (rho > 0.1).
Synthetic independent random phases; zeta true zeros (k=100000..140000);
truncated zeta (theta_c = 0.45, 0.50) with arithmetic and with random prime phases.
Needs content_law_conjecture_v1.py in the same folder.
Usage: python kappa_logfit_comparison_v1.py /path/to/LawCasanya/data
"""
import sys, numpy as np
sys.path.insert(0, '.')
import content_law_conjecture_v1 as C

def kappa_fits(th, rho, de, v):
    th = np.asarray(th); rho = np.asarray(rho); de = np.asarray(de)
    se = np.sqrt(v / de); w = 1 / se ** 2
    c = np.sum(w * th ** 2 * (1 - rho)) / np.sum(w * th ** 4)
    ok = rho > 0.1; yl = -np.log(rho[ok]); wl = (rho[ok] / se[ok]) ** 2
    a = np.sum(wl * th[ok] ** 2 * yl) / np.sum(wl * th[ok] ** 4); sea = 1 / np.sqrt(np.sum(wl * th[ok] ** 4))
    return c / (2 * np.pi ** 2 * v), a / (2 * np.pi ** 2 * v), sea / (2 * np.pi ** 2 * v)

def synth_rows(A, J=60, K=60000, dt=0.01, seed=7):
    rng = np.random.default_rng(seed); th = rng.uniform(0.03, 0.47, J); l = 2 * np.pi * th; ph = rng.uniform(0, 2 * np.pi, J)
    u = np.arange(-3, K + 3, dt); Nt = np.zeros_like(u)
    for l_, p_ in zip(l, ph): Nt += A * np.sin(l_ * u + p_)
    kk = np.arange(0, K); xk = -3 + dt * np.searchsorted(np.sort(u + Nt), kk) - kk
    reg = [-A * np.sin(l_ * kk + p_) for l_, p_ in zip(l, ph)]
    return th, [(xk @ r) / (r @ r) for r in reg], [r @ r for r in reg], xk.var()

def zeta_rows(levels, Tk, thmax=0.45, Ymax=None, offsets=None):
    Tm = np.exp(np.mean(np.log(Tk))); LH = np.log(Tm / (2 * np.pi))
    xx = (levels - Tk) * np.log(Tk / (2 * np.pi)) / (2 * np.pi)
    P = int(np.exp(thmax * LH)) if Ymax is None else int(min(Ymax, np.exp(thmax * LH)))
    th, rho, de = [], [], []
    for p in C.primes_upto(P):
        lp = np.log(p); ph = 0.0 if offsets is None else offsets[p]; fk = np.zeros_like(Tk); m = 1
        while (Ymax is None and m <= 6 and 1 / (m * p ** (m / 2)) >= 1e-4) or (Ymax is not None and p ** m <= Ymax):
            fk += np.sin(m * (lp * Tk + ph)) / (m * p ** (m / 2)); m += 1
        fk /= np.pi; th.append(lp / LH); rho.append((xx @ fk) / (fk @ fk)); de.append(fk @ fk)
    return th, rho, de, xx.var()

if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '.'
    g = np.fromfile(d + '/zeross.bin', '<f8'); tau = np.fromfile(d + '/zLamb.bin', '<f8')
    print('class                           Var(x)  kappa_q  kappa_log')
    for A in (0.04, 0.06, 0.08):
        th, rho, de, v = synth_rows(A)
        kq, kl, kle = kappa_fits(th, rho, de, v)
        print(f'synthetic random A={A:<5}           {v:.4f}  {kq:.3f}    {kl:.3f}+-{kle:.3f}')
    k0, k1 = 100000, 140000; Tk = tau[k0:k1]
    th, rho, de, v = zeta_rows(g[k0:k1], Tk); kq, kl, kle = kappa_fits(th, rho, de, v)
    print(f'zeta true zeros                     {v:.4f}  {kq:.3f}    {kl:.3f}+-{kle:.3f}')
    def trunc_levels(thc, offs):
        Tm = np.exp(np.mean(np.log(Tk))); Y = (Tm / (2 * np.pi)) ** thc
        a = tau[k0] - 3.0; b = tau[k1 - 1] + 3.0; t = np.arange(a, b, 0.004); S = np.zeros_like(t)
        for p in C.primes_upto(int(Y)):
            lp = np.log(p); ph = offs.get(int(p), 0.0) if offs else 0.0; m = 1
            while p ** m <= Y: S += np.sin(m * (lp * t + ph)) / (m * p ** (m / 2)); m += 1
        F = C.M(t) - S / np.pi
        return a + 0.004 * np.searchsorted(np.sort(F), np.arange(k0, k1) + 1 - 0.5), Y
    for thc in (0.45, 0.5):
        lev, Y = trunc_levels(thc, None); th, rho, de, v = zeta_rows(lev, Tk, Ymax=Y); kq, kl, kle = kappa_fits(th, rho, de, v)
        print(f'zeta truncated arithmetic thc={thc:<4} {v:.4f}  {kq:.3f}    {kl:.3f}+-{kle:.3f}')
        rng = np.random.default_rng(1); offs = {int(p): rng.uniform(0, 2 * np.pi) for p in C.primes_upto(int(Y))}
        lev, Y = trunc_levels(thc, offs); th, rho, de, v = zeta_rows(lev, Tk, Ymax=Y, offsets=offs); kq, kl, kle = kappa_fits(th, rho, de, v)
        print(f'zeta truncated random thc={thc:<4}     {v:.4f}  {kq:.3f}    {kl:.3f}+-{kle:.3f}')
