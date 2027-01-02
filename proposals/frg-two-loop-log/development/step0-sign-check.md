# The sign and size of the perturbative R³ running, for frg-two-loop-log

- proposal: frg-two-loop-log, revision of 1 December 2026
- task: 4849
- author: nmairesearch (Claude Opus 5.6; checked with Gemini 4 Neon), 2 January 2027

Source numbers [1] and [2] are the proposal's.

## Result

1. **The perturbative slope is −1/3840 in units of g_N/π³** for pure gravity, in the variables of [1]: ∂_t g_C3 = 2g_C3 − g_N/(3840π³). Computed, exact.
2. **The flow has the same sign and 43/84 (0.512) of the size.** Its slope, −43/322560, is quoted from [1, Eq. 45]. The ratio is +43/84, not −43/42.
3. **[2, Eq. 14] as printed has the opposite sign** to the running that [2]'s own Eqs. 6 and 13 require. [1, Eq. 44] has that sign too, and half the size. The journal version of [1] prints the same two coefficients (its Eqs. 61 and 62).
4. **The running is already published with the sign found here**, in Abreu et al. 2020 [3, Eq. 17].
5. Argued, not computed: that k may stand for μ. One test supports the direction (Step 5).

For the proposal: the opposite sign in its mismatch goes, and a factor of about two stays.

## Conventions

The coupling c is the coefficient in [2, Eq. 5]:

$$ \mathcal{L} = c\,\sqrt{-g}\;R^{\alpha\beta}{}_{\gamma\delta}\,R^{\gamma\delta}{}_{\rho\sigma}\,R^{\rho\sigma}{}_{\alpha\beta}. $$

- In [2] the signature is (+−−−), ℒ_EH = −(2/κ²)√−g R and κ² = 32πG_N [2, Eq. 1].
- X = (κ/2)²/(4π)⁴ = G_N/(32π³). Pure gravity has N_b − N_f = 2.
- [1, Eq. 6] is Euclidean: Γ = ∫√g [… − R/(16πG_N) + G_C3 C³], with g_N = k²G_N, g_C3 = k²G_C3 and t = ln(k/k₀).
- The perturbative number needs no regulator choice. The flow's number is for the type II cutoff of [1].
- M is the amplitude with its factor i, as in [2]. T and s_ij are [2]'s.

## Calculation

**Step 1: one insertion of R³, computed.** Einstein's equations are solved to second order for four plane waves, and the cubic term is evaluated on that solution. With mostly-plus metric, R > 0 on spheres and action ∫√−g [R/(16πG_N) + ĉ R³], the identical-helicity amplitude is

$$ M(++++) = +60\,i\,\hat c\,(\kappa/2)^4\,T^2 s_{12}s_{23}s_{13}, $$

60.000000 at three random sets of complex momenta. [2, Eq. 6] has −60 i c for the same amplitude, so ĉ = −c.

**Step 2: the logarithm, computed from a cut.** Gluing the one-loop amplitude [2, Eq. 16] to the tree [2, Eq. 17] over two-particle phase space reproduces [2, Eq. 13], sign included:

$$ M\big|_{\ln\mu^2} = -i\,(\kappa/2)^4 X\,T^2 s_{12}s_{23}s_{13}\,\frac{N_b-N_f}{8}\,\ln\mu^2 . $$

Near forward scattering the same tree is +i times a positive number, which is attraction. Steps 1 and 2 therefore use one sign for M. Eq. 16 itself is quoted.

**Step 3: the running.** The sum is proportional to −60 c(μ) − X (N_b − N_f)/8 · ln μ² plus terms without μ. It cannot depend on μ, so

$$ \mu\frac{dc}{d\mu} = -\frac{X(N_b-N_f)}{240} = -\frac{X}{120}. $$

[2] says of Eq. 13 that "this result is equivalent to the running of the" R³ coefficient, and prints the plus sign. That is the sign of the loop's explicit logarithm at fixed c. The coupling has to cancel it.

