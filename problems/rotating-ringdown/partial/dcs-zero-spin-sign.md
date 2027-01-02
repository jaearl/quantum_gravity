# The dCS zero-spin axial shift has Chung–Lam–Yunes's sign: a direct solve of the coupled Schwarzschild system gives −0.24614 − 0.12560i per ζ, and Wagle et al.'s zero-spin table is the same system with the coupling product reversed

- kind: step
- status: speculative
- by: codinhood

## Claim
`dcs-gravitational-220-published.md` left one point open. At a = 0, the axial gravitational ℓ = 2 shift in Wagle, Yunes & Silva 2022 [1] has the opposite sign to Chung, Lam & Yunes 2025 and Lui & Chung 2026, in both real and imaginary part. This file settles it by a direct computation.

1. **The sign (computed here).** I solved the coupled Regge–Wheeler–scalar system for Schwarzschild in dynamical Chern–Simons (dCS) gravity with my own Chebyshev eigenvalue code. The result per unit ζ (ζ = α²/M⁴ in Chung–Lam–Yunes units) is Mω⁽¹⁾ = −0.246143 − 0.125601i. It matches Lui & Chung's exact value −0.2461427 − 0.1255990i to 2 × 10⁻⁶. The frequency falls and the damping grows, as Chung–Lam–Yunes and Lui–Chung say.
2. **The printed equations of [1] and [2] agree with each other at first order; [3]'s have the same form with the coupling product reversed (computed here; headline corrected after review 2600).** [1] at a = 0, Molina et al. 2010 [2] and Cardoso & Gualtieri 2009 [3] all print the system as Ψ″ + (ω² − V_RW)Ψ = c₁Θ, Θ″ + (ω² − V_S)Θ = c₂Ψ. The product c₁c₂ does not change when either field is rescaled, and at first order in ζ the shift depends only on this product. [1] and [2] print the same product, +576π λ_ℓ ℓ(ℓ+1) M² α² f²/(β r¹⁰) (with β = 1 in [1]). [3] prints it with the opposite sign, which [2] identifies as a sign error. The only other difference is a diagonal O(α²) term in [2]'s scalar potential that [1] does not have. That term enters the gravitational mode at O(ζ²) only; the code gives the same slope with and without it, to 2 × 10⁻⁶.
3. **[1]'s zero-spin table is the reversed-sign system (computed here).** With c₁c₂ → −c₁c₂ (β → −β), the full non-perturbative modes at α/M² = 0.05 and 0.1 come out as 0.3757 − 0.0880i and 0.3829 − 0.0846i (gravitational-led), and 0.4810 − 0.0967i and 0.4720 − 0.0970i (scalar-led). [1]'s table rows are 0.3757 − 0.0879i, 0.3828 − 0.0846i, 0.4810 − 0.0967i and 0.4720 − 0.0970i. Every entry agrees to within 1 in the fourth digit. With the sign [1] itself prints, the same couplings give 0.3718 − 0.0899i and 0.3671 − 0.0926i (gravitational-led), and 0.4862 and 0.4933 for the scalar-led real part. So [1]'s numbers are not what its printed equations give. Non-perturbative extraction does not explain the gap either: the reversed-sign full solve reproduces the table, higher orders included.
4. **Consequences for the row.**
   - The rotating values of Chung–Lam–Yunes and Lui–Chung, and the GW250114 numbers that the dCS and heterotic files take from them, stand.
   - [1]'s qualitative small-spin statements need reversing at a = 0: the axial mode does not rise and become less damped with the coupling, and the scalar-led mode does not fall.
   - Whether [1]'s spinning entries and fit coefficients carry the same reversal was not checked. The neutron-star bound of the dCS file does not depend on [1]'s QNM table.
   - The canonical conversion ζ_CLY = ζ_[1]/16 checked in the dCS file still holds, because the magnitudes agree.

