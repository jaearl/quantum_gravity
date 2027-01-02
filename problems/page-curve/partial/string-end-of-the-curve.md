# The last stage of the Page curve in weakly coupled string theory: an exponential tail, not a plunge or a remnant

- kind: special-case
- status: speculative
- by: codinhood

## Claim
Weakly coupled string theory says what a four-dimensional Schwarzschild hole becomes when it shrinks to the string length: a highly excited string, first self-gravitating, then free [1, 2, 3]. No page-curve partial covers this row. Chen, Maldacena & Witten say they have not addressed what happens to a hole in real time as it evaporates to the string scale [1, Conclusions]. Putting their thermodynamics and the string's decay rate into Page's rule (a target, not a derivation) gives the following. Units: x = GM/ℓ_s, ℓ_s² = α′, S in units of ℓ_s²/G, β_H = bℓ_s.

1. **The turn-over is Page's.** It happens while the object is still a black hole if S₀ > (1 + β)/β · S_c = 1.674 S_c (β = 1.4847), i.e. x₀ > 1.294 x_c, where S_c ~ ℓ_s²/G is the entropy at the junction. The peak is then 0.5975 S₀ and its time 0.538 of the black-hole lifetime, as before.
2. **The junction is known only to order one.** Free string against the α′-corrected hole, equal entropies fall at x_c = 0.70 (type II) and 0.67 (heterotic); in the bosonic string the two curves only touch, at x = ½. The string's self-gravity is an order-one effect there: with it, equal entropy moves to x = 1.04 in type II (where the expansion parameter is 1.4, so it is not controlled), and in the bosonic and heterotic strings the two leading curves never cross.
3. **After the junction the curve is S_R = S_string(M) ≈ β_H M, with an exponential tail.** The mass decays as e^{−t/τ}, with τ = b⁵ℓ_s³/(2 I N_s G) for N_s light bosonic massless states: 795 ℓ_s³/(N_s G) in type II with one published spectrum (I = 34.9), 1154 with another (I = 24). So S_R falls to zero in a finite time ≈ τ ln(ℓ_s²/G) after the junction, with no remnant. The black-hole branch alone would plunge as (1 − t/t_d)^{2/3}.
4. **In that stage the bound is a count, not Page's assumption.** If the whole state is pure, S_R ≤ ln(number of string states of mass M) ≈ β_H M. What stays assumed is that the state is still pure when the hole becomes a string; that is the original problem.
5. **The string's emission is more irreversible than the hole's.** The coarse-grained entropy of the emitted quanta, per unit of entropy lost, is not a constant like Page's β: it grows as (3/⟨y⟩) ln(1/x) while the string is self-gravitating (3/⟨y⟩ = 0.75–0.99) and levels off near (2/⟨y⟩) ln(1/g) for a free string. (Scaling argument; additive constants not fixed.)

It is outside the bar: Page's rule is assumed on the black-hole side.

## Read in the sources
- [1, Conclusions]: "we have not addressed the real time question such as what happens to a black hole as it evaporates down to string scale".
- [1, Eq. dSdM, Scorr, Sec. d = 3]: dS/dM = β_H + ξM², ξ = 8πζG²κR_H/α′, so S = β_H M + ξM³/3. ζ = 0.0813 ± 0.0001; κ = 8, 4, 4√2 and R_H/ℓ_s = 2, √2, 1 + 1/√2 for bosonic, type II, heterotic.
- [1, App. on α′ corrections, D = 4]: for the hole, S = (π/4G)R̃²(1 + 8λ/R̃²) with λ = α′/2 (bosonic), α′/4 (heterotic) and M uncorrected; in type II, S gets 1 + 320z/R̃⁶ and M gets 1 + 128z/R̃⁶, with z = ζ(3)α′³/16.
- [1]: the self-gravitating solution holds for (R − R_H)/ℓ_s ≳ g^{4/3} in d = 3; below that the string is free, with size ℓ_s√(ℓ_s M). For type II, a supersymmetric index differs between the two sides, so they are not continuously connected as worldsheet theories.
- [2, Eq. size]: the size in d = 3 is ℓ ~ 1/(g²M).
- [3, Introduction], on earlier work: "large black holes end up their Hawking-evaporation process when $M = M_c$, and then transform into a higher-entropy string state without ever reaching the singular zero-mass limit".
- [3, Eq. 3.28–3.30]: power P ∝ (G/(Mℓ_s²)) ∫dω ω^{d−1} (n/(e^{βn} − 1))², n = Mℓ_s²ω/2, d = 3; so "the mass of a highly excited string decays exponentially, with half-evaporation time" of order ℓ_s/g². The numerical constant is not given. [3] also says that the factor M² in [4]'s rate should be M.
- [4, Eq. qzzz]: the averaged closed-string emission spectrum, k³/(e^{k/T_L} − 1)(e^{k/T_R} − 1) in D = 4 (rate), 1/T = 1/T_L + 1/T_R, the same shape as [3]'s.
- [5, Eq. introab, introaab]: closed-string absorption cross-section σ = 2πℓ_s^d g_c² Mω, and a rate with e^{−ω/T_H} in place of [4]'s factors. [5] says the two agree for ω ≫ T_H and differ below: "It would be interesting to clarify the tension".
- [6, Sec. on the Horowitz–Polchinski window], one sentence on the same sequence: the hole becomes "a self-gravitating string ball that evaporates and expands until it becomes a free string". No radiation entropy is given there.
- Not found: a Page curve, or any S_R(t), through the string stage (two web searches; titles of the INSPIRE citers of [1], [3] and [4]; a text search of eight citers or related papers).

