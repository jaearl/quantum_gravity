# entire-form-factor-gravity x graviton-mass

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
The framework's rule 2 fixes the quadratic action of the fluctuation to be Einstein's with □ replaced by a(□)□, a = e^{H} with no zeros. "As long as a(□) has no zeroes, these theories contain no new states as compared to GR, and only modify the graviton propagator" [1, after Eq. 13]. The helicity-2 mode is therefore massless at tree level on flat space, with Einstein's residue. Generation of waves by slow sources differs from Einstein's by terms of order H, that is (k²/M²)⁸ for γ = 3: an estimate, not a derived waveform. **Consistent**: the ingredients are present and nothing accepted conflicts; the dispersion relation is derived on flat space only and generation is not shown.

## What the test asks
`constraints/graviton-mass.md`: the low-energy dispersion relation of the helicity-2 mode at 10 to 1000 Hz; pass if massless, or below 1.92 × 10⁻²³ eV/c² with GR-like generation.

## Calculation
Dispersion: a(−k²)k² = 0 has the single solution k² = 0, so m_g = 0 exactly on flat space; the form factor multiplies the equation by a number that is 1 on the light cone.

Generation (size only): for a source radiating at frequency ν the form factor enters as H(z), z = (2πν/c)²/M². At 1000 Hz, 2πħν = 4.1 × 10⁻¹² eV, so z is below 7.7 × 10⁻²¹ for the proposal's floor M > 0.047 eV, and H ≈ z⁸/2 is below 10⁻¹⁶⁰. On shell the argument is zero, so this is an upper size for near-zone corrections.

```check
from math import log10
E = 4.1357e-15 * 1000                            # h nu in eV at 1000 Hz
z = (E / 0.047) ** 2
assert abs(E / 4.14e-12 - 1) < 0.01 and abs(z / 7.7e-21 - 1) < 0.02
assert 2 * 3 + 2 == 8 and 8 * log10(z) - log10(2) < -160
```

## Does it get past the published stopping point
No, on none of the three points of `synthesis/graviton-mass.md`, "What the failures share":
1. "Masslessness is derived only about flat space, or in truncations, not in the vacuum we live in." Same position: rule 2 is stated on flat space.
2. "The zero mass rests on a symmetry assumed to survive quantisation." Same position: it rests on rule 2 at tree level, and loops are open ([2] reports "an infinite amount of massive unphysical states, mostly corresponding to complex poles").
3. "Generation as in general relativity is not shown." Same position: only the size of the form factor's argument is estimated.

One difference: nothing is tuned; no free parameter decides the mass.

## What would change the verdict
- **To partial:** the dispersion relation derived on the observed background (matter plus Λ) from the rule.
- **To reproduces:** that, with generation by a binary shown to be Einstein's to the accuracy the bound needs.
- **To in-tension or contested:** the attack on kill condition 1 (pending, task 3466) finding that loop-induced poles are states that mix with the graviton at detector frequencies.
- **Pending attacks (tasks 3466, 3473, 3475):** 3466 as above. 3473 and 3475, on the notes about matter loops and horizon entropy, do not bear on this cell's tree-level statement.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `constraints/graviton-mass.md`; `synthesis/graviton-mass.md`; `project/framework-cell.md`.
1. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Opened** for the proposal; the quoted sentence is in the TeX source, the paragraph after Eq. 13.
2. Shapiro 2015, arXiv:1502.00106. **Opened**: abstract only.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1031.
