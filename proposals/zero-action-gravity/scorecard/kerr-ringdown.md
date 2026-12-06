# zero-action-gravity x kerr-ringdown

- verdict: consistent
- framework: zero-action-gravity, revision 4
- revised: task 3367, after `development/ringdown-kappa.md` (task 3338 revised it after `development/ringdown-220.md`)

## Basis
`development/kerr.md` (steps 1 to 3) derives, from the proposal's spin-2 factor D₂ and attack 4's spin-0 factor D₀, that the kernel's logarithm adds a 1/r³ tail to the potential outside a mass treated at first order. `development/ringdown-220.md` (Results 1 and 2) corrects what that means for a hole: an eternal Schwarzschild hole stays an exact solution through quadratic order in curvature, local and ln □ terms alike (Calmet & El-Menoufi 2017, arXiv:1704.00261, Sec. 3, opened there), and the 1/r³ tail belongs to a star. The first effect on a hole's modes comes from all orders in curvature from the third up, the same size on a hole: the one-loop stress tensor of the light fields on Schwarzschild (`development/ringdown-kappa.md`, Results 2 and 3). Result 4 of `ringdown-220.md` gives the scaling δω/ω = κ N₂ᴸ (ℓ_P/GM)²/(120π), with N₂ᴸ a normalisation counting only fields lighter than 1/GM (2 × 10⁻¹² eV at 65 solar masses) and κ an order-one complex number computed nowhere: 9.0 × 10⁻⁸² κ with the photon alone, 6.2 × 10⁻⁸¹ κ with the photon and 70 light hidden scalars. The 220 mode is therefore **not** derived. Nothing in the repository conflicts with the measured δf = 0.02 ± 0.02. That is "consistent" under `project/framework-cell.md`: ingredients, no conflict, no derivation of the tested quantity. It is not "partial", because no mode frequency is computed in any special case.

## What the test asks
`constraints/kerr-ringdown.md`: compute the 220 mode's frequency and damping time for a 60–70 solar-mass spinning remnant. Pass: shifts within the 90% intervals (for GW250114, δf = 0.02 ± 0.02), and horizon area grows in mergers. The entry calls predictions without a computed spectrum vacuous; the framework is still short of that standard.

## Does it get past the published stopping point
No. `synthesis/kerr-ringdown.md`: no tensor mode of a rotating hole from the approach's own equations; passing rests on the general-relativity limit. The framework is at that point with a stated scaling for its correction, which is the standard matter-loop one and does not distinguish it from general relativity with the same light fields.

```check
lP, GM = 1.616255e-35, 1476.625 * 65               # m
x = (lP / GM) ** 2
pi = 3.141592653589793
light = 82 / (120 * pi) * x                        # photon and 70 light hidden scalars, per unit kappa
photon = 12 / (120 * pi) * x                       # photon only
assert abs(light / 6.2e-81 - 1) < 1e-2 and abs(photon / 9.0e-82 - 1) < 1e-2
assert light < 0.02 * 1e-78                        # 78 orders below the error on delta f, for kappa of order one
hbarc = 1.973270e-7                                # eV m
assert abs(hbarc / GM / 2.06e-12 - 1) < 1e-2       # eV: fields lighter than 1/GM count
```

## What would change the verdict
- **To partial:** κ, that is the 220 mode's δf and δτ for Schwarzschild from the one-loop stress tensor of the fields light at the hole, static part and linear response to the wave, in the Unruh state (`development/ringdown-kappa.md`, Result 3; the response part is computed nowhere).
- **Then:** the same for Kerr.
- **Also open:** the metric's own loop; the area theorem with the effective stress tensor of the induced terms. The spin-0 conditional of `kerr.md` drops out at this order.
- **To in-tension:** a horizon-scale effect not suppressed by (ℓ_P/GM)², such as an instability of the hole under the non-local terms, or superradiant clouds of hidden scalars with masses near 10⁻¹² eV, which the content condition does not exclude.

## Sources
- `proposals/zero-action-gravity/development/ringdown-220.md` (Results 1 to 4); `development/ringdown-kappa.md` (Results 1 to 3); `development/kerr.md` (in full)
- `proposals/zero-action-gravity/proposal.md` (revision 4); `attacks/codinhood-4.md`, Sec. 4
- `constraints/kerr-ringdown.md`, `synthesis/kerr-ringdown.md`, `project/framework-cell.md`
- No paper opened for this cell; arXiv:1704.00261 was opened for `ringdown-220.md`. Disclosure: I wrote the three development files, the seven attacks and the earlier versions of this cell.
