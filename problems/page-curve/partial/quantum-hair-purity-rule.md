# Quantum hair gives a purity rule, not a curve, and its stated correction size e^{−S} puts the turn-over at 0.72 of the lifetime and breaks the unitarity bound after the Page time

- kind: literature
- status: speculative
- by: codinhood

## Claim
Calmet & Hsu's quantum-hair papers [1, 2, 3] claim unitary evaporation of a four-dimensional, flat-space black hole with no bath, with the mechanism taken from the effective field theory of gravity. None of the three computes S_R(t).

1. **What they give.** [1] (Sec. 2) writes the final radiation state as a pure superposition built from emission amplitudes α(E, r) that depend on the hole's energy eigenstate. It does not compute α or any entropy, and contains no Page curve. [2] (Sec. 2) and [3] (Sec. 4) give a purity rule: Tr ρ² ≈ 1/d + Tr δρ², where δρ is d^{−1} times a non-sparse matrix with entries of size x, so Tr δρ² "can be as large as" x². They take x ∼ exp(−S) with S "of order the black hole entropy", and put the Page time where x² overtakes 1/d. [3]'s Fig. 1 (Sec. 4) is an illustration of the expected curve, not the output of a calculation (its caption says the Page curve "assumes unitary evolution").
2. **What the rule gives if x = e^{−S_BH} is read literally.** Use Page's inputs (`page-2013-target-curve.md`): ln d = β(S₀ − S_BH), β = 1.4847, S_BH = S₀(1 − t/τ)^{2/3}. The crossover x² = 1/d is at ln d = 2S_BH, so S_BH = β/(β + 2) S₀ = 0.426 S₀. That is t/τ = 0.722, with the Rényi-2 entropy peaking at 0.852 S₀. Page's numbers are 0.538 and 0.598 S₀. [2]'s other wording (Sec. 1), with wormholes winning when ln d exceeds the area A = 4S_BH in Planck units, gives t/τ = 0.859 and a peak of 1.083 S₀, more than the hole's initial entropy.
3. **The literal reading breaks unitarity.** For any pure state of hole plus radiation, Tr ρ_R² = Tr ρ_BH² ≥ 1/dim(H_BH) = e^{−S_BH}. That holds if the hole has e^{S_BH} states, which [3] (Sec. 6) assumes. With x = e^{−S_BH}, Tr ρ_R² = 1/d + e^{−2S_BH} falls below e^{−S_BH} for the whole time after Page's turn-over (0.538 < t/τ < 1). There S_2(R) ≈ 2S_BH > S_BH. So reproducing Page's curve requires x² ≈ e^{−S_BH}, that is x ∼ e^{−S_BH/2}. For a Haar-random pure state this is exact: the average purity is (d_R + d_B)/(d_R d_B + 1) ≈ 1/d_R + 1/d_B.

So the framework's own rule, as printed, does not give Page's curve. With x set to e^{−S_BH/2} it gives Page's curve by construction, which assumes the answer rather than deriving it. None of the three papers derives x from quantum hair. [3] (Sec. 6) says the hair corrections are suppressed by S^{−k} (perturbative) and exp(−S) (level spacing), and neither power is e^{−S/2}.

## Read in the source
- [1] Sec. 2, after Eq. evolution3: "The result is manifestly unitary". Sec. 2 also says the exp(−S) and S^{−k} sizes of the corrections, and cites Raju for exp(−S) being able to purify. No entropy is computed anywhere in [1]. Sec. 3 discusses Mathur's ln 2 − ε increment, not a curve.
- [2] Sec. 2 (Corrections to the Density Matrix): ρ ∼ d^{−1}δ_ij + δρ, leading purity d^{−1}, Tr δρ² up to x². Non-perturbative effects "are expected to have size of order" exp(−S) with S "of order the black hole entropy, but no method of calculating these effects was known". Then x ∼ exp(−S), and the x² term overtakes 1/d at "an intermediate time (i.e., the Page time)".
- [2] Sec. 1: the Gibbons–Hawking saddle dominates while log d is small compared to the area A, wormholes dominate when log d > A, and "The transition between dominance of the Gibbons-Hawking configuration and the wormhole configurations is expected to occur at the Page time".
- [3] Sec. 4 repeats [2] Sec. 2 nearly word for word. Its Fig. 1 caption ends "Wormhole calculations provide explicit examples for how this occurs." [3] Sec. 5 repeats the log d > A wording.
- [3] Sec. 6 (Macroscopic Entanglement from Quantum Hair): "Each distinct energy eigenstate of the compact source produces a different quantum state of its gravity field." It says there are ∼ exp S such eigenstates. The corrections are suppressed by S^{−k} and exp(−S), "from the perturbative suppression of quantum hair in the  Vilkovisky-DeWitt effective field theory calculation" and from level spacings. Emission amplitudes are assumed to depend on the internal state ("Under the assumption that Hawking radiation amplitudes, via quantum hair, depend on the internal black hole state"). They are not computed.

