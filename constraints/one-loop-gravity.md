# One-loop gravity, with and without matter

- id: one-loop-gravity
- kind: established-calculation
- status: reviewed

## Statement
One-loop counter-Lagrangians from [1], in its units (gravitational coupling set to one; action √g(−R − ½ ∂φ∂φ)); 1/ε is the pole of dimensional regularisation at four dimensions.

- **Pure gravity:** ΔL = (√g/ε) [ (1/120) R² + (7/20) R_{αβ}R^{αβ} ] (Eq. 5.24). On shell, R_{μν} = 0, so **ΔL = 0** (Eq. 6.6): finite.
- **Gravity with a minimally coupled scalar:** using the equations of motion, **ΔL = (√g/ε) (203/80) R²** (Eq. 6.5). This term is not in the action, and [1] calls it of the non-renormalisable type.

## Why it constrains quantum gravity
Our universe has matter, so the pure-gravity result is not enough: [1]'s scalar theory already needs a new counterterm at one loop. A theory must supply what replaces it, or make the sum of contributions finite (judgment).

## Sources
1. 't Hooft & Veltman 1974, "One-loop divergencies in the theory of gravitation", Ann. Inst. H. Poincaré A 20, 69–94, [Numdam](https://www.numdam.org/item/AIHPA_1974__20_1_69_0/), Eqs. 5.22–5.24, 6.3–6.6, Secs. 7–8. **Opened.**
2. Deser 1999, "Infinities in Quantum Gravities", arXiv:gr-qc/9911073, section on D = 4 gravity. Review. **Opened.**
3. Deser & van Nieuwenhuizen 1974, Phys. Rev. D 10, 401 and 411 (gravity with Maxwell and Dirac fields). **Not opened**; reported from [2].
4. Bern et al. 2015, arXiv:1507.06118v1, Introduction, Eq. 5. **Opened.**

## Assumptions and scope
- Einstein–Hilbert action, no cosmological constant, four dimensions, background-field method and dimensional regularisation.
- **Pure gravity:** [1] says its result depends crucially on an identity true only in four dimensions: the integrated Gauss–Bonnet combination vanishes up to a total derivative. [4] adds that this needs a topologically trivial background.
- **Field redefinition:** the off-shell pole is not zero. It is removed by redefining the metric, which leaves scattering amplitudes unchanged.
- **Matter:** [1] treats one scalar. [2] says matter of spin 0, ½ or 1 gives non-absorbable infinities at one loop.
- **External states:** [4] says amplitudes with only external gravitons stay finite at one loop even with matter. The divergence appears with external matter.

## How a theory is tested against it
- **Low-energy agreement:** its one-loop graviton amplitudes should contain general relativity's non-analytic (logarithmic) terms, with its own light matter content.
- **Passes as a completion:** with matter included, external-matter amplitudes are finite, or their counterterms follow from finitely many inputs.
- **Fails:** it claims that minimally coupled Einstein gravity with a scalar, treated perturbatively, is renormalisable.
- **Partial:** showing finiteness for pure gravity only does not count.

## Caveats
- **Improved coupling:** [1] tried adding aRφ² with a = 1/12. It helps only with some divergences; others remain at second order in the gravitational coupling. [1] says it is less than sure there is no way out.
- **Coefficient:** 203/80 is for that action and field content. Other matter gives other numbers.
- **Supersymmetry:** [2] says supergravity's counterterms at this order can be absorbed, an exception to the rule for matter.
- **Sources:** [3] was not opened, so the spin-½ and spin-1 cases rest on [2].
- **Settled:** I found no dispute over the two statements. Pure gravity fails at two loops; see `two-loop-divergence`.
