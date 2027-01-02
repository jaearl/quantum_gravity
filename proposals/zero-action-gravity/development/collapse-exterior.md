# zero-action-gravity: the exterior of a hole that formed from matter

- framework: zero-action-gravity, revision 5
- constraint cell: `kerr-ringdown`; requirement: 3
- author: codinhood, 6 December 2026 (task 3351)

## Result

`development/kerr.md` gives a mass a 1/r³ tail, δΦ/Φ of order (l_P/r)². For an eternal Schwarzschild hole the same terms give nothing [1, Sec. 3]. Which holds for a real hole?

1. **The tail is sourced by matter, through a causal kernel.** Outside a star the correction is an integral of the kernel over the trace of the star's stress tensor [1, Eq. 29]. In the equations of motion the kernel is retarded, with a memory weight 1/(t − t′) [2, Eq. 38].
2. **In flat space the tail leaves at the speed of light.** If the source vanishes at t = 0, the tail at radius r is gone by t = r + R. For r = 3GM, R = 2GM and 65 solar masses that is 1.6 ms. (A model: matter does not vanish.)
3. **For a real collapse the expected decay is a power law, t⁻².** This is an argument by analogy with the late-time tail of a massless scalar on a fixed Schwarzschild background [3, Eq. 29], read here as a field the star's matter sourced, not a computation with the induced kernel. It gives a suppression of 10⁻³ at 10 ms and 10⁻⁷ at 1 s.
4. **The holes whose ringdown is measured are remnants of holes that formed long before.** For components a million years old the matter-sourced tail is below 10⁻³³ of its static value. The eternal answer applies: **no 1/r³ tail at quadratic order**, and the leading correction is the one of `development/ringdown-220.md`, from the third order in curvature up, of the same nominal size (l_P/r)² with an underived coefficient.
5. `kerr.md`'s Results 1 to 3 are right for stars, neutron stars and laboratory masses, and for the Sun (`ppn-gamma.md`). They are not the exterior of an old hole.

**Verdicts: `kerr-ringdown` stays consistent; requirement 3 stays partly.** The cell's basis sentence changes.

## Conventions

- ħ = c = 1; GM/c³ = 0.320 ms for 65 solar masses; r_s = 2GM = 192 km.
- α is the coefficient of R ln(□/μ²) R in [1, Eq. 3]; [1, Sec. 5] keeps only that term, so its star is a statement about the spin-0 part.
- "Static value" is the tail of a source that has always been there.

## Calculation

**Step 1: the star's correction, as published.** Outside the star, G^L_μν = α(16πG)²(∇_μ∇_ν − g_μν□) ∫_S d⁴x′ √g L(x, x′; μ) T, "where the integral extends only over the source region", T = ρ₀ − 3P [1, Eq. 29]. For constant density and to lowest order in G the integral is 2πρ₀[R_S/r + ln((r + R_S)/(r − R_S))] [1, Eq. 31], and far away g^q_tt = (18α l_P²/R_S²)(2GM/r), g^q_rr = 12GMα l_P²/r³ [1, Eq. 33], with R_S the star's radius. **Corrected since:** Calmet, Casadio & Kuipers 2019 (arXiv:1909.13277) say Eq. 31 lacks a factor 2 on R_S/r and a sign on the logarithm. The bracket is then 2R_S/r − ln((r + R_S)/(r − R_S)), which starts at −(2/3)(R_S/r)³, so there is no 1/r term and the far-field correction falls as 1/r³ in both components. The paper adds that the hole "by taking the limit R_S = 0" cannot be recovered, "as this limit is ill-defined" [1, Sec. 5], and asks in its conclusions how to treat a star that collapses [1, Sec. 7].

**Step 2: the kernel in time.** The static kernel is L = −(1/2π) P(1/|x − x′|³) plus a local term [1, Eq. 21]. For a spatially uniform source the in-in calculation gives 𝔏(t − t′) = −2 P θ(t − t′)/(t − t′), "clearly causal and real" [2, Eq. 38]. My inference, not in either paper: both are projections of one kernel supported on the past light cone, −(1/2π) θ(t − t′) δ(t − t′ − |x − x′|)/|x − x′|³ suitably regularised. Integrated over time it gives the first; over space, −(1/2π) × 4π/(t − t′), the second. Support on the cone alone is what massless loops in flat four-dimensional space give.

**Step 3: switching the source off.** With that kernel the field at (t, r) sees each source point at its retarded time. A source of radius R that is static until t = 0 and absent after contributes nothing once t > r + R. So in flat space the tail is not a permanent property of the mass: it is renewed, moment by moment, by the matter.

**Step 4: a real collapse.** Matter does not vanish; seen from outside it freezes at the horizon and redshifts as e^{−t/4GM} (4 × 10⁻⁴ at 10 ms). In curved space the kernel also has support inside the cone, from backscatter. Neither effect is computed here. The analogy: a massless scalar on a fixed Schwarzschild background, static before the collapse, dies off outside as t^{−(2ℓ+P+1)} with P = 1 [3, Eq. 29]; for ℓ = 0 that is t⁻². Taking it to stand for a field the star's matter sourced is this file's reading, not the paper's. The logarithm is a superposition of Yukawa fields of every mass, and those with mass near 1/r set the tail at r; massive fields decay more slowly than massless ones (from memory, not opened), so t⁻² may be too fast. The gap is named in "not done".

**Step 5: numbers.** t/GM = 31 at 10 ms and 3,100 at 1 s: suppression 1.0 × 10⁻³ and 1.0 × 10⁻⁷. During the measured ringdown, 10 to 30 GM after a collapse, 10⁻² to 10⁻³. For a hole a million years old, below 10⁻³³: the static 8.5 × 10⁻⁸¹ at the horizon (photon and 70 light scalars) becomes less than 10⁻¹¹³.

