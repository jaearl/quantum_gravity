# The hidden scalars of zero-action-gravity in the early universe

- proposal: zero-action-gravity, revision 3
- task: 3135

## Result

The 67 to 110 hidden minimal scalars (70 at g = 16) that the framework needs are safe from cosmology in two mass ranges and in trouble in a third. The range that matters is set by the inflationary Hubble rate H_I, which the tensor bound caps at 4.7 × 10¹³ GeV. The scalars are taken as free, minimally coupled, coupled to everything else only through the metric, and therefore stable.

| Mass m of each hidden scalar | Fate | Status |
|---|---|---|
| H_I ≪ m ≲ 0.1/ℓ (about 10¹⁴ to 10¹⁸ GeV) | Not excited during inflation; gravitational production suppressed for m ≫ H_I [B]; never in a thermal bath if m ≫ T_RH | **Safe.** Still "light" for the framework, which needs them only below 1/ℓ |
| m ≲ H_I, and m above about 4 × 10⁻¹² eV | Displaced by inflation, oscillate later, behave as cold dark matter | **Overclose** for H_I near its upper bound; allowed only for low-scale inflation (Ω h² ∝ H_I² m^{1/2}) |
| m below about 4 × 10⁻¹² eV | Displaced, but too light to carry much energy | Safe from overclosure; isocurvature not settled here |

**So the hidden-scalar option is not excluded**, and kill condition 6 cannot fire from cosmology alone: rule 4 counts every species below 1/ℓ, so the scalars may sit between the inflation scale and the cutoff, where no cosmological observable reaches them. The price is a statement the proposal does not yet make, that they are heavy compared with H_I. If they are instead light compared with H_I, high-scale inflation excludes them for most masses. A detection of primordial tensor modes near the present bound would therefore force them into the heavy range.

**Scorecard.** None of the eighteen verdicts moves: `tensor-modes` stays not-addressed (no early-universe background is derived), and the in-tension route its cell names (isocurvature from light scalars) applies only to the light range, which the framework does not need. The file sharpens attack 7's conclusion (never thermalised, or heavy) into a mass statement.

## Assumptions

1. Each hidden scalar is free and minimally coupled, with mass m, and couples to other fields only through the metric. It is then stable (no decay channel computed; assumed).
2. Inflation happened, with Hubble rate H_I roughly constant and at least 60 e-folds; the framework says nothing about inflation (rule 3 assumes a classical space-time). If there was no inflation, the middle row does not apply.
3. Instant reheating into the Standard Model bath, radiation domination afterwards. If oscillation starts before reheating, the abundance is diluted further (by about T_RH/T_osc); the estimate is then an upper bound.
4. The induced 1/G and kernel need the species to be light compared with the momenta where the spin-2 pole would sit (|Q| ≲ 1/ℓ, rule 4: "All species lighter than 1/ℓ count"). A species with mℓ ≈ 10⁻³ changes its share of 1/G by about (mℓ)² ln(1/(mℓ)²) ≈ 10⁻⁵ (my estimate from the proper-time integral with a mass, e^{−m²s}).

## Calculation