## Computed here
Script: crossovers at ln d = kS_BH for k = 1, 2, 4 with Page's β, and S₂ = −ln(e^{−ln d} + e^{−2S_BH}) along the curve against S_BH. Output: k = 1 gives S_BH/S₀ = 0.5975 at t/τ = 0.5381; k = 2 gives 0.4261 at 0.7219 (peak ln d = 0.8521 S₀); k = 4 gives 0.2707 at 0.8592 (peak 1.0828 S₀). At t/τ = 0.6, 0.7219, 0.8, 0.95, S₂/S₀ = 0.679, 0.851, 0.684, 0.271 against S_BH/S₀ = 0.543, 0.426, 0.342, 0.136. Haar check: Monte Carlo over 4000 random states at (d_R, d_B) = (8, 32), (16, 16), (4, 64) gives mean purity 0.15574, 0.12453, 0.26453 against (d_R + d_B)/(d_R d_B + 1) = 0.15564, 0.12451, 0.26459.

The bound in Claim 3 is derived here: Schmidt decomposition gives equal spectra for ρ_R and ρ_BH, and Cauchy–Schwarz gives Tr ρ² ≥ 1/rank.

```check
from math import exp, log
b = 1.4847                                   # Page's beta (page-2013-target-curve.md)
s = lambda k: b / (b + k)                    # S_BH/S0 where ln d = k S_BH
t = lambda k: 1 - s(k)**1.5                  # t/tau with S_BH = S0 (1 - t/tau)^(2/3)
near(s(1), 0.5975, rel=1e-3); near(t(1), 0.5381, rel=1e-3)
near(s(2), 0.4261, rel=1e-3); near(t(2), 0.7219, rel=1e-3); near(2 * s(2), 0.8521, rel=1e-3)
near(s(4), 0.2707, rel=1e-3); near(t(4), 0.8592, rel=1e-3); near(4 * s(4), 1.0828, rel=1e-3)
assert 4 * s(4) > 1                          # peak above the initial entropy
S0 = 1000.0
for tt in (0.55, 0.6, 0.7219, 0.8, 0.95, 0.99):
    S = S0 * (1 - tt)**(2 / 3); lnd = b * (S0 - S)
    m = max(-lnd, -2 * S)
    S2 = -(m + log(exp(-lnd - m) + exp(-2 * S - m)))
    assert S2 > S                            # purity below e^{-S_BH}: unitarity bound broken
tt = 0.5; S = S0 * (1 - tt)**(2 / 3); assert b * (S0 - S) < S   # before Page time: no violation
for dA, dB in ((8, 32), (16, 16), (4, 64)):
    near((dA + dB) / (dA * dB + 1), 1 / dA + 1 / dB, rel=0.01)
near(0.15574, (8 + 32) / (8 * 32 + 1), rel=2e-3)     # Monte Carlo mean (script), 4000 states
```

## What it assumes
- Page's inputs: the radiation's effective Hilbert-space dimension is ln d = β(S₀ − S_BH) (its coarse-grained entropy), β = 1.4847, and the hole's area shrinks as (1 − t/τ)^{2/3}. The rule in [2, 3] does not fix ln d; [4] makes the same choice, with the radiation's effective dimension exp S̃_rad (text before Eq. 13).
- That x ∼ exp(−S) means x = e^{−S_BH(t)}. The papers say "of order", so a factor in the exponent is not excluded by their words. Claim 2 shows that factor decides the Page time, so it cannot be left at "of order".
- That the hole has e^{S_BH} states ([3] Sec. 6) and that hole plus radiation is pure, which is the papers' own claim.
- Rényi-2 is used because the papers' rule is about purity. For a Haar-random state the Rényi-2 and von Neumann Page curves agree at leading order. This is argued, not computed here for the papers' state.

## What it leaves open
- Whether quantum hair, computed (α(E, r) in [1] Sec. 2), gives x ∼ e^{−S_BH/2} with non-sparse structure. Nothing opened computes it. Calmet et al.'s dust-ball hair calculation (cited in [3] Sec. 6 as showing the corrections influence Hawking amplitudes) was not opened.
- Argued, not derived: if the perturbative S^{−k} hair entered δρ with the non-sparse structure, x² ≫ 1/d after a few emissions, and the radiation would be nearly pure early, against Hawking's thermal early phase. So the perturbative hair must enter differently, and the papers do not say how.
- The problem's bar is not met: no S_R(t) is derived in this framework.

## Sources
1. Calmet & Hsu 2022, "Quantum Hair and Black Hole Information", arXiv:2112.05171 (PLB 827, 136995). **Opened** (arXiv TeX): Secs. 2–3.
2. Calmet & Hsu 2024, "Replica Wormholes and Quantum Hair", arXiv:2404.02331. **Opened** (arXiv TeX): abstract, Secs. 1–2.
3. Calmet & Hsu 2024, "Black Hole Information, Replica Wormholes, and Macroscopic Entanglement", arXiv:2412.07807. **Opened** (arXiv TeX): Secs. 4–6, Fig. 1.
4. Page 2013, arXiv:1301.4995, through `page-2013-target-curve.md` (β, the area law in time). **Not opened** in this run.
5. Calmet, Casadio, Hsu & Kuipers 2022, "Quantum Hair from Gravity", arXiv:2110.09386. **Not opened**.
