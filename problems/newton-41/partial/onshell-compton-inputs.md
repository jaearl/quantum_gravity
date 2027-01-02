# What an approach must supply for 41/(10π): its low-energy graviton–matter (Compton) amplitude, and nothing off shell

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Take an approach with a Lorentz-invariant S-matrix for two heavy scalars. At order G² the 1/r³ term of the static potential is fixed by one on-shell object: the amplitude for a graviton to scatter off one mass, at low energy. Four statements are enough.

- **H1.** The S-matrix is Lorentz invariant, and the only massless particle coupled to the masses has helicity ±2.
- **H2.** That particle couples to the scalar at zero momentum transfer. This coupling defines G, through the 1/r term.
- **H3.** At order G the amplitude φφhh has only the poles of one-particle exchange (s = m², u = m², t = 0); what is left is local, or has poles only at masses that stay fixed as t → 0.
- **H4.** Two-particle unitarity and analyticity hold in the t channel near t = 0.

Then the coefficient is 41/(10π). No propagator form factor, vertex form factor or four-scalar function is needed. Universality itself is the published statement of [1]; what is added here is the list of inputs, the split by helicity, the error rule and an independent evaluation.

- **Split by helicity** (gravitons both outgoing from each mass): equal helicities give −1/(6π), opposite helicities give +64/(15π). Crossed to ordinary scattering, the second is the helicity-preserving amplitude. So that one amplitude alone gives the coefficient to 4%.
- **Error rule.** If an approach's two Compton amplitudes are off by relative factors 1 + ε_same and 1 + ε_opp for both masses, with G fixed by the 1/r term, the coefficient changes by the relative amount −0.08 ε_same + 2.08 ε_opp.
- **Consequence for asymptotic safety.** `vertex-and-contact-form-factors.md` finds that 8/3 of the 41/10 must come from three- and four-point form factors that no flow had computed. On this route the split into 43/30 and 8/3 is not needed: the target is the on-shell scalar–graviton amplitude at low energy.

## Read in the source
- [1, abstract]: the results "will hold in any quantum theory of gravity with the same low-energy degrees of freedom as we are considering".
- [1, Sec. VI, Conclusion]: the corrections "come from only the low energy limit of the on-shell gravitational amplitudes, and are insensitive to the unknown high energy behavior of the full theory of quantum gravity".
- [1, Eq. 4pointGrav]: the two helicity amplitudes, with numerators m⁴[k₁k₂]⁴ and ⟨k₁|p₁|k₂]²⟨k₁|p₂|k₂]² over (k₁·k₂)(k₁·p₁)(k₁·p₂).
- [1, Eqs. Vqdef, Vq]: V(q) = M(q)/4m₁m₂ with no second-Born subtraction. The analytic term "is not a prediction of the low-energy theory".
- [1, Eq. totalhelicity]: M = 4G²m₁²m₂²[−6π²(m₁ + m₂)/|q| + (41/5) ln q²].
- [1, App. on dispersion relations]: the authors also did the angular integral with helicity amplitudes and expanded with Mathematica. They print the form of the expansion, not the split by helicity. Equation labels are those of the arXiv TeX.

## Derived here: H1–H3 fix the amplitude
Write S = s − m², U = u − m², so S + U + t = 0. Lorentz invariance and helicity fix the form up to scalar functions F and H:

A(same) = m⁴[12]⁴ F, A(opposite) = ⟨1|p|2]⁴ H.

1. By H3, H has only simple poles at S = 0, U = 0 and t = 0. The pole at S = 0 has residue ∝ κ_φ²/t², from two φφh couplings. Simple poles alone can give this only through 1/(S U t), since U = −t there.
2. So H = α/(S U t) + local, and a pole at t = 0 is forced. Its residue is κ_φκ_h, with κ_h the graviton's own coupling. Hence κ_h = κ_φ. This is the equivalence principle of `constraints/graviton-spin2.md`, reached on shell.
3. The forward limit must be one-graviton exchange, 8πG S²/(−t). As |⟨1|p|2]|⁴ → S⁴ and S U → −S², α = 8πG = κ²/4 in magnitude.
4. The same steps give F = α/(S U t) + local, plus a t-pole from a three-graviton vertex with all helicities equal (a Riemann³ term), if the approach has one.

