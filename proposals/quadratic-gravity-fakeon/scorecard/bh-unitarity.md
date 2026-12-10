# quadratic-gravity-fakeon x bh-unitarity

- verdict: not-addressed
- framework: quadratic-gravity-fakeon, revision 1

## Basis
`proposals/quadratic-gravity-fakeon/proposal.md` lists "Black-hole tests: not checked", has no account of a hole's states (requirement 7, "not met") and no non-perturbative definition (rule 4, "not done"). Its one statement that bears on the test is perturbative: with zero cosmological constant "the S matrix is unitary" [1, abstract]. That is a statement about scattering order by order about flat space. A black hole is not reached at any finite order, so the statement does not give S_R(t) or a final state, and the proposal's kill condition 4 names black-hole formation as the place where the purely-virtual rule could fail. Nothing in the repository derives an entropy curve. **Not-addressed.**

## What the test asks
`constraints/bh-unitarity.md`: derive S_R(t) returning to zero, with a mechanism, for a hole that evaporates fully; or a definite mixed final state with consistent low-energy physics. Fail: "assumes unitarity or information loss and calls it a result."

## Calculation
One scale, to say where the question becomes specific to this framework. Hawking's temperature reaches m_χ when the hole's mass has fallen to M = M_Pl²/(8π m_χ), at most 8.2 × 10²³ GeV, 1.5 grams. Above that mass the evaporation is that of general relativity with the Standard Model, and whatever resolves the information problem there is not something this action adds. Below it, quanta of energy m_φ and virtual χ exchange enter, and the horizon radius is 1/(4π m_χ), inside the range 1/m_χ, where Stelle's theory is known to have static holes other than Schwarzschild's (from memory, not opened). The Page time is reached long before: at half the initial entropy, when the mass is 0.71 of the initial mass.

```check
from math import pi, sqrt
MP, mchi = 1.2209e19, 7.2e12
M = MP ** 2 / (8 * pi * mchi)
assert abs(M / 8.2e23 - 1) < 0.02 and abs(M * 1.7827e-27 / 1.5e-3 - 1) < 0.03      # kg
r_h = 2 * M / MP ** 2                                # horizon radius in 1/GeV
assert abs(r_h * mchi - 1 / (4 * pi)) < 1e-12
assert abs(sqrt(0.5) - 0.71) < 0.005                 # S proportional to M^2: half the entropy at 0.71 M
```

## Does it get past the published stopping point
No. `synthesis/bh-unitarity.md` asks for S_R(t) in asymptotically flat four dimensions without assuming the island formula, a statement of what a black hole is in the theory's variables, the endpoint, and which assumption of the firewall argument is given up. None is supplied. One relevant property is stated and not developed: the framework gives up microcausality at times below 9 × 10⁻³⁸ s (proposal, "Numbers"), and locality is one of the firewall argument's assumptions. Whether a violation at that scale can matter for a horizon of astrophysical size is not examined (my guess: not without a mechanism that accumulates it).

The repository adds nothing to published work here.

## What would change the verdict
- **To partial:** an entropy curve from a calculation in this theory, even in a toy setting; or a proof that the unitary S matrix extends to processes that form and evaporate a hole.
- **To in-tension:** χ appearing as a state in collapse (kill condition 4), or the endpoint below 1.5 grams being a remnant the theory cannot accommodate.

## Sources
- `proposals/quadratic-gravity-fakeon/proposal.md` (revision 1); `constraints/bh-unitarity.md`; `synthesis/bh-unitarity.md`; `project/framework-cell.md`.
1. Anselmi 2017, arXiv:1704.07728. **Opened** in part (ar5iv): abstract, introduction.
- Disclosure: I wrote the proposal. The project checker was not run.
