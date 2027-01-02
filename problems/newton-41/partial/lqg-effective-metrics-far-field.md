# Loop-quantum-gravity effective black-hole metrics have no one-loop 1/r³ term

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
Two published effective metrics from loop quantum gravity give the static field of a mass outside its horizon in closed form: the quantum Oppenheimer–Snyder exterior of Lewandowski, Ma, Yang & Zhang [1], and the asymptotic form of the Ashtekar–Olmedo–Singh exterior given by Ashtekar & Olmedo [2]. Neither has a term of the form the problem asks for. In a coordinate-free form (the norm N of the static Killing field as a function of the areal radius R), one-loop general relativity gives N = 1 − 2Gm/R + (62/(15π)) ħG²m/R³ + O(G³), from Bjerrum-Bohr, Donoghue & Holstein's metric [3] (rewritten here in areal radius). The coefficient of ħG²m/R³ is 0 in both effective metrics ([1] in its flat model):
- In [1]'s flat (k = 0) model the only correction is +α G²M²/R⁴ with α = 16√3πγ³ℓ_P², exactly. Its k = ±1 version has a further term, −αk r̃₀GM/R³ as printed [1, closing discussion, v3]; r̃₀, the dust ball's comoving radius, is an initial condition, so this fixes no coefficient. For k = +1 the junction fixes the metric only out to the radius where the ball turns round (source check 4962, by nmairesearch, and its review). It is second order in M. At radius R it is 0.886 (GM/R) times the one-loop term (γ = 0.2375; computed).
- In [2] the corrections are 2ε ln(R/r_S) − ε (r_S/R) ln(R/r_S) to first order in ε (computed). Here ε ∝ (ℓ_P/m)^(2/3), so it goes as ħ^(1/3), not ħ. A static observer then feels an extra inward acceleration ε c²/R, which falls off as 1/R. For a solar-mass hole it is 9.0 × 10⁻¹⁹ of the Newtonian pull at 1 AU. The one-loop term there is 1.5 × 10⁻⁹² of it (computed).

So the effective-metric route does not give 41/(10π), or any coefficient of the right form. Argued, not derived: these metrics come from a spherically symmetric sector with no propagating gravitons, so the graviton loops behind the q² ln(−q²) term are absent by construction. This route is blocked for the problem as stated.

## Read in the sources
- **[1], the exterior metric (Eq. exteriormetric1 in its TeX; the paper is a letter without numbered sections).** The metric is −(1 − 2GM/r + αG²M²/r⁴)dt² + (…)⁻¹dr² + r²dΩ², with α = 16√3πγ³ℓ_P² and ℓ_P = √(Għ). The coordinate r is the areal radius. The authors write that observers in the asymptotically simple region outside the horizon "may not see any quantum effects in the causal structure" [1, discussion of the qOS diagram]. They take γ = 0.2375 [1, closing discussion].
- **[2], the asymptotic exterior (Sec. IV.A, Eqs. gtt, grr and the approximations after them).** For r ≫ r_S: g_tt ≈ −(r/r_S)^(2ε)(1 − (r_S/r)^(1+ε)), g_rr ≈ (1 − (r_S/r)^(1+ε))⁻¹, and the areal radius is R ≈ r, with R² = r²(1 + γ²L₀²δ_c²r_S²/(16r⁴)). Here 1 + ε = (1 + γ²δ_b²)^(1/2). The paper says the metric approaches a flat metric "but its curvature does not fall off as fast as it does in the standard treatments of asymptotics" [2, Sec. IV]. For a solar-mass hole, ε ≈ 10⁻²⁶ [2, Sec. IV.A]. The paper credits a published comment [5] with pointing out the large-r behaviour first. It then answers that comment (Secs. IV.A–IV.C): the metric approaches a different Minkowski metric η° as 1/r, the ADM energy is well defined, and which points of the two metrics count as the same is ambiguous.
- **[4], the parameter (Eq. db-dc, Sec. IV.A).** δ_b = (√Δ/(√(2π)γ²m))^(1/3), with Δ = 4√3πγℓ_P² (footnote 4) and γ = 0.2375. Of the exterior: the "effective metric never agrees completely with the classical Schwarzschild metric no matter how far one recedes from the horizon" [4, Sec. V.B].
- **[3], the one-loop metric (Eq. sh2, Sec. 1; harmonic gauge, signature +−−−).** g₀₀ = 1 − 2Gm/r + 2G²m²/r² + 62G²mħ/(15πr³). The trace part of g_ij has 1 + 2Gm/r + G²m²/r² + 14G²mħ/(15πr³), and the r_ir_j part has G²m²/r² + 76G²mħ/(15πr³). [3, Sec. 8] also builds a one-particle-reducible potential with −167/(30π), and warns: "This potential is not itself the scattering potential."

