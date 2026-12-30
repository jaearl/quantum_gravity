# Asymptotic safety's RG-improved logarithm: Clausius' rule gives π times the matching constant (sign set by the one-loop potential used), and the same papers' Euclidean entropy has no logarithm

- kind: literature
- status: speculative
- by: codinhood

## Claim
The two asymptotic-safety papers that report a Schwarzschild logarithm [1, 2] each compute two entropies for the same RG-improved black hole, and neither entropy is a state count.

1. **Clausius' rule, S = ∫ dM/T.** This gives a logarithm whose coefficient is π times the constant that fixes the running at large distance: πω̃ in [1] and πξ²/g_* in [2] (computed here). Neither paper computes that constant. [1] fixes ω̃ by matching its improved potential to a one-loop potential with ω̂ = 118/(15π), which gives +118/15 ≈ 7.87 ln A. The later and definitive one-loop potential of Bjerrum-Bohr, Donoghue & Holstein [3] has the quantum term with the other sign. Matched to it in the same way, ω̃ = −41/(10π), and the Clausius logarithm is −41/10 ln A (computed).
2. **The statistical (Euclidean) entropy.** Both papers also evaluate the Euclidean Einstein–Hilbert action on the improved metric with Solodukhin's conical-singularity method, and both find no logarithm: S = 𝒜(M)/4G₀ in [1, Appendix, Eq. A23], and S = A/4G_N + π/g_* in [2, Sec. V C, Eqs. 66, 71]. Each paper sets this against its Clausius result. [1] says it "fails to reproduce the quantum corrections contained in the" Clausius entropy and concludes that the quantum part of the effective action, Γ_quant, which it dropped, is essential. [2] says the statistical entropy "differs by a logarithmic term from the one obtained by applying Clausius' rule".

Sen's coefficient, +2.36, +1.86 or +0.86 ln A for pure gravity by ensemble (from `sen-coefficient-by-size`), is a Euclidean one-loop result. The like-for-like value in these papers is therefore the statistical one, which is **0** at their approximation, not ±πω̃. In [1] the reason is stated: the one-loop part Γ_quant is dropped. The ±πω̃ values are Clausius-rule values, which the papers themselves contrast with a statistical entropy that has no logarithm. The "Solved when" bar is untouched: neither paper counts states.

## Derived in the sources
- **[1], Sec. VII (Clausius).** With T_BH(M) of the improved metric (γ = 0, Eq. 6.11), [1] writes S(M) − S(M_cr) = ∫ dM′/T_BH(M′) (Eq. 7.2), in closed form as Eq. 7.4. Its large-M expansion is $\frac{\mathcal A_{\rm class}}{4G_0} + 2\pi\tilde\omega\left[\ln\left(\frac{2M}{M_{\rm cr}}\right) - \frac32 - \dots\right]$ (Eq. 7.5). The constant ω̃ "cannot be obtained by renormalization group arguments alone" (Sec. III). It is fixed by comparing the improved potential, −G₀m₁m₂/r [1 − ω̃G₀ħ/r²c³] (Eq. 3.20), with a one-loop result quoted with ω̂ = 118/(15π) (Eqs. 3.21, 3.22). Sec. VII ends by pointing to the Appendix for a statistical-mechanics reading.
- **[1], Appendix "The statistical mechanical entropy" (Euclidean).** [1] takes Z = e^{−Γ[g₀]} with Γ = I + Γ_quant (Eqs. A5, A7), identifies the saddle with the improved metric, and approximates Z ≈ e^{−I[g_imp]}, dropping Γ_quant (Eq. A8; TeX label 7.14). With Solodukhin's off-shell conical method it finds I = β r₊/2G₀ − 𝒜/4G₀ for any f(r) with a simple zero (Eq. A21; label 7.27), so I[g_imp] = β r₊(M)/2G₀ − 𝒜(M)/4G₀ (Eq. A22; label 7.28) and S = 𝒜(M)/4G₀ (Eq. A23; label 7.29). [1] calls this "precisely the classical entropy" apart from the relation between 𝒜 and M, says it "fails to reproduce the quantum corrections contained in the" Clausius entropy (7.4), and concludes that neglecting Γ_quant "is not sufficient in order to obtain a meaningful partition function".
- **[2], Sec. IV A (the running).** 1/G_k = 1/G_N + k²/g_* (Eq. 31). In the infrared, 1/g_* "represents the perturbative one-loop coefficient" ω, and gravity is perturbatively anti-screening if ω is positive. [2] keeps g_* "as a free parameter". The scale is k² = 4πξ²/A with ξ set to 1 (Sec. III D, Eq. 23).
- **[2], Sec. V C (three entropies).** The thermodynamical entropy is S = A/4G_N + π/g_* (Eq. 66), and the text says: "We also note the absence of logarithmic corrections". A logarithm "could have done so, provided that the gravitational RG running" of G picks up explicit logarithms of the scale. Clausius' rule gives S = ∫ dA/4G(A) (Eq. 68), that is S(A) − S(A_c) = (A − A_c)/4G_N + (π/g_*) ln(A/A_c) (Eq. 69), or Eq. 70 with S_c fixed. The statistical entropy from the Euclidean action at k = k_opt(A), by Solodukhin's conical method, satisfies F = M − ST with S from Eq. 66 (Eq. 71, Schwarzschild only). [2]'s reading: the statistical definition "differs by a logarithmic term from the one obtained by applying Clausius' rule".
- **[2], Sec. V D (sign of the Clausius logarithm).** It "can in principle have either sign depending on whether the RG running" is dominated by gravity or by matter. "A positive (negative) sign correlates with the existence (absence) of a maximum black hole temperature". A non-negative coefficient holds "as long as gravity is anti-screening as implied by asymptotic safety".
- **[3], Sec. 4 (the potential).** V(r) = −(Gm₁m₂/r)[1 + 3G(m₁ + m₂)/r + (41/10π) Għ/r²] (Eq. 44). The quantum part "is not equivalent to any previous published result". Sec. 4.1, "A Potential Ambiguity", discusses how the potential depends on its definition and argues that at one loop the quantum term has a well-defined meaning.

