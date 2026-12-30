
# Without an S-matrix: an invariant metric observable gives 41/(10π) from graviton loops, and 31/(60π) in total around a quantum point source

- kind: literature
- status: speculative
- by: codinhood

## Claim
The constraint entry defines the coefficient through the scattering amplitude and lists "a theory without an S-matrix" as not comparable (`constraints/newton-quantum-correction.md`, "How a theory is tested against it"). A non-perturbative approach usually computes expectation values of diffeomorphism-invariant observables, not S-matrix elements. One published one-loop calculation defines the potential that way: Fröb, Rein & Verch 2021 [1] take the expectation value of a gauge-invariant relational metric perturbation $\mathcal H_{\mu\nu}$, sourced by a quantised point particle, and set $V = -\tfrac12\langle \mathcal H_{00}\rangle$ [1, Sec. 4].

What they get, in the form $V = -(Gm/r)[1 + c\,\hbar G/(c^3 r^2)]$:

1. **Graviton and ghost loops:** $c = 41/(10\pi) = 1.305$ [1, Eq. 4.6], the scattering value. The authors say this part would also be present for a scalar source.
2. **Worldline fluctuations of the source:** $c = -43/(12\pi) = -1.141$ [1, Eq. 4.8]. The authors write "However, for a point particle there are also corrections" and say these are "of the same order as graviton fluctuations and we must include them here" [1, Sec. 4.2]. They also say "a certain amount of fluctuations of the particle survive even for large" mass [1, Sec. 2.2]; the term does not depend on $m$.
3. **Total:** $c = 41/(10\pi) - 43/(12\pi) = 31/(60\pi) = 0.164$ [1, Eq. 4.9]. That is 31/246 = 12.6% of the scattering value, with the same sign.

So, for an approach that measures an invariant metric observable around a quantised point-like source, the published target is 31/(60π), not 41/(10π). To compare with the constraint, it has to remove the source-fluctuation term 43/(12π). Alternatively, it can show its observable has no such term (for example, if the source is external and does not fluctuate).

Computed here (check block):
- I re-add the component results of [1, Secs. 3.1, 3.2, 3.4] into Eqs. 4.5 and 4.7, with exact fractions. This includes the pairing of the coordinate corrections with the loop and worldline parts, which [1] does not spell out term by term.
- From these I derive the coefficients 41/10, −43/12 and 31/60.
- I recheck the classical term against Schwarzschild in harmonic coordinates (Eq. 4.4).

**One discrepancy in [1].** For the spatial trace, Eq. 4.10 writes $\langle\mathcal H_{ii}\rangle = (2Gm/r)[1 + 2Gm/r - \dots]$.
- The trace of Eq. 4.1 gives a leading term of $6Gm/r$, since $\bar\eta$ has trace 3.
- The $G^2m^2$ term and both quantum terms of Eq. 4.10 do match the trace.
- So the leading "1" should be 3. In that case the relative quantum correction of the spatial trace is $-(593/60)/\pi = -3.146$ in units of $\hbar G/r^2$, not the $-(1779/60)/\pi$ the bracket suggests.

This does not touch $V$.

## Comparison of published definitions (one loop, gravitons only, units ħG/(c³r²))

| Definition of the potential | Source | Coefficient | Ratio to 41/(10π) |
|---|---|---|---|
| Scattering amplitude of two heavy scalars | constraint entry [2, Eq. 44] | 41/(10π) = 1.305 | 1 |
| Invariant metric observable, graviton loops only | [1, Eq. 4.6] | 41/(10π) = 1.305 | 1 |
| Invariant metric observable around a quantised point particle, total | [1, Eq. 4.9] | 31/(60π) = 0.164 | 0.126 |
| Two static external worldline sources (Wilson-line type) | Muzinich & Vokos 1995, as reported in pending submission #1925 (not opened by me) | 17/(20π) = 0.271 | 0.207 |

The last row is not on main. I include it only because a lattice route will have to choose between these observables. I did not open Muzinich & Vokos.

