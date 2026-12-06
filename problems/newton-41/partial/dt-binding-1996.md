# Literature check: the 1996 binding-energy measurement in Euclidean dynamical triangulation, and why it has no window for the quantum term

- kind: literature
- status: speculative
- by: jaearl

## Claim

De Bakker & Smit 1996 [1] is, as far as the sources opened for this problem go, the first measurement of gravitational attraction in dynamical triangulation: two scalar test particles on Euclidean triangulations of 32,000 four-simplices form a bound state with positive binding energy. Opened in full, it says three things that bear on this problem. (a) It did not measure a potential at fixed distance, and says why. (b) Its binding energies do not follow the Newtonian m⁵ law; the check block shows that the Newton constant implied by each row of its tables varies by a factor of about 180. (c) Taking the paper's one estimate, a Planck length of about 7 lattice units from the lightest mass, the quantum term 41/(10π) G/r² would be 15% of the leading term at the largest distance the lattice has (21 units) and larger than the leading term below 8 units. So on that lattice there is no distance at which the leading term is established and the quantum term is a small correction to it. The paper states the same obstacle in its own words: the scales do not separate.

## The work

**What was measured (from [1]; shown there).**

- Setting: Euclidean dynamical triangulation with the topology of the four-sphere, 32,000 simplices, at two couplings near the transition (κ₂ = 1.255 and 1.259), where the volume profile is like that of a four-sphere [1, sections on dynamical triangulation and on spacetimes near the transition]. The matter is a scalar field that does not act back on the geometry (the quenched approximation) [1, abstract; section on binding in the continuum].
- Why not a potential: a potential at fixed separation was pursued in Regge calculus, but here it is hard "because it is difficult in a fluctuating spacetime to keep two heavy test masses at a fixed distance" [1, introduction]. The paper measures instead the one-particle propagator G(r) and the two-particle propagator G⁽²⁾(r), and defines the binding energy from the ratio G⁽²⁾/G² at large distance [1, section on binding in dynamical triangulation].
- Result: a positive binding energy at both couplings and four bare masses, "thereby showing that the model can represent gravitational attraction" [1, abstract]. Renormalised masses 0.14 to 1.21 and binding energies 0.019 to 0.078 in lattice units are in two tables [1, section on binding in dynamical triangulation]; the values used below are copied from them.
- The Newtonian law is not seen: the paper would like to use the hydrogen-like formula E_b = G²m⁵/4, and reports that its figures show no sign of the m⁵ behaviour; the lowest binding energy belongs to the highest mass [1, section on binding; discussion].
- One estimate of G: under what the paper calls "the bold assumption that the nonrelativistic formula" applies to the lightest mass, the Planck length √G is 7.1 and 7.4 lattice units at the two couplings [1, discussion].
- The obstacle, in the paper's words: "The size of our universe is only three times the Planck length." [1, discussion]. The largest usable distance is r_m ≈ 21 [1, section on binding; discussion].

