# The covariant entropy bound and the holographic bound

- id: entropy-bounds
- kind: widely-held-expectation
- status: reviewed

## Statement
**Covariant (Bousso) bound, conjectured** (G = c = ħ = k_B = 1) [1, Sec. 2]: let B be a connected spatial two-surface of area A, and L a null hypersurface generated from B by one of its four orthogonal light-ray families. If the family's expansion is nowhere positive moving away from B (a light-sheet), the entropy on L satisfies

**S(L) ≤ A/4**, that is k_B c³A/(4Għ).

**Stronger form** [3, Eq. 1.2; 5, Eq. 1.8]: if L stops at area A′, then S ≤ (A − A′)/4.

**Holographic principle** [2, 4]: for a region in asymptotically flat space bounded by a sphere of area A, about A/4 degrees of freedom suffice ([2]; [4, Sec. III.F]). [4, Sec. VIII.B] states it covariantly: the degrees of freedom describing a light-sheet L(B) must not exceed A(B)/4.

**False:** the spacelike entropy bound, S(V) ≤ A/4 for any spatial region V [4, Sec. IV.A, Eq. 4.1], "is violated by realistic matter systems" [4, Sec. IV].

## Why it constrains quantum gravity
A local field theory has degrees of freedom per unit volume; these bounds allow only per unit area. A theory that satisfies them must explain why, and one that does not must say which condition fails.

## Sources
1. Bousso 1999, "A Covariant Entropy Conjecture", arXiv:hep-th/9905177v3, abstract, Secs. 1–3. **Opened.**
2. 't Hooft 1993, "Dimensional Reduction in Quantum Gravity", arXiv:gr-qc/9310026v2. **Abstract and opening read.**
3. Bousso, Casini, Fisher & Maldacena 2014, "Proof of a Quantum Bousso Bound", arXiv:1404.5635v2, abstract, Sec. 1. **Opened** in part.
4. Bousso 2002, "The Holographic Principle", arXiv:hep-th/0203101, Secs. III–IV. Review. **Opened** in part.
5. Flanagan, Marolf & Wald 2000, arXiv:hep-th/9908070v4, abstract, Sec. I. **Opened** in part.

## Assumptions and scope
- [1]: four dimensions, Einstein's equation and the dominant energy condition.
- The light-sheet ends where rays start to expand, for example at a caustic.
- "Entropy on L" is clear for ordinary matter, and subtle for quantum fields (judgment).

**Proved, under hypotheses:**
- [5]: the classical bound, from either of two sets of hypotheses on an entropy flux; under the first set (Eq. 1.9), also the stronger form [5, Eq. 1.8].
- [3]: S ≤ (A − A′)/4G for **free fields**, with weak gravitational back-reaction, where S is the difference of von Neumann entropies between the state and the vacuum on the light-sheet. The null energy condition is not assumed.

**Conjectured:** everything else, including strong back-reaction and quantum gravity itself. [3] says a general proof may have to wait for a more fundamental theory.

## How a theory is tested against it
1. Say what "entropy on a light-sheet" means in the theory.
2. Find the number of states available, or check the bound in collapse and cosmology.

- **Pass:** bound derived for all light-sheets in its semiclassical limit, or the area scaling of its state count shown.
- **Partial:** only special cases, such as black hole horizons.
- **Fail:** a physically allowed state violating S ≤ A/4 on a genuine light-sheet, with a controlled entropy.
- **Does not count:** violating the spacelike version, which fails in ordinary physics.

## Caveats
- **Counter-examples to the simple version:** [4] lists cosmology and collapsing stars among them.
- **Evidence in [1]:** tests in cosmology and inside black holes, where the bound can be saturated but not exceeded. That is evidence, not proof.
- **Energy conditions:** quantum fields violate the classical ones, as [5] notes.
- **Unitarity link:** [4, Sec. III.G] says the holographic principle would lose its basis if evaporation were not unitary, though [4, Sec. VIII.A] notes the covariant case no longer rests on unitarity; see `bh-unitarity`.
- **Later proofs:** I did not survey results after 2014, and some may extend [3].
- **Not measured.**
