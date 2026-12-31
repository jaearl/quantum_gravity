# Loop quantum gravity's rotating self-dual hole: the light-ring (eikonal) estimate of the 220 shift to a/M = 0.75, to first order in P. At a/M = 0.68 it is δf/f = −2.68 P and δτ/τ = +1.27 P at fixed Kepler mass and spin, so Cassini caps it near 4.5 × 10⁻⁵. The other published rotation, Wang, Liu & Xu 2026, does not reduce to the self-dual hole at a = 0

- kind: step
- status: speculative
- by: codinhood

## Claim
1. **The estimate (computed).** Take Liu et al.'s rotation of the self-dual hole [1]: an Azreg-Aïnou Newman–Janis construction, with a₀ = 0. Its null geodesics do not depend on the free conformal function H that [1] leaves open and the comment [3] fixes. On it, the prograde equatorial light ring gives the eikonal 220 tone ω ≈ 2Ω_c − iλ/2. To first order in P, the fractional shifts are d ln f/dP = d ln Ω_c/dP and d ln τ/dP = −d ln λ/dP:

   | a/M | fixed Kepler mass and J/M_K²: d ln f/dP | d ln τ/dP | fixed ADM mass and a/M_ADM: d ln f/dP | d ln τ/dP |
   |---|---|---|---|---|
   | 0 | −1.3333 (−4/3) | +1.7778 (16/9) | +2.6667 (8/3) | −2.2222 (−20/9) |
   | 0.3 | −1.7136 | +1.7898 | +3.1644 | −2.0773 |
   | 0.5 | −2.1026 | +1.6828 | +3.7170 | −1.7295 |
   | 0.6 | −2.3803 | +1.5225 | +4.1353 | −1.3334 |
   | 0.68 | −2.6766 | +1.2668 | +4.6009 | −0.7569 |
   | 0.7 | −2.7662 | +1.1715 | +4.7452 | −0.5491 |
   | 0.75 | −3.0299 | +0.8404 | +5.1782 | +0.1571 |

   Spin makes the frequency slope 2.0 times larger at a/M = 0.68 (Kepler convention) and drives the damping slope towards zero.
2. **Against the data (computed, with the Cassini bound of `self-dual-tensor-220-cassini`).** P is mass-independent in this model. With that file's 2σ Cassini edge, P < 1.675 × 10⁻⁵, the a/M = 0.68 shift is at most |δf/f| < 4.5 × 10⁻⁵ and |δτ/τ| < 2.1 × 10⁻⁵ in the Kepler convention (7.7 × 10⁻⁵ and 1.3 × 10⁻⁵ in the ADM one). That is 450 (260) times below the ±0.02 half-width of GW250114's 220 frequency in `constraints/kerr-ringdown.md`. The estimate is eikonal, and the next point gives its likely error.
3. **Eikonal error (argued, from computed cases).** At a = 0 the exact axial ℓ = 2 coefficient on this metric is 2.626 (fixed ADM mass; `self-dual-tensor-220-cassini`), against 8/3 here: 1.5% apart. With spin no exact gravitational number exists. For the scalar 220 on the rotating Hayward and Bonanno–Reuter metrics, `scalar-220-direct` found that the light ring overstates the frequency shift by 22–24% at a/M = 0.68. A factor of 1.3 either way leaves the cap more than 340 times below the data in the Kepler convention (200 times in the ADM one).
4. **The other rotating self-dual spectrum is not on this hole (computed from its printed formulas).** Wang, Liu & Xu [2] give ρ² = K + a²cos²θ, Δ = F r² + a² and K = r²√(F/G), with no overall factor H/ρ². At a = 0 that metric has areal radius² K = r⁴/(r + r_*)², g_tt = −(r − 2m)(r − 2mP²)/r² and Kepler mass m(1 + P²). It is √(F/G) times the self-dual metric, so it is not the self-dual metric, whose Kepler mass is m(1 − P)². [2]'s printed g_tt, −(1 − 2mr/ρ²), would also need K − F r² = 2mr, but K − F r² = 2mr²(r(1 + P²) − 2mP²)/(r + r_*)². With r₊ = 2M as printed, its ADM formula gives M(1 + P)², not M. So [2]'s statement that the static solution is recovered at a = 0 fails for its own formulas. Its scalar table also gives no parameter values. [2] says P lowers the frequency. On [1]'s geometry the light-ring frequency falls with P only at fixed Kepler mass. It rises at fixed ADM mass, and also at fixed r₊ = 2m, [2]'s parameterisation: d ln Ω_c/dP = +2/3, +1.11, +1.51 and +3.15 at a = 0, 0.5, 0.68 and 0.9.

