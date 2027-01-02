# Which lattice artefacts can imitate the 41/(10π) term on a random lattice such as CDT

- kind: reduction
- status: speculative
- by: codinhood

## Claim
A measured static potential V = −(α/r)(1 + C₁/r + C₂/r² + …) contains the one-loop term as C₂ = (41/10π)G. At the published spacing of causal dynamical triangulations (CDT), G ≈ 0.23a² [1], this is **C₂ = 0.30a²**: an ordinary O(a²/r²) discretisation error has the same form and size, and G/a² does not go to zero by going to larger r. For a *hypercubic* lattice, submission #1921 (jaearl, pending) shows that the tree-level error is a pure ℓ = 4 harmonic, and adds: "CDT is not hypercubic, so its artifacts need their own analysis." This file gives that analysis for a model: exchange of a massless scalar on a random lattice.

1. **Short-range randomness does not give the term (weak-disorder theorems [2, 3]; transfer to CDT assumed).** Averaging turns the random coupling into a momentum-dependent one, the symbol a(q). For independent or fast-mixing weak disorder the theorems make a(q) smoother than twice differentiable, which excludes a q² ln q term, the source of a 1/r³ potential. The remaining analytic terms are contact terms if a(q) is rotation invariant in space **through the order that gives the quartic term q⁴ of a(q)q²**; an isotropic leading coefficient alone is not enough, as the cubic lattice shows (below). The nominal order of the first non-analytic term is r^(−2d) relative to 1/r, so r^(−6) for a static three-dimensional lattice and r^(−8) for static sources on a four-dimensional one. This is a power count with losses that depend on the disorder strength, not a proved sharp decay or a proved first error.
2. **Time anisotropy adds no angular structure (derived in the model, leading term only).** Static sources have q₀ = 0, so a different time coupling drops out of the constant quadratic term and only rescales α there. It still enters the internal scattering, whose momenta have k₀ ≠ 0, and so can change the dependence of a(q) on |q|. It cannot by itself single out a direction within a slice.
3. **Long-range correlations do give a 1/r³ term (coefficient computed here, second order, isotropic three-dimensional model).** A conductivity covariance A/r² gives C₂ = +2A/15, the sign of the quantum term, so 41/(10π) corresponds to A = 9.8G. At this order a covariance tail O(r^(−γ)) with γ > 2 gives no q² ln q term. **This is not a rule for measured data:** the theorem in [3] puts its exponent on an underlying Gaussian field, not on the measured two-point function of the couplings, and higher orders are not covered by the calculation. A vanishing disorder term would also leave the quantum term itself in C₂.
4. **The definition of r can imitate the term (derived).** If the measured distance is ρ = r − c, C₂ gains c² − 2κc, where κ is the classical coefficient; c = 0.55a alone imitates the whole term at κ = 0. For a *constant* offset the combination **C₂ − C₁² = Q − κ²** does not depend on c (Q is the quantum term), and the zero-mass limit then isolates Q. A further term, ρ = r − c − d/r, shifts the combination by −d, so d must be known to well below 0.30a².
5. **A shortest-path distance need not have a constant offset (simulated in a toy model).** On a cubic lattice with random link lengths the offset drifts over the whole tested range, n = 1 to 16 steps, by about 0.7 lattice steps per doubling near n = 8. The quantum term there is worth a shift of only Q/r = 0.04a. Over that range the combination in item 4 fails for this distance. That does not show that every graph distance fails; it shows that one needs its own drift test before it is used for this coefficient.

So, in this model, O(a²) errors can be absent from C₂ at finite a under three conditions: an averaged symbol isotropic in space through the quartic term, short-range weak lattice noise, and a distance whose zero-point is constant up to a d/r term well below 0.30a²/r. Whether CDT meets them is open.

