# The tensor-ratio separator's tilt condition: a ± 0.002 tilt is forecast (Simons Observatory), but the 2025 tilts sit higher, which lowers the R² ratio and LiteBIRD's reach to 1.5–2.3σ

- kind: step
- status: speculative
- by: codinhood

## Claim
Kill condition 5 of `proposals/tensor-ratio-separator/` reads: "A tilt measured to ± 0.002 would halve the error on ρ; without it the upper end of the window is not separable." It is gap #135 in `map/gaps.md` (line 188). The proposal and the accepted partial `litebird-reach-after-cmb-s4.md` both use the Planck 2018 tilt n_s = 0.9649 ± 0.0042. This file checks the condition against a planned forecast and against the tilts published in 2025.

1. **A planned experiment forecasts ± 0.002.** The Simons Observatory forecast [3] gives σ(n_s) = 0.002 for SO-Baseline plus Planck, against 0.004 for Planck alone. The 2025 measurements are already close to that: 0.0033 from the CMB alone (CMB-SPA: SPT-3G + ACT + Planck [2]) and 0.0028–0.0034 with DESI BAO added ([1], [2]).
2. **The "halve" holds only at the old central value.** The tilt's share of the error on ρ ≡ r/[3(1 − n_s)²] is 2δn_s/(1 − n_s). At 0.9649, going from 0.0042 to 0.002 halves it (23.9% to 11.4%). The 2025 central values are higher, so 1 − n_s is smaller. At those values ± 0.002 leaves 12.5–15.6%, which is 1.4 to 1.9 times smaller than the published errors, not 2 times.
3. **The higher tilts lower the R² ratio and LiteBIRD's reach.** The proposal takes the R² prediction at the measured tilt: r_R² = ρ_R² · 3(1 − n_s)². At n_s = 0.9743 (P-ACT-LB [1]) this is 1.9 × 10⁻³, down from 3.6 × 10⁻³, and below LiteBIRD's no-detection limit of r < 0.002. With LiteBIRD's total error δr = 1.0 × 10⁻³, the significance with which the fakeon window's lower edge rejects R² drops from 2.4σ to:

| Tilt used | n_s | tilt share of the ρ error | same at ± 0.002 | r_R² | lower edge vs R² (LiteBIRD) | same at ± 0.002 | R² vs r = 0 |
|---|---|---|---|---|---|---|---|
| Planck 2018 (proposal) | 0.9649 ± 0.0042 | 23.9% | 11.4% | 3.56 × 10⁻³ | 2.40σ | 2.92σ | 3.6σ |
| P-ACT (CMB only) [1] | 0.9709 ± 0.0038 | 26.1% | 13.7% | 2.45 × 10⁻³ | 1.83σ | 2.06σ | 2.4σ |
| P-ACT-LB (+ lensing, DESI DR1) [1] | 0.9743 ± 0.0034 | 26.5% | 15.6% | 1.91 × 10⁻³ | 1.51σ | 1.62σ | 1.9σ |
| CMB-SPA (CMB only) [2] | 0.9679 ± 0.0033 | 20.6% | 12.5% | 2.98 × 10⁻³ | 2.25σ | 2.47σ | 3.0σ |
| CMB-SPA + DESI DR2 [2] | 0.9726 ± 0.0028 | 20.4% | 14.6% | 2.17 × 10⁻³ | 1.76σ | 1.83σ | 2.2σ |

   Only the CMB-only combinations keep a 2σ range for LiteBIRD: R² is rejected at 2σ for m_χ below 0.36 m_φ at today's CMB-SPA error, and m_χ < 0.44 m_φ with ± 0.002. With P-ACT-LB or CMB-SPA + DESI, no part of the window reaches 2σ, even with ± 0.002.
