"""
mirror_law_v1.py  (16 Dec 2026)

Mirror law for the content of prime phases in the displacements of zeta zeros.

Notation (spacing units): x_k = (gamma_k - tau_k) * log(tau_k/2pi)/2pi, M(tau_k) = k - 1/2,
theta = log p / L, L = log(T/2pi), g_p = (1/pi) sum_m sin(m t log p)/(m p^{m/2}),
rho(p) = <x, g_p(tau)> / <g_p(tau), g_p(tau)>, w_n = Lambda(n)/log n.

Steps reproduced here (all k < 1 400 737; gamma_k only to evaluate):
 1. Stationary-phase lemma on the RvM points: for an integer n with 2 pi n inside the window,
        sum_k cos(tau_k log n) / dbar(tau_k)  ~  -2 pi sqrt(n)      (phase e^{2 pi i n} = 1).
 2. Lagrange-order decomposition of the content in the truncated model F = M - G,
    G = sum_{n<=Y} w_n n^{-1/2} sin(t log n)/pi, Y = (T/2pi)^{1/2}: x = sum_r (1/r!) D^{r-1}[G^r].
    Second-order aliasing formula
        Delta2(p) = (1/(4 pi^2 D_p)) sum_{a,b<=Y, 2 pi a b p in window} w_a w_b log(ab),  D_p = <g_p,g_p>.
 3. Mirror law (all orders resummed):
        rho(p) ~ rho_direct(theta) + < f_lambda(n)/lambda >_{n in [T1/2pi p, T2/2pi p]} * exp(-2 pi^2 Var(x) (1-theta)^2),
    f_lambda(n) = coefficient of exp(lambda * sum_{q<=Y} w_q q^{-s}) (i.e. of zeta_Y(s)^lambda), lambda = log n / L,
    Y = (T/2pi)^{1/2} (Riemann-Siegel cutoff); rho_direct = exp(-2 pi^2 Var(x) theta^2) for true zeros,
    the measured random-phase content for the truncated model.
 4. Effective kappa versus height (log fit of rho = exp(-kappa 2 pi^2 Var theta^2)), measured and model.

Usage: python mirror_law_v1.py /path/to/LawCasanya/data
"""
import sys
import numpy as np


