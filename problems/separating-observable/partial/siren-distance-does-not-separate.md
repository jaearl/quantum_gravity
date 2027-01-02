# Gravitational-wave distances do not separate the approaches by their running dimension

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
A bright standard siren gives two distances to one source, one from gravitational waves and one from light. Calcagni et al. [1, 2] predict their ratio from each approach's running dimension of spacetime. They find that only group field theory, spin foams and loop quantum gravity (GFT/SF/LQG) could give a visible signal. That would make the ratio a separating observable: possibly at the percent level for those approaches, nothing for the others.

It does not separate them. The signal needs Γ = d_H/2 − d_H^k/d_S above 1 at the source's distance, and [1] gets this from a spectral dimension d_S that comes down to 4 from above. The calculation cited for that behaviour [3] calls the peak a discretisation artefact. For the whole class of states in [3], the excess is bounded here. With l_max the largest lattice spacing in the superposition and s the single-lattice curve,

**0 < d_S/d − 1 ≤ s(ℓ²/l_max²) − 1 ≃ l_max²/(4ℓ²), for ℓ ≫ l_max.**

The same states also have a Hausdorff dimension d_H that approaches its limit from **below**, and more slowly. With [3]'s own ball volume and its weights w,

**Γ − 1 → −(3/2) ⟨l⟩_w/ℓ,**

so far above the cell size Γ is below 1 and there is no overshoot at all. For a single lattice Γ < 1 at every scale tried. The linear term depends on how the radius is counted (item 4). Without it, Γ − 1 is at most about (19/16) l_max²/ℓ².

With Planck-size cells at 40.7 Mpc, |Γ − 1| is 1.8 × 10⁻⁵⁹, or 2 × 10⁻¹¹⁸ without the linear term. An excess of [1]'s 2% there needs cells of at least 11 Mpc with [3]'s radius, or about 5 Mpc (single lattice) with the shifted one. [2] allows that the length scale in near-classical states "may be much larger than the Planck length"; these figures say how much larger.

The approaches do then give different numbers, but none is measurable:

| Approach (input from [1, 2], single scale ℓ_P unless stated) | d_GW/d_EM − 1 at 40.7 Mpc, size |
|---|---|
| GFT/SF/LQG, states of [3], cells of size ℓ_P (local deficit 1 − Γ, this file) | 1.8 × 10⁻⁵⁹ |
| Asymptotic safety, Hořava–Lifshitz, string theory (low energy), Stelle gravity (Γ_UV = 0) | 6 × 10⁻⁶⁰ |
| Causal dynamical triangulations (Γ_UV = −2/3) | 1 × 10⁻⁹⁸ |
| Best low-redshift precision quoted in [2] for the Einstein Telescope | 10⁻³ |
| DECIGO, "about one order of magnitude smaller" [2] | 10⁻⁴ |

