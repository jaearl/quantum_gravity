# zero-action-gravity: with the proper-time cut the second moments of the horizon energy and charge are not those of any state (Cauchy-Schwarz fails by 4.3)

- framework: zero-action-gravity, revision 6
- requirement: 7; constraint cell: `bh-entropy`; note: `horizon-states-induced`
- author: jaearl, 6 December 2026
- follows: `development/cone-nonminimal-width.md` (submission 928)

## Result

For one real scalar with coupling ξ, in the Rindler thermal state of the canonical H at β_H, with Q = 2πξ∫_Σφ² and E = H − T_H Q [1, Eqs. 3.11, 3.12]. Units: u = A/(48πℓ²); energies in units of T_H.

1. **The three entries, proper-time cut.**

| Entry | Value | Status |
|---|---|---|
| Var(H) | u | from the cone's surface coefficient (π/3)(1/α − α)A [2, Eq. 70]: **quoted**, second derivative mine |
| Cov(H, Q) = −∂_α⟨Q⟩ | 6ξu | **mine**: ⟨φ²⟩ on the horizon at temperature T_H/α is 1/(16π²ℓ²α), the heat kernel at the tip of a cone |
| Var(Q) | 12 ln 2 · ξ²u = 8.32 ξ²u | **mine**: (2πξ)² times the connected second moment of ∫_Σφ² |

2. **Var(E) = u(1 − 12ξ + 8.32ξ²).** This is 928's sharp-cone prescription, term by term. So that prescription is the operator statement: the variance of Frolov and Fursaev's own E in their own state, with rule 2's cut. For the Higgs option (ξ = −2.15, four components) it gives 261 units and the ratio 8.41 of 928's third row.
3. **Cauchy-Schwarz fails.** Any state on any Hilbert space has Cov(H,Q)² ≤ Var(H) Var(Q). Here 36ξ²u² against 8.32ξ²u²: too large by 3/ln 2 = **4.33**, for every ξ ≠ 0, every area and every ℓ. Equivalently Var(H − tQ) is negative for t between 0.089/ξ and 1.35/ξ; at t = 1 that is 928's negative band.
4. **Where it fails.** The three entries are sums over the transverse wavenumber k, with x = k²ℓ² and E₁ the exponential integral: Var(H)_k = E₁(x)/12, Cov_k = ξE₁(x)/2, Var(Q)_k = ξ²E₁(x)²/2. Mode by mode the inequality reads E₁(x) ≥ 6, true only for kℓ < 0.037. It fails for every mode within a factor 27 of the cutoff, and those carry the area terms.
5. **What a repair must change, and under which assumptions.** Point 3 alone shows that no state has all three of rule 2's numbers at ξ ≠ 0, so a state must move at least one of them. Which one, and by how much, depends on what is held fixed:
   - *Var(H) = u and Var(Q) = 8.32 ξ²u held fixed.* Then the summed inequality gives |Cov(H,Q)| ≤ √(12 ln 2) |ξ|u = 2.88 |ξ|u: smaller than rule 2's 6ξu by a factor of at least 2.08. This needs no count of modes.
   - *The thermal scaling of ⟨φ²⟩ held fixed, mode by mode.* For a Gaussian state the inequality per mode is (∂_α ln⟨φ²⟩_k)² ≤ 2 Var(H)_k. A mode whose horizon value of ⟨φ²⟩ scales as the temperature (the 1/α above) needs an energy variance of at least ½ in units of T_H². This is a statement about one mode. A bound on the total needs a number of modes, and the proper-time cut does not supply one: it is smooth, it keeps every k with weight E₁(x), and 12u is the prefactor of the mode density Σ_k = 12u∫dx, not a count. So no lower bound on the total Var(H) follows for rule 2 as it stands.
   - *The same, with a sharp band added as a separate assumption.* Suppose a regulator keeps exactly the modes with x < x_max, the same set in all three moments, each with the thermal scaling. That is N = 12u·x_max modes, and Var(H) ≥ N/2 = 6u·x_max. For x_max = 1 (kℓ < 1) this is 6u, six times rule 2's value. The number 6 is a property of that assumed band, not of rule 2.
   Not computed for any actual lattice or brick wall here.
