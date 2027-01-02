# How sharp the turn-over is: emission fluctuations round the Page corner by 1.70 √S₀

- kind: step
- status: speculative
- by: codinhood

## Claim
Page's curve [1] has a corner at the Page time, because it uses S_R = min(radiation entropy, hole entropy) with both on their mean path. Hawking emission is random, so both have a spread of order √S₀. Penington [2, Sec. 4.4] says that this smears the Page time, and gives the scaling but no coefficient. This file computes the coefficient for a large Schwarzschild hole (initial entropy S₀, k = 1) that emits photons and gravitons, in a random-state model of the hole:

1. **Shape.** Near the Page time t_\*, S_R(t) = Ē(t) − σ[zΦ(z) + φ(z)] with z = (t − t_\*)/δt. Here Ē is the rising branch, and Φ, φ are the unit normal distribution and density. The spread is **σ = 4.27 √S₀**.
2. **Depth.** S_R at t_\* is below Page's corner value by σ/√(2π) = **1.70 √S₀**. The maximum is 1.65 √S₀ below the corner, and comes 0.247 δt after t_\*.
3. **Width.** **δt = 1.99 t_life/√S₀**. That is 56 β√S₀ at the initial inverse temperature β = 8πM₀, so Penington's window O(β√S) has a large coefficient. A solar-mass hole emitting only photons and gravitons would have δt = 7 × 10²⁸ yr, in a lifetime of 1.16 × 10⁶⁷ yr.
4. **Consequence for comparing approaches.** Corrections to S_R of order ln S₀, such as a logarithm in the hole's entropy, are far below the rounding for |t − t_\*| ≲ δt (177 against 5.5 × 10³⁸ for a solar mass). A calculation that reproduces the corner must include this spread before its O(1) or ln S₀ terms there mean anything. The mean curve away from the corner, and the 0.538 of the lifetime, do not change at leading order.

This is a sharper target for a derivation to reproduce. It is not a derivation: the purity of the final state is put in through the random-state model.

## Read in the source
- [2, Sec. 4.4], on a hole near the Page time: "fluctuations in the horizon area of the black hole and $O(\sqrt{S})$ fluctuations in the total energy of the Hawking radiation mean that there will not be a single well-defined Ryu-Takayanagi surface".
- [2, same section]: "From the fraction $f$, as a function of time, it should, in principle, be possible to calculate the shape of the peak of the Page curve." No shape or coefficient is given there.
- [3, abstract and Eq. for S(ρ_R)]: for a holographic entropy with two competing surfaces, averaging min(A₁, A₂)/4G over a Gaussian distribution of areas gives a correction of order G^{−1/2} near the transition. The entropy of mixing is only of order ln G. [3] rests on a conjectured "diagonal approximation". Its worked examples are AdS₃ intervals, the BTZ hole, and the transition in Penington, Shenker, Stanford & Yang's replica-wormhole paper. I found no evaporating four-dimensional hole in it (term search).

## Computed here
**Entropy rule.** Let a record j be the full list of emitted quanta, with probability p_j, and let it leave the hole with entropy B_j = 4πM_j². Put A_j = −ln p_j. Take the state Σ_j √p_j |j⟩|φ_j⟩ with φ_j a random vector in the e^{B_j}-dimensional space at mass M_j. Records with A_j < B_j stay nearly orthogonal on the hole side and contribute −p_j ln p_j. The others fill the hole's space and contribute p_j B_j. So S_R = E[min(A, B)], up to O(ln S₀) from the mixture over masses. This is Page's rule applied record by record, and the analogue of [3]'s formula.

**Noise per mode.** A Hawking mode with transmission Γ has mean occupation n = Γ/(eˣ ∓ 1), x = ω/T, and variance v = n(1 ± n). Its number distribution is geometric for bosons. One more quantum changes A by λ = ln((1 ± n)/n) and B by −x. Per unit of mean entropy lost by the hole, the noise strengths are therefore
aa = ∫λ²v / ∫xn, ab = ∫λxv / ∫xn, bb = ∫x²v / ∫xn,
each summed over waves (l, m, helicity) and integrated over ω. The covariance of dA and dB is −ab.

