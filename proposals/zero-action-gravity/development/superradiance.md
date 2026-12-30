# Black-hole superradiance and the hidden scalars of zero-action-gravity

- proposal: zero-action-gravity, revision 3
- task: 3145

## Result

1. **Black-hole mass-spin measurements exclude each hidden scalar from about 4 × 10⁻¹⁴ to 2 × 10⁻¹¹ eV.** The primary published exclusion for a light scalar with weak self-interaction is "6×10⁻¹³ eV < μ_a < 2×10⁻¹¹ eV", "suggested by" stellar spin measurements [A, abstract]. It holds "regardless of the model or the abundance of the boson" [A, Sec. I], so it does not depend on whether the scalars were ever produced in the early universe. Brito, Cardoso & Pani's table of current limits [D, Table 4] widens the lower end: "3.8 × 10⁻¹⁴ < m_S" from black-hole mass-spin measurements (indirect), and 5.2 × 10⁻¹³ to 6.5 × 10⁻¹² eV directly from Cygnus X-1. Its upper end is printed "2 × 3.4 × 10⁻¹¹", which is garbled, so I keep [A]'s 2 × 10⁻¹¹ eV, the narrower choice. The table's bounds are "typically at 1σ", and some carry caveats. The framework's hidden scalars are free and minimally coupled. They have no self-interaction, which is where the bound is strongest: in [A]'s variables that is f_a → ∞, and the "bosenova" that can switch the bound off never happens.

