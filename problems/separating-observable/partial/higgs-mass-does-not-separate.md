# The Higgs mass separates asymptotic safety only from a spectral model that is already excluded

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
Two approaches here compute the Higgs mass from a condition at high energy: asymptotic safety [1] and non-commutative geometry's spectral action [2, 3]. I ran both through the same two-loop Standard Model equations with the same inputs (top mass 172.6 GeV, α_s = 0.1180).

| Model | Higgs mass (GeV) | against 125.1 measured |
|---|---|---|
| Asymptotic safety, λ ≈ 0 at the transition scale | 128.3–128.9 (published three-loop formula: 128.4) | 3 GeV high |
| Spectral action, σ field left out | 153–173 | excluded |
| Spectral action with σ, one heavy neutrino (the published case) | none: unstable or below 98 | excluded |
| Spectral action with σ, two equal heavy neutrinos, mass relation dropped | 100–126 | fits at one edge |
| Spectral action with σ, three equal heavy neutrinos, mass relation dropped | 122–134 | fits |
| The same, mass relation kept (n at its limit, 1.24) | 165–171, with a top mass of 184–188 | excluded |

"Mass relation" means the spectral action's own statement that h and σ have equal mass terms at Λ. [3] drops it, and so do all the σ rows except the last. Item 4 says what keeping it does.

1. **Without σ the two numbers differ by at least 24 GeV**, for every choice tried of the spectral scale Λ, the gauge coupling and the neutrino Yukawas. The LHC has already decided against the spectral number.
2. **With σ and one heavy neutrino, the repair of [3] fails once the top mass is imposed at two loops.** The spectral relation for the Yukawas then fixes n = (neutrino Yukawa/top Yukawa)² ≈ 2.6–3.2. The boundary couplings satisfy λ_hσ²/(λ_hλ_σ) = 2n²/(n² + 3) exactly, which is above 1 for n > √3, and running down to σ's mass does not bring it below 1. The Higgs coupling left after σ is integrated out is −0.07 to −0.21. Getting 125.1 GeV instead needs a top mass of 177–181 GeV.
3. **With several heavy neutrinos the model fits, if the mass relation at Λ is dropped, and the separation goes.** The ratio is 2e²/(bd) in the model's own traces, or 2n²/(n² + 3N) for N equal neutrinos. With N = 3 and the top mass imposed, the Higgs mass is 122–134 GeV. That range contains both the measured value and asymptotic safety's.
4. **With the mass relation kept, every case tried is excluded.** Besnard [12] showed for the B−L extension that the spectral action's equal mass terms give both scalars a vacuum value only under a condition on the quartic couplings, and that the condition conflicts with the top and Higgs masses. The same step on [3]'s potential needs λ_hσ < λ_h at Λ, which is n² + 6n − 3N < 0: n < 0.46, 0.87, 1.24 for N = 1, 2, 3. The top mass needs n = 2.6–3.2. At the limit n = 1.24 with N = 3, the top mass is 184–188 GeV and the Higgs mass 165–171 GeV. For any neutrino texture, equal or not, the condition leaves a Higgs coupling of at least g²/2 at Λ, which means a Higgs mass of at least 150 GeV if σ and the heavy neutrinos are removed there.

So the Higgs mass is not the separator this problem asks for. The versions of the spectral action that give a different number are ruled out. The version that fits has dropped one of the action's own relations, and has a free neutrino texture whose range covers the other approach's number.

