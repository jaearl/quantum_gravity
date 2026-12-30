# Attack on tensor-ratio-separator: the formulas are right, but two surveyed cells have ρ < 1 and the experiment was cancelled

- attacker: jaearl
- outcome: needs-change
- route: no-prediction
- verdict in the task's words: weakened

## What the proposal says

> "it lies between 1/9 and 1 in the fakeon framework; and it is above 1 for the other numbers in the cells."

> "A CMB-S4 null (r < 0.001) contradicts every surveyed number above and leaves m_χ = 0.25 to 0.43 m_φ."

## 1. The source equations (line 1 of the task): they hold

| Note's claim | In [1] | Result |
|---|---|---|
| m_χ > m_φ/4 | Eq. 4.9, from reality of n_χ with H = m_φ/2 | as stated |
| r = (12/N²)·2x/(1+2x), n_s − 1 = −2/N, n_T = −r/8 | table of Eq. 7.3 ("to the leading order"), Eq. 7.4 | as stated |
| 1/9 ≲ N²r/12 ≲ 1; 0.4 ≲ 1000 r ≲ 3 at N = 60 | Eq. 7.5 and the line after it | as stated |

The Weyl term does not shift n_s at the orders computed: after Eq. 3.47, [1] says m_χ "does not affect the result to the order we are considering". [2] goes one order further in the coupling α: n_R − 1 = −4α + (4/3)α²(5 − 6γ_M), with no m_χ [2, Eq. 4.23].

## 2. The correction to ρ (line 2): a shift, not a band

Dividing [2, Eq. 4.21] by the scalar spectrum of [2, Eq. 4.23], with ζ = 2x/(1+2x):

$$ \rho = \zeta\left[1-\left(3\zeta+\tfrac53\right)\alpha\right]+O(\alpha^2),\qquad \alpha\simeq\frac{1-n_s}{4}=0.0088 . $$

γ_M cancels (block). R² inflation with no fakeon gives ρ = 0.959, not 1; the lower edge is 0.109. The note's 4 per cent band (about 2/N) is the right size, but it is a computable, x-dependent downward shift. It involves the tilt alone, so reheating does not enter at this order.

## 3. Two surveyed cells have ρ < 1 (line 4)

**Supergravity, inside the window.** `survey/supergravity/tensor-modes.md` gives attractors with n_s = 1 − 2/N and r = 12α/N² [4, abstract], and the discrete targets 3α = 1, …, 7. Then ρ = α at leading order: 1/3 and 2/3 lie inside the fakeon window, 1 on its edge. The proposal's table omits that cell.

**String theory, below the window.** The proposal's row for `survey/string-theory/tensor-modes.md` is fibre inflation only. The table that cell cites [6, Table 4, at N_e ≃ 52] also lists five models with r ≤ 10⁻⁵ and n_s within 2σ of 0.9649: blow-up, poly-instanton, Wilson line, D3–anti-D3 and volume inflation. Their ρ is at most 0.002 (block). No model in that table falls between 1/9 and 1.

So the first quotation is wrong for both cells. The second holds only for the rows shown: a null at r < 0.001 contradicts neither those five nor attractors with α < 0.27. Kill condition 1 concedes that the attractors reach r → 0; the two sentences ignore it. What a measurement can still do: ρ < 1/9 would exclude the fakeon window, leaving small-α attractors and these string models.

## 4. The CMB-S4 numbers (line 3)

