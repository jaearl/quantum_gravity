# The one horizon whose states are known in the metric's own variables: the throat mode of a near-extremal hole, as a test every framework here can be put to

- id: near-extremal-throat-mode
- kind: note
- status: speculative
- task: 3339 (opening, requirement 7)

## The idea
Requirement 7 asks what a black hole's states are in a theory's own variables. For one class of holes a published calculation answers part of that with nothing but the metric and the Maxwell field: Iliesiu and Turiaci compute the density of states of a nearly extremal charged hole from the path integral over the metric itself [1]. The states that matter at low energy are those of a single mode of the metric, the reparametrisation of time at the mouth of the hole's throat. The result has no free parameter beyond G and departs from Hawking's thermodynamics below a scale M_SL = M_Pl⁴/M₀³. The repository does not use it. This note states it as a rule, works out its numbers, and says what it demands of the four frameworks here: any of them in which the metric is integrated over must reproduce a term (3/2) ln T in the entropy, and none may give an extremal hole e^{S₀} degenerate states.

## Assumptions
1. Below the framework's own short scale the action is Einstein's with a Maxwell field, and the metric is integrated over. **Assumed** for each framework; not checked one by one.
2. The Euclidean path integral with fixed charge and temperature at infinity is a sum over states, Tr e^{−βH}. **Assumed**, as in [1]; requirement 8 objects to exactly this.
3. No supersymmetry near the horizon. With it the answer changes: the N = 2 version "indeed exhibits a gap" [1, Sec. 5.1].
4. The hole keeps its charge: "Charged particle emission from black holes with sufficiently large charge is exponentially suppressed" [3, abstract].

## Mathematical structure
**R1, the background (from [1, Eqs. 2.3, 2.6, 2.12]).** In flat space f(r) = 1 − 2GM/r + GQ²/(4πr²). At extremality f has a double zero at r₀, with r₀² = GQ²/4π, M₀ = r₀/G and S₀ = πr₀²/G. For r − r₀ ≪ r₀ the solution is AdS₂ × S², both of radius r₀. This is derived from the field equations, not put in.

**R2, the variables (from [1, Eqs. 2.37, 3.9]).** At temperature T ≪ 1/r₀, fixed charge and zero angular momentum, the partition function is

$$Z[\beta,Q]=e^{S_0-\beta M_0}\int\frac{\mathcal{D}\mu[F]}{SL(2,\mathbb{R})}\,\exp\Big(\Phi_b\int_0^\beta du\,\mathrm{Sch}(F,u)\Big),\qquad \Phi_b=\frac{1}{M_{SL}}=\frac{r_0^3}{G},$$

where F(u) is a reparametrisation of the time u on the boundary of the throat and Sch is the Schwarzian derivative. "For boundary conditions of fixed charge, the U(1) mode is effectively frozen ... leaving only the Schwarzian mode" [1, after Eq. 3.9]. Matter fields "can only produce temperature-independent shifts of S₀ and M₀" [1, Sec. 3.3].

**R3, the count (from [1, Eqs. 3.11 to 3.13, 3.27]).** The integral is done exactly:

$$Z=\Big(\frac{\Phi_b}{\beta}\Big)^{3/2}e^{S_0-\beta M_0+2\pi^2\Phi_b/\beta},\qquad \rho(E,Q)=e^{S_0}\sinh\!\Big[2\pi\sqrt{2\Phi_b\,(E-M_0)}\Big],$$

$$E=M_0+\frac{3}{2}T+\frac{2\pi^2T^2}{M_{SL}},\qquad S=S_0+\frac{4\pi^2T}{M_{SL}}+\frac32\ln\frac{eT}{M_{SL}} .$$

The prefactor "comes from the gravitational one-loop correction from the JT mode" [1, after Eq. 3.11]: it is the metric's, not matter's.

**R4, in the project's units (derived).** With G = 1/M_Pl², a hole of Z elementary charges has M₀ = Z√α M_Pl, S₀ = παZ² and

$$M_{SL}=\frac{M_{\rm Pl}^4}{M_0^3}=\frac{M_{\rm Pl}}{\alpha^{3/2}Z^3}.$$

