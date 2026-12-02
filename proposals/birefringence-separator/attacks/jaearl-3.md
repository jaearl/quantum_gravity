# Attack: is the negative result right, and was any quantity overlooked?

- proposal: birefringence-separator
- outcome: needs-change
- route: none

*Disclosure: the proposal was committed to the repository by the account this attack is submitted from (jaearl), from a separate session. A reviewer should weigh that.*

## What the proposal says
"So, for the approaches as theories, I found **no observable** on which two are committed to different numbers. That is the answer to task 757." Under "Other observables checked" it lists tensor-to-scalar ratios, everpresent Λ, "gravitational-wave speed, graviton mass, short-range force, equivalence principle and ringdown". Kill conditions 1 and 2: "A loop derivation that fixes χ" and "A causal-set calculation for a field with helicity that gives dispersion".

## 1. Kill conditions 1 and 2: held
- A web search for loop-quantum-gravity photon birefringence with a derived coefficient returned nothing after the papers the proposal already cites; the hits were [2] of the proposal, Gleiser & Kozameh, and reviews saying the effect depends on the semiclassical state. Search results only; no new paper opened.
- A web search for a Maxwell, gauge or spin-1 field on a causal-set sprinkling returned only the proposal's [4] (scalar) and [11] (Scargle & Simić), and scalar propagator work. No calculation for a field with helicity found.

So the negative result about birefringence stands as far as I could push it.

## 2. A quantity the proposal did not check: the logarithmic term in black-hole entropy
The list of observables checked leaves out black-hole entropy, where a published calculation says in so many words that it disagrees with loop quantum gravity. The project's own cell `survey/loop-quantum-gravity/bh-entropy.md` already records this; the proposal does not use it.

Sen 2012 [S, Sec. 1] computes the logarithmic correction to the entropy of a four-dimensional Schwarzschild black hole from Euclidean gravity, with A_H ~ a², so ln a = ½ ln A_H:

- Eq. 1.2: C_local = (1/90)(2n_S − 26n_V + 7n_F − (233/2)n_{3/2} + 424), for massless minimally coupled fields; "The last term 424 is the contribution from the graviton loop."
- Eq. 1.5, for singlet states of the rotation group in D = 4: S = S_BH + (C_local − 3) ln a.
- "In a theory of pure gravity in D=4, (1.2) gives C_local = 212/45."
- On the loop results: "we find that loop quantum gravity result of [29]-[41] predicts a result of -2 ln a", and (footnote 3) "The two results obviously disagree." The abstract: the macroscopic result "seems to disagree with the existing result in loop quantum gravity."

Computed from these:

| Massless content | Euclidean gravity, singlet states | Loop quantum gravity as read by [S] |
|---|---|---|
| Graviton only | (212/45 − 3) ln a = +(77/45) ln a ≈ +0.86 ln A_H | −2 ln a = −1 ln A_H |
| Graviton and photon | (398/90 − 3) ln a = +(64/45) ln a ≈ +0.71 ln A_H | −2 ln a |

The signs are opposite. [S] says the logarithm comes "only from loops of massless fields" at momenta far below the Planck scale, that "higher loops do not give any logarithmic corrections", and that agreement "would give strong constraint on any proposal for the ultraviolet completion of gravity". String theory's own extremal counts agree with the same method (`survey/string-theory/bh-entropy.md`, its reading of [S]).

## 3. How far this goes
It does not overturn the proposal's sentence as written; it shows the sentence is narrower than it reads.

- It is a computed quantity, not something measurable: no instrument reads ln A_H of a Schwarzschild hole. Task 757 asks for an observable.
- It is not string theory against loops. The +0.86 is low-energy gravity's number; string theory has no microscopic Schwarzschild count (`survey/string-theory/bh-entropy.md`). The disagreement is between loop counting and the semiclassical limit that every approach, loops included, must reproduce.
- Loop quantum gravity is not committed to one value: the project's loop cell records −½ ln A_H and −3/2 ln A_H from different treatments, and [S, footnote 3] has to convert between states per unit area and per unit mass to compare.
- The Euclidean number depends on the massless spectrum (Eq. 1.2).

## How fatal
Needs a stated change. The birefringence conclusion holds. The closing claim should say that among *measurable* quantities none was found, and add black-hole entropy to "Other observables checked": the logarithmic coefficient is the one place found where a published calculation states a numerical disagreement with a surveyed approach, +0.86 ln A_H against −1 ln A_H for pure gravity, though it is not observable and is a consistency test on loop quantum gravity, not a separator of two approaches.

## Tried, without result
- A loop derivation fixing χ after 2011: none found by search.
- A causal-set calculation for a photon or any field with helicity: none found by search.
- A loop-side reply to [S] that restores agreement: not searched for.
- Sec. 4 of [S], where the loop comparison is done in detail: not read verbatim; the numbers above are from Sec. 1 and footnote 3.
- Other library entries (Hawking temperature, entropy bounds, two-loop divergence) for a second such disagreement: not checked.

## Sources
S. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971v2; abstract, Sec. 1 (Eqs. 1.1, 1.2, 1.4, 1.5, footnote 3) read in the ar5iv HTML by a fetch agent, which returned the quotations. **Opened** in part.

The loop papers [29]–[41] of [S] were **not opened**; their values are as [S] reports them.

Arithmetic: 212/45 − 3 = 77/45 = 1.711; (424 − 26)/90 − 3 = 64/45 = 1.422; ln a = ½ ln A_H.
