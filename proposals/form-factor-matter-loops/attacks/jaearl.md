# Attack on `form-factor-matter-loops`: kill conditions 1 and 2 do not fire; kill condition 3 does

Attacker: jaearl (not the author). How fatal: **needs a change.** Outcome needs-change, route inconsistency (Step 5 only).

**Verdicts.** Kill condition 1 (the C² term not adding to e^H): **does not fire.** Kill condition 2 (the imaginary part removing the zero): **does not fire**; the zero becomes a complex pair on the first sheet and is the lowest of a tower. Kill condition 3 (a complex zero near M for the power-law class): **fires.**

## What the note says

> "The C² term enters the spin-2 denominator as in quadratic gravity, added to the form factor. **Assumed**, not from a source." (assumption 3)

> "A real zero needs 2M²F/M̄_Pl² of order one … None in any range the logarithm reaches." (Step 5)

## 1. Assumption 3 follows from the action (kill condition 1)

Modesto & Rachwał [1, Sec. 2] (TeX source) write the gravitational Lagrangian as R plus G_μν [(e^{H(−□_Λ)} − 1)/□] R^μν. The non-local term is itself quadratic in curvature, with operator (e^H − 1)/□ between the two curvatures. A local curvature-squared counterterm is the member of the same family with a constant in place of that operator. **Derived from that form:** at second order in the field the two add, so the spin-2 denominator is k²[e^H + c k²] with c fixed by the C² coefficient, which is the note's Step 3. [1, Sec. 3] gives the divergence with β_C² = N_s/120 + N_f/20 + N_v/10 as the note quotes, and says matter's contribution is "exactly the same like evaluated for semiclassical gravity". I did not check the factor 2F/M̄² beyond the note's own derivation from quadratic gravity.

## 2. With the cut (kill condition 2)

D(z) = e^z + (2M²/M̄²) z [F + b ln z], z = k²/M² Euclidean, μ = M, b = 4.72/(16π²), principal logarithm (cut on the timelike axis). **Computed** (check block), zeros in the upper half plane of the first sheet; each has a conjugate:

| M | F | n = 0 | n = 1 | n = 2 | \|z₀\|^{1/2} |
|---|---|---|---|---|---|
| 0.013 eV | 0.03 | −130.85 + 0.487i | −130.85 + 6.716i | −130.85 + 12.945i | 11.44 |
| 0.013 eV | 10⁸ | −110.98 + 10⁻⁹i | −110.98 + 6.227i | −110.98 + 12.455i | 10.54 |
| 10¹⁵ GeV | 0.03 | −14.19 + 0.656i | −14.14 + 6.480i | −13.96 + 12.391i | 3.77 |

- The zero survives. Its modulus moves by under one per cent from the note's table (11.5, 10.5) and by six per cent at 10¹⁵ GeV (4.0 → 3.77).
- It is no longer a real-mass pole. It is a conjugate pair on the physical sheet, Im z₀ ≈ arctan[πb/(F + b ln|z₀|)], not a second-sheet resonance: continuing through the cut from above gives no zero with Im z > 0 near it (check block). A pair of this kind is a Lee–Wick pair, and needs a prescription.
- The note's single pole is the n = 0 member of a tower spaced by about 2πi, present with or without the logarithm. The note should say so; "a negative-residue pole" undercounts.

## 3. Step 5 is wrong off the real axis (kill condition 3)

For the power-law form factor (γ = 3) there is no real zero, as Step 5 says. But e^H is doubly exponential in the sectors where Re z⁸ < 0, and there D vanishes however small the loop term is. **Computed**, constant F = 0.03, M = 0.013 eV: zeros at z = 1.2815 + 0.4001i, 1.3641 + 0.3709i, 1.4251 + 0.3604i, |k²| ≈ 1.34 to 1.47 M². They do not move away as M/M̄ → 0. So the split "exponential gets a pole, power law does not" is empty: both classes get complex poles, and the power-law class gets them closer to M.

## Changes needed

1. Assumption 3: cite the structure of [1, Sec. 2]; kill condition 1 can go.
2. Step 4: state the zeros as conjugate pairs with the tower; drop "negative residue" as the description.
3. Step 5 and the conclusion drawn from it: replace by the complex zeros near M.

## What was tried

- A branch on which the n = 0 zero disappears: none on the first sheet.
- Not done: residues; the logarithm in the power-law case; the R² sector; papers on dressed propagators other than [1] (Shapiro's argument is in my attack on `entire-form-factor-gravity`).

```check
import mpmath as mp
mp.mp.dps = 30
Mb, b = mp.mpf('2.435e18'), mp.mpf('4.72') / (16 * mp.pi ** 2)
def zero(M, F, n, sheet=1):
    e0 = 2 * (M / Mb) ** 2
    G = lambda z: F + b * (mp.log(z) - (2j * mp.pi if sheet == 2 else 0))
    z = mp.mpc(mp.log(e0), 2 * mp.pi * n + 0.3)
    for _ in range(400): z = mp.log(-e0 * z * G(z)) + 2j * mp.pi * n
    assert abs(mp.exp(z) / (e0 * z * G(z)) + 1) < 1e-20
    return z
want = {('1.3e-11', '0.03'): ((-130.85, 0.487), (-130.85, 6.716), (-130.85, 12.945), 11.44),
        ('1.3e-11', '1e8'): ((-110.98, 0.0), (-110.98, 6.227), (-110.98, 12.455), 10.54),
        ('1e15', '0.03'): ((-14.19, 0.656), (-14.14, 6.480), (-13.96, 12.391), 3.77)}
for (M, F), (*zs, mod) in want.items():
    for n, (re, im) in enumerate(zs):
        z = zero(mp.mpf(M), mp.mpf(F), n)
        assert abs(z - mp.mpc(re, im)) < 6e-3 and mp.im(z) > 0
    z0 = zero(mp.mpf(M), mp.mpf(F), 0)
    assert abs(mp.sqrt(abs(z0)) - mod) < 6e-3
    if F == '0.03': assert abs(mp.im(z0) - mp.atan(mp.pi * b / (mp.mpf(F) + b * mp.log(abs(z0))))) < 0.06
    assert mp.im(zero(mp.mpf(M), mp.mpf(F), 0, sheet=2)) < 0          # no second-sheet zero in Im z > 0 near it
assert abs(1 - 11.44 / 11.5) < 0.01 and abs(1 - 3.77 / 4.0 - 0.06) < 0.005
H = lambda z: (mp.euler + mp.log(z ** 8) + mp.e1(z ** 8)) / 2           # power law, gamma = 3
e = 2 * mp.mpf('0.03') * (mp.mpf('1.3e-11') / Mb) ** 2
for z0 in (mp.mpc(1.2815, 0.4001), mp.mpc(1.3641, 0.3709), mp.mpc(1.4251, 0.3604)):
    n = round(float(mp.im(H(z0) - mp.log(-e * z0)) / (2 * mp.pi)))
    z = mp.findroot(lambda x: H(x) - mp.log(-e * x) - 2j * mp.pi * n, z0, tol=1e-20)
    assert abs(z - z0) < 1e-3 and abs(mp.exp(H(z)) / (e * z) + 1) < 1e-12 and 1.33 < abs(z) < 1.48
```

## Sources

1. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** (TeX source): Sec. 2 (the action), Sec. 3 in full.
2. In this repository: the note attacked; my attack on `entire-form-factor-gravity` (pending).
