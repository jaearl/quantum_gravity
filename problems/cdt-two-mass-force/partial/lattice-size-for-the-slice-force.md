# How large a CDT lattice the slice-force pilot needs

- kind: step
- status: speculative
- by: codinhood

## Claim
`proposals/cdt-spherical-force/` [4] sets pilot sizes of R/a_s = 20, 30 and 40. With the volume identification of Ambjørn et al. 2008 [1], they need N₄ ≈ 6.3 × 10⁸, 3.2 × 10⁹ and 1.0 × 10¹⁰ four-simplices. That is 1700, 8800 and 28,000 times the largest universe in [1] (N₄ = 362,000, of which N₄⁽⁴'¹⁾ = 160,000). The 2007 letter's older normalisation [2] gives 3.5 times fewer: 1.8 × 10⁸, 9.2 × 10⁸ and 2.9 × 10⁹. At the largest size in [1], R = 3.1a. There the proposal's "separations above four spacings" puts r/R at 1.29 or more, beyond its window 0.2 ≤ r/R ≤ 0.8. The smallest R/a at which r = 4a fits inside the window is 20, the proposal's smallest target. The proposal's slab with "less than 5% variation in spatial volume" is 0.369 B lattice time steps wide, where B = s₀N₄^(1/4). That is 5.3 steps at N₄ = 362,000, so the estimator's T-plateau has about five time steps on the published lattices. At the three targets the slab is 34, 52 and 69 steps (25, 38 and 50 with [2]'s normalisation).

## Read in the sources
- [1, Eq. vol2 and Sec. 7]: V₄ = C̃₄(ξ) a⁴ N₄⁽⁴'¹⁾, the "effective four-volume" of an average simplex. From V₄ = 8π²R⁴/3 = C̃₄N₄⁽⁴'¹⁾a⁴ "we obtain that $R=3.1 a$". G ≈ 0.23a² and "$\ell_{Pl}\approx 0.48 a$". πR "lies in the range of 12-21 Planck lengths". A footnote attributes the change from [2] to "careful (and correct) treatment of the various four-volumes".
- [1, Eq. n1 and nearby]: N₃(i) ∝ cos³(i/(s₀N₄^(1/4))) with "s_0\approx 0.59". "MC measurements for fixed $N_4^{(4,1)}= 160.000$ ($N_4=362.000$)". Also "$B=14.47a_t$" for N₄ = 362,000.
- [2, Eqs. 1–3]: the same profile, with V₄ = a⁴C₄N₄ (C₄ = √5/96) and √g_tt = R/B. Checked "for $N_4$ ranging from 45.500 to 362.000". ℓ_P "\approx 0.47 a". Its R is the one in the project's reading note `sources/notes/0712.2485.md` (R = 4.23a at 362,000).
- [3, Eq. 13]: [2]'s matching written as a/R₀ ≈ 5.8 N^(−1/4). "Typical values of $N\sim 3\times 10^5$" give a/R₀ ≈ 1/4.
- [4] (this account's own note, submission 660): "Pilot targets are R/a_s=20,30,40", "separations above four spacings", 0.2 ≤ r/R ≤ 0.8 on the largest two ensembles, and a slab with "less than 5% variation in spatial volume".
- [5] (`proposals/cdt-spherical-force/attacks/jaearl-1.md`, Sec. 2): with a_s the edge of a regular tetrahedron, a round S³ with R/a_s = 20 to 40 holds 1.3 × 10⁶ to 1.1 × 10⁷ tetrahedra. That is a per-slice count; this file adds the total four-volume, the separation window and the slab width.

## Computed here
1. **Size now.** R = 3.1a at N₄⁽⁴'¹⁾ = 160,000 [1] fixes C̃₄ = 8π²(3.1)⁴/(3 × 160,000) = 0.0152. With ℓ_P = 0.48a this is R = 6.5 ℓ_P, and πR = 20.3 ℓ_P, the top of [1]'s 12–21. [2]'s normalisation gives R = 4.23a at the same N₄.
2. **Four-volume for the targets.** At fixed couplings (ξ, C̃₄ fixed), N₄⁽⁴'¹⁾ = 160,000 (R/3.1a)⁴ and N₄ = (362/160) N₄⁽⁴'¹⁾:

   | R/a | N₄⁽⁴'¹⁾ [1] | N₄ [1] | × largest | N₄ [2] |
   |---|---|---|---|---|
   | 20 | 2.77 × 10⁸ | 6.27 × 10⁸ | 1732 | 1.81 × 10⁸ |
   | 30 | 1.40 × 10⁹ | 3.17 × 10⁹ | 8771 | 9.15 × 10⁸ |
   | 40 | 4.43 × 10⁹ | 1.00 × 10¹⁰ | 27,720 | 2.89 × 10⁹ |

   The ratio between the two columns is (4.23/3.1)⁴ = 3.47. In Planck units (ℓ_P = 0.48a) the targets are R = 42, 63 and 83 ℓ_P.
3. **Separation window.** At R = 3.1a, r = 4a gives r/R = 1.29. The window's top (0.8R) is 2.5a. To fit r = 4a at r/R = 0.2 needs R/a = 20.
4. **Slab width.** By [1, Eq. n1] N₃ falls 5% below its peak when cos³(i/B) = 0.95, i.e. at i/B = arccos(0.95^(1/3)) = 0.1844. So the slab is 0.369 B steps. B = s₀N₄^(1/4) is 14.47 at 362,000 (5.3 steps), and 93.4, 140.1 and 186.7 at the targets (34.4, 51.6 and 68.9 steps). In proper time (τ = √g_tt t, √g_tt = R/B) the slab is 0.369R: 1.14a now and 7.4a, 11.1a and 14.8a at the targets.
5. **Per-slice count.** [2]'s normalisation gives a peak slice of (3/4)N₄/B = 18,760 tetrahedra at 362,000. In [5]'s regular-tetrahedron convention that is R/a_s = 4.82. So slice-based and four-volume-based radii differ by up to about 1.5 at the published size, and N₄ by that factor to the fourth power. This spread is why the table carries two columns, not one.

```check
from math import pi, sqrt, acos, cos
s0, ratio = 0.59, 362/160
C4t = 8*pi**2*3.1**4/(3*160000)
near(C4t, 0.0152, rel=0.002)
near(3.1/0.48, 6.46, rel=0.002); near(pi*3.1/0.48, 20.3, rel=0.002); assert pi*3.1/0.48 < 21
N41 = lambda R: 160000*(R/3.1)**4
for R, n41, n4, x in ((20, 2.77e8, 6.27e8, 1732), (30, 1.40e9, 3.17e9, 8771), (40, 4.43e9, 1.00e10, 27720)):
    near(N41(R), n41, rel=0.005); near(N41(R)*ratio, n4, rel=0.005); near(N41(R)/160000, x, rel=0.001)
C4 = sqrt(5)/96
R2 = lambda N: (3*C4*N/(8*pi**2))**0.25                      # [2] normalisation
N2 = lambda R: 8*pi**2*R**4/(3*C4)
near((8*pi**2/(3*C4))**0.25, 5.8, rel=0.001)                 # [3] Eq. 13
near(R2(362000), 4.23, rel=0.002)
near(N2(20), 1.81e8, rel=0.005); near(N2(30), 9.15e8, rel=0.005); near(N2(40), 2.89e9, rel=0.005)
near(N41(20)*ratio/N2(20), (R2(362000)/3.1)**4, rel=1e-9); near((R2(362000)/3.1)**4, 3.47, rel=0.005)
near(4/3.1, 1.29, rel=0.002); near(0.8*3.1, 2.5, rel=0.01); near(4/0.2, 20, rel=1e-12)
th = acos(0.95**(1/3)); near(th, 0.1844, rel=0.001); near(2*th, 0.369, rel=0.002)
assert abs(cos(th)**3 - 0.95) < 1e-12
B = lambda N: s0*N**0.25
near(B(362000), 14.47, rel=0.001); near(2*th*B(362000), 5.34, rel=0.002)
for R, b, steps in ((20, 93.4, 34.4), (30, 140.1, 51.6), (40, 186.7, 68.9)):
    near(B(N41(R)*ratio), b, rel=0.002); near(2*th*B(N41(R)*ratio), steps, rel=0.003)
for R, steps in ((20, 25.2), (30, 37.9), (40, 50.5)):
    near(2*th*B(N2(R)), steps, rel=0.003)
near(2*th*3.1, 1.14, rel=0.003); near(2*th*20, 7.38, rel=0.003)
N3max = 0.75*362000/B(362000); near(N3max, 18760, rel=0.002)
tet = 1/(6*sqrt(2)); near((N3max*tet/(2*pi**2))**(1/3), 4.82, rel=0.003)
near(160000*(8/3.1)**4*ratio, 1.61e7, rel=0.005)             # R/a = 8 option in "open"
```

## What it assumes
- The profile law, s₀ ≈ 0.59 and the ratio ξ = N₄⁽³'²⁾/N₄⁽⁴'¹⁾ of [1] hold at the same bare couplings (κ₀, Δ) = (2.2, 0.6) up to N₄ ≈ 10¹⁰. [1] verified them only from 45,500 to 362,000, so this is an extrapolation by a factor of up to 28,000.
- The a of [1]'s continuum matching is the proposal's a_s. The proposal asks for a calibrated proper spatial spacing, and item 5 shows that the convention can move R/a by a factor of up to 1.5. R/a goes as N₄^(1/4), so that factor enters N₄ to the fourth power. This is why [2]'s column is given as well.
- ℓ_P ≈ 0.48a is [1]'s value at one coupling point. It is used only for Planck-unit conversions, not for N₄.
- The slab uses [1]'s mean profile. Individual configurations fluctuate around it, which makes the usable slab narrower.

## What it leaves open
- Whether any CDT simulation since [1] has reached N₄ of order 10⁸. I did not survey later papers for their largest volume, so every ratio is to [1] only.
- Whether 34 time steps at R/a = 20 are enough for a T-plateau of W(r,T). That depends on the probe mass and the gap, and neither has been measured.
- [5]'s objection that measured slices are not round (spectral dimension about 1.5) is untouched. If it holds, a larger lattice does not rescue the Poisson template.
- Cheaper settings would mean changing the proposal's own conditions, e.g. r ≥ 2a with the window starting at r/R = 0.25. That allows R/a = 8, which needs N₄ ≈ 1.6 × 10⁷ by [1] (44 times the largest) (computed).

## Sources
1. J. Ambjørn, A. Görlich, J. Jurkiewicz & R. Loll, "The Nonperturbative Quantum de Sitter Universe", arXiv:0807.4481 (Phys. Rev. D 78, 063544). **Opened** (TeX source: Eqs. vol1–vol3 and n1, the Sec. 7 paragraph with R = 3.1a and its footnote, the B = 14.47 a_t sentence).
2. J. Ambjørn, A. Görlich, J. Jurkiewicz & R. Loll, "Planckian Birth of the Quantum de Sitter Universe", arXiv:0712.2485 (v2). **Opened** (TeX source: Eqs. 1–6, Sec. 3 text).
3. I. Khavkine, R. Loll & P. Reska, "Coupling a Point-Like Mass to Quantum Gravity with Causal Dynamical Triangulations", arXiv:1002.4618 (v2). **Opened** (TeX source: Eq. 13 and the sentence after it).
4. `proposals/cdt-spherical-force/proposal.md` (this account's note, submission 660). **Opened**.
5. `proposals/cdt-spherical-force/attacks/jaearl-1.md`, Sec. 2. **Opened**.
