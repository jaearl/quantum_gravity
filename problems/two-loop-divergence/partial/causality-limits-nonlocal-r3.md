# Causality limits the R³ coefficient of non-local gravity: any form factor with W ≠ 0 gives a graviton time advance, including a class a 2018 paper calls safe

- kind: step
- status: speculative
- by: codinhood

## Claim
`partial/nonlocal-gravity-r3-from-riemann-form-factor.md` (also by codinhood) found that ghost-free non-local gravity has a tree-level Goroff–Sagnotti term, c_{R³}/(m_P²/2) = −(3 + y)W/(2M_*⁴), and left open whether a principle limits the free number (3 + y)W. Causality of graviton scattering does.

1. **The graviton three-point amplitude is fixed by (3 + y)W alone.** In the normalisation of Caron-Huot, Li, Parra-Martinez & Simmons-Duffin [2], the +++ coupling is |ĝ₃| = 3|3 + y||W|/M_*⁴ at tree level. No other Taylor coefficient of the form factor enters, at any order in 1/M_*.
2. **It gives a time advance.** Put into Camanho, Edelstein, Maldacena & Zhiboedov's four-dimensional formula [1], one graviton polarisation is advanced for impact parameters below

   **b_c = [72 |3 + y||W| / Λ]^{1/4} / M_***, Λ = ln(L/b), L the infrared cutoff.

   At the one-loop finite point (3 + y = 6.71), b_c M_* = 10.6, 5.9, 3.4 for the n = 1 form factor and 6.5, 3.7, 2.1 for n = 2, at Λ = 1, 10, 100. For n ≥ 3, W = 0 and there is no advance from this term.
3. **The theory lacks the known cure.** [1] argues that only particles of spin above two can remove the advance. Non-local gravity is built to have no new particles. So its R³ coefficient has to be zero or small: no advance down to b = ν/M_* needs |3 + y||W| ≤ Λν⁴/72.
4. **A published statement needs correcting.** Giaccari & Modesto [3] say Weyl-basis theories with the form factor H_T are free of the problem because their first correction is 𝓡□ⁿ𝓡 with n ≥ 1. The n = 1 term is the problem: on shell Riem□Riem = −3 Riem³. Their statement holds only if H_T's polynomial has no linear term.

This does not determine the coefficient, and the ln μ² comparison is not done. The bar is not met.