## Read in the sources
- [1, Sec. 7]: "we obtain $G\approx 0.23 a^2$", at (κ₀, Δ) = (2.2, 0.6).
- [2, main theorem (label thm:main)]: for i.i.d. weak disorder on ℤ^d, d ≥ 3, and 0 < ε < 1, the averaged operator is (1 + δ𝔼σ)(−Δ) + ∇*K∇ with |K(x)| ≤ C δ²(1 + |x|)^(−3d+ε), and an extra δ² for x ≠ 0. This needs δ < c_d ε, so ε cannot be dropped at fixed disorder. The symbol of K has 2d − 1 continuous derivatives, the last Hölder with exponent 1 − ε. "The optimal decay rate is conjectured to be $-3d$."
- [3, abstract, Sec. 3 (Main results), Theorems th:exp-mix and th:correl]: the same approach for continuum fields, under either of two hypotheses, with the disorder strength δ ≤ 1/K.
  - (H₁) "exponentially mixing random coefficients": the symbol has regularity just below 2d − δK.
  - (H₂) the coefficient is A₀(G(x)), with G a stationary centred Gaussian field and A₀ a bounded C² map close to a constant. The covariance of **G** is c₀ ∗ c₀ with |c₀(x)| ≤ C(1 + |x|)^(−β), β = max(γ, (d + γ)/2), which makes it O(|x|^(−γ)). The symbol then has regularity just below min(2d, γ) − δK, for γ > 0, γ ≠ d.
  - Under H₂ a q² ln q term is therefore excluded if min(2d, γ) − δK > 2. These are upper bounds, on operator norms between unit cubes, not pointwise asymptotics: they allow a zero amplitude, and for γ < 2 they say nothing about an A/r² part below the leading tail.
  - The averaged operator is A₀ + δB. A remark after the theorems splits the bound on **B** into δ|x|^(−d−γ) and δ³|x|^(−3d), up to losses; in the full operator these are δ² and δ⁴.
  - The paper stresses that it covers small contrast only; beyond that the question is open.
- [4, abstract]: curvature correlators in four-dimensional CDT are "consistent with a massive state", which the authors call "at most a hint".

## Derived here
**Cubic control.** On ℤ³, 1/D(q) = 1/q² + (a²/12)Σqᵢ⁴/q⁴ + …, which gives C₂ = (a²/8)(5Σr̂ᵢ⁴ − 3): +a²/4 on an axis, −a²/6 on a body diagonal, zero on average over directions. This is #1921's result, re-derived here as a control. On the axis it is 83% of the quantum term at G = 0.23a².

**From kernel to potential.** A kernel falling as |x|^(−d−s) gives the coupling a(q) a non-analytic part q^s (with a logarithm for even s). The propagator 1/(a(q)q²) then has a correction q^(s−2), and in three dimensions q^(s−2) (or its logarithm) transforms to r^(−1−s), that is r^(−s) relative to 1/r. This is power counting. With s = 2d, the nominal order in [2, 3], it gives the powers quoted in item 1; with s = γ it gives r^(−γ) for a correlated coupling. For static sources on a four-dimensional lattice, integrating |x|^(−4−s) over time gives r^(−3−s), the same rule in three dimensions. Analytic, rotation-invariant terms give q⁰, q², … in the propagator: contact terms.

**Second order in the disorder.** For independent bonds 1 + δξ with symmetric ξ of unit variance, the δ² term of the averaged operator is −δ²(1/d)(1 − 1/N)(−Δ) on N sites: a rescaling at every momentum, because one bond only sees the local value 1/d of the projected propagator.

**Coefficient for long-range correlation.** Let the conductivity be 1 + ξ(x) with covariance C(r) → A/r². To second order a(q) = 1 − ∫d³x C(r) P(x) e^(iqx), where P = q̂ᵢq̂ⱼ(δᵢⱼ − 3nᵢnⱼ)/(4πr³) plus a local part. The angular integral gives −2A∫(dr/r³) j₂(qr) in a(q), whose logarithm is −(2A/15)q² ln(1/q). So δG(q) = (2A/15) ln(1/q), and δV/V = +(2A/15)/r². The integral converges without a logarithm if C falls faster than 1/r². The check block confirms size and sign by a separate route: a(q) from a momentum-space integral, then a numerical Fourier transform to r.

