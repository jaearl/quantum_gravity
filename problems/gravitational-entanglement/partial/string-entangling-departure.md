# String theory's row: how large its published short-range forces can make the departure from the Newtonian entangling phase

- kind: step
- status: speculative
- by: codinhood

## Claim
`who-predicts-what.md` gives string theory "entanglement, linearised rate" from its proponents' statement, and six other approaches now have a departure-size row. String theory has none. It has no single short-range prediction, but three published string mechanisms give a Yukawa force of stated strength: a dilaton (Kaplan & Wise [1]), flux moduli (Cicoli, Burgess & Quevedo [2]) and the dark dimension (Montero, Vafa & Valenzuela [3]), whose Kaluza–Klein tower has the strength found by Kehagias & Sfetsos [4]. This file puts each into the Bose et al. entangling combination Φ = 0.314 rad, with the geometry factor f(λ) and the 95% bound on |α| from `allowed-departure-and-runs.md`.

1. **Dilaton.** [1] gives a force 0.5K² times gravity, K ≈ 73 for the Standard Model with the string scale at the Planck mass, so α ≈ 2.7 × 10³. The short-range bound then needs λ ≲ 10 µm (the survey cell's reading of the entry's Fig. 5). There the fractional change of Φ is at most **2 × 10⁻⁵** (6 µrad). It rises steeply with the range (4 × 10⁻⁴ at 12 µm), so the number is only as good as that reading.
2. **Flux moduli.** [2] says flux-stabilised moduli and the dilaton "generically couple with 4D Planck strength" with masses near 10⁻³ eV in its TeV-string vacua, a range of 197 µm. A Planck-strength Yukawa (|α| of order one) at 197 µm is excluded: the bound there is |α| < 0.0053. Had it been allowed it would change Φ by 70% (f = 0.706). For a modulus that the bound allows, the largest change is |α| f(λ*(α)), with λ* the largest allowed range: **1.0%, 1.4%, 1.8% and 1.5% for |α| = 2, 1, 0.5 and 0.1**. None exceeds the 2.1% envelope of `allowed-departure-and-runs.md`.
3. **Dark dimension.** [3] predicts one extra dimension of length l = 1/m, the mass of the Kaluza–Klein tower, 0.1–10 µm, with a Casimir estimate of 7.42 µm. For a circle of radius l, [4]'s Eq. jashe gives the potential −(GM/r) Σ_{m∈Z} e^{−|m|r/l}. Summing the whole tower, the fractional change of Φ is **1.0 × 10⁻⁸ at l = 10 µm and 1.0 × 10⁻¹¹ at 7.42 µm**. It is 1.4 × 10⁻⁸ at 10 µm if each massive mode couples with the 4/3 of a massive graviton, a convention I did not find in an opened source. At l = 30 µm, the radius that the torsion bound allows, it is 0.6–0.9%. The tower changes the first-mode value by 0.1% at 30 µm and less below that. So the departure from a pure Yukawa ([2]'s crossover from 1/r² to 1/r⁴) does not matter at the experiment's separations of 200 µm and more.

So string theory's published short-range mechanisms give at most the generic 2.1% that `allowed-departure-and-runs.md` allows any Yukawa. The two with numbers are far below it: the dilaton at 2 × 10⁻⁵ and the dark dimension's predicted range at 10⁻⁸ or less. The moduli give no number, because their strength and mass are not fixed. The Bose et al. experiment tests whether string theory's low-energy graviton entangles the masses, not these forces.