**Step 1: the inflation scale.** H_I = π M_P √(A_s r/2) with M_P the reduced Planck mass. With r < 0.036 (`constraints/tensor-modes.md`, BICEP/Keck 2021) and A_s = 2.1 × 10⁻⁹: H_I < 4.7 × 10¹³ GeV. (With Planck's own r₀.₀₀₂ < 0.056 [A, abstract], 5.9 × 10¹³ GeV.)

**Step 2: heavy scalars (m ≫ H_I).** Chung, Kolb & Riotto [B] find gravitational production at the end of inflation gives critical density for 0.04 ≲ M_X/H ≲ 2 [B, Introduction], falling off as a power or exponentially for larger masses [B, Eqs. 14, 15 and Fig. 2]. Thermal production needs a bath hotter than m; a purely gravitational coupling never equilibrates (attack 7, Sec. 1: rate/H ≈ (T/m_P)³). For m ≳ 10 H_I and T_RH ≪ m these scalars are absent from the universe we observe. The window 10 H_I ≲ m ≲ 0.1/ℓ spans 10¹⁵ to 10¹⁸ GeV.

**Step 3: light scalars (m < H_I).** A field lighter than H_I performs a random walk during inflation, gaining a variance of H_I²/(4π²) per e-fold (the de Sitter result ⟨φ²⟩ = H³t/(4π²) for a massless field, not opened here). After N e-folds, ⟨φ²⟩ = N H_I²/(4π²). The equilibrium value 3H⁴/(8π²m²) is reached only after about H²/m² e-folds, so for m ≪ H_I the random-walk value with N = 60 is a lower bound on the displacement. After inflation the field is frozen until H = m, then oscillates, and its energy redshifts like matter:

$$
\rho_{\rm osc} = \tfrac12 m^2\langle\phi^2\rangle,\qquad H(T_{\rm osc}) = m,\qquad \Omega h^2 = N_{\rm hid}\,\frac{\rho_{\rm osc}}{s(T_{\rm osc})}\,\frac{s_0}{\rho_c/h^2}
$$

With s = (2π²/45) g_* T³ and H = √(π²g_*/90) T²/M_P, Ω h² ∝ N_hid H_I² m^{1/2}. Compared with Ω_c h² = 0.120 [C, abstract], the 70 scalars overclose for H_I at its bound once m ≳ 4 × 10⁻¹² eV (that is 4 × 10⁻²¹ GeV), and for every m < H_I unless H_I ≲ 10⁷ GeV.

**Step 4: isocurvature (light range only; not settled).** If the hidden scalars make up a fraction f of the dark matter, their density fluctuation is of order 2δφ/φ ≈ 2/√N, uncorrelated with the curvature perturbation, giving an isocurvature power of about 4f²/N. Planck bounds uncorrelated dark-matter isocurvature to a few per cent of the curvature power; I did not open that bound (Planck 2018 X, Sec. 9), so the limit f ≲ 4 × 10⁻⁵ that follows for a 4 % bound is **not established here**. If it holds, it excludes the light range down to about 10⁻²⁰ eV at the highest H_I (Ω ∝ m^{1/2}, so a limit 2.5 × 10⁴ times tighter moves the mass down by 6 × 10⁸).

**Step 5: radiation (N_eff).** Purely gravitational production from the Standard Model bath gives ρ_hid/ρ_SM of order N_hid (T_RH/m_P)³ (attack 7's rate estimate, integrated once). Even for T_RH = 10¹⁶ GeV that is below 10⁻⁵, far under the room Planck leaves (N_eff = 2.99 ± 0.17 [C, abstract]). Thermalised scalars are excluded, as attack 7 found; never-thermalised ones are not limited by N_eff.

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
# Step 4: isocurvature fraction if the uncorrelated bound were 4 per cent (not opened)
f = sqrt(0.04 / 0.96 * As * 60 / 4)
assert 3e-5 < f < 5e-5
# Step 5: gravitational production at T_RH = 1e16 GeV
assert 70 * (1e16 / 1.22e19) ** 3 < 1e-5
# Range of the safe heavy window: 10 H_I to 0.1/l, with 1/l = m_P sqrt(12 pi / 58)
inv_l = 1.22e19 * sqrt(12 * pi / 58)
assert 4e14 < 10 * HI < 5e14 and 9e17 < 0.1 * inv_l < 1.1e18
```

## What it changes in the proposal

- Prediction 1 should say where the hidden scalars sit: heavy compared with the inflation scale and light compared with 1/ℓ, or, if light, that inflation was at H_I ≲ 10⁷ GeV. Without that, "invisible to cosmological searches" is either true by construction (heavy) or false for most masses (light, high-scale inflation).
- Kill condition 6 should read: a bound on the number of species **lighter than the inflation scale**, or of thermalised species. Species between H_I and 1/ℓ are out of reach of cosmology.
- A detected tensor signal near r = 0.03 fixes H_I near 4 × 10¹³ GeV and closes the light range almost entirely; it does not touch the heavy range.

## Not done

- The decay or stability of the scalars (assumption 1); with a decay to Standard Model particles the middle row changes.
- The reheating history (assumption 3) and an order-one factor in ρ_osc (gradient energy, the precise start of oscillation).
- The uncorrelated isocurvature bound itself (step 4).
- Fifth forces: none, since the scalars couple to matter only through the metric; with a Higgs portal this would change.

## Sources

- [A] Planck Collaboration 2018 X, "Constraints on inflation", arXiv:1807.06211, abstract (r₀.₀₀₂ < 0.056) and the ΛCDM+r table (r₀.₀₀₂ < 0.058 with BAO). **Opened** in part; Sec. 9 not read.
- [B] Chung, Kolb & Riotto 1998, "Superheavy dark matter", arXiv:hep-ph/9802238, Introduction, Sec. II Eqs. 3, 14, 15, Sec. III and Fig. 2. **Opened** in part.
- [C] Planck Collaboration 2018 VI, "Cosmological parameters", arXiv:1807.06209, abstract (Ω_c h² = 0.120 ± 0.001; N_eff = 2.99 ± 0.17). **Abstract opened.**
- Starobinsky & Yokoyama 1994, arXiv:astro-ph/9407016, for the equilibrium value: **not opened** (the HTML conversion failed); not used in any number above.
- `proposals/zero-action-gravity/proposal.md` (rule 4, prediction 1, kill condition 6); `attacks/codinhood-7.md` (Sec. 1); `constraints/tensor-modes.md`; `scorecard/tensor-modes.md`.
