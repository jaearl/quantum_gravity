# Loop quantum gravity × graviton-spin2

- verdict: contested

## Basis
Loop quantum gravity has no graviton as a starting point; published work computes correlations of metric operators on a semiclassical boundary state and compares them with the graviton propagator of perturbative gravity. Proponents report that the newer spin foam models give the right scaling at lowest order in a vertex expansion and leading order in large spins [4, 10]; the Lorentzian calculation instead reports that its two-point function "exactly matches the one obtained from Lorentzian Regge calculus" in that limit, extending [4] [5, Sec. I]. For [4] the tensor structure matches only after its boundary state's three parameters are fitted, in the limit γ → 0 with γj₀ fixed [4, Sec. 8]. Other published work argues that the same models do not give the desired large-distance propagator unless the vertex is modified [8, 9]. No opened source computes soft-graviton emission or couplings to matter, which is what the entry tests. Published work is split on the propagator itself, so `contested`.

## Sources
1. Rovelli 2006, "Graviton propagator from background-independent quantum gravity", arXiv:gr-qc/0508124v2. **Abstract opened.**
2. Bianchi, Modesto, Rovelli & Speziale 2006, arXiv:gr-qc/0604044v2. **Abstract opened.**
3. Alesci & Rovelli 2007, "The complete LQG propagator: I. Difficulties with the Barrett-Crane vertex", arXiv:0708.0883v1. **Abstract opened.**
4. Bianchi, Magliaro & Perini 2009, "LQG propagator from the new spin foams", arXiv:0905.4082v1, abstract, Secs. 1 and 9. **Opened** in part.
5. Bianchi & Ding 2012, "Lorentzian spinfoam propagator", arXiv:1109.6538v2. **Opened**: abstract, Sec. I, conclusion (task 3506).
6. Rovelli & Zhang 2011, arXiv:1105.0566v1. **Abstract opened.**
7. Nicolai, Peeters & Zamaklar 2005, "Loop quantum gravity: an outside view", arXiv:hep-th/0501114v4. **Abstract opened.**
8. Miković & Vojinović 2011, "Graviton propagator asymptotics and the classical limit of ELPR/FK spin foam models", arXiv:1103.1428v3. Preprint. **Abstract opened.**
9. Miković & Vojinović 2011, "Effective action and semiclassical limit of spin foam models", Class. Quant. Grav. 28, 225004, arXiv:1104.1384v2. **Abstract opened.**
10. Chaharsough Shirazi, Engle & Vilensky 2015, "Hessian and graviton propagator of the proper vertex", arXiv:1511.03644. **Abstract opened.**

## Special cases and limits
- **First results:** [1] computes one component to first order in Euclidean signature, "under a number of approximations". [2] extends this to some components and second-order terms.
- **Failure of the first vertex:** [3] computes the non-diagonal components of the propagator and finds that, under its assumptions, the Barrett–Crane vertex does not give the correct tensorial structure at long distance. It traces this to the vertex's independence of intertwiners (codinhood's source check, task 4026).
- **Newer models:** [4] is Euclidean, with Immirzi parameter between 0 and 1, on a single 4-simplex. [5] needs γ → 0 and j → ∞ with γj fixed, also on a single vertex [5, Sec. I].
- **Interactions:** [6] computes the leading three-point function, consistent with Regge calculus in the limit γ → 0, j → ∞.
- **Missing for the entry:** a massless helicity-±2 state in a Lorentz-invariant S-matrix, the soft pole, and equal couplings to matter. None is in these sources; I did not search further for them.
- The large-spin limit used here has its own dispute; see `gr-limit`.

## Disputes
- **Do the newer models give the right propagator?** [8] says the asymptotics obtained "does not give the desired large-distance asymptotics" for the graviton propagator, and that a redefined vertex does. [9] argues for a modified vertex amplitude. On the other side, [10] finds for the "proper" vertex the same answer as [4]'s model at lowest order, in a stated limit, "consistent with the predictions of linearized gravity". I found no paper answering [8] directly.
- **From outside:** [7], written before [1]–[6], says that connecting with classical gravity and particle physics "remains a major challenge".
- **From inside:** [3] is the proponents' own finding that the first vertex failed.

Verdict changed from `consistent` after review by @codinhood, who found [8]–[10].
