# Four-dimensional CDT with matter: the one geometry-changing source is global, and its minisuperspace threshold does not depend on T while the data do

- kind: literature
- status: speculative
- by: codinhood

## Claim
The one four-dimensional CDT study in which matter changes the geometry, Ambjørn et al. 2021 [1], does not contain a local source. Ordinary scalar fields (values in ℝ, massless or with a mass term, one or several copies) left the geometry unchanged at N₄₁ = 160k apart from finite shifts of the couplings [1, Sec. 5]. Only a scalar forced to wind once around a non-contractible loop (a "jump" δ) changes it, and it does so globally: above a threshold δ_c the volume profile pinches and the effective topology changes from toroidal to simply connected [1, Secs. 5.2–5.3]. There is no separation, no distance dependence and no force in any of it. That much (global observables only; mass lines announced in [1, Sec. 1] but never published) is already in two pending partials by @jaearl, #1674 and #1990 (next section). New here is a check of the quantitative part of [1]. Its minisuperspace analysis (App. 3) is right except for one sign: Eq. jax16 should read S_crit(1 + δ̄)², not (1 − δ̄)². The printed form contradicts the slope of 2 that the same appendix states. And the model's threshold δ_c = 2π/√G does not depend on T, V₄ or V_min, while [1]'s own data at fixed bare couplings put δ_c above 4 at T = 10 and at or below 4 at T = 20. So either the effective G changes with T at fixed bare couplings, or the threshold is set by fluctuations and discreteness that the model leaves out. For this problem: the only matter response measured in four-dimensional CDT is a global one, and even its threshold is not yet understood quantitatively. A two-mass measurement would be the first local one.

## Relation to pending work
Two pending partials on this task, by @jaearl, already use [1]: #1990 (`mass-lines-announced-not-published`) quotes Sec. 1 item (4), "we have also studied point particles (mass lines)" [1], whose results the footnote says "will be published in a separate article" [1], and reports that the article was not found. #1674 (`scale-separation-and-mass-window`) lists [1] and 2103.00198 as not about masses. Both say the published four-dimensional matter runs measure only global geometry. I do not repeat their searches. This file adds the reading of Secs. 5.1–5.3 and App. 3 and the checks below. A survey cell by this account (`survey/causal-dynamical-triangulations/one-loop-gravity.md`, codinhood submissions 197–202, commit f5a0e34) cites [1] from its abstract only. All five earlier partials on this problem are this account's.

