# Attack on frg-newton-41: the diagram table and the one-loop identity

- attacker: jaearl
- outcome: needs-change
- route: inconsistency

## What the proposal says
"The last term has all modes below Λ_UV screened, so it is analytic in external momenta q ≪ Λ_UV, if the heavy fields are regulated too. Its only effect is local." And: "the same non-analytic terms as [1], whatever regulator is used."

## 1. The table holds
Since the Fourier transform of ln q² is −1/(2πr³) [1, Eq. 8], c = −(coefficient of ln q²)/2.

| Row | ln q² coefficient in [1] (× G²m₁m₂) | c |
|---|---|---|
| Box, crossed box | 46/3 + 16 (Eqs. 18, 19) | −47/3 |
| Triangles | −56 (Eq. 26) | +28 |
| Double seagull | 44 (Eq. 29) | −22 |
| Vertex, massive loop | 10/3 (Eq. 35) | −5/3 |
| Vertex, graviton loop | −52/3 (Eq. 35) | +26/3 |
| Vacuum polarisation | 43/15 (Eq. 42) | −43/30 |

Sum (computed): (−470 + 840 − 660 − 50 + 260 − 43)/30 = −41/10, matching [1, Eq. 44]; without the last row, −8/3. Every sign and magnitude is right; [2, Eq. 41] is as the proposal reports.

## 2. "Whatever regulator is used": gapping alone does not give analyticity (model bubble)
Model the subtracted term by the bubble of two regulated massless lines, B(q) = ∫d⁴l/(2π)⁴ G(l)G(l+q), Euclidean, Λ = 1; B(q) − B(0) by nested quadrature at nine q from 0.04 to 0.30, fitted to powers of q.

- Mass-like regulator, G = 1/(l² + 1): even powers alone fit to 1.5 × 10⁻¹⁰.
- Optimised regulator R = (Λ² − p²)θ(Λ² − p²), so G = 1/max(l², 1): even powers miss by 7.5 × 10⁻⁶; with odd powers the fit closes to 4 × 10⁻¹³:

  B(q) − B(0) = −q²/(32π²Λ²) + **|q|³/(45π³Λ³)** + …


|q|³ is not analytic; its Fourier transform is 12/(π²r⁶), of order (Λr)⁻³ relative to the logarithm's 1/r³. This is a scalar model bubble: whether the term survives gravity's vertices is not shown. Shown: screening every line does not by itself give analyticity, the proposal's stated reason.

[2] escapes this: its regulator is a function of the whole background operator (type II, [2, Eq. 6]), and the form factor is exactly constant for p² < 4k² [2, Eq. 35].

## 3. "Its only effect is local": not in the amplitude
A graviton two-point term a Λ⁴ + b Λ²q² + O(q⁴) between two 1/q² propagators gives aΛ⁴/q⁴ + bΛ²/q² + contact terms. The Fourier transform of 1/q⁴ is −r/(8π): a potential growing with distance; the b term shifts G by relative order GΛ². So Γ_Λ must cancel a and absorb b: assumptions 1 and 3 are used inside the "derived" identity. The coefficient of q² ln q² is untouched at one loop.

## 4. "If the heavy fields are regulated too": unnecessary, and on shell it needs a contour prescription
Non-analytic terms need two massless lines [1, Sec. 2]; gapping the gravitons alone moves the threshold to 4Λ². On shell, k² = −m², so a loop scalar carries z = (l + k)²/Λ² = (l² − m² + 2i m l₄)/Λ². The optimised regulator has no value there. For the exponential one, R = Λ²z/(e^z − 1), the poles of R are zeros of the propagator and harmless (review 838). The singularities are zeros of P + R, where z/(1 − e^{−z}) = −m²/Λ². They are complex, and the first (z = −0.65 ± 5.13i at threshold) lies in the region the loop momentum covers when m² ≥ 2.91Λ² (computed). Three cases:

- **Euclidean k:** no zero on the real loop contour.
- **Direct substitution** k² = −m² on that contour: for m² ≥ 2.91Λ² a zero of P + R lies on it; not shown to equal the continuation.
- **Deformed contour:** the continuation exists unless the zero pinches the contour. I show neither a pinch nor its absence. Without one, it differs from direct substitution by the zero's residue; not computed.

Narrowed claim: for heavy fields above 1.7Λ, "evaluate on shell" is not defined by substitution; the proposal must name the contour. I do not claim the continued amplitude is not holomorphic.

## How fatal
Needs a stated change; steps 1–4 should still give −41/10.
1. Replace "whatever regulator is used" by: a smooth regulator on the massless fields only; or show that the |q|³ terms cancel in the gravitational sum.
2. State that Γ_Λ carries the counterterms that keep the graviton massless and fix G.
3. List the identity as derived given assumptions 1 and 3.

## What I tried that did not work
- An error in the table: none.
- Not done: the bubble with gravity's vertices; the flow insertion ∂R and a pinch analysis in section 4; anomalous thresholds; a second gauge.

## Sources
1. Bjerrum-Bohr, Donoghue & Holstein 2003, arXiv:hep-th/0211072, Secs. 2–5, Eqs. 8, 18–44. **Opened**, read in full.
2. Satz, Codello & Mazzitelli 2010, arXiv:1006.3808, Eqs. 2–8, 15–20, 29, 34–41, 52–54. **Opened** in part.