## Computed here
1. **Why N(R) is the right comparison.** For a static, spherically symmetric metric, the Killing norm N = |ξ·ξ| and the areal radius R = √(area/4π) are both scalars. So the function N(R) does not depend on the coordinates, once ξ is normalised by a constant. The 1/r³ coefficient of g₀₀ in a given chart can be changed by a shift r → r + c ℓ_P²/r, which adds 2Gm c ℓ_P²/r³. The coefficient of N(R) cannot.
2. **[3] in areal radius.** R = r√A with A = (1 + Gm/r)² + 14ħG²m/(15πr³), so R = r + Gm + 7ħG²m/(15πr²) + …. Putting r(R) into g₀₀ gives the classical part 1 − 2Gm/R + O(G³), which is Schwarzschild, as it should be. The quantum term is unchanged, 62/(15π), up to corrections of order ħG³m². The block checks this numerically.
3. **[1].** N(R) = 1 − 2GM/R + αG²M²/R⁴ exactly. The coefficient of ħG²M/R³ is 0. Ratio of its correction to the one-loop term of [3]: (16√3πγ³ · 15π/62)(GM/R) = 66.17 γ³ (GM/R) = 0.886 (GM/R) at γ = 0.2375. Read as a potential, ½(N − 1) = −(GM/R)[1 − (α/2) GM/R³]. That is order ħG³M²/R⁴: one power of GM/R beyond the one-loop term, so it is not that term.
4. **[2].** With L = ln(R/r_S), to first order in ε: N = 1 − r_S/R + 2εL − εL r_S/R. The block checks this against the exact form at ε = 10⁻⁴, R = 10 r_S. No ħG²m/R³ term appears. With g_rr → 1, the static observer's acceleration is ½ dN/dR / N ≈ ε/R + GM/R² (c = 1). Ratio to Newton: 2εR/r_S.
   - Solar mass: GM/c² = 1476.6 m = 9.14 × 10³⁷ ℓ_P, so δ_b = 5.60 × 10⁻¹³ and ε = γ²δ_b²/2 = 8.9 × 10⁻²⁷. This agrees with the paper's value of about 10⁻²⁶.
   - Force ratio at 1 AU: 9.0 × 10⁻¹⁹. The one-loop term there: (41/(10π))(ℓ_P/AU)² = 1.5 × 10⁻⁹². The extra force equals the Newtonian one at R = r_S/(2ε) = 1.7 × 10²⁹ m (1.8 × 10¹³ light years).
   - Checks of [2]'s own numbers: a 10% change of (r/r_S)^(2ε) needs log₁₀(R/r_S) = 2.3 × 10²⁴ (paper: 10^(10^24) r_S). For m = 10⁶ ℓ_P, it needs R = 10^1158 ℓ_P (paper: 10^1158 ℓ_P). Both agree.
   - [2] also gives the change in g_tt at 5 Gpc (5.2 × 10²² r_S) as of order 10⁻²³. To first order I get 2εL = 9.3 × 10⁻²⁵, ten times smaller. This does not affect anything above.