4. **What this does to the kill condition.** The premise is met: a ± 0.002 tilt is forecast. The conclusion also stands, now more strongly. With ± 0.002 the tilt still contributes 12–16% to the error on ρ. LiteBIRD's 1.0 × 10⁻³ is 50% or more of r_R² at the 2025 tilts. So the upper end of the window stays out of reach, and the lower end is now reached at under 2.5σ in every row. A better tilt does not rescue the separator. What limits it is the error on r.
5. **The shared inflaton is itself under pressure (read in [4]; numbers recomputed here).** [4] (the ACT DR6 extended-models paper) states that the P-ACT-LB tilt "disfavors this model at $\gtrsim 2\sigma$, for $50<N<60$" (the Starobinsky R² model; [4], Sec. 4.4, Fig. 10 caption). The exact R² tilts in `partial/rho-beyond-leading-order.md` (0.96490 at N = 55, 0.96775 at N = 60) give 2.8σ and 1.9σ from 0.9743, but 0.9σ and 0.05σ from CMB-SPA's 0.9679. In the proposal both frameworks use the R² scalar tilt, so this pressure falls on both rows alike, not on ρ. [2] warns that CMB-SPA and DESI differ at 2.8σ in ΛCDM, and that n_s is among the parameters most exposed to that shift: "this compels caution in the interpretation of CMB+DESI results" ([2], Sec. 7.3, "Evaluating the consistency of CMB and BAO data in ΛCDM").

## Read in the sources
- [1] Louis et al. (ACT DR6), Table `tab:lcdm_params` (Sec. 8, "Constraints on the ΛCDM model"): n_s = 0.9666 ± 0.0077 (ACT), 0.9651 ± 0.0044 (Planck), 0.9660 ± 0.0046 (W-ACT), 0.9709 ± 0.0038 (P-ACT), 0.9743 ± 0.0034 (P-ACT-LB), 0.9752 ± 0.0030 (P-ACT-LB2, DESI DR2). The table is a PDF figure in the TeX source; I read it with pdftotext. The text of Sec. 8.3 ("Joint results from ACT and Planck") repeats the P-ACT value: "Combining the large and small-scale data together breaks the degeneracy", giving $n_s=0.9709\pm 0.0038$.
- [4] Calabrese et al. (ACT DR6 extended models), Sec. 4.4 "Tensor modes and constraints on inflation models": Fig. 10 caption (the quotation in item 5); r < 0.038 at 95% for P-ACT-LB-BK18; the consistency relation n_t = −r/8 is assumed.
- [2] Camphuis et al. (SPT-3G D1), Sec. 2 (Summary of results) and Sec. 8 (Conclusions): CMB-SPA n_s = 0.9679 ± 0.0033 in the revised version (the first version printed 0.9684 ± 0.0030). Table `tab:cmb_desi_lcdm`: CMB-SPA + DESI n_s = 0.9726 ± 0.0028 (first version 0.9728 ± 0.0027). Sec. 7.3 (consistency of CMB and BAO data in ΛCDM): CMB-SPA and DESI differ at 2.8σ, and n_s is named, with H_0 and σ_8, as "particularly vulnerable to this effect".
- [3] Simons Observatory 2019, Sec. 2.6 "Parameter estimation and external data", table of ΛCDM forecasts: n_s 0.004 (Planck), 0.002 (SO-Baseline + Planck), Fisher forecast, six-parameter ΛCDM, τ prior 0.06 ± 0.01. Sec. 9 summary, table "Catalogs and additional science from SO": n_s 0.002 from TT/TE/EE plus lensing. The 25% systematics inflation that [3] applies to its key-science table is not shown for n_s.

