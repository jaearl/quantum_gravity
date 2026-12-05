# zero-action-gravity x bh-unitarity

- verdict: not-addressed
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` names this test only in "`one-loop-gravity`, `hawking-temperature`, `tensor-modes`, `bh-unitarity`: not checked; files under review are not relied on." Rule 4 says "State space: **not constructed**. Time: **not done**", so the framework has no Hilbert space in which a pure or mixed final state could be stated. None of the attacks (`attacks/codinhood-1.md` to `-7.md`) treats evaporation; attack 7 uses a black-hole bound on the number of species, which is a different question. Nothing in the repository says what the framework gives.

## What the test asks
`constraints/bh-unitarity.md`: derive a radiation entropy S_R(t) that returns to zero, with a mechanism, for a hole that evaporates fully; or derive a definite mixed final state and show its low-energy physics consistent. Assuming either outcome is a fail. The cell must say which assumption of the firewall argument is given up.

## Does it get past the published stopping point
No. `synthesis/bh-unitarity.md` finds that no approach derives S_R(t) or a final state from its own dynamics, and that where a Page curve exists the rule giving it is imported. This framework has not started. Three things specific to it would have to be settled (my judgment, no file supports them):

- **The endpoint.** The framework "claims nothing at momenta |Q| ≥ 1/ℓ" (assumption 2), and ℓ is 1.7 Planck lengths in the table's last row. A hole of radius near ℓ is outside the framework, so the endpoint the synthesis asks for cannot be stated without the structure at ℓ, which is "not given".
- **Unitarity of the metric sector.** The fourth attack finds complex poles above the cutoff for every content tried (proposal, "The propagator"). Whether evolution below the cutoff is unitary is not shown.
- **Many species.** The condition needs some 70 to 110 hidden light species (prediction 1; attack 5). Each adds to the Hawking flux, so lifetimes and the Page time change by a computable factor; not computed.

## What would change the verdict
- **To consistent:** a development file constructing the state space and showing that evolution below 1/ℓ is unitary at the order of the 1/N expansion used.
- **To partial:** S_R(t) derived for a hole much larger than ℓ, with the endpoint stated as outside the framework.
- **To in-tension:** a calculation showing that the complex poles, or the constraint T_μν − ¼ g_μν T = 0 on states, make the evolution non-unitary at momenta below 1/ℓ.

The first task is the state space; without it no version of this test can be run.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/bh-unitarity.md` (Statement and test sections), `synthesis/bh-unitarity.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
