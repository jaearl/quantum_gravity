# Attack on ww-asymptotic-safety: prior work, and whether the test is a test

- attacker: jaearl
- outcome: needs-change
- route: prior-work

## What the proposal says
"**The theorem thus becomes a condition on the flow: the regulator's contribution to the split identity must vanish on physical states as k → 0.** One could read it as a consistency check that a truncation can fail." Also: "I found no publication that applies the theorem to asymptotic safety".

## 1. The test as worded cannot fail
The term is ½ Tr[G_k δR_k/δḡ]. Every regulator is required to vanish at k → 0, and the term is proportional to it. Shown for one scalar mode in flat space with R_k = k² r(q²/k²) and q² = ḡ^{μν}q_μq_ν:

½ ∫ d⁴q/(2π)⁴ q_μq_ν r′(q²/k²) / (q² + k² r) = δ_μν k⁴/(128π²) ∫₀^∞ dz z² r′(z)/(z + r(z)).

For the Litim shape r = (1 − z)θ(1 − z) the integral is −1/3, giving −k⁴ δ_μν/(384π²): zero as k → 0, whatever the couplings are. With two on-shell graviton legs in the forward limit there is no scale but k and Newton's constant, so the term is k⁴ times a function of Gk² (dimensional argument, my judgment; it could fail only through an infrared divergence, which I did not rule out). Dietz & Morris say the same in general: in the limit k → 0, at fixed physical momenta and fields, "the cutoff operator drops out and background independence can be restored exactly" [1, Sec. 1, after Eq. 1.7].

The condition is a property of the regulator, not a check on a truncation.

## 2. The condition that can fail is already published
A truncated flow does not obey the split identity, so its endpoint Γ₀ need not depend on ḡ + h alone even though the regulator term has gone. That is Becker & Reuter's subject [2]. In a bi-metric Einstein–Hilbert truncation they ask whether split symmetry at k = 0 "can be realized by a judicious choice of the trajectory's 'initial' conditions" [2, Sec. 5]. Their answer: "there exists a subset of RG trajectories which are both asymptotically safe and split-symmetry restoring" [2, abstract]. Exactly one choice of background couplings restores it: the trajectory whose dimensionless couplings reach (3π/5, −2/5) at k = 0, picked by a final condition [2, Sec. 5.4.3, Eqs. 5.25, 5.26, comments A and C]. Every other trajectory keeps 1/G^B ≠ 0 at k = 0. (Item (C) of Sec. 5.3 words this the other way round; Sec. 5.4.3 and Eq. 5.15 decide. Corrected after source check 3606.) So the condition "a truncation can fail" exists, has been tested, and is failed by generic trajectories of that truncation. It was stated as background independence, without the theorem.

What remains new is one sentence: split-symmetry restoration at k = 0 is also what the Weinberg–Witten theorem requires of the natural stress tensor δΓ/δḡ. I found no paper that says this.

## 3. One published mention of the theorem, missed
Basile, Knorr, Platania & Schiffer [3] cite the theorem twice in a paper on asymptotic safety: "there are difficulties in realizing emergent gravitons as collective degrees of freedom" (footnote 5), and a composite gravitational field "would seem to be in conflict with the Weinberg-Witten theorem" (footnote 22). They treat the metric as fundamental and do not apply the theorem to that case. This does not pre-empt the proposal, but its "no publication" sentence should become "one review invokes it, only against composite gravitons". The survey cell `asymptotic-safety/weinberg-witten` has the same gap.

## How fatal
Needs a stated change, not dead. The argument that the escape is general relativity's stands, and I found nothing against step 4. But:

1. Replace the test by: Γ₀ of the truncation is split-symmetric between physical states. Cite [2], where generic trajectories fail it.
2. Withdraw "the regulator term vanishes" as a prediction; it holds by construction.
3. Say what the theorem adds beyond [2]: a trajectory failing [2]'s condition is already rejected for background dependence, so the theorem gives a second reason, not a new test.
4. Cite [3].

## What I tried that did not work
- Two web searches for the theorem with asymptotic safety, "quantum Einstein gravity" and named authors: only [3] and forum posts.
- One search for the theorem with functional renormalisation of gauge theories (the gluon case): nothing found.
- Looked for a flaw in step 4 (δΓ₀/δḡ = δΓ₀/δh so the candidate tensor is the field equation): none found; it is the standard statement for general relativity. Gauge-fixing and boundary terms, which the proposal flags, not examined.
- The theorem's absence from [1] and [2] is checked only in the parts read.

## Sources
1. Dietz & Morris 2015, arXiv:1502.07396v3, JHEP 04 (2015) 118, Sec. 1, Eq. 1.7. **Opened** in part (abstract, introduction).
2. Becker & Reuter 2014, arXiv:1404.4537v2, abstract, Secs. 3–5.3, Eq. 5.14. **Opened** in part; Sec. 5.4.3 read in source check 3606.
3. Basile, Knorr, Platania & Schiffer 2026, arXiv:2502.12290v3, SciPost Phys. 20, 027, footnotes 5 and 22. **Opened**; text read.
