# The soft-graviton factor at one loop with the purely-virtual rule, for quadratic-gravity-fakeon

- proposal: quadratic-gravity-fakeon, revision 1
- task: 3765
- author: codinhood, 6 December 2026

## Result

`scorecard/graviton-spin2.md` names as its route upward "the soft factor at one loop with the purely-virtual rule, with the Ward identities of task 3452". This file gives the one-loop statement from an opened source and says what has to be added for this action. No amplitude is computed.

1. **Leading factor: unchanged and universal.** S⁽⁰⁾ = (κ/2) Σᵢ ε_μν pᵢ^μ pᵢ^ν/(pᵢ·q) receives no one-loop correction. The source: "As shown long ago by Weinberg, the leading behavior is not corrected by loops" [1, abstract].
2. **Subleading factor: corrected, as in general relativity, with ε expanded before the soft limit.** "the subleading behavior is anomalous and modified by loop effects" [1, abstract]. The correction comes from the infrared region of massless-graviton loops, which in this framework is that of general relativity.
3. **What the framework adds.** For centre-of-mass energy below m_χ no loop with a purely-virtual line is above its threshold, so the rule coincides with Feynman's. χ and φ then contribute only terms analytic in the soft momentum q, suppressed by (E/m_χ)²: they cannot produce a pole in q or change its residue.
4. **A caveat on the source's argument.** [1] uses the dimension of κ to show that loop corrections are pushed one power of q down. This action also has the dimensionless couplings f₂² and f₀², so that argument is replaced here by decoupling (Step 3). That step is argued, not computed.
5. **Status.** Source plus argument. I do not move the cell's verdict.

## Conventions

- Signature (+, −, −, −); all momenta incoming; κ² = 32πG; M̄_Pl = 2.435 × 10¹⁸ GeV; m_χ = 7.2 × 10¹² GeV, m_φ = 2.9 × 10¹³ GeV.
- Soft expansion: M_{n+1} = [S⁽⁰⁾ + S⁽¹⁾ + S⁽²⁾] M_n + O(q²), with S⁽ᵏ⁾ of order q^{k−1}.
- Dimensional regularisation for ultraviolet and infrared, as in [1]; soft limit taken "with the standard definition of soft limits in dimensional regularization" [1, abstract].
- The rule: the average continuation at every threshold involving χ [2, Sec. 3].

## Calculation

**Step 1: where the pole comes from.** A 1/(pᵢ·q) pole arises only when the soft graviton attaches to an external leg, through the on-shell three-point vertex of the massless graviton at zero momentum transfer. Three things could change at one loop: the vertex, the propagator of the massless graviton, and the existence of other light poles.

- *Other poles.* χ and φ have poles at q² = m_χ², m_φ²; a soft q with q² = 0 is nowhere near them. Their exchange gives terms regular at q = 0.
- *The vertex at q → 0.* The diffeomorphism identity fixes it to κpᵢ^μpᵢ^ν/2 for every species: the charge is the momentum. The identity is linear in the one-loop functions and survives the average continuation (`development/ward-real-part.md`: shown for a scalar toy, argued with gravitational vertices).
- *The propagator.* Its residue at q² = 0 defines the measured κ.