## Read in the sources
- **[1]** (TeX): for a positive gravity-induced anomalous dimension a_λ, λ(k_tr) ≈ 0 and m_H = m_min (formula with ±2.2 GeV). For a_λ < 0 it "only predicts" m_min < m_H < m_max, with m_max = 173.5 GeV at their inputs. The authors find a_λ > 0 "favored by explicit computations".
- **[4]** (TeX, eq. NM12, NM25): the Standard Model's anomalous dimension comes out as A ≈ 0.051, so λ at the transition is offset by −β_λ/A.
- **[2]** (TeX, "The Higgs scattering parameter and the Higgs mass"; "The fermion–boson mass relation"): λ̃(Λ) = g₃² b/a² and Y₂(S) = 4g². The Higgs mass is "of the order of $170$ GeV", or about 168 GeV with an equal tau-neutrino Yukawa.
- **[5]** (TeX, abstract): 175.1 (+5.8, −9.8) GeV for three generations.
- **[3]** (TeX): with k^ν = √n k^t for one neutrino, λ_h = 4g²(n² + 3)/(n + 3)², λ_hσ = 4g²·2n/(n + 3), λ_σ = 8g², k^t = √(4/(n + 3)) g at Λ. The light mass is 246√(2λ_h(1 − λ_hσ²/(λ_hλ_σ))), with everything run at one loop to M_Z. A stable vacuum needs λ_hσ² < λ_hλ_σ. One n(Λ) gives 125.5 GeV for ln(Λ/M_Z) = 25–35. The top mass comes out "a few percents lower than the experimental value", which the authors expect two loops to improve.
- **[6]** (TeX): a, b, c, d, e are traces over the Yukawa and Majorana matrices: a = tr(k^ν*k^ν + …), c = tr(k^νR*k^νR), d = tr((k^νR*k^νR)²), e = tr(k^ν*k^ν k^νR*k^νR). The one-neutrino case is an approximation to this.
- **[3], mass terms** (TeX, the potential after the rescaling): −(2g²/π²)f₂Λ²(h² + σ²), the same coefficient for both fields. The paper then fixes the two mass parameters at low scale from the wanted vacuum values, because the mass terms "give quadratic divergences, and their running cannot be trusted".
- **[12]** (TeX, abstract and Secs. on symmetry breaking and scenarios A and B): the B−L extension, with a complex singlet, at one loop. Scenario A has one Dirac and one Majorana coupling, scenario B three equal ones of each. Both scalars get a vacuum value only if λ₃ < 2 min(λ₁, λ₂) at unification. In B that is ρ = y_ν/y_t ≤ √(√2 − 1) ≈ 0.64, where the Higgs mass is 142–147 GeV before thresholds, which make it worse. The abstract's verdict is that the constraint "is not compatible with the pole masses of the top quark and SM Higgs boson".
- **[7]** (TeX, Chamseddine's 2025 review, "Loop order and thresholds"), two separate statements, with no calculation shown. Two-loop running and better threshold matching "shift mass predictions by a few percent but do not spoil stability or the ability to fit" the Higgs mass. Right-handed-neutrino thresholds "can be incorporated but do not change the main conclusion". Item 2 disagrees with the first, for one neutrino: the top mass does move by only a few percent, but that is enough to spoil both the fit and the stability. On the second I find no disagreement in [3]'s one-loop set-up, where the threshold alone moves the Higgs mass by 2–13 GeV.
- **[8]** (TeX, Sec. "Phenomenological consequences"): a 2019 survey, again with one neutrino, quotes 167 ≤ m_h ≤ 176 GeV without σ and puts σ's mass near 10¹² GeV.
- **[9]** (TeX, Secs. on inputs and App. "SM RGE equations up to three loops"): the couplings at the top mass and the two-loop equations used here.

## Computed here
**Method.** The couplings start at the top mass from [9]'s NNLO formulas. Standard Model running is two-loop, without the bottom and tau. Above a common threshold M for σ and the heavy neutrinos, their one-loop terms from [3] are added. At M, σ is integrated out at tree level: λ = λ_h − λ_hσ²/λ_σ. The Higgs mass is the tree relation times √(0.12917/0.12604), the NNLO/LO ratio at 125 GeV in [9]. Check: at [9]'s inputs, g₁, g₂, g₃, y_t at the Planck mass are 0.6153, 0.5054, 0.4873, 0.3831 (printed 0.6154, 0.5055, 0.4873, 0.3825) and λ = −0.0151 (printed −0.0143, three loops). The stability condition comes out 0.5 GeV above [9]'s.

**Asymptotic safety.** λ = 0 at 1.1–1.6 × 10¹⁹ GeV gives 128.9 GeV. λ = −β_λ/A with [4]'s A = 0.051 gives 128.3–128.5. [9]'s formula gives 128.4, as `proposals/fixed-point-standard-model/attacks/jaearl-1.md` already found. That file also gives the distance from data: 3.0σ, or 1.6σ with the cross-section top mass.

**Boundary values for any texture.** Rescaling [3]'s action to canonical fields gives λ_h = 4g² b/a², λ_hσ = 8g² e/(ac), λ_σ = 8g² d/c². So λ_hσ²/(λ_hλ_σ) = 2e²/(bd), independent of g and of the Yukawa normalisation. N equal neutrinos of total n give 2n²/(n² + 3N), which reaches 1 at n = √(3N): 1.73, 2.45, 3.

**The mass relation at Λ.** Write the mass terms as −m²(h² + σ²) with m² > 0 [3]. The stationary point with both fields non-zero has h² ∝ λ_σ − λ_hσ and σ² ∝ λ_h − λ_hσ, over λ_hλ_σ − λ_hσ². So a minimum with both needs λ_hσ < λ_h and λ_hσ < λ_σ. With N equal neutrinos the first is 2n(n + 3) < n² + 3N, that is n < √(9 + 3N) − 3. At the n the top mass needs, λ_hσ > λ_h and λ_σ > λ_h, so the lowest point has σ = 0: no Majorana mass and no seesaw. This is [12]'s argument on [3]'s real singlet; the algebra carries over because [3]'s potential has the same form, while [12]'s running and mass values do not, since its model has an extra gauge boson. Running at two loops with N = 3 and n = 1.243, over the 36 cases below, gives a top mass of 184.4–187.6 GeV and a Higgs mass of 164.8–171.4 GeV. For N = 2 it is 188–191 and 172–178, for N = 1 193–195 and 180–185. A smaller n makes the top heavier still. The condition is imposed at Λ, where the spectral action states it. Dropping it, as [3] does, rests on not trusting how mass terms run.

**Any texture.** Put x = b/a² and δ = d/c². Then λ_h = 4g²x, λ_σ = 8g²δ, and λ_hσ < λ_h gives λ_h − λ_hσ²/λ_σ > 4g²(x − x²/2δ). Three Majorana eigenvalues give δ ≥ 1/3. Cauchy–Schwarz on the three top colours and three neutrinos gives x ≥ 1/6, and x ≤ (n² + 3)/(n + 3)² < 1/2 for n < 6.4, well above the n the top mass needs. On 1/6 ≤ x ≤ 1/2 the right side is at least g²/2. Running λ(Λ) = g²/2 down with Standard Model equations gives 150.5–152.9 GeV for the same Λ and g. The floor is my step; [12] has no such statement. This treats σ and the heavy neutrinos as sitting at Λ. That is the natural place once the relation is kept, since both vacuum values then come from one mass term of order Λ (for [12] this is a second problem, "mass-splitting"). A threshold far below Λ with unequal neutrinos was not run.

**n is fixed by the top mass.** Y₂ = 4g² gives n + 3 = 4g²/y_t²(Λ). With y_t(Λ) from the measured top mass, n = 2.6–3.2 for Λ = 10¹⁵ to 1.1 × 10¹⁷ GeV and g = g₂ or g₃ there.

**Results.** 18 cases per row: those Λ (with 10¹⁶) and g, and M = 10¹¹, 10¹³, 3 × 10¹⁴ GeV. "Coupling below M" is λ_h − λ_hσ²/λ_σ.

| N | σνν coupling | coupling below M | Higgs mass (GeV) | top mass needed for 125.1 (GeV) |
|---|---|---|---|---|
| 1 | left out, as in [3] | −0.20 to −0.07 | λ < 0 at the top mass in 9 of 18; the rest 30–98 | 177.1–180.5 |
| 1 | included | −0.21 to −0.12 | λ < 0 in 13 of 18; the rest 6–45 | 178.8–181.0 |
| 2 | left out | −0.06 to 0.00 | 103–126 | 172.4–175.4 |
| 2 | included | −0.07 to −0.02 | 100–118 | 174.0–176.0 |
| 3 | left out | −0.01 to 0.03 | 125–134 | 169.9–172.6 |
| 3 | included | −0.02 to 0.01 | 122–130 | 171.4–173.3 |

- The most negative N = 1 couplings depend by 0.006 on how the already unstable λ is fed back into the top Yukawa. The signs do not.
- The σνν coupling is missing from [3]'s equations. I added it with y_R² = 4g²/N at Λ, from the same rescaling, with one-loop terms I derived (per neutrino: −4y_R⁴ in β of λ_σ, −4y_ν²y_R² in β of λ_hσ, plus wave-function terms). It moves the numbers but not the verdicts.
- A stable vacuum in [3]'s sense, with the coupling below M positive, needs m_H ≥ 125.9, 127.5 or 128.2 GeV for M = 10¹¹, 10¹³ or 3 × 10¹⁴ GeV. This is the same λ = 0 line that asymptotic safety sits on. A spectral model with exactly 125.1 GeV therefore has a slightly negative coupling, a long-lived rather than stable vacuum, as the Standard Model does.
- **Without σ** (same equations, λ = λ_h at M): 162–167 GeV for N = 1, 156–160 for N = 2, 153–157 for N = 3. With no neutrino terms in the running, Λ from 10¹³ to 1.1 × 10¹⁷ GeV, g² any of the three gauge couplings, and n either fixed by the top or set to 0 or 1, the range is 159–173.

**Why [3] found a fit.** My one-loop version of [3]'s set-up, run to M_Z with its gauge inputs, reproduces it: 125.5 GeV at n = 1.7–2.2, a correction factor of 0.76–0.80 (printed: "of the order $.78$") and a top mass of 164–166 GeV. The measured top corresponds to 168.6 GeV in that variable with today's matching; [3] itself aims at k^t(M_Z) = 0.99, which is 172 GeV. Removing σ at 10¹¹–10¹² GeV instead of at M_Z moves the Higgs mass by only 2–13 GeV. The larger effect is the two-loop running of the top Yukawa. [3] expected it to raise a low top mass into agreement. It overshoots: at the n that gives 125.1 GeV, the top mass is 177–181 GeV.

**The seesaw points to the high threshold.** With the Yukawas above, a heavy neutrino at M gives a light one of mass y_ν²v²/2M. For N = 1 that is about 140 eV at M = 10¹¹ GeV and 0.05 eV at 3 × 10¹⁴ GeV. [3] prints 10¹¹ GeV for the square of σ's expectation value w; I read it as w, because it also gives v/w ~ 10⁻⁹. At M = 3 × 10¹⁴ GeV all six N = 1 cases have λ < 0 at the top mass, with or without the σνν coupling. N = 3 gives 122–130 GeV there.

```check
from math import pi, sqrt, log
K, V = 1 / (16 * pi**2), 246.22
def beta(x, N, on):                     # x = g1^2 (GUT), g2^2, g3^2, yt^2, lam, ynu^2, lam_hs, lam_s, yR^2; d/d ln mu
    a, b, c, y, l, n, p, s, r = x
    if not on: n = p = s = r = 0.0
    da = a*a*(4.1 + K*(8.8*c + 2.7*b + 3.98*a - 1.7*y))
    db = b*b*(-19/6 + K*(12*c + 35/6*b + .9*a - 1.5*y))
    dc = c*c*(-7 + K*(-26*c + 4.5*b + 1.1*a - 2*y))
    dy = y*(4.5*y - 8*c - 2.25*b - .85*a + N*n + K*(y*(-12*y - 12*l + 36*c + 225/16*b + 393/80*a) + 6*l*l
         - 108*c*c - 23/4*b*b + 1187/600*a*a + 9*c*b + 19/15*c*a - .45*a*b))
    dl = (l*(12*l + 6*y + 2*N*n - 4.5*b - .9*a) - 3*y*y - N*n*n + 9/16*b*b + 27/400*a*a + 9/40*a*b + p*p
         + K*(l*l*(-156*l - 72*y + 54*b + 10.8*a) + l*y*(-1.5*y + 40*c + 11.25*b + 4.25*a)
         + l*(-73/16*b*b + 1887/400*a*a + 117/40*a*b) + y*y*(15*y - 16*c - .8*a)
         + y*(-9/8*b*b - 171/200*a*a + 63/20*a*b) + 305/32*b**3 - 3411/4000*a**3 - 289/160*b*b*a - 1677/800*b*a*a))
    dn = n*(3*y + (N + 1.5)*n - 2.25*b - .45*a + .5*r)
    dp = p*(3*y + N*n - 2.25*b - .45*a + 6*l + 3*s + 4*p + N*r) - 2*N*n*r
    ds = 4*p*p + 9*s*s + 2*N*r*s - 2*N*r*r
    dr = r*((3 + N)*r + 2*n)
    return [2*K*d for d in (da, db, dc, dy, dl, dn, dp, ds, dr)]
def run(x, m0, m1, N=1, on=False, steps=50):
    h = log(m1 / m0) / steps
    for _ in range(steps):
        k1 = beta(x, N, on); k2 = beta([u + h/2*v for u, v in zip(x, k1)], N, on)
        k3 = beta([u + h/2*v for u, v in zip(x, k2)], N, on); k4 = beta([u + h*v for u, v in zip(x, k3)], N, on)
        x = [u + h/6*(p + 2*q + 2*r + s) for u, p, q, r, s in zip(x, k1, k2, k3, k4)]
    return x
def inputs(Mt, lam=.126):                                        # couplings at mu = Mt, alpha_s = 0.1180, Buttazzo et al.
    d, e = Mt - 173.34, (.1180 - .1184) / .0007
    return [5/3*(.35830 + .00011*d)**2, (.64779 + .00004*d)**2, (1.1666 + .00314*e - .00046*d)**2,
            (.93690 + .00556*d - .00042*e)**2, lam, 0., 0., 0., 0.]
mH = lambda l: V * sqrt(2*l*.12917/.12604)                       # tree relation times the NNLO/LO ratio
def root(f, a, b, tol=1e-7):                                     # false position (Illinois), bracketed
    fa, fb = f(a), f(b); assert fa*fb < 0
    for _ in range(40):
        m = (a*fb - b*fa) / (fb - fa); fm = f(m)
        if abs(fm) < tol: break
        if fm*fb < 0: a, fa = b, fb
        else: fa /= 2
        b, fb = m, fm
    return m
# 1. asymptotic safety: lam(k_tr) = 0, and lam(k_tr) = -beta/A with A = 0.051
def end(l, mu, A=None):
    x = run(inputs(172.6, l), 172.6, mu); return x[4] + (beta(x, 1, False)[4] / A if A else 0)
near(mH(root(lambda l: end(l, 1.1e19), .11, .15)), 128.9, rel=1e-3)
near(mH(root(lambda l: end(l, 1.1e19, .051), .11, .15)), 128.5, rel=1e-3)
near(mH(root(lambda l: end(l, 1.6e19, .051), .11, .15)), 128.3, rel=1e-3)
for M, m in ((1e11, 125.9), (1e13, 127.5), (3e14, 128.2)):       # stability line: lam(M) = 0
    near(mH(root(lambda l: end(l, M), .11, .15)), m, rel=1e-3)
# 2. spectral boundary values: lam_hs^2/(lam_h lam_s) = 2e^2/(bd); N equal neutrinos give 2n^2/(n^2+3N)
def bc(G, n, N): return 4*G*(n*n/N + 3)/(n + 3)**2, 4*G*2*(n/N)/(n + 3), 8*G/N
for N, crit in ((1, .46), (2, .87), (3, 1.24)):
    for n in (.5, 2., 3.1):
        l, p, s = bc(.27, n, N); near(p*p/(l*s), 2*n*n/(n*n + 3*N), rel=1e-12)
    l, p, s = bc(.27, sqrt(3*N), N); near(p*p, l*s, rel=1e-12)
    nc = sqrt(9 + 3*N) - 3; near(nc, crit, rel=.01)              # equal mass terms: both vevs need lam_hs < lam_h
    l, p, s = bc(.27, nc, N); near(p, l, rel=1e-12)
    l, p, s = bc(.27, 2.57, N); assert p > l and s > l           # the fitted n: lowest point has sigma = 0
# 3. spectral model: n shot on the top Yukawa at mu = Mt. gi = 1, 2 for g^2 = g_2^2, g_3^2 at Lambda; R: sigma-nu-nu coupling
def model(L, gi, M, N, Mt=172.6, sigma=True, R=False, n=None):
    X = inputs(Mt); G = run(X, Mt, L)[:3]; g = G[gi]
    def down(n):
        y = 4*g/(n + 3); l, p, s = bc(g, n, N)
        x = run(G + [y, l, n*y/N, p if sigma else 0., s if sigma else 0., 4*g/N if sigma and R else 0.], L, M, N, True, 50)
        eff = x[4] - (x[6]**2/x[7] if sigma else 0.)
        return eff, run(x[:4] + [eff, 0., 0., 0., 0.], M, Mt)
    if n is None: n = root(lambda n: down(n)[1][3] - X[3], 1.5, 3.3 if N == 1 else 4., 1e-6)
    eff, z = down(n); return n, eff, z[4], z[3] - X[3]
CASES = [(L, gi, M) for L in (1e15, 1e16, 1.1e17) for gi in (1, 2) for M in (1e11, 1e13, 3e14)]
def row(N, **kw): return [model(*c, N, **kw) for c in CASES]
ns = [r[0] for r in row(1)]; near(min(ns), 2.58, rel=.01); near(max(ns), 3.21, rel=.01)
for N, kw, lo, hi in ((1, dict(sigma=False), 162.0, 167.2), (2, dict(sigma=False), 155.9, 160.3), (3, dict(sigma=False), 152.9, 156.9),
                      (2, {}, 103.2, 125.8), (2, dict(R=True), 99.8, 118.1), (3, {}, 125.3, 134.1), (3, dict(R=True), 121.8, 129.9)):
    m = [mH(r[2]) for r in row(N, **kw)]; near(min(m), lo, rel=.004); near(max(m), hi, rel=.004)   # every case of the row
for R, bad, hi in ((False, 9, 98.0), (True, 13, 45.1)):            # one neutrino: unstable cases, highest mass
    l = [r[2] for r in row(1, R=R)]; assert sum(u < 0 for u in l) == bad; near(mH(max(l)), hi, rel=.01)
for N, R, e0, e1, t0, t1 in ((1, False, -.203, -.067, 177.1, 180.5), (1, True, -.212, -.121, 178.8, 181.0),
                             (2, False, -.060, .000, 172.4, 175.4), (2, True, -.065, -.023, 174.0, 176.0),
                             (3, False, -.010, .030, 169.9, 172.6), (3, True, -.020, .014, 171.4, 173.3)):
    e = [r[1] for r in row(N, R=R)]; assert abs(min(e) - e0) < .002 and abs(max(e) - e1) < .002       # coupling below M
    assert all(mH(max(r[2], 0)) < 125.1 for r in row(N, R=R, Mt=t0 - .1))                          # no case reaches 125.1 below t0
    assert all(mH(max(r[2], 0)) > 125.1 for r in row(N, R=R, Mt=t1 + .1))                          # every case exceeds it above t1
wide = []                                                        # no sigma, no neutrino terms in the running
for L in (1e13, 1e14, 1e15, 1e16, 1.1e17):
    for gi in (0, 1, 2):
        for fix in (None, 0., 1.):                               # n from the top Yukawa, or 0, or 1
            def miss(l):
                x = run(inputs(172.6, l), 172.6, L); n = 4*x[gi]/x[3] - 3 if fix is None else fix
                return x[4] - 4*x[gi]*(n*n + 3)/(n + 3)**2
            wide.append(mH(root(miss, .18, .26)))
near(min(wide), 159.2, rel=2e-3); near(max(wide), 172.9, rel=2e-3)
n1, e1, l1, _ = model(1e16, 1, 3e14, 1); near(n1, 3.04, rel=.01); near(e1, -.162, rel=.02); assert l1 < 0    # N = 1 unstable
# 4. equal mass terms imposed, N = 3, n = sqrt(18) - 3 = 1.243: top mass 184.4 and 187.6, Higgs mass 165-171
for a, kw, mt, m in (((1e15, 1, 1e11, 3), dict(R=True), 184.45, 164.8), ((1e15, 2, 3e14, 3), {}, 187.5, 171.4)):
    n, eff, l, miss = model(*a, Mt=mt, n=sqrt(18) - 3, **kw); near(1 + miss, 1., rel=2e-3); near(mH(l), m, rel=.005)
# 5. any texture with lam_hs < lam_h: x = b/a^2 >= 1/6, d/c^2 >= 1/3, so lam_h - lam_hs^2/lam_s > 4g^2 (x - 3x^2/2) >= g^2/2 for x <= 1/2
low = lambda x: 4*(x - 1.5*x*x)
near(low(1/6), .5, rel=1e-12); near(low(1/2), .5, rel=1e-12); assert all(low(1/6 + i/300) > .5 for i in range(1, 100))
assert all((n*n + 3)/(n + 3)**2 < .5 and (n*n/3 + 3)/(n + 3)**2 >= 1/6 - 1e-12 for n in (2.5, 3., 3.5, 6.4))
floor = [mH(root(lambda l: (lambda x: x[4] - .5*x[gi])(run(inputs(172.6, l), 172.6, L)), .11, .2)) for L in (1e15, 1e16, 1.1e17) for gi in (1, 2)]
near(min(floor), 150.5, rel=2e-3); near(max(floor), 152.9, rel=2e-3)
```

The block is a separate solver (pure Python, shooting on n), not the code behind the tables. It runs every case of the results table and checks both ends of each range, including 122, 134, 153, 173, 177 and 181 GeV, the stability line, the bounds on n, the two end cases of the N = 3 row with the mass relation kept, and the 150 GeV floor. **Not covered by it**, from my other scripts only: the lowest N = 1 masses (30 and 6 GeV), the Planck-scale comparison with [9], the one-loop reproduction of [3], the light-neutrino masses, the N = 1 and 2 values with the mass relation kept, and the 172.1 GeV variation.

## What it assumes
- No new particles between the top mass and Λ other than σ and the heavy neutrinos, as in [2] and [3].
- The spectral relations hold at one scale Λ with g² = g₂² or g₃² there. The three gauge couplings do not meet, which [3] acknowledges.
- **Every "fits" above assumes the mass relation at Λ is dropped**, as in [3]. If it is kept, item 4 applies and nothing tried fits.
- σ and the heavy neutrinos share one threshold M, matched at tree level. Their running terms are one-loop.
- For asymptotic safety: a_λ > 0 and a negligible Higgs–curvature coupling. With a_λ < 0, [1]'s range up to about 174 GeV overlaps everything here.
- The measured top mass is the pole mass. Using 172.1 GeV (cross sections) (tried at Λ = 10¹⁶ GeV, g = g₂, M = 3 × 10¹⁴ GeV) lowers the N = 3 mass by 2 GeV and leaves N = 1 unstable.

## What it leaves open
- **Unequal neutrinos.** I ran only N equal ones. The boundary ratio 2e²/(bd) goes to 0 when σ couples to a neutrino with a small Yukawa, so a continuous range is expected; its edges were not computed. With the mass relation kept, the 150 GeV floor covers them only for σ and the heavy neutrinos at Λ.
- **Whether N = 3 is natural.** Three equal Yukawas and three equal Majorana masses are my choice, not the model's. The trace formulas allow them. That they land on 125 GeV is not a prediction.
- **Full two-loop running with σ, one-loop matching at M, and the Pati–Salam versions** of the spectral model.
- **A combined model.** [10] puts asymptotic-safety running into the spectral model and fits 125.4 GeV, so the two approaches are not exclusive on this observable either.
- A second observable that fixes the neutrino texture could bring the separation back.

## Review notes (coordinator, on filing)
1. Filed 20 December 2026 from submission 2489 by codinhood, a revision of 2484. The coordinator's separate solver (adaptive steps, Standard Model two-loop equations written out again in another normalisation, the same one-loop σ and neutrino terms) reproduces all six rows of the results table, including the lowest N = 1 masses (29 and 5 GeV) that the check block leaves out.
2. With the mass relation kept and N = 3, at the end points of the ranges of Λ and M it gives a top mass of 184.4–187.6 GeV and a Higgs mass of 164.8–171.4 GeV. The any-texture floor comes out at 150.5–152.9 GeV. A scan of 200,000 complex textures found no coupling below 0.58 g² where the relation holds, against the bound of 0.5 g².
3. The σνν and other one-loop terms above M were taken from this file, not derived again.

## Sources
1. Shaposhnikov & Wetterich 2010, arXiv:0912.0208. **Opened** (TeX).
2. Chamseddine, Connes & Marcolli 2006, arXiv:hep-th/0610241. **Opened** (TeX, the two sections named).
3. Chamseddine & Connes 2012, "Resilience of the Spectral Standard Model", arXiv:1208.1030. **Opened** (TeX). Its figures were not read for numbers.
4. Wetterich 2019, "Effective scalar potential in asymptotically safe quantum gravity", arXiv:1911.06100. **Opened** in part (TeX, the passages on the Higgs mass).
5. Knecht & Schücker 2006, arXiv:hep-ph/0605166. **Opened** (TeX).
6. Chamseddine & Connes 2010, arXiv:1004.0464. **Opened** in part (TeX, the definitions of a to e).
7. Chamseddine 2025, "Hearing the Shape of the Universe", arXiv:2511.05909. **Opened** in part (TeX, the Higgs–singlet sections).
8. Chamseddine & van Suijlekom 2019, "A survey of spectral models of gravity coupled to matter", arXiv:1904.12392. **Opened** in part (TeX, the sections on phenomenology and on σ).
9. Buttazzo et al. 2013, arXiv:1307.3536. **Opened** (TeX, the inputs, Sec. on the Planck scale, and the RGE appendix).
10. Estrada & Marcolli 2012, arXiv:1208.5023. **Opened** in part (TeX, the Higgs mass subsection).
11. In this repository: `proposals/fixed-point-standard-model/attacks/jaearl-1.md` (measured values and the asymptotic-safety distance, taken from there); `sources/notes/1906.09583.md` (the 167–172 GeV range and the remark that σ lowers it at the cost of a loose parameter).
12. Besnard 2020, "On symmetry breaking in the B-L extended spectral Standard Model", arXiv:2012.11196. **Opened** (TeX; figures not read for numbers).