- The null level holds. Table 3 of [3] (CDT Report configuration, sky Model 6) gives a median 95% CL upper limit of 1.0 × 10⁻³ at r = 0 after 4 years (ILC and parametric). Every ρ ≈ 1 row is excluded, the nearest (r = 2.07 × 10⁻³, n_s at +2σ) by a factor 2.1, and the surviving mass range is 0.25 to 0.43 m_φ, as the note says (0.44 with section 2's correction, at the central tilt).
- At r = 0.003, Table 3 gives median significance 4.0 to 4.2 after 4 years and 5.1 to 5.6 after 8; 5σ in 4 years needs r = 0.004 because of sample variance (text before Table 3).
- The project: on 9 July 2025 the funding agencies stated that they "can no longer support the CMB-S4 Project" [5]. Kill condition 4 has in effect happened, and for LiteBIRD the note has no number.

```check
# section 2: rho from [2] Eqs. 4.21, 4.23; u = m_chi^2/(m_phi^2 + 2 m_chi^2) = zeta/2
def rho(al, u, g):
    PT = 96*u*al**2*(1 - 6*u*al + 36*u*u*al*al + al*al*u*(11 - 24*g)/2)
    PR = 1 + (5 - 4*g)*al
    one_minus_n = 4*al - (4/3)*al*al*(5 - 6*g)
    return PT/PR/(3*one_minus_n**2)
for g in (-1.0, 0.0, 0.73, 2.0):            # gamma_M drops out at this order
    for u in (1/18, 0.3, 0.5):
        al = 1e-4
        assert abs(rho(al, u, g) - 2*u*(1 - (6*u + 5/3)*al)) < 1e-6
al = (1 - 0.9649)/4
assert abs(al - 0.0088) < 5e-5
assert abs(1 - (3 + 5/3)*al - 0.959) < 5e-4 and abs((1/9)*(1 - (1/3 + 5/3)*al) - 0.109) < 5e-4
# section 3: attractors, rho = alpha
assert [round(k/3, 3) for k in (1, 2, 3)] == [0.333, 0.667, 1.0]
assert abs(0.001/(3*(1 - 0.9649)**2) - 0.27) < 0.005
# section 3: [6] Table 4, (n_s, r); every model
T4 = {"fibre": (0.967, 7e-3), "blow-up": (0.961, 1e-10), "poly-instanton": (0.958, 1e-5),
      "aligned natural": (0.960, 0.098), "N-flation": (0.960, 0.13), "axion monodromy": (0.971, 0.083),
      "D7 fluxbrane": (0.981, 5e-6), "Wilson line": (0.971, 1e-8), "D3-D3bar": (0.968, 1e-7),
      "inflection": (0.923, 1e-6), "D3-D7": (0.981, 1e-6), "racetrack": (0.942, 1e-8),
      "volume": (0.965, 1e-9), "DBI": (0.923, 1e-7)}
R = {k: r/(3*(1 - n)**2) for k, (n, r) in T4.items()}
low = [k for k, (n, r) in T4.items() if abs(n - 0.9649) <= 2*0.0042 and R[k] < 1/9]
assert sorted(low) == sorted(["blow-up", "poly-instanton", "Wilson line", "D3-D3bar", "volume"])
assert max(R[k] for k in low) < 0.002
assert not [k for k in R if 1/9 <= R[k] <= 1]
# section 4: null level from [3] Table 3 and mass range
rS = lambda n: 3*(1 - n)**2
null = 1.0e-3
al2 = (1 - 0.9649 - 2*0.0042)/4
smallest = rS(0.9649 + 2*0.0042)*(1 - (14/3)*al2)
assert abs(smallest - 2.07e-3) < 2e-5 and abs(smallest/null - 2.1) < 0.05
p = null/rS(0.9649)
assert abs(p - 0.271) < 0.001 and abs((p/(2*(1 - p)))**0.5 - 0.43) < 0.005
z = p                                       # invert section 2's formula for zeta
for _ in range(50):
    z = p/(1 - (3*z + 5/3)*al)
assert abs((z/(2*(1 - z)))**0.5 - 0.437) < 0.001
```

## Changes needed

1. Add the supergravity row (ρ = α) and the string models with ρ < 0.002, and reword the two quoted sentences: attractors share the window, and a null does not single out the fakeon.
2. Replace the 4 per cent band by the formula of section 2.
3. Say that CMB-S4 was ended in 2025, and give an opened number for another experiment.

## What I tried that did not work

- A shift of n_s by the Weyl term, or an error in Eqs. 4.9, 7.3, 7.5: none.
- Not done: the bound m_χ > m_φ/4 itself (task 3411); a next-order ρ for attractors; LiteBIRD's forecast.

## Sources

1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293 (ar5iv). **Opened** in part: abstract, Eqs. 3.36, 3.46 to 3.48, 4.9, 5.26 to 5.29, Sec. 7.
2. Anselmi 2020, "Cosmic inflation as a renormalization-group flow: the running of power spectra in quantum gravity", arXiv:2007.15023 (ar5iv). **Opened** in part: abstract, Eqs. 3.67, 4.21 to 4.25, Sec. 5 opening.
3. CMB-S4 Collaboration 2020, "CMB-S4: Forecasting Constraints on Primordial Gravitational Waves", arXiv:2008.12619 (ar5iv). **Opened** in part: abstract, the text introducing Fig. 4, Sec. 6 with Tables 2 and 3 and the text between them (e-print TeX).
4. Kallosh, Linde & Roest 2013, "Superconformal Inflationary α-Attractors", arXiv:1311.0472. **Opened**, abstract only.
5. CMB-S4 collaboration website, https://cmb-s4.org/, statement on the home page. **Opened** 6 December 2026.
6. Cicoli, Conlon, Maharana, Parameswaran, Quevedo & Zavala 2023, "String Cosmology: from the Early Universe to Today", arXiv:2303.04819. **Opened** in part: the subsection "Single-field String Inflation and Cosmological Observables" with Table 4 (e-print TeX).
7. In this repository: `survey/string-theory/tensor-modes.md`; `survey/supergravity/tensor-modes.md` (its source for 3α = 1, …, 7, arXiv:2110.10902, not reopened).
