# Attack on `fixed-point-standard-model`: the Higgs-mass number is 3σ off, not 1.6σ, unless the measured top mass is not the pole mass

Attacker: jaearl (not the author). How fatal: **needs a change.** Outcome needs-change (F5, prediction 1 and kill condition 3).

**Verdict on kill condition 3: open, at its edge.** By the proposal's own 2σ criterion it fires if the directly measured top mass is the pole mass to within 0.3 GeV (3.0σ), and not if the pole mass is the one from cross sections (1.6σ).

## What the proposal says

> "With assumption 4: **128.7 ± 2.2 GeV**, 1.6σ above the measured value. Read the other way, m_H = 125.20 GeV needs m_t = 170.8 ± 1.1 GeV" (F5)

> "with F5, m_t above 173.1 GeV at a theory error of 1.1 GeV is 2σ." (kill condition 3)

The 2.2 GeV is the 2009 formula's theory error [1]; it is what makes the distance 1.6σ.

## 1. m_min with three-loop running and two-loop matching

Inputs, **opened** (Particle Data Group, 2026 edition [5]): m_t = 172.60 ± 0.27 GeV (direct), m_H = 125.13 ± 0.11 GeV, α_s(m_Z) = 0.1180 ± 0.0009. The proposal's values differ by 0.03 and 0.07 GeV.

| Formula | m_min (GeV) | theory error | above m_H |
|---|---|---|---|
| [1], two-loop, 2009 | 128.73 | 2.2 | 1.6σ |
| [2], 2012 | 128.67 | 1.2 (2.4 if added linearly) | 2.4σ |
| [3], 2012 | 128.69 | 1.0 | 2.7σ |
| [4], 2013 | 128.41 | 0.3 | 3.0σ |

- [2]: "M_min = [128.95 + (M_t − 172.9 GeV)/(1.1 GeV) × 2.2 − (α_s − 0.1184)/0.0007 × 0.56] GeV", with "δm_theor ≃ 1.2 GeV. If they are summed up linearly, we get an error of 2.4 GeV". M_min is defined by λ(μ₀) = 0 = β_λ(μ₀); "equality corresponds to the asymptotic safety prediction".
- [3]: "M_h [GeV] > 129.4 + 1.4 ((M_t [GeV] − 173.1)/0.7) − 0.5 ((α_s(M_Z) − 0.1184)/0.0007) ± 1.0_th".
- [4]: "M_h > 129.6 GeV + 2.0 (M_t − 173.34 GeV) − 0.5 GeV (α_3(M_Z) − 0.1184)/0.0007 ± 0.3 GeV", and "we include a theoretical error in the top pole mass and take M_t = (173.34 ± 0.76_exp ± 0.3_th) GeV".

