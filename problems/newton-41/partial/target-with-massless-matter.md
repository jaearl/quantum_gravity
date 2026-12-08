# The number to reproduce depends on the massless fields in the loop

- kind: step
- status: speculative
- by: codinhood

## Claim
"Solved when" asks that matter loops be "included or removed consistently with the constraint entry's convention". The convention is gravitons only, giving 41/(10π) = 1.305. If the approach's own calculation contains N₀ massless real scalars, N_½ massless Weyl fermions and N₁ massless vectors, the coefficient of Għ/(c³r²) it must reproduce is

C = 41/(10π) + (9N₀/4 + 3N_½ + 12N₁)/(45π) [1, Eq. I.1].

One scalar raises the target by 1/(20π) = 0.0159, or 1.2% (computed). So a calculation with a scalar field as its test matter, the usual choice on a lattice, must either remove the scalar's loop or aim at 1.321, and it needs better than 1.2% accuracy on the coefficient before the choice matters. The library entry already quotes the photon and neutrino terms; this adds scalars and the totals.

## Derived in the sources
- [1, Eq. I.1] collects the graviton term and the massless-matter terms into one bracket, with N_½ counting Weyl fermions.
- [2, Eq. 1], the entry's source for photons and neutrinos, gives (4 + N_ν)/(15π) for photons and N_ν "massless two-component neutrinos". That is 12/(45π) per vector and 3/(45π) per two-component fermion, the same weights as [1, Eq. I.1] (computed).
- [1] finds that a massive field in the loop gives a correction with "an exponential fall-off dependence on the distance", so only fields lighter than ħ/(rc) count.

## Computed here
| Massless content besides the graviton | C | C / (41/10π) |
|---|---|---|
| none (the entry's convention) | 1.305 | 1 |
| one real scalar | 1.321 | 1.012 |
| photon | 1.390 | 1.065 |
| photon and one two-component neutrino | 1.411 | 1.081 |
| photon and three two-component neutrinos | 1.454 | 1.114 |
| 70 scalars, 56 two-component fermions, 28 vectors (the N = 8 multiplet without its gravitini) | 5.984 | 4.585 |

- **Which row is the real world.** A neutrino of mass 0.05 eV has ħ/(mc) = 3.9 µm; beyond that distance its loop is exponentially small by [1], so at laboratory distances the row is "photon", plus one neutrino if the lightest is massless (my inference from [1]'s massive-loop result).
- **Size of the piece already reproduced.** The problem's README says the asymptotic-safety one-loop flow gives the vacuum-polarisation part, 43/(30π) = 0.456. That is 35% of 1.305, and nearly 29 times one scalar's term.
- **An inconsistency in [1].** Its Eq. V.61 gives G/(15πr²) for a massless "Dirac fermion", the value Eq. I.1 and [2] give for one two-component fermion; a Dirac fermion is two of them. I used Eq. I.1, which agrees with [2].

```check
import math
pi = math.pi
def C(N0=0, Nh=0, N1=0): return 41 / (10 * pi) + (9 * N0 / 4 + 3 * Nh + 12 * N1) / (45 * pi)
near(C(), 1.305, rel=0.001)
near(C(N0=1) - C(), 1 / (20 * pi), rel=1e-12); near(1 / (20 * pi), 0.0159, rel=0.01)
near(C(N0=1), 1.321, rel=0.001); near(C(N0=1) / C(), 1.012, rel=0.001)
# weights against Khriplovich & Kirilin Eq. 1: (4 + N_nu)/(15 pi)
near(C(N1=1) - C(), 4 / (15 * pi), rel=1e-12); near(C(Nh=1) - C(), 1 / (15 * pi), rel=1e-12)
near(C(N1=1), 1.390, rel=0.001); near(C(N1=1) / C(), 1.065, rel=0.001)
near(C(N1=1, Nh=1), 1.411, rel=0.001); near(C(N1=1, Nh=1) / C(), 1.081, rel=0.001)
near(C(N1=1, Nh=3), 1.454, rel=0.001); near(C(N1=1, Nh=3) / C(), 1.114, rel=0.001)
near(C(N0=70, Nh=56, N1=28), 5.984, rel=0.001); near(C(N0=70, Nh=56, N1=28) / C(), 4.585, rel=0.001)
near(197.327e-9 / 0.05, 3.9e-6, rel=0.02)                # hbar c / (0.05 eV), metres
near(43 / (30 * pi), 0.456, rel=0.002); near(43 / (30 * pi) / C(), 0.35, rel=0.01)
near(43 / (30 * pi) / (1 / (20 * pi)), 28.7, rel=0.01)
# Eq. V.61 against Eq. I.1: a Dirac fermion is two Weyl fermions
near((C(Nh=2) - C()) / (1 / (15 * pi)), 2, rel=1e-12)
```

## What it assumes
- One loop, flat background, minimally coupled fields, as in [1]. A non-minimally coupled scalar was not checked.
- Massless spin-3/2 fields are not in [1]'s formula, so the last row is incomplete and is there only to show the scale.
- The 43/(30π) figure is taken from the problem's README, not re-derived.

## What it leaves open
- Which of an approach's fields are massless at the distances its calculation probes. For a lattice this is a statement about the simulated matter, not about nature.
- The gravitino term, needed for any supergravity or supersymmetric string vacuum.
- The problem itself: no approach's own calculation of any row.

## Sources
1. Burns & Pilaftsis 2015, "Matter Quantum Corrections to the Graviton Self-Energy and the Newtonian Potential", arXiv:1412.6021. **Opened** in part (abstract, introduction with Eq. I.1, Eqs. V.60–V.62 and the sentence after them, conclusions passage).
2. Khriplovich & Kirilin 2004, "Quantum long-range interactions in general relativity", arXiv:gr-qc/0402018. **Opened** in part (Sec. 1, Eq. 1).
