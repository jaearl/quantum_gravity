# The horizon-CFT Cardy count gives no logarithm per unit mass, whatever the central charge does

- kind: step
- status: speculative
- by: codinhood

## Claim
Carlip's horizon conformal field theory is a published microstate count that applies to a four-dimensional Schwarzschild hole and has had its logarithm worked out: a Virasoro algebra at the horizon, with states counted by the Cardy formula [1, Sec. 4; 2, Sec. "Counting States"]. The repository does not record it yet. [1, Eq. 4.4] gives the coefficient as −3/2 ln A, the loop-quantum-gravity number. This file shows four things:

1. **Per unit L₀ the coefficient is not fixed.** Carlip's Cardy prefactor [1, Eq. 4.3] gives (p − 3/2) ln A when the central charge grows as c ∝ A^p. That is −3/2 only under the assumption, made in [1, Sec. 4], that c does not depend on A. The algebra in [2] has c = 3A/2πG, so p = 1, and the same formula gives −½ ln A (my arithmetic; [1] says its earlier theories "do not satisfy this demand", Sec. 6).
2. **Per unit mass it is fixed, and it is zero.** Since cΔ is set by S₀ = A/4G, the Cardy prefactor times dΔ/dM does not depend on M. For any power law Δ ∝ A^q with q ≠ 0, the number of states per unit mass is exactly q √(2G) e^{4πGM²}. Computed here: S = S_BH + 0 · ln a + ln q + const, for every power-law choice of Carlip's periodicity β. This is Sen's conversion to states per unit mass [3, Sec. 1, footnote after Eq. 1.5] applied to the Cardy formula.
3. **Against the Euclidean value.** Sen's Euclidean predictions for pure gravity are C_local = 212/45 per ln a in the mixed ensemble (all angular momenta, fixed mass), 167/45 at fixed J₃ and 77/45 for singlets [3, Eqs. 1.1, 1.4, 1.5 with Eq. 1.2]. A Cardy count with one Virasoro algebra fixes L₀ and nothing about J. So the natural reading is the mixed ensemble, and the gap is the whole C_local, 212/45 ln a = 106/45 ln A. It is 167/45 ln a if the count is read at fixed J₃ and 77/45 ln a for singlets. No choice of c(A) closes the gap.
4. **Where the prefactor can be trusted.** From Carlip's own steepest-descent integral [1, Eqs. 2.5–2.8], the first neglected term is suppressed by exp[−2π(Δ₁ − Δ₀)√((Δ − c/24)/(c/24 − Δ₀))]. That is small only when Δ ≫ c. For c ∝ A^p, Δ/c ∝ A^{2−2p}, so the prefactor is controlled for large holes only when p < 1. In [2], p = 1 and Δ − c/24 = c/24 exactly, so the suppression is a fixed e^{−2π(Δ₁−Δ₀)}. The power-law prefactor, and with it the logarithm, is then not determined by c and Δ alone (argued here). Item 2 is unaffected for p < 1.

So whichever reading is taken, the horizon-CFT count misses the graviton-loop term C_local. In this it is like the loop-quantum-gravity counts: after Sen's conversion, their fixed-J₃ value is also 0 per ln a (`lqg-values-two-ensembles`).

