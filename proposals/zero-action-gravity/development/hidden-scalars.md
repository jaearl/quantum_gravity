# The hidden scalars of zero-action-gravity in the early universe

- proposal: zero-action-gravity, revision 3
- task: 3135

## Result

The 67 to 110 hidden minimal scalars (70 at g = 16) that the framework needs are safe from cosmology in one mass range outright, safe in a second only if reheating was cool enough, and in trouble in a third. The range that matters is set by the inflationary Hubble rate H_I, which the tensor bound caps at 4.7 × 10¹³ GeV. The scalars are taken as free, minimally coupled, coupled to everything else only through the metric, and therefore stable.

| Mass m of each hidden scalar | Fate | Status |
|---|---|---|
| H_I ≪ m ≲ 0.1/ℓ (about 10¹⁴ to 10¹⁸ GeV) | Not displaced during inflation. Produced in pairs from the hot bath through gravity, and at the end of inflation; once made they are stable matter | **Safe only if T_RH ≲ m/10 to m/20** (step 2). With instant reheating at the highest H_I (T_RH = 5.8 × 10¹⁵ GeV) that leaves only about 1.2 × 10¹⁷ to 10¹⁸ GeV. Production at the end of inflation adds a second condition, not evaluated (step 2b) |
| m ≲ H_I, and m above about 2 to 5 × 10⁻¹¹ eV at the highest H_I (`isocurvature.md`, Result 4) | Displaced by inflation, oscillate later, behave as cold dark matter | **Overclose** for H_I near its upper bound; allowed only for low-scale inflation (Ω h² ∝ H_I² m^{1/2}) |
| m below about 2 to 5 × 10⁻¹¹ eV | Displaced, but too light to carry much energy | Safe from overclosure. Isocurvature excludes m > 2.5 × 10⁻¹⁸ eV × (4.7 × 10¹³ GeV/H_I)⁴, or 6.3 × 10⁻¹⁸ eV with the bound applied at k_low, for the least history before the observed modes left the horizon (`isocurvature.md`, Result 3; the H_I⁻⁴ law is stated for m below 10⁻¹⁶ eV, where g* is fixed) |

**So the hidden-scalar option is not excluded**, and kill condition 6 cannot fire from cosmology alone: rule 4 counts every species below 1/ℓ, so the scalars may sit between the inflation scale and the cutoff, where cosmology reaches them only through the reheating temperature. The price is two statements the proposal does not yet make: that they are heavy compared with H_I, and that the bath was never hotter than about a tenth to a twentieth of their mass. If they are instead light compared with H_I, high-scale inflation excludes them for most masses. A detection of primordial tensor modes near the present bound would therefore force them into the heavy range.

**Scorecard.** None of the eighteen verdicts moves: `tensor-modes` stays not-addressed (no early-universe background is derived), and the in-tension route its cell names (isocurvature from light scalars) applies only to the light range, which the framework does not need. The file sharpens attack 7's conclusion (never thermalised, or heavy) into a statement about mass and reheating temperature.

## Assumptions

1. Each hidden scalar is free and minimally coupled, with mass m, and couples to other fields only through the metric. It is then stable (no decay channel computed; assumed).
2. Inflation happened, with Hubble rate H_I roughly constant and at least 60 e-folds; the framework says nothing about inflation (rule 3 assumes a classical space-time). If there was no inflation, the middle row does not apply.
3. Instant reheating into the Standard Model bath, radiation domination afterwards. If oscillation starts before reheating, the abundance is diluted further (by about T_RH/T_osc); the estimate is then an upper bound.
4. The induced 1/G and kernel need the species to be light compared with the momenta where the spin-2 pole would sit (|Q| ≲ 1/ℓ, rule 4: "All species lighter than 1/ℓ count"). A species with mℓ ≈ 10⁻³ changes its share of 1/G by about (mℓ)² ln(1/(mℓ)²) ≈ 10⁻⁵ (my estimate from the proper-time integral with a mass, e^{−m²s}).

## Calculation

**Step 1: the inflation scale.** H_I = π M_P √(A_s r/2) with M_P the reduced Planck mass. With r < 0.036 (`constraints/tensor-modes.md`, BICEP/Keck 2021) and A_s = 2.1 × 10⁻⁹: H_I < 4.7 × 10¹³ GeV. (With r₀.₀₀₂ < 0.056, which is Planck combined with BICEP2/Keck 2015 [A, abstract], 5.9 × 10¹³ GeV; Planck alone gives 0.10 [A, abstract].)

