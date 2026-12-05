# zero-action-gravity x kerr-ringdown

- verdict: consistent
- framework: zero-action-gravity, revision 4
- revised: task 3137, after `development/kerr.md` (was not-addressed)

## Basis
`proposals/zero-action-gravity/development/kerr.md` now says what the framework gives outside a mass. Its steps 1 to 3 derive, from the proposal's spin-2 factor D₂ and attack 4's spin-0 factor D₀, that local curvature-squared terms leave the exterior untouched while the kernel's logarithm adds a 1/r³ tail, δΦ/Φ = (N₂/45 + N_s(1 − 6ξ)²/36) G/(πr²) for massless content; step 4 reproduces three published cases. Its Result 2 and 3 put this at 6 × 10⁻⁸² to 2.3 × 10⁻⁸⁰ at the horizon of a 65 solar-mass hole. So Kerr is not exact but holds to parts in 10⁸⁰, at first order in the mass and in the weak field. The 220 mode is **not** derived: step 6 marks the shift as an assumed order of magnitude. Nothing in the repository conflicts with the measured δf = 0.02 ± 0.02. That is "consistent" under `project/framework-cell.md`: ingredients, no conflict, no derivation of the tested quantity. It is not "partial", because no mode frequency is computed in any special case.

## What the test asks
`constraints/kerr-ringdown.md`: compute the 220 mode's frequency and damping time for a 60–70 solar-mass spinning remnant. Pass: shifts within the 90% intervals (for GW250114, δf = 0.02 ± 0.02), and horizon area grows in mergers. The entry calls predictions without a computed spectrum vacuous; the framework is still short of that standard.

## Does it get past the published stopping point
No. `synthesis/kerr-ringdown.md`: no tensor mode of a rotating hole from the approach's own equations; passing rests on the general-relativity limit. The framework is now at that point with a stated size for its correction, which is the standard matter-loop one and does not distinguish it from general relativity with the same fields (`development/kerr.md`, "What it changes").

```check
lP, rs = 1.616255e-35, 2 * 1476.625 * 65           # m
x = (lP / rs) ** 2
pi = 3.141592653589793
full = (362 / 45 + 74 / 36) / pi * x               # g = 16 content, all massless
photon = (12 / 45) / pi * x                        # photon only
assert abs(full / 2.279e-80 - 1) < 1e-3 and abs(photon / 6.02e-82 - 1) < 1e-2
assert full < 0.02 * 1e-77                         # 78 orders below the error on delta f
```

## What would change the verdict
- **To partial:** the 220 mode's δf and δτ for Schwarzschild from the induced kernels. This needs the strong-field solution, the perturbation equation with the non-local kernel, and the terms cubic in curvature, which the proposal does not have; it would fix the order-one factor that `development/kerr.md` leaves open.
- **Then:** the spin-dependent part of the exterior correction, for Kerr.
- **Also open:** the spin-0 term under the unimodular rule (it is derived only if the scalar mode propagates as in f(R) gravity); the metric's own loop; the area theorem with the effective stress tensor of the curvature-squared terms.
- **To in-tension:** a horizon-scale effect not suppressed by (ℓ_P/r)², such as an instability of Kerr under the non-local terms, or superradiant clouds of hidden scalars with masses near 10⁻¹² eV, which the content condition does not exclude.

## Sources
- `proposals/zero-action-gravity/development/kerr.md` (in full)
- `proposals/zero-action-gravity/proposal.md` (revision 4); `attacks/codinhood-4.md`, Sec. 4
- `constraints/kerr-ringdown.md`, `synthesis/kerr-ringdown.md`, `project/framework-cell.md`
- No paper opened for this cell. Disclosure: I wrote the development file, the seven attacks and the earlier version of this cell.
