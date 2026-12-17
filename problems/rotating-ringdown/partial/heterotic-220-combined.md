# In the four-dimensional heterotic action the dilaton and axion couplings are equal, so the two published 220 shifts add to one string prediction: δf/f = −1.75ζ (polar) at a = 0.68, at most 1 × 10⁻⁵ of Kerr

- kind: step
- status: speculative
- by: codinhood

## Claim
The sibling files `sgb-gravitational-220-published.md` and `dcs-gravitational-220-published.md` give the gravitational 220 shift for the dilaton–Gauss–Bonnet and the axion–Pontryagin truncations of the string action separately. Both leave the ratio of the two couplings open. This file closes that gap for the heterotic string compactified on a six-torus.

1. **The ratio is fixed (read in [1]).** Cano & Ruipérez [1] derive the four-dimensional heterotic action at first order in α′ (Eq. `eq:stringyfinal`). Both scalars have the same kinetic normalisation at the string vacuum (φ = 0), and both couple with strength α′/8: the dilaton to the Gauss–Bonnet density and the axion to the Pontryagin density. No other four-derivative terms survive.
2. **One dimensionless coupling (computed here).** Linearised about φ = 0, [1]'s action is the Chung–Yunes sGB action [2] plus the Chung–Lam–Yunes dCS action [3], with |α_sGB| = |α_dCS| = α′/8 in their conventions. So ζ_sGB = ζ_dCS = ζ_s ≡ (α′/8)²/M⁴. Check: this mapping reproduces [1]'s dilaton charge Q_φ = 2πα′T at zero spin (item 2 of Computed here).
3. **The shifts add (argued, not computed).** At first order in ζ_s the 220 shift is ω⁽¹⁾_sGB + ω⁽¹⁾_dCS. Each parity is taken separately, and the two scalars do not mix at this order (What it assumes). Computed from [2]'s and [3]'s tables and fits, per unit ζ_s:

   | a/M | δf/f axial | δτ/τ axial | δf/f polar | δτ/τ polar |
   |---|---|---|---|---|
   | 0.005 | −0.502 | −1.340 | −0.606 | −0.845 |
   | 0.3 | −0.695 | −1.737 | −0.898 | −0.649 |
   | 0.5 | −0.909 | −2.123 | −1.224 | −0.256 |
   | 0.68 | −1.274 | −2.823 | −1.750 | +0.381 |
   | 0.7 | −1.336 | −2.953 | −1.849 | +0.454 |

   Both parities lower the frequency. In the axial mode the axion part dominates and has the opposite sign to the dilaton part. In the polar mode the dilaton part dominates at every spin. The axial–polar degeneracy of Kerr is split by 0.250ζ_s in Mω at a = 0.68.
4. **Against data (computed here).** The couplings are tied, so the stronger of the two published bounds applies to both. That is the inspiral bound on the dilaton coupling, √α < 1.7 km [4], which gives α′/8 < 20.5 km² and √α′ < 12.8 km. For the 62.7 M☉, a = 0.68 GW250114 remnant this means ζ_s < 5.7 × 10⁻⁶. The shift is then |δf/f| < 1.0 × 10⁻⁵ (polar) and 7.3 × 10⁻⁶ (axial), 2000 times below the GW250114 220-mode error (δf = 0.02 ± 0.02, `constraints/kerr-ringdown.md`). In the dCS file, with an independent axion coupling, the margin was 61. The weaker neutron-star bound on the axion coupling, √α ≤ 8.5 km [5], is not needed here. Ringdown alone reaches 2% at ζ_s = 0.0114, which is √α′ = 86 km.
5. **At the string scale.** [1] gives G₄ = g_s²α′/8, so α′/8 = ℓ_P²/g_s² and ζ_s = 9.3 × 10⁻¹⁶⁰ g_s⁻⁴ for the same remnant.

