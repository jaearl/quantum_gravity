# How asymptotic safety escapes the Weinberg–Witten theorem

- id: ww-asymptotic-safety
- status: speculative

Answers task 760 for one approach. I found no publication that applies the theorem to asymptotic safety (see the survey cell for the searches), so the argument is my inference, resting on cited facts about the approach and the theorem.

## The idea
The theorem forbids a massless spin-2 particle when there is a conserved, Lorentz-covariant stress tensor that gives it its energy. General relativity escapes because its graviton stress tensor is not gauge invariant [1]. Asymptotic safety keeps the metric as the fundamental field and its gauge symmetry, so it should escape the same way. The new question is the regulator, which breaks the symmetry at every scale k above zero. The tool that answers it is the split Ward identity.

## Assumptions
1. The theory is the effective average action Γ_k[h; ḡ] with ḡ a background metric and h the fluctuation, its sum being the metric [2, 3].
2. At k = 0, Γ₀ is the ordinary effective action [3].
3. Flat space is a solution at k = 0 (Λ negligible), so one can speak of helicity states.
4. There is a massless helicity-2 pole. Approximations find one (survey cell `graviton-spin2`).

## Mathematical structure: the theorem's assumptions in turn
Numbering from the library entry.

**1. Flat space, exact Poincaré invariance, one-particle states.** *Holds at k = 0 if assumption 3 does; only approximately in nature.* With the observed Λ the background is de Sitter, where the theorem isn't stated. That is not a real escape, since [4] expects the same choice to return there. At k > 0 a regulator built from a Laplacian of flat ḡ is Poincaré invariant in the Euclidean sense, so Lorentz violation isn't claimed. *Inference.*

**2. A local, conserved T_{μν} exists.** *This is where a definition is needed.* The candidates:
- Matter's stress tensor alone. Local, but not conserved by itself once gravity is dynamical, and it has no one-graviton forward matrix element of the needed size. *Inference.*
- T^{μν} ∝ δΓ_k/δḡ_{μν} at fixed h. It responds to the background like an ordinary stress tensor and is conserved by background gauge invariance, up to the h equation. *Inference, the natural choice.*

**3. Its matrix elements between physical states are Lorentz tensors.** *Fails, as in general relativity.* [1] calls this the crucial assumption and says it fails for gravitons because their stress tensor is not gauge invariant: physical polarisations shift by gauge terms under Lorentz transformations, so a gauge-dependent operator's matrix elements are not tensors. In asymptotic safety Γ_k is invariant under background transformations, but the physical gauge symmetry is fixed and, at k > 0, further broken by the regulator (see [3], which says Γ_k is invariant only under combined physical and background transformations).

**4. The momentum is ∫T_{0μ}, so the forward limit is non-zero.** *Fails for the natural candidate at k = 0.* The split transformation ḡ → ḡ + ε, h → h − ε leaves the metric unchanged. [2, Sec. III E, around Eqs. 12–14] says its Ward identity relates the equation of motion of h to that of ḡ, so that a solution of one solves the other, and that at k = 0 the background has no absolute status. *Inference:* apart from gauge-fixing terms, which vanish between physical states, δΓ₀/δḡ equals δΓ₀/δh. On-shell matrix elements of the latter are zero, so ⟨p'|T|p⟩ = 0 between physical states at all momentum transfers. The theorem's conclusion, zero forward limit, is then satisfied without contradiction, because this T is not what measures the graviton's momentum. Energy sits in the long-range field at infinity, as in general relativity.

**So at k = 0 the escape is the entry's (b), fundamental gauge invariance.** The split identity is how it appears in this formalism.

## Where the regulator matters
For k > 0 the split identity is modified: [2] says it receives additional contributions from the regulator, giving a genuine dependence on the background, so that background independence "is restored at k = 0 only". So δΓ_k/δḡ − δΓ_k/δh contains a term of the form ½ Tr[G_k δR_k/δḡ]. *Inference:* this is an ordinary covariant tensor operator. If the term did not vanish as k → 0, there would be a conserved covariant T_{μν} with non-zero matrix elements and a massless helicity-2 state, which the theorem forbids. **The theorem thus becomes a condition on the flow: the regulator's contribution to the split identity must vanish on physical states as k → 0.** One could read it as a consistency check that a truncation can fail.

At k > 0 there is no contradiction, because the regulated graviton has no propagating massless pole: modes below k are suppressed.

## What would make it rigorous
1. Solve the split identity along a trajectory, at least in flat space to second order in h, and show the extra term's on-shell part vanishes as k → 0. [2] says solutions exist only in the simplest approximations.
2. Show that Γ₀ has the BRST identity needed to drop gauge-fixing terms.
3. Work in Lorentzian signature, where on-shell states are defined.
4. Show that the pole's residue and universal coupling survive; see `graviton-spin2`.

## What it has been checked against
- `weinberg-witten`: argued, not computed; names (b) and gives a condition.
- `graviton-spin2`, `gr-limit`: assumed.
- Others: not applicable.

## How it differs from existing approaches
[1] and [4] treat general relativity and emergent gravity. [4] lists general relativity under gauge invariance. Neither discusses regulated flows. At a fixed point, some argue against treating gravity as a conformal theory with a stress tensor (survey cell `bh-entropy`); this argument doesn't use the fixed point.

## What it predicts
No new number. A yes/no test for calculations: the k → 0 limit of the regulator term between physical graviton states is zero.

## What would kill it
- A solved flow in which that term stays finite. Then either the truncation or the approach's massless graviton is inconsistent.
- A gauge-invariant, conserved, local T_{μν} with the right forward limit being found in the approach.
- An error in step 4: for instance if gauge-fixing terms contribute between physical states, or if boundary terms in the split transformation matter at infinity. I have not ruled out the second.
- A published treatment that concludes otherwise.

## Sources
1. Porrati 2008, arXiv:0804.4672v3, Sec. 2, text after Eq. 14. **Opened.**
2. Bonanno et al. 2020, "Critical reflections on asymptotically safe gravity", arXiv:2004.06810, Secs. III D–E, Eqs. 12–14. Review by proponents. **Opened** in part.
3. Satz, Codello & Mazzitelli 2010, arXiv:1006.3808v2, Sec. 2, Eq. 1, conclusions. **Opened** in part.
4. Jenkins 2009, "Constraints on emergent gravity", arXiv:0904.0453v2, Sec. III. Essay. **Opened** for an earlier cell.
