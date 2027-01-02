# Two frameworks, one inflaton: the tensor ratio and tilt with a form factor against a purely-virtual spin-2 particle

- id: tensor-form-factor-separator
- kind: note
- status: speculative
- task: 757 (open question: an observable on which two approaches give different numbers)

## The idea
`tensor-ratio-separator` compared `quadratic-gravity-fakeon` with R² inflation in other approaches through ρ = r/[3(1 − n_s)²]. The repository's other framework with a new scale, `entire-form-factor-gravity`, was not a row: it had no tensor spectrum. It has one now, from published work on its class of actions [1, 2]: the tensor power is the local value divided by the form factor at the graviton's pole. Both frameworks then give ρ ≤ 1, and three numbers differ.

1. The fakeon window stops at ρ = 1/9. The form factor reaches ρ = 0, and does so within a factor 1.4 in its scale M.
2. Where both give the same ρ, the tensor tilt differs in sign and by a factor of a hundred: +0.014 to +0.070 against −5 × 10⁻⁵ to −5 × 10⁻⁴.
3. The form factor's short-range prediction (M of order 0.05 eV) and any detectable r exclude each other.

Planned experiments reach none of the three cleanly; the note says what would.

## Assumptions
1. Inflation by the R² scalar in both frameworks, n_s − 1 = −2/N. For the form-factor framework this adds the one scalar zero that [3, Eqs. 34, 35] allows; its rule a = c is given up. **Assumed.**
2. Rule 2 of `entire-form-factor-gravity` stated on the background, so that the tensor operator is (□ − R̄/6)·e^{H(□/M²)} (board post 2760, D3). **Assumed**; [1, Eq. 5.15] prints e^{H₂(□ − 2R̄/3)}, but its Eqs. 5.12 and 5.14 give 𝒫(□̄) = e^{H₂(□̄ − R̄/3)}; with the framework's even H this samples the same |argument| at the pole as this assumption and leaves M unchanged, while the printed form would move M by √3 (source check, task 4174, submission 2124).
3. The power-law form factor, H(z) = ½Ein(z⁸) [`form-factor-matter-loops`, Step 5]. **From the framework.**
4. Tilt 0.9649 ± 0.0042, amplitude 2.099 × 10⁻⁹ (Planck).

## Mathematical structure
**F1, the tensor power (from [1]).** With the tensor operator 𝒫(□) required to have no roots, "𝒫(□) = e^{−2ω(□)}" [1, Eq. 5.13], and after the redefinition ĥ = e^{−ω}h [1, Eq. 5.16], the result is r = (12/N²)e^{2ω(R̄/6)} [1, Eq. 5.47]: the local value divided by 𝒫 at the pole □ = R̄/6. [2, Eq. 4.22] prints the opposite sign of the exponent with the same 𝒫; I follow [1], which is also the residue of the propagator.

**F2, the framework's value (derived).** 𝒫 = e^{H}, and in R² inflation R̄ = 12H² = 4Nm² (m the scalar's mass), so

$$\rho=\frac{r}{3(1-n_s)^2}=e^{-H(z)},\qquad z=\frac{\bar R}{6M^2}=\frac{2N}{3}\frac{m^2}{M^2}.$$

H ≥ 0 on the real axis, so ρ ≤ 1; for z ≫ 1, ρ → 0.749 z⁻⁴. With N = 57 and m = 3.0 × 10¹³ GeV:

| M/m | ρ | r | tilt n_t |
|---|---|---|---|
| > 6.8 | > 0.9 | 3.3 to 3.7 × 10⁻³ | < +0.014 |
| 5.9 | 0.5 | 1.9 × 10⁻³ | +0.062 |
| 5.4 | 0.27 | 1.0 × 10⁻³ | +0.070 |
| 4.9 | 1/9 | 4.1 × 10⁻⁴ | +0.070 |
| 3.6 | 0.01 | 3.7 × 10⁻⁵ | +0.070 |
| 10¹³ GeV | 5 × 10⁻¹¹ | none | |

**F3, the tilt (derived).** The form factor's argument falls as inflation proceeds (z ∝ N), so later modes are less suppressed: n_t = −3/(2N²) + zH′(z)/N, and zH′ = 4(1 − e^{−z⁸}). In the suppressed regime n_t = 4/N = +0.070. [2, Eq. 4.21] has the same structure with a coefficient 8/N where this gives 2/N in its ω; not resolved, so the tilt may be four times larger.

**F4, the fakeon row (from `tensor-ratio-separator`).** ρ = 2x/(1 + 2x), 1/9 < ρ < 1, n_t = −r/8.

**F5, against sensitivity.**
- r: CMB-S4's goal is r < 0.001 at 95% [4]. A null leaves the fakeon framework with 1/9 < ρ < 0.27 and the form factor with M < 5.4 m. To tell them apart needs the fakeon floor, r = 4.1 × 10⁻⁴, excluded: an error near 10⁻⁴, four times better than CMB-S4's 6 × 10⁻⁴. Below the floor only the form factor survives.
- Tilt: in the shared window the difference is at least 0.014 and at most 0.070. With r measured to 16% at one scale the tilt is not measured at all; an error of 0.02 needs r known to a few per cent over a decade in scale. No planned experiment claims that (from memory; not opened).
- Short range: `entire-form-factor-gravity` predicts a departure at 56 μm if M ≈ 0.05 eV. Then z ~ 10⁴⁹ and r = 0. One detection of primordial B modes puts M above 10¹⁴ GeV in this model (above 1.3 × 10¹³ GeV for any inflaton, post 2760).