## Read in the sources
- **The Cardy prefactor.** [1, Eq. 2.9]: ρ(Δ) ≈ (c/96Δ³)^{1/4} exp{2π√(cΔ/6)} "if $\Delta_0$ is small ($\Delta_0\ll c$) and $\Delta$ is large", from the saddle point of [1, Eqs. 2.6–2.8]. [1, Eq. 6.2] rewrites it as ln ρ = S₀ − (3/2) ln S₀ + ln c + const.
- **The horizon algebra.** [1, Eqs. 4.1–4.2]: c = (3A/2πG)(β/κ) and Δ = (A/16πG)(κ/β), "where $A$ is the horizon area (in any dimension), $\kappa$ is the surface gravity, and $\beta$ is an undetermined periodicity". [1, Eq. 4.3]: ρ ∼ (c/12)(A/8πG)^{−3/2} e^{A/4G}. [1, Eq. 4.4] gives −3/2 ln(A/4G) under the condition "If we can now choose $\beta$ to be such that $c$ is a universal constant".
- **Carlip's own caveat.** [1, Sec. 6]: the −3/2 appears "if the central charge $c$ is ``universal'' in the sense of being independent of the horizon area", and the horizon theories of his earlier papers "do not satisfy this demand". [1, Sec. 6] attributes the factor-of-two differences between models to the treatment of angular momentum and conserved charges.
- **The earlier algebra.** [2, Eqs. d10–d12 (TeX labels), Sec. "Counting States"]: c/12 = A/8πG, J[T₀] = A/8πG, and ρ(Δ) ∼ exp{2π√((c/6)(Δ − c/24))}, giving log ρ ∼ A/4G. So the effective eigenvalue is Δ − c/24 = A/16πG, which is [1, Eq. 4.2] at β = κ. [2, appendix "Does the Cardy Formula Apply?"] leaves Δ₀ and c_eff open: "the methods of this paper have nothing to say".
- **Sen's ensembles and conversion.** [3, Eq. 1.1]: S_mc = S_BH + ln a (C_local − ½(D−4) − ½(D−2)N_C − ½(D−4)n_V). [3, Eq. 1.4], the mixed ensemble that "counts the total number of states of all angular momentum in the mass range": C_local with no N_C term. [3, Eq. 1.5], singlets: −½(D−2)N_R. [3, Eq. 1.2]: C_local = 212/45 for pure gravity. Sen's footnote on the loop result converts states per unit area into states per unit mass.
- **What Sen says about Cardy counts.** [3] calls BTZ "The other case where microscopic results for non-extremal black holes are available" (citing [1]). There "the euclidean gravity prediction and the microscopic results agree trivially". In [3, Sec. 5], [1]'s BTZ value −3/2 ln a is traced to "a mixed ensemble in which the mass" is fixed and the angular momentum summed over. [3] does not discuss [1]'s horizon CFT for Schwarzschild.

## Computed here
**Item 1.** With S₀ = 2π√(cΔ/6) = A/4G held fixed, [1, Eq. 4.3] follows from Eq. 2.9 for any β (checked below at two values of β/κ). The prefactor goes as c · A^{−3/2}, so as A^{p − 3/2}: p = 0 gives −3/2 and p = 1 ([2]) gives −½.

**Item 2.** Write cΔ = 6(S₀/2π)². Then

ρ(Δ) dΔ = (c/96Δ³)^{1/4} e^{S₀} dΔ = (cΔ/96)^{1/4} e^{S₀} d ln Δ = √(S₀/8π) e^{S₀} d ln Δ.

For Schwarzschild, S₀ = 4πGM², so √(S₀/8π) = M√(G/2). If Δ ∝ A^q ∝ M^{2q}, then d ln Δ/dM = 2q/M. The states per unit mass are

ρ_M = q √(2G) e^{4πGM²},

with no power of M. In Sen's variable the logarithm per unit mass is 0 · ln a, for every q ≠ 0, i.e. every power-law choice of β. (q = 2 − p; for q = 0, Δ does not move with M and the count does not resolve mass.) The block checks this numerically at three masses and three values of q.

**Item 3.** In D = 4 with n_V = 0, N_C = 1 and N_R = 3, Sen's three ensembles give C_local, C_local − 1 and C_local − 3: 212/45, 167/45 and 77/45 per ln a for pure gravity. The gap to 0 is the same numbers. Per ln A (A ∝ a²) the mixed-ensemble gap is 106/45 = 2.36.

**Item 4.** In [1, Eq. 2.6] the exponent is 2πi[(c/24 − Δ)τ + (c/24 − Δ₀)/τ]. Its saddle is at τ₀ = i√((c/24 − Δ₀)/(Δ − c/24)), so −1/τ₀ = i√((Δ − c/24)/(c/24 − Δ₀)). The first excited term of Z̃(−1/τ) [1, Eq. 2.5] is then exp[−2π(Δ₁ − Δ₀)√((Δ − c/24)/(c/24 − Δ₀))] relative to the first. With [2]'s values (Δ₀ = 0 assumed) the square root is exactly 1. In general Δ/c ∝ A^{2−2p}.