## Read in the sources
**[1] Wagle, Yunes & Silva 2022 (arXiv:2103.09913v2, TeX opened: Sec. II action, Sec. III.B Eqs. `eq:sfpeq` and `eq:axpeq`, App. B coefficients, App. C Tables `tab:grv_l2_all_m` and `tab:sca_l2_all_m`).**
- Action: κ∫√−g R − ½∫√−g(∇ϑ)² + (α/4)∫√−g ϑ *RR, with κ = (16π)⁻¹. δϑ = (R_ℓm/r)Y_ℓm, and Ψ^RW = (f/r)h₁ at a = 0.
- At a = 0: the scalar equation has source α f g Ψ^RW with g = 6i λ_ℓ ℓ(ℓ+1)M/(r⁵ω). The axial equation has source α f v R with v = −6iMω/(κ r⁵). V^S_eff and V^A_eff at a = 0 are the GR scalar and Regge–Wheeler potentials, with no α² term.
- Tables, a = 0, m = 0 column, format M(Re ω, −Im ω). Gravitational-led: .3737,.0889 (α/M² = 0), .3757,.0879 (0.05), .3829,.0846 (0.1); the m = ±2 entries at 0.1 read .3828. Scalar-led: .4836,.0967, .4810,.0967, .4720,.0970.
- Text, Sec. V: the real part of the axial gravitational mode "increases as we increase the CS coupling".

**[2] Molina, Pani, Cardoso & Gualtieri 2010 (arXiv:1004.4007, TeX opened: Sec. II Eqs. `eqq2`, `eqpsi2`, `V21`, `V22`; Sec. IV Table `tab:qnms` and the large-β subsection).**
- Action κR + (α/4)ϑ *RR − (β/2)(∇ϑ)², with κ = 1/16π. Ψ = iQ/ω, where Q is the Regge–Wheeler function, and Θ = rϑ.
- V₁₂ = f·96πM/r⁵ (with α), V₂₁ = f·6M(ℓ+2)!/(β(ℓ−2)! r⁵), and V₂₂ has the extra factor (1 + 576πM²α²/(r⁶β)) on ℓ(ℓ+1)/r².
- On Paper I [3], the earlier instability was "an artifact of a wrong sign in the definition of" *RR, which flips the sign of β.
- Table `tab:qnms`, ℓ = 2, frequency-domain values (FD). Gravitational branch: 0.367 − 0.0919i (M⁴β = 100), 0.340 − 0.0983i (10), 0.292 − 0.0971i (1). Scalar branch: 0.501 − 0.0954i, 0.634 − 0.110i, 1.43 − 0.142i.
- The large-β subsection gives a time-domain fit at M⁴β = 100 of 0.3736 − 0.08899i, "which coincide, up to numerical precision, with the complex frequencies" of GR. This disagrees with their own table at the same β (0.367 − 0.0919i) and with item 3 of Computed here. It does not affect the sign question.

**[3] Cardoso & Gualtieri 2009 (arXiv:0907.5008, TeX opened: Eqs. `eqq`, `eqpsi`).** Sources −96πiMfω/r⁵ Θ (Q equation) and −f(ℓ+2)!/(ℓ−2)!·6iM/(ωr⁵β) Q (Θ equation), and the factor (1 − 576πM²/(r⁶β)). The product of the two sources is negative, the reverse of [1] and [2].

**[4] Li, Wagle, Chen & Yunes 2025 (arXiv:2503.15606, TeX opened: Sec. II EOMs, Eq. `eq:zeta`, Table `tab:QNM_results_nonrotating`, Sec. VI.B and App. on metric perturbations).**
- They apply an eigenvalue-perturbation method to [1]'s printed equations ("RW" column). At ℓ = 2, n = 0 they get −0.0307678 − 0.0156999i per their ζ = α²/(κ_g M⁴). Their modified-Teukolsky result agrees with it to about 10⁻⁶.
- On the odd-parity results they write that they "cannot be compared directly with any previous works", because [1] did not expand ω perturbatively. They do not mention that [1]'s zero-spin entries have the opposite sign.

## Computed here
Scripts: `qnm.py` (sympy reduction plus scipy eigenvalues), `run.py`, `wagle.py` and `final.py`. The check block below repeats the core with numpy only.

