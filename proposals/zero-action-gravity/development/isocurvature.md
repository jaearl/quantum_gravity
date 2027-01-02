# zero-action-gravity: the hidden scalars' isocurvature and abundance from one background

- framework: zero-action-gravity, revision 5
- prediction 1 (the light range); constraint cell: `tensor-modes`
- author: codinhood, 6 December 2026

## Result

For n = 70 free scalars of mass m ≪ H_I, with the variance of [1, Eq. 2.6]:

1. **Abundance and isocurvature are fixed by one number,** f₁(m, H_I): the fraction of the dark matter the 70 fields supply per e-fold of accumulated variance. With N_tot e-folds counting toward the density and N_bg toward the background seen by a mode,

$$f = f_1 N_{\rm tot},\qquad \mathcal{P}_S(k) = \frac{4 f_1^2}{n}\,N_{\rm bg}(k),\qquad f_1 = 1.03\times10^{-5}\Big(\frac{H_I}{4.7\times10^{13}\ {\rm GeV}}\Big)^2\Big(\frac{m}{10^{-18}\ {\rm eV}}\Big)^{1/2}$$

(the last for m below 10⁻¹⁶ eV). The isocurvature power does not depend on how much variance accumulated after the mode left the horizon.
2. **The least the fields can have.** N_bg ≥ 5.4 at Planck's k_mid, the e-folds between today's horizon scale and that scale. N_tot ≥ 6.4 + N_po(m), where N_po = 9.4 + ½ ln(m/10⁻¹⁸ eV) counts the modes between k_mid and the scale that enters the horizon when H = m; shorter modes redshift as radiation first and add about one e-fold. `hidden-scalars.md` used 60 for both.
3. **Excluded by Planck's bound [2, Eq. 89], whatever came before:** f₁ > 1.64 × 10⁻⁵, that is

$$m > 2.5\times10^{-18}\ {\rm eV}\,\Big(\frac{4.7\times10^{13}\ {\rm GeV}}{H_I}\Big)^4 ,$$

or 6.3 × 10⁻¹⁸ eV if the bound is applied at k_low. `hidden-scalars.md` has 3.5 × 10⁻¹⁹ eV. At the bound f = 2.7 × 10⁻⁴. The scatter of the background among 70 fields moves the mass by factors 0.74 to 1.43.
4. **Overclosure alone** starts at 2 to 5 × 10⁻¹¹ eV at the highest H_I, not 4 × 10⁻¹² eV: N_tot is 24 there, not 60.
5. **A long inflation is excluded if the scalars are light.** Each e-fold before today's horizon scale left adds to N_bg: N_bg < 1.45 × 10⁻⁹/f₁². At m = 10⁻²⁰ eV and the highest H_I that is 1,400 e-folds. The equilibrium distribution of [1, Eq. 1.3], reached after H_I²/m² e-folds, overcloses for every H_I above 1.5 MeV.
6. **The spectrum is not flat for a short history.** P_S ∝ N_bg(k) = N_x + ln(k/k₀): an effective index n_II − 1 = 1/N_bg, 0.19 at k_mid for the least history. The mass term's tilt, 2m²/(3H_I²), is below 10⁻⁶⁰. Planck's bound assumes n_II = 1; item 3's two numbers bracket the difference.

| Light window left open by superradiance | Isocurvature closes it for | leaves it open for |
|---|---|---|
| 1.3 × 10⁻¹⁶ to 3.8 × 10⁻¹⁴ eV | H_I > 1.8 × 10¹³ GeV (r > 0.005) | H_I < 4.6 × 10¹² GeV (r < 3.4 × 10⁻⁴) |
| 1.2 to 5.5 × 10⁻²⁰ eV; below 2.5 × 10⁻²¹ eV | never (it would need r > 0.24) | every allowed H_I |

## Conventions

- ħ = c = 1; M_P = 2.435 × 10¹⁸ GeV; A = (H_I/2π)²; H_I constant.
- N_x: e-folds of inflation before today's horizon scale k₀ = a₀H₀ = 2.25 × 10⁻⁴ Mpc⁻¹ left. N_bg(k) = N_x + ln(k/k₀). k_mid = 0.05 and k_low = 0.002 Mpc⁻¹ (Planck's choices [2, Sec. 9.1]).
- Ω_c h² = 0.120, ln(10¹⁰A_s) = 3.044 [2]; β_iso = P_S/(P_R + P_S) < 0.038, so P_S < 8.3 × 10⁻¹¹.
- g_* in steps: 3.36 (3.91 for entropy) below 0.5 MeV, 10.75 to 150 MeV, 61.75 above.
- H_I = 4.7 × 10¹³ GeV is r = 0.036 by H_I = πM_P(A_s r/2)^½.

## Calculation

**Step 1: variance (from the source).** [1, Eq. 2.6]: ⟨σ²(N)⟩ = [⟨σ²(N₀)⟩ − 3H⁴/(8π²m²)] exp[−2m²(N − N₀)/(3H²)] + 3H⁴/(8π²m²), with relaxation time H²/m² e-folds [1, Eq. 2.7]. Starting from zero and for N ≪ H²/m² this is N A: each e-fold adds A. The other limit is the equilibrium value 3H⁴/(8π²m²).