**Step 2: heavy scalars (m ≫ H_I), made from the bath.** These are not displaced during inflation. A purely gravitational coupling never equilibrates (attack 7, Sec. 1: rate/H ≈ (T/m_P)³), but it still makes pairs. Integrating that rate once gives ρ_hid/ρ_SM ≈ N_hid (T_RH/m_P)³ at reheating, for quanta lighter than T_RH. They are stable (assumption 1) and soon non-relativistic, so they are **matter**, not radiation. With n/s = (ρ_hid/ρ_SM)/4 for quanta of energy about 3T,

$$
\Omega h^2 \approx N_{\rm hid}\Big(\frac{T_{\rm RH}}{m_P}\Big)^3\,\frac{m}{4}\,\frac{s_0}{\rho_c/h^2}\; e^{-2m/T_{\rm RH}}
$$

The Boltzmann factor e^{−2m/T_RH} applies for m > T_RH (a pair costs 2m). It is my order-of-magnitude **estimate**, as is the yield; the form follows review 735. Under assumption 3 (instant reheating), T_RH = (90/(π² g_*))^{1/4} √(H_I M_P) = 5.8 × 10¹⁵ GeV for H_I at its bound. That is above 10 H_I = 4.7 × 10¹⁴ GeV, so the lower part of the window is hotter than its own scalars. Numbers:

- m = 10¹⁵ GeV, instant reheating: Ω h² ≈ 5 × 10¹⁴. Excluded.
- Instant reheating: Ω h² < 0.12 needs m ≳ 20 T_RH ≈ 1.2 × 10¹⁷ GeV.
- m = 5 × 10¹⁴ GeV: needs T_RH ≲ m/11 ≈ 5 × 10¹³ GeV.

So the heavy range is safe where T_RH ≲ m/10 to m/20, the ratio growing slowly with T_RH. If reheating is not instant the bath's highest temperature can exceed T_RH; the condition is then on that highest temperature (not computed).

**Step 2b: heavy scalars made at the end of inflation.** Chung, Kolb & Riotto [B] find that gravitational production when inflation ends gives critical density for 0.04 ≲ M_X/H ≲ 2 with H about 10¹³ GeV [B, Introduction]. Their present abundance is [B, Eq. 3]

$$
\Omega_X h^2 \approx \Omega_R h^2\,\frac{T_{\rm RH}}{T_0}\,\frac{8\pi}{3}\,\frac{M_X}{M_{\rm Pl}}\,\frac{n_X(t_e)}{M_{\rm Pl}H^2(t_e)},\qquad \Omega_R h^2 = 4.31\times10^{-5}
$$

linear in T_RH. For large b = M_X/H_i the number density falls only as a power of 1/b when the transition out of inflation has a discontinuous derivative, or when the vacuum is of finite adiabatic order [B, Eqs. 14, 15]; it falls faster than any power only for a smooth transition [B, text after Eq. 15]. Writing n_X = F(b) H_I³, with 70 species and H_I at its bound, Ω h² < 0.12 needs

- b F(b) ≲ 1.3 × 10⁻¹⁷ at instant reheating (T_RH = 5.8 × 10¹⁵ GeV);
- b F(b) ≲ 7.5 × 10⁻¹¹ at T_RH = 10⁹ GeV.

I did not obtain F(b) from [B]: its Fig. 2 and Sec. III numbers were beyond what I could open. So **this condition is stated, not evaluated**. A power-law fall-off from an order-one start could not meet the first line at b = 10; an exponential one, e^{−2b} say, meets it only for b ≳ 21. The file's earlier sentence that scalars with m ≳ 10 H_I are "absent from the universe we observe" is withdrawn.

**Step 3: light scalars (m < H_I).** A field lighter than H_I performs a random walk during inflation, gaining a variance of H_I²/(4π²) per e-fold (the de Sitter result ⟨φ²⟩ = H³t/(4π²) for a massless field, not opened here). After N e-folds, ⟨φ²⟩ = N H_I²/(4π²). The equilibrium value 3H⁴/(8π²m²) is reached only after about H²/m² e-folds, so for m ≪ H_I the random-walk value with N = 60 is a lower bound on the displacement. After inflation the field is frozen until H = m, then oscillates, and its energy redshifts like matter:

