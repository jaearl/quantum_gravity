# zero-action-gravity: the Ward identity of the matter-induced graviton self-energy

- framework: zero-action-gravity, revision 4
- requirement: 6 (diffeomorphism invariance shown, not assumed)
- author: codinhood, 5 December 2026

## Result

For the matter loops of rule 2, about flat space:

1. **The induced quadratic action is** ½ h_μν K^μν,ρσ(Q) h_ρσ with

$$K=\Lambda_0\big(\tfrac14\,\delta\delta-\tfrac12\,I\big)+\frac{\kappa}{2}\,Q^2\big(P^{(2)}-2P^{(0)}\big)+Q^4\big(F_C(Q^2)\,P^{(2)}+6\,F_R(Q^2)\,P^{(0)}\big),$$

where Λ₀ is the 1/ℓ⁴ vacuum term, κ = N₁/(192π²ℓ²) the induced 1/(16πG), and F_C, F_R the non-local form factors integrated over proper time s ≥ ℓ².
2. **Full diffeomorphism invariance gives** Q_μ K^μν,ρσ h_ρσ = −½Λ₀ (Q_μ h_μν − ½ Q_ν h): transverse except for a contact piece fixed by the vacuum term. Verified on the explicit K (check block).
3. **In the framework's variables the contact piece is absent.** With √g fixed, the Λ₀ terms cancel identically at second order (linear and quadratic parts against each other), so the self-energy is the projector part alone and is exactly transverse. That is the Ward identity for volume-preserving diffeomorphisms; it holds at every Q, including Q ≈ 1/ℓ.
4. **Consequence.** The tracefree equations with a conserved source imply the trace equation up to a constant, the integration constant Λ, at the linear level and with the non-local kernels in place.

**Requirement 6: with `development/photon-dispersion.md` this supports "partly".** Shown for matter loops; not shown for the metric's own loop, whose cutoff rule 2 does not define. No cell moves.

## Conventions

- Euclidean signature, g_μν = δ_μν + h_μν, momentum Q; indices are raised with δ.
- θ_μν = δ_μν − Q_μQ_ν/Q²; P⁽⁰⁾ = θ_μν θ_ρσ/3; P⁽²⁾ = ½(θ_μρθ_νσ + θ_μσθ_νρ) − P⁽⁰⁾; I the identity on symmetric tensors.
- Induced action Γ = ∫√g [Λ₀ − κR + R F_R(−□) R + C_μνρσ F_C(−□) C^μνρσ] + O(curvature³), the form the heat-kernel expansion takes (attack 4; `kernel_poles.py`). In the notation of `development/kernel-poles-g16.md`, the Q⁴ terms are what make D₂ and D₀ differ from 1.
- Linearised curvature: R_μν = ½(−Q_ρQ_μ h_ρν − Q_ρQ_ν h_ρμ + Q² h_μν + Q_μQ_ν h), R = Q² θ_μν h_μν.

## Calculation

**Step 1: the four pieces.**
- The volume factor √g is 1 + ½h + ⅛h² − ¼h_μν h_μν + …, so the Λ₀ term gives the tadpole ½Λ₀h and K_Λ = Λ₀(¼δδ − ½I).
- The second-order part of ∫√g R is −½ h_μν G_μν[h], and h_μν G_μν = ½Q² h(P⁽²⁾ − 2P⁽⁰⁾)h. So −κ∫√g R gives (κ/2)Q²(P⁽²⁾ − 2P⁽⁰⁾).
- R² = Q⁴(θh)² = 3Q⁴ hP⁽⁰⁾h, so ∫R F_R R gives 6Q⁴F_R P⁽⁰⁾.
- C_μνρσ C^μνρσ = ½Q⁴ hP⁽²⁾h in four dimensions, so ∫C F_C C gives Q⁴F_C P⁽²⁾.

The last three identities are verified numerically from the linearised Riemann tensor in the check block, with C² = Riem² − 2Ric² + R²/3. As an independent test the block also builds the quadratic action from the curvatures alone, with no projector, obtains Kh by differencing it, and tests Result 1 and the identity of Step 2 on that.

**Step 2: the identity.** Γ is invariant under δg_μν = ∇_μξ_ν + ∇_νξ_μ, because the heat kernel of a covariant operator is covariant and the cutoff restricts the scalar s. So ∇_μ(δΓ/δg_μν) = 0. With δΓ/δh_μν = ½Λ₀δ_μν + (Kh)_μν + …, and the first-order connection Γ^ν_μμ = ∂_μh_μν − ½∂_νh, the first-order part reads

