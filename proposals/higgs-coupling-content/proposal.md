# The Higgs curvature coupling that inflation needs is enough matter content for zero-action-gravity

- id: higgs-coupling-content
- kind: note
- status: speculative
- task: 3340 (opening, requirement 9)

## The idea
`zero-action-gravity` fails requirement 9 because the Standard Model alone gives its Newton constant the wrong sign: N₁ − g = 4 + 48 − 48 − 16 = −12. Its two repairs are 70 hidden scalars, or a Higgs curvature coupling ξ ≤ −2.15 chosen for the purpose. This note points out that the second repair does not need choosing. If inflation is driven by the Higgs field, or by the R² term its loop induces, the measured amplitude of the primordial fluctuations fixes the coupling at |ξ| between 4 × 10³ and 7 × 10⁴ [1, Eq. 13; 2, Eq. 34]. In the framework's sign convention that is ξ = −4 × 10³ to −7 × 10⁴: two thousand to thirty thousand times past the threshold. No new field is added, and one number that was free becomes fixed by data.

## Assumptions
1. Rules 1 to 3 and assumptions 5 and 6 of `proposals/zero-action-gravity/proposal.md` (revision 4), with the Standard Model and three right-handed neutrinos as the whole content.
2. The Higgs doublet has the coupling ξ_h H†H R with ξ_h > 0 in the convention of [1] (conformal value −1/6 there), which is ξ = −ξ_h in the framework's (conformal value +1/6). **Assumed.**
3. The primordial fluctuations come from the Higgs field or the induced spin-0 mode, as in [1, 2]. **Assumed**; it is what fixes ξ_h.
4. The framework's flat-space kernels can be used to match onto the action of [2]. **Argued** (Mathematical structure, step 2); not valid at the field values of inflation (What would kill it, 1).

## Mathematical structure
Write M_P for the reduced Planck mass, 1/G = 8πM_P², and L = ln(1/q) + 1.42 for the logarithm of the R² kernel at q = Q²ℓ² (the constant is computed from the form factor f_U of `development/kernel-poles-g16.md`).

1. **Newton's constant (derived, from the proposal's formula).** N₁ − g = 4(1 + 6ξ_h) − 16 = 24ξ_h − 12, so ℓ² = (N₁ − g)G/(12π) = ξ_h/(4π²M_P²) and the cutoff is 1/ℓ = 2πM_P/√ξ_h. The Higgs loop makes all but 10⁻⁴ of 1/G.
2. **The induced R² term (derived, leading logarithm).** D₀ = 1 + 36q𝓛_R/(N₁ − g) with 𝓛_R ≈ 4ξ²L/2. Matching to R + R²/(6M²), for which D₀ = 1 + Q²/M², gives M² = 1/(3ξ_hLℓ²) = 4π²M_P²/(3ξ_h²L). In the notation of [2, Eqs. 1, 47] (a term ξ_sR²/4 and m_φ² = M_P²/(3ξ_s)) that is

$$\xi_s = \frac{\xi_h^2 L}{4\pi^2},\qquad \frac{\xi_h^2}{\xi_s} = \frac{4\pi^2}{L}\approx 2.4\ \text{to}\ 2.9 .$$

3. **The amplitude (from [2, Eq. 34]).** ξ_h²/λ_h + ξ_s ≃ 2 × 10⁹, with λ_h the Higgs self-coupling at the scale of inflation. With step 2 this is one equation for ξ_h:

| λ_h at inflation | ξ_h | N₁ − g | 1/ℓ (GeV) | spin-0 resonance (GeV) | ξ_s |
|---|---|---|---|---|---|
| 0.13 | 1.6 × 10⁴ | 3.8 × 10⁵ | 1.2 × 10¹⁷ | 1.5 × 10¹⁴ | 9 × 10⁷ |
| 0.01 | 4.5 × 10³ | 1.1 × 10⁵ | 2.3 × 10¹⁷ | 5 × 10¹⁴ | 7 × 10⁶ |
| negative (induced R² drives inflation) | 6.9 × 10⁴ | 1.7 × 10⁶ | 5.8 × 10¹⁶ | 3.1 × 10¹³ | 2 × 10⁹ |

4. **The content condition (derived, with the kernels of `kernel-poles-g16.md`).** For the Standard Model 12q𝓛_C(q) is 39.5 at q = 1 and never exceeds 48.1 (its maximum, near q = 2; my script, scanned to q = 1000). So D₂ = 1 − 12q𝓛_C/(N₁ − g) has no zero on the Euclidean axis at all once N₁ − g > 49: here D₂ ≥ 0.9995. The spin-2 zero just above the cutoff, which every content in that file has, is gone. D₀ > 1 on the Euclidean axis because the ξ² term is positive.
5. **Perturbativity.** [2, Eq. 49] requires ξ_h²/ξ_s ≲ 4π for the theory with an R² term to stay weakly coupled up to the Planck scale; step 2 gives 2.4 to 2.9, without adjustment.