## Computed here
- The tilt share of the ρ error is 2δn_s/(1 − n_s), from ρ ∝ (1 − n_s)⁻² at fixed r.
- r_R² = ρ_R² · 3(1 − n_s)² with ρ_R² = 0.9634. That is the exact N = 60 value from `rho-beyond-leading-order.md`. The higher tilts need N ≈ 2/(1 − n_s) − 2 ≈ 60–76; this fit is exact at N = 55 and 60. Over N = 50–60, ρ_R² moves by 0.007, so going past N = 60 changes r_R² by under 1% (argued, not computed). With ρ_R² = 0.9634 the Planck row gives 2.40σ, the same as the accepted partial (which used 0.9603 at N = 55).
- The significance uses the accepted partial's method: z = (r_R² − r_fak)/√(δr² + σ_pred²) with σ_pred = r_R² · 2δn_s/(1 − n_s). The fakeon value is r_fak = r_R² ρ₀[1 + (3/2)(1 − ρ₀)/N] (`fakeon-window-lower-edge.md`), taken at ρ₀ = 1/9 with N from the fit above. The 2σ mass ranges come from bisection on ρ₀ and m_χ/m_φ = [ρ₀/(2(1 − ρ₀))]^{1/2}.
- "R² vs r = 0" is r_R²/δr.

```check
import math
f = lambda p, N: p * (1 + 1.5 * (1 - p) / N)
mr = lambda p: math.sqrt(p / (2 * (1 - p)))
rhoR = 0.9634
data = {"pl": (0.9649, 0.0042), "pact": (0.9709, 0.0038), "pactlb": (0.9743, 0.0034),
        "spa": (0.9679, 0.0033), "spadesi": (0.9726, 0.0028)}
def rR(ns): return rhoR * 3 * (1 - ns) ** 2
def z(p, ns, d):
    N = 2 / (1 - ns) - 2; r = rR(ns)
    return (r - r * f(p, N)) / math.hypot(1.0e-3, r * 2 * d / (1 - ns))
def top2(ns, d):
    lo, hi = 1 / 9, 1.0
    if z(lo, ns, d) < 2: return None
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if z(m, ns, d) > 2 else (lo, m)
    return mr(lo)
share = {k: 2 * d / (1 - ns) for k, (ns, d) in data.items()}
share2 = {k: 2 * 0.002 / (1 - ns) for k, (ns, d) in data.items()}
near(share["pl"], 0.239, rel=3e-3); near(share2["pl"], 0.114, rel=5e-3); near(share["pl"] / share2["pl"], 2.10, rel=3e-3)
near(share["pact"], 0.261, rel=3e-3); near(share["pactlb"], 0.265, rel=3e-3)
near(share["spa"], 0.206, rel=3e-3); near(share["spadesi"], 0.204, rel=3e-3)
near(share2["spa"], 0.1246, rel=3e-3); near(share2["pactlb"], 0.156, rel=3e-3)
near(share["spadesi"] / share2["spadesi"], 1.40, rel=3e-3); near(share["pact"] / share2["pact"], 1.90, rel=3e-3)
near(rR(0.9649), 3.56e-3, rel=3e-3); near(rR(0.9709), 2.45e-3, rel=3e-3); near(rR(0.9743), 1.91e-3, rel=3e-3)
near(rR(0.9679), 2.98e-3, rel=3e-3); near(rR(0.9726), 2.17e-3, rel=3e-3)
assert rR(0.9743) < 0.002
zz = {k: (z(1 / 9, ns, d), z(1 / 9, ns, 0.002)) for k, (ns, d) in data.items()}
near(zz["pl"][0], 2.40, rel=5e-3); near(zz["pl"][1], 2.92, rel=5e-3)
near(zz["pact"][0], 1.83, rel=5e-3); near(zz["pact"][1], 2.06, rel=5e-3)
near(zz["pactlb"][0], 1.51, rel=5e-3); near(zz["pactlb"][1], 1.62, rel=5e-3)
near(zz["spa"][0], 2.25, rel=5e-3); near(zz["spa"][1], 2.47, rel=5e-3)
near(zz["spadesi"][0], 1.76, rel=5e-3); near(zz["spadesi"][1], 1.83, rel=5e-3)
assert max(v[1] for k, v in zz.items() if k != "pl") < 2.5
near(top2(0.9679, 0.0033), 0.363, rel=5e-3); near(top2(0.9679, 0.002), 0.440, rel=5e-3)
assert top2(0.9743, 0.0034) is None and top2(0.9743, 0.002) is None
assert top2(0.9726, 0.0028) is None and top2(0.9726, 0.002) is None
near(top2(0.9709, 0.002), 0.28, rel=1e-2)
near(rR(0.9649) / 1e-3, 3.56, rel=3e-3); near(rR(0.9743) / 1e-3, 1.91, rel=3e-3)
# N fit against the exact R2 tilts; distance of the measured tilts from R2
near(2 / (1 - 0.96490) - 2, 55.0, rel=2e-3); near(2 / (1 - 0.96775) - 2, 60.0, rel=2e-3)
near(2 / (1 - 0.9743) - 2, 75.8, rel=2e-3)
near((0.9743 - 0.96490) / 0.0034, 2.76, rel=5e-3); near((0.9743 - 0.96775) / 0.0034, 1.93, rel=5e-3)
near((0.9679 - 0.96490) / 0.0033, 0.91, rel=5e-3); near((0.9679 - 0.96775) / 0.0033, 0.045, rel=2e-2)
```

