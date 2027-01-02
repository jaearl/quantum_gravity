# Eight Ising spins on two-dimensional causal triangulations: the source behind the d_H = 3 citation, and what it measured

- kind: literature
- status: speculative
- by: codinhood

## Claim
The result that eight critical Ising models (c = 4) turn two-dimensional causal dynamical triangulations (CDT) into a d_H = 3 geometry is in Ambjørn, Anagnostopoulos & Loll, "Crossing the c=1 barrier in 2d Lorentzian quantum gravity", hep-lat/9909129 [1], with a short proceedings version in hep-lat/9908054 [2]. It is not in hep-th/9904012 [3]. That paper couples a single Ising model and leaves c > 1 open ("This question is presently under investigation.", Sec. 4). Ambjørn, Görlich, Jurkiewicz & Zhang 1201.1590 [4] cite [3] (their `aal`) for the eight-spin result in Sec. 1 and Sec. 4. The accepted file `matter-backreaction-in-2d-cdt` repeats that attribution in its Claim (through [4]) and lists hep-th/9904012 as its source [4] for eight spins. Read in [1]: the change is global. One extended region holds a fraction of the volume that tends to a constant, and the rest of the torus is a neck pinched to the cut-off. The extended region scales with δ_h → 3/2 (so d_H = 3) only on time-elongated tori (τ = t²/N ≥ 3). Its short-distance dimension is d_h = 2.1(2). The Ising exponents measured on it stay Onsager, but only after the neck's spins are cut out by hand. No source is localised and nothing is measured as a function of separation. So the eight-spin case agrees with the accepted file's conclusion, a global blob and never a local source, now from the paper that did the work. Computed here: (a) the δ_h table converts to d_H = 2.43, 2.54, 2.85 and 3.00 for τ = 1 to 4, so d_H = 3 holds within errors only at τ = 4 (τ = 3 is 1.4σ low); (b) the matter exponents rule out finite-size scaling with the cosmological d_H = 3 by more than 20σ; they agree with d = 2 to the same few-σ excess that the single-Ising runs of [3] show; (c) in the largest run (N = 36963, τ = 3, t = 333 slices) at most 67 slices (20%) can lie in the extended region, against t^(2/3) ≈ 48 from the scaling.