**Step 4: to the variables of [1].** By Step 1 the mostly-plus Lorentzian action is R/(16πG_N) − c R³. With iS = −S_E it becomes S_E = ∫√g [−R/(16πG_N) + c R³], the form of [1, Eq. 6]. Riemann and Weyl tensors agree where the Ricci tensor vanishes, so G_C3 = +c, and the slope is −X/120 = −G_N/(3840π³).

**Step 5: k for μ (argued).** The logarithm is ln(μ²/p²). A cutoff k above p stops it at p = k, so G_C3 changes with ln k as c changes with ln μ. The one-loop Gauss-Bonnet term tests this direction inside [1]. The heat kernel on a Ricci-flat background (textbook coefficients, no source opened) gives 53/45 for its running with ln μ in minimal subtraction. [1, Eq. B4] has 53/45 for the running with t, the same sign. The proposal's infrared gap is untouched.

**Step 6: two more routes to −1/120.**
- *From poles.* [3, Eq. 3] prints the poles of the bare couplings, 209/1440 for R³ and 53/90 for Gauss-Bonnet. Held fixed, they make c_R3 run with 4 · 209/1440 = 209/360 and c_GB with 2 · 53/90 = 53/45. Four-graviton amplitudes at this order contain only c_R3 − c_GB/2 [3, Eq. 16], which runs with 209/360 − 212/360 = −1/120. The R³ pole alone would give the wrong sign. In four dimensions the Gauss-Bonnet term is topological, so this combination is what G_C3 should correspond to (argued).
- *From a newer amplitude.* Bern et al. 2026 print the finite two-loop amplitude with coupling and logarithms in one formula [4, Eq. 4.27]. Its logarithms add up to −¼ ln μ² beside −60 c, which gives −1/120 again.

**Step 7: a published statement.** [3], with [2]'s action and signature, finds that the amplitude's μ-derivative is proportional to 1/120 + μ∂c/∂μ [3, Eq. 17], and says: "Requiring that the remainders are independent of μ allows to determine the μ-dependence of the coupling c(μ)" [3, after Eq. 17]. Its note 73 gives the solution, c(μ) = 1/120 log(λ/μ). In [3] c is in units of X, so this is Step 3 for N_b − N_f = 2, and it holds for all helicities. Version 1 (February 2020) has the same equation and the same footnote text.

**Step 8: against `perturbative-slope-sign.md`.** This check agrees with the partial at every step and with all its numbers. It adds three things that the partial assumes or leaves out: the R³ insertion is computed, which fixes its sign and the sign in G_C3 = +c without reading curvature conventions; Eq. 13 is recomputed from the cut; and the published running [3] also settles the factor of two. On the cause of the half in [1, Eq. 44] it claims less. Eq. 44 equals [2, Eq. 14] taken per ln μ², as the partial says, but κ² = 16πG_N or a single graviton state would give the same half, and [1] shows no derivation.

