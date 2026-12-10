# zero-action-gravity: how fast a black hole evaporates with the framework's light content

- framework: zero-action-gravity, revision 4
- constraint cell: `hawking-temperature`
- author: codinhood, 5 December 2026

## Result

Using the published emission coefficients per degree of freedom [1, Eq. 3.5], and taking the standard flux as `development/hawking-temperature.md` allows:

| Hole | Emitted in general relativity with the Standard Model | f | with 70 hidden scalars lighter than T | f | lifetime ratio |
|---|---|---|---|---|---|
| stellar and larger (T < 10⁻¹¹ eV) | photon, graviton | 0.134 | the same and 70 scalars | 18.8 | 1/140 |
| primordial, finishing today | photon, graviton, neutrinos, e±, some μ and π | 1.9 [1] | photon, graviton, neutrinos, e±, 70 scalars | 20.3 | about 1/11 |

1. **A cold hole loses mass 140 times faster** if the hidden scalars are lighter than its temperature: 99.3 per cent of the power goes into them. A solar-mass hole would last 8 × 10⁶⁴ years instead of 1.2 × 10⁶⁷. Nothing observable follows.
2. **The mass of a primordial hole that finishes evaporating today rises from 5.1 × 10¹⁴ g to 1.1 × 10¹⁵ g** (a factor 2.2), and its temperature falls from 21 to 9.5 MeV. Primary photons carry 0.6 per cent of its power instead of 6 per cent.
3. **The effect exists only for hidden scalars lighter than the hole's temperature.** Of the mass ranges the repository allows, that is the light range (below 3.8 × 10⁻¹⁴ eV once superradiance is counted). In the heavy range (10¹⁴ to 10¹⁸ GeV) the scalars are emitted only by holes lighter than 0.1 g, and nothing changes.
4. The Higgs-ξ option adds no light field: its numbers are general relativity's. ξ does not enter emission at all, because R = 0 outside the hole.
5. Independently of the hidden scalars, the framework's three right-handed neutrinos add 0.88 to f wherever neutrinos are emitted, if neutrinos are Dirac particles.

**No cell moves.** `hawking-temperature` gets a number for a sentence it quoted from memory.

## Conventions

- M₁₀ = M/10¹⁰ g. T = 1/(8πGM) = 1.06 M₁₀⁻¹ TeV [1, Eq. 3.1].
- dM₁₀/dt = −5.34 × 10⁻⁵ f(M) M₁₀⁻² s⁻¹ [1, Eq. 3.4], with f the sum over emitted degrees of freedom of f_s: 0.267 for spin 0, 0.147 for neutral spin ½, 0.142 for spin ½ of charge ±e, 0.060 for spin 1, 0.007 for spin 2 [1, Eq. 3.5]. f is "normalized to unity" for photons, three flavours of neutrinos and antineutrinos, and gravitons [1].
- Lifetime τ = 407 (f/15.35)⁻¹ M₁₀³ s [1, Eq. 3.6]; a hole finishing at 13.7 Gyr has M_* = 1.02 × 10¹⁵ (f_*/15.35)^{1/3} g, that is 5.1 × 10¹⁴ g, with f_* = 1.9 and T = 21 MeV [1, Eq. 3.8].
- [1] takes the coefficients from MacGibbon (its ref. 181), which rest on Page's greybody factors; neither was opened.

## Calculation