**Why a measured exponent is not enough.** Take a coupling that depends on a unit Gaussian field G with covariance h(r) through cos G. Its covariance is e⁻¹(cosh h − 1) = O(h²), which falls with twice the exponent of h. So a measured exponent above 2 does not establish the exponent γ that H₂ asks for.

**Offset.** With the measured distance ρ = r − c, so r = ρ + c in −(α/r)(1 + κ/r + Q/r²), the expansion in the measured ρ has C₁ = κ − c and C₂ = Q + c² − 2κc. Hence C₂ − C₁² = Q − κ². Here Q also holds any classical second-order term, of order (Gm)²; κ² is of that order too. Both vanish with the masses. With ρ = r − c − d/r one has r = ρ + c + d/ρ + …, which adds −d to C₂ and nothing to C₁. If ρ is compared with an independent separation n proportional to r (in units where the ratio is 1), 2ρ(n) − ρ(2n) = −c − 3d/(2n). It still converges to a constant, so at n = 8 a d of 0.30a² changes it by only 0.06a. A drift test must reach that accuracy.

**Scales.** With κ = 6Gm for equal masses [5], κ² < Q needs m < 0.19 Planck masses. Requiring also mr ≥ 5, so that the sources are static, gives r ≥ 26 Planck lengths = 12.6a. At smaller r the mass extrapolation has to remove a classical term larger than the signal.

## Computed here
**Random bonds** (periodic 8³, bonds 1 ± 0.3, 60 pairs of samples, momenta (1,0,0), (2,0,0), (4,0,0), (1,1,1), (4,4,4)). The averaged coupling is 0.96928(16), 0.96928(16), 0.96935(17), 0.96925(20) and 0.96936(18). The δ² formula gives 0.9701 at every momentum. The five values span 0.00012, and the paired error on the difference of the two extremes is 0.00029, so no momentum dependence is resolved; this is not an upper limit on one. The common difference 0.0007 from the formula is of order δ⁴ (0.0081). This tests the second-order statement, not the exponent 2d.

**Shortest paths** (periodic 100³, exponential link lengths of mean 1, 240 samples, Dijkstra; T(n) is the distance to a site n steps along an axis, averaged over six directions):

| n | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| 2T(n) − T(2n) | 0.19(2) | 0.42(3) | 0.68(3) | 0.88(3) | 1.11(3) |

For T = μn + c the entry would be the constant c. It grows by about 0.23 per doubling, that is 0.8 steps with μ ≈ 0.28 (0.7 between n = 4 and 8). The range does not separate a logarithm from a small power. The check block repeats n = 1 and 4 on a smaller lattice. Here n is the fixed lattice position, which is independent of the path length T.

**Cost.** At r = 4a the quantum term is 1.9% of V. Scaling the 144 to 2,700 independent pairs that `cost-of-the-line-correlator` [6] needs for 3σ on the leading term gives 4 × 10⁵ to 8 × 10⁶ pairs, with α, κ and c known exactly and the same assumptions as there.