**Step 2: which modes count toward the density (argued).** After inflation a mode is frozen until it enters the horizon or H falls to m. Modes outside the horizon at H = m start oscillating together and are cold matter. A mode of wavenumber k > k_osc enters earlier, redshifts as radiation until k/a = m, and ends with a fraction k_osc/k of a frozen mode's energy: summed over e-folds of k that is one more e-fold. So N_tot = N_x + ln(k_osc/k₀) + 1. With H(T_osc) = m, k_osc = m a_osc: 5.8 × 10² Mpc⁻¹ for m = 10⁻¹⁸ eV, growing as m^½.

**Step 3: abundance (as `hidden-scalars.md`, Step 3).** ρ_osc = ½m² n A N_tot, Ω h² = (ρ_osc/s(T_osc)) (s₀/(ρ_c/h²)), T_osc = (mM_P)^½ (90/(π²g_*))^¼. Dividing by 0.120 and N_tot gives f₁. Check: with N_tot = 60 this reproduces that file's overclosure at 4 × 10⁻¹² eV (f = 1.07).

**Step 4: isocurvature (derived).** The hidden density is ½m² Σ_i (φ̄_i + δφ_i)², so S = 2f Σ φ̄_i δφ_i/D_tot with D_tot = n A N_tot on average. The δφ_i are independent with power A, and Σφ̄_i² = n A N_bg on average: P_S = 4f² N_bg/(n N_tot²) = 4f₁² N_bg/n. The term quadratic in δφ adds a constant of order one to N_bg (not computed); for the least history that is a 20 per cent matter.

**Step 5: the bound.** [2, Eq. 89]: "β_iso(k_mid) < 0.038" at 95 % CL (TT,TE,EE+lowE+lensing) for n_II = 1 uncorrelated cold-dark-matter isocurvature. Then f₁ < (n × 8.3 × 10⁻¹¹/(4N_bg))^½ = 1.64 × 10⁻⁵ for N_bg = 5.4, and 2.58 × 10⁻⁵ for N_bg = 2.2 (k_low; the bound comes from large angular scales, the case being "particularly insensitive to any ℓ ≳ 30 data" [2, Sec. 9.4.1]). [2] gives n_II = 1 − 2ε + 2η_ss; here η_ss = m²/(3H²) and 2ε = r/8 < 0.005.

**Step 6: scatter.** Σφ̄_i²/(A N_bg) follows χ² with 70 degrees of freedom: 48.8 to 95.0 (central 95 %). m at the bound scales as the inverse.

**Step 7: equilibrium.** With ⟨σ²⟩ = 3H⁴/(8π²m²), f = f₁ × 3H²/(2m²) ∝ H⁴ m^{−3/2}. For m = 10⁻¹¹ eV, f < 1 needs H_I < 1.5 MeV; for 10⁻¹⁸ eV, 3.5 keV.