## Computed here
**String side.** My own solution of [1]'s d = 3 equation gives ζ = 0.08139, inside its error. In the units above, β/β_H = 1 + c x² and S = b(x + c x³/3), with c = 4κζ:

| | b | c | equal entropy, free string against corrected hole | equal entropy, both leading formulas |
|---|---|---|---|---|
| type II | 8.886 | 1.302 | x = 0.70 | x = 1.04 (c x² = 1.4) |
| heterotic | 10.726 | 1.842 | x = 0.67 | none |
| bosonic | 12.566 | 2.604 | touch at x = ½ | none |

"Both leading formulas" uses S = 4πx² for the hole. Its ratio to the self-gravitating string's entropy is at most 2π/(b√(c/3)) = 1.07, 0.75 and 0.54, so in the last two cases it never reaches 1. The bosonic contact is exact at this order: 4π(x² + ¼) − 4πx = 4π(x − ½)², at the point where the Hawking and Hagedorn temperatures are equal. Without corrections, the string at the temperature-matching point x = b/(8π) has exactly twice the hole's entropy, and equal entropies put the hole at T_H/2. So x_c ≈ 0.5–1 is all the thermodynamics gives. At x_c = 0.7, S_c ≈ 6 ℓ_s²/G.

**Decay rate.** Neither [3] nor [4] fixes the constant, so I normalise the cross-section with Newton's constant.
- The type II four-graviton amplitude at t → 0 is 8πG s⁴/(stu) · Γ(1−S)Γ(1−T)Γ(1−U)/(Γ(1+S)Γ(1+T)Γ(1+U)), S = α′s/4 and so on (textbook form, not from an opened source). Its residue at every pole S = n is −8πG s²α′/4. Averaged over the poles, Im A = 2π²Gα′s².
- For a massless quantum on a string of mass M, s → s − M² = 2Mω. The optical theorem Im A = (s − M²)σ then gives **σ = 4π²Gα′Mω**. Carrying the massless-target result to a heavy target is argued: the leading closed-string Regge trajectory is universal, and [5] finds the same Mω form for every bosonic-string state.
- Detailed balance gives, per bosonic massless state, dP = ω³σF dω/(2π²), so P = 2Gα′M T_H⁵ I with I = ∫y⁴F dy and y = ω/T_H. [4]'s shape F = (e^{y/2} − 1)^{−2} gives I = 768(ζ(4) − ζ(5)) = 34.9. [5]'s F = e^{−y} gives 24.
- So τ = M/P = b⁵ℓ_s³/(2IN_sG). Type II: 795 or 1154 ℓ_s³/(N_sG). Massless fermions, order-one redshift near the junction and massive quanta are left out.

[5]'s printed closed-string rate has M², not the M that this argument and [3]'s remark give. It exceeds [5]'s own cross-section put through [5]'s own detailed-balance formula (its Eq. commaa, with the phase-space factor (2π)^{1−d} that formula leaves out) by √α′ M. I use the cross-section, not that rate.

