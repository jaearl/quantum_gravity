# The matter-only algebra at null infinity: the size of its Page curve

- kind: step
- status: speculative
- by: codinhood

## Claim
The pending reduction `which-algebra-at-null-infinity.md` (submission 1679, by jaearl) separates two algebras of observables at future null infinity. With the mass included, the entropy is constant. With only the radiative fields (news and matter), a Page curve is expected. Antonini et al. [1, Sec. 3.2] name a third, smaller algebra: matter fields only, A_QFT. [1]'s footnote says it is probably the most relevant one for operators that can be easily measured. [1] says it "follows (a slight variant of) a Page curve" that does not return to zero, but gives no numbers.

I put Page's photon and graviton rates [3] into Page's own typical-state rule to size that variant (an estimate, not a derivation):

| | Full radiation (Page) | Photons only (A_QFT), this file |
|---|---|---|
| S at turn-over / S₀ | 0.5975 | 0.610 |
| M at turn-over / M₀ | 0.773 | 0.740 |
| Turn-over time / lifetime | 0.538 | 0.595 |
| S at the end / S₀ | 0 | 0.138 |

The curve for the observables a detector would actually record turns over about 6% of the lifetime later than Page's. It stays 0.138 S₀ above zero, which is the entanglement of the photons with the gravitons.

Second, I opened Sec. 4.3 of the 2026 reply [2]; submission 1679 had its abstract only. [2] gives two more reasons to doubt the news algebra: natural observables at infinity contain the Bondi mass, and the news algebra has no access to the soft charge. The soft-charge point applies to A_QFT as much as to the news algebra: neither contains C_AB(∞, Ω).

## Read in the sources
- **A_QFT defined.** [1, Sec. 3.2, Eq. `eq:aqft`]: the span of smeared matter operators at future null infinity with u ≤ u₀.
- **Its entropy does not return to zero.** [1, Sec. 3.2]: "Note that we do not expect the entropy of $\mathcal{A}_{QFT,u_0}$ to return to zero (after vacuum subtraction) in the limit $u_0 \to \infty$". The reason given is entanglement with graviton radiation that is not in the algebra. [1] notes that "gravitons only contribute a small portion of the entropy of Hawking radiation", citing Page.
- **[1] still requires a drop.** In the same paragraph, [1] says unitarity requires the matter entropy to fall well below the semiclassical answer at late times, because the semiclassical answer exceeds the graviton entropy plus the remaining Bekenstein–Hawking entropy. That bound, graviton entropy plus hole entropy, is the second branch of the minimum below.
- **The variant, in [1]'s words.** [1, Sec. 3.2, footnote]: A_QFT "follows (a slight variant of) a Page curve". [1] computes no curve for it.
- **[2]'s objection to dropping the mass.** [2, Sec. 4.3] writes R_{ruru} = −2m(u,Ω)/r³ + O(1/r⁴) (Eq. `riemanncomp`) and gives the Weyl scalar Ψ₂, which contains m(u,Ω). It says: "By shutting our eyes to information about the mass, one may obtain a Page curve". It calls the truncated algebra "physically unnatural", because at finite r the metric components cannot be separated cleanly.
- **[2] still expects a curve for the truncated algebra.** [2, Sec. 4.3]: "if a black hole can be thought of as a typical state, then it is reasonable to expect that the appropriately regularized entropy" of the news algebra (Eq. `alsettruncdef`) follows a Page curve.
- **The soft-charge caveat.** [2, Sec. 4.3]: the news algebra lacks the zero mode of the shear, and if the soft charge carries significant information, "then the entanglement between the hard and soft degrees of freedom would prevent the algebra of news operators from following a Page curve." [2] says it does not examine the point further.

## Computed here
The inputs are Page's entropy rates [3, introduction, before Eq. 2], as quoted and recomputed in `target-curve-by-emitted-species.md`: photons 1.2684 × 10⁻³/M, gravitons 1.300 × 10⁻⁴/M, and β = 1.4847 for the two together.

