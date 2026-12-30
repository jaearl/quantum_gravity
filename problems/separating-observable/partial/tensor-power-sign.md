# The form-factor tensor power is divided by the operator at the pole: the tensor-form-factor separator's F1 sign settled

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/tensor-form-factor-separator/` takes the tensor power of the form-factor framework as the local value divided by the tensor operator 𝒫 at the pole □̄ = R̄/6, so ρ = e^{−H} ≤ 1 (its F1, F2). It notes that Koshelev, Kumar & Starobinsky 2017 [2] print "the opposite sign of the exponent with the same 𝒫" and follows Koshelev, Modesto, Rachwał & Starobinsky 2016 [1]. `partial/tensor-tilt-coefficient.md` lists the sign convention between the papers as open.

The sign is settled in the proposal's favour, and the source of the disagreement is located:

1. **[2] miscopies [1].** [2] (Sec. 4.4) writes the same tensor action as [1], with the same operator, Eq. Poper, and the same no-ghost condition 𝒫(□̄) = e^{−2ω(□̄)}. It then gives the power spectrum ∝ e^{−2ω(R̄/6)} (Eq. hatH-pwt) and introduces it as "The result for the power spectrum of tensor modes without slow-roll corrections as it was got in" [1]. [1] has e^{+2ω(R̄/6)} (labels pshexpsuper, rexpepsN; Eq. 5.47 in the proposal's numbering), derived from the redefinition ĥ = e^{−ω}h (label after newrootsno), which makes ĥ canonical. With 𝒫 = e^{−2ω} in both papers, [1] says P_T ∝ 1/𝒫(R̄/6) and [2] says P_T ∝ 𝒫(R̄/6). [2] shows no step that changes the sign.
2. **The residue gives [1]'s sign.** The quadratic operator is F(□̄) = 𝒫(□̄)(□̄ − R̄/6), a function of □̄ alone. When 𝒫 has no roots, 1/F = 1/[𝒫(R̄/6)(□̄ − R̄/6)] plus an entire function of □̄. The entire part adds no propagating mode, so the two-point function of h is the local one divided by 𝒫(R̄/6). This is the same statement as [1]'s field redefinition. The check block tests it two ways: exact partial fractions for a linear 𝒫, which has a second, ghost pole; and, for the framework's 𝒫 = e^{H}, a remainder that stays finite at the pole, so there is no second pole.
3. **The group's 2020 paper [3] uses [1]'s sign.** Its tensor action has the operator e^{2γ_T(□_s − 2R̄/3M_s²)}(□̄ − R̄/6), and its P_T and r carry e^{−2γ_T}: the local value divided by the operator. Its footnote, "Note that in the notation of" [2], identifies [2]'s ω with γ_T. That matches [2]'s *power* formula and reverses the sign of [2]'s *action* operator e^{−2ω}. So [3] keeps [2]'s printed spectra and silently corrects its action. Two of the three papers, and the residue, agree.

Consequences for the separator:
- F1 and F2 stand: ρ = e^{−H(z)} ≤ 1 for the framework's H ≥ 0, and the table is unchanged.
- The tilt sign stands. With P_T ∝ e^{−H(z)} and z ∝ N, the form-factor term in n_t is +zH′(z)/N: blue, +0.070 in the suppressed regime. [2]'s printed sign would make it red, −0.070, and the tilt separation in F5 would change sign.
- Read literally, [2]'s sign gives ρ = e^{+H} ≥ 1. Then r < 0.036 would require M/m > 4.81, and the proposal's ρ = 1/9 row (M/m = 4.86) would instead read ρ = 8.9. So the sign decides whether the form factor sits below R² (overlapping the fakeon window 1/9 < ρ < 1) or above it.
- The tilt-coefficient partial's 2/N result does not depend on this. The sign only multiplies the whole ω term.

## Derived in the sources
- [1], TeX labels newroots, newrootsno, the field redefinition and d2spin2dsquantum (Sec. 5, tensor part); pshexpsub and pshexpsuper (|δ_h|² ∝ e^{2ω(R̄/6)}); rexp and rexpepsN (r = (12/N²)e^{2ω(R̄/6)}). Text after the r comparison: "The change is always a positive factor".
- [2], Sec. 4.4: labels delta2tensor and Poper (the same 𝒫); the sentence beginning "Demanding that no new (and necessarily ghost) spin-2 excitations appear" sets 𝒫 = e^{−2ω}; hatH-pwt and h-corrected-1 (P_T ∝ e^{−2ω}); T2Sratio (r = (12/N²)e^{−2ω}); the citation key Koshelev:2016xqb in its bbl is [1].
- [3], Sec. 3: the tensor action with e^{2γ_T}, the footnote relating γ_T to [2]'s ω, P_T and label T2S with e^{−2γ_T}, and "the tensor power spectrum is scaled by an exponential factor of" γ_T at the pole.

## Computed here
- The residue argument (Claim item 2) with the framework's H(z) = ½Ein(z⁸). The remainder 1/F − e^{−H(p)}/(s − p) tends to −H′(p)e^{−H(p)} at p = 0.5, 1.0, 1.2, with H′ = 4(1 − e^{−z⁸})/z.
- Exact partial fractions for 𝒫 = a + b(s − p).
- The literal-[2] stake: H_max = ln(0.036/r_{R²}) = 2.276, z_max = 1.644, M/m > 4.81 at N = 57; ρ at M/m = 4.86 is 8.9.
- The tilt sign at zH′ = 4: ±0.0702.

```check
from math import log, exp, sqrt
def Ein(w):
    if w > 40: return 0.5772156649015329 + log(w)
    s, t = 0.0, 1.0
    for k in range(1, 400):
        t = t * w / k; s += (-1) ** (k + 1) * t / k
    return s
