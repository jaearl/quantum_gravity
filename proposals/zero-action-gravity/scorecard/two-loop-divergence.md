# zero-action-gravity x two-loop-divergence

- verdict: not-addressed
- framework: zero-action-gravity, revision 3

## Basis
`proposals/zero-action-gravity/proposal.md` does not name this test; it falls under "The rest: not yet checked". Rule 2 integrates the metric "at one loop" and says the rule "is a 1/N expansion, defined to this order only". No file treats a two-loop amplitude, the R³ term or the logarithm the entry asks about; none of the attacks (`attacks/codinhood-1.md` to `-7.md`) goes beyond one loop (attack 5 lists "two loops" under "Not tried"). Nothing in the repository says what the framework gives.

The framework does not make the claim the entry counts as a fail. It is not plain perturbative general relativity presented as fundamental and renormalisable: it keeps a finite covariant cutoff, "claims nothing at momenta |Q| ≥ 1/ℓ" (assumption 2), and its requirements line says "the cutoff is not a theory".

## What the test asks
`constraints/two-loop-divergence.md`: agree at low energy (the two-loop four-graviton amplitude has general relativity's dependence on ln μ², or its counterpart); or pass as a completion (finite amplitudes, or the R³ coefficient and all later ones fixed from finitely many inputs).

## Does it get past the published stopping point
No. `synthesis/two-loop-divergence.md`:

1. **Nobody checks the low-energy criterion.** Not checked here.
2. **The ultraviolet answer holds only in a restricted setting, or is unproved.** The framework offers no ultraviolet answer.
3. **Where discreteness or a lattice removes divergences, removing the cutoff is the open step.** This is the framework's situation exactly: divergences are replaced by powers and logarithms of ℓ, and ℓ "stands for some Lorentz-invariant structure … not given". The synthesis requires: "If finiteness comes from a lattice, discreteness or cutoff, must show a continuum limit exists with physics held fixed." The framework does not propose to remove ℓ; it is a physical scale near the Planck length, so the question becomes what the structure at ℓ is (kill condition 4).

## What the framework would have to compute
My arithmetic on the synthesis's formula; it supports no verdict. The synthesis gives the two-loop ln μ² coefficient of the identical-helicity four-graviton amplitude as −K(N_b − N_f)/8 for the light states.

```check
# helicity states; SM + 3 right-handed neutrinos: 4 scalars, 48 Weyl fermions, 12 vectors; graviton 2
Nb_sm, Nf = 4 + 2 * 12 + 2, 2 * 48
assert (Nb_sm, Nf, Nb_sm - Nf) == (30, 96, -66)
Nb = Nb_sm + 70                              # with 70 hidden minimal scalars (g = 16, attack 5)
assert Nb - Nf == 4
assert (Nb_sm + 110) - Nf == 44              # with 110 (g = 46)
```

If all of these states were light at the scale probed, the hidden scalars would move N_b − N_f from −66 to +4 (or +44), changing the coefficient's sign and size. So the framework's required content gives this coefficient a value different from the Standard Model's, computable once the masses are stated.

- **The R³ term.** By analogy with the C² and R² terms, matter loops with the cutoff induce a finite R³ coefficient of order N ℓ² times a number fixed by the content (my judgment). The task is to compute it and say whether the metric's two-loop contribution, the entry's 209/1440 structure (209/2880 in the Goroff–Sagnotti normalisation), is then suppressed by 1/N relative to it.

## What would change the verdict
- **To consistent:** the rule defined at the next order in 1/N, with a statement of which terms it generates.
- **To partial:** the induced R³ coefficient from matter loops for the framework's content.
- **To reproduces:** the two-loop ln μ² coefficient for its light states, and every higher coefficient shown to be fixed by the content and ℓ.
- **To in-tension:** a two-loop term whose coefficient depends on a new input beyond the content and ℓ, at each order a new one.

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 3)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/two-loop-divergence.md` (Statement and test sections), `synthesis/two-loop-divergence.md` (shared failures and requirements), `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
- Corrected at commit, from review 704 (jaearl): the entry prints 209/1440 (the submission said 209/2880, the same result in another normalisation), and item 3's heading now quotes the synthesis.