2. **Seventy scalars do not weaken it.** Each species grows its own cloud from its own quantum seed. To first approximation the clouds grow independently, so a window excluded for one scalar is excluded for each of the seventy at that mass. Seventy clouds at one common mass gain little: spin-down takes of order 10² e-foldings ([E], Sec. 4.1, in summary and in the reviewer's reading of Eq. 57), and 70 seeds save ln 70 ≈ 4 of them, a few per cent. Limits from the clouds' own gravitational-wave emission would *weaken* with N at one mass, because each cloud is smaller; none is used here. Stott & Marsh exclude "N_ax ≳ 30" fields [B, abstract], but only for mass distributions spread across the probed range. The framework's 67 to 110 scalars could share one mass, or all lie outside the range, so their bound does not apply to the framework directly.

3. **Gravitational-wave events add a window, 1.3 to 2.7 × 10⁻¹³ eV** [C, abstract]. It assumes f_a ≳ 10¹⁴ GeV, which a free field satisfies. This window lies inside item 1's widened range.

4. **Supermassive holes: published exclusions** [D, Table 4], from mass-spin measurements: 5.5 × 10⁻²⁰ to 1.3 × 10⁻¹⁶ eV and 2.5 × 10⁻²¹ to 1.2 × 10⁻²⁰ eV. M87's mass and spin add 2.9 to 4.6 × 10⁻²¹ eV, inside the second range. The same table lists null continuous-wave and background searches, 1.2 × 10⁻¹³ to 2.5 × 10⁻¹² eV in pieces, also inside item 1's range.

5. **Combined with the hidden-scalars note** (task 3135, `development/hidden-scalars.md`, on branch task/3135; overclosure above about 4 × 10⁻¹² eV at H_I = 4.7 × 10¹³ GeV, a threshold `isocurvature.md` raises to 2 to 5 × 10⁻¹¹ eV; the rows below keep the earlier boundary. Up to 2 × 10⁻¹¹ eV superradiance excludes the mass anyway, and from there to the new threshold isocurvature does at this H_I, by `isocurvature.md` Result 3):

| Mass of a hidden scalar | Inflation at its upper bound (H_I ≈ 5 × 10¹³ GeV) | Low-scale inflation (H_I ≲ 10⁷ GeV) |
|---|---|---|
| H_I < m < 0.1/ℓ | allowed | allowed |
| 2 × 10⁻¹¹ eV < m < H_I | excluded (overclosure) | allowed |
| 4 × 10⁻¹² to 2 × 10⁻¹¹ eV | excluded (superradiance and overclosure) | excluded (superradiance) |
| 3.8 × 10⁻¹⁴ to 4 × 10⁻¹² eV | excluded (superradiance only; 6 × 10⁻¹³ upward from [A], below that from [D] at 1σ) | excluded (superradiance) |
| 1.3 × 10⁻¹⁶ to 3.8 × 10⁻¹⁴ eV | excluded (isocurvature) for H_I > 1.8 × 10¹³ GeV (r > 0.005); partly open below that, wholly open only for H_I < 4.6 × 10¹² GeV (r < 3.4 × 10⁻⁴) (`isocurvature.md`) | allowed |
| 5.5 × 10⁻²⁰ to 1.3 × 10⁻¹⁶ eV | excluded (supermassive, [D]) | excluded (supermassive, [D]) |
| 1.2 × 10⁻²⁰ to 5.5 × 10⁻²⁰ eV | allowed (isocurvature never closes it: that would need r > 0.24; `isocurvature.md`) | allowed |
| 2.5 × 10⁻²¹ to 1.2 × 10⁻²⁰ eV | excluded (supermassive, [D]) | excluded (supermassive, [D]) |
| below 2.5 × 10⁻²¹ eV | not covered by superradiance | not covered |

So superradiance closes 3.8 × 10⁻¹⁴ to 2 × 10⁻¹¹ eV (firmly from 6 × 10⁻¹³ eV upward) and two supermassive bands, whatever the cosmology. With high-scale inflation, everything light above 3.8 × 10⁻¹⁴ eV is closed. Superradiance leaves three light windows: 1.3 × 10⁻¹⁶ to 3.8 × 10⁻¹⁴ eV, 1.2 to 5.5 × 10⁻²⁰ eV, and below 2.5 × 10⁻²¹ eV. Isocurvature closes the first for H_I > 1.8 × 10¹³ GeV and never closes the other two (`isocurvature.md`; sentence corrected after review 2566). Below about 10⁻²⁰ eV the scalars would also be a fuzzy-dark-matter component, which this note does not check. The heavy range (masses above the inflation scale) is untouched: a cloud needs a Compton wavelength comparable to the hole, and no hole is small enough for masses above about 10⁻¹⁰ eV [A, Sec. I: the window is "between 10⁻²⁰ and 10⁻¹⁰ eV"].

**Scorecard.** No verdict moves. The `kerr-ringdown` cell named "superradiant clouds of hidden scalars near 10⁻¹² eV" as a route to in-tension. That route is real, but it closes bands of masses only: the framework does not fix the scalars' masses, so it can avoid them. Kill condition 6 is untouched for the same reason. The proposal's next revision (task 3148) should say that the hidden scalars lie outside the bands above.

## Calculation

**Step 1: where the clouds grow.** The relevant parameter is α = r_g μ, with r_g = GM [A, Eq. 2]. Superradiant growth needs α/ℓ ≤ ½ for the cloud's orbital number ℓ [A, Eq. 6], and it is fast for α between about 0.1 and 0.5. For α ≪ 1 the growth rate is Im ω ∝ (Mμ)^{4ℓ+5}/M times the superradiance factor (am/M − 2μr₊), which vanishes at the critical spin [D, Eq. 5.27]: steep in α, so clouds grow fast only near α ~ 0.1 to 0.5. In eV, μ = α ħc³/(GM).

**Step 2: hole masses.** Stellar spins come from holes of about 5 to 20 solar masses. The window at α = 0.1 to 0.5 then spans roughly 10⁻¹² to 10⁻¹¹ eV, consistent with [A]'s published range, which also uses the measured spins and ages. [D]'s Eq. 5.27 does not let 5 to 20 M_⊙ holes reach 3.8 × 10⁻¹⁴ eV: for a 20 M_⊙ hole at χ = 0.9 a single field e-fold there takes about 2.7 × 10¹⁰ yr. Which measurements set [D]'s lower end of 3.8 × 10⁻¹⁴ eV [Table 4] is not traced here; [D] cites four analyses for that row (source check, task 3625). The bands assume no couplings beyond gravity: non-linear interactions with other light fields can damp cloud growth (Mathur, Rajendran & Tanin, arXiv:2004.12326, abstract), which does not apply to the free scalars treated here. The conversion matches [D, Eq. 5.25], 1 eV ≈ 7.5 × 10⁹ M_⊙⁻¹. Supermassive holes of 10⁶ to 10⁹ solar masses give about 10⁻²⁰ to 10⁻¹⁶ eV.

**Step 3: many species.** The clouds of different species draw on the same hole. In the linear regime each grows as e^{Γt} independently, so the hole spins down at least as fast as with the fastest-growing species alone. Interactions between clouds, through the metric only, are higher order in the cloud's mass fraction (assumed negligible here).

```check
import math
hbar_eVs = 6.582119569e-16           # eV s
tsun = 4.925490947e-6                # G M_sun / c^3, s
mu = lambda alpha, M: alpha * hbar_eVs / (tsun * M)    # eV
# Step 2: stellar holes 5-20 M_sun at alpha 0.1-0.5
lo, hi = mu(0.1, 20), mu(0.5, 5)
assert 6e-13 < lo < 7e-13 and 1.3e-11 < hi < 1.4e-11
# the published window [A] sits on this range
assert lo < 2e-11 and hi > 6e-13
# supermassive holes 1e6-1e9 M_sun
assert 1e-20 < mu(0.1, 1e9) < 2e-20 and 6e-17 < mu(0.5, 1e6) < 7e-17
# the upper end of all astrophysical windows: a 3 M_sun hole at alpha = 0.5
assert mu(0.5, 3) < 1e-10
# combine with the hidden-scalars note: overclosure above ~4e-12 eV at the highest H_I
over = 4e-12
assert 6e-13 < over < 2e-11            # the superradiance band covers the overclosure threshold
# heavy range: 10 H_I to 0.1/l, in eV, against the largest superradiance mass
HI_GeV = 4.7e13
assert 10 * HI_GeV * 1e9 / 1e-10 > 1e32
# [D, Eq. 5.25]: 1 eV = 7.5e9 / M_sun in G = c = hbar = 1
assert abs(1 / mu(1, 1) / 7.5e9 - 1) < 0.01
# combined table: the excluded bands [D, Table 4] and [A], and the surviving light windows
bands = [(2.5e-21, 1.2e-20), (5.5e-20, 1.3e-16), (3.8e-14, 2e-11)]
assert all(a < b for a, b in bands) and all(bands[i][1] < bands[i + 1][0] for i in range(2))
assert 3.8e-14 < 1.3e-13 and 2.7e-13 < 2e-11          # GWTC-2 window [C] lies inside the stellar band
assert 3.8e-14 < 5.2e-13 and 6.5e-12 < 2e-11          # so does Cyg X-1
assert bands[2][0] < over                             # high-scale inflation: all light masses above 3.8e-14 closed
# many species at one mass: ln 70 against ~100 e-foldings
assert 0.03 < math.log(70) / 100 < 0.05
```

## What it changes in the proposal

- Prediction 1 should state the bands the hidden scalars avoid: 3.8 × 10⁻¹⁴ to 2 × 10⁻¹¹ eV (black-hole mass-spin measurements [D, Table 4]; firm from 6 × 10⁻¹³ eV), 5.5 × 10⁻²⁰ to 1.3 × 10⁻¹⁶ eV and 2.5 × 10⁻²¹ to 1.2 × 10⁻²⁰ eV (supermassive), all at the 1σ level of [D] where [A] does not cover them.
- If they lie in the light range, the framework has a sharp prediction in the opposite direction. Seventy free scalars with masses just outside the excluded band would make spin-down signatures and continuous gravitational waves from clouds ([A], title and abstract) a target for observation.

## Not done

- The primary supermassive papers behind [D, Table 4] (its refs. 103, 11, 12, 124, 637, 714) were not opened; the ranges are taken from the review's table.
- The upper end of [D]'s stellar range, printed "2 × 3.4 × 10⁻¹¹" on ar5iv, not checked against the journal version.
- Fuzzy-dark-matter and other cosmological limits below 10⁻²⁰ eV.
- Cloud interactions and level mixing among 70 species (step 3, assumed).
- (Done since: the isocurvature limit, in `development/isocurvature.md`: m > 2.5 to 6.3 × 10⁻¹⁸ eV × (4.7 × 10¹³ GeV/H_I)⁴ is excluded.)
- How [A]'s exclusion was derived (the spin data and ages used): its Sec. IV was read only in summary.
- [E]'s Eq. 57 (the number of quanta to spin a hole down) was read only in a summary; the "of order 10² e-foldings" also follows the reviewer's reading.

## Review notes

1. (Coordinator, 5 December 2026.) `hidden-scalars.md` Step 4 is now evaluated (correction of submission 804): with Planck's β_iso < 0.038 and N_pre = 60, isocurvature closes the light range above about 3.5 × 10⁻¹⁹ eV at the highest H_I, illustratively. In the high-scale column, "allowed (isocurvature not settled)" for 1.3 × 10⁻¹⁶ to 3.8 × 10⁻¹⁴ eV then reads excluded (isocurvature, illustrative); 1.2 to 5.5 × 10⁻²⁰ eV and below 2.5 × 10⁻²¹ eV survive.

2. (Task 3356, 7 December 2026, from `development/isocurvature.md`.) "Isocurvature not settled" in Result 5 is replaced by that file's table: the window 1.3 × 10⁻¹⁶ to 3.8 × 10⁻¹⁴ eV is closed for H_I > 1.8 × 10¹³ GeV, partly open below that and whole only for H_I < 4.6 × 10¹² GeV; 1.2 to 5.5 × 10⁻²⁰ eV and masses below 2.5 × 10⁻²¹ eV stay open at every allowed H_I. The row "2 × 10⁻¹¹ eV < m < H_I, excluded (overclosure)" keeps the earlier overclosure boundary; with the new threshold (up to 5 × 10⁻¹¹ eV) the stretch from 2 × 10⁻¹¹ eV to it is excluded at the highest H_I by isocurvature instead, so the row's verdict stands. Review note 1's "3.5 × 10⁻¹⁹ eV, illustratively" is superseded by 2.5 to 6.3 × 10⁻¹⁸ eV. No band of this file's own (items 1 to 4) changes.

## Sources

- [A] Arvanitaki, Baryakhtar & Huang 2015, "Discovering the QCD Axion with Black Holes and Gravitational Waves", arXiv:1411.2263: abstract, Sec. I, Sec. II.A (Eqs. 2, 6), Sec. II.B (Eqs. 9, 10). **Opened** in part; Sec. IV in summary only.
- [B] Stott & Marsh 2018, "Black Hole Spin Constraints on the Mass Spectrum and Number of Axion-like Fields", arXiv:1805.02016. **Abstract opened.**
- [C] Ng, Vitale, Hannuksela & Li 2021, "Constraints on ultralight scalar bosons within black hole spin measurements from LIGO-Virgo's GWTC-2", arXiv:2011.06010. **Abstract opened.**
- [D] Brito, Cardoso & Pani, "Superradiance", arXiv:1501.06570 (current version, ar5iv). **Opened:** Table 4 and its caption, Eqs. 5.25 and 5.27.
- [E] Arvanitaki & Dubovsky 2011, "Exploring the String Axiverse with Precision Black Hole Physics", arXiv:1004.3558. **Abstract opened**; Sec. 4.2 read; Sec. 4.1 in summary only.
- `development/hidden-scalars.md` (branch task/3135); `scorecard/kerr-ringdown.md`; `proposals/zero-action-gravity/proposal.md` (prediction 1, kill condition 6).