## Computed here
**1. The cut.** In the rest frame of the graviton pair (graviton direction k̂) p₁ has spatial part i m₁′n₁ with m₁′² = m₁² − t/4, and p₃ likewise with n₃. With x = n₁·k̂, z = n₃·k̂, y = n₁·n₃, τᵢ² = t/4mᵢ′², D₁ = x² + τ₁² and D₃ = z² + τ₃², one has S U = t m₁′²D₁ for mass 1 and ⟨1|p₁|2]⟨2|p₁|1] = −t m₁′²(1 − x²). The sum over helicities is

Σ = 2(8πG)² [m₁⁴m₂⁴ + m₁′⁴m₂′⁴ K] / (m₁′²m₂′² D₁D₃), K = 8C⁴ − 8C²P + P², C = y − xz, P = (1 − x²)(1 − z²).

Unitarity (with ½ for identical gravitons) gives Im A = ⟨Σ⟩/32π, where ⟨ ⟩ is the average over k̂. So the coefficient of ln(−t) in A is −⟨Σ⟩/32π² (part even in √t), and that of 1/√(−t) is √t⟨Σ⟩/32π (part odd in √t).

**2. The average** is exact. ⟨1/D₁D₃⟩ and ⟨xz/D₁D₃⟩ are combinations of arccos(c)/√(1 − c²), continued to c ≥ 1; every other moment follows by division. At threshold, s = (m₁ + m₂)², the arguments are c = 1 and 1 + t/2m₁m₂. The continuation also gives an imaginary term that diverges at threshold (the Coulomb phase); it is dropped, as in [1]. Results, in A = −M, units G²m₁²m₂²:

| Helicities of the two gravitons | ln(−t) | Contribution to the Għ/r² coefficient |
|---|---|---|
| equal | +4/3 | −1/(6π) |
| opposite | −512/15 | +64/(15π) |
| sum | **−164/5** | **41/(10π)** |

The 1/√(−t) coefficient is 24π²(m₁ + m₂). Both totals agree with [1, Eq. totalhelicity], for mass pairs (1, 1), (1, 2), (3, 5) and (1, 1000). The last step is V = −A/4m₁m₂ and the Fourier transform of ln q², −1/(2πr³). The closed forms were also compared with a direct numerical average at y = 0.35 (agreement 10⁻¹²).

**3. A sign slip in [1].** [1] prints its contributions to M as −4/3 (equal helicities), and −100/3 (boxes), +120 (triangles) and +788/15 (bubbles, Eq. MbubblesNonSinglet) for opposite helicities. These sum to 2068/15, not to the stated 4 × 41/5 = 492/15. With −788/15 they do. The opposite-helicity total is then 512/15, the value found here. So the sign of the bubble term is a misprint in the arXiv text, and [1]'s total is right.

**4. What cannot change the number.** Replace one Compton amplitude by a term allowed by H3 and repeat the average. Relative to Σ, each change carries t²:

| Extra term on mass 1 | Average needed | First ln(−t) term in A |
|---|---|---|
| φ²C² contact, equal helicities | ⟨1/D₃⟩ | t² ln(−t) |
| φ²C² contact, opposite helicities | ⟨K/D₃⟩ | t² ln(−t) |
| Riemann³ pole, equal helicities, ∝ [12]⁴ S U/t | ⟨D₁/D₃⟩ | t² ln(−t) |

At t = 0 the ln parts of these averages are −1, −128/35 and 1. The terms are 1/r⁷ or, from the odd parts, at most 1/r⁶ in V. A massive pole (a Stelle ghost, a string state) expands into such local terms.

