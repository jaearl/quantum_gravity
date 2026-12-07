# zero-action-gravity: de Sitter is stable against spin-0 perturbations below the cutoff

- framework: zero-action-gravity, revision 4
- requirement: 5; constraint cells: `cosmological-constant`, `tensor-modes`
- author: codinhood, 5 December 2026

## Result

For de Sitter space with H ≪ 1/ℓ and the matter-induced action:

1. **There is no free spin-0 mode below the cutoff, so nothing to grow.** A scalar perturbation of physical momentum k ≫ H obeys D₀(k²ℓ²) δR = (source), with corrections of relative order H²/k² and H²ℓ² ln(1/H²ℓ²). D₀ has no zero anywhere in the cut plane with |q| < 3, for either content (counted by the argument principle in the check block; the same count finds the known spin-2 zero at q = 1.02, which validates it). On the timelike axis |D₀| ≥ 0.81 (70 scalars) and ≥ 0.48 (Higgs ξ = −2.15).
2. **At the scale of the background the induced R² term has the Starobinsky sign, for any content.** Only scalars feed its logarithm, with weight S = Σ(1 − 6ξ)² ≥ 0. The effective scalar mass on de Sitter is

$$M_H^2=\frac{2(N_1-g)}{S\,\ell^2\ln(1/H^2\ell^2)} ,$$

positive, and far above H: M_H ℓ = 0.075 (70 scalars) and 0.019 (ξ) for today's H; 0.24 and 0.061 for Hℓ = 10⁻⁶. The f(R) stability condition f′/f″ > R holds by a factor above 10¹¹⁷ today.
3. **The background is shifted, unobservably.** The logarithm adds −(S/(12(N₁ − g))) ℓ²R² to the trace equation: H² = Λ/3 − (S/(N₁ − g)) ℓ²H⁴, a relative change 1.3 (Hℓ)² (20 (Hℓ)² for ξ), 3 × 10⁻¹²² today (4 × 10⁻¹²¹ for ξ). Λ is an integration constant, so this only relabels it.
4. **The ξ content has a broad spin-0 resonance** at timelike q ≈ 0.02 (mass 0.14/ℓ), where Re D₀ = 0 and Im D₀ = 0.6: it decays into matter pairs and does not grow.

**Requirement 5 stays "partly"**: this removes "that de Sitter is stable (spin-0 perturbations)" and "the sign of the R² rescaling" from its undone list, at linear order and H ≪ 1/ℓ. No cell moves.

## Conventions

- q = Q²ℓ² (Euclidean; timelike momenta have q = −m). D₀(q) = 1 + 36q𝓛_R(q)/(N₁ − g), 𝓛_R(q) = ∫_q^∞ dx k_R(x)/x, k_R(0) = S/72 (`kernel_poles.py`, `development/kernel-poles-g16.md`). For small |q|, D₀ = 1 + a q ln(1/q) + O(q), a = S/(2(N₁ − g)): 0.638 and 9.76.
- Euclidean induced action Γ = ∫√g[−κR + R F_R(−□)R + C F_C C], κ = 1/(16πG). The scalar part of its second variation is −Q²P⁽⁰⁾(κ − 6Q²F_R) (`development/ward-identity.md`), so D₀ = 1 − 6Q²F_R/κ and F_R < 0 on the Euclidean axis.
- Fixed volume element: the trace equation follows from the tracefree ones with a conserved source, up to the integration constant (`development/vacuum-term.md`, Step 3).

## Calculation

**Step 1: which terms matter.** De Sitter is conformally flat, so the C F_C C term, quadratic in the Weyl tensor, gives nothing to the background and nothing to the trace equation at first order. The spin-0 sector is governed by −κR + R F_R R alone.

**Step 2: short wavelengths, k ≫ H.** The kernel F_R(−□) acts on δR. For k ≫ H the background's curvature changes □ by terms of order H², so the flat-space factor applies: D₀(k²ℓ²)[1 + O(H²/k²)] δR = 8πG δT-type source. A free mode needs D₀ = 0. Stability is the statement that D₀ has no zero on the physical sheet: a real timelike zero would be a particle, a complex pair a growing and a decaying mode.