**Step 2: universality is forced.** Under ε_μν → ε_μν + q_μλ_ν + λ_μq_ν the amplitude must not change. With couplings κᵢ in place of κ, the sum Σᵢ κᵢ ε_μν pᵢ^μ pᵢ^ν/(pᵢ·q) changes by 2 Σᵢ κᵢ pᵢ·λ (the overall ½ of S⁽⁰⁾ left out), which vanishes for arbitrary λ by momentum conservation only if all κᵢ are equal (Weinberg's argument). The check block evaluates this for five fixed momenta: zero to 10⁻¹² for equal couplings, 2δ(p·λ) when one coupling is off by δ = 10⁻³. The argument uses Lorentz invariance, the massless pole and its decoupling of the gauge part; none refers to the order in loops.

**Step 3: thresholds and the rule.** With a soft graviton attached, the loops that contain χ have their lowest threshold at √s = m_χ (one χ and one massless line), and pairs at 2m_χ. For √s < m_χ every Feynman-parameter denominator involving χ is positive (the Δ(x) of `ward-real-part.md`), no average continuation is taken, and the amplitude is the Feynman one. Expanding the heavy lines in p²/m_χ² gives general relativity plus local operators of dimension six and higher, with coefficients of order 1/m_χ² and 1/m_φ². At tree level in the heavy sector and leading order in 1/m_χ², local operators give polynomials in q: no 1/q, and no logarithm of q. Loops of light fields with one insertion of such an operator do give logarithms, suppressed by (E/m_χ)² and a further loop factor; they still cannot make a pole in q. So

- S⁽⁰⁾: untouched;
- S⁽¹⁾ (order q⁰): its one-loop correction is the infrared one of [1], unchanged at leading order in 1/m_χ²;
- S⁽²⁾ and beyond: higher-dimension operators can contribute (in general effective theories R³-type operators change the sub-subleading term; from memory, Elvang, Jones & Naculich, not opened).

**Step 4: the source's mechanism, and the caveat.** In [1] the one-loop correction is tied to the mismatch of infrared singularities between n + 1 and n points, and "in gravity, the leading soft-graviton behavior is smooth because the dimensionful coupling ensures that any discontinuity is suppressed by at least one additional factor of the soft momentum" [1, Sec. I]. In this action a loop of χ or φ with the vertices of C² and R² costs f₂² or f₀², with no power of momentum. If such loops had infrared singularities, the leading factor would be at risk. They do not: every such loop contains a massive line, and infrared singularities need massless lines only. Their vertices with massless gravitons alone reduce on shell to Einstein's (C² and R² vanish on Ricci-flat configurations up to the Euler term), so the infrared structure is general relativity's. **Argued.**

**Step 5: sizes.** At √s = 13.6 TeV the one-loop correction to S⁽¹⁾ is of relative order (E/M̄_Pl)²/16π² = 2.0 × 10⁻³¹ times infrared logarithms; the heavy-mode terms are of order (E/m_χ)² = 3.6 × 10⁻¹⁸ relative to the tree amplitude, and regular in q. For reference f₂² = 2m_χ²/M̄_Pl² = 1.75 × 10⁻¹¹.

**Step 6: above the threshold.** For √s > m_χ the average continuation acts. It is a function of the invariants of the hard process; the soft pole and its residue are still fixed by Steps 1 and 2 provided the Ward identity holds there, which `ward-real-part.md` shows at one loop for its toy. Not examined further.

```check
from math import pi, sqrt
dot = lambda a, b: a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3]
def mom(m, k):
    return [sqrt(m * m + sum(c * c for c in k))] + k
ks = ([1.3, -2.1, 0.4], [-0.7, 2.6, -1.9], [2.2, 0.9, 1.5], [-1.1, -0.3, 2.8])   # fixed spatial momenta
ps = [mom(m, k) for m, k in zip((0.0, 0.5, 1.0, 2.0), ks)]
ps.append([-sum(p[i] for p in ps) for i in range(4)])      # momentum conservation, all incoming
q = [1e-3, 0.0, 0.0, 1e-3]
lam = [0.3, -1.1, 0.7, 0.2]
def dS(g):                                                  # change of sum g_i (p.eps.p)/(p.q) under eps -> q lam + lam q
    return sum(gi * 2 * dot(p, q) * dot(p, lam) / dot(p, q) for gi, p in zip(g, ps))
assert abs(dS([1, 1, 1, 1, 1])) < 1e-12
g = [1, 1, 1 + 1e-3, 1, 1]
assert abs(dS(g) - 2e-3 * dot(ps[2], lam)) < 1e-12 and abs(dS(g)) > 1e-5
Mbar, mchi, mphi = 2.435e18, 7.2e12, 2.9e13
E = 1.36e4
assert abs((E / Mbar) ** 2 / (16 * pi ** 2) / 1.98e-31 - 1) < 0.02
assert abs((E / mchi) ** 2 / 3.6e-18 - 1) < 0.02
assert abs(2 * (mchi / Mbar) ** 2 / 1.75e-11 - 1) < 0.01
assert abs(2 * mchi / 1.44e13 - 1) < 1e-9 and mchi + mphi > 2 * mchi
```

The fifth momentum is off shell with an arbitrary mass; the identity checked uses only momentum conservation.

## What it changes

- **`scorecard/graviton-spin2.md`**: the one-loop statement it asks for is supplied from [1] with Steps 3 and 4 for this action. "Reproduces" in the scorecard guide wants a derivation; Steps 3 and 4 are arguments and Step 1's identity is computed only in a toy. I recommend the verdict stay until a reviewer of the cell decides.
- **`development/soft-factor.md`**: its "loops were not treated" can point here. Its reliance on an abstract for the q⁰ and q¹ orders is not removed: I opened [1]'s abstract, introduction and Sec. III, not the tree-level proofs.
- **`requirements.md`**: row 10 unchanged; row 6's open part (the identity with gravitational vertices) is what Step 1 leans on.
- **Kill conditions**: none fires.

## What was tried and not done

- No one-loop amplitude with a soft graviton was computed in this action; the infrared-divergent part of the corrected S⁽¹⁾ is in [1, Sec. III.B] and is not copied; [1] leaves the finite part for later work.
- Step 4's claim that χ and φ loops add no infrared singularity is by inspection of which lines are massless.
- The effect of the dimension-six operators on S⁽²⁾ is not worked out.
- [3] (Bern, Davies, Di Vecchia & Nohle, the gauge-invariance derivation named by the task) was downloaded but not read for this file.

## Sources

1. Bern, Davies & Nohle 2014, "On Loop Corrections to Subleading Soft Behavior of Gluons and Gravitons", arXiv:1405.1015. **Opened** (ar5iv): abstract, Sec. I, opening of Sec. III.
2. Anselmi & Piva 2018, arXiv:1806.03605. **Opened**: Sec. 3.
3. Bern, Davies, Di Vecchia & Nohle 2014, arXiv:1406.6987. Downloaded, **not read**.
4. `proposals/quadratic-gravity-fakeon/scorecard/graviton-spin2.md`, `development/soft-factor.md`, `development/ward-identities.md`, `development/ward-real-part.md`. Disclosure: I wrote the proposal and the Ward files.
- Committed by the coordinator from submission 1101 with the peer review's three wording points applied.
