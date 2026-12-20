# Page's target curve for a spinning hole: photons and gravitons with Kerr grey-body factors

- kind: step
- status: speculative
- by: codinhood

## Claim
`page-2013-target-curve.md` gives the curve a derivation must reproduce for a hole without spin, and `target-curve-by-emitted-species.md` leaves rotation open. Real holes spin. Here Page's rule (the radiation's entropy is the smaller of the two semiclassical entropies) is applied to a large Kerr hole that emits photons and gravitons only, with every grey-body factor computed from the Teukolsky equation.

1. **Spin brings the turn-over forward.** The Page time falls from 0.538 of the lifetime (no spin) to 0.484, 0.443, 0.382 and 0.348 for initial a\* = 0.5, 0.68, 0.9 and 0.999. In units of M₀³ it falls from 4786 to 2777 at a\* = 0.68, a typical merger remnant.
2. **The entropy at the turn-over** rises from 0.598 to 0.771 of the hole's initial entropy, but falls from 7.51 to 5.06 in units of M₀², because a spinning hole starts with less entropy.
3. **The spin is gone by then.** At the turn-over a\* is at most 0.072 for every initial spin computed (up to 0.9999), so the falling branch is the non-rotating curve with a smaller mass. Spin enters only the rising branch.
4. **A published table needs a correction.** The one photon-only Kerr Page curve in the literature (Nian 2019) prints Page times of 0.609, 0.580 and 0.529 of the lifetime. I reproduce all six of its printed times to 10⁻⁵, but only by halving the radiation's entropy rate relative to its energy rate, as if two polarisations carried the energy and one the entropy. With the same factor in both, its own formulas give 0.413, 0.370 and 0.296.

This is a target, like the two files it extends. Unitarity is assumed, and no Page curve is derived.

## Read in the sources
- **Rates.** [1, Eqs. ODE and Srad rate]: energy and angular momentum leave at (1/2π) Σ ∫ dω N (ω, m), with N = Γ/(e^{(ω − mΩ)/T} − 1), and entropy at (1/2π) Σ ∫ dω [(1 + N) ln(1 + N) − N ln N].
- **Page's rule for Kerr.** [1, Sec. 3] uses S_rad before the crossing and S_BH after it, as [4] does without spin.
- **What [1] keeps.** "In this paper, we only consider the photon emission for simplicity" [1, Sec. 3], with the leading low-frequency Γ for l = 1, (4A/9π)[M² + (m² − 1)a²](ω − mΩ)ω³. Its table (M₀ = 1) is in the check block.
- **The Standard Model case is published.** [2, Sec. III.A] solves the Teukolsky equation for a 10⁹ g hole with all Standard Model states: "in the case of $\as^{\rm in} = 0.9999$, we find $t_{\rm Page} = 0.3784\tau$" [2], and the hole's entropy stops growing at a\* ≈ 0.9215. Without spin, for heavy holes, it gives β = 1.48471. I found no spinning case there for photons and gravitons alone.
- **Page's 1976 rates.** [3, paper II, Table I] prints f = −M² dM/dt and g = −(M/a\*) dJ/dt for each spin. Table II gives a lifetime of 3449.2 M³ for a maximally rotating hole emitting one photon and one graviton species, and 394.50 M³ for his "canonical" mix. For that mix the area peaks at a\* = 0.8868.
- **An eternal hole.** [5, Sec. 3.3] finds for the two-sided hole, at small spin, that the Page time "decreases as the rotation parameter $a$ increases". The direction is the same as in point 1.

## Computed here
**Grey-body factors.** Units M = 1. For spin weight +s, write R = Δ^{−s} e^{−i∫K/Δ} F with K = (r² + a²)ω − am. The radial Teukolsky equation becomes

ΔF″ + [(1 − s)Δ′ − 2iK]F′ + [2iω(2s − 1)r − 2s − λ]F = 0,

with F regular and F = 1 at the horizon. Let B be the coefficient of the ingoing wave r^{2s−1} in F at infinity, D = r₊ − r₋ and K₊ = 2r₊(ω − mΩ). The conserved Wronskian and the Teukolsky–Starobinsky identity give

