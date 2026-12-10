# Requirements a new theory must meet

Gathered from the 18 per-test files in this folder and nothing else. Each item merges requirements and shared obstacles that say the same thing under different tests; "Merged" says what was put together. Ordered by tests touched. "Met by" reports only what those files say. Only `gw-speed` includes non-commutative geometry.

1. **Must fix each constant that does the work, or declare it an input.** Tests (8): gr-limit, cosmological-constant, bh-entropy, gw-speed, lorentz-violation-photons, inverse-square-short-range, tensor-modes, newton-quantum-correction. Merged: G, Λ, the ¼ of the entropy, Lorentz-violating couplings and scales, masses and ranges of light modes, the inflaton potential or coupling that sets r. All seven approaches are named. Met by: nobody; causal sets alone offer a size for Λ; Hořava–Lifshitz and supergravity get ¼ with no parameter but count nothing.

2. **Must derive its low-energy limit: a four-dimensional classical space-time with a massless helicity-2 graviton and no ghost, from its own dynamics.** Tests (7): gr-limit, graviton-spin2, weinberg-witten, graviton-mass, newton-quantum-correction, one-loop-gravity, kerr-ringdown. Merged: "a classical space-time dominates the sum", "exhibit a massless helicity-2 state", and the logarithms and ringdown shifts inferred from this limit. Met by: nobody; string theory and supergravity have the graviton perturbatively about flat space only.

3. **Must compute the tested quantity for the tested object, not a stand-in.** Tests (7): kerr-ringdown (tensor mode, not a test field), lorentz-violation-photons (Maxwell field, not a scalar), newton-quantum-correction (scattering of two masses), one-loop-gravity (external matter of the observed kind), gw-speed (light and gravity in the same state), entropy-bounds (a light-sheet, not a special horizon), hawking-temperature (what a distant detector receives). The grouping is my judgment. Met by: nobody; the loop-cosmology calculation does follow radiation on light-sheets.

4. **Must list every light or long-range mode besides the graviton, with a derived mass, coupling and speed.** Tests (6): gr-limit, equivalence-principle, inverse-square-short-range, graviton-mass, gw-speed, newton-quantum-correction. Merged: dilaton and moduli (string theory), the extra scalar (Hořava–Lifshitz), vector, graviscalar and 255 massless states (supergravity), the R² mode (asymptotic safety). Met by: nobody.

5. **Must give its results on the background we live in: expanding, four-dimensional, positive Λ, not flat space or a truncation.** Tests (6): graviton-mass, gw-speed, cosmological-constant, graviton-spin2, tensor-modes, lorentz-violation-photons. Merged: dispersion and speed on an expanding background, a lasting positive-Λ solution with matter, four-dimensional infrared behaviour, its own early-universe background, the cosmological delay law. Met by: nobody; loop quantum gravity reaches flat cosmological backgrounds on gw-speed.

6. **Must say whether Lorentz and diffeomorphism invariance are exact, emergent or broken, and show it or give the size of the breaking.** Tests (5): lorentz-violation-photons, graviton-mass, weinberg-witten, one-loop-gravity, gw-speed. Merged: "Lorentz invariance is an input", "zero mass rests on a symmetry assumed to survive", escapes (b) and (d), induced dimension-4 violation in matter. Met by: nobody.

7. **Must say what a black hole and its states are in its own variables, and derive the background from its own equations.** Tests (5): bh-entropy, bh-unitarity, kerr-ringdown, hawking-temperature, entropy-bounds. Merged: which surface carries the entropy, which states are counted, the rotating solution without Newman–Janis, radiation on a prescribed background. Met by: nobody; loop quantum gravity and causal sets count states but fix the coefficient by hand.

8. **Must derive black-hole thermodynamics without importing it.** Tests (4): bh-entropy, bh-unitarity, hawking-temperature, entropy-bounds. Merged: no assumed first law, Hawking temperature, Euclidean action, island formula, thermal state or horizon area law; give S_R(t), the endpoint and the back-reaction. Met by: nobody.

9. **Must hold for the observed matter content.** Tests (4): one-loop-gravity, two-loop-divergence, cosmological-constant, newton-quantum-correction. Merged: matter outside the gravity multiplet, supersymmetry broken as observed, matter's vacuum energy, a computed term per massless field. Met by: nobody; string theory and supergravity pass one-loop-gravity with supersymmetric content only.

10. **Must derive universal coupling of matter, not put it in.** Tests (3): gr-limit, equivalence-principle, graviton-spin2. Merged: no minimal coupling by hand, no species-dependent loop terms, equal soft couplings. Met by: string theory and supergravity show the soft theorem perturbatively about flat space; nobody otherwise.

11. **Must be finite or fixed by finitely many inputs at every order, and, if discrete, have a continuum limit with physics held fixed.** Tests (2): two-loop-divergence, one-loop-gravity. Merged: all-order finiteness without truncation, removal of the cutoff. Met by: nobody; restricted settings only.

## The three a framework most needs to address (my judgment)

- **Requirement 2**, the low-energy limit: seven tests lean on a limit no approach derives.
- **Requirement 4**, the extra modes: six tests turn on fields whose masses are chosen.
- **Requirement 7**, the black hole in the theory's own variables: all five black-hole tests stop there.

Requirement 1 touches more tests, but declaring inputs meets it, so I rank it below (judgment).

## Sources
The 18 files `synthesis/<test-id>.md`. `gw-speed.md` was read as submitted on branch `task/951`, not yet accepted.
