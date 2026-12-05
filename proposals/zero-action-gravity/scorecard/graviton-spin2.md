# zero-action-gravity x graviton-spin2

- verdict: consistent
- framework: zero-action-gravity, revision 3

## Basis
`proposals/zero-action-gravity/proposal.md` says: "`graviton-spin2`: no real pole below 1/ℓ only for content meeting the condition, whose g is undetermined; fails for the minimal Standard Model." The test has three steps (below). The repository does the first in a special case and not the other two.

- **Spectrum, derived about flat space at one loop in matter.** The induced spin-2 propagator keeps a massless pole (see the `graviton-mass` cell), and has no real Euclidean pole below 1/ℓ exactly when N_s(7.44 − 60ξ) + 4.19N_w − 48.8N_v > 10g ("The propagator", with `kernel_poles.py` and a check block). `attacks/codinhood-5.md` gives g = 16 for the unimodular rule; `attacks/codinhood-6.md` adds the metric's own Weyl term, shifting the right-hand side by 31 to 108 under one stated assumption, and concludes that some content always meets the condition.
- **Soft emission and couplings: not computed.** No file computes a soft factor. Equal coupling follows only from putting every field on one metric (rule 2), which the proposal calls an input.
- **Ghosts.** The fourth attack "finds complex poles above the cutoff for every content tried", which assumption 2 leaves unclaimed.

The library entry says a helicity-2 mode "with couplings not computed" is "Not enough", so the spectrum result cannot carry a partial. The ingredients are present and nothing in the repository conflicts with the theorem: **consistent**.

## What the test asks
`constraints/graviton-spin2.md`: (1) a massless helicity-±2 state with no ghosts in the low-energy spectrum; (2) soft emission computed from each kind of matter, including gravitons; (3) the couplings compared. Pass: one such state, equal couplings, and the soft pole Σ_a E_μν k_a^μ k_a^ν/(q·k_a).

## Calculation
The content condition for the observed fields and the nearest contents that meet it, at g = 16 (re-run of the proposal's linear form; attack 6's shift not included).

```check
from math import ceil
a_s, a_w, a_v = 7.44, 4.19, -48.8
sm = 4 * a_s + 48 * a_w + 12 * a_v            # Standard Model + 3 right-handed neutrinos
assert abs(sm + 354.7) < 0.2 and sm < 0       # fails for any g >= 0
assert ceil((160 - sm) / a_s) == 70           # hidden minimal scalars needed, g = 16
assert abs((sm - 160) / 240 + 2.14) < 0.01    # or Higgs xi below -2.14, no new field
```

So the observed content has a tachyonic spin-2 pole below the cutoff, and the framework's massless graviton without one exists only with about 70 further light scalars or a Higgs ξ below −2.14.

## Does it get past the published stopping point
`synthesis/graviton-spin2.md`: soft emission is not computed in five approaches; equal coupling is put in by coupling matter to one metric; where the theorem is shown it is perturbative about flat space. This framework is at the same point on all three. It differs in one respect: the graviton is not an assumed background field with its own kinetic term, since its whole propagator is induced, which goes some way toward "from its own dynamics". But the metric is still a fundamental variable (rule 1).

## What would change the verdict
- **Up to partial:** the soft factor for emission from a scalar, a Weyl fermion and a vector line with the induced propagator, at leading order in 1/N.
- **Up to reproduces:** the same including emission from gravitons, with the four-dimensional infrared divergences treated.
- **Down to in-tension:** the complex poles shown to lie below 1/ℓ for content meeting the condition (kill condition 3), or the unimodular restriction changing the soft factor's gauge invariance so that couplings need not be equal.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/graviton-spin2.md` (Statement and test sections), `synthesis/graviton-spin2.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