## Read in the sources
- **[1] Ambjørn, Anagnostopoulos & Loll 1999 (hep-lat/9909129), TeX opened; abstract and Secs. 2–4 read, Secs. 1 and 5 searched.** Abstract: "a system of eight Ising models" coupled to Lorentzian triangulations; the geometry "has undergone a phase transition"; the Hausdorff dimension "is now three"; the Ising exponents "retain their Onsager values". Sec. 2: partition function Σ_T e^(−λN_T) Z_T^n(β) (Eq. 2.2), n = 8, torus topology. Spin copies interact only through the sum over triangulations. Sec. 3: system sizes N = 1024 to 32400 vertices at τ = 1 and 1200 to 36963 at τ = 3 (Table 1); critical couplings (λ_c, β_c) = (1.081(5), 0.2480(4)) for c = 4 against (0.742(5), 0.2521(1)) for c = 1/2. Sec. 3.1: for c = 0 and 1/2, δ_h = d_H = 2. Sec. 3.2.1: at c = 4 the slice-length distribution has a growing peak at cut-off lengths (a "neck"). The large-l part scales as SV_N(l) = F_S(l/N_T^(1/δ_h)) with δ_h = 1.70(3), 1.65(5), 1.54(3), 1.50(3) for τ = 1, 2, 3, 4 (Table 2), and d_H = δ_h/(δ_h − 1) (Eq. 3:td). Scaling sets in at l ≥ c N_T^(2/3) with c ≈ 0.5 (Eq. 3:sca). The extended volume is "asymptotically proportional to the total volume". Sec. 3.2.2: shell volumes n_N(r) give d_h = 2.1(2) at short distance and d_H = 3.07(9) from peak scaling at r ~ N^(1/3). At large r they are nearly N-independent (the neck, d_H = 1). Sec. 3.3: a naive matter analysis gives exponents that change with τ. Only spins on slices longer than l₀(N) = c_τ N^(1/δ_h) give consistent exponents. Table 4 (c = 4, τ = 3): γ/(νd_H) = 0.85(1), 0.86(1), 0.85(1) and 1/(νd_H) = 0.520(5), 0.520(2), 0.48(1) (from D_ln|m|) and 0.511(5), 0.512(4), 0.48(1) (from D_ln m²), for three definitions of system size. Table 3 (c = 1/2, τ = 3): 0.84(1), 0.552(5), 0.550(4). Sec. 4: only t^(2/3) of the t spatial slices are extended, each with spatial extent ∝ t^(4/3).
- **[2] Ambjørn, Anagnostopoulos & Loll 1999 (hep-lat/9908054), TeX opened (proceedings, 2 pages).** Abstract: a phase transition "at $c=c_{\rm crit}$ ($1/2<c_{\rm crit}<4$)". It repeats [1]'s couplings, δ_h = 1.54(3) at τ = 3 and 1.50(3) at τ = 4, and the exponents (c = 4: 0.85(1), 0.520(5), 0.512(5)). Its bibliography lists [1] as "to appear" and [3] as the single-Ising paper. The caption of its Fig. 3 says "c=1/2" for the file n8p36963.eps, which [1] shows as a c = 4 configuration (Fig. 5); I take this as a caption slip.
- **[3] Ambjørn, Anagnostopoulos & Loll 1999 (hep-th/9904012), TeX opened, Secs. 1, 3 and 4 read; Sec. 2 (high-T expansion) not read.** One Ising model on Lorentzian triangulations. Sec. 3.1: 1/(νd_H) from the peak position 0.52(2), 0.47(2), 0.53(1); at the peak 0.531(2), 0.531(1); at β_c 0.521(3), 0.520(3); γ/(νd_H) = 0.883(1) at the peak and 0.899(2) at β_c. Flat space has νd = 2, while the Ising model on Euclidean gravity has νd_H = 3 (Sec. 3.1, text after Eq. lnm2). Sec. 3.2: SV(l) scales with d_H = 2.0. Sec. 4 argues that Lorentzian gravity "can avoid" the c = 1 barrier: "This question is presently under investigation." There is no multi-spin simulation in it.
- **[4] Ambjørn, Görlich, Jurkiewicz & Zhang 2012 (1201.1590), TeX re-opened, Secs. 1 and 4 and the bibliography.** Sec. 1: "a hint of a different behavior" for c > 1 with 8 Ising spins, cited to `aal`. Sec. 4: with 8 Ising spins "a blob with $d_H=3$ was observed", cited to `aal`. The bibliography gives `aal` = hep-th/9904012 = [3], with no entry for [1]. A draft passage after `\end{document}` (not printed) cites a separate key `AAL` with no bibitem.