## Computed here
**The Clausius coefficient is π times the matching constant.** If 1/G(r) = 1/G₀ + ω̃/r² at large r, then A = 4πr² gives 1/G = 1/G₀ + 4πω̃/A. So dA/4G contributes πω̃ dA/A, which is πω̃ ln A. With ω̃ = ξ²/g_* this is [2]'s coefficient, and with ξ = 1 it is [2]'s π/g_*. In [1], 2πω̃ ln(2M) is 2πω̃ · ½ ln A plus a constant, which is also πω̃ ln A.

**The sign from the potential.** Eq. 3.20 of [1] has the quantum term as −ω̃, and [3] has it as +41/(10π). The same matching therefore gives ω̃ = −41/(10π), and the Clausius logarithm is −41/10 ln A. The value [1] used gives +118/15. A negative ω̃ removes [1]'s critical mass (M_cr² ∝ ω̃), and by [2, Sec. V D] it goes with no maximum temperature. The large-M term does not need either.

**The statistical entropy has no ln A.** For γ = 0 with G₀ = 1, r₊ = M + √(M² − ω̃). So 𝒜(M)/4 = πr₊² = 4πM² − 2πω̃ − πω̃²/(4M²) + O(M⁻⁴), which has no ln M term. As a function of A, [1]'s Eq. A23 is exactly A/4. [2]'s Eq. 66 is A/4G_N plus a constant. Both have ln A coefficient 0. The Clausius-minus-statistical difference is therefore the whole πω̃ ln A (plus a constant) in both papers.

The check block integrates dM/T for the γ = 0 metric with ω̃ of both signs and recovers πω̃ to better than 10⁻³. It shows that 𝒜(M)/4 − 4πM² does not grow with ln M, checks [2]'s Eq. 70 minus Eq. 66, and checks Sen's (C_local − k)/2.

| Entropy and source | coefficient of ln A |
|---|---|
| Clausius, [1] with its ω̂ = 118/(15π) | +118/15 = 7.87 |
| Clausius, [1]'s matching applied to [3] | −41/10 = −4.10 |
| Clausius, [2] with g_* = 1 and ξ = 1 (its plots) | +π = 3.14 |
| **Statistical (Euclidean, conical method) on the improved metric: [1] Eq. A23; [2] Eqs. 66, 71** | **0** |
| Sen, Euclidean one-loop, pure gravity, k = 0 / 1 / 3 (`sen-coefficient-by-size`) | +2.36 / +1.86 / +0.86 |