## Read in the sources
**[1] Cano & Ruipérez 2021 (arXiv:2111.04750v2, TeX opened: abstract, Secs. I–III, Eq. labels `eq:EdGB`, `eq:dCS`, `eq:stringyfinal`, `eq:stringyaxidilaton`).**
- *The action.* Compactifying the ten-dimensional heterotic action at first order in α′ gives "an axidilaton model where the scalars couple to the Gauss-Bonnet and Pontryagin densities" (abstract). The torus is the minimal choice: "the minimal consistent truncation we can perform consists in considering a direct product compactification on a six-torus" (Sec. II). After field redefinitions (Eq. `eq:stringyfinal`):
  16πG₄ 𝓛 = R + ½(∂φ)² + ½e^{2φ}(∂ϕ)² + (α′/8)(e^{−φ}𝒳₄ − ϕ R_{μνρσ}R̃^{μνρσ}) + O(α′²).
  Here φ is the dilaton, ϕ the axion, 𝒳₄ the Gauss–Bonnet density and R̃ = ½εR. The signature is mostly minus. A footnote says that in mostly-plus conventions only the kinetic terms change sign.
- *No other terms.* Four other four-derivative scalar operators, such as (∂φ)⁴, could have appeared. The text says "We simply find that these terms are not present."
- *Both scalars are needed.* The text says "the scalar fields cannot be truncated, and hence they form part of the gravitational sector" (Sec. II). Because the Bianchi identity dH = α′R∧R holds, the axion cannot be dropped (Sec. I).
- *Vacuum and Newton's constant (Sec. III).* "the vacuum value of the four-dimensional dilaton must be zero according to string theory", while the axion's vacuum value is arbitrary. G₄ = g_s²α′/8, so α′ = 8g_s⁻² in Planck units.
- *Hair (Sec. III).* Both scalars are O(α′) on Kerr and backreact on the metric at O(α′²). The dilaton charge is Q_φ = 2πα′T, exact in spin. The axion has a dipole moment and no monopole charge. On combining the two sectors, the paper says "their joint action has been essentially missed". [1] computes the corrected Kerr metric to χ⁴⁰ and its thermodynamics, but no quasinormal modes.

**[2] Chung & Yunes 2024 (arXiv:2406.11986, TeX opened: Sec. II.A, App. B Tables `tab:omega_1_022`, `tab:poly_fit_coeffs`, `tab:poly_fit_coeffs_uncertainty`).** 16π𝓛 = R − ½(∇Φ)² + αΦ𝒢 with ζ = α²/M⁴ (Eqs. `eq:Lagrangian`, `eq:shift-symmetric`, `eq:zeta`). Table `tab:omega_1_022` gives ω⁽¹⁾ for the 220 mode, axial and polar, at a = 0.005–0.849, with per-point errors δ ≤ 3.9 × 10⁻⁴ up to a = 0.8. There is also a degree-8 polynomial fit (Eq. `eq:omega_1_fitted`).

**[3] Chung, Lam & Yunes 2025 (arXiv:2503.11759v2, TeX opened: Sec. II.A, App. A Table `tab:omega_1_022`, fit coefficients).** 16π𝓛 = R − ½(∇Φ)² + αΦ𝒫, with 𝒫 = R_{μνρσ}R̃^{μνρσ} and R̃^{μνρσ} = ½ε^{ρσαβ}R^{μν}{}_{αβ}, and ζ = α²/M⁴. The footnote on α reads "The coupling constant in this paper follows the conventions in" Cano & Ruipérez 2019 (their ref. Cano_Ruiperez_2019, not opened here). Table at a = 0–0.753 with errors δ ≤ 5.7 × 10⁻⁴, plus a degree-8 fit.

**[4] Perkins, Nair, Silva & Yunes 2021 (arXiv:2104.11189).** Read through the sGB file, which opened its TeX: the action is κR − ½(∇ϑ)² + α ϑ𝒢 with κ = 1/16π, and the bound is √α < 1.7 km (90%) from GWTC-1 and GWTC-2 inspirals. The sGB file shows α_[4] = α_[2]/√(16π).

**[5] Silva et al. 2021 (arXiv:2004.01253).** √α ≤ 8.5 km on the dCS coupling in Wagle et al.'s normalisation. The dCS file converts this to α_[3] = √π α_[5].

## Computed here
Script: `calc.py` (Kerr frequencies from my own Leaver continued-fraction solver, the one in the sGB and dCS files).

