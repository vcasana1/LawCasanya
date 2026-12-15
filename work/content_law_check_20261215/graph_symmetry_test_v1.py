"""
graph_symmetry_test_v1.py  (16 Dec 2026)

Does the halving kappa = 1/2 in the content law
    rho(theta) ~ 1 - kappa * 2 pi^2 Var(x) theta^2
depend on level correlations (form factor) or only on the self-inversive
duality of the secular determinant det(I - S(k)), S unitary?

Three quantum graphs with 15 bonds, same lengths, all with unitary S(k):
  GOE     : complete graph, 6 vertices, Neumann conditions (time-reversal invariant)
  GUE     : same graph with random magnetic fluxes A_b on the bonds (time reversal broken)
  Poisson : the 15 bonds decoupled, Dirichlet ends (union of independent ladders)
Content of the orbits with n steps: regression of x_k (displacement from the Weyl
lattice, in mean spacings) on -Im Tr S(kbar_k)^n/(n pi); theta = n/(2B).
kappa_q: from 1 - c theta^2 (theta <= 1/2); kappa_log: from -log rho = a theta^2 (rho > 0.1).
<r>: mean ratio of consecutive spacings (Poisson 0.386, GOE 0.536, GUE 0.603).
"""
import numpy as np, itertools, csv


def graph(V=6, seed=12345, flux=False, decoupled=False):
    rng = np.random.default_rng(seed)
    edges = list(itertools.combinations(range(V), 2)); B = len(edges)
    Lb = rng.uniform(0.5, 1.5, B); Ltot = Lb.sum()
    A = rng.uniform(0, 2 * np.pi, B) if flux else np.zeros(B)
    dirb, dl, dA = [], [], []
    for e, (u, v) in enumerate(edges):
        dirb += [(u, v), (v, u)]; dl += [Lb[e], Lb[e]]; dA += [A[e], -A[e]]
    dl = np.array(dl); dA = np.array(dA); nb = 2 * B
    Sig = np.zeros((nb, nb))
    for i, (v, w) in enumerate(dirb):
        for j, (u, vv) in enumerate(dirb):
            if decoupled:
                if (v, w) == (vv, u): Sig[i, j] = -1.0
            elif vv == v:
                Sig[i, j] = 2 / (V - 1) - (1.0 if w == u else 0.0)
    return B, Lb, Ltot, dl, dA, Sig


def levels_rootfinding(Ltot, dl, dA, Sig, kmax):
    nb = len(dl); argSig = np.angle(np.linalg.slogdet(Sig)[0])

    def Z(k):
        k = np.atleast_1d(k)
        S = np.exp(1j * (np.outer(k, dl) + dA[None]))[:, :, None] * Sig[None]
        d = np.linalg.det(np.eye(nb)[None] - S)
        return np.real(d * np.exp(-0.5j * (2 * Ltot * k + argSig)))

    def roots(kk, zz):
        out = []
        for j in np.nonzero(np.sign(zz[:-1]) * np.sign(zz[1:]) < 0)[0]:
            a, b, fa = kk[j], kk[j + 1], zz[j]
            for _ in range(50):
                m = 0.5 * (a + b); fm = Z(m)[0]
                if np.sign(fm) == np.sign(fa): a, fa = m, fm
                else: b = m
            out.append(0.5 * (a + b))
        return out

    dk = (np.pi / Ltot) / 25; ks = np.arange(0.5, kmax, dk)
    Zs = np.concatenate([Z(ks[i:i + 20000]) for i in range(0, len(ks), 20000)])
    lev = roots(ks, Zs)
    aZ = np.abs(Zs); sg = np.sign(Zs)   # near-degenerate pairs: |Z| minima without a sign change
    cand = np.nonzero((sg[:-2] == sg[1:-1]) & (sg[1:-1] == sg[2:]) & (aZ[1:-1] < aZ[:-2]) & (aZ[1:-1] < aZ[2:]))[0] + 1
    for i in cand:
        kk = np.linspace(ks[i - 1], ks[i + 1], 801); lev += roots(kk, Z(kk))
    return np.sort(np.array(lev))


