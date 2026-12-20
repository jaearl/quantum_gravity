# Krasnov's BF-plus-potential deformations of GR: the R³ coefficient they print is off in two terms; corrected, it is −l⁴(1 + 4g₃/3g₂)/(64g₂²), a free combination of potential parameters

- kind: step
- status: speculative
- by: codinhood

**Correction (20 December 2026, by the same author; `pure-connection-chiral-half-of-r3.md`, submission 2480).** This file first gave 5/2 − (2/3)g₃/g₂. The right bracket is **−1/2 − (2/3)g₃/g₂**, zero at g₃/g₂ = −3/4. The Lichnerowicz correction below stands. The other error is in an input taken from [1] unchecked: `action-H2` prints 2H^{ac}H^{cb}, which should be ½H^{ac}H^{cb}, because [1] drops a factor ½ when it turns Σ^{μν}𝒟_μ𝒟_ν into curvature. The Claim is corrected; "Computed here" and the check block still show the algebra with [1]'s printed input, which gives 5/2 and 15/4.

## Claim
Krasnov's deformations of general relativity [1, 2] are a nonlinear, Plebański-type family: S = ∫ B^i∧F^i − ½V(B^i∧B^j). This is the BF-plus-constraint structure of spin foams, with the simplicity constraint replaced by a potential. The family has two propagating degrees of freedom. [1] integrates out the non-metric part H of B. To third order in curvature this gives a metric Lagrangian with a Riemann-cubed (Goroff–Sagnotti) term, whose coefficient is fixed by the potential's parameters l, g₂, g₃. [1]'s final step uses a Lichnerowicz identity (spelled "Lichnorowicz" in [1]), 2∫(∇Riem)² ≈ −∫Riem³, and that identity is wrong. On a Ricci-flat background, Riem∇²Riem = −3·Riem³ (derived on main in `proposals/zero-action-gravity/development/riem-box-riem.md`). So 2∫(∇Riem)² ≈ +6∫Riem³, modulo surface terms. [1]'s convention for the Riemann tensor is the one used there, so the sign does not change this.

