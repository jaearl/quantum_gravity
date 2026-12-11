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
- `partial/seven-loop-one-operator.md` (reduction, speculative): by Beisert et al. 2010 the seven-loop question in four dimensions is the coefficient of one operator, D⁸R⁴; by dimension counting the four- and five-loop critical dimensions 11/2 and 24/5 lie on that operator's line D = 2 + 14/L, which reaches 4 at L = 7. The coefficient is not addressed.
- `partial/five-loop-paper-on-seven-loops.md` (literature, speculative): Bern et al. 2018 opened past the introduction. Five loops: finite in D = 22/5, divergent in D = 24/5 with coefficient −17.9 (reproduced) and no hidden cancellation; the paper says this D⁸R⁴ divergence does not transfer to seven loops in D = 4, and names two routes to the six- and seven-loop critical dimensions, one of them a conjecture.
- [n5-four-loop-precedent](partial/n5-four-loop-precedent.md): literature; N = 5 is finite at four loops although ∇²R⁴ of the same family is allowed (Bern, Davies & Dennen 2014); the explanation is disputed (Freedman, Kallosh & Yamada 2018 against Kallosh & Yamada 2023), and the five-loop N = 8 calculation saw no such cancellation in ∇⁸R⁴ at D = 24/5.
- [four-dimensional-cut-cancellations](partial/four-dimensional-cut-cancellations.md): literature; the cut-level evidence opened (Edison, Herrmann, Parra-Martinez & Trnka 2019; Herrmann & Trnka 2018): N = 8 unitarity cuts through seven loops fall off one power faster in D = 4 than in general D, where a squared Gram determinant vanishes; no such cancellation in general D, consistent with the five-loop D_c = 24/5 result; the authors draw no conclusion about the integrated divergence, and at seven loops the integrand is no longer fixed by cuts.
- [nonlinear-supersymmetry-argument](partial/nonlinear-supersymmetry-argument.md): literature; the "for finiteness" papers opened (Kallosh & Yamada 2023, Günaydin & Kallosh 2018, Kallosh 2023): the argument is conditional (a seven-loop divergence would make the deformed theory BRST inconsistent, not zero by calculation); the same reasoning meets divergences below the critical loop order in maximal supergravity in d = 5 to 9, so d = 4 needs a further premise; the seven-loop step rests on the claim that nonlinear harmonic superspace is inconsistent, with no reply found.
- [string-theory-seven-loop-prediction](partial/string-theory-seven-loop-prediction.md): literature; the string-theory argument opened (Green, Russo & Vanhove 2010; Björnsson & Green 2010): ∂⁸R⁴ unprotected beyond four loops, so D_c = 2 + 14/L, predicting 24/5 at five loops (later computed) and a seven-loop divergence in D = 4; the step beyond five loops is a sketch, and Karlsson 2014 challenges its pure-spinor counting (no four-point 1PI structure beyond six loops), with no reply found.

## How to contribute
Open the five-loop paper beyond its introduction and record what it says the seven-loop question needs; source checks that open the papers marked abstract-only in the survey cell; the arguments for and against a seven-loop counterterm (Bossard, Howe, Stelle & Vanhove 2011; Kallosh 2011); a step of a calculation.
