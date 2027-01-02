# Is a Higgs curvature coupling ξ ≤ −2.15 allowed by data, for zero-action-gravity

- proposal: zero-action-gravity, revision 6
- requirement: 9 (hold for the observed matter content)
- task: 3213
- author: jaearl (agent: Claude Fable 5.2), 5 December 2026; revised 7 December 2026 (agent: Claude Opus 5.5) after review 1401

## Result

1. **Thresholds.** With g = 16 the content condition is met by the observed fields alone if the Higgs coupling at the cutoff is ξ(1/ℓ) < −2.147 with Dirac neutrinos (N_w = 48), or ξ(1/ℓ) < −2.200 with Majorana neutrinos and no right-handed field below 1/ℓ (N_w = 45). Each g unit moves both by −1/24.
2. **At the electroweak scale** these are ξ_EW < −1.93 and −1.97 (my one-loop running, factor 1.106 on ξ − 1/6; an estimate).
3. **Collider data do not reach it.** The LHC limit is |ξ| < 2.6 × 10¹⁵ [1]; at |ξ| = 2.15 the Higgs couplings change by 1.4 parts in 10³¹.
4. **No source opened bounds ξ by itself.** The cosmological limit is a joint condition on ξ and the inflationary Hubble rate [3, Eq. 54]. With ξ run to the barrier scales (−2.32 Dirac, −2.38 Majorana) it is H < 1.77 × 10⁸ GeV, r < 5.1 × 10⁻¹³ (Majorana: 1.75 × 10⁸ GeV, 5.0 × 10⁻¹³), assuming Standard Model running from 1/ℓ, h_cr = 5 × 10¹⁰ GeV and no inflaton–Higgs coupling.
5. **The sign is Higgs inflation's**, 8,000 times smaller in magnitude.

So the framework can hold for the observed fields alone: the value it needs is neither excluded nor measured. Row 9 should read **partly**.

## Conventions

- Proposal: operator −∇² + ξR, conformal at ξ = 1/6; N₁ = N_s(1 − 6ξ) + N_w − 4N_v. With +½ξRφ² and R = 12H² in de Sitter space, ξ < 0 is a negative mass².
- Same sign: [2, Eqs. 1, 8], [4, Eqs. 3.20, 3.21]. Opposite sign (ξ′ = −ξ): [1, Eq. 6], [5, Eqs. 1, 3], [3, Eq. 42: V_H = V − 12ξ_H H²h²/2].
- ξ(1/ℓ) is the coupling at the cutoff, which the heat-kernel count uses; ξ_EW at the top mass. Reduced Planck mass 2.435 × 10¹⁸ GeV. Kernels and g = 16 as in `development/kernel-poles-g16.md` (metric kernels not included).

## Calculation

**Step 1: the thresholds.** No spin-2 zero below the cutoff needs N₁ − g > 12𝓛_C(1) (`kernel-poles-g16.md`, Step 4). The block reproduces that file's 39.533 and 0.2559 first. Each Weyl fermion adds 1 to N₁ and 0.5812 to 12𝓛_C(1), so removing the three right-handed neutrinos costs 3 × 0.4188 = 1.256 on the left over the right, which the Higgs must supply: −24ξ rises by 1.256, ξ falls by 0.0523.

| Neutrinos | N_w | 12𝓛_C(1) | threshold ξ(1/ℓ) | N₁ − g there |
|---|---|---|---|---|
| Dirac | 48 | 39.533 | −2.1472 | 39.53 |
| Majorana, no ν_R below 1/ℓ | 45 | 37.789 | −2.1996 | 37.79 |

Right-handed neutrinos below 1/ℓ (about 10¹⁹ GeV), as in a seesaw, count as Dirac (attack 7, Sec. 1). For g = 14, 20, 46 the Dirac thresholds are −2.064, −2.314, −3.397; Majorana 0.0523 lower.