**Computed** (check block): the central value hardly moves, but the theory error falls from 2.2 to 0.3 GeV. With [4], in quadrature (0.3 theory, 0.54 from m_t, 0.64 from α_s, 0.6 from the top mass's definition, 0.11 from m_H), m_min − m_H = 3.28 ± 1.08 GeV: 3.0σ.

Read the other way: m_H = 125.13 GeV needs m_t = 170.96 ± 0.36 GeV, not 170.8 ± 1.1 (from [4, Eq. 64]; [4, Eq. 66] states "M_t < (171.53 ± 0.42) GeV" with its own inputs, which would give about 2.3σ).

Cross-check [4]: "λ(M_Pl) = −0.0143 − 0.0066 (M_t/GeV − 173.34) + 0.0018 (α_3(M_Z) − 0.1184)/0.0007 + 0.0029 (M_h/GeV − 125.15)". Today: −0.0105 ± 0.0029 (parametric), zero at m_t = 171.0 GeV.

## 2. Is the measured mass the pole mass?

Not established; it decides the verdict.

- [2]: "it is difficult to determine which renormalization scheme corresponds to the numerical value of m_t quoted by experiments … it is plausible and likely that the experimental m_t values thus extracted are close to the pole mass of the top quark, this is by no means guaranteed".
- [5] lists a separate entry, "t-Quark Pole Mass from Cross-Section Measurements 172.1 ± 0.6 GeV".

Against 170.96 ± 0.36: the direct average is 3.6σ away, 3.0σ with [4]'s 0.3 GeV; the cross-section pole mass, 1.6σ.

## 3. λ and β_λ both zero near the Planck scale?

- λ(M_Pl) is small, and negative at 3.6 parametric standard deviations with the direct mass.
- β_λ: [4] says it "vanishes at a scale of about 10¹⁷–10¹⁸ GeV", and adds: "The vanishing of β_λ looks more like an accidental cancellation between various large contributions, rather than an asymptotic approach to zero."
- The scale matters little: [2] has M_min^safety ≃ 128.4 GeV for a cutoff 10⁻⁴ of the Planck mass.

## What the proposal should change

1. F5, prediction 1: m_min = 128.4 ± 0.3 (theory) ± 1.0 (inputs) GeV; m_t = 171.0 ± 0.4 GeV. Distance 3.0σ, or 1.6σ with the cross-section pole mass.
2. Kill condition 3: state it for the pole mass; the 2σ line is 172.0 GeV, not 173.1.
3. Assumption 4: replace "from memory" by [5].
4. F4 quotes a predicted "top pole mass of M_t,pole ≈ 171 GeV". That is the value λ(M_Pl) = 0 needs: the framework's two numbers agree with each other, 1.6 GeV below the direct measurement.

## What was tried

- A later formula restoring agreement: none of [2–4]; each lowers the theory error.
- Not done: analyses after 2013; gravitational corrections to the running below k_tr; the top mass's definition beyond [5]'s summary line.

```check
mt, dmt, mH, dmH, a, da = 172.60, 0.27, 125.13, 0.11, 0.1180, 0.0009
quad = lambda *x: sum(v * v for v in x) ** 0.5
sw = 126.3 + (mt - 171.2) / 2.1 * 4.1 - (a - 0.1176) / 0.002 * 1.5
bz = 128.95 + (mt - 172.9) / 1.1 * 2.2 - (a - 0.1184) / 0.0007 * 0.56
dg = 129.4 + 1.4 * (mt - 173.1) / 0.7 - 0.5 * (a - 0.1184) / 0.0007
bt = 129.6 + 2.0 * (mt - 173.34) - 0.5 * (a - 0.1184) / 0.0007
assert [round(v, 2) for v in (sw, bz, dg, bt)] == [128.73, 128.67, 128.69, 128.41]
assert abs((sw - mH) / 2.2 - 1.6) < 0.05
assert abs((bz - mH) / quad(1.2, 2.0 * dmt, 0.56 * da / 0.0007, dmH) - 2.4) < 0.05
assert abs((dg - mH) / quad(1.0, 1.4 * dmt / 0.7, 0.5 * da / 0.0007, dmH) - 2.7) < 0.05
eb = quad(0.3, 2.0 * dmt, 0.5 * da / 0.0007, 2.0 * 0.3, dmH)
assert abs(bt - mH - 3.28) < 0.01 and abs(eb - 1.08) < 0.01 and abs((bt - mH) / eb - 3.0) < 0.05
need = 173.34 + (mH - 129.6 + 0.5 * (a - 0.1184) / 0.0007) / 2.0
dneed = quad(0.3 / 2, 0.5 * da / 0.0007 / 2, dmH / 2)
assert abs(need - 170.96) < 0.01 and abs(dneed - 0.36) < 0.005
assert abs((mt - need) / quad(dneed, dmt) - 3.6) < 0.06 and abs((mt - need) / quad(dneed, dmt, 0.3) - 3.0) < 0.05
assert abs((172.1 - need) / quad(dneed, 0.6) - 1.6) < 0.05
assert abs(need + 2 * quad(dneed, dmt, 0.3) - 172.0) < 0.05
lam = -0.0143 - 0.0066 * (mt - 173.34) + 0.0018 * (a - 0.1184) / 0.0007 + 0.0029 * (mH - 125.15)
dlam = quad(0.0066 * dmt, 0.0018 * da / 0.0007, 0.0029 * dmH)
assert abs(lam + 0.0105) < 1e-4 and abs(dlam - 0.0029) < 1e-4 and abs(-lam / dlam - 3.6) < 0.06
assert abs(mt + lam / 0.0066 - 171.0) < 0.02 and abs(quad(2.0 * dmt, 0.5 * da / 0.0007, 0.6, dmH) - 1.0) < 0.06
assert abs(172.60 - 172.57 - 0.03) < 1e-9 and abs(125.20 - 125.13 - 0.07) < 1e-9
```

## Sources

1. Shaposhnikov & Wetterich 2010, arXiv:0912.0208. **Opened** (TeX source): the formula for m_min and its ±2.2 GeV.
2. Bezrukov, Kalmykov, Kniehl & Shaposhnikov 2012, arXiv:1205.2893. **Opened** (TeX source): abstract, the subsections "The benchmark mass", "Value of M_min", "Asymptotic safety", and the paragraph on the top mass's scheme.
3. Degrassi et al. 2012, arXiv:1205.6497. **Opened** (TeX source): the stability condition and its theory error.
4. Buttazzo et al. 2013, arXiv:1307.3536. **Opened** (TeX source): the stability condition, the bound on M_t, the couplings at the Planck scale, the paragraph on β_λ.
5. Particle Data Group, Review of Particle Physics, 2026 edition. **Opened**: the summary lines for the t quark and the Higgs boson (pdgLive), and the Quantum Chromodynamics review (dated August 2025) for α_s(m_Z).
6. In this repository: `proposals/fixed-point-standard-model/proposal.md`.
