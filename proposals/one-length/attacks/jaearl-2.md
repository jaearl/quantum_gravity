# Attack: are the numbers right, and has it been said before?

Target: `one-length`. **Outcome: needs a stated change.** The arithmetic holds; one citation and one description need fixing; an uncited 2005 paper by Sorkin already uses one length for horizon entropy and for Λ.

## 1. The numbers (all recomputed)

| Proposal says | Source, as opened | Result |
|---|---|---|
| "α = ½(ℓ_p/ℓ)²" | arXiv:2304.03819 (ar5iv text): Eq. 3.5 δΛ/8πG = (ħ/2)/δV; Eq. 3.6 δΛ = 4π(ℓ_p/ℓ_cs)²/√V; Eq. 3.9 α ≡ ½(ℓ_p/ℓ_cs)²; Eq. 3.13 Λ(x) ~ N(0, 8πα/√V). | holds |
| "535 of 10,000 … fewer than 10 at 0.02" | same paper, Sec. 5.1–5.2: "535/10000", "less than 10 out of 10,000". | holds |
| "0.0085 ± 0.0017 [2, Eq. 4.5]" | arXiv:2307.13743. In the ar5iv copy (v1 text) Eq. 4.5 defines the fraction of seeds that beat ΛCDM, and 0.0085 appears nowhere. In **v2** (HTML, numbered Eq. 11) it is there, with H₀ = 73.27 ± 1.27 and Ω_m0 = 0.58 ± 0.19. | value holds; citation needs the version |
| same α in both papers | v2 Eq. 2: Λ steps by 8πα ξ √(ΔV)/V, the recursion of paper I, Eq. 3.15. | holds |
| "ℓ = 0.603", σ = 0.091 | arXiv:2404.11670 Eq. 43: S = (0.091 ± 0.002)A/ℓ²; Eq. 44: ℓ = (0.603 ± 0.003)ℓ_p. Links: 0.173 ± 0.001 per ℓ² (Eq. 40). | holds |
| "6^(1/4) = 1.57" | arXiv:gr-qc/0606065 Eq. 26, four dimensions. | holds |

Calculations:

- σ = ℓ²/4ℓ_p²: 0.603² / 4 = 0.0909; √6/4 = 0.612. α = 1/(8σ): 1.375 and 0.204. Ratios to 0.0085: 162 and 24. Squares: 26,000 and 580.
- The 0.091 itself, from χ = 1.53 (Eq. 41): entropy per molecule χ/(1 − e^(−χ)) − ln(e^χ − 1) = 0.667 nats; molecules per ℓ² (1 − e^(−χ)) × 0.173 = 0.1355; product 0.0904.
- Light cone, matter domination: radius 3t₀(1 − x^(1/3)), x = t/t₀, so V = (4π/3)·81t₀⁴·B(9,4), B(9,4) = 1/1980. With H = 2/(3t₀), H⁴V = (4π/3)(16/1980) = 0.0338. Paper I, Sec. 5.1, quotes 0.033 for a universe with no dark energy. Then 8π/(3√0.0338) = 45.5.
- α = 0.0085 gives σ = 14.7, and 14.7/0.173 = 85 nats per link. The simulation's own figure is 0.53.

A check the proposal does not make: 46 × 0.0085 = 0.39, and the same fit's Ω_m0 = 0.58 leaves 0.42 for dark energy. They agree.

**What is too strong.**

1. "An Ω_Λ of 0.7 then needs α of about 0.015, inside the fitted range." 0.015 is outside 0.0085 ± 0.0017; it is inside the second row's 0.01–0.02.
2. "What cosmology says: α = 0.0085 ± 0.0017." In v2 this is a Bayesian average over seeds; v1 reports three seeds in 20,000 fitting the supernovae better than ΛCDM, with a flat prior on α from 0.001 to 0.025. It is the α of the rare histories that fit, not a measurement with a 20% error. The factor 24 to 160 survives any α in the prior range (8 to 1,400 at the extremes).

## 2. Prior work

**Sorkin 2005, "Big extra dimensions make Λ too small", arXiv:gr-qc/0503057 (ar5iv text, opened in full; not cited by the proposal).** It takes the fundamental length ℓ from horizon entropy: discrete structures "occupying roughly one unit of horizon area each", so that ℓ² ~ 8πG. It puts the same ℓ into N ~ V/ℓ⁴ for the Λ fluctuation, and says "changing the fundamental length ℓ will change the predicted value of Λ". It then requires two horizon counts (four- and higher-dimensional) to agree: "the compatibility condition between the lower and higher dimensional ways of counting horizon molecules".

So assumption 2, and fixing by horizon counting the length that sets Λ's size, are published. Sorkin works to order of magnitude: no σ, α or 1/8, and no comparison with fits.

**Searched 1 December 2026:** four web searches (everpresent Λ, α, discreteness length, horizon molecules, entropy); the five papers' text for "entropy", "horizon" and "cosmolog". No earlier statement of ασ = 1/8 or of the mismatch found. arXiv:2404.11670 does not mention Λ; papers I and II do not mention horizon entropy. Weak evidence.

## Changes required

1. Cite Sorkin 2005 under "How it differs" and claim only the exact relation and the numerical mismatch as new.
2. Cite [2] as v2 and say which numbering the equation number follows.
3. Describe 0.0085 ± 0.0017 as a seed-averaged fit, and correct "inside the fitted range".

## How fatal

Not fatal. No number in the tables changes.

## Tried without result

- Unit mismatches between the four papers (G = 1 against 8πG = 1; definitions of ℓ and ℓ_p): none found.
- A lost factor of 2 or 4π between Eqs. 3.6, 3.9 and 3.13: none.
- Not checked: sources [5], [6], [7], [10]; the v2 PDF's equation numbering.
