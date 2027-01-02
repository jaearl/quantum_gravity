# zero-action-gravity: the logarithmic correction to black-hole entropy

- framework: zero-action-gravity, revision 4
- constraint: `bh-entropy`
- task: 3164
- author: codinhood, 5 December 2026

## Result

For an uncharged hole of size a, the framework's partition function has the term C ln(a/ℓ) with

$$C = \frac{1}{90}\left(2N_s + \tfrac{7}{2}N_w - 26N_v + 424\right),$$

where N_s, N_w, N_v count the real scalars, Weyl fermions and vectors lighter than ħ/(ac), and 424 is the metric's own loop. The value of ξ drops out.

| Light content | C | singlet, C − 3 |
|---|---|---|
| photon and metric (any astrophysical hole, no light hidden scalar) | 398/90 = 4.42 | 1.42 |
| the same with the 70 hidden scalars lighter than ħ/(ac) | 538/90 = 5.98 | 2.98 |
| every field massless, Standard Model with 3 ν_R and 70 scalars | 428/90 = 4.76 | 1.76 |
| every field massless, Standard Model with 3 ν_R only (the ξ option) | 288/90 = 3.20 | 0.20 |

This is the first black-hole number on which the framework's two ways of meeting its own condition differ: 70 hidden scalars add 14/9 to the coefficient for holes larger than their Compton wavelength, a Higgs ξ ≤ −2.15 (`development/kernel-poles-g16.md`, Result 2) adds nothing. It is not a test of the framework against general relativity: any theory with the same light fields and Einstein's equations at low energy gives the same C [1, Sec. 1]. **No verdict moves.**

## Conventions

- Euclidean signature; ħ = c = 1; a is the horizon radius, A = 4πa² for Schwarzschild, so ln a = ½ ln A up to a constant.
- Heat kernel of −(∇² + E) with bundle curvature Ω: its s⁰ coefficient in four dimensions is K₀ = (16π²)⁻¹ tr[(1/180) Riem² + (1/12) Ω_μν Ω^μν + ½E²] on a Ricci-flat background (the terms with Ricci or □ dropped; Vassilevich's a₄, arXiv:hep-th/0306138, Eq. 4.28, quoted from `development/induced-r3.md`, not reopened).
- Rule 2 of the proposal: ln Z = ½ ∫ ds/s Tr K for a real boson, with the lower limit s = ℓ²; a Dirac field enters as −½ ∫ ds/s Tr K of the squared operator, a Weyl field with half that.
- Sen's n_F counts Dirac fields [1, Eq. 1.2]; N_w = 2n_F.

## Calculation

**Step 1: the logarithm from the framework's own rule.** On a hole of size a the proper-time integral is cut below by ℓ² (rule 2) and above at s of order a² (in Sen's treatment by subtracting a reference hole of fixed size, so that s/a² stays small and the small-s expansion applies) [1, Sec. 2.3, Eq. 2.19]. The s⁰ term gives

$$\ln Z \supset \tfrac12\int_{\ell^2}^{a^2}\frac{ds}{s}\;\sum_i w_i\!\int\! d^4x\sqrt{g}\,K_0^{(i)} = C\,\ln\frac{a}{\ell},\qquad C=\sum_i w_i\!\int\! d^4x\sqrt g\,K_0^{(i)},$$

with w = +1 for bosons and −1 for fermions. The cutoff appears only inside the logarithm. With 1/G = (N₁ − g)/(12πℓ²) and N₁ − g = 58, ℓ = 1.24 Planck lengths, so replacing ℓ by the Planck length shifts ln Z by the constant 0.215 C and nothing else.

**Step 2: the integral.** On a Ricci-flat background only Riem² survives, and ∫ d⁴x √g Riem² = 64π² for the Euclidean black hole, whatever its mass and spin [1, Eq. 2.33 at Q = 0] (it is 32π² times the Euler number 2). A species whose K₀ is κ Riem²/(16π²) therefore contributes 4κ, or 360κ/90.

**Step 3: κ for each species**, from the formula under Conventions. The traces are evaluated in the check block on the Schwarzschild curvature in an orthonormal frame, where Riem² = 48 M²/r⁶.

| Species | dim | tr Ω² / Riem² | tr E² / Riem² | ghosts | 360 κ w |
|---|---|---|---|---|---|
| real scalar | 1 | 0 | 0 (E = −ξR = 0) | none | 2 |
| Weyl fermion | 2 | −¼ | 0 (E = −R/4 = 0) | none | 7/2 |
| vector | 4 | −1 | 0 (E = −Ric = 0) | −2 scalars | −26 |
| metric | 10 | −6 | 3 | −2 vectors (without their ghosts) | 424 |