| Hole | M_SL |
|---|---|
| Z = 1000 (M₀ = 85 M_Pl, S₀ = 2.3 × 10⁴) | 1.6 × 10⁻⁶ M_Pl = 2.0 × 10¹³ GeV |
| M₀ = M_Pl²/m_χ = 37 g, the lightest hole whose throat is wider than 1/m_χ in `quadratic-gravity-fakeon` (m_χ = 7.2 × 10¹² GeV) | m_χ³/M_Pl² = 2.5 GeV |
| M₀ = one solar mass | 1.6 × 10⁻⁹⁵ GeV = 1.9 × 10⁻⁸² K |

**R5, where it departs from Hawking's thermodynamics (derived from R3).** The term 3T/2 exceeds the semiclassical 2π²T²/M_SL below T = 3M_SL/4π² = 0.076 M_SL. The entropy falls below S₀ for T < 0.0655 M_SL and has no lower limit, so S₀ is not the logarithm of a ground-state degeneracy. Near extremality ρ ≈ 2π e^{S₀}√(2(E − M₀)/M_SL): a square-root edge, no gap, "a continuum of states" [1, abstract]. Against the semiclassical exponential ρ is lower by the factor 1 − e^{−2x}, x = 2π√(2(E − M₀)/M_SL): one half at E − M₀ = 1.5 × 10⁻³ M_SL.

```check
from math import pi, sqrt, log, exp, sinh
from mpmath import quad, mpf, inf, sinh as msinh, exp as mexp
# [1, Eq. 3.25] against [1, Eq. 3.10]: int_0^inf d(s^2) sinh(2 pi s) e^{-beta s^2 / 2 Phi}
#   = pi^{3/2} (2 Phi / beta)^{3/2} e^{2 pi^2 Phi / beta}
for Phi, beta in [(1.0, 3.0), (2.5, 40.0), (0.3, 1.7)]:
    lhs = quad(lambda s: 2 * s * msinh(2 * pi * s) * mexp(-beta * s * s / (2 * Phi)), [0, 5, 20, inf])
    rhs = pi ** 1.5 * (2 * Phi / beta) ** 1.5 * exp(2 * pi ** 2 * Phi / beta)
    assert abs(lhs / rhs - 1) < 1e-10
# [1, Eqs. 3.12, 3.13] from ln Z = 1.5 ln(Phi/beta) + S0 - beta M0 + 2 pi^2 Phi / beta (S0 = M0 = 0, Phi = 1)
lnZ = lambda b: 1.5 * log(1 / b) + 2 * pi ** 2 / b
b, h = 7.0, 1e-5
dlnZ = (lnZ(b + h) - lnZ(b - h)) / (2 * h)
assert abs(-dlnZ - (1.5 / b + 2 * pi ** 2 / b ** 2)) < 1e-8
assert abs(lnZ(b) - b * dlnZ - (4 * pi ** 2 / b + 1.5 * log(exp(1) / b))) < 1e-7
# R4
alpha, MPl, kg, K = 1 / 137.036, 1.2209e19, 1.78266e-27, 1.16045e13     # GeV, kg per GeV, K per GeV
Z = 1000; M0 = Z * sqrt(alpha)
assert abs(M0 - 85.4) < 0.05 and abs(pi * alpha * Z ** 2 / 2.29e4 - 1) < 0.01
MSL = 1 / M0 ** 3
assert abs(MSL - 1 / (alpha ** 1.5 * Z ** 3)) < 1e-18 and abs(MSL / 1.6e-6 - 1) < 0.01 and abs(MSL * MPl / 1.96e13 - 1) < 0.01
mchi = 7.2e12
assert abs(MPl ** 2 / mchi * kg * 1e3 / 36.9 - 1) < 0.01 and abs(mchi ** 3 / MPl ** 2 / 2.50 - 1) < 0.01
Msun = 1.98847e30 / kg
m = MPl ** 4 / Msun ** 3
assert abs(m / 1.6e-95 - 1) < 0.02 and abs(m * K / 1.86e-82 - 1) < 0.02
# R5
assert abs(3 / (4 * pi ** 2) - 0.076) < 5e-4
lo, hi = 1e-3, 1.0                                   # S - S0 = 4 pi^2 x + 1.5 (1 + ln x), x = T / M_SL
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if 4 * pi ** 2 * mid + 1.5 * (1 + log(mid)) < 0 else (lo, mid)
assert abs(lo - 0.0655) < 2e-4
x = log(2) / 2
assert abs(x ** 2 / (8 * pi ** 2) - 1.52e-3) < 1e-5 and abs(1 - exp(-2 * x) - 0.5) < 1e-12
e = 1e-6
assert abs(sinh(2 * pi * sqrt(2 * e)) / (2 * pi * sqrt(2 * e)) - 1) < 1e-4
```

