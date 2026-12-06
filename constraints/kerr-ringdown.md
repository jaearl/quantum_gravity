# Black hole ringdown and the Kerr description

- id: kerr-ringdown
- kind: observational-bound
- status: reviewed

## Statement
Remnants of observed mergers ring as Kerr black holes do, within errors. δf and δτ are fractional deviations of a mode's frequency and damping time from Kerr, except in the 221 row, where [2] multiplies the Kerr frequency and damping rate by exp(δf₂₂₁) and exp(δγ₂₂₁); all intervals are 90% credible.

| Test | Result | Year |
|---|---|---|
| GW250114, 220 mode, whole signal [1] | **δf = 0.02 ± 0.02**; δτ = −0.01 (+0.10, −0.09) | 2025 |
| GW250114, 440 mode, whole signal [1] | δf = −0.06 (+0.25, −0.35) | 2025 |
| GW250114, 221 overtone, ringdown from 6 t_M [2, Sec. IV] | δf₂₂₁ = 0.1 ± 0.3 (logarithmic), a fractional frequency shift of 0.11 (+0.39, −0.29) (computed); δγ₂₂₁ (logarithmic, damping rate) uninformative within its prior | 2025 |
| GWTC-5.0, 220 mode, joint [3, Eq. 21] | δf = 0.01 (+0.01, −0.02); δτ = 0.07 (+0.06, −0.05) | 2026, preprint |
| GW250114, area increase [2] | at least 3.4σ for all pre-merger cut times from −250 t_M | 2025 |

```check
# 221 row: [2] defines f221 = f221(Kerr) * exp(df221) and reports df221 = 0.1 +0.3 -0.3.
# Quantiles carry through the monotonic map exp(x) - 1.
import math
lo, med, hi = math.expm1(0.1 - 0.3), math.expm1(0.1), math.expm1(0.1 + 0.3)
near(med, 0.11, rel=0.05)
near(hi - med, 0.39, rel=0.02)
near(med - lo, 0.29, rel=0.02)
```

## Why it constrains quantum gravity
A theory may change black holes' structure or the equations near the horizon, shifting the modes or letting horizon area fall. It must leave stellar-mass black holes Kerr-like at this level. Expected Planck-scale corrections could be far smaller than these errors (judgment).

## Sources
1. LIGO–Virgo–KAGRA 2025, "Black Hole Spectroscopy and Tests of General Relativity with GW250114", arXiv:2509.08099v1, Figs. 2 and 4 and surrounding text. **Opened.**
2. LIGO–Virgo–KAGRA 2025, "GW250114: Testing Hawking's Area Law and the Kerr Nature of Black Holes", Phys. Rev. Lett. 135, 111403, arXiv:2509.08054v1, Eq. 1, Figs. 4–5. **Opened.**
3. LIGO–Virgo–KAGRA 2026, "GWTC-5.0: Tests of General Relativity", arXiv:2607.19293v1, Sec. 7.2, Eqs. 21–22, Table 9. **Opened.**

## Assumptions and scope
- **Whole-signal tests** ([1]'s 220 and 440, [3]) use a general-relativity waveform whose ringdown modes may shift. [1] says this method cannot establish by itself that the 440 mode is present.
- **Ringdown-only tests** [2] drop the peak and depend on the start time.
- **Joint limits** [3] multiply posteriors, so assume the same deviation in every event (judgment). [3]'s hierarchical version gives δf = 0.01 ± 0.03 and δτ = 0.09 (+0.13, −0.10).
- **Area test** [2]: assumes a quasicircular binary, general relativity away from highly dynamical regions, and Kerr black holes, whose area formula it uses. It infers areas; it does not observe them.
- **Area law:** [2] says it needs the null-energy condition and fails for Hawking radiation, where a generalised law replaces it.
- **Not covered:** supermassive black holes, Hawking radiation, and echoes, which [3] no longer searches for.

## How a theory is tested against it
Compute the 220 mode's frequency and damping time for a 60–70 solar-mass, spinning remnant.

- **Pass:** shifts within the 90% intervals; horizon area grows in mergers.
- **Fail:** a shift well outside, or an area decrease at astrophysical scale.
- **Not comparable:** deviations that depend on mass or spin cannot use the joint limit; use single events.
- **Vacuous:** predictions without a computed spectrum.

## Caveats
- **Mild tension:** in [3], general relativity lies slightly outside the 90% region for δτ; its joint quantile is 98.1% (+1.9, −6.9), and the hierarchical ones are 98.7% (δτ mean) and 92.5% (4D). [3] lists noise, waveform systematics, parameter correlations and catalogue variance as possible causes, and the abstract finds no evidence for physics beyond general relativity.
- **Noise:** [3]'s pSEOBNR analysis dropped Livingston data for GW241127_061008 after its result shifted with the low-frequency cutoff and the noise model; its FTI test kept the detector with a 50 Hz cutoff [3, Sec. 7.2].
- **Overtone:** [1] finds the 221 amplitude inconsistent between early and later start times.
- **No-hair:** two modes agreeing with one Kerr remnant is a consistency test, not a proof.
- **Newer bounds:** none found on 30 November 2026; there may be one.
