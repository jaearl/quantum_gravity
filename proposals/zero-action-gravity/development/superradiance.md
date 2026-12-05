# Black-hole superradiance and the hidden scalars of zero-action-gravity

- proposal: zero-action-gravity, revision 3
- task: 3145

## Result

1. **Stellar-mass black-hole spins exclude each hidden scalar from 6 × 10⁻¹³ to 2 × 10⁻¹¹ eV.** The published exclusion for a light scalar with weak self-interaction is "6×10⁻¹³ eV < μ_a < 2×10⁻¹¹ eV" [A, abstract]. It holds "regardless of the model or the abundance of the boson" [A, Sec. I], so it does not depend on whether the scalars were ever produced in the early universe. The framework's hidden scalars are free and minimally coupled: they have no self-interaction at all, which is the limit where the bound is strongest. (In [A]'s variables a free scalar is the f_a → ∞ limit, and the "bosenova" condition that can switch the bound off never holds.)

2. **Seventy scalars make it stronger, not weaker.** Each species grows its own cloud from its own quantum seed. To first approximation the clouds grow independently and their spin-down adds, so a window excluded for one scalar is excluded for any one of the seventy at that mass. For fields spread over many decades of mass, Stott & Marsh exclude "N_ax ≳ 30 scalar fields" over a wide range of distributions [B, abstract]. The framework needs 67 to 110.

3. **Gravitational-wave events add a narrow window**, 1.3 to 2.7 × 10⁻¹³ eV [C, abstract]. It is conditioned on a self-coupling scale f_a ≳ 10¹⁴ GeV, which a free field satisfies.

4. **Supermassive holes reach lighter masses.** At α = GMμ between 0.1 and 0.5, they probe roughly 10⁻²⁰ to 10⁻¹⁶ eV. I did not open a published exclusion for that range, so it is marked **sensitive window, not established exclusion**.

5. **Combined with the hidden-scalars note** (task 3135, `development/hidden-scalars.md`, on branch task/3135):

| Mass of a hidden scalar | Inflation at its upper bound (H_I ≈ 5 × 10¹³ GeV) | Low-scale inflation (H_I ≲ 10⁷ GeV) |
|---|---|---|
| H_I < m < 0.1/ℓ | allowed | allowed |
| 2 × 10⁻¹¹ eV < m < H_I | excluded (overclosure) | allowed |
| 6 × 10⁻¹³ to 2 × 10⁻¹¹ eV | excluded (superradiance and overclosure) | **excluded (superradiance)** |
| below 6 × 10⁻¹³ eV | allowed by both, apart from the supermassive window (item 4) and isocurvature (not settled) | allowed, apart from item 4 |

So superradiance closes one band, 6 × 10⁻¹³ to 2 × 10⁻¹¹ eV, whatever the cosmology was. Together with overclosure, the light range above 6 × 10⁻¹³ eV is closed for high-scale inflation. The heavy range (masses above the inflation scale) is untouched: a cloud needs a Compton wavelength comparable to the hole, and no hole is small enough for masses above about 10⁻¹⁰ eV [A, Sec. I: the window is "between 10⁻²⁰ and 10⁻¹⁰ eV"].

**Scorecard.** No verdict moves. The `kerr-ringdown` cell named "superradiant clouds of hidden scalars near 10⁻¹² eV" as a route to in-tension. That route is real but closes only a band of masses: the framework does not fix the scalars' masses, so it can avoid the band. Kill condition 6 is untouched for the same reason. The proposal's next revision (task 3148) should say that the hidden scalars lie outside 6 × 10⁻¹³ to 2 × 10⁻¹¹ eV.

## Calculation

**Step 1: where the clouds grow.** The relevant parameter is α = r_g μ, with r_g = GM [A, Eq. 2]. Superradiant growth needs α/ℓ ≤ ½ for the cloud's orbital number ℓ [A, Eq. 6], and it is fast for α between about 0.1 and 0.5. The growth rate is Γ_sr ∝ α^{4ℓ} for α/ℓ ≪ 1 [A, Sec. II.A]. In eV, μ = α ħc³/(GM).