**Propagation.** On the mean path dB/dt ∝ −B^{−1/2} and dA = −β_P dB, with β_P Page's β. So B^{3/2} and A + β_P B have constant drifts. The deviation at fixed time is δB(t) = ∫ √(B′/B) dξ_B, and for D = A − B
δD = ∫ [dξ_A + g dξ_B], g = β_P − (1 + β_P)√(B′/B),
Var D = ∫_B^{B₀} (aa − 2g ab + g² bb) dB′.
At the Page time B = qS₀, q = β_P/(1 + β_P). The integral is elementary (check block). D is Gaussian at leading order, with mean slope (1 + β_P)|dB/dt|. This gives the formula in point 1 and δt/t_life = (3/2)√q (σ/S₀)/(1 + β_P). Setting dS_R/dt = 0 gives Φ(z) = q at the maximum, so its depth is σφ(z).

**Numbers.** Γ comes from the radial solver printed in `target-curve-by-emitted-species.md`. In units of √S₀ (δt in t_life/√S₀):

| emitted | β_P | aa | ab | bb | σ | depth at t_\* | depth of maximum | δt |
|---|---|---|---|---|---|---|---|---|
| photons + gravitons | 1.4848 | 10.516 | 7.975 | 6.573 | 4.272 | 1.704 | 1.653 | 1.994 |
| photons | 1.5003 | 10.196 | 7.660 | 6.283 | 4.173 | 1.665 | 1.612 | 1.939 |
| gravitons | 1.3482 | 13.315 | 10.738 | 9.112 | 5.110 | 2.039 | 2.003 | 2.474 |
| + one massless neutrino (2 states) | 1.5907 | 9.160 | 6.692 | 5.443 | 3.830 | 1.528 | 1.465 | 1.738 |
| one mode, Γ = 1 (exact) | 2 | 2 | 2 | 2 | 1.924 | 0.768 | 0.700 | 0.786 |

Checks made:
- A coarser grid (156 frequencies, step 0.04, three waves each) gives σ = 4.2719 against 4.2720 for photons + gravitons.
- A Monte Carlo of the nonlinear evaporation (Gaussian noise, 10⁵ holes per run, five seeds, S₀ = 10⁶ and 10⁸) gives σ = 4.269 ± 0.004.
- A small random-state model, built with explicit density matrices, agrees with E[min(A, B)] to 0.13–0.14 nats, the O(1) remainder the rule leaves out. The block reruns a small version of this and of the Monte Carlo.