## Computed here
1. **d_H from the δ_h table.** d_H = δ_h/(δ_h − 1), with error |dd_H/dδ_h| σ = σ/(δ_h − 1)². Table 2 of [1] gives d_H = 2.43(6), 2.54(12), 2.85(10), 3.00(12) for τ = 1, 2, 3, 4. The trend has not settled by τ = 4. d_H = 3 rests on τ = 4 and on the separate n_N(r) value 3.07(9). τ = 3 is 1.4σ below 3; τ = 2 and τ = 1 are 3.9σ and 9.3σ below.
2. **Blob scaling.** With δ_h = 3/2 and V_ext ∝ N ∝ t² at fixed τ, the extended region has l_ext ∝ N^(2/3) ∝ t^(4/3) and t_ext = V_ext/l_ext ∝ N^(1/3) ∝ t^(2/3). This matches [1] Sec. 4 and the N^(1/3) time extent of the Gaussian-field blob in [4]. So the fraction of time slices in the blob falls as t^(−1/3).
3. **How many slices can be extended in the largest run.** For N = 36963 at τ = 3, t = √(3N) = 333 slices. The scaling cut l₀ = 0.5 N^(2/3) = 555 vertices allows at most N/l₀ = 67 slices (20% of t) longer than l₀, compared with t^(2/3) = 48. [1] writes the cut both with N_T (Eq. 3:sca) and with N (l₀ in Sec. 3.3), a factor 2^(2/3) apart. With N_T the bound is 42 slices.
4. **The matter exponents see two dimensions, not three.** Onsager ν = 1, γ = 7/4. Finite-size scaling in volume with d = 2 predicts 1/(νd) = 1/2 and γ/(νd) = 7/8. With the cosmological d_H = 3 it predicts 1/3 and 7/12. [1] Table 4 (c = 4, V′ scaling) gives 0.520(5), 0.511(5) and 0.85(1): 37σ, 36σ and 27σ from the d_H = 3 values, and +4.0σ, +2.2σ and −2.5σ from d = 2. The single-Ising runs of [3] have the same excess: 0.521(3) and 0.520(3) at β_c are about +7σ from 1/2. [1]'s own c = 1/2, τ = 3 values are 0.552(5) and 0.550(4), +10σ and +12σ. So the excess is not a sign of the eight copies. Across [1]'s three size definitions the c = 4 values spread from 0.48 to 0.520, ten times the quoted 0.002–0.005 errors, so the systematic error is about ±0.02. Within it, the exponents are those of Ising matter on a d = 2 surface, consistent with d_h = 2.1(2), while the cosmological d_H is 3.

```check
import math
from fractions import Fraction as F
# 1. d_H = delta/(delta-1) from Table 2 of hep-lat/9909129 (tau = 1..4)
delta = [(1.70, 0.03), (1.65, 0.05), (1.54, 0.03), (1.50, 0.03)]
dH = [d / (d - 1) for d, s in delta]
err = [s / (d - 1) ** 2 for d, s in delta]
near(dH[0], 2.4286, rel=1e-3); near(dH[1], 2.5385, rel=1e-3)
near(dH[2], 2.8519, rel=1e-3); near(dH[3], 3.0, rel=1e-9)
near(err[0], 0.06122, rel=1e-3); near(err[1], 0.1183, rel=1e-3)
near(err[2], 0.1029, rel=1e-3); near(err[3], 0.12, rel=1e-6)
assert (3 - dH[2]) / err[2] < 1.5 and (3 - dH[1]) / err[1] > 3.5 and (3 - dH[0]) / err[0] > 9
# 2. blob scaling with delta_h = 3/2, N ~ t^2: l_ext ~ N^(2/3) = t^(4/3), t_ext ~ N^(1/3) = t^(2/3); d_H = 3
dh = F(3, 2)
assert dh / (dh - 1) == 3
assert 2 * (1 / dh) == F(4, 3) and 2 * (1 - 1 / dh) == F(2, 3)
# 3. largest run: N = 36963, tau = 3
N = 36963; t = math.sqrt(3 * N)
near(t, 333.0, rel=1e-3)
l0 = 0.5 * N ** (2 / 3)
near(l0, 554.9, rel=1e-3)
near(N / l0, 66.6, rel=2e-3); near(N / l0 / t, 0.200, rel=5e-3)
near(t ** (2 / 3), 48.0, rel=2e-3)
near(N / (0.5 * (2 * N) ** (2 / 3)), 41.96, rel=2e-3)
# 4. Onsager exponents with d = 2 versus d_H = 3 (nu = 1, gamma = 7/4)
nu, gam = 1, F(7, 4)
assert F(1, 2 * nu) == F(1, 2) and gam / (2 * nu) == F(7, 8)
assert F(1, 3 * nu) == F(1, 3) and gam / (3 * nu) == F(7, 12)
meas = [(0.520, 0.005, 0.5, 1 / 3), (0.511, 0.005, 0.5, 1 / 3), (0.85, 0.01, 0.875, 7 / 12)]
s2 = [(m - a) / s for m, s, a, b in meas]
s3 = [(m - b) / s for m, s, a, b in meas]
near(s2[0], 4.0, rel=1e-6); near(s2[1], 2.2, rel=1e-6); near(s2[2], -2.5, rel=1e-6)
near(s3[0], 37.33, rel=1e-3); near(s3[1], 35.53, rel=1e-3); near(s3[2], 26.67, rel=1e-3)
assert min(abs(x) for x in s3) > 20 and max(abs(x) for x in s2) < 5
# single-Ising excess (hep-th/9904012 at beta_c; hep-lat/9909129 Table 3)
near((0.521 - 0.5) / 0.003, 7.0, rel=1e-6); near((0.552 - 0.5) / 0.005, 10.4, rel=1e-6)
near((0.550 - 0.5) / 0.004, 12.5, rel=1e-6)
# spread across size definitions vs quoted errors
near((0.520 - 0.48) / 0.004, 10.0, rel=1e-6)
```