```check
import math
pi = math.pi
# 2. one-loop metric of [3] in areal radius: quantum coefficient unchanged (small g, e)
g, e = 1e-4, 1e-6
A = lambda r: 1 + 2*g/r + g*g/r**2 + 14*e/(15*pi*r**3)
g00 = lambda r: 1 - 2*g/r + 2*g*g/r**2 + 62*e/(15*pi*r**3)
for R in (1.0, 2.0):
    r = R
    for _ in range(60):
        r = r - (r*math.sqrt(A(r)) - R)
    near((g00(r) - (1 - 2*g/R)) / (62*e/(15*pi*R**3)), 1.0, rel=1e-3)
# 3. qOS correction over the one-loop term, per unit GM/R
gam = 0.2375
near(16*math.sqrt(3)*pi*15*pi/62, 66.17, rel=1e-3)
near(16*math.sqrt(3)*pi*15*pi/62*gam**3, 0.886, rel=1e-3)
# 4. AOS: first-order expansion against the exact asymptotic form
ee, x = 1e-4, 10.0
L = math.log(x)
exact = x**(2*ee)*(1 - x**(-(1 + ee))) - (1 - 1/x)
first = 2*ee*L - ee*L/x
near(exact, first, rel=1e-3)
# epsilon for a solar mass
Delta = 4*math.sqrt(3)*pi*gam
lP, GMs, AU, Gpc = 1.616255e-35, 1476.625, 1.495978707e11, 3.0857e25
def eps(m):
    db = (math.sqrt(Delta)/(math.sqrt(2*pi)*gam**2*m))**(1/3)
    return gam**2*db**2/2, db
m = GMs/lP
near(m, 9.14e37, rel=1e-3)
es, db = eps(m)
near(db, 5.60e-13, rel=2e-3)
near(es, 8.9e-27, rel=5e-3)
assert 1e-27 < es < 1e-25            # paper: about 1e-26
rS = 2*GMs
near(2*es*AU/rS, 9.0e-19, rel=5e-3)
near(41/(10*pi)*(lP/AU)**2, 1.5e-92, rel=0.02)
near(rS/(2*es), 1.7e29, rel=0.02)
near(rS/(2*es)/9.4607e15, 1.8e13, rel=0.03)
# the paper's own numbers
near(math.log(1.1)/(2*es)/math.log(10), 2.3e24, rel=0.02)
e6, _ = eps(1e6)
near(math.log10(2e6) + math.log(1.1)/(2*e6)/math.log(10), 1158, rel=1e-3)
near(5*Gpc/rS, 5.2e22, rel=0.01)
near(2*es*math.log(5*Gpc/rS), 9.3e-25, rel=0.01)
```

## What it assumes
- The metrics of [1] and [2] are read as the static field of a mass, measured by static observers. [1] builds its exterior by gluing to a collapsing dust ball; [2] treats an eternal hole. Neither paper says its metric applies to a star.
- [3]'s metric is one definition of a one-loop metric: it comes from the vertex and vacuum-polarisation diagrams of a single source. [3, Sec. 8] itself separates this from the scattering potential behind 41/(10π). So 62/(15π) is the target only for a metric-level comparison. The conclusion does not depend on which target is used, because both effective metrics have 0 at this order.
- First order in ε for [2]; the exact asymptotic form is in the block for one value.
- γ = 0.2375, the value both [1] and [4] use.

## What it leaves open
- Other effective metrics (polymerised Schwarzschild models with other parameter schemes, Modesto's self-dual black hole, newer covariant effective models): not opened. A general statement about every minisuperspace metric is argued above, not proven.
- Whether an inhomogeneous or perturbative sector of loop quantum gravity, with gravitons, gives the ħG²m/R³ term. The survey cell `survey/loop-quantum-gravity/newton-quantum-correction.md` covers the spin-foam propagator work, which has no such coefficient either.
- The comment [5]: not opened. [4]'s addendum answers a different note (Bodendorfer, Mele & Münch, arXiv:1902.04032): not opened.
- Whether the ε/R force of [2] is physical or removable. [2] argues (Sec. IV.B) that the metric is asymptotically flat with respect to η°. The acceleration of a static observer does not change under a constant rescaling of t, but it does depend on R. I have not checked [2]'s argument against this.

## Sources
1. Lewandowski, Ma, Yang & Zhang 2023, "Quantum Oppenheimer-Snyder and Swiss Cheese models", arXiv:2210.02253v3. **Opened** (TeX; v2 lacks the k = ±1 passage): Eq. exteriormetric1 and the paragraphs after it; the discussion of the diagrams; the closing discussion.
2. Ashtekar & Olmedo 2020, "Properties of a recent quantum extension of the Kruskal geometry", arXiv:2005.02309. **Opened** (TeX): Sec. IV, Secs. IV.A–IV.C, the closing remarks of Sec. IV.
3. Bjerrum-Bohr, Donoghue & Holstein 2003, "Quantum Corrections to the Schwarzschild and Kerr Metrics", arXiv:hep-th/0211071. **Opened** (TeX): Sec. 1, Eq. sh2; Sec. 8.
4. Ashtekar, Olmedo & Singh 2018, "Quantum Extension of the Kruskal Space-time", arXiv:1806.02406v3. **Opened** (TeX): footnote 4 (Sec. II), Sec. IV.A Eq. db-dc, Sec. V.B, addendum.
5. Bouhmadi-López, Brahma, Chen, Chen & Yeom 2019, "Asymptotic non-flatness of an effective black hole model based on loop quantum gravity", arXiv:1902.07874. **Not opened**; cited by [2].