Γ = (2ω)^{2s−1} / (2K₊ |B|² ∏_{p=1}^{s−1}(p²D² + 4K₊²)) for s = 1, 2,

which is negative in the superradiant range, as it must be. λ comes from diagonalising the spheroidal operator. The equation is integrated by fourth-order Runge–Kutta from a horizon series and matched to both asymptotic series. Modes run to l = 9 (photons) and l = 10 (gravitons), all m, at 24 spins from 0 to 0.9999.

**Checks on the rates.**

| Quantity | Here | Published |
|---|---|---|
| β without spin, photon / graviton | 1.5003 / 1.3482 | 1.5003 / 1.3481 [4] |
| Photon f at a\* = 0.9 / 0.999 | 7.52 × 10⁻⁴ / 3.05 × 10⁻³ | 7.52 × 10⁻⁴ / 3.06 × 10⁻³ [3] |
| Graviton f at a\* = 0.9 / 0.999 | 4.11 × 10⁻³ / 7.25 × 10⁻² | 4.11 × 10⁻³ / 7.25 × 10⁻² [3] |
| Graviton g at a\* = 0.99 / 0.999 | 9.55 × 10⁻² / 0.175 | 9.55 × 10⁻² / 0.175 [3] |
| Lifetime, photon + graviton | 3452 (a\* = 0.9999) | 3449.2 (a\* = 1) [3] |
| Lifetime, Page's canonical mix | 394.8 (a\* = 0.9999) | 394.50 (a\* = 1) [3] |
| Spin where S_BH peaks, canonical mix | 0.8870 | 0.8868 [3] |
| Spin where S_BH peaks, Standard Model | 0.9209 | 0.9215 [2] |
| Page time / lifetime, Standard Model, a\* = 0.9999 | 0.3786 | 0.3784 [2] |

All 48 photon and graviton entries of [3]'s Table I between a\* = 0.1 and 0.999 agree with mine to 0.45%, the size of its three-digit rounding. The last two rows use 4 scalar, 90 spin-½, 24 vector and 2 graviton states, all massless. [2] includes masses.

**Evolution.** dM/dt = −f/M², dJ/dt = −g a\* M⁻¹ and dS_rad/dt = z/M, with S_BH = 2πM²(1 + √(1 − a\*²)). Photons and gravitons, two polarisations each:

| Initial a\* | Lifetime / M₀³ | Page time / M₀³ | Page time / lifetime | S at turn-over / S₀ | S at turn-over / M₀² | M / M₀ there | a\* there | Largest S_BH / S₀ |
|---|---|---|---|---|---|---|---|---|
| 0 | 8895 | 4786 | 0.538 | 0.598 | 7.51 | 0.773 | 0 | 1 |
| 0.3 | 8299 | 4298 | 0.518 | 0.601 | 7.38 | 0.766 | 0.010 | 1 |
| 0.5 | 7361 | 3562 | 0.484 | 0.608 | 7.13 | 0.753 | 0.020 | 1 |
| 0.68 | 6275 | 2777 | 0.443 | 0.620 | 6.75 | 0.733 | 0.032 | 1 |
| 0.9 | 4640 | 1771 | 0.382 | 0.656 | 5.91 | 0.686 | 0.055 | 1.003 |
| 0.99 | 3649 | 1284 | 0.352 | 0.726 | 5.20 | 0.644 | 0.069 | 1.074 |
| 0.999 | 3476 | 1209 | 0.348 | 0.771 | 5.06 | 0.635 | 0.071 | 1.135 |
| 0.9999 | 3452 | 1199 | 0.347 | 0.790 | 5.04 | 0.634 | 0.071 | 1.164 |

