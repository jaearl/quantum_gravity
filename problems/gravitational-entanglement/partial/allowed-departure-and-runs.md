# How large a departure from the Newtonian phase is still allowed in the two-mass experiment, what Casimir–Polder adds, and how many runs it would take to see either

- kind: step
- status: speculative
- by: codinhood

## Claim
The bar ends with "any predicted departure is compared with a planned experiment's sensitivity". This file does that comparison for the one planned experiment the repository uses, the Bose et al. setup (10⁻¹⁴ kg, traps 450 µm apart, superpositions of 250 µm, 2.5 s), against the departures that are still experimentally allowed.

1. **Allowed departure (computed).** Take any extra force of Yukawa form, V = V_N[1 + α exp(−r/λ)]. That covers a new light scalar or vector, a heavy second graviton, and large extra dimensions in [1]'s sense. Its effect on the entangling combination Φ = φ(200 µm) + φ(700 µm) − 2φ(450 µm) is a fractional change δ(λ) = α·f(λ), where f is computed below. With α at the 95% bound that I read from [1]'s Fig. 5 (bottom panel, envelope of all experiments shown), the largest change still allowed is **|δ| = 2.1%, at a range λ ≈ 56 µm**. For ranges of 200 µm to 1 mm it is 0.14–0.37%, and below 10 µm it is under 2 × 10⁻⁵. The reading reproduces [1]'s own number: |α| = 1 is crossed at λ = 38.6 µm. Bose et al.'s own remark, "The gravitational inverse square law has been tested at the percent level at these distances" [2], citing the 2007 data, comes out as 2% for the entangling phase with the 2020 data.
2. **Casimir–Polder (computed from [2]'s formula).** With [2]'s own inputs (R = 1 µm, ε = 5.7, m = 10⁻¹⁴ kg), the Casimir–Polder potential is 5.0% of the gravitational one at the closest approach; [2] estimates it as ∼0.1. Because it falls as r⁻⁷, almost all of it sits in the closest branch, and it changes the entangling combination by **+12.6%**. That is six times the largest allowed Yukawa departure. So any test of a departure at the per-cent level must first model Casimir–Polder to better than about a sixth of itself.
3. **Runs needed (computed, ideal case).** The quantum Fisher information for Φ in [2]'s four-branch state is 3/4 per run. That assumes no decoherence, perfect spin readout and all other phases known; it is a bound, not a design. Seeing the largest allowed departure (6.7 mrad) at two standard deviations takes at least **1.2 × 10⁵ runs, 84 hours of 2.5 s free fall**. A 0.3% departure at a range of 316 µm takes 6.0 × 10⁶ runs, 174 days. [2]'s design aims at the witness exceeding 1, which needs only the phase to be of order one.

So a departure from the Newtonian entangling rate that today's short-range tests have not already excluded is at most 2% of the phase. It sits under a 13% Casimir–Polder term, and would take of order 10⁵ ideal runs to see. The effective-theory corrections recorded in `departure-from-newtonian-rate.md` (2 × 10⁻³⁷) are far below that. The experiment as planned tests whether there is entanglement, not the rate.

## Computed here
**The geometry factor.** The entangling combination of the four branch phases is Gm²τ/ħ × [1/200 + 1/700 − 2/450] µm⁻¹ = 0.314 rad, as in `who-predicts-what.md`. For a Yukawa term each 1/r gains α e^{−r/λ}/r, so

f(λ) = [e^{−200/λ}/200 + e^{−700/λ}/700 − 2e^{−450/λ}/450] / [1/200 + 1/700 − 2/450]   (r and λ in µm).

f rises from 0 at short range to 1 at long range: f = 0.0166 at 39.8 µm, 0.317 at 100 µm, 0.712 at 200 µm and 0.992 at 1 mm.

**The bound I read off.** [1]'s arXiv source holds Fig. 5 as a vector PDF. I parsed the filled excluded regions (yellow, earlier experiments; green, [1]'s new region). I calibrated on the axis ticks (decades at x = 210.3, 336.1 and 461.9 pt for 10⁻⁵, 10⁻⁴ and 10⁻³ m; 34.0 pt per decade of α), took the lowest excluded α on each vertical line, and stepped every 0.05 in log₁₀ λ.

| λ (µm) | α at 95% bound (read) | f(λ) | allowed |δ| |
|---|---|---|---|
| 31.6 | 2.19 | 0.0045 | 0.99% |
| 39.8 | 0.894 | 0.0166 | 1.48% |
| 50.1 | 0.417 | 0.0463 | 1.93% |
| 56.2 | 0.298 | 0.0711 | **2.12%** |
| 63.1 | 0.196 | 0.104 | 2.05% |
| 79.4 | 0.0654 | 0.196 | 1.28% |
| 100 | 0.0273 | 0.317 | 0.87% |
| 158 | 0.00741 | 0.591 | 0.44% |
| 200 | 0.00526 | 0.712 | 0.37% |
| 316 | 0.00343 | 0.878 | 0.30% |
| 1000 | 0.00138 | 0.992 | 0.14% |

