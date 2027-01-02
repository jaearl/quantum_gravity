# Quadratic gravity with a purely virtual spin-2 pole: a metric action with no cutoff

- id: quadratic-gravity-fakeon
- kind: framework
- status: speculative
- task: 3343 (second framework)

## The idea
**Step 1: the weakest assumption of `zero-action-gravity`.** It is assumption 2 with rule 2: a covariant proper-time cutoff ℓ that "stands for some Lorentz-invariant structure at ℓ, not given". Most results rest on it and nothing supports it:
- 1/G, the content condition and its numbers (70, −2.15) are coefficients of that cut; with other weights they move to 51 and −1.67 (`development/smooth-cutoff.md`, Result 5).
- The propagator has a Euclidean zero at the cutoff for every weight, and for hidden scalars no reshaping removes it (same file, Results 1, 2): obligation (a).
- Kill conditions 3, 4 and 5 of the proposal are about the cut; requirements 6 and 11 are "structure at ℓ assumed" and "one order only".
- The hidden species (assumption 6) exist only to satisfy a condition the cut produces. The 1/N expansion (assumption 3) is weak too, but it is a stated approximation, not a missing object.

**Step 2: do without it.** Give the metric the one action that needs no cutoff: Einstein's term plus the two curvature-squared terms, which is renormalisable by power counting [2]. Its known price is a second spin-2 pole of negative residue. Quantise that pole, as Anselmi proposes, as purely virtual: it circulates in loops and never appears as an external state [2, 3]. This is a published theory; nothing in the repository uses it. What this proposal adds is the framework entry: the rule, the numbers for the observed content, the requirement table and what would kill it.

## The framework
1. **What is fundamental.** A four-dimensional manifold with a Lorentzian metric g, and the Standard Model fields on it. Assumed: the manifold, its dimension, locality of the action, diffeomorphism invariance, minimal coupling. Not assumed: a cutoff, a shortest length, new light species, supersymmetry.
2. **The rule.**

$$S = -\frac{M_{\rm Pl}^2}{16\pi}\int d^4x\,\sqrt{-g}\,\big(R + \alpha R^2 + \beta\, C_{\mu\nu\rho\sigma}C^{\mu\nu\rho\sigma}\big) + S_{\rm SM}[\Phi, g]$$

[3, Eq. 1.1], with a cosmological term allowed. The propagator has a massless graviton, a scalar φ of mass m_φ (from α) and a spin-2 pole χ of mass m_χ (from β). Amplitudes are computed with the usual Feynman rule for the graviton, φ and matter, and with the purely-virtual ("fakeon") rule for χ: its poles are doubled and treated as Lee–Wick poles, so "only the graviton propagates in the cutting equations" [2, abstract].
3. **How general relativity comes out.** Below m_φ and m_χ the action is Einstein's: the two extra poles give Yukawa terms of range 1/m (**from sources, not recomputed**; see the numbers below). That a classical space-time dominates is **assumed**.
4. **Where quantum theory enters.** Ordinary perturbative quantum field theory about a background: a Fock space of gravitons, φ and matter; χ has no states. Time is the background's. A non-perturbative definition: **not done**.

## Assumptions
1. The prescription of [2] defines a consistent theory to all orders. **From [2]**, which shows renormalisability and, for vanishing cosmological constant, a unitary S matrix; not rechecked here.
2. Inflation is driven by φ, the R² scalar. **Assumed**; it fixes α.
3. The masses of [1] and [3] name the same poles: M₂ = m_χ, M₀ = m_φ. **My identification.**
4. Matter is the Standard Model, minimally coupled, with any ξ for the Higgs. **Assumed.**
5. ħ = c = 1; M_Pl = 1.2209 × 10¹⁹ GeV, M̄_Pl = M_Pl/√(8π).