**Step 1: why the standard numbers apply.** `development/hawking-temperature.md` finds the flux per partial wave unchanged by the cutoff for holes much larger than ℓ, under its Euclidean reading of rule 2, and `development/kerr.md` puts the change in the exterior metric at 10⁻⁸⁰ for stellar holes. Greybody factors depend only on that metric. So the coefficients of [1] are used as they stand; the thermal spectrum itself is not derived in the framework (that file's "Not done").

**Step 2: checks on the coefficients.** 2 × 0.060 + 6 × 0.147 + 2 × 0.007 = 1.016, the stated normalisation to within rounding. Integrating Eq. 3.4 gives τ = M₁₀³/(3 × 5.34 × 10⁻⁵ f) = 407 s at f = 15.35, which is Eq. 3.6.

**Step 3: a cold hole.** For a hole of a solar mass T = 5.3 × 10⁻¹² eV. Massive neutrinos are not emitted (at least two are heavier than 0.008 eV; from memory of the oscillation data, not opened). General relativity with the Standard Model: photon and graviton, f = 2 × 0.060 + 2 × 0.007 = 0.134. Seventy massless minimal scalars add 70 × 0.267 = 18.69: f = 18.82, a factor 140. Lifetimes: 3.7 × 10⁷⁴ s against 2.6 × 10⁷² s. (A massless lightest neutrino would add 0.29, or 0.59 if Dirac, to both.)

**Step 4: a primordial hole finishing today.** Without muons and pions the Standard Model's f at tens of MeV is 0.134 + 6 × 0.147 + 4 × 0.142 = 1.58; [1] gives 1.9 at 21 MeV with them. With the scalars the hole that finishes today is heavier and cooler, so muons drop out: f_* = 1.58 + 18.69 = 20.27, M_* = 1.02 × 10¹⁵ × (20.27/15.35)^{1/3} = 1.12 × 10¹⁵ g, T = 9.5 MeV (m_μ/T = 11, consistent). The photon's share of the power is 0.12/20.27 = 0.6 per cent, against 0.12/1.9 = 6.3 per cent.

**Step 5: what that does to bounds.** Not computed; in outline. A hole of given present mass emits photons at the same rate as in general relativity, so limits on holes that still exist are unchanged at fixed present mass. What changes is which holes still exist: those born between 5.1 × 10¹⁴ and 1.1 × 10¹⁵ g are gone, and a hole finishing today puts about a tenth as much of its mass into primary photons. Gamma-ray limits near M_* (the later sections of [1], not read here) rest on that emission, so they would shift to higher mass and weaken by about that factor. No primordial hole has been observed, so this is a change to a bound, not a test.

**Step 6: when the scalars are emitted.** A species of mass m is emitted when T ≳ m, that is M ≲ 1.06 × 10¹³ g × (1 GeV/m).

| Hidden-scalar mass range (from the files named) | emitted by stellar holes | by holes finishing today |
|---|---|---|
| below 3.8 × 10⁻¹⁴ eV (below the superradiance band, `superradiance.md`; light row of `hidden-scalars.md`) | yes | yes |
| 2 × 10⁻¹¹ eV to H_I, allowed only for low-scale inflation (`hidden-scalars.md`, Step 3) | no | yes, if m ≲ 10 MeV |
| 10¹⁴ to 10¹⁸ GeV (`hidden-scalars.md`, heavy row) | no | no; only for M < 0.1 g |

```check
f0, fn, fc, f1, f2 = 0.267, 0.147, 0.142, 0.060, 0.007
assert abs(2 * f1 + 6 * fn + 2 * f2 - 1.016) < 1e-9          # normalisation of [1]
tau = lambda f, M10: M10 ** 3 / (3 * 5.34e-5 * f)            # s
assert abs(tau(15.35, 1) - 407) < 1
cold = 2 * f1 + 2 * f2
hid = 70 * f0
assert abs(cold - 0.134) < 1e-9 and abs(hid - 18.69) < 1e-9
assert abs((cold + hid) / cold - 140.5) < 0.1 and abs(hid / (cold + hid) - 0.993) < 0.001
M10 = 1.989e33 / 1e10
yr = 3.156e7
assert abs(tau(cold, M10) / 3.7e74 - 1) < 0.02 and abs(tau(cold + hid, M10) / 2.6e72 - 1) < 0.02
assert abs(tau(cold, M10) / yr / 1.2e67 - 1) < 0.05 and abs(tau(cold + hid, M10) / yr / 8.3e64 - 1) < 0.02
T_eV = lambda M10: 1.06e12 / M10
assert abs(T_eV(M10) / 5.3e-12 - 1) < 0.01
sm = cold + 6 * fn + 4 * fc
assert abs(sm - 1.584) < 1e-9
Mstar = lambda f: 1.02e15 * (f / 15.35) ** (1 / 3)
assert abs(Mstar(1.9) / 5.1e14 - 1) < 0.01
fs = sm + hid
assert abs(fs - 20.27) < 0.01 and abs(Mstar(fs) / 1.12e15 - 1) < 0.01
assert abs(Mstar(fs) / Mstar(1.9) - 2.2) < 0.02 and abs(fs / 1.9 - 10.7) < 0.1
T_MeV = lambda M: 1.06e6 * 1e10 / M
assert abs(T_MeV(5.1e14) - 21) < 0.5 and abs(T_MeV(Mstar(fs)) - 9.5) < 0.1 and 105.66 / T_MeV(Mstar(fs)) > 10
assert abs(2 * f1 / fs - 0.006) < 0.0005 and abs(2 * f1 / 1.9 - 0.063) < 0.001
assert abs(6 * fn - 0.882) < 1e-9 and abs(2 * fn - 0.294) < 1e-9
assert abs(1.06e13 / 1e14 - 0.106) < 1e-9                    # g: holes hot enough to emit a 1e14 GeV scalar
```

## What it changes

- **`scorecard/hawking-temperature.md`: no verdict moves** (its revision is task 3175). Its sentence that the hidden scalars "would dominate the flux and shorten lifetimes by a large, computable factor", quoted from memory, can cite this file: 140 for cold holes, about 11 for holes finishing today, and only in the light mass range. Its route to reproduces asks for greybody factors "for the full content"; these are the published ones applied to that content, not a derivation in the framework.
- **Prediction 1 of the proposal** gains a consequence: if the hidden scalars are light, the critical primordial-hole mass is 1.1 × 10¹⁵ g. If they are heavy, there is none.
- **`development/hidden-scalars.md`**: no conflict; this file uses its mass rows.
- No kill condition fires.

## What was tried and not done

- Not done: the photon spectrum and the revised gamma-ray limits (Step 5 is an outline); the muon and pion contributions at 9.5 MeV (taken as zero); spinning or charged holes; the final stage near T = 1/ℓ, where the framework claims nothing.
- The coefficients are for massless fields on Schwarzschild; a scalar with m near T is emitted at a reduced rate that I did not compute, so the thresholds in Step 6 are to a factor of a few.
- Page's and MacGibbon's papers were not opened; the neutrino-mass statement and the Dirac-neutrino remark are from memory.
- The project checker was not run; the block runs in my own script.

## Review notes

1. (Coordinator, 5 December 2026.) Eqs. 3.4–3.8 of [1] opened on ar5iv and match as quoted, including f = 15.35 up to 1 TeV and f_* = 1.9, T = 21 MeV at 13.7 Gyr. [1] adds that f in Eq. 3.7 "should really be the weighted average of f(M) over the lifetime"; with 70 scalars dominating at every stage, f is nearly constant, so the approximation is better here than in general relativity. Step 6's light row should also exclude the two lower superradiance bands of `development/superradiance.md` (5.5 × 10⁻²⁰ to 1.3 × 10⁻¹⁶ eV and 2.5 × 10⁻²¹ to 1.2 × 10⁻²⁰ eV); scalars between and below those bands are emitted by every hole hotter than their mass, so no conclusion changes.

## Sources

1. Carr, Kohri, Sendouda & Yokoyama 2010, "New cosmological constraints on primordial black holes", arXiv:0912.5297. **Opened** (ar5iv): Sec. III A with Eqs. 3.1–3.8 and the text between them.
2. `proposals/zero-action-gravity/development/hawking-temperature.md`, `development/kerr.md`, `development/hidden-scalars.md`, `development/superradiance.md` (band as quoted in the coordinator's review notes on `log-coefficient.md` and `ppn-gamma.md`), `scorecard/hawking-temperature.md`, `proposal.md` (revision 4). Disclosure: I wrote the proposal, the cell and `kerr.md`, and reviewed the other three.
