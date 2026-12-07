# fixed-point-standard-model x graviton-mass

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/graviton-mass.md` is `consistent`: "Calculations in this approach find a massless graviton", and "Because these are truncated, gauge-fixed results, and I found no general derivation or test against the bound, I chose `consistent`." `proposals/fixed-point-standard-model/proposal.md` adds no derivation of the graviton's dispersion relation, so this cell cannot score above the survey's. **Consistent**: by rule 4 the theory below k_tr "is general relativity with the Standard Model", whose graviton is massless, and nothing in the repository conflicts.

## What the framework's rules and inputs change against the survey cell
1. **The matter content is fixed.** The framework is the Standard Model with three right-handed neutrinos. The survey cell does not say what matter its sources include; my reading is that they are for gravity alone or with unspecified matter. No file gives the graviton's spectral function with the framework's content, so on this test it has less shown, not more.
2. **The open point is named as a kill condition.** Requirements row 2: "Whether the full propagator has extra poles is open"; kill condition 5: "Extra poles of negative residue on trajectories from the fixed point".
3. **A size for the running at detector frequencies** (estimate): with F1 and F3, 2ξ₀(E/M_P)² = 6.7 × 10⁻⁸⁰ at 1000 Hz. A free wave has k² = 0, so a coupling that runs with k² does not change its dispersion relation at all; the number bounds effects in generation, under a scale identification put in by hand.

```check
E, MP = 4.1357e-15 * 1000, 2.4e27                # h nu at 1000 Hz and the reduced Planck mass, eV
assert abs(2 * 0.0113 * (E / MP) ** 2 / 6.7e-80 - 1) < 0.02
```

## What the test asks
`constraints/graviton-mass.md`: "Pass: massless, or mass below 1.92 × 10⁻²³ eV/c² with GR-like generation."

## Does it get past the published stopping point
No. Against `synthesis/graviton-mass.md`, "What the failures share":
1. "Masslessness is derived only about flat space, or in truncations, not in the vacuum we live in." Same position; the synthesis lists "asymptotic safety (truncated flat-space expansions)".
2. "The zero mass rests on a symmetry assumed to survive quantisation." Same position: requirements row 6 is "partly", with diffeomorphism invariance kept "by the background-field method".
3. "Generation as in general relativity is not shown." Same position: rule 4 asserts general relativity below k_tr; no waveform is derived.

## What would change the verdict
- **To partial:** the graviton's spectral function computed on a trajectory from the fixed point with Standard Model matter, in a stated truncation, showing one massless pole.
- **To in-tension or contested:** kill condition 5 firing: an extra pole with negative residue or a mass in reach of the bound.
- **Pending attacks (tasks 3696, 3697):** 3697 (the fixed point beyond the truncation) bears on every cell of this framework; 3696 (the Higgs mass) does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/graviton-mass.md`; `constraints/graviton-mass.md`; `synthesis/graviton-mass.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1045 with the peer review's notes applied.