def content(name, B, Ltot, dl, dA, Sig, lev, skip=500):
    n = np.arange(1, len(lev) + 1)
    c0 = np.mean(n - 0.5 - Ltot * lev / np.pi)
    lv, nn = lev[skip:], n[skip:]
    kbar = (nn - 0.5 - c0) * np.pi / Ltot
    x = (lv - kbar) * Ltot / np.pi
    ev = np.concatenate([np.linalg.eigvals(np.exp(1j * (np.outer(kbar[i:i + 20000], dl) + dA[None]))[:, :, None] * Sig[None])
                         for i in range(0, len(kbar), 20000)])
    s = np.diff(lv); r = np.minimum(s[:-1], s[1:]) / np.maximum(s[:-1], s[1:])
    rows = []
    for m in range(2, B + 1):                       # theta = m/(2B) <= 1/2
        xp = -np.imag(np.sum(ev ** m, axis=1)) / (m * np.pi)
        den = xp @ xp
        if den < 1e-8 * len(xp): continue           # Poisson: odd m carry no orbits
        rows.append((m, m / (2 * B), (x @ xp) / den, np.sqrt(x.var() / den)))
    R = np.array(rows); v = x.var()
    w = 1 / R[:, 3] ** 2
    c = np.sum(w * R[:, 1] ** 2 * (1 - R[:, 2])) / np.sum(w * R[:, 1] ** 4)
    sec = 1 / np.sqrt(np.sum(w * R[:, 1] ** 4))
    ok = R[:, 2] > 0.1
    yl = -np.log(R[ok, 2]); wl = (R[ok, 2] / R[ok, 3]) ** 2
    a = np.sum(wl * R[ok, 1] ** 2 * yl) / np.sum(wl * R[ok, 1] ** 4)
    sea = 1 / np.sqrt(np.sum(wl * R[ok, 1] ** 4))
    kq, kqe = c / (2 * np.pi ** 2 * v), sec / (2 * np.pi ** 2 * v)
    kl, kle = a / (2 * np.pi ** 2 * v), sea / (2 * np.pi ** 2 * v)
    print(f'{name:8s} levels={len(lev)}  <r>={r.mean():.3f}  Var(x)={v:.4f}  '
          f'kappa_q={kq:.3f}+-{kqe:.3f}  kappa_log={kl:.3f}+-{kle:.3f}')
    for m, th, rho, se in R:
        print(f'          n={int(m):2d} theta={th:.3f} rho={rho:+.3f}+-{se:.3f}')
    return [(name, int(m), th, rho, se, v, r.mean(), kq, kqe, kl, kle) for m, th, rho, se in R]


if __name__ == '__main__':
    kmax = 3200.0; out = []
    B, Lb, Ltot, dl, dA, Sig = graph()
    out += content('GOE', B, Ltot, dl, dA, Sig, levels_rootfinding(Ltot, dl, dA, Sig, kmax))
    B, Lb, Ltot, dl, dA, Sig = graph(flux=True)
    out += content('GUE', B, Ltot, dl, dA, Sig, levels_rootfinding(Ltot, dl, dA, Sig, kmax))
    B, Lb, Ltot, dl, dA, Sig = graph(decoupled=True)
    lev = np.sort(np.concatenate([np.arange(1, int(kmax * L / np.pi) + 1) * np.pi / L for L in Lb]))
    lev = lev[lev > 0.5]
    out += content('Poisson', B, Ltot, dl, dA, Sig, lev)
    with open('graph_symmetry_test_v1.csv', 'w', newline='') as f:
        wr = csv.writer(f)
        wr.writerow(['class', 'n_steps', 'theta', 'rho', 'se', 'Var_x', 'mean_r',
                     'kappa_q', 'kappa_q_se', 'kappa_log', 'kappa_log_se'])
        wr.writerows(out)