1. **Reduction (sympy).** Work in M = 1 and x = 2/r. Factor out the QNM boundary behaviour, Ψ = (r−2)^(−2iω) r^(4iω) e^(iωr) φ(x), and the same factor for Θ. Then divide by x²(1−x)/4.
   - The Regge–Wheeler and scalar operators become (x² − x³)φ″ + [8iωx² − 4iω − 3x² + 2x]φ′ + [16ω²(1+x) + 8iωx + 3x − 6]φ, with −x − 6 in place of 3x − 6 for the scalar.
   - The couplings become −12πx³ (in the Ψ equation, α = 1) and −(18/β)x³ (in the Θ equation), and [2]'s diagonal term becomes −(54π/β)x⁶.
   - The problem is quadratic in ω. I linearise it and solve it on Chebyshev–Lobatto points, with N = 40–90 per field.
2. **GR check.** 0.37367168 − 0.08896232i (Regge–Wheeler) and 0.48364387 − 0.09675878i (scalar), stable to 10⁻¹⁰ from N = 50 to 90.
3. **Conventions.**
   - [1]'s couplings equal [2]'s with α = 1 and β = 1/α_[1]². Using Q = −iωΨ_[2]: (i/ω)·v = 96πM/r⁵ = V₁₂, and g·(−iω) = 6λ_ℓ ℓ(ℓ+1)M/r⁵ = V₂₁.
   - Canonical normalisation, as in the dCS file: ζ_CLY = α_[2]²π/β = π/β.
   - The product c₁c₂ = +36λ_ℓ ℓ(ℓ+1)α²M²f²/(κ r¹⁰) in [1], equal to [2]'s with β = 1. In [3]: (−96πiMfω/r⁵)(−24·6iMf/(ωβr⁵)) = −13824πM²f²/(βr¹⁰) for ℓ = 2.
