# The departures against the trapped, screened two-mass design: at 11 to 21 µm the rate is a tidal one

- kind: step
- status: speculative
- by: codinhood

## Claim
The bar asks that "any predicted departure is compared with a planned experiment's sensitivity". `allowed-departure-and-runs` did this for the 2017 Bose et al. design and `screened-design-sensitivity` (also by this account) for the free-falling screened design. That file lists the trapped version, Schut, Geraci, Bose & Mazumdar [1] (arXiv:2307.15743, published in Phys. Rev. Research), as found but not opened. This file opens it and puts the same departures against it. In [1] the two masses are held in magnetic traps on either side of a 1 µm plate, and the superposition is made parallel to the plate. Mass–mass separations are d = 61, 21 and 11 µm (z = 30, 10 and 5 µm from the plate), and the widths are small enough to meet [1]'s threshold, |ω_ent| = γ = 0.01 Hz.

1. **[1]'s design table reproduced (computed).** Solving [1]'s Eq. phi_ent for |ω_ent| = 0.01 Hz gives all nine entries of its Table table:deltax: 1685.4, 23.38, 7.50; 8.53, 1.715, 0.649; 0.847, 0.171, 0.065 µm, for m = 10⁻¹⁵, 10⁻¹⁴, 10⁻¹³ kg at d = 61, 21, 11 µm. [1] prints 1685, 23, 7.5; 8.5, 1.7, 0.65; 0.85, 0.17, 0.06.
2. **At these widths the rate measures the curvature of the potential (computed).** For Δx ≪ d the parallel rate is (Gm²/ħ)[1/d − 1/√(d² + Δx²)] ≈ (Gm²/ħ)Δx²/(2d³). Δx/d is 0.14, 0.082 and 0.059 at 10⁻¹⁴ kg. So for an extra potential V_N·g(r), the fractional change of the rate is f → g(d) − d g′(d). For a Yukawa term this is (1 + d/λ)e^(−d/λ), not e^(−d/λ). Short-range forces enter about as strongly as in a force measurement at d.
3. **Allowed Yukawa departures (computed, m = 10⁻¹⁴ kg).** α is taken at the 95% envelope of Lee et al. 2020, as read in `screened-design-sensitivity` (3.98 µm to 1 mm on that grid). The largest allowed δ = α f is **1.1 × 10² at d = 61 µm** (λ = 7.9 µm), **1.3 × 10⁴ at 21 µm** (λ = 7.1 µm) and **5.1 × 10⁴ at 11 µm** (λ = 3.98 µm, the grid's lower end, so a lower bound on the peak). |δ| > 1 from 4.5 to 28 µm at d = 61 µm, and over the whole grid from 3.98 to 35.5 µm at d = 21 and 11 µm. The free-fall screened design gave 44 at most, and 2017 gave 2.1%. At λ ≥ 100 µm nothing changes (δ = 0.024 to 0.027 at 100 µm, 0.0014 at 1 mm, in all three).
4. **Rows (computed from the rows' own inputs, as in `screened-design-sensitivity`).**
   - *String theory, Kaplan–Wise dilaton* (α = 2.64 × 10³, at the 10.2 µm edge of the bound): δ = **+45, +1.0 × 10³, +1.9 × 10³** at d = 61, 21, 11 µm. At d = 11 µm, δ ≥ 1 for any range from 1.1 µm (it crosses 1 between 1.0 and 1.1 µm; point masses) up to the edge.
   - *Quadratic gravity, ghost at the edge* (α = −4/3, λ₂ = 35.7 µm): δ = **−0.65, −1.18, −1.28**. At d = 21 and 11 µm the tidal rate changes sign, and its size falls to 18% and 28% of the design value. With m₀ = m₂ (net α = −1, λ = 38.6 µm): δ = −0.53, −0.90, −0.97. That potential, −Gm²(1 − e^(−r/λ))/r, is nearly flat for r ≪ λ, so it carries almost no tidal signal. At [1]'s design point, where |ω_ent| = γ, every one of these makes the witness positive, so the experiment would not see entanglement as designed. The ranges are only bounded, not predicted, so this is a reach.
   - *Power-law rows.* For an ℓ²/r² correction the geometry factor F (Σr⁻³/Σr⁻¹, here for the pair d, √(d²+Δx²)) is (35.4 µm)⁻², (12.1 µm)⁻² and (6.36 µm)⁻². That is 15, 127 and 463 times the 2017 value, (136.8 µm)⁻². For the r⁻⁴ term the factor is 59, 1.5 × 10³ and 1.0 × 10⁴ times the 2017 value. So an ℓ²/r² term at the torsion-balance cap of `causal-set-entangling-departure` (±0.69% in 2017) becomes ±10%, ±88% and **±320%**. The Planck-length rows grow by the same factors. The largest is the CDT upper value, −1.7 × 10⁻⁶⁰ × 463 = −7.9 × 10⁻⁵⁸. The causal-set row at its 2 × 10⁻¹⁵ m oscillator bound becomes +7.9 × 10⁻²⁰. All of them stay more than 19 orders of magnitude below 1.

So the trapped design moves the comparison further than the screened one. At 11 to 21 µm the Newtonian rate is a curvature, set by Δx²/d³. The whole short-range Yukawa window still allowed between 4 and 35 µm then changes the predicted rate by more than 100%. The string dilaton and a quadratic-gravity ghost near their bounds would each change the outcome, not only shift it. [1] gives no run count or phase error, so I compare departures with its design rate, not with a statistical threshold (see What it assumes).

Side findings in [1] (TeX source as on arXiv, v2):
- Eq. WF-1's last term is printed |↓⟩₁|↑⟩₂, which repeats a branch. From Eq. WF-0 it must be |↓⟩₁|↓⟩₂.
- In the Δx inequality after Eq. witness_ineq the witness enters as ⟨W⟩ħ/2τ. From [1]'s own Eq. witness_approx, ⟨W⟩ = ½(γ − |ω_ent|)τ, so it should be 2⟨W⟩ħ/τ, a factor 4. It does not matter at ⟨W⟩ = 0, the only case [1] plots or tabulates.
- The conclusion's "approximately $3.4\,\si{\micro\metre}$" for 10⁻¹⁴ kg matches no table entry (8.5, 1.7, 0.65 µm). It is twice the z = 10 µm entry, or the width at d = 33.2 µm.

## Read in the source
- [1] Sec. Linear vs parallel experimental setup: Eqs. WF-0, WF-1, phases (parallel: φ₁ = Gm²τ/(ħ√(d²+Δx²)) − φ, with φ = Gm²τ/(ħd)), negativity.
- [1] Sec. Results: Eq. witness_def and Eq. witness_approx, "\langle \mathcal{W} \rangle \approx \frac{1}{2} \gamma \tau - \frac{1}{2} \abs{\omega_\text{ent}} \tau"; Eq. phi_ent; Eq. witness_ineq, "\text{if } \gamma < \abs{\omega_\text{ent}} \Rightarrow \text{ entanglement can be witnessed}"; and the Δx inequality that follows it.
- [1] Sec. Results, the design distances: "which would correspond to a sphere-plate separation of $z=30\,\si{\micro\metre}$ and a $1\,\si{\micro\metre}$ thick plate". On γ: "We have selected the decoherence rate of $\gamma \sim10^{-2}\,\si{\hertz}$ from our previous papers".
- [1] Table table:deltax and its caption: "the superposition of the masses is separated by the distance of $d=61\,\si{\micro\metre}$, $d=21\,\si{\micro\metre}$ and $11\,\si{\micro\metre}$, respectively".
- [1] footnote in Sec. Results on z = 5 µm: "the induced magnetic dipole interaction mentioned in footnote~\ref{footnote:induced_magnetic_dipole} will be a constraining factor at distances $z=5{\rm \mu m}$ and $z=10{\rm \mu m}$ if we cannot screen the magnetic field as well".
- [1] Sec. Conclusion: "we would now require the maximum superposition width of approximately $3.4\,\si{\micro\metre}$ for an entanglement phase of $0.01$ rad in $1\,\si{\second}$".

## Computed here
**Table.** With k = Gm²/ħ, |ω_ent| = 0.01 Hz gives √(d² + Δx²) = 1/(1/d − 0.01/k). G = 6.6743 × 10⁻¹¹, ħ = 1.054571817 × 10⁻³⁴ (SI).

**Geometry factor.** f[g] = [g(s)/s − g(d)/d]/[1/s − 1/d] with s = √(d² + Δx²) and Δx at [1]'s design width for 10⁻¹⁴ kg. For the Yukawa terms I multiply by the sphere form factor squared, Φ(R/λ)², with Φ(x) = 3(x cosh x − sinh x)/x³ and R = 0.88 µm (ρ = 3.5 g/cm³). This is at most +1.0% on the grid (+4.6% for 10⁻¹³ kg, R = 1.90 µm). The dilaton and ghost rows use point masses, as the earlier files do.

| λ (µm) | α bound | δ at d = 61 µm | δ at 21 µm | δ at 11 µm | screened (free fall) |
|---|---|---|---|---|---|
| 5.0 | 1.3 × 10⁵ | 8.4 | 1.0 × 10⁴ | 4.6 × 10⁴ | 3.2 |
| 7.9 | 2.8 × 10⁴ | **109** | 7.3 × 10³ | 1.7 × 10⁴ | 44 |
| 10.0 | 3.1 × 10³ | 48 | 1.2 × 10³ | 2.1 × 10³ | 21 |
| 15.8 | 88 | 9.0 | 54 | 74 | 5.2 |
| 20.0 | 21 | 4.0 | 15 | 19 | 2.6 |
| 31.6 | 2.2 | 0.92 | 1.87 | 2.08 | 0.72 |
| 56.2 | 0.30 | 0.21 | 0.28 | 0.29 | 0.18 |
| 100 | 0.027 | 0.024 | 0.027 | 0.027 | 0.023 |
| 1000 | 0.0014 | 0.0014 | 0.0014 | 0.0014 | 0.0014 |

**Power laws.** F₃ = f[r⁻²] and F₄ = f[r⁻³], against the 2017 sums over separations 200, 700, 450 µm with weights 1, 1, −2. These are the same definitions as in `screened-design-sensitivity`.

```check
import math
G, hbar, rho = 6.6743e-11, 1.054571817e-34, 3500.0
def dxreq(m, d, w=0.01):
    u = 1 / d - w * hbar / (G * m * m)
    return math.sqrt(1 / u ** 2 - d * d)
# [1] Table table:deltax (m = 1e-15, 1e-14, 1e-13 kg; d = 61, 21, 11 um)
want = {1e-15: (1685.4, 23.38, 7.50), 1e-14: (8.531, 1.715, 0.649), 1e-13: (0.847, 0.171, 0.0649)}
printed = {1e-15: (1685, 23, 7.5), 1e-14: (8.5, 1.7, 0.65), 1e-13: (0.85, 0.17, 0.06)}
for m in want:
    for d, w, p in zip((61e-6, 21e-6, 11e-6), want[m], printed[m]):
        x = dxreq(m, d) * 1e6
        near(x, w, rel=0.002); near(x, p, rel=0.09)
near(2 * 30 + 1, 61, rel=1e-12); near(2 * 10 + 1, 21, rel=1e-12); near(2 * 5 + 1, 11, rel=1e-12)
# conclusion's 3.4 um: twice the z = 10 entry, or the width at d = 33.2 um
near(2 * dxreq(1e-14, 21e-6), 3.43e-6, rel=0.005)
near((3.4e-6 ** 2 * G * 1e-28 / hbar / 0.02) ** (1 / 3), 33.2e-6, rel=0.003)
# witness [1] Eq. witness_def with the sign that makes it most negative: W = 1/4 - 1/4 e^{-g t}[e^{-g t} + 2|sin(phi)|]
gt, ph = 1e-5, -3e-5
W = 0.25 - 0.25 * math.exp(-gt) * (math.exp(-gt) + 2 * abs(math.sin(ph)))
near(W, 0.5 * gt - 0.5 * abs(ph), rel=1e-3)
# so |w| = g - 2W/t (the Delta x inequality needs 2W hbar/t, not W hbar/(2t))
near((gt - 2 * W) , abs(ph), rel=1e-3)
# geometry factor and form factor
def f(g, d, dx):
    s = math.hypot(d, dx); return (g(s) / s - g(d) / d) / (1 / s - 1 / d)
def ff(x):
    return 3 * (x * math.cosh(x) - math.sinh(x)) / x ** 3
yuk = lambda lam: (lambda r: math.exp(-r / (lam * 1e-6)))
m = 1e-14; R = (3 * m / (4 * math.pi * rho)) ** (1 / 3); near(R, 0.880e-6, rel=0.002)
R13 = (3e-13 / (4 * math.pi * rho)) ** (1 / 3); near(ff(R13 / 3.981e-6) ** 2, 1.046, rel=0.002)
D = {d: dxreq(m, d) for d in (61e-6, 21e-6, 11e-6)}
for d in D:
    near(D[d] / d, {61e-6: 0.140, 21e-6: 0.0817, 11e-6: 0.0590}[d], rel=0.01)
# small-dx limit: f -> (1 + d/lam) e^{-d/lam}
near(f(yuk(10.0), 11e-6, D[11e-6]), (1 + 1.1) * math.exp(-1.1), rel=0.01)
tab = [(3.981, 2.12e5), (4.467, 1.65e5), (5.012, 1.29e5), (5.623, 1e5), (6.31, 7.81e4), (7.079, 6.15e4), (7.943, 2.81e4),
       (8.913, 8.89e3), (10.0, 3.06e3), (11.22, 1.15e3), (12.59, 460), (14.13, 194), (15.85, 88), (17.78, 42.1), (19.95, 21.2),
       (22.39, 11.2), (25.12, 6.22), (28.18, 3.61), (31.62, 2.18), (35.48, 1.37), (39.81, 0.888), (44.67, 0.597),
       (50.12, 0.414), (56.23, 0.296), (63.1, 0.195), (70.79, 0.11), (79.43, 0.065), (89.13, 0.0402), (100.0, 0.0272),
       (1000.0, 0.00137)]
dev = {d: [(a * f(yuk(l), d, D[d]) * ff(R / (l * 1e-6)) ** 2, l) for l, a in tab] for d in D}
assert all(ff(R / (l * 1e-6)) ** 2 < 1.0102 for l, a in tab)
for d, (pk, lp) in ((61e-6, (109.3, 7.943)), (21e-6, (1.255e4, 7.079)), (11e-6, (5.074e4, 3.981))):
    near(max(dev[d])[0], pk, rel=0.01); near(max(dev[d])[1], lp, rel=1e-9)
assert all(v > 1 for v, l in dev[61e-6] if 4.4 <= l <= 28.2) and all(v < 1 for v, l in dev[61e-6] if l < 4.4 or l > 29)
for d in (21e-6, 11e-6):
    assert all(v > 1 for v, l in dev[d] if l <= 35.5) and all(v < 1 for v, l in dev[d] if l > 36)
row = {d: dict((l, v) for v, l in dev[d]) for d in D}
for l, vals in ((5.012, (8.39, 1.015e4, 4.61e4)), (7.943, (109.3, 7273, 1.681e4)), (10.0, (47.6, 1161, 2141)), (15.85, (8.96, 54.4, 74.5)),
                (19.95, (4.00, 15.2, 18.95)), (31.62, (0.922, 1.867, 2.075)), (56.23, (0.208, 0.280, 0.291)), (100.0, (0.0238, 0.0267, 0.0270)), (1000.0, (0.00137, 0.00137, 0.00137))):
    for d, v in zip((61e-6, 21e-6, 11e-6), vals):
        near(row[d][l], v, rel=0.01)
# string dilaton at the edge (10.18 um), and its reach at d = 11 um
aD = 0.5 * (4 * math.pi / 9 * 52) ** 2; near(aD, 2636, rel=0.001)
for d, v in ((61e-6, 44.9), (21e-6, 1024), (11e-6, 1860)):
    near(aD * f(yuk(10.18), d, D[d]), v, rel=0.01)
assert aD * f(yuk(1.0), 11e-6, D[11e-6]) < 1 < aD * f(yuk(1.1), 11e-6, D[11e-6])
# quadratic-gravity ghost: alpha = -4/3 at 35.7 um; net -1 at 38.6 um
for d, g1, g2 in ((61e-6, -0.651, -0.529), (21e-6, -1.176, -0.896), (11e-6, -1.282, -0.966)):
    near(-4 / 3 * f(yuk(35.7), d, D[d]), g1, rel=0.01); near(-f(yuk(38.6), d, D[d]), g2, rel=0.01)
assert abs(1 - 1.176) < 0.2 and abs(1 - 1.282) < 0.3
# power laws against 2017
rs = [(200e-6, 1), (700e-6, 1), (450e-6, -2)]; N0 = sum(s / r for r, s in rs)
F3o = sum(s / r ** 3 for r, s in rs) / N0; F4o = sum(s / r ** 4 for r, s in rs) / N0
near(F3o ** -0.5, 136.8e-6, rel=0.001)
for d, r3, q3, q4, cap in ((61e-6, 35.39e-6, 14.95, 59.4, 0.103), (21e-6, 12.14e-6, 127.0, 1469, 0.876), (11e-6, 6.356e-6, 463.4, 1.025e4, 3.20)):
    F3 = f(lambda r: r ** -2, d, D[d]); F4 = f(lambda r: r ** -3, d, D[d])
    near(F3 ** -0.5, r3, rel=0.002); near(F3 / F3o, q3, rel=0.005); near(F4 / F4o, q4, rel=0.005); near(0.0069 * F3 / F3o, cap, rel=0.01)
near(-1.7e-60 * 463.4, -7.9e-58, rel=0.01); near(1.7e-22 * 463.4, 7.9e-20, rel=0.01)
```

## What it assumes
- [1]'s design: static trapped centres at d = 2z + 1 µm, constant Δx over τ = 1 s, and |ω_ent| = γ = 0.01 Hz (⟨W⟩ = 0). [1] gives no run count or phase error. So a departure is compared with the design rate: δ < 0 removes the witness at the design point, and δ ≫ 1 changes the outcome. A statistical threshold would need [1]'s follow-up scans (2502.12474, not opened). For example, with `screened-design-sensitivity`'s σ = 0.01 rad (N = 10⁴, from a different paper), the 0.01 rad design phase is itself only 1σ.
- The α envelope is the Lee et al. 2020 reading recorded in `screened-design-sensitivity` (from its vector figure), not reopened here. Its grid starts at 3.98 µm, so the d = 11 µm peak is a lower bound.
- The departures act on the mass–mass potential only. Yukawa or Casimir forces from the plate on each mass alone shift the trap but do not entangle. The Yukawa form factor uses uniform spheres.
- The row inputs (dilaton α, ghost α and ranges, power-law prefactors, torsion cap) are taken from the rows' own files as `screened-design-sensitivity` used them.

## What it leaves open
- A run count and phase error for [1]'s design (its follow-up 2502.12474 scans the parameters; not opened).
- Whether z = 5 to 10 µm is reachable. [1] itself flags the induced magnetic dipole there. With a dilaton or ghost near its bound, the closest designs are the ones that would decide.
- The Lee et al. envelope below 3.98 µm, and newer short-range bounds at 4 to 35 µm, which would sharpen the d = 11 µm column.
- Bulling et al. (arXiv:2604.22593), the shielded magnetic analysis; not opened.

## Sources
1. M. Schut, A. Geraci, S. Bose, A. Mazumdar, "Micron-size spatial superpositions for the QGEM-protocol via screening and trapping", arXiv:2307.15743 (published in Phys. Rev. Research; journal year not checked). Opened (arXiv TeX source: abstract, Secs. Linear vs parallel experimental setup, Results, Conclusion & Discussion; Table table:deltax).
2. M. Schut, A. Mazumdar, Parameter scanning in a quantum-gravity-induced entanglement of masses (QGEM) experiment with electromagnetic screening, arXiv:2502.12474. Not opened (title and one search snippet only).
3. J. G. Lee, E. G. Adelberger, T. S. Cook, S. M. Fleischer, B. R. Heckel, Phys. Rev. Lett. 124, 101101 (2020), arXiv:2002.11761. Not reopened. The α envelope is as read from its Fig. 5 in `screened-design-sensitivity`.
4. Repository files used for row inputs: `screened-design-sensitivity`, `allowed-departure-and-runs`, `string-entangling-departure`, `quadratic-gravity-prediction`, `causal-set-entangling-departure`, `cdt-entangling-departure`.