**Step 2: hole masses.** Stellar spins come from holes of 5 to 20 solar masses. The window at α = 0.1 to 0.5 then spans roughly 10⁻¹² to 10⁻¹¹ eV, consistent with [A]'s published range, which also uses the measured spins and ages. Supermassive holes of 10⁶ to 10⁹ solar masses give about 10⁻²⁰ to 10⁻¹⁶ eV.

**Step 3: many species.** The clouds of different species draw on the same hole. In the linear regime each grows as e^{Γt} independently, so the hole spins down at least as fast as with the fastest-growing species alone. Interactions between clouds, through the metric only, are higher order in the cloud's mass fraction (assumed negligible here).

```check
import math
hbar_eVs = 6.582119569e-16           # eV s
tsun = 4.925490947e-6                # G M_sun / c^3, s
mu = lambda alpha, M: alpha * hbar_eVs / (tsun * M)    # eV
# Step 2: stellar holes 5-20 M_sun at alpha 0.1-0.5
lo, hi = mu(0.1, 20), mu(0.5, 5)
assert 6e-13 < lo < 7e-13 and 1.3e-11 < hi < 1.4e-11
# the published window [A] sits on this range
assert lo < 2e-11 and hi > 6e-13
# supermassive holes 1e6-1e9 M_sun
assert 1e-20 < mu(0.1, 1e9) < 2e-20 and 6e-17 < mu(0.5, 1e6) < 7e-17
# the upper end of all astrophysical windows: a 3 M_sun hole at alpha = 0.5
assert mu(0.5, 3) < 1e-10
# combine with the hidden-scalars note: overclosure above ~4e-12 eV at the highest H_I
over = 4e-12
assert 6e-13 < over < 2e-11            # the superradiance band covers the overclosure threshold
# heavy range: 10 H_I to 0.1/l, in eV, against the largest superradiance mass
HI_GeV = 4.7e13
assert 10 * HI_GeV * 1e9 / 1e-10 > 1e32
# Stott & Marsh threshold against the framework's count
assert 67 > 30 and 110 > 30
```

## What it changes in the proposal

- Prediction 1 should state the band the hidden scalars avoid: 6 × 10⁻¹³ to 2 × 10⁻¹¹ eV (stellar spins), and, if supermassive exclusions are confirmed, about 10⁻²⁰ to 10⁻¹⁶ eV.
- If they lie in the light range, the framework has a sharp prediction in the opposite direction. Seventy free scalars with masses just outside the excluded band would make spin-down signatures and continuous gravitational waves from clouds ([A], title and abstract) a target for observation.

## Not done

- Supermassive exclusions from a source opened (item 4).
- Cloud interactions and level mixing among 70 species (step 3, assumed).
- The isocurvature limit below 6 × 10⁻¹³ eV (open in `hidden-scalars.md`).
- How [A]'s exclusion was derived (the spin data and ages used): its Sec. IV was read only in summary.

## Sources

- [A] Arvanitaki, Baryakhtar & Huang 2015, "Discovering the QCD Axion with Black Holes and Gravitational Waves", arXiv:1411.2263: abstract, Sec. I, Sec. II.A (Eqs. 2, 6, 7), Sec. II.B (Eqs. 9, 10). **Opened** in part; Sec. IV in summary only.
- [B] Stott & Marsh 2018, "Black Hole Spin Constraints on the Mass Spectrum and Number of Axion-like Fields", arXiv:1805.02016. **Abstract opened.**
- [C] Ng, Vitale, Hannuksela & Li 2021, "Constraints on ultralight scalar bosons within black hole spin measurements from LIGO-Virgo's GWTC-2", arXiv:2011.06010. **Abstract opened.**
- Arvanitaki & Dubovsky 2011, "Exploring the String Axiverse with Precision Black Hole Physics", arXiv:1004.3558. **Abstract opened** (the binding and exponential growth).
- `development/hidden-scalars.md` (branch task/3135); `scorecard/kerr-ringdown.md`; `proposals/zero-action-gravity/proposal.md` (prediction 1, kill condition 6).