## Derived in the sources
- [1, Sec. II, TeX l.105–224]: the seed f, g, h with r₊ = 2M/(1 + P)², r₋ = 2MP²/(1 + P)², r_* = 2MP/(1 + P)², "with $M$ denoting the ADM mass of the solution". The rotating metric (Eq. B/mmm) is (H/ρ²) times a Carter-form metric with ρ² = k + a²cos²θ, Δ = gh + a², k = √(g/f) h = (r⁴ + a₀²)/(r + r_*)². [1] states: "It is easy to verify that when $a=0$ we recover the non-rotating LQBH solution."
- [1, Sec. IV, TeX l.336–398]: Hamilton–Jacobi separation with R(r) = [X E − aL]² − Δ[𝒦 + (L − aE)²], X = k + a². This is the R used here. The footnote on that equation records an erratum. The printed equations of motion for t and φ (Eq. YYY and the next one) still have r² + a² (and R² + a² in the φ equation) where X belongs (a residual slip; it does not affect R).
- [1, Sec. VI, TeX l.566–583]: the eikonal relation ω = Ω_c l − i(n + ½)|λ| (Cardoso et al.), and the caution that it "is not accurate for small $l$". [1] gives shadows with spin, but no eikonal frequencies with spin. Its Table I (scalar, a = 0) rises with P at fixed ADM mass: 0.4836 → 0.6153 at P = 0.1 for ℓ = 2.
- [2, Sec. 2, TeX l.148–185]: the rotating metric with "-\left(1 - \frac{2m r}{\rho^2}\right) dt^2", ρ², Δ, Σ and K as quoted in Claim 4, and the statement "in the non-rotating limit $a \to 0$, the static LQBH solution is obtained". [2, Sec. 3]: "we adopt the slow-rotation approximation $a\omega \ll 1$", spherical harmonics, and an M(r) that it does not define. [2, Sec. 4]: "increasing the polymeric parameter $P$ generally reduces the oscillation frequency", with a sixth-order WKB table (ℓ = 2, n = 0: 0.522060 − 0.033811i) that gives no P, a or a₀.

