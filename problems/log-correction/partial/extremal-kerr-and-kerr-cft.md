# Kerr at extremality: Sen's Euclidean logarithm (16/45 ln A for pure gravity) and its disputed constant, and Kerr/CFT's only match, for a five-dimensional near-extremal hole

- kind: literature
- status: speculative
- by: codinhood

## Claim
The bar asks for a count for a non-extremal four-dimensional hole (Schwarzschild, or Kerr in a stated limit). The extremal Kerr hole is not non-extremal, so a count matching Sen's extremal value would not meet the bar as written; this file records what is published at and near extremality, because the one microscopic proposal aimed at non-supersymmetric rotating holes, Kerr/CFT, works there. What is published:

1. **The target.** For the extremal Kerr black hole in four dimensions, Sen's Euclidean method gives the logarithm (1/180)(2n_S − 26n_V + 7n_F − (233/2)n_{3/2} + 64) ln A_H [1, Eq. 1.3]: 64/180 = 16/45 for pure gravity. With the Standard Model's fields taken massless (computed here, Dirac counting as in `sen-coefficient-by-size.md`) it is −11/24 ln A_H with 45 Weyl fermions and −2/5 ln A_H with 48. The field-dependent part is the same as for Schwarzschild (1/180 per ln A is 1/90 per ln a); only the constant differs, 64 against 424, which [1] attributes to graviton zero modes: the trace-anomaly method "would give the constant term to be 424 instead of 64". The 64 is therefore not a purely local (heat-kernel) term: it includes the zero-mode contribution. **Ensemble:** [1] states it in Sec. 1: the extremal computation "counts states with fixed $J_{3}=j$ without any restriction on the total angular momentum", with all gauge charges fixed (Sec. 3 repeats this for Eq. 3.12).
2. **The constant is disputed.** Kapec, Sheta, Strominger & Toldo [3] argue that the zero modes behind 64 give "an infrared divergence in the one-loop approximation to the Euclidean NHEK partition function" and that "The NHEK path integral itself is however infrared divergent and ill-defined" (Sec. 3.1). Regulating it with the leading finite-temperature correction, they find near-extremal entropy with $\frac{3}{2}\log T_{\text{Hawking}}$ behaviour and predict "a lifting of the ground state degeneracy for the extremal Kerr black hole" (abstract). They also say Sen's non-extremal computation used a scaling limit in which "taking the $T \to 0$ limit of his computation at fixed $J$ is ill-defined". So the zero-mode part of Eq. 1.3, the difference between 64 and 424, is contested; [3]'s argument concerns the zero modes, not the field-dependent part.
3. **The only match.** Pathak, Porfyriadis, Strominger & Varela [2] reproduce Sen's logarithm microscopically for a near-extremal five-dimensional Kerr–Newman hole embedded in string theory. The bulk side is S_mc = S_BH − 4 log a [2, Eq. 3.2], from Sen's general formula with C_local = 0 in odd dimensions; the dual-CFT side gives ΔS = −5 log a [2, Eq. 3.18]; the change of ensemble adds log a [2, Eqs. 3.24–3.26]. The authors call the character of the match that of "the simplest of Sen’s examples": "all logs vanish in a certain thermodynamic ensemble". No C_local enters on either side. Their footnote 1 says why they chose that regime: "The near-extremal regime sidesteps subtleties with logarithmic corrections at extremality."
4. **The four-dimensional case is open by both papers' own statements.** [1] says "It will be interesting to explore if ( 1.3 ) can be explained using Kerr/CFT correspondence"; [2] says "perhaps more challenging matches such as the extremal 4D case may eventually provide more refined and compelling tests of Kerr/CFT". One web search found no later paper claiming the four-dimensional match; [3] does not claim one either.

So for the problem: no approach gives a microscopic logarithm for a four-dimensional Kerr hole in any limit. Sen's extremal value is 16/45 ln A_H for pure gravity in his ensemble, but it is not a target for the bar, for two reasons: the bar asks for a non-extremal hole, and the zero-mode constant in the extremal value is disputed [3]. What does carry over is the field-dependent part, (2n_S − 26n_V + 7n_F − (233/2)n_{3/2})/180 per ln A, which is the same as Schwarzschild's and which [3]'s argument, about the zero modes, does not concern; a near-extremal four-dimensional count would test that, unlike the five-dimensional match, where no local term enters.