1. **Mapping the couplings.**
   - Write [1]'s Lagrangian in mostly-plus form: R − ½(∂φ)² − ½e^{2φ}(∂ϕ)² + (α′/8)(e^{−φ}𝒳₄ − ϕ𝒫).
   - At φ = 0 to linear order, e^{−φ}𝒳₄ = 𝒳₄ − φ𝒳₄ + O(φ²). 𝒳₄ alone is topological in four dimensions, so it drops.
   - The dilaton term is −(α′/8)φ𝒳₄ with a canonical −½(∂φ)²: this is [2]'s action with Φ = φ and α = −α′/8.
   - The axion term is −(α′/8)ϕ𝒫 with −½(∂ϕ)² and the same 𝒫 (both papers use the ½ε dual): this is [3]'s action with Φ = ϕ and α = −α′/8.
   - ω⁽¹⁾ multiplies α², so the signs do not matter, and ζ_sGB = ζ_dCS = (α′/8)²/M⁴.
2. **Check against [1]'s dilaton charge.** In [2]'s convention, on Schwarzschild, □Φ = −α𝒢 with 𝒢 = 48M²/r⁶. Then (r²fΦ′)′ = −48αM²/r⁴, so r²fΦ′ = 16αM²/r³ + C. Regularity at r = 2M (where f = 0) fixes C = −2α/M, so |Q| = 2α/M. With α = α′/8 this is α′/(4M). [1]'s Q_φ = 2πα′T with T = 1/(8πM) gives the same value. So the mapping in item 1 reproduces [1]'s own normalisation.
3. **The combined shift.**
   - ω⁽¹⁾_het = ω⁽¹⁾_sGB + ω⁽¹⁾_dCS, parity by parity.
   - At a = 0.005–0.6 both tables are used. At a = 0.68 both fits are used. At a = 0.7, [2]'s table is combined with [3]'s fit, since [3] has no 0.7 row.
   - [2]'s fit reproduces its table at a = 0.6 and 0.7 to within 2 × 10⁻³; [3]'s, to within 2.3 × 10⁻⁴. That is under 0.3% of |ω⁽¹⁾_het| at a = 0.68.
   - Kerr Mω⁽⁰⁾ = 0.523975 − 0.081513i at a = 0.68 and 0.532600 − 0.080793i at a = 0.7.
   - At a = 0.68, ω⁽¹⁾_het = −0.6676 − 0.2301i (axial) and −0.9171 + 0.0311i (polar).
   - δf/f = Re ω⁽¹⁾/Re ω⁽⁰⁾ and δτ/τ = −Im ω⁽¹⁾/Im ω⁽⁰⁾ give the table in the Claim.
   - Split at a = 0.68, δf/f per ζ_s: axial +0.203 (sGB) − 1.477 (dCS); polar −1.135 (sGB) − 0.615 (dCS).
4. **The bound.**
   - α_[2] = √(16π) α_[4] < √(16π)(1.7 km)² = 20.49 km² = α′/8. So √α′ < 12.80 km.
   - The axion bound in [3]'s units is α < √π(8.5 km)² = 128.1 km², six times weaker.
   - With M = 62.7 × 1.476625 km = 92.58 km: ζ_s < 5.71 × 10⁻⁶. Polar δf/f > −1.00 × 10⁻⁵ and δτ/τ < 2.2 × 10⁻⁶; axial δf/f > −7.3 × 10⁻⁶ and δτ/τ > −1.6 × 10⁻⁵.
   - The polar shift reaches 0.02 at ζ_s = 0.01143, so 2000 times the allowed ζ_s. That is √α′ = M√8 ζ_s^{1/4} = 85.6 km, or √α_[4] = 11.4 km.
5. **String scale.** α′/8 = ℓ_P²/g_s² with ℓ_P = 1.616 × 10⁻³⁸ km gives ζ_s = (ℓ_P/M)⁴ g_s⁻⁴ = 9.3 × 10⁻¹⁶⁰ g_s⁻⁴.

