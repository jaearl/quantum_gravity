# Attack: what the inflationary Higgs coupling does elsewhere

Target: `higgs-coupling-content`. **Verdict: weakened. Outcome: needs a stated change. Route: inconsistency.** The unitarity scales agree with the literature, but with the note's own content the self-coupling at the inflation scale is not free: one row of its table is not available, one is unstable, and the third needs a top mass about 1.9σ below the measured one. Disclosure: not the note's author; `zero-action-gravity` files were committed under this account in other sessions.

## 1. The self-coupling is fixed by assumption 1

Assumption 1 makes the Standard Model the whole content, so λ_h at high scales is computed, not chosen. Buttazzo et al. [1, Eq. 61, the λ line] give λ(M_Pl) = −0.0143 − 0.0066 (M_t/GeV − 173.34) + 0.0029 (M_h/GeV − 125.15), and absolute stability needs M_t < 171.53 ± 0.42 GeV [1, Eq. 66]. The LHC combination is 172.52 ± 0.33 GeV [2, abstract]. So λ(M_Pl) = −0.0087 (this leaves out the line's α₃ term, +0.0018 (α₃(M_Z) − 0.1184)/0.0007; at α₃ = 0.1180 it gives −0.0098, which strengthens the point), and λ > 0 is 1.9σ away by Eq. 66 (check block). Setting Eq. 61 itself to zero gives M_t = 171.17 GeV at its α₃ = 0.1184, 2.5σ away; the two differ by 0.4 GeV. Row by row:

- **λ_h = 0.13.** The electroweak-scale value, not reached at 10¹⁷ GeV for any allowed top mass.
- **λ_h = 0.01.** [1]'s formula needs M_t = 169.7 GeV, more than 8 experimental errors low.
- **λ_h negative, ξ_h = +6.9 × 10⁴.** The note's source for the amplitude finds inflation in three cases only: (a) ξ_h > 0, λ_h > 0; (b) ξ_h < 0, λ_h > 0; (c) ξ_h < 0, λ_h < 0 [3, Sec. V]. In (c) the Higgs "stays at h = 0 during inflation", and after inflation the vacuum survives only for |ξ_h| ≲ O(10) [3, Eqs. 54–55]. The note needs ξ_h > 0 to get G > 0, so with λ_h < 0 it is in none of the three cases: the origin is unstable during inflation and the quartic term does not stop the field. `attacks/codinhood-7.md` (Sec. 2) argued the same for ξ = −2.06.

What is left is 0 < λ_h ≲ 0.005, the 1.9σ corner (λ_h = 0.005 needs M_t ≈ 170.4 GeV by Eq. 61). There ξ_h ≲ 3.2 × 10³ and 1/ℓ ≳ 2.7 × 10¹⁷ GeV. The note's range "4 × 10³ to 7 × 10⁴" becomes "below about 3 × 10³, if the vacuum is stable". Not checked: threshold corrections near M_P/ξ_h; they would be new parameters.

## 2. Unitarity: consistent, at leading order in 1/4

`development/unitarity.md` puts the spin-0 tree bound at a₀πm = ½ with a₀ = S/(2(N₁ − g)). For this content a₀ ≈ 3ξ_h, and the bound is E = 1.45 M_P/ξ_h for every row: the published M_P/ξ_h cutoff of Higgs inflation, quoted in [3, Sec. V]. The note's resonance lies below it in each row. No inconsistency.

The range where only the resummed propagator is usable (`unitarity.md`, Result 3) now starts at 0.001/ℓ to 0.004/ℓ, not 0.13/ℓ. And the resummation is leading order in one over the number of scalars. Ema [4, Sec. 3.3] says the large-N_s limit "could be a subject of discussion for the Higgs inflation with N_s = 4". Here the four Higgs components carry all but 10⁻⁴ of 1/G, so the framework's 1/N expansion is one in 1/4 here.

## 3. Cells that move

| Cell | Now | With this content |
|---|---|---|
| `bh-entropy` | statistical part 78 units against 39.6 | 78 against 7.6 × 10⁴ or more: about 0.1 per cent of A/4G is entanglement, the rest one field's contact term. Still partial |
| `entropy-bounds` | T\* = 0.165/ℓ; naive count peaks at 1.51 A/4G | T\* ≥ 7/ℓ, so T/T\* < 0.14 below the cutoff. Improves |
| `tensor-modes` | not-addressed | r = 0.003, conditional on section 1 |
| `newton-quantum-correction` | spin-0 coefficient for massless scalars | 10⁷ times larger, but only inside the Higgs Compton wavelength (`decoupling.md`); no measured distance |

`ppn-gamma`, `inverse-square-short-range` and `hawking-temperature` do not move. Revision 4's prediction 3 ("Hubble rate below about 10⁸ GeV") contradicts the note.

## 4. The note's main gap is smaller than it says

Kill condition 1 worries that the field at horizon exit is 1.5/ℓ. What matters for 1/G is the Higgs components' own masses, 3λ_hh² and λ_hh². If a massive field's share of 1/G carries the factor E₂(m²ℓ²) (the proper-time integral with the cut at ℓ²; **assumed**, not taken from a development file), the shares fall to 0.87 and 0.95 at λ_h = 0.005, against 0.18 and 0.48 at 0.13. The W and top weigh a few units in 10⁵.

```check
from math import pi, sqrt, exp
MP = 2.435e18
lamPl = lambda mt, mh=125.20: -0.0143 - 0.0066 * (mt - 173.34) + 0.0029 * (mh - 125.15)
assert abs(lamPl(172.52) + 0.0087) < 2e-4
assert abs((172.52 - 171.53) / sqrt(0.42 ** 2 + 0.33 ** 2) - 1.85) < 0.02
mt01 = 173.34 - (0.0143 + 0.01) / 0.0066
assert abs(mt01 - 169.66) < 0.01 and (172.52 - mt01) / 0.33 > 8
def E2(x, n=20000):
    return sum(exp(-x * n / (i + 0.5)) for i in range(n)) / n
for lam, xi in ((0.13, 1.57e4), (0.01, 4.5e3), (None, 6.9e4), (0.005, sqrt(2e9 / (200 + 14 / (4 * pi ** 2))))):
    N = 24 * xi - 12
    a0 = 4 * (1 + 6 * xi) ** 2 / (2 * N)
    assert abs(a0 - (3 * xi + 2.5)) < 0.01
    El = sqrt(1 / (2 * pi * a0))                       # spin-0 tree bound, in units of 1/l
    cut = 2 * pi * MP / sqrt(xi)
    assert abs(El * cut / (MP / xi) - 1.447) < 0.002 and 0.0008 < El < 0.0042  # 0.001/l to 0.004/l
    assert sqrt(7.5 * N / (pi ** 4 * 112)) > 7 and 78 / N < 1.1e-3
    if lam == 0.005:
        assert abs(xi / 3.16e3 - 1) < 0.01 and abs(cut / 2.72e17 - 1) < 0.01
        assert abs(E2(3 * lam * 2.25) - 0.87) < 0.01 and abs(E2(lam * 2.25) - 0.945) < 0.01
        assert 1e7 < 4 * (1 + 6 * xi) ** 2 / 74 < 3e7     # spin-0 weight S against 74
    if lam == 0.13:
        assert abs(E2(3 * lam * 2.25) - 0.18) < 0.01 and abs(E2(lam * 2.25) - 0.48) < 0.01
assert abs(sqrt(7.5 * 39.6 / (pi ** 4 * 112)) - 0.165) < 0.001   # reproduces the cell's T*
```

## How fatal

Without Higgs or R² inflation nothing fixes ξ_h, as the note says. Not fatal to requirement 9 as a conditional claim: any ξ_h above 2.15 meets the content condition. Fatal to two of the three rows, and "fixed by data" holds only if the electroweak vacuum is absolutely stable, which present masses disfavour at 1.9σ.

## Sources

1. Buttazzo et al. 2013, arXiv:1307.3536, Eqs. 61 and 66. **Opened** in part.
2. ATLAS and CMS 2024, arXiv:2402.08713. **Abstract opened.**
3. Ema 2017, arXiv:1701.07665, Secs. IV and V, Eqs. 52–56. **Opened** in part.
4. Ema 2019, arXiv:1907.00993, abstract, Sec. 3.3, Sec. 5. **Opened** in part.
5. `proposals/zero-action-gravity/`: `development/unitarity.md`, `de-sitter-scalar.md`, `decoupling.md`, `cone-metric-share.md`; `scorecard/bh-entropy.md`, `entropy-bounds.md`, `tensor-modes.md`, `newton-quantum-correction.md`; `attacks/codinhood-7.md`, Sec. 2.

Not opened: Herranen et al. 2014 beyond its abstract; Burgess, Lee & Trott 2009 (downloaded, the cutoff statement not located, so not cited).
