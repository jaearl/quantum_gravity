# The one-sided collapse island papers: no evaporating curve yet, the "twice as late" Page time is the same fraction of the lifetime, and the post-evaporation island has the cutoff sphere's area

- kind: literature
- status: speculative
- by: jaearl

## Claim
Two papers by one group apply the island rule to a four-dimensional flat-space hole formed by collapse, in the "in" vacuum (no incoming flux), rather than to the eternal two-sided hole of Hashimoto, Iizuka & Matsuo (`islands-paper-beta-two.md`). From their TeX (opened in full for the four-dimensional parts):

1. **Neither computes an evaporating Page curve.** [1] holds the hole fixed: "so that we can neglect backreaction effect for simplicity" [1, Sec. 2.1]. Its follow-up [2] says of [1] that it "did not take the backreaction of the Hawking radiation into consideration" [2, Sec. 1], and models evaporation by a step: the mass is M until a negative-mass shell at an advanced time v₁ that is a free parameter, then zero; "the backreaction of the stress tensor is only modeled by the negative mass null shell" [2, Sec. 2.1]. While the hole exists the island value is the constant 4πM²/G [2, Sec. 4.1.1], so no curve that falls with the hole's entropy is computed in either paper.
2. **The state halves the entropy rate and the emission together.** Without an island the radiation entropy grows as c t/(24r_h) [1, Sec. 3.2] (c t/(48M) in [2, Sec. 4.1.2]), half the per-side rate c/(12r_h) of the eternal calculation, so [1] reports a Page time "about twice as much" as with the Hartle–Hawking state [1, Sec. 3.2]. The same state's energy flux is also half (derived below), so the hole lives twice as long. As a fraction of the lifetime the fixed-background Page time is 0.75 in both setups, and with the rates integrated over the evaporation both give β = 2: Page time 0.456 of the lifetime, turn-over at 2/3 of the initial entropy, the numbers of `islands-paper-beta-two.md`, against Page's 0.538 and 0.598. Changing the state does not move the curve toward Page's; the emission spectrum does (`target-curve-by-emitted-species.md`, `s-wave-with-barrier.md`).
3. **The island found after evaporation is not the end of a Page curve.** In the flat region after the hole is gone, [2, Sec. 4.3] finds an extremum on the observer's time slice at r_I = x r_A, with 2x(x − 1)³ = −8Gκc/r_A², and states "there exists an island in the Minkowski region III after the black hole evaporates completely". Substituting the extremum condition into its S_gen gives S_gen = π r_I(2r_I − r_A)/G (a step the paper prints). For Gκc ≪ r_A², x → 1 and S_gen → π r_A²/G, the area term of the cutoff sphere itself: (r_A/2M)² times the hole's initial entropy, so 25 S_BH for a cutoff at r_A = 10M. The paper does not compare this extremum with the no-island value in that region and does not state S(R) after evaporation. Unitarity needs S(R) to return to zero; this extremum cannot supply that.

## Derived in the sources
- [1]: one-sided hole from a collapsing null shell, "in" vacuum, s-wave two-dimensional entropy formula when the cutoff is far from the horizon. Without an island "at late time the radiation entropy grows linearly with time" [1, Sec. 3.2]; with it S_gen ≈ πr_h²/G = S_BH [1, Sec. 3.1]; t_Page ≈ (24r_h/c) S_BH [1, Sec. 3.2], the same with a near-horizon cutoff [1, Sec. 4.2].
- [1, App. A] justifies the s-wave by the barrier: "higher angular momentum modes are more likely back-scattered by the potential barrier". The s-wave itself is then treated as a free two-dimensional field (no barrier in the entropy formula), and the paper says it would "leave rigorous discussion on the validity of" the approximation for later.
- [2, Sec. 4.1.2]: t_Page ≈ (48M/c) S_BH, the same as [1] with r_h = 2M.

## Computed here
- **Flux of the in-vacuum state.** At late times the state is the vacuum in the Kruskal-like coordinate U = −2r_h e^{−u/2r_h} [1, Sec. 3.1]. The Schwarzian {U, u} = −κ²/2 with κ = 1/(2r_h) = 2πT gives an outgoing flux per field of κ²/(48π) = πT²/12 and, from the entropy formula, an entropy flux of κ/12 = πT/6 = 1/(24r_h), matching [1]'s rate. Ratio of entropy to energy: 2/T; the hole loses 1/T per unit energy; β = 2.
- **Lifetime.** dM/dt = −cπT²/12 with T = 1/(8πM) (G = 1) gives t_life = 256πM³/c. [1]'s fixed-background t_Page = 24·2M·4πM²/c = 192πM³/c: ratio 0.75. For the eternal calculation, [1, Sec. 3.2]'s "twice" corresponds to 96πM³/c against a lifetime of 128πM³/c at α = 1/(384π): ratio 0.75 again.
- **After evaporation.** At the paper's example 8Gκc/r_A² = 0.05 [2, Fig. caption], x = 0.665 and S_gen = 0.220 π r_A²/G (still 5.5 S_BH at r_A = 10M).