$$Q_\mu (Kh)_{\mu\nu} = -\tfrac12\Lambda_0\big(Q_\mu h_{\mu\nu}-\tfrac12 Q_\nu h\big).$$

The projector terms are annihilated by Q_μ; K_Λ gives exactly the right-hand side. The identity holds for any F_C, F_R: it does not constrain the form factors, only the tensor structure, which is why a covariant cutoff is enough.

**Step 3: fixed volume element.** The framework integrates over metrics with √g = ω. Writing g = exp(a) with a tracefree gives det g equal to 1 exactly, and h = a + ½a² + …, so h_μμ = ½ h_μν h_μν + O(h³) (checked numerically). Then the Λ₀ terms sum to

$$\tfrac12\Lambda_0 h+\Lambda_0\big(\tfrac18h^2-\tfrac14h_{\mu\nu}h_{\mu\nu}\big)=\tfrac14\Lambda_0h_{\mu\nu}h_{\mu\nu}-\tfrac14\Lambda_0h_{\mu\nu}h_{\mu\nu}+O(h^3)=0,$$

as they must: ∫√g Λ₀ is a constant. This is the statement in `development/vacuum-term.md` that the 1/ℓ⁴ term does not gravitate, seen in the self-energy. What is left, K_T = (κ/2)Q²(P⁽²⁾ − 2P⁽⁰⁾) + Q⁴(F_C P⁽²⁾ + 6F_R P⁽⁰⁾), satisfies Q_μ K_T = 0. The gauge transformations that preserve the volume element are δh_μν = i(Q_μξ_ν + Q_νξ_μ) with Q·ξ = 0; they are tracefree, and h K_T δh = 0.

**Step 4: the equations.** The framework's linear equations are the tracefree part of K_T h = T. Taking the divergence and using Q_μ(K_T h)_μν = 0 and Q_μT_μν = 0:

$$Q_\nu\big[\mathrm{tr}(K_Th)-T\big]=0,$$

so tr(K_T h) − T is constant in space-time: the trace equation holds up to an integration constant. With the kernels, tr(K_T h) = −(κ − 6Q²F_R) R, with R the linearised curvature scalar: non-local, but the argument uses only transversality.

**Step 5: what is not shown.**
- The metric's own loop. Its contribution to the self-energy is transverse if its regulator respects volume-preserving diffeomorphisms; rule 2 names no regulator for it. Attack 5 computed its 1/G share with a covariant heat kernel, which does.
- Beyond second order in h: the identity for vertices follows from the same covariance but is not checked here.
- Other cutoffs. A sharp cut on loop momentum is not covariant and would add non-transverse terms of order 1/ℓ² and 1/ℓ⁴; the proper-time cut is what avoids them. Whether a physical structure implements it is kill condition 4.

