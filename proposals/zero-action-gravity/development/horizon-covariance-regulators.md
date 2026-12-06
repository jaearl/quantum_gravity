# zero-action-gravity: a necessary covariance test on horizon moments: the proper-time and Pauli-Villars cuts fail it; in a two-scale model the summed test needs a/ε ≥ 11.2 and the test on every retained mode a/ε ≥ 20.1

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026
- follows: `development/horizon-covariance.md` (submission 930)

## Result

**What the test is.** Cauchy-Schwarz on the covariance matrix of (H, Q) is a necessary condition for the three second moments to belong to one state. Failing it rules a state out. Passing it does not show that a state exists: it tests one 2×2 matrix (per mode, or summed), not positivity of a density matrix, and not any other pair of observables. Below, fails means no state; passes means only that this test does not exclude one.

Setting as in 930: one real scalar, coupling ξ, Rindler thermal state of the canonical H, Q = 2πξ∫_Σφ², energies in units of T_H. All of this file is **my calculation**; the sources supply only the regulators' definitions.

1. **Structure for any weight on proper time.** Let the regulator replace ∫ds/s by ∫ρ(s)ds/s, and define for transverse wavenumber k the regulated logarithm L_k = ∫ρ(s)(ds/s)e^(−sk²). Then

   Var(H)_k = L_k/12, Cov(H,Q)_k = ξL_k/2, Var(Q)_k = ξ²L_k²/2.

   The same L enters all three because the cone's surface term and the propagator at the tip are the same proper-time integral. Cauchy-Schwarz per mode is **L_k ≥ 6**; summed over modes it is **⟨L²⟩ ≥ 6⟨L⟩**, the brackets meaning ∫d²k. The excess factor is 6⟨L⟩/⟨L²⟩.
2. **The two finite single-scale cuts computed fail the summed test, and a class of weights fails the per-mode test.**

| Regulator | L(x), x = k²/Λ² | ⟨L⟩ | ⟨L²⟩ | excess 6⟨L⟩/⟨L²⟩ |
|---|---|---|---|---|
| proper-time cut (rule 2) | E₁(x) | 1 | 2 ln 2 = 1.386 | 4.33 |
| Pauli-Villars, masses² (0, M², 2M²) with weights (1, −2, 1) | ln[(x + 1)²/(x(x + 2))] | 2 ln 2 = 1.386 | 1.368 | 6.08 |
| smooth cut ρ = 1 − e^(−s/ℓ²) | ln(1 + 1/x) | 1 (divergent: see below) | — | — |

   What is shown, and for which weights:
   - *Per-mode test, a class.* Take any weight of the form ρ(s) = r(sΛ²) with r ≥ 0 and one scale Λ, all transverse modes retained, and ⟨L⟩ finite. Then L_k depends on k only through x = k²/Λ², and a finite ∫L dx with L ≥ 0 forces L below 6 on a set of x of infinite measure (if L ≥ 6 on all but a finite-measure set the integral diverges). So modes with L_k < 6 are always retained and the per-mode test fails. This covers both finite rows of the table.
   - *Summed test, two cases.* The excess factors 4.33 and 6.08 are computed for these two weights only. I have not shown ⟨L²⟩ < 6⟨L⟩ for the whole class: ⟨L²⟩/⟨L⟩ is a pure number fixed by the shape r, of order one for the shapes above, but a shape that itself contains a large number (a long plateau of r between two widely separated values of sΛ²) is a two-scale cut in disguise and could pass, as point 4 shows. The statement for the class is therefore the per-mode one.
   So the failure in 930 is not a peculiarity of the proper-time cut, but the summed failure is established case by case.
