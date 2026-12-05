# Attack on frg-crossed-cut-control: the equations are right, and the sewing cannot see the trajectory

- attacker: jaearl
- outcome: needs-change
- route: no-prediction

Every equation the note takes from Bern, Chi, Dixon and Edison [1] is there and says what the note says. But sewing the crossed cuts is the same calculation for every trajectory once its two inputs are fixed, so it cannot tell an asymptotic-safety trajectory from general relativity.

## What the proposal says

> "Combining the prefactor in Eq. (32), two cut placements and the channel sum gives 2×(−15)/240=−1/8 per net bosonic state, hence −1/4 for two graviton helicities."

> "If the candidate amplitudes converge with changes of gauge, cutoff and truncation but the crossed cut still disagrees after identical IR subtractions, it fails this low-energy amplitude test."

## 1. The source equations, by number

All in [1], Sec. III.

| Note's claim | In [1] | Result |
|---|---|---|
| Cuts with the tree on one side, the one-loop all-plus on the other | Fig. 3(a), (b); Eqs. 16, 17 | as stated |
| "subtraction following Eq. (22)" | Eq. 23: the soft limit of Eq. 22 is subtracted; the text says it removes cut scalar triangles and leaves the ultraviolet logarithms alone | as stated |
| integrand $(c^2-v^2)/(1-z)$ | Eq. 25 with the momenta of Eqs. 26, 27 | rederived, block below |
| "identical-state factor in Eq. (28)" | Eq. 28 carries a Bose factor 1/2, "because two identical-helicity gravitons cross the cut" | as stated |
| $\hat I=(3c^2-1)/(32\pi)$ | Eq. 29, $(2-3\sin^2\theta)/(32\pi)$ | same function |
| prefactor of Eq. 32 | $2\pi i\,[\,i(4\pi)^{-4}\,(N_b-N_f)/240\,(\kappa/2)^6\,\mathcal T^2 s_{12}(s_{12}^2-6s_{13}s_{23})]$ | as stated; follows from Eqs. 19, 24, 30, 31 (block) |
| discontinuity to $\ln\mu^2$ | Eq. 34 | as stated |
| channel weights and their sum | Eq. 35, $-15\,s_{12}s_{23}s_{13}$ | as stated |
| $-1/8$ per state, $-1/4$ for pure gravity | Eq. 36, $-(N_b-N_f)/8$; Eq. 8 has $-\tfrac14\ln\mu^2$ | as stated |

One wording point: Eq. 35 is built from the exchanges $k_1\leftrightarrow k_3$ and $k_1\leftrightarrow k_4$, not from cyclic permutations; the result is the same.

```check
from fractions import Fraction as F
from math import pi, cos, sin
# Eq. 25 with the momenta of Eqs. 26-27 (signature +---, overall sqrt(s)/2 set to 1)
def dot(a, b): return a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3]
for i in range(20):
    th, ph, thh, phh = 0.3 + 0.13*i, 0.7*i, 2.9 - 0.11*i, 0.4 + 1.3*i
    k1 = (-1, sin(th)*cos(ph), sin(th)*sin(ph), cos(th))
    k2 = (-1, -k1[1], -k1[2], -k1[3])
    k4 = (1, 0, 0, -1)
    l1 = (-1, sin(thh)*cos(phh), sin(thh)*sin(phh), cos(thh))
    s12 = 2*dot(k1, k2); s14 = 2*dot(k1, k4); s24 = 2*dot(k2, k4)
    eq25 = ((2*dot(k1, l1))**2 + (2*dot(k2, l1))**2 - s14**2 - s24**2)/(s12*2*dot(k4, l1))
    c, z = cos(th), cos(thh)
    v = c*z + sin(th)*sin(thh)*cos(ph - phh)
    near(eq25, (c*c - v*v)/(1 - z), rel=1e-9)
# Eq. 29 against the note's form
for c in (0.0, 0.3, 0.9):
    assert abs((2 - 3*(1 - c*c)) - (3*c*c - 1)) < 1e-12
# Eqs. 24, 30 -> 31 -> 32: -(1/(4 pi)^2) * 2 * 1/(16 pi) equals 2 pi i * i/(4 pi)^4
near(-(1/(4*pi)**2)*2/(16*pi), -2*pi/(4*pi)**4, rel=1e-12)
# Eqs. 35, 36: s^3+t^3+u^3 = 3stu, so the sum is (3-18) stu; two placements over 240
assert 3 - 18 == -15
assert F(2*(-15), 240) == F(-1, 8) and 2*F(-1, 8) == F(-1, 4)
```

## 2. The sewing step is the same for every trajectory

The note's procedure is: compute two amplitudes from the candidate, the tree $(--++)$ and the one-loop all-plus, then sew them. The sewing uses nothing else. In [1] the cut is "the relabeled product of Eqs. (16) and (17)" (before Eq. 18); the three-particle cuts vanish, and only gravitons cross the two-particle cut. So:

- If the candidate's two amplitudes equal Eqs. 16 and 17 with $N_b-N_f=2$, the sewn coefficient is $-1/4$ by [1]'s algebra, whatever the trajectory does in the ultraviolet.
- If they do not, that is known before any cut is sewn.

The kill condition quoted above therefore cannot fire on its own: "the crossed cut still disagrees" happens only when an input already disagrees.

The target carries no information about the ultraviolet either. [1] shows the coefficient "holds for any massless theory with minimal couplings to gravity and renormalizable matter interactions" (Sec. III) and depends only on $N_b-N_f$ and $\kappa$ (Eq. 36). General relativity treated as an effective theory and any completion with the same massless states and the same $G$ share it.

## 3. What would distinguish the trajectory

What general relativity leaves free at this order is the finite coefficient $c_{R^3}(\mu)$ of [1, Eq. 5], not its slope [1, Eq. 14]. Gies et al. [2] find the fixed point with the Goroff–Sagnotti term has "two ultraviolet attractive and one repulsive direction" (abstract) which could fix that coefficient (not checked beyond the abstract). The note's cut is blind to it by construction: "a polynomial has no discontinuity".

## Changes needed

1. Say that the test consists of the two input amplitudes, and that the sewing is [1]'s calculation; drop or reword the kill condition that rests on the sewn cut alone.
2. Say plainly that agreement cannot separate asymptotic safety from general relativity as an effective theory; it is a necessary condition.
3. To test more than the inputs, compare the sewn $-1/4$ with the logarithm read directly from the candidate's own four-graviton function at order $\kappa^6 p^6$. That tests whether the truncation is unitary at this order. (My suggestion; I did not find it done.)

## What I tried that did not work

- Did not check that the tree amplitude of Eq. 17 is forced by the massless spectrum and $G$ alone; no source opened for that, so section 2 is stated conditionally on the inputs.
- [3] computes amplitudes from a Lorentzian effective action, for scalars exchanging gravitons (abstract only); no further search for a four-graviton all-plus amplitude in asymptotic safety.

## Sources

1. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422 (ar5iv HTML). **Opened**; read in full.
2. Gies, Knorr, Lippoldt & Saueressig 2016, "The Gravitational Two-Loop Counterterm is Asymptotically Safe", arXiv:1601.01800. **Opened**, abstract only.
3. Draper, Knorr, Ripken & Saueressig 2020, "Finite Quantum Gravity Amplitudes: no strings attached", arXiv:2007.00733. **Opened**, abstract only.
