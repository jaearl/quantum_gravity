# zero-action-gravity: the force between two static masses at every distance down to the cutoff

- framework: zero-action-gravity, revision 4
- requirement: 3; constraint cells: `inverse-square-short-range`, `newton-quantum-correction`
- author: codinhood, 5 December 2026

## Result

One exchange of the induced propagator between static masses, V(r) = −(Gm₁m₂/r) F(r/ℓ), matter loops only:

| r/ℓ | F − 1, 70 scalars (spin 2 alone) | leading term 2.09 (ℓ/r)² | F − 1, Higgs ξ = −2.15 (spin 2 alone) | leading term 8.47 (ℓ/r)² |
|---|---|---|---|---|
| 100 | 2.08 × 10⁻⁴ (1.65 × 10⁻⁴) | 2.09 × 10⁻⁴ | 9.2 × 10⁻⁴ (1.95 × 10⁻⁴) | 8.5 × 10⁻⁴ |
| 30 | 0.0023 (0.0018) | 0.0023 | 0.0158 (0.0021) | 0.0094 |
| 10 | 0.018 (0.013) | 0.021 | 0.105 (0.015) | 0.085 |
| 5 | 0.059 (0.039) | 0.084 | 0.21 (0.045) | 0.34 |
| 3 | 0.12 (0.075) | 0.23 | 0.29 (0.084) | 0.94 |

1. **Gravity strengthens toward the cutoff, and less than the 1/r³ term says.** The correction reaches 1 per cent at r = 13.9ℓ (36ℓ for the ξ content) and 10 per cent at 3.4ℓ (10.4ℓ). At 3ℓ the leading term overstates it by a factor 2 to 3.
2. **These numbers are the part that does not depend on the cutoff**: the contribution of pairs of matter particles of invariant mass below 1/ℓ. Heavier pairs add at most 0.003 at 5ℓ and 0.04 at 3ℓ, if their spectral weight does not exceed its low-mass value (Step 4); below 3ℓ the table would be a guess, and is not given. Whether the potential stays finite as r → 0 is set by those heavier pairs and cannot be said.
3. **A sharp cut on the exchanged momentum does not give these numbers.** The spin-2 factor has its zero at q = 1.021 (1.004), just above the cutoff, so 1/D₂ is 100 or more at the edge. Cutting the momentum integral at 1/ℓ leaves oscillations in F of order one at r = 30ℓ and 100ℓ; cutting at 0.9/ℓ, of order 0.05 to 0.1 at 100ℓ. Kept whole, the zero is a pole giving a term −2.9 cos(1.01 r/ℓ) in F that does not decay. So "the framework claims nothing above the cutoff" is not enough: whatever stands at ℓ must remove that pole smoothly.
4. **The ξ content has a broad spin-0 enhancement**: |D₀| falls to 0.48 at timelike q = 0.013 (pair mass 0.11/ℓ), which is why its correction exceeds the leading term between 10ℓ and 100ℓ.

**No cell moves.** At the 38.6 µm of the library entry F − 1 is 5.6 × 10⁻⁶¹. Requirement 3 names "two-body scattering with the induced propagator" as one of three things that would decide it; this is its static, one-exchange part. I recommend row 3 "partly", for the coordinator to rule.

## Conventions

- q = Q²ℓ², Euclidean; D₂, D₀ as in `kernel_poles.py` with N₁ replaced by N₁ − g: D₂ = 1 − 12q𝓛_C(q)/(N₁ − g), D₀ = 1 + 36q𝓛_R(q)/(N₁ − g), 𝓛(q) = ∫_q^∞ dx k(x)/x with k the summed heat-kernel form factor.
- Contents: (74, 48, 12) scalars, Weyl fermions, vectors with ξ = 0 and N₁ − g = 58; (4, 48, 12) with ξ = −2.15 and 39.6.
- Static exchange between conserved sources weights the two factors as (4/3)/D₂ − (1/3)/D₀ (as in `development/kerr.md`). The spin-0 term is conditional on that mode propagating under the unimodular rule; the table gives spin 2 alone in brackets.

## Calculation

**Step 1: continuation.** k(x) is entire, so 𝓛(q) = −k(0) ln q + E(q) with E entire: E(q) = E₀ − Σ_{n≥1} k_n qⁿ/n, k_n the Taylor coefficients, E₀ fixed by one numerical integral at q = 1. For timelike momentum q = −m + i0 this gives 𝓛 = −k(0)(ln m + iπ) + E(−m), with k_C(0) = N₂/120 and k_R(0) = S/72.

