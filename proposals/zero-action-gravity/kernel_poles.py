"""Numbers for proposals/zero-action-gravity/proposal.md, revision 3. Needs mpmath (pip install mpmath).

Units: hbar = c = 1, lengths in units of the cutoff l unless stated. q = Q^2 l^2, Q Euclidean momentum.

N1 = Ns(1 - 6 xi) + Nw - 4 Nv    matter's share of 1/G = (N1 - g)/(12 pi l^2)
N2 = Ns + 3 Nw + 12 Nv           weights of the induced Weyl-squared term
g  = the metric's own loop. Not computed for the proposal's rule; published benchmarks only:
     unimodular gravity 20 (cutoff on Delta_s, Eichhorn arXiv:1501.05848 Eq. 51) or 14 (cutoff on
     the bare Laplacian, sentence after Eq. 51); ordinary gravity 46 (type II) or 22 (type Ia),
     Dona-Eichhorn-Percacci arXiv:1311.2898 Eqs. 35, 46; 0 to leave it out.

Weyl-squared kernel per species (proper-time cutoff s >= l^2), from the non-local heat-kernel
form factors of Codello-Zanusso arXiv:1203.2034 Eqs. 5.1-5.3 as combined in attack codinhood-2:
    f(x) = int_0^1 exp(-x t(1-t)) dt = exp(-x/4) sqrt(pi/x) erfi(sqrt(x)/2)
    f_Ric = 1/(6x) + (f - 1)/x^2,  f_Om = -(f - 1)/(2x)
    scalar F = f_Ric/2,  Dirac F = 2 f_Ric - f_Om,  vector (with ghosts) F = f_Ric + f/4 - 2 f_Om
    L_i(q) = int_q^inf F_i(x)/(x F_i(0)) dx = ln(1/q) + kappa_i + O(q)
Real Euclidean poles of the spin-2 propagator: q L(q) = 10 (N1 - g)/N2, L the N2-weighted mean.
The N2-weighted q L(q) rises on (0, 1] for the mixtures in the table (a numerical scan, not a
theorem; it fails for the vector alone near q = 1), so for those there is no real pole below the
cutoff iff 10 (N1 - g)/N2 > L(1). Only real Euclidean poles are searched; complex poles are not.
"""
import mpmath as mp

mp.mp.dps = 15


def f(x):
    if abs(x) < 1e-8:
        return 1 - x / 6
    r = mp.sqrt(x)
    return mp.e ** (-x / 4) * mp.sqrt(mp.pi) / r * mp.erfi(r / 2)


def f_ric(x):
    return mp.mpf(1) / 60 - x / 840 if abs(x) < 1e-3 else 1 / (6 * x) + (f(x) - 1) / x ** 2


def f_om(x):
    return mp.mpf(1) / 12 - x / 120 if abs(x) < 1e-3 else -(f(x) - 1) / (2 * x)


F = {"s": lambda x: f_ric(x) / 2,
     "w": lambda x: 2 * f_ric(x) - f_om(x),      # per Dirac; a Weyl fermion is half, same shape
     "v": lambda x: f_ric(x) + f(x) / 4 - 2 * f_om(x)}
F0 = {"s": mp.mpf(1) / 120, "w": -mp.mpf(1) / 20, "v": mp.mpf(1) / 10}


def L1(k, q):
    return mp.quad(lambda t: F[k](q + t) / (q + t), [0, 1, 10, 100, 1e3, 1e4, mp.inf]) / F0[k]


def L(q, Ns, Nw, Nv):
    return (Ns * L1("s", q) + 3 * Nw * L1("w", q) + 12 * Nv * L1("v", q)) / (Ns + 3 * Nw + 12 * Nv)


def lowest_real_pole(Ns, Nw, Nv, g, xi=0):
    N1, N2 = Ns * (1 - 6 * xi) + Nw - 4 * Nv - g, Ns + 3 * Nw + 12 * Nv
    if N1 <= 0:
        return None
    h = lambda q: q * L(q, Ns, Nw, Nv) - mp.mpf(10 * N1) / N2
    grid = [mp.mpf(10) ** (-3 + 0.1 * i) for i in range(36)]      # q from 1e-3 to 3.2
    for a, b in zip(grid, grid[1:]):
        if h(a) * h(b) < 0:
            return mp.sqrt(mp.findroot(h, (a, b), solver="anderson"))  # Q l
    return mp.inf


print("check F(0): ", [mp.nstr(F[k](mp.mpf("1e-7")), 6) for k in "swv"], "expect 1/120, -1/20, 1/10")
q = mp.mpf("1e-6")
for k, exact in (("s", mp.mpf(46) / 15), ("w", mp.mpf(12) / 5), ("v", mp.mpf(16) / 15)):
    print(f"kappa_{k} = {mp.nstr(L1(k, q) - mp.log(1 / q), 7)}; {mp.nstr(exact - mp.euler, 7)} = closed form")
Lone = {k: L1(k, mp.mpf(1)) for k in "swv"}
print("L_i(1):", {k: mp.nstr(v, 5) for k, v in Lone.items()})
a_s, a_w, a_v = 10 - Lone["s"], 10 - 3 * Lone["w"], -40 - 12 * Lone["v"]
print(f"no pole below 1/l iff Ns({mp.nstr(a_s, 4)} - 60 xi) + {mp.nstr(a_w, 4)} Nw + ({mp.nstr(a_v, 4)}) Nv > 10 g")
base = a_s * 4 + a_w * 48 + a_v * 12                      # Standard Model + 3 right-handed neutrinos
for g in (0, 14, 20, 22, 46):
    print(f"g = {g}: fewest extra minimal scalars {int(mp.ceil((10 * g - base) / a_s))}, "
          f"or Weyl fermions {int(mp.ceil((10 * g - base) / a_w))}")
rows = [("Standard Model", 4, 45, 12, 0), ("SM + 3 nu_R", 4, 48, 12, 20),
        ("SM + 3 nu_R + 50 scalars", 54, 48, 12, 20), ("SM + 3 nu_R + 100 scalars", 104, 48, 12, 20),
        ("SM + 3 nu_R + 150 scalars", 154, 48, 12, 46)]
for name, Ns, Nw, Nv, g in rows:
    N1, N2 = Ns + Nw - 4 * Nv, Ns + 3 * Nw + 12 * Nv
    kbar = (Ns * mp.mpf(46) / 15 + 3 * Nw * mp.mpf(12) / 5 + 12 * Nv * mp.mpf(16) / 15) / N2 - mp.euler
    p = lowest_real_pole(Ns, Nw, Nv, g)
    lP = mp.sqrt((N1 - g) / (12 * mp.pi)) if N1 > g else None
    print(f"{name}, g = {g}: N1 - g = {N1 - g}, N2 = {N2}, c = {mp.nstr(mp.e ** (kbar / 2), 3)}, "
          f"l = {mp.nstr(lP, 3) if lP else '-'} l_P, lowest real pole Q l = {mp.nstr(p, 3) if p is not None else 'G < 0'}")
for g in (14, 20, 46):
    print(f"g = {g}: Higgs xi with no new field below {mp.nstr((4 * a_s + 48 * a_w + 12 * a_v - 10 * g) / 240, 3)}")
print("max A for minimal content (all scalars): 10/c_s^2 =", mp.nstr(10 / mp.e ** (mp.mpf(46) / 15 - mp.euler), 3))