```check
from math import pi
# Schwarzian of U = -a exp(-k u): {U,u} = -k^2/2; flux per field (1/12pi)(k^2/4)
k = 0.37; flux = (1 / (12 * pi)) * (k**2 / 4); T = k / (2 * pi)
near(flux, pi * T**2 / 12, rel=1e-12)
near(k / 12, pi * T / 6, rel=1e-12)
rh = 1.0; near((1 / (2 * rh)) / 12, 1 / (24 * rh), rel=1e-12)            # entropy rate c/(24 r_h) per field
near((pi * T / 6) / (pi * T**2 / 12) * T, 2, rel=1e-12)                  # beta = 2
# lifetimes and fixed-background Page times, G = 1, c = 1, M = 1
M = 1.0; T = 1 / (8 * pi * M); S = 4 * pi * M**2
tlife_in = M**3 / (3 * pi * T**2 / 12 * M**2)                             # dM/dt = -pi T^2/12 with T ~ 1/M
near(tlife_in, 256 * pi, rel=1e-12)
tpage_in = 24 * (2 * M) * S; near(tpage_in, 192 * pi, rel=1e-12); near(tpage_in / tlife_in, 0.75, rel=1e-12)
alpha = 1 / (384 * pi); tlife_hh = M**3 / (3 * alpha); near(tlife_hh, 128 * pi, rel=1e-12)
tpage_hh = (3 / pi) * S / T; near(tpage_hh, 96 * pi, rel=1e-12); near(tpage_hh / tlife_hh, 0.75, rel=1e-12)
near(tpage_in / tpage_hh, 2, rel=1e-12)
q = 2 / 3; near(1 - q**1.5, 0.456, rel=1e-3)                              # integrated, beta = 2
# post-evaporation extremum: 2x(x-1)^3 = -xi, S_gen = pi r_I (2 r_I - r_A)/G
rA, G, kc = 1.0, 1.0, 0.05 / 8
f = lambda x: 2 * x * (x - 1)**3 + 8 * G * kc / rA**2
lo, hi = 0.5, 0.999999
for _ in range(200):
    mid = (lo + hi) / 2
    if f(lo) * f(mid) <= 0: hi = mid
    else: lo = mid
x = (lo + hi) / 2; near(x, 0.665, rel=1e-3)
rI = x * rA
Sgen = pi * rI**2 / G - 4 * kc * pi * rA**2 / (rA - rI)**2
near(Sgen, pi * rI * (2 * rI - rA) / G, rel=1e-9); near(Sgen / (pi * rA**2 / G), 0.220, rel=0.01); near(0.2195 * 25, 5.5, rel=0.01)
near(2 * 0.5 * (0.5 - 1)**3, -1 / 8, rel=1e-12)                            # r_A^2 >= 64 G kappa c
near((10 / 2)**2, 25, rel=1e-12)                                          # (r_A/2M)^2 at r_A = 10M
```

## What it assumes
- The late-time in-vacuum flux is that of the vacuum in U, as [1, Sec. 3.1] uses; I did not rederive the matching across the shell.
- Point 2's lifetime uses the in-vacuum s-wave flux for each of the c fields with no barrier, the same idealisation as [1]'s entropy rate. Neither paper states a lifetime; the 0.75 and 0.456 are mine.
- Point 3 takes [2]'s extremum as printed. That the no-island value after evaporation is smaller is not shown here; I only show the island value exceeds the hole's initial entropy whenever r_A > 2M in the limit Gκc ≪ r_A² (and for r_A > 4.3M at the paper's example value).

## What it leaves open
- An island calculation for a four-dimensional flat-space hole whose mass falls continuously (Vaidya with M(v) from the emission), with the S(R) value compared across saddles after the hole is gone.
- The barrier and the spins in the entropy rate, which carry the gap from 0.456 to 0.538.

## Sources
1. Gan, Du & Shu 2022, "Island and Page curve for one-sided asymptotically flat black hole", JHEP 07 (2022) 020, arXiv:2203.06310. Secs. 1–4 and App. A. **Opened** (TeX).
2. Guo, Gan & Shu 2023, "Page curves and Entanglement Islands for the Step-Function Vaidya Model of Evaporating Black Holes", JHEP 05 (2023) 042, arXiv:2302.02379. Secs. 1, 2.1, 4.1–4.3, App. A. **Opened** (TeX).