def primes_upto(P):
    s = np.ones(P + 1, bool); s[:2] = False
    for i in range(2, int(P ** .5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]


def M(t):
    return t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8


def dlam_coeffs(Nmax, lam, Ycut=None):
    """coefficients of exp(lam * P(s)), P = sum_{q prime power (<= Ycut)} w_q q^{-s};
    recursion  log(n) f(n) = lam * sum_{q | n} Lambda(q) f(n/q)."""
    Lam = np.zeros(Nmax + 1)
    for p in primes_upto(Nmax):
        q = p
        while q <= Nmax:
            if Ycut is None or q <= Ycut: Lam[q] = np.log(p)
            q *= p
    qs = np.nonzero(Lam)[0]
    f = np.zeros(Nmax + 1); f[1] = 1.0; acc = np.zeros(Nmax + 1)
    for n in range(1, Nmax + 1):
        if n > 1: f[n] = lam * acc[n] / np.log(n)
        if f[n] != 0:
            for q in qs:
                m = n * q
                if m > Nmax: break
                acc[m] += Lam[q] * f[n]
    return f


def regvec_true(p, Tk):
    fk = np.zeros_like(Tk)
    for m in range(1, 7):
        a = 1.0 / (m * p ** (m / 2))
        if a < 1e-4 and m > 1: break
        fk += a * np.sin(m * np.log(p) * Tk)
    return fk / np.pi


def kap_log(th, rho, se, v):
    ok = rho > 0.1; yl = -np.log(rho[ok]); wl = (rho[ok] / se[ok]) ** 2
    return np.sum(wl * th[ok] ** 2 * yl) / np.sum(wl * th[ok] ** 4) / (2 * np.pi ** 2 * v)


def true_zeros_mirror(g, tau, k0, k1, thmax=0.45):
    Tk = tau[k0:k1]; T1, T2 = Tk[0], Tk[-1]; Tm = np.exp(np.mean(np.log(Tk))); L = np.log(Tm / (2 * np.pi))
    x = (g[k0:k1] - Tk) * np.log(Tk / (2 * np.pi)) / (2 * np.pi); v = x.var()
    Ycut = (Tm / (2 * np.pi)) ** 0.5; Nmax = int(T2 / (2 * np.pi * 2)) + 2; cache = {}; rows = []
    for p in primes_upto(int(np.exp(thmax * L))):
        th = np.log(p) / L; fk = regvec_true(p, Tk); d = fk @ fk
        rho = (x @ fk) / d; se = np.sqrt(v / d)
        lo, hi = T1 / (2 * np.pi * p), T2 / (2 * np.pi * p); lam = round(np.log(np.sqrt(lo * hi)) / L, 2)
        if lam not in cache: cache[lam] = dlam_coeffs(Nmax, lam, Ycut)
        ns = np.arange(int(np.ceil(lo)), int(hi) + 1)
        mirror = np.mean(cache[lam][ns]) / lam * np.exp(-2 * np.pi ** 2 * v * (1 - th) ** 2)
        direct = np.exp(-2 * np.pi ** 2 * v * th ** 2)
        rows.append((p, th, rho, se, direct, mirror, direct + mirror))
    return np.array(rows), Tm, L, v


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else '.'
    g = np.fromfile(d + '/zeross.bin', '<f8'); tau = np.fromfile(d + '/zLamb.bin', '<f8')
    k0, k1 = 100000, 140000; Tk = tau[k0:k1]; T1, T2 = Tk[0], Tk[-1]
    dbar = np.log(Tk / (2 * np.pi)) / (2 * np.pi)

    print('1. Stationary-phase lemma on RvM points, k=100000..140000')
    for n in (int(T1 / (2 * np.pi)) + 500, int((T1 + T2) / (4 * np.pi))):
        s = np.sum(np.cos(Tk * np.log(n)) / dbar)
        print(f'   n={n}: sum = {s:.2f}   -2 pi sqrt(n) = {-2*np.pi*np.sqrt(n):.2f}')
    nn = int((T1 + T2) / (4 * np.pi)) + 0.37
    print(f'   non-integer n={nn}: sum = {np.sum(np.cos(Tk*np.log(nn))/dbar):.2f}, '
          f'predicted -2 pi sqrt(n) cos(2 pi n) = {-2*np.pi*np.sqrt(nn)*np.cos(2*np.pi*nn):.2f}')

    print('2. Lagrange orders and second-order aliasing (truncated, Y=(T/2pi)^1/2)')
    Tm = np.exp(np.mean(np.log(Tk))); LH = np.log(Tm / (2 * np.pi)); Y = (Tm / (2 * np.pi)) ** 0.5
    pr = primes_upto(int(Y)); terms = []
    for p in pr:
        m = 1
        while p ** m <= Y: terms.append((p ** m, p, m)); m += 1
    rng = np.random.default_rng(1); offR = {int(p): rng.uniform(0, 2 * np.pi) for p in pr}

    def build(offs):
        G = np.zeros_like(Tk); Gt = np.zeros_like(Tk); Gtt = np.zeros_like(Tk)
        for n, p, m in terms:
            c = 1 / (np.pi * m * np.sqrt(n)); ph = Tk * np.log(n) + m * offs.get(int(p), 0.0); ln = np.log(n)
            G += c * np.sin(ph); Gt += c * ln * np.cos(ph); Gtt -= c * ln * ln * np.sin(ph)
        return G, Gt, Gtt

    def regvec(p, offs):
        fk = np.zeros_like(Tk); m = 1
        while p ** m <= Y:
            fk += np.sin(m * (Tk * np.log(p) + offs.get(int(p), 0.0))) / (m * p ** (m / 2)); m += 1
        return fk / np.pi

    dec = {}
    for name, offs in (('arith', {}), ('random', offR)):
        G, Gt, Gtt = build(offs)
        x1 = G; x2 = G * Gt / dbar; x3 = (6 * G * Gt ** 2 + 3 * G ** 2 * Gtt) / (6 * dbar ** 2)
        dec[name] = np.array([(np.log(p) / LH, *[(xr @ regvec(p, offs)) / (regvec(p, offs) @ regvec(p, offs)) for xr in (x1, x2, x3)],
                               regvec(p, offs) @ regvec(p, offs)) for p in pr])
    nl = np.array([n for n, _, _ in terms]); wl = np.array([1.0 / m for _, _, m in terms])
    A2 = []
    for i, p in enumerate(pr):
        lo, hi = T1 / (2 * np.pi * p), T2 / (2 * np.pi * p)
        prod = np.outer(nl, nl); W = np.outer(wl, wl); mk = (prod > lo) & (prod < hi)
        A2.append(np.sum(W[mk] * np.log(prod[mk])) / (4 * np.pi ** 2) / dec['arith'][i, 4])
    A2 = np.array(A2)
    print(f'   r=2 arithmetic vs analytic Delta2: corr={np.corrcoef(dec["arith"][:,2],A2)[0,1]:.4f}  '
          f'mean ratio={np.mean(dec["arith"][:,2])/np.mean(A2):.3f};  r=2 random mean={np.mean(dec["random"][:,2]):+.4f}')

    print('3. Mirror law, truncated model (no fitted parameter)')
    def trunc_levels(offs):
        a = tau[k0] - 3.0; b = tau[k1 - 1] + 3.0; t = np.arange(a, b, 0.004); S = np.zeros_like(t)
        for n, p, m in terms: S += np.sin(m * (np.log(p) * t + offs.get(int(p), 0.0))) / (m * p ** (m / 2))
        F = M(t) - S / np.pi
        return a + 0.004 * np.searchsorted(np.sort(F), np.arange(k0, k1) + 1 - 0.5)
    xA = (trunc_levels({}) - Tk) * dbar; xR = (trunc_levels(offR) - Tk) * dbar; vA = xA.var()
    Nmax = int(T2 / (2 * np.pi * 2)) + 2; cache = {}; out = []
    for p in pr:
        th = np.log(p) / LH; fA = regvec(p, {}); fR = regvec(p, offR)
        rA = (xA @ fA) / (fA @ fA); rR = (xR @ fR) / (fR @ fR)
        lo, hi = T1 / (2 * np.pi * p), T2 / (2 * np.pi * p); lam = round(np.log(np.sqrt(lo * hi)) / LH, 2)
        if lam not in cache: cache[lam] = dlam_coeffs(Nmax, lam, Y)
        ns = np.arange(int(np.ceil(lo)), int(hi) + 1)
        mp = np.mean(cache[lam][ns]) / lam * np.exp(-2 * np.pi ** 2 * vA * (1 - th) ** 2)
        out.append((rA, rR, rR + mp))
    out = np.array(out)
    print(f'   rms(arith - (random + mirror)) = {np.sqrt(np.mean((out[:,0]-out[:,2])**2)):.4f}   '
          f'rms(arith - random) = {np.sqrt(np.mean((out[:,0]-out[:,1])**2)):.4f}')

    print('4. True zeros: mirror law with Riemann-Siegel cutoff, effective kappa versus height')
    print('   T          L      Var(x)   wrms(true-direct)  wrms(true-(direct+mirror))  kappa_meas  kappa_model')
    res = []
    for (a_, b_) in [(3000, 13000), (10000, 30000), (30000, 60000), (100000, 140000),
                     (300000, 340000), (1000000, 1040000), (1300000, 1400000)]:
        R, Tm_, L_, v = true_zeros_mirror(g, tau, a_, b_)
        w = 1 / R[:, 3] ** 2
        rd = np.sqrt(np.sum(w * (R[:, 2] - R[:, 4]) ** 2) / w.sum()); rm = np.sqrt(np.sum(w * (R[:, 2] - R[:, 6]) ** 2) / w.sum())
        km = kap_log(R[:, 1], R[:, 2], R[:, 3], v); kmod = kap_log(R[:, 1], R[:, 6], R[:, 3], v)
        res.append((Tm_, L_, v, rd, rm, km, kmod))
        print(f'   {Tm_:9.3g}  {L_:5.2f}  {v:.4f}   {rd:.4f}             {rm:.4f}                      {km:.3f}       {kmod:.3f}')
        np.savetxt(f'mirror_true_rows_k{a_}.csv', R, delimiter=',',
                   header='p,theta,rho_true,se,direct,mirror,direct_plus_mirror', comments='')
    res = np.array(res)
    np.savetxt('kappa_vs_height_v1.csv', res, delimiter=',',
               header='T,L,Var_x,wrms_true_minus_direct,wrms_true_minus_model,kappa_measured,kappa_model', comments='')
    s1 = np.polyfit(np.log(res[:, 1]), np.log(1 - res[:, 5]), 1)[0]
    s2 = np.polyfit(np.log(res[:, 1]), np.log(1 - res[:, 6]), 1)[0]
    print(f'   fit 1 - kappa_measured ~ L^{s1:.2f};   1 - kappa_model ~ L^{s2:.2f}')