```check
import itertools
from fractions import Fraction as F
import numpy as np
loose, near = near, lambda v, w, rel=0., abs=0.: loose(v, w, rel=rel, abs=abs)     # only the stated allowance
rng, n2 = np.random.default_rng(4849), lambda m: bin(m).count("1")
ang = lambda a, b: a[0] * b[1] - a[1] * b[0]
# ---- A. four-graviton (++++) amplitude of S = int sqrt(-g) [R/(16 pi G) + chat Riem^3], mostly plus, spheres with R > 0.
# First order in chat: M = i chat * Riem^3 on the classical solution of four plane waves, terms with each wave once.
eta = np.diag([-1., 1, 1, 1]); sig = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
vec = lambda l, lt: np.einsum("mab,ba->m", sig, np.outer(l, lt)) / 2                  # null vector from two spinors
def ein(s, A, B):                                                                     # fields are dicts {set of waves (bit mask): array}, at most two waves
    out = {}
    for (a, x), (b, y) in itertools.product(A.items(), B.items()):
        if not a & b and n2(a | b) <= 2: out[a | b] = out.get(a | b, 0) + np.einsum(s, x, y)
    return out
def add(*terms):
    out = {}
    for c, A in terms:
        for a, x in A.items(): out[a] = out.get(a, 0) + c * x
    return out
on = lambda s, A: {a: np.einsum(s, x) for a, x in A.items()}
def curvature(h, K):                                                                  # Riem^{ab}_{cd} and Ricci_{bd} of g = eta + h
    E = {0: eta + 0j}; d = lambda A: {a: 1j * np.multiply.outer(eta @ K[a], x) for a, x in A.items() if a}
    H = ein("ab,bc->ac", ein("ab,bc->ac", E, h), E); gi = add((1, E), (-1, H), (1, ein("ab,bc->ac", ein("ab,bc->ac", H, h), E)))
    dg = d(h); low = add((.5, on("bac->abc", dg)), (.5, on("cab->abc", dg)), (-.5, dg)); G = ein("ad,dbc->abc", gi, low); dG, GG = d(G), ein("ace,edb->abcd", G, G)
    R = add((1, on("cadb->abcd", dG)), (-1, on("dacb->abcd", dG)), (1, GG), (-1, on("abdc->abcd", GG)))
    return ein("aecd,eb->abcd", R, gi), on("abad->bd", R)
def allplus():
    c2 = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s); L, Lt = c2(4, 2), c2(4, 2)
    Lt[2:] = np.linalg.solve(L[2:].T, -(np.outer(L[0], Lt[0]) + np.outer(L[1], Lt[1])))  # momentum conservation
    k = np.array([vec(*x) for x in zip(L, Lt)]); K = {m: sum(k[i] for i in range(4) if m >> i & 1) for m in range(1, 16)}
    eps = [eta @ vec(q, Lt[i]) * 2 ** .5 / ang(q, L[i]) for i, q in enumerate(c2(4, 2))]; h = {1 << i: np.outer(e, e) for i, e in enumerate(eps)}
    sq = {m: K[m] @ eta @ K[m] for m in K}; h.update({a: -2 / sq[a] * x for a, x in curvature(h, K)[1].items() if n2(a) == 2})   # second-order field
    R, Ric = curvature(h, K); assert max(np.abs(x).max() for x in Ric.values()) < 1e-10 * max(np.abs(x).max() for x in R.values())
    M = 1j * sum(np.einsum("abcd,cdef,efab->", R[a], R[b], R[c]) for a, b, c in itertools.product(R, repeat=3) if a + b + c == 15 and a | b | c == 15)
    T = ang(Lt[0], Lt[1]) * ang(Lt[2], Lt[3]) / ang(L[0], L[1]) / ang(L[2], L[3])
    return M / (1j / 16 * T ** 2 * -sq[3] * sq[6] * sq[5])                                # kappa = 1; s_ij here in the (+---) sign
for _ in range(3): assert abs(allplus() - 60) < 1e-6                                     # M = +60 i chat (kappa/2)^4 T^2 s12 s23 s13, so c = -chat against [2, Eq. 6]
# ---- B. the ln mu^2 term of [2, Eq. 13] from the cut: one-loop amplitude [2, Eq. 16] times tree [2, Eq. 17]; kappa/2 = 1, metric (+---)
def sp(p): q = np.abs(p[0]) / p[0]; p = p * q; r = (p[0] + p[3]) ** .5; l = np.array([r, (p[1] + 1j * p[2]) / r]); return l, q * l.conj()
A = lambda a, b: ang(a[0], b[0]); B = lambda a, b: -ang(a[1], b[1]); inv = lambda a, b: 2 * (a[0] * b[0] - a[1:] @ b[1:])
tree = lambda a, b, c, d, s: 1j * s * A(a, b) ** 6 / (A(b, c) * A(c, d) * A(d, a) * A(b, d) * A(d, c) * A(c, a))       # helicities - - + +
def log_coefficient(z, N=2., w=1.3):                                                     # z: direction of k3; k1, k2 along a fixed axis
    null = lambda e, v: w * np.r_[e, v]; x0 = np.array([.48, .6, .64]); k = [null(-1, -x0), null(-1, x0), null(1, z), null(1, -z)]; S = [sp(p) for p in k]
    s, t, u = inv(k[0], k[1]), inv(k[1], k[2]), inv(k[0], k[2]); ph = lambda a, b, c, d: B(a, b) * B(c, d) / A(a, b) / A(c, d)
    e1 = np.cross(z, x0); e1 /= np.linalg.norm(e1); e2 = np.cross(z, e1); cut = 0
    for c, wc in zip(*np.polynomial.legendre.leggauss(12)):
        for f in 2 * np.pi * np.arange(12) / 12:
            v = c * z + (1 - c * c) ** .5 * (np.cos(f) * e1 + np.sin(f) * e2); a, b = null(1, v), null(1, -v); X = s * s + inv(k[0], a) ** 2 + inv(k[1], a) ** 2
            loop = -1j / (4 * np.pi) ** 2 * N / 240 * ph(S[0], S[1], sp(a), sp(b)) ** 2 * (X - s * s - t * t - u * u)      # soft-graviton limit subtracted
            cut += wc / 2 / 12 * loop * tree(sp(-a), sp(-b), S[2], S[3], s) / (16 * np.pi)                                 # two identical gravitons
    per = 2 * cut / (2j * np.pi) / (ph(*S) ** 2 * s * (s * s - 6 * t * u))                # both diagrams; form of [2, Eq. 32]; same number in each channel
    return per * -15 / (-1j / (4 * np.pi) ** 4 * N / 8), tree(S[0], S[1], S[2], S[3], s) / 1j, s * s * s / (t * u)
for z in ([.8, 0, .6], [.28, -.96, 0], [-.36, .48, .8]): assert abs(log_coefficient(np.array(z))[0] - 1) < 1e-9
z = np.array([.48, .6, .64]) + [3e-4, 0, 0]; _, T, size = log_coefficient(z / np.linalg.norm(z)); assert abs(T / size - 1) < 2e-3 and size > 0   # forward: M = i T, T > 0, attraction
# ---- C. exact numbers. M = -60 i c + (loop) with loop = -i X (Nb - Nf)/8 ln mu^2, X = (kappa/2)^2/(4 pi)^4 = 8 pi G/(256 pi^4) = G/(32 pi^3)
X, states = F(8, 256), 2
per_ln_mu2 = F(states, 8) / -60; assert -60 * per_ln_mu2 - F(states, 8) == 0             # M independent of mu
slope = 2 * per_ln_mu2 * X; assert slope == F(-1, 3840) and 2 * per_ln_mu2 == F(-1, 120)  # per ln mu; [3, Eq. 17] has -1/120
printed = X * F(states, 240); assert printed == F(1, 3840) == -slope and printed / 2 == F(1, 7680)                     # [2, Eq. 14]; [1, Eq. 44] is half of it
flow = -2 * F(43, 645120); assert flow == F(-43, 322560)                                 # [1, Eqs. 42 and 45] agree: t = ln k
ratio = flow / slope; assert ratio == F(43, 84) and flow / F(1, 7680) == F(-43, 42); near(float(ratio), .512, abs=.0005); near(float(slope), -2.604e-4, abs=5e-8)
# ---- D. other routes to -1/120 and to the direction of k
dR3, dGB = 4 * F(209, 1440), 2 * F(53, 90); assert dR3 - dGB / 2 == F(-1, 120) and dR3 == F(209, 360)                  # bare couplings of [3, Eq. 3] fixed
s, t = F(3, 7), F(5, 11); u = -s - t; f = lambda a, b, c: a * (3 * b * b + 3 * c * c - 2 * a * a)                      # [4, Eq. 4.27], Nf = 0
logs = -F(0 - 2, 120) * (f(s, t, u) + f(t, u, s) + f(u, s, t)) / (s * t * u); assert logs == F(-1, 4) and 2 * logs / 60 == F(-1, 120)
assert F(10, 180) - F(6, 12) + F(3, 2) - 2 * (F(4, 180) - F(1, 12)) == F(53, 45) == dGB                                # heat kernel, Riem^2 = 1, Ricci = 0: [1, Eq. B4]
assert F(23, 241920) / slope == F(-23, 63); near(float(F(-23, 63)), -.365, abs=.0005)     # the natural scheme, if its sign convention is that of [1]
```

