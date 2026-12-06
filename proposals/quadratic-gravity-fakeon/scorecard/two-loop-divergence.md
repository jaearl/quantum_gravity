# quadratic-gravity-fakeon x two-loop-divergence

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` ("What it has been checked against") says the action is "renormalisable by power counting, so divergences have the form of terms already in the action and no curvature-cubed counterterm is needed", argued from Anselmi [1]. [1] states it for this Lagrangian [1, Eq. 6.1]: the theory "satisfies the locality of counterterms and is renormalizable by power counting" [1, abstract], and the purely-virtual rule does not alter ultraviolet divergences [1, before Eq. 2.2]. The calculation below is the power counting itself. It is **partial**: the ultraviolet half of the test is derived at the level of the superficial degree, with the all-orders proof left to [1] and to Stelle [2, not opened]; the low-energy half is not derived; no two-loop amplitude of this theory is computed here or, as far as I found, anywhere.

## What the test asks
`constraints/two-loop-divergence.md`: as a completion, the theory "fixes the R³ coefficient and all later ones from finitely many inputs"; at low energy its two-loop four-graviton amplitude has general relativity's dependence on ln μ², "or its counterpart in the theory's own logarithms".

## Calculation
A diagram with L loops, I internal lines and V vertices has L = I − V + 1. With propagators falling as p⁻ⁿ and vertices growing as pⁿ, the superficial degree is

$$D = 4L - nI + nV = 4L - n(L - 1).$$

Einstein's action has n = 2: D = 2L + 2, so two loops allow dimension six, which is the R³ term of the test. This action has n = 4: D = 4 at every L. Counterterms then have dimension four at most: the cosmological term, R, R² and C², all in the action with their four inputs. An R³ divergence has D = 6 and cannot appear at any order.

```check
D = lambda L, n: 4 * L - n * (L - 1)
assert [D(L, 2) for L in (1, 2, 3)] == [4, 6, 8]          # Einstein: R^2 at one loop, R^3 at two, R^4 at three
assert all(D(L, 4) == 4 for L in range(1, 9))             # quadratic gravity: dimension four at every order
assert D(2, 2) == 6 and D(2, 4) < 6                       # the test's counterterm is excluded
for L in (1, 2, 5):                                       # L = I - V + 1, checked for one choice of V per L
    V = L - 1 + 1; I = L + V - 1
    assert 4 * L - 4 * I + 4 * V == 4
```

## Does it get past the published stopping point
On point 2 of `synthesis/two-loop-divergence.md` ("the ultraviolet answer holds only in a restricted setting, or is unproved"): the answer here needs no supersymmetry, truncation or lattice, and holds with the observed matter. Its restriction is different: perturbation theory, and unitarity shown for zero cosmological constant [1, abstract]. Not on point 1: the low-energy ln μ² coefficient is not computed. Below m_χ the logarithm must be cut off at m_χ or m_φ in place of μ (my judgment, by decoupling); the finite R³ coefficient that results is fixed by the inputs but nobody has computed it.

The repository adds the power counting written out and the comparison; the result is Stelle's.

## What would change the verdict
- **To reproduces:** the two-loop identical-helicity four-graviton amplitude of this theory below m_χ, with its logarithm's coefficient shown equal to −K(N_b − N_f)/8 and μ replaced by the heavy masses.
- **To consistent:** a reviewer requiring the all-orders proof to be opened.
- **To in-tension:** attack 3410 finding that the prescription spoils locality of counterterms at two loops.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `constraints/two-loop-divergence.md`; `synthesis/two-loop-divergence.md`; `project/framework-cell.md`.
1. Anselmi 2017, "On the quantum field theory of the gravitational interactions", arXiv:1704.07728. **Opened** in part (ar5iv): abstract, introduction, the paragraph before Eq. 2.2, Eqs. 6.1, 6.2.
2. Stelle 1977, Phys. Rev. D 16, 953. **Not opened**; as described in [1].
- Disclosure: I wrote the proposal. The project checker was not run.