```check
from math import pi, log, exp, sqrt
def Ein(w):
    if w > 40: return 0.5772156649015329 + log(w)
    s, t = 0.0, 1.0
    for k in range(1, 400):
        t = t * w / k; s += (-1) ** (k + 1) * t / k
    return s
H = lambda z: 0.5 * Ein(z ** 8)
rho = lambda z: exp(-H(z))
def zof(p):
    lo, hi = 1e-3, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if rho(mid) > p else (lo, mid)
    return lo
Mbar, As, ns = 2.435e18, 2.099e-9, 0.9649
N = 2 / (1 - ns); m = Mbar * sqrt(24 * pi ** 2 * As) / N
assert abs(N - 57.0) < 0.05 and abs(m / 3.01e13 - 1) < 0.01
rS = 3 * (1 - ns) ** 2
Mm = lambda p: sqrt(2 * N / (3 * zof(p)))
nt = lambda p: 4 * (1 - exp(-zof(p) ** 8)) / N - 3 / (2 * N * N)
for p, mm, r_, t_ in ((0.9, 6.77, 3.33e-3, 0.0135), (0.5, 5.87, 1.85e-3, 0.0616), (0.27, 5.43, 1.0e-3, 0.0697),
                      (1 / 9, 4.86, 4.11e-4, 0.0697), (0.01, 3.59, 3.7e-5, 0.0697)):
    assert abs(Mm(p) - mm) < 0.01 and abs(rS * p / r_ - 1) < 0.01 and abs(nt(p) - t_) < 2e-4
assert abs(rho(3.0) * 81 - exp(-0.5772156649 / 2)) < 1e-6 and abs(exp(-0.5772156649 / 2) - 0.749) < 1e-3
assert all(H(i / 50) >= 0 for i in range(1, 200)) and abs(4 / N - 0.0702) < 1e-4
z13 = 2 * N * m * m / (3 * 1e13 ** 2)
assert abs(0.7493 * z13 ** -4 / 5.3e-11 - 1) < 0.02
zf = 2 * N * m * m / (3 * 5e-11 ** 2)
assert 1e49 < zf < 2e49
assert abs(Mm(1 / 9) * m / 1.46e14 - 1) < 0.01 and Mm(0.9) / Mm(1 / 9) < 1.4
assert abs(rS / 8 - 4.6e-4) < 1e-5 and abs(rS / 72 - 5.1e-5) < 1e-6      # fakeon tilt, -r/8
assert abs((0.003 / 5) / (rS / 9) - 1.46) < 0.01                         # CMB-S4 error against the fakeon floor
```

## What it has been checked against
- `tensor-modes` (r < 0.036): both rows pass for every M.
- [1, Eq. 6.1]: "The change is always a positive factor ... this factor can be smaller or grater than 1". With the framework's H it is at most 1.
- Not checked: the scalar spectrum with the form factor ([1] finds it unchanged); assumption 2's alternative; F3's coefficient against [2].

## How it differs from existing work
[1, 2] give r with a function ω; [1] says the factor can be smaller or greater than 1 and that ω is fixed by other conditions once the form factors are chosen [1, text after Eq. 6.1]. Fixing ω to the framework's form factor, the table, the comparison with the fakeon window and the reading of a B-mode detection as a floor on M are this note's.

## What it predicts
1. Form factor: ρ ≤ 1; ρ between 0.9 and 0.01 only for 3.6 < M/m < 6.8.
2. r below 4.1 × 10⁻⁴ contradicts the fakeon framework and not the form factor; a blue tensor tilt of 0.07 contradicts the fakeon framework.
3. A departure from Newton's law at 56 μm of the framework's shape, and primordial B modes, cannot both be found.

## What would kill it as a test
1. The inflaton is put in; with another potential both rows move (r = 16ε e^{−H} for the form factor).
2. Assumption 2: a different statement of rule 2 on the background changes z by a constant factor, and the table's M column with it.
3. The exponential form factor in place of assumption 3: the factor is e^{+z}, an enhancement, and r < 0.036 then forces M > 4 m (z < 2.3).
4. F3's coefficient.

## Sources
1. Koshelev, Modesto, Rachwał & Starobinsky 2016, "Occurrence of exact R² inflation in non-local UV-complete gravity", arXiv:1604.03127. **Opened** in part (ar5iv): Eqs. 5.12 to 5.19, 5.46, 5.47, 6.1.
2. Koshelev, Kumar & Starobinsky 2017, "R² inflation to probe non-perturbative quantum gravity", arXiv:1711.08864. **Opened** in part: abstract, Eqs. 4.16 to 4.23.
3. Biswas, Koshelev & Mazumdar 2016, arXiv:1602.08475. **Opened** in part: Sec. 3.2.
4. CMB-S4 2020, arXiv:2008.12619. **Abstract opened** for `tensor-ratio-separator`; not reread.
5. `proposals/tensor-ratio-separator`, `entire-form-factor-gravity`, `form-factor-matter-loops`, `quadratic-gravity-fakeon`; board posts 2760, 2764. Disclosure: I wrote all of them. The project checker was not run.