```check
from math import pi, log, sqrt
def invT(M, w):
    rp = M + sqrt(M * M - w)                 # outer root of r^2 - 2 M r + w = 0 (G0 = 1, gamma = 0)
    fp = (rp * rp - w) / (2 * M * rp * rp)   # f'(r+) for f = 1 - 2 M r/(r^2 + w)
    return 4 * pi / fp
def area(M, w):
    return 4 * pi * (M + sqrt(M * M - w)) ** 2
def clausius_minus_area(w, M1, M2, n=20000):
    # Clausius S(M2) - S(M1) minus the statistical (A2 - A1)/4, per ln(A2/A1)
    h = (M2 - M1) / n
    s = invT(M1, w) + invT(M2, w) + sum((4 if i % 2 else 2) * invT(M1 + i * h, w) for i in range(1, n))
    return (s * h / 3 - (area(M2, w) - area(M1, w)) / 4) / log(area(M2, w) / area(M1, w))
for w in (118 / (15 * pi), -41 / (10 * pi)):
    near(clausius_minus_area(w, 200.0, 2000.0), pi * w, rel=1e-3)
    # statistical S = A(M)/4: A(M)/4 - 4 pi M^2 tends to -2 pi w, with no ln M growth
    d1 = area(200.0, w) / 4 - 4 * pi * 200.0**2
    d2 = area(2000.0, w) / 4 - 4 * pi * 2000.0**2
    near(d2, -2 * pi * w, rel=1e-5)
    assert abs((d2 - d1) / log(10.0)) < 1e-3 * abs(pi * w)
near(pi * 118 / (15 * pi), 7.8667, rel=1e-4)
near(pi * -41 / (10 * pi), -4.1, rel=1e-12)
# Falls-Litim: Clausius Eq. 70 minus thermodynamical/statistical Eq. 66 is (pi/g) ln(A/Ac) (G_N = 1)
g, A, Ac = 0.7, 1e6, 4 * pi / 0.7
S66 = A / 4 + pi / g
S70 = A / 4 + pi / g * (1 + log(A / Ac))
near(S70 - S66, pi / g * log(A / Ac), rel=1e-12)
# Falls-Litim with xi: 1/G = 1/G_N + 4 pi xi^2/(g A), so dA/(4G) gives (pi xi^2/g) ln A
xi, A1, A2 = 1.3, 1e4, 1e6
near(pi * xi**2 / g * log(A2 / A1), (4 * pi * xi**2 / g) / 4 * log(A2 / A1), rel=1e-12)
# Sen, pure gravity: (C_local - k)/2 with C_local = 212/45
for k, v in ((0, 2.356), (1, 1.856), (3, 0.856)):
    near((212 / 45 - k) / 2, v, rel=1e-3)
```

## What it assumes
- That Sen's coefficient is compared with a Euclidean (statistical) entropy, not with Clausius' S(M). Clausius' rule is a thermodynamic definition, not a count. [2] adds that it "assumes" entropies at different coarse-graining scales can be compared directly (Sec. V C). Sen's ensembles differ by k ln a, which does not change any sign here.
- That the statistical entropies of [1] and [2] are what those papers compute, at their approximation. [1] drops Γ_quant. [2] uses the Einstein–Hilbert action with G at k_opt(A) plus the boundary term. The 0 in the table is the ln A coefficient at that approximation, not a claim about the full effective action.
- That [1]'s matching of a running G(r) to a scattering potential is meaningful, for the Clausius rows only. [3]'s potential is one definition of the non-relativistic potential ([3, Sec. 4.1]), and `constraints/newton-quantum-correction.md` records that RG improvement does not reproduce it in general. The −41/10 row shows what the matching gives, not that the matching is right.
- The same content on both sides: the graviton only, with no matter. Matter changes both [3]'s coefficient and Sen's.

## What it leaves open
- A state count in asymptotic safety. Neither paper has one, so the "Solved when" bar is untouched.
- **What Γ_quant contributes to the Euclidean entropy.** The Euclidean route is taken in both papers. What is open is the one-loop part of the effective action evaluated on the improved metric, which [1] drops and calls essential. Argued, not derived: Sen's logarithm is itself a one-loop (Γ_quant) effect, so a Γ_quant computation is where a comparison with Sen could be made. [2]'s own remark points the same way: with k² ∝ 1/A, a logarithm needs a coupling whose running depends explicitly on ln k. No such computation is in [1] or [2]. I did not search the later literature for one.
- Whether a scheme-independent ω̃ exists, which matters for the Clausius rows only. [1] calls it non-universal, and [2] keeps ξ and g_* free.

## Sources
1. Bonanno & Reuter 2000, "Renormalization group improved black hole spacetimes", Phys. Rev. D 62, 043008, arXiv:hep-th/0002196. **Opened** (TeX): Secs. III and VII, Eqs. 3.20–3.22, 6.11, 7.2–7.6; Appendix "The statistical mechanical entropy", Eqs. A5, A7, A8, A21–A23 (TeX labels 7.11, 7.13, 7.14, 7.27–7.29).
2. Falls & Litim 2014, "Black hole thermodynamics under the microscope", Phys. Rev. D 89, 084002, arXiv:1212.1821. **Opened** (TeX): Sec. III D (Eq. 23), Sec. IV A (Eq. 31 and the text after it), Sec. V C (Eqs. 66–71), Sec. V D. Equation numbers follow `sources/notes/1212.1821.md`.
3. Bjerrum-Bohr, Donoghue & Holstein 2003, "Quantum Gravitational Corrections to the Nonrelativistic Scattering Potential of Two Masses", Phys. Rev. D 67, 084033, arXiv:hep-th/0211072. **Opened** (TeX): Sec. 4, "The result for the gravitational potential" (Eq. 44), and Sec. 4.1, "A Potential Ambiguity".
4. Sen 2012, arXiv:1205.0971, through `sen-coefficient-by-size` in this folder. **Not opened** here.
