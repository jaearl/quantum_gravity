# zero-action-gravity x equivalence-principle

- verdict: consistent
- framework: zero-action-gravity, revision 5

## Basis
`proposals/zero-action-gravity/proposal.md`, "What it has been checked against", groups this test with one other: "`gw-speed`, `equivalence-principle`: inputs (assumption 5)", with assumption 5: "All matter sits on one metric: Lorentz invariance and universal coupling are inputs"; assumption 6 adds "The hidden scalars are free, minimally coupled, and were never in the Standard Model's heat bath. Being free keeps them clear of fifth-force and equivalence-principle tests" Rule 2 integrates matter with "S_m the matter action only" on one metric g, so every species couples to the same metric by construction. No Eötvös parameter is computed anywhere in the repository. `attacks/codinhood-7.md` took up the hidden species' visibility: its Sec. 1 finds that the hidden species escape cosmological limits only if never thermalised ("as for purely gravitational coupling") or heavy, and lists "fifth-force limits" under "Not tried". No attack reports a conflict. Not derived, ingredients present, nothing conflicting: **consistent**.

## What the test asks
`constraints/equivalence-principle.md`: find every light field coupled to ordinary matter, compute its charge per unit mass for Ti and Pt alloys, and the resulting η. Pass: η(Ti, Pt) within about ±3 × 10⁻¹⁵, and η(Be, Ti), η(Be, Al) within the torsion-balance errors. The entry adds, as judgment, that a theory with only universal metric coupling passes automatically.

## Does it get past the published stopping point
No. `synthesis/equivalence-principle.md`, point 2: "Universal coupling to the metric is put in, not derived", and a new theory "must derive universal coupling at long distance without putting minimal coupling into the action". Here it is put in, and the proposal says so. The synthesis also asks for a list of every light field coupled to ordinary matter and a demonstration that loops do not generate species-dependent couplings. The framework's list is not empty in the way the proposal's sentence suggests (my judgment, from the files cited):

- **Hidden species.** Prediction 1 needs 67 to 110 hidden minimal scalars beyond the Standard Model with right-handed neutrinos, or 70 at g = 16 (`attacks/codinhood-5.md`, Sec. 3). They are "light", meaning below 1/ℓ, and some may be massless. Under assumption 6 none can be exchanged singly: the sign flip of each field is a symmetry of the whole rule (`development/hidden-scalar-couplings.md`, Steps 1–2). They are exchanged in pairs through the metric, which sees a body's mass alone, so η = 0 from this source at this order (Steps 3–4). A direct coupling to Standard Model fields, which assumption 6 excludes, is what this test would catch.
- **Curvature couplings.** Each scalar has its own ξ (rule 1), and the no-new-field option needs a Higgs ξ below −2.06 to −3.4. A ξRφ² term is a non-minimal coupling. Its effect on free fall of laboratory bodies is not estimated in the repository.

## What would change the verdict
- **Up to partial or reproduces:** the size of any effect on η from the Higgs ξ, and universal coupling of ordinary matter derived, not assumed (assumption 5). The hidden scalars' share is done.
- **Down to in-tension:** a calculation showing that a hidden massless scalar acquires a coupling to nucleons or electrons that gives η(Ti, Pt) above 3 × 10⁻¹⁵.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 5), `development/hidden-scalar-couplings.md` (Result, Steps 1–4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/equivalence-principle.md` (Statement and test sections), `synthesis/equivalence-principle.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
