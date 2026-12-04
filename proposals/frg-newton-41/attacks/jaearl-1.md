# Attack on frg-newton-41: the diagram table and the one-loop identity

- attacker: jaearl
- outcome: needs-change
- route: inconsistency

## What the proposal says
"The last term has all modes below Λ_UV screened, so it is analytic in external momenta q ≪ Λ_UV, if the heavy fields are regulated too. Its only effect is local." And: "the same non-analytic terms as [1], whatever regulator is used." The identity is listed as derived.

## 1. The table holds
Since the Fourier transform of ln q² is −1/(2πr³) [1, Eq. 8], c = −(coefficient of ln q²)/2, as the proposal says.

| Row | ln q² coefficient in [1] (× G²m₁m₂) | c |
|---|---|---|
| Box, crossed box | 46/3 + 16 (Eqs. 18, 19) | −47/3 |
| Triangles | −56 (Eq. 26) | +28 |
| Double seagull | 44 (Eq. 29) | −22 |
| Vertex, massive loop | 10/3 (Eq. 35) | −5/3 |
| Vertex, graviton loop | −52/3 (Eq. 35) | +26/3 |
| Vacuum polarisation | 43/15 (Eq. 42) | −43/30 |

Sum (computed): (−470 + 840 − 660 − 50 + 260 − 43)/30 = −41/10, matching [1, Eq. 44]; without the last row, −8/3. Every sign and magnitude is right. [2, Eq. 41] reads φ = −(MG₀/r)[1 + 43G₀/(30πr²)], and the text after it says what the proposal reports.

## 2. "Whatever regulator is used": false for a sharp one (shown)
Model the subtracted term by the bubble of two regulated massless lines, B(q) = ∫d⁴l/(2π)⁴ G(l)G(l+q), Euclidean, Λ = 1. I computed B(q) − B(0) by nested adaptive quadrature (split at the regulator's edge) at nine values of q from 0.04 to 0.30 and fitted powers of q.

- Mass-like regulator, G = 1/(l² + 1): even powers alone fit to 1.5 × 10⁻¹⁰; the q² coefficient is the textbook −1/(96π²).
- Optimised regulator R = (Λ² − p²)θ(Λ² − p²), so G = 1/max(l², 1): even powers alone miss by 7.5 × 10⁻⁶; with odd powers the fit closes to 4 × 10⁻¹³ and gives

  B(q) − B(0) = −q²/(32π²) + **|q|³/(45π³Λ³)** + …

  (fitted coefficient 0.0888889/(4π³); 4/45 = 0.0888889).

|q|³ is not analytic. Its three-dimensional Fourier transform is 12/(π²r⁶), of order (Λr)⁻³ relative to the logarithm's 1/r³. So with the optimised regulator on each fluctuation line, the setting of step 1, the regulated term is not analytic.

[2] escapes this because its regulator is a function of the whole background operator (type II, [2, Eq. 6]): with the same shape the form factor is exactly constant, (43/60) log(k²/k₀²), for p² < 4k² [2, Eq. 35].

## 3. "Its only effect is local": not in the amplitude
A graviton two-point term a Λ⁴ + b Λ²q² + O(q⁴) between two 1/q² propagators gives aΛ⁴/q⁴ + bΛ²/q² + contact terms. The Fourier transform of 1/q⁴ is −r/(8π): a potential growing with distance. The b term shifts G by relative order GΛ², the size [2] reports for δG_k below its Eq. 41. So Γ_Λ must cancel a and absorb b: it is not S, and assumptions 1 and 3 are used inside the "derived" identity. The coefficient of q² ln q² is untouched at one loop.

## 4. "If the heavy fields are regulated too": unnecessary, and troublesome
Non-analytic terms need two massless lines [1, Sec. 2]; gapping the gravitons alone moves the normal threshold in q² to 4Λ². Regulating the scalars creates a problem. On shell, p² = −m², so a loop scalar carries (l + k)² = l² − m² + 2i m l₄. The optimised regulator is undefined at complex argument. The exponential one, z/(e^z − 1) with z = p²/Λ², has poles at z = 2πin, which lie on the integration contour (l² = m², l₄ = πnΛ²/m) whenever m² ≥ πΛ² (computed).

## How fatal
Needs a stated change; steps 1–4 should still give −41/10.
1. Replace "whatever regulator is used" by: a smooth regulator on the massless fields only, or corrections of order (Λr)⁻³.
2. State that Γ_Λ carries the counterterms that keep the graviton massless and fix G.
3. List the identity as derived given assumptions 1 and 3.

## What I tried that did not work
- A wrong sign or magnitude in the table: none.
- A non-analytic term with a mass-like regulator: none to 10⁻¹⁰.
- Not done: the bubble with gravity's vertices; the box's anomalous thresholds; a second gauge.
- [2] fixes α = β = 1; I found no sentence there saying the choice "matters".

## Sources
1. Bjerrum-Bohr, Donoghue & Holstein 2003, arXiv:hep-th/0211072, Secs. 2–5, Eqs. 8, 18–44. **Opened**, read in full.
2. Satz, Codello & Mazzitelli 2010, arXiv:1006.3808, Eqs. 2–8, 15–20, 29, 34–41, 52–54. **Opened** in part.
