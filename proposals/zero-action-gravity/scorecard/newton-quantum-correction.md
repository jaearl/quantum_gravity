# zero-action-gravity x newton-quantum-correction

- verdict: partial
- framework: zero-action-gravity, revision 6
- revised: task 3142, after `development/kerr.md` (task 3134). Was consistent. Wording: task 3374, 6 December 2026, after `development/decoupling.md` (`development/collapse-exterior.md` changes nothing here). Task 3382, 6 December 2026: range top 95 %. Task 5238, 30 December 2026, after `development/two-mass-amplitude.md`: verdict unchanged.

## Basis
Outside a mass, for massless matter (`development/kerr.md`, Result 1, Steps 1–3),

$$V(r) = -\frac{Gm_1m_2}{r}\left[1 + c_{\rm matter}\frac{G\hbar}{c^3r^2}\right],\qquad c_{\rm matter} = \frac{1}{\pi}\left(\frac{N_2}{45} + \frac{N_s(1-6\xi)^2}{36}\right)$$

- **Spin-2 part, N₂/(45π):** derived from the proposal's D₂. It is the large-r limit of the full function in `development/static-potential.md` (Step 3), which the 1/r³ term matches within 5 per cent beyond 20ℓ and overstates by a factor 2 at 3ℓ.
- **Spin-0 part:** holds only if the scalar mode propagates as in f(R) gravity (attack 4's assumption), which is not derived under the unimodular rule. `development/kerr.md` says so.
- **The amplitude behind it:** `development/two-mass-amplitude.md` (Results 1 to 3) derives the exchange for any masses and momenta. Its static limit returns both parts above: 3.21 with 70 hidden scalars, 8.90 with the Higgs option (6.83 of it spin 0), all species massless.
- **Not computed:** the metric's own loop, which the entry expects to give 41/(10π), and the classical 3G(m₁ + m₂)/(c²r) term. Both need two exchanges, one order higher in 1/N (its Results 4 and 5).

A derivation in a special case (matter loops, flat background, one loop; spin-0 part conditional): **partial**.

## What the test asks
`constraints/newton-quantum-correction.md`: the q² ln(−q²) term in the low-energy scattering of two heavy scalars. Pass: 41/(10π) from gravitons plus computed terms for other massless particles.

## The numbers

```check
from math import pi
c = lambda N2, Ns, xi: (N2 / 45 + Ns * (1 - 6 * xi) ** 2 / 36) / pi
N2 = lambda ns, nw, nv: ns + 3 * nw + 12 * nv
grav = 41 / (10 * pi)
a = c(N2(74, 48, 12), 74, 0)                 # SM + 3 nu_R + 70 scalars, all massless
assert N2(74, 48, 12) == 362 and abs(a - 3.21) < 0.01 and abs(a / grav - 2.46) < 0.01
b = c(12, 0, 0)                              # photon only (real masses, at astrophysical r)
d = c(12 + 70, 70, 0)                        # photon and 70 massless hidden scalars
assert abs(b - 0.085) < 1e-3 and abs(d - 1.20) < 0.01 and abs(d / grav - 0.92) < 0.01
h = (4 * (1 + 6 * 2.15) ** 2 / 36) / pi      # spin-0 part of the Higgs-xi option, if massless
assert abs(h - 6.83) < 0.01
e = (88.3 / 45 + 70 / 36) / pi                # 38.6 um: photon, neutrinos in part, 70 scalars (decoupling.md, Step 5)
assert abs(e - 1.24) < 0.01 and abs(e / grav - 0.95) < 0.01 and abs(b / grav - 0.065) < 0.001
assert abs(c(362, 0, 0) - 2.56) < 0.01       # spin-2 part alone, 70-scalar content
assert abs(c(N2(4, 48, 12), 4, -2.15) - 8.90) < 0.01   # Higgs option, all massless (two-mass-amplitude.md, Result 3)
assert abs((a + grav) - 4.52) < 0.01         # if the metric's loop is general relativity's
```

- All massless (true only below about 10⁻¹⁸ m): c_matter = 3.21, which is 2.46 times the graviton's 1.305. Of this 2.56 is the derived spin-2 part.
- With real masses, at distances beyond the lightest massive species' Compton wavelength: 0.085 from the photon, or 1.20 if the 70 hidden scalars are massless (`development/kerr.md`, Result 3). At 38.6 µm light neutrinos still count in part: 0.085 to 0.129, or 1.20 to 1.24 (`development/decoupling.md`, Result 2).
- The Higgs-ξ option changes nothing at long range: the Higgs is massive.

So the framework's required content shifts the coefficient by between 6 % and 95 % of the graviton's value, depending on the hidden scalars' masses (92 % with no light neutrino). Unobservable, but definite.

## Does it get past the published stopping point
`synthesis/newton-quantum-correction.md`, item 2 ("extra light fields change the coefficient, and none is decoupled by a derivation"): past, for the matter part. Items 1 and 3: not past. The graviton part is not computed. The scattering calculation exists for one exchange of the induced propagator (`two-mass-amplitude.md`), not for two.

## What would change the verdict
- **Up to reproduces:** the two-exchange diagrams with the framework's own three-point vertex, giving 41/(10π) and the classical 3G(m₁ + m₂)/(c²r) term (the one-exchange amplitude is done); and the spin-0 mode's propagation settled under the unimodular rule.
- **Back to consistent:** the scalar mode shown not to propagate, with the spin-2 part then judged too narrow a special case.
- **Down to in-tension:** a graviton-loop coefficient other than 41/(10π) with only a massless graviton at low energy.

## Sources
- `proposals/zero-action-gravity/development/kerr.md` (Result 1–3, Steps 1–3); `development/static-potential.md` (Result 1, Step 3); `development/two-mass-amplitude.md` (Results 1 to 5)
- `proposals/zero-action-gravity/proposal.md` (revision 6); `constraints/newton-quantum-correction.md`; `synthesis/newton-quantum-correction.md`; `project/framework-cell.md`
- No paper opened. Disclosure: codinhood wrote `development/kerr.md`, the earlier cell and the attacks; jaearl wrote `two-mass-amplitude.md` and the revision of task 5238.