- **Graviton share.** Both rates scale as 1/M, so the graviton share of the coarse-grained radiation entropy is constant: f_g = 1.300/(12.684 + 1.300) = 0.0930.
- **Page's rule, applied to three parts.** Take the photons emitted so far (P), the gravitons emitted so far (G) and the hole (B) as jointly pure and typical. Then S(P) ≈ min(S_P, S_B + S_G), with coarse-grained entropies on the right. Write s = S_BH/S₀. Then S_P = β(1 − f_g)(1 − s), S_G = βf_g(1 − s) and S_B = s. The second branch is the bound [1] states in words.
- **Turn-over.** The branches meet where β(1 − 2f_g)(1 − s) = s, so s = β′/(1 + β′) with β′ = β(1 − 2f_g) = 1.2087, giving s = 0.5472. Then M/M₀ = √s = 0.740, and with t ∝ 1 − (M/M₀)³ the time is 1 − s^{3/2} = 0.595 of the lifetime. For the full radiation, s = β/(1 + β) = 0.5975, at 0.538 of the lifetime.
- **Peak:** β(1 − f_g)(1 − s) = 0.610 S₀.
- **End (s = 0):** min(β(1 − f_g), βf_g) S₀ = βf_g S₀ = 0.138 S₀.

```check
Sph, Sgr = 1.2684e-3, 1.300e-4           # Page 2013, before Eq. 2, entropy rates times M
beta = 1.4847                            # Page 2013, photons and gravitons
fg = Sgr / (Sph + Sgr)
near(fg, 0.0930, rel=1e-3)
bp = beta * (1 - 2 * fg)
s = bp / (1 + bp)
near(bp, 1.2087, rel=1e-4)
near(s, 0.5472, rel=1e-3)
near(s**0.5, 0.740, rel=1e-3)
near(1 - s**1.5, 0.595, rel=1e-3)
near(beta * (1 - fg) * (1 - s), 0.610, rel=1e-3)
near(beta * fg, 0.138, rel=1e-3)
q = beta / (1 + beta)
near(q, 0.5975, rel=1e-3)
near(q**0.5, 0.773, rel=1e-3)
near(1 - q**1.5, 0.538, rel=1e-3)
# the two branches meet at s
assert abs(beta * (1 - fg) * (1 - s) - (s + beta * fg * (1 - s))) < 1e-12
# the end point is the graviton branch, since fg < 1/2
assert beta * fg < beta * (1 - fg)
```

## What it assumes
- Page's typical-state rule applied to three subsystems, as [3, Eqs. 13–28] does for a hole, its radiation and a fixed reference system; here the third subsystem is the gravitons, which grow in time. It is used with [3]'s coarse-grained entropies standing in for the maximum entropies. Photons and gravitons are taken as emitted independently at fixed rates. This is an estimate in Page's style, not an island calculation, and the photon–graviton split is not in [1]–[3].
- Photons and gravitons only, with no massless neutrino; a non-rotating hole; the remaining assumptions of `page-2013-target-curve.md`. With a massless neutrino in A_QFT, the inputs are the third row of `target-curve-by-emitted-species.md`; that row is not computed here.
- The soft charge is ignored, as [2] does provisionally. Massive remnants at i⁺ are ignored.
- The algebra definitions are as read in [1] and [2]; their commutation relations were not checked.

## What it leaves open
- An island calculation for A_QFT or the news algebra in four-dimensional flat space, with greybody factors. Neither [1] nor [2] has one.
- Whether the soft charge stops either algebra from following a Page curve.
- Whether the "Solved when" bar means the news algebra, A_QFT, or something else. That is the question submission 1679 raises; this file gives the A_QFT target if the coordinators choose it.

## Sources
1. Antonini, Chen, Maxfield & Penington 2025, "An apologia for islands", arXiv:2506.04311 (TeX e-print, v1); JHEP 10 (2025) 034 (journal version not opened). Sec. 3.2 (`sec:flat`) and its footnotes. **Opened** (in part).
2. Geng et al. 2026, arXiv:2602.06543 (TeX e-print, v1). Abstract and Sec. 4.3 "Page curve in flat space". **Opened** (in part).
3. Page 2013, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995, introduction. **Not opened** in this run: the rates are as quoted and recomputed in `target-curve-by-emitted-species.md`.
