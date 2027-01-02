# zero-action-gravity: dressing the metric's own propagator raises g by 10 to 14 at the threshold contents

- framework: zero-action-gravity, revision 6
- requirement: 2; kill condition 2; prediction 1; attack 5, item 3
- author: jaearl, 6 December 2026

## Result

1. **The correction is a multiplication of the tensor determinant's share.** With the full induced kinetic operator Δ D₂(Δℓ²) in place of Δ, the transverse-traceless determinant's 10 units of g become 10(1 + I), where

$$I = -\int_0^{q_{\max}} dq\,\ln D_2(q)\quad\text{(momentum cut)},\qquad J = \int_0^{q_{\max}} dq\,\big[E_1(qD_2(q)) - E_1(q)\big]\quad\text{(proper-time cut)},$$

and q_max is 1, or the zero of D₂ if that comes first. The vector determinant's 6 units are not dressed. So δg = 10 I or 10 J.
2. **It is of the order of g at the threshold contents, not "a few units".**

| Content | N₁ − 16 | δg, momentum cut | δg, proper-time cut | spin-0 part | self-consistent g* | zero of D₂ at g* |
|---|---|---|---|---|---|---|
| 70 hidden scalars | 58 | 13.8 | 10.6 | 0.36 | 25.8 / 24.5 | 0.70 / 0.74 |
| 80 | 68 | 9.9 | 7.0 | 0.35 | 28.2 / 26.4 | 0.86 / 0.92 |
| 100 | 88 | 7.0 | 4.7 | 0.34 | 24.4 / 21.4 | none below 1 |
| 150 | 138 | 4.6 | 2.9 | 0.32 | 20.9 / 19.0 | none below 1 |
| Higgs ξ = −2.15 | 39.6 | 15.4 | 12.0 | 2.3 | 24.4 / 23.5 | 0.59 / 0.62 |
| Higgs ξ = −3 | 60 | 6.2 | 4.1 | 2.5 | 23.7 / 20.7 | none below 1 |

