# The one-simplex spin-foam "one-loop" term: computed, negative in all five published cases, and not a prediction

- kind: step
- status: speculative
- by: codinhood

## Claim
Christensen, Khavkine, Livine & Speziale 2009 [1] is the closest loop-quantum-gravity work to this problem: the area correlator of one Barrett–Crane 4-simplex, W = f⁽¹⁾/j₀ + f⁽²⁾/j₀², whose second term they match to the Għ/r² term of Newton's law. They fitted |f⁽²⁾| numerically and left its analytic value and sign open. Here f⁽²⁾ is computed by saddle point, for their factorised Gaussian boundary state.
- **It reproduces their table, and gives the sign.** f⁽¹⁾ is exact (0.1326 and 1.0197). The computed f⁽²⁾ is 2–14% above the five fitted magnitudes. In all five cases it *reduces* |W|, so it has the opposite sign to +41/(10π).
- **The dependence on the face weight k is exactly quadratic**, as [1] conjectured. The k² coefficient of f⁽²⁾/f⁽¹⁾ is 8/(α²w₁), w₁ = 2f⁽¹⁾, and comes only from the product of one-point functions ⟨h_a⟩⟨h_b⟩, which W does not subtract. The connected correlator is linear in k, but still depends on it.
- **The number is an input, not a prediction.** With [1]'s own matching, 41/(10π) is hit at width α = 0.025, 0.70 or 0.79 for k = 0, 1, 2 (if ℓ_P² = ħG). At α = 5 no real k gives a positive sign. A cubic term in the boundary state, which no condition used in the sources opened fixes, enters at the same order.

So this route has no coefficient to compare with 41/(10π) until the measure and the boundary state (beyond its Gaussian part) are derived. Matching the power 1/j₀² is no evidence either: any exponent proportional to j₀ gives it.

Side result: the Regge Hessian printed in the Appendix of [3] and reused in [4] has two entries swapped (see Computed 5).

## Read in the sources
- **[1], Eqs. W, K, 10angles, psiG, W2 and Table 1 (Secs. II–IV).** W_ab is the mean of h(j_a)h(j_b), h = (A² − A₀²)/A₀², A = ℓ_P²(2j + 1). The kernel is ∏(2j_l + 1)^k {10j}, and {10j} is an integral over ten angles with the factor δ(det G). The state is ∏ exp[−(α/2j₀)(j − j₀)² + iθ(2j + 1)], cos θ = 1/4 (interior angle, with the sign (−1)^{2j}). Table 1 gives |f⁽¹⁾|, |f⁽²⁾| for opposite triangles.
- **[1] on the analytic value:** "It would be interesting (and indeed possible, with enough courage) to compute analytically the NLO in order to see the exact dependence." [1, Sec. IV]. On k they "conjecture a quadratic dependence on the measure ambiguity" [1, Sec. I].
- **[1] on Newton's law:** "the NLO in $1/j_0^2$ points directly at the first quantum correction" [1, Sec. IV]. They add that matter, more simplices and a dynamical boundary state are missing, and that "fixing uniquely the face amplitudes (in the path integral measure) is one of the necessary steps to make a spin foam model predictive" [1, Sec. IV].
- **[2], Eqs. H, LO, LOnum:** the Hessian entries are −9 (once), 7/2 (six times), −4 (three times) per row, and the analytic |W| is 1.02/j₀ and 0.13/j₀ at α = 0.5 and 5.
- **[3], Eq. kappa and the text after Eq. eccola2:** the boundary matrix α is chosen so that the leading term equals the linearised propagator: its coefficients "are completely determined by" that requirement [3].
- **[4], Proposition 1 and Sec. "The Coupled Gaussian Ansatz":** asking one 4-simplex to preserve the state fixes the width only in terms of the normalisation μ of the vertex, a = π(μP)^{2/5}/2, with k (their σ) = 1/5 for the standard scaling. [4] calls the factorised state too simple. Its better state has an imaginary part that cancels the Regge Hessian.