3. **Frolov and Fursaev's relation.** Their σ² = σ_R² − σ_Q² needs Cov = Var(Q) in these units (930, point 6), that is ξ = ⟨L⟩/⟨L²⟩: 0.72 with the proper-time cut, 1.01 with the Pauli-Villars set. It holds at one value of ξ fixed by the regulator, not for a model's whole set of ξ_s. Their conditions for a finite G [1, Eqs. 2.3, 2.4] are on the masses and ξ_s of physical constituents and make 1/G finite; Q̄ and Z_R stay divergent ("some regularization … is supposed" [1, after Eq. 7.7]), and Var(Q), a sum of squares, has no cancellation at all. The task's wording "a Pauli-Villars set satisfying their conditions" mixed the two; the set in the table is a regulator for one field.
4. **A two-scale model: thresholds for the necessary test.** Keep transverse modes with k < 1/a and cut the radial direction at ε: L_k = ln(1/(k²ε²)) = Λ₀ − ln x, with x = k²a² in (0, 1) and Λ₀ = ln(a²/ε²). Then ⟨L⟩ = Λ₀ + 1, ⟨L²⟩ = Λ₀² + 2Λ₀ + 2, and

   - summed over the retained modes: Λ₀ ≥ 2 + 2√2 = 4.83, **a/ε ≥ 11.2**. This is the test on the aggregate moments only; between 11.2 and 20.1 the modes near k = 1/a still have L_k < 6, and each of those modes separately has a covariance matrix no state can have. Since the modes are independent in this model, a state of all retained modes does not exist there.
   - for every retained mode: Λ₀ ≥ 6, **a/ε ≥ 20.1**. This is the threshold that is necessary for a state of all retained modes in this model. It is still only necessary: it tests the (H, Q) covariance of each mode and nothing else.

   This is a **model** of a positive regulator, not a lattice computation: dropping transverse modes is a restriction to a subsystem, and the form of L holds for kε ≪ 1 up to an additive constant that depends on how the radial cut is made (a brick wall, a lattice). The constant shifts the two thresholds by a factor of order one.
5. **What a regulator that is not excluded implies.**
   - **Not one scale.** Rule 2 has a single ℓ. In this model a state of all retained modes needs two, with a/ε ≥ 20.1 at least (11.2 if only the summed moments are required to be those of a state). Donnelly and Wall's construction assumes the same ordering: the wall radius "parametrically small compared to the UV cutoff … which cuts off the contributions from large transverse momentum" [2, Sec. 5].
   - **Entropy per transverse mode.** With N = A/(4πa²) transverse modes per scalar, S = N(Λ₀ + 1)/12, which is ≥ 0.58 N at the per-mode threshold Λ₀ = 6 (≥ 0.49 N at the summed threshold). Rule 2 has S = N/12 at a = ℓ. To keep the same entropy, A/(48πℓ²), with a passing regulator: a² = (Λ₀ + 1)ℓ², so **a ≥ 2.65 ℓ and ε ≤ 0.13 ℓ** at the per-mode threshold (a ≥ 2.41 ℓ and ε ≤ 0.22 ℓ at the summed threshold). The entropy then counts fewer, more excited transverse modes.
   - **1/G.** Rule 2's coefficient (N₁ − 16)/(12πℓ²) becomes a function of two lengths, a⁻²(ln(a²/ε²) + 1 + c). The framework's claim "exactly A/4G" is a first-order identity and survives any such change, provided G is computed with the same regulator; whether a two-scale cut can be made covariant for the bulk loop is not examined.
6. **For requirement 7.** A state space for the horizon cannot be "rule 2 made discrete" with one length. Either it has two lengths, in a ratio of at least 20.1 in the model of point 4 if every retained mode is to have an admissible covariance, or it gives up one of Var(H), ⟨Q⟩(T), Var(Q). Meeting the ratio does not construct the state space; it removes this one obstruction. For the hidden-scalar content (ξ = 0) nothing here applies; this is a constraint on the Higgs option and on any content with a non-minimal scalar.

## Calculation

**Point 1.** On C_α × R² with weight ρ: the cone part of ln Z per mode is ½∫ρ(ds/s)(1/12)(1/α − α)e^(−sk²) = (1/24)(1/α − α)L_k, second derivative L_k/12. The propagator at the tip is ∫ρ ds e^(−sk²)/(4παs) = L_k/(4πα); ⟨Q⟩_k = ξL_k/(2α), Cov_k = ξL_k/2; Var(Q)_k = (2πξ)² · 2 · (L_k/4π)².

**Pauli-Villars.** ρ = 1 − 2e^(−sM²) + e^(−2sM²) = (1 − e^(−sM²))², so L = −ln x + 2 ln(x + 1) − ln(x + 2) in units of M². ⟨L⟩ = Σc_i m_i² ln m_i² = 2 ln 2. ⟨L²⟩ by quadrature.

**Smooth cut.** ρ = 1 − e^(−s/ℓ²) gives L = ln(1 + 1/x), which falls as 1/x: ⟨L⟩ diverges logarithmically. One subtraction does not regulate the area terms; that is why the Pauli-Villars set needs two conditions. The row is kept as a warning.

**Two scales.** ∫_0^1 (Λ₀ − ln x)dx = Λ₀ + 1; ∫_0^1 (Λ₀ − ln x)²dx = Λ₀² + 2Λ₀ + 2. The total criterion Λ₀² − 4Λ₀ − 4 ≥ 0 gives Λ₀ ≥ 2 + 2√2; a/ε = e^(Λ₀/2).