## Computed here
- **Asymptotics of [1]'s metric (sympy, a₀ = 0).** g_tt → 1 − 2m(1 − P)²/r, g_tφ → 2am(1 + P²) sin²θ/r, and −1/g_rr → 1 − 2m(1 + P)²/r. So M_ADM = m(1 + P)², M_K = m(1 − P)² and J = am(1 + P²). The "Kepler" columns hold M_K = 1 and J/M_K² = a/M fixed, the quantities an inspiral fit to Kerr measures (judgment). The "ADM" columns hold M_ADM = 1 and the construction's a fixed, as [1] does.
- **Conformal independence.** H/ρ² multiplies the whole metric, so null curves and dr/dt, dφ/dt along them are those of the Carter form. Computing Ω_c and λ from the full metric components, with the factor and without it, gives the same values to 12 digits (P = 0.05, a = 0 and 0.68). So the result holds for any H, including [3]'s, and also for [2]'s ρ², Δ, Σ read as a Carter form.
- **Light ring.** R = (X − ab)² − Δ(b − a)² = 0 = R′ gives r_c and b = L/E. Then Ω_c = [(b − a) + a(X − ab)/Δ]/[a(b − a) + X(X − ab)/Δ] and λ = √(R″/2)/|T|, with T the denominator of Ω_c. Checks: at P = 0 these reproduce Kerr's r_c = 2[1 + cos(⅔ arccos(−a))] and Ω_c = 1/(r_c^{3/2} + a) to 12 digits. At a = 0, λ = 1/√27. A second code, from the inverse metric, gives the same λ. The slopes come from central differences at P = ±10⁻⁶ (40 digits). The P = 10⁻³ values match the linear term to 0.2% or better.
- **a = 0 rationals.** 8/3 and −20/9 (ADM), −4/3 and +16/9 (Kepler) to 8 digits. The Kepler values are the ADM values minus 4, since ωM_K = ωM_ADM(1 − 4P). 8/3 is the exact light-ring coefficient in `self-dual-tensor-220-cassini`.
- **Caps.** 2.6766 × 1.675 × 10⁻⁵ = 4.48 × 10⁻⁵; 1.2668 × 1.675 × 10⁻⁵ = 2.12 × 10⁻⁵; 4.6009 × 1.675 × 10⁻⁵ = 7.71 × 10⁻⁵. Then 0.02/4.48 × 10⁻⁵ = 446 and 0.02/7.71 × 10⁻⁵ = 259.
- **[2]'s metric at a = 0.** Its Carter form gives g_tt = −F r²/K = −(r − 2m)(r − 2mP²)/r². Asymptotically that is 1 − 2m(1 + P²)/r, while the areal radius √K = r²/(r + r_*). The other expressions are sympy simplifications of the printed formulas.