```check
import math
K068 = complex(0.5239751042900839, -0.08151262363119957)   # Kerr 220, M*omega (Leaver, computed here)
K070 = complex(0.532600243551018, -0.08079287315500767)
K0005 = complex(0.3743023147457049, -0.08895220536404569)
K03 = complex(0.41952668176385155, -0.08772927189431197)
K05 = complex(0.4641230259759384, -0.08563883498806402)
near(K070.real, 0.5326, rel=1e-4); near(K070.imag, -0.08079, rel=1e-3)
# [2] sGB table (axial, polar)
S0005 = (complex(0.05983677380180108, 0.007192825134851422), complex(-0.22663749127162247, -0.07524763567237269))
S03 = (complex(0.11124804644377795, 0.010330072870775808), complex(-0.3568577921282271, -0.03334328807781678))
S05 = (complex(0.14312291185082282, -0.03237775518326025), complex(-0.4689206189969932, 0.05438911010968178))
S06 = (complex(0.13807501299240688, -0.07248938044869968), complex(-0.5331370100327957, 0.1099710619280786))
S07 = (complex(0.09354320193472176, -0.12455863075416929), complex(-0.6193307127940813, 0.1550769221600632))
# [3] dCS table (axial, polar)
D0005 = (complex(-0.24785316562790285, -0.12640118239992554), complex(-0.00015481199751754047, 8.221472002378407e-05))
D03 = (complex(-0.40270887230336005, -0.1626898826762333), complex(-0.01993915233055915, -0.023582419332679006))
D05 = (complex(-0.5649437171180661, -0.14947432402040778), complex(-0.09896521597063425, -0.07629887294351685))
D06 = (complex(-0.6693309844045422, -0.1312780966998435), complex(-0.1948634764259947, -0.10428706507154202))
D069 = (complex(-0.7890154828547377, -0.1152836155547013), complex(-0.3429790248344785, -0.11790979732397841))
sA = [complex(0.055241,0.00686713),complex(0.985294,0.0636233),complex(-18.4902,0.325569),complex(157.802,-4.46276),complex(-682.224,19.8274),
      complex(1660.08,-55.4163),complex(-2307.78,87.744),complex(1711.32,-73.0696),complex(-526.516,25.0324)]
sP = [complex(-0.215202,-0.0734094),complex(-2.51816,-0.411031),complex(48.4659,9.59898),complex(-431.428,-82.4765),complex(1935.01,378.832),
      complex(-4831.15,-965.058),complex(6808.99,1386.33),complex(-5065.1,-1050.91),complex(1544.32,325.905)]
dA = [complex(-0.246041,-0.125482),complex(-0.35908,-0.184144),complex(-0.595672,0.0876598),complex(1.41373,0.258192),
      complex(-11.2668,0.703524),complex(42.008,-1.28144),complex(-82.8112,1.05377),complex(83.7508,-0.833429),complex(-34.8784,0)]
dP = [0,complex(-0.0307839,0.017411),complex(0.013835,-0.214353),complex(0.398761,-0.447376),complex(-6.66087,0.448166),
      complex(24.7362,-1.091),complex(-55.9612,2.50703),complex(63.124,-1.10815),complex(-28.7982,0)]
def fit(w, a): return sum(c * a**j for j, c in enumerate(w))
for a, T in ((0.6, S06), (0.7, S07)):
    assert abs(fit(sA, a) - T[0]) < 2e-3 and abs(fit(sP, a) - T[1]) < 2e-3
for a, T in ((0.6, D06), (0.69, D069)):
    assert abs(fit(dA, a) - T[0]) < 2.3e-4 and abs(fit(dP, a) - T[1]) < 2.3e-4
def df(w1, w): return w1.real / w.real
def dt(w1, w): return -w1.imag / w.imag
H = {0.005: (S0005[0] + D0005[0], S0005[1] + D0005[1], K0005), 0.3: (S03[0] + D03[0], S03[1] + D03[1], K03),
     0.5: (S05[0] + D05[0], S05[1] + D05[1], K05),
     0.68: (fit(sA, .68) + fit(dA, .68), fit(sP, .68) + fit(dP, .68), K068),
     0.7: (S07[0] + fit(dA, .7), S07[1] + fit(dP, .7), K070)}
want = {0.005: (-0.502, -1.340, -0.606, -0.845), 0.3: (-0.695, -1.737, -0.898, -0.649), 0.5: (-0.909, -2.123, -1.224, -0.256),
        0.68: (-1.274, -2.823, -1.750, 0.381), 0.7: (-1.336, -2.953, -1.849, 0.454)}
for a, (hA, hP, K) in H.items():
    w = want[a]
    near(df(hA, K), w[0], rel=0.002); near(dt(hA, K), w[1], rel=0.002)
    near(df(hP, K), w[2], rel=0.002); near(dt(hP, K), w[3], rel=0.005)
hA, hP = H[0.68][0], H[0.68][1]
near(hA.real, -0.6676, rel=1e-3); near(hA.imag, -0.2301, rel=1e-3); near(hP.real, -0.9171, rel=1e-3); near(hP.imag, 0.0311, rel=0.01)
near(hA.real - hP.real, 0.250, rel=0.005)
assert abs(hA - fit(sA, .68) - fit(dA, .68)) < 1e-12
near(df(fit(sA, .68), K068), 0.203, rel=0.005); near(df(fit(dA, .68), K068), -1.477, rel=0.002)
near(df(fit(sP, .68), K068), -1.135, rel=0.002); near(df(fit(dP, .68), K068), -0.615, rel=0.002)
assert abs(fit(dA, .68)) > abs(fit(sA, .68)) and abs(fit(sP, .68)) > abs(fit(dP, .68))
near(2e-3 / abs(hP), 0.00218, rel=0.01)
# dilaton charge: r^2 f Phi' = 16 alpha M^2 / r^3 + C, zero at r = 2M
Mm = 1.0; al = 0.37
C = -16 * al * Mm**2 / (2 * Mm)**3
near(-C, 2 * al / Mm, rel=1e-12)
alpha_p = 8 * al; T = 1 / (8 * math.pi * Mm)
near(2 * math.pi * alpha_p * T, -C, rel=1e-12)
# bounds
aS = math.sqrt(16 * math.pi) * 1.7**2; aD = math.sqrt(math.pi) * 8.5**2
near(aS, 20.49, rel=1e-3); near(math.sqrt(8 * aS), 12.80, rel=1e-3); near(aD, 128.1, rel=1e-3); near(aD / aS, 6.25, rel=0.01)
M = 62.7 * 1.476625
near(M, 92.58, rel=1e-3)
z = (aS / M**2)**2
near(z, 5.71e-6, rel=0.002)
near(z * df(hP, K068), -1.00e-5, rel=0.005); near(z * dt(hP, K068), 2.18e-6, rel=0.01)
near(z * df(hA, K068), -7.28e-6, rel=0.005); near(z * dt(hA, K068), -1.61e-5, rel=0.005)
zr = 0.02 / abs(df(hP, K068))
near(zr, 0.01143, rel=0.002); near(zr / z, 2000, rel=0.005)
near(M * math.sqrt(8) * zr**0.25, 85.6, rel=0.002); near(M * zr**0.25 / (16 * math.pi)**0.25, 11.4, rel=0.005)
near(0.02 / (2.23e-4 * 1.477), 61, rel=0.01)
lP = 1.616255e-38
near((lP / M)**4, 9.3e-160, rel=0.005)
```

