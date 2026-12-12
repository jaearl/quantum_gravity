# Attack: has it been done?

Target: `rotating-ringdown-estimate`. **Outcome: needs a stated change.** For the Hayward model the estimate is published, with a full test-field spectrum behind it, and agrees with the proposal in sign and size. For the rotating Bonanno–Reuter model I found no published frequency. One input constant is superseded.

## 1. The constants

The proposal says: "Bonanno–Reuter G(r), with w = ω̃ l_P²/M² and ω̃ = 118/(15π) ≈ 2.5 [1]", and uses 9/2.

Bonanno & Reuter 2000, arXiv:hep-th/0002196 (ar5iv text, Secs. III–IV): Eq. 3.14 gives γ = 9/2; Eq. 3.22 gives ω̃ = 118/(15π), fixed by matching to Donoghue's 1994 correction to Newton's potential (their Eq. 3.21). Both are quoted correctly.

But the matched number has since been corrected. This project's library entry `newton-quantum-correction` accepts 41/(10π) = 1.305 and records that the 1994 value came from an algebraic error. Matched to that, ω̃ halves, and the first row of the size table becomes 1.2 × 1.305 × 2.8 × 10⁻⁸⁰ = 4 × 10⁻⁸⁰, not 8 × 10⁻⁸⁰. Nothing else changes.

## 2. The coefficients

I ran the proposal's script unchanged (Python 3, numpy, scipy). It returns, per unit parameter:

| Spin | BR δΩ/Ω | BR δτ/τ | Hayward δΩ/Ω | Hayward δτ/τ |
|---|---|---|---|---|
| 0 | 0.278 | 0.408 | 0.0741 | 0.148 |
| 0.68 | 1.181 | 2.711 | 0.359 | 0.964 |
| 0.75 | 1.561 | 3.956 | 0.484 | 1.403 |

These are the proposal's table. At zero spin, by hand: the light ring is a stationary point of Ω² = f/r², so to first order δΩ/Ω = −(27/2)(2δm/27) = −δm at r = 3. For BR, δm = −w(3 + 9/2)/27, giving 5/18 = 0.2778. For Hayward, δm = −2L²/27, giving 2/27 = 0.0741. Both match.

## 3. Prior work

**Peng & Huang 2025, arXiv:2504.21460v1 (HTML text: Secs. 2 and 4, conclusions).** Massless scalar quasinormal modes, by a matrix method and third-order WKB, and equatorial Lyapunov exponents, for the rotating Hayward metric with mass function M r³/(r³ + g³) (their Eqs. 1–2). That is the proposal's metric with 2ML² = g³. They report for a = 0.2, ℓ = m = 1, g = 0.7: "the real part … has about 1.9% increase, and the imaginary part has about 4.1% increase", and call the effect of g "percent-level".

The proposal's script at the same point (a = 0.2, L² = 0.7³/2 = 0.1715, not linearised): δΩ/Ω = +1.94%, δλ/λ = −4.39%. So the light-ring estimate reproduces a published spectrum to 0.04 points in frequency and 0.3 points in damping, with the same sign: their "increase" of Im ω (time dependence e^{−iωt}) is slower decay, as their Table 6 shows (source check 3918). I saw no value at spin 0.68 in their text.

**Pedrotti & Vagnozzi 2024, arXiv:2404.07589v1 (abstract and parts of Secs. I–II opened).** They extend the correspondence between eikonal modes and shadow radii to rotating metrics made by the Newman–Janis construction and "explicitly verify the correspondence for the rotating Bardeen and Hayward regular BHs". Test fields only: the conditions are separability of the Hamilton–Jacobi and Klein–Gordon equations, and the step to gravitational modes is assumed (source check 3916).

**Rotating Bonanno–Reuter.** Not found. What exists nearby:
- Sánchez 2024, arXiv:2408.00226 (abstract): shadow of a rotating black hole from a different asymptotic-safety static metric, by the generalised Newman–Janis construction; no quasinormal modes.
- Batic, Dutykh & Scardigli 2026, arXiv:2607.10199 (abstract): scalar, electromagnetic and gravitational modes of the non-rotating Bonanno–Reuter hole. I cannot say from the abstract what equations the gravitational case uses.

**Searched 1 December 2026:** four web searches (rotating Hayward quasinormal modes and light ring; rotating renormalisation-group-improved black holes with modes, photon ring or shadow; ringdown bounds on rotating regular black holes; rotating asymptotic-safety quasinormal modes). No tensor-mode calculation for either rotating metric and no ringdown bound on L or w from data was found. Weak evidence.

## Consequence

The proposal says: "I made no new literature search and expect light-ring calculations for such metrics exist." They do, for Hayward, and they confirm it. What remains its own: the linear coefficients at spin 0.68 and 0.75, the Bonanno–Reuter column, the conversion to a length (12 km, 22 km), and the list of what a real calculation needs.

## Changes required

1. Under "How it differs", cite Peng & Huang and Pedrotti & Vagnozzi, and say the Hayward estimate reproduces their numbers.
2. Note that 118/(15π) rests on a superseded coefficient; with 41/(10π) the Planck-scale shift is 4 × 10⁻⁸⁰.

## How fatal

Not fatal. The sign and size survive comparison with the one published spectrum.

## Tried without result

- A published light-ring or mode frequency for a rotating Bonanno–Reuter metric: none found.
- A published contradiction of the sign (lower frequency) for either model: none found.
- Not done: loop-model rotating metrics; whether the 220 gravitational mode follows the light ring (the other attack task).
