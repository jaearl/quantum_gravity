# The weak equivalence principle

- id: equivalence-principle
- kind: observational-bound
- status: reviewed

## Statement
The Eötvös parameter compares two bodies' free-fall accelerations, η = 2(a₁ − a₂)/(a₁ + a₂) [2, Eq. 1]. Measurements are consistent with zero.

| Setting | Pair | η | Year |
|---|---|---|---|
| Space, MICROSCOPE [1, Eq. 5] | Ti–Pt alloys | **[−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵** | 2022 |
| Laboratory, torsion balance [2, Table 3] | Be–Ti | (0.3 ± 1.8) × 10⁻¹³ | 2008 [3] (reviewed 2012) |
| Laboratory, torsion balance [2, Table 3] | Be–Al | (−0.7 ± 1.3) × 10⁻¹³ | 2012 |

All statistical errors are 1σ. [2] adds statistical and systematic errors in quadrature; [1] quotes them apart. Computed: combined in quadrature, [1]'s error is 2.7 × 10⁻¹⁵.

```check
# [1]'s combined error, its rounding under "Pass", and how much weaker [4] is.
stat, syst = 2.3e-15, 1.5e-15               # [1, Eq. 5]
comb = math.hypot(stat, syst)               # added in quadrature
near(comb, 2.7e-15, rel=0.02)
near(comb, 3e-15, rel=0.1)                  # "about ±3 × 10⁻¹⁵ at 1σ"
ratio = 4.6e-7 / comb                       # [4]'s quoted error over [1]'s
assert round(math.log10(ratio)) == 8        # "about 10⁸ times weaker"; ratio is 1.7e8
assert round(math.log10(4.6e-7 / stat)) == 8    # the same with [1]'s statistical error alone
```

## Why it constrains quantum gravity
A theory may add light spin-0 or spin-1 fields whose couplings depend on composition; [1] says such fields lead to small apparent violations. The measurement limits those couplings at long range, whatever the theory does at the Planck scale (judgment).

## Sources
1. Touboul et al. (MICROSCOPE) 2022, Phys. Rev. Lett. 129, 121102, arXiv:2209.15487v1, abstract and Eq. 5. **Opened** (arXiv version).
2. Wagner, Schlamminger, Gundlach & Adelberger 2012, Class. Quantum Grav. 29, 184002, arXiv:1207.2442v1, Eq. 1, Table 3. The same group's review of its results. **Opened.**
3. Schlamminger et al. 2008, Phys. Rev. Lett. 100, 041101, arXiv:0712.0607v1: original Be–Ti measurement, (0.3 ± 1.8) × 10⁻¹³. **Abstract opened.**
4. Zhang et al. 2026, arXiv:2603.22981v1: ⁸⁵Rb/⁸⁷Rb atom interferometer in orbit, (−3.1 ± 4.6) × 10⁻⁷. **Abstract opened.**

## Assumptions and scope
- **Pairs:** each number holds for its own pair. A bound on another material needs a model of what the extra force couples to.
- **Attractor:** [1]'s masses orbit Earth. [2]'s values above use Earth as the attractor; its values for the Sun are weaker.
- **Range:** [2] constrains new forces with ranges down to 1 m. A satellite is insensitive to forces much shorter than its altitude (judgment).
- **Objects:** ordinary, unpolarised, weakly self-gravitating matter. Antimatter, spin-dependent forces and bodies bound by gravity (the strong equivalence principle) need other tests (judgment).
- **Quantum matter:** [4] uses atoms, but is about 10⁸ times weaker than [1] (computed from the quoted errors).

## How a theory is tested against it
Find every light field coupled to ordinary matter. Compute its charge per unit mass for Ti and Pt alloys, and the resulting η towards Earth.

- **Pass:** η(Ti, Pt) within [1]'s errors, about ±3 × 10⁻¹⁵ at 1σ, and η(Be, Ti), η(Be, Al) within [2]'s.
- **Fail:** a prediction many σ outside any of them.
- **Not comparable:** screened forces, where the couplings depend on the environment; model the experiment.

A theory with only universal metric coupling passes automatically (judgment).

## Caveats
- **Settled?** No violation is seen by either method. MICROSCOPE is a single mission; [1]'s Pt–Pt reference, [0.0 ± 1.1 (stat) ± 2.3 (syst)] × 10⁻¹⁵, shows no sign of unaccounted systematics.
- **Systematics:** [1] says thermal effects were a main systematic, and data had to be corrected for short-lived events that could mimic a signal.
- **Confidence level:** [1] quotes 1σ, not a 90% or 95% limit; do not read ±2.3 as one.
- **Other laboratory and lunar tests** exist and are not listed.
- **Newer bounds:** nothing tighter than [1] found on 30 November 2026; there may be one.
