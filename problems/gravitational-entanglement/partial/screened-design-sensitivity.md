# The departures against the screened two-mass design: a plate lets short-range forces into the phase

- kind: step
- status: speculative
- by: codinhood

## Claim
The bar asks that "any predicted departure is compared with a planned experiment's sensitivity". `allowed-departure-and-runs` did this for the 2017 Bose et al. design only, and lists "The sensitivity of later, revised designs (smaller masses, closer approach with screening)" as open. This file does it for the screened design of Schut, Grinin, Dana, Bose, Geraci & Mazumdar [1]: a 1 µm conducting plate between the masses, 10⁻¹⁴ kg, plate distance d = 41 µm, superposition Δx ≈ 29 µm, 1 s in all, and [1]'s own sensitivity: N = 10⁴ runs, σ = 0.01 rad, detection at 5σ, 0.05 rad.

1. **Design reproduced (computed).** With [1]'s forces (dipole and Casimir towards the plate) and its time steps, my integration gives plate distances at t = 1 s of 16.4, 42.3 and 99.6 µm for d = 41, 50 and 100 µm (dipole only). [1]'s Fig. 7 caption (label fig:trajectory2) gives 16, 42 and 100 µm. The entangling phase comes out at |Φ| = 0.0777 rad. [1] asks for about 0.10 rad, and its Fig. 8 (label fig:acc_phase) ends near 0.11. I did not find the cause of this 30% gap (see What it assumes). The closest mass–mass separation is 2·16.4 + 1 = 33.8 µm, against 200 µm in 2017.
2. **What the planned sensitivity can see (computed).** A fractional departure δ moves the phase by δ|Φ|. At [1]'s 5σ (0.05 rad) that needs |δ| ≥ 64%, and at 2σ it needs |δ| ≥ 26%. With [1]'s 0.11 rad the 5σ figure is 45%.
3. **The allowed Yukawa departure is now larger than the phase itself (computed).** For V = V_N[1 + α e^(−r/λ)], δ = α f(λ), with f now averaged over [1]'s trajectory. Take α at the 95% envelope of Lee et al. 2020 Fig. 5 [2] (read from its vector file, 2.2 µm to 1 mm). The largest allowed |δ| is **44 (4,400%) at λ ≈ 7.9 µm**. |δ| stays above 1 from λ ≈ 4.4 µm to ≈ 28 µm, and above [1]'s 5σ threshold on every grid point from 4.5 µm to 32 µm. In 2017 the same envelope allowed at most 2.1%. At λ ≥ 100 µm the allowed departure is small in both designs (2.3% against 0.87% at 100 µm; 0.14% in both at 1 mm). So the screened design, at its stated sensitivity, would see or newly rule out Yukawa forces with ranges of 5 to 30 µm that today's bounds still allow. The 2017 design could not.
4. **Rows that change (computed from the rows' own inputs).**
   - *String theory, Kaplan–Wise dilaton* (`string-entangling-departure`, α = 2.64 × 10³): at the edge of the bound (λ = 10.2 µm) δ = **+20 (+2,000%)**, against 2 × 10⁻⁵ in 2017. It is above 5σ for any range from 6.3 to 10.2 µm. The dilaton's range is not fixed, so this is a reach, not a prediction.
   - *Quadratic gravity, ghost at the edge* (`quadratic-gravity-prediction`, α = −4/3, λ₂ = 35.7 µm on this reading): δ = **−53%**, against −1.2% in 2017 (the row's −1.28% used λ₂ = 35.9 µm). That is a 0.041 rad shift: 4σ at [1]'s σ, under its 5σ rule. With m₀ = m₂ (net −1) at 38.6 µm, δ = −44%.
   - *Power-law rows.* For a ℓ²/r² correction the geometry factor F = Σr⁻³/Σr⁻¹ is (41.6 µm)⁻², 10.8 times the 2017 (136.8 µm)⁻². For the r⁻⁴ term of the loop-quantum-gravity row it is 37 times larger. So the asymptotic-safety row becomes −3.8 × 10⁻⁶¹ or +1.9 × 10⁻⁶¹, the CDT row −6.5 × 10⁻⁶² to −1.8 × 10⁻⁵⁹, the causal-set row +1.2 × 10⁻⁶¹ at ℓ = ℓ_P (+1.8 × 10⁻²¹ at its 2 × 10⁻¹⁵ m oscillator bound), and the LQG qOS row −1.2 × 10⁻⁹⁸. A ℓ²/r² term at the torsion-balance cap (±0.69% in 2017) becomes ±7.5%, under the 2σ threshold.
   - *Unchanged:* supergravity (2P, from −100% to +700%; it does not depend on the geometry, so it stays visible when the charges are misaligned), Hořava (≤ 3 × 10⁻¹³, isotropic in the separation), NCG (zero).

So the screened design moves the comparison: it removes the two-sphere Casimir–Polder term between the masses, which was 13% in 2017, and it probes separations of 34 to 83 µm. At those separations short-range Yukawa forces are far less constrained. The departures of the approaches with only Planck-length corrections remain more than 58 orders of magnitude below [1]'s sensitivity. The design can see the string dilaton and a quadratic-gravity ghost if their ranges sit near today's bounds.

## Read in the sources
- [1] Sec. Minimal Entanglement Phase: "We choose an experimentally realistic number of trials of $N = 10000$", and "the minimally detectable phase difference $\Phi_{det} \geq 0.05$~rad" (5σ, σ = 0.01 rad). It also says "Thus we would require an effective entanglement phase $\Phi_\text{eff} \sim 0.10$ rad." The design is fixed as "an initial separation between the particles of $2d + W = 83\,\si{\micro\metre}$" with Δx ≈ 29 µm, W = 1 µm, m = 10⁻¹⁴ kg, p = 10⁻² e cm.
- [1] Eqs. displacement, inf_phase, acc_phase (the trajectory and the accumulated phase), casimir_plate and dipole_force (θ = 0, the worst case it uses), delta_x (Δx = gμ_B∂_zB τ_a²/2m), with ρ = 3.5 g/cm³ and ε = 5.1 (Sec. Parallel and linear setups). τ_a = 0.25 s and τ = 0.5 s are from the caption of Fig. 8 (label fig:acc_phase, file Figure_massdep.png).
- [1] Fig. 7 caption (label fig:trajectory2): "The smallest distance $x(t=1\,s)$ is $100\,\si{\micro\m}$, $42\,\si{\micro\m}$ and $16\,\si{\micro\m}$" for d = 100, 50 and 41 µm.
- [2] Fig. 5 (bottom) caption: "corresponding 95\% confidence upper limits on $|\alpha|$ from this and previous works".

## Computed here
**Trajectory and phase.** I step [1]'s Eq. displacement with the Casimir force plus the dipole force at θ = 0. Over t = 0 to 1 s I sum Eq. inf_phase, with Δx = k t² for t < τ_a, k τ_a² until τ_a + τ, then k(1 − t)², where k = 2μ_B∂B/(2m) and ∂B = 5 × 10⁵ T/m. This gives Δx = 29.0 µm. The Casimir force changes the closest approach by only 0.01 µm. The dipole sets it.

**Geometry factor.** For any extra potential V_N·g(r), the fractional change of the accumulated phase is

f = ∫dt [g(L)/L − g(D)/D] / ∫dt [1/L − 1/D],  D = 2z(t) + W, L = √(D² + Δx(t)²).

For a Yukawa g = e^(−r/λ). f(10 µm) = 7.0 × 10⁻³ here, against 5.2 × 10⁻⁹ in 2017.

**Bound.** [2]'s Fig. 5 (bottom) is a vector PDF. The frame runs from x = 122.3 to 462.5 pt and from y = 47.3 to 353.5 pt. The decades are 125.8 pt apart in λ (10⁻⁵ m at 210.3 pt, as in `allowed-departure-and-runs`) and 34.0 pt apart in α, with α = 1 at y = 251.4 pt (the frame spans 10⁻³ to 10⁶). For every 0.05 in log₁₀λ I took the lowest excluded α over the filled yellow and green regions. This reproduces the earlier file's table (2.18, 0.296, 0.0272, 0.00137 at 31.6, 56.2, 100 and 1000 µm, against 2.19, 0.298, 0.0273 and 0.00138) and [2]'s |α| = 1 range of 38.6 µm.

| λ (µm) | α bound (read) | f(λ), screened | allowed δ, screened | allowed δ, 2017 |
|---|---|---|---|---|
| 5.0 | 1.3 × 10⁵ | 2.5 × 10⁻⁵ | 3.2 | ~0 |
| 7.9 | 2.8 × 10⁴ | 1.6 × 10⁻³ | **44** | ~0 |
| 10.0 | 3.1 × 10³ | 7.0 × 10⁻³ | 21 | 1.6 × 10⁻⁵ |
| 15.8 | 88 | 0.060 | 5.2 | |
| 20.0 | 21 | 0.123 | 2.6 | |
| 25.1 | 6.2 | 0.216 | 1.3 | |
| 31.6 | 2.2 | 0.330 | 0.72 | 0.0099 |
| 56.2 | 0.30 | 0.625 | 0.18 | 0.021 |
| 100 | 0.027 | 0.832 | 0.023 | 0.0087 |
| 1000 | 0.0014 | 0.997 | 0.0014 | 0.0014 |

The peak sits where the envelope falls steeply (α drops 2.2 times between 7.1 and 7.9 µm), so its height is good to a factor of about two. That |δ| > 1 holds over 4.5 to 25 µm (grid points; 0.98 at 28 µm) does not depend on the peak.

**Closer approach.** If the masses come to 10 µm from the plate (d = 40.35 µm; [1]'s Fig. 8 caption gives the closest approach as about 10 µm), |Φ| = 0.0859 rad. The peak allowed |δ| is then 67, and F rises to (39.7 µm)⁻². The conclusions do not change.

```check
import math
G, hbar, c, eps0, e, muB = 6.6743e-11, 1.054571817e-34, 2.99792458e8, 8.8541878128e-12, 1.602176634e-19, 9.2740100783e-24
# design of [1]: m, plate distance d, plate width W, gradient, times, dipole p = 1e-2 e cm, diamond rho and eps
m, W, dB, ta, tau, p, eps, rho = 1e-14, 1e-6, 5e5, 0.25, 0.5, 1e-2 * e * 1e-2, 5.1, 3500.0
def run(d, gs=(), n=4000, casimir=True):
    T = 2 * ta + tau; dt = T / n; k = 2 * muB * dB / (2 * m)
    def dx(t):
        return k * t * t if t < ta else (k * ta * ta if t < ta + tau else k * (T - t) ** 2)
    def F(z):
        f = 1 / (4 * math.pi * eps0) * 3 * p * p / (16 * z ** 4) * 2
        if casimir:
            f += 3 * hbar * c / (2 * math.pi) * (eps - 1) / (eps + 2) * 3 * m / (4 * math.pi * rho) / z ** 5
        return f
    z, v, ph, zmin = d, 0.0, 0.0, d
    ex = [0.0] * len(gs)
    for i in range(n):
        t = (i + 0.5) * dt; a = F(z) / m
        z = z - 0.5 * a * dt * dt - v * dt; v += a * dt; zmin = min(zmin, z)
        D = 2 * z + W; L = math.hypot(D, dx(t))
        ph += 2 * G * m * m * dt / hbar * (1 / L - 1 / D)
        for j, g in enumerate(gs):
            ex[j] += 2 * G * m * m * dt / hbar * (g(L) / L - g(D) / D)
    return abs(ph), zmin, [x / ph for x in ex]
near(2 * muB * dB / (2 * m) * ta ** 2, 29.0e-6, rel=0.01)                 # Delta x
for d, zt in ((41e-6, 16.4e-6), (50e-6, 42.3e-6), (100e-6, 99.6e-6)):
    near(run(d, casimir=False)[1], zt, rel=0.01)                           # [1] Fig. 7: 16, 42, 100 um
Phi, zmin, _ = run(41e-6)
near(Phi, 0.0777, rel=0.005); near(2 * zmin + W, 33.8e-6, rel=0.01)
# sensitivity of [1]: sigma = 1/sqrt(1e4), 5 sigma
sig = 1 / math.sqrt(1e4); near(5 * sig, 0.05, rel=1e-9)
near(5 * sig / Phi, 0.643, rel=0.01); near(2 * sig / Phi, 0.257, rel=0.01); near(0.05 / 0.11, 0.455, rel=0.01)
# alpha envelope read from [2] Fig. 5 (bottom)
tab = [(3.981, 2.12e5), (4.467, 1.65e5), (5.012, 1.29e5), (5.623, 1e5), (6.31, 7.81e4), (7.079, 6.15e4), (7.943, 2.81e4),
       (8.913, 8.89e3), (10.0, 3.06e3), (11.22, 1.15e3), (12.59, 460), (14.13, 194), (15.85, 88), (17.78, 42.1), (19.95, 21.2),
       (22.39, 11.2), (25.12, 6.22), (28.18, 3.61), (31.62, 2.18), (35.48, 1.37), (39.81, 0.888), (44.67, 0.597),
       (50.12, 0.414), (56.23, 0.296), (63.1, 0.195), (70.79, 0.11), (79.43, 0.065), (89.13, 0.0402), (100.0, 0.0272),
       (1000.0, 0.00137)]
yuk = lambda lam: (lambda r: math.exp(-r / (lam * 1e-6)))
_, _, fs = run(41e-6, gs=[yuk(l) for l, a in tab])
dev = [(a * f, l) for (l, a), f in zip(tab, fs)]
dmax, lmax = max(dev)
near(dmax, 43.8, rel=0.02); near(lmax, 7.943, rel=1e-9)
fd = dict((l, f) for (l, a), f in zip(tab, fs))
near(fd[10.0], 7.0e-3, rel=0.01); near(fd[31.62], 0.330, rel=0.01); near(fd[100.0], 0.832, rel=0.01); near(fd[1000.0], 0.997, rel=0.002)
assert all(d > 1 for d, l in dev if 5.0 <= l <= 25.2)
assert all(d < 1 for d, l in dev if l >= 28)
assert all(d >= 0.643 for d, l in dev if 4.4 <= l <= 31.7) and all(d < 0.643 for d, l in dev if l > 32 or l < 4.4)
# 2017 geometry for comparison (separations 200, 700, 450 um)
rs = [(200.0, 1), (700.0, 1), (450.0, -2)]; N0 = sum(s / r for r, s in rs)
f17 = lambda l: sum(s * math.exp(-r / l) / r for r, s in rs) / N0
near(f17(10.0), 5.2e-9, rel=0.05)
# string dilaton (Kaplan-Wise): alpha = K^2/2, K = (4 pi/9)*52; edge of the bound by log interpolation 10.0-11.22 um
aD = 0.5 * (4 * math.pi / 9 * 52) ** 2; near(aD, 2636, rel=0.001)
(l1, a1), (l2, a2) = (10.0, 3.06e3), (11.22, 1.15e3)
lD = math.exp(math.log(l1) + math.log(a1 / aD) / math.log(a1 / a2) * math.log(l2 / l1)); near(lD, 10.18, rel=0.01)
near(aD * run(41e-6, gs=[yuk(lD)])[2][0], 20.5, rel=0.02); near(aD * f17(lD), 1.9e-5, rel=0.05)
near(aD * run(41e-6, gs=[yuk(6.32)])[2][0], 0.643, rel=0.03)              # 5 sigma reached at 6.3 um
# quadratic-gravity ghost alpha = -4/3 at the edge (35.48-39.81 um), and net -1 at 38.6 um
(l1, a1), (l2, a2) = (35.48, 1.37), (39.81, 0.888)
l2g = math.exp(math.log(l1) + math.log(a1 / (4 / 3)) / math.log(a1 / a2) * math.log(l2 / l1)); near(l2g, 35.7, rel=0.01)
dg = -4 / 3 * run(41e-6, gs=[yuk(l2g)])[2][0]; near(dg, -0.525, rel=0.02); near(dg * Phi, -0.0408, rel=0.02)
near(-4 / 3 * f17(l2g), -0.0124, rel=0.02); near(-run(41e-6, gs=[yuk(38.6)])[2][0], -0.435, rel=0.02)
# power-law geometry factors
_, _, (F3, F4) = run(41e-6, gs=[lambda r: r ** -2, lambda r: r ** -3])
F3o = sum(s / r ** 3 for r, s in rs) / N0 * 1e12; F4o = sum(s / r ** 4 for r, s in rs) / N0 * 1e18
near(F3 ** -0.5, 41.6e-6, rel=0.01); near(F3o ** -0.5, 136.8e-6, rel=0.001)
near(F3 / F3o, 10.8, rel=0.01); near(F4 / F4o, 37.4, rel=0.01)
near(0.0069 * F3 / F3o, 0.075, rel=0.02)                                   # torsion-balance-capped l^2/r^2 term
near(-3.5e-62 * F3 / F3o, -3.8e-61, rel=0.02); near(-1.7e-60 * F3 / F3o, -1.8e-59, rel=0.03); near(1.7e-22 * F3 / F3o, 1.8e-21, rel=0.03); near(-3.3e-100 * F4 / F4o, -1.2e-98, rel=0.03)
# closer approach: 10 um from the plate
Phi2, zmin2, (F3b,) = run(40.3463e-6, gs=[lambda r: r ** -2])
near(zmin2, 10.0e-6, rel=0.03); near(Phi2, 0.0859, rel=0.01); near(F3b ** -0.5, 39.7e-6, rel=0.01)
```

## What it assumes
- **[1]'s design and formulas as printed**, at its worst case θ = 0, with no trapping. Its dipole-only closest approaches are reproduced to 0.5 µm. Its phase is not: |Φ| = 0.078 rad here, against the 0.10 rad [1] asks for and the about 0.11 rad its Fig. 8 shows. The gap may come from its code (github.com/MartineSchut/QGEMShielding, not opened) or from how Δx is ramped. δ is a ratio of two integrals over the same trajectory, so the gap changes the thresholds in item 2 (64% against 45%), not the δ values. Taking the closest approach to 10 µm raises the peak allowed δ from 44 to 67 and F by 10%.
- **[1]'s sensitivity rule**: σ = 1/√N with N = 10⁴ and 5σ. This is shot noise on the phase, not a full witness analysis. [1] says the needed number of runs is "witness-dependent". With the quantum Fisher information of 3/4 per run used in `allowed-departure-and-runs`, σ would be 0.0115 rad.
- **The plate is only a screen.** The plate's own gravity, the Yukawa force from the plate, and the Casimir and dipole phases from imbalances ([1]'s Secs. on fluctuations) are not added. In the parallel configuration both branches of one mass sit at the same distance from the plate, so a plate–mass force gives each mass a local phase, not an entangling one. That is argued here, not computed for imbalanced branches.
- **The envelope of [2]'s Fig. 5** (Yukawa form, composition independence, as in `allowed-departure-and-runs`). Below 40 µm the envelope comes from the earlier experiments plotted there. I did not identify which curve sets each point, or check post-2020 bounds beyond one search, which found levitated-sphere limits near 10⁶ at 10 µm, weaker than the envelope.

## What it leaves open
- A surveyed approach with a fixed range of 5 to 30 µm. The dilaton and the ghost have ranges that are only bounded, not predicted.
- [1]'s phase gap (0.078 against 0.11 rad). Opening its code would settle it.
- The trapped version (Schut et al., arXiv:2307.15743, found in the search, not opened) and the shielded magnetic analysis of Bulling et al. (arXiv:2604.22593, not opened). Both may change the closest approach.
- Patch potentials and the plate's own forces as entangling backgrounds at 34 µm.

## Sources
1. M. Schut, A. Grinin, A. Dana, S. Bose, A. Geraci & A. Mazumdar, "Relaxation of experimental parameters in a Quantum-Gravity Induced Entanglement of Masses Protocol using electromagnetic screening", arXiv:2307.07536 (2023; TeX file main-PRR.tex). **Opened**: arXiv source, Secs. Parallel and linear setups, Conducting plate (Casimir Force, Dipole Force, Accumulated Phase) and Minimal Entanglement Phase; Figs. 7 and 8 (labels fig:trajectory2, fig:acc_phase) and their captions.
2. J. G. Lee, E. G. Adelberger, T. S. Cook, S. M. Fleischer & B. R. Heckel, "New Test of the Gravitational 1/r² Law at Separations down to 52 µm", Phys. Rev. Lett. 124, 101101 (2020), arXiv:2002.11761. **Opened**: arXiv source, the vector file of Fig. 5 (bottom), read as numbers.
3. S. Bose et al., Phys. Rev. Lett. 119, 240401 (2017), arXiv:1707.06050. **Not opened this time**: its setup is taken from `allowed-departure-and-runs`.
4. Repository files used: `allowed-departure-and-runs`, `string-entangling-departure`, `quadratic-gravity-prediction`, `as-entangling-departure`, `causal-set-entangling-departure`, `cdt-entangling-departure`, `lqg-entangling-departure`, `supergravity-entangling-departure`, `horava-preferred-frame-rate`, `ncg-entangling-departure` (this problem's `partial/`).

---

## Proposed README line
- [screened-design-sensitivity](partial/screened-design-sensitivity.md): step, with computed checks. The departures compared with the screened plate design of Schut et al. 2023 (10⁻¹⁴ kg, plate 1 µm, d = 41 µm, Δx = 29 µm; 5σ = 0.05 rad at N = 10⁴). The closest separation is 34 µm (200 µm in 2017), and the phase reproduced is 0.078 rad (paper ≈ 0.11). Lee et al.'s envelope now allows a Yukawa departure up to 44 times the phase (λ ≈ 8 µm), and above 1 from 4.4 to 28 µm (2017: 2.1%). The string dilaton at its bound edge gives +20 times the phase (5σ for ranges 6.3–10.2 µm), and the quadratic-gravity ghost at the edge −53% (4σ). Planck-length rows grow ×10.8 (ℓ²/r²) and ×37 (r⁻⁴), still more than 58 orders below.

## Notes for the reviewer
- Repo commit read: d3de993 (pulled at the start of this run).
- Check block: run with my own `near` helper (abs(v − t) ≤ rel·|t|) under plain Python. It passes, in about 10 s. The project checker (run_checks.py, check_quotes.py, check_format.py) was **not run**.
- Quotations: every quoted string from [1] and [2] was string-searched in main-PRR.tex and FB_ISL_pdf.tex with my own script, and all were found. The two quotations from repository files are in `problems/gravitational-entanglement/README.md` and `partial/allowed-departure-and-runs.md`.
- Figure numbers in [1] are counted from the uncommented figure environments, with TeX labels given. Slip in [1]: the caption of fig:phifluc_dB says ∂B = 5 × 10⁶ T/m "(which is Δx = 30 µm)". Eq. delta_x gives 29 µm at 5 × 10⁵ T/m, as the fig:acc_phase caption says, so 5 × 10⁶ is 10× too large.
- Web searches (2, standard): (a) criticism or comment on 2307.07536: none found. The search turned up the trapped follow-up 2307.15743 and the precursor 2006.06931 (van de Kamp et al.), neither opened. (b) post-2020 Yukawa bounds near 10 µm: found levitated-microsphere limits (~10⁶–10⁷, Stanford 2412.13167) and the 2008 cantilever 1.4 × 10⁴ at 10 µm. Both are weaker than the envelope read here (3.1 × 10³ at 10 µm). Not opened.
- Downloads: arXiv e-print TeX of 2307.07536 and 2002.11761 (re-downloaded for the vector Fig. 5).
- Disclosures: `allowed-departure-and-runs`, `string-entangling-departure`, `quadratic-gravity-prediction` and all the departure-row files used here are by this account (codinhood), per their adding commits (e.g. d95187b, 7ada989, 628aa79). This file answers an open item of the first. It is not a fix to pending work: the claim handout shows no pending submission on 4348. My ghost range of 35.7 µm (finer reading) differs from the 35.9 µm in `quadratic-gravity-prediction`. I did not change that file.