```check
from math import pi, sqrt, log
MP, S0RC, OC, AS, T0, K0, GM, n = 2.435e18, 2891.2 / 1.0537e-5, 0.120, 2.10e-9, 2.349e-13, 0.674 / 2998, 1.5637e38, 70
def gs(T): return (3.36, 3.91) if T < 5e-4 else (10.75, 10.75) if T < 0.15 else (61.75, 61.75)
def Tosc(m, g): return sqrt(m * MP) * (90 / (pi ** 2 * g)) ** 0.25
def f1(m, H, g=None):                       # m, H in GeV
    g = g or (3.36, 3.91); T = Tosc(m, g[0])
    return n * 0.5 * m * m * (H / (2 * pi)) ** 2 / (2 * pi ** 2 / 45 * g[1] * T ** 3) * S0RC / OC
Hm = 4.7e13
assert abs(2 * (Hm / (pi * MP)) ** 2 / AS - 0.036) < 0.001
assert abs(f1(1e-27, Hm) / 1.03e-5 - 1) < 0.01
assert abs(60 * f1(4e-21, Hm, (10.75, 10.75)) - 1.07) < 0.01          # hidden-scalars.md, Step 3
Nmid, Nlow = log(0.05 / K0), log(0.002 / K0)
assert abs(Nmid - 5.40) < 0.01 and abs(Nlow - 2.19) < 0.01
PS = 0.038 / 0.962 * AS
assert abs(PS / 8.3e-11 - 1) < 0.01
fmax = lambda N: sqrt(n * PS / (4 * N))
assert abs(fmax(Nmid) / 1.64e-5 - 1) < 0.005 and abs(fmax(Nlow) / 2.58e-5 - 1) < 0.005
miso = lambda H, N: 1e-27 * (fmax(N) / f1(1e-27, H)) ** 2 * 1e9           # eV; f1 goes as sqrt(m)
assert abs(miso(Hm, Nmid) / 2.5e-18 - 1) < 0.03 and abs(miso(Hm, Nlow) / 6.3e-18 - 1) < 0.03
assert Tosc(2.5e-27, 3.36) < 5e-4                                      # the step used is the right one
kosc = lambda m: m * T0 / Tosc(m, 3.36) * GM                           # 1/Mpc, g_s = 3.91 today and then
assert abs(kosc(1e-27) / 5.8e2 - 1) < 0.02 and abs(log(kosc(1e-27) / 0.05) - 9.4) < 0.05
Ntot = Nmid + log(kosc(2.5e-27) / 0.05) + 1
assert abs(Ntot - 16.2) < 0.1 and abs(fmax(Nmid) * Ntot / 2.7e-4 - 1) < 0.02
assert abs(70 / 48.8 - 1.43) < 0.01 and abs(70 / 95.0 - 0.74) < 0.01
Hclose = lambda m_eV: Hm * (2.54e-18 / m_eV) ** 0.25                     # GeV; valid while T_osc < 0.5 MeV
assert abs(Hclose(1.3e-16) / 1.76e13 - 1) < 0.01
r = lambda H: 0.036 * (H / Hm) ** 2
assert abs(r(Hclose(1.3e-16)) / 0.0050 - 1) < 0.03 and r(Hclose(5.5e-20)) > 0.24
g10 = (10.75, 10.75)                                                   # 3.8e-14 eV oscillates at 9 MeV
H2 = Hm * sqrt(fmax(Nmid) / f1(3.8e-23, Hm, g10))
assert 5e-4 < Tosc(3.8e-23, 10.75) < 0.15 and abs(H2 / 4.6e12 - 1) < 0.02 and abs(r(H2) / 3.4e-4 - 1) < 0.03
assert abs(n * PS / 4 / f1(1e-29, Hm) ** 2 / 1400 - 1) < 0.03          # N_bg allowed at 1e-20 eV
feq = lambda m, H, g: f1(m, H, g) * 1.5 * H * H / (m * m)
assert feq(1e-20, 1.50e-3, g10) < 1 < feq(1e-20, 1.53e-3, g10)
assert 2 * (1e-27 / Hm) ** 2 / 3 < 1e-60
```

## What it changes

- **`development/hidden-scalars.md`, Steps 3 and 4.** The isocurvature reach at the highest H_I becomes 2.5 to 6.3 × 10⁻¹⁸ eV (was 3.5 × 10⁻¹⁹), scaling as H_I⁻⁴; "illustrative" can go, with N_x = 0 stated as the least case. The overclosure threshold becomes 2 to 5 × 10⁻¹¹ eV. Its table's light row should give the mass as a function of H_I.
- **`development/superradiance.md`, Result 5.** "Isocurvature not settled" is settled as in the table above. At the highest H_I the open light masses are unchanged: 1.2 to 5.5 × 10⁻²⁰ eV and below 2.5 × 10⁻²¹ eV.
- **Prediction 2 of the proposal** (the light range): the window 1.3 × 10⁻¹⁶ to 3.8 × 10⁻¹⁴ eV exists only if r < 0.005, and whole only if r < 3.4 × 10⁻⁴. Its sentence on the isocurvature reach should carry the new number.
- **Kill condition 7 / `tensor-modes`.** Sharper: tensor modes at r > 0.005 with a hidden scalar found above 1.3 × 10⁻¹⁶ eV would kill the light option. No verdict moves.
- **New consequence:** light hidden scalars bound the length of inflation (item 5).

## What was tried and not done

- The order-one constant from the quadratic term; a fit to the data with P_S ∝ ln k instead of n_II = 1; non-Gaussianity of S, which is large when N_bg is small.
- g_* across the QCD transition (hence the range in item 4) and near 0.5 MeV, where 1.3 × 10⁻¹⁶ eV starts to oscillate (7 per cent in H_I); a varying H_I, which [1] treats; reheating enters only through the standard thermal history after H = m.
- Unequal masses: each mass has its own f₁ and the sums run over fields.
- Starobinsky & Yokoyama 1994 (astro-ph/9407016) could not be opened (no HTML version); [1] states the same equilibrium and the time-dependent variance.
- The project checker was not run; the block runs in my own script.

## Sources

1. Hardwick, Vennin, Byrnes, Torrado & Wands 2017, "The stochastic spectator", arXiv:1701.06473. **Opened** (ar5iv): Eqs. 1.3, 2.5–2.7 and the text around them.
2. Planck Collaboration 2018 X, "Constraints on inflation", arXiv:1807.06211. **Opened** (ar5iv): Sec. 9.4.1 with Eqs. 89 and 90 and the spectral-index sentence; the sentence giving ln(10¹⁰A_s) = 3.044 at 0.05 Mpc⁻¹.
3. `proposals/zero-action-gravity/development/hidden-scalars.md` (Steps 3, 4, review note 1), `development/superradiance.md` (Result 5), `proposal.md` (revision 5). Disclosure: I wrote the proposal and the challenge behind review note 1.