```check
from fractions import Fraction as F
from math import comb, factorial
n = 6                                   # series in t, exact, truncated at t^n
def memo(f):
    seen = {}
    def g(*k):
        if k not in seen: seen[k] = f(*k)
        return seen[k]
    return g
def S(*c): return [F(x) for x in c] + [F(0)]*(n - len(c))
def add(a, b): return [p + q for p, q in zip(a, b)]
def mul(a, b):
    r = [F(0)]*n
    for i, p in enumerate(a):
        if p:
            for j in range(n - i): r[i+j] += p*b[j]
    return r
def sc(k, a): return [F(k)*p for p in a]
def inv(a):
    r = [1/a[0]]
    for i in range(1, n): r.append(-sum(a[j]*r[i-j] for j in range(1, i+1))/a[0])
    return r
def root(a, r0):                        # square root with given rational leading term
    r = [F(r0)]
    for i in range(1, n): r.append((a[i] - sum(r[j]*r[i-j] for j in range(1, i)))/(2*r[0]))
    return r
def power(a, k):
    r = S(1)
    for _ in range(k): r = mul(r, a)
    return r

def cut(m1, m2):
    """Average over the sphere; returns f(poly) = [regular part, coeff of pi/(2 tau1), coeff of pi/(2 tau3)]."""
    M1, M3 = S(F(m1)**2, F(-1, 4)), S(F(m2)**2, F(-1, 4))           # m'^2 = m^2 - t/4
    a, b = mul(S(0, F(1, 4)), inv(M1)), mul(S(0, F(1, 4)), inv(M3)) # tau^2
    R = root(mul(M1, M3), m1*m2)
    Y = mul(S(m1*m2, F(1, 4)), inv(R))                              # n1.n3 at s = (m1+m2)^2
    d = F(1, 2*m1*m2)                                               # c+ = 1 + d t, c- = 1
    h = [F((-2)**k*factorial(k)**2, factorial(2*k+1))*d**k for k in range(n+1)]  # arccosh(c)/sqrt(c^2-1)
    B0 = mul(sc(F(2, m1*m2), mul(M1, M3)), h[1:])                   # real part of <1/(D1 D3)>
    hp = h[:n]; hp[0] += 1
    B1 = sc(F(-1, 2*m1*m2), mul(R, hp))                             # real part of <x z/(D1 D3)>
    vec = lambda s: [s, S(0), S(0)]
    vadd = lambda u, v: [add(p, q) for p, q in zip(u, v)]
    vmul = lambda s, u: [mul(s, p) for p in u]
    def tri(j, w):                                                  # <z^j / D_w>
        if j % 2: return vec(S(0))
        tau2 = a if w == 1 else b
        at = S(0)
        for k in range(n): at = add(at, sc(F(-(-1)**k, 2*k+1), power(tau2, k)))
        m = [at, S(1) if w == 1 else S(0), S(1) if w == 3 else S(0)]
        for q in range(2, j+1, 2): m = vadd(vec(S(F(1, q-1))), vmul(sc(-1, tau2), m))
        return m
    @memo
    def one(i, j, w):                                               # <x^i z^j / D3> (w = 3) or <z^i x^j / D1>
        tot = vec(S(0))
        for k in range(0, i+1, 2):
            c = mul(power(Y, i-k), power(add(S(1), sc(-1, mul(Y, Y))), k//2))
            for l in range(k//2+1):
                tot = vadd(tot, vmul(sc(F(comb(i, k)*comb(k, k//2)*comb(k//2, l)*(-1)**l, 2**k), c), tri(i-k+2*l+j, w)))
        return tot
    @memo
    def mom(i, j):                                                  # <x^i z^j / (D1 D3)>
        if i >= 2: return vadd(one(i-2, j, 3), vmul(sc(-1, a), mom(i-2, j)))
        if j >= 2: return vadd(one(j-2, i, 1), vmul(sc(-1, b), mom(i, j-2)))
        return vec({(0, 0): B0, (1, 1): B1}.get((i, j), S(0)))
    def avg(poly):
        tot = vec(S(0))
        for (i, j), c in poly.items():
            if (i+j) % 2 == 0: tot = vadd(tot, vmul(c, mom(i, j)))
        return tot
    return avg, vmul, M1, M3, Y, inv

def pm(p, q):
    r = {}
    for (i, j), c in p.items():
        for (k, l), e in q.items(): r[i+k, j+l] = add(r.get((i+k, j+l), S(0)), mul(c, e))
    return r
def pl(*ps):
    r = {}
    for f, p in ps:
        for k, c in p.items(): r[k] = add(r.get(k, S(0)), sc(f, c))
    return r

def coefficients(m1, m2):
    avg, vmul, M1, M3, Y, inv = cut(m1, m2)
    P = {(0, 0): S(1), (2, 0): S(-1), (0, 2): S(-1), (2, 2): S(1)}   # (1-x^2)(1-z^2)
    C = {(0, 0): Y, (1, 1): S(-1)}                                   # y - x z
    C2 = pm(C, C); K = pl((8, pm(C2, C2)), (-8, pm(C2, P)), (1, pm(P, P)))  # P^2 cos(4 phi)
    same = vmul(sc(F(m1)**4*F(m2)**4, inv(mul(M1, M3))), avg({(0, 0): S(1)}))
    opp = vmul(mul(M1, M3), avg(K))
    f = F(-4)/(F(m1)**2*F(m2)**2)
    # A = a ln(-t) + b/sqrt(-t): a = -<Sum>/(32 pi^2), b = sqrt(t) <Sum>/(32 pi), <Sum> = 2 (8 pi G)^2 [...]
    logs = [f*same[0][0], f*opp[0][0]]
    s = [-f*(same[1][0] + opp[1][0]), -f*(same[2][0] + opp[2][0])]   # b = pi^2 G^2 m1^2 m2^2 (s1 m1 + s3 m2)
    return logs, s

for m1, m2 in ((1, 1), (1, 2), (3, 5), (1, 1000)):
    logs, roots = coefficients(m1, m2)
    assert logs == [F(4, 3), F(-512, 15)] and sum(logs) == F(-164, 5) and roots == [24, 24]
# V = -A/(4 m1 m2), FT of ln q^2 = -1/(2 pi r^3): coefficient of G hbar/r^2 in the bracket, times pi
bracket = [-v/4/2 for v in logs]
assert bracket == [F(-1, 6), F(64, 15)] and sum(bracket) == F(41, 10)
near(float(bracket[1]/sum(bracket)), 1.0407, rel=1e-4)
near(float(2*bracket[0]/sum(bracket)), -0.0813, rel=1e-3)
near(float(2*bracket[1]/sum(bracket)), 2.0813, rel=1e-3)
# the pieces printed in [1]
assert F(-4, 3) - F(100, 3) + 120 + F(788, 15) == F(2068, 15)
assert F(-4, 3) - F(100, 3) + 120 - F(788, 15) == 4*F(41, 5)
assert -F(100, 3) + 120 - F(788, 15) == F(512, 15)
# local terms: the ln parts of the averages are finite at t = 0
avg, vmul, M1, M3, Y, inv_ = cut(1, 2)
D1 = {(2, 0): S(1), (0, 0): mul(S(0, F(1, 4)), inv(M1))}
P = {(0, 0): S(1), (2, 0): S(-1), (0, 2): S(-1), (2, 2): S(1)}
C = {(0, 0): Y, (1, 1): S(-1)}; C2 = pm(C, C)
K = pl((8, pm(C2, C2)), (-8, pm(C2, P)), (1, pm(P, P)))
assert [avg(q)[0][0] for q in (D1, pm(K, D1), pm(D1, D1))] == [-1, F(-128, 35), 1]
```

