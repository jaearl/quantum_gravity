# The observed cosmological constant

- id: cosmological-constant
- kind: measurement
- status: reviewed

## Statement
**Measured**, assuming flat ΛCDM, 68% intervals:

| | Planck 2018 [1] | DESI DR2 + CMB, 2025 [2] |
|---|---|---|
| Ω_Λ | 0.6847 ± 0.0073 | 0.6973 ± 0.0036 (computed, 1 − Ω_m) |
| Λ (m⁻²) | 1.09 × 10⁻⁵² (computed) | (1.136 ± 0.015) × 10⁻⁵² (computed) |
| Λ (Planck units) | **(2.846 ± 0.076) × 10⁻¹²² m_Pl²** | 2.97 × 10⁻¹²² (computed) |
| ρ_Λ c² (J/m³) | 5.2 × 10⁻¹⁰ (computed) | 5.5 × 10⁻¹⁰ (computed) |
| ρ_Λ^(1/4) | 2.24 meV (computed) | 2.26 meV (computed) |
| ρ_Λ / ρ_Planck | 1.13 × 10⁻¹²³ (computed) | 1.18 × 10⁻¹²³ (computed) |

Computed with Λ = 3Ω_Λ H₀²/c², ρ_Λ = Ω_Λ · 3H₀²/(8πG) and ρ_Planck = c⁵/(ħG²), from H₀ = 67.36 [1] and 68.17 km/s/Mpc [2]. The DESI error uses its Ω_m–H₀ correlation, −0.975.

```check
# Recomputes the table above from H0 and Omega_Lambda (CODATA constants).
import math
c, G, hbar, eV = 2.99792458e8, 6.67430e-11, 1.054571817e-34, 1.602176634e-19
Mpc = 3.0856775814913673e22
lP2 = hbar * G / c**3                               # Planck length squared, m^2
rho_Pl = c**5 / (hbar * G**2)                       # Planck energy density / c^2, kg/m^3
for H0_kms, OL, Lam, LamPl, u, quart, ratio in [
        (67.36, 0.6847, 1.09e-52, 2.846e-122, 5.2e-10, 2.24, 1.13e-123),    # Planck 2018 [1]
        (68.17, 0.6973, 1.136e-52, 2.97e-122, 5.5e-10, 2.26, 1.18e-123)]:   # DESI DR2 + CMB [2]
    H0 = H0_kms * 1e3 / Mpc
    L = 3 * OL * H0**2 / c**2
    rho = OL * 3 * H0**2 / (8 * math.pi * G)
    near(L, Lam, rel=0.01)
    near(L * lP2, LamPl, rel=0.01)
    near(rho * c**2, u, rel=0.02)
    near((rho * c**2 * (hbar * c)**3) ** 0.25 / eV * 1e3, quart, rel=0.01)   # meV
    near(rho / rho_Pl, ratio, rel=0.02)
```

**Puzzle, not measured:** naive quantum estimates of vacuum energy exceed this, by an amount that depends on the estimate (see Caveats).

## Why it constrains quantum gravity
A theory of gravity with quantum matter must allow a universe whose vacuum energy gravitates this weakly. The measured value is a requirement; explaining why it is small is a separate, open demand (judgment).

## Sources
1. Planck Collaboration 2020 (2018 results VI), A&A 641, A6, arXiv:1807.06209v4, Table 2, Eq. 15 and the text after it. **Opened.**
2. DESI Collaboration 2025, "DESI DR2 Results II", arXiv:2503.14738v3, abstract, Eq. 21. **Opened.**
3. Martin 2012, arXiv:1205.3365v1, abstract, Eqs. 58, 516, 548. Review of the puzzle. **Opened.**

## Assumptions and scope
- **Model:** [1] and [2] assume a flat universe and dark energy that is exactly constant. Values change if either is dropped.
- **Method:** Λ is inferred from the expansion history, not from vacuum energy directly.
- **Units:** Λ/m_Pl² and ρ_Λ/ρ_Planck differ by 8π. Say which one is meant.
- **Reduced Planck mass:** using it changes both numbers by powers of 8π.

## How a theory is tested against it
Find whether the theory has a solution with four large dimensions, Λ > 0 and matter, and what fixes Λ.

- **Pass (weak):** it admits Λ at the measured value, even as a free parameter.
- **Pass (strong):** it predicts that value without tuning.
- **Fail:** it forces Λ ≤ 0, or a value many orders larger, with no way out.
- **Undecided:** the value depends on an uncomputed choice of vacuum.

If dark energy evolves, the test becomes matching the expansion history.

## Caveats
- **Size of mismatch:** a sharp cutoff at the Planck energy E, ρ = E⁴/(16π²) for one massless field, gives about 10¹²¹ times the measured density (computed); 1 TeV gives about 10⁵⁶. [3] says a cutoff on spatial momentum breaks Lorentz invariance. Its renormalised Standard Model estimate is about 54 orders of magnitude too large, not 122, and it sets an electroweak contribution of about −10⁵⁵ times the critical density apart. None of these is a measurement.
- **Is it constant?** [2] reports a preference for evolving dark energy over ΛCDM: 3.1σ with the CMB, 2.8–4.2σ adding supernovae, depending on the sample, and 2.4σ with simpler early-universe priors. [2] adds that an unknown systematic could be responsible. [1] finds w₀ = −1.028 ± 0.031 with supernovae and BAO, assuming w_a = 0 (Sec. 7.4, Eq. 50), consistent with a constant (added after source check 3635). Not settled.
- **Tension:** [2] finds its data 2.3σ from the CMB in ΛCDM.
- **Newer values:** later releases may exist; none was opened.