The largest entry is 54.7 orders below the DECIGO figure (55.7 below the Einstein Telescope's). Averaging down to it would take about 3 × 10¹⁰⁹ DECIGO events.

## Read in the sources
- **The formula.** [1, 2]: h ∝ 1/d_GW, with d_GW/d_EM = 1 + ε(d_EM/ℓ_*)^{γ−1} and ε = ±|γ − 1|. For γ = 0, h ∝ (1/ℓ_*) ln(1 + ℓ_*/d_EM). Here γ is the value of Γ = d_H/2 − d_H^k/d_S on a plateau. General relativity has Γ = 1.
- **Who is left.** [1]: "Thus, only GFT, SF or LQG could generate a signal". The reason given is that d_S "overshoots the asymptote and decreases again", citing [3]. κ-Minkowski space and Padmanabhan's model are dropped because their Γ − 1 falls as (ℓ_P/d_EM)², below 10⁻¹¹⁶ [1].
- **What is left open.** [2] says that, although minimal areas and volumes are Planckian, "the effective length scale encoded in quantum geometry states defining macroscopic near-classical geometries may be much larger than the Planck length". It goes on: "It remains to be seen whether realistic quantum states could produce a dimensional flow such that" Γ_meso − 1 is of order 10⁻². The later review repeats the claim "unless some yet unknown theoretical constraints limited the size of the effect" [5]. The results below are such a constraint, for the states of [3].
- **The peak.** [3], on a single lattice state: the peak has "approximate height" 1.22 d, and "We consider these features as discretization artefacts". The earlier paper [4] gives the curve for one dimension, d_S = 2τ[1 − I₁(τ)/I₀(τ)], with its maximum 1.22 at τ ≈ 1.70. The flow [3] does regard as physical is a plateau **below** the topological dimension.
- **The Hausdorff dimension.** [3] gives the ball volume on a lattice as (2^d/d!) ∏ₙ(R + n), n = 0 … d − 1, with R the graph distance in units of the spacing. Hence d_H(R) = R Σₙ 1/(R + n). For superpositions, ⟨V(R)⟩ ∝ Σ_j w_j l_j^d ∏ₙ(R/l_j + n). [3] sees "no dimensional flow due to quantum effects in the Hausdorff and walk dimension" and treats this flow too as a lattice artefact.
- **The profile used in [2]** for these approaches comes from "*ad hoc* analytic expressions" meant to reproduce [3], with its maximum near 40 ℓ_P [2, caption of the spectral-dimension figure].
- **Later spin-foam work.** In a restricted cuboid model, sub-leading orders "merely determine the form of a local maximum around the discreteness scale" [6]. A frusta model [7] speaks of a "smoothening of discreteness peaks". I found no spin-foam calculation claiming d_S > 4 at large scales.

## Derived here
1. **An exact ceiling.** The states of [3] have return probability P(τ) = Σ_j w_j p(τ/l_j²)^d, with w_j = |c_j|² ≥ 0 and p(x) = e^{−x}I₀(x). ([3] prints e^{+τ}, which would make d_S negative at large τ; [4] has the minus sign.) Then

   d_S(τ) = −2 d ln P/d ln τ = d · Σ_j q_j s(τ/l_j²), with q_j = w_j p_j^d / Σ_k w_k p_k^d and s(x) = 2x[1 − I₁(x)/I₀(x)].

   The q_j are positive and sum to one, so d_S/d is a weighted average of single-lattice values. This holds for any coefficients c_j and any spectrum l_j. Two results follow. First, d_S ≤ 1.218 d always. Second, s decreases towards 1 for x > 1.70 (checked numerically), so once ℓ² = τ > 1.70 l_max², d_S/d ≤ s(ℓ²/l_max²).
2. **The tail.** At large x, s(x) = 1 + 1/(4x) + O(x⁻²). So d_S/d − 1 → ⟨l²⟩/(4ℓ²), with ⟨l²⟩ = Σ w l^{d+2}/Σ w l^d ≤ l_max². The excess is positive but always falls as the inverse square of the distance. Superposition changes the length, not the power.
3. **Into Γ, with [3]'s own Hausdorff dimension.** I let the three spatial dimensions run and add one for time: d_H = 1 + d_H,space, d_S = 1 + d_S,space, ℓ = R, τ = R². Combining [3]'s exact spatial d_H with d_H^k = 4 is a choice. [2] makes the same combination, but with an *ad hoc* d_H that approaches 4 from below as 1/ℓ², not 1/ℓ. Write m₁ = Σwl/Σw and m₂ = Σwl²/Σw. Expanding [3]'s volume gives, exactly,

   d_H,space = 3 − (3m₁R + 4m₂)/(R² + 3m₁R + 2m₂) < 3.

   - **Single lattice:** Γ − 1 = −(3/2)(l/ℓ) + (43/16)(l/ℓ)² + …, of which 3/16 comes from d_S and 5/2 from d_H. Γ stays below 1 for all R sampled from 0.1 to 10⁴.
   - **Superpositions:** Γ − 1 → −(3/2) m₁/ℓ. The excess can win only in a window that closes near ℓ = ⟨l²⟩/(8m₁), with ⟨l²⟩ from item 2. For l = 1 … 100 and w = l^(−a−1), the maximum of Γ − 1 is 0.053, 0.057 and 0.010 for a = 1, 2, 3, all at ℓ ≈ 100–112. For a = −1 and 5 it is never positive.
   - **Largest possible overshoot:** d_S,space ≤ 1.218 × 3 and d_H,space < 3 give Γ − 1 < 0.140. A state of tiny cells with a very small weight on one large size comes close to this (0.1403 in the check block), again only at ℓ ≈ 1.3 l_max.
   - **At 40.7 Mpc:** m₁ = ℓ_P gives Γ − 1 = −1.8 × 10⁻⁵⁹. Since ⟨l²⟩ ≤ l_max², a positive value of any size (with [3]'s radius) needs l_max ≳ (8 m₁ ℓ)^½, about 13 μm when m₁ = ℓ_P.
   - **For Γ − 1 = 0.02** the spectral excess alone must reach it, because d_H can only lower Γ. That needs l_max ≥ 11 Mpc if all four dimensions run, 12.7 Mpc if three do. In the four-dimensional case, cells larger than 3.6 Mpc must also carry at least 8% of the return probability at that scale.
4. **The linear term is a matter of counting.** [3]'s volume is R(R+1)(R+2) up to a factor. In terms of ρ = R + 1 it is ρ³ − ρ, with no ρ² term, so d_H,space = 3 + 2/ρ² + … and the single lattice has Γ − 1 → +(19/16)/ρ² instead. For a superposition the shift R → R + m₁ does the same: d_H,space − 3 → (6m₁² − 4m₂)/ρ² ≤ 2m₁²/ρ². Counting vertices of Z³ within graph distance R directly gives (4R³ + 6R² + 8R + 3)/3, for example 7 at R = 1 where [3]'s formula gives 8. Its linear term is half as large, 3 − 3/(2R). So neither the sign nor the coefficient of the tail is a prediction. What survives every version is the size: at most of order l/ℓ, and any excess at most of order (l_max/ℓ)². In the shifted version a 2% excess at 40.7 Mpc needs 5.2 Mpc cells for a single lattice.
5. **Another reading: the exponent acts all along the path.** Setting ℓ = d_EM is the step [2] itself takes for κ-Minkowski space and Padmanabhan's model. If instead ln(d_GW/d_EM) = ∫(Γ − 1) d ln r, the linear term gives −(3/2) m₁/r₀. The integral is dominated by its lower end r₀, where the wave zone begins. With r₀ = 3000 km (one wavelength at 100 Hz) and m₁ = ℓ_P this is −8 × 10⁻⁴², far above the local value but still 37 orders below 10⁻⁴. A 1% shift would need cells of about 20 km, a shift of 10⁻⁴ cells of about 200 m, and it would be the same for every distant source at that frequency. Without the linear term (item 4) the shift is at most (19/32) l_max²/r₀², or 2 × 10⁻⁸³ for Planck cells.
6. **Why [1] gets a visible signal instead.** It holds γ fixed at a value above 1 with ℓ_* = ℓ_P. For ε > 0 the local exponent d ln d_GW/d ln d_EM is 1 + (γ−1)X/(1+X), with X = (γ−1)(d_EM/ℓ_*)^{γ−1}. This rises with distance towards γ, not 1. So with a constant γ > 1 the wave never returns to four-dimensional scaling. The states of [3] do return to it, from below with [3]'s own d_H. The fixed-γ formula therefore does not describe them at d ≫ l_max.
7. **Even with the fixed-γ formula, [2]'s own solar-system step nearly closes the window.** [2] finds Γ_meso − 1 < 10⁻⁵ from Cassini, if h₀₀ is the Newtonian potential and nothing screens it. Carried back to sirens, which [2] does not do, this leaves a ratio shift of 1.0 × 10⁻⁵ both at 40.7 Mpc and at 16 Gpc. That is 100 times below 10⁻³ and 10 times below 10⁻⁴, so about 10⁴ events at the first precision or 100 at the second would be needed, with systematic errors below 10⁻⁵.

## Computed here

```check
import numpy as np, math

n = 1200
th = (np.arange(n) + 0.5) * np.pi / n
def series(x):
    return (2 * math.pi * x) ** -0.5 * (1 + 1 / (8 * x) + 9 / (128 * x * x)), 1 + 1 / (4 * x) + 1 / (4 * x * x)
def lattice(x):
    # p(x) = exp(-x) I0(x) and s(x) = 2x (1 - I1/I0), from the integral form;
    # large-x series beyond x = 2000, where the grid would be too coarse
    if x > 2000:
        return series(x)
    w = np.exp(-x * (1 - np.cos(th)))
    a, b = w.mean(), (w * (1 - np.cos(th))).mean()
    return a, 2 * x * b / a

# single lattice: peak of refs [3, 4]
xs = np.linspace(1.0, 3.0, 2001)
s = np.array([lattice(x)[1] for x in xs])
near(s.max(), 1.22, rel=3e-3)
near(xs[s.argmax()], 1.70, rel=3e-3)
top = s.max()
# decreasing beyond the peak, and the 1/(4x) tail
g = np.array([lattice(x)[1] for x in np.logspace(math.log10(1.75), 4, 300)])
assert (np.diff(g) < 0).all() and (g > 1).all()
near((lattice(1e3)[1] - 1) * 4e3, 1, rel=2e-3)
near(lattice(1900.0)[0], series(1900.0)[0], rel=1e-9)
near(lattice(1900.0)[1] - 1, series(1900.0)[1] - 1, rel=1e-5)

# superpositions |c_j|^2 = j^(-a-1), l_j = j up to 100, d = 3 and 4
J = np.arange(1.0, 101.0)
for d in (3, 4):
    for a in (-1, 1, 2, 3, 5):
        w = J ** (-a - 1.0)
        def ds(tau):
            v = np.array([lattice(tau / l**2) for l in J])
            q = w * v[:, 0] ** d
            return (q * v[:, 1]).sum() / q.sum()     # d_S / d
        for tau in (1.0, 30.0, 1e3, 3e4, 1e5):
            r = ds(tau)
            assert r <= top + 1e-9
            if tau > 1.71 * J.max() ** 2:
                assert 1 < r <= lattice(tau / J.max() ** 2)[1] + 1e-9
        # tail set by <l^2>; direct derivative of ln P as a cross-check
        m2 = (w * J ** (d + 2)).sum() / (w * J ** d).sum()
        near((ds(3e6) - 1) * 4 * 3e6 / m2, 1, rel=5e-3)
        lnP = lambda t: math.log(sum(wi * lattice(t / l**2)[0] ** d for wi, l in zip(w, J)))
        e = 1e-3
        near(-2 * (lnP(3e3 * math.exp(e)) - lnP(3e3 * math.exp(-e))) / (2 * e) / d, ds(3e3), rel=1e-5)

# numbers at GW170817 (lengths in Mpc, l_P as used in refs [1, 2])
lp, D, L = 5e-58, 40.7, 15960.0
near(lp / D / 2, 6.1e-60, rel=0.01)        # Gamma = 0: d ln(1 + l/d)/l = 1 - l/(2d)
largest = 1.5 * lp / D                     # linear Hausdorff term, one lattice, l = l_P
near(largest, 1.8e-59, rel=0.03)
near((5 / 3) * (lp / D) ** (5 / 3), 1.09e-98, rel=0.01)
near(19 / 16 * (lp / D) ** 2, 1.8e-118, rel=0.01)
near(math.log10(1e-4 / largest), 54.7, rel=0.001)
near(math.log10(1e-3 / largest), 55.7, rel=0.001)
near((1e-4 / largest) ** 2, 3e109, rel=0.03)
# Gamma - 1 = 0.02 -> d_S/4 - 1 = 1/0.98 - 1; spacing needed at 40.7 Mpc
need = 1 / 0.98 - 1
lo, hi = 1.75, 1e3
for _ in range(80):
    m = (lo * hi) ** 0.5
    if lattice(m)[1] - 1 > need: lo = m
    else: hi = m
near(D / math.sqrt(lo), 11.2, rel=0.01)
# cells below 3.6 Mpc add at most `small`; the rest at most top - 1
small = lattice((D / 3.6) ** 2)[1] - 1
near((need - small) / (top - 1 - small), 0.085, rel=0.02)

# Hausdorff dimension of [3]: single lattice and superpositions, d = 3 plus time
def dH(R, l, w):
    V = w * R * (R + l) * (R + 2 * l)
    return (w * R * (3 * R * R + 6 * l * R + 2 * l * l)).sum() / V.sum()
def Gam(R, l, w, hR=None):
    # hR: radius fed to the volume formula, if shifted
    v = np.array([lattice((R / k) ** 2) for k in l])
    q = w * v[:, 0] ** 3
    r = R if hR is None else hR
    return (1 + dH(r, l, w) * R / r) / 2 - 4 / (1 + 3 * (q * v[:, 1]).sum() / q.sum())
one = np.ones(1)
for R in (0.3, 2.0, 50.0):
    near(dH(R, one, one), R * sum(1 / (R + k) for k in range(3)), rel=1e-12)
assert max(Gam(R, one, one) for R in np.logspace(-1, 4, 300)) < 1
near((Gam(1e4, one, one) - 1) * 1e4, -1.5, rel=1e-3)
near(((Gam(300.0, one, one) - 1) * 300 + 1.5) * 300, 43 / 16, rel=0.01)
Rs = np.logspace(0, 4, 400)
for a, target in ((-1, None), (1, 0.053), (2, 0.057), (3, 0.010), (5, None)):
    w = J ** (-a - 1.0)
    G = np.array([Gam(R, J, w) for R in Rs]) - 1
    m1, m2 = (w * J).sum() / w.sum(), (w * J**2).sum() / w.sum()
    near(3 - dH(500.0, J, w), (3 * m1 * 500 + 4 * m2) / (500**2 + 3 * m1 * 500 + 2 * m2), rel=1e-9)
    near((Gam(1e6, J, w) - 1) * 1e6 / m1, -1.5, rel=1e-3)
    if target is None:
        assert G.max() < 0
    else:
        near(G.max(), target, rel=0.02)
        assert 95 < Rs[G.argmax()] < 116
        near(Rs[G > 0].max(), (w * J**5).sum() / (w * J**3).sum() / (8 * m1), rel=0.5)
# two-size state close to the ceiling
near(1 - 4 / (1 + 3 * top), 0.1404, rel=1e-3)
two, wt = np.array([1.0, 1e6]), np.array([1.0, 1e-9])
near(max(Gam(1e6 * x, two, wt) for x in np.linspace(1.1, 1.6, 60)) - 1, 0.1403, rel=2e-3)
# radius shifted by one step: no linear term, small excess
near((Gam(100.0, one, one, 99.0) - 1) * 1e4, 19 / 16, rel=2e-3)
def spacing(f, lo):
    hi = 100.0
    for _ in range(60):
        m = (lo + hi) / 2
        if f(m) > 0.02: lo = m
        else: hi = m
    return D / lo
near(spacing(lambda x: Gam(x, one, one, x - 1) - 1, 2.0), 5.2, rel=0.01)
near(spacing(lambda x: 1 - 4 / (1 + 3 * lattice(x * x)[1]), 1.35), 12.7, rel=0.01)
# vertices of Z^3 within graph distance R, counted
for R, c in ((1, 7), (2, 25), (6, 377)):
    k = np.abs(np.arange(-R, R + 1))
    count = (k[:, None, None] + k[None, :, None] + k[None, None, :] <= R).sum()
    assert count == c == (4 * R**3 + 6 * R**2 + 8 * R + 3) // 3
near(math.sqrt(8 * 1.6e-35 * D * 3.0857e22), 1.3e-5, rel=0.03)      # metres

# exponent accumulated from r0 = 3000 km (metres; l_P = 1.6e-35 m)
near(1.5 * 1.6e-35 / 3e6, 8e-42, rel=1e-6)
near(math.log10(1e-4 / 8e-42), 37.1, rel=0.001)
near(0.01 * 3000 / 1.5, 20, rel=1e-9)      # km, linear term
y = np.linspace(0, math.log(1e6), 2001)    # full integral, 20 km cells
f = np.array([Gam(150 * math.exp(v), one, one) - 1 for v in y])
near(((f[1:] + f[:-1]) / 2 * np.diff(y)).sum(), -0.0099, rel=0.01)
near(19 / 32 * (1.6e-35 / 3e6) ** 2, 1.7e-83, rel=0.02)

# fixed-gamma formula: the 2% bound, its growth with distance, and Cassini
near(0.017 * (D / lp) ** 0.017, 0.17, rel=0.01)
near(0.020 * (D / lp) ** 0.020, 0.30, rel=0.01)
def expo(d, c=0.02):
    X = c * math.exp(c * math.log(d / lp))
    return 1 + c * X / (1 + X)
assert expo(D) < expo(1e12) < expo(1e60) < expo(1e200) < 1.02
near(expo(1e200) - 1, 0.02, rel=1e-3)
AU = 1.496e11 / 3.0857e22
c = 1e-5
for _ in range(50):
    c = 1e-5 / (AU / lp) ** c
near(c, 1e-5, rel=2e-3)
near(c * (D / lp) ** c, 1.0e-5, rel=1e-3)
near(c * (L / lp) ** c, 1.0e-5, rel=1e-3)
```

The check on 0.17 and 0.30 reproduces the size of [2]'s Table of γ bounds (γ < 1.017 and 1.020 for GW170817 at ℓ_* = ℓ_P): both match the roughly 20–35% distance error of that event.

## What it assumes
- The scaling argument of [1, 2] itself: that h falls as a power Γ set by the dimensions. This file does not test it.
- ℓ = d_EM in Γ(ℓ) (item 5 gives the alternative of integrating along the path), and ℓ² = τ, as [3] reads the diffusion time. With the other common choice, τ = 2ℓ², the spectral excess is halved.
- For the Hausdorff dimension: [3]'s ball volume and graph distance, three running spatial dimensions plus time, and [2]'s d_H^k = 4 (items 3 and 4).
- For item 1, the class of states in [3]: superpositions of hypercubic lattices Z^d with a Laplacian that scales as l⁻²(j). They are kinematical states, not solutions of the dynamics.
- Light travels as in general relativity, as [1, 2] assume.
- The first three rows of the table take ℓ_P as the only scale.

## What it leaves open
- States outside that class: other lattices, irregular complexes, or states solving the constraints. For any lattice whose Laplacian is analytic at small momentum, corrections should again start at (l/ℓ)² (argued, not shown), and their sign can differ.
- [2]'s remark that the effective length "may be much larger than the Planck length" is answered only by a size: an excess of 2% at 40.7 Mpc needs megaparsec cells. A state containing them is not excluded by the dimension argument alone. That it would not be an acceptable low-energy geometry is my judgement.
- Whether a spectral dimension defined by diffusion governs wave amplitudes at all.
- Other gravitational-wave observables in [2], such as strain noise, which depends on the Hausdorff dimension.
- **Criticism of the papers used:** three web searches and the titles of the 50 papers INSPIRE lists as citing [1] (30 December 2026) turned up no published criticism of this argument. I opened two of the 50, [5] and arXiv:2603.24593, besides [2].

## Sources
1. Calcagni, Kuroyanagi, Marsat, Sakellariadou, Tamanini & Tasinato 2019, "Gravitational-wave luminosity distance in quantum gravity", Phys. Lett. B 798, 135000, arXiv:1904.00384. **Opened** (TeX source): all sections up to the complementary constraints.
2. The same authors 2019, "Quantum gravity and gravitational-wave astronomy", arXiv:1907.02489. **Opened** in part (TeX source): introduction, dimensional flow, luminosity distance with varying spectral dimension, numerical constraints, solar-system tests, conclusions.
3. Calcagni, Oriti & Thürigen 2015, "Dimensional flow in discrete quantum geometries", Phys. Rev. D 91, 084047, arXiv:1412.8390. **Opened** in part (TeX source): the spectral and Hausdorff dimensions of superposition states and the discussion.
4. Calcagni, Oriti & Thürigen 2014, "Spectral dimension of quantum geometries", Class. Quantum Grav. 31, 135014, arXiv:1311.3340. **Opened** in part (TeX source): the lattice heat kernel and the closing sections.
5. arXiv:2012.08251, "Quantum gravity and gravitational-wave astronomy" (2020), review. **Opened** in part (TeX source): the luminosity-distance section.
6. arXiv:1803.10289, "Emergence of Spacetime in a restricted Spin-foam model". **Opened** in part (TeX source; text searched).
7. arXiv:2304.13058, "Curvature effects in the spectral dimension of spin foams". **Opened** in part (TeX source; text searched).
