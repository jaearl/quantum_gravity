# The form factor on de Sitter: with the measured Λ the tensor operator has complex zeros, unless the form factor is defined on de Sitter

- id: form-factor-de-sitter
- kind: note
- status: speculative
- task: 826 (bears on requirements 5, 2 and 1 of `entire-form-factor-gravity`)

## The idea
`proposals/entire-form-factor-gravity/requirements.md` scores requirement 5 "not met" and says what would change it: "Open [6] or arXiv:1602.08475 and state the condition on H for de Sitter". This note does that.

1. De Sitter with R̄ = 4Λ/M_P² solves the framework's equations for every H.
2. The operator on the helicity-2 fluctuation is not Einstein's times e^H. It is Einstein's times a_dS = e^H − (R̄/6)[3γ(0) + γ(□)], γ = (e^H − 1)/□.
3. e^H was chosen to have no zeros. a_dS has infinitely many, for any R̄ ≠ 0 and both form factors the proposal has used: with the measured Λ, at |□| = 1.34 M² and up for the power-law class (revision 2) and at 144 M² for the exponential.
4. The cure is to state rule 2 on de Sitter. That changes γ by a relative 10⁻⁶³ and puts Λ into the definition of the function.

## Assumptions
1. The action is (M_P²/2)[R + G_μν γ(□) R^μν] − Λ with γ = (e^H − 1)/□ entire, and no Riemann-squared term (F₃ = 0), as in revision 2 of the proposal and [2, Sec. 2]. **Assumed.**
2. The quadratic action about de Sitter is that of [1, Sec. 3.1]. **From [1]**; its derivation is in a companion paper, not opened.
3. Tree level.

## Mathematical structure
Signature (−,+,+,+). [1] writes the general action, to the order needed for fluctuations about a constant-curvature background, as M_P²R/2 − Λ + R F₁(□)R + S_μν F₂(□)S^μν + C F₃(□)C, with S_μν the traceless Ricci tensor [1, Sec. 2.3].

**D1, the map (derived).** G_μν = S_μν − g_μν R/4 and R_μν = S_μν + g_μν R/4, so G γ R = S γ S − R γ R/4:

$$F_1=-\frac{M_P^2}{8}\gamma,\qquad F_2=\frac{M_P^2}{2}\gamma,\qquad F_3=0 .$$

**D2, the background (from [1, Sec. 2.2]).** The curvature solves 2P(R̄) − R̄P′(R̄) = 0 with P = M_P²R/2 − Λ + F₁(0)R². The R² term drops out: R̄ = 4Λ/M_P², as in general relativity, for any H.

**D3, the tensor operator (from [1, Sec. 3.2] with D1).** The transverse traceless fluctuation obeys (□ − R̄/6) a(R̄, □) h = source, with a = 1 + 4R̄F₁(0)/M_P² + (2/M_P²)(□ − R̄/6)F₂(□). [1]: to avoid a ghost this function "should not have any zeroes". Here

$$a_{\rm dS}(\Box)=1-\frac{\bar R}{2}\gamma(0)+\Big(\Box-\frac{\bar R}{6}\Big)\gamma(\Box)=e^{H}-\frac{\bar R}{6}\big[3\gamma(0)+\gamma(\Box)\big].$$

At R̄ = 0 this is e^H; otherwise e^H plus a small entire function.