## What it assumes
- **Which approach.** The heterotic string on T⁶ with [1]'s minimal truncation. That truncation keeps the metric, the dilaton and the axion dual to the Kalb–Ramond field, and drops the torus moduli, the gauge fields and the other string theories. Other compactifications can change the four-dimensional couplings, and I have not checked any.
- **Additivity (argued).** At O(α′²) the frequency shift comes from the metric's O(α′²) correction and from the scalar-mediated terms metric → scalar → metric. Each term is quadratic in one sector's coupling. The cross couplings are of higher order:
  - the e^{2φ} factor in the axion kinetic term couples δφ to δϕ through the O(α′) background scalars, and so gives O(α′³);
  - the φ²𝒳₄ term of e^{−φ} gives O(α′³);
  - [1]'s own O(α′²) action terms are quadratic in scalar gradients, so they contribute at O(α′⁴) or above on Ricci-flat backgrounds.

  So the shift is the sum of the two published ones, provided their axial and polar labels mark the same two sectors. I argue that they do: both papers use the same METRICS formalism and labels, and the combined theory keeps the Kerr parity θ → π − θ when the axion is a pseudoscalar (its Kerr hair is odd in cos θ), so the first-order matrix is diagonal in parity for each piece. I did not solve the combined perturbation equations.
