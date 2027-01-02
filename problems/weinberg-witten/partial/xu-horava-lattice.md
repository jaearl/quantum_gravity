# A special case: the emergent graviton of the Xu–Hořava lattice model drops Poincaré invariance, and its own symmetries keep it that way

- kind: special-case
- status: speculative
- by: jaearl

## Claim

Xu and Hořava's boson model on a fixed fcc lattice [1] is the cleanest published case of the situation the theorem is about: a graviton-like mode that is a collective excitation of ordinary degrees of freedom with no gauge symmetry. For this one model the hypothesis that fails can be read from the construction, not asserted: it is hypothesis 1 of `constraints/weinberg-witten.md` (exact Poincaré invariance), and with it hypothesis 3 (matrix elements of T_{μν} that are Lorentz tensors). The emergent modes sit at Gaussian fixed points with dynamical exponent z = 2 and z = 3, so their dispersion is ω ∝ k² or k³, which no Lorentz boost preserves (check block). The paper also shows why the model cannot flow to the relativistic case where the theorem would bite: the lattice's discrete symmetries forbid the term that would give z = 1, and forbid the self-interaction. So in this model the escape is not an accident of the infrared; it is enforced. This does not meet the problem's bar for Hořava–Lifshitz gravity as a whole: it is a free-field lattice model, and the continuum theory, where a z = 1 infrared limit is the aim, is a different question.

## The work

**From the paper (shown there; quotations from its text).**

- No gauge symmetry in the ingredients: "The microscopic lattice degrees of freedom exhibit no gauge symmetry" [1, introduction]; the gauge invariance of the low-energy description "is entirely emergent in the low-energy description of the lattice system" [1, introduction]. This is the theorem's setting: a mode built from ordinary fields.
- The modes are not relativistic: the abstract places the phase at the Gaussian fixed point with z = 3 in 3+1 dimensions, and the introduction names fixed points with z = 2 and z = 3 [1, abstract; introduction]. The paper states that a local theory with relativistic gravitons was not obtained: "gravitons at long distances is still unavailable" [1, closing discussion; the sentence's subject is a local theory leading to z = 1].
- The relativistic limit is closed by symmetry: the discrete symmetries of the lattice model keep the relevant terms R and Λ from being generated, and "they are also incompatible with turning on the self-interaction coupling" [1, comment (ii) after the z = 2 action]. The paper identifies R as the Einstein–Hilbert term responsible for z = 1 [1, same comment].
- The modes are free: the result is "the linearized theory at the Gaussian fixed point" [1, closing discussion], and the symmetries that block the interaction are tied to "the fixed flat fcc lattice" [1, closing discussion].

**Which hypothesis fails (argued, mine).** The theorem as the constraint states it needs flat space with exact Poincaré invariance and one-particle states of definite helicity (hypothesis 1), and matrix elements of T_{μν} between physical states that are Lorentz tensors (hypothesis 3). A dispersion ω = A kᶻ with z ≠ 1 is not carried into itself by a Lorentz boost with any limiting speed: the check block boosts two points of the curve and finds the ratio ω′/k′ᶻ changes. So the one-particle states of this model do not form representations of the Poincaré group, hypothesis 1 fails, and "Lorentz tensor" in hypothesis 3 has no meaning for them. The theorem's conclusion needs the boost step (vanishing for p′ ≠ p in one frame is carried to all p′ ≠ p, and so to the limit p′ → p); without boosts that step is unavailable. Hypotheses 2 and 4 (a conserved local T_{μν} whose integral is the momentum) were not examined: the lattice has a conserved energy, but I did not construct its stress tensor.

```check
import math
# A dispersion w = A k^z is boost-invariant only for z = 1 (with A the limiting speed).
def boost(w, k, v, c=1.0):
    g = 1 / math.sqrt(1 - v * v / (c * c))
    return g * (w - v * k), g * (k - v * w / (c * c))
def ratio_after(z, k, v=0.3, A=1.0):
    w2, k2 = boost(A * k**z, k, v)
    return w2 / k2**z            # equals A if the curve maps into itself
near(ratio_after(1, 0.2), 1.0, rel=1e-12); near(ratio_after(1, 0.5), 1.0, rel=1e-12)
for z in (2, 3):
    a, b = ratio_after(z, 0.2), ratio_after(z, 0.5)
    assert abs(a - 1) > 0.05 and abs(b - 1) > 0.05 and abs(a - b) > 0.05
# group velocity z A k^(z-1) depends on k for z = 2, 3: no invariant speed
near(2 * 0.5 / (2 * 0.2), 2.5, rel=1e-12); near(3 * 0.5**2 / (3 * 0.2**2), 6.25, rel=1e-12)
```

## What it assumes

- That the low-energy modes of [1] are correctly described by the Gaussian fixed points the paper reports; I did not check its lattice construction, duality or stability arguments.
- The reading of the theorem's hypotheses is the constraint file's (from Porrati 2008); I did not re-open that paper for this file.
- "Graviton" here means the paper's emergent symmetric-tensor mode in a free theory. It has no self-interaction and no coupling to matter in [1], so nothing here says it gravitates.

## What it leaves open

- The continuum Hořava–Lifshitz theory with a z = 1 infrared limit: there approximate Lorentz invariance is recovered at low energy, and the question of which hypothesis fails returns (the survey cell `survey/horava-lifshitz/weinberg-witten.md` marks its answer as judgment). The non-relativistic escape is then exact only if Lorentz violation persists at all energies.
- Whether any lattice model of this kind can reach z = 1 with interactions. [1] names two routes and reports neither works locally; it suggests the lattice itself may have to become dynamical, which would remove the fixed background and with it hypothesis 1 in a different way.
- Hypotheses 2 and 4 for this model: its stress tensor was not constructed.
- A published discussion of the theorem for this model: a search of the paper's source for "Weinberg" finds nothing.

## Sources

1. Xu & Hořava 2010, "Emergent Gravity at a Lifshitz Point from a Bose Liquid on the Lattice", arXiv:1003.0009. **Opened** in part (TeX source): abstract, introduction, comment (ii) after the z = 2 action, closing discussion.
2. `constraints/weinberg-witten.md` (statement and hypotheses 1–4).
3. `survey/horava-lifshitz/weinberg-witten.md` (the cell that cites [1]).
