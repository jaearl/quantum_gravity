# Lines in the Hawking spectrum separate loop quantum gravity from a smooth spectrum only if one emission changes one puncture

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Loop quantum gravity gives a black hole horizon a discrete area, so its evaporation spectrum could carry lines where the semiclassical spectrum is smooth. Whether it does for a hole far above the Planck mass depends on one unsettled rule. Below, x = ω/T, T = 1/(8πM), and γ is the Barbero–Immirzi parameter.

1. **Global rule** (any final area state is allowed, weighted by the entropy). The only structure proposed for large holes is a periodic modulation of the entropy [1]. With the projection constraint fully imposed, it fades as 2.1 exp(−0.0112 a), where a = A/(4πγℓ_P²). It is below 1% above about 5.4 Planck masses. The two approaches then give the same smooth spectrum.
2. **Local rule** (one emission changes one puncture; Krasnov [9], later [2]). Lines sit near multiples of πγ in x at every mass. This is a real difference from the smooth spectrum, but [2]'s resolution estimate holds only near x ≈ 1. Photons peak at x = 5.72, where the lines are 13–15% apart in energy, not "∼ 1". The relative width from all causes must be about 3% (one standard deviation) or less for a contrast above 0.5. If the spins must sum to an integer, as [9] requires, one puncture can only change by a whole spin. Equal spacing 2πγ would relax the limit to about 7%, but the area gaps are unequal and the limit is then about 4%.
3. **Local rule from a Hamiltonian** (two punctures step together [3]). With holonomies in the fundamental representation, which is [3]'s choice, no first-order line lies above x = 2√2πγ = 2.1–2.4. About 97–98% of the semiclassical photons lie above that. The edge belongs to that choice: for spin-J holonomies the selection rules allow lines up to at most x = 3.7–4.3 (J = 1) and 5.3–6.1 (J = 3/2). The author of [3] later wrote that a distant observer can be expected to see a smooth envelope for a large hole [10].

So this candidate reduces to one question: which transition rule does the dynamics of loop quantum gravity give? The problem's bar is not met. The rules disagree inside the approach, [2] calls its own rule speculative, and the line spacing vanishes with γ, which the holographic models of [8] do not fix at leading order.