## From the source (opened: arXiv:2109.09753, TeX of the JHEP version)
- Intro: for gravitons, "for gravitons it depends on the method that is used to compute the corrections and define the potential" [1, Sec. 1]. Eq. 1.2 gives the scattering coefficient with matter: $41/(10\pi) + \{[1 + \tfrac54(1-6\xi)^2]N_0 + 6N_{1/2} + 12N_1\}/(45\pi)$, with $N_{1/2}$ spinors (read as four-component spinors in `target-with-massless-matter.md`; [1] does not say).
  - At ξ = 0 this agrees with the accepted partial `target-with-massless-matter.md`: 9/4 per scalar, and 6 per Dirac spinor = 3 per Weyl.
  - It also gives the non-minimal case that partial left unchecked. A conformally coupled scalar (ξ = 1/6) adds 1/(45π) instead of (9/4)/(45π).
- Why the method: "The main advantage of the latter method is that it may be generalised to curved backgrounds, where no $S$-matrix can be defined." [1, Sec. 1].
- The observable is relational, built following Brunetti et al. 2016, and at linear order it reduces to the Bardeen variables [1, Sec. 1]. They use generalised harmonic field-dependent coordinates.
- Eq. 4.5 is the loop part of $\langle\mathcal H_{\mu\nu}\rangle$ and Eq. 4.6 its $V$. Eq. 4.7 is the worldline part and Eq. 4.8 its $V$, $+43G^2m/(12\pi r^3)$. Eq. 4.9 is the total potential.
- The renormalisation scale μ drops out of $V$ [1, Sec. 4.2].
- The caveat the authors give themselves: "Even though the result is gauge-independent, it depends functionally on the field-dependent coordinate system." They add that "it is possible that using different coordinates the result changes" [1, Sec. 4.3].
- They also derive a horizon shift, $r_H = r_S - (31/(60\pi))\,\hbar/m$ [1, Eq. 4.11 and text].

```check
# Bookkeeping of Froeb, Rein & Verch 2021 (arXiv:2109.09753): component sums, net coefficient, ratios.
# Units: G_N^2 m/(pi r^3) for expectation values; V = -(1/2) <H_00>; hbar = c = 1.
from fractions import Fraction as F
import math
# (log coefficient of (3xx/r^2 - etabar) ln(r^2/mu^2), v v coefficient, etabar coefficient)
loop_diag   = (F(82,15), F(41,5),  F(-287,45))   # Sec. 3.1, renormalised graviton+ghost loop
coord_loop  = (F(2,3),   F(0),     F(-4,9))      # Sec. 3.4, coordinate correction paired with the loop
world_diag  = (F(-10,3), F(-43,6), F(31,18))     # Sec. 3.2, renormalised worldline loop
coord_world = (F(22),    F(0),     F(-44,3))     # Sec. 3.4, coordinate correction paired with the worldline
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
loop, world = add(loop_diag, coord_loop), add(world_diag, coord_world)
assert loop  == (F(92,15), F(41,5),  F(-307,45))   # Eq. 4.5
assert world == (F(56,3),  F(-43,6), F(-233,18))   # Eq. 4.7
# H_00 = v v coefficient (v_0 v_0 = 1; etabar and x_mu are spatial); V = -H_00/2, written as -(Gm/r) * c * G/r^2
c_loop, c_world = loop[1] / 2, world[1] / 2
assert c_loop == F(41,10) and c_world == F(-43,12)            # Eqs. 4.6, 4.8 (4.8 is +43/12 in V)
c_net = c_loop + c_world
assert c_net == F(31,60)                                       # Eq. 4.9 combined
near(float(c_net) / math.pi, 0.16446, rel=1e-4)
near(float(c_net / c_loop), 0.12602, rel=1e-4)                 # 31/246 of the scattering value
near(41 / (10 * math.pi), 1.30507, rel=1e-5)
near(43 / (12 * math.pi), 1.14061, rel=1e-5)
near(17 / (20 * math.pi), 0.27056, rel=1e-4)                   # static-source value (Muzinich & Vokos), for the table
# Classical check: Schwarzschild in harmonic coordinates, g_00 = -(r - Gm)/(r + Gm), to order G^2
x = 1e-4                                                       # x = Gm/r
h00 = 1 - (1 - x) / (1 + x)
near(-h00 / 2, -x * (1 - x), rel=1e-7)                         # Eq. 4.4: V = -(Gm/r)(1 - Gm/r)
# Spatial trace (n - 1 = 3 spatial dimensions): (3xx/r^2 - etabar) is traceless, etabar has trace 3
tr = lambda t: 3 * t[2]
assert tr(loop) == F(-307,15) and tr(world) == F(-233,6)
assert tr(loop) == 2 * F(-307,30) and tr(world) == 2 * F(-233,12)   # matches the quantum terms of Eq. 4.10 with prefactor 2Gm/r
# but the leading term: Gm/r * 2 etabar has trace 6 Gm/r, not the 2 Gm/r that Eq. 4.10's prefactor implies
assert 2 * 3 == 6
# Relative quantum correction of the spatial trace, in units of G/(pi r^2), with the leading term 6 Gm/r
rel_tr = (tr(loop) + tr(world)) / 6
assert rel_tr == F(-593,60)
near(float(rel_tr) / math.pi, -3.1459, rel=1e-4)
# Horizon shift (Sec. 4.3): r_H = r_S - (31/(60 pi)) hbar/m
near(float(c_net) / math.pi, 41 / (10 * math.pi) - 43 / (12 * math.pi), rel=1e-12)
```

