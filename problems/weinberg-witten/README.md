# How each approach's graviton escapes the Weinberg–Witten theorem

- status: open
- tasks: 4368 (partial results, always open); 4376 (a claimed full solution); earlier answers to the same question are on task 760
- tests: `constraints/weinberg-witten.md`

## Statement
The Weinberg–Witten theorem forbids a massless spin-2 particle from carrying a Lorentz-covariant, conserved stress tensor (`constraints/weinberg-witten.md`). General relativity's graviton escapes it because its stress tensor is not covariant. Any approach in which the graviton is composite or emergent must say which assumption its graviton breaks.

## Solved when
For one named approach, a derivation identifies which hypothesis of the theorem (as stated in `constraints/weinberg-witten.md`, from Porrati 2008) fails for its graviton, shown from the approach's own construction rather than asserted.

## Where it stands
- `proposals/ww-asymptotic-safety/`: asymptotic safety; attacked once.
- `survey/by-test.md`, row `weinberg-witten`: four approaches "not-addressed".

## Partial results
- `proposals/ww-asymptotic-safety/`.
- `partial/xu-horava-lattice.md` (special case: the Xu–Hořava lattice graviton has z = 2, 3, so Poincaré invariance fails, and the lattice symmetries forbid the z = 1 term).
- `partial/carlip-routes.md` (reduction, speculative): Carlip's 2012 review gives general relativity's own way around the theorem and four short-distance routes; each is matched to one hypothesis of the entry, and for the approaches marked not-addressed it poses a conditional question: where an effectively flat region with a helicity-two excitation exists, which hypothesis fails? If general relativity is recovered there, the gauge transformation and its action on stress-tensor matrix elements must be derived; if not, Lorentz violation and nonlocality remain candidates. No route is shown for any approach.
- `partial/polarisation-gauge-shift.md` (step, speculative): the gauge term that accompanies a boost of a helicity-two polarisation, k ξ + ξ k with ξ given in closed form and checked numerically; the linearised curvature has none. A test for any approach claiming general relativity's route; no stress-tensor matrix element is computed.
- `partial/pseudotensor-matrix-element.md` (step, speculative): general relativity's quadratic pseudotensor −G⁽²⁾ between two free helicity-two gravitons, computed exactly. It is conserved on shell, and its forward value is ∝ p_μp_ν. It is exactly zero for helicity +2 → +2 in the brick-wall frame's gauge, but tends to the forward value in a fixed laboratory gauge. The difference is a k ξ + ξ k term with ξ ∝ 1/q², whose effect stays finite as q → 0. This is hypothesis 3's failure, shown for a definite tensor.
- `partial/landau-lifshitz-matrix-element.md` (step, speculative): the Landau–Lifshitz pseudotensor between two free helicity-two gravitons, fixed by the identity 8πG(−g)t_LL = ½∂∂H − (−g)G (checked off shell to have first derivatives only). Same forward value and same brick-wall zero as −G⁽²⁾; for equal energies the superpotential term vanishes and the laboratory values coincide, otherwise it is quadratic in the components of q (not in the invariant q²: it is non-zero for collinear momenta, where q² = 0). The escape through hypothesis 3 does not depend on the choice between the two.
- `partial/horava-boost-lapse.md` (step, speculative): Hořava gravity; the gauge parameter that covers a boost of a helicity-two polarisation has time component ξ₀ = (c²/2)k₀, a lapse perturbation ∝ e^{ik·x}. General relativity removes it with ξ⁰(t, x); Hořava's foliation-preserving group has only f(t), so general relativity's route under boosts needs exactly the symmetry the preferred foliation removes. Rotations (foliation-preserving) need no compensator; a boost along k needs none for this polarisation but is not a symmetry of the theory. This identifies a missing compensator; no stress-tensor matrix element is computed.
- `partial/causal-set-nonlocality.md` (reduction, speculative): causal sets; the retarded, Lorentz-invariant nonlocality that discreteness forces for a free field on a Minkowski sprinkling does not by itself take a theory outside the theorem, if the stress-tensor matrix-element hypotheses hold. Bombelli–Henson–Sorkin rules out a preferred frame selected intrinsically by the sprinkling, not Lorentz violation from other fields, states or the gravitational continuum limit; emergent space-time, the gauge route and stronger nonlocality remain open, and the routes are not shown to be exhaustive.

## How to contribute
The same question for any approach marked not-addressed; an attack on the asymptotic-safety answer.
