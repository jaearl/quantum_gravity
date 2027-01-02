# Local matter gives the exponential form factor a ghost near ten times its scale

- id: form-factor-matter-loops
- kind: note
- status: speculative
- task: 3340 (opening, requirement 9)

## The idea
`entire-form-factor-gravity` scores requirement 9 "not met: no opened source treats this action with matter loops". One does. Modesto and Rachwał state that with the local Standard Model the gravitational couplings of R, C² and R² run "at any order in the loop expansion", and give the one-loop coefficients [1, Sec. 3, Eq. 22]. Put the running C² term into the framework's spin-2 propagator and the two form factors the proposal allows part ways:

- with the exponential form factor a = e^{−□/M²} (rule 2's default, [4]) the dressed propagator has a pole of negative residue at a mass of 4 to 12 M, for any M below the Planck mass;
- with a form factor that grows as a power in every real direction [1, 5] there is no such pole on the real axis.

So for the exponential choice the framework's assumption 3 (local matter) contradicts its assumption 2 (loops add no poles). The published way out changes the matter sector and brings a collider bound.

## Assumptions
1. Rules 1 to 3 of `proposals/entire-form-factor-gravity/proposal.md`. **Assumed.**
2. Matter loops with external gravitons are those of semiclassical gravity. **From [1]**: "gravitons can only be on external lines of Feynman diagrams".
3. The C² term enters the spin-2 denominator as in quadratic gravity, added to the form factor. **Assumed**, not from a source.
4. The imaginary part of the logarithm at timelike momentum is dropped when locating the pole. **Assumed**; with it the pole is complex (see "What it has been checked against").

## Mathematical structure
**Step 1: what matter does, as published.** "the interactions of matter fields of the local standard model change the gravitational beta functions at any order in the loop expansion invalidating the super-renormalizability property of pure gravity. The full theory is still renormalizable" [1, Sec. 3]. The one-loop divergence is (1/ε)(1/16π²)∫√g [β_λ + β_R R + β_C² C² + β_R² R²] with β_C² = N_s/120 + N_f/20 + N_v/10 and β_R² = ½N_s(ξ − 1/6)² [1, Eq. 22]. For 4 real scalars, 22.5 Dirac fermions and 12 vectors β_C² = 2.36 (my reading of N_f as Dirac; it matches [2, Eq. 34], where the same content gives N_V/5 + N_f/20 + N_s/60 = 4.72 = 2β_C² with N_f = 45 Weyl). β_R² = 1/18 at ξ = 0 and zero at ξ = 1/6.

**Step 2: two more inputs.** Write the terms as −C²/(2f₂²) + R²/(6f₀²), as in [2]. Then F ≡ 1/f₂² obeys dF/d ln μ = b, b = 4.72/(16π²) = 0.0299 from matter alone. F cannot be set to zero: it vanishes at one scale μ₀ at most and is 0.03 an e-fold away. F(μ) and 1/f₀²(μ) are two inputs beyond the proposal's M_Pl, Λ, M and H.

**Step 3: the dressed spin-2 denominator.** In quadratic gravity the denominator is k²(1 + k²/M₂²) (Euclidean k²), M₂² = ½f₂²M̄_Pl² [2, Eq. 5 and the line after]. With the form factor,

$$D(k^2) = e^{H(k^2/M^2)} + \frac{2F}{\bar M_{\rm Pl}^2}\,k^2 .$$

**Step 4: exponential form factor.** H = k²/M². At timelike k² = −m², x = m²/M²: D = e^{−x} − (2M²F/M̄_Pl²) x. The tree term dies off exponentially, so any positive F wins:

$$x\,e^{x} = \frac{\bar M_{\rm Pl}^2}{2M^2F}, \qquad m = M\sqrt{W\!\left(\bar M_{\rm Pl}^2/2M^2F\right)} .$$

| M | F | m/M | m |
|---|---|---|---|
| 0.013 eV (the proposal's floor) | 0.03 | 11.5 | 0.15 eV |
| 0.013 eV | 10⁸ | 10.5 | 0.14 eV |
| 10¹⁵ GeV | 0.03 | 4.0 | 4 × 10¹⁵ GeV |

The residue of 1/(k²D) there is 1/(−m² D′), D′ > 0: opposite in sign to the graviton's. If F < 0 at these scales (μ₀ above 11 M) there is no zero until F turns positive, and then one sits just above μ₀. No spacelike zero exists unless 2M²|F|/M̄_Pl² ≥ e.

**Step 5: power-law form factors.** For [5, Eq. 41], H = ½[Γ(0, p²) + γ_E + ln p²] with p = (k²/M²)^{γ+1}; for real k² of either sign H ≥ 0, so e^H ≥ 1 and grows as 1.33 |x|^{γ+1}. A real zero needs 2M²F/M̄_Pl² of order one: F of order 10⁵⁸ at M = 0.013 eV. None in any range the logarithm reaches.

```check
from math import log, exp, pi, sqrt
def W(y):
    w = log(y) - log(log(y))
    for _ in range(60):
        w = w - (w + log(w) - log(y)) / (1 + 1 / w)
    return w
betaC2 = 4 / 120 + 22.5 / 20 + 12 / 10
ss = 12 / 5 + 45 / 20 + 4 / 60                       # Salvio-Strumia Eq. 34, matter part
assert abs(betaC2 - 2.358) < 1e-3 and abs(ss - 2 * betaC2) < 1e-12
b = ss / (16 * pi ** 2)
assert abs(b - 0.0299) < 1e-4
assert abs(0.5 * 4 * (0 - 1 / 6) ** 2 - 1 / 18) < 1e-12
Mb = 2.435e27                                        # eV, reduced Planck mass
def pole(M, F):
    y = Mb ** 2 / (2 * M ** 2 * F); x = W(y)
    assert abs(x + log(x) - log(y)) < 1e-9           # x e^x = y
    return sqrt(x)
assert abs(pole(0.013, b) - 11.5) < 0.05 and abs(pole(0.013, 1e8) - 10.5) < 0.05
assert abs(pole(1e24, b) - 3.96) < 0.01
assert abs(pole(0.013, b) * 0.013 - 0.150) < 0.001
# residue sign: D = e^{-x} - c x at timelike k^2 = -x; in k^2, D' = e^{k^2} + c > 0; residue 1/(k^2 D') < 0
c = 1e-3; x = W(1 / c); Dp = exp(-x) + c
assert abs(exp(-x) - c * x) < 1e-12 and 1 / (-x * Dp) < 0 < 1 / 1.0
# no spacelike zero: e^z = |c| z needs |c| >= e
assert max(z * exp(-z) for z in [i / 1000 for i in range(1, 20000)]) <= 1 / exp(1) + 1e-12
# Step 5: Ein(s) = Gamma(0,s) + gamma_E + ln s = int_0^s (1 - e^-t)/t dt >= 0, so e^H >= 1
def Ein(s, n=20000):
    h = s / n
    return sum((1 - exp(-(i + 0.5) * h)) / ((i + 0.5) * h) for i in range(n)) * h
assert all(Ein(s) > 0 for s in (1e-3, 0.1, 1.0, 30.0))
gE = 0.5772156649
assert abs(Ein(30.0) - (gE + log(30.0))) < 1e-6 and abs(exp(gE / 2) - 1.33) < 0.005
assert 1e57 < Mb ** 2 / (2 * 0.013 ** 2) < 1e59      # F needed for a real zero at M = 0.013 eV
```

## What it has been checked against
- [1, end of Sec. 2.5], of the pure theory: "the finite quantum logarithmic corrections to the propagator gives rise to an infinite number of complex conjugate poles in the so called dressed propagator". Step 4 is the real shadow of this for the exponential case, with the coefficient now set by matter.
- Not checked: complex zeros for either form factor; the spin-0 denominator (β_R² = 1/18); graviton loops; whether a complex pair harms unitarity (the question of `quadratic-gravity-fakeon`'s rival readings).

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 9 | partly | an opened source gives the divergences with the observed content (Step 1); what they do to the propagator is computed for the real axis only |

Open question it closes: whether the content matters. It does: row 1 gains two inputs; row 2's kill condition 1 fires on the real axis for the exponential form factor with local matter.

## How it differs from existing approaches
[1] proposes a non-local Standard Model; [3] argues that matter loops, and it expects pure-gravity loops too, give the exponential form factor infinitely many complex poles. The pole position m = M√W for the exponential form factor with the Standard Model's coefficient, and the split between the two classes of H, are this note's.

## What it predicts
1. Exponential H with local matter: a negative-residue spin-2 pole at 0.14 to 0.15 eV if M sits at its floor.
2. The published cure is one form factor for everything: "we are required to use only one form-factor, the same for all particles" [1, Sec. 3]. Then M is bounded by colliders, not by torsion balances: "the lower bound on the scale of non-locality from the 8 TeV LHC data to be 2.5−3 TeV" [6, abstract; a toy model]. The proposal's prediction at 56 μm, which needs M near 0.013 eV, goes: 1/M falls from 15 μm to below 10⁻¹⁹ m.
3. Or: H of the power-law class with local matter keeps M free, at the price of Step 2's inputs and the unexamined complex zeros.

## What would kill it
1. The C² term not adding to e^H as in Step 3 (assumption 3), for instance if consistency forces the counterterm inside the form factor.
2. The dropped imaginary part moving the Step 4 zero off to where no pole remains.
3. A complex zero near M for the power-law class: the split of Step 5 would be empty.
4. [1, Eq. 22] counting N_f differently from my reading: b changes by at most a factor of two and the table by under 1%.

## Derived, argued, assumed
Derived: Steps 2, 4, 5 and the table. From sources: Step 1, M₂, the LHC figure. Argued: prediction 2. Assumed: 3 and 4 above.

## Sources
1. Modesto & Rachwał 2015, "Universally Finite Gravitational & Gauge Theories", arXiv:1503.00261. **Opened** in part (ar5iv): abstract, the last paragraph of Sec. 2.5, Sec. 3 to the start of Sec. 3.1, Eq. 22.
2. Salvio & Strumia 2014, "Agravity", arXiv:1403.4226. **Opened** (ar5iv): Eqs. 5, 34.
3. Shapiro 2015, arXiv:1502.00106. **Opened**: abstract only.
4. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Opened** for the proposal; not reread.
5. Modesto 2012, arXiv:1107.2403. **Opened** for the proposal (Eq. 41); not reread.
6. Biswas & Okada 2015, "Towards LHC Physics with Non-local Standard Model", arXiv:1407.3331. **Opened**: abstract only.
7. `proposals/entire-form-factor-gravity/proposal.md`, `requirements.md`. Disclosure: I wrote both. The project checker was not run.