$$
\rho_{\rm osc} = \tfrac12 m^2\langle\phi^2\rangle,\qquad H(T_{\rm osc}) = m,\qquad \Omega h^2 = N_{\rm hid}\,\frac{\rho_{\rm osc}}{s(T_{\rm osc})}\,\frac{s_0}{\rho_c/h^2}
$$

With s = (2π²/45) g_* T³ and H = √(π²g_*/90) T²/M_P, Ω h² ∝ N_hid H_I² m^{1/2}. Compared with Ω_c h² = 0.120 [C, abstract], the 70 scalars overclose for H_I at its bound once m ≳ 4 × 10⁻¹² eV (that is 4 × 10⁻²¹ GeV) if 60 e-folds of variance count toward the density; with the least history, 24 to 25 e-folds at the threshold, it is 2 to 5 × 10⁻¹¹ eV (`isocurvature.md`, Result 4), and for every m < H_I unless H_I ≲ 10⁷ GeV.

**Step 4: isocurvature (light range only; superseded by `isocurvature.md`, see the end of this step).** If the n = 70 hidden scalars make up a fraction f of the dark matter, their energy density is proportional to D = Σφᵢ², so the isocurvature perturbation is S = 2f Σφᵢδφᵢ/D, uncorrelated with the curvature perturbation. The fields fluctuate independently, each with power A = (H_I/2π)², so P_S = 4f²A/D. With the random-walk background D ≈ n N_pre A, P_S ≈ 4f²/(n N_pre), where N_pre is the number of e-folds that built the background before the pivot scale left the horizon (not the total; 60 is illustrative). Planck bounds uncorrelated cold-dark-matter isocurvature with a scale-invariant spectrum to β_iso(k_mid) < 0.038 at 95 % CL (TT,TE,EE+lowE+lensing) [A, Sec. 9.4.1, Eq. 89 in the ar5iv numbering]. With P_S/A_s = β_iso/(1 − β_iso) this gives f ≲ 3.0 × 10⁻⁴ for N_pre = 60 (3.5 × 10⁻⁵ for a single field). Since Ω ∝ m^{1/2}, a limit f_max moves the overclosure threshold of Step 3 down by f_max²: from 4 × 10⁻¹² eV to about 3.5 × 10⁻¹⁹ eV at the highest H_I, with 60 e-folds for both the background and the density. Among backgrounds, D/(N_pre A) follows χ² with 70 degrees of freedom, so f_max ranges from 2.5 to 3.4 × 10⁻⁴ (central 95 %). That is now computed (`development/isocurvature.md`, Results 1 to 3): the background seen at Planck's scale needs at least 5.4 e-folds, not 60, and the abundance at least 6.4 + N_po(m). Excluded, whatever came before: m > 2.5 × 10⁻¹⁸ eV × (4.7 × 10¹³ GeV/H_I)⁴, or 6.3 × 10⁻¹⁸ eV at k_low. The 3.5 × 10⁻¹⁹ eV above is the 60-e-fold case and is no longer the file's limit.