- **Why the turn-over comes early.** While the hole spins fast, gravitons in superradiant modes carry off mass and spin. Entropy then goes into the radiation and also into the hole: above a\* = 0.858 the hole's entropy grows. The ratio β = −dS_rad/dS_BH is 1.49 at a\* = 0.02, 1.84 at 0.5, 2.62 at 0.7 and 27.6 at 0.85, and it changes sign at 0.858. So β is not a constant of the curve, and the closed formula 1 − (β/(1 + β))^{3/2} does not apply to a spinning hole.
- **After the turn-over.** With a\* ≤ 0.072 the rates are within 5% of their no-spin values, so S_R ≈ 4πM² with M falling almost as (t_end − t)^{1/3}.
- **Compared with the Standard Model mix** (same code), a light hot hole still has a\* = 0.44 at its turn-over when it starts at 0.9999. A large one has shed its spin, because gravitons dominate its fast-spinning stage.
- **Numerical error.** Doubling the radial resolution changes the rates by less than 2 × 10⁻⁷. The highest l kept holds 0.2–0.3% of the photon rate and 0.02% of the graviton rate at a\* ≥ 0.999. Using every second spin in the table moves the table's times by less than 0.03%. I take 0.1% as the error on the Page times.

**Nian's table.** Putting [1]'s low-frequency Γ into the same evolution gives lifetimes 97,746.8, 87,903.3 and 73,502.9 for J₀ = 0.25, 0.5 and 0.75, against the printed 97,747.34, 87,903.37 and 73,502.81. The Page times then come out at 40,369, 32,490 and 21,792, not the printed 59,502.73, 50,945.91 and 38,918.04. Halving dS_rad/dt alone gives 59,502.2, 50,945.8 and 38,918.0. The lifetimes need both polarisations (m = −1, 0, 1, each twice), so the printed Page times appear to count one polarisation in the entropy. That is an inference from the numbers: [1]'s formulas sum over polarisation in both rates. Separately, the low-frequency Γ makes the hole live about ten times too long (exact photon lifetime without spin 9909 M³, against 101,335). With exact photon factors the ratios are 0.523, 0.485 and 0.417.

