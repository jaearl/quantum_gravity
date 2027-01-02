# The entropy a thermal gas of the framework's species puts on a light-sheet, for zero-action-gravity

- proposal: zero-action-gravity, revision 3
- task: 3133

## Result

Units ħ = c = k = 1. "Ratio" means S divided by A/4G.

| Content | States | g_* | N₁ − g | T\* ℓ | T\*/8 · ℓ | Largest ratio, momenta below 1/ℓ | Horizon, bulk part only |
|---|---|---|---|---|---|---|---|
| Standard Model, 3 right-handed neutrinos, 70 scalars, g = 16 | 194 | 182 | 58 | 0.157 | 0.0196 | 1.66 (at T ≈ 0.8/ℓ) | 2.52 |
| Same without the scalars, Higgs ξ = −2.15, g = 16 | 124 | 112 | 39.6 | 0.165 | 0.0206 | 1.51 (at T ≈ 0.7/ℓ) | 1.92 |

ξ = −2.15 as in `development/kernel-poles-g16.md` (Result 2); −2.14 fails the spin-2 test.

1. **Fluid count.** On a light-sheet that starts with zero expansion in a uniform thermal gas and runs to its caustic, the entropy counted with the fluid's entropy density is S = (T/T\*) A/4G, with

$$
T_*^2 = \frac{90}{\pi^3 g_* G},\qquad (T_*\ell)^2 = \frac{7.5\,(N_1 - g)}{\pi^4 g_*}\quad\text{using } G = \frac{12\pi\ell^2}{N_1-g}
$$

So the count reaches A/4G at T\* ≈ 0.16/ℓ, well below the cutoff, and exceeds it above.

2. **With all momenta below 1/ℓ** the count peaks at 1.66 (1.51) times A/4G.

3. **None of this is a controlled violation.** Wherever the count is at or above the bound, the light-sheet is shorter than 2.7ℓ, under half the shortest wavelength allowed (2πℓ), and at the peak it is shorter than ℓ. Without the restriction it is shorter than 0.39/T, a sixth of a typical thermal wavelength. The fluid entropy density cannot be assigned to such a sheet. The Flanagan–Marolf–Wald condition that guarantees the bound holds only for T ≤ T\*/8 ≈ 0.02/ℓ.

4. **Horizon.** If only the fields' bulk entanglement entropy counts as entropy, a horizon carries 2.52 (1.92) times A/4G; it carries exactly A/4G only if the vectors' contact term, the ξ term and the metric's share are counted with their signs (`proposals/sector-entropy-positivity`).

**What it changes:** the framework has no derived bound and no established violation. The margin is set by (N₁ − g)/g_*, which gauge vectors lower.

## Conventions

- g_* = bosonic states + 7/8 fermionic states. First row: 98 bosonic (74 scalars, 12 vectors), 96 fermionic. Second: 28 and 96.
- N₁ = N_s(1 − 6ξ) + N_w − 4N_v; g = 16 (attack 5); 1/G = (N₁ − g)/(12πℓ²) (proposal).
- The cutoff is modelled as a sharp limit p < 1/ℓ on each mode's momentum in the gas rest frame. The proposal's cutoff is a proper-time one whose "structure at ℓ" is "not given", so this is an **assumption**; the unrestricted gas is given beside it.
- Massless fields, no interactions, flat space apart from the focusing the gas causes. Affine parameter λ normalised so k·u = −1.

## Calculation

**Step 1: the sheet.** With zero initial expansion and no shear, the Raychaudhuri equation (textbook; not opened) for the cross-section A = a² is a″ = −4πG T_kk a. For a radiation gas T_kk = (ρ + p) = 4ρ/3, so

$$
A(\lambda) = A_0\cos^2\omega\lambda,\qquad \omega^2 = \frac{16\pi}{3}G\rho,\qquad \lambda_c = \frac{\pi}{2\omega}
$$

**Step 2: the fluid count.** S = s∫A dλ = sA₀π/(4ω), so the ratio is R = πGs/ω = s√(3πG/16ρ).

**Step 3: thermal gas.** s = 4ρ/(3T) and ρ = π²g_*T⁴/30 give R = T√(π³g_*G/90) = T/T\*.

**Step 4: momenta below 1/ℓ.** s and ρ are integrated numerically over p < 1/ℓ with Bose and Fermi occupation at temperature T (a maximum-entropy state at fixed energy with that restriction), and R maximised over T. At large T the count falls again, as ln T/√T.