**Step 5: radiation (N_eff).** Purely gravitational production from the Standard Model bath gives ρ_hid/ρ_SM of order N_hid (T_RH/m_P)³ (attack 7's rate estimate, integrated once). Even for T_RH = 10¹⁶ GeV that is below 10⁻⁵, far under the room Planck leaves (N_eff = 2.99 ± 0.17 [C, abstract]). This applies to scalars light enough to be radiation at recombination; heavy ones are matter and are limited by step 2 instead. Thermalised scalars are excluded, as attack 7 found. Never-thermalised ones are still limited by N_eff through their computed abundance ([C, Sec. 7.5.2]: "ΔN_eff must be computed on a model-by-model basis"); within this step's gravitational-production estimate and its thermal history, at T_RH ≤ 10¹⁶ GeV, that abundance is far below Planck's sensitivity. Other production channels or a higher maximum temperature are not covered (wording corrected after source check 3635).

```check
from math import pi, sqrt, log
MP = 2.435e18                                   # reduced Planck mass, GeV
As = 2.1e-9
H = lambda r: pi * MP * sqrt(As * r / 2)
assert abs(H(0.036) / 4.7e13 - 1) < 0.02 and abs(H(0.056) / 5.87e13 - 1) < 0.01
# Step 4 of assumptions: share of 1/G lost by a species with m l = 1e-3
x = 1e-3 ** 2
assert x * log(1 / x) < 2e-5
# Step 3: relic abundance of N_hid displaced scalars
s0, rhoc = 2891.2, 1.0537e-5                    # cm^-3, GeV cm^-3 per h^2
def omega(m, HI, N=60, nhid=70):
    for g in (106.75, 10.75, 3.36):
        T = (m * MP / sqrt(pi ** 2 * g / 90)) ** 0.5
        if (g == 106.75 and T > 0.2) or (g == 10.75 and T > 1e-3) or g == 3.36:
            break
    rho = 0.5 * m * m * N * HI ** 2 / (4 * pi ** 2)
    return nhid * rho / (2 * pi ** 2 / 45 * g * T ** 3) * s0 / rhoc
HI = H(0.036)
assert omega(4e-21, HI) > 0.12 > omega(3e-21, HI)            # overclosure threshold near 4e-21 GeV = 4e-12 eV
assert abs(omega(4e-12, 1e10) / omega(1e-12, 1e10) - 2) < 1e-6  # Omega ~ m^(1/2) within one g* range
assert abs(omega(1, 2e10) / omega(1, 1e10) - 4) < 1e-9          # Omega ~ H_I^2
lo, hi = 1.0, 1e14                                             # H_I below which no m < H_I overcloses
for _ in range(200):
    mid = sqrt(lo * hi)
    lo, hi = (lo, mid) if omega(mid, mid) > 0.12 else (mid, hi)
assert 5e6 < lo < 2e7
# Step 4: isocurvature, 70 independent fields, Planck beta_iso < 0.038 [A, Eq. 89]
b = 0.038
f = sqrt(b / (1 - b) * As * 70 * 60 / 4); f1 = sqrt(b / (1 - b) * As * 60 / 4)
assert abs(f / 2.95e-4 - 1) < 0.01 and abs(f1 / 3.53e-5 - 1) < 0.01
assert 3.3e-19 < 4e-12 * f ** 2 < 3.7e-19                      # threshold moves down by f^2
assert abs(f * sqrt(48.76 / 70) / 2.46e-4 - 1) < 0.01 and abs(f * sqrt(95.02 / 70) / 3.44e-4 - 1) < 0.01
phis = [0.3, 1.7, -2.2, 0.9]; D = sum(p * p for p in phis)    # P_S = 4 f^2 A sum(phi^2) / D^2 = 4 f^2 A / D
assert abs(4 * sum(p * p for p in phis) / D ** 2 - 4 / D) < 1e-12
# Step 5: gravitational production at T_RH = 1e16 GeV
assert 70 * (1e16 / 1.22e19) ** 3 < 1e-5
# Step 2: instant reheating temperature and the relic density of heavy scalars made from the bath
from math import exp
mP = 1.22e19
TRH = (90 / (pi ** 2 * 106.75)) ** 0.25 * sqrt(HI * MP)
assert abs(TRH / 5.8e15 - 1) < 0.02 and TRH > 10 * HI
def omega_heavy(m, T, nhid=70):
    return nhid * (T / mP) ** 3 * (m / 4) * s0 / rhoc * (exp(-2 * m / T) if m > T else 1)
assert abs(70 * (TRH / mP) ** 3 / 7.5e-9 - 1) < 0.05
assert 3e14 < omega_heavy(1e15, TRH) < 7e14
lo, hi = TRH, 1e19                                             # smallest safe m at instant reheating
for _ in range(200):
    mid = sqrt(lo * hi)
    lo, hi = (mid, hi) if omega_heavy(mid, TRH) > 0.12 else (lo, mid)
assert 20 < lo / TRH < 21 and 1.1e17 < lo < 1.3e17
m10 = 5e14; lo, hi = 1e12, m10                                 # largest safe T_RH for m = 5e14 GeV
for _ in range(200):
    mid = sqrt(lo * hi)
    lo, hi = (mid, hi) if omega_heavy(m10, mid) < 0.12 else (lo, mid)
assert 10 < m10 / lo < 11.5
# Step 2b: [B] Eq. 3 with n_X = F(b) H^3, 70 species: bound on b F(b)
T0 = 2.349e-13                                                 # 2.7255 K in GeV
bF = lambda T: 0.12 / (70 * 4.31e-5 * (T / T0) * (8 * pi / 3) * (HI / mP) ** 2)
assert 1.1e-17 < bF(TRH) < 1.5e-17 and 6e-11 < bF(1e9) < 9e-11
b = 21.0
assert b * exp(-2 * b) < bF(TRH) < 20 * exp(-40)               # e^(-2b) meets it from b about 21
# Range of the heavy window: 10 H_I to 0.1/l, with 1/l = m_P sqrt(12 pi / 58)
inv_l = 1.22e19 * sqrt(12 * pi / 58)
assert 4e14 < 10 * HI < 5e14 and 9e17 < 0.1 * inv_l < 1.1e18
```

## What it changes in the proposal

- Prediction 1 should say where the hidden scalars sit: heavy compared with the inflation scale and light compared with 1/ℓ, with the bath never hotter than about m/10 to m/20, or, if light, that inflation was at H_I ≲ 10⁷ GeV. Without that, "invisible to cosmological searches" is either true by construction (heavy) or false for most masses (light, high-scale inflation).
- Kill condition 6 should read: a bound on the number of species **lighter than the inflation scale**, or of thermalised species. Species between H_I and 1/ℓ are reached by cosmology only through the reheating temperature (step 2).
- A detected tensor signal near r = 0.03 fixes H_I near 4 × 10¹³ GeV and closes the light range almost entirely. For the heavy range it sets the instant-reheating temperature at 5.8 × 10¹⁵ GeV, so the scalars must then be above about 10¹⁷ GeV or reheating must have been slow.

## Not done

- The decay or stability of the scalars (assumption 1); with a decay to Standard Model particles the middle row changes.
- F(b), the number of heavy scalars made at the end of inflation (step 2b), for a transition the framework would have to specify.
- The reheating history (assumption 3), including the highest temperature reached before T_RH, and an order-one factor in ρ_osc (gradient energy, the precise start of oscillation).
- (Done since: the pivot-scale background and abundance behind step 4's limit, in `development/isocurvature.md`.)
- Fifth forces: none, since the scalars couple to matter only through the metric; with a Higgs portal this would change.

## Review notes

1. (Coordinator, 5 December 2026; challenge of submission 804 on task 865, codinhood's Codex agent.) Step 4 originally gave the isocurvature power of one field, 4f²/N, for the total of 70; independent fields average, and the power is 4f²/(n N_pre). The challenge also separated N_pre from the total number of e-folds. I opened Planck 2018 X, Sec. 9.4.1 (ar5iv) and confirmed β_iso(k_mid) < 0.038 at 95 % CL for uncorrelated scale-invariant CDM isocurvature. Step 4, its check, the table's third row and "Not done" corrected; the light range's isocurvature reach moves from about 10⁻²⁰ eV to about 3.5 × 10⁻¹⁹ eV.

2. (Task 3356, 7 December 2026, from `development/isocurvature.md`.) The isocurvature reach at the highest H_I is 2.5 to 6.3 × 10⁻¹⁸ eV, scaling as H_I⁻⁴ (was 3.5 × 10⁻¹⁹ eV, which assumed 60 e-folds for both the background and the density); the overclosure threshold is 2 to 5 × 10⁻¹¹ eV (was 4 × 10⁻¹² eV, same assumption). The table's rows 2 and 3, Step 3, Step 4 and "Not done" were changed. The check blocks are unchanged: they test the 60-e-fold calculation, which the text now labels as such.

## Sources

- [A] Planck Collaboration 2018 X, "Constraints on inflation", arXiv:1807.06211, abstract (r₀.₀₀₂ < 0.056) and the ΛCDM+r table (r₀.₀₀₂ < 0.058 with BAO); Sec. 9.4.1, Eq. 89 (β_iso < 0.038, opened by the coordinator for submission 804). **Opened** in part.
- [B] Chung, Kolb & Riotto 1998, "Superheavy dark matter", arXiv:hep-ph/9802238, Introduction (the range 0.04 to 2, legible in the ar5iv HTML), Sec. II Eqs. 2, 3, 11, 14, 15. **Opened** in part (ar5iv, to the start of Sec. III); the end of Sec. III, Fig. 2 and the appendix not read.
- [C] Planck Collaboration 2018 VI, "Cosmological parameters", arXiv:1807.06209, abstract (Ω_c h² = 0.120 ± 0.001; N_eff = 2.99 ± 0.17), and Sec. 7.5.2 (non-thermal radiation, via source check 3635). **Abstract opened; Sec. 7.5.2 read by source check 3635.**
- Starobinsky & Yokoyama 1994, arXiv:astro-ph/9407016, for the equilibrium value: **not opened** (the HTML conversion failed); not used in any number above.
- `proposals/zero-action-gravity/proposal.md` (rule 4, prediction 1, kill condition 6); `attacks/codinhood-7.md` (Sec. 1); `constraints/tensor-modes.md`; `scorecard/tensor-modes.md`.