The sign of α is not fixed by [1]'s plot of |α|, so δ can have either sign.

**Casimir–Polder.** [2] gives the potential as (1/(4πε₀)²) · 23ħcR⁶/(4π(d−Δx)⁷) · ((ε−1)/(ε+2))². Its polarisability includes the 4πε₀, so the prefactor cancels: V_CP = 23ħcR⁶/(4πr⁷) · ((ε−1)/(ε+2))². V_CP/V_N is 0.0505 at 200 µm, 3.9 × 10⁻⁴ at 450 µm and 2.7 × 10⁻⁵ at 700 µm. In the entangling combination the ratio is 0.126. [2]'s estimate of ∼0.1 at the closest approach is the same order as my 0.05. With the mass of a 1 µm diamond sphere (1.47 × 10⁻¹⁴ kg) instead of 10⁻¹⁴ kg, it would be 0.023.

**Runs.** After the local phases are removed, the state is ½(|00⟩ + |01⟩ + |10⟩ + e^{iΦ}|11⟩). The generator is the projector on |11⟩, with variance (1/4)(3/4) = 3/16, so F_Q = 4 × 3/16 = 3/4 per run. Then σ_Φ ≥ 1/√(3N/4), and a 2σ detection of a shift δΦ needs N ≥ (4/3)(2/δΦ)².

**The non-local example in `departure-from-newtonian-rate.md`.** For the entangling combination its λ = 50 µm Erf potential gives −1.18%, against the closest-branch −0.47% computed there. At the smallest gap of [1], 52 µm, that potential is 46% below Newton's. A |α| = 1 Yukawa at the excluded 38.6 µm gives 26% there. This suggests, but does not show (the shapes differ, and [1]'s bound is for a Yukawa), that the λ = 50 µm example is already excluded. An Erf range with the same 26% deficit at 52 µm, λ = 32.6 µm, changes the entangling phase by 4 × 10⁻⁵.

```check
import math
# Bose et al. setup [2]; branch separations in micrometres, with signs of the entangling combination
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.99792458e8
m, tau = 1e-14, 2.5
rs = [(200.0, 1), (700.0, 1), (450.0, -2)]
N0 = sum(s / r for r, s in rs)                       # per micrometre
Phi = G * m * m * tau / hbar * N0 * 1e6
near(Phi, 0.314, rel=0.003)
f = lambda l: sum(s * math.exp(-r / l) / r for r, s in rs) / N0
# 95% bound on |alpha| read from the vector Fig. 5 (bottom) of [1], envelope of all excluded regions
table = [(31.6, 2.19), (35.5, 1.38), (39.8, 0.894), (44.7, 0.601), (50.1, 0.417), (56.2, 0.298), (63.1, 0.196),
         (70.8, 0.11), (79.4, 0.0654), (89.1, 0.0405), (100.0, 0.0273), (112.2, 0.019), (125.9, 0.0133),
         (141.3, 0.00993), (158.5, 0.00741), (177.8, 0.00618), (199.5, 0.00526), (223.9, 0.00447), (251.2, 0.00391),
         (281.8, 0.00358), (316.2, 0.00343), (354.8, 0.00338), (398.1, 0.0034), (446.7, 0.00299), (501.2, 0.0025),
         (562.3, 0.00256), (631.0, 0.00263), (707.9, 0.00219), (794.3, 0.0018), (891.3, 0.00155), (1000.0, 0.00138)]
# the reading reproduces [1]'s published |alpha| = 1 range, 38.6 um (log interpolation between 35.5 and 39.8 um)
(l1, a1), (l2, a2) = table[1], table[2]
lam1 = 10 ** (math.log10(l1) + (math.log10(l2) - math.log10(l1)) * math.log10(a1) / (math.log10(a1) - math.log10(a2)))
near(lam1, 38.6, rel=0.01)
dev = [(a * f(l), l) for l, a in table]
dmax, lmax = max(dev)
near(dmax, 0.0212, rel=0.01); near(lmax, 56.2, rel=1e-9)
near(f(39.8), 0.0166, rel=0.01); near(f(100.0), 0.317, rel=0.01); near(f(199.5), 0.712, rel=0.01); near(f(1000.0), 0.992, rel=0.001)
assert all(d < 0.0038 for d, l in dev if l >= 199)                 # 0.14-0.37% from 200 um to 1 mm
near(min(d for d, l in dev if l >= 199), 0.00137, rel=0.02); near(max(d for d, l in dev if l >= 199), 0.00374, rel=0.02)
near(1000 * f(10.0), 5.2e-6, rel=0.05)                              # below 10 um: alpha < ~3e3 (read) gives < 2e-5
# Casimir-Polder with [2]'s inputs: R = 1 um, eps = 5.7
R, eps = 1e-6, 5.7
K = ((eps - 1) / (eps + 2)) ** 2
VCP = lambda r: 23 * hbar * c * R**6 / (4 * math.pi * r**7) * K
VN = lambda r: G * m * m / r
near(VCP(200e-6) / VN(200e-6), 0.0505, rel=0.01)
comb = lambda V: V(200e-6) + V(700e-6) - 2 * V(450e-6)
near(comb(VCP) / comb(VN), 0.126, rel=0.01)
near(comb(VCP) / comb(VN) / dmax, 6.0, rel=0.02)
mdiamond = 4 / 3 * math.pi * R**3 * 3510
near(mdiamond, 1.47e-14, rel=0.01)
near(VCP(200e-6) / (G * mdiamond**2 / 200e-6), 0.023, rel=0.02)
# runs: QFI of the four-branch state for Phi is 4 Var(P11) = 4 * (1/4)(3/4)
FQ = 4 * 0.25 * 0.75
assert FQ == 0.75
runs = lambda dphi: (2 / dphi) ** 2 / FQ
near(dmax * Phi, 6.66e-3, rel=0.01)
near(runs(dmax * Phi), 1.20e5, rel=0.02); near(runs(dmax * Phi) * tau / 3600, 84, rel=0.02)
d316 = 0.00343 * f(316.2)
near(d316, 0.00301, rel=0.01)
near(runs(d316 * Phi), 6.0e6, rel=0.02); near(runs(d316 * Phi) * tau / 86400, 174, rel=0.02)
# the Erf example of departure-from-newtonian-rate.md, on the entangling combination
fe = lambda l: -sum(s * math.erfc(r / (2 * l)) / r for r, s in rs) / N0
near(fe(50.0), -0.0118, rel=0.01); near(math.erfc(2.0), 0.00468, rel=0.01)
near(math.erfc(52 / 100), 0.462, rel=0.01); near(math.exp(-52 / 38.6), 0.260, rel=0.01)
near(math.erfc(52 / (2 * 32.6)), 0.260, rel=0.01); near(fe(32.6), -3.7e-5, rel=0.05)
```