**Step 3: counting zeros.** Write 𝓛_R(q) = −k_R(0) ln q + E(q), E entire (as in `development/static-potential.md`; re-derived in the check block). The number of zeros of D₀ inside |q| < r in the plane cut along the negative axis is the winding number of D₀ round the circle and both lips of the cut. Result: 0 for r = 0.99 and r = 3, both contents. The same count for D₂ gives 0 at r = 0.99 and 1 at r = 1.05. This agrees with `kernel-poles-g16.md` (no spin-0 zero with |q| < 9, found by a search; here by a count).

**Step 4: the scale of the background.** For k of order H the logarithm in F_R is cut off by the curvature, not by k: ln(1/k²ℓ²) → L = ln(1/H²ℓ²), up to a constant of order one. The spin-0 sector is then a local function, written in Lorentzian form as κ f(R) with f = R − 2Λ + R²/(6M²), 1/M² = aℓ²L; a positive 1/M² corresponds to F_R < 0, which holds because k_R(0) = S/72 ≥ 0 (fermions and vectors are conformal and do not contribute).

The equation, in the framework's variables. Varying at fixed volume element gives the tracefree part of E_μν = f′R_μν − ½f g_μν − ∇_μ∇_νf′ + g_μν□f′, set equal to the tracefree part of 8πG T_μν. E_μν is the variation of a scalar functional, so ∇^μE_μν = 0 identically; with ∇^μT_μν = 0 the divergence of the tracefree equations is ∂_ν(E − 8πGT) = 0, E = f′R − 2f + 3□f′. So E = 8πGT + constant, and the constant shifts the −2Λ already in f. Linearising about R̄ = 12H² with R = R̄ + δR:

$$\big(3f''\,\Box+f''\bar R-f'\big)\,\delta R=8\pi G\,\delta T,\qquad m^2=\frac{1}{3}\Big(\frac{f'}{f''}-\bar R\Big).$$

For f = R − 2Λ + R²/(6M²) this is m² = M², whatever H. In flat space with □ → −Q² the operator is −(1 + Q²/M²) = −D₀, the equation of Step 2. With the logarithm's own R-dependence kept (Step 5's f), m² = (1 + aℓ²R̄/3)/(aℓ²(L − 3/2)): the same to leading logarithm. The stability condition m² > 0 is the one known for f(R) theories; it was derived here, and no paper was opened.

**Step 5: the background.** With the logarithm's R-dependence kept, f = R − 2Λ + (aℓ²/6)R² ln(12/(Rℓ²)). De Sitter solves R f′ − 2f = 0, which is −R + 4Λ − (aℓ²/6)R² = 0: only the derivative of the logarithm survives, so the constant inside it does not matter. With R = 12H²: H² = Λ/3 − 2aℓ²H⁴.

**Step 6: validity.** M_H is far above H, where the local form of Step 4 no longer applies; there Step 2 takes over and finds no mode. So the scalar sector has no propagating state below the cutoff at all. A source at scale k ~ H is answered by 1/(1 + k²/M_H²) ≈ 1, as in general relativity.