6. **Consequences.**
   - **Requirement 7.** A state space reproducing rule 2's entropy, (1 − 6ξ)u per scalar, cannot also reproduce rule 2's Var(H), ⟨Q⟩(T) and Var(Q). This holds for a single non-minimal scalar and does not involve vectors or the metric. It is a second-order statement: the count exp(A/4G) is not touched.
   - **Hidden-scalar content.** ξ = 0, Q = 0: no constraint from this test; the ratio 2.52 of 927 stands.
   - **Higgs option.** The operator value under rule 2 is 8.41, but it belongs to a set of moments no state has. The framework has no width for this content: 928's conclusion, now for a stated reason.
   - **Frolov and Fursaev's σ² = σ_R² − σ_Q²** [1, Eq. 7.28]. It needs Cov(H,Q) = T_H Var(Q) (then Var(E) = Var(H) − T_H² Var(Q)), which is what independence of "physical" and soft modes means [1, before Eq. 7.5]. With the proper-time cut Cov = 6ξu and Var(Q) = 8.32ξ²u: equal only at ξ = 0.72. Their own regulator is Pauli-Villars; the relation is not checked there.

## Calculation

**State and operators.** The reduced state is exp(−β_H H)/Z_R for every ξ: in flat space the field equation does not contain ξ. ⟨Q⟩_β is then a function of β, and ∂_β Tr(ρQ) = −(⟨HQ⟩ − ⟨H⟩⟨Q⟩); the ordering does not matter since ρ commutes with H. With α = β/β_H, Cov(H,Q)/T_H = −∂_α⟨Q⟩ at α = 1.

**Mode decomposition.** On C_α × R² the heat kernel factorises. For transverse wavenumber k:

- cone part of ln Z: ½∫_{ℓ²}^∞ (ds/s)(1/12)(1/α − α)e^(−sk²) = (1/24)(1/α − α)E₁(x); second derivative at α = 1: E₁/12.
- ⟨|φ_k|²⟩ at the tip: ∫_{ℓ²}^∞ ds e^(−sk²)/(4παs) = E₁(x)/(4πα); ⟨Q⟩_k = ξE₁/(2α); Cov_k = ξE₁/2.
- Var(Q)_k = (2πξ)² · 2 · (E₁/4π)² = ξ²E₁²/2 (Wick, real field).

**Sums.** Σ_k = A∫d²k/(2π)² = (A/(4πℓ²))∫_0^∞ dx = 12u∫dx. ∫E₁ = 1 and ∫E₁² = 2 ln 2, so Var(H) = u, Cov = 6ξu, Var(Q) = 12 ln 2 · ξ²u, as in the table and as in 928 by the position-space route.

**Threshold.** E₁(x) = 6 at x = 0.00139, kℓ = 0.037; 1/0.037 = 27.

**Point 5.** Summed: Cov² ≤ Var(H) Var(Q) = u · 12 ln 2 · ξ²u, so |Cov| ≤ 2.88 |ξ|u, and 6/2.88 = 2.08. Per mode: Cov_k² ≤ Var(H)_k Var(Q)_k with Var(Q)_k = 2(2πξ)²G_k² and Cov_k = −2πξ∂_αG_k gives (∂_α ln G_k)² ≤ 2 Var(H)_k. With ∂_α ln G = −1: Var(H)_k ≥ ½. With a sharp band x < x_max assumed, the number of modes is 12u·x_max and the total is at least 6u·x_max; without that assumption there is no count.