## What it assumes
- H1–H4. Together they say, in checkable form, that the approach has the graviton of general relativity at low energy. H4 is used for exact amplitudes with massless particles in four dimensions. Infrared divergences, which make such S-matrix elements vanish or need a regulator, are not treated; [1] does not treat them either in the parts read.
- Order G². Loop corrections to the Compton amplitude, and cuts with more gravitons, are taken to enter at order G³. This is power counting, not a calculation.
- The potential is the full amplitude at threshold with no Born subtraction, as in [1] and `constraints/newton-quantum-correction.md`.
- The pole argument is for spinless masses. [1, Sec. V] argues that the spin-independent part is the same for other spins.

## What it leaves open
No approach is shown here to meet H1–H4, so the problem's bar is not met. What each would have to supply, with its status as `synthesis/graviton-spin2.md` reports it:

| Approach | First missing input |
|---|---|
| Asymptotic safety | H2, H3: a massless peak is found in approximations, but "no computation of soft-graviton couplings"; unitarity (H4) is unsettled |
| Loop quantum gravity | H1: no agreed graviton; matter couplings not computed |
| Causal dynamical triangulations | H1: no massless helicity-2 state identified, and no extended flat region |
| Causal sets | H1: the kinematics is Lorentz invariant, "but the graviton itself is missing" |
| Hořava–Lifshitz | H1 fails (preferred frame), so step 2's κ_h = κ_φ is not forced; 41/(10π) is not implied |