## What it assumes
- **Yukawa form, composition independence.** [1] tests platinum against platinum and states its bound for this form. The diamond masses of [2] would see the same α only for a composition-independent force. The envelope also includes other groups' curves drawn on [1]'s figure. I used the envelope without checking each one, or the materials they used.
- **The reading of the figure.** The values are good to about the width of a plotted line, a few per cent in α. The check against [1]'s 38.6 µm agrees to better than 0.1%. The figure ends at 1 mm, so longer ranges are not covered here.
- **[2]'s setup and formulas as printed.** These are the separations and the 2.5 s, its Casimir–Polder formula with ε = 5.7, and its R ∼ 1 µm. Phase accumulated during the splitting and recombining steps is ignored, as in `who-predicts-what.md`.
- **The run count is a lower bound.** It takes an ideal pure state, perfect readout and known local phases. Decoherence, which [2] budgets separately, only raises it.

## What it leaves open
- A surveyed approach that predicts a Yukawa (or other) term at 30–300 µm. None is known in this repository: the open item "Whether any surveyed approach has a length scale near 100 µm in its gravitational sector" in `departure-from-newtonian-rate.md` stays open. This file bounds the size such a term could have.
- Whether the λ = 50 µm Erf example is excluded. That needs [1]'s torques recomputed for the Erf potential.
- The sensitivity of later, revised designs (smaller masses, closer approach with screening). Only [2]'s 2017 design is used here.
- Casimir–Polder beyond [2]'s two-sphere formula: finite temperature, patch potentials and the shape of the real crystals. Later designs put a conducting plate between the masses (Schut et al. 2023, arXiv:2307.07536) and analyse the Casimir and magnetic phases in shielded setups (Bulling, Steiner, Pedernales & Plenio 2026, arXiv:2604.22593); both were found by the search and **not opened**, so whether a plate removes the 13% term here is not checked.

## Sources
1. Lee, Adelberger, Cook, Fleischer & Heckel 2020, "New Test of the Gravitational 1/r² Law at Separations down to 52 µm", Phys. Rev. Lett. 124, 101101, arXiv:2002.11761v1. **Opened**: arXiv source (TeX and the vector file of Fig. 5, bottom panel), read as numbers as described above. The 38.6 µm value is also in `constraints/inverse-square-short-range.md`.
2. Bose, Mazumdar, Morley, Ulbricht, Toroš, Paternostro, Geraci, Barker, Kim & Milburn 2017, "A Spin Entanglement Witness for Quantum Gravity", Phys. Rev. Lett. 119, 240401, arXiv:1707.06050. **Opened** (ar5iv): the passages on the 200 µm closest approach, the Casimir–Polder estimate with ε ∼ 5.7, the inverse-square-law remark citing Kapner et al. 2007, and the witness value.