```check
import math
from fractions import Fraction as F
G = 1.0
def cardy_pref(c, D): return (c / (96 * D**3))**0.25
# item 1: Carlip Eq. 4.3 from Eq. 2.9 with Eqs. 4.1-4.2, for two values of beta/kappa and two areas
for A in (1.0e3, 4.0e5):
    for x in (1.0, 7.3):
        c = 3 * A / (2 * math.pi * G) * x; D = A / (16 * math.pi * G) / x
        near(2 * math.pi * math.sqrt(c * D / 6), A / (4 * G), rel=1e-12)
        near(cardy_pref(c, D), (c / 12) * (A / (8 * math.pi * G))**-1.5, rel=1e-12)
# exponent of A in the prefactor per unit Delta: p - 3/2
def slope_perDelta(p):
    def pref(A):
        c = A**p; D = 6 * (A / (8 * math.pi * G))**2 / c   # 2 pi sqrt(c D / 6) = A / 4G
        return cardy_pref(c, D)
    return math.log(pref(2e6) / pref(1e6)) / math.log(2)
near(slope_perDelta(0), -1.5, rel=1e-9); near(slope_perDelta(1), -0.5, rel=1e-9); near(slope_perDelta(0.5), -1.0, rel=1e-9)
# Carlip 1999: c/12 = A/8piG, J[T0] = A/8piG, effective Delta = J - c/24 = A/16piG; beta = kappa in 2000 Eq. 4.1-4.2
A = 5.0e4; c99 = 12 * A / (8 * math.pi * G); Deff = A / (8 * math.pi * G) - c99 / 24
near(Deff, A / (16 * math.pi * G), rel=1e-12); near(c99, 3 * A / (2 * math.pi * G), rel=1e-12)
near(2 * math.pi * math.sqrt(c99 / 6 * Deff), A / (4 * G), rel=1e-12); near(Deff / c99, 1 / 24, rel=1e-12)
# item 2: states per unit mass = rho(Delta) dDelta/dM / e^{S0} = q sqrt(2G), independent of M
def per_mass(M, q, k=0.37):
    A = 16 * math.pi * G**2 * M**2; S0 = A / (4 * G)
    D = k * A**q; c = 6 * (S0 / (2 * math.pi))**2 / D
    dDdM = q * D * 2 / M
    return cardy_pref(c, D) * dDdM
for q in (2.0, 1.0, 0.5):
    for M in (3.0, 30.0, 3000.0):
        near(per_mass(M, q), q * math.sqrt(2 * G), rel=1e-9)
near(math.sqrt(16 * math.pi * 7.0**2 / 4 / (8 * math.pi)), 7.0 * math.sqrt(0.5), rel=1e-12)   # sqrt(S0/8pi) = M sqrt(G/2)
# item 3: Sen D = 4, n_V = 0: mixed C, mc C - (D-2)/2 N_C, singlet C - (D-2)/2 N_R
Cloc = F(424, 90); assert Cloc == F(212, 45)
Dd = 4; NC = (Dd - 1) // 2; NR = (Dd - 1) * (Dd - 2) // 2
mixed, mc, singlet = Cloc, Cloc - F(Dd - 2, 2) * NC, Cloc - F(Dd - 2, 2) * NR
assert (mixed, mc, singlet) == (F(212, 45), F(167, 45), F(77, 45))
cardy_per_mass = 0
assert mixed - cardy_per_mass == F(212, 45) and mixed / 2 == F(106, 45)
near(float(F(106, 45)), 2.356, rel=1e-3)
assert min(mixed, mc, singlet) > 0     # every Euclidean ensemble value is positive; the count gives 0
# item 4: saddle of 2 pi i [(c/24 - D) tau + (c/24 - D0)/tau]; suppression argument sqrt((D - c/24)/(c/24 - D0))
c, D0 = c99, 0.0; Dfull = Deff + c / 24
tau0 = 1j * math.sqrt((c / 24 - D0) / (Dfull - c / 24))
f = lambda t: (c / 24 - Dfull) * t + (c / 24 - D0) / t
h = 1e-6 * abs(tau0); near(abs((f(tau0 + h) - f(tau0 - h)) / (2 * h)) + 1, 1, rel=1e-6)
near((-1 / tau0).imag, math.sqrt((Dfull - c / 24) / (c / 24 - D0)), rel=1e-12)
near((-1 / tau0).imag, 1.0, rel=1e-12)
# Delta/c scales as A^(2 - 2p)
for p in (0.0, 1.0, 1.5):
    r = lambda A: (6 * (A / (8 * math.pi))**2 / A**p) / A**p
    near(math.log(r(2e6) / r(1e6)) / math.log(2), 2 - 2 * p, rel=1e-9) if p != 1.0 else near(r(2e6) / r(1e6), 1.0, rel=1e-12)
```

