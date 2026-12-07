# fixed-point-standard-model x gw-speed

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/gw-speed.md` is `consistent`: "I found no calculation of the speed of gravitational waves relative to light at detector frequencies in this approach", and "A massless pole in flat space means propagation at c, as for light (my inference)." `proposals/fixed-point-standard-model/proposal.md` computes no speed either, so this cell cannot score above the survey's. **Consistent**: by rule 4 the theory below k_tr "is general relativity with the Standard Model", in which the two speeds are equal, and nothing in the repository conflicts.

## What the framework's rules and inputs change against the survey cell
1. **No extra field that could change the speed, by rule.** The survey notes that "Extra fields, as in scalar–tensor models, could change the speed". The framework's item 1 has the metric and the Standard Model fields with three right-handed neutrinos and nothing else. The one scalar that comes with the third gravitational input (requirements row 4) is massive with a mass that is an input. My judgment: the test's window then bounds nothing unless that mass is far below a detector's frequency scale, 4 × 10⁻¹³ eV at 100 Hz.
2. **Light is in the same framework.** The survey's statement is about gravity alone; here photons are the Standard Model's, minimally coupled (requirements row 10: "Minimal coupling is put in"), so both waves move on the null cone of one metric. Put in, not derived.
3. **Size of the running at detector frequencies** (estimate, scale identification put in by hand): 2ξ₀(E/M_P)² = 6.7 × 10⁻⁸² at 100 Hz, against a window of 10⁻¹⁵; and a free wave has k² = 0.

```check
E, MP = 4.1357e-15 * 100, 2.4e27                 # h nu at 100 Hz and the reduced Planck mass, eV
assert abs(E / 4.1e-13 - 1) < 0.02 and abs(2 * 0.0113 * (E / MP) ** 2 / 6.7e-82 - 1) < 0.02
```

## What the test asks
`constraints/gw-speed.md`: Δv/v_EM between −3 × 10⁻¹⁵ and +7 × 10⁻¹⁶ at the event's frequency on a cosmological background. "A theory with equal speeds passes automatically."

## Does it get past the published stopping point
No. Against `synthesis/gw-speed.md`, "What the failures share":
1. "No cell reports Δv/v_EM at the event's frequencies computed in the approach's full model with standard matter." Same position: the model has standard matter by rule, and no such computation.
2. "Where light and gravity are compared in one calculation, the model is restricted." Same position: there is no such calculation here.
3. "Where speeds can differ, a free parameter decides." Not the case below k_tr by rule 4; whether Lorentz-breaking directions at the fixed point are relevant is the subject of the cell `lorentz-violation-photons`.

## What would change the verdict
- **To partial:** the tensor mode's propagator on a trajectory from the fixed point with Standard Model matter, showing the light-cone pole, in a stated truncation.
- **To in-tension or contested:** a relevant Lorentz-breaking direction at the fixed point with Standard Model matter, with a size at low energy.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell of this framework; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md` ("requirements row" means a row of the table inside it); `survey/asymptotic-safety/gw-speed.md`; `constraints/gw-speed.md`; `synthesis/gw-speed.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1047 with the peer review's notes applied.