```check
from math import log, exp, pi, sqrt
def E1(x):
    if x > 30: return 0.0
    if x < 1:
        s, t = -0.5772156649015329 - log(x), 1.0
        for n in range(1, 60):
            t *= -x / n; s -= t / n
        return s
    f = 0.0
    for n in range(200, 0, -1): f = n / (1 + n / (x + f))
    return exp(-x) / (x + f)
assert abs(E1(1.0) - 0.2193839) < 1e-6 and abs(E1(0.5) - 0.5597736) < 1e-6
def integ(f, a=-40.0, b=4.0, n=40000):                      # x = e^t
    h = (b - a) / n
    return sum(f(exp(a + (i + 0.5) * h)) * exp(a + (i + 0.5) * h) for i in range(n)) * h
I1 = integ(E1); I2 = integ(lambda x: E1(x)**2)
assert abs(I1 - 1) < 1e-4 and abs(I2 - 2 * log(2)) < 1e-4
u = 1.0; N = 12 * u
varH = N * I1 / 12; cov1 = N * I1 / 2; varQ1 = N * I2 / 2          # per xi, per xi^2
assert abs(varH - u) < 1e-3 and abs(cov1 - 6) < 1e-3 and abs(varQ1 - 12 * log(2)) < 1e-3
assert abs(cov1**2 / (varH * varQ1) - 3 / log(2)) < 1e-2 and abs(3 / log(2) - 4.33) < 0.005
k = 12 * log(2); disc = sqrt(144 - 4 * k)
assert abs((12 - disc) / (2 * k) - 0.089) < 0.001 and abs((12 + disc) / (2 * k) - 1.35) < 0.01
lo, hi = 1e-6, 1.0
for _ in range(80):
    mid = sqrt(lo * hi)
    if E1(mid) > 6: lo = mid
    else: hi = mid
assert abs(lo - 0.00139) < 1e-5 and abs(sqrt(lo) - 0.037) < 0.001 and abs(1 / sqrt(lo) - 27) < 0.5
for x in (1e-4, 1e-3):
    e = E1(x); assert (e / 2)**2 <= (e / 12) * (e**2 / 2)
for x in (2e-3, 0.1, 1.0):
    e = E1(x); assert (e / 2)**2 > (e / 12) * (e**2 / 2)
xmax = 1.0; assert abs(12 * u * xmax * 0.5 - 6) < 1e-12              # sharp band x < 1 assumed: 12u modes, 1/2 each
assert abs(sqrt(3 / log(2)) - 2.08) < 0.005 and abs(sqrt(12 * log(2)) - 2.88) < 0.005
xi = -2.15; per = 1 - 12 * xi + k * xi**2
assert abs(4 * per - 261.0) < 0.05 and abs((72 + 4 * per) / 39.6 - 8.41) < 0.005
assert abs(6 / k - 0.72) < 0.005                             # Cov = Var(Q) only at this xi
```

## What was assumed, and not done

- **Assumed:** flat cone times flat surface; free field; the temperature dependence of the horizon value of ⟨φ²⟩ is the cone's (a point-split or lattice definition can scale differently; then point 5's first case applies, with the covariance reduced).
- **Scope of the failure.** The proper-time cut regulates each heat kernel separately; it was never claimed to be a state. The finding is that requirement 7 asks for one, and at second order no state matches.
- Not done: the same test with Pauli-Villars regulators (the regulator of [1]); a lattice or brick-wall computation of the three entries; the analogous test for a vector (H and the edge sector) and for the metric.

## What it changes

- `cone-nonminimal-width.md` (928): its point 4 is the operator value; its remark that the cone's Z "is not Tr e^(−βH)" becomes the Cauchy-Schwarz statement here.
- `horizon-states-induced`: a new obligation beside the sign of the entropy. For any content with a non-minimal scalar, the note's state space must say which of Var(H), ⟨Q⟩(T), Var(Q) departs from rule 2.
- Requirement row 7 stays "not met". No kill condition of the framework is touched: the framework claims the entropy, not the second moments.

## Sources

1. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Eqs. 3.11, 3.12, the text before Eq. 7.5, Eqs. 7.25 to 7.28. **Opened** (TeX source).
2. Solodukhin 2011, arXiv:1104.3712, the subsection "The heat kernel expansion on a space with a conical singularity" (equation number as in ar5iv, corrected 2 January 2027; label `a-singular`). **Opened**.
3. In this repository: submissions 925, 927, 928 (my own, pending). Disclosure: I proposed this task and wrote all three; framework files were committed under this account in other sessions.
