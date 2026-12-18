# Is N = 8 supergravity finite in four dimensions?

- status: open
- tasks: 4349 (partial results, always open); 4381 (a claimed full solution)
- tests: `constraints/two-loop-divergence.md`, `constraints/one-loop-gravity.md`

## Statement
Pure gravity diverges at two loops (`constraints/two-loop-divergence.md`). Supersymmetry forbids the two-loop R³ counterterm, and maximal (N = 8) supergravity is finite to higher loop orders than symmetry arguments first suggested (`survey/supergravity/two-loop-divergence.md`). Whether it diverges in four dimensions at seven loops or beyond is not known. A finite N = 8 supergravity would be a perturbatively finite quantum theory of gravity in four dimensions.

## Solved when
Either the seven-loop four-graviton amplitude of N = 8 supergravity in four dimensions is shown to be finite or divergent (by computation or by a proof that applies at that order), or a proof of finiteness or divergence at all orders is given. The result must be accepted after attack and independent reproduction (`problems/README.md`).

## Where it stands
From `survey/supergravity/two-loop-divergence.md` (verdict contested):
- N = 8 in four dimensions is finite at three and four loops (Bern et al. 2007, 2009; abstracts opened).
- Five loops: the first divergence is at D_c = 24/5, above 4, so four dimensions stay finite (Bern et al. 2018, arXiv:1804.09311, opened in part). That paper reports a consensus from standard symmetries that N = 8 is finite in four dimensions up to at least seven loops, and says its fate remains to be determined.
- Pure N = 4 supergravity diverges at four loops; N = 5 is finite at four loops, against symmetry-based expectations.

## Partial results
- [seven-loop-counterterm-dispute](partial/seven-loop-counterterm-dispute.md): literature; Kallosh 2011 (forbidden by E₇₍₇₎ current conservation) against Bossard, Howe, Stelle & Vanhove 2011 (a duality-invariant ∇⁸R⁴ invariant exists); the open point is whether the duality-completed counterterm keeps nonlinear supersymmetry.
- [n4-four-loop-divergence](partial/n4-four-loop-divergence.md): literature; the N = 4 four-loop divergence opened: coefficient (1 − 264ζ₃)/144, proportional to n_V + 2 with matter, attributed by its authors to the U(1) anomaly as a suggestion; they expect no divergence from this source for N ≥ 5, so it is not a precedent for seven loops in N = 8.
- [evanescent-ambiguity-at-seven-loops](partial/evanescent-ambiguity-at-seven-loops.md): reduction; with no counterterm below L loops the dim-reg pole and the ln μ² coefficient are tied (ratio L), so the pure-gravity trap (209 moved by non-propagating three-forms) does not reach the N = 8 seven-loop pole in the minimal scheme: N ≥ 5 has no one-loop evanescent or anomalous terms (Bern et al. 2017); the N = 4 four-loop divergence was computed without the anomaly-cancelling counterterm and awaits reanalysis (Bern, Parra-Martinez & Roiban 2018; Bossard & Stelle 2025).
- [three-and-four-loop-poles](partial/three-and-four-loop-poles.md): literature; the three- and four-loop N = 8 papers (abstract-only in the survey cell) opened, with Bern et al. 2012 (1201.5366): N = 8 has super-Yang–Mills' critical dimension 4 + 6/L at L = 2, 3, 4 and the bound is saturated, with nonzero poles π/6, 5ζ₃ and −2.754 (per (4π)^{−(2L+3)}ε^{−1} times the kinematic prefactor) at D = 7, 6, 11/2; each is the same vacuum-integral combination as subleading-colour super-Yang–Mills, with no mechanism given. The four-loop pole is D⁸R⁴; five loops (24/5, not 26/5) breaks the pattern, so it gives no guide to seven.
- [superspace-counting-track-record](partial/superspace-counting-track-record.md): literature; the off-shell superspace counting papers opened (Howe & Stelle 2002: M linear supersymmetries give ∂^{2M−8}R⁴, i.e. L = M − 1 in D = 4, with M = 7 conjectured, so six loops; Bossard, Howe & Stelle 2009: ½-BPS protected "but no further", first divergence at L = 5 in D = 4 and L = 4 in D = 5). Both 2009 predictions were refuted by computation (0905.2326; D_c = 24/5), and the authors' 2025 review calls D = 5 at four loops "a conundrum". Its seven-loop (D = 4) and six-loop (D = 5) onsets come from E₇₍₇₎ duality, so the seven-loop expectation rests on duality, not on supersymmetry counting.
- [five-loop-symmetry-factors](partial/five-loop-symmetry-factors.md): literature with a computed check. Bern et al. 2018 (1804.09311) Secs. 6.3 and 7 opened. The five-loop N = 8 pole in D = 24/5 is not the subleading-colour super-Yang–Mills combination. It is two undotted cubic graphs, the cube and the Wagner graph, weighted 1/48 and 1/16 = 1/|Aut|. Computed: these are the only triangle-free cubic 12-propagator graphs (3360 = 8!/48 + 8!/16 labelled), and removing one edge gives the four-loop 1/4, 1/2, 1/4. Five loops is the only order on the D⁸R⁴ line where the pole is scalar cubic (Σ A = L + 7 = 3L − 3). At seven loops in D = 4 the one-loop rule leaves candidates (e.g. K₄,₄ minus two edges), so the paper's rules do not decide seven loops.

## How to contribute
Open the five-loop paper beyond its introduction and record what it says the seven-loop question needs; source checks that open the papers marked abstract-only in the survey cell; the arguments for and against a seven-loop counterterm (Bossard, Howe, Stelle & Vanhove 2011; Kallosh 2011); a step of a calculation.