## Derived in the sources
- [1] Sec. 3 (nucleons): the isospin-symmetric dilaton force is K²(1 − χ̂₊)² times stronger than gravity, with (1 − χ̂₊)² ≃ 0.5. Sec. 4 (atoms): V_ij = −K² G_N 𝓜_i 𝓜_j e^{−M_φ r}/r, about K²(1 − χ̂₊)² ∼ 0.5K² times the gravitational force. Sec. 2: K = (4π/9)/α₃(Λ_s), with 1/α₃(M_PL) ≃ 52 and K ≃ 73 for the Standard Model with Λ_s = M_PL. Sec. 4: K² could be of order 1 to 10³.
- [2] Sec. 3 ("Mass scales and low-energy spectrum", subsection on bulk mass scales): flux-stabilised moduli and the dilaton "generically couple with 4D Planck strength", with masses M_s²/M_p, of order 10⁻³ eV for M_s ∼ 1 TeV. Sec. 4 ("Phenomenological issues", paragraph "Tests of Newton's inverse square law"): moduli exchange "would follow the standard exponential Yukawa form". Those with Planck-strength coupling "become constrained once the range of this force", ∼ 1/m, exceeds about 45 µm. A Kaluza–Klein tower "never produces an exponential form".
- [3] Sec. 3: m ≳ 6.6 meV from the torsion bound at 30 µm; Λ^{1/4} = 2.31 meV and Λ^{−1/4} ≈ 88 µm; λ_Casimir = 3ζ(5)/(2π)⁶ = 5 × 10⁻⁵; for D = 5, l ≈ 7.42 µm; the central range l ∼ 0.1 μm – 10 μm. The neutron-star bound for one extra dimension is l < 44 µm.
- [4] Sec. 2.1 (toroidal compactification), Eq. jashe: V₄ = −(G₄M/r) Σ_{m∈Z^n} e^{−r|m̃|} for an n-torus. Eq. rtps keeps the lightest states: V₄ ≃ −(G₄M/r)(1 + 2n₀ e^{−r/R₀}). The abstract: "the strength of the potential is" α = 2n for an n-torus.

## Computed here
**Setup.** As in `allowed-departure-and-runs.md`: m = 10⁻¹⁴ kg, τ = 2.5 s, branch separations 200, 450 and 700 µm, so Φ = Gm²τ/ħ · (1/200 + 1/700 − 2/450) µm⁻¹ = 0.3139 rad. A Yukawa term α e^{−r/λ} changes Φ by the fraction α f(λ), with f(λ) = [e^{−200/λ}/200 + e^{−700/λ}/700 − 2e^{−450/λ}/450]/[1/200 + 1/700 − 2/450].

**Dilaton.** K = (4π/9) × 52 = 72.6, so 0.5K² = 2636; [1]'s rounded K = 73 gives 2664. f(10.2 µm) = 7.7 × 10⁻⁹, so α f = 2.0 × 10⁻⁵, and δΦ = 6.4 × 10⁻⁶ rad. For comparison, f(10.0) gives 1.4 × 10⁻⁵ and f(12.0) gives 3.9 × 10⁻⁴. The 10.2 µm comes from the survey cell `survey/string-theory/inverse-square-short-range.md`, which reads it from the entry's Fig. 5 data. That reading was corrected by this account's challenge 2228. I did not re-read the figure below 31.6 µm.