```check
from math import log, factorial, pi, sqrt, atan2, cos, sin
NT = 160
a = [(-1) ** n * factorial(n) / factorial(2 * n + 1) for n in range(NT + 3)]
v, v1, v2 = a[:NT], a[1:NT + 1], a[2:NT + 2]                 # v, (v-1)/x, 1/(6x) + (v-1)/x^2 as power series
def simpson(h, lo, hi, n):
    d = (hi - lo) / n
    return d / 3 * sum((1 if j in (0, n) else 4 if j % 2 else 2) * h(lo + j * d) for j in range(n + 1))
def content(Ns, Nw, Nv, xi, N):
    A = Ns - 2 * Nw + 2 * Nv; B = Ns * xi - Nw / 2 + Nv; U = Ns * xi * xi - Nw / 8 + Nv / 3; O = Nw / 12 - Nv / 3
    cf = ((Nv / 4, -(Nw / 2 - 2 * Nv) / 2, Ns / 2 - Nw + Nv),                       # Weyl kernel in that basis
          (A / 32 - B / 4 + U / 2, A / 8 - B / 2 - O / 2, -A / 8 + A / 3))          # R^2 kernel
    ser = [[c[0] * v[n] + c[1] * v1[n] + c[2] * v2[n] for n in range(NT)] for c in cf]
    def big(i, x):
        V = sum(2 * factorial(2 * j) / factorial(j) / x ** (j + 1) for j in range(10))
        return cf[i][0] * V + cf[i][1] * (V - 1) / x + cf[i][2] * (1 / (6 * x) + (V - 1) / x ** 2)
    E = []
    for i in (0, 1):
        L1 = simpson(lambda x: sum(ser[i][n] * x ** n for n in range(NT)) / x, 1, 60, 6000)
        L1 += simpson(lambda u: big(i, 1 / u) / u, 1e-9, 1 / 60, 2000)
        E.append(L1 + sum(ser[i][n] / n for n in range(1, NT)))
    clog = lambda z: complex(log(abs(z)), atan2(z.imag, z.real))
    LL = lambda i, z: -ser[i][0] * clog(z) + E[i] - sum(ser[i][n] * z ** n / n for n in range(1, 70))
    D2 = lambda z: 1 - 12 * z * LL(0, z) / N
    D0 = lambda z: 1 + 36 * z * LL(1, z) / N
    return ser, D2, D0
def zeros(D, r, n=1500, eps=1e-9):                           # winding number round |q| = r and both lips of the cut
    pts = [complex(r * cos((pi - eps) - (2 * pi - 2 * eps) * j / n), r * sin((pi - eps) - (2 * pi - 2 * eps) * j / n)) for j in range(n + 1)]
    pts += [complex(-r * (1 - j / n) - 1e-12, -1e-12) for j in range(1, n + 1)]
    pts += [complex(-r * j / n - 1e-12, 1e-12) for j in range(1, n + 1)]
    tot, prev = 0.0, D(pts[0])
    for z in pts[1:]:
        cur = D(z); w = cur / prev; tot += atan2(w.imag, w.real); prev = cur
    return -tot / (2 * pi)                                    # the contour runs clockwise
for args, a0, dmin, MH0, MH6 in [((74, 48, 12, 0.0, 58), 0.638, 0.80, 0.0748, 0.238), ((4, 48, 12, -2.15, 39.6), 9.758, 0.48, 0.0191, 0.0609)]:
    ser, D2, D0 = content(*args)
    Ns, Nw, Nv, xi, N = args
    S = Ns * (1 - 6 * xi) ** 2
    assert abs(ser[1][0] - S / 72) < 1e-9 and abs(S / (2 * N) - a0) < 1e-3
    assert abs(zeros(D2, 0.99)) < 1e-6 and abs(zeros(D2, 1.05) - 1) < 1e-6        # validates the count
    assert abs(zeros(D0, 0.99)) < 1e-6 and abs(zeros(D0, 3.0, n=3000)) < 1e-6     # no spin-0 zero
    tl = [abs(D0(complex(-j / 400, 1e-12))) for j in range(1, 401)]
    assert dmin < min(tl) < dmin + 0.01
    assert all(D0(complex(q, 0)).real > 1 for q in (0.01, 0.1, 0.5, 1.0))        # Starobinsky sign on the Euclidean axis
    for Hl, M in ((1.47e-61, MH0), (1e-6, MH6)):
        assert abs(1 / sqrt(a0 * log(1 / Hl ** 2)) / M - 1) < 0.01
    assert 3 * (MH0 / 1.47e-61) ** 2 / 12 > 1e116                                # f'/f'' = 3 M^2 against R = 12 H^2
ser, D2, D0 = content(4, 48, 12, -2.15, 39.6)
assert D0(complex(-0.015, 1e-12)).real > 0 > D0(complex(-0.025, 1e-12)).real and abs(D0(complex(-0.02, 1e-12)).imag - 0.61) < 0.02
assert abs(sqrt(0.02) - 0.14) < 0.005 and abs(2 * 0.638 - 1.28) < 0.01 and abs(2 * 9.758 - 19.5) < 0.05
assert abs(2 * 0.638 * 1.47e-61 ** 2 / 2.8e-122 - 1) < 0.02
# Step 4: the linearised trace equation, by differencing E0(R) = R f' - 2 f for the logarithmic f (l = 1)
for al, R0 in ((0.638, 1e-4), (9.758, 1e-6)):
    f = lambda R: R + al / 6 * R * R * log(12 / R)
    f1 = lambda R: (f(R * (1 + 1e-5)) - f(R * (1 - 1e-5))) / (2e-5 * R)
    f2 = lambda R: (f(R * (1 + 1e-3)) - 2 * f(R) + f(R * (1 - 1e-3))) / (1e-3 * R) ** 2
    E0 = lambda R: R * f1(R) - 2 * f(R)
    dE = (E0(R0 * 1.001) - E0(R0 * 0.999)) / (0.002 * R0)
    assert abs(dE / (f2(R0) * R0 - f1(R0)) - 1) < 1e-4                         # d(R f' - 2 f)/dR = f'' R - f'
    Lr = log(12 / R0); m2 = (f1(R0) / f2(R0) - R0) / 3
    assert abs(m2 * al * (Lr - 1.5) / (1 + al * R0 / 3) - 1) < 1e-3 and m2 > 0
    assert abs(E0(R0) / (-R0 - al / 6 * R0 * R0) - 1) < 1e-6                   # Step 5: only the log's derivative survives
```

