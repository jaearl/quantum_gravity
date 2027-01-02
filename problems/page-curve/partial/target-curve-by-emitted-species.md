# Page's β and γ recomputed from the barrier transmission, and the target curve for other emitted species

- kind: step
- status: speculative
- by: codinhood

## Claim
`partial/page-2013-target-curve.md` takes its two inputs, β = 1.4847 and γ = 8895, from Page and says they are "not recomputed in [1] or here". I recomputed them from scratch: the transmission probabilities of the Schwarzschild barrier for spins 0, 1/2, 1 and 2, then the energy and entropy carried off by each helicity state. The results agree with every number Page prints, to the digits printed or within 0.02%: β = 1.6391, 1.5003, 1.3482 for spins 1/2, 1, 2 (Page: 1.6391, 1.5003, 1.3481), α = 3.7471 × 10⁻⁵ and γ = 8896 for photons and gravitons (Page: 3.7474 × 10⁻⁵, 8895), β = 1.4848 for that pair (1.4847), and 1.6233 for Page's 1976 mix with eight light fermion states (1.6233). So the target curve's inputs are reproduced independently.

With the per-state numbers in hand the target can be stated for other emitted contents. The Page time moves from 0.538 of the lifetime (photons and gravitons) to 0.510 when all Standard Model states are light, and the entropy at the turn-over from 0.598 to 0.621 of the initial entropy. The spread is small because β lies between 1.35 and 1.85 for every spin; the lifetime constant γ changes by a factor of over a hundred. A scalar, which Page's quoted list does not include, has β = 1.8545 (computed here; I have no published value to compare).

## Derived in the sources
- **The emission constants.** [1, Eq. 1]: photons and gravitons give $\alpha\equiv-M^{2}\frac{dM}{dt}\approx 0.000\,037\,474.$ [1, Eq. 5] has γ ≡ 1/(3α) ≈ 8895.
- **Entropy rates.** [1, introduction, before Eq. 2]: "the rate of entropy emission in photons is approximately $0.001\,268\,4/M$ and in gravitons is about $0.000\,130\,0/M$".
- **β by spin**, which [1] quotes from Page's 1976 paper: "$s=1$ particles increase it by a factor of 1.5003, $s=2$ particles by 1.3481", with 1.6391 for spin 1/2, and for the 1976 set of light species the mix "gives 1.6233 times as much entropy in radiation as the entropy decrease of the hole".
- **Why β > 1.** [1], same quotation: "There is still some entropy produced by the partial scattering off the gravitational potential barrier surrounding the hole".
- **When a massive species can be dropped.** [1, introduction, before Eq. 1]: "one can neglect the radiation from a black hole into particles of mass $m$ if (using Planck units) $8\pi<m/T=8\pi mM$".

## Computed here
Method (units 2M = 1; my own script, reproduced below). For each spin s and angular momentum the radial equation is ψ″ + (ω² − V)ψ = 0 in the tortoise coordinate, with V = f[l(l+1)/r² + (1 − s²)/r³] for s = 0, 1, 2 (f = 1 − 1/r) and V = W² + dW/dr\*, W = κ√f/r, κ = j + 1/2, for s = 1/2. Starting from a purely ingoing wave at the horizon, the transmission Γ(ω) is read off far away. Per helicity state, with x = ω/T = 4πω and n = Γ/(eˣ ∓ 1):

- power = Σ (2l+1) ∫ ω n dω/2π;
- entropy rate = Σ (2l+1) ∫ [(1+n)ln(1+n) − n ln n] dω/2π for bosons, [−n ln n − (1−n)ln(1−n)] for fermions;
- β = entropy rate / (power/T).

| Spin | Power per helicity state, × M² | β | Share of the lowest partial wave |
|---|---|---|---|
| 0 | 7.4393 × 10⁻⁵ | 1.8545 | 0.901 |
| 1/2 | 4.0920 × 10⁻⁵ | 1.6391 | 0.963 |
| 1 | 1.6817 × 10⁻⁵ | 1.5003 | 0.980 |
| 2 | 1.9183 × 10⁻⁶ | 1.3482 | 0.991 |

Against [1]: photon entropy rate 1.5003 × 8π × 2 × 1.6817 × 10⁻⁵ = 1.2683 × 10⁻³ (printed 1.2684 × 10⁻³); graviton 1.3000 × 10⁻⁴ (printed 1.300 × 10⁻⁴).

The target curve by content (formulas of [1, Eqs. 8–11] as in `page-2013-target-curve.md`: entropy fraction β/(1+β), mass fraction its square root, time fraction 1 − (β/(1+β))^{3/2}):

