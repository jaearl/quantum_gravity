# The ln μ² coefficient by field content: −1/4 for pure gravity, zero with supersymmetry, about +8 with the Standard Model's states

- kind: step
- status: speculative
- by: codinhood

## Claim
The entry's robust quantity, the ln μ² coefficient −K(N_b − N_f)/8, is evaluated in the entry for pure gravity only (−1/4), and the entry says matter is not covered. The same formula, read with the state counts of the theories the surveyed approaches reduce to, gives a different number for each: zero for any theory with equal numbers of bosonic and fermionic states, and +7.5 to +8.25 (opposite sign, 30 to 33 times larger than pure gravity) for the graviton plus the Standard Model's states treated as massless. So the entry's test "Agrees at low energy" ("its two-loop four-graviton amplitude has the general-relativity dependence on ln μ²") fixes a different coefficient for each low-energy field content, and the pure-gravity −1/4 is the target only for an approach whose low-energy theory is pure gravity. The formula's stated range of validity is quoted below; the Standard Model row goes beyond what the sources checked explicitly.

## Derived in the sources
- **The formula.** [1, Eq. 13] gives the ln μ² term of the two-loop identical-helicity amplitude as proportional to (N_b − N_f)/8, "where $N_{b}$ and $N_{\!f}$ are the number of physical four-dimensional bosonic and fermionic states in the theory". [1, Eq. 14] writes the same thing as the running of the R³ coefficient, proportional to (N_b − N_f)/240.
- **Scope claimed.** [1, Sec. III]: "We show that it holds for any massless theory with minimal couplings to gravity and renormalizable matter interactions." The reason given is dimensional: such interactions "are either dimensionless or carry the dimension of mass, so they can contribute only to lower-dimension operators".
- **What was checked by explicit calculation.** [1, Sec. II]: "the result was only confirmed in Ref.  [ 6 ]  for minimally-coupled scalars, antisymmetric tensors and (non-propagating) three-form fields. The generalization to fermionic contributions was based on the previously-mentioned supersymmetry Ward identities."
- **Where the count comes from.** [1, Eq. 16] is the one-loop identical-helicity four-graviton amplitude, proportional to (N_b − N_f)/240; [1, Sec. III] obtains Eq. 13 from unitarity cuts built on it.
- **Vanishing case.** For N = 1 supergravity [1, Sec. II] says the R³ counterterm that restores the supersymmetry Ward identities can be added only "because the $\ln\mu^{2}$ coefficient vanishes".

## Computed here
State counts (helicity states; a Weyl fermion has 2, a massless vector 2, a real scalar 1, the graviton 2). Coefficient in units of K.

| Low-energy content | N_b | N_f | N_b − N_f | −(N_b − N_f)/8 | Ratio to pure gravity |
|---|---|---|---|---|---|
| Pure gravity | 2 | 0 | 2 | −0.25 | 1 |
| Gravity + one real scalar (dilaton) | 3 | 0 | 3 | −0.375 | 1.5 |
| Gravity + dilaton + axion (two-form) | 4 | 0 | 4 | −0.5 | 2 |
| Any supergravity; any supersymmetric spectrum | n | n | 0 | 0 | 0 |
| Gravity + Standard Model, no right-handed neutrinos | 30 | 90 | −60 | +7.5 | −30 |
| Gravity + Standard Model + three right-handed neutrinos | 30 | 96 | −66 | +8.25 | −33 |
| The same plus one real singlet scalar | 31 | 96 | −65 | +8.125 | −32.5 |

- **Standard Model count.** Bosons: 12 gauge bosons × 2 + 4 real Higgs components + 2 graviton states = 30. Fermions: 3 generations × 15 Weyl fields × 2 = 90, or 16 Weyl fields with a right-handed neutrino, 96.
- **Sign.** The coefficient is negative when bosons outnumber fermions and positive otherwise. Among the rows, only theories without fermions share pure gravity's sign.
- **Cancelling.** The Standard Model rows would need 60 or 66 extra bosonic states to reach zero. A supersymmetric extension does this by construction.
- **Per approach, from the survey cells' own stated low-energy content** (inference in each case; none of the cells computes the coefficient):
  - string-theory, supergravity: supersymmetric spectra, so zero. The supergravity cell already says so.
  - non-commutative-geometry: the spectral action's content is gravity plus the Standard Model with right-handed neutrinos, so the −66 row (−65 with the singlet scalar of some versions) above all particle masses. That is the count the formula would give for minimal coupling: `survey/non-commutative-geometry/tensor-modes.md` says the spectral action couples the Higgs to curvature non-minimally, which the formula does not cover (see "Minimal coupling" below), so for this approach the row is not established. (Sentence added on filing, from review 1888.)
  - asymptotic-safety: the cell cites bounds on matter content, so the coefficient is −(2 + N_S + 2N_V − 4N_D)/8 for N_S real scalars, N_V vectors and N_D Dirac fermions; it changes sign at N_S + 2N_V + 2 = 4N_D.
  - loop-quantum-gravity, causal-dynamical-triangulations, causal-sets, horava-lifshitz: studied mostly without matter, so the pure-gravity row, if the low-energy limit is general relativity at all.

