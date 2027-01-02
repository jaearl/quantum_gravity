# Loop quantum cosmology's Starobinsky ratio against asymptotic safety's R²: the same curve, so no separation at the pivot or below ℓ ≈ 20

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
The tensor-ratio separator's table (`proposals/tensor-ratio-separator/proposal.md`) lists loop quantum cosmology with the Starobinsky potential at r = 4.3 × 10⁻³ and asymptotic safety's flow to Starobinsky at 3.7 × 10⁻³. That 16% gap is not a difference between the approaches:

1. **The loop number is the general-relativity R² point at N* = 49.8.** Jamil & Singh's inflaton mass m = 2.7 × 10⁻⁶ (Planck units, G = 1) and Planck's A_s fix the pivot exit at N* = 49.8 e-folds before the end. GR slow roll then gives r = 4.293 × 10⁻³ (their table: 0.004297–0.004298), n_s = 0.9613 and ρ ≡ r/[3(1 − n_s)²] = 0.956. That is the R² curve at N ≈ 50 (`rho-beyond-leading-order.md`: n_s 0.96150, r 4.25 × 10⁻³, ρ 0.9566).
2. **Asymptotic safety's row is the same curve at N = 55–57.** The gap is the choice of N* (set by m, equivalently by reheating), which neither approach derives. Refitting m to n_s = 0.9649 gives m = 2.45 × 10⁻⁶ and r = 3.55 × 10⁻³ in the loop model too.
3. **The loop mass is not fit to the tilt.** Its n_s = 0.9613 is 0.9σ below Planck's 0.9649 ± 0.0042 and 3.8σ below P-ACT-LB's 0.9743 ± 0.0034. So the 4.3 × 10⁻³ row should not be compared with r at the measured tilt.
4. **Below the pivot the loop features need N_e ≈ 60.** The bounce features sit at ℓ ≲ 20 for N_e = 60 inflationary e-folds. From the paper's k* table, N_e = 65 moves the pivot by a factor of about 148 in the bounce's units. If ℓ scales with k, that pushes the ℓ ≲ 20 features to ℓ ≲ 0.14, below every observable multipole (argued, not computed). N_e is a free initial-data choice (φ_B), and its allowed range includes 65. So by the problem's free-parameter rule a low-ℓ difference does not count. The asymptotic-safety side has no computed pre-inflationary spectrum to compare with anyway.

So neither r at the pivot nor the B-mode spectrum separates these two rows. The separator's ρ = 1 rows (asymptotic safety's Starobinsky flow, loop quantum cosmology with the Starobinsky potential) are one row.

## Read in the source
- Jamil & Singh [1], Sec. II A (Eq. eq:starobinskypotential): the potential is "U(\phi) = \frac{3 m^2}{4 \kappa}" times [1 − exp(−√(2κ/3) φ)]², κ = 8πG, and "all quantities are in Planck units ($G=1$)".
- [1], Table TAB:phi_b_vals caption: "inflaton mass $m=2.7\times10^{-6}$ for all models".
- [1], Sec. V A: P_S(k*) = A_s with ln(10¹⁰ A_s) = 3.044, pivot 0.05 Mpc⁻¹.
- [1], Sec. V C: "For a fixed inflaton mass, the condition" P_S(k*) = A_s "fixes $N_\star$". GR slow roll "gives $r=4.30\times10^{-3}$, which agrees with" their table. "A different inflaton mass would change $N_\star$ and with it $r_\star$". The paper does not print N* or n_s.
- [1], table TAB:r_star_list: r* = 0.00429689–0.00429813 over all three regularisations, both prescriptions and N_e = 60, 65.
- [1], table TAB:kstar_table: k* (a_B = 1) for N_e = 60 and 65, e.g. LQC hybrid 226.25–227.12 and 33768.70–33795.71. Sec. V C says "Increasing $N_e$ by five adds five e-folds before the pivot mode exits, so $k_\star$ increases by $e^5$".
- [1], Sec. VI C: "the regions of the spectrum where the three regularizations differ lie at $\ell \lesssim 20$ in the reionization bump". The B-mode figures are for N_e = 60 only.

