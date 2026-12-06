# zero-action-gravity against the 11 requirements

- proposal: zero-action-gravity, revision 6
- task: 3082
- requirements: `synthesis/requirements.md`, main, 5 December 2026

"Proposal" is `proposals/zero-action-gravity/proposal.md`; "attack n" is `attacks/codinhood-n.md`. Partly rests on a calculation there.

| # | Requirement (short) | Status | Shown in | What would decide it |
|---|---|---|---|---|
| 1 | Fix each constant or declare it an input | **partly** | Proposal, "Newton's constant": 1/G = (N₁ − g)/(12πℓ²); attack 5, Sec. 1: g = 16 (a content-dependent correction is open, its item 3); Λ an integration constant (declared) | ℓ is an input (rule 1). Not fixed or declared: the masses and ξ of the hidden species, the entropy's ¼. Decided by declaring these, and by `bh-entropy` |
| 2 | Low-energy limit: classical 4D space-time, massless helicity-2 graviton, no ghost | **partly** | Proposal, "The propagator" and table (`kernel_poles.py`): massless spin-2 pole, no real pole below 1/ℓ for content meeting the condition; attack 4 | "That a classical space-time dominates is **assumed, not computed**" (rule 3). Decided by showing the metric integral is dominated by a classical four-dimensional geometry (stopping point 2 for `gr-limit`) |
| 3 | Compute the tested quantity for the tested object | **partly** | Computed with matter loops: γ − 1 at the Sun's limb, −2 × 10⁻⁸⁹ to −8 × 10⁻⁸⁸ against Cassini (`development/ppn-gamma.md`, Step 5); the photon's dispersion at 0.2–7 TeV, no delay (`development/photon-dispersion.md`, Step 5); the matter-loop static potential at every distance down to 3ℓ, whose large-r limit is `development/kerr.md`'s 1/r³ coefficient (`development/static-potential.md`; spin-0 part conditional; the spin-2 zero just above the cutoff must be removed smoothly). The metric loop's share of each, and the other quantities, are not computed. The 220 shift is a scaling with an uncomputed order-one number κ: δω/ω = κ N₂ᴸ (ℓ_P/GM)²/(120π), 9 × 10⁻⁸² κ to 6 × 10⁻⁸¹ κ at 65 solar masses; an eternal hole is exact through quadratic order, so `development/kerr.md`'s 1/r³ tail is a star's (`development/ringdown-220.md`, Results 1 and 4) | One of: the photon self-energy from metric loops; two-body scattering with the induced propagator; the 220 mode |
| 4 | List every light mode besides the graviton, with mass, coupling and speed | **partly** | Computed: no extra spin-2 pole below 1/ℓ (proposal's table); no spin-0 pole with \|q\| < 9, D₀ = 1 + 36q𝓛_R(q)/N₁, for the contents of attack 4, Sec. 4, and, with N₁ replaced by N₁ − 16, none with \|q\| < 9 for the contents meeting the g = 16 condition (none with \|q\| < 25 for hidden scalars; `development/kernel-poles-g16.md`), assuming the scalar propagates as in f(R) gravity. The ξ option needs ξ < −2.147 (−2.14 fails, real spin-2 zero at q = 0.989). Hidden scalars (70 at g = 16, attack 5, Sec. 3): no single exchange, by the sign symmetry of each field; pair exchange through the metric at 1/(20π)(l_P/r)² each; η = 0 from them; speed c; mass zero and protected by the shift symmetry, or an input (`development/hidden-scalar-couplings.md`) | The scalar mode's coupling to matter under the unimodular rule; the hidden scalars' masses, if not zero, are an input |
| 5 | Results on an expanding 4D background with positive Λ | **partly** | For H ≪ 1/ℓ: de Sitter of any H solves the induced tracefree equations; massless tensor modes obey general relativity's equation (speed c, no dispersion); tensor amplitude changed by 1 + (N₂/(5(N₁ − g)))H²ℓ²L, 1 per cent only at Hℓ ≈ 0.03; the second tensor mode is the D₂ zero at or above the cutoff (`development/de-sitter-tensors.md`); no spin-0 mode below the cutoff and the R² term of the Starobinsky sign, so de Sitter is linearly stable; its logarithm only relabels Λ (`development/de-sitter-scalar.md`) | Anything at Hℓ of order one; non-linear stability; the metric's own loop |
| 6 | Lorentz and diffeomorphism invariance: exact, emergent or broken, shown | **partly** | Said: exact, "inputs" (assumption 5). Shown: the matter-induced photon action is gauge and Lorentz invariant with the proper-time cutoff, and a real photon moves at c at every energy (`development/photon-dispersion.md`, Steps 1–5). The Ward identity for volume-preserving diffeomorphisms holds for the matter-induced self-energy at every Q, and the tracefree equations imply the trace equation up to the integration constant (`development/ward-identity.md`, Steps 2–4). Assumed: a covariant cut for the metric loop (photon-dispersion Step 6; ward-identity Step 5). Not shown: kill condition 4 | A Lorentz-invariant structure reproducing the cutoff; the metric loop's regulator. |
| 7 | What a black hole and its states are in its own variables | **not met** | Rule 4: "State space: **not constructed**"; no solution derived | The state space; then the horizon entanglement entropy with the metric's −g share, against A/4G |
| 8 | Derive black-hole thermodynamics without importing it | **partly** | `development/hawking-temperature.md`: the flux per partial wave with the cutoff in place is κ²/48π, under the Euclidean reading of rule 2 (assumed); the spectrum is not derived. `development/cone-entropy.md`: the matter part of the horizon entropy is derived and sums to A/4G with the metric's −16 argued (`development/cone-metric-share.md`); not a state count. `bh-unitarity`: no state space. `entropy-bounds`: no bound derived (`light-sheet-entropy.md`) | The spectrum with the cutoff on the Lorentzian section; the metric's share of the entropy on the cone; a state space |
| 9 | Hold for the observed matter content | **not met** | Proposal's table: row "none … G < 0" (Standard Model with three right-handed neutrinos, g = 16); its requirements table: "observed content fails" | Observation: hidden light species, or a Higgs ξ below about −2.15 |
| 10 | Derive universal coupling of matter | **not met** | Assumption 5: fields that share an action term sit on one metric; an input, narrowed by `development/two-metrics.md` | Soft-graviton factors for two kinds of matter with the induced propagator |
| 11 | Finite or fixed by finitely many inputs at every order | **not met** | Rule 2: "defined to this order only"; the cutoff "not given" | The rule at the next order in 1/N; the structure at ℓ |

## The three ranked highest

- **Requirement 2: partly.** The graviton half is calculated, the space-time half assumed.
- **Requirement 4: not met.** The gravitational sector shows no extra light mode where it was computed, but the framework's own condition demands dozens of new light fields and derives nothing about them.
- **Requirement 7: not met.** No state space.

## Against the proposal's own line

Revision 4 carries this table's statuses: partly 1 and 2; not met 3–7 and 9–11; 8 not addressed. (Revision 3 said "answers 1 and 4; partly 2 and 7; …", against an earlier numbering.)

```check
a_s, a_w, a_v = 7.44, 4.19, -48.8                 # proposal's linear condition
sm = 4 * a_s + 48 * a_w + 12 * a_v                # Standard Model + 3 right-handed neutrinos
assert sm < 0                                     # row 9: fails for every g >= 0
from math import ceil
assert ceil((160 - sm) / a_s) == 70               # row 4: hidden scalars needed at g = 16
status = "partly partly no no no no no na no no no".split()
assert len(status) == 11 and status.count("partly") == 2
```

## Sources
`synthesis/requirements.md`; `proposals/zero-action-gravity/proposal.md` (revision 6); `attacks/codinhood-1.md` to `-3.md` (headers), `-4.md` (Sec. 4), `-5.md` to `-7.md` in full. The eighteen cells and the development files on main lift no row; row 3's text records `development/kerr.md`. Disclosure: I wrote the seven attacks.
