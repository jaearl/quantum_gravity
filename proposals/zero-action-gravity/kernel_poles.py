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
import sys
from pathlib import Path

import mpmath as mp

# Allow direct invocation by filename, including from outside the repository.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from qg.fields import STANDARD_MODEL, STANDARD_MODEL_NU_R, n1, n2
from qg.heat_kernel import KAPPA, SPECIES, form_factor, log_kernel

mp.mp.dps = 15


def weighted_mean(content, scalar, dirac, vector):
    return (content.scalars * scalar + 3 * content.weyl * dirac
            + 12 * content.vectors * vector) / n2(content)


def lowest_real_pole(content, g):
    weight = n1(content) - g
    if weight <= 0:
        return None

    def residual(q):
        kernel = weighted_mean(content, *(log_kernel(k, q) for k in SPECIES))
        return q * kernel - mp.mpf(10 * weight) / n2(content)

    grid = [mp.mpf(10) ** (-3 + 0.1 * i) for i in range(36)]
    for a, b in zip(grid, grid[1:]):
        if residual(a) * residual(b) < 0:
            return mp.sqrt(mp.findroot(residual, (a, b), solver="anderson"))
    return mp.inf


print("check F(0): ", [mp.nstr(form_factor(k, mp.mpf("1e-7")), 6) for k in SPECIES],
      "expect 1/120, -1/20, 1/10")
q = mp.mpf("1e-6")
labels = dict(zip(SPECIES, "swv"))
for k in SPECIES:
    print(f"kappa_{labels[k]} = {mp.nstr(log_kernel(k, q) - mp.log(1 / q), 7)}; "
          f"{mp.nstr(KAPPA[k], 7)} = closed form")
Lone = {labels[k]: log_kernel(k, mp.mpf(1)) for k in SPECIES}
print("L_i(1):", {k: mp.nstr(v, 5) for k, v in Lone.items()})
a_s, a_w, a_v = 10 - Lone["s"], 10 - 3 * Lone["w"], -40 - 12 * Lone["v"]
print(f"no pole below 1/l iff Ns({mp.nstr(a_s, 4)} - 60 xi) + {mp.nstr(a_w, 4)} Nw + ({mp.nstr(a_v, 4)}) Nv > 10 g")
sm = STANDARD_MODEL_NU_R
base = a_s * sm.scalars + a_w * sm.weyl + a_v * sm.vectors
for g in (0, 14, 20, 22, 46):
    print(f"g = {g}: fewest extra minimal scalars {int(mp.ceil((10 * g - base) / a_s))}, "
          f"or Weyl fermions {int(mp.ceil((10 * g - base) / a_w))}")
rows = [("Standard Model", STANDARD_MODEL, 0), ("SM + 3 nu_R", sm, 20),
        ("SM + 3 nu_R + 50 scalars", sm.plus(scalars=50), 20),
        ("SM + 3 nu_R + 100 scalars", sm.plus(scalars=100), 20),
        ("SM + 3 nu_R + 150 scalars", sm.plus(scalars=150), 46)]
for name, content, g in rows:
    weight = n1(content) - g
    kbar = weighted_mean(content, *(KAPPA[k] for k in SPECIES))
    p = lowest_real_pole(content, g)
    lP = mp.sqrt(weight / (12 * mp.pi)) if weight > 0 else None
    print(f"{name}, g = {g}: N1 - g = {weight:g}, N2 = {n2(content)}, c = {mp.nstr(mp.e ** (kbar / 2), 3)}, "
          f"l = {mp.nstr(lP, 3) if lP else '-'} l_P, lowest real pole Q l = {mp.nstr(p, 3) if p is not None else 'G < 0'}")
for g in (14, 20, 46):
    print(f"g = {g}: Higgs xi with no new field below {mp.nstr((base - 10 * g) / (60 * sm.scalars), 3)}")
print("max A for minimal content (all scalars): 10/c_s^2 =", mp.nstr(10 / mp.e ** KAPPA["scalar"], 3))