| Emitted states (spin 0, 1/2, 1, 2) | γ | β | S at turn-over / S₀ | M at turn-over / M₀ | Page time / lifetime |
|---|---|---|---|---|---|
| Graviton only (0, 0, 0, 2) | 86,880 | 1.3482 | 0.5741 | 0.7577 | 0.5650 |
| Photon and graviton (0, 0, 2, 2), Page's case | 8,896 | 1.4848 | 0.5975 | 0.7730 | 0.5381 |
| The same plus one massless neutrino species (0, 2, 2, 2) | 2,794 | 1.5906 | 0.6140 | 0.7836 | 0.5189 |
| The same plus three (0, 6, 2, 2) | 1,178 | 1.6187 | 0.6181 | 0.7862 | 0.5140 |
| Page's 1976 mix (0, 8, 2, 2) | 914 | 1.6233 | 0.6188 | 0.7866 | 0.5132 |
| Standard Model states and graviton, all light (4, 90, 24, 2) | 76.0 | 1.6407 | 0.6213 | 0.7882 | 0.5103 |
| One real scalar only (1, 0, 0, 0) | 4,481 | 1.8545 | 0.6497 | 0.8060 | 0.4763 |

- **Range.** For any mix of these spins β lies between 1.3482 and 1.8545, so the Page time lies between 0.476 and 0.565 of the lifetime and the turn-over entropy between 0.574 and 0.650 of the initial entropy.
- **Which row applies to a large hole.** The turn-over happens at M = 0.77 M₀, so the content that matters is the one emitted while the hole is within a quarter of its initial mass. With [1]'s criterion, a species of mass 0.05 eV (an illustrative neutrino mass, my assumption) is negligible for M above 2.7 × 10⁻⁹ solar masses. For any hole heavier than that, and with no lighter species, Page's row stands. If the lightest neutrino is massless the third row applies instead, however large the hole: Page time 0.519, not 0.538.
- **Fermions dominate once present.** One neutrino species carries 69% of the power; in the Standard Model row fermions carry 84%.

```check
from math import pi
P = {0: 7.4393e-5, 0.5: 4.0920e-5, 1: 1.6817e-5, 2: 1.9183e-6}     # from the script below: power per helicity state, in 1/M^2
B = {0: 1.8545, 0.5: 1.6391, 1: 1.5003, 2: 1.3482}                 # from the script below
def row(n0, nh, n1, n2):
    al = n0 * P[0] + nh * P[0.5] + n1 * P[1] + n2 * P[2]
    be = (n0 * P[0] * B[0] + nh * P[0.5] * B[0.5] + n1 * P[1] * B[1] + n2 * P[2] * B[2]) / al
    q = be / (1 + be)
    return al, 1 / (3 * al), be, q, q**0.5, 1 - q**1.5
# against Page's printed values
near(B[0.5], 1.6391, rel=1e-4); near(B[1], 1.5003, rel=1e-4); near(B[2], 1.3481, rel=2e-4)
al, ga, be, q, m, t = row(0, 0, 2, 2)
near(al, 3.7474e-5, rel=2e-4); near(ga, 8895, rel=2e-4); near(be, 1.4847, rel=2e-4); near(t, 0.5381, rel=2e-4); near(q, 0.59754, rel=2e-4)
near(B[1] * 8 * pi * 2 * P[1], 1.2684e-3, rel=3e-4); near(B[2] * 8 * pi * 2 * P[2], 1.300e-4, rel=5e-4)
near(row(0, 8, 2, 2)[2], 1.6233, rel=1e-4)                          # Page's 1976 mix: 4 neutrino + 4 electron states
# the table
for cont, g_, b_, q_, m_, t_ in (((0, 0, 0, 2), 86880, 1.3482, 0.5741, 0.7577, 0.5650), ((0, 2, 2, 2), 2794, 1.5906, 0.6140, 0.7836, 0.5189),
                                 ((0, 6, 2, 2), 1178, 1.6187, 0.6181, 0.7862, 0.5140), ((0, 8, 2, 2), 914, 1.6233, 0.6188, 0.7866, 0.5132),
                                 ((4, 90, 24, 2), 76.0, 1.6407, 0.6213, 0.7882, 0.5103), ((1, 0, 0, 0), 4481, 1.8545, 0.6497, 0.8060, 0.4763)):
    al, ga, be, q, m, t = row(*cont)
    near(ga, g_, rel=1e-3); near(be, b_, rel=1e-4); near(q, q_, rel=2e-4); near(m, m_, rel=2e-4); near(t, t_, rel=2e-4)
near(2 * P[0.5] / row(0, 2, 2, 2)[0], 0.686, rel=2e-3); near(90 * P[0.5] / row(4, 90, 24, 2)[0], 0.839, rel=2e-3)
near(8896 / 76.0, 117, rel=0.01)
# Hawking temperature of a solar mass in eV, and the mass above which a 0.05 eV species is negligible (m > 8 pi T)
hbar, c, G, kB, Msun, eV = 1.0546e-34, 2.998e8, 6.674e-11, 1.381e-23, 1.989e30, 1.602e-19
T_eV = hbar * c**3 / (8 * pi * G * Msun) / eV
near(T_eV, 5.32e-12, rel=0.01); near(8 * pi * T_eV / 0.05, 2.7e-9, rel=0.02)
```