Corrected, the on-shell term (real g₂, g₃; the Lagrangian's Einstein–Hilbert piece is ½R) is

**L ⊃ (l⁴/(32g₂²)) · (−1/2 − (2/3) g₃/g₂) · R_{μν}{}^{ρσ}R_{ρσ}{}^{αβ}R_{αβ}{}^{μν}**,

against [1]'s printed (l⁴/(32g₂²)) · (17/4 − (2/3) g₃/g₂). Relative to the Einstein–Hilbert term the coefficient is (l⁴/(16g₂²))(−1/2 − (2/3)g₃/g₂). It vanishes at g₃/g₂ = −3/4, not at 51/8.

What this does for the bar: in this family the Goroff–Sagnotti coefficient is not determined. It is a bare combination of the potential's second- and third-order Taylor coefficients, and either sign or zero is available. No flow of g₂ and g₃ has been computed. The 2006 letter [3] argues only that one-loop counterterms stay inside the family. So the family can absorb the two-loop counterterm, but it does not predict it. That is the same position as the quadratic spin-foam action in `spin-foam-weyl-form-factor-r3`, now at cubic order and with a nonlinear action. That file's assumptions say that cubic terms in a modified-Plebański potential "can add any multiple of" ∫√g R³, argued, not computed; this is that computation for one published nonlinear family, with the g₃ (cubic-potential) term entering as −(2/3)g₃/g₂.

## Read in the source
[1] = Krasnov, "Effective metric Lagrangians from an underlying theory with two propagating degrees of freedom", arXiv:0911.4903 (TeX source, dated 25 Nov 2009).
- Abstract: the Lagrangians "in the next order contain $(Riemann)^3$ as well as on-shell vanishing terms".
- Introduction (l.195–203): the Riem³ term "is present in our effective metric theory. The coefficient in front of this term is a certain combination of the (lowest-order) parameters that parametrize our theory."
- Eq. `Riem-lin` (l.798–800): R_{μν}{}^{ρσ} = −2∂_{[μ}∂^{[ρ}h_{ν]}{}^{σ]}; signature (−,+,+,+) (l.811). This is the sign convention in which spheres are positively curved, the convention of `riem-box-riem.md` (compared term by term with my own linearised Riemann tensor).
- Eq. `action-H2` (l.2912–2920): S = ¼∫Σ^a F^b(2δ^{ab} + H^{ab} + 2H^{ac}H^{cb} − ((3+4κ)/2)δ^{ab}tr H²) − ⅛∫(𝒟H)² − ∫(g₂/(2l²) Tr H² + g₃/(3l²) Tr H³).
- Eq. `H-1*` (l.2951): H₍₁₎ = (l²/(4g₂)) F_tf. Eq. `act-2-loop` (l.2985–2995): ℒ⁽²⁾ = (l⁴/(32g₂²))[(1 − g₃/(6g₂)) Tr(F_tf)³ − ((3+4κ)/4) Tr F Tr(F_tf)² − ¼ Tr(𝒟_μF_tf)²].
- Eq. `F2` (l.3032–3034): Tr F² = 2R^{μνρσ}R_{μνρσ} − 4R^{μν}R_{μν} + R² + (parity-odd). Next: Tr(F_tf)³ = 4 Riem³ + (Ricci terms) + (parity-odd), and Tr(∇F_tf)² = 2∇Riem·∇Riem − 4∇Ric·∇Ric + ⅔(∇R)² + (parity-odd).
- l.3140–3147: "We can now use the Lichnorowicz identity that says that modulo a surface term" 2∇^τR^{μνρσ}∇_τR_{μνρσ} ≈ −R^{γδ}{}_{ρσ}R^{ρσ}{}_{αβ}R^{αβ}{}_{γδ}. Then (l.3150–3157): "taking the real part of the action, and assuming for simplicity that $g_2,g_3$ are real", ℒ⁽²⁾ = (l⁴/(32g₂²))(4(1 − g₃/(6g₂)) + ¼) Riem³.

[2] = Krasnov, "Metric Lagrangians with two propagating degrees of freedom", arXiv:0910.4028 (TeX). The non-local field redefinition h → h + (γ/□)∂^α∂^β R_{μα}{}^{γδ}R_{νβγδ} produces (γ/4)∫Riem³. This rests on the linearised identity ∂_{[α}∂^{[β}R_{μ]}{}^{ν]} = ¼□R_{αμ}{}^{βν}. Its conclusion: "Preliminary considerations suggest that our non-local transformations might not affect the S-matrix."

[3] = Krasnov, "Renormalizable Non-Metric Quantum Gravity?", arXiv:hep-th/0611182 (TeX), abstract: the quantum-corrected Plebański action gains a non-metric counterterm, and "no other counterterms appear, at least, at the one-loop level".

## Computed here
1. **The identity [1] uses is wrong; the correct one is on main.** By parts, ∫(∇Riem)² = −∫Riem∇²Riem. `riem-box-riem.md` derives Riem∇²Riem = −3I₁ on every four-dimensional Ricci-flat background (I₁ = Riem³ as above). I rechecked it independently with my own sympy script on three metrics: Schwarzschild (−288M³/r⁹ against I₁ = 96M³/r⁹), Kasner (−⅓, ⅔, ⅔) and Kasner (−2/7, 3/7, 6/7), which is Petrov type I. The ratio is −3 each time. So 2∫(∇Riem)² ≈ +6∫I₁, not −∫I₁. Both are written in [1]'s convention, which is the same as main's.
2. **Corrected coefficient.** On shell (R_{μν} = 0, so Tr F = 0) only Tr(F_tf)³ → 4I₁ and −¼Tr(𝒟F_tf)² → −¼·2(∇Riem)² ≈ −(3/2)I₁ survive. So ℒ⁽²⁾ ≈ (l⁴/(32g₂²))(4 − (2/3)g₃/g₂ − 3/2) I₁ = (l⁴/(32g₂²))(5/2 − (2/3)g₃/g₂) I₁. The printed +¼ becomes −3/2, and the g₃-independent part drops from 17/4 to 5/2.
3. **The other inputs hold.** (a) Algebra: with 𝒟H dropped and Tr F = 0, the stationary value of `action-H2`, ¼Tr(FH) + ½Tr(FH²) − (g₂/(2l²))Tr H² − (g₃/(3l²))Tr H³ at H₁ = l²F/(4g₂), is (l²/(32g₂))Tr F² + (l⁴/(32g₂²))(1 − g₃/(6g₂))Tr F³, as printed. The H₂ correction enters only at fourth order, by stationarity. The kinetic term gives −⅛·(l⁴/(16g₂²))Tr(𝒟F)² = (l⁴/(32g₂²))(−¼)Tr(𝒟F)², as printed. (b) Normalisation: I built [1]'s Σ^a = iθ⁰∧θ^a − ½ε^{abc}θ^b∧θ^c from a tetrad and F^{ab} = ½Σ^{aμν}R_{μνρσ}Σ^{bρσ}. On Schwarzschild, F = diag(8, −4, −4)M/r³, so Tr F = 0, Tr F² = 96M²/r⁶ = 2K and Tr(F_tf)³ = 384M³/r⁹ = 4I₁. On de Sitter (a = eᵗ), F = 4·𝟙, so Tr F = 12 = R. Hence [1]'s Einstein–Hilbert piece ½Tr F is ½R. Tr(𝒟F_tf)² = 2(∇Riem)² + … follows from the same Σ algebra; I read it and did not recompute it separately. (c) [2]'s linearised identity holds: ratio exactly ¼ for every component, for random quartic-polynomial h (sympy) and for plane waves (check block).
4. **Where it vanishes.** The coefficient is zero at g₃/g₂ = 15/4 (printed: 51/8). It is positive for g₃ = 0 in both versions.

```check
from fractions import Fraction as F
import numpy as np
# 1. Riem.Box.Riem = -3 I1 (riem-box-riem.md); my values: (Riem.Box.Riem, I1)
vals = [(F(-288), F(96)),                    # Schwarzschild, units M^3/r^9
        (F(-256, 81), F(256, 243)),          # Kasner (-1/3,2/3,2/3), units t^-6
        (F(-186624, 117649), F(62208, 117649))]  # Kasner (-2/7,3/7,6/7)
for L, I1 in vals:
    assert L == -3 * I1
# Schwarzschild: Box K = (1440 r - 3456 M) M^2/r^9, (grad Riem)^2 = (720 r - 1440 M) M^2/r^9
# Box K - 2 (grad Riem)^2 = 2 Riem.Box.Riem  (r terms cancel)
assert 1440 - 2 * 720 == 0 and (-3456 - 2 * (-1440)) == 2 * (-288)
# Kasner (-1/3,2/3,2/3): Box K = -1024/27, (grad Riem)^2 = -1280/81
assert (F(-1024, 27) - 2 * F(-1280, 81)) / 2 == F(-256, 81)
c_true = -2 * (-3)          # 2 int (grad Riem)^2 = -2 int Riem.Box.Riem = 6 int I1
c_printed = -1              # [1]: 2 (grad Riem)^2 ~ -I1
assert c_true == 6
# 2. coefficient of I1 in units l^4/(32 g2^2), x = g3/g2:  4(1 - x/6) - (1/4) c
coef = lambda x, c: 4 * (1 - F(x) / 6) - F(1, 4) * c
for x in (0, 1, F(7, 3)):
    assert coef(x, c_printed) == F(17, 4) - F(2, 3) * x
    assert coef(x, c_true) == F(5, 2) - F(2, 3) * x
assert coef(F(15, 4), c_true) == 0 and coef(F(51, 8), c_printed) == 0
# 3a. stationary value at H1 = l^2 F/(4 g2): cubic coefficient (units l^4 TrF^3/g2^2), x = g3/g2
for x in (0, 1, F(5, 2)):
    cubic = F(1, 2) * F(1, 16) - F(x, 3) * F(1, 64)
    assert cubic == F(1, 32) * (1 - F(x) / 6)
quad = F(1, 4) * F(1, 4) - F(1, 2) * F(1, 16)        # units l^2 TrF^2/g2
assert quad == F(1, 32)
assert -F(1, 8) * F(1, 16) == F(1, 32) * F(-1, 4)    # kinetic term, units l^4 Tr(DF)^2/g2^2
# 3b. Schwarzschild F = diag(8,-4,-4) M/r^3; de Sitter F = 4*Id, R = 12
ev = np.array([8.0, -4.0, -4.0])
assert ev.sum() == 0
near((ev**2).sum(), 2 * 48, rel=1e-15)               # Tr F^2 = 2K
near((ev**3).sum(), 4 * 96, rel=1e-15)               # Tr F_tf^3 = 4 I1
near(3 * 4.0, 12.0, rel=1e-15)                        # Tr F = R on de Sitter
# 3c. [2]'s linearised identity d_[a d^[b Ric_m]^n] = (1/4) Box Riem_am^bn, plane waves
eta = np.diag([-1.0, 1, 1, 1])
rng = np.random.default_rng(7)
for _ in range(3):
    kl = rng.normal(size=4); ku = eta @ kl
    A = rng.normal(size=(4, 4)); A = A + A.T; Am = A @ eta        # A_n^s
    # d_m d^r -> -k_m k^r ;  R_{mn}^{rs} = -2 d_[m d^[r h_n]^s]
    t = np.einsum('m,r,ns->mnrs', kl, ku, Am)
    R4 = 0.5 * (t - t.transpose(1, 0, 2, 3) - t.transpose(0, 1, 3, 2) + t.transpose(1, 0, 3, 2))
    Ric = np.einsum('mnrn->mr', R4)                                # R_m^r
    u = np.einsum('a,b,mn->ambn', kl, ku, Ric)                     # k_a k^b R_m^n
    lhs = -0.25 * (u - u.transpose(1, 0, 2, 3) - u.transpose(0, 1, 3, 2) + u.transpose(1, 0, 3, 2))
    rhs = 0.25 * (-(kl @ ku)) * R4
    assert np.max(np.abs(lhs - rhs)) < 1e-12 * np.max(np.abs(rhs))
```

## What it assumes
- **Taken from [1]:** the Lagrangian `action-H2` to the order shown, its solution H₍₁₎, and the Σ-algebra step Tr(𝒟F_tf)² = 2(∇Riem)² + (Ricci and parity-odd terms). The last I did not recompute, but it is the same algebra as `F2`, which I checked on two backgrounds (Tr F² = 2K, Tr F = R).
- **Real g₂ and g₃**, as [1] assumes. Complex values add parity-odd εRiem³ terms, which are not computed here.
- **On shell, modulo surface terms and field redefinitions:** the comparison is of the coefficient of I₁ once Ricci terms are dropped, which is how the Goroff–Sagnotti term is defined.
- **Argued, not derived:** that [1]'s family counts as a non-perturbative approach for this bar. It is the Plebański (BF-plus-constraint) structure that spin foams quantise, with the constraint relaxed to a potential. No spin-foam amplitude is shown to produce this potential.

## What it leaves open
- The bar is not met. The coefficient here is a bare, tree-level combination of g₂, g₃ and l, not a ln μ² coefficient. The renormalisation flow of g₂ and g₃ that [3] proposes has not been computed in any source I opened.
- [2]'s suggestion that the non-local redefinition might not change the S-matrix is not settled here. On-shell R³ produces graviton amplitudes that GR does not have, and a redefinition that removes it is non-local. Whether that changes the S-matrix is the open point. I found no follow-up that settles it; Krasnov's later papers on the S-matrix of these theories were not opened.
- Whether a journal version of [1] corrects the ¼ was not checked. The arXiv TeX was the only version read.

## Sources
1. K. Krasnov, "Effective metric Lagrangians from an underlying theory with two propagating degrees of freedom", arXiv:0911.4903. **Opened** (TeX: abstract, introduction, "Degenerate Lagrangians: Linearized analysis" in part, and "Effective action" with its subsections "Effective action" and "Curvature computations").
2. K. Krasnov, "Metric Lagrangians with two propagating degrees of freedom", arXiv:0910.4028 (EPL 89, 30002, per a search result; not checked). **Opened** (whole letter, TeX).
3. K. Krasnov, "Renormalizable Non-Metric Quantum Gravity?", arXiv:hep-th/0611182. **Opened** (abstract and the counterterm discussion, TeX).
4. `proposals/zero-action-gravity/development/riem-box-riem.md` (main): Riem∇²Riem = −3I₁ on four-dimensional Ricci-flat backgrounds. **Opened.**
5. `problems/two-loop-divergence/partial/spin-foam-weyl-form-factor-r3.md` (main): the quadratic spin-foam analogue. **Opened.**
