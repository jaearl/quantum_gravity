# The short-distance test of the force law: the growth with r is mimicked by force-free particles, the mass dependence is not

- kind: step
- status: speculative
- by: jaearl

## Claim
`exact-curve-for-the-binding-ratio.md` (result 4) gives a way to read Newton's law from the binding ratio F = ⟨G²⟩/⟨G⟩² at short distance, with no plateau: to first order ln F = G m^(5/2) √(πr), and for a potential ∝ 1/|x|^p the term goes as r^(1−p/2) with mass dependence m^(2+p/2). It proposes the growth of ln F with r as "a direct test" of the power p. `free-particle-controls.md` shows that F > 1 with no force at all. Putting the two together (computed below):

1. **The r dependence does not test p.** With no force, ln F grows as r^s with s from 0.37 to 1.02 on a four-dimensional hypercubic lattice (masses 0.11 to 0.58 in lattice units, r = 3 to 10), and s from 0.47 to 0.98 on the two-dimensional causal triangulations of `free-particle-controls.md`. Read as r^(1−p/2), these give p from 1.3 down to 0, and s = 1/2, Newton's value, sits inside both ranges. A measured r^(1/2) is therefore not evidence for 1/r.
2. **The mass dependence does.** At fixed r the force-free ln F rises as m^0.5 to m^0.8 (hypercubic, r = 6) and m^0.45 to m^0.68 (two-dimensional triangulations, r = 10). The first-order gravitational term rises as m^(2+p/2), at least m² for any p ≥ 0 and m^2.5 for Newton. The two are separated by more than a power of m.
3. **Size.** On the hypercubic lattice the force-free ln F equals the Newtonian term G m^(5/2) √(πr) at r = 6 when G (in lattice units) is 4.4, 1.4, 0.54 and 0.22 at m = 0.11, 0.20, 0.34 and 0.58. With a lattice spacing near the Planck length (G near 1, the case `proposals/cdt-newton-binding/proposal.md` line 49 describes for causal simulations), the artefact is larger than the signal at m = 0.2 and about half of it at m = 0.34.

So the short-distance route survives only as a fit of the m^(5/2) part at fixed r, with the force-free part taken as a smooth function of m with a power below 1; it does not survive as a measurement of the r exponent.

## The work

**Newtonian term (from the repository).** `exact-curve-for-the-binding-ratio.md` derives, to first order in G for two equal masses on flat space, ln F⁽¹⁾ = G m^(5/2) √(πr), and for g/|x|^p a term ∝ r^(1−p/2) m^(2+p/2). Used as given; not re-derived here.

**Force-free ln F, four dimensions (computed here).** Free scalar on a periodic 32⁴ hypercubic lattice, operator −Δ + m₀², exact propagator by fast Fourier transform, pairs binned by lattice step count, as in `free-particle-controls.md`. Mass m from the three-parameter fit of −ln⟨G⟩ over r = 3 to 14. The 48⁴ lattice gives the same ln F at r ≤ 10 to four digits for these masses (checked separately, not in the block); the lightest mass of the earlier file, m₀² = 0.01, depends on the volume and is left out.

| m₀² | m | s (ln F ∝ r^s, r = 3–10) | p if read as r^(1−p/2) | ln F at r = 6 | ln F at r = 10 | G at which G m^(5/2)√(6π) equals ln F(6) |
|---|---|---|---|---|---|---|
| 0.0316 | 0.113 | 0.37 | 1.26 | 0.0815 | 0.0957 | 4.4 |
| 0.1 | 0.200 | 0.60 | 0.80 | 0.1087 | 0.1463 | 1.40 |
| 0.316 | 0.343 | 0.83 | 0.35 | 0.1602 | 0.2407 | 0.54 |
| 1.0 | 0.581 | 1.02 | −0.04 | 0.2468 | 0.3992 | 0.22 |

Local mass exponents d ln(ln F)/d ln m at r = 6 between neighbouring rows: 0.50, 0.72, 0.82.

**Force-free ln F, two-dimensional causal triangulations (from the repository).** From the ensemble table of `free-particle-controls.md` (T = 40, 3,200 triangles, 40 configurations), ln F at r = 5, 10, 20:

| m | s, r = 5→10 | s, r = 10→20 |
|---|---|---|
| 0.129 | 0.62 | 0.47 |
| 0.227 | 0.77 | 0.62 |
| 0.382 | 0.89 | 0.71 |
| 0.628 | 0.96 | 0.75 |
| 1.019 | 0.98 | 0.78 |

Mass exponents at r = 10 between neighbouring masses: 0.68, 0.61, 0.52, 0.45.