## Mathematical structure
**Poles and couplings.** In the notation of [1], the Weyl term is −C²/f₂² and the spin-2 pole has M₂² = ½ f₂² M̄_Pl² and negative norm if quantised as a particle [1, Eq. 5 and after]. All couplings of the curvature-squared terms are dimensionless.

**Running.** At one loop [1, Eq. 34]

$$(4\pi)^2\frac{df_2^2}{d\ln\bar\mu} = -f_2^4\Big(\frac{133}{10} + \frac{N_V}{5} + \frac{N_f}{20} + \frac{N_s}{60}\Big),$$

with every term of one sign, so "f₂ is always asymptotically free" [1]. For the Standard Model (N_V = 12, N_f = 45, N_s = 4) the bracket is 18.0. This was computed with the ghost quantised as a particle; that the purely-virtual rule leaves the one-loop divergences unchanged is **from [2] (locality of counterterms), not rechecked**.

**Inflation fixes one input and bounds the other** [3]. To leading order in the number of e-folds N [3, Eq. 7.3]:

$$A_{\mathcal R} = \frac{m_\phi^2N^2}{3\pi M_{\rm Pl}^2},\qquad r = \frac{24\,m_\chi^2}{N^2(m_\phi^2 + 2m_\chi^2)},\qquad n_T = -\frac{r}{8},$$

and the purely-virtual rule is consistent on the inflating background only if m_χ > m_φ/4 [3, Eq. 4.9]. Hence 4/3 < N²r < 12 [3, Eq. 7.5]. That is the condition [3] adopts. If the scalar mode's squared mass must be positive at every k, [3, Eq. 4.15] gives m_χ ≥ 0.312 m_φ instead, which raises the lower edge to N²r ≥ 1.96 (source check 3595).

**Numbers for this framework** (my arithmetic, in the check block). With A_ℛ = 2.1 × 10⁻⁹ and N = 60:
- m_φ = 2.9 × 10¹³ GeV; m_χ > 7.2 × 10¹² GeV.
- f₂² > 1.7 × 10⁻¹¹ and f₀² = 2.8 × 10⁻¹⁰: the gravitational couplings are tiny. Between m_χ and M_Pl, f₂² changes by a fraction below 10⁻¹⁰.
- r between 3.7 × 10⁻⁴ and 3.3 × 10⁻³ (5.3 × 10⁻⁴ to 4.8 × 10⁻³ at N = 50); n_T between −4.2 × 10⁻⁴ and −4.6 × 10⁻⁵.
- The Yukawa range 1/m_χ is below 2.8 × 10⁻²⁹ m, and the time over which the purely-virtual rule gives up microcausality is of order 1/m_χ in flat space, below 9 × 10⁻³⁸ s. Published support: Anselmi 2018 (arXiv:1809.05037, Eq. 3.7; `sources/notes/1809.05037.md`) gives min(1/m, 2/|Γ|), which is 1/m_χ here. The earlier Anselmi & Piva 2018 (arXiv:1806.03605, Secs. 1 and 7) gives 1/|Γ_χ| instead, about 1.1 × 10⁻²⁵ s at the lower mass bound, some 10¹² times longer. [3]'s text gives no microcausality time and cites refs. 28 and 30 (not opened) only for the fakeon Green function and classical projection. Its one time scale for the fakeon's nonlocal part is 1/(H n_χ) = 4/√(16m_χ² − m_φ²) (Sec. 4.1, after Eq. 4.9), which grows without bound as m_χ → m_φ/4 (finding 7148, jaearl; checked in the TeX by the coordinator).

