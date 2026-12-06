# Attack on `fixed-point-standard-model`: the Standard Model's fixed point survives later work, the content condition does not

Attacker: jaearl (not the author). How fatal: **needs a change.** Outcome needs-change (F2, F3, predictions 2 and 3, kill condition 1).

**Verdict on kill condition 1: not fired, and open in the proposal's own scheme.** In the largest truncation opened [5] it converges with one coarse-graining operator and not with the other, and the other is the one F2's numbers come from.

**Verdict on prediction 2: not supported.** Which contents lose the fixed point changes from work to work; in [3] none does.

## What the proposal says

> "A fixed point at positive G̃ needs N_S + 2N_D − 4N_V < 46" (F2), with MSSM, SU(5), SO(10): "no".

> "No supersymmetry and no grand unification with fundamental Higgs fields below k_tr (F2)." (prediction 2)

> "The fixed point failing to exist with Standard Model matter in larger truncations." (kill condition 1)

## 1. Are Table IV's values as quoted?

Yes. **Opened** [1]: no matter 0.77; Standard Model 1.76, with θ = 3.96, 1.64; with three neutrinos 2.15; with those, an axion and a dark-matter scalar 2.50; MSSM, SU(5), SO(10) have dashes.

But 1.76 is one scheme of four in [1]'s own table for the Standard Model: 1.762 and 1.735 (type II cutoff), 2.627 and 2.580 (type Ia). [1]: "with this cutoff the allowed region is smaller, so the standard model is closer to the boundary".

## 2. Do later works agree on which contents have a fixed point?

On the Standard Model, yes; on the excluded contents, no.

| Content | [1], 2013 | [3], 2017 | [5] type I, f(R) | [5] type II, f(R) |
|---|---|---|---|---|
| Standard Model | yes | yes, g_* = 0.75 | yes | no: does not converge |
| MSSM | no | yes, 2.26 | yes | no |
| SU(5) | no | yes, 0.17 | no | no |
| SO(10) | no | yes, 0.15 | no | no (yes without R²) |

- [3], abstract: "the matter content of the standard model and its most common extensions gives rise to one non-Gaussian fixed point with real critical exponents suitable for Asymptotic Safety". Its table's caption, MSSM and unified contents included: "All matter configurations possess a single ultraviolet attractive NGFP with real critical exponents."
- [5], abstract: with vanishing endomorphisms (type I) the Standard Model and many extensions have fixed points "strikingly similar to the case of pure gravity", but "none of the phenomenologically interesting gravity-matter systems exhibits a stable NGFP when a Type II coarse graining operator is employed", and the two sets "belong to different universality classes".
- [2] (vertex expansion, not the background-field approximation), abstract: "the asymptotic safety scenario does not put constraints on the matter content of the theory within the validity bounds for the chosen generic class of regulators". On fermions: "All quantities remain well-behaved for any number of fermions"; the dependence "is qualitatively different from that in" [1].
- [4], abstract: "The dependence on matter field multiplicities is weak".

## 3. Does N_S + 2N_D − 4N_V < 46 survive?

No. It is the one-loop, type II, background-field statement of [1].

- Fermions: +2 each in [1]; no bound for any number in [2].
- Scalars: [2] and [5] have upper limits (about 21; 14 or 21), which [2] says "could be artefacts of the present truncation"; [3] finds fixed points "for any number of scalar matter fields".
- The MSSM has 62 > 46 and a fixed point in [3] and in [5] (type I).

## 4. What follows for the proposal's numbers

**Computed** (check block): F3's ξ₀ = 1/(16πG̃_*) is 0.0113 for 1.76, 0.0076 for 2.627 and 0.0265 for [3]'s 0.75: a factor 3.5, which F3's thresholds follow. k_tr runs from 1.1 to 2.0 × 10¹⁹ GeV.

## What the proposal should change

1. F2: state the inequality as [1]'s one-loop type II result, with [2, 3, 5] as works where it fails.
2. Withdraw predictions 2 and 3, or state them as conditional on [1]'s scheme.
3. Kill condition 1: name the scheme. With type II it is close to fired by [5]; with type I it is passed to all orders of f(R) studied.
4. F3: quote ξ₀ = 0.008 to 0.027, not 0.0113.

## What was tried

- A later work with no fixed point for the Standard Model in any scheme: none in [2–5].
- Not done: works after 2018; truncations with R_{μν}R^{μν} and matter; whether [5]'s type I and type II correspond exactly to [1]'s Ia and II ([5] cites [1] for type II; not compared operator by operator).

```check
from math import pi, sqrt
n = lambda S, D, V: S + 2 * D - 4 * V
assert [n(4, 22.5, 12), n(4, 24, 12), n(6, 24, 12), n(49, 30.5, 12), n(124, 24, 24), n(97, 24, 45)] == [1, 4, 6, 62, 76, -35]
xi = lambda g: 1 / (16 * pi * g)
assert [round(xi(g), 4) for g in (1.76, 2.627, 0.75)] == [0.0113, 0.0076, 0.0265]
assert abs(xi(0.75) / xi(2.627) - 3.5) < 0.01
ktr = lambda g: 2.435e18 / sqrt(2 * xi(g))          # reduced Planck mass in GeV, as F3's 1.6e19 implies
assert abs(ktr(1.76) / 1.6e19 - 1) < 0.02 and abs(ktr(0.75) / 1.1e19 - 1) < 0.05 and abs(ktr(2.627) / 2.0e19 - 1) < 0.02
assert abs(2.627 / 1.762 - 1.49) < 0.005
```

## Sources

1. Donà, Eichhorn & Percacci 2014, arXiv:1311.2898. **Opened** (TeX source): the one-loop beta function, the tables of fixed-point values by content and by scheme for the Standard Model, and the paragraphs around them.
2. Meibohm, Pawlowski & Reichert 2016, arXiv:1510.07018. **Opened** (TeX source): abstract, the passages on the scalar and fermion number dependence.
3. Biemans, Platania & Saueressig 2017, arXiv:1702.06539. **Opened** (TeX source): abstract, the table of fixed points by matter content and the paragraph after it.
4. Christiansen, Litim, Pawlowski & Reichert 2018, arXiv:1710.04669. **Opened** (TeX source): abstract only.
5. Alkofer & Saueressig 2018, arXiv:1802.00498. **Opened** (TeX source): abstract, the two tables by matter content, the summary table of stability, and the conclusion's paragraph on type II.
6. In this repository: `proposals/fixed-point-standard-model/proposal.md`.