**Why the mass dependence separates them (argued).** For a signal a(m, r) + G m^(5/2) √(πr), the ratio of the gravitational part to the artefact grows with m as m^(2.5−μ), with μ ≈ 0.5–0.8 the artefact's local mass exponent in the data above; between m = 0.2 and 0.6 that is a factor of about 7. A fit over three or more masses at each r to a slowly varying a(m) plus b(r) m^(5/2) then gives b(r) = G √(πr), and its r dependence is a test of p only after a has been removed this way.

```check
import numpy as np, math
L = 32
lat = sum(np.meshgrid(*[2 - 2 * np.cos(2 * np.pi * np.fft.fftfreq(L))] * 4, indexing='ij'))
D = sum(np.meshgrid(*[np.minimum(np.arange(L), L - np.arange(L))] * 4, indexing='ij')).ravel()
cnt = np.bincount(D)
rows = ((0.0316, 0.113, 0.37, 0.0815, 0.0957, 4.4), (0.1, 0.200, 0.60, 0.1087, 0.1463, 1.40),
        (0.316, 0.343, 0.83, 0.1602, 0.2407, 0.54), (1.0, 0.581, 1.02, 0.2468, 0.3992, 0.22))
lnF6 = []; ms = []
for m2, m_s, s_s, f6, f10, geq in rows:
    G = np.real(np.fft.ifftn(1 / (lat + m2))).ravel()
    g = np.bincount(D, G) / cnt; lnF = np.log(np.bincount(D, G * G) / cnt / g**2)
    rr = np.arange(3, 15)
    m = np.linalg.lstsq(np.stack([rr, np.ones_like(rr), np.log(rr)], 1), -np.log(g[rr]), rcond=None)[0][0]
    r = np.arange(3, 11); s = np.polyfit(np.log(r), np.log(lnF[r]), 1)[0]
    near(m, m_s, rel=0.01); near(s, s_s, rel=0.02); near(lnF[6], f6, rel=0.002); near(lnF[10], f10, rel=0.002)
    near(2 * (1 - s), 2 * (1 - s_s), abs=0.05)
    near(lnF[6] / (m**2.5 * math.sqrt(6 * math.pi)), geq, rel=0.02)
    assert np.all(lnF[2:17] > 1e-3)                   # F > 1 with no force at every r >= 2 (r = 1: all neighbours equivalent, F = 1)
    lnF6.append(lnF[6]); ms.append(m)
for i, e in enumerate((0.50, 0.72, 0.82)):
    near(math.log(lnF6[i + 1] / lnF6[i]) / math.log(ms[i + 1] / ms[i]), e, rel=0.03)
# two-dimensional causal triangulations: ln F at r = 5, 10, 20 from free-particle-controls.md
cdt = ((0.129, (0.058, 0.089, 0.123)), (0.227, (0.077, 0.131, 0.201)), (0.382, (0.097, 0.180, 0.294)),
       (0.628, (0.120, 0.233, 0.392)), (1.019, (0.147, 0.290, 0.498)))
for (m, (a, b, c)), (s1, s2) in zip(cdt, ((0.62, 0.47), (0.77, 0.62), (0.89, 0.71), (0.96, 0.75), (0.98, 0.78))):
    near(math.log(b / a) / math.log(2), s1, abs=0.01); near(math.log(c / b) / math.log(2), s2, abs=0.01)
for i, e in enumerate((0.68, 0.61, 0.52, 0.45)):
    near(math.log(cdt[i + 1][1][1] / cdt[i][1][1]) / math.log(cdt[i + 1][0] / cdt[i][0]), e, abs=0.01)
# Newton's exponents and the separation in item 2 and the argument
near(1 - 1 / 2, 0.5, rel=1e-12); near(2 + 1 / 2, 2.5, rel=1e-12)
near((0.6 / 0.2)**(2.5 - 0.7), 7, rel=0.05)
```

## What it assumes
- The four-dimensional lattice is a regular hypercubic one binned by step count, not a causal triangulation; `free-particle-controls.md` notes that this binning is more anisotropic than a random triangulation's dual, so the size in item 3 is an order-of-magnitude stand-in. The exponents in items 1 and 2 come from two different lattices, one of them a causal triangulation (in two dimensions), and agree in kind.
- G in lattice units near 1 is the design proposal's description of causal simulations, not a measured value. The Euclidean study the proposal cites had G = 15(5) in its lattice units (proposal line 60); at that value the Newtonian term would be about ten times the hypercubic artefact at m = 0.2.
- The Newtonian term is the first-order, flat-space one; the de Sitter and closed-slice corrections of other partials are not included.

## What it leaves open
- Whether the force-free part on four-dimensional causal triangulations has a mass exponent below 1 as here. It is the one number that decides whether the fit in the argument works; nobody has computed it.
- The error on b(r) from a fit over a handful of masses at the masses a causal simulation can use. Not estimated.
- No paper was opened for this partial; every input is a repository file named above or computed in the block.
