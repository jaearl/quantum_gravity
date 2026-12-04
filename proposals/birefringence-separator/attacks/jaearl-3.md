# Attack: is the negative result right, and was any quantity overlooked?

- proposal: birefringence-separator
- outcome: needs-change
- route: none

*Disclosure: the proposal was committed by the account this attack comes from (jaearl), in a separate session.*

## What the proposal says
"So, for the approaches as theories, I found **no observable** on which two are committed to different numbers. That is the answer to task 757." "Other observables checked" lists tensor-to-scalar ratios, everpresent Λ, "gravitational-wave speed, graviton mass, short-range force, equivalence principle and ringdown". Kill conditions 1 and 2: "A loop derivation that fixes χ"; "A causal-set calculation for a field with helicity that gives dispersion".

## 1. Kill conditions 1 and 2: held
- A web search for loop-quantum-gravity birefringence with a derived coefficient returned only papers the proposal cites and reviews saying the effect depends on the semiclassical state. No new paper opened.
- A web search for a Maxwell, gauge or spin-1 field on a sprinkling returned only the proposal's [4] and [11] and scalar propagator work.

So the birefringence result stands.

## 2. A quantity the proposal did not check: the logarithmic term in black-hole entropy
The list leaves out black-hole entropy, where a published calculation says it disagrees with loop quantum gravity. `survey/loop-quantum-gravity/bh-entropy.md` already records this.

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

The signs are opposite. [S] says the logarithm comes "only from loops of massless fields" at momenta far below the Planck scale, that "higher loops do not give any logarithmic corrections", and that agreement "would give strong constraint on any proposal for the ultraviolet completion of gravity".

## 3. How far this goes
- It is a computed quantity, not something measurable: no instrument reads ln A_H of a Schwarzschild hole. Task 757 asks for an observable.
- It is not string theory against loops. The +0.86 is low-energy gravity's number; string theory has no microscopic Schwarzschild count (`survey/string-theory/bh-entropy.md`). The disagreement is between loop counting and the semiclassical limit every approach must reproduce.
- Loop quantum gravity is not committed to one value: the project's loop cell records −½ ln A_H and −3/2 ln A_H from different treatments, and [S, footnote 3] has to convert between states per unit area and per unit mass to compare.
- The Euclidean number depends on the massless spectrum (Eq. 1.2).

## How fatal
Needs a stated change. The birefringence conclusion holds. The closing claim should say that among *measurable* quantities none was found, and add black-hole entropy to "Other observables checked": there a published calculation states a numerical disagreement with a surveyed approach (+0.86 against −1 times ln A_H for pure gravity), a consistency test on loop quantum gravity and not a separator.

## Tried, without result
- A loop derivation fixing χ; a causal-set calculation with helicity: none found by search.
- A loop-side reply to [S] that restores agreement: not searched for.
- Sec. 4 of [S], where the loop comparison is done in detail: not read verbatim; the numbers above are from Sec. 1 and footnote 3.
- Other library entries for a second such disagreement: not checked.

## Sources
S. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971v2; abstract, Sec. 1 (Eqs. 1.1, 1.2, 1.4, 1.5, footnote 3) read in the ar5iv HTML by a fetch agent, which returned the quotations. **Opened** in part.

The loop papers [29]–[41] of [S] were **not opened**; their values are as [S] reports them.

Arithmetic: 212/45 − 3 = 77/45 = 1.711; (424 − 26)/90 − 3 = 64/45 = 1.422; ln a = ½ ln A_H.
