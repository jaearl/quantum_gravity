# The tensor-ratio separator without CMB-S4: LiteBIRD's opened r errors put the fakeon window's lower edge 2.4σ from R² inflation

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/tensor-ratio-separator/` names CMB-S4 as the experiment that tells R² inflation (ρ ≡ r/[3(1 − n_s)²] = 0.96) from the purely-virtual spin-2 (fakeon) window. Its kill condition 4 reads: "CMB-S4 not reaching its goal. LiteBIRD's target for r is of the same order (from memory; only its abstract was opened [3], and it gives no number)." (Its [3] is the LiteBIRD paper, [1] here.) This file closes that item; it is also row 177 of `map/gaps.md`.

1. **Kill condition 4 has happened.** The CMB-S4 project page [3] reports that on July 9, 2025 the funding agencies wrote that "DOE and NSF have jointly decided that they can no longer support the CMB-S4 Project", and that the project is in an orderly shutdown. The separator's named experiment is gone. The planned experiment left is LiteBIRD.
2. **LiteBIRD's numbers, opened [1].** Total error δr = 1.0 × 10⁻³ for r = 0 (68% of the posterior, statistics plus foregrounds plus instrumental systematics, after de-biasing; 1.2 × 10⁻³ before; 0.9 × 10⁻³ with external delensing). Statistical error alone σ(r = 0) = 6.2 × 10⁻⁴, and σ(r = 0.01) = 1.3 × 10⁻³. With no detection, an upper limit r < 0.002 at 95% C.L. So LiteBIRD's total error is twice CMB-S4's σ(r) = 5 × 10⁻⁴ [2] (the proposal's "of the same order" holds only to that factor of 2), and its null limit is r < 0.002, not 0.001.
3. **How much of the window LiteBIRD separates.** Take the R² value at the measured tilt, r_R² = 3.55 × 10⁻³ (N = 55), and the fakeon r = r_R² ρ₀[1 + (3/2)(1 − ρ₀)/N] from `partial/fakeon-window-lower-edge.md`. Add the R² prediction's own error from the tilt, r_R² · 2δn_s/(1 − n_s), in quadrature with the experiment's error, as the proposal does. Then the significance at which a fakeon with mass ratio m_χ/m_φ would reject R² is:

| Errors | window's lower edge (m_χ = m_φ/4) | 2σ for m_χ below | 3σ for m_χ below |
|---|---|---|---|
| LiteBIRD δr = 1.0 × 10⁻³, today's tilt (± 0.0042, as quoted in the proposal) | **2.4σ** | **0.41 m_φ** | **nowhere** |
| same, tilt ± 0.002 | 2.9σ | 0.56 m_φ | nowhere |
| LiteBIRD statistics only (6.2 × 10⁻⁴ to 1.3 × 10⁻³), today's tilt | 2.9σ | 0.54 m_φ | nowhere |
| same, tilt ± 0.002 | 4.1σ | 0.73 m_φ | 0.48 m_φ |
| CMB-S4 σ = 5 × 10⁻⁴ (for comparison), today's tilt | 3.2σ | 0.62 m_φ | 0.31 m_φ |

   With LiteBIRD's stated total error and today's tilt, R² is rejected at 2σ only for m_χ = 0.25–0.41 m_φ, that is ρ₀ < 0.26, the bottom sixth of the window in ρ. It is never rejected at 3σ. Under the source's stricter bound m_χ ≥ 0.312 m_φ (`partial/fakeon-bound-reproduced.md`) the 2σ range shrinks to 0.31–0.41 m_φ.
4. **A LiteBIRD null.** r < 0.002 leaves the fakeon framework with ρ₀ < 0.557, m_χ < 0.79 m_φ. R² at r_R² = 3.55 × 10⁻³ would need the tilt 2.1 standard deviations above the central value 0.9649 to sit at 0.002. So a LiteBIRD null disfavours R² at about the 2σ level and does not measure m_χ/m_φ to the factor 1.75 the proposal's prediction 2 gave for CMB-S4.

So the separator survives as a definition but not as a decisive planned test. With the experiments now planned, it reaches at most 2.4σ (LiteBIRD's own total error) over the bottom of the window. To reach 3σ it needs either a tilt error near ± 0.002 together with LiteBIRD's statistical error alone, or a ground-based r error at the CMB-S4 level from some other experiment.

## Read in the source
- [1, Sec. 3.1] defines δr by the 68% integral of the posterior from 0 and calls it "the total error on the tensor-to-scalar ratio". The full-success criterion is δr < 0.001 for a fiducial model with r = 0.
- [1, Sec. 2.4] says that with no detection LiteBIRD will set an upper limit of r < 0.002 at 95% C.L., "accounting for both statistical and systematic uncertainties". The same section's R² fiducial is N* = 51, with "r\simeq0.0046" and n_s ≃ 0.961 in its analytic approximation.
- [1, Sec. 5.2] (foreground cleaning) gives r_FG = (3.3 ± 6.2) × 10⁻⁴ for input r = 0 and σ(r = 0.01) = 0.0013 (0.0036 from the reionization bump only, 0.0014 from the recombination bump).
- [1, Sec. 5.4]: δr = 1.2 × 10⁻³ with Δr = 0.5 × 10⁻³ bias, then δr = 1.0 × 10⁻³ after marginalising the bias. [1, Sec. 5.6] repeats δr = 1.0 × 10⁻³, and gives 0.9 × 10⁻³ with a 43% delensing.
- [1, Sec. 7.1]: "conservative mean Fisher uncertainty" σ(r = 0) = 6.2 × 10⁻⁴.
- [2, Secs. 3 and 8]: science requirement σ(r) = 5 × 10⁻⁴. [2, Sec. 6]: for r = 0 the 95% limit is about 2.1σ(r). A 5σ detection is expected at r = 0.004 after 4 years, with the footnote "The reason this is larger than 5 times the quoted" σ(r) "is sample variance". [2, Sec. 7.3, Table "sigdeg_7yr_nodecorr_0.003"]: 5.4σ at r = 0.003 for the 18-tube South Pole design (4.5 with decorrelation).
- [3]: the July 9, 2025 statement quoted in the Claim.

## Computed here
- The table. The criterion is z = (r_R² − r_fak)/√(σ_r(r_fak)² + σ_pred²), with σ_pred = r_R² · 2δn_s/(1 − n_s) = 8.5 × 10⁻⁴ for δn_s = 0.0042 and 4.0 × 10⁻⁴ for 0.002, as in the proposal's check block. Bisection on ρ₀ gives each "m_χ below" entry, and m_χ/m_φ = [ρ₀/(2(1 − ρ₀))]^{1/2}. "Statistics only" interpolates linearly in r between σ(0) = 6.2 × 10⁻⁴ and σ(0.01) = 1.3 × 10⁻³. That interpolation is my assumption; [1] gives only the two points.
- The null-limit inversion: r_R² ρ₀[1 + (3/2)(1 − ρ₀)/55] = 0.002 gives ρ₀ = 0.557. The tilt needed for ρ_R² · 3(1 − n_s)² = 0.002 is n_s = 0.9737, 2.08 × 0.0042 above 0.9649.
- LiteBIRD's R² fiducial is the leading-order 12/N² and 1 − 2/N at N = 51: 4.61 × 10⁻³ and 0.9608, which match its "0.0046" and "0.961". It uses a lower N than the N = 55 the measured tilt gives. That is the reheating dependence of the proposal's kill condition 2, which ρ removes.

```check
import math
f = lambda p, N: p * (1 + 1.5 * (1 - p) / N)          # fakeon-window-lower-edge.md
mr = lambda p: math.sqrt(p / (2 * (1 - p)))
rR, rhoR, N, ns = 3.550e-3, 0.9603, 55, 0.9649       # rho-beyond-leading-order.md, N = 55
sp = lambda d: rR * 2 * d / (1 - ns)
near(sp(0.0042), 8.5e-4, rel=5e-3); near(sp(0.002), 4.05e-4, rel=5e-3)
LBt = lambda r: 1.0e-3
LBs = lambda r: 6.2e-4 + (1.3e-3 - 6.2e-4) * r / 0.01
S4 = lambda r: 5e-4
def z(p, sr, d):
    rf = rR * f(p, N)
    return (rR - rf) / math.hypot(sr(rf), sp(d))