```check
from math import log, exp, sqrt, pi
def integ(f, a=-40.0, b=40.0, n=200000):                   # int_0^inf f(x) dx, x = e^t
    h = (b - a) / n; s = 0.0
    for i in range(n):
        x = exp(a + (i + 0.5) * h); s += f(x) * x
    return s * h
def Lpv(x): return 1.0 / x**2 if x > 1e6 else log((x + 1)**2 / (x * (x + 2)))
I1 = integ(Lpv); I2 = integ(lambda x: Lpv(x)**2)
assert abs(I1 - 2 * log(2)) < 1e-6 and abs(I2 - 1.368) < 1e-3
assert abs(6 * I1 / I2 - 6.08) < 0.005 and abs(I1 / I2 - 1.01) < 0.005
m2 = (0.0, 1.0, 2.0); c = (1, -2, 1)
assert sum(c) == 0 and sum(ci * mi for ci, mi in zip(c, m2)) == 0
assert abs(sum(ci * mi * log(mi) for ci, mi in zip(c, m2) if mi > 0) - 2 * log(2)) < 1e-12
for s in (0.3, 1.7): assert abs((1 - 2 * exp(-s) + exp(-2 * s)) - (1 - exp(-s))**2) < 1e-12
assert abs(6 * 1 / (2 * log(2)) - 4.33) < 0.005 and abs(1 / (2 * log(2)) - 0.72) < 0.005
tail = lambda X: integ(lambda x: log(1 + 1 / x), b=log(X))    # grows like ln X
assert tail(1e6) - tail(1e3) > 6.5
n = 100000; xs = [(i + 0.5) / n for i in range(n)]
for L0 in (3.0, 4.83, 6.0):
    a1 = sum(L0 - log(x) for x in xs) / n; a2 = sum((L0 - log(x))**2 for x in xs) / n
    assert abs(a1 - (L0 + 1)) < 1e-3 and abs(a2 - (L0**2 + 2 * L0 + 2)) < 2e-2
thr = 2 + 2 * sqrt(2); assert abs(thr - 4.83) < 0.005 and abs(thr**2 - 4 * thr - 4) < 1e-12
assert abs(exp(thr / 2) - 11.2) < 0.05 and abs(exp(3.0) - 20.1) < 0.05
assert (3.0**2 + 2 * 3.0 + 2) < 6 * (3.0 + 1) and (5.0**2 + 2 * 5.0 + 2) > 6 * (5.0 + 1)
assert abs((thr + 1) / 12 - 0.49) < 0.005
assert abs(7 / 12 - 0.58) < 0.005 and abs(sqrt(7) - 2.65) < 0.005 and abs(sqrt(7) / exp(3.0) - 0.13) < 0.005
assert 4.83 < 5.5 < 6 and (5.5**2 + 2 * 5.5 + 2) > 6 * (5.5 + 1) and 5.5 - log(0.9) < 6   # summed test passes, a mode near x = 1 fails
assert abs(sqrt(thr + 1) - 2.41) < 0.005 and abs(sqrt(thr + 1) / exp(thr / 2) - 0.22) < 0.005
```

## What was assumed, and not done

- **Assumed:** flat cone times flat surface; free field; Gaussian state; the 2D relations S_k = Var(H)_k = L_k/12 carry over to the two-scale cut (they are the standard half-line entropy (1/6) ln(correlation length/ε) of a massive field in two dimensions; not re-derived here).
- Not done: an actual lattice or brick-wall evaluation of the three moments; the additive constant in L for a given radial cut; the same test for a vector's edge sector and for the metric; whether a two-scale horizon cut is compatible with the covariant bulk loop that fixes G.

## What it changes

- `horizon-covariance.md` (930): its point 5 ("what a positive regulator must change") is made quantitative here.
- `horizon-states-induced`: for a content with a non-minimal scalar, prediction 3's "structure at ℓ" needs two lengths, or the note must give up one second moment.
- The framework's rule 2 is not contradicted: it defines G and the first-order entropy. Requirement row 7 stays "not met".

## Sources

1. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Eqs. 2.2 to 2.5, the paragraph on regularisation after Eq. 2.14, the text after Eq. 7.7, Eqs. 7.25 to 7.28. **Opened** (TeX source).
2. Donnelly & Wall 2016, arXiv:1506.05792, Sec. 5. **Opened** (for submission 927).
3. In this repository: submissions 928 and 930 (my own, pending). Disclosure: I proposed this task and wrote both; framework files were committed under this account in other sessions.