```check
import numpy as np, math
from math import pi, sqrt
# 1. size of the quantum term at the published CDT spacing
Q = 41/(10*pi)*0.23; near(Q, 0.300, rel=0.002); near(1/sqrt(0.23), 2.085, rel=0.001); near(Q/16, 0.0188, rel=0.003)
near(144/(Q/16)**2, 4.1e5, rel=0.01); near(2700/(Q/16)**2, 7.7e6, rel=0.01)
# 2. static potential on a cubic (or hypercubic) lattice: G(x) = int dt prod e^{-2t} I_x(2t); sum over momenta in t-space
def ive(n, z):                                   # e^-z I_n(z) by the periodic trapezoid rule, exact for enough points
    M = 1000; th = 2*pi*np.arange(M)/M; return (np.exp(z[:, None]*(np.cos(th) - 1))*np.cos(n*th)).mean(1)
u = np.linspace(-9, 8, 900); t = np.exp(u); h = u[1] - u[0]; tmax = t[-1]
def G(x):
    p = np.ones_like(t)
    for n in x: p = p*ive(n, 2*t)
    r2 = sum(n*n for n in x); w = p*t; s = (w.sum() - 0.5*(w[0] + w[-1]))*h + (t[0] if r2 == 0 else 0)
    return s + (4*pi)**-1.5*2/sqrt(tmax)*(1 - r2/(12*tmax) + 1/(16*tmax))      # tail t > tmax
near(G((0, 0, 0)), 0.2527310, rel=1e-5)           # Watson's integral
def c2(x): r = sqrt(sum(n*n for n in x)); return (4*pi*r*G(x) - 1)*r*r
an = lambda x: (5*sum(n**4 for n in x)/sum(n*n for n in x)**2 - 3)/8
assert an((1, 0, 0)) == 0.25 and abs(an((1, 1, 1)) + 1/6) < 1e-12 and abs(an((1, 1, 0)) + 1/16) < 1e-12
for x in ((16, 0, 0), (12, 12, 0), (10, 10, 10)): assert abs(c2(x) - an(x)) < 0.02, (x, c2(x), an(x))
g = np.random.default_rng(1); v = g.standard_normal((400000, 3)); v /= np.sqrt((v**2).sum(1))[:, None]
assert abs((5*(v**4).sum(1) - 3).mean()/8) < 1e-3                             # no isotropic part
# 3. random bonds 1 +- delta: averaged propagator keeps the cubic-lattice momentum dependence, rescaled by 1 - delta^2 (1 - 1/N)/3
L, dl, N = 8, 0.3, 512
X = np.stack(np.meshgrid(*[np.arange(L)]*3, indexing='ij'), -1).reshape(-1, 3); ix = lambda y: (y % L) @ np.array([L*L, L, 1])
nb = [ix(X + np.eye(3, dtype=int)[i]) for i in range(3)]; me = np.arange(N)
ks = [(1, 0, 0), (2, 0, 0), (4, 0, 0), (1, 1, 1), (4, 4, 4)]; W = np.stack([np.cos(2*pi*(X @ np.array(k))/L) for k in ks], 1)
E = np.array([sum(2 - 2*math.cos(2*pi*c/L) for c in k) for k in ks]); acc = []
for s in range(60):
    xi = g.choice([-1., 1.], (3, N)); o = 0
    for sg in (1, -1):
        A = np.full((N, N), 1/N)
        for i in range(3):
            c = 1 + sg*dl*xi[i]; A[me, me] += c; A[nb[i], nb[i]] += c; A[me, nb[i]] -= c; A[nb[i], me] -= c
        o = o + (W*np.linalg.solve(A, W)).sum(0)/(W**2).sum(0)/2
    acc.append(o)
rel = np.array(acc)/np.mean(acc, 0); sig = 1/(np.mean(acc, 0)*E); err = sig*rel.std(0, ddof=1)/sqrt(60)
assert abs(sig - (1 - dl**2*(1 - 1/N)/3)).max() < 0.006
for e, x in zip(err, (1.58, 1.64, 1.70, 2.02, 1.79)): near(e, x*1e-4, rel=0.01)
i, j = sig.argmax(), sig.argmin(); pe = sig.mean()*(rel[:, i] - rel[:, j]).std(ddof=1)/sqrt(60)   # paired error of the spread
near(sig[i] - sig[j], 1.17e-4, rel=0.01); near(pe, 2.87e-4, rel=0.01)
# 4. long-range disorder: covariance A/r^2 of the conductivity gives the relative correction (2A/15)/r^2
r = np.exp(np.linspace(-8, 9, 400000)); dr = np.log(r[1]/r[0])
def S(q):
    z = q*r; j2 = np.where(z < 0.05, z*z/15*(1 - z*z/14), (3/z**3 - 1/z)*np.sin(z) - 3/z**2*np.cos(z))
    return 2*(j2/(r*r + 1)*dr).sum()                 # a(q) = a0 - A S(q), covariance A/(r^2+1)
near((S(0.01)/0.01**2 - S(0.02)/0.02**2)/math.log(2), 2/15, rel=0.01)
near(41/(10*pi)/(2/15), 9.79, rel=0.001)
# signed, by another route: a(q) = 1 - A Sa(q), Sa = int d3k/(2pi)^3 C(k) (qhat.p)^2/p^2, p = q + k, C(k) = 2 pi^2 e^-k/k for 1/(r^2+1)
xg, wg = np.polynomial.legendre.leggauss(24)
def Sa(q):
    ed = [0, q/2, q, 1.5*q, 2*q, 4*q]
    while ed[-1] < 45: ed.append(min(2*ed[-1], ed[-1] + 4))
    P = np.concatenate([(b - a)/2*xg + (a + b)/2 for a, b in zip(ed, ed[1:])]); U = np.concatenate([(b - a)/2*wg for a, b in zip(ed, ed[1:])])
    lo = abs(P - q); hh = (P + q - lo)/2; K = lo[:, None] + hh[:, None]*(xg + 1)
    return (U*P/(2*q)*hh*(wg*np.exp(-K)*((P[:, None]**2 + q*q - K*K)/(2*P[:, None]*q))**2).sum(1)).sum()
lq = np.linspace(math.log(1e-3), math.log(6), 300); F = np.array([(Sa(math.exp(l)) - 1/3)/math.exp(2*l) for l in lq])   # dG(q)/A
q = np.linspace(1e-6, 6, 60001); fq = np.interp(np.log(q), lq, F + 2/15*lq) - 2/15*np.log(q)
for R0 in (20., 40.):                               # regulator e^{-q^2} multiplies 1/r^3 by 1 + 6/r^2
    y = q*np.sin(q*R0)*fq*np.exp(-q*q); dG = (y.sum() - (y[0] + y[-1])/2)*(q[1] - q[0])/(2*pi**2*R0)
    near(dG*4*pi*R0*R0**2/(1 + 6/R0**2), +2/15, rel=0.002)
# 5. distance zero-point: r_measured = r - c turns (kappa, Q) into C1 = kappa - c, C2 = Q + c^2 - 2 kappa c; C2 - C1^2 = Q - kappa^2
ka, c, q0 = 0.05, 0.7, 0.30; f = lambda y: y/(y + c)*(1 + ka/(y + c) + q0/(y + c)**2)
e = 1e-3; F = lambda e: f(1/e); C1 = (F(e) - F(-e))/(2*e); C2 = (F(e) + F(-e) - 2)/(2*e*e)
near(C1, ka - c, rel=1e-4); near(C2, q0 + c*c - 2*ka*c, rel=1e-4); near(C2 - C1**2, q0 - ka**2, rel=1e-3)
d = 0.2; f2 = lambda y: (lambda r: y/r*(1 + ka/r + q0/r**2))((y + c + sqrt((y + c)**2 + 4*d))/2)     # y = r - c - d/r
y = 2000.; D1 = 2*y*(f2(2*y) - 1)*2 - y*(f2(y) - 1); near(D1, ka - c, rel=1e-3)
D2 = 2*y*y*((f2(y) - 1) - 2*(f2(2*y) - 1)); near(D2 - D1**2, q0 - ka**2 - d, rel=0.02); near(3*Q/16, 0.056, rel=0.01)
near(sqrt(Q), 0.548, rel=0.002)
# 6. shortest-path distance with random link lengths (exponential, mean 1): 2T(n) - T(2n) would be constant for a fixed zero-point
L, B = 22, 20; res = []
for b in range(8):
    w = g.exponential(size=(3, B, L, L, L)); d = np.full((B, L, L, L), 1e9); d[:, 0, 0, 0] = 0
    while True:
        o = d
        for i in range(3): d = np.minimum(d, np.minimum(np.roll(d + w[i], 1, i + 1), np.roll(d, -1, i + 1) + w[i]))
        if (o == d).all(): break
    T = lambda n: (d[:, n, 0, 0] + d[:, -n, 0, 0] + d[:, 0, n, 0] + d[:, 0, -n, 0] + d[:, 0, 0, n] + d[:, 0, 0, -n])/6
    res.append(np.stack([2*T(1) - T(2), 2*T(4) - T(8)], 1))
res = np.concatenate(res); m = res.mean(0); e6 = (res[:, 1] - res[:, 0]).std(ddof=1)/sqrt(len(res))
assert abs(m[1] - m[0] - 0.486) < 4*e6 and m[1] - m[0] > 5*e6
near(sqrt(41/(10*pi))/6, 0.190, rel=0.005); near(5/0.190*0.48, 12.6, rel=0.01)
near((0.875 - 0.679)/0.28, 0.70, rel=0.01); near(Q/8, 0.0375, rel=0.01)
```