**Step 5: where the count can be trusted.**
- Length: Tλ_c = π/(8R) for the unrestricted gas, so R ≥ 1 means λ_c ≤ 0.39/T, against a typical thermal wavelength 2π/(2.7T) = 2.3/T. With the restriction, λ_c falls as T rises and is 2.67ℓ (2.59ℓ) at T\*, against a shortest wavelength 2πℓ; at the peak it is 0.45ℓ (0.56ℓ).
- Flanagan, Marolf & Wald prove the bound from two pointwise conditions [1, Eqs. 1.10–1.12]; the first is (s_a k^a)² ≤ T_kk/(16πG). For the gas, s_a k^a = s and T_kk = sT, so it reads s ≤ T/(16πG), that is T ≤ T\*/8.
- They also note that entropy is described by a current only in certain regimes and over certain scales [1, Sec. I.B]: not on scales short compared with the wavelength of the modes that carry it [1, after Eq. 1.12]. For their first set of hypotheses, modes only partly through the sheet are not counted [1, after Eq. 1.9].
- For free fields with small backreaction, the bound is proved for the vacuum-subtracted von Neumann entropy on the sheet [2, abstract]. That entropy is not the fluid count on a short sheet. Here the backreaction is not small (the sheet is closed by focusing), so the theorem does not apply directly.

**Step 6: horizon.** In units of A/(48πℓ²), the bulk entanglement entropies are 1 per scalar, 1 per Weyl fermion, 2 per vector (`proposals/sector-entropy-positivity/proposal.md`): 146 and 76 for the two contents, against N₁ − g = 58 and 39.6.

```check
import math
def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * f(a + k * h) for k in range(n + 1))
sb = lambda n: (1 + n) * math.log(1 + n) - n * math.log(n)
sf = lambda n: -(n * math.log(n) + (1 - n) * math.log(1 - n))
def gas(T, gb, gf, top):                                # entropy and energy density, momenta below top
    nb = lambda p: 1 / math.expm1(p / T); nf = lambda p: 1 / (math.exp(p / T) + 1)
    s = simpson(lambda p: p * p * (gb * sb(nb(p)) + gf * sf(nf(p))), 1e-9 * top, top)
    rho = simpson(lambda p: p**3 * (gb * nb(p) + gf * nf(p)), 1e-9 * top, top)
    return s / (2 * math.pi**2), rho / (2 * math.pi**2)
def run(T, gb, gf, N1g, top):                           # l = 1; returns ratio and T * sheet length
    s, rho = gas(T, gb, gf, top); G = 12 * math.pi / N1g
    return s * math.sqrt(3 * math.pi * G / (16 * rho)), T * math.pi / 2 / math.sqrt(16 * math.pi / 3 * G * rho)
for gb, gf, N1g, Ts, peak, Tpk, hor in [(98, 96, 58, 0.1566, 1.660, 0.8, 2.517), (28, 96, 39.6, 0.1650, 1.506, 0.7, 1.919)]:
    gs = gb + 7 / 8 * gf
    Tstar = math.sqrt(7.5 * N1g / (math.pi**4 * gs))
    assert abs(Tstar - Ts) < 1e-4 and abs(Tstar / 8 - Ts / 8) < 1e-4
    # steps 1-3: unrestricted gas reproduces s = (2 pi^2/45) g* T^3 and R = T/T*
    s, rho = gas(Tstar, gb, gf, 40 * Tstar)
    assert abs(s / (2 * math.pi**2 / 45 * gs * Tstar**3) - 1) < 1e-5
    R, TL = run(Tstar, gb, gf, N1g, 40 * Tstar)
    assert abs(R - 1) < 1e-5 and abs(TL - math.pi / 8) < 1e-5
    # FMW Eq. 1.10 as an equality at T*/8: s = T / (16 pi G)
    T8 = Tstar / 8; G = 12 * math.pi / N1g
    assert abs((2 * math.pi**2 / 45 * gs * T8**3) / (T8 / (16 * math.pi * G)) - 1) < 1e-9
    # step 4: momenta below 1/l
    Rs = {T: run(T, gb, gf, N1g, 1.0) for T in (Tstar, 0.4, Tpk - 0.1, Tpk, Tpk + 0.1, 1.5, 3.0)}
    assert abs(Rs[Tpk][0] - peak) < 2e-3 and Rs[Tpk][0] >= max(Rs[Tpk - 0.1][0], Rs[Tpk + 0.1][0])
    assert Rs[3.0][0] < Rs[1.5][0] < Rs[Tpk][0] and Rs[Tstar][0] < 1 < Rs[0.4][0]
    lens = [Rs[T][1] / T for T in sorted(Rs)]            # sheet length in units of l
    assert lens == sorted(lens, reverse=True) and 2.55 < lens[0] < 2.7 < 0.43 * 2 * math.pi
    assert abs(Rs[Tpk][1] / Tpk - (0.447 if gb == 98 else 0.566)) < 2e-3   # at the peak, shorter than l
    # step 6
    Ns, Nw, Nv = (74, 48, 12) if gb == 98 else (4, 48, 12)
    assert gb == Ns + 2 * Nv and gf == 2 * Nw and abs((Ns + Nw + 2 * Nv) / N1g - hor) < 1e-3
assert abs(4 * (1 + 6 * 2.15) + 48 - 48 - 16 - 39.6) < 1e-9 and 74 + 48 - 48 - 16 == 58
assert abs(2 * math.pi / 2.7 - 2.33) < 0.01 and (math.pi / 8) / 2.33 < 1 / 5.9
```