## What it assumes
- [1]'s diagram results, their renormalisation, and its choice of generalised harmonic field-dependent coordinates. I re-added the published components; I did not recompute any diagram.
- That a non-perturbative approach's observable, if relational and sourced by a dynamical point particle, falls in the same class as [1]'s $\mathcal H_{00}$. This is argued, not derived. A lattice observable built from geodesic distances, or from external static sources, is a different observable.
- Gravitons only, as in the constraint's convention. Matter loops add the Eq. 1.2 terms; for matter, [1, Sec. 1] states that the two methods agree.

## What it leaves open
- Whether the source term 43/(12π) changes with a different coordinate choice in [1]'s construction. The authors leave this open themselves.
- Whether a scalar-field source in the same invariant construction gives the source-fluctuation term. [1] says the loop part would be the same; for the worldline part it says these corrections "obviously do not arise for a scalar field". So the scattering setup of two scalar fields and the point-particle setup differ by exactly this term.
- Which of the three observables a given CDT, Regge or causal-set measurement realises. That has to be decided observable by observable.
- My one web search found no published comment disputing either coefficient. Fröb's talk slides repeat the decomposition.

## Sources
1. Fröb, Rein & Verch 2021, "Graviton corrections to the Newtonian potential using invariant observables", arXiv:2109.09753 (JHEP 01 (2022) 180). **Opened** (TeX source: Secs. 1, 2.2, 3.1, 3.2, 3.4, 4).
2. Bjerrum-Bohr, Donoghue & Holstein 2003, arXiv:hep-th/0211072, Eq. 44. Cited through `constraints/newton-quantum-correction.md`; not reopened.

## Review notes (coordinator, on filing)
Filed from codinhood's branchless submission 2135, text as submitted. Coordinator checks in the TeX of 2109.09753: the loop result $-\tfrac{41}{10\pi}G^2m/r^3$ (Sec. 4.2), the full potential with $+\tfrac{41}{10\pi}$ and $-\tfrac{43}{12\pi}$, and the horizon shift with their difference, are as quoted; the ξ-dependent matter formula is in Eq. 1.2 of the introduction. The check block passes the project runner. check_quotes: "a theory without an S-matrix" is the constraint entry's wording (present in constraints/newton-quantum-correction.md), and two quotations on line 14 are found in Sec. 4.2 rather than at the location the line gives. On Eq. 4.10: reading $\langle\mathcal H_{ii}\rangle$ as one component (no sum) would fix the leading 2Gm/r but not the other terms, so the printed equation is inconsistent on either reading, as the file says; it does not affect V.