- Scalar: κ = 1/180.
- Dirac: 4/180 − (1/12)(½) = −7/360, times w = −1. A Weyl field has half the trace: 7/720. This is the weight used in `induced-r3.md` (its a₂ cross-check, 7/4 per scalar).
- Vector: 4/180 − 1/12 = −22/360, less two scalar ghosts, −26/360.
- Metric: for symmetric h, Ω acts on both indices and E h_ab = 2R_a{}^c{}_b{}^d h_cd. The traces are −6 and 3 (computed, not quoted), giving 10/180 − 6/12 + 3/2 = 380/360; the two vector ghosts add 44/360. Total 424/360.

All four agree with Sen's Eq. 1.2, "2n_S − 26n_V + 7n_F … + 424", where "the last term 424 is the contribution from the graviton loop" [1].

**Step 4: which fields count.** A field of mass m contributes e^(−m²s) to its heat kernel, so its logarithm stops at s ≈ 1/m² instead of a²: it adds to C only if m ≪ 1/a, and otherwise gives a constant C_i ln(1/(mℓ)). For a hole of 3 km radius, ħc/a = 6.6 × 10⁻¹¹ eV. Of the known fields only the photon and the metric qualify (and a neutrino, if one is lighter than that: +7/180 each). The framework says nothing about the hidden scalars' masses (`requirements.md`, row 4), so both rows of the table are open; `scorecard/kerr-ringdown.md` already notes that scalars near 10⁻¹² eV meet superradiance limits.

**Step 5: entropy.** Converting ln Z to a number of states per unit mass removes a multiple of ln a that depends on the ensemble [1, Eqs. 3.12, 3.16, 3.21, as recorded in `sources/notes/1205.0971.md`]: C − 1 at fixed J₃, C with all angular momenta summed, C − 3 for rotationally invariant states.

$$S_{\rm singlet} = \frac{A}{4G} + (C-3)\,\ln\frac{a}{\ell} + \dots$$

For a hole of 3 km, ln(a/ℓ) = 88, so the term is of order 10² against A/4G ≈ 10⁷⁷.

```check
from fractions import Fraction as F
from math import log, sqrt, pi
from qg import seeley_dewitt as sd
R = {}                                   # Euclidean Schwarzschild, orthonormal frame, units M/r^3
for (a, b, v) in ((0, 1, 2), (0, 2, -1), (0, 3, -1), (1, 2, -1), (1, 3, -1), (2, 3, 2)):
    for (i, j, s1) in ((a, b, 1), (b, a, -1)):
        for (k, l, s2) in ((a, b, 1), (b, a, -1)):
            R[(i, j, k, l)] = F(s1 * s2 * v)
r = lambda a, b, c, d: R.get((a, b, c, d), F(0))
I = range(4)
assert all(sum(r(a, c, b, c) for c in I) == 0 for a in I for b in I)          # Ricci-flat
K = sum(r(a, b, c, d) ** 2 for a in I for b in I for c in I for d in I)
assert K == 48
trO_v = sum(r(a, b, m, n) * r(b, a, m, n) for a in I for b in I for m in I for n in I)
assert trO_v == -K                                                            # vectors
def tr(f):                               # trace of a linear map on symmetric tensors
    return sum(f({(a, b): F(1), (b, a): F(1)}, a, b) for a in I for b in I if a <= b)
ap = lambda f, h: {(a, b): f(h, a, b) for a in I for b in I}
sq = lambda f: (lambda h, a, b: f(ap(f, h), a, b))
Om = lambda m, n: (lambda h, a, b: sum(r(a, c, m, n) * h.get((c, b), 0) + r(b, c, m, n) * h.get((a, c), 0) for c in I))
E = lambda h, a, b: 2 * sum(r(a, c, b, d) * h.get((c, d), 0) for c in I for d in I)
assert sum(tr(sq(Om(m, n))) for m in I for n in I) == -6 * K and tr(sq(E)) == 3 * K
k = lambda dim, trO, trE2: F(dim, 180) + F(trO, 12) + F(trE2, 2)
s, v, d = k(1, 0, 0), k(4, -1, 0), -k(4, F(-1, 2), 0)
g = k(10, -6, 3) - 2 * v
assert [360 * x for x in (s, v - 2 * s, d, d / 2, g)] == [2, -26, 7, F(7, 2), 424]
# the same matter weights from the shared module (Riem^2 coefficient of a2, with statistics)
assert [360 * sd.STATISTICS[f] * sd.a2(f)["riem2"] for f in ("scalar", "dirac", "vector")] == [2, 7, -26]
C = lambda Ns, Nw, Nv: F(1, 90) * (2 * Ns + F(7, 2) * Nw - 26 * Nv + 424)
assert C(0, 0, 0) == F(212, 45)                                               # Sen, pure gravity
assert (C(0, 0, 1), C(70, 0, 1), C(74, 48, 12), C(4, 48, 12)) == (F(398, 90), F(538, 90), F(428, 90), F(288, 90))
assert C(70, 0, 1) - C(0, 0, 1) == F(14, 9)
l_over_lp = sqrt(58 / (12 * pi))
assert abs(l_over_lp - 1.240) < 1e-3 and abs(log(l_over_lp) - 0.215) < 1e-3
hbar_c, lp = 1.973269804e-7, 1.616255e-35                                     # eV m; m
assert abs(hbar_c / 3e3 - 6.6e-11) < 1e-12
assert abs(log(3e3 / (l_over_lp * lp)) - 88) < 0.5
```