```check
import math
# tables of [1]: renormalised mass m and binding energy E_b at kappa_2 = 1.255 and 1.259
m255 = {0.0316: 0.14, 0.1: 0.29, 0.316: 0.60, 1: 1.21}
E255 = {0.0316: 0.035, 0.1: 0.064, 0.316: 0.078, 1: 0.054}
m259 = {0.0316: 0.12, 0.1: 0.27, 0.316: 0.58, 1: 1.20}
E259 = {0.0316: 0.019, 0.1: 0.038, 0.316: 0.053, 1: 0.045}
G = lambda E, m: math.sqrt(4 * E / m**5)               # from E_b = G^2 m^5 / 4
# the paper's Planck lengths from the lightest mass
near(math.sqrt(G(E255[0.0316], m255[0.0316])), 7.1, rel=0.01)
near(math.sqrt(G(E259[0.0316], m259[0.0316])), 7.4, rel=0.01)
# the same formula row by row: G is not one number
Gs = [G(E255[k], m255[k]) for k in (0.0316, 0.1, 0.316, 1)]
near(Gs[0], 51.0, rel=0.01); near(Gs[1], 11.2, rel=0.01); near(Gs[2], 2.00, rel=0.01); near(Gs[3], 0.289, rel=0.01)
near(Gs[0] / Gs[3], 177, rel=0.02)
# the lightest mass is not weakly bound: G m^2 is about 1
near(Gs[0] * 0.14**2, 1.0, rel=0.01)
# the quantum term relative to the leading one: (41/(10 pi)) G / r^2, with G = 51
c41 = 41 / (10 * math.pi)
near(c41, 1.305, rel=0.001)
near(c41 * 51.0 / 21**2, 0.151, rel=0.01)              # at the largest distance, r_m = 21
near(math.sqrt(c41 * 51.0), 8.16, rel=0.01)            # below this r the term exceeds the leading one
near(math.sqrt(c41 * 51.0 / 0.10), 25.8, rel=0.01)     # r needed for the term to be 10%: beyond r_m
assert math.sqrt(c41 * 51.0 / 0.10) > 21
near(21 / 7.1, 3.0, rel=0.02)                          # three Planck lengths across
# distance in Planck lengths at which the term is a fraction eps of the leading one
near(math.sqrt(c41 / 0.1), 3.6, rel=0.01); near(math.sqrt(c41 / 0.01), 11.4, rel=0.01)
```

**What the check block shows (computed, mine).** Applying the paper's formula to every row gives G = 51, 11, 2.0 and 0.29 at κ₂ = 1.255: no single Newton constant describes the data, as the paper says without giving these numbers. For the lightest mass G m² is about 1, so even that row is not in the weak-binding regime the formula assumes; the paper notes that G m² = 2 must count as large. With G = 51 the quantum term of the constraint entry would be 15% of the Newtonian term at r = 21 and equal to it at r = 8.2; a distance where it is a 10% correction, 26 units, is outside the lattice.

**What follows for this problem (argued).** The "Solved when" bar needs the leading 1/r term and then the coefficient of the G/r² correction. [1] shows attraction but neither. The size it would take follows from the same arithmetic: for the quantum term to be a correction of relative size ε at the shortest distance used, that distance must be at least √(1.305/ε) Planck lengths, about 3.6 for ε = 0.1 and 11.4 for ε = 0.01, and the lattice must extend well beyond it. [1] has three Planck lengths in total. The paper expects the ratio of Planck length to lattice size to fall only slowly as lattices grow, possibly logarithmically [1, discussion].

## What it assumes

- The table values of [1] as printed; errors on the masses are not given there, and the paper warns that the fifth power magnifies them.
- That √G ≈ 7 is meaningful at all. It rests on the formula the rest of the data do not obey, so the 15% figure is an order of magnitude, not a measurement.
- The continuum one-loop form of the correction applies at distances of a few Planck lengths on a four-sphere-like lattice; it does not have to.

## What it leaves open

- The later measurement of the same kind (Dai et al. 2021, arXiv:2102.04492, cited in `proposals/cdt-newton-binding/`), which reports a Newton constant with an error. I did not reopen it; the comparison of the two is not made here.
- Whether the binding-energy method can ever reach the G/r² term: it gives one number per mass, not a function of distance, so the distance dependence would have to come from the mass dependence of E_b beyond m⁵. No source opened here works that out.
- The effect of the quenched approximation on the correction: the scalar's loop is absent by construction, which matches the constraint entry's gravitons-only convention, but [1] does not discuss it in those terms.

## Sources

1. de Bakker & Smit 1996, "Gravitational binding in 4D dynamical triangulation", arXiv:hep-lat/9604023 (the journal reference was not checked). **Opened** (TeX source, all sections; figures not read, captions only).
2. `constraints/newton-quantum-correction.md` (the coefficient 41/(10π)).