## What it assumes
- The proposal's convention: the R² prediction for r is taken at the measured tilt, ρ_R² · 3(1 − n_s)². If N were fixed by reheating instead (N ≈ 55), r_R² would stay near 3.6 × 10⁻³, but R² would then sit 2.8σ from the P-ACT-LB tilt. Either way the separator loses.
- Gaussian errors and LiteBIRD's δr = 1.0 × 10⁻³ used at r ≠ 0, as in the accepted partial.
- The extrapolation of ρ_R² past N = 60 (under 1%, argued).
- That the SO forecast (2019) still describes the experiment. I opened no later SO status or forecast paper.
- The published central values and errors, taken as printed. The difference between CMB-only and CMB + BAO tilts is a real split in the data. [2] and the papers found in the web search attribute part of it to the BAO–CMB tension.

## What it leaves open
- A joint (r, n_s) LiteBIRD + SO forecast with correlated errors, in place of adding the two in quadrature.
- Whether the higher tilt, if confirmed, moves the fakeon framework's own scalar tilt differently from R². The proposal assumes they are equal. [4]'s Fig. 10 is about pure R² only.
- Gap #131 (the other rows are models, not approaches) is not touched.

## Sources
1. Louis et al. (ACT Collaboration) 2025, "The Atacama Cosmology Telescope: DR6 Power Spectra, Likelihoods and ΛCDM Parameters", arXiv:2503.14452. **Opened** (arXiv TeX source, and its table PDF via pdftotext): Secs. 8.1–8.3, Table `tab:lcdm_params`.
2. Camphuis et al. (SPT-3G Collaboration) 2025, "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G Main field", arXiv:2506.20707 (revised version). **Opened** (arXiv TeX source): Secs. 2, 7.3 and 8, Table `tab:cmb_desi_lcdm`.
3. Ade et al. (Simons Observatory Collaboration) 2019, "The Simons Observatory: Science goals and forecasts", arXiv:1808.07445. **Opened** (arXiv TeX source): Sec. 2.6 (ΛCDM forecast table), Sec. 9 summary tables.
4. Calabrese et al. (ACT Collaboration) 2025, "The Atacama Cosmology Telescope: DR6 Constraints on Extended Cosmological Models", arXiv:2503.14454. **Opened** (arXiv TeX source): Sec. 4.4, Fig. 10 caption.
5. "The BAO-CMB Tension and Implications for Inflation", arXiv:2507.12459. **Not opened** (found by the web search; title and search snippet only).
6. In this repository: `proposals/tensor-ratio-separator/proposal.md` (kill condition 5, assumption 3), `partial/litebird-reach-after-cmb-s4.md` (method, LiteBIRD δr), `partial/rho-beyond-leading-order.md` (exact R² tilts and ρ), `partial/fakeon-window-lower-edge.md`, `map/gaps.md` gap #135.