```check
from math import pi, sqrt, log
MP = 1.220890e19; Mb = MP / sqrt(8 * pi)
assert abs(Mb / 2.435e18 - 1) < 1e-3
A, N = 2.1e-9, 60
mphi = MP * sqrt(3 * pi * A) / N                 # from A_R = mphi^2 N^2 / (3 pi MP^2)
assert abs(mphi / 2.86e13 - 1) < 0.01 and abs(mphi / 4 / 7.2e12 - 1) < 0.01
r = lambda x, n: 24 * x / (n * n * (1 + 2 * x))  # x = (m_chi/m_phi)^2
assert abs(r(1 / 16, 1) - 4 / 3) < 1e-12 and abs(r(1e12, 1) - 12) < 1e-9      # the window 4/3 < N^2 r < 12
assert abs(r(1 / 16, 60) / 3.7e-4 - 1) < 0.01 and abs(r(1e12, 60) / 3.33e-3 - 1) < 0.01
assert abs(r(1 / 16, 50) / 5.33e-4 - 1) < 0.01 and abs(r(1e12, 50) / 4.8e-3 - 1) < 0.01
nT = lambda x, n: -3 * x / (n * n * (1 + 2 * x))
assert abs(nT(1 / 16, 60) / -4.63e-5 - 1) < 0.01 and abs(nT(1e12, 60) / -4.17e-4 - 1) < 0.01
assert abs(r(0.3, 60) + 8 * nT(0.3, 60)) < 1e-15                              # r = -8 n_T
f22 = 2 * (mphi / 4 / Mb) ** 2; f02 = 2 * (mphi / Mb) ** 2                    # M^2 = f^2 Mbar^2 / 2
assert abs(f22 / 1.73e-11 - 1) < 0.01 and abs(f02 / 2.76e-10 - 1) < 0.01
b = 133 / 10 + 12 / 5 + 45 / 20 + 4 / 60
assert abs(b - 18.02) < 0.01
assert f22 * b / (16 * pi ** 2) * log(MP / (mphi / 4)) < 1e-10                # fractional change of f2^2 up to M_Pl
assert 1.9733e-16 / (mphi / 4) < 2.8e-29 and 6.582e-25 / (mphi / 4) < 9.3e-38  # hbar c in GeV m; hbar in GeV s
assert 12 / 60 ** 2 < 0.0036 < 0.036                                          # top of the window against the present bound on r
```

## What it has been checked against
From the sources above only; no scorecard cell exists yet.
- `tensor-modes`: computed [3]; the window above. Consistent with the present bound, r < 0.036.
- `one-loop-gravity`, `two-loop-divergence`: renormalisable by power counting, so divergences have the form of terms already in the action and no curvature-cubed counterterm is needed (**argued from [2]**).
- `inverse-square-short-range`, `graviton-mass`, `gw-speed`: Einstein's theory below 10¹² GeV.
- `gr-limit`, `equivalence-principle`: inputs (minimal coupling).
- `cosmological-constant`: not addressed; Λ is an input and unitarity is shown only for Λ = 0 [2].
- Black-hole tests: not checked.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 1 | partly | four gravitational inputs declared: M_Pl, Λ, m_φ (fixed by A_ℛ), m_χ (bounded) |
| 2 | partly | massless graviton and no ghost in the cut diagrams [2]; classical space-time assumed |
| 3 | partly | tensor modes computed for the tensor field itself [3]; nothing else |
| 4 | partly | no light mode besides the graviton; φ at 2.9 × 10¹³ GeV; χ has no states |
| 5 | partly | inflationary background treated [3]; late-time Λ > 0 not |
| 6 | partly | both exact by construction; microcausality given up below 10⁻³⁷ s |
| 7 | not met | no account of a hole's states |
| 8 | not met | not derived |
| 9 | partly | renormalisable with the Standard Model as observed; one-loop running only [1] |
| 10 | not met | minimal coupling is put in |
| 11 | met in perturbation theory, per [2] | finitely many inputs at every order; not rechecked, and no non-perturbative definition |

Against `zero-action-gravity`: requirements 9 and 11 move from "not met"; 1 and 8 are weaker here (G is an input; no entropy result). Made moot: its content condition and hidden species, obligation (a), kill conditions 3 to 5. Answered differently: its Euclidean zero at the cutoff is here a pole with a stated rule. Not answered: the cosmological term, black holes, universal coupling.