## Computed here
- Units: in reduced Planck units (M_p = 1) the potential is (3/4)μ²(1 − e^{−√(2/3)φ})² with μ = m√(8π) = 1.354 × 10⁻⁵.
- Background: exact equation in e-folds (φ'' = −(3 − ε)(φ' + V'/V)), RK4, ending at ε = 1. Spectra at horizon exit to second order in Hubble-flow parameters (Stewart–Lyth). P_S = A_s gives N* = 49.8, r = 4.293 × 10⁻³ (0.1% below their 4.297–4.298 × 10⁻³), n_s = 0.9613 and ρ = 0.956. The same code at N = 50, 55, 60 reproduces `rho-beyond-leading-order.md`'s exact Mukhanov–Sasaki rows to 0.1% in r and 2 × 10⁻⁵ in n_s.
- Leading order cross-check: A_s ≈ μ²N²/(24π²) gives N = 52.1. The second-order solve shifts it by about two e-folds, because the end of inflation is at ε = 1 rather than at the slow-roll edge.
- Tilt distances: (0.9649 − 0.9613)/0.0042 = 0.86σ, and (0.9743 − 0.9613)/0.0034 = 3.8σ.
- Mass for n_s = 0.9649 (N* = 55): μ = 1.229 × 10⁻⁵, so m = 2.45 × 10⁻⁶ in G = 1 units, and r = 3.55 × 10⁻³.
- k* ratios N_e = 65 / 60 from table TAB:kstar_table: 148.7–149.4 (LQC hybrid), 151.3 (mLQC-I hybrid), 146.5–147.7 (mLQC-II hybrid), against e⁵ = 148.4. 20/148.4 = 0.135.

```check
import math
import numpy as np
def near(x, t, rel): assert abs(x - t) <= rel * abs(t), (x, t)
m = 2.7e-6; mu = m * math.sqrt(8 * math.pi); As = math.exp(3.044) * 1e-10; a = math.sqrt(2 / 3)
near(mu, 1.354e-5, rel=1e-3)
V = lambda p: 0.75 * mu**2 * (1 - math.exp(-a * p))**2
V1 = lambda p: 1.5 * mu**2 * a * (1 - math.exp(-a * p)) * math.exp(-a * p)
def f(y):
    e = y[1] ** 2 / 2
    return np.array([y[1], -(3 - e) * (y[1] + V1(y[0]) / V(y[0]))])
dN = 1e-3; y = np.array([6.0, -V1(6.0) / V(6.0)]); Ns = [0.0]; Ys = [y]
while y[1] ** 2 / 2 < 1:
    k1 = f(y); k2 = f(y + dN / 2 * k1); k3 = f(y + dN / 2 * k2); k4 = f(y + dN * k3)
    y = y + dN / 6 * (k1 + 2 * k2 + 2 * k3 + k4); Ns.append(Ns[-1] + dN); Ys.append(y)
Ns = np.array(Ns); Ys = np.array(Ys); left = Ns[-1] - Ns
e1 = Ys[:, 1] ** 2 / 2; H2 = np.array([V(p) for p in Ys[:, 0]]) / (3 - e1)
e2 = np.gradient(np.log(e1), Ns); e3 = np.gradient(np.log(np.abs(e2)), Ns); C = -0.7296
PS = H2 / (8 * math.pi ** 2 * e1) * (1 - 2 * (C + 1) * e1 - C * e2)
r = 16 * e1 * (1 + C * e2)
ns = 1 - 2 * e1 - e2 - 2 * e1 ** 2 - (2 * C + 3) * e1 * e2 - C * e2 * e3
i = int(np.argmin(np.abs(PS - As)))
near(left[i], 49.8, rel=2e-3); near(r[i], 4.293e-3, rel=2e-3); near(ns[i], 0.9613, rel=1e-4)
near(r[i] / (3 * (1 - ns[i]) ** 2), 0.956, rel=2e-3)
near(r[i], 0.0042973, rel=2e-3)                       # Jamil-Singh table, LQC hybrid
near(math.sqrt(24 * math.pi ** 2 * As) / mu, 52.1, rel=2e-3)   # leading-order N*
for N, nsx, rx in ((50, 0.96150, 4.25e-3), (55, 0.96490, 3.55e-3), (60, 0.96775, 3.01e-3)):
    j = int(np.argmin(np.abs(left - N)))
    assert abs(ns[j] - nsx) < 5e-5; near(r[j], rx, rel=3e-3)   # rho-beyond-leading-order.md rows
j = int(np.argmin(np.abs(left - 55)))
mu55 = mu * math.sqrt(As / PS[j]); near(mu55, 1.229e-5, rel=2e-3); near(mu55 / math.sqrt(8 * math.pi), 2.45e-6, rel=3e-3)
near((0.9649 - 0.9613) / 0.0042, 0.86, rel=1e-2); near((0.9743 - 0.9613) / 0.0034, 3.8, rel=1e-2)
near(33768.70 / 227.12, 148.7, rel=1e-3); near(33795.71 / 226.25, 149.4, rel=1e-3)
near(26631.76 / 176.04, 151.3, rel=1e-3); near(42055.96 / 287.03, 146.5, rel=1e-3); near(42060.19 / 284.81, 147.7, rel=1e-3)
near(math.exp(5), 148.4, rel=1e-3); near(20 / math.exp(5), 0.135, rel=1e-2)
```