## What it changes

- **`scorecard/bh-entropy.md`: verdict stays consistent.** Its sentence "the logarithmic coefficient: neither is in the repository" can be replaced by a pointer here. The coefficient is fixed by the light fields alone and is the same in any theory with them, so it supports no step towards the ¼; the routes up in that cell are untouched.
- **`synthesis/bh-entropy.md`** asks each approach for its logarithmic coefficient. The framework's answer is the table above, and it disagrees with the loop-quantum-gravity counts quoted by Sen (−2 ln a for singlets [1, Eq. 4.3]) for every row.
- **The two options differ by 14/9** when the hidden scalars are lighter than ħ/(ac). No observation reaches a term of order 10² in an entropy of 10⁷⁷, so this is bookkeeping, not a test.
- No other cell uses the number.

## What was tried and not done

- **The unimodular rule.** The 424 is for the full metric fluctuation. The framework integrates only tracefree fluctuations with volume-preserving gauge symmetry. Whether that changes the on-shell one-loop logarithm on a Ricci-flat background is not derived here, and the literature that claims the two agree on shell was not opened. This is the main gap.
- **Order in 1/N.** The matter terms and the metric loop are the same order as the metric's g = 16 in attack 5; the framework is "defined to this order only" (`proposal.md`, rule 2), so the metric loop is inside it. That the fluctuation operator is Einstein's below 1/ℓ rests on the induced action; Sen cites an argument that higher-derivative terms do not change the coefficient [1, Sec. 1], not checked.
- **Interactions.** Sen's formula is for fields "minimally coupled to gravity without any other interactions", with abelian vectors. The two "every field massless" rows ignore the gauge and Yukawa couplings and are formal; `sources/notes/1205.0971.md` records a later argument that dimensionless couplings shift the coefficient at higher loops (not opened). The astrophysical rows involve only free fields.
- **Zero modes and the ensemble terms** are taken from Sen, not rederived. Charged or extremal holes, and holes in a universe with Λ > 0 (where Sen finds no ln a from non-zero modes, Sec. 2.6 as recorded in the note), are not treated.

## Review notes (coordinator, on filing)

The check block now also reads the matter weights from `qg.seeley_dewitt.a2` (2, 7, −26 with statistics), which the module tests against Sen's Eq. 2.27; they agree with Step 3. The block passes the project checker. Superradiance (`development/superradiance.md`, under review) excludes light hidden scalars from 3.8 × 10⁻¹⁴ to 2 × 10⁻¹¹ eV; ħc/a for a 3 km hole is 6.6 × 10⁻¹¹ eV, so for a stellar hole the "70 hidden scalars light" row needs masses well below 6.6 × 10⁻¹¹ eV that also avoid that band: in practice below 3.8 × 10⁻¹⁴ eV (the sliver between 2 × 10⁻¹¹ eV and 6.6 × 10⁻¹¹ eV is not "well below").

## Sources

1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (ar5iv): Sec. 1 with Eq. 1.2, Eqs. 2.26, 2.27, 2.33, 2.34. Eqs. 3.12, 3.16, 3.21, 4.3 and Sec. 2.6 taken from `sources/notes/1205.0971.md`.
2. `proposals/zero-action-gravity/proposal.md` (revision 4), `requirements.md`, `scorecard/bh-entropy.md`, `scorecard/kerr-ringdown.md`, `development/induced-r3.md`, `attacks/codinhood-5.md`.
3. `synthesis/bh-entropy.md` (as quoted in the cell; not reopened).