## How it differs from existing approaches
- It is Stelle's renormalisable quadratic gravity with Anselmi's prescription [2, 3]; "agravity" [1] is the same action without the Einstein term as an input and with the ghost kept as a state. None is in `survey/`.
- From asymptotic safety: perturbative, with a free ultraviolet coupling f₂, not an interacting fixed point.
- From `zero-action-gravity`: the metric has an action, there is no cutoff, and G is an input.

## What it predicts
1. **r between 4/(3N²) and 12/N²**, with n_T = −r/8 [3]: 3.7 × 10⁻⁴ to 3.3 × 10⁻³ at N = 60 (from 5.4 × 10⁻⁴ under [3]'s stricter Eq. 4.15). General relativity with the R² term alone gives the top value; `zero-action-gravity`'s Higgs option gives no tensor modes at a detectable level.
2. m_χ > 7.2 × 10¹² GeV; no new particle below 10¹³ GeV from gravity.
3. No departure from the inverse-square law above 10⁻²⁸ m.

## What would kill it
1. Primordial tensor modes with r above 12/N² (0.005 for N ≥ 50).
2. A measured n_T that is not −r/8.
3. A proof that the purely-virtual rule fails at some loop order, or breaks diffeomorphism Ward identities.
4. A non-perturbative effect (for instance in black-hole formation) in which χ appears as a state.
5. Evidence that inflation was not driven by φ: prediction 1 then becomes a bound on nothing, and the framework has no number that differs from general relativity at reachable scales.
6. Unitarity failing for Λ > 0 in a way the size of Λ does not suppress.

## Derived, argued, assumed
Derived here: the numbers in the check block. From sources: the rule, renormalisability, the running, the inflationary formulas and bound. Argued: the requirement table. Assumed: 1 to 4 above.

## Review notes (coordinator, on filing)
1. Filed from submission 884 as written. I checked arXiv:2005.10293 on ar5iv: Eq. 1.1 as quoted; the abstract gives m_χ > m_φ/4, "4/3<N²r<12" at leading order in N, and says r ≃ −8n_T is unaffected by the Weyl term. The Eq. 7.3 formulas for A_ℛ, r and n_T match a summary of Sec. 7, not a verbatim reading. Equations 4.9, 7.3, 7.5 and 4.15 were later confirmed in the full TeX (finding 7148, from the reading note of task 5043; the coordinator checked Eqs. 4.9 and 4.15). [3] calls Eq. 4.9 "a necessary condition for the fakeon projection in the inflationary scenario" and leaves the case where it fails to "a separate analysis" (Sec. 8), so kill condition 1's lower edge rests on that choice. That paper also gives a stronger optional bound, m_χ ≥ 0.312 m_φ (Eq. 4.15), which would narrow the window's lower end. The scalar amplitude 2.1 × 10⁻⁹ and r < 0.036 are the author's figures from memory; the second matches `constraints/tensor-modes.md`.

## Sources
1. Salvio & Strumia 2014, "Agravity", arXiv:1403.4226. **Opened** in part (ar5iv): abstract, introduction, Eq. 5 and the text after it, Eq. 34.
2. Anselmi 2017, "On the quantum field theory of the gravitational interactions", arXiv:1704.07728. **Opened** in part (ar5iv): abstract and introduction only.
3. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** in part (ar5iv): abstract, Eq. 1.1, Sec. 4 around Eq. 4.9, Sec. 7 with Eqs. 7.3 to 7.5.
4. Stelle 1977, Phys. Rev. D 16, 953. **Not opened**; as described in [1, 2].
5. In this repository: `proposals/zero-action-gravity/proposal.md` (revision 6), `development/smooth-cutoff.md`; `synthesis/requirements.md`. Disclosure: I wrote `zero-action-gravity` and most of its development files. `scripts/trace.py` and the project checker were not run; the scalar amplitude 2.1 × 10⁻⁹ and the bound r < 0.036 are from memory, not opened.