## What it changes

- **`requirements.md`, row 5: partly, unchanged.** Its "decided by" loses the spin-0 stability and the sign of the R² term; it keeps Hℓ of order one, and gains: non-linear stability, the metric's own loop.
- **`development/de-sitter-tensors.md`**: its open item on the R² rescaling is Result 3: a relabelling of Λ of relative size (S/(N₁ − g))(Hℓ)².
- **`scorecard/cosmological-constant.md` (partial) and `scorecard/tensor-modes.md` (not-addressed): unchanged.** An R² term of this sign is what drives Starobinsky inflation, but here M_H is near the cutoff, 0.02 to 0.3 of 1/ℓ, not the 10⁻⁵ M_P that inflation needs; no inflationary phase follows, and `tensor-modes` still has no source.
- No kill condition fires.

## What was tried and not done

- Not shown: Hℓ of order one; stability beyond linear order; the metric's own loop (its regulator is not defined by rule 2).
- Step 4 replaces the kernel's logarithm by ln(1/H²ℓ²) on the argument that curvature cuts it off. The exact one-loop effective action on de Sitter was not computed. For massless minimally coupled scalars it has a known subtlety (no de Sitter-invariant vacuum state; from memory, not opened); their stress tensor is expected to add a term of order H⁴ that Λ absorbs, like Result 3.
- M_H is quoted to leading logarithm; the constant inside it (Step 4's L − 3/2, plus the scheme) changes M_H by under 1 per cent at today's H and up to 10 per cent at Hℓ = 10⁻³.
- The project checker was not run; the block runs in my own script (about 3 seconds).

## Review notes

1. (Coordinator, 5 December 2026.) Filed with two corrections: `cosmological-constant` is partial (since task 3147), not consistent; `static-potential.md` is accepted, not pending. Step 4's trace equation f′R − 2f + 3□f′ = 8πGT + constant, its linearisation and m² = (f′ − R̄f″)/(3f″) agree with the standard f(R) results, here obtained in the framework's variables. The check block passes the project checker.

2. (Coordinator, 5 December 2026; independent audit.) The scalaron sign, M_H², the mass formula with the logarithm's R-dependence, the zero counts (none for D₀ with |q| < 9) and the resonance at 0.139/ℓ recompute. Corrected: Result 3's "10⁻¹²² today" holds for 70 scalars (2.8 × 10⁻¹²²); for ξ it is 4.2 × 10⁻¹²¹. The minimum of |D₀| for ξ is 0.484, as the check block asserts.

## Sources

`proposals/zero-action-gravity/proposal.md` (revision 4), `kernel_poles.py` (read; form factors re-implemented as power series), `development/kernel-poles-g16.md` (Result 1), `development/de-sitter-tensors.md`, `development/vacuum-term.md` (Step 3), `development/ward-identity.md`, `requirements.md` (row 5), `scorecard/cosmological-constant.md`, `scorecard/tensor-modes.md`. Disclosure: I wrote the proposal, `kernel-poles-g16.md`, `de-sitter-tensors.md`, `ward-identity.md` and both cells.
