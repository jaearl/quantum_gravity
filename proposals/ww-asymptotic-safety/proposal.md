# How asymptotic safety escapes the Weinberg–Witten theorem

- id: ww-asymptotic-safety
- status: speculative

*Revision of 1 December 2026, after attack jaearl-2. Changed: the test, which held by construction, is withdrawn and replaced by split-symmetry of Γ₀, already studied by Becker & Reuter; the "no publication" claim is narrowed. Attack task 819 was open.*

Answers task 760 for one approach. One paper on asymptotic safety invokes the theorem, only against emergent or composite gravitons [5, footnotes 5 and 22]. I know of none that applies it to the approach's own graviton. The argument below is my inference.

## The idea
The theorem forbids a massless spin-2 particle when a conserved, Lorentz-covariant stress tensor gives it its energy. General relativity escapes because its graviton stress tensor is not gauge invariant [1]. Asymptotic safety keeps the metric as the fundamental field and its gauge symmetry, so it should escape the same way. The formalism splits the metric into a background and a fluctuation, and the escape then appears as split symmetry: the final effective action must depend on their sum alone. A truncation can fail that, and generic ones do [6].

## Assumptions
1. The theory is the effective average action Γ_k[h; ḡ], with ḡ a background metric and h the fluctuation; their sum is the metric [2, 3].
2. At k = 0, Γ₀ is the ordinary effective action [3].
3. Flat space is a solution at k = 0 (Λ negligible), so helicity states make sense.
4. There is a massless helicity-2 pole. Approximations find one (survey cell `graviton-spin2`).
5. Gauge-fixing terms drop out between physical states, and boundary terms in the split transformation do not matter. Neither is shown.

## Mathematical structure: the theorem's assumptions in turn
Numbering from the library entry.

**1. Flat space, Poincaré invariance, one-particle states.** Holds at k = 0 given assumption 3, and only approximately in nature. The de Sitter case isn't covered; [4] expects the same choice there. *Inference.*

**2. A local, conserved T_{μν} exists.** Candidates:
- Matter's stress tensor alone. Local, but not conserved by itself once gravity is dynamical.
- T^{μν} ∝ δΓ_k/δḡ_{μν} at fixed h. It responds to the background like an ordinary stress tensor and is conserved by background gauge invariance, up to the h equation. *Inference, the natural choice.*

**3. Its matrix elements between physical states are Lorentz tensors.** Fails, as in general relativity. [1] says that physical polarisations shift by gauge terms under Lorentz transformations, so a gauge-dependent operator's matrix elements are not tensors. [3] says Γ_k is invariant only under combined physical and background transformations.

**4. The momentum is ∫T_{0μ}, so the forward limit is non-zero.** Fails for the natural candidate at k = 0 **if Γ₀ is split-symmetric**. The split transformation ḡ → ḡ + ε, h → h − ε leaves the metric unchanged. If Γ₀ depends on ḡ + h alone, δΓ₀/δḡ = δΓ₀/δh (with assumption 5). Between on-shell states the right side is the field equation and vanishes. So ⟨p'|T|p⟩ = 0 at all momentum transfers, the theorem's conclusion holds without contradiction, and this T does not measure the graviton's momentum. Energy sits in the long-range field at infinity, as in general relativity.

**So at k = 0 the escape is the entry's (b), fundamental gauge invariance**, and the condition it needs is split symmetry of Γ₀.

## The condition, and what is already known
**Withdrawn.** The first version's condition was that the regulator's term in the split identity, ½ Tr[G_k δR_k/δḡ], vanishes as k → 0. That is no test. The term is proportional to R_k, which goes to zero. For one scalar mode in flat space with the Litim shape it is −k⁴δ_{μν}/(384π²) (attack jaearl-2; I redid the integral: ½ · ¼ · (k⁴/16π²) · (−1/3)). [7] says that the cutoff operator drops out at k → 0 and background independence can be restored exactly.

**What can fail.** A truncated flow doesn't solve the split identity, so its Γ₀ may depend on ḡ separately even though the regulator term is gone. Becker & Reuter [6] study this in a bi-metric Einstein–Hilbert truncation. They find a subset of trajectories that are both asymptotically safe and split-symmetry restoring. Restoration needs the extra background couplings to leave no term at k = 0, so 1/G^B → 0. With [6, Eq. 5.26a] (ghost contribution only), 1/G^B(k) = 1/G^B(k₀) − (5/3π)(k₀² − k²), and the restoring data are G^B k₀² = 3π/5, Λ^B/k₀² = −2/5. Then g^B = 3π/5 at every k; any other starting value leaves 1/G^B(0) ≠ 0 (computed from 5.26a). Generic trajectories therefore fail.

**What the theorem adds.** A truncation that fails [6]'s condition is already rejected for background dependence. If the failing background term gave a conserved covariant T with non-zero matrix elements between physical gravitons, it would also conflict with the theorem. So the theorem gives a second reason, not a new test. I claim only that link.

At k > 0 there is no contradiction: the regulated graviton has no propagating massless pole.

## What would make it rigorous
1. Show Γ₀ of a solved flow is split-symmetric between physical states, at least to second order in h about flat space. [2] says solutions exist only in the simplest approximations.
2. Show that Γ₀ has the BRST identity needed to drop gauge-fixing terms.
3. Work in Lorentzian signature, where on-shell states are defined.
4. Show that the pole's residue and universal coupling survive; see `graviton-spin2`.

## What it has been checked against
- `weinberg-witten`: argued, not computed; names (b).
- `graviton-spin2`, `gr-limit`: assumed.
- Others: not applicable.

## How it differs from existing approaches
[1] and [4] treat general relativity and emergent gravity; neither discusses regulated flows. [6] has the split-symmetry condition and [7] the k → 0 argument, without the theorem in the parts read. [5] mentions the theorem for emergent gravitons only. What I keep is the link between [6]'s condition and the theorem's fourth assumption.

## What it predicts
No new number and no new test. A truncation that restores split symmetry satisfies the theorem; one that does not is doubtful for two reasons rather than one.

## What would kill it
- A gauge-invariant, conserved, local T_{μν} with the right forward limit in the approach.
- A fully split-symmetric Γ₀ in which δΓ₀/δḡ still has non-zero matrix elements between physical gravitons, through gauge-fixing or boundary terms.
- A published treatment that concludes otherwise.

## Sources
1. Porrati 2008, arXiv:0804.4672v3, Sec. 2. **Opened.**
2. Bonanno et al. 2020, arXiv:2004.06810, Secs. III D–E. **Opened** in part.
3. Satz, Codello & Mazzitelli 2010, arXiv:1006.3808v2, Sec. 2. **Opened** in part.
4. Jenkins 2009, arXiv:0904.0453v2, Sec. III. **Opened** for an earlier cell.
5. Basile, Knorr, Platania & Schiffer, arXiv:2502.12290, footnotes 5 and 22. **Opened** in part.
6. Becker & Reuter 2014, arXiv:1404.4537v2, abstract, Eqs. 5.9–5.26. **Opened** in part. Its item (C) in Sec. 5.3 says all background trajectories converge to (3π/5, −2/5) for k → 0; I could not square that with its Eq. 5.26 and use the latter.
7. Dietz & Morris 2015, arXiv:1502.07396, Sec. 1. **Opened** in part.