**Step 2: spectral form.** 1/(qD(q)) is analytic off the negative axis except at the zeros of D. With σ(m) = −Im[1/(qD)]/π at q = −m + i0,

$$\frac{1}{qD(q)}=\frac1q+\int_0^\infty\frac{\sigma(m)\,dm}{q+m}+\text{(poles)},\qquad \sigma_2=\frac{N_2}{10(N_1-g)}\frac{1}{|D_2|^2},\quad \sigma_0=-\frac{S}{2(N_1-g)}\frac{1}{|D_0|^2}.$$

Each 1/(q + m) is a Yukawa potential of range ℓ/√m, so

$$F(\rho)=1+\int_0^{1}dm\,\big[\tfrac43\sigma_2(m)-\tfrac13\sigma_0(m)\big]e^{-\sqrt m\,\rho}+\text{(}m>1\text{ and poles)}.$$

Both terms are positive: the force grows. On 0 < m < 1, |D₂| > 1 for both contents (≥ 1.02 for m ≥ 0.05); |D₀| ≥ 0.81 (70 scalars) and ≥ 0.48 (ξ).

**Step 3: large r.** With |D| → 1 the integral is 2/ρ² times the coefficients: F − 1 → [(8/3)N₂/10 + (2/3)S/2]/(N₁ − g) × (ℓ/r)² = 2.09 (ℓ/r)², which is (N₂/45 + S/36)/π = 3.21 in units of (l_P/r)²: the coefficient of `kerr.md`. For massless content only; at 38.6 µm, 1.20 to 1.24 (hidden scalars) or 0.085 to 0.129 (Higgs ξ) (`development/decoupling.md`). Numerically F − 1 at 300ℓ is within 0.1 per cent of it for 70 scalars and 1.0 per cent above it for ξ.

**Step 4: what m > 1 could add.** If σ₂ stays below its m → 0 value there, the missing piece is below (4/3)(N₂/(10(N₁ − g))) 2(1 + ρ)e^{−ρ}/ρ²: 0.037 at ρ = 3, 0.0027 at 5, 8 × 10⁻⁶ at 10. Halving the range to m < 0.5 changes F − 1 by 3 per cent at ρ = 5 and 0.2 per cent at 10.

**Step 5: the pole and a sharp cut.** D₂ has a Euclidean zero at q₀ = 1.0209 with D₂′ = −0.451 (70 scalars); q₀ = 1.0044, D₂′ = −0.385 (ξ). The residue of 1/(qD₂) is 1/(q₀D₂′) = −2.17 (−2.59), and a pole at spacelike momentum gives cos(√q₀ r/ℓ)/r: a term (4/3)(−2.17) cos(1.01ρ) = −2.9 cos(1.01ρ) in F. Integrating the Euclidean expression (2/π)∫₀^K dk sin(kρ)/k [(4/3)/D₂ − (1/3)/D₀] with a sharp K instead gives, for 70 scalars, F − 1 = +0.12, −1.02, −0.64 at ρ = 10, 30, 100 with K = 1, and +0.66, +0.14, +0.05 with K = 0.9. The spectral numbers of the table are what a cutoff that is smooth in momentum leaves.

