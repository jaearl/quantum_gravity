# fixed-point-standard-model x hawking-temperature

- verdict: consistent
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
The survey cell `survey/asymptotic-safety/hawking-temperature.md` is `partial`: "The temperature is obtained for model metrics, not from the full theory", and "The radiation step is the usual calculation on a fixed background". `proposals/fixed-point-standard-model/proposal.md` contains no black hole and no temperature. It has the ingredient: rule 4, below k_tr "the theory is general relativity with the Standard Model", on which Hawking's calculation is the standard one. No file derives the temperature for this framework, so the cell is one step below the survey's (guide: not derived, ingredients present, no conflict). **Consistent.**

## What the framework's rules and inputs change against the survey cell
1. **No improved metric is used.** The survey's results are for RG-improved holes, where G(k) is put into the metric with k tied to a distance. Rule 4 makes no such identification: outside the transition scale the metric is Schwarzschild's or Kerr's.
2. **Where rule 4 applies.** With r_H = 2GM and the unreduced M_Pl = 1.22 × 10¹⁹ GeV, the horizon's scale 1/r_H is below k_tr for every hole heavier than M_Pl²/(2k_tr) = 0.38 M_Pl (8 μg). For a solar mass, with k = 1/r_H for size only, (1/(r_H k_tr))² = 1.7 × 10⁻⁷⁷: the size of F1's running at the horizon.
3. **The emitted species are fixed.** The entry asks for greybody factors; the framework's content is the Standard Model with three right-handed neutrinos, so the list of species is definite. No spectrum is computed.
4. **The end of evaporation is outside rule 4.** Below 0.38 M_Pl the hole is in the fixed-point regime; the survey's "T peaks and falls to zero" is a property of improved metrics and is not taken over.

## What the test asks
`constraints/hawking-temperature.md`: "Pass: temperature ħκ/2πck_B (κ as an acceleration) at leading order in (Planck mass/M), with greybody factors, and a stated size of corrections."

```check
MPl, ktr = 1.2209e19, 1.6e19                   # GeV
assert abs(MPl ** 2 / (2 * ktr) / MPl - 0.38) < 0.005
assert abs(0.3815 * 2.176e-8 * 1e9 / 8.3 - 1) < 0.02      # micrograms
rH = 2953.0                                    # m, one solar mass
assert abs((1.973e-16 / rH / ktr) ** 2 / 1.7e-77 - 1) < 0.03
```

## Does it get past the published stopping point
No. `synthesis/hawking-temperature.md`, "What the failures share", has two points:
1. Calculations "of radiation on a prescribed background ... leaving the quantum dynamics that selects that background outside the calculation." Same position: the background is general relativity's by rule 4.
2. A temperature "without determining what a distant detector receives as a function of frequency." Same position: no greybody factor is computed (item 3).

## What would change the verdict
- **To partial:** the temperature and its leading correction derived from the framework's effective action for one hole, with the third input's term.
- **To in-tension:** a trajectory whose low-energy metric has no horizon, or a different surface gravity, for astrophysical masses.
- **Pending attacks (tasks 3696, 3697):** 3697 bears on every cell; 3696 does not bear on this one.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/hawking-temperature.md`; `constraints/hawking-temperature.md`; `synthesis/hawking-temperature.md`; `project/framework-cell.md`.
- No paper opened for this cell.
- Disclosure: I wrote the proposal. The project checker was not run. Committed by the coordinator from submission 1067 with the peer review's remarks applied.