```check
import numpy as np
A = np.array([0, 0.02, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.8868, 0.9, 0.92, 0.94, 0.96, 0.97, 0.98, 0.99, 0.995, 0.998, 0.999, 0.9999])
# photons + gravitons, two polarisations each, from the Teukolsky code: f = -M^2 dM/dt, g = -(M/a*) dJ/dt, z = M dS_rad/dt
f = np.array([3.7475e-05, 3.7593e-05, 4.0493e-05, 5.0398e-05, 7.0209e-05, 0.00010689, 0.00017622, 0.00031672, 0.00063583, 0.00095316, 0.0015053, 0.0025561, 0.0040406, 0.0048586, 0.0066039, 0.0093956, 0.014361, 0.018559, 0.025241, 0.037919, 0.050797, 0.066073, 0.075533, 0.094385])
g = np.array([0.00058644, 0.00058644, 0.00060613, 0.00067213, 0.00079903, 0.0010206, 0.0014082, 0.0021218, 0.0035659, 0.0048754, 0.0069908, 0.010696, 0.015533, 0.018073, 0.023288, 0.031222, 0.044542, 0.055278, 0.071705, 0.10135, 0.13012, 0.16303, 0.18291, 0.22163])
z = np.array([0.0013984, 0.0014012, 0.0014711, 0.0017023, 0.002136, 0.002865, 0.0040751, 0.006152, 0.0099779, 0.013163, 0.017929, 0.025515, 0.034456, 0.038835, 0.047313, 0.059201, 0.077224, 0.090481, 0.10919, 0.1395, 0.16594, 0.19362, 0.20932, 0.2381])
X = np.arcsin(A)
def interp(logs, a):                                   # 4-point Lagrange interpolation of the logarithms in arcsin(a*)
    x = np.arcsin(np.clip(a, 0, A[-1]))
    i = np.clip(np.searchsorted(X, x) - 2, 0, len(X) - 4)
    out = 0
    for j in range(4):
        w = 1
        for k in range(4):
            if k != j:
                w = w * (x - X[i + k]) / (X[i + j] - X[i + k])
        out = out + w * logs[:, i + j]
    return np.exp(out)
def evolve(f, g, z, a0, h=0.004, Lmax=8.0):            # L = -ln(M/M0); returns lifetime, Page time, S there / S0, a* there
    logs = np.log(np.array([f, g, z])); y = np.array([np.array(a0), 0 * np.array(a0), 0 * np.array(a0)], dtype=float)
    def rhs(L, y):
        F, G, Z = interp(logs, y[0]); M = np.exp(-L)
        return np.array([-y[0] * (G / F - 2), M**3 / F, Z * M * M / F])
    sbh = lambda L, a: 2 * np.pi * np.exp(-2 * L) * (1 + np.sqrt(1 - np.clip(a, 0, 1)**2))
    S0 = sbh(0, y[0]); tp = np.zeros(len(a0)); sp = tp.copy(); ap = tp.copy(); done = tp > 1; L = 0.0; top = S0.copy()
    for n in range(int(round(Lmax / h))):
        k1 = rhs(L, y); k2 = rhs(L + h / 2, y + h / 2 * k1); k3 = rhs(L + h / 2, y + h / 2 * k2); k4 = rhs(L + h, y + h * k3)
        new = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        d0 = sbh(L, y[0]) - y[2]; d1 = sbh(L + h, new[0]) - new[2]; top = np.maximum(top, sbh(L + h, new[0]))
        hit = (d1 <= 0) & ~done; u = d0 / (d0 - d1); at = y + u * (new - y)
        tp = np.where(hit, at[1], tp); sp = np.where(hit, at[2], sp); ap = np.where(hit, at[0], ap); done = done | hit
        y = new; L = L + h
    return y[1], tp, sp / S0, ap, top / S0
a0 = [0.0, 0.3, 0.5, 0.68, 0.9, 0.99, 0.999]
life, tp, sp, ap, top = evolve(f, g, z, a0)
for k in range(7):
    near(life[k], [8895, 8299, 7361, 6275, 4640, 3649, 3476][k], rel=2e-3)
    near(tp[k], [4786, 4298, 3562, 2777, 1771, 1284, 1209][k], rel=2e-3)
    near(tp[k] / life[k], [0.538, 0.518, 0.484, 0.443, 0.382, 0.352, 0.348][k], rel=3e-3)
    near(sp[k], [0.598, 0.601, 0.608, 0.620, 0.656, 0.726, 0.771][k], rel=3e-3)
near(tp[0] / life[0], 0.53810, rel=3e-4); near(sp[0], 0.59754, rel=3e-4)      # Page 2013 without spin
near(top[5], 1.074, rel=2e-3); near(top[6], 1.135, rel=2e-3)
assert max(ap) < 0.072
# beta and the spin where the hole's entropy peaks
q = np.sqrt(1 - A**2); dS = -(f - g * A * A / (2 * (1 + q))) * 4 * np.pi * (1 + q) / q      # M dS_BH/dt
near(-z[1] / dS[1], 1.485, rel=2e-3); near(-z[6] / dS[6], 1.838, rel=2e-3); near(-z[8] / dS[8], 2.622, rel=3e-3); near(-z[11] / dS[11], 27.6, rel=2e-2)
assert dS[11] < 0 < dS[12]
# Nian's photon-only scheme: leading low-frequency factor, m = -1, 0, 1, two polarisations
gx, gw = np.polynomial.legendre.leggauss(80)
def nian(a, ent):
    rp = 1 + np.sqrt(1 - a * a); Om = a / (2 * rp); T = np.sqrt(1 - a * a) / (4 * np.pi * rp); out = np.zeros(3)
    for m in (-1, 0, 1):
        cut = max(m * Om, 0.0); parts = [(cut, cut + 12 * T), (cut + 12 * T, cut + 45 * T)] + ([(0.0, cut)] if cut > 0 else [])
        for lo, hi in parts:
            w = lo + (hi - lo) * (gx + 1) / 2; dw = (hi - lo) * gw / 2
            N = 4 * 8 * np.pi * rp / (9 * np.pi) * (1 + (m * m - 1) * a * a) * (w - m * Om) * w**3 / np.expm1((w - m * Om) / T)
            out += 2 * np.array([np.sum(dw * w * N), m * np.sum(dw * N), ent * np.sum(dw * ((1 + N) * np.log1p(N) - N * np.log(N)))]) / (2 * np.pi)
    return out
printed_tp, printed_life = [59502.73, 50945.91, 38918.04], [97747.34, 87903.37, 73502.81]
for ent, want in ((0.5, printed_tp), (1.0, [40369, 32490, 21792])):
    r = np.array([nian(a, ent) for a in A]); gg = r[:, 1] / np.maximum(A, 1e-9); gg[0] = gg[1]
    lf, t, s_, a_, top_ = evolve(r[:, 0], gg, r[:, 2], [0.25, 0.5, 0.75])
    for k in range(3):
        near(lf[k], printed_life[k], rel=1e-3); near(t[k], want[k], rel=1e-3)
```

