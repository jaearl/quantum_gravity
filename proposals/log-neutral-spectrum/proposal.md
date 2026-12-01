# Log-neutral spectrum: black hole entropy without a logarithm as a rule for particle content

- id: log-neutral-spectrum
- status: speculative
- outcome: **broken** on 1 December 2026 by its own first kill condition. Not a live proposal. See [attacks/](attacks/README.md).

## The idea
The leading correction to a black hole's entropy, beyond a quarter of its area, is a logarithm of its size. Its coefficient does not depend on unknown high-energy physics: it is fixed by which particles are light compared with the black hole's temperature [1]. So any theory that counts black hole states must reproduce a number that particle physics determines. This proposal goes one step further and conjectures that nature's complete particle content makes that number zero for small black holes: the entropy of a Schwarzschild black hole is then exactly a quarter of its area up to terms that do not grow with size. If true, this is a rule that restricts which particles can exist.

The Standard Model alone almost satisfies the rule but not quite. Adding three right-handed neutrinos, one new force carrier and a second Higgs doublet satisfies it exactly.

## Assumptions
1. General relativity with minimally coupled matter is the right low-energy theory of gravity (library entry `gr-limit`).
2. The entropy of a Schwarzschild black hole of horizon radius a is S = A/4 + (C_local − 3) ln a + terms that do not grow, as computed by Euclidean gravity at one loop for the ensemble of fixed mass and zero angular momentum [1, Eqs. 1.2, 1.5].
3. C_local = (2 n_S − 26 n_V + 7 n_F − (233/2) n_3/2 + 424)/90 for n_S real scalars, n_V vectors, n_F Dirac fermions and n_3/2 spin-3/2 fields, all effectively massless [1, Eq. 1.2]. A Weyl or Majorana fermion counts as half a Dirac fermion (my reading of the standard coefficients).
4. A field counts as massless when its Compton wavelength is much longer than a, so the count changes as a black hole shrinks past each particle's mass (my inference from [1], which says the logarithm comes from loops of massless fields at momenta far below the Planck scale).
5. The one-loop coefficient is not changed by higher loops. This is disputed; see "What would kill it".
6. **The conjecture:** for a black hole smaller than every particle's Compton wavelength but still much larger than the Planck length, C_local = 3.

## Mathematical structure
Write n_W for the number of Weyl fermions. Assumption 6 is the linear condition

**2 n_S − 26 n_V + (7/2) n_W − (233/2) n_3/2 = −154.**

The quantity C_local(a) − 3 is a step function of the black hole's size, changing at a ≈ ħ/(mc) for each particle of mass m.

Computed values (script in the submission):

| Light content | C_local − 3 |
|---|---|
| Graviton only | 77/45 = +1.711 |
| Graviton, photon (astrophysical black holes) | 64/45 = +1.422 |
| + three Majorana neutrinos | +1.539 |
| + three Dirac neutrinos | +1.656 |
| All Standard Model fields (4 scalars, 12 vectors, 45 Weyl) | 1/12 = +0.083 |
| Standard Model + 3 right-handed neutrinos | 1/5 = +0.200 |
| + one more vector and a second Higgs doublet (8, 13, 48) | **0** |

The Standard Model gives −146.5 on the left of the condition, short by −7.5. The smallest addition that closes the gap is four real scalars, one vector and three Weyl fermions; the next smallest have 16 or more fields.

## What it has been checked against
- `bh-entropy`: passed by construction; the leading term is A/4. Argued, not computed.
- `hawking-temperature`: not affected at leading order. Not yet checked beyond it.
- `gr-limit`, `graviton-spin2`: assumed, not derived.
- `equivalence-principle`, `inverse-square-short-range`: a new vector and new scalars must be heavy or weakly coupled to pass. Not yet checked; the rule does not fix their masses.
- `cosmological-constant`: the formula assumes none [1]. Not yet checked.
- All other entries: not yet checked.