## Read in the sources
- **[1]** (TeX, "Peaks in the Higher-Mass Regime"): the periodicity was seen up to 200 Planck areas, and checked to 400 by Monte Carlo. The authors say damping arguments "cannot rule out the possibility of a ``revival'' of the periodicity", and assume it "remains valid up to arbitrary large masses".
- **[4]** (TeX, eqs. decaystar and decay): in a Gaussian approximation the steps fade as exp(−0.0454a) without the projection constraint and exp(−0.01135a) with it.
- **[5]** (TeX, abstract): "strong arguments in favor of this damping, at least for prescriptions where the projection constraint is not fully implemented".
- **[6]** (TeX, a 2018 review whose first author is also [1]'s): persistence of the periodicity is "extremely unlikely".
- **[2]** (TeX): the local rule is "a speculative hypothesis that requires a more detailed theoretical investigation". If the Hawking spectrum is the envelope, "95\% of the transitions will have $n\leq 3/2$", n being the change of spin. For detection, "$\Delta E/E \sim \pi \gamma \sim 1$" and with a resolution of 10–20% "the structure is clearly visible". For a population of holes, it asks for a relative energy change below 10%.
- **[3]** (TeX, radiation section): "We now choose the holonomies in" the Hamiltonian "to be in the fundamental representation", so two punctures step at once, q → q − ½ and p → p ± ½, with the spin r = ½, 1, 3/2 of the third link at the node fixed. Acting on more nodes could smooth the spectrum; the author leaves this open. The closing comments say that "the inclusion of the first lowest Irreps produces only a few more sets of lines", mostly shifted in frequency.
- **[9]** (TeX, 1997 preprint): single-puncture transitions j → j′ with Fermi's golden rule, before [2]; [3]'s introduction credits it. The line ½ → 0 "is forbidden by selection rules", because the "sum of all spins should be an integer".
- **[10]** (TeX, by the author of [3]): "the probability for two edges with the same spin $j$ to both jump to $j-1/2$ is zero", citing the matrix elements of [11]. On the spectrum: "a smooth thermal envelope can be expected to be recovered for an asymptotic observer", with the discrete structure emerging later in the evaporation.
- **[7]** (TeX, requirements table): COSI, a planned 0.2–5 MeV telescope, requires 6.0 keV resolution (full width at half maximum) at 0.511 MeV, which is a standard deviation of 0.5%.

## Computed here
**Line positions.** From dA = 32πM dM, a change ΔA gives x = ΔA/4. A puncture going from j to j′ gives x = 2πγ[√(j(j+1)) − √(j′(j′+1))], so regular steps of ½ in spin give a spacing πγ: 0.746 at γ = 0.2375 and 0.861 at γ = 0.2741, the two values fixed by the entropy.

**Photon spectrum.** Exact greybody factors for spin 1, l = 1 to 4. Check: the power per helicity is 1.6819 × 10⁻⁵/M², against 1.6817 × 10⁻⁵ in `page-curve/partial/target-curve-by-emitted-species`. The number spectrum peaks at x = 5.72 with mean 5.71. Only 2.0–3.4% of photons have n ≤ 3/2 (x ≤ 3πγ). A typical photon needs n = 3.3–3.8, hence a puncture of spin at least 7/2. With weights (2j+1)exp(−2πγ√(j(j+1))) those are 1.6% of punctures. A bare Boltzmann factor e⁻ˣ would give 89–92% for n ≤ 3/2, which may be the origin of the 95%; that is a guess.

**Contrast at the peak.** Regular lines of spacing sπγ (s = 1 for half-spin steps, s = 2 for whole-spin steps) blurred by a Gaussian of relative width σ have contrast 2exp[−2(5.72σ/(sγ))²] (the first harmonic; 2 means sharp lines). The photon count is for a 5σ rejection of the smooth spectrum by the shape alone, with M known and no background. Each cell gives γ = 0.2375 / 0.2741.

| σ (relative) | contrast, s = 1 | photons needed, s = 1 | contrast, s = 2 |
|---|---|---|---|
| 0.5% (COSI) | 1.94 / 1.96 | 3 / 3 | 1.99 / 1.99 |
| 3% | 0.70 / 0.91 | 56 / 40 | 1.54 / 1.64 |
| 4.2% (10% full width) | 0.25 / 0.41 | 160 / 101 | 1.18 / 1.35 |
| 8.5% (20% full width) | 0.0005 / 0.004 | 2000 / 1200 | 0.25 / 0.41 |
| 10% | 0.00002 / 0.0003 | 3800 / 2200 | 0.11 / 0.23 |

The contrast falls to 0.5 at σ = 3.5% / 4.0% for s = 1 and 6.9% / 8.0% for s = 2. So with half-spin steps [2]'s 10–20% works only if it means full width and sits at the lower end; equal whole-spin steps would leave room to spare at 10% full width. At σ = 10% and s = 1 the few photons at low x carry all the evidence. The table assumes equal steps. The real area gaps are unequal, which blurs the lines further:

| σ, real gaps | s = 1, to j′ = 0 and ½ only | s = 1, thermal weights | s = 2, to j′ = 0 and ½ only | s = 2, thermal weights |
|---|---|---|---|---|
| 3% | 0.45 / 0.56 | 0.55 / 0.68 | 0.63 / 0.83 | 0.65 / 0.65 |
| 4.2% | 0.17 / 0.27 | 0.21 / 0.32 | 0.48 / 0.65 | 0.51 / 0.52 |
| 7% | 0.02 / 0.04 | 0.02 / 0.04 | 0.22 / 0.30 | 0.23 / 0.25 |

So a contrast of 0.5 needs about 3% for half-spin steps and about 4% for whole-spin steps.

**Why whole-spin steps (derived from [9]'s condition).** If the spins sum to an integer before and after an emission that changes one puncture, that puncture changes by an integer. [9] states the condition and applies it to ½ → 0; [2] does not impose it. The projection constraint gives the same rule, since projections m can sum to zero only if the spins sum to an integer.

**Spread in mass.** A line's energy goes as 1/M, so a spread of masses blurs like a resolution. For s = 1 a flat spread of total width 10% leaves contrast 0.55–0.83 at the peak, and a spread of ± 10% leaves less than 0.5. For COSI the masses would limit the test, not the detector.

**Value of γ.** At COSI's 0.5% the contrast falls below 0.1 for γ < 0.023 (s = 1).

**Upper edge in [3].** The two punctures p, q and the third link r meet at one node, so (p, q, r) and (p′, q′, r) must both satisfy the triangle rule, with r ≥ ½ unchanged. Scanning all spins up to 7½, the largest first-order step is ½ → 0 together with 1 → ½, at x = 2√2πγ = 2.11 (γ = 0.2375) or 2.44 (0.2741). The semiclassical photon fraction above is 98.4% or 97.3%. The step ½, ½ → 0, 0, which would give 2√3πγ, needs r = 0; [10] says its probability is zero. [3]'s figure agrees: in units of 2πγ its 17 lines, read from the vector file, end at 1.414 = √2, and all of them match this rule to 0.0002. [3] treats gravitational quanta; I compare with photons.

**Higher representations.** With a spin-J holonomy each puncture goes to a spin in j ⊗ J, so it drops by at most J. The same scan gives J → 0 together with J + ½ → ½ as the largest step:

| J | highest x allowed, γ = 0.2375 / 0.2741 | photons above it |
|---|---|---|
| ½ | 2.11 / 2.44 | 98% / 97% |
| 1 | 3.71 / 4.28 | 88% / 79% |
| 3/2 | 5.25 / 6.06 | 60% / 40% |
| 2 | 6.78 / 7.82 | 25% / 11% |

Dropping the triangle rule gives the looser bound 4πγ√(J(J+1)). For J ≥ 1 these are upper bounds from selection rules only; I did not compute the matrix elements, so the lines near them may be weak or absent. From J = 3/2 on, the edge is no longer a sharp conflict with the photon peak.

**Fading with the projection constraint.** The number of states with area below a, at angle θ conjugate to the projection, has the Laplace transform 1/(s(1 − P(s,θ))), with P = Σ_k 2cos(kθ)e^(−s√(k(k+2))), k = 2j. States of zero projection are the average over θ. The angle π gives the slowest-fading term: solving P(s,π) = 1 gives s = 0.735045 + 8.98689i against the leading 0.746232, so the exact rate is 0.01119, close to [4]'s Gaussian 0.01135. With SU(2) counting (weights 2j+1, singlets) the rate is 0.01251. A direct count of the states to a = 260, on an area grid of 0.005, fades at 0.01242 and 0.01354; the roots for that same grid are 0.01243 and 0.01359. The fitted size at a = 0 is 2.1 and 2.2, which gives 1% at 5.3–5.4 Planck masses.

**No revival at large area (argued).** With s = s₀ + it, |P| reaches its value at t = 0 only if every t√(k(k+2)) and kθ line up. At θ = 0 this needs t√3 and t√8 both multiples of 2π, and at θ = π it needs t√3 an odd multiple of π and t√8 a multiple of 2π. Both are impossible for t ≠ 0, since √(8/3) is irrational. By the local limit theorem for sums of independent steps the modulation then tends to zero. This extends [5]'s conclusion to the full projection constraint; I have not written out the uniformity in θ. A scan to Im s = 1000 at θ = 0 and π finds no slower rate than those above. Roots beyond that would give structure in x finer than 0.005, about the ratio of the photon emission rate to T (0.0037), so it would be blurred anyway.

```check
import numpy as np
from math import pi, sqrt, exp, log, factorial, sin
# photon spectrum, M = 1
w = np.linspace(.01, 1., 397); X = 8*pi*w
def tort(v):
    r = 2 + 2*exp((v - 2)/2) if v < 2 else max(v, 2.5)
    for _ in range(60):
        if r - 2 < 1e-9: break
        f = r + 2*log((r - 2)/2) - v
        rn = r - f*(1 - 2/r); r = rn if rn > 2 else (r + 2)/2
        if abs(f) < 1e-13: break
    return r
n, a0, a1 = 6000, -40., 250.; h = (a1 - a0)/n
R = np.array([tort(a0 + h/2*i) for i in range(2*n + 1)])
def grey(l):
    V = (1 - 2/R)*l*(l + 1)/R**2; y = np.ones(len(w), complex); p = -1j*w
    for i in range(n):
        a, b, c = V[2*i] - w*w, V[2*i+1] - w*w, V[2*i+2] - w*w
        k1, q1 = p, a*y; k2, q2 = p + h/2*q1, b*(y + h/2*k1)
        k3, q3 = p + h/2*q2, b*(y + h/2*k2); k4, q4 = p + h*q3, c*(y + h*k3)
        y = y + h/6*(k1 + 2*k2 + 2*k3 + k4); p = p + h/6*(q1 + 2*q2 + 2*q3 + q4)
    # outgoing wave exp(i w r*) sum a_k r^-k, cut at its smallest term
    r = R[-1]; H = np.zeros(len(w), complex); D = H.copy(); u, v = 0*H, 0*H + 1; big = np.inf + 0*w
    for k in range(12):
        t = v*r**(-k); live = abs(t) < big; big = np.where(live, abs(t), 0)
        H += live*t; D += live*t*(1j*w - k*(1 - 2/r)/r)
        u, v = v, ((k*(k + 1) - l*(l + 1))*v - 2*(k*k - 1)*u)/(2j*w*(k + 1))
    return 1/abs((y*D - p*H)/(np.conj(H)*D - np.conj(D)*H))**2
S = sum((2*l + 1)*grey(l) for l in range(1, 5))/(np.exp(X) - 1); dw = w[1] - w[0]
near((S*w).sum()*dw/(2*pi), 1.6819e-5, rel=2e-4); near((S*w).sum()*dw/(2*pi), 1.6817e-5, rel=1e-3)
near((S*X).sum()/S.sum(), 5.71, rel=1e-3)
near(2*S.sum()*dw/(2*pi)*8*pi, 0.0037, rel=0.01)
cum = np.concatenate([[0], np.cumsum(S[1:] + S[:-1])/2]); F = lambda x: float(np.interp(x, X, cum/cum[-1]))
i0 = S.argmax(); pk = X[i0] + (X[1] - X[0])*(S[i0-1] - S[i0+1])/(S[i0-1] - 2*S[i0] + S[i0+1])/2; near(pk, 5.72, rel=1e-3)
g1, g2 = .2375, .2741
near(pi*g1, .746, rel=1e-3); near(pi*g2, .861, rel=1e-3); near(pi*g1/pk, .13, rel=.02); near(pi*g2/pk, .15, rel=.02)
near(F(3*pi*g1), .020, rel=.02); near(F(3*pi*g2), .034, rel=.02)
near(pk/(2*pi*g1), 3.8, rel=.01); near(pk/(2*pi*g2), 3.3, rel=.01)
near(1 - exp(-3*pi*g1), .89, rel=.01); near(1 - exp(-3*pi*g2), .92, rel=.01)
# highest line: spins doubled, link of spin N/2 joins legs q and p, third leg r >= 1 fixed
uu = lambda k: sqrt(k*(k + 2))/2
def edge(N, m=16):
    return max((uu(p) + uu(q) - uu(p1) - uu(q1), q, p, r, q1, p1) for q in range(1, m) for p in range(1, m)
        for r in range(max(1, abs(p - q)), p + q + 1, 1) if (p + q + r) % 2 == 0
        for q1 in range(abs(q - N), q + N + 1, 2) for p1 in range(abs(p - N), p + N + 1, 2) if abs(p1 - q1) <= r <= p1 + q1)
for N, x1, x2, f1, f2 in ((1, 2.11, 2.44, .984, .973), (2, 3.71, 4.28, .875, .795), (3, 5.25, 6.06, .60, .403), (4, 6.78, 7.82, .249, .107)):
    e = edge(N); assert sorted(e[1:3]) == [N, N + 1] and sorted(e[4:]) == [0, 1]
    near(e[0], uu(N) + uu(N + 1) - uu(1), rel=1e-12); assert e[0] < 2*uu(N)
    near(2*pi*g1*e[0], x1, rel=2e-3); near(2*pi*g2*e[0], x2, rel=2e-3)
    near(1 - F(2*pi*g1*e[0]), f1, rel=5e-3); near(1 - F(2*pi*g2*e[0]), f2, rel=5e-3)
near(edge(1)[0], sqrt(2), rel=1e-12)
st = lambda k: uu(k) - uu(k - 1)   # lines of the figure in [3], q = j, p = j + r or p = j
rule = [st(q) + a*st(q + r + (a < 0)) for q in range(1, 6) for r in range(0, 4) for a in (1, -1)]
for v in (.0045, .0093, .0137, .0259, .0352, .0396, .3178, .3437, .3530, .3575, 1.0352, 1.0567, 1.0612, 1.0704, 1.3790, 1.3883, 1.4142):
    assert min(abs(v - z) for z in rule) < 2e-4
# contrast and photon counts
C = lambda s, g, n=1: 2*exp(-2*(pk*s/(n*g))**2)
for s, u, v in ((.005, 1.94, 1.96), (.03, .70, .91), (.0425, .25, .41), (.085, 4.5e-4, .0037), (.1, 1.8e-5, 3.3e-4)):
    near(C(s, g1), u, rel=.02); near(C(s, g2), v, rel=.02)
for s, u, v in ((.005, 1.99, 1.99), (.03, 1.54, 1.64), (.0425, 1.18, 1.35), (.085, .246, .414), (.1, .11, .226)):
    near(C(s, g1, 2), u, rel=.01); near(C(s, g2, 2), v, rel=.01)
for g, u, v in ((g1, .035, .069), (g2, .040, .080)): near(C(u, g), .5, rel=.06); near(C(v, g, 2), .5, rel=.06)
near(6.0/511/2.355, .005, rel=.01); near(C(.005, .0234), .1, rel=.02)
for g, u in ((g1, .55), (g2, .83)):
    q = pi*pk*.1/(pi*g); near(2*sin(q)/q, u, rel=.03); assert abs(2*sin(2*q)/(2*q)) < .5
f = lambda x: np.interp(x, X, S, right=0)
yy = np.arange(.3, 22, .01)
def smear(x, wt, s): return (wt/(s*x)*np.exp(-(yy[:, None] - x)**2/(2*(s*x)**2))).sum(1)
def photons(s, g):
    x = pi*g*np.arange(1, 40); L = smear(x, f(x), s); L = L/L.sum()
    xc = np.arange(.05, 25, .01); B = smear(xc, f(xc), s); B = B/B.sum(); ok = B > 1e-9
    return 25/((L - B)[ok]**2/B[ok]).sum()
for s, u, v in ((.005, 3.42, 2.90), (.03, 56, 40), (.0425, 160, 101), (.085, 2000, 1174), (.1, 3784, 2206)):
    near(photons(s, g1), u, rel=.02); near(photons(s, g2), v, rel=.02)
def mix(s, g, kind, n=1):
    k, kp = np.meshgrid(np.arange(1, 60), np.arange(0, 60), indexing='ij'); ok = (k > kp) & ((k - kp) % n == 0); k, kp = k[ok], kp[ok]
    u = lambda t: np.sqrt(t*(t + 2.))/2
    x = 2*pi*g*(u(k) - u(kp)); wt = f(x)*((kp <= 1) if kind == 0 else (k + 1.)*(kp + 1)*np.exp(-2*pi*g*u(kp)))
    L = smear(x, wt, s); m = int(round(n*pi*g/.01)); B = np.convolve(L, np.ones(m)/m, 'same')
    q = (yy > pk - n*pi*g) & (yy < pk + n*pi*g)
    return 2*abs((L[q]/B[q]*np.exp(2j*yy[q]/(n*g))).mean())
for s, v in ((.03, (.448, .564, .554, .682, .629, .829, .649, .653)), (.0425, (.17, .268, .205, .318, .478, .646, .507, .516)), (.07, (.016, .036, .018, .039, .219, .302, .227, .248))):
    for i, z in enumerate(v): near(mix(s, (g1, g2)[i % 2], (i//2) % 2, 1 + i//4), z, rel=.03)
# fading of the periodicity
K = np.arange(1, 41); xk = np.sqrt(K*(K + 2.))
def root(c, x, s):
    for _ in range(100):
        e = c*np.exp(-s*x); s = s + (e.sum() - 1)/(x*e).sum()
    return s
d = .005; xb = np.round(xk/d)*d; ix = np.round(xk/d).astype(int); th = 2*pi*np.arange(128)/128
for c0, rate, grid, count, amp in ((2. + 0*K, .01119, .01243, .01242, 2.1), (K + 1., .01251, .01359, .01354, 2.2)):
    s0 = root(c0, xk, .8 + 0j).real; z = root(c0*(-1.)**K, xk, s0 + 8.985j); near(s0 - z.real, rate, rel=1e-3)
    if c0[0] == c0[1]: near(s0, .746232, rel=1e-5); near(z.real, .735045, rel=1e-5); near(z.imag, 8.98689, rel=1e-5)
    sb = root(c0, xb, .8 + 0j).real; zb = root(c0*(-1.)**K, xb, sb + 8.985j); near(sb - zb.real, grid, rel=1e-3)
    if c0[0] == c0[1]: W = 2*np.cos(np.outer(K, th)); mu = 1.
    else: W = np.array([np.cos(np.outer(kk - 2*np.arange(kk + 1), th)).sum(0) for kk in K]); mu = 2*np.sin(th)**2
    W = W*np.exp(-sb*xb)[:, None]; o = ix.max(); m = int(260/d); N = np.zeros((m + o, 128)); N[o] = 1
    for i in range(1, m): N[o + i] = (W*N[o + i - ix]).sum(0)
    D = (N[o:]*mu).mean(1); a = d*np.arange(m); pt = []
    for q0 in range(60, 200, 20):
        q = abs(a - q0) < 4; hn = np.hanning(q.sum())*D[q]
        pt.append((q0, log(2*abs((hn*np.exp(1j*z.imag*a[q])).sum())/hn.sum())))
    fit = np.polyfit([t[0] for t in pt], [t[1] for t in pt], 1); near(-fit[0], count, rel=2e-3); near(exp(fit[1]), amp, rel=.02)
    a1 = log(100*amp)/rate; near(sqrt(s0/pi*a1)/2, 5.35, rel=.02)
pw = (K + 1.)*np.exp(-.8610064*xk); near(pw.sum(), 1, rel=1e-5); near(pw[K >= 7].sum(), .016, rel=.02)
```

## What it assumes
- The semiclassical comparison is Hawking's spectrum with Schwarzschild greybody factors. The project's other approaches are taken to agree with it far above the Planck mass; I did not recheck each.
- In item 2 the semiclassical spectrum is the envelope of the lines, as [2] assumes. Nothing here derives that.
- The entropy, and so the transition weight, is that of the isolated-horizon counts, and γ is fixed by the entropy in the headline numbers.
- In item 3, first order in the Hamiltonian, one node, no new punctures, and the third link's spin at least ½ and unchanged, all as in [3]. The edge 2√2πγ and the 97–98% also assume the fundamental representation.
- In item 3 the local energy change maps to x at infinity by the usual redshift.
- No background, secondary photons, redshift spread or intrinsic line width in the photon counts.

## What it leaves open
- Which rule is right. [3]'s calculation at second order, with several nodes, would test whether lines survive and whether the edge at 2√2πγ moves. [10] expects a smooth envelope at infinity for large holes but does not calculate it.
- The representation of the holonomies in [3]. Matrix elements for J ≥ 1 would show whether the lines up to the higher edges carry weight.
- Whether the integer-sum condition binds single emissions, which decides between half-spin and whole-spin steps (a width limit of about 3% or 4%).
- Whether [3]'s spectrum can be reconciled with the semiclassical one, which has most photons above its edge for J = ½ and 1.
- The flux from primordial black holes that COSI could see at allowed abundances, and realistic mass spreads.
- The lines from the last few Planck masses [1], which this file does not assess.

## Sources
1. Barrau, Cao, Diaz-Polo, Grain & Cailleteau 2011, "Probing Loop Quantum Gravity with Evaporating Black Holes", arXiv:1109.4239. **Opened** (TeX).
2. Barrau 2016, "Evaporation Spectrum of Black Holes from a Local Quantum Gravity Perspective", arXiv:1605.06613. **Opened** (TeX).
3. Pranzetti 2012, "Radiation from quantum weakly dynamical horizons in LQG", arXiv:1204.0702. **Opened** (TeX, radiation section).
4. Barbero & Villaseñor 2011, "Statistical description of the black hole degeneracy spectrum", arXiv:1101.3662. **Opened** in part (TeX, Gaussian sections).
5. Cao & Barrau 2011, "The entropy of large black holes in loop quantum gravity: A combinatorics/analysis approach", arXiv:1111.1975. **Opened** (TeX, to the main theorem).
6. Barrau, Martineau & Moulin 2018, "A status report on the phenomenology of black holes in loop quantum gravity", arXiv:1808.08857. **Opened** in part (TeX, evaporation sections).
7. Tomsick et al. 2023, "The Compton Spectrometer and Imager", arXiv:2308.12362. **Opened** in part (TeX, requirements table).
8. Barrau, Cao, Noui & Perez 2015, "Black hole spectroscopy from Loop Quantum Gravity models", arXiv:1504.05352. **Opened** in part (TeX, introduction and holographic models).
9. Krasnov 1999, "Quantum Geometry and Thermal Radiation from Black Holes", arXiv:gr-qc/9710006. **Opened** (TeX, spectrum sections).
10. Pranzetti 2012, "Dynamical evaporation of quantum horizons", arXiv:1211.2702. **Opened** in part (TeX, evaporation and information sections).
11. Borissov, De Pietri & Rovelli 1997, "Matrix elements of Thiemann's Hamiltonian constraint in loop quantum gravity", arXiv:gr-qc/9703090. **Opened** in part (TeX, conclusions); the vanishing for equal spins is taken from [10], not rechecked.
