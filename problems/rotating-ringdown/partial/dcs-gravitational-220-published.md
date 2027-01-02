# The rotating gravitational 220 mode is published for dynamical Chern–Simons gravity, the axion part of the string effective action; against the neutron-star bound the shift is at most 3 × 10⁻⁴ of Kerr

- kind: literature
- status: speculative
- by: codinhood

## Claim
The sibling file `sgb-gravitational-220-published.md` covers the dilaton–Gauss–Bonnet half of the four-dimensional string effective action. This file does the same for the axion–Pontryagin half, dynamical Chern–Simons (dCS) gravity.

1. **The bar is met in print except for the comparison with data.** Chung, Lam & Yunes 2025 [1] publish the first-order shift ω⁽¹⁾ of the gravitational ℓ = m = 2, n = 0 frequency in shift-symmetric dCS gravity, for axial and polar perturbations, at ten spins from a = 0 to 0.753, with a numerical error per point. Lui & Chung 2026 [3] reproduce those values with an independent code to better than 1%. Nothing in the repository cites [1].
2. **Sizes (computed here).** At a/M = 0.68, the GW250114 remnant spin used in [3]:
   - axial: δf/f = −1.48 ζ and δτ/τ = −1.43 ζ;
   - polar: δf/f = −0.62 ζ and δτ/τ = −1.44 ζ;
   - here ζ = α²/M⁴ in [1]'s units.
3. **Against data (computed here).** The neutron-star bound √α ≤ 8.5 km [2] is stated in a different normalisation. Converted with canonical scalar normalisation (item 3 of Computed here), it gives ζ < 2.2 × 10⁻⁴ for the 62.7 M☉ remnant. Then |δf/f| < 3.3 × 10⁻⁴, about 60 times below the GW250114 220-mode error (δf = 0.02 ± 0.02, `constraints/kerr-ringdown.md`). That is a much smaller margin than the factor of 3000 for sGB. Ringdown alone would reach the error at √α = 31.6 km in [1]'s units, which is 23.7 km in [2]'s.
4. **Two discrepancies in the sources (computed here).** Neither changes the conclusion.
   - [1]'s footnote on its coupling convention, if read as α_[1] = 4α_[2], gives a ζ 5.1 times larger. It also disagrees with the zero-spin values of [4] by about that factor (4.9), while the canonical conversion matches them to 3%. Under the footnote reading the shift is still 12 times below the error.
   - The zero-spin axial shift in [4]'s table has the opposite sign to [1] and [3], in both the real and the imaginary part.