## How the per-state numbers were obtained
Two scripts of mine, not project code (numpy only; about four minutes). The first solves the radial equation by fourth-order Runge–Kutta in the tortoise coordinate from r\* = −20 to 1500 with step 0.02, for 340 frequencies between ω = 0.004 and 1.8 (x up to 22.6), spins 0, 1/2, 1, 2 and seven partial waves each; Γ = 4(k/ω)/|ψ + iψ′/k|² at the outer end, with k the local wavenumber. The second does the frequency integrals by the trapezium rule. For the scalar s-wave the piece below ω = 0.004 is added analytically with Γ = 4ω² (it is 5 × 10⁻⁴ of the entropy rate and moves β from 1.8536 to 1.8545); for the other spins it is negligible. The check block above takes the four pairs (power, β) as inputs; it does not rerun the differential equations. What vouches for them is the agreement with nine numbers printed in [1].

```python
import numpy as np
h = 0.02; RS0, RS1 = -20.0, 1500.0
n = int(round((RS1 - RS0) / (h / 2))); rs = RS0 + (h / 2) * np.arange(n + 1)
r = np.where(rs > 2, rs, 1 + np.exp(np.minimum(rs, 2) - 1))
for _ in range(80):
    g = r + np.log(r - 1) - rs; r = np.maximum(r - g * (r - 1) / r, 1 + 1e-300)
f = 1 - 1 / r
def pot(s, l):
    if s == 0.5:
        W = l * np.sqrt(f) / r; return W * W + l * np.sqrt(f) * (1 / (2 * r**3) - f / r**2)   # l stands for kappa
    return f * (l * (l + 1) / r**2 + (1 - s * s) / r**3)
w = np.concatenate([np.linspace(0.004, 0.4, 199, endpoint=False), np.linspace(0.4, 1.8, 141)])
def gamma(s, l):
    V = pot(s, l); psi = np.exp(-1j * w * RS0); dpsi = -1j * w * psi
    for i in range(0, n, 2):
        q0, q1, q2 = V[i] - w * w, V[i + 1] - w * w, V[i + 2] - w * w
        k1a, k1b = dpsi, q0 * psi
        k2a, k2b = dpsi + h / 2 * k1b, q1 * (psi + h / 2 * k1a)
        k3a, k3b = dpsi + h / 2 * k2b, q1 * (psi + h / 2 * k2a)
        k4a, k4b = dpsi + h * k3b, q2 * (psi + h * k3a)
        psi = psi + h / 6 * (k1a + 2 * k2a + 2 * k3a + k4a); dpsi = dpsi + h / 6 * (k1b + 2 * k2b + 2 * k3b + k4b)
    kk = np.sqrt(w * w - V[-1] + 0j)
    return 1 / (abs(psi + 1j * dpsi / kk)**2 / 4 * (kk.real / w))      # set to 0 where kk is imaginary
def rates(s, ls):
    x = 4 * np.pi * w; P = S = 0.0
    for l in ls:
        G = gamma(s, l); G[~np.isfinite(G)] = 0; G = np.clip(G, 0, 1); deg = 2 * l if s == 0.5 else 2 * l + 1
        nn = G / (np.exp(x) + 1) if s == 0.5 else G / np.expm1(x); ln = np.log(np.where(nn > 0, nn, 1))
        ent = -nn * ln - (1 - nn) * np.log(1 - nn) if s == 0.5 else (1 + nn) * np.log1p(nn) - nn * ln
        tr = lambda y: float(np.sum((y[1:] + y[:-1]) * np.diff(w)) / 2)
        P += deg * tr(w * nn) / (2 * np.pi); S += deg * tr(ent) / (2 * np.pi)
    return P / 4, S / (4 * np.pi * P)        # power per state in 1/M^2, beta
```

## What it assumes
- Everything `page-2013-target-curve.md` lists: unitarity assumed, not derived; a hole formed in a pure state; Page's reading that the radiation's entropy is the smaller of the two semiclassical curves.
- Non-rotating, uncharged hole; free massless fields. Charges, colour and interactions among the emitted particles are ignored, so the Standard Model row is a count of states, not a model of a hot hole's emission.
- Constant content while the hole loses the first 23% of its mass. If a species switches on during that interval β varies and the closed formulas do not apply.
- The spin-1/2 potential is the standard one for a massless Dirac field on Schwarzschild; I did not take it from an opened source. Its output matches Page's 1.6391 and his 1.6233.
- The scalar value 1.8545 has no published comparison here.

## What it leaves open
- A derivation. This fixes numbers a derivation must hit; it derives no Page curve.
- Rotation: a hole formed with spin sheds angular momentum first, with different rates.
- Massive species near threshold, and a spin-3/2 state.
- An island calculation with greybody factors for each row; `islands-paper-beta-two.md` shows the published four-dimensional one corresponds to β = 2, outside the range found here.

## Sources
1. Page 2013, "Time Dependence of Hawking Radiation Entropy", JCAP 09 (2013) 028, arXiv:1301.4995. Introduction and the text after it, unnumbered (Eqs. 1, 3–11 and the quotation from the 1976 paper). **Opened** (ar5iv text). Page's 1976 papers themselves: **not opened.**