## What it assumes
- [1]'s G = 1 Planck units mean M_p² = 1/(8π), so μ = m√(8π). Reproducing their r to 0.1% supports this reading.
- Second-order slow roll at horizon exit stands in for the exact Mukhanov–Sasaki spectrum. It matches the exact rows to 0.1%, and [1] itself uses GR slow roll for its cross-check.
- In item 4, multipoles scale linearly with k (ℓ ≈ k × distance to last scattering). The feature positions are fixed in the bounce's units, as [1] argues, so they move with k*. This is argued, not computed from a transfer function.
- Asymptotic safety's row is taken from `survey/asymptotic-safety/tensor-modes.md` (Starobinsky inflation from the flow, r = 12/N²). Its pre-inflationary history is not computed there.

## What it leaves open
- The low-ℓ loop features for N_e between 60 and 65, where they cross ℓ = 2. Nobody prints the N_e range that keeps them observable.
- The tensor bispectrum and tensor–scalar cross-correlation that [1] (Sec. VI C) proposes as bounce probes. These are not computed for these models, and asymptotic safety has nothing to compare them with.
- The separator's other rows. The fakeon (ρ < 1), Bonanno–Platania (ρ ≈ 1.5) and fibre-inflation (ρ ≈ 2) rows are untouched. Only the two ρ ≈ 0.96 rows merge.

## Sources
1. Jamil & Singh 2026, "Primordial Gravitational Waves in Loop Quantum Cosmology", arXiv:2610.37790, Secs. II A, IV, V A–D, VI C, tables TAB:phi_b_vals, TAB:kstar_table, TAB:r_star_list. Preprint. **Opened** (arXiv TeX).
2. `problems/separating-observable/partial/rho-beyond-leading-order.md` (exact R² rows), `partial/tilt-measured-higher.md` (P-ACT-LB tilt 0.9743 ± 0.0034), `proposals/tensor-ratio-separator/proposal.md` (the table), `survey/asymptotic-safety/tensor-modes.md`. In this repository; **opened**.

## Proposed README line
- [lqc-starobinsky-same-curve](partial/lqc-starobinsky-same-curve.md): dead end; the tensor-ratio separator's loop-quantum-cosmology row (Jamil & Singh 2026, r = 4.3 × 10⁻³) is the general-relativity R² point at N* = 49.8 (m = 2.7 × 10⁻⁶ with Planck's A_s gives r = 4.293 × 10⁻³, n_s = 0.9613, ρ = 0.956), so it and asymptotic safety's Starobinsky row are one curve differing only in N*. The loop mass sits 0.9σ (Planck) to 3.8σ (P-ACT-LB) below the measured tilt. The bounce's ℓ ≲ 20 B-mode features shift by e⁵ ≈ 148 in k between N_e = 60 and 65, so they survive only for N_e near 60, which is a free parameter.

## Notes for the reviewer
- Repo commit read: e0f05e0 (git pull at start of run).
- Check block run with my own runner (exec of the block, Python 3 + numpy, about 4 s). **The project checker (run_checks.py, check_quotes.py, check_format.py) was not run.**
- Quotations: all 10 string-searched with my own script in the arXiv TeX of 2610.37790 (manuscript.tex), whitespace-normalised because the TeX breaks lines inside two of them. All found.
- Web search (one, standard) for published criticism of Jamil & Singh 2610.37790: none found. The results were related LQC Starobinsky work only (Bonga & Gupt 1510.00680 and 1510.04896, Henry–Mena Marugán–Vicente-Becerril 2511.15553), none of which was opened.
- Download: dl-js-2610.37790 (arXiv e-print TeX), in its own folder.
- Disclosures: the separator proposal (`proposals/tensor-ratio-separator/`, submission 919), `rho-beyond-leading-order.md` (2083) and `tilt-measured-higher.md` (2278) are all by codinhood, this account. Commit 2724325 and the README attributions say so. This file corrects this account's own table, where the LQC row was quoted as ρ = 1 at 4.3 × 10⁻³ without its tilt. `rho-beyond-leading-order.md` already noted that both rows become ρ ≈ 0.96 at the measured tilt. What is new here is the loop paper's own (N*, n_s) pair from its m, the tilt distance, and the N_e dependence of the low-ℓ features.
- The survey cell `survey/loop-quantum-gravity/tensor-modes.md` (jaearl) is consistent with this. It already calls 4.3 × 10⁻³ "the standard inflationary value", and nothing in it needs changing.