"""
content_law_check_v1.py  (15 Dec 2026)

Test of the prime-phase content law rho(theta) ~ 1 - theta^2 on
  (a) zeta zeros: zeross.bin (gamma_k) and zLamb.bin (RvM points tau_k, M(tau_k)=k-1/2)
  (b) a chaotic quantum graph (complete graph, 6 vertices, Neumann conditions).

Definition used here (reconstruction; check against the definition in LawCasanya):
  x_k      = (gamma_k - tau_k) * log(tau_k/2pi)/(2pi)          displacement in mean spacings
  x^(p)_k  = (1/pi) sum_m sin(m tau_k log p)/(m p^{m/2})       first-order displacement of prime p
  rho(p)   = <x, x^(p)> / <x^(p), x^(p)>                       regression coefficient
  theta    = log p / log(T/2pi)                                 orbit length / Heisenberg length
  Bins pool primes with weights <x^(p),x^(p)>.
Graph: x^(n)_k = -Im Tr S(kbar_k)^n / (n pi), theta = n/(2B).

Usage:  python content_law_check_v1.py /path/to/LawCasanya/data
"""
import sys, itertools
import numpy as np

def zeta_part(datadir):
    g = np.fromfile(datadir + '/zeross.bin', '<f8')
    tau = np.fromfile(datadir + '/zLamb.bin', '<f8')

    def window(k0, k1, thmax=0.5):
        G = g[k0:k1]; Tk = tau[k0:k1]
        db = np.log(Tk / (2 * np.pi)) / (2 * np.pi); xx = (G - Tk) * db
        Tm = np.exp(np.mean(np.log(Tk))); LH = np.log(Tm / (2 * np.pi))
        P = int(np.exp(thmax * LH)) + 2
        s = np.ones(P + 1, bool); s[:2] = False
        for i in range(2, int(P ** .5) + 1):
            if s[i]: s[i * i::i] = False
        pr = np.nonzero(s)[0]
        nu, de, th = [], [], []
        for p in pr:
            lp = np.log(p); acc = np.zeros_like(Tk)
            for m in range(1, 7):
                a = 1.0 / (m * p ** (m / 2))
                if a < 1e-4 and m > 1: break
                acc += a * np.sin(m * lp * Tk)
            dp = acc / np.pi
            nu.append(xx @ dp); de.append(dp @ dp); th.append(lp / LH)
        nu, de, th = map(np.array, (nu, de, th))
        r = nu / de
        c = np.sum(de * th ** 2 * (1 - r)) / np.sum(de * th ** 4)
        se = np.sqrt(xx.var() / np.sum(de * th ** 4))
        return Tm, xx.var(), c, se

    print('ZETA: fit rho = 1 - c theta^2 for theta < 1/2')
    for k0, k1 in [(2000, 12000), (20000, 60000), (80000, 120000),
                   (400000, 480000), (1900000, len(g))]:
        Tm, v, c, se = window(k0, k1)
        print(f'T={Tm:.3g}  var(x)={v:.4f}  c={c:.3f}+-{se:.3f}  pi^2 var(x)={np.pi**2*v:.3f}')

def graph_part(V=6, kmax=3200.0, seed=12345):
    rng = np.random.default_rng(seed)
    edges = list(itertools.combinations(range(V), 2)); B = len(edges)
    Lb = rng.uniform(0.5, 1.5, B); Ltot = Lb.sum()
    dirb, dl = [], []
    for e, (u, v) in enumerate(edges):
        dirb += [(u, v), (v, u)]; dl += [Lb[e], Lb[e]]
    dl = np.array(dl); nb = 2 * B; deg = np.full(V, V - 1)
    Sig = np.zeros((nb, nb))
    for i, (v, w) in enumerate(dirb):
        for j, (u, vv) in enumerate(dirb):
            if vv == v: Sig[i, j] = 2 / deg[v] - (1.0 if w == u else 0.0)
    argSig = np.angle(np.linalg.slogdet(Sig)[0])

    def Zfun(k):
        k = np.atleast_1d(k)
        S = np.exp(1j * np.outer(k, dl))[:, :, None] * Sig[None]
        d = np.linalg.det(np.eye(nb)[None] - S)
        return np.real(d * np.exp(-0.5j * (2 * Ltot * k + argSig)))

    def roots_in(kk, zz):
        out = []
        for j in np.nonzero(np.sign(zz[:-1]) * np.sign(zz[1:]) < 0)[0]:
            a, b, fa = kk[j], kk[j + 1], zz[j]
            for _ in range(50):
                m = 0.5 * (a + b); fm = Zfun(m)[0]
                if np.sign(fm) == np.sign(fa): a, fa = m, fm
                else: b = m
            out.append(0.5 * (a + b))
        return out

    dk = (np.pi / Ltot) / 25
    ks = np.arange(0.5, kmax, dk)
    Zs = np.concatenate([Zfun(ks[i:i + 20000]) for i in range(0, len(ks), 20000)])
    lev = roots_in(ks, Zs)
    aZ = np.abs(Zs); sg = np.sign(Zs)   # near-degenerate pairs: |Z| minima without sign change
    cand = np.nonzero((sg[:-2] == sg[1:-1]) & (sg[1:-1] == sg[2:]) &
                      (aZ[1:-1] < aZ[:-2]) & (aZ[1:-1] < aZ[2:]))[0] + 1
    for i in cand:
        kk = np.linspace(ks[i - 1], ks[i + 1], 801)
        lev += roots_in(kk, Zfun(kk))
    lev = np.sort(np.array(lev)); n = np.arange(1, len(lev) + 1)
    c0 = np.mean(n - 0.5 - Ltot * lev / np.pi)
    lv, nn = lev[500:], n[500:]
    kbar = (nn - 0.5 - c0) * np.pi / Ltot
    x = (lv - kbar) * Ltot / np.pi
    ev = np.concatenate([np.linalg.eigvals(np.exp(1j * np.outer(kbar[i:i + 20000], dl))[:, :, None] * Sig[None])
                         for i in range(0, len(kbar), 20000)])
    print(f'GRAPH: B={B} levels={len(lev)} var(x)={x.var():.4f}')
    rows = []
    for m in range(2, 2 * B + 1):
        xp = -np.imag(np.sum(ev ** m, axis=1)) / (m * np.pi)
        rows.append((m, m / (2 * B), (x @ xp) / (xp @ xp), np.sqrt(x.var() / (xp @ xp))))
    rows = np.array(rows); w = 1 / rows[:, 3] ** 2; s = rows[:, 1] < 0.5
    c = np.sum(w[s] * rows[s, 1] ** 2 * (1 - rows[s, 2])) / np.sum(w[s] * rows[s, 1] ** 4)
    se = 1 / np.sqrt(np.sum(w[s] * rows[s, 1] ** 4))
    print(f'fit below Nyquist: c={c:.3f}+-{se:.3f}   pi^2 var(x)={np.pi**2*x.var():.3f}')
    for m, th, r, e in rows:
        print(f'n={int(m):2d} theta={th:.3f} rho={r:+.3f}+-{e:.3f}')

if __name__ == '__main__':
    zeta_part(sys.argv[1] if len(sys.argv) > 1 else '.')
    graph_part()