**The curve.** Black-hole stage: 8895 G²M₀³ [1 − (x_c/x₀)³] for photons and gravitons [7]. String stage: τ ln(x_cℓ_s²/G) from M_c down to M ~ 1/ℓ_s. Example: type II, N_s = 4, ℓ_s²/G = 10⁴, x₀ = 10, x_c = 0.7. The string stage lasts 2.0 × 10⁻⁴ of the lifetime ([4]'s spectrum) and carries the last 0.5% of the entropy.

**Emission entropy (item 5).** A bosonic mode with small mean occupation n carries entropy n(1 − ln n). So dS_rad/(β_H dE) = (1 + ⟨ln 1/n⟩)/⟨y⟩, with ⟨y⟩ = 3.03 for [4]'s spectrum and 4 for [5]'s. The number of partial waves is ~ (ωR)², so n ~ σ/R² at ω ~ T_H. For the self-gravitating string R ~ ℓ_s²/(GM), which gives n ~ x³. For the free string R² ~ Mℓ_s³, which gives n ~ G/ℓ_s² ~ g². The two agree at x ~ g^{2/3}, which is [1]'s limit (R − R_H)/ℓ_s ~ g^{4/3}.

```check
import numpy as np, math
def zeta0(L=50.0, N=400):          # -u'' - V u = -zeta u, V = int |chi|^2/|x-y|, norm 1
    h = L / N; r = h * np.arange(1, N); u = r * np.exp(-r / 6); u = u / math.sqrt((u * u).sum() * h)
    K = 2 * np.eye(N - 1) - np.eye(N - 1, k=1) - np.eye(N - 1, k=-1)
    for _ in range(25):
        q = np.cumsum(u * u) * h; w = u * u / r * h
        V = q / r + np.cumsum(w[::-1])[::-1] - w
        H = K / h**2 - np.diag(V)
        for _ in range(2):
            u = np.linalg.solve(H + 0.09 * np.eye(N - 1), u); u = u / math.sqrt((u * u).sum() * h)
    return -float(u @ H @ u) * h
z = zeta0(); assert near(z, 0.0813, rel=2e-3)
r2 = math.sqrt(2)
bII, bH, bB = 2 * math.pi * r2, 2 * math.pi * (1 + 1 / r2), 4 * math.pi
cII, cH, cB = 16 * z, 16 * r2 * z, 32 * z
assert near(cII, 1.302, rel=1e-3) and near(cH, 1.842, rel=1e-3) and near(cB, 2.604, rel=1e-3)
# xi of [1] in these units: 8 pi zeta kappa R_H = b c
assert near(8 * math.pi * z * 4 * r2, bII * cII, rel=1e-12)
# equal entropies, both leading formulas: 4 pi x = b (1 + c x^2/3)
def disc(b, c): return (4 * math.pi)**2 - 4 * b * b * c / 3
x = (4 * math.pi - math.sqrt(disc(bII, cII))) / (2 * bII * cII / 3)
assert near(x, 1.04, rel=5e-3) and near(cII * x * x, 1.4, rel=0.01)
assert disc(bH, cH) < 0 and disc(bB, cB) < 0
for b, c, t in ((bII, cII, 1.07), (bH, cH, 0.75), (bB, cB, 0.54)):
    assert near(2 * math.pi / (b * math.sqrt(c / 3)), t, rel=0.01)
# free string against the alpha'-corrected hole; Rt = 4x at leading order
xh = (bH + math.sqrt(bH**2 - 4 * 4 * math.pi * math.pi / 2)) / (8 * math.pi)
assert near(xh, 0.67, rel=0.01)
zz = 1.2020569 / 16
def hole(R): return R / 4 * (1 + 128 * zz / R**6), math.pi / 4 * R * R * (1 + 320 * zz / R**6)   # x, S
lo, hi = 2.4, 4.0                  # S_hole - S_string changes sign
def f(R): return hole(R)[1] - bII * hole(R)[0]
assert f(lo) < 0 < f(hi)
for _ in range(60):
    m = (lo + hi) / 2
    if f(m) < 0: lo = m
    else: hi = m
assert near(hole(lo)[0], 0.70, rel=0.005)
for t in (0.3, 0.5, 0.8): assert abs(4 * math.pi * (t * t + 0.25) - 4 * math.pi * t - 4 * math.pi * (t - 0.5)**2) < 1e-12
xT = bII / (8 * math.pi); assert near(bII * xT, 2 * 4 * math.pi * xT**2, rel=1e-12)
# residue at S = n, t -> 0, of the four-graviton amplitude / (8 pi G), alpha' = 1
def amp(S, T):
    U = -S - T; s, t, u = 4 * S, 4 * T, 4 * U; g = math.gamma
    return s**4 / (s * t * u) * g(1 - S) * g(1 - T) * g(1 - U) / (g(1 + S) * g(1 + T) * g(1 + U))
for n in (1, 2, 5):
    e, T = 1e-4, 1e-7                  # remove the smooth graviton pole -s^2/t, then symmetrise
    P = [(amp(n + d, T) + (4 * (n + d))**2 / (4 * T)) * d for d in (e, -e)]
    res = (P[0] + P[1]) / 2
    assert near(res, -(4 * n)**2 / 4, rel=2e-3)
# spectra
y = np.linspace(1e-4, 100, 200001); dy = y[1] - y[0]
A = 1 / np.expm1(y / 2)**2; E = np.exp(-y)
IA, IE = (y**4 * A).sum() * dy, (y**4 * E).sum() * dy
assert near(IA, 34.9, rel=2e-3) and near(IE, 24, rel=1e-3)
mA, mE = IA / ((y**3 * A).sum() * dy), IE / ((y**3 * E).sum() * dy)
assert near(mA, 3.03, rel=3e-3) and near(mE, 4, rel=1e-3) and near(3 / mA, 0.99, rel=5e-3)
tA, tE = bII**5 / (2 * IA), bII**5 / (2 * IE)
assert near(tA, 795, rel=3e-3) and near(tE, 1154, rel=3e-3)
# curve
be = 1.4847; assert near((1 + be) / be, 1.674, rel=1e-3) and near(math.sqrt((1 + be) / be), 1.294, rel=1e-3)
assert near(tA / 4 * math.log(0.7e4) / (8895 * 1000), 2.0e-4, rel=0.03)
assert near(bII * 0.7 / (4 * math.pi * 100), 0.005, rel=0.02) and near(bII * 0.7, 6, rel=0.05)
```

## What it assumes
1. Page's rule and global purity through the black-hole stage. This is a target, not a derivation.
2. g ≪ 1, a compactification of about string size, and no light charged states.
3. The hole goes over to the typical string state of the same mass. The type II index mismatch [1] means that transition cannot be a smooth family of classical solutions; the curve needs only that the entropy stays of order S_c.
4. Free-string decay rates are used down from the junction. They hold for x ≪ 1; at x ~ 1 they are estimates. Both spectra come from bosonic-string calculations; using them with type II's T_H is an assumption.
5. The heavy-target cross-section (argued above), and [4]'s shape normalised to agree with [5]'s at ω ≫ T_H.

## What it leaves open
- The junction itself, where neither description is controlled.
- Which spectrum is right below T_H, [4]'s or [5]'s. It changes τ by 1.45.
- The additive constants in item 5, and the fermion and Ramond–Ramond channels.
- A calculated S_R(t) for one pure string state decaying at tree level. This stage has an ordinary perturbative S-matrix, so the turn-over of a string that starts at x₀ < x_c could be computed rather than assumed.

## Sources
1. Chen, Maldacena & Witten 2021, "On the black hole/string transition", arXiv:2109.08563. **Opened** (TeX): Introduction, Sec. 2 with d = 3, Conclusions, App. on α′ corrections.
2. Horowitz & Polchinski 1997, "Self gravitating fundamental strings", arXiv:hep-th/9707170. **Opened** in part (TeX): Introduction, the d = 3 discussion.
3. Damour & Veneziano 1999, "Self-gravitating fundamental strings and black holes", arXiv:hep-th/9907030. **Opened** in part (TeX): Introduction, Sec. 3 end, Sec. 4 with d = 3.
4. Amati & Russo 1999, "Fundamental strings as black bodies", arXiv:hep-th/9901092. **Opened** in part (TeX): closed-string section, Discussion.
5. Firrotta, Kiritsis & Niarchos 2024, "Scattering, absorption and emission of highly excited strings", arXiv:2407.16476. **Opened** in part (TeX): Introduction, absorption and emission results, Comments.
6. Aparici, Herráez & Masias 2026, "Black Hole-Tower Correspondence: Species backreaction in minimal black hole limits", arXiv:2609.00119. **Opened** in part (TeX): the Horowitz–Polchinski window paragraph.
7. Page 2013, arXiv:1301.4995, through `page-2013-target-curve.md` and `target-curve-by-emitted-species.md` (β = 1.4847, lifetime 8895 G²M₀³). Not reopened.