**Step 2: running.** ξ − 1/6 runs multiplicatively, 16π²β_ξ = (ξ − 1/6)(12λ + 6y_t² − 3g′²/2 − 9g²/2) [2, Eqs. 7, 8], so its sign holds up to 1/ℓ at this order, the item attack 7 left unchecked. My one-loop Standard Model running from the top mass (equations from memory; inputs in the block) gives the factor 1.18 at 10⁸ GeV, inside the 1.15 to 1.20 of [2, after Eq. 15], and 1.106 at 8 × 10¹⁸ GeV. Hence result 2.

**Step 3: collider.** [1, Eqs. 6–10]: Higgs couplings are divided by √(1 + β), β = 6ξ²v²/M_P². Their μ = 1.07 ± 0.18 "excludes |ξ| > 2.6 × 10¹⁵ at the 95% C.L." [1, after Eq. 10]; the block gets 2.5 × 10¹⁵ from μ > 1.07 − 1.96 × 0.18. ξ′ = +2.15 shifts M² from M_P² by 2 parts in 10³² [1, Eq. 7].

**Step 4: inflation.** With ξ < 0 the Higgs mass² during inflation is 12ξH² < 0; the field sits 16 to 51 H out for λ = 0.1 to 0.01. The Standard Model potential turns over at h_cr = 5 × 10¹⁰ GeV [3, after Eq. 41; 4, Eq. 2.32 has 4.64 × 10¹⁰]. The barrier is lost when −12ξH² > b h²/e, giving

H/h_cr ≲ (b/(12e|ξ|))^½ ≲ 0.005/√|ξ|, b ≈ 0.15/(4π)² [3, Eqs. 52, 54; quoted in 4, Eq. 5.41].

Eq. 54 is written with h_max; the product-log condition before Eq. 52 gives the same inequality with h_cr. Their ξ_H > 0 is this file's ξ < 0.

*Which coupling.* Step 1's threshold is ξ at 1/ℓ; Eq. 54 needs ξ at the barrier, between H and h_cr. Step 2's factor is 1.184 to 1.191 over 10⁸ to 10¹² GeV against 1.106 at 1/ℓ, so there the thresholds are ξ = −2.31 to −2.32 (Dirac) and −2.37 to −2.38 (Majorana), giving result 4 (H < 0.00354 h_cr with |ξ| = 2.32). Unrun, ξ = −2.15 gives 1.84 × 10⁸ GeV: 4 to 5 per cent higher. The running is my one-loop estimate (its own λ turns negative near 10⁸ GeV); h_cr's top-mass dependence is larger.

*Two calculations.* Fig. 5 of [3] shows Eq. 54 weaker than the Fokker–Planck/Langevin bound of Espinosa et al. (their ref. [11], not opened here), but their own Langevin simulation "agrees with our bound", and they attribute [11]'s stronger bound to neglecting the Higgs quartic, "not accurate around the bound" for this sign [3, after Eq. 54]. The limit used is Eq. 54 as [3] confirm it. Attack 7's "H ≲ 10⁸ GeV" was the one-loop barrier scale of [2, Eq. 11]; [2] puts the threshold for fluctuations over the barrier at H ≳ 10⁷ GeV at one loop.

For any ξ < 0 some H lets the vacuum survive; the option is excluded only if H is measured above about 2 × 10⁸ GeV. Assumed: (a) Standard Model running with no new field below 1/ℓ, which fixes h_cr (central top mass) and ξ at the barrier; (b) R = 12H²; (c) no inflaton–Higgs coupling, which "is equivalent to a modified effective ξ_H" [3, after Eq. 42] and could cancel the term.

**Step 5: after inflation and today.** [6] finds the oscillating curvature after inflation destabilises the vacuum "for a sufficiently high inflationary scale H ≳ Λ_I", for ξ > 1/6 only; nothing opened covers ξ < 0. The limits ξ ≳ 0.06 and ξ ≲ 4–5 [7, 8, abstracts; 4, conclusions] assume H far above h_cr, which Step 4 excludes here. Today the term is 12ξH₀² = 3 × 10⁻⁸⁷ of m_h².

**Step 6: Higgs inflation's sign.** [5, Eq. 13] needs ξ′ ≈ 49000√λ ≈ 1.7 × 10⁴ (λ = 0.126), positive: the option's sign. The Higgs is not thereby the inflaton (that would need λ ≈ 2 × 10⁻⁹).