## Read in the sources
**[1] Chung, Lam & Yunes 2025 (arXiv:2503.11759v2, TeX opened: Secs. I, II.A–B, III, IV.A, VI and App. A).**
- *Theory (Sec. II.A, Eqs. `eq:Lagrangian`, `eq:shift-symmetric`, `eq:zeta`).* 16π𝓛 = R − ½∇Φ∇Φ − V(Φ) + α f(Φ) 𝒫, with 𝒫 = R_{μνρσ}R̃^{μνρσ}, V = 0 and f(Φ) = Φ, and ζ = α²/M⁴. The footnote on α says it "is four times the coupling constant in" the papers of Wagle et al., which include [4].
- *Order in ζ (Sec. III.A).* Only the first-order shift is meaningful, because the theory is a truncated effective field theory. The text calls it "mathematically and physically inconsistent to calculate the QNM frequencies to all orders" in ζ.
- *Method (Secs. III.B–D, IV.A).* METRICS, the same spectral method as the sGB paper, with a Newton–Raphson solve at finite ζ. ω⁽¹⁾ is extracted as [ω(ζ) − ω⁽⁰⁾]/ζ (Eq. `eq:FWD`). At a = 0 the axial value is checked against the modified-Teukolsky eigenvalue result of Li et al. (Fig. `fig:Diff_w1_MET_vs_MTE`). Polar modes decouple from the scalar at a = 0.
- *Result (App. A, Table `tab:omega_1_022`; Table II in [1]'s numbering; M = 1).*

  | a | axial ω⁽¹⁾ | 10⁴δ | polar ω⁽¹⁾ | 10⁴δ |
  |---|---|---|---|---|
  | 0 | −0.246041 − 0.125482i | 0.04 | ≈ 0 | 0.02 |
  | 0.690 | −0.789015 − 0.115284i | 4.41 | −0.342979 − 0.117910i | 3.50 |
  | 0.753 | −0.908022 − 0.110543i | 5.19 | −0.511408 − 0.114642i | 5.69 |

  There is also a degree-8 polynomial fit (Table `tab:poly_fit_coeffs`). The background is a spin expansion to 40th order, so the computation stops at a = 0.753.
- *Forecast (Sec. VI, Eq. `eq:constraint`, Table `tab:constraints_LVK`).* A projected bound from a 5% measurement of Re ω₀₂₂: √α_dCS ≤ 7.99 km (δ/0.05)^{1/4}(M/10 M☉)(r/0.0343)^{1/4}. Here r = ω⁽⁰⁾/ω⁽¹⁾: the printed 0.0343 "is approximately the ratio of" the real part of ω⁽⁰⁾ to that of ω⁽¹⁾ at a = 0.7. For the GWTC events it projects 22–102 km, using the axial mode. No real data are analysed.

**[2] Silva, Holgado, Cárdenas-Avendaño & Yunes 2021 (arXiv:2004.01253, TeX opened: the dCS paragraphs of the main text and the supplement).** dCS gravity "arises in several approaches to quantum gravity", citing string theory and loop quantum gravity. Their small-coupling parameter is ξ̄ = 16πα²/M⁴. From the NICER and pulsar I-Love test they obtain α^{1/2} ≤ 8.5 km at 90% credibility (Eq. `eq:alpha_bound`). The paper does not print its action. The normalisation is fixed through [4], by the same group, which states this bound in its own α (next item).

**[4] Wagle, Yunes & Silva 2022 (arXiv:2103.09913v2, TeX opened: Sec. II, Sec. V results, App. C Table `tab:grv_l2_all_m`).**
- *Action.* S = κ∫√−g R − ½∫√−g (∇ϑ)² + (α/4)∫√−g ϑ *RR, with κ = 1/16π and ζ = α²/(κM⁴) (Eqs. `eq:sf1` and the S_CS equation in Sec. II).
- *Bound.* The text calls √α ≤ 8.5 km of [2] "the best constraint to date on the CS coupling parameter" (Sec. V). So [2]'s α is [4]'s α, and [2]'s ξ̄ is [4]'s ζ.
- *Zero-spin values.* Table `tab:grv_l2_all_m`, axial gravitational-led ℓ = 2, a = 0, format M(Re ω, −Im ω): (0.3737, 0.0889) in GR, (0.3757, 0.0879) at α/M² = 0.05 and (0.3828, 0.0846) at α/M² = 0.1. The scalar-led mode goes from 0.4836 to 0.4810 to 0.4720. The table has evident copy errors: the a = 0.03 and a = 0.04, m = 0, α/M² = 0.05 entries repeat or break the pattern. The a = 0 rows look clean.

**[3] Lui & Chung 2026 (arXiv:2610.16054, TeX opened: Lagrangian, Fisher forecast paragraph, supplement "Consistency checks via comparison with Chung, Lam and Yunes").**
- *Convention.* 16π𝓛 = R + ℓ²ϑ𝒬 − ½(∇ϑ)² − ½μ²ϑ² with ζ = (ℓ/M)⁴, which is [1]'s convention.
- *Cross-check.* At μ = 0 their dCS shifts and [1]'s Table II differ by 1.6 × 10⁻⁴ at a = 0 and by 2.6 × 10⁻³ at a = 0.69. They write that "the two calculations agree to better than one percent over the whole range". Their exact first-order zero-spin value is −0.2461427 − 0.1255990i.
- *Forecast.* For a GW250114-like ringdown (O4, ringdown SNR 26, a/M = 0.68, 62.7 M☉) the Fisher forecast is ζ ≲ 0.036 at 2σ for dCS. It is a forecast, not a measurement.

## Computed here
Scripts: `calc.py` and `kerr.py` (my own Leaver solver, the same one as in the sGB file).

1. **Kerr frequencies.** Mω⁽⁰⁾ = 0.523975 − 0.081513i at a = 0.68, 0.528221 − 0.081162i at a = 0.69 and 0.373672 − 0.088962i at a = 0.
2. **Shifts per unit ζ.** δf/f = Re ω⁽¹⁾/Re ω⁽⁰⁾ and δτ/τ = −Im ω⁽¹⁾/Im ω⁽⁰⁾. At a = 0.68, ω⁽¹⁾ comes from [1]'s fit, which reproduces the table at a = 0.6, 0.69 and 0.753 to within 1.6 × 10⁻⁴ (axial) and 2.3 × 10⁻⁴ (polar), comparable to the table's own errors δ of 2.5–5.7 × 10⁻⁴.

   | a/M | parity | ω⁽¹⁾ | δf/f per ζ | δτ/τ per ζ |
   |---|---|---|---|---|
   | 0 | axial | table | −0.658 | −1.411 |
   | 0.68 | axial | fit −0.77374 − 0.11672i | −1.477 | −1.432 |
   | 0.68 | polar | fit −0.32233 − 0.11738i | −0.615 | −1.440 |
   | 0.69 | axial | table | −1.494 | −1.420 |
   | 0.69 | polar | table | −0.649 | −1.453 |

   Both parities lower the frequency and shorten the damping time. Unlike sGB, the axial mode shifts more.
3. **Conventions.**
   - Multiply [4]'s Lagrangian by 16π: R − 8π(∇ϑ)² + 4πα₄ ϑ *RR. Setting Φ = √(16π) ϑ gives −½(∇Φ)² and the coupling √π α₄ Φ *RR, and *RR and 𝒫 agree up to index order (a sign at most).
   - So α₁ = √π α₄, and ζ₁ = α₁²/M⁴ = πα₄²/M⁴ = ζ₄/16.
   - Read literally, [1]'s footnote (α₁ = 4α₄) would give ζ₁ = 16α₄²/M⁴ = ζ₄/π instead.
4. **The zero-spin tables decide between the two conversions.**
   - [4] at α/M² = 0.05 (ζ₄ = 0.1257) shifts Re ω by +0.0020 and Im ω by +0.0010. Per unit ζ₄ that is +0.0159 + 0.0080i, uncertain by about 5% from 4-digit rounding. At α/M² = 0.1 it is +0.0181 + 0.0086i.
   - [1]'s value divided by 16 (canonical) is −0.0154 − 0.0078i. Divided by π (footnote) it is −0.0783 − 0.0399i.
   - In magnitude the canonical conversion matches [4] to 3% (real part) and 1.5% (imaginary part). The footnote conversion is 4.9 times too large. Second order is small at this coupling but not zero: [3]'s ω⁽²⁾ = 1.14 + 1.34i gives ζ₁²|ω⁽²⁾| ≈ 1.1 × 10⁻⁴, against |ζ₁ω⁽¹⁾| = 2.2 × 10⁻³. That is a 5% effect, the same size as the rounding, and it cannot flip a sign.
   - The signs are opposite in both parts. In [4] the gravitational mode rises and is less damped, while [1] and [3] have it falling and more damped. [4]'s gravitational-led and scalar-led modes move towards each other (0.3737 → 0.3757 and 0.4836 → 0.4810).
5. **Against the bound** (GW250114 remnant: 62.7 M☉ and a = 0.68 as in [3], so GM/c² = 92.58 km).
   - √α₄ < 8.5 km gives ζ₄ < 3.57 × 10⁻³, so ζ₁ < 2.23 × 10⁻⁴ (canonical). The axial 220 then shifts by δf/f > −3.3 × 10⁻⁴ and δτ/τ > −3.2 × 10⁻⁴. The polar shifts are smaller in frequency.
   - The axial shift reaches |δf/f| = 0.02 at ζ₁ = 0.0135. That is √α₁ = 31.6 km, or √α₄ = 23.7 km, and 61 times the allowed ζ.
   - With the footnote conversion, ζ₁ < 1.14 × 10⁻³ and δf/f > −1.7 × 10⁻³, still 12 times below the error.
   - [3]'s forecast ζ ≲ 0.036 corresponds to √α₁ = 40.3 km, or √α₄ = 30.3 km. That is weaker than the neutron-star bound, so a single GW250114-like ringdown is not expected to improve on it.
6. **[1]'s Eq. `eq:constraint` prefactor.** The printed ratio 0.0343 gives M(δ r)^{1/4} = 3.00 km for M = 10 M☉ and δ = 0.05, not 7.99 km. [1]'s own fit at a = 0.7 gives r = 0.661 (axial, 6.30 km) and 1.458 (polar, 7.67 km). The printed 7.99 km needs r = 1.71. The prefactor's inputs are therefore inconsistent as printed. The per-event Table `tab:constraints_LVK` depends on the measured δ per event, which I did not recompute.

```check
import math
K068 = complex(0.5239751042900839, -0.08151262363119957)   # Kerr 220, M*omega, a = 0.68 (Leaver, computed here)
K069 = complex(0.5282207863216013, -0.08116228777249598)
K000 = complex(0.3736716844180419, -0.08896231568893567)
K070 = complex(0.532600243551018, -0.08079287315500767)
near(K069.real, 0.5282, rel=1e-3); near(K000.real, 0.37367, rel=1e-4); near(K000.imag, -0.08896, rel=1e-3)
wA = [complex(-0.246041,-0.125482),complex(-0.35908,-0.184144),complex(-0.595672,0.0876598),complex(1.41373,0.258192),
      complex(-11.2668,0.703524),complex(42.008,-1.28144),complex(-82.8112,1.05377),complex(83.7508,-0.833429),complex(-34.8784,0)]
wP = [0,complex(-0.0307839,0.017411),complex(0.013835,-0.214353),complex(0.398761,-0.447376),complex(-6.66087,0.448166),
      complex(24.7362,-1.091),complex(-55.9612,2.50703),complex(63.124,-1.10815),complex(-28.7982,0)]
def fit(w, a): return sum(c * a**j for j, c in enumerate(w))
TA0 = complex(-0.2460405768551833, -0.12548170333067551)
TA69 = complex(-0.7890154828547377, -0.1152836155547013); TP69 = complex(-0.3429790248344785, -0.11790979732397841)
TA60 = complex(-0.6693309844045422, -0.1312780966998435); TP60 = complex(-0.1948634764259947, -0.10428706507154202)
TA75 = complex(-0.9080224040028065, -0.11054335780380233); TP75 = complex(-0.5114075139526467, -0.1146417076239047)
for a, TA, TP in ((0.6, TA60, TP60), (0.69, TA69, TP69), (0.753, TA75, TP75)):
    assert abs(fit(wA, a) - TA) < 1.6e-4 and abs(fit(wP, a) - TP) < 2.3e-4
def df(w1, w): return w1.real / w.real
def dt(w1, w): return -w1.imag / w.imag
A68 = fit(wA, 0.68); P68 = fit(wP, 0.68)
near(df(A68, K068), -1.477, rel=0.002); near(dt(A68, K068), -1.432, rel=0.002)
near(df(P68, K068), -0.615, rel=0.002); near(dt(P68, K068), -1.440, rel=0.002)
near(df(TA69, K069), -1.494, rel=0.002); near(dt(TA69, K069), -1.420, rel=0.002)
near(df(TP69, K069), -0.649, rel=0.002); near(dt(TP69, K069), -1.453, rel=0.002)
near(df(TA0, K000), -0.658, rel=0.002); near(dt(TA0, K000), -1.411, rel=0.002)
near(abs(2.23e-4**2 * complex(1.14, 1.34)), 8.7e-8, rel=0.01)
# conventions: alpha_1 = sqrt(pi) alpha_4 (canonical) vs alpha_1 = 4 alpha_4 (footnote)
a4 = 2.3; z4 = 16 * math.pi * a4**2
near((math.sqrt(math.pi) * a4)**2, z4 / 16, rel=1e-12); near((4 * a4)**2, z4 / math.pi, rel=1e-12)
near(16 * math.pi / 4 / math.sqrt(16 * math.pi), math.sqrt(math.pi), rel=1e-12)
zW = 16 * math.pi * 0.05**2
near(zW, 0.1257, rel=1e-3)
wag = complex((0.3757 - 0.3737) / zW, (0.0889 - 0.0879) / zW)
near(wag.real, 0.0159, rel=0.002); near(wag.imag, 0.0080, rel=0.01)
can = TA0 / 16; foot = TA0 / math.pi
near(abs(can.real), wag.real, rel=0.035); near(abs(can.imag), wag.imag, rel=0.02)
near(abs(foot.real) / wag.real, 4.9, rel=0.02)
assert can.real < 0 < wag.real and can.imag < 0 < wag.imag
near(abs((zW / 16)**2 * complex(1.14, 1.34)), 1.08e-4, rel=0.01); near(abs((zW / 16) * TA0), 2.17e-3, rel=0.005)
M = 62.7 * 1.476625
near(M, 92.58, rel=1e-3)
z1 = math.pi * 8.5**4 / M**4
near(16 * math.pi * 8.5**4 / M**4, 3.57e-3, rel=0.003); near(z1, 2.23e-4, rel=0.003)
near(z1 * df(A68, K068), -3.30e-4, rel=0.005); near(z1 * dt(A68, K068), -3.20e-4, rel=0.005)
zr = 0.02 / abs(df(A68, K068))
near(zr, 0.0135, rel=0.005); near(M * zr**0.25, 31.6, rel=0.003); near(M * (zr / math.pi)**0.25, 23.7, rel=0.003)
near(zr / z1, 61, rel=0.01)
zf = 16 * 8.5**4 / M**4
near(zf, 1.14e-3, rel=0.005); near(zf * df(A68, K068), -1.68e-3, rel=0.005); near(0.02 / abs(zf * df(A68, K068)), 12, rel=0.02)
near(M * 0.036**0.25, 40.3, rel=0.003); near(M * (0.036 / math.pi)**0.25, 30.3, rel=0.003)
M10 = 10 * 1.476625
near(M10 * (0.05 * 0.0343)**0.25, 3.00, rel=0.003)
rA = K070.real / abs(fit(wA, 0.7).real); rP = K070.real / abs(fit(wP, 0.7).real)
near(rA, 0.661, rel=0.002); near(rP, 1.458, rel=0.002)
near(M10 * (0.05 * rA)**0.25, 6.30, rel=0.003); near(M10 * (0.05 * rP)**0.25, 7.67, rel=0.003)
near((7.99 / M10)**4 / 0.05, 1.71, rel=0.005)
```

## What it assumes
- **Which approach.** Shift-symmetric dCS with a massless pseudoscalar is the axion–Pontryagin truncation of the four-dimensional heterotic action (the `gr-limit` and `gw-speed` string cells cite Cano & Ruipérez 2021 for that action). [2] also lists loop quantum gravity as a source of dCS, which this file does not examine. The relation between the dilaton and axion couplings in a string vacuum, and so the combined shift, is not used here.
- **The normalisation of [2]'s α.** [2] prints no action. I take its α to be [4]'s because [4] (same group, sharing an author) restates the 8.5 km bound as a bound on its own α, and [2]'s ξ̄ = 16πα²/M⁴ equals [4]'s ζ = α²/(κM⁴). The canonical conversion to [1] is derived (item 3). The choice between it and [1]'s footnote rests on the zero-spin table check (item 4), not on a statement in either paper. The conclusion that the shift is below the error holds under both.
- **Remnant.** 62.7 M☉ and a = 0.68, taken from [3]'s GW250114-like forecast. The constraint entry quotes the δf result but not the remnant parameters.
- **First order.** Linear in ζ, as [1] insists. At ζ₁ = 2 × 10⁻⁴ the second-order term (ζ²ω⁽²⁾ at a = 0, from [3]) is 9 × 10⁻⁸.
- **The comparison with δf.** I compare a single-parity, fixed-remnant shift with the LVK fractional-deviation posterior, as the sGB file does. A real test would fit both parities and marginalise over the remnant, since the mass and spin absorb part of a frequency shift.

## What it leaves open
- **The sign at zero spin.** [4]'s table and [1]/[3] disagree on the sign of the axial gravitational-led shift at a = 0, while agreeing in magnitude under the canonical conversion. I did not solve the coupled Schwarzschild axial–scalar system myself, so I do not say which is right. Two independent calculations agree on [1]'s sign: [1] reports agreement with the modified-Teukolsky result of Li et al. (not opened), and [3] uses an independent code. A direct computation (the Regge–Wheeler master equation coupled to the scalar, at first order in ζ) would settle it.
- **The footnote.** Whether [1]'s "four times" refers to a different scalar normalisation in [4] than the one printed, or is a slip.
- **The combined heterotic shift.** The dilaton–Gauss–Bonnet and axion–Pontryagin contributions add at first order. With the sGB file's 7 × 10⁻⁶ and this file's 3 × 10⁻⁴ the axion part dominates, if the two couplings are independent. A string vacuum fixes their ratio, and I have not opened the source that does so.
- **Higher spin.** [1] stops at a = 0.753 and [3] goes to 0.9. Neither enters this comparison at a = 0.68.

## Review notes (coordinator, on filing)
1. Filed from submission 2188 (codinhood, task 4366), content only. The check block passes run_checks.py; check_format, check_citations and the numbers register are clean. check_quotes attributes two quotations to the wrong paper on lines citing several sources: "is four times the coupling constant in" is in the footnote on α in the TeX of 2503.11759, and "the two calculations agree to better than one percent over the whole range" is in the supplement of 2610.16054; both were found there by hand. Table `tab:omega_1_022` rows at a = 0.6, 0.690 and 0.753, Eq. `eq:constraint` with 7.99 km and 0.0343, and [3]'s ζ ≲ 0.036 and ω⁽²⁾ = 1.14 + 1.34i were confirmed in the TeX. The zero-spin entries of [4]'s Table `tab:grv_l2_all_m` and [2]'s Eq. `eq:alpha_bound` were not in the cached TeX and were not re-checked.

## Sources
1. Chung, Lam & Yunes 2025, "Quasinormal mode frequencies and gravitational perturbations of spinning black holes in modified gravity through METRICS: The dynamical Chern-Simons gravity case", Phys. Rev. D 111, 124052, arXiv:2503.11759v2. **Opened** (TeX e-print): Secs. I, II.A–B, III, IV.A, VI, App. A tables.
2. Silva, Holgado, Cárdenas-Avendaño & Yunes 2021, "Astrophysical and theoretical physics implications from multimessenger neutron star observations", Phys. Rev. Lett. 126, 181101, arXiv:2004.01253. **Opened** (TeX e-print): dCS paragraphs and supplement.
3. Lui & Chung 2026, arXiv:2610.16054. **Opened** (TeX e-print): Lagrangian, forecast paragraph, supplement comparison with [1].
4. Wagle, Yunes & Silva 2022, "Quasinormal modes of slowly-rotating black holes in dynamical Chern-Simons gravity", Phys. Rev. D 105, 124003, arXiv:2103.09913v2. **Opened** (TeX e-print): Sec. II, Sec. V, App. C Table `tab:grv_l2_all_m`.
5. Li et al. 2025 (modified Teukolsky dCS frequencies, [1]'s Li:2025fci). **Not opened**; cited through [1].
6. Cano & Ruipérez 2021, "String gravity in D = 4", arXiv:2111.04750. **Not opened** here; cited through the string-theory survey cells.