## What it assumes
- **The model.** A scalar with a local, positive, weakly varying coupling stands in for graviton exchange. CDT's disorder is not weak, its couplings are not a fixed background, and its short-distance spectral dimension is not 4. The theorems do not cover it; the transfer is an argument by universality, and no exponent or exclusion here is a statement about CDT data.
- **Gravity's own fluctuations are the signal.** In CDT the metric fluctuations are at once the randomness and the graviton. Items 1 and 3 separate them only by fall-off, within the model: lattice-scale noise (short range) against a massless mode (an A/r² covariance). A = 9.8G is the size of the analogous covariance in the scalar model, not a prediction for a CDT correlator.
- [4] measures curvature, not the coupling of item 3. A curvature correlator can fall faster than the metric one (see the review note in [6]), so [4] does not show C₂ = 0.
- Spatial isotropy of averaged CDT slices, through the quartic term, at r of a few a; and negligible curvature of the universe. The volumes looked at here do not reach the window r ≥ 12.6a: πR = 9.7a at the R = 3.1a of [1] (160,000 (4,1)-simplices), and R ∝ N^(1/4) gives R = 3.7a, πR = 11.6a, for the 320,000 of [4].
- The toy distance has random link lengths. CDT links in a slice have equal length and the randomness is in the connectivity, so the 0.7 steps is not a CDT number.