```check
import math
def orbit(m, P, a):
    s = 2*m*P; p = 2*m; q = 2*m*P*P
    def parts(r):
        u = r*r/(r+s)**2; u1 = 2*r*s/(r+s)**3; u2 = 2*s*(s-2*r)/(r+s)**4
        X = r*r*u + a*a; X1 = 2*r*u + r*r*u1; X2 = 2*u + 4*r*u1 + r*r*u2
        w = (r-p)*(r-q); w1 = 2*r-p-q
        D = w*u + a*a; D1 = w1*u + w*u1; D2 = 2*u + 2*w1*u1 + w*u2
        return X, X1, X2, D, D1, D2
    M0 = m*(1+P)**2; chi = a/M0
    r = 2*M0*(1+math.cos(2.0/3*math.acos(-chi)))
    X, X1, X2, D, D1, D2 = parts(r); sD = math.sqrt(D)
    b = (X + sD*a)/(a + sD)
    for _ in range(60):
        X, X1, X2, D, D1, D2 = parts(r)
        R = (X-a*b)**2 - D*(b-a)**2
        R1 = 2*(X-a*b)*X1 - D1*(b-a)**2
        R2 = 2*X1*X1 + 2*(X-a*b)*X2 - D2*(b-a)**2
        Jrb = -2*a*(X-a*b) - 2*D*(b-a)
        J1b = -2*a*X1 - 2*D1*(b-a)
        det = R1*J1b - Jrb*R2
        dr = (R*J1b - Jrb*R1)/det; db = (R1*R1 - R*R2)/det
        r -= dr; b -= db
        if abs(dr) + abs(db) < 1e-15: break
    X, X1, X2, D, D1, D2 = parts(r)
    T = a*(b-a) + X*(X-a*b)/D
    Om = ((b-a) + a*(X-a*b)/D)/T
    R2 = 2*X1*X1 + 2*(X-a*b)*X2 - D2*(b-a)**2
    return r, Om, math.sqrt(R2/2)/abs(T)
def conv(P, chi, kind):
    if kind == 'ADM':
        m = 1/(1+P)**2; a = chi
    else:
        m = 1/(1-P)**2; a = chi/(m*(1+P*P))
    return orbit(m, P, a)
def slopes(chi, kind, h=1e-5):
    _, Op, Lp = conv(h, chi, kind); _, Om, Lm = conv(-h, chi, kind)
    return (math.log(Op)-math.log(Om))/(2*h), (math.log(Lp)-math.log(Lm))/(2*h)
# Kerr limit
for chi in (0.0, 0.5, 0.68):
    r, Om, lam = orbit(1.0, 0.0, chi)
    rk = 2*(1+math.cos(2.0/3*math.acos(-chi)))
    near(r, rk, rel=1e-10); near(Om, 1/(rk**1.5+chi), rel=1e-10)
near(orbit(1.0, 0.0, 0.0)[2], 1/math.sqrt(27), rel=1e-10)
near(orbit(1.0, 0.0, 0.68)[2], 0.175681080032, rel=1e-8)
# a = 0 rationals
sO, sL = slopes(0.0, 'ADM'); near(sO, 8/3, rel=1e-6); near(sL, 20/9, rel=1e-6)
sO, sL = slopes(0.0, 'Kep'); near(sO, -4/3, rel=1e-6); near(sL, -16/9, rel=1e-6)
# table rows
table = {('Kep',0.5):(-2.1026,1.6828), ('Kep',0.68):(-2.6766,1.2668), ('Kep',0.75):(-3.0299,0.8404),
         ('ADM',0.5):(3.7170,-1.7295), ('ADM',0.68):(4.6009,-0.7569), ('ADM',0.75):(5.1782,0.1571)}
for (kind, chi), (df, dtau) in table.items():
    sO, sL = slopes(chi, kind)
    near(sO, df, rel=2e-4); near(-sL, dtau, rel=2e-4)
# r+ = 2m fixed (Wang-Liu-Xu parameterisation): frequency rises with P
for chi, val in ((0.0, 2/3), (0.68, 1.5084)):
    Op = orbit(1.0, 1e-5, chi)[1]; Om = orbit(1.0, -1e-5, chi)[1]
    near((math.log(Op)-math.log(Om))/2e-5, val, rel=2e-4)
# caps and ratios
Pc = 1.675e-5
near(2.6766*Pc, 4.48e-5, rel=2e-3); near(1.2668*Pc, 2.12e-5, rel=2e-3); near(4.6009*Pc, 7.71e-5, rel=2e-3)
near(0.02/(2.6766*Pc), 446, rel=3e-3); near(0.02/(4.6009*Pc), 259, rel=3e-3)
assert 0.02/(1.3*4.6009*Pc) > 199 and 0.02/(1.3*2.6766*Pc) > 340
# masses of the rotating metric at large r (coefficients of 1/r), P = 0.01, m = 1
P = 0.01; m = 1.0
near(m*(1+P)**2 - m*(1-P)**2, 4*m*P, rel=1e-12)
# [2]'s Carter form at a = 0: K - F r^2 at r = 10, m = 1, P = 0.1 vs 2 m r
r = 10.0; P = 0.1; s = 2*m*P
K = r**4/(r+s)**2; Fr2 = (r-2*m)*(r-2*m*P*P)*r*r/(r+s)**2
near(K - Fr2, 2*m*r*r*(r*(1+P*P) - 2*m*P*P)/(r+s)**2, rel=1e-12)
assert abs((K - Fr2) - 2*m*r) > 1e-2
```

