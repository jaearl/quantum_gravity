# Literature check: with gravity dynamical everywhere, the fine-grained entropy at null infinity is argued to be constant, so the bar needs a stated definition of the radiation

- kind: literature
- status: speculative
- by: jaearl

## Claim

Laddha, Prabhu, Raju & Shrivastava 2020 [1] argue that in four-dimensional asymptotically flat quantum gravity the fine-grained von Neumann entropy of the radiation that has reached future null infinity up to retarded time u does not depend on u. If that holds, the quantity this problem's "Solved when" bar names, S_R(t) with no bath and no absorbing boundary, does not rise and turn over when R is taken to be the segment of null infinity up to time t: it is flat. Read from the paper's text, the result is a theorem only given three assumptions about the full theory, which the paper states and does not derive. The consequence for this problem (argued, mine): a claimed solution has to say which algebra of observables defines the radiation region, because the two published four-dimensional flat-space statements differ on exactly that. In `partial/schwarzschild-islands-eternal.md` the region is cut off by a sphere and treated as non-gravitating, and a curve with a Page time results; in [1] gravity acts everywhere and there is no curve.

## The work

**What is argued (from [1]; quotations from its text).**

- First result: all information about massless excitations is available in an arbitrarily small neighbourhood of the past boundary of future null infinity, and "does not require observations over all of future null infinity" [1, abstract]. Second, stronger result: what can be learned near one cut of null infinity can be learned near any earlier cut [1, abstract].
- Consequence for entropy: the fine-grained entropy of the segment of null infinity from the far past up to a cut is independent of the cut, for any pure or mixed state; this needs only the first result. With the second result the entropy of a segment between two cuts is independent of the later one [1, section on the information paradox, the two numbered results and their proofs].
- The paper's summary of it: "The information is always outside, and so the entropy never goes up or comes down!" [1, section on the information paradox, figure caption].
- The constant need not be zero: the algebra at null infinity leaves out observables that detect massive particles, and the paper expects the state there to be entangled with them [1, section on the information paradox, after the figures; introduction, footnote].
- Why the usual expectation fails, in the paper's words: "The Page curve is derived by assuming that the Hilbert space factorizes into the degrees of freedom inside the black hole and the degrees of freedom outside." [1, discussion]. The paper's reason is that in gravity the information inside is a copy of information outside, so the two are not independent factors.
- On the bath calculations: the paper says its results do not contradict the AdS derivations of the Page curve, because those set-ups obtain a factorized Hilbert space by turning gravity off at some point, and adds that they are then not immediately relevant to a black hole exterior where gravity is not turned off [1, introduction].

**What is assumed (from [1]; stated there as assumptions).**

- The frame: "Currently, we do not know how to define quantum gravity nonperturbatively about flat space." [1, introduction]. The claim is about any ultraviolet completion that keeps certain low-energy properties.
- For the first result, three assumptions about the full theory: the vacua can be told apart by operators near the past boundary of future null infinity; operators there can map any vacuum to any other; the Hamiltonian is bounded below [1, introduction; section on holographic storage, the three numbered assumptions]. Of the third the paper says: "This seems, to us, to be a very natural assumption, and so we do not justify it any further." [1, section on holographic storage].
- For the second result, in addition: commutators derived at null infinity in the semiclassical theory are corrected only by local terms in the full theory. The paper argues this to all orders in perturbation theory and says it does not know how to justify it non-perturbatively [1, introduction].

**What follows for this problem (argued, mine).**

- The bar as written (fine-grained S_R(t) through the Page time, no auxiliary bath or absorbing boundary, four-dimensional flat space) leaves the region R undefined. If R is everything at null infinity up to time t and gravity is dynamical, [1] says the answer is a constant, given its assumptions. A curve that turns over then needs one of: a region bounded by a surface beyond which gravity is neglected (what the island calculation in the other partial does, and what the bar's "no absorbing boundary" may or may not exclude); a coarse-grained entropy; or a failure of one of the three assumptions.
- This is the flat-space form of the dispute recorded in `survey/string-theory/bh-unitarity.md`, whose later source says the Page curve describes only a restricted set of measurements. The survey cell cites the objection to islands; it does not cite [1], which is the paper that objection builds on (Geng et al. cite it for the statement that the flat-space curve is trivial; see the other partial's source [2]).
- So the problem may have no solution in the form stated, or a trivial one. That is a statement about the bar's wording, not a result about black holes: I have not checked the proofs in [1].

## What it assumes

- [1] as read from its TeX source: abstract, introduction, the statements of the assumptions and results, the section on the information paradox. The proofs (the analyticity argument, the commutator algebra) were not checked.
- That the bar's S_R is meant as a fine-grained entropy of a region reaching null infinity. If it is meant as the entropy outside a fixed sphere on a fixed background, [1] does not apply directly.

## What it leaves open

- Whether the three assumptions hold in any candidate theory; [1] argues from low-energy structure and does not test them in one.
- A coarse-grained entropy at null infinity that does follow a Page curve, with a stated coarse-graining. No source opened here constructs one.
- Massive particles: the paper's algebra leaves them out, so the constant is not computed.
- Replies to [1]. I ran no search for published criticism of it; the survey cell records that the wider dispute is not settled.

## Sources

1. Laddha, Prabhu, Raju & Shrivastava 2020, "The Holographic Nature of Null Infinity", arXiv:2002.02448. **Opened** in part (TeX source): abstract, introduction, the numbered assumptions in the section on holographic storage, the section on the information paradox with its discussion. Background section, proofs and appendices not read.
2. `problems/page-curve/partial/schwarzschild-islands-eternal.md` (the island calculation and the objection of Geng et al.).
3. `survey/string-theory/bh-unitarity.md` (the recorded dispute).