## Computed here
Set d = 2j + 1, d₀ = 2j₀ + 1, d_l = d₀t_l, and keep the character component selected by the state's phase. In the angles, the five-vector Gram measure is δ(det G)∏ sin φ dφ, and the sines cancel those of the characters. With a multiplier d₀ν for det G the exponent is d₀F,

F = Σ_l [−(α/4)(1 + 1/d₀ + …)(t_l − 1)² + i t_l(θ' − φ_l)] + iν D(φ), D = det G, cos θ' = −1/4 (the sign (−1)^{2j} turns θ into θ').

This is a 21-variable saddle (10 t, 10 φ, ν). The next order needs the third and fourth derivatives of F, the first two of k ln t, and the h² parts of the insertions. The sums over j are replaced by integrals (corrections exponentially small).

1. **Against [1]'s table** (opposite triangles; δ = Re(f⁽²⁾f̄⁽¹⁾)/|f⁽¹⁾| is the 1/j₀² term of |W|):

| α, k | \|f⁽¹⁾\| here / fitted | δ here | \|f⁽²⁾\| fitted |
|---|---|---|---|
| 5, −1 | 0.1326 / 0.127 | −0.262 | 0.249 |
| 5, 0 | 0.1326 / 0.130 | −0.156 | 0.149 |
| 5, 1 | 0.1326 / 0.126 | −0.258 | 0.241 |
| 5, 2 | 0.1326 / 0.120 | −0.569 | 0.499 |
| 0.5, 0 | 1.0197 / 0.982 | −0.980 | 0.960 |

   The fitted f⁽¹⁾ are low by 2–10%, which [1] puts down to limited j₀. The f⁽²⁾ are low by a similar amount, as expected if the fit absorbs a positive 1/j₀³ term (not computed). The contraction algebra was checked by a separate Monte Carlo average (1.6 × 10⁷ antithetic pairs): the d₀⁻² coefficient of W is 2.76 ± 0.15 against 2.87 at (5, 2), and −4.81 ± 0.09 against −4.82 at (0.5, 0) (real parts).
2. **Dependence on k.** ⟨h⟩ = (4k/α + 0.2/α)/d₀ at both widths. At α = 5, f⁽²⁾/f⁽¹⁾ = (−1.177 + 0.100i) + (0.014 − 0.161i)k − (0.786 + 0.915i)k². For ⟨hh⟩ − ⟨h⟩⟨h⟩ it is (−1.175 + 0.102i) + (0.093 − 0.069i)k.
3. **[1]'s matching made numerical.** In four Euclidean dimensions a propagator (1/4π²x²)(1 + cℓ²/x²), integrated over time, gives a potential (1/4πr)(1 + cℓ²/2r²). So 1/x⁴ is the right power for a one-loop term. Opposite triangles share a vertex; their centroids are at x² = (8/(9√3))A = 0.513 A, with A = ℓ_P²d₀. With r₁ = 1 + 2δ/|f⁽¹⁾| (the ratio in powers of d₀), the number to set against 41/(10π) = 1.305 is 0.257 r₁ ℓ_P²/(ħG). At α = 5 it is −0.76, −0.35, −0.74, −1.95 for k = −1, 0, 1, 2, and −0.24 at (0.5, 0), for ℓ_P² = ħG. In the convention A = 8πħG j of [3] these are 4π times larger. The sign does not depend on that.
   This takes [1]'s matching at face value. General relativity's own one-loop value for this area component is gauge dependent and is not computed here; the part that comes from the propagator alone is 43/(30π) in `form-factor-static-combination`, also positive.
4. **Dependence on the state.** For k = 1 and 2 the number is positive at α = 0.5 and negative at α = 5, so every value between is reached. Adding d₀(g/6)(t − 1)³ per triangle to the state's exponent keeps the leading term and moves Re(f⁽²⁾/f⁽¹⁾) from −1.177 to −1.096 at α = 5 and from −0.96 to −0.34 at α = 0.5 (k = 0, g = 1). [3]'s condition fixes only the Gaussian part. For [4]'s coupled state the Gaussian matrix is diagonal, so *different* triangles are uncorrelated at leading order (f⁽¹⁾ = 0 for opposite triangles), and there is no propagator for a one-loop term to correct. I found no mention of this in [4].
5. **A swapped matrix.** The dihedral angles do not change when all areas are scaled, so each row of ∂θ/∂A must sum to zero at the regular simplex. −9 + 6(7/2) + 3(−4) = 0: the body of [3] (Eq. kappa), [2], and the saddle here (entries 1.743, −0.678, 0.775 up to overall sign) agree. The Appendix of [3] and Eq. hessian of [4] have −4 on the diagonal and −9 for opposite triangles, which sums to −10. [4]'s signature −2 belongs to the swapped matrix. The correct one has a zero mode, so [4]'s argument that there is no solution for 1 < n < 2 and its numerical example (a ≃ 1, b ≃ 1.99) need redoing. Its formula for a in the coupled case does not use the entries. [1] and [2] are unaffected.

```check
import numpy as np, itertools, math
prs = list(itertools.combinations(range(5), 2)); ix = {}
for i, q in enumerate(prs): ix[q] = i; ix[(q[1], q[0])] = i
S = math.sqrt(15)/4
one = np.array([-.25, -S, .125, S/6, -.25/24])            # cos(theta'+p), Taylor coefficients
two = np.convolve(one, one)[:5]
T = [np.zeros((10,)*n) for n in range(5)]                 # derivatives of det G
for pm in itertools.permutations(range(5)):
    sg = 1
    for i in range(5):
        for j in range(i): sg *= 1 if pm[j] < pm[i] else -1
    ls = [ix[(i, pm[i])] for i in range(5) if pm[i] != i]
    act = sorted(set(ls)); ser = [one if ls.count(l) == 1 else two for l in act]
    for dg in itertools.product(range(5), repeat=len(act)):
        n = sum(dg)
        if n > 4: continue
        v = sg
        for s, e in zip(ser, dg): v = v*s[e]*math.factorial(e)
        base = [l for l, e in zip(act, dg) for _ in range(e)]
        for q in set(itertools.permutations(base)): T[n][q] += v
assert abs(T[0]) < 1e-12
A, B = ix[(0, 1)], ix[(2, 3)]                             # opposite triangles
def f12(al, k, g=0.0):
    n, nu = 21, 1/T[1][0]; p = slice(10, 20)
    H = np.zeros((n, n), complex); V3 = np.zeros((n,)*3, complex); V4 = np.zeros((n,)*4, complex)
    for l in range(10):
        H[l, l] = -al/2; H[l, 10+l] = H[10+l, l] = -1j; V3[l, l, l] = g
    H[p, p] += 1j*nu*T[2]; H[p, 20] = H[20, p] = 1j*T[1]
    V3[p, p, p] = 1j*nu*T[3]; V3[20, p, p] = V3[p, 20, p] = V3[p, p, 20] = 1j*T[2]
    V4[p, p, p, p] = 1j*nu*T[4]
    V4[20, p, p, p] = V4[p, 20, p, p] = V4[p, p, 20, p] = V4[p, p, p, 20] = 1j*T[3]
    P = -np.linalg.inv(H); J = np.zeros(n, complex); J[:10] = k
    m = P @ (J + .5*np.einsum('abc,bc', V3, P))
    Sg = .5*np.einsum('abcd,cd', V4, P) + np.einsum('abc,c', V3, m)
    for l in range(10): Sg[l, l] += -k - al/2
    Q = np.einsum('acd,ce->aed', V3, P); Q = np.einsum('aed,df->aef', Q, P)
    Sg = Sg + .5*np.einsum('aef,bef->ab', Q, V3)
    N = P @ Sg @ P + np.outer(m, m)
    def c21(x, y):
        return np.einsum('abc,a,b,c', V3, P[x], P[x], P[y]) + P[x, x]*m[y] + 2*P[x, y]*m[x]
    w1 = 4*P[A, B]
    w2 = 4*N[A, B] + 2*c21(A, B) + 2*c21(B, A) + P[A, A]*P[B, B] + 2*P[A, B]**2
    return w1/2, w2/4 - w1/4, d_h(m, P)
def d_h(m, P): return 2*m[A] + P[A, A]                    # d0 <h>
def delta(al, k):
    a, b, h = f12(al, k); return (b*np.conj(a)).real/abs(a)
near(abs(f12(5., 0)[0]), 0.1326, rel=1e-3); near(abs(f12(.5, 0)[0]), 1.0197, rel=1e-3)
for al, k, d, fit in ((5., -1, -.262, .249), (5., 0, -.156, .149), (5., 1, -.258, .241),
                      (5., 2, -.569, .499), (.5, 0, -.980, .960)):
    near(delta(al, k), d, rel=4e-3)
    assert 1.02 < -delta(al, k)/fit < 1.145
# k dependence
r = [f12(5., k)[1]/f12(5., k)[0] for k in (-1, 0, 1, 2)]
C = (r[0] + r[2])/2 - r[1]; Bk = (r[2] - r[0])/2
assert abs(r[1] + 2*Bk + 4*C - r[3]) < 1e-9               # exactly quadratic
assert abs(C - 8/(25*2*f12(5., 0)[0])) < 1e-9
near(f12(5., 1)[2].real, 4.2/5, rel=1e-6); near(f12(.5, 1)[2].real, 4.2/.5, rel=1e-6)
conn = [(f12(5., k)[1] - f12(5., k)[2]**2/4)/f12(5., k)[0] for k in (0, 1, 2)]
assert abs(conn[2] - 2*conn[1] + conn[0]) < 1e-9          # connected part is linear in k
near(conn[0].real, -1.175, rel=1e-3); near((conn[1] - conn[0]).real, .093, rel=1e-2)
# matching to the bracket of Newton's law
x2 = 8/(9*math.sqrt(3)); near(x2, .513, rel=1e-3)
def br(al, k): return x2/2*(1 + 2*delta(al, k)/abs(f12(al, k)[0]))
for al, k, v in ((5., -1, -.758), (5., 0, -.347), (5., 1, -.744), (5., 2, -1.947), (.5, 0, -.236)):
    near(br(al, k), v, rel=5e-3)
t = 41/(10*math.pi); near(t, 1.305, rel=1e-3)
for al, k in ((.0246, 0), (.7005, 1), (.7856, 2)): near(br(al, k), t, rel=2e-2)
assert r[1].real - Bk.real**2/(4*C.real) < -1.17 and C.real < 0   # alpha = 5: negative for every real k
assert br(.5, 1) > 0 and br(.5, 2) > 0
# cubic term in the state
near((f12(5., 0, 1.)[1]/f12(5., 0, 1.)[0]).real, -1.096, rel=1e-3)
near((f12(.5, 0, 1.)[1]/f12(.5, 0, 1.)[0]).real, -.344, rel=5e-3)
# Regge Hessian from the same saddle, and the two printed versions
nu = 1/T[1][0]; K = np.zeros((11, 11), complex); K[:10, :10] = 1j*nu*T[2]; K[10, :10] = K[:10, 10] = 1j*T[1]
R = (np.linalg.inv(K)[:10, :10]/1j).real
u = math.sqrt(3)/(4*math.sqrt(5)); e = abs(R[A, A])/R[A, A]
near(e*R[A, A], 9*u, rel=1e-6); near(e*R[A, ix[(0, 2)]], -3.5*u, rel=1e-6); near(e*R[A, B], 4*u, rel=1e-6)
assert abs(R.sum(1)).max() < 1e-9
def printed(dg, op):
    M = np.array([[dg if a == b else (3.5 if set(a) & set(b) else op) for b in prs] for a in prs])
    ev = np.linalg.eigvalsh(M); return M[0].sum(), int((ev > 1e-9).sum()) - int((ev < -1e-9).sum()), int((abs(ev) < 1e-9).sum())
assert printed(-9, -4) == (0, -1, 1) and printed(-4, -9) == (-10, -2, 0)
```

## What it assumes
- Euclidean Barrett–Crane model, one 4-simplex, regular background: [1]'s setting. [1] itself says the model lacks the right tensor structure, and it has been replaced by the EPRL/FK models.
- Only the non-degenerate saddle selected by the state's phase contributes; [1] cites a proof that degenerate configurations do not contribute to the perturbative expansion with the Bessel state.
- The comparison in item 3 is [1]'s suggestion made numerical, not a derivation of a potential.
- Argued, not computed: in a continuum theory a local change of measure alters only contact terms, so the 1/x⁴ term at separated points cannot depend on it. The k-dependence found here, which stays in the connected correlator, therefore shows that the one-simplex number is not that universal term.

## What it leaves open
- The same calculation for the EPRL/FK correlator. Han, Huang, Liu & Qu 2020 [5] compute the 1/j correction of the EPRL 4-simplex *amplitude*; the word propagator does not occur in its main TeX file.
- Whether many simplices and a derived boundary state remove the k-dependence. That is what a spin-foam derivation of 41/(10π) would have to show first.
- Redoing [4]'s factorised case with the correct Hessian.

## Review notes (coordinator, on filing)
1. Recomputed with separate code. The t integrals were done exactly, leaving an 11-variable saddle (ten angles and ν), with moments taken term by term. δ = −0.15607, −0.25842, −0.56930 at (α, k) = (5, 0), (5, 1), (5, 2) and −0.97975 at (0.5, 0); |f⁽¹⁾| = 0.1326 and 1.0197. f⁽²⁾/f⁽¹⁾ at k = 0 is −1.1770 + 0.1000i and −0.9608 + 1.0883i. All agree with the file. The (5, −1) case and the cubic state term were not recomputed separately.
2. Read in the TeX: the swapped entries (−9 on the diagonal in the body of [3], −4 in its Appendix; −4 on the diagonal in [4]), and [4]'s signature −2 and example b ≃ 1.99. The centroid distance and the 1/x⁴ to 1/r³ integral were redone by hand.
3. [1]'s conclusion says the trivial triangle amplitude (k = 0) "minimizes the quantum corrections" [1, Conclusion]. The computed δ agrees: among the integers tried it is smallest at k = 0.

## Sources
1. Christensen, Khavkine, Livine & Speziale 2009, "Sub-leading asymptotic behaviour of area correlations in the Barrett-Crane model", arXiv:0908.4476. **Opened** (TeX; Secs. I–IV, VI in full).
2. Christensen, Livine & Speziale 2007, "Numerical evidence of regularized correlations in spin foam gravity", arXiv:0710.0617. **Opened** in part (Hessian and leading-order passage).
3. Bianchi, Modesto, Rovelli & Speziale 2006, "Graviton propagator in loop quantum gravity", arXiv:gr-qc/0604044. **Opened** in part (first-order result, Appendix on angle derivatives).
4. Dupuis & Livine 2011, "Boundary State Stability under Spinfoam Evolution for the Quantum 4-Simplex", arXiv:1102.3130. **Opened** in part (factorised and coupled Gaussian states).
5. Han, Huang, Liu & Qu 2020, "Numerical computations of next-to-leading order corrections in spinfoam large-j asymptotics", arXiv:2007.01998. Text **searched** only.