## Read in the sources
[1] = Camanho, Edelstein, Maldacena & Zhiboedov, arXiv:1407.5597 (TeX).
- Subsection "Scattering of Gravitons in Four Dimensions", Eqs. `phseficpa`, `phaseonetwo`: δ₁,₂ = 2Gs(−log|β| ± 3|γ|/|β|⁴), |β| = b, with γ the coefficient of the +++ amplitude. "Thus we see that we have a causality problem for small enough $b = |\beta|$."
- Same subsection: the infrared logarithm is removed by comparing with propagation far away (Gao and Wald's criterion). So Λ here should be read as a number of order one to ten; Λ = 100 is the extreme case of a Hubble-size cutoff, which [2, Sec. 1] calls "an incredibly conservative assumption".
- Section "Fixing the Causality Problem by Adding Massive Particles": "massive spin two particles  do not help and that we need particles of higher spin".
- Introduction: "the discussion is invariant under field redefinitions".

[2] = Caron-Huot, Li, Parra-Martinez & Simmons-Duffin, arXiv:2201.06602 (TeX).
- Eq. `eq: full S to R4`: S = (1/16πG)∫√−g [R − (1/3!)α₃ R⁽³⁾ + …], R⁽³⁾ = Riem³ in the contraction used here; ĝ₃ = α₃ for the parity-even term. The +++ amplitude is (ĝ₃/2)√(8πG)([12][13][23])².
- Eq. `CEMZ 2`: the time-delay matrix is 4G[[Λ, 24ĝ₃/b̂⁴], [c.c., Λ]], which reproduces [1]'s result with γ = 8ĝ₃.
- Sec. 4: |ĝ₃|²M⁸ ≤ 24.9 log(M/m_IR) − 27.6, with M the mass of the lightest higher-spin state. It assumes crossing, analyticity and "Regge boundedness of scattering amplitudes".

[3] = Giaccari & Modesto, arXiv:1803.08748 (TeX).
- [3]: Theories with no Riemann-squared form factor have Einstein's tree amplitudes, so no time advance. This file does not dispute that (it is y = −3 here).
- [3]: On form factors H_T(p) = ½[ln p² + Γ(0, p²) + γ_E], p a polynomial in z = −σ□ (Eq. `HTombo`): "the first correction to the Einstein-Hilbert (EH) action is" 𝓡□ⁿ𝓡 with n ≥ 1, and "they do not lead to causality violation as proven in" [1].
- [3]: Section "Nonlocal gravity in Weyl basis", 𝓛 ∝ R + Cγ_C C + Rγ_R R: it violates causality for H₂ = H_K or σ□, because the Riemann-squared term "gives the same causality violation as computed in" its Gauss–Bonnet section, which is for D > 4. With H_T it "does not give a Shapiro's time advanced as shown in" [1].

[5] = Koshelev, Melichev & Rachwał, arXiv:2512.18006 (TeX), concluding section: "a desired growth of an amplitude justified by unitarity and causality bounds may be in tension with the solution" (its finite point), because of the value of q. That is a worry about large-momentum growth. The limit here is separate: it comes from the small-momentum number W and from the three-point amplitude.

## Derived here
1. **Reduction.** As in the earlier partial, Ricci terms can be removed at tree level, leaving Riem F₃(□) Riem. Expand F₃ in powers fₙ□ⁿ and take three on-shell gravitons. The flat □ acting on an on-shell leg gives zero.
   - n = 0 is the Gauss–Bonnet term up to Ricci terms: topological in four dimensions.
   - n = 1 survives only through the first-order change of □.
   - n ≥ 2: there are n boxes and only one can be replaced by its first-order change. Each remaining flat □ can be moved onto an on-shell leg, so the term vanishes.

   So only f₁ ∝ (3 + y)W contributes, exactly in 1/M_*. The residue of the massless pole in graviton–graviton scattering is fixed by it.
2. **Coupling.** Against R (not ½R) the coefficient of Riem³ is −(3 + y)W/(2M_*⁴). Matching to −ĝ₃/6 gives |ĝ₃| = 3|3 + y||W|/M_*⁴.
3. **Distance.** The smaller eigenvalue of [2]'s matrix is 4G(Λ − 24|ĝ₃|/b⁴). It is negative for b⁴ < 24|ĝ₃|/Λ, the formula of the Claim.
4. **Which of [3]'s form factors are safe.** In four dimensions [3]'s Weyl-basis action is R + ½C[(e^{H₂} − 1)/□]C, which is y = 0 with H₂ = 2ω. With p = a₁z + a₂z² + …, H_T = ½p² + … = ½a₁²z² + …, so W = a₁²/2. This is zero only for a₁ = 0. For H_K = α Ein(z), with Ein(z) = ln z + Γ(0, z) + γ_E, W = α²/2 − α/4, which is non-zero for every positive integer α. For H₂ = z, W = ½. So [3]'s verdict on H_K and σ□ stands in four dimensions, but its stated reason does not: the Riemann-squared term it names is topological there. The cause is the next term.

## Computed here
1. **The identity on the amplitude.** At random complex three-particle kinematics, the cubic on-shell amplitude of Riem□Riem, built from the first-order change of □, is −3.000000 times that of Riem³. This is a check independent of `proposals/zero-action-gravity/development/riem-box-riem.md` (by jaearl), which proves the identity on Ricci-flat backgrounds.
2. **The normalisation of ĝ₃.** The same code gives the Riem³ amplitude as ¾([12][13][23])² times the cube of the field normalisation √(32πG). With coefficient −α₃/(6·16πG) that is (α₃/2)√(8πG)([12][13][23])² in magnitude, as [2] prints.
3. **Distances.**

| Theory | \|ĝ₃\|M_*⁴ | b_c M_* at Λ = 1 | Λ = 10 | Λ = 100 |
|---|---|---|---|---|
| finite point, n = 1 (W = 25.9) | 522 | 10.6 | 5.9 | 3.4 |
| finite point, n = 2 (W = 3.73) | 75.0 | 6.5 | 3.7 | 2.1 |
| finite point, n ≥ 3 (W = 0) | 0 | none | none | none |
| Weyl basis, H₂ = H_K, α = 4 (W = 7) | 63 | 6.2 | 3.5 | 2.0 |
| Weyl basis, H₂ = z (W = ½) | 4.5 | 3.2 | 1.8 | 1.0 |
| Weyl basis, H₂ = z² (W = 1) | 9 | 3.8 | 2.2 | 1.2 |
| Ricci basis, y = −3 | 0 | none | none | none |

4. **Size of the window.** At the finite point, no advance down to b = 1/M_* needs |W| ≤ 0.21 even at Λ = 100 (0.0021 at Λ = 1). Down to b = 2/M_* it needs |W| ≤ 3.3 at Λ = 100 and 0.33 at Λ = 10. So n = 1 fails in every case listed. n = 2 fails in all of them too, though only by 12% for b = 2/M_*, Λ = 100.

```check
import math, itertools
import numpy as np
rng = np.random.default_rng(5)
eta = np.diag([-1., 1, 1, 1]).astype(complex)
sig = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1])]
vec = lambda l, lt: np.array([0.5*np.trace(s @ np.outer(l, lt)) for s in sig])
br = lambda a, b: a[0]*b[1] - a[1]*b[0]
cc = lambda: rng.normal(size=2) + 1j*rng.normal(size=2)
for trial in range(3):
    # three on-shell gravitons, all plus helicity: parallel angle spinors
    l = cc(); co = [cc()[0], cc()[0], 1.0]; lt = [cc(), cc()]
    lt.append(-(co[0]*lt[0] + co[1]*lt[1]))
    P = [eta @ vec(k*l, b) for k, b in zip(co, lt)]
    assert abs(sum(P)).max() < 1e-12
    E = []
    for k, b in zip(co, lt):
        r = cc(); E.append(eta @ (math.sqrt(2)*vec(r, b)/br(r, k*l)))
    Fs = [np.outer(p, e) - np.outer(e, p) for p, e in zip(P, E)]
    R = [0.5*np.einsum('ab,cd->abcd', F, F) for F in Fs]      # linear Riemann, h = e e
    up = lambda T: np.einsum('abcd,ae,bf,cg,dh->efgh', T, eta, eta, eta, eta)
    mix = [np.einsum('abcd,ce,df->abef', T, eta, eta) for T in R]
    I3 = sum(np.einsum('abcd,cdef,efab->', mix[i], mix[j], mix[k])
             for i, j, k in itertools.permutations(range(3)))
    sq = (br(lt[0], lt[1])*br(lt[0], lt[2])*br(lt[1], lt[2]))**2
    near(abs(I3/sq), 0.75, rel=1e-9)
    def dbox(k, j):          # first-order change of box (graviton k) acting on Riemann of j
        T, p, q, h = R[j], P[j], P[k], np.outer(E[k], E[k])
        low = 0.5j*(np.einsum('m,al->mal', q, h) + np.einsum('a,ml->mal', q, h) - np.einsum('l,ma->mal', q, h))
        Gm = np.einsum('mal,lq,mn->naq', low, eta, eta)
        pu = eta @ p
        A = -(2j*np.einsum('naq,n->aq', Gm, p) + 1j*np.einsum('naq,n->aq', Gm, q))
        return ((pu @ h @ pu)*T + np.einsum('aq,qbcd->abcd', A, T) + np.einsum('bq,aqcd->abcd', A, T)
                + np.einsum('cq,abqd->abcd', A, T) + np.einsum('dq,abcq->abcd', A, T))
    B = sum(np.einsum('abcd,abcd->', up(R[i]), dbox(k, j)) for i, j, k in itertools.permutations(range(3)))
    near((B/I3).real, -3.0, rel=1e-8)
    assert abs((B/I3).imag) < 1e-8
# normalisation: kappa^2 = 32 pi G, 1/(16 pi G) = 2/kappa^2; alpha3/6 * 2/kappa^2 * kappa^3 * 3/4 = (1/2) sqrt(8 pi G)
G = 0.37; kap = math.sqrt(32*math.pi*G)
near(2/kap**2/6*kap**3*0.75, 0.5*math.sqrt(8*math.pi*G), rel=1e-12)
# flip element: (1/2) g3 phat^4/p^2 against 1/p^2 -> 16 d^4(-log|beta|)/2 = 24/beta^4 ; equals 3 gamma with gamma = 8 g3
near(16*3/2, 24.0, rel=1e-12); near(3*8, 24.0, rel=1e-12)
# coupling and distances
q, y = 6.455902, 3.708353
W1 = (q + 1)**2/2 - (q + 1)/4; W2 = (q + 1)/2
g = lambda yy, W: 6*(3 + yy)*abs(W)/2
bc = lambda gg, L: (24*gg/L)**0.25
near(g(y, W1), 522, rel=1e-3); near(g(y, W2), 75.0, rel=1e-3)
for gg, row in ((g(y, W1), (10.6, 5.9, 3.4)), (g(y, W2), (6.5, 3.7, 2.1)), (g(0, 7.0), (6.2, 3.5, 2.0)),
                (g(0, 0.5), (3.2, 1.8, 1.0)), (g(0, 1.0), (3.8, 2.2, 1.2))):
    for L, want in zip((1, 10, 100), row):
        assert abs(bc(gg, L) - want) < 0.06
near(bc(g(y, W2), 10), (72*(3 + y)*W2/10)**0.25, rel=1e-12)
# window at the finite point: |W| <= L nu^4/(72 (3+y))
win = lambda L, nu: L*nu**4/(72*(3 + y))
near(win(100, 1), 0.207, rel=2e-3); near(win(1, 1), 0.00207, rel=2e-3)
near(win(100, 2), 3.31, rel=2e-3); near(win(10, 2), 0.331, rel=2e-3)
near(W2/win(100, 2), 1.125, rel=3e-3)
# W for the form factors of [3]
Ein = lambda p: -sum((-p)**k/(k*math.factorial(k)) for k in range(1, 40))
def W(f, h=1e-3): return (math.exp(f(h)) + math.exp(f(-h)) - 2)/(2*h*h)
near(W(lambda z: 0.5*Ein((1.7*z + 0.4*z*z)**2)), 1.7**2/2, rel=1e-3)
assert abs(W(lambda z: 0.5*Ein((z**4)**2))) < 1e-6
near(W(lambda z: 4*Ein(z)), 7.0, rel=1e-3); near(W(lambda z: z), 0.5, rel=1e-3); near(W(lambda z: z*z), 1.0, rel=1e-3)
assert all(a*a/2 - a/4 > 0 for a in range(1, 20))
```

## What it assumes
- **Taken from [1]:** that a time advance in weakly coupled eikonal scattering is a violation of causality, that coherent states make it large enough to observe, and that spin-two or lower exchange cannot remove it.
- **Argued, not computed:** that the pole term controls the phase at b_c. The rest of the non-local amplitude is an entire function of t, with no pole, so its effect should fall off quickly for b well above 1/M_*. At b_c M_* ≈ 10 this is comfortable; at 1 to 3 it is not, so the last column of the table is weak, and so is the b = 1/M_* window.
- **Tree level.** This needs M_* ≪ m_P. Loop corrections to ĝ₃ are suppressed by (M_*/m_P)² and are not included.
- **Published doubts.** A 2025 paper [4] shows that amplitude-based causality limits hold only in weak gravity, b ≫ r_s. Here r_s = 2G√s, so at Gs = 1 the condition is M_*√G ≪ b_c M_*/2, which holds for M_* ≪ m_P. [4] also concludes that such limits "are typically not stringent relative to other experimental and observational bounds"; that concerns the size of allowed couplings in observations, not the consistency question asked here.

## What it leaves open
- **The full eikonal phase** of the Weyl-basis theory, including the entire part of the amplitude. It would decide the cases with b_c M_* between 1 and 3.
- **The dispersive bound.** [2]'s inequality cannot be quoted for this theory without knowing that its amplitudes are Regge bounded. If they are, the absence of higher-spin states would force ĝ₃ to zero.
- **Other approaches.** The same formula applies to any theory with a Riem³ term and no higher-spin states. Krasnov's two-degree-of-freedom family (`partial/pure-connection-r3-coefficient.md`) has |ĝ₃| = (3/8)(l⁴/g₂²)|1/2 + (2/3)g₃/g₂| (corrected 20 December 2026, `partial/pure-connection-chiral-half-of-r3.md`), so it is free of the advance only near g₃/g₂ = −3/4. Its holomorphic form has only one helicity half of the term, while the argument here assumed both. That is stated here as a lead, not worked out.
- **The ln μ² comparison.**

## Review notes (coordinator, on filing)
1. **[1] assumes local interactions.** The step in [1] that keeps only the exchanged particle's pole says so: "we have used that the interactions are local" [1, the discussion of contact terms and s-channel exchange before its three-point functions]. Non-local gravity is outside that assumption, so the argument that the pole term controls the phase is needed here for a reason [1] states, not only as a matter of size. For a form factor that falls like e^{−q²/M_*²}, the non-pole part falls in impact parameter like e^{−b²M_*²/4}: about 2 × 10⁻⁴ at b M_* = 5.9, but 0.3 at 2.1. The n = 1 rows at Λ = 1 and 10 are safe on that estimate and the b_c M_* ≤ 3 entries are not. The form factors used here grow in some directions, so this is a guide and not a bound. [2] likewise trusts the low-energy calculation only for b ≫ 1/M, with M the mass of the heavy states.
2. **What was checked.** The coupling was rederived from [3]'s Weyl-basis Lagrangian (coefficient ½ in four dimensions): ½C[(e^{H₂} − 1)/□]C gives W□ at first order, and Riem□Riem = −3Riem³ then gives 3W/2 against R, so |ĝ₃| = 6 × (3W/2)/M_*⁴ = 9W/M_*⁴ at y = 0, as in the Claim. The factor 24 follows from [2]'s Fourier transform (½ × 16 × 3), and [2] states γ = 8ĝ₃. The window and distances were recomputed in the check block only. The reviewer ran the same model as the author.
3. **What it means for a framework here.** `proposals/entire-form-factor-gravity/proposal.md` sets its Riemann-squared form factor F₃ to zero and lists that as a choice. With F₃ = 0 there is no Riem³ term of this kind and no time advance from it. If the causality argument holds for non-local gravity, it gives a partial reason for the choice: the first Taylor coefficient of F₃ must vanish or be small. It says nothing about the rest of F₃, and it does not fire that framework's kill condition 4, which asks for a condition forcing F₃ ≠ 0.

## Sources
1. Camanho, Edelstein, Maldacena & Zhiboedov 2014, "Causality Constraints on Corrections to the Graviton Three-Point Coupling", arXiv:1407.5597. **Opened** in part (TeX): Introduction, Sec. 3 (three-point functions and four dimensions), Sec. 4 (opening and the D = 4 spin-two passage).
2. Caron-Huot, Li, Parra-Martinez & Simmons-Duffin 2022, "Causality constraints on corrections to Einstein gravity", arXiv:2201.06602. **Opened** in part (TeX): Introduction, the effective action and amplitudes, the comparison with [1], the numerical bound.
3. Giaccari & Modesto 2018, "Causality in Nonlocal Gravity", arXiv:1803.08748. **Opened** (TeX).
4. Alexander, Bernardo & Yunes 2025, "Can weak-gravity, causality-violation arguments constrain modified gravity?", arXiv:2506.14889. **Opened** in part (TeX): abstract; the passages on the range of validity read by text search.
5. Koshelev, Melichev & Rachwał 2025, "Cancellation of UV divergences in ghost-free infinite derivative gravity", arXiv:2512.18006. **Opened** (TeX): the concluding section for this file; the rest as listed in the earlier partial.
- Repository: `partial/nonlocal-gravity-r3-from-riemann-form-factor.md` (by codinhood; source of y, W and the finite point, from arXiv:2512.18006); `proposals/zero-action-gravity/development/riem-box-riem.md`; `partial/pure-connection-r3-coefficient.md` (by codinhood).