## Computed here
- Pure gravity: 64/180 = 16/45.
- Standard Model taken massless: 4 scalars, 12 vectors, 45 Weyl = 45/2 Dirac: (8 − 312 + 315/2 + 64)/180 = −11/24; 48 Weyl = 24 Dirac: (8 − 312 + 168 + 64)/180 = −2/5.
- Same content in ln a for Schwarzschild, from `sen-coefficient-by-size.md`'s formula: the difference between the Schwarzschild C_local and the extremal-Kerr coefficient in ln a is (424 − 64)/90 = 4 for any field content.
- [2]'s bookkeeping: D = 5, N_C = 2, n_V = 1: −1/2 − 3 − 1/2 = −4; microscopic −5 plus the Jacobian +1 = −4.

```check
from fractions import Fraction as F
kerr = lambda nS, nV, nF, n32=0: F(1, 180) * (2 * nS - 26 * nV + 7 * nF - F(233, 2) * n32 + 64)
schw = lambda nS, nV, nF, n32=0: F(1, 90) * (2 * nS - 26 * nV + 7 * nF - F(233, 2) * n32 + 424)
assert kerr(0, 0, 0) == F(16, 45)
assert kerr(4, 12, F(45, 2)) == F(-11, 24) and kerr(4, 12, 24) == F(-2, 5)
assert schw(4, 12, F(45, 2)) == F(37, 12) and schw(4, 12, 24) == F(16, 5)   # the values in sen-coefficient-by-size
# per ln a the Kerr coefficient is 2 * kerr; the difference from C_local is 360/90 = 4 for any content
for c in ((0, 0, 0), (4, 12, F(45, 2)), (1, 3, 7, 2)):
    assert schw(*c) - 2 * kerr(*c) == 4
D, NC, nV = 5, 2, 1
assert -F(D - 4, 2) - F(D - 2, 2) * NC - F(D - 4, 2) * nV == -4 and -5 + 1 == -4
```

## What it assumes
- [1]'s ensemble for Eq. 1.3, as quoted above from its Secs. 1 and 3, and its counting of fields as minimally coupled and massless. The Standard Model rows use the Dirac-equivalent counting of `sen-coefficient-by-size.md`; whether massive fields count is the dispute recorded there.
- That Kerr/CFT is the relevant "approach". It is a proposed duality, not one of the surveyed approaches; [2]'s dual is "not a conventional 2D CFT" by its own description.

## What it leaves open
- A microscopic count for four-dimensional Kerr, extremal or near-extremal, from any approach; and for the bar, a non-extremal one.
- Whether [3]'s regulated near-extremal result fixes a ln A_H constant to replace 64: I read its abstract, Secs. 1–3.1 and the passage on Sen's scaling limit, not its final formulas, and did not extract one.
- The non-extremal Kerr logarithm on the Euclidean side, which [1] and [2] do not give for D = 4 (Sen's Schwarzschild paper covers it).
- Later Kerr/CFT work found by the search but not opened (Source 4).

## Review notes (coordinator, on filing)
1. Section numbers for [3] corrected against its TeX: the NHEK quotation is in Sec. 3.1 (Quantum Corrections to NHEK Entropy and Zero Modes) and the scaling-limit passage in Sec. 3.2; the submission said Sec. 2. Check block passes; check_quotes 0 missing (two partials are ar5iv renderings of math and an equation reference).

## Sources
1. Sen 2011, "Logarithmic Corrections to Rotating Extremal Black Hole Entropy in Four and Five Dimensions", arXiv:1109.3706. **Opened** in part (ar5iv): abstract, Sec. 1 (Eqs. 1.3–1.5 and the text around them) and the paragraph after Eq. 3.12.
2. Pathak, Porfyriadis, Strominger & Varela 2017, "Logarithmic corrections to black hole entropy from Kerr/CFT", JHEP 04 (2017) 090, arXiv:1612.04833. **Opened** (ar5iv): abstract, Sec. 1, Sec. 3 (Eqs. 3.1–3.2, 3.16–3.18, 3.24–3.26).
3. Kapec, Sheta, Strominger & Toldo 2023, "Logarithmic Corrections to Kerr Thermodynamics", arXiv:2310.00848. **Opened** in part (TeX): abstract, Secs. 1–3.1 (up to the not-NHEK metric) and the paragraph on Sen's scaling limit in Sec. 3.2.
4. Karan, Punia & Biswas 2024, arXiv:2403.11823, found by the web search, **not opened** (Kerr–Newman family in U(1)²-charged STU supergravity) and a JHEP 01 (2021) 090 article whose title the search did not show.
