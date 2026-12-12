# Causal sets: the nonlocality the discreteness forces is not, by itself, an escape from the theorem

- kind: reduction
- status: speculative
- by: jaearl

## Claim
`survey/causal-sets/weinberg-witten.md` names nonlocality as the assumption most likely to fail for causal sets, from two abstracts. With the sources opened, that candidate splits in two. The nonlocality that causal-set discreteness is shown to force in flat space is a retarded, Lorentz-invariant, translation-invariant wave operator [2, 3]. The theorem's proof, as `constraints/weinberg-witten.md` takes it from [4], uses only one-particle matrix elements of the stress tensor, a rotation, the tensor's Lorentz covariance and the soft limit; [4] chose that formulation in order to cover nonlocal Lagrangians. So (argued) a flat-space theory whose only departure from locality is of that kind is still inside the theorem. The nonlocality that the literature on emergent gravity counts as an escape is of another kind: a graviton with no local stress tensor to couple to [5], or a map that changes what "bulk" and "boundary" mean [6]. Nobody has shown that for causal sets. A theorem [1] rules out a preferred frame selected intrinsically by a sprinkling of Minkowski space. It does not establish that additional dynamical fields, their states, or a gravitational continuum limit are exactly Poincaré invariant, so Lorentz violation from those is not excluded, and the routes named here are not shown to be the only ones. Of the routes the cell lists, the sources leave (c), emergent space-time, most open; [5] says it must still be checked at larger scales.

## What the sources say (opened)
| Source | Statement |
|---|---|
| [1] | A theorem on sprinklings into Minkowski space: no measurable equivariant map from sprinklings to directions exists, so "the structure will not pick out a preferred frame, locally or globally" [1, abstract]. This rules out a preferred frame selected intrinsically by a Minkowski sprinkling. It does not address additional dynamical fields, states, or the gravitational continuum limit. |
| [2] | The price: "one must give up locality" [2, first paragraph]. The reason given is geometric: the nearest neighbours of an element lie near a hyperboloid, on which Lorentz transformations act transitively, so there are infinitely many. The paper itself treats this as a danger for the continuum limit: "nonlocality blocks the recovery of general relativity" [2, p. 2], unless it is confined below a length that may be much larger than the discreteness length. |
| [7] | The same point, with the claim that the nonlocality reaches low energies: with discreteness and Lorentz-compatible laws, "then physics cannot remain local" [7, abstract]. |
| [3] | What the nonlocality is, for a scalar field in flat space: averaging the causal-set operator over sprinklings gives "a non-local, retarded, Lorentz invariant linear operator in the continuum" [3, Sec. 1], a function of the d'Alembertian alone. Quantised: a continuum of massive modes, but "only massless states appear in the asymptotic state space of the quantum theory" [3, Sec. 6]; and in four dimensions, unlike two, the Hamiltonian is not positive definite, so the authors say issues with the quantum theory may remain [3, abstract; Sec. 5.2]. |
| [4] | Before re-deriving the theorem it asks whether a form factor "tantamount to some reasonable non-locality in the Lagrangian can cure the problem?" [4, Sec. 2], and answers by going to matrix elements between on-shell states, where no Lagrangian is used. Its own extension was built to "allow for some mild non-locality in the matrix element" [4, Sec. 4]. |
| [5] | Lists nonlocality as an escape in this sense: "gravitons are nonlocal, and do not couple to a local stress-energy tensor" [5, Sec. 3], with a composite-graviton model and holography as the examples. Of emergent space-time: the theorem's setting is absent at the fundamental level, "though one must check carefully at larger scales" [5, Sec. 3]. |
| [6] | A theory with local kinematics cannot have gravity with universal coupling to energy as its effective description unless its bulk dynamics freezes, and "We emphasize that only the kinematics need be local for this conclusion to hold." [6, Sec. 3]: long-range interactions in the Hamiltonian do not help. Its introduction places causal sets among the approaches in which smooth geometry appears only in a semiclassical limit, not among the field theories with local kinematics it constrains. |

