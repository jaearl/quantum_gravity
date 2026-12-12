# Upper bound on the graviton mass

- id: graviton-mass
- kind: observational-bound
- status: reviewed

## Statement
If gravitational waves obey E² = p²c² + m_g²c⁴, then **m_g ≤ 1.92 × 10⁻²³ eV/c²** (90% credible, 2026, 83 binary-black-hole events) [1]. Computed: λ = h/(m_g c) ≥ 6.5 × 10¹³ km.

## Why it constrains quantum gravity
General relativity has a massless graviton, with E² = p²c² [1]. A theory that gives it a mass, or modifies long-distance propagation equivalently, must stay below the bound. Judgment: this tests the infrared, not the Planck scale; zero mass passes automatically.

## Sources
1. LIGO–Virgo–KAGRA 2026, "GWTC-4.0: Tests of General Relativity. II", arXiv:2603.19020v2, Sec. 3.1, Eqs. 11–13, Table 5, App. C–D. **Opened.** [Accepted by ApJL](https://research.birmingham.ac.uk/en/publications/gwtc-40-tests-of-general-relativity-ii-parameterized-tests/) 6 August 2026; not yet published on 11 November.
2. Baka et al. 2026, Phys. Rev. D 113, 064064, arXiv:2511.00497: 2.21 × 10⁻²³ eV/c² (90%), GWTC-3 reanalysed; the latest fully published gravitational-wave bound found. **Abstract opened.**
3. LIGO–Virgo–KAGRA 2021, "Tests of General Relativity with GWTC-3", arXiv:2112.06861v3 (2025): 2.42 × 10⁻²³ (90%). **Abstract opened.**
4. LIGO–Virgo–KAGRA 2026, "GWTC-5.0", arXiv:2607.19293v1, Sec. 1: dispersion test omitted. **Opened.**
5. Mariani et al. 2023, arXiv:2303.05298, Secs. II.1, III B 3, IV D–E. **Opened.**
6. Miao, Shao & Ma 2019, Phys. Rev. D 99, 123015, arXiv:1905.12836, Eqs. 23–24. **Opened.**
7. Shao, Wex & Zhou 2020, Phys. Rev. D 102, 024069, arXiv:2007.04531. **Abstract and Secs. I–II opened.**
8. Zhao & Wang 2026, arXiv:2607.14790v2. **Abstract opened.**

## Assumptions and scope
None is fully model-independent. Ranked by my judgment:

| Method | Bound (eV/c²) | Assumes |
|---|---|---|
| Gravitational-wave dispersion [1] | 1.92 × 10⁻²³, 90% | Least model-dependent: only propagation changes; GR waveforms; ΛCDM; one mass for all events |
| Pulsar timing array [8] | 2.10–2.58 × 10⁻²³, 90% | Massive dispersion relation and tensor correlations; nanohertz |
| Solar system [5] | 1.01 × 10⁻²⁴, 99.7% posterior quantile (flat prior on 0 to 3.62 × 10⁻²³); 1.18 × 10⁻²³, 99.7%, with Bernus et al.'s likelihood criterion on the same data | Yukawa-suppressed Newtonian potential; the factor of about 12 between the two comes from the statistical procedure [5, Sec. IV E] |
| Binary pulsars [6] | 5.2 × 10⁻²¹ (log-flat prior) or 3.1 × 10⁻²⁰ (flat), 90% | Linearised Fierz–Pauli-like model; helicity-2 only; no screening |
| Binary pulsars [7] | 2 × 10⁻²⁸, 95% | Cubic Galileon; log-flat prior |

Smaller numbers here are not simply better: [1] calls its bound and [5] complementary. Confidence levels differ.

## How a theory is tested against it
Derive the low-energy dispersion relation of the helicity-2 mode at 10–1000 Hz (approximate band; judgment).

- **Pass:** massless, or mass below 1.92 × 10⁻²³ eV/c² with GR-like generation.
- **Fail:** a larger constant mass.
- **Not directly comparable:** environment-dependent mass, altered generation, or several modes; recompute the waveform.

The solar-system bound applies only if the theory predicts the Yukawa form, and [7] only if its scalar behaves like a cubic Galileon.

## Caveats
- **Superseded:** arXiv's GWTC-3 abstract was corrected in v3. [5] quotes the older 1.27 × 10⁻²³; don't use it.
- **Baseline:** [1] quotes 2.23 × 10⁻²³ for reanalysed GWTC-3, [2] gives 2.21 × 10⁻²³.
- **Selection:** [1] omits GW231123 for waveform systematics; GW231028_153006 peaks away from zero mass, attributed to a prior effect.
- **Priors:** [1] uses a prior flat in mass; [6] changes sixfold with prior; [7]'s log-flat bound depends on the prior range (flat in mass it gives 3 × 10⁻²⁸) [7, Sec. III B] (audit 2041, jaearl); [5]'s 1.01 × 10⁻²⁴ is a posterior quantile under a flat prior truncated at 3.62 × 10⁻²³, and the same ephemeris with the earlier criterion gives 1.18 × 10⁻²³ [5, Sec. IV E] (challenge 2042, jaearl; review 2064, bobelton). The two solar-system figures and the gravitational-wave bound use different criteria, so their ratios are not like for like.
- **Pulsars:** [6] says its pulsars lie inside the Milky Way's Vainshtein radius, where its calculation is uncertain.
- **Newer bounds:** none from gravitational-wave detectors found on 30 November 2026; [4] says the test is being revised, so one is likely (judgment).

```check
# Statement: Compton wavelength from the mass bound of [1].
h, c, e = 6.62607015e-34, 2.99792458e8, 1.602176634e-19   # SI, exact by definition
m_g = 1.92e-23                         # eV/c^2, [1]
lam_km = h * c / (m_g * e) / 1e3       # lambda = h/(m_g c), km
near(lam_km, 6.5e13, rel=0.01)
# Caveats: [6]'s bound under a flat prior over its bound under a log-flat prior.
near(3.1e-20 / 5.2e-21, 6, rel=0.02)   # "changes sixfold with prior"
```
