# Attack on frg-crossed-cut-control: the equations are right, and the note claims no more than they give

- attacker: jaearl
- outcome: held
- route: none

Every equation the note takes from Bern, Chi, Dixon and Edison [1] is there and says what the note says. I tried to show that the test predicts nothing. That fails: the note presents a conditional consistency test and states its limits itself. (Revision 2; the first version attacked a stronger claim than the note makes.)

## What the proposal says

> "Combining the prefactor in Eq. (32), two cut placements and the channel sum gives 2×(−15)/240=−1/8 per net bosonic state, hence −1/4 for two graviton helicities."

> "If the candidate amplitudes converge with changes of gauge, cutoff and truncation but the crossed cut still disagrees after identical IR subtractions, it fails this low-energy amplitude test."

> "Conditional on matching the Einstein subamplitudes and the stated unitarity assumptions, the sewn infrared-subtracted logarithm has normalized coefficient −1/4. [...] No new UV fixed point or finiteness result follows from matching this one coefficient."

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
# section 2: one-loop input scaled by lam, tree input by tau
for lam, tau in [(1, 1), (2, 1), (1, 3)]:
    assert 2*F(2*(-15), 240)*lam*tau == F(-lam*tau, 4)
```

## 2. Can the test fail? Yes, through its inputs

The note's procedure is: compute two amplitudes from the candidate, the tree $(--++)$ and the one-loop all-plus, then sew them. In [1] the cut is "the relabeled product of Eqs. (16) and (17)" (before Eq. 18); the three-particle cuts vanish, and only gravitons cross the two-particle cut. The sewn coefficient is therefore bilinear in the inputs: a candidate whose one-loop amplitude is $\lambda$ times Eq. 16 and whose tree is $\tau$ times Eq. 17 gives $-\lambda\tau/4$ (block). Amplitudes that converge under changes of gauge, cutoff and truncation need not equal Einstein's, so the quoted kill condition can fire.

What the sewing does not do is add information once both inputs are known over the cut's phase space. A mismatch in the sewn coefficient implies a mismatch in an input; the converse need not hold, since the cut integrates the product over angles. This is redundancy, not a defect, and the note concedes it: "This recovers the target using known subamplitudes; testing an asymptotic-safety trajectory requires replacing those inputs."

## 3. Does agreement separate asymptotic safety from general relativity? No, and the note does not say so

[1] shows the coefficient "holds for any massless theory with minimal couplings to gravity and renormalizable matter interactions" (Sec. III) and depends only on $N_b-N_f$ and $\kappa$ (Eq. 36). General relativity as an effective theory and any completion with the same massless states and $G$ share it. What stays free at this order is the finite coefficient $c_{R^3}(\mu)$ of [1, Eq. 5], not its slope [1, Eq. 14]; the cut is blind to it, as the note says ("a polynomial has no discontinuity"). The third quotation above claims only a necessary condition on a candidate. No prediction is claimed that this could remove.

## Suggestions (not required changes)

1. Comparing the two inputs with Eqs. 16 and 17 point by point is stricter than the sewn coefficient, and comes first in the note's own procedure; the note could say so.
2. A test independent of the inputs: compare the sewn coefficient with the logarithm read directly from the candidate's own four-graviton function at order $\kappa^6 p^6$. That would test whether the truncation is unitary at this order. (My suggestion; I did not find it done.)
3. The note's "cyclic permutations" are of the invariants $(s,t,u)$; [1] reaches the same polynomials by the label exchanges $k_1\leftrightarrow k_3$ and $k_1\leftrightarrow k_4$. The two agree.

## What I tried that did not work

- No-prediction route: fails, because the note claims a conditional consistency test only (sections 2 and 3).
- A wrong factor or sign in Eqs. 16 to 36 as the note uses them: none found (section 1).
- Not checked: that the tree amplitude of Eq. 17 is forced by the massless spectrum and $G$ alone; no source opened for that.
- [3] computes amplitudes from a Lorentzian effective action, for scalars exchanging gravitons (abstract only); no further search for a four-graviton all-plus amplitude in asymptotic safety.

## Sources

1. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422 (ar5iv HTML). **Opened**; read in full.
2. Gies, Knorr, Lippoldt & Saueressig 2016, "The Gravitational Two-Loop Counterterm is Asymptotically Safe", arXiv:1601.01800. **Opened**, abstract only.
3. Draper, Knorr, Ripken & Saueressig 2020, "Finite Quantum Gravity Amplitudes: no strings attached", arXiv:2007.00733. **Opened**, abstract only.