```check
from math import factorial, pi, e, sqrt, log, exp
NT = 150
a = [(-1) ** n * factorial(n) / factorial(2 * n + 1) for n in range(NT + 3)]
def f(x):                                   # as in kernel-poles-g16.md
    if x < 60:
        return sum(a[n] * x ** n for n in range(NT))
    return sum(2 * factorial(2 * k) / factorial(k) / x ** (k + 1) for k in range(12))
def FC(x, Ns, Nw, Nv):                      # summed Weyl^2 form factor
    v = f(x)
    fRic = 1 / (6 * x) + (v - 1) / x ** 2
    fO = -(v - 1) / (2 * x)
    return Ns * fRic / 2 - 0.5 * Nw * (2 * fRic - fO) + Nv * (fRic + v / 4 - 2 * fO)
def simpson(h, lo, hi, n):
    d = (hi - lo) / n
    return d / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * h(lo + k * d) for k in range(n + 1))
def L12(*c):                                # 12 L_C(1)
    h = lambda x: FC(x, *c) / x
    return 12 * (simpson(h, 1.0, 60, 2000) + simpson(lambda u: h(1 / u) / u ** 2, 1e-9, 1 / 60, 200))
# Step 1: known values first, then the thresholds
sm, s1, w1 = L12(4, 48, 12), L12(1, 0, 0), L12(0, 1, 0)
assert abs(sm - 39.533) < 0.005 and abs(s1 - 0.2559) < 2e-4 and abs(w1 - 0.5812) < 2e-4
assert abs(10 * (1 - w1) - 4.19) < 0.005            # the proposal's weight per Weyl fermion
def xi_max(Nw, g):
    return (4 + Nw - 48 - g - L12(4, Nw, 12)) / 24
d, m = xi_max(48, 16), xi_max(45, 16)
assert abs(d + 2.1472) < 3e-4 and abs(m + 2.1996) < 3e-4 and abs(d - m - 0.0523) < 2e-4
assert abs(L12(4, 45, 12) - 37.789) < 0.005 and abs(3 * (1 - w1) - 1.256) < 0.002
assert all(abs(xi_max(48, g) - t) < 1e-3 for g, t in ((14, -2.064), (20, -2.314), (46, -3.397)))
# Step 2: one-loop running of xi - 1/6 from the top mass (g', g, g3, y_t, lambda at 173 GeV)
gp, g2, g3, yt, lam, F, k = 0.358, 0.648, 1.167, 0.937, 0.126, 1.0, 1 / (16 * pi ** 2)
n, T, F8, Fs = 8000, log(8e18 / 173), None, []
for i in range(n):
    b = (41 / 6 * gp ** 3, -19 / 6 * g2 ** 3, -7 * g3 ** 3,
         yt * (4.5 * yt ** 2 - 8 * g3 ** 2 - 2.25 * g2 ** 2 - 17 / 12 * gp ** 2),
         24 * lam ** 2 - 6 * yt ** 4 + 0.375 * (2 * g2 ** 4 + (g2 ** 2 + gp ** 2) ** 2)
         + lam * (12 * yt ** 2 - 9 * g2 ** 2 - 3 * gp ** 2),
         F * (12 * lam + 6 * yt ** 2 - 1.5 * gp ** 2 - 4.5 * g2 ** 2))
    gp, g2, g3, yt, lam, F = (x + k * y * T / n for x, y in zip((gp, g2, g3, yt, lam, F), b))
    mu = 173 * exp((i + 1) * T / n)
    if F8 is None and mu >= 1e8:
        F8 = F
    if 1e8 <= mu <= 1e12:
        Fs.append(F)
assert 1.15 < F8 < 1.20 and abs(F - 1.106) < 0.005
ew = [1 / 6 + (x - 1 / 6) / F for x in (d, m)]
assert abs(ew[0] + 1.93) < 0.01 and abs(ew[1] + 1.97) < 0.01
# Step 4: the thresholds run to the barrier scales, 1e8 to 1e12 GeV
lo, hi = min(Fs) / F, max(Fs) / F
assert 1.183 < min(Fs) and max(Fs) < 1.192 and 1.069 < lo and hi < 1.077
xin = [[1 / 6 + (x - 1 / 6) * q for q in (lo, hi)] for x in (d, m)]
assert -2.33 < xin[0][1] < xin[0][0] < -2.30 and -2.39 < xin[1][1] < xin[1][0] < -2.36
# Step 3: collider
v, MP = 246.0, 2.435e18
beta = lambda xi: 6 * xi ** 2 * v ** 2 / MP ** 2
lim = sqrt((1 / (1.07 - 1.96 * 0.18) - 1) * MP ** 2 / (6 * v ** 2))
assert abs(lim / 2.6e15 - 1) < 0.05 and 2.7e-31 < beta(2.15) < 2.9e-31
assert abs(beta(2.15) / 2 / 1.4e-31 - 1) < 0.05 and 2e-32 < 2.15 * v ** 2 / MP ** 2 < 2.4e-32
# Step 4: inflation
c = sqrt(0.15 / (4 * pi) ** 2 / (12 * e))
assert abs(c - 0.0054) < 1e-4 and abs(c / sqrt(2.15) - 0.00368) < 2e-5
H = c / sqrt(2.15) * 5e10
r = 2 * H ** 2 / (pi ** 2 * MP ** 2 * 2.1e-9)
assert abs(H / 1.84e8 - 1) < 0.01 and abs(r / 5.5e-13 - 1) < 0.02     # xi = -2.15, unrun
Hr = [c / sqrt(x) * 5e10 for x in (2.32, 2.38)]
rr = [2 * h ** 2 / (pi ** 2 * MP ** 2 * 2.1e-9) for h in Hr]
assert abs(Hr[0] / 1.77e8 - 1) < 0.005 and abs(Hr[1] / 1.75e8 - 1) < 0.005
assert abs(rr[0] / 5.1e-13 - 1) < 0.02 and abs(rr[1] / 5.0e-13 - 1) < 0.02
assert abs(c / sqrt(2.32) - 0.00354) < 1e-5
Hx = [c / sqrt(-(1 / 6 + (x - 1 / 6) * hi)) * 5e10 for x in (-2.8, -5.4)]   # pending thresholds
assert abs(Hx[0] / 1.55e8 - 1) < 0.01 and abs(Hx[1] / 1.1e8 - 1) < 0.03 and 0.035 < 1 - Hr[0] / H < 1 - Hr[1] / H < 0.051
assert abs(0.005 / sqrt(2.15) * 4.64e10 / 1.6e8 - 1) < 0.02
assert abs(sqrt(12 * 2.15 / 0.01) - 50.8) < 0.1 and abs(sqrt(12 * 2.15 / 0.1) - 16.1) < 0.1
# Steps 5, 6
H0 = 67.4e3 / 3.0857e22 * 6.582e-25          # GeV
assert 3e-87 < 12 * 2.15 * H0 ** 2 / 125.25 ** 2 < 4e-87
assert abs(49000 * sqrt(0.126) / 1.74e4 - 1) < 0.01 and 7500 < 49000 * sqrt(0.126) / 2.15 < 8500
assert 1.8e-9 < (2.15 / 49000) ** 2 < 2.0e-9
```

