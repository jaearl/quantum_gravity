# The Higgs boson mass: an observable on which two surveyed approaches published different numbers

- id: higgs-mass-separator
- kind: note
- status: speculative

Answers task 757. `birefringence-separator` found no observable on which two approaches commit to different numbers; this is one it did not consider, outside the library's 18 gravitational tests. `proposals/README.md` and the Dead ends list do not mention it.

## The idea
Two of the eight surveyed approaches published a number for the mass of the Higgs boson before it was measured. Asymptotic safety, with the Standard Model valid up to the Planck scale, gave about 126 GeV. Non-commutative geometry (the spectral action) gave about 170 GeV. The measured value is 125.09 ± 0.24 GeV. The second missed by about 190 experimental errors and was withdrawn by its authors. Both numbers rest on assumptions beyond the gravitational theory, and after the repair the two no longer disagree.

## Assumptions
1. Asymptotic safety [1]: gravity is asymptotically safe; no new scale between the Fermi and Planck scales; the gravity-induced anomalous dimension of the Higgs self-coupling is positive (A_λ > 0), which [1, abstract] calls "favored by explicit computations existing in the literature". Then m_H equals the lower bound m_min.
2. Non-commutative geometry [3]: the spectral action fixes the Higgs self-coupling at unification scale; the "big desert" (Standard Model running only) carries it down [3, Sec. 1].
3. The measured particle is the Standard Model Higgs boson.
4. The top mass measured at colliders [7] is used as the pole mass. That is a known ambiguity, not quantified here.

## Mathematical structure
**Asymptotic safety.** [1, Eq. 12]: m_min = [126.3 + (m_t − 171.2)/2.1 × 4.1 − (α_s − 0.1176)/0.002 × 1.5] GeV, theoretical uncertainty 2.2 GeV. If instead A_λ < 0, only m_min < m_H < m_max ≃ 174 GeV follows [1, abstract]. The later evaluation [2, Eq. 2.5] gives

M_min = [128.95 + (M_t − 172.9 GeV)/(1.1 GeV) × 2.2 − (α_s − 0.1184)/0.0007 × 0.56] GeV,

with theoretical uncertainty 1.2 GeV (errors in quadrature) or 2.3 GeV (added linearly) [2, Table 3]; its abstract quotes 129 ± 6 GeV with M_t and α_s varied at 2σ.

**Non-commutative geometry.** [3, abstract; Sec. 5.2]: "a Higgs mass of the order of 170 GeV", 168 GeV with a correction; [4] calls it a prediction "in the range 160–180 GeV".

## The numbers against the data

| | m_H (GeV) | Minus measured (GeV) | In experimental errors (0.24 GeV) |
|---|---|---|---|
| Measured, ATLAS + CMS Run 1 [5] | 125.09 ± 0.21 (stat) ± 0.11 (syst) | 0 | 0 |
| Asymptotic safety, 2009 [1] | 126.3 ± 2.2 (theory), at m_t = 171.2 | 1.2 | 5 |
| Asymptotic safety, updated inputs (computed) | 128.19 | 3.10 | 13 |
| Non-commutative geometry, 2006 [3] | about 170 (160–180) | 45 (35–55) | 190 (150–230) |

- Experimental error: √(0.21² + 0.11²) = 0.24 GeV.
- **Updated asymptotic-safety number (computed).** With M_t = 172.52 ± 0.33 GeV [7] and α_s = 0.1184 in [2, Eq. 2.5]: M_min = 128.95 − (0.38/1.1) × 2.2 = 128.19 GeV. Uncertainties: top mass 0.33 × 2.0 = 0.66 GeV; α_s 0.56 GeV per 0.0007; theory 1.2 or 2.3 GeV; measurement 0.24 GeV. In quadrature 1.50 GeV, or 2.47 GeV with the linear theory error. The prediction is high by 3.10 GeV: **2.1σ, or 1.3σ** with the larger theory error. The limit is the prediction's own inputs, not the measurement.
- Equality with the measured value needs M_t = 172.9 − 3.86/2.0 = 170.97 GeV at α_s = 0.1184, which is 1.55 GeV below [7].
- The 170 GeV value was excluded before the discovery: the Tevatron experiments excluded a Standard Model Higgs boson of 170 GeV at 95% confidence in 2008 [6].

## What happened to the losing number
[4] says a real scalar field already present in the spectral model was "wrongly neglected", that including it "invalidates our previous prediction", and that the model is then consistent with a Higgs mass of about 125 GeV. This is a repair after the measurement. As I read [4], the new field's parameters are chosen so that 125 GeV comes out, so the spectral action no longer predicts the mass (judgment; the body of [4] was only searched).

## What it has been checked against
No library entry covers the Higgs mass. The arithmetic is shown above.

## How it differs from existing approaches
Neither prediction is recalculated; both are published and their comparison with data is well known. New here is setting them side by side for task 757, and the 2.1σ figure, my arithmetic from [2] and [7]. [8] studies the two frameworks together; its abstract gives no number. Later asymptotic-safety work gives other values: about 132 GeV with a top mass of 171 GeV in one scenario [9, arXiv comments field]. One web search found no published critique of the A_λ > 0 assumption; that is "not found", not "none exists".

## What it predicts
- Asymptotic safety under assumption 1: m_H = M_min(M_t, α_s). A top pole mass established above about 172.5 GeV, with the theory error on M_min below 1 GeV, would put the prediction more than 3σ high.
- Non-commutative geometry after [4]: no prediction of m_H.
- The other six surveyed approaches: none is recorded in the survey; I did not search for one.

## What would kill it
1. **Not a test of the gravity theories.** If 126 GeV follows in any theory where the Higgs self-coupling and its beta function vanish at the Planck scale, it tests "no new physics below the Planck scale", not asymptotic safety. [1] itself identifies m_H with the Standard Model's lower bound. This is the main weakness.
2. A demonstration that A_λ < 0 in asymptotically safe gravity: then only 126–174 GeV follows.
3. A showing that 170 GeV never followed from the spectral action, because the neglected field was required from the start. Then non-commutative geometry made an error, not a prediction. [4] comes close to saying this.
4. New particles below the Planck scale that change the running: both original numbers lose their premise.

## Not done
No renormalisation-group running was recomputed. [5] is the Run 1 combination; later, more precise measurements were not opened.

## Sources
1. Shaposhnikov & Wetterich 2009, arXiv:0912.0208v2. **Opened**: abstract, Eqs. 12–13 with surrounding text, closing section.
2. Bezrukov, Kalmykov, Kniehl & Shaposhnikov 2012, arXiv:1205.2893. **Opened** in part: abstract, Eq. 2.5, Table 3.
3. Chamseddine, Connes & Marcolli 2006, arXiv:hep-th/0610241. **Opened** in part: abstract, Sec. 1, end of Sec. 5.2.
4. Chamseddine & Connes 2012, arXiv:1208.1030v2. **Opened** in part: abstract, introduction; body searched for "125".
5. ATLAS and CMS Collaborations 2015, Phys. Rev. Lett. 114, 191803, arXiv:1503.07589. **Abstract only.**
6. CDF and D0 Collaborations 2008, arXiv:0808.0534 (preliminary). **Abstract only.** The published 2010 combination, arXiv:1001.4162 (abstract only), excludes 162–166 GeV at 95% confidence.
7. ATLAS and CMS Collaborations 2024, Phys. Rev. Lett. 132, 261902, arXiv:2402.08713. **Abstract only.**
8. Estrada & Marcolli 2012, arXiv:1208.5023. **Abstract only.**
9. Eichhorn & Held 2017, arXiv:1707.01107. **Abstract page only.**