```check
from math import log, pi, sqrt
MP = 2.435e18                                   # GeV, reduced
assert 4 + 48 - 48 - 16 == -12                  # Standard Model alone
rows = {0.13: (1.57e4, 3.8e5, 1.2e17, 1.5e14), 0.01: (4.5e3, 1.1e5, 2.3e17, 5.4e14), None: (6.9e4, 1.7e6, 5.8e16, 3.1e13)}
for lam, (xi0, N0, c0, m0) in rows.items():
    L = 12.0
    for _ in range(60):                         # solve the amplitude condition with xi_s = xi^2 L / 4 pi^2
        xi = sqrt(2e9 / (1 / lam + L / (4 * pi ** 2))) if lam else sqrt(2e9 * 4 * pi ** 2 / L)
        q = 1 / (3 * xi * L)                    # resonance: M^2 l^2
        L = log(1 / q) + 1.423
    N = 24 * xi - 12
    cut = 2 * pi * MP / sqrt(xi)
    assert abs(xi / xi0 - 1) < 0.03 and abs(N / N0 - 1) < 0.05
    assert abs(cut / c0 - 1) < 0.03 and abs(sqrt(q) * cut / m0 - 1) < 0.04
    assert 2.3 < 4 * pi ** 2 / L < 3.0 < 4 * pi   # perturbativity, Ema Eq. 49
    assert 1 - 48.07 / N > 0.9995 and N / 39.6 > 2000
    assert abs(4 * (1 + 6 * xi) - 16 - N) < 1e-6
assert abs(49000 * sqrt(0.13) / 1.77e4 - 1) < 0.01  # Bezrukov & Shaposhnikov Eq. 13, for comparison
assert abs(9.4 / (2 * pi) - 1.5) < 0.01         # Higgs field at horizon exit, in units of 1/l
```

## What it has been checked against
- The framework's own conditions: sign of G, no spin-2 zero, D₀ > 1 (step 4).
- [1]'s value ξ_h ≃ 49000√λ_h = 1.8 × 10⁴ at λ_h = 0.13 agrees with the first row to 12 per cent ([1] and [2] use slightly different normalisations).
- Not checked: anything during inflation itself, the running of λ_h and ξ_h, reheating, the electroweak vacuum's stability. On the running, [1, Sec. 3] finds ξ(M_P) ≈ 2ξ(M_W) but a change of only δξ/ξ ≈ 0.2 across the inflationary region. [1, Sec. 3] also writes the induced one-loop term as ξ²R²/64π², with no logarithm, and calls it negligible for Higgs inflation. Step 2's leading-log coefficient is larger by a factor of order L, and where the two meet is not checked (jt's source check, task 4030).

## Requirements it meets
Only requirement 9 is claimed, and conditionally: the observed content suffices **if** assumption 3 holds. Requirement 1 gains a relation (ℓ in terms of M_P and ξ_h). Requirement 5's "origin of inflation" is named, not derived. The other rows are those of `proposals/zero-action-gravity/requirements.md`, unchanged.

## How it differs from existing approaches
Higgs inflation [1] and its R² completion [2] put M_P and ξ_s in by hand. That the Higgs loop itself generates the scalaron is published: Ema 2019 and Ema, Mukaida & van de Vis 2020 [3] (seen in search results, **not opened**), so step 2 is their result in this framework's variables, not a new one. What is added here: M_P is an output of the same loop, so ξ_h²/ξ_s is a number, and the value of ξ_h that data fixes is what the framework's content condition needs. Revision 4's "ξ option" used ξ = −2.15, the edge; this fixes ξ from data. Open questions it would close: the choice between the two contents, and `map/gaps.md`'s entry for requirement 9; it sharpens the finding on board post 2249 that nothing bounds ξ alone.

## What it predicts
- No hidden scalars: no extra relativistic species, no enhanced evaporation (`development/evaporation-rate.md` reverts to general relativity's numbers).
- Tensor-to-scalar ratio 0.003 and spectral index 0.97 [1].
- A broad spin-0 resonance between 3 × 10¹³ and 5 × 10¹⁴ GeV (width over mass about π/L = 0.2), and a cutoff of 6 × 10¹⁶ to 2 × 10¹⁷ GeV, a hundred times below the Planck mass.

## What would kill it
1. **Field values at the cutoff.** When the COBE scale exits the horizon (N ≃ 62) the Higgs field is 9.4M_P/√ξ_h [1, Sec. 2], which is 1.5/ℓ, so the W and top masses are near half the cutoff. Every kernel used here is for massless fields on flat space. If the induced action at those field values has no plateau, the mechanism fails. This is the main gap.
2. A measured tensor-to-scalar ratio above 0.01, or a spectral index excluding 0.96 to 0.97.
3. A demonstration that the resonance of step 2, which is broad here, does not restore unitarity as [2] and [3] find for the scalaron.
4. Any kill condition of `zero-action-gravity` itself.

## Sources
1. Bezrukov & Shaposhnikov 2008, "The Standard Model Higgs boson as the inflaton", arXiv:0710.3755. **Opened** (ar5iv): Eq. 1 and its footnote; Sec. 2, the paragraph containing Eq. 13 and the text after it. Whole TeX read for task 4030 (Sec. 3 on running and the induced R² term).
2. Ema 2017, "Higgs scalaron mixed inflation", arXiv:1701.07665. **Opened** in part (ar5iv): abstract, Eqs. 1, 34, 46, 47, 49.
3. Ema 2019, "Dynamical emergence of scalaron in Higgs inflation", arXiv:1907.00993; Ema, Mukaida & van de Vis 2020, arXiv:2002.11739. **Not opened**: abstracts as returned by one web search.
4. `proposals/zero-action-gravity/proposal.md`, `development/kernel-poles-g16.md` (kernels and thresholds), `development/de-sitter-scalar.md`, `development/unitarity.md` (title only). Disclosure: I wrote the proposal and both files named with results. The project checker was not run; the block runs in my own script. Prior work: one search of the repository for "Higgs inflation" (two unrelated hits) and one web search, which found [3]; I found no statement tying the inflationary ξ to an induced-gravity content condition, on that one search.