```check
state = [12345]
def rnd(lo, hi):                           # fixed pseudo-random numbers (no imports)
    state[0] = (1103515245 * state[0] + 12345) % 2147483648
    return lo + (hi - lo) * state[0] / 2147483648
I4 = range(4)
Q = [rnd(-1, 1) for _ in I4]
Q2 = sum(q * q for q in Q)
d = lambda a, b: 1.0 if a == b else 0.0
th = [[d(a, b) - Q[a] * Q[b] / Q2 for b in I4] for a in I4]
def sym():
    m = [[rnd(-1, 1) for _ in I4] for _ in I4]
    return [[(m[a][b] + m[b][a]) / 2 for b in I4] for a in I4]
tr = lambda h: sum(h[a][a] for a in I4)
dot = lambda h, k: sum(h[a][b] * k[a][b] for a in I4 for b in I4)
def P0(h):
    s = dot(th, h) / 3
    return [[th[a][b] * s for b in I4] for a in I4]
def P2(h):
    t = [[sum(th[a][c] * h[c][e] * th[e][b] for c in I4 for e in I4) for b in I4] for a in I4]
    p = P0(h)
    return [[t[a][b] - p[a][b] for b in I4] for a in I4]
div = lambda v: [sum(Q[a] * v[a][b] for a in I4) for b in I4]
h, k = sym(), sym()
assert all(abs(x) < 1e-12 for x in div(P0(h)) + div(P2(h)))            # projectors are transverse
assert abs(dot(k, P2(h)) - dot(h, P2(k))) < 1e-12 and abs(dot(P2(h), P0(h))) < 1e-12
# linearised curvature
Qh = [sum(Q[c] * h[c][b] for c in I4) for b in I4]
Ric = [[0.5 * (-Q[a] * Qh[b] - Q[b] * Qh[a] + Q2 * h[a][b] + Q[a] * Q[b] * tr(h)) for b in I4] for a in I4]
R = tr(Ric)
assert abs(R - Q2 * dot(th, h)) < 1e-12
G = [[Ric[a][b] - 0.5 * d(a, b) * R for b in I4] for a in I4]
hP2h, hP0h = dot(h, P2(h)), dot(h, P0(h))
assert abs(dot(h, G) - 0.5 * Q2 * (hP2h - 2 * hP0h)) < 1e-12          # Einstein term
assert abs(R * R - 3 * Q2 ** 2 * hP0h) < 1e-12                        # R^2 term
Riem = lambda a, b, c, e: 0.5 * (Q[b] * Q[c] * h[a][e] + Q[a] * Q[e] * h[b][c] - Q[a] * Q[c] * h[b][e] - Q[b] * Q[e] * h[a][c])
Riem2 = sum(Riem(a, b, c, e) ** 2 for a in I4 for b in I4 for c in I4 for e in I4)
assert all(abs(sum(Riem(c, a, c, b) for c in I4) + Ric[a][b]) < 1e-12 for a in I4 for b in I4)   # sign convention only
C2 = Riem2 - 2 * dot(Ric, Ric) + R * R / 3
assert abs(C2 - 0.5 * Q2 ** 2 * hP2h) < 1e-12                         # Weyl^2 term
# the identity of Step 2, with arbitrary numbers for Lambda0, kappa, F_C, F_R
L0, kap, FC, FR = 0.7, 1.3, -0.4, 0.9
def K(h, withL=True):
    p2, p0 = P2(h), P0(h)
    out = [[kap / 2 * Q2 * (p2[a][b] - 2 * p0[a][b]) + Q2 ** 2 * (FC * p2[a][b] + 6 * FR * p0[a][b]) for b in I4] for a in I4]
    if withL:
        out = [[out[a][b] + L0 * (0.25 * d(a, b) * tr(h) - 0.5 * h[a][b]) for b in I4] for a in I4]
    return out
lhs = div(K(h)); rhs = [-0.5 * L0 * (Qh[b] - 0.5 * Q[b] * tr(h)) for b in I4]
assert all(abs(lhs[b] - rhs[b]) < 1e-12 for b in I4)
assert all(abs(x) < 1e-12 for x in div(K(h, False)))                   # K_T is transverse
# Step 3: det g equal to 1 means tr h = (1/2) h.h at second order; the Lambda0 terms then cancel
a0 = sym(); t0 = tr(a0) / 4
a0 = [[a0[i][j] - t0 * d(i, j) for j in I4] for i in I4]
for eps in (1e-2, 1e-3):
    A = [[eps * a0[i][j] for j in I4] for i in I4]
    A2 = [[sum(A[i][c] * A[c][j] for c in I4) for j in I4] for i in I4]
    A3 = [[sum(A2[i][c] * A[c][j] for c in I4) for j in I4] for i in I4]
    hh = [[A[i][j] + A2[i][j] / 2 + A3[i][j] / 6 for j in I4] for i in I4]   # exp(A) - 1 to third order
    lam = 0.5 * tr(hh) + tr(hh) ** 2 / 8 - 0.25 * dot(hh, hh)
    assert abs(tr(hh) - 0.5 * dot(hh, hh)) < 5 * eps ** 3 and abs(lam) < 5 * eps ** 3
# Step 3: volume-preserving gauge transformations are tracefree and annihilated by K_T
xi = [rnd(-1, 1) for _ in I4]; s = sum(Q[a] * xi[a] for a in I4) / Q2
xi = [xi[a] - s * Q[a] for a in I4]
dh = [[Q[a] * xi[b] + Q[b] * xi[a] for b in I4] for a in I4]
assert abs(tr(dh)) < 1e-12 and abs(dot(h, K(dh, False))) < 1e-12
# Step 4: divergence of the tracefree part of K_T h is -(1/4) Q tr(K_T h)
v = K(h, False); tv = tr(v)
vt = [[v[a][b] - 0.25 * d(a, b) * tv for b in I4] for a in I4]
assert all(abs(div(vt)[b] + 0.25 * Q[b] * tv) < 1e-12 for b in I4)
# Independent test: the quadratic action built from the curvatures, no projectors; K h by differencing it
def S2(m):
    Qm = [sum(Q[c] * m[c][b] for c in I4) for b in I4]
    Rc = [[0.5 * (-Q[a] * Qm[b] - Q[b] * Qm[a] + Q2 * m[a][b] + Q[a] * Q[b] * tr(m)) for b in I4] for a in I4]
    Rs = tr(Rc)
    Rm = lambda a, b, c, e: 0.5 * (Q[b] * Q[c] * m[a][e] + Q[a] * Q[e] * m[b][c] - Q[a] * Q[c] * m[b][e] - Q[b] * Q[e] * m[a][c])
    W2 = sum(Rm(a, b, c, e) ** 2 for a in I4 for b in I4 for c in I4 for e in I4) - 2 * dot(Rc, Rc) + Rs * Rs / 3
    mG = dot(m, Rc) - 0.5 * tr(m) * Rs
    return L0 * (tr(m) ** 2 / 8 - 0.25 * dot(m, m)) + kap / 2 * mG + FR * Rs * Rs + FC * W2
def grad(m, t=0.5):                        # exact for a quadratic form
    out = [[0.0] * 4 for _ in I4]
    for a in I4:
        for b in range(a, 4):
            up = [row[:] for row in m]; dn = [row[:] for row in m]
            for (i, j) in {(a, b), (b, a)}:
                up[i][j] += t; dn[i][j] -= t
            g1 = (S2(up) - S2(dn)) / (2 * t)
            out[a][b] = out[b][a] = g1 if a == b else g1 / 2
    return out
Kh = grad(h); Kf = K(h)
assert all(abs(Kh[a][b] - Kf[a][b]) < 1e-10 for a in I4 for b in I4)   # the projector form of Result 1
dK = div(Kh)
assert all(abs(dK[b] - rhs[b]) < 1e-10 for b in I4)                    # the Ward identity on the explicit variation
assert max(abs(x) for x in rhs) > 1e-3                                  # and its right-hand side is not zero
# sqrt(det(1 + h)) to second order, from the determinant itself
def det(m):
    m = [row[:] for row in m]; out = 1.0
    for i in I4:
        piv = max(range(i, 4), key=lambda r: abs(m[r][i]))
        if piv != i:
            m[i], m[piv] = m[piv], m[i]; out = -out
        out *= m[i][i]
        for r in range(i + 1, 4):
            fct = m[r][i] / m[i][i]
            m[r] = [m[r][c] - fct * m[i][c] for c in I4]
    return out
for eps in (1e-2, 1e-3):
    root = det([[d(a, b) + eps * h[a][b] for b in I4] for a in I4]) ** 0.5
    assert abs(root - (1 + eps * tr(h) / 2 + eps ** 2 * (tr(h) ** 2 / 8 - 0.25 * dot(h, h)))) < 20 * eps ** 3
assert abs(74 / (192 * 3.141592653589793 ** 2) - 1 / (16 * 3.141592653589793) * 74 / (12 * 3.141592653589793)) < 1e-15
```

