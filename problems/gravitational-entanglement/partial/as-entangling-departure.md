# Asymptotic safety in the two-mass experiment: entanglement by reduction, and a departure below 10⁻⁵⁷ for any cutoff set by the apparatus

- kind: step
- status: speculative
- by: codinhood

## Claim
This fills the asymptotic-safety row of `who-predicts-what`, which says "no statement found". No paper applies asymptotic safety to this experiment (three searches, by earlier runs and this one). What the approach's own papers fix is the following.

1. **Prediction: entanglement at the linearised rate, by reduction.** Proponents state that a realistic trajectory ends near the free fixed point, where "all the predictions of EFT must still hold true" [2, Sec. VII.A]. Hence the reduction of `departure-from-newtonian-rate` applies: entanglement at the Newtonian rate plus the effective-theory corrections. This is a reduction stated by proponents, as for the string-theory and loop-quantum-gravity rows, not a calculation inside the approach.
2. **Departure size, from the approach's three published long-range potentials (computed).** Each potential has the form −(Gm²/r)[1 + a ℓ_P²/r²]. In the Bose et al. setup (10⁻¹⁴ kg, centres 450 µm apart, superposition 250 µm, τ = 2.5 s) the relative change of the entangling combination φ_LR + φ_RL − φ_LL − φ_RR (0.314 rad) is a ℓ_P² F, with F = Σ±r⁻³ / Σ±r⁻¹ = (137 µm)⁻². This gives:
   - RG improvement with k = ξ/r and Bonanno–Reuter's ω̃ = 118/(15π) (a = −2.504) [1, Eqs. 3.17–3.22]: **−3.5 × 10⁻⁶²**. The sign is opposite to the effective theory's, the "clear failure" that [2, Sec. VII.D] concedes.
   - The same improvement matched to the corrected 41/(10π) (a = +1.305, the matching of `rg-improved-logarithm-sign`): **+1.8 × 10⁻⁶²**. This is the effective-theory value itself.
   - The flow run to k = 0 with vacuum polarisation only (a = +43/(30π) = 0.456) [3, Eq. dono]: **+6.4 × 10⁻⁶³**.
   Using the entangling combination instead of the single 200 µm separation of `departure-from-newtonian-rate` raises that file's 8.5 × 10⁻⁶³ by a factor of 2.1, to 1.8 × 10⁻⁶². The factor is (200 µm)²·F.