## The reduction (argued; my reading)
1. **Hypothesis 1 (exact Poincaré invariance, in flat space).** For fields on a sprinkling of Minkowski space, [1] removes the Lorentz-violating escape, and the averaged operator of [3] depends on position only through differences. So in the one regime where causal-set field theory has been worked out, a free field on a Minkowski sprinkling, hypothesis 1 holds in the mean. Outside that regime it can fail because flat space is not fundamental (the cell's (c)), or through additional fields, states or gravitational dynamics that [1] does not cover; neither is excluded here.
2. **Hypothesis 3 (Lorentz-tensor matrix elements).** The proof in [4, Sec. 2] takes the matrix element of the stress tensor between helicity-s states of momenta p and p + q, rotates about q, and compares phases; then it uses covariance to carry the result to every frame. Nothing in those steps asks that the tensor be a local function of the fields. The check block repeats the two facts used: the weights, and that a boost keeps a massless momentum on the same curve whatever function of the d'Alembertian the wave operator is (in contrast with a dispersion ω ∝ k² or k³).
3. **Hypotheses 2 and 4 (a conserved tensor whose integral is the momentum).** For a translation-invariant nonlocal action a conserved momentum exists; whether a conserved tensor density with the right integral exists for the operators of [3] I did not construct, and [3] does not. Its non-positive four-dimensional Hamiltonian is a problem for the theory, not an escape: the theorem needs the soft limit to be nonzero, not positive.
4. **So the dynamical nonlocality does not decide the question.** If a helicity-two mode on a sprinkling obeyed an operator of the kind in [3] and carried a covariant conserved stress tensor, the theorem would forbid it exactly as in a local theory. Among the routes considered here, an escape needs one of: a Lorentz violation not intrinsic to the sprinkling, which [1] does not exclude; no covariant stress tensor because the mode is a gauge field (general relativity's own route, which needs the linearised gauge symmetry to be shown on sprinklings), or the stronger nonlocality of [5] and [6]. None has been shown; `survey/causal-sets/graviton-spin2.md` records that no graviton has been identified at all.

```check
import math
# weights about the momentum axis: a symmetric tensor has |m| <= 2, the states give 2s
vector = (-1, 0, 0, 1)
tensor = {a + b for a in vector for b in vector}
near(max(abs(m) for m in tensor), 2, rel=0)
near(2 * 2, 4, rel=0)                      # helicity 2: phase weight 4 > 2, so the element vanishes
# a boost along x with rapidity 0.7 keeps k.k = 0, so any operator f(k.k) has the same massless shell in every frame
ch, sh = math.cosh(0.7), math.sinh(0.7)
w, kx, ky = 5.0, 3.0, 4.0                  # w^2 = kx^2 + ky^2
w2, kx2 = ch * w + sh * kx, sh * w + ch * kx
near(w2 * w2, kx2 * kx2 + ky * ky, rel=1e-12)
# contrast: w = k^2 is not kept by the same boost
w, kx = 9.0, 3.0
w2, kx2 = ch * w + sh * kx, sh * w + ch * kx
near(w2 / kx2**2, 0.121, rel=0.01)         # not 1
```

## What it assumes
- The theorem as stated in `constraints/weinberg-witten.md`, with [4]'s proof. I read [4]'s Sec. 2 and the closing remarks, not its improved theorem in Sec. 3.
- That a graviton on a causal set, if there is one, would inherit the kind of nonlocality found for the scalar field. No source says so; [3] treats scalars only.
- Statements about [3] concern its averaged, free theory. A single sprinkling fluctuates about the mean, and [2] introduces a second, longer nonlocality length to control that.

## What it leaves open
- A stress tensor for the nonlocal scalar theory of [3], and whether it is conserved and covariant: not constructed here or, as far as I found, elsewhere.
- Whether causal-set kinematics is local in the sense [6] defines. [6] lists causal sets beside the approaches it does not constrain, without argument.
- The step the bar needs: a helicity-two excitation on a sprinkling and its gauge symmetry. Nothing here supplies it, so the survey verdict does not move.
- One web search (6 December 2026) for the theorem together with nonlocal Lorentz-invariant theories or causal sets found [4]–[6] and nothing on causal sets.

## Sources
1. Bombelli, Henson & Sorkin 2006, "Discreteness without symmetry breaking: a theorem", arXiv:gr-qc/0605006. **Opened** in part (abstract, the example in Sec. 3).
2. Benincasa & Dowker 2010, "The Scalar Curvature of a Causal Set", arXiv:1001.2725. **Opened** in part (abstract, first two pages, the passage defining the action).
3. Belenchia, Benincasa & Liberati 2014, "Nonlocal Scalar Quantum Field Theory from Causal Sets", arXiv:1411.6513. **Opened** in part (abstract, Sec. 1, the four-dimensional solution in Sec. 5, Sec. 6).
4. Porrati 2008, "Universal Limits on Massless High-Spin Particles", arXiv:0804.4672. **Opened** in part (Sec. 2 from the locality question to the end of the proof; closing remarks of Sec. 4).
5. Carlip 2012, "Challenges for Emergent Gravity", arXiv:1207.2504. Review. **Opened** in part (the subsection on the theorem in Sec. 3).
6. Marolf 2014, "Emergent Gravity requires (kinematic) non-locality", arXiv:1409.2509. **Opened** in part (abstract, introduction, first definition, Sec. 3).
7. Sorkin 2007, "Does Locality Fail at Intermediate Length-Scales?", arXiv:gr-qc/0703099. **Abstract opened.**