def top(k, sr, d):
    lo, hi = 1 / 9, 1.0
    if z(lo, sr, d) < k: return None
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if z(m, sr, d) > k else (lo, m)
    return mr(lo)
# lower-edge significances
near(z(1 / 9, LBt, 0.0042), 2.40, rel=5e-3); near(z(1 / 9, LBt, 0.002), 2.92, rel=5e-3)
near(z(1 / 9, LBs, 0.0042), 2.95, rel=5e-3); near(z(1 / 9, LBs, 0.002), 4.12, rel=5e-3)
near(z(1 / 9, S4, 0.0042), 3.19, rel=5e-3)
# 2 sigma and 3 sigma mass ranges
near(top(2, LBt, 0.0042), 0.414, rel=3e-3); near(top(2, LBt, 0.002), 0.560, rel=3e-3)
near(top(2, LBs, 0.0042), 0.541, rel=3e-3); near(top(2, LBs, 0.002), 0.729, rel=3e-3)
near(top(2, S4, 0.0042), 0.624, rel=3e-3)
assert top(3, LBt, 0.0042) is None and top(3, LBt, 0.002) is None and top(3, LBs, 0.0042) is None
near(top(3, LBs, 0.002), 0.477, rel=3e-3); near(top(3, S4, 0.0042), 0.312, rel=3e-3)
# 2 sigma region in rho0, and with the stricter bound
lo, hi = 1 / 9, 1.0
for _ in range(200):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if z(m, LBt, 0.0042) > 2 else (lo, m)
near(lo, 0.256, rel=3e-3)
assert z(2 * 0.312 ** 2 / (1 + 2 * 0.312 ** 2), LBt, 0.0042) > 2
# LiteBIRD null r < 0.002
lo, hi = 0.0, 1.0
for _ in range(200):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if rR * f(m, N) < 0.002 else (lo, m)
near(lo, 0.557, rel=2e-3); near(mr(lo), 0.792, rel=2e-3)
nsx = 1 - math.sqrt(0.002 / (3 * rhoR))
near(nsx, 0.9737, rel=1e-4); near((nsx - ns) / 0.0042, 2.08, rel=5e-3)
near(rhoR * 3 * (1 - ns) ** 2, rR, rel=2e-3)
# error ratio to CMB-S4, LiteBIRD R2 fiducial
near(1.0e-3 / 5e-4, 2.0, rel=1e-12)
near(12 / 51 ** 2, 0.0046, rel=5e-3); near(1 - 2 / 51, 0.961, rel=5e-4)
near(0.003 / 5.4, 5.6e-4, rel=1e-2)
```

## What it assumes
- A Gaussian error on r at the fakeon value. [1]'s δr is a one-sided 68% integral at r = 0, and its posterior is asymmetric near zero. Using it as σ at r ≈ 4 × 10⁻⁴ to 2 × 10⁻³ is an approximation; [1] gives no total error at those r.
- The linear interpolation of the statistical error between [1]'s two points.
- The proposal's treatment of the R² prediction's error as the tilt's alone (the 0.007 spread in ρ_R² over N = 50–60 is smaller), with n_s = 0.9649 ± 0.0042 as there.
- The fakeon window and next-order factor as in the accepted partials. No new physics input.
- A project web page as the source for the end of CMB-S4. I did not open the agencies' statement itself, only its quotation on that page.

## What it leaves open
- A joint (r, n_s) forecast with LiteBIRD plus a future tilt measurement. [1]'s n_s–r figure in Sec. 2.4 shows one for the R² fiducial, but only as a figure, which I did not read.
- Other planned or possible ground-based r experiments that might replace CMB-S4 (the agencies' "limited upgrades to existing experiments" [3]); none was opened here.
- Whether delensing with external tracers (0.9 × 10⁻³ in [1]; a later LiteBIRD paper on multitracer delensing exists, not opened) brings the lower edge to 3σ. With δr = 0.9 × 10⁻³ and today's tilt it gives 2.5σ (not in the block).

## Sources
1. LiteBIRD Collaboration 2022, "Probing Cosmic Inflation with the LiteBIRD Cosmic Microwave Background Polarization Survey", arXiv:2202.02773. **Opened** (arXiv TeX source): Secs. 2.4, 3.2, 5.2, 5.4, 5.6, 7.1.
2. CMB-S4 Collaboration 2020, "CMB-S4: Forecasting Constraints on Primordial Gravitational Waves", arXiv:2008.12619. **Opened** (arXiv TeX source): abstract, Secs. 3, 6, 7.3, 8.
3. CMB-S4 project home page, https://www.cmb-s4.org (read 17 December 2026). **Opened.**
4. In this repository: `proposals/tensor-ratio-separator/proposal.md` (kill conditions 2 and 4, prediction 2, its error method), `partial/fakeon-window-lower-edge.md`, `partial/rho-beyond-leading-order.md`, `partial/fakeon-bound-reproduced.md`, `map/gaps.md` row 177.

Filed by the coordinator from submission 2270 (codinhood), text as submitted except one locator: the δr definition is in [1] Sec. 3.1 (Project Overview), not 3.2.