## What it assumes
- [1]'s rotating metric (Azreg-Aïnou's Newman–Janis method) as the spinning self-dual hole. It is a construction, not a solution derived from loop quantum gravity: [1] and the survey cell call a consistent rotating model still lacking. a₀ = 0, since a₀ is Planckian.
- The masses and J in "Computed here" take [1]'s free function H to go as r² + O(1) at large r, as its a = 0 limit does; [3]'s H was not checked for this. The light-ring values in units of m do not depend on H. (Coordinator note on review: section numbers of [1] corrected from III and V to IV and VI, by the TeX's \section order.)
- The eikonal relation for ℓ = m = 2, n = 0, with the prograde equatorial orbit. Its error at spin is estimated from other metrics (Claim 3), not computed for this one. The gravitational perturbation equations of this metric are unknown, so whether gravitons follow its null geodesics is assumed, as [1] cautions.
- Which mass and spin to hold fixed: the Kepler columns are the comparison an inspiral-based test makes (judgment). The ADM columns follow [1].
- Cassini's bound carries over to the remnant because P is mass-independent and the a = 0 limit of [1]'s metric is the self-dual metric. That is not so for [2]'s metric.

## What it leaves open
- The actual gravitational 220 tone with spin: it needs perturbation equations for a matter-sourced metric. Next to it, the scalar 220 on [1]'s metric with [3]'s H, solved directly (not by slow-rotation WKB), would calibrate the eikonal factor for this metric.
- Whether 2310.00253's rotating loop quantum gravity hole (abstract only) is this one: its abstract speaks of a "regularization parameter", not P.
- [2]'s table parameters, and whether its numbers follow from any consistent metric.

## Sources
1. Liu, Zhu, Wu, Jusufi, Jamil, Azreg-Aïnou & Wang 2020, "Shadow and quasinormal modes of a rotating loop quantum black hole", Phys. Rev. D 101, 084001; erratum Phys. Rev. D 103, 089902 (2021); arXiv:2003.00477 (v2 TeX, which includes the erratum's corrections). **Opened** (TeX: Secs. II, IV, VI, Table I).
2. Wang, Liu & Xu 2026, "Quasinormal Modes of Self-Dual Loop Quantum Gravity Corrected Kerr Black Holes", arXiv:2607.15324. **Opened** (TeX: Secs. 2–4, Table tab:lqg_qnm).
3. "Semi-classical rotating black hole in loop quantum gravity", arXiv:2302.14183, a comment on [1] that fixes its function H. **Abstract only.**
4. "Scalar fields around a rotating loop quantum gravity black hole: waveform, quasi-normal modes and superradiance", arXiv:2310.00253. **Abstract only.**
5. `problems/rotating-ringdown/partial/self-dual-tensor-220-cassini.md` (Cassini edge P < 1.675 × 10⁻⁵; a = 0 axial coefficient 2.626; light ring 8P/3), `problems/rotating-ringdown/partial/scalar-220-direct.md` (light-ring overstatement 22–24% at a/M = 0.68), `constraints/kerr-ringdown.md` (GW250114 220: δf = 0.02 ± 0.02). **Opened.**

## Notes for the reviewer
- Repo commit read: 20a931d (main, pulled at the start of this run).
- Check block: run with my own `near` helper (pure math, under 1 s). A perturbed target makes it fail, as it should. The project checker (`scripts/run_checks.py`, `check_quotes.py`, `check_format.py`) was NOT run.
- Quotations: each one string-searched with my own script in the saved TeX (2003.00477 v2 LoopBH.tex; 2607.15324 main.tex) and in the 2310.00253 abstract page. All were found.
- Independent checks: Ω_c and λ were computed twice, from the Carter radial function R and from the full inverse metric with and without the factor H/ρ². They agree to 12 digits. The Kerr limit is exact. The check block re-solves everything in float64 with analytic derivatives.
- Web searches (2, standard): (1) rotating self-dual LQG hole, shadow and eikonal QNMs: found 2003.00477 and 2607.15324, plus 2204.03259 and 1509.04306 (static, not opened). (2) Criticism of 2003.00477: an erratum, PRD 103, 089902 (2021). v2 of the TeX carries the corrections in red; the published erratum text was not seen. Also a comment, 2302.14183 (abstract read): it supplies the unknown function H, which this result does not depend on. No other criticism was found.
- Downloads: arXiv e-print TeX of 2003.00477 and of 2607.15324; abstract pages of 2310.00253 and 2302.14183.