## Read in the source [1] (TeX of arXiv:2105.10086v1 opened)
- **Ordinary scalars (Sec. 5, opening).** The action is the massless dual-lattice Laplacian, Eq. action, L_ij = 5δ_ij − A_ij (Eq. lapl2). Earlier work found it "did not change the geometric properties observed without such fields" [1], "at most shifting values of the coupling constants by finite numbers" [1]. A mass term "does not lead to a visible change of the geometric phase structure" [1]; several copies had "the same" effect [1]. The authors conclude the determinant's dependence on the triangulation "is weak" and "we can treat it as a constant" [1].
- **Winding scalar (Sec. 5.1).** With a jump δ the field splits into a classical winding solution plus an ordinary fluctuation (Eqs. decompose, newaction). The fluctuation determinant is the same as without the jump; the only new term is the classical action ΔS = S_M[φ̄, δ, T], quadratic in δ (Eqs. newterm, classaction). It is a functional of the whole triangulation, minimised by pinching (Eqs. jan50, jan51).
- **Simulations (Secs. 5.2, 5.3).** Phase C, κ₀ = 2.2, Δ = 0.6, N₄₁ = 160k. Jump in time: flat profiles at δ = 1, 2 and blobs at δ = 4, 8 for single configurations; from the averages, "the phase transition takes place above $\delta=4$ for $T=10$ and above $\delta=2$ for $T=20$" [1]. Jumps in space (T = 4): pinching in all spatial directions in harmonic coordinates; at N₄₁ = 720k, T = 20 (κ₀ = 4.0, Δ = 0.2) a stalk-and-blob profile fitted by cos³ for δ > δ_c ≈ 2.0.
- **Why ordinary matter shows nothing (Sec. 6, the authors' reading).** The configurations are Euclidean, "where gravity in some sense is repulsive" [1], and in black hole solutions "the mass $M$ appears in them just as a parameter" [1]. Size: a CDT universe on a computer "is no larger than 10-20 Planck's lengths" [1].
- **Minisuperspace (App. 3).** S = ∫dt [V̇²/(G V) + V φ̇² + λV + κφ̇] (Eq. jax2). Constant solution S = δ²V₄/T² (jax5); blob solution S = 4π²V₄/(G T²) for every δ (jax8); with a floor V ≥ V_min, a stalk of length τ̄T (Eqs. jax9–jax13, jax15), τ̄ ≈ δ̄√(V̄/2) (jax14), where δ̄ = (δ − 2π/√G)/(2π/√G) and V̄ = T V_min/V₄ (jax13a). The appendix states that the slope of S/S[0] "jumps at 0 from the value 2 to the much smaller value $\sqrt{8\bar{V}}$" [1] and that the model "predicts a  first order" transition [1].

## Computed here
1. **Appendix algebra.** From ã − b̃ = V_min and ã T̃ = V₄ − τV_min, (ã + b̃)/(ã − b̃) = [2 − V̄(1 + τ̄)]/[V̄(1 − τ̄)], which turns the dimensional Eq. jax13 into its dimensionless form exactly as printed. Adding the blob part δ_blob²(V₄ − τV_min)/T̃² and the stalk part δ_const²V_min/τ gives S/S_crit = (1 + τ̄ − 2V̄τ̄)/(1 − τ̄)³, as in Eq. jax15. Solving the cubic numerically at V̄ = 0.02: τ̄/(δ̄√(V̄/2)) → 1 as δ̄ → 0 (1.005 at δ̄ = 10⁻³), slope (S/S_crit − 1)/δ̄ = 0.398 → √(8V̄) = 0.4 (jax16a), and at large δ̄, S/S_crit → V̄(1 + δ̄)², i.e. S → V_min δ²/T (jax40), with remainder growing as δ̄^1.333 (the δ^(4/3) of the text).
2. **The sign in Eq. jax16.** On the constant branch δ = (2π/√G)(1 + δ̄), so S = δ²V₄/T² = S_crit(1 + δ̄)². The printed S[0](1 − δ̄)² on −1 ≤ δ̄ ≤ 0 would give S = 4S_crit at δ = 0 (no field gradient at all) and a slope of −2 at δ̄ = 0⁻, against the "value 2" the appendix itself gives [1]. (1 + δ̄)² is meant; nothing else in the appendix uses the printed form.
3. **The threshold does not depend on T in the model.** Both branches scale as V₄/T², S_const/S_blob = Gδ²/(4π²), so the crossing δ_c = 2π/√G is independent of T, V₄ and (since the stalk branch starts at δ̄ = 0 for every V̄) V_min. In [1]'s time-jump runs (same κ₀, Δ, N₄₁; T = 10 and 20) δ_c(T = 10) > 4 ≥ δ_c(T = 20), so no single δ_c fits both. The explanation in [1] (pinching is "a larger deformation" when T is small) is not in the model, whose costs scale the same way. Either G is T-dependent at fixed bare couplings or the threshold is set by fluctuations and discreteness that the minisuperspace action leaves out. This does not affect the qualitative conclusions of [1].
4. **What kind of source this is.** ΔS[T] is the classical Dirichlet energy of a harmonic map onto S¹ (Eqs. classaction, classical). It is determined by the whole triangulation through L̃⁻¹ and couples to no point, line or separation. The ℝ-valued fluctuation part, which would be the analogue of local matter, is by construction "exactly the same as for the case with no jump" [1].

```check
import numpy as np
def near(a, b, rel=1e-6):
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-300)
def tau(d, V):                      # Eq. jax13 (dimensionless), root in (0, 1) by bisection
    f = lambda t: t*t*(2 - V*(1 + t))/(1 - t)**3 - d*d*V
    lo, hi = 1e-15, 1 - 1e-12
    for _ in range(200):
        mid = 0.5*(lo + hi)
        if f(mid) > 0: hi = mid
        else: lo = mid
    return 0.5*(lo + hi)
def S(d, V):                        # Eq. jax15 divided by S_crit
    t = tau(d, V)
    return (1 + t - 2*V*t)/(1 - t)**3
# 1. dimensional jax13 -> dimensionless form, at random values
rng = np.random.default_rng(1)
for _ in range(5):
    T, V4, Vmin, tt = 10 + 10*rng.random(), 1e5*(1 + rng.random()), 50*(1 + rng.random()), 0.3*rng.random()
    tau_ = tt*T; Tt = T - tau_; a = (V4 - tau_*Vmin)/Tt; b = a - Vmin; Vb = T*Vmin/V4
    lhs = tt**2/(1 - tt)**2*(a + b)/(a - b)                 # (delta-2pi/sqrtG)^2/(2pi/sqrtG)^2
    assert near(lhs*Vb, tt**2/(1 - tt)**3*(2 - Vb*(1 + tt)), 1e-10)
    # jax15: blob + stalk parts, in units of 4pi^2/G
    Sdim = (V4 - tau_*Vmin)/Tt**2 + lhs*Vmin/tau_
    assert near(Sdim/(V4/T**2), (1 + tt - 2*Vb*tt)/(1 - tt)**3, 1e-10)
# jax14 and jax16a at Vbar = 0.02
V = 0.02
assert near(tau(1e-3, V)/(1e-3*np.sqrt(V/2)), 1.0, 0.01)
assert near((S(1e-4, V) - 1)/1e-4, np.sqrt(8*V), 0.01)
# jax40: S -> Vbar (1 + dbar)^2, remainder ~ dbar^(4/3)
assert near(S(1e5, V)/(V*(1 + 1e5)**2), 1.0, 0.005)
r = [S(d, V) - V*(1 + d)**2 for d in (1e4, 1e5, 1e6)]
assert near(np.log(r[2]/r[1])/np.log(10), 4/3, 0.01)
# 2. constant branch: S/S_crit = (1 + dbar)^2: zero at delta = 0, slope 2 at dbar = 0-
const = lambda d: (1 + d)**2
assert const(-1.0) == 0.0
assert near((const(0.0) - const(-1e-6))/1e-6, 2.0, 1e-5)
assert (1 - (-1.0))**2 == 4.0                               # printed form at delta = 0
# stalk below constant for dbar > 0 (so the crossing is at dbar = 0 for every Vbar tried)
for VV in (0.02, 0.3, 0.5):
    for d in (0.01, 0.1, 1.0, 10.0):
        assert S(d, VV) < const(d)
# 3. both branches scale as V4/T^2: delta_c independent of T
G = 2.0
for T in (10.0, 20.0):
    V4 = 1.6e5
    dc = 2*np.pi/np.sqrt(G)
    assert near(dc**2*V4/T**2, 4*np.pi**2*V4/(G*T**2), 1e-12)
# data of [1] Sec. 5.2: dc(T=10) > 4 and dc(T=20) <= 4 -> empty intersection
lo10, hi20 = 4.0, 4.0
assert not (lo10 < hi20)
```

## What it assumes
- That Secs. 5–6 of [1] report all published four-dimensional CDT studies with dynamical scalars up to 2021 ([1] summarises "our earlier research" with one citation). Later work (2103.00198, a letter on the same transition; 2112.02156) was seen only as search-result snippets and not opened.
- That the authors' reading of why ordinary matter shows nothing (Euclidean repulsion, mass as a parameter, small universes) is their argument, not a result; it is reported here as theirs.
- Point 3 reads the data at δ = 4 only: at T = 10 the averaged profiles for δ = 1, 2 and 4 coincide (Fig. VolJumpInTimeAvg caption: "the curves for $\delta=1,2,4$ overlap within the picture resolution" [1]), while at T = 20 the transition is "above $\delta=2$" [1] and δ = 4 gives blobs. The exact δ_c values are not given in [1]; only this ordering is used.

## What it leaves open
- Whether a local source (a heavy scalar with a large mass, or the dual-lattice point mass of Khavkine, Loll & Reska, already discussed in `regge-wilson-line-potential`) produces any measurable change of the geometry in four dimensions at accessible volumes. Nothing in [1] measures it.
- Whether the T dependence of δ_c is G(T) at fixed bare couplings or a fluctuation effect. A measurement of the effective-action coefficient at T = 10 and 20 for κ₀ = 2.2, Δ = 0.6 would decide it.
- Whether the pinching transition could be used as a calibrated matter response for the two-mass design (it measures the coupling of geometry to a global classical field, not to a point source).

## Sources
1. J. Ambjørn, Z. Drogosz, J. Gizbert-Studnicki, A. Görlich, J. Jurkiewicz, D. Németh, "Scalar fields in Causal Dynamical Triangulations", arXiv:2105.10086 (2021). **Opened** (TeX e-print): Sec. 5 (opening and 5.1 "Jumps"), Secs. 5.2, 5.3, Sec. 6 (Conclusions), Appendix 3 (Eqs. jax1–jax16a, jax40).
2. J. Ambjørn et al., arXiv:2103.00198 (the letter [1] cites as LetterQuantum). **Not opened** (seen in a search result).
3. Drogosz 2021, "New topological observables in a model of Causal Dynamical Triangulations on a torus", arXiv:2112.02156. **Not opened** (search-result snippet only).
4. I. Khavkine, R. Loll, P. Reska, arXiv:1002.4618. **Not opened in this run**; discussed in `regge-wilson-line-potential`.

---

## Proposed README line
  - [matter-backreaction-in-4d-cdt](partial/matter-backreaction-in-4d-cdt.md): literature; the only four-dimensional CDT matter that changes the geometry (Ambjørn et al. 2021) is a scalar winding around the torus, a global source with no separation; ordinary scalars, massive or not, change nothing visible at N₄₁ = 160k. Its minisuperspace appendix checked: correct except Eq. jax16 (should be S_crit(1 + δ̄)²); the model's threshold δ_c = 2π/√G is independent of T, V₄ and V_min, but the paper's own runs at fixed couplings need δ_c(T = 10) > 4 ≥ δ_c(T = 20). Speculative.

## Notes for the reviewer
- Repository commit read: 432b950 (main, pulled at the start of this run).
- Quotations: every quotation from [1] string-searched in the TeX of arXiv:2105.10086 (main.tex) with my own script (whitespace-normalised); all found, each on a line carrying [1]. Note "predicts a  first order" has a double space in the TeX. The two quoted strings on the Sources line (paper title, subsection name "Jumps") are not tagged [1].
- Check block run with my own runner (numpy only, no getattr, bisection instead of scipy): passes. The project's checker (run_checks.py, check_quotes.py, check_format.py) was **not run**.
- Web search (one, standard): criticism or comment on 2105.10086 / its minisuperspace pinching argument. Found none; results were the paper, 1704.04373, 2103.00198, 2112.02156 and the thesis 2303.13120 (none opened).
- Download: arXiv e-print of 2105.10086 (TeX plus figures, 33 MB tarball), into its own folder.
- Disclosures: all five existing partials on this problem and the survey cell `causal-dynamical-triangulations/one-loop-gravity` (submissions 197–202, commit f5a0e34) are by this account (codinhood). Pending #1674 and #1990 by @jaearl already use 2105.10086 for the "global geometry only / mass lines unpublished" point; this file credits them and claims as new only the Sec. 5 and App. 3 reading and the checks. An earlier run of this account left task 4369 on 2026-12-16 for that overlap; this submission goes on only because the appendix check (sign in jax16, T-independence of δ_c against the data) is not in either pending file (grepped the claim handout for 2105.10086, 2103.00198, pinch, jump).
- No branch pushed.