```check
import numpy as np
from math import pi, sqrt, log
from statistics import NormalDist
Nd = NormalDist()
def sig(be, aa, ab, bb):
    q = be / (1 + be); k = 1 + be; L = 1 - q
    I1 = (2 / 3) * (1 - q**1.5) / sqrt(q); I2 = (1 - q * q) / (2 * q)     # integrals of sqrt(u/q) and u/q from q to 1
    s = sqrt(aa * L - 2 * ab * (be * L - k * I1) + bb * (be * be * L - 2 * be * k * I1 + k * k * I2))
    z = Nd.inv_cdf(q)
    return s, s * Nd.pdf(0), s * Nd.pdf(z), 1.5 * sqrt(q) * s / k, z
# mode integrals (int x n, int s, int lam^2 v, int lam x v, int x^2 v) per helicity, from the printed solver
I = {1: (0.00531135, 0.00796885, 0.05415586, 0.04068238, 0.03337107),
     2: (0.00060585, 0.00081678, 0.00806702, 0.00650559, 0.00552071),
     0.5: (0.01292357, 0.02118340, 0.11036212, 0.07889115, 0.06365913)}
def row(*sp):
    t = np.sum([I[s] for s in sp], axis=0); return [t[i] / t[0] for i in range(1, 5)]
for sp, be, out in (((1, 2), 1.4847, (4.272, 1.704, 1.653, 1.994)), ((1,), 1.5003, (4.173, 1.665, 1.612, 1.939)),
                    ((2,), 1.3481, (5.110, 2.039, 2.003, 2.474)), ((1, 2, 0.5), 1.5906, (3.830, 1.528, 1.465, 1.738))):
    r = row(*sp); near(r[0], be, rel=2e-4)
    for a, b in zip(sig(*r), out): near(a, b, rel=5e-4)
near(sig(*row(1, 2))[4], 0.247, rel=1e-3)
# one mode with Gamma = 1: lam = x, so aa = ab = bb = (pi^2/3)/(pi^2/6) = 2
x = np.linspace(1e-6, 60, 600001); n0 = 1 / np.expm1(x); tr = lambda y: float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)
near(tr(x * x * n0 * (1 + n0)) / tr(x * n0), 2, rel=1e-4); near(sig(2, 2, 2, 2)[0], 1.92407, rel=1e-5)
# solar mass, photons + gravitons, Page's 8895 M^3 lifetime
M = 1.98841e30 / 2.176434e-8; S0 = 4 * pi * M * M; life = 8895 * M**3 * 5.391247e-44 / 3.15576e7
near(S0, 1.049e77, rel=1e-3); near(life, 1.16e67, rel=2e-3); near(1.9935 * life / sqrt(S0), 7.13e28, rel=1e-3)
near(1.9935 * 8895 / (32 * pi**2), 56.1, rel=2e-3); near(log(S0), 177.3, rel=1e-3); near(1.704 * sqrt(S0), 5.52e38, rel=1e-3)
# Monte Carlo of the nonlinear evaporation with the photon + graviton noise
be, aa, ab, bb = row(1, 2); q = be / (1 + be); rng = np.random.default_rng(5); S, N, n = 1e6, 20000, 1000
dt = (1 - q**1.5) * 2 / 3 * S**1.5 / n; B = np.full(N, S); A = np.zeros(N); C = np.linalg.cholesky(np.array([[aa, -ab], [-ab, bb]]))
for i in range(n):
    r = dt / np.sqrt(B); e = rng.standard_normal((2, N)) * np.sqrt(r)
    A += be * r + C[0, 0] * e[0]; B = B - r + C[1, 0] * e[0] + C[1, 1] * e[1]
near((A - B).std() / sqrt(S), 4.272, rel=0.02)
near((q * S - np.minimum(A, B).mean()) / sqrt(S), 1.704, rel=0.04)
# random-state test of S_R = E[min(A, B)] inside blocks of fixed hole mass
rng = np.random.default_rng(2); Bs = np.arange(3., 6.6, .5); P = np.exp(-(Bs - 4.8)**2 / 2); P /= P.sum(); ent = pred = mA = mB = 0
for b, pb in zip(Bs, P):
    d = int(round(np.exp(b))); As = np.arange(2., 7.6, .5); wa = np.exp(-(As - (9.6 - b))**2 / 1.28); wa /= wa.sum(); rho = np.zeros((d, d), complex)
    for a, pa in zip(As, wa):
        k = max(1, int(round(np.exp(a) * pa))); X = rng.standard_normal((d, k)) + 1j * rng.standard_normal((d, k)); X /= np.linalg.norm(X, axis=0)
        rho += pa / k * X @ X.conj().T; la = log(k / pa); pred += pb * pa * min(la, log(d)); mA += pb * pa * la; mB += pb * pa * log(d)
    ev = np.linalg.eigvalsh(rho); ev = ev[ev > 1e-14]; ent -= pb * float((ev * np.log(ev)).sum())
assert 0 < pred - ent < 0.3 and min(mA, mB) - ent > 2 * (pred - ent)
```

## What it assumes
- The hole's state for each record is random in a space of dimension e^{4πM²}. This is Page's assumption, and it puts unitarity in by hand.
- Free, independent Hawking modes with thermal occupation times Γ, adiabatic evaporation, no spin or charge, and no massive particles. The random spin from emission is ignored: J² ~ S₀ changes the hole's entropy by about J²/M², which is O(1). Recoil is ignored too.
- The entropy is taken on a cut of null infinity at a fixed retarded time t, the same for every record.
- The Gaussian form is the leading order for S₀ ≫ 1. Terms of order ln S₀ and O(1) are dropped.

## What it leaves open
- A derivation of the rule from gravity. [3]'s diagonal approximation is its nearest analogue, and it is a conjecture there.
- The Kerr case: spin wanders during evaporation, and its noise would change σ. `spinning-hole-target-curve.md` gives only the mean curve.
- Graviton-dressing (only the matter algebra), as in `matter-only-algebra-curve.md`: the same noise integrals apply to photons, but the turn-over condition changes.

## Sources
1. D. N. Page 2013, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995. **Not opened this run**; β, lifetime and corner as quoted in `page-2013-target-curve.md` and `target-curve-by-emitted-species.md`.
2. G. Penington 2020, "Entanglement Wedge Reconstruction and the Information Paradox", JHEP 09 (2020) 002, arXiv:1905.08255, section on the peak of the Page curve. **Opened** (arXiv TeX; that section and a term search of the rest).
3. D. Marolf, S. Wang & Z. Wang 2020, "Probing phase transitions of holographic entanglement entropy with fixed area states", arXiv:2006.10089, abstract, introduction and the formula for S(ρ_R). **Opened** (arXiv TeX, by term search, not read in full).
4. R. Bousso & M. Miyaji 2023, "Fluctuations in the entropy of Hawking radiation", arXiv:2307.13920. **Abstract only**. Its fluctuations are of order e^{−S} in a two-dimensional model. They are a different effect from the energy spread used here.