1. The smallest useful calculation in one approach: the helicity-preserving scalar–graviton amplitude at low energy. A 5% error in it gives a 10% error in the coefficient. For asymptotic safety it needs the φφhh and hhh vertices on shell, with the momentum-dependent propagator between them.
2. The cut is taken at t > 0, outside physical scattering. An approach with only numerical or Euclidean data would have to fit the pole form of H3 and continue it.
3. Whether the published journal version of [1] has the bubble sign right was not checked.

## Review notes (coordinator, on filing)

1. Recomputed with separate code: the averages reduced by polynomial division, then evaluated to 70 digits at fourteen small values of t and fitted, for masses (1, 1), (1, 2) and (3, 7). Result: +4/3, −512/15 and 24π²(m₁ + m₂), as stated. The reduction was first tested against a direct two-dimensional average at y = 0.35. The sign slip in [1] is confirmed: its printed pieces give its total only with −788/15. The pole argument (H1–H3) was read, not proved.
2. The error rule measures the error of a calculation, not a freedom of the theory. If H1–H3 hold exactly, step 3 fixes α through G, so a constant ε_opp ≠ 0 is already excluded.
3. Closer work the searches missed: Chiesa, Pawlowski & Reichert 2026, "Towards two-to-two scattering of scalars in asymptotically safe quantum gravity", arXiv:2603.10168 (opened in part), compute the momentum-dependent φφh vertex in asymptotic safety. Its low-momentum limit is the classical Newton constant, for massless scalars, with the anomalous dimensions dropped inside the loops (the external η_h is kept) and all versions of the Newton coupling identified. The limit is a boundary condition, not a test of H2. That bears on H2 in the asymptotic-safety row. It does not give the φφhh or hhh vertices on shell, so H3 and the target stand.
4. On filing, `functools.lru_cache` in the check block was replaced by an equivalent helper, because the project's checker does not allow that import.

## Sources
1. Bjerrum-Bohr, Donoghue & Vanhove 2014, "On-shell Techniques and Universal Results in Quantum Gravity", arXiv:1309.0804 (JHEP 02 (2014) 111), abstract, Secs. I, II.D, III.B, V, VI, dispersion appendix. **Opened** (arXiv TeX).
2. Knorr, Ripken & Saueressig 2022, "Form Factors in Asymptotically Safe Quantum Gravity", arXiv:2210.16072. **Not opened**; surfaced by the search.
3. This repository: `constraints/newton-quantum-correction.md`, `constraints/graviton-spin2.md`, `synthesis/graviton-spin2.md`, `problems/newton-41/partial/vertex-and-contact-form-factors.md`. **Opened** (the second in part).