The table above is computed. Everything else is argued.

## How it differs from existing approaches
- **Sen 2012** [1] derives the coefficient and says it strongly constrains any ultraviolet completion; it compares with loop quantum gravity's −2 ln a and finds disagreement. It does not propose that the coefficient vanishes, and treats pure gravity.
- **Solodukhin 2019** [2] evaluates the logarithmic term for multiplets including the Standard Model and studies higher loops. It does not impose vanishing as a rule on the spectrum.
- **Meissner & Nicolai 2016** [3] propose that viable theories should have vanishing conformal anomalies, achieved only in supergravities with N ≥ 5; see also [4]. That is a different condition: it uses the anomaly coefficient alone, without the −3 from zero modes, and the Standard Model is far from satisfying it.
- **Banerjee, Gupta, Mandal & Sen 2011** [5] find the logarithm vanishes for quarter-BPS black holes in N = 4 theories, so entropy without a logarithm does occur in a known consistent setting.

What is new here, as far as two web searches on 30 November 2026 found: imposing vanishing of the full Schwarzschild coefficient, zero modes included, as a rule on particle content, and the observation that the Standard Model misses it by 1/12.

## What it predicts
1. The Standard Model is incomplete as a list of fields, by a fixed amount: any completion must add fields with 2 n_S − 26 n_V + (7/2) n_W − (233/2) n_3/2 = −7.5.
2. The smallest completion is three Weyl fermions, one vector and four real scalars, which matches three right-handed neutrinos, a gauged B−L boson and a second Higgs doublet.
3. Low-energy supersymmetric extensions are excluded unless further fields compensate (not computed here).

These are distinguishable from the Standard Model in principle but weakly: heavy particles nobody has seen can always be added in combinations that restore the rule. It forbids nothing absolutely; it relates what is found to what must still exist.

## What would kill it
1. **Ensemble dependence.** The −3 belongs to one ensemble. If no ensemble is physically preferred, the "zero" is a convention and the idea is empty. A different, equally natural ensemble giving a different constant kills the coincidence.
2. **Higher loops.** [2] argues the logarithmic term is modified beyond one loop when couplings are dimensionless. If so, the one-loop count is not the quantity that matters.
3. **Wrong coefficients for real matter.** Assumption 3 is for free, minimally coupled fields. A demonstrated change for chiral fermions, non-abelian gauge fields or a non-minimally coupled Higgs changes every number above.
4. **Prior work.** An earlier paper stating the same rule. Finding it settles the question of novelty, not of truth.
5. **A reason for zero.** There is none here beyond the N = 4 example. An argument that the coefficient must be non-zero in any consistent theory kills it.
6. **Numerology.** With three integers to choose and a target near the Standard Model's value, small solutions are not surprising. A count of how often random spectra of this size land within 1/12 would say how much the near-miss is worth.
7. **Experiment.** A complete, confirmed particle spectrum up to the Planck scale that violates the condition. Not achievable in practice.

## Sources
1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", JHEP04(2013)156, arXiv:1205.0971v2, abstract, Sec. 1 (Eqs. 1.2, 1.5), Sec. 4. **Opened.**
2. Solodukhin 2019, "Logarithmic terms in entropy of Schwarzschild black holes in higher loops", arXiv:1907.07916. **Abstract opened.**
3. Meissner & Nicolai 2016, "Conformal Anomalies and Gravitational Waves", arXiv:1607.07312. **Abstract opened.**
4. Kallosh 2017, "Cancellation of Conformal and Chiral Anomalies in N ≥ 5 supergravities", Phys. Rev. D 95, 041701, arXiv:1612.08978. **Abstract opened.**
5. Banerjee, Gupta, Mandal & Sen 2011, "Logarithmic Corrections to N=4 and N=8 Black Hole Entropy: A One Loop Test of Quantum Gravity", JHEP 1111:143, arXiv:1106.0080. **Abstract opened.**