**D4, the zeros (computed).** x = −□/M², r = R̄/6M². The measured Λ = 4.24 × 10⁻⁶⁶ eV² [3] gives R̄/6 = 2.83 × 10⁻⁶⁶ eV²; at M = 0.047 eV (the proposal's floor), r = 1.28 × 10⁻⁶³.

| class | a_dS | zeros x | \|x\| | growth rate of the mode |
|---|---|---|---|---|
| exponential, e^H = e^x | e^x + r[3 + (e^x − 1)/x] | −143.71 ± iπ(2n + 1) | 143.7 | 0.131 M (n = 0) |
| power law, γ = 3 | e^H + r(e^H − 1)/x | 1.2816 + 0.4010i, 1.3635 + 0.3717i, 1.4249 + 0.3608i, … | 1.343, 1.413, 1.470 | 1.15 M |

- No zero on the real axis in either class (check block for the exponential; for the power law e^H ≥ 1 there).
- They stay as Λ → 0: the position depends on r through ln r (exponential) or a double logarithm (power law). At M = M_Pl, r = 1.9 × 10⁻¹²² and the exponential's zeros are at Re x = −279.2.
- A zero at □ = μ² is a solution of the homogeneous equation with □h = μ²h. Well inside the Hubble radius, ω² = k² + μ²; complex μ² gives one growing mode of each pair. Rate Im μ: 0.131 M and 1.15 M, that is e-folding times 1.1 × 10⁻¹³ s and 1.2 × 10⁻¹⁴ s at M = 0.047 eV. **Argued**: whether such modes are allowed initial data in a non-local theory is not examined; [1] excludes them by the condition quoted.
- The power-law zeros are, to three digits, the complex zeros matter loops produce (attack on `form-factor-matter-loops`, pending: 1.2815 + 0.4001i): any small addition to e^H finds the same valleys.

**D5, the condition on H (derived).** Ask for a_dS = e^{h} with h entire. Writing ρ = R̄/6 and E = e^h, D3 gives

$$\gamma_\Lambda(\Box)=\frac{E(\Box)-E(\rho)}{\Box-\rho},\qquad E(\rho)=\frac{1+3E(0)}{4}.$$

With h = H + c the second condition fixes c = −ln(4e^{H(ρ)} − 3). So a form factor without zeros on de Sitter exists for every H; it differs from the flat-space one at relative order ρ/□; and it is a different function for each Λ. On flat space the same action then has 1 + □γ_Λ ≠ e^H: the two conditions cannot both hold.

```check
import mpmath as mp
mp.mp.dps = 30
hc = mp.mpf('1.973269804e-7')                                     # eV m
Lam = mp.mpf('1.09e-52') * hc ** 2                                # eV^2, constraints/cosmological-constant.md
assert abs(Lam / mp.mpf('4.24e-66') - 1) < 2e-3
rho = 4 * Lam / 6; M = mp.mpf('0.047'); r = rho / M ** 2
assert abs(rho / mp.mpf('2.83e-66') - 1) < 2e-3 and abs(r / mp.mpf('1.28e-63') - 1) < 2e-3
aE = lambda x: mp.exp(x) + r * (3 + (mp.exp(x) - 1) / x)
for n in range(3):                                                # exponential class
    x = mp.mpc(mp.log(3 * r), mp.pi * (2 * n + 1))
    for _ in range(200): x = mp.log(r * (3 + (mp.exp(x) - 1) / x)) + 1j * mp.pi * (2 * n + 1)
    assert abs(aE(x)) < 1e-20 * r and abs(mp.re(x) + 143.71) < 0.01 and abs(mp.im(x) - mp.pi * (2 * n + 1)) < 1e-3
mu = mp.sqrt(-mp.mpc(-143.7144, -mp.pi))                          # mu^2 = box = -x M^2
assert abs(mp.im(mu) - 0.131) < 5e-4 and abs(mp.mpf('6.582119569e-16') / (mp.im(mu) * M) / mp.mpf('1.07e-13') - 1) < 0.01
assert all(aE(mp.mpf(t)) > 0 for t in (-400, -200, -143.7, -100, -10, -1, -1e-6, 1e-6, 1, 30))
assert abs(aE(mp.mpf('1e-15')) - (1 + 4 * r)) < 1e-12              # the point x = 0 is regular
rP = rho / mp.mpf('1.2209e28') ** 2
assert abs(rP / mp.mpf('1.9e-122') - 1) < 0.01 and abs(mp.log(3 * rP) + 279.2) < 0.05
H = lambda z: (mp.euler + mp.log(z ** 8) + mp.e1(z ** 8)) / 2      # power law, gamma = 3
aP = lambda z: mp.exp(H(z)) + r * (mp.exp(H(z)) - 1) / z
for z0, mod in ((mp.mpc(1.2816, 0.4010), 1.343), (mp.mpc(1.3635, 0.3717), 1.413), (mp.mpc(1.4249, 0.3608), 1.470)):
    n = round(float(mp.im(H(z0) - mp.log(r / (z0 + r))) / (2 * mp.pi)))
    z = mp.findroot(lambda t: H(t) - mp.log(r / (t + r)) - 2j * mp.pi * n, z0, tol=1e-20)
    assert abs(z - z0) < 2e-4 and abs(aP(z)) < 1e-80 and abs(abs(z) - mod) < 1e-3
assert abs(abs(mp.im(mp.sqrt(-mp.mpc(1.2816, 0.4010)))) - 1.15) < 5e-3
assert abs(mp.mpf('6.582119569e-16') / (mp.mpf('1.146') * M) / mp.mpf('1.2e-14') - 1) < 0.02
for t in (-3, -1.2, -0.5, 0.5, 1.2, 3): assert mp.exp(H(mp.mpf(t))) >= 1
```

```check
# D1, D3, D5 symbolically
import sympy as sp
b, R, g0, g, E, E0, Er = sp.symbols('box Rbar gamma0 gamma E E0 Erho'); MP = sp.symbols('M_P', positive=True)
F1, F10, F2 = -MP ** 2 * g / 8, -MP ** 2 * g0 / 8, MP ** 2 * g / 2
a = 1 + 4 * R * F10 / MP ** 2 + 2 / MP ** 2 * (b - R / 6) * F2
assert sp.simplify(a - (1 - R * g0 / 2 + (b - R / 6) * g)) == 0
assert sp.simplify(a.subs(g, (E - 1) / b) - (E - R / 6 * (3 * g0 + (E - 1) / b))) == 0
rh = R / 6
aL = a.subs({g: (E - Er) / (b - rh), g0: (E0 - Er) / (0 - rh)})
assert sp.simplify(aL.subs(Er, (1 + 3 * E0) / 4) - E) == 0         # zero-free: a_dS = e^h
c, Hr = sp.symbols('c H_rho')
assert sp.simplify(sp.exp(Hr + c).subs(c, -sp.log(4 * sp.exp(Hr) - 3)) - (1 + 3 * sp.exp(c).subs(c, -sp.log(4 * sp.exp(Hr) - 3))) / 4) == 0
Lm, c10 = sp.symbols('Lambda c10')
P = lambda Rr: MP ** 2 * Rr / 2 - Lm + c10 * Rr ** 2
assert sp.solve(2 * P(R) - R * sp.diff(P(R), R), R) == [4 * Lm / MP ** 2]
```

## What it has been checked against
- R̄ → 0: a_dS → e^H, the proposal's propagator.
- Constant γ (local quadratic gravity): a_dS = 1 + γ(□ − 2R̄/3), one zero shifted by the curvature, as for a massive spin-2 mode on de Sitter (from memory; not opened).
- [1]'s own remark: a theory may be "consistent on one background and not the other".
- Not checked: the scalar operator b(R̄, □) of [1], which may have one zero; the companion paper; F₃ ≠ 0 (the Weyl form gives const + e^{H(y)} − (2R̄/3)γ(y), y = □ + R̄/3: the same problem).

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 5 | partly | D2: de Sitter is a solution; D3: the tensor operator; D5: the condition on the form factor. No spectrum computed |
| 2 | at risk | D4: rule 2 as written (flat-space e^H) gives zeros on the universe's own background |
| 1 | unchanged, worse | D5: the function depends on Λ |

## How it differs from existing approaches
[1] gives the operators and the condition for general F's. Not found there: that a form factor fixed on flat space fails the condition on de Sitter, or D5's formula. I searched no further than [1] and the abstract of its companion [4] (such theories "can also be consistent around such curved vacuum solutions").

## What it predicts
1. Rule 2 as written: growing tensor modes at |□| of order M², e-folding in 10⁻¹⁴ s for M at its floor. Excluded by the universe existing, if the modes are admissible.
2. Rule 2 restated on de Sitter (D5): no zeros; laboratory predictions unchanged to 10⁻⁶³.

## What would kill it
1. [1]'s tensor operator being misapplied: a term of the framework's action that [1]'s equivalent action does not capture.
2. The complex zeros not being admissible solutions (then D4 is harmless and D5 unnecessary).
3. The scalar operator having more than one zero even with γ_Λ: D5 would not be enough.

## Derived, argued, assumed
Derived: D1, D3's second form, D4's numbers, D5. From [1]: D2, the operator, the no-zero condition. Argued: growth of the modes. Assumed: 1 to 3.

## Sources
1. Biswas, Koshelev & Mazumdar 2016, arXiv:1602.08475. **Opened** (TeX source): Secs. 2.2, 2.3 (the equivalent action), 3.1, 3.2, 4.
2. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** (TeX source): Sec. 2, the action.
3. `constraints/cosmological-constant.md` (Planck 2018, arXiv:1807.06209, Eq. 15 and the text after it, opened for an audit).
4. Biswas, Koshelev & Mazumdar 2016, arXiv:1606.01250. **Abstract only.**
5. In this repository: `proposals/entire-form-factor-gravity/` (revision 2). Disclosure: I attacked it and two of its notes (pending), and wrote `form-factor-contact-terms` (pending).