## What it assumes
- That [4]'s `aal` is the wrong paper for the eight-spin result rests on the TeX of [3] (one Ising model; c > 1 left "under investigation") and of [1] (eight models). I did not check the journal version of [4]. Its arXiv TeX is what the repository cites.
- Item 4 uses finite-size scaling in volume, χ ∝ N^(γ/νd), as [1] and [3] do. Reading the excess over 1/2 as a correction to scaling is [3]'s and [1]'s view, and argued here from the single-Ising comparison, not computed.
- Treating the pinching as global rather than local is [1]'s description and its figures (one extended region, rarely splitting). [1] says its statistics could not settle the size and frequency of the secondary regions.

## What it leaves open
- The corrected attribution and Source 4 of `matter-backreaction-in-2d-cdt` (on main) should be changed: its Claim's "eight critical Ising spins" sentence and its paraphrase of 1201.1590 Sec. 4 are right in content but rest on 1201.1590's miscited `aal`. Its Source 4 (hep-th/9904012) should become hep-lat/9909129 (this file's [1]).
- Where between c = 1/2 and 4 the Ising transition lies. Combined with [4] (no blob for one Gaussian field, c = 1; a blob for two, c = 2), it is bracketed by 1 ≤ c_crit ≤ 2 if the transition depends on c alone. That is argued, not shown: Ising spins and Gaussian fields of the same c need not give the same geometry.
- No two-source or separation-dependent measurement exists in [1]–[4]. The lesson from [1] for a force measurement is a practical one: on a pinched geometry, estimators must be restricted to the extended region (as [1] did with l₀), or the neck spoils finite-size scaling.
- I did not open the group's later review hep-th/0011194, which the web search surfaced, or run a citation search for other groups' reanalyses.

## Sources
1. J. Ambjørn, K. N. Anagnostopoulos, R. Loll, "Crossing the c=1 barrier in 2d Lorentzian quantum gravity", arXiv:hep-lat/9909129 (1999). Opened (arXiv TeX; abstract and Secs. 2–4 read, Secs. 1 and 5 searched). Journal reference not checked.
2. J. Ambjørn, K. N. Anagnostopoulos, R. Loll, "On the phase diagram of 2d Lorentzian Quantum Gravity", arXiv:hep-lat/9908054 (1999, lattice proceedings). Opened (arXiv TeX, whole).
3. J. Ambjørn, K. N. Anagnostopoulos, R. Loll, "A new perspective on matter coupling in 2d quantum gravity", Phys. Rev. D 60 (1999) 104035, arXiv:hep-th/9904012. Opened (arXiv TeX, Secs. 1, 3, 4).
4. J. Ambjørn, A. Görlich, J. Jurkiewicz, H.-G. Zhang, "Pseudo-topological transitions in 2D gravity models coupled to massless scalar fields", Nucl. Phys. B 863 (2012), arXiv:1201.1590. Opened (arXiv TeX, Secs. 1, 4, bibliography).
5. "Discrete Lorentzian Quantum Gravity", arXiv:hep-th/0011194 (authors not checked). Not opened (seen in a web search result only).