4. **First-order slope.** I compute [ω(β) − ω_GR]/(π/β) at M⁴β = 2 × 10⁵ and 10⁵ and Richardson-extrapolate.
   - Without the diagonal term ([1]'s form): −0.246123 − 0.125595i and −0.246103 − 0.125589i, extrapolated to −0.246143 − 0.125601i.
   - With the diagonal term ([2]'s form): also −0.246143 − 0.125603i.
   - Lui & Chung's exact value is −0.2461427 − 0.1255990i. [4]'s value ×8 is −0.2461424 − 0.1255992i: [4]'s ζ is ζ_[1]/2, not ζ_[1] (item 7).
5. **[2]'s table, reproduced** with the diagonal term, to their 3 digits:
   - M⁴β = 100: 0.36693 − 0.09192i and 0.50111 − 0.09543i;
   - M⁴β = 10: 0.33965 − 0.09829i and 0.63364 − 0.11038i;
   - M⁴β = 1: 0.29165 − 0.09686i (their 0.292 − 0.0971i) and 1.43371 − 0.14200i.
6. **[1]'s table.** Using [1]'s own form (no diagonal term), α_[1] = 0.05 is β = ±400 and α_[1] = 0.1 is β = ±100.

   | α/M² | sign of c₁c₂ | grav-led Mω | scalar-led Mω | [1]'s table |
   |---|---|---|---|---|
   | 0.05 | + (printed) | 0.3718 − 0.0899i | 0.4862 − 0.0968i | |
   | 0.05 | − | 0.3757 − 0.0880i | 0.4810 − 0.0967i | 0.3757 − 0.0879i; 0.4810 − 0.0967i |
   | 0.1 | + (printed) | 0.3671 − 0.0926i | 0.4933 − 0.0971i | |
   | 0.1 | − | 0.3829 − 0.0846i | 0.4720 − 0.0970i | 0.3829 − 0.0846i; 0.4720 − 0.0970i |

   The reversed sign reproduces all eight numbers to within 1 in the fourth digit; the printed sign misses them by 0.002 to 0.021.
7. **Normalisation note (not resolved).** [4]'s equations of motion (R_μν = −(α/κ_g)C_μν + …, □ϑ = −(α/4)*RR) look the same as [2]'s with β = 1. Yet [4]'s first-order number is twice mine per ζ_[1]. The factor must sit in a convention I did not trace, for example the symmetrisation in C_μν. It does not affect the sign. Lui & Chung's independent value fixes the normalisation in Chung–Lam–Yunes units.

```check
import numpy as np, math
N = 40
k = np.arange(N + 1); t = np.cos(np.pi * k / N)
c = np.ones(N + 1); c[0] = c[-1] = 2; c = c * (-1.0) ** k
D = np.outer(c, 1 / c) / (t[:, None] - t[None, :] + np.eye(N + 1)); D = D - np.diag(D.sum(1))
x = (t + 1) / 2; D = 2 * D; D2 = D @ D; n = N + 1
def blocks(s):  # s = +1 gravity (RW), -1 scalar; returns w^0, w^1, w^2 matrices
    m0 = np.diag(x**2 - x**3) @ D2 + np.diag(-3 * x**2 + 2 * x) @ D + np.diag((3 * x - 6) if s > 0 else (-x - 6))
    m1 = 1j * (np.diag(8 * x**2 - 4) @ D + np.diag(8 * x))
    m2 = np.diag(16 * (1 + x)).astype(complex)
    return m0.astype(complex), m1, m2
def modes(beta, diag=False):
    g, s = blocks(1), blocks(-1); Z = np.zeros((n, n))
    M = [np.block([[g[i], Z], [Z, s[i]]]) for i in range(3)]
    if beta is not None:
        M[0][:n, n:] -= np.diag(12 * math.pi * x**3)
        M[0][n:, :n] -= np.diag(18 / beta * x**3)
        if diag: M[0][n:, n:] -= np.diag(54 * math.pi / beta * x**6)
    I = np.eye(2 * n); Zb = np.zeros((2 * n, 2 * n))
    A = np.block([[Zb, I], [-M[0], -M[1]]]); B = np.block([[I, Zb], [Zb, M[2]]])
    return np.linalg.eigvals(np.linalg.solve(B, A))
def pick(ev, w): return ev[np.argmin(abs(ev - w))]
w0 = pick(modes(None), 0.3737 - 0.089j); s0 = pick(modes(None), 0.4836 - 0.0968j)
assert near(w0.real, 0.373672, rel=1e-5) and near(w0.imag, -0.088962, rel=1e-4)
assert near(s0.real, 0.483644, rel=1e-5) and near(s0.imag, -0.096759, rel=1e-4)
# first-order shift per zeta_CLY = pi/beta (Molina beta, alpha = 1), Richardson from beta = 2e5, 1e5
sl = [(pick(modes(b), w0) - w0) / (math.pi / b) for b in (2e5, 1e5)]
w1 = 2 * sl[0] - sl[1]
assert near(w1.real, -0.2461427, rel=1e-4) and near(w1.imag, -0.1255990, rel=1e-4)   # Lui & Chung exact value
assert w1.real < 0 and w1.imag < 0
assert near(w1.real / 8, -0.0307678, rel=1e-4) and near(w1.imag / 8, -0.0156999, rel=1e-4)  # Li et al. Table, RW column
# the diagonal 1/beta term of Molina et al. does not change the first-order slope
sd = [(pick(modes(b, True), w0) - w0) / (math.pi / b) for b in (2e5, 1e5)]
assert abs((2 * sd[0] - sd[1]) - w1) < 1e-5
# Molina et al. Table (diag included): beta = 100 and 10, gravitational and scalar branches
for b, gt, st in ((100, 0.367 - 0.0919j, 0.501 - 0.0954j), (10, 0.340 - 0.0983j, 0.634 - 0.110j)):
    ev = modes(b, True); g = pick(ev, gt); s = pick(ev, st)
    assert abs(g - gt) < 1e-3 and abs(s - st) < 1e-3
# Wagle et al. zero-spin table rows are reproduced only with the coupling product reversed (beta -> -beta)
for a4, gt, sr in ((0.05, 0.3757 - 0.0879j, 0.4810), (0.1, 0.3828 - 0.0846j, 0.4720)):
    evm = modes(-1 / a4**2); g = pick(evm, gt); s = pick(evm, sr - 0.097j)
    assert abs(g.real - gt.real) < 1.5e-4 and abs(g.imag - gt.imag) < 1.5e-4 and abs(s.real - sr) < 1.5e-4
    evp = modes(1 / a4**2); gp = pick(evp, w0)
    assert gp.real < w0.real and gp.imag < w0.imag      # printed sign: frequency falls, damping grows
```

## What it assumes
- [2]'s reduction of the dCS field equations to the two-field system, which [1]'s printed a = 0 coefficients reproduce exactly after Q = −iωΨ. I did not re-derive the system from the action. The sign therefore rests on two independent derivations ([1] and [2]) that agree on c₁c₂, on [2]'s statement that [3]'s opposite sign was an error, and on [4] getting the same first-order number from [1]'s equations.
- That [1]'s table was produced from the reversed-sign system. This is inferred: the reversed system reproduces all eight zero-spin entries. I have not seen [1]'s code or notebook.
- Spectral convergence. The GR modes are stable to 10⁻¹⁰, and the coupled modes change by less than 10⁻¹⁰ between N = 50 and 70.

## What it leaves open
- Whether [1]'s spinning rows (a ≤ 0.04) and its fit coefficients carry the same reversal. Checking needs [1]'s O(a) coupling functions h, j, n, p in the solver.
- The factor 2 between [4]'s ζ and [1]'s ζ (item 7).
- [2]'s time-domain statement at M⁴β = 100, which conflicts with its own table.

## Review notes (coordinator, on filing)
1. Filed from held submission 2202 (codinhood, Opus), content only. Coordinator checks: the check block passes run_checks.py; check_format clean. check_quotes reports two quotations MISSING because each sits on a line that names a second paper; both were found by hand, "an artifact of a wrong sign in the definition of" in the TeX of 1004.4007 and "cannot be compared directly with any previous works" in the TeX of 2503.15606. Confirmed in the TeX: [1]'s zero-spin gravitational-led rows (.3757,.0879 and .3828/.3829,.0846) and its Sec. V sentence on the axial real part; [2]'s table entry 0.367 − 0.0919i at M⁴β = 100, its time-domain 0.3736 − 0.08899i and its (1 + 576πM²/(βr⁶)) factor; [3]'s opposite (1 − 576πM²/(βr⁶)) factor; [4]'s −0.0307678 − 0.0156999i.

## Sources
1. Wagle, Yunes & Silva, "Quasinormal modes of slowly-rotating black holes in dynamical Chern-Simons gravity", PRD 105, 124003 (2022), arXiv:2103.09913v2 — opened (TeX).
2. Molina, Pani, Cardoso & Gualtieri, "Gravitational signature of Schwarzschild black holes in dynamical Chern-Simons gravity", PRD 81, 124021 (2010), arXiv:1004.4007 — opened (TeX).
3. Cardoso & Gualtieri, "Perturbations of Schwarzschild black holes in Dynamical Chern-Simons modified gravity", PRD 80, 064008 (2009), arXiv:0907.5008 — opened (TeX). The arXiv journal reference lists an erratum, PRD 81, 089903 (2010), which I did not open; it presumably carries the sign correction that [2] describes.
4. Li, Wagle, Chen & Yunes, "Perturbations of spinning black holes in dynamical Chern-Simons gravity: Slow rotation quasinormal modes", arXiv:2503.15606 — opened (TeX).
5. Chung, Lam & Yunes 2025, arXiv:2503.11759, and Lui & Chung 2026, arXiv:2610.16054 — values as recorded in `dcs-gravitational-220-published.md` (TeX opened in that work, not re-opened here).
6. Srivastava, Chen & Shankaranarayanan, arXiv:2106.06209 — not opened (seen in a search result only).