```check
from math import exp, log, factorial, pi, sqrt
NT = 160
a = [(-1) ** n * factorial(n) / factorial(2 * n + 1) for n in range(NT + 3)]   # int_0^1 exp(-x t(1-t)) dt
v, v1, v2 = a[:NT], a[1:NT + 1], a[2:NT + 2]                                 # v, (v-1)/x, (v-1+x/6)/x^2
lin = lambda *t: [sum(c * s[n] for c, s in t) for n in range(NT)]
fO, fU, fRU = lin((-0.5, v1)), lin((0.5, v)), lin((-0.25, v), (-0.5, v1))
fR = lin((1 / 32, v), (1 / 8, v1), (-1 / 8, v2))
def kern(Ns, Nw, Nv, xi):
    C = lin((Ns / 2 - Nw + Nv, v2), (Nw / 2 - 2 * Nv, fO), (Nv / 4, v))
    R = lin((Ns - 2 * Nw + 2 * Nv, fR), ((Ns - 2 * Nw + 2 * Nv) / 3, v2), (Ns * xi - Nw / 2 + Nv, fRU),
            (Ns * xi * xi - Nw / 8 + Nv / 3, fU), (Nw / 12 - Nv / 3, fO))
    return C, R
ev = lambda c, x: sum(c[n] * x ** n for n in range(NT))
def simpson(h, lo, hi, n):
    d = (hi - lo) / n
    return d / 3 * sum((1 if j in (0, n) else 4 if j % 2 else 2) * h(lo + j * d) for j in range(n + 1))
def tail(i, c, X=60.0):                    # int_X^inf dx/x k(x), from v = 2/x + 4/x^2 + 24/x^3 + ...
    def k(x):
        V = sum(2 * factorial(2 * j) / factorial(j) / x ** (j + 1) for j in range(10))
        s = [V, (V - 1) / x, 1 / (6 * x) + (V - 1) / x ** 2]
        return sum(cf * s[w] for cf, w in c[i])
    return simpson(lambda u: k(1 / u) / u, 1e-9, 1 / X, 2000)
def content(Ns, Nw, Nv, xi, N):
    C, R = kern(Ns, Nw, Nv, xi)
    # each kernel as a combination of v, (v-1)/x, 1/(6x) + (v-1)/x^2 for the tail
    cC = [(Nv / 4, 0), (-(Nw / 2 - 2 * Nv) / 2, 1), (Ns / 2 - Nw + Nv, 2)]
    A = Ns - 2 * Nw + 2 * Nv; B = Ns * xi - Nw / 2 + Nv; U = Ns * xi * xi - Nw / 8 + Nv / 3; O = Nw / 12 - Nv / 3
    cR = [(A / 32 - B / 4 + U / 2, 0), (A / 8 - B / 2 - O / 2, 1), (-A / 8 + A / 3, 2)]
    E = []
    for i, ser in enumerate((C, R)):
        L1 = simpson(lambda x: ev(ser, x) / x, 1, 60, 6000) + tail(i, (cC, cR))
        E.append(L1 + sum(ser[n] / n for n in range(1, NT)))
    LL = lambda i, z, lz: -(C, R)[i][0] * lz + E[i] - sum((C, R)[i][n] * z ** n / n for n in range(1, 50))
    D2 = lambda q: 1 - 12 * q * LL(0, q, log(q)) / N
    D0 = lambda q: 1 + 36 * q * LL(1, q, log(q)) / N
    Dt = lambda m: (1 + 12 * m * LL(0, -m, complex(log(m), pi)) / N, 1 - 36 * m * LL(1, -m, complex(log(m), pi)) / N)
    def F(rho, n=600):
        def g(t):
            if t == 0: return 0.0, 0.0
            d2, d0 = Dt(t * t); w = 2 * t * exp(-t * rho)
            return 12 * C[0] / N / abs(d2) ** 2 * w, 36 * R[0] / N / abs(d0) ** 2 * w
        return 4 / 3 * simpson(lambda t: g(t)[0], 0, 1, n), 1 / 3 * simpson(lambda t: g(t)[1], 0, 1, n)
    return C, R, D2, D0, Dt, F
assert v2[0] == 1 / 60 and fO[0] == 1 / 12                              # f_Ric(0), f_Om(0) of qg.heat_kernel
tab = {58: ((0.766, 0.313, 0.0096), (1.197, 1.498, 1.622)), 39.6: ((0.742, 0.278, 0.0017), (4.61, 11.5, 16.1))}   # kernel-poles-g16.md
for args, q0, f10, f100, lead, r1, r10 in [((74, 48, 12, 0.0, 58), 1.0209, 0.0184, 2.08e-4, 2.0897, 13.9, 3.41),
                                           ((4, 48, 12, -2.15, 39.6), 1.0044, 0.1050, 9.2e-4, 8.4717, 36.5, 10.4)]:
    C, R, D2, D0, Dt, F = content(*args)
    for j, q in enumerate((0.1, 0.5, 1.0)):
        assert abs(D2(q) - tab[args[4]][0][j]) < 6e-4 and abs(D0(q) / tab[args[4]][1][j] - 1) < 5e-3
    Ns, Nw, Nv, xi, N = args
    assert abs(C[0] - (Ns + 3 * Nw + 12 * Nv) / 120) < 1e-9 and abs(R[0] - Ns * (1 - 6 * xi) ** 2 / 72) < 1e-9
    assert D2(q0 - 0.002) > 0 > D2(q0 + 0.002)                          # the Euclidean zero
    assert min(abs(Dt(j / 20)[0]) for j in range(1, 21)) > 1.02
    assert abs((8 / 3 * 12 * C[0] + 2 / 3 * 36 * R[0]) / N - lead) < 1e-3
    assert abs(sum(F(10)) / f10 - 1) < 0.01 and abs(sum(F(100)) / f100 - 1) < 0.01
    assert sum(F(r1 * 0.97)) > 0.01 > sum(F(r1 * 1.03)) and sum(F(r10 * 0.97)) > 0.1 > sum(F(r10 * 1.03))
    assert sum(F(3)) < 0.55 * lead / 9
assert abs(2.0897 * 58 / (12 * pi) - 3.215) < 0.002                      # kerr.md's coefficient, units of (l_P/r)^2
assert abs(4 / 3 / (1.0209 * 0.451) - 2.9) < 0.01
a2 = 362 / 580
assert abs(4 / 3 * a2 * 2 * 4 * exp(-3) / 9 - 0.037) < 1e-3 and abs(4 / 3 * a2 * 2 * 6 * exp(-5) / 25 - 0.0027) < 1e-4
assert abs(2.0897 * (1.24 * 1.616255e-35 / 38.6e-6) ** 2 / 5.6e-61 - 1) < 0.02
```

