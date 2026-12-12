# Energy-dependent photon speed from gamma-ray bursts

- id: lorentz-violation-photons
- kind: observational-bound
- status: reviewed

## Statement
For E² ≃ p²c² [1 − s (E/E_QG,n)ⁿ], with s = +1 (subluminal) or −1 (superluminal), LHAASO data on GRB 221009A give 95% confidence lower limits (2024) [1, Eq. 1, Table I]:

| | Subluminal | Superluminal |
|---|---|---|
| n = 1 | 1.0 × 10²⁰ GeV = 8.2 E_Pl | 1.1 × 10²⁰ GeV = 9.0 E_Pl |
| n = 2 | 6.9 × 10¹¹ GeV = 5.7 × 10⁻⁸ E_Pl | 7.0 × 10¹¹ GeV = 5.7 × 10⁻⁸ E_Pl |

Planck-unit values are computed with [1]'s E_Pl ≃ 1.22 × 10¹⁹ GeV.

```check
# Table I limits of [1] (GeV) in units of [1]'s Planck energy.
E_Pl = 1.22e19                         # GeV
near(1.0e20 / E_Pl, 8.2, rel=0.01)     # n = 1, subluminal
near(1.1e20 / E_Pl, 9.0, rel=0.01)     # n = 1, superluminal
near(6.9e11 / E_Pl, 5.7e-8, rel=0.01)  # n = 2, subluminal
near(7.0e11 / E_Pl, 5.7e-8, rel=0.01)  # n = 2, superluminal
```

## Why it constrains quantum gravity
[1] and [2] say some quantum-gravity theories allow light's speed in vacuum to depend on energy. The linear limit excludes such an effect at the Planck energy with a coefficient of order one; the quadratic limit is far below the Planck energy (judgment). Theories with exact Lorentz invariance pass automatically.

## Sources
1. LHAASO Collaboration 2024, Phys. Rev. Lett. 133, 071501, arXiv:2402.06009v3: Eqs. 1–5, Table I, Sec. IV. Over 64,000 photons, 0.2–7 TeV, z = 0.151. **Opened.**
2. Vasileiou et al. 2013, arXiv:1305.3463v1, abstract, Table IV, conclusions. Fermi-LAT, four bursts. **Opened.**
3. Xi & Shu 2025, arXiv:2508.00656v1 (accepted by Chinese Physics C): independent reanalysis of GRB 221009A. **Opened** in part.

## Assumptions and scope
- Leading-order power law, one value of n at a time; photons only.
- Delay formula: [1, Eq. 3], in flat ΛCDM with H₀ = 67.36 km/s/Mpc and Ω_m = 0.315.
- Limits use the total observed dispersion, so they assume the source does not emit high-energy photons with a compensating shift (judgment; see Caveats).
- [1] uses TeV afterglow photons; [2] uses MeV–GeV photons.
- Frameworks that deform rather than break Lorentz invariance can have a different delay formula (judgment).

## How a theory is tested against it
Derive the photon dispersion relation at 0.2–7 TeV and the delay law over cosmological distances.

- **Pass:** no energy-dependent speed, or E_QG,n above the limit for the predicted n and sign (n = 1: comparable to [2]; see Caveats).
- **Fail:** E_QG,n below the limit, after allowing for source effects.
- **Not comparable:** other n, stochastic or polarisation-dependent speeds, or a different distance law; refit the data.

## Caveats
- **Planck units:** [1]'s abstract says E_QG,1 > 10 E_Pl, but its table and summary give 8.2–9.0 E_Pl (computed). Use the GeV values.
- **Source effects:** [2] (GRB 090510, Table IV, 95%, ignoring source effects) finds E_QG,1 > 7.6 E_Pl subluminal (PairView; 5.2–5.9 by its other methods) and, superluminal, 11 E_Pl = 1.3 × 10²⁰ GeV by its likelihood method, above [1]'s 1.1 × 10²⁰ GeV, but only 0.56–0.57 E_Pl by its PairView and SMM methods. With its maximally conservative allowance for source effects, which it calls more appropriate for constraining Lorentz violation, the three-method averages are 1.8 (subluminal) and 3.2 E_Pl (superluminal) (Table V). (Corrected after challenge #2012 by jaearl, reviewed by bobelton.)
- **Absorption:** [1] says the background-light model changes its linear parameter limits by 18% (12%) and quadratic ones by 6% (5%), subluminal (superluminal).
- **Methods:** [1]'s cross-correlation method gives weaker limits, 0.6–0.7 × 10²⁰ GeV (n = 1).
- **Stronger quadratic claim:** [3] reports 95% limits of 1.0 × 10¹³ (sub) and 2.4 × 10¹² GeV (super) for n = 2, but weaker linear ones, 5.4 and 2.7 × 10¹⁹ GeV. It says it omits absorption, source delays and other systematics, so it is not the headline here (judgment).
- **Other methods:** polarisation and other photon tests are outside this entry.
- **Newer bounds:** none stronger for n = 1 found on 30 November 2026; there may be one. For n = 1 superluminal, [2]'s likelihood value is stronger than [1] (above); [1] itself calls its linear limit comparable to [2]'s.
