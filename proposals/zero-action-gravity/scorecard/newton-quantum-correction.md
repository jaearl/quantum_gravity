# zero-action-gravity x newton-quantum-correction

- verdict: partial
- framework: zero-action-gravity, revision 4
- revised: task 3142, after `development/kerr.md` (task 3134). Was consistent. Wording: task 3374, 6 December 2026, after `development/decoupling.md` (`development/collapse-exterior.md` changes nothing here). Task 3382, 6 December 2026: range top 95 %.

## Basis
The earlier cell named its own route up: "the full matter contribution, spin-0 sector included, for the massless content". `development/kerr.md` supplies it (its Result 1, Steps 1–3). Outside a mass, for massless matter,

$$V(r) = -\frac{Gm_1m_2}{r}\left[1 + c_{\rm matter}\frac{G\hbar}{c^3r^2}\right],\qquad c_{\rm matter} = \frac{1}{\pi}\left(\frac{N_2}{45} + \frac{N_s(1-6\xi)^2}{36}\right)$$

- **Spin-2 part, N₂/(45π):** derived from the proposal's D₂. It is the large-r limit of the full function in `development/static-potential.md` (Step 3), which the 1/r³ term matches within 5 per cent beyond 20ℓ and overstates by a factor 2 at 3ℓ.
- **Spin-0 part:** holds only if the scalar mode propagates as in f(R) gravity (attack 4's assumption), which is not derived under the unimodular rule. `development/kerr.md` says so.
- **Not computed:** the metric's own loop in the scattering of two masses, which the entry expects to give 41/(10π).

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
```

- All massless (true only below about 10⁻¹⁸ m): c_matter = 3.21, which is 2.46 times the graviton's 1.305. Of this 2.56 is the derived spin-2 part.
- With real masses, at distances beyond the lightest massive species' Compton wavelength: 0.085 from the photon, or 1.20 if the 70 hidden scalars are massless (`development/kerr.md`, Result 3). At 38.6 µm light neutrinos still count in part: 0.085 to 0.129, or 1.20 to 1.24 (`development/decoupling.md`, Result 2).
- The Higgs-ξ option changes nothing at long range: the Higgs is massive. If it were massless its spin-0 part alone would be 6.83 (ξ = −2.15, `development/kernel-poles-g16.md`).

So the framework's required content shifts the coefficient by between 6 % and 95 % of the graviton's value, depending on the hidden scalars' masses (92 % with no light neutrino). Unobservable, but definite.

## Does it get past the published stopping point
`synthesis/newton-quantum-correction.md`, item 2 ("extra light fields change the coefficient, and none is decoupled by a derivation"): past, for the matter part. Items 1 and 3: not past. The graviton part is not computed, and the scattering calculation exists only as one static exchange of the induced propagator (`static-potential.md`).

## What would change the verdict
- **Up to reproduces:** the two-body scattering calculation with the metric's loop included, giving 41/(10π) and the classical 3G(m₁ + m₂)/(c²r) term (the matter part at one exchange is done); and the spin-0 mode's propagation settled under the unimodular rule.
- **Back to consistent:** the scalar mode shown not to propagate, with the spin-2 part then judged too narrow a special case.
- **Down to in-tension:** a graviton-loop coefficient other than 41/(10π) with only a massless graviton at low energy.

## Sources
- `proposals/zero-action-gravity/development/kerr.md` (Result 1–3, Steps 1–3); `development/static-potential.md` (Result 1, Step 3)
- `proposals/zero-action-gravity/proposal.md` (revision 4); `constraints/newton-quantum-correction.md`; `synthesis/newton-quantum-correction.md`; `project/framework-cell.md`
- No paper opened. Disclosure: I wrote `development/kerr.md`, the earlier cell and the attacks.