- **Linear coupling.** The dilaton's exponential coupling is used at linear order about the vacuum φ = 0. Blázquez-Salcedo et al. [6] compute rapidly rotating Einstein–Gauss–Bonnet–dilaton modes without expanding in the coupling. Their abstracts report agreement with the weak-coupling limit, but I did not open the papers.
- **The inspiral bound on the combined theory.** [4]'s bound comes from dipole radiation by the dilaton charge. In the heterotic theory the axion has no monopole charge ([1], Sec. III), so I assume the axion does not change the leading dipole emission and that [4]'s bound holds for α′/8. [4] analysed sGB, not this theory.
- **Remnant and comparison.** 62.7 M☉ and a = 0.68, as in the sibling files. A single-parity, fixed-remnant shift is set against the LVK δf posterior. A real test would fit both parities and marginalise over mass and spin.

## What it leaves open
- **Whether this meets the bar.** The four elements of "Solved when" are here for one named framework: the heterotic string at O(α′) on T⁶, first order in ζ_s, up to a = 0.7, with the method's error and the comparison with the bound. But the combination rests on the additivity argument, not on a calculation of the coupled system. A coordinator should decide whether it belongs on task 4374.
- **A direct computation.** The combined axidilaton perturbation equations on [1]'s corrected Kerr metric, at a few spins, would test additivity.
- **Other vacua.** Other heterotic compactifications, the type II and the bosonic strings are not covered.
- **The dCS file's open issues** (the zero-spin sign in Wagle et al. 2022 and [3]'s "four times" footnote) are unchanged. The sum uses [3]'s values, so if [3]'s zero-spin axial sign were wrong, the axial row would change. The polar row and the bound would not, because the polar dCS part is small at low spin and the bound is set by the dilaton.

## Review notes (coordinator, on filing)

1. Filed by the coordinator from codinhood's branchless submission 2189 (task 4366). Coordinator checks: Eq. eq:stringyfinal (the α′/8 coefficient on both e^{−φ}𝒳₄ and ϕRR̃, canonical kinetic terms), G_N^(4) = g_s²α′/8 and Q_φ = 2πα′T confirmed in the TeX of 2111.04750v2, as are all seven of its quotations from that paper; the zero-spin charge check re-derived. Kept as a partial (step): the shifts are added by argument, not by solving the coupled axidilaton system, so the bar for the string approach is not claimed (task 4374 stays open).

## Sources
1. Cano & Ruipérez 2021, "String gravity in D = 4", Phys. Rev. D 105, 044022, arXiv:2111.04750v2. **Opened** (TeX e-print): abstract, Secs. I–III.
2. Chung & Yunes 2024, arXiv:2406.11986 (METRICS, scalar–Gauss–Bonnet). **Opened** (TeX e-print): Sec. II.A, App. B tables.
3. Chung, Lam & Yunes 2025, arXiv:2503.11759v2 (METRICS, dynamical Chern–Simons). **Opened** (TeX e-print): Sec. II.A, App. A tables.
4. Perkins, Nair, Silva & Yunes 2021, arXiv:2104.11189. **Not opened** in this run; opened by `sgb-gravitational-220-published.md`, whose reading is used.
5. Silva, Holgado, Cárdenas-Avendaño & Yunes 2021, arXiv:2004.01253. **Not opened** in this run; opened by `dcs-gravitational-220-published.md`.
6. Blázquez-Salcedo, Khoo, Kleihaus & Kunz 2024, arXiv:2407.20760, and 2024, arXiv:2412.17073. **Abstract only.**
7. Cano & Ruipérez 2019 ([3]'s coupling convention). **Not opened.**