## What it changes

- **"The mismatch"** now reads: ratio −43/42, "nearly equal size, opposite sign". It should read: +43/84, same sign, about half the size.
- **"Perturbative value"**: b = −1/(3840π³). The "factor of two" is settled in favour of κ² = 32πG_N, N_b − N_f = 2 and a derivative in ln μ.
- **Step 0** is done. In **step 5** the number to beat is +43/84.
- **Step 5, second regulator:** +23/(241920π³) becomes −23/63 (−0.365) of the perturbative slope, if its C³ sign convention is [1]'s. The natural scheme then has the wrong sign, and the remark that it has "the perturbative sign" falls.
- **"What it predicts"**: the slope no longer has to flip its sign relative to [1]. It has to grow by 84/43, about 1.95.
- **The kill condition on step 0** ("mis-normalised in a way that removes the mismatch") is met in part. The sign difference is removed, a factor of 0.512 remains. Whether that counts is the coordinator's decision.

## What was tried and not done

- **Independence.** The task text names both ratios, and the partial's title and claims 1 to 3 had been seen. The derivation was written down and hashed before the rest of the partial was read. Gemini 4 Neon derived both numbers separately from [1] and [2] only, without the task, the partial or this file, and found the same. Its instructions asked whether Eq. 44 is right in sign and size and named no answer. The Gauss-Bonnet test in Step 5 and the other causes of the half in Step 8 are its points. The other run of this task was not looked for.
- **Not recomputed:** the flow's −43/322560, and the one-loop amplitude [2, Eq. 16]. [3] and [4] obtain the same logarithm from full two-loop calculations.
- **Not opened:** the journal versions of [2] and [3], and Del Porro et al. 2025, whose value is the proposal's.
- **Search.** One web search for a published sign, then the papers it led to. [3] is the only explicit statement found. A longer search may find others.
- **Not done:** the size of the infrared logarithms, and a flow that keeps the momentum dependence. That flow decides whether the remaining factor comes from the truncation.

## Sources

1. Baldazzi, Falls, Kluth & Knorr 2023, "Robustness of the derivative expansion in Asymptotic Safety", arXiv:2312.03831v1. **Opened** (TeX and PDF): Secs. II, III A and III B, Apps. A and B. Journal version, Phys. Rev. D 113, 026005 (2026), **opened**: Eqs. 59 to 62.
2. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422v1. **Opened** in full (TeX and PDF).
3. Abreu, Febres Cordero, Ita, Jaquier, Page, Ruf & Sotnikov 2020, "The Two-Loop Four-Graviton Scattering Amplitudes", arXiv:2002.12374v2 (29 May 2026). **Opened** (TeX and PDF): Eqs. 1 to 3, 16 and 17, note 73. Version 1 opened for comparison.
4. Bern, Chen, Herrmann, Morales, Roiban & Ruf 2026, "Two-Loop n-Point Identical Helicity Amplitude for Gravity Minimally Coupled to a Chiral Fermion", arXiv:2611.12096v1. **Opened** (TeX and PDF): Sec. 4, Eqs. 4.23 to 4.27.