## What it changes

- The proposal lists `entropy-bounds` under "The rest: not yet checked". It can now say: "A fluid count of a thermal gas of the framework's species reaches A/4G at T\* = √(7.5(N₁ − g)/(π⁴g_*))/ℓ ≈ 0.16/ℓ; the count is reliable only below T\*/8; no controlled violation is known and no bound is derived."
- **Scorecard.** `scorecard/entropy-bounds.md` is not-addressed. This file gives the number the cell asked for. It does not give a pass (no bound derived, no area scaling of a state count), a partial (the horizon case equals A/4G only under an unproved reading of the contact terms) or a fail (no controlled entropy where the count exceeds the bound). It would support "consistent" at most; that is the coordinator's call, and the excess of 1.5 to 1.7 in the naive count should be quoted with it.
- **A structural point.** For scalars alone (T\*ℓ)² = 7.5/π⁴ whatever their number: inducing G from the same species removes the usual species problem. Gauge vectors spoil this, since each adds 2 to g_* and takes 4 from N₁.

## What was tried and not done

- Done: the unrestricted gas reproduces the Stefan–Boltzmann entropy and R = T/T\* numerically.
- Not done: a von Neumann entropy on the light-sheet; light-sheets with shear or initial contraction; a spherical ball of gas; masses; a smooth cutoff in place of the sharp one; the entropy of the metric's own modes.

## Review notes (review 733, not reasons to reject)

- Step 5, third bullet: the passage the argument needs is the one after Eq. 1.11 of [1], that a local entropy flux cannot make sense on scales short compared with the wavelength.
- Eq. 1.10 of [1] has a free constant α₁ tied to α₂ by Eq. 1.12; 1/(16π) is the paper's choice. For a uniform gas the gradient condition is empty, and α₁ up to 1/π is allowed, which raises the guaranteed range to T ≤ T\*/2.
- "For scalars alone … whatever their number" holds at leading order in g/N; with the metric's share kept, (T\*ℓ)² = 7.5(N_s − g)/(π⁴N_s).
- With the cutoff the count crosses 1 at T = 0.165/ℓ (0.177/ℓ), where the sheet is 2.44ℓ (2.30ℓ); "shorter than 2.7ℓ" is an upper bound. The peaks are at T = 0.78/ℓ and 0.68/ℓ.

## Sources

1. Flanagan, Marolf & Wald 2000, "Proof of Classical Versions of the Bousso Entropy Bound and of the Generalized Second Law", arXiv:hep-th/9908070, Eqs. 1.9–1.12. **Opened** in part (ar5iv; abstract and Sec. I around those equations).
2. Bousso, Casini, Fisher & Maldacena 2014, "Proof of a Quantum Bousso Bound", arXiv:1404.5635. **Abstract opened** (and the introduction to Eq. 1.2).
3. `proposals/zero-action-gravity/proposal.md` (revision 3); `scorecard/entropy-bounds.md`; `attacks/codinhood-5.md`; `proposals/sector-entropy-positivity/proposal.md`; `constraints/entropy-bounds.md`.

Disclosure: I wrote the seven attacks, the scorecard cell and the sector-entropy-positivity note.
