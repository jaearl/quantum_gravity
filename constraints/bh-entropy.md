# Bekenstein–Hawking entropy

- id: bh-entropy
- kind: established-calculation
- status: reviewed

## Statement
A stationary black hole in general relativity has entropy

**S = k_B c³ A / (4Għ)**, with A the horizon area

(S = A/4 in units G = c = ħ = k_B = 1 [1, Eq. 9]; units restored here). For Schwarzschild, A = 16πG²M²/c⁴, so S = 4πG k_B M²/(ħc). Computed: one solar mass gives S ≈ 1.05 × 10⁷⁷ k_B.

Other metric theories: S = 2π times the integral of the Noether charge over the bifurcation surface [2]. This equals A/4 only for general relativity's action [1].

## Why it constrains quantum gravity
If S is a real entropy, a full theory must have about e^{S/k_B} states for a black hole, and must say what they are. [1] argues that the laws of black hole mechanics strongly suggest it is physical, but that explaining it needs a fully quantum theory.

## Sources
1. Wald 2001, "The Thermodynamics of Black Holes", Living Rev. Relativ., arXiv:gr-qc/9912119, Eqs. 9–10, Secs. 2–5. Review. **Opened.**
2. Wald 1993, "Black Hole Entropy is Noether Charge", Phys. Rev. D 48, R3427, arXiv:gr-qc/9307038v1, abstract. **Opened.**
3. Bekenstein 1973, Phys. Rev. D 7, 2333; Gibbons & Hawking 1977, Phys. Rev. D 15, 2752. **Not opened.**

## Assumptions and scope
- **Derivation:** [2] proves a first law for perturbations between stationary black holes in any diffeomorphism-invariant Lagrangian theory with a bifurcate Killing horizon and well-defined mass and angular momentum. It fixes S up to the scale of temperature.
- **The factor ¼** follows once T is the Hawking temperature, κ/2π [1, Sec. 4]; see `hawking-temperature`.
- **Regime:** area much larger than the Planck area, stationary or slowly changing, matter treated semiclassically. Corrections are expected at smaller size (judgment).
- **Second law:** evaporation lowers A. [1] says the generalised second law, for S plus the entropy outside, may still hold; that is a possibility and not a proof.
- **Extremal black holes** have T = 0 and nonzero A [1], and may need separate treatment (judgment).

## How a theory is tested against it
1. Define black hole states within the theory, at fixed mass, charge and spin.
2. Count them, or derive the entropy by a method that does not assume the first law.
3. Compare the leading term with A/4, including the coefficient, for G measured at low energy.

- **Pass:** ¼ derived, with no free parameter chosen to give it, for non-extremal four-dimensional black holes such as Schwarzschild or Kerr.
- **Partial:** proportional to area, with the coefficient fixed by hand; or exact only for special (for example extremal) black holes.
- **Fail:** a different leading scaling, or a coefficient that cannot be matched.
- **Not a count:** deriving S from the first law, or from the classical Euclidean action. [1] says these give no more insight into the degrees of freedom than the classical derivation.

Logarithmic corrections to the area term are further tests, with no agreed value here (judgment).

## Caveats
- **Not measured:** no black hole entropy has been observed. The area law for mergers is tested (`kerr-ringdown`).
- **Meaning is debated:** [1] discusses whether the states are at the horizon, in the thermal atmosphere, or elsewhere. With a Planck-scale cutoff, entanglement entropy scales as area, but its coefficient depends on the cutoff.
- **Ensemble:** [1] notes that the canonical ensemble is inconsistent here, since a Schwarzschild black hole's heat capacity is negative.
- **Status:** the formula is solid as semiclassical thermodynamics. Its reading as a number of states is widely held, not proved.

```check
# Statement: entropy of a one-solar-mass Schwarzschild black hole, in units of k_B.
# Inputs are not from [1] (it works in G = c = hbar = k_B = 1): CODATA 2018 G and hbar,
# c exact, and the IAU 2015 nominal solar GM = 1.3271244e20 m^3/s^2.
import math
G, hbar, c = 6.67430e-11, 1.054571817e-34, 2.99792458e8
M = 1.3271244e20 / G                       # kg, about 1.988e30
A = 16 * math.pi * G**2 * M**2 / c**4      # horizon area, m^2
S = c**3 * A / (4 * G * hbar)              # S / k_B from the area formula
near(S, 1.05e77, rel=0.01)
near(4 * math.pi * G * M**2 / (hbar * c), S, rel=1e-12)   # the closed form in the text is the same thing
```