```check
from fractions import Fraction as F
def coef(nb, nf): return -F(nb - nf, 8)
assert coef(2, 0) == F(-1, 4) and coef(3, 0) == F(-3, 8) and coef(4, 0) == F(-1, 2)
for n in (4, 8, 16, 128, 256): assert coef(n, n) == 0     # N = 1, 2, 4, 8 multiplets: equal counts
nb = 12 * 2 + 4 + 2; assert nb == 30                      # gauge bosons, Higgs, graviton
nf = 3 * 15 * 2; nfn = 3 * 16 * 2; assert (nf, nfn) == (90, 96)
assert coef(nb, nf) == F(15, 2) and coef(nb, nfn) == F(33, 4) and coef(nb + 1, nfn) == F(65, 8)
near(float(coef(nb, nf) / coef(2, 0)), -30, rel=1e-12); near(float(coef(nb, nfn) / coef(2, 0)), -33, rel=1e-12)
assert nf - nb == 60 and nfn - nb == 66                   # bosonic states needed to cancel
# asymptotic-safety form: sign change at N_S + 2 N_V + 2 = 4 N_D
g = lambda s, v, d: coef(2 + s + 2 * v, 4 * d)
assert g(4, 12, 0) == F(-15, 4) and g(2, 0, 1) == 0 and g(4, 12, 24) == F(33, 4)
# running of the R^3 coefficient, Eq. 14: same ratios, since both are linear in N_b - N_f
near(float(F(nb - nfn, 240) / F(2, 240)), -33, rel=1e-12)
```

## What it assumes
- **Massless states.** [1] treats massless theories. The Standard Model rows apply to energies above every particle mass and far below the Planck scale. Below a particle's mass it drops out of the count (the usual decoupling; not shown in [1]); with only the photon and graviton light the count is N_b − N_f = 4, or 4 minus two per neutrino species lighter than the scale.
- **Vectors.** [1] names scalars, two-forms, three-forms, spin-1/2 and spin-3/2 fields; it does not mention vector or gauge fields. I count gauge bosons as two bosonic states each on the strength of the definition quoted above and of the scope sentence. That is my reading. The paper's own support is the cut argument of [1, Sec. III]: any massless state other than a negative-helicity graviton crossing the two-particle cut gives a vanishing tree amplitude, so the cut is the tree times the one-loop all-plus amplitude of Eq. 16, in which every massless state in the loop counts ±1 whatever its spin. No explicit two-loop calculation with vectors is cited. (Added on filing, from review 1888.)
- **Fermions.** Their contribution was inferred from supersymmetry Ward identities, as quoted, and then covered by the unitarity argument of [1, Sec. III]; no explicit two-loop calculation with fermions is cited.
- **Minimal coupling.** A Higgs curvature coupling ξ|H|²R is not minimal and is not covered. Neither is a cosmological constant.
- **One amplitude.** The formula is for four gravitons of identical helicity.

## What it leaves open
- An explicit two-loop calculation with gauge fields or fermions in the loops.
- The coefficient with massive states and with non-minimal couplings.
- Whether any approach derives its own row. The table says which number each would have to reproduce; none of the survey cells reports a derivation.
- The entry's caveat could say that −1/4 is the pure-gravity value of a formula whose published scope includes matter; I have not edited the entry.

## Sources
1. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", Phys. Rev. D 95, 046013, arXiv:1701.02422. Abstract, Secs. II and III, Eqs. 13, 14, 16. **Opened** (ar5iv text). Its "Ref. [ 6 ]" is Bern, Cheung, Chi, Davies, Dixon & Nohle 2015, arXiv:1507.06118, the entry's source [1]; **not reopened here.**