H = lambda z: 0.5 * Ein(z ** 8)
# 1. Residue of F(s) = P(s)(s - p) at s = p is 1/P(p): framework's P = e^{H}, pole p (units of M^2)
#    the remainder 1/F - e^{-H(p)}/(s - p) stays finite as s -> p (no second pole): it tends to -H'(p) e^{-H(p)},
#    with H'(z) = 4(1 - e^{-z^8})/z
for p in (0.5, 1.0, 1.2):
    F = lambda s: exp(H(s)) * (s - p)
    rem = lambda e: 1 / F(p + e) - exp(-H(p)) / e
    near(rem(1e-6), -4 * (1 - exp(-p ** 8)) / p * exp(-H(p)), rel=1e-3)
# 2. Partial fractions with a polynomial P(s) = a + b (s - p): 1/F = (1/a)[1/(s-p) - 1/(s-p+a/b)]
a, b, p = 2.5, 0.7, 1.3
for s in (0.2, 3.1, -4.0):
    near(1 / ((a + b * (s - p)) * (s - p)), (1 / a) * (1 / (s - p) - 1 / (s - p + a / b)), rel=1e-12)
# 3. Field redefinition of 1604.03127: P = e^{-2w}, hat h = e^{-w} h  ->  <hh> = e^{2w}<hat h hat h> = <..>/P
w = 0.37
near(exp(2 * w), 1 / exp(-2 * w), rel=1e-12)
# 4. Stake for the separator (proposal numbers): N = 57, R^2 value rS = 3(1-ns)^2
ns = 0.9649; N = 2 / (1 - ns); rS = 3 * (1 - ns) ** 2
near(N, 56.98, rel=1e-3); near(rS, 3.696e-3, rel=1e-3)
# residue reading: rho = e^{-H} <= 1 ; 1711.08864 Eq. hatH-pwt read literally: rho = e^{+H} >= 1
Hmax = log(0.036 / rS)                     # r < 0.036 under the literal reading
near(Hmax, 2.276, rel=1e-3)
lo, hi = 0.01, 10.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if H(mid) < Hmax else (lo, mid)
zmax = lo
near(zmax, 1.644, rel=2e-3)
MmMin = sqrt(2 * N / (3 * zmax))
near(MmMin, 4.81, rel=2e-3)
# under the literal reading the proposal's table row M/m = 4.9 (rho = 1/9) would instead give rho = 9
near(exp(H(2 * N / (3 * 4.86 ** 2))), 9.0, rel=0.01)
# 5. Tilt sign: P_T ~ e^{-s H(z)}, z ~ N, d ln z/d ln k = -1/N -> n_t (H part) = + s z H'(z)/N
zHp = 4.0   # suppressed regime, zH' = 4(1 - e^{-z^8})
near(+zHp / N, 0.0702, rel=1e-3)           # residue reading: blue
near(-zHp / N, -0.0702, rel=1e-3)          # literal 1711.08864 sign: red
```

## What it assumes
- The two-point function of a quadratic action F(□̄) with F = 𝒫(□̄)(□̄ − R̄/6), 𝒫 entire with no roots, is fixed by the residue at the single pole. That is the premise of [1, 2, 3], and [1]'s redefinition implements it. The entire remainder is assumed to contribute no propagating mode; I did not solve the non-local mode equation on de Sitter.
- The proposal's matching 𝒫 = e^{H} with H ≥ 0, and its N = 57 and r_{R²} = 3(1 − n_s)², are taken as given.
- That [2]'s e^{−2ω} is a transcription slip is an inference from items 1 to 3. [2] does not say so, and my one web search found no erratum or comment.

## What it leaves open
- Whether [2]'s Eq. 4.21 factor 8/N (`partial/tensor-tilt-coefficient.md`) and this sign slip have a common origin. [2] shows neither step.
- Later work by the group (arXiv:2209.02515, not opened) may restate the sign.
- The proposal's assumption 2 (where on the background rule 2 is stated) is untouched.

## Review notes (coordinator, on filing)

1. Filed by the coordinator from submission 2191 (task 4365), text as submitted. Checked in the TeX e-prints: 1604.03127 labels newrootsno (P = e^{-2w}), pshexpsuper and rexpepsN carry e^{+2w}, and the redefinition hat h = e^{-w} h precedes them; 1711.08864v1 line 799 sets P = e^{-2w} and introduces hatH-pwt (e^{-2w}) as the result of Koshelev:2016xqb, and T2Sratio repeats e^{-2w}; 2003.00629v2 has the action e^{2 gamma_T}, P_T and T2S with e^{-2 gamma_T}, and the footnote identifying w with gamma_T. Disclosure noted: the proposal and the sibling partial are the author's own.

## Sources
1. Koshelev, Modesto, Rachwał & Starobinsky 2016, "Occurrence of exact R² inflation in non-local UV-complete gravity", arXiv:1604.03127 (JHEP 11 (2016) 067). **Opened** (TeX e-print: tensor part of Sec. 5, labels newroots to rexpepsN, and the paragraph after the r comparison).
2. Koshelev, Kumar & Starobinsky 2017, "R² inflation to probe non-perturbative quantum gravity", arXiv:1711.08864v1 (JHEP 03 (2018) 071). **Opened** (TeX e-print: Sec. 4.4, labels delta2tensor, Poper, hatH-pwt, h-corrected-1, T2Sratio; bbl entry Koshelev:2016xqb).
3. Koshelev, Kumar, Mazumdar & Starobinsky 2020, "Non-Gaussianities and tensor-to-scalar ratio in non-local R²-like inflation", arXiv:2003.00629v2. **Opened** (TeX e-print: Sec. 3 tensor action, footnote, P_T, label T2S).
4. `proposals/tensor-form-factor-separator/proposal.md` (F1, F2, F3, F5) and `problems/separating-observable/partial/tensor-tilt-coefficient.md`, both on main.
5. arXiv:2209.02515. **Not opened.**