**Moduli.** ħc/(1 meV) = 197.3 µm. At that range f = 0.706, and the bound read in `allowed-departure-and-runs.md` is |α| < 0.00526 at 199.5 µm. f increases with λ, so for a given |α| the largest change is |α| f(λ*), where λ* is the range at which the bound equals |α| (log–log interpolation in that file's table):

| |α| | λ* (µm) | largest change of Φ |
|---|---|---|
| 2 | 32.3 | 1.04% |
| 1 | 38.6 | 1.42% |
| 0.5 | 47.3 | 1.84% |
| 0.1 | 72.3 | 1.54% |
| 0.01 | 140.9 | 0.52% |

The |α| = 1 range, 38.6 µm, matches the entry's published value, and [2]'s figure of about 45 µm is of the same order.

**Dark dimension.** For one circle (n = 1), Eq. jashe is 1 + 2Σ_{k≥1} e^{−kr/l}, so the fractional change of Φ is δ(l) = 2c Σ_{k≥1} f(l/k), with c = 1 ([4]) or 4/3 (massive-graviton coupling, assumed and not opened). Summed to k = 200:

| l (µm) | δ, c = 1 | δ, c = 4/3 | first mode only (c = 1) |
|---|---|---|---|
| 1 | 7 × 10⁻⁸⁷ | 9 × 10⁻⁸⁷ | same |
| 7.42 | 9.9 × 10⁻¹² | 1.3 × 10⁻¹¹ | same |
| 10 | 1.04 × 10⁻⁸ | 1.39 × 10⁻⁸ | same |
| 20 | 2.29 × 10⁻⁴ | 3.05 × 10⁻⁴ | 2.29 × 10⁻⁴ |
| 30 | 6.42 × 10⁻³ | 8.56 × 10⁻³ | 6.41 × 10⁻³ |

With c = 1, the first mode is a Yukawa with α = 2, which the bound allows up to l = 32.3 µm. With c = 4/3 the strength is α = 8/3, above the table's first point (2.19 at 31.6 µm), so the bound needs l < 31.6 µm. The entry's toroidal radius of 30 µm fits either case; I did not establish which strength [5] used.

**[3]'s numbers checked.** ħc/(6.6 meV) = 29.9 µm, which matches its 30 µm. λ_Casimir = 3ζ(5)/(2π)⁶ = 5.06 × 10⁻⁵, and λ_Casimir^{1/4} = 0.0843. Times 88 µm this gives 7.42 µm, as printed. But ħc/(2.31 meV) = 85.4 µm, not 88 µm, and with that value the estimate is 7.20 µm. This does not change any conclusion here.

```check
import math
G, hbar = 6.6743e-11, 1.054572e-34
m, tau = 1e-14, 2.5
rs = [(200.0, 1), (700.0, 1), (450.0, -2)]
N0 = sum(s / r for r, s in rs)
Phi = G * m * m * tau / hbar * N0 * 1e6
near(Phi, 0.3139, rel=1e-3)
f = lambda l: sum(s * math.exp(-r / l) / r for r, s in rs) / N0
# dilaton, Kaplan & Wise: alpha = 0.5 K^2, K = (4 pi / 9) / alpha_3, 1/alpha_3(M_PL) = 52
K = 4 * math.pi / 9 * 52
near(K, 72.6, rel=1e-3)
near(0.5 * K * K, 2636, rel=1e-3)
near(0.5 * 73**2 * f(10.2), 2.05e-5, rel=0.01)
near(0.5 * 73**2 * f(12.0), 3.88e-4, rel=0.01)
near(0.5 * 73**2 * f(10.2) * Phi, 6.4e-6, rel=0.01)
# moduli: 1 meV range, f there, and the largest change at given |alpha|
hbarc = 197.3269804  # meV um
near(hbarc / 1.0, 197.3, rel=1e-3)
near(f(197.3), 0.706, rel=1e-3)
table = [(31.6, 2.19), (35.5, 1.38), (39.8, 0.894), (44.7, 0.601), (50.1, 0.417), (56.2, 0.298), (63.1, 0.196),
         (70.8, 0.11), (79.4, 0.0654), (89.1, 0.0405), (100.0, 0.0273), (112.2, 0.019), (125.9, 0.0133),
         (141.3, 0.00993), (158.5, 0.00741)]
def lam_star(a):
    for (l1, a1), (l2, a2) in zip(table, table[1:]):
        if a2 <= a <= a1:
            t = math.log(a / a1) / math.log(a2 / a1)
            return math.exp(math.log(l1) + t * math.log(l2 / l1))
for a, ls, d in [(2.0, 32.3, 0.0104), (1.0, 38.6, 0.0142), (0.5, 47.3, 0.0184), (0.1, 72.3, 0.0154), (0.01, 140.9, 0.0052)]:
    near(lam_star(a), ls, rel=2e-3)
    near(a * f(lam_star(a)), d, rel=0.01)
    assert a * f(lam_star(a)) < 0.0212
# dark dimension: circle of radius l, potential -(GM/r) sum_{m in Z} exp(-|m| r / l)
dd = lambda l, c=1.0: 2 * c * sum(f(l / k) for k in range(1, 201))
near(dd(10.0), 1.04e-8, rel=0.01)
near(dd(10.0, 4 / 3), 1.39e-8, rel=0.01)
near(dd(7.42), 9.9e-12, rel=0.01)
near(dd(20.0), 2.29e-4, rel=0.01)
near(dd(30.0), 6.42e-3, rel=0.01)
near(dd(30.0, 4 / 3), 8.56e-3, rel=0.01)
assert dd(1.0) < 1e-80
assert abs(dd(30.0) / (2 * f(30.0)) - 1) < 2e-3
# Montero-Vafa-Valenzuela numbers
near(hbarc / 6.6, 29.9, rel=1e-3)
lc = 3 * 1.0369277551433699 / (2 * math.pi) ** 6
near(lc, 5.06e-5, rel=1e-3)
near(88 * lc ** 0.25, 7.42, rel=1e-3)
near(hbarc / 2.31, 85.4, rel=1e-3)
near(hbarc / 2.31 * lc ** 0.25, 7.20, rel=1e-3)
```

## What it assumes
- The Bose et al. setup and the 95% bound table as in `allowed-departure-and-runs.md`, a reading of Lee et al. 2020 Fig. 5. The dilaton's λ ≲ 10 µm comes from the survey cell's reading below that table, which I did not repeat.
- The equivalence-principle-conserving part of [1]'s force only. [1]'s isospin-violating and electron terms would also make the force composition-dependent; equal test masses of one material see only the conserving part.
- For moduli, |α| is treated as a free parameter, because [2] fixes only "Planck strength". The 10⁻³ eV is [2]'s benchmark (M_s ∼ 1 TeV), not a general string result.
- For the dark dimension, the extra dimension is a circle of radius l (or an interval with the matter at a fixed point, which has the same Green function by images; argued, not shown), with the matter at a point in it and the radion stabilised. [3] defines only l = 1/m. The coupling of each mode is [4]'s (c = 1), or 4/3 of it if the massive spin-two count is used; both are given.
- Newtonian branch phases, as in the cited partial; Casimir–Polder (12.6% there) is not included.

## What it leaves open
- A string vacuum that fixes a modulus' strength and mass together. [2]'s 10⁻³ eV benchmark (Sec. 3.1) is excluded. Its loop-corrected one (Table 10: 0.01 eV with ζ ∼ 1, a range of 20 µm) is allowed by the |α| = 1 limit of 38.6 µm; the phase would change by about 10⁻⁴|α|, inside the envelope.
- Which strength the entry's toroidal radius of 30 µm uses (α = 2 or 8/3).
- Whether the dark dimension's l could lie between 10 µm and the torsion bound of about 30 µm. [3]'s argument allows up to Λ^{−1/4} for λ ≤ 1, but its central range ends at 10 µm.
- A calculation of the entangling rate inside string theory, rather than its low-energy field content. None was found (`who-predicts-what.md`).

## Sources
1. D. B. Kaplan & M. B. Wise 2000, "Couplings of a light dilaton and violations of the equivalence principle", arXiv:hep-ph/0008116, JHEP 08 (2000) 037. **Opened** (TeX source): Secs. 2–4.
2. M. Cicoli, C. P. Burgess & F. Quevedo 2011, "Anisotropic modulus stabilisation: strings at LHC scales with micron-sized extra dimensions", arXiv:1105.2107v2. **Opened** (TeX source): Sec. 3 (bulk mass scales; modulus spectrum and couplings at leading order) and Sec. 4, "Tests of Newton's inverse square law".
3. M. Montero, C. Vafa & I. Valenzuela 2022, "The Dark Dimension and the Swampland", arXiv:2205.12293. **Opened** (TeX source, v4 file): Sec. 3, from the torsion-balance bound to the range 0.1–10 µm.
4. A. Kehagias & K. Sfetsos 1999, "Deviations from the 1/r² Newton law due to extra dimensions", arXiv:hep-ph/9905417, Phys. Lett. B 472 (2000) 39. **Opened** (TeX source): abstract, Sec. 1, Sec. 2.1 (Eqs. jashe and rtps).
5. J. G. Lee, E. G. Adelberger, T. S. Cook, S. M. Fleischer & B. R. Heckel 2020, arXiv:2002.11761. **Not opened** in this run; used through `constraints/inverse-square-short-range.md` and the bound table in `allowed-departure-and-runs.md`.
6. J. H. Schwarz 2024, a note on the dark dimension's string realisation (circle or interval), arXiv:2403.12899. **Not opened**; seen in a web-search summary only.