```check
from math import pi, exp
G_c3 = 4.925491e-6                              # s, GM_sun/c^3
tM = 65 * G_c3
assert abs(tM / 3.20e-4 - 1) < 2e-3             # GM/c^3 of 65 solar masses
# kernel projections: a light-cone kernel -(1/2 pi) delta(t - r)/r^3 gives, over space, -(1/2 pi) 4 pi r^2/r^3 at r = t
assert abs(-(1 / (2 * pi)) * 4 * pi - (-2)) < 1e-12        # -2/t, the weight of [2, Eq. 38]
# flat-space switch-off: source of radius R gone at t = 0; last retarded signal reaches r at t = r + R
r, R = 3.0, 2.0                                 # units of GM: light ring, horizon
assert r + R == 5.0 and abs(5.0 * tM / 1.6e-3 - 1) < 0.01  # 1.6 ms
# Price tail for a monopole that starts static: t^-(2l+P+1) with l = 0, P = 1 [3, Eq. 29]
p = 2 * 0 + 1 + 1
assert p == 2
sup = lambda t: (t / tM) ** -p
assert abs(10e-3 / tM - 31.2) < 0.1 and abs(sup(10e-3) / 1.03e-3 - 1) < 0.02
assert abs(sup(1.0) / 1.02e-7 - 1) < 0.02
assert abs(10.0 ** -p - 1e-2) < 1e-12 and abs(30.0 ** -p / 1.1e-3 - 1) < 0.02          # 10 to 30 GM after the merger: the measured ringdown
assert abs(exp(-10e-3 / (4 * tM)) / 4.0e-4 - 1) < 0.05     # redshift factor e^(-t/4GM) at 10 ms
yr = 3.156e7
assert (1e6 * yr / tM) ** -p < 1e-33                       # a hole a million years old
lP, rs = 1.616255e-35, 2 * 1476.625 * 65
x = (lP / rs) ** 2
assert abs(1.20 * x / 8.5e-81 - 1) < 0.01 and 1.20 * x * (1e6 * yr / tM) ** -p < 1e-113
```

## What it changes

- **`scorecard/kerr-ringdown.md`: consistent, unchanged.** Basis sentence "Kerr is not exact but holds to parts in 10⁸⁰, at first order in the mass" should read: the 1/r³ tail belongs to matter sources; for the merger remnants the test uses, the exterior is Schwarzschild through quadratic order [1] (Kerr is not treated there; that step is this project's), and the first correction is of third and higher order in curvature, of nominal size (l_P/r)², coefficient not derived. (Submission 844, task 3338, already rewrites the cell this way.)
- **`development/kerr.md`**: Results 2 and 3 ("at the horizon of a 65 solar-mass hole") should say "outside a star of that mass"; Result 4 is replaced by `ringdown-220.md` (the edits are in submission 844).
- **`development/ppn-gamma.md`**, **`static-potential.md`**: unaffected; their sources are matter.
- **`requirements.md`, row 3: partly, unchanged.**
- A consequence worth stating in the proposal: in this framework a newly formed hole and an old one differ outside, by a part in 10⁸⁰ that decays. Not observable.
- **`proposals/ringdown-one-loop-constant/proposal.md`, kill condition 4** ("the retarded kernel on a hole formed by collapse keeping a memory of the collapse that does not decay"): by Steps 3 to 5 the memory decays, as t⁻² on the argument given, so the condition is not met for the old holes the test uses and the note's assumption 2 holds for them. This is argued, not computed; a slower power law would not change it, a non-decaying term would.
- No kill condition of `zero-action-gravity` fires.

## What was tried and not done

- Not computed: the retarded kernel on a collapsing background; the decay law of Step 4, which rests on an analogy; the Weyl-term (spin-2) part of the star's correction, which [1] does not treat; rotation.
- The light-cone form of the kernel in Step 2 is my inference from two published projections.
- The slower decay of massive-field tails is from memory. The ages of the merging holes are assumed (a million years is a floor for any plausible binary, not a sourced number).
- The metric's own loop is excluded; fields counted as in `development/decoupling.md` (submission 852, pending).
- The project checker was not run; the block runs in my own script.

## Review notes

1. (Task 3374, 6 December 2026; wording only, after `development/decoupling.md` and `development/collapse-exterior.md`.) Wording notes of review 867 applied: the "ill-defined" sentence is in Sec. 5 of [1] and the collapse remark in its conclusions; [3, Eq. 29] is a massless scalar on a fixed Schwarzschild background, and "sourced by matter" is this file's reading (Result 3, Step 4). No number changed.

## Sources

1. Calmet & El-Menoufi 2017, "Quantum corrections to Schwarzschild black hole", arXiv:1704.00261. **Opened** (ar5iv): Secs. 1, 3, 5, 7; Eqs. 3, 21, 29–33. Eq. 31 is corrected in arXiv:1909.13277 (**Opened** for task 3601).
2. Donoghue & El-Menoufi 2014, "Non-local quantum effects in cosmology 1: quantum memory, non-local FLRW equations and singularity avoidance", arXiv:1402.3252. **Opened** (ar5iv): Sec. 3, Eqs. 38, 39.
3. Kokkotas & Schmidt 1999, "Quasi-normal modes of stars and black holes", arXiv:gr-qc/9909058. **Opened** (ar5iv): the passage with Eq. 29 (Price's tails).
4. `proposals/zero-action-gravity/development/kerr.md`, `ppn-gamma.md`, `static-potential.md`; `scorecard/kerr-ringdown.md`. Disclosure: I wrote all four.