## What it changes

- **`requirements.md`, row 6.** "The Ward identity for volume-preserving diffeomorphisms at one loop" is shown for matter loops. With the photon result of `development/photon-dispersion.md`, the row's status can be "partly"; what is left is the metric's own loop and kill condition 4.
- **`development/vacuum-term.md`**: Step 3 is the same cancellation seen at the level of the self-energy; no number changes.
- **`scorecard/graviton-mass.md`** says the massless pole "relies on the cutoff being covariant, which is an assumption". For matter loops the proper-time cutoff is covariant by construction (Step 2); the assumption that remains is that a physical structure implements it. Verdict unchanged.
- No kill condition fires.

## What was tried and not done

- Not done: the items of Step 5; the identity on a curved background; the explicit form factors (they are in `kernel_poles.py` and do not enter the identity).
- No paper was opened: the calculation is linear algebra on the form of the induced action already in the repository.
- The project checker was not run; the block runs in my own script. Its test tensors are fixed pseudo-random numbers generated in the block, with no import.

## Review notes

1. (Coordinator, 5 December 2026.) The identity of Step 2 was rederived independently: invariance of Γ at first order in h, with tadpole t = ½Λ₀δ and δg = ∂ξ + ∂ξ + ξ·∂h + h∂ξ + h∂ξ, gives t·δ⁽¹⁾h + (Kh)·δ⁽⁰⁾h = 0, which is the stated contact term. The check block passes the project checker.

## Sources

`proposals/zero-action-gravity/proposal.md` (revision 4: rule 2, kill condition 4), `requirements.md` (row 6), `attacks/codinhood-4.md`, `attacks/codinhood-5.md`, `kernel_poles.py` (read), `development/vacuum-term.md`, `development/kernel-poles-g16.md`, `scorecard/graviton-mass.md`. Disclosure: I wrote all of these.