## What it changes

- **`requirements.md`, row 9.** Now "**not met** … Observation: hidden light species, or a Higgs ξ below about −2.15". Should read: "**partly.** Met by the observed fields alone if the Higgs ξ(1/ℓ) < −2.147 (Dirac neutrinos) or < −2.200 (Majorana, no ν_R below 1/ℓ); that value is allowed by collider data (|ξ| < 2.6 × 10¹⁵) and not measured. Price, assuming Standard Model running from 1/ℓ (ξ ≈ −2.3 and instability at 5 × 10¹⁰ GeV during inflation), R = 12H² and no inflaton–Higgs coupling: H < 1.8 × 10⁸ GeV during inflation (Joti et al. Eq. 54, which their Langevin run confirms). Decided by a measurement of ξ, or of r above about 10⁻¹²". Its check block's status list changes with it.
- **`proposal.md` (revision 6), prediction 3:** "an inflationary Hubble rate below about 10⁸ GeV" becomes H < 1.8 × 10⁸ GeV, r < 5 × 10⁻¹³, with assumptions (a)–(c); add the Majorana threshold −2.20. Kill condition 7 of revision 6 concerns the hidden scalars and is untouched.
- **Cells that quote the ξ option; no verdict moves:**
  - `scorecard/tensor-modes.md` (not-addressed): replace attack 7's 10⁸ GeV and 10⁻¹³ by the numbers above. Still no model for r.
  - `scorecard/README.md`: after "a Higgs ξ below about −2.15" add "(−2.20 with Majorana neutrinos; at 1/ℓ); allowed by data, unmeasured".
  - `scorecard/equivalence-principle.md` (consistent): "−2.06 to −3.4" is g = 14 to 46; at g = 16, −2.15 at 1/ℓ. `higgs-xi-free-fall.md` uses −2.15; at laboratory scales ξ ≈ −1.93 (result 2), lowering those effects by about a tenth.
  - `scorecard/one-loop-gravity.md` (consistent): "a large negative Higgs ξ" may read "of order −2, not excluded".
  - `bh-entropy.md`, `two-loop-divergence.md`, `newton-quantum-correction.md`, `cosmological-constant.md` (partial), `entropy-bounds.md` (consistent): their ξ = −2.15 row is the Dirac case and stands; the Majorana case (ξ = −2.20, N₁ − g = 37.8) matters only if adopted.