## What it has been checked against
- `bh-entropy`, `hawking-temperature`: at T ≫ M_SL, R3 is the area law and Hawking's temperature expanded about extremality [1, Sec. 3.3]. Passed, by the source.
- The steps from the Schwarzian integral to ρ, E and S: redone in the check block.
- `proposals/horizon-states-induced`: its states are Fock states of matter and vector edge modes, and it says the metric's "edge states are not constructed here". R2 is such a mode of the metric, so near extremality that list is incomplete. Argued, not computed.
- Not checked: assumption 1 for each framework; rotation beyond an abstract [2]; any published criticism of [1], which I did not search for.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 7 | partly | R1: the background from the field equations. R2, R3: the variable and the density of states. Missing: the states one by one ("an ultraviolet completion of the gravitational theory is necessary" [1, Sec. 1]), the meaning of e^{S₀}, holes far from extremality |
| 8 | not met | the Euclidean path integral is imported (assumption 2) |

Open questions next to requirement 7 that it bears on: which states the entropy counts (near extremality: at low energy, one mode of the metric); whether a framework with no fundamental metric action, such as `zero-action-gravity`, has that mode. It closes neither for a Schwarzschild hole.

## How it differs from existing approaches
All of R1 to R3 is [1]; the same logarithm is found for Kerr, which "predicts a lifting of the ground state degeneracy for the extremal Kerr black hole" [2, abstract]. This note's own: R4, the numbers of R5, and the use as a test of the repository's frameworks. Searched: `proposals/README.md`, the Dead ends list and the repository for "Schwarzian", "near-extremal" and "JT"; only the string-theory survey cells mention near-extremal holes, for a different count. The dead proposal `log-neutral-spectrum` concerned the logarithm of the area, which [1, footnote 4] says "should not be confused" with this one.

## What it predicts
1. A cold charged hole has E − M₀ = 3T/2, not 2π²T²/M_SL, below 0.076 M_SL, and no state at E = M₀ with degeneracy e^{S₀}.
2. A framework whose metric does not fluctuate gives 0 in place of 3/2. That is a number on which frameworks can differ with no cutoff or new mass involved.
3. Semiclassical evaporation fails near extremality: it "gives completely wrong predictions for almost the entire evaporation history" of a large charged hole [3, abstract].
4. None of this is measurable: for a solar mass M_SL is 10⁻⁸² K.

## What would kill it
1. A framework's light modes changing the throat: a superpartner spectrum (assumption 3), or a mode lighter than 1/r₀ that mixes with F.
2. Effects outside the throat dominating at T near M_SL: "multi-black hole solutions or topology changes that involve the whole 4D space" [1, Sec. 5.2].
3. Charged matter with charge above its mass changing the count, which [1, Sec. 5.1] leaves open; [3] reports the emission rate "essentially unchanged".
4. Assumption 2 failing: ρ is continuous, so it is not literally a count, and a framework with discrete states must show its levels average to it.

## Derived, argued, assumed
Derived: R4, R5, the check block. From sources: R1 to R3. Argued: the bearing on `horizon-states-induced` and `zero-action-gravity`. Assumed: 1 to 4.

## Sources
1. Iliesiu & Turiaci 2021, "The statistical mechanics of near-extremal black holes", arXiv:2003.02860 (JHEP 05 (2021) 145). **Opened** (arXiv HTML, v3): abstract, Secs. 1, 2.1, 3.2, 3.3, 5.1, 5.2, Eqs. 2.3 to 2.6, 2.12, 2.33 to 2.37, 3.9 to 3.13, 3.25 to 3.27. Not read: Secs. 2.2 to 2.4, 4 and the appendix.
2. Kapec, Sheta, Strominger & Toldo 2023, "Logarithmic Corrections to Kerr Thermodynamics", arXiv:2310.00848. **Opened**: abstract only.
3. Brown, Iliesiu, Penington & Usatyuk 2024, "The evaporation of charged black holes", arXiv:2411.03447. **Opened**: abstract only.
4. In this repository: `synthesis/requirements.md`; `proposals/horizon-states-induced/proposal.md` (its requirements row and assumption 5 only); `proposals/README.md`; `proposals/fakeon-black-hole/proposal.md` (assumption 1, for m_χ).