3. **The cutoff choice cannot rescue a signal (computed).** The open question in asymptotic safety is which length sets k. [1] gives a rule for systems with several scales: "it is the largest one among those scales which provides the actual cutoff" [1, Sec. III]. In this setup the lengths are the branch separations (200–700 µm), the superposition size (250 µm) and the radius of each diamond (0.88 µm). The rule therefore picks the crystal radius, and G shifts by the same amount for all branches: the phase changes by −ω̃ℓ_P²/R² = **−8.4 × 10⁻⁵⁸**. Even a nuclear length (1 fm) gives only −6.5 × 10⁻⁴⁰. With [1, Eq. 3.15] at first order, a 1% departure needs a cutoff length of √(ω̃/0.01) ℓ_P = 15.8 ℓ_P = 2.6 × 10⁻³⁴ m. No length in the apparatus comes near that.
4. **Row entry proposed.** Asymptotic safety: entanglement at the linearised rate (by the proponents' effective-theory statement). Departure between −3.5 × 10⁻⁶² and +1.8 × 10⁻⁶² depending on the published potential, with the sign contested. It stays below 10⁻⁵⁷ for any cutoff set by a length in the setup.

## Read in the source
- [1] (TeX `bh-1.tex`), Sec. III. Eq. 3.15: G(r) = G₀d(r)²/(d(r)² + ω̃G₀), with ω̃ ≡ ωξ² (Eq. 3.16). Eq. 3.17 uses the interpolation d(r) = (r³/(r + γG₀M))^{1/2} (Eq. 3.13), with γ = 9/2 (Eq. 3.14). Eq. 3.18: G(r) = G₀ − ω̃G₀²/r² + O(1/r³). Eq. 3.20: V_imp = −G₀(m₁m₂/r)[1 − ω̃G₀ħ/(r²c³) + …]. Eq. 3.22: ω̃ = ω̂ ≡ 118/(15π), fixed by matching to Donoghue's then-current value (Eq. 3.21). On ω̃: "the value of the coefficient $\tilde{\omega}=\omega\xi^2$ cannot be obtained by renormalization group arguments alone". On several scales, the text before Eq. 3.13: "it is the largest one among those scales which provides the actual cutoff".
- [2] (TeX `Reflections_AS.tex`), Sec. VII.A: "In this regime, all the predictions of EFT must still hold true." The FRG "can reproduce all the results of the EFT" in an ħ expansion. Sec. VII.D: the quadratic running of G put into the potential gives the opposite sign to the EFT correction, "This is a clear failure of the RG improvement". This is "clarified in part" by the several background-field Newton couplings, but it leads back to the unsolved shift Ward identities.
- [3] (TeX), Eq. dono: φ(r) = −(MG₀/r)[1 + 43G₀/(30πr²)] at k → 0. This is identified with the graviton and ghost vacuum-polarisation diagrams; vertex corrections are absent because the source is classical. On the identification k = ζ/r: "It is not surprising that the direct identification $k=\zeta/r$ fails, even in spherically symmetric spacetimes, when there is more than one length scale of interest."

## Computed here
- **Entangling combination.** With r ∈ {200, 700, 450, 450} µm and signs {+, +, −, −}, Σ±r⁻¹ = 1984 m⁻¹ and Gm²τ/ħ = 1.582 × 10⁻⁴ m, so the combination is 0.3139 rad (as in `who-predicts-what`). F = Σ±r⁻³ / Σ±r⁻¹ = 5.341 × 10⁷ m⁻², so the effective length is 1/√F = 136.8 µm.
- **Departures.** ℓ_P² = Għ/c³ = 2.612 × 10⁻⁷⁰ m². a ℓ_P² F = −3.49 × 10⁻⁶² (BR), +1.82 × 10⁻⁶² (41/(10π)), +6.37 × 10⁻⁶³ (43/(30π)). In radians on the 0.314 rad combination: −1.1 × 10⁻⁶², +5.7 × 10⁻⁶³, +2.0 × 10⁻⁶³.
- **The γ term** of Eq. 3.17 adds a relative ω̃γ ℓ_P² (Gm/c²)/r³. At r = 200 µm this is 2.7 × 10⁻⁹⁹, which is negligible.
- **Cutoff at a fixed length L** for all branches: G = G₀L²/(L² + ω̃ℓ_P²) from Eq. 3.15, so the relative change is −ω̃ℓ_P²/L² at first order. A diamond of 10⁻¹⁴ kg at 3500 kg m⁻³ has radius 0.880 µm, giving −8.44 × 10⁻⁵⁸. At L = 1 fm the change is −6.54 × 10⁻⁴⁰. A 1% change needs L = 15.82 ℓ_P.

```check
import math
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.997925e8
lP2 = G * hbar / c**3
near(lP2, 2.612e-70, rel=1e-3)
m, d, dx, tau = 1e-14, 450e-6, 250e-6, 2.5
rs = [d - dx, d + dx, d, d]
sg = [1, 1, -1, -1]
S1 = sum(s / r for s, r in zip(sg, rs))
S3 = sum(s / r**3 for s, r in zip(sg, rs))
near(S1, 1984.1, rel=1e-3)
near(G * m * m * tau / hbar * S1, 0.3139, rel=1e-3)
F = S3 / S1
near(F, 5.341e7, rel=1e-3)
near(1 / math.sqrt(F), 136.8e-6, rel=1e-3)
w = 118 / (15 * math.pi)
near(w, 2.504, rel=1e-3)
near(-w * lP2 * F, -3.49e-62, rel=0.01)
near(41 / (10 * math.pi) * lP2 * F, 1.82e-62, rel=0.01)
near(43 / (30 * math.pi) * lP2 * F, 6.37e-63, rel=0.01)
near(41 / (10 * math.pi) * lP2 * F / (41 / (10 * math.pi) * lP2 / (200e-6)**2), 2.14, rel=0.01)
assert w * 4.5 * lP2 * (G * m / c**2) / (200e-6)**3 < 1e-98
R = (3 * m / (4 * math.pi * 3500))**(1 / 3)
near(R, 0.880e-6, rel=1e-3)
near(-w * lP2 / R**2, -8.44e-58, rel=0.01)
near(-w * lP2 / 1e-30, -6.54e-40, rel=0.01)
near(math.sqrt(w / 0.01), 15.82, rel=1e-3)
# exact Eq. 3.15 at that length gives 1/(1+0.01) - 1, i.e. about 1%
L = math.sqrt(w / 0.01) * math.sqrt(lP2)
near(1 - L**2 / (L**2 + w * lP2), 0.0099, rel=0.01)
```

## What it assumes
- The phase is the static potential times τ/ħ, as in `departure-from-newtonian-rate`. Retardation and motion are neglected.
- The Bose et al. geometry is as used in `who-predicts-what` (450 µm, 250 µm, 2.5 s, 10⁻¹⁴ kg). The diamond density is 3500 kg m⁻³ (my value, used only for the crystal radius, as in `quadratic-gravity-prediction`).
- RG improvement (G₀ → G(k(L))) is taken as the approach's long-range prediction for items 2–3. [2] says it is not a derivation and that its sign fails against the EFT. The numbers are offered as the size of what the approach's papers print, not as its settled prediction.
- Item 3 applies [1]'s largest-scale rule to a composite, superposed source. That is my extension; [1] states it for one black hole.

## What it leaves open
- A calculation of the entangling phase inside asymptotic safety: a gauge-invariant two-body amplitude from a k → 0 flow with vertex and box diagrams. [3] has vacuum polarisation only, and calls such gauge-dependent solutions not physical.
- Whether the quadratic running of G is physical at all (the shift Ward identities, [2, Sec. VII.D]); this decides the sign in item 2.
- Infrared scenarios in which G runs again at very large distances. Their scales are not 100 µm; none was opened.
- The causal-dynamical-triangulation and causal-set rows of `who-predicts-what`.

## Sources
1. Bonanno & Reuter 2000, "Renormalization group improved black hole spacetimes", arXiv:hep-th/0002196 (Phys. Rev. D 62, 043008). **Opened** (TeX e-print, Sec. III, Eqs. 3.13–3.22 and the text before Eq. 3.13).
2. Bonanno, Eichhorn, Gies, Pawlowski, Percacci, Reuter, Saueressig & Vacca 2020, "Critical reflections on asymptotically safe gravity", arXiv:2004.06810. **Opened** in part (TeX e-print, Secs. VII.A and VII.D).
3. Satz, Codello & Mazzitelli 2010, "Low energy Quantum Gravity from the Effective Average Action", arXiv:1006.3808. **Opened** in part (TeX e-print, the section with Eq. dono and the following discussion of k = ζ/r).
4. Repository files: `problems/gravitational-entanglement/partial/departure-from-newtonian-rate.md`, `who-predicts-what.md`, `quadratic-gravity-prediction.md`; `problems/log-correction/partial/rg-improved-logarithm-sign.md`; `survey/asymptotic-safety/newton-quantum-correction.md`. **Opened.**