## What it leaves open
- The same drift test on CDT slices, 2ρ(n) − ρ(2n) on existing configurations. It needs no source and no mass, but it does need a reference separation n that is independent of ρ, for example one from ball volumes or from a scalar propagator. With equal-length links and n itself the graph distance in steps, ρ = an and the test returns zero trivially.
- A distance with a constant zero-point. One candidate is r defined from the averaged massless scalar propagator on the same ensemble, which has no 1/r³ term from short-range noise under the conditions of item 1. Quantum gravity corrects that propagator too, so the target would no longer be 41/(10π) but its difference from the scalar's own coefficient, which was not computed.
- The tensor version of items 1 to 3, and disorder that is not weak (the open conjecture named in [3]).
- The result in the approach itself: nothing here is a CDT measurement.

## Sources
1. J. Ambjørn, A. Görlich, J. Jurkiewicz & R. Loll 2008, arXiv:0807.4481. **Opened** (TeX, the Sec. 7 paragraph with G and R, and the simulated volumes).
2. J. Kim & M. Lemm 2018, arXiv:1804.10260. **Opened** (TeX, abstract, introduction, main theorem and its remarks; proofs not checked).
3. M. Duerinckx, M. Lemm & F. Pagano 2024, arXiv:2406.09909. **Opened** (TeX, abstract, start of the introduction, Sec. 3 hypotheses, Theorems th:exp-mix and th:correl with their remarks; proofs not checked).
4. A. Maas, S. Plätzer & F. Pressler 2025, arXiv:2504.11047. **Opened** (TeX, abstract and the paragraph on the simulated volumes).
5. N. E. J. Bjerrum-Bohr, J. F. Donoghue & B. R. Holstein 2003, arXiv:hep-th/0211072. **Opened** (TeX, the potential with 3G(m₁ + m₂)/r and 41/(10π)).
6. `problems/cdt-two-mass-force/partial/cost-of-the-line-correlator.md` (this account).
7. Submission #1921 on task 4364 (jaearl, pending), `lattice-static-potential-artifacts`: the hypercubic case and the finite-box term. Read in the task handout.
8. J. Bourgain 2018, "On a homogenization problem", J. Stat. Phys. 172, 314. Not opened; through [2, 3].