## What it assumes
- [1]'s horizon algebra itself (Eqs. 4.1–4.2) and the applicability of the Cardy formula to one Virasoro algebra with no known CFT behind it. [2]'s appendix argues for the latter. A published comment disputes the choice of generator in Carlip's construction (Park & Ho, hep-th/9910158, found by web search and not opened).
- Δ₀ = 0, or at least Δ₀ ≪ c, as [1, Eq. 2.9] assumes and [2] leaves open.
- Item 2 takes Δ to be a power of A (any power except 0). A Δ(A) with extra logarithms would add ln ln terms, not handled here.
- Item 3's ensemble reading. Nothing in [1] or [2] fixes J, which is why I read the count as Sen's mixed ensemble. That reading is mine. [1, Sec. 6] itself says the treatment of angular momentum is ambiguous.
- Sen's change of interval (+ the Jacobian dΔ/dM) is applied exactly as [3] applies it to the loop counts.

## What it leaves open
- The bar: this is not a new count. It shows that the one horizon count with a worked logarithm cannot match the Euclidean value in any ensemble, for any power-law c(A). To match, a quantum correction δc of the kind in [1, App. B] would have to supply a power of A. [1, App. B] gives no reason to expect it to be universal.
- Whether the Cardy prefactor means anything at p = 1, [2]'s own algebra. Item 4 says it is not controlled there.
- Solodukhin's Liouville version of the horizon CFT ([1] cites it as "a similar result") and later horizon-symmetry counts are not opened here.
- A Cardy count with two Virasoro algebras ([1, Eq. 6.3]) for Schwarzschild. In [1] that form appears only for BTZ and charged string-theory holes.

## Sources
1. Carlip 2000, "Logarithmic Corrections to Black Hole Entropy from the Cardy Formula", Class. Quant. Grav. 17, 4175, arXiv:gr-qc/0005017. **Opened** (TeX e-print): Secs. 2, 4 and 6 in full (Eqs. 2.5–2.9, 4.1–4.4, 6.2–6.3), Sec. 3, Apps. A–B skimmed. Equation numbers are from my count of the TeX (TeX labels b5–b9, d1–d4, f2–f3).
2. Carlip 1999, "Entropy from Conformal Field Theory at Killing Horizons", Class. Quant. Grav. 16, 3327, arXiv:gr-qc/9906126. **Opened** (TeX e-print): Sec. "Counting States" (labels d6–d13) and the appendix "Does the Cardy Formula Apply?".
3. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (TeX e-print): Sec. 1 (Eqs. 1.1, 1.2, 1.4, 1.5, TeX labels eg7int, eclocfinint, emixedres, esinglet, and the footnote on the loop result), Sec. 5 (BTZ, the paragraph on [1]).
4. `problems/log-correction/partial/lqg-values-two-ensembles.md` (this folder), for the loop values per unit mass.
5. Park & Ho 1999, "Comments on 'Black Hole Entropy from Conformal Field Theory in Any Dimension'", arXiv:hep-th/9910158. **Not opened** (search result only).