3. **The self-consistent condition still gives a number.** Write g* for the solution of g* = 16 + δg(content, g*), found by iteration. Then "no zero below 1/ℓ" needs **85 hidden scalars (proper-time cut) or 89 (momentum cut)**, with g* = 25 and 28 there, or **ξ below −2.62 or −2.76** (g* = 26 and 29). The proposal has 70 and −2.15.
4. **The spin-0 analogue is small:** δg₀ = ∫₀¹ ln D₀ dq = 0.3 to 0.4 for hidden scalars and 2.3 to 2.5 for the Higgs option. For the coupling of `higgs-coupling-content` (ξ_h near 10⁴) it is about 9 and the tensor part is zero, against N₁ of 10⁵.
5. **It adds to the momentum dependence of submission 883, without double counting.** That file varies the external momentum with undressed lines, g(q) − g(0); this one dresses the lines at zero external momentum, g(0) − 16. They are two parts of one self-energy. Added, with no cross term: 89, 92 and 118 hidden scalars (ξ below −2.76, −2.86, −3.66) for frozen g(q), the linear parametrisation and the exponential one. The cross term (dressed lines in the momentum-dependent part) is not computed; dressing enhances the lines, so these are lower estimates within each continuation.
6. **Not controlled, at the same order; even the direction of the curvature correction depends on where the cut sits.** On S⁴ the argument of D₂ is shifted by a multiple of R, and the cubic terms of Γ[g] add R̄ C G(□) C to the second variation. For a shift Δ → Δ + cR, with Δ = −∇² + R/6 the operator whose B₂ is −5R/3, the dressing's order-R term is multiplied by (Step 5):
   - **1 + 3c** if the cut is on the argument of D₂ (the cut moves with the shift);
   - **1 + 3c − 3cρ**, ρ = b ln D₂(b) / ∫₀ᵇ ln D₂ dq, if the cut stays at a fixed eigenvalue b of Δ.

   The moving-cut factor is ½ for c = −1/6 (D₂ a function of −∇²) and 3/2 for c = +1/6, for every content. The fixed-cut factor depends on ρ, which has no upper bound: ρ → ∞ as D₂(1) → 0. Sampled rows at b = 1, in two sets that must not be mixed:

   | Set | Content | D₂(1) | ρ | fixed cut, c = −1/6 | fixed cut, c = +1/6 |
   |---|---|---|---|---|---|
   | one step, g = 16 | 150 / 100 / 80 hidden scalars | 0.44 / 0.26 / 0.12 | 1.79 / 1.91 / 2.17 | 1.39 / 1.46 / 1.59 | 0.61 / 0.54 / 0.41 |
   | one step, g = 16 | 70 hidden scalars | 0.0096 | 3.37 | 2.18 | **−0.18** |
   | one step, g = 16 | Higgs ξ = −2.15 | 0.0017 | 4.14 | 2.57 | **−0.57** |
   | one step, g = 16 | Higgs ξ = −3 | 0.34 | 1.74 | 1.37 | 0.63 |
   | self-consistent g*, no zero below 1 | 150 / 100 / 89 hidden scalars | 0.41 / 0.18 / 0.037 | 1.80 / 2.03 / 2.68 | 1.40 / 1.52 / 1.84 | 0.60 / 0.49 / 0.16 |
   | self-consistent g*, no zero below 1 | Higgs ξ = −3 / −2.78 | 0.24 / 0.094 | 1.83 / 2.13 | 1.41 / 1.57 | 0.59 / 0.43 |

   None of these columns is a bound. For c = +1/6 the fixed-cut factor is 3/2 − ρ/2: it changes sign at ρ = 3, which the two near-threshold one-step rows (the proposal's own threshold contents) already pass. So at a fixed cut even the sign of the order-R term is content-dependent near the threshold. The self-consistent solutions of those two contents have a zero inside the cutoff and are not in the second set. The two cuts move δg in opposite directions. When D₂ has a zero inside the cutoff, the fixed cut is not defined: the shifted operator is negative between the moved zero and b, so the integration must stop at the zero of the shifted argument, which is the first reading. The cubic terms are not available without the third-order form factors. The flat-background numbers of Results 2 to 5 are a separate calculation, an estimate of the size and sign of the flat-limit term, not a determination of δg on S⁴.

## Conventions

- q = Q²ℓ². D₂ = (M(q) − g)/(N₁ − g) and D₀ as in `development/kernel-poles-g16.md`, whose kernels the check block copies. Units: a minimal scalar's share of 1/G is 1.
- g = 16 = 10 + 6: ½ ln Det_TT gives −5R/3 against a scalar's R/6, and −½ ln Det_T gives −R (attack 5, check block).
- [1, Eq. 16]: Tr W(Δ) = (4π)⁻² [Q₂(W) B₀ + Q₁(W) B₂ + …], Q₁(W) = ∫₀^∞ dz W(z) [1, Eq. A11 and after].

## Calculation

**Step 1: the undressed loop.** Rule 2 gives ½ Tr ln Δ → −½∫_{ℓ²}^∞ ds/s Tr e^{−sΔ}, that is W(z) = −½E₁(zℓ²), and Q₁ = −1/(2ℓ²) since ∫₀^∞ E₁ = 1. The R term is −B₂/(32π²ℓ²): the share in the conventions.

**Step 2: the dressed loop, two cuts.** The tensor modes' kinetic operator in Γ[g] is κΔD₂(Δℓ²) in the flat limit. Rule 2 defines the cut for Δ only, so two readings:
- *Momentum cut.* Add ½ Tr ln D₂(Δℓ²) on eigenvalues below 1/ℓ² (assumption 2: nothing is claimed above). Q₁ gains ½ℓ⁻²∫₀^{q_max} ln D₂ dq: the share is multiplied by 1 + I.
- *Proper-time cut on the dressed operator.* W = −½E₁(zℓ²D₂). Beyond the zero of D₂ the argument is negative and the integral does not exist, so the dressing is again kept below q_max: 1 + J.

D₂ < 1 below the cutoff, so both are positive: a larger propagator makes the metric's loop larger, and its share is negative.

**Step 3: numbers.** I is integrated with q = q_max(1 − u²), which removes the logarithmic end-point singularity. One step from g = 16 gives the δg columns.

**Step 4: self-consistency.** g enters D₂ through N₁ − g, so δg depends on g. Iterating g → 16 + 10 I(g) with damping ½ converges for every content with N₁ > g. Below the threshold the solution has a zero inside the cutoff (70 scalars: g* = 25.8, zero at q = 0.70). The threshold is the smallest content whose solution has none.

**Step 5: what a shift does.** Write W(z) = ½ ln D₂(zℓ²) for zℓ² < b and 0 above, so the dressing is Tr W(Δ), with order-R term (−5R/3) Q₁(W) from B₂ [1, Eq. 16]. Let the operator inside D₂ be Δ + cR.
- *Cut on the argument.* The dressing is Tr W(Δ + cR). Since e^{−s(Δ+cR)} = e^{−scR} e^{−sΔ}, B₂ becomes B₂ − cR B₀, and with B₀ = 5 per unit volume the order-R term is (−5R/3 − 5cR) Q₁(W): the factor is 1 + 3c. Both terms are negative multiples of Q₁, so they add.
- *Cut fixed on Δ.* Expanding, Tr ln D₂ gains cR Tr[W′(Δ)] on eigenvalues below b, whose B₀ term is 5cR Q₂(W′) = 5cR ∫₀ᵇ z W′ dz = 5cR [b W(b) − Q₁(W)] by parts. The end-point term b W(b) = ½ b ln D₂(b) does not vanish, because W jumps at the cut. The factor is 1 + 3c − 3c · b ln D₂(b) / ∫₀ᵇ ln D₂ dq.

The difference between the two is the levels that the shift carries across the cut. The check block tests both on the spectrum of TT tensors on S⁴ (λ_l = (l(l+3) − 2)/a², degeneracy (5/6)(l−1)(l+4)(2l+3), R = 12/a²): the smooth trace gives −5/3 − 5c, and a sharp cut at fixed eigenvalue reproduces the end-point term to under 1%. Revision 1 of this file had 1 − 3c and no end-point term; both were errors (review of submission 894).

**Step 6: spin 0.** In the unimodular integral the scalar mode's determinant cancels against the measure at the Einstein-term level (attack 5, section 1). With the induced R² kernel its quadratic form carries D₀, leaving ½ Tr ln D₀ on a scalar: δg₀ = +∫₀¹ ln D₀ dq.

```check
from math import exp, log
C = [1.0]
for n in range(1, 160): C.append(C[-1] * n / ((2 * n) * (2 * n + 1)))
def kern(x):        # Weyl kernels (s, w, v), R kernels (s: 1, xi, xi^2; w; v), metric kernels y = -1, 0 of submission 883
    if x < 40:
        v = sum((-x) ** n * C[n] for n in range(160))
        fRic = sum((-1) ** n * x ** (n - 2) * C[n] for n in range(2, 160))
        fO = 0.5 * sum((-1) ** (n + 1) * x ** (n - 1) * C[n] for n in range(1, 160))
    else:
        v = 2 / x + 4 / x**2 + 24 / x**3 + 240 / x**4; fRic = 1 / (6 * x) + (v - 1) / x**2; fO = -(v - 1) / (2 * x)
    fR = v / 32 - fO / 4 - 1 / (48 * x) + (1 / (6 * x) - fRic) / 8; fRU = -v / 4 + fO; fU = v / 2
    b = lambda d, cU, cOm: 0.5 * d * fRic + cU * v / 2 + cOm * fO
    met = lambda y: b(9, 5 + 4 * y + 2 * y * y, -12) - 2 * b(4, 0.5, -2) + 0.5 * fRic
    return (fRic / 2, -0.5 * (2 * fRic - fO), fRic + v / 4 - 2 * fO, fR + fRic / 3, fRU, fU,
            -0.5 * (4 * fR + 4 * fRic / 3 + fRU + fU / 4 - fO / 6), 2 * fR + 2 * fRic / 3 + fRU + fU / 3 - fO / 3, met(-1), met(0))
H, LO = 0.02, log(1e-3); NG = int((log(1e7) - LO) / H) + 1
K = [kern(exp(LO + i * H)) for i in range(NG)]
L = [[0.0] * NG for _ in range(10)]
for j in range(10):
    L[j][-1] = K[-1][j]
    for i in range(NG - 2, -1, -1): L[j][i] = L[j][i + 1] + 0.5 * H * (K[i][j] + K[i + 1][j])
def at(j, q):
    i = (log(q) - LO) / H; m = int(i); return L[j][m] + (i - m) * (L[j][m + 1] - L[j][m])
def D2(q, Ns, xi, g, met=None):
    N1 = Ns * (1 - 6 * xi)
    gq = g + (12 * q * at(met, q) if met else 0.0)
    return (N1 - gq - 12 * q * (Ns * at(0, q) + 48 * at(1, q) + 12 * at(2, q))) / (N1 - g)
def D0(q, Ns, xi, g):
    return 1 + 36 * q * (Ns * (at(3, q) + xi * at(4, q) + xi * xi * at(5, q)) + 48 * at(6, q) + 12 * at(7, q)) / (Ns * (1 - 6 * xi) - g)
assert abs(D2(1, 74, 0, 16) - 0.0096) < 3e-4 and abs(D0(1, 74, 0, 16) - 1.6223) < 1e-3     # kernel-poles-g16.md
assert abs(D2(1, 4, -2.15, 16) - 0.0017) < 3e-4 and abs(D0(1, 4, -2.15, 16) / 16.058 - 1) < 1e-3
def zero(Ns, xi, g, met=None):
    prev = 0.004
    for i in range(2, 251):
        q = 0.004 * i
        if D2(q, Ns, xi, g, met) <= 0:
            a, b = prev, q
            for _ in range(30):
                m = (a + b) / 2
                if D2(m, Ns, xi, g, met) > 0: a = m
                else: b = m
            return a
        prev = q
def E1diff(q, D):                                   # E1(qD) - E1(q), from the series of E1
    s, t = -log(D), 1.0
    for k in range(1, 40):
        t *= -q / k; s -= t * (D ** k - 1) / k
    return s
def IJ(Ns, xi, g, met=None, n=400):
    q0 = zero(Ns, xi, g, met); top = q0 if q0 else 1.0; I = J = I0 = 0.0
    for i in range(n):
        u = (i + 0.5) / n; q = top * (1 - u * u); w = 2 * top * u / n
        d = max(D2(q, Ns, xi, g, met), 1e-300)
        I += -log(d) * w; J += E1diff(q, d) * w; I0 += log(D0(u, Ns, xi, g)) / n
    return I, J, I0, q0
def solve(Ns, xi, k, met=None):
    g = 16.0
    for _ in range(300):
        r = IJ(Ns, xi, g, met, 300); gn = 16 + 10 * r[k]
        if abs(gn - g) < 5e-4: break
        g = 0.5 * (g + gn)
    return g, r[3]
rows = {(74, 0): (13.8, 10.6, 0.36), (84, 0): (9.9, 7.0, 0.35), (104, 0): (7.0, 4.7, 0.34), (154, 0): (4.6, 2.9, 0.32),
        (4, -2.15): (15.4, 12.0, 2.3), (4, -3.0): (6.2, 4.1, 2.5)}
for (Ns, xi), (a, b, c) in rows.items():
    I, J, I0, _ = IJ(Ns, xi, 16.0, n=1200)
    assert abs(10 * I - a) < 0.1 and abs(10 * J - b) < 0.1 and abs(I0 - c) < 0.06
g, z = solve(74, 0, 0); assert abs(g - 25.8) < 0.2 and abs(z - 0.70) < 0.02
g, z = solve(74, 0, 1); assert abs(g - 24.5) < 0.2 and abs(z - 0.74) < 0.02
g, z = solve(4, -2.15, 0); assert abs(g - 24.4) < 0.2 and abs(z - 0.59) < 0.02
g, z = solve(104, 0, 0); assert abs(g - 24.4) < 0.2 and z is None
assert solve(4 + 89, 0, 0)[1] is None and solve(4 + 88, 0, 0)[1] is not None        # momentum cut: 89 scalars
assert solve(4 + 85, 0, 1)[1] is None and solve(4 + 84, 0, 1)[1] is not None        # proper-time cut: 85
assert solve(4, -2.78, 0)[1] is None and solve(4, -2.74, 0)[1] is not None
assert solve(4, -2.64, 1)[1] is None and solve(4, -2.60, 1)[1] is not None
assert solve(4 + 92, 0, 0, 8)[1] is None and solve(4 + 91, 0, 0, 8)[1] is not None  # with g(q), linear parametrisation
assert solve(4 + 118, 0, 0, 9)[1] is None and solve(4 + 117, 0, 0, 9)[1] is not None  # exponential
# Step 5 on S^4: TT spectrum of -nabla^2; Delta = -nabla^2 + R/6; Vol/(16 pi^2) = a^4/6, R Vol/(16 pi^2) = 2 a^2
def lev(a, lmax): return [((l * (l + 3) - 2) / a**2, 5 * (l - 1) * (l + 4) * (2 * l + 3) / 6) for l in range(2, lmax)]
for c in (0.0, 1 / 6, -1 / 6):                      # smooth trace: order-R coefficient is -5/3 - 5c
    a = 40.0; S = sum(d * exp(-(lam + (1 / 6 + c) * 12 / a**2)) for lam, d in lev(a, 480))
    assert abs((S - 5 * a**4 / 6) / (2 * a**2) - (-5 / 3 - 5 * c)) < 0.01
f = lambda z: 0.5 * log(1 - 0.9 * z)                # model D = 1 - 0.9 z, cut at b = 1, D(b) = 0.1
intf = sum(f((i + 0.5) / 4000) for i in range(4000)) / 4000
for c in (1 / 6, -1 / 6):                           # sharp cut fixed on Delta: 10 c (b f(b) - int f) per a^2
    acc = 0.0
    for k in range(600):
        a = 60 + 20 * ((k * 0.6180339887498949) % 1.0); R = 12 / a**2
        acc += sum(d * (f(min(lam + R / 6 + c * R, 1 - 1e-12)) - f(lam + R / 6)) for lam, d in lev(a, int(1.2 * a) + 5) if lam + R / 6 < 1) / a**2
    assert abs(acc / 600 / (10 * c * (f(1.0) - intf)) - 1) < 0.01
def rho(Ns, xi, g): return log(D2(1.0, Ns, xi, g)) / -IJ(Ns, xi, g, n=1200)[0]
assert abs(rho(154, 0, 16.0) - 1.79) < 0.03 and abs(rho(104, 0, 16.0) - 1.91) < 0.03 and abs(rho(84, 0, 16.0) - 2.17) < 0.03
g93 = solve(93, 0, 0)[0]; assert abs(rho(93, 0, g93) - 2.68) < 0.06 and abs(rho(154, 0, solve(154, 0, 0)[0]) - 1.80) < 0.03
fix = lambda r, c: 1 + 3 * c - 3 * c * r           # fixed-cut factor
one = {(154, 0): (1.79, 1.39, 0.61), (104, 0): (1.91, 1.46, 0.54), (84, 0): (2.17, 1.59, 0.41),
       (74, 0): (3.37, 2.18, -0.18), (4, -2.15): (4.14, 2.57, -0.57), (4, -3.0): (1.74, 1.37, 0.63)}   # one step, g = 16
for (Ns, xi), (r0, m, p) in one.items():
    r = rho(Ns, xi, 16.0); assert abs(r - r0) < 0.03 and abs(fix(r, -1 / 6) - m) < 0.02 and abs(fix(r, 1 / 6) - p) < 0.02
assert fix(rho(74, 0, 16.0), 1 / 6) < 0 and fix(rho(4, -2.15, 16.0), 1 / 6) < 0     # sign change near the threshold
sc = {(154, 0): (1.80, 1.40, 0.60), (104, 0): (2.03, 1.52, 0.49), (93, 0): (2.68, 1.84, 0.16),
      (4, -3.0): (1.83, 1.41, 0.59), (4, -2.78): (2.13, 1.57, 0.43)}                # self-consistent, momentum cut
for (Ns, xi), (r0, m, p) in sc.items():
    gs, z = solve(Ns, xi, 0); r = rho(Ns, xi, gs)
    assert z is None and abs(r - r0) < 0.06 and abs(fix(r, -1 / 6) - m) < 0.03 and abs(fix(r, 1 / 6) - p) < 0.03
assert solve(74, 0, 0)[1] is not None and solve(4, -2.15, 0)[1] is not None        # their solutions have an interior zero
```

## What it changes

- **Kill condition 2** ("the content-dependent correction to g being of the order of g itself, so that the condition predicts nothing"): its premise holds. δg is 0.6 to 0.9 of g at the proposal's threshold contents and 0.6 to 0.8 of g at the self-consistent threshold. Its conclusion does not follow from this file: the self-consistent condition converges and gives a number. Whether it fires is a coordinator's call; my reading is that it fires as a statement about the 1/N expansion (the metric's loop corrects itself by more than half) and not as "predicts nothing". It should be reworded to say which.
- **Prediction 1**: "70 hidden minimal scalars … or a Higgs ξ below about −2.15" becomes 85 to 89, or −2.6 to −2.8, before the momentum dependence of submission 883, and 92 to 118, or −2.9 to −3.7, with it. All are estimates in the sense of Result 6.
- **Attack 5, item 3** ("perhaps a few units of g; not computed"): computed in the flat-limit operator; 10 to 14 units at the threshold, 3 to 5 at 150 scalars.
- `higgs-coupling-content`: unaffected (δg = 0 in the tensor part, 9 in the spin-0 part, against 10⁵).
- Requirement row 2 stays "partly".

## What was tried and not done

- Not done: the operator on S⁴ beyond the flat limit (Result 6: which c, which cut, and the cubic terms); the cross term with g(q); dressing of the vector determinant, which has none at this order; smooth proper-time weights.
- Tried: a sharp cut on the shifted argument, sampled over 3000 radii of S⁴, agrees with 1 + 3c to about 10% (levels crossing the cut are rare events, so the sample is noisy); the smooth trace in the check block is the exact form of the same statement.
- Revision 2 quoted ρ as a range, 1.8 to 2.7, taken from five rows; it left out the two near-threshold one-step rows, where ρ passes 3 and the c = +1/6 fixed-cut factor is negative (review of submission 1382). Result 6 now lists rows.
- Tried: iteration without damping oscillates near the threshold; damping ½ converges in under 60 steps.

## Sources

1. Codello, Percacci & Rahmede 2008, arXiv:0805.2909, Eqs. 16, A11, A13, Table IX. **Opened** in part.
2. In this repository: `proposal.md` (revision 6), `attacks/codinhood-5.md`, `development/kernel-poles-g16.md`, `development/smooth-cutoff.md`; submission 883 (`development/metric-form-factor.md`, my own, pending). Disclosure: files of this framework were committed under this account in other sessions; I proposed this task.