## What it assumes
- Everything `page-2013-target-curve.md` lists: unitarity, a hole formed in a pure state, and near-maximal entanglement, so that S_R is the smaller of the two semiclassical entropies. For a spinning hole this takes S_BH(M, J) as the bound at every moment, including while it grows.
- Photons and gravitons only, as for a hole too cold to emit any massive particle. A massless neutrino would change the numbers.
- An isolated, uncharged hole, with no accretion and no background radiation, evolving slowly through Kerr metrics.
- Each mode (ω, l, m, polarisation) is in an independent thermal state with mean number N. The entropy of the hole's recoil and orientation is ignored.

## What it leaves open
- A derivation. An island calculation for an evaporating Kerr hole with grey-body factors should give these numbers, with S_BH(M, J) as its falling branch. I have not made one.
- The same table with one massless neutrino, and for a charged hole.
- Whether the author of [1] agrees with the factor of two. One web search found no erratum or criticism of [1].

## Review notes (coordinator, on filing)
1. **A claimed microscopic Kerr curve.** The author of [1] has a companion paper [6], which [1]'s discussion cites as a microscopic computation of the Kerr Page curve and which is not mentioned above. [6] assumes that the inner horizon and its interior absorb the infalling partner and emit a new particle after a time delay. Its curve is for single frequencies: "this paper has only considered a leading-order contribution" [6, Discussion], and the average over frequencies that would fix the Page time is left to future work. So it gives no Page time to set against the table above, and it does not supply the derivation this file leaves open.
2. **What was recomputed.** A separate Teukolsky solver (adaptive eighth-order integration of the same radial equation, its own angular matrix and quadrature) gives f, g, z = 1.7622 × 10⁻⁴, 1.4082 × 10⁻³, 4.0751 × 10⁻³ at a\* = 0.5 and 4.858 × 10⁻³, 1.8071 × 10⁻², 3.883 × 10⁻² at 0.9, against the block's 1.7622 × 10⁻⁴, 1.4082 × 10⁻³, 4.0751 × 10⁻³ and 4.8586 × 10⁻³, 1.8073 × 10⁻², 3.8835 × 10⁻²; without spin β is 1.5003 and 1.3482. It uses the file's formula for Γ, so it tests the numerics, not that formula, which the comparisons with [3] and [4] support. A separate evolution of the rate table reproduces the seven rows from a\* = 0 to 0.999, and direct quadrature of [1]'s rates gives both of the file's sets of Page times (full and halved entropy). The reviewer ran the same model as the author. Page's 1976 tables were not reopened.

## Sources
1. Nian 2019, "Kerr Black Hole Evaporation and Page Curve", arXiv:1912.13474. **Opened** (TeX of the current arXiv version): Secs. 2–4, the photon factor, the entropy rate and the table of Page times.
2. Perez-Gonzalez 2025, "Page Time of Primordial Black Holes in the Standard Model and Beyond", arXiv:2502.04430. **Opened** in part (TeX): the entropy-rate section, "Page Time and Page curves", and a text search of the rest for Kerr results.
3. Page 1976, "Particle Emission Rates from a Black Hole II" (Phys. Rev. D 14, 3260), read as reproduced in D. N. Page's Caltech thesis (1976, thesis.library.caltech.edu/7179). **Opened** in part (scan): the discussion of the area, the conclusions, and Tables I and II, whose entries were read from the page images because the text layer is damaged.
4. Page 2013, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995. **Opened** in part (TeX): the introduction and the paragraphs with β and the Page time.
5. Wang & Li 2024, "Entanglement island and Page curve of Hawking radiation in rotating Kerr black holes", arXiv:2406.13949. **Opened** in part (TeX): the Page-time subsection and the conclusion.
6. Nian 2023, arXiv:2312.14287. **Opened** in part by the coordinator (TeX): the discussion, and a text search for the Page time and the model's assumptions.