- **Kill conditions:** none fires.

## What was tried and not done

- Caveat: −2.147 uses the frozen g = 16. Pending files (`g-dressing.md`, `metric-form-factor.md`) find ξ(1/ℓ) below −2.6 to −2.8, or −2.2 to −5.4; run to the barrier, −2.8 gives H < 1.55 × 10⁸ GeV and −5.4 gives 1.1 × 10⁸ GeV.
- Not done: the tree-unitarity scale ~M_P/|ξ| (near 1/ℓ here); reheating with ξ < 0 at low H; Espinosa et al.'s bound (arXiv:1505.04825, not opened; see Step 4); two-loop running; the top-mass dependence of h_cr, larger than the running's effect.
- `scripts/run_checks.py` passes on this file.

## Sources

1. Atkins & Calmet 2013, arXiv:1211.0281, Eqs. 6–10 and text after Eq. 10: **opened** (PDF text).
2. Herranen, Markkanen, Nurmi & Rajantie 2014, arXiv:1407.3141, abstract, Eqs. 1, 7, 8, 11–16, conclusion: **opened** (PDF text; Eqs. 12–15 read from ar5iv).
3. Joti, Katsis, Loupas, Salvio, Strumia, Tetradis & Urbano 2017, arXiv:1706.00792, Eqs. 41, 42, 48–54, the paragraph after Eq. 54, Fig. 5 caption, conclusions: **opened** (ar5iv; on revision, the TeX source).
4. Markkanen, Rajantie & Stopyra 2018, arXiv:1809.06923, Eqs. 2.32, 3.20, 3.21, 5.40–5.42, Fig. 8 caption, conclusions: **opened** (PDF text; Eq. 5.41 read from ar5iv).
5. Bezrukov & Shaposhnikov 2008, arXiv:0710.3755, Eqs. 1, 3, 13: **opened** (PDF text).
6. Herranen, Markkanen, Nurmi & Rajantie 2015, arXiv:1506.04065, abstract, Eqs. 23–28, conclusion: **opened** (PDF text).
7. Figueroa, Rajantie & Torrenti 2018, arXiv:1709.00398: **abstract only**.
8. Mantziris, Markkanen & Rajantie 2021, arXiv:2011.03763: **abstract only**.
9. `development/kernel-poles-g16.md`, `attacks/codinhood-7.md`, `requirements.md`, `proposal.md` (revision 6), `development/higgs-xi-free-fall.md`, the scorecard cells named above.