## What it changes

- **`scorecard/inverse-square-short-range.md`: partial, unchanged.** It can cite the full function and the distances 13.9ℓ and 3.4ℓ.
- **`scorecard/newton-quantum-correction.md`: unchanged.** Its matter coefficient 3.21 is the large-r limit here.
- **`proposal.md`.** "No real pole below 1/ℓ" should add that the zero just above the cutoff must be removed smoothly by the structure at ℓ: a sharp cut or the bare pole gives order-one oscillations in the force at 100ℓ (Result 3). That is a requirement on kill condition 4's structure, not a new kill condition.
- **`requirements.md`, row 3**: recommended "partly" (held for the coordinator).

## What was tried and not done

- Not included: the metric's own loop (41/(10π) in general relativity, and attack 5's g); vertex corrections and two-exchange terms; moving sources; r < 3ℓ.
- Step 5's sharp-cut numbers were computed in my own script and are quoted, not asserted in the block; the block asserts the zero, the residue, the table's entries at 10ℓ and 100ℓ, and the two distances.
- That 1/N gravity has a tachyonic pole near the Planck scale is an old observation (Tomboulis, 1977; from memory, not opened).
- `qg.heat_kernel` was read, not run. The block re-implements its three form factors (and the R² ones of `kernel_poles.py`) as power series, checks their values at x = 0, and reproduces the twelve values of D₂ and D₀ tabulated in `kernel-poles-g16.md`.
- The project checker was not run; the block runs in my own script (about 2 seconds).

## Review notes

1. (Coordinator, 5 December 2026.) Row 3 already reads "partly" (moved for `ppn-gamma.md` and `photon-dispersion.md`); this file is added to its evidence. The check block passes the project checker and reproduces the twelve D₂, D₀ values of `kernel-poles-g16.md`, which were themselves cross-checked against `qg.heat_kernel`. Result 3 is the file's main finding: the structure kill condition 4 asks for must also remove the spin-2 zero at q ≈ 1.02 smoothly. Revision 5 of the proposal (task 3193) should state this.

2. (Coordinator, 5 December 2026; independent audit.) Every headline number recomputed, including the zero at q₀ = 1.02097, residue −2.171 and pole term −2.895 cos(1.0104 r/ℓ); for the ξ content the matching term is −3.45 cos(1.002 r/ℓ). Corrected: F − 1 at 300ℓ for ξ is 1.0 per cent above the leading term, not 1.3; min |D₀| for ξ is 0.484 (at m = 0.0131); |D₂| tends to 1 as m → 0, so "≥ 1.02" holds only from m ≈ 0.05. Step 4's bound on the m > 1 part covers spin 2 only: under the same assumption spin 0 could add 0.009 (70 scalars) and 0.14 (ξ) at 3ℓ, though σ₀ is strongly suppressed above m = 1 (σ₀/a₀ = 0.22 and 10⁻³ at m = 1). The 10 per cent distance 3.4ℓ could move out to about 3.8ℓ under that bound.
3. (Task 3374, 6 December 2026; wording only, after `development/decoupling.md` and `development/collapse-exterior.md`.) Step 3 qualified.

## Sources

`proposals/zero-action-gravity/proposal.md` (revision 4), `kernel_poles.py` and `qg/heat_kernel.py` (read; the form factors are re-implemented here as power series), `development/kernel-poles-g16.md`, `development/kerr.md` (Result 1), `scorecard/inverse-square-short-range.md`, `scorecard/newton-quantum-correction.md`, `requirements.md` (row 3). Disclosure: I wrote the proposal, both cells, `kerr.md` and `kernel-poles-g16.md`.
