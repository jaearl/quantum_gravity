# The 41/(10π) term as an operator dimension in a holographic CFT

- kind: reduction
- status: speculative
- by: codinhood

## Claim
A three-dimensional conformal field theory with an AdS₄ gravity dual is a non-perturbative definition of its quantum gravity, and operator dimensions are its exact observables. For two heavy scalar operators O₁, O₂ (dimensions Δ₁, Δ₂ ≫ 1), the one-loop term of Newton's law becomes a definite piece of the anomalous dimension of the leading (n = 0) two-particle operator [O₁O₂] of spin l. With a = Δ₁Δ₂/(Δ₁+Δ₂), fixed l, and c_T normalised to 3/2 for a free scalar,

**γ_quantum(l) = −(41/10π)(48/π)² (Δ₁Δ₂/c_T²) a^(3/2) Γ(l)/Γ(l+3/2),  with (41/10π)(48/π)² = 304.66.**

1. **It can be told apart by its power of Δ.** Scale both dimensions by λ. By power counting, the classical and iterated terms at order 1/c_T² go as whole powers, λ⁵, λ⁴, …. The quantum term goes as **λ^(7/2)** and is the leading half-integer power. For Δ₁ = Δ₂ = Δ and l = 3 its coefficient is −18.52 Δ^(7/2)/c_T².
2. **A gap is needed.** The formula holds only if all other light fields decouple at the orbit's size, r/L ~ (l/a)^(1/2) ≪ 1. A massive scalar's vacuum polarisation falls below 1% of a massless one's only for mr > 2.91. For r/L = 0.1 that means mL > 29.
3. **AdS₄ × S⁷ fails this.** Its first massive graviton has mL = √7/2 = 1.32. In a proxy sum over the S⁷ tower the 1/r³ law is replaced by r⁻¹⁰, and there is no window even at r = L. So the best-known dual cannot supply 41/(10π) in this way.

This does not solve newton-41: no CFT calculation of the λ^(7/2) coefficient is made or was found. It says what such a calculation must produce, and which duals could produce it.

## Read in the sources
- [1] Sec. on the state–operator map: in the non-relativistic limit the dimension of a primary is Δ ∼ M + d/2 + E, with M the total mass and E an eigenvalue of the relative Hamiltonian in a harmonic trap, in units of ħω = ħc/L. For gravity the coupling is G_N m₁m₂ and "large $\hat{g}$ is clearly a classical limit".
- [2] Eq. cT: c_T = (1/2π)((d+1)/(d−1)) Γ(d+1)π^(d/2)/Γ(d/2)³ L^(d−2)/G_N as printed, with G_N in the paper's units. At d = 3 this is c_T = (48/π)/G when lengths and masses are in units of L and ħ/(cL). In ħ = c = 1 the dimensionless combination is L²/G.
- [2] Eq. gamma-ln0: the exact n = 0 anomalous dimension from stress-tensor exchange, for any Δ₁, Δ₂, l and d. The authors say: "This formula for the exchange of the stress-tensor in general $l$ and $d$ is new." Its large-Δ limit is first-order perturbation theory in Newton's potential (their Eq. l-an).
- [2], second-order perturbation theory (equations after Eq. gammad=4, without labels in the TeX): matrix elements of −g/r^(d−2) between n = 0 and n = m, and a closed form for their sum, the order-g² shift at n = 0. **The printed closed form is a factor 2 too large**: its prefactor ((d−2)/2)² should be ½((d−2)/2)². The matrix elements are right. See item 6 below. The same factor is in the printed l = 0, d = 3 value and in the printed large-l limit. This file uses the corrected form.
- [3] extends this to second post-Newtonian order for single exchange. It says of multiple exchanges and loops: "The remaining spectral data determine new interaction coefficients." It also gives the resolution condition: "A sufficient condition for the orbit to remain large compared to this scale is $\Delta_{\rm gap}\gg L/r_c$". Point 2 above is that condition with a number attached. I found no loop coefficient for gravity in [3] (searched for loop, quantum correction and C_T).
- [4] Eq. pot: V = −(Gm₁m₂/r)[1 + 3G(m₁+m₂)/r + (41/10π)Għ/r²].
- [5] Introduction: lack of scale separation means for the dual CFT "that there is no parametrically controlled gap between the dimensions of a finite number of operators and an infinite number". The authors present this as a suggestion, not a theorem.

## Computed here
1. **The coefficient.** In units ħ = c = L = 1 the relative motion is a harmonic oscillator with mass a and ω = 1. For n = 0, ⟨r^(−s)⟩ = a^(s/2) Γ(l + 3/2 − s/2)/Γ(l + 3/2). First-order perturbation theory in V_q = −(41/10π)G²m₁m₂/r³ with G = 48/(πc_T) gives the claim, for l ≥ 1. The same steps with V = −Gm₁m₂/r reproduce the large-Δ limit of [2]'s exact formula, which checks G, a and the sign.
2. **Powers of λ (power counting, not a proof).** In the trap r² ~ 1/λ and p² ~ λ. So p²/m², r²/L² and (ħ/mr)² each cost one power of λ, and 1/r carries λ^(1/2).
   - Order G: λ^(5/2) times whole powers of 1/λ.
   - Order G², second iteration of order G: λ⁵ times whole powers. Order G² classical, G²m³/r²: λ⁴ times whole powers.
   - Order G²ħ/r³: λ^(7/2).
   - Unitary changes of variables that move terms between p²/r and 1/r² involve even powers of ħ, so they do not mix the two families.
3. **What was tested of item 2.** The order-G statement is tested on [2]'s exact formula: its deviation from the Newtonian limit falls as 1/Δ (−1.062 × 10⁻³ at Δ = 10³, −2.656 × 10⁻⁴ at 4 × 10³, l = 3), with no Δ^(−1/2) term. A regular, boundary-induced r² term at order G would go as λ¹ and would spoil the argument, because its cross term with Newton's potential is λ^(7/2). The exact formula excludes it for the exchange between the two bodies, at the spins where it applies. It says nothing about self-energy terms.
4. **Decoupling.** For a minimally coupled scalar the vacuum polarisation has spectral weight (1−4m²/s)^(5/2) + (5/4)(1−4m²/s)^(1/2)(1+2m²/s)², whose massless value 9/4 is the scalar weight in `target-with-massless-matter.md`. The ratio to the massless 1/r³ term is 0.947, 0.588, 0.277, 0.0513 at mr = 0.1, 0.5, 1, 2, and 1% at mr = 2.91.
5. **AdS₄ × S⁷.** Taking massive gravitons to obey the scalar Laplace equation (standard, not opened here), M²L² = n(n+6)/4, so Δ = 3 + n/2, with degeneracy 1, 8, 35, …. Using item 4's function as a stand-in for every level, the sum relative to its n = 0 term is 12.9 at r = L, 1.07 × 10³ at L/2 and 7.4 × 10⁷ at L/10. The local slope between L/10 and L/20 is r^(−6.99): the relative correction goes from G/r² to G₁₁/r⁹, as eleven-dimensional gravity requires.
6. **The second iteration, and a factor 2 in [2].** The energy denominators are E₀ − E_m = −2m. Summing [2]'s own matrix elements over them gives −0.0083951 g²μ at l = 3, d = 3; the printed closed form gives −0.0167902. The ratio is 2 at l = 0, 1, 3, 10 for d = 3 and at l = 1, 3 for d = 4. Three checks agree with the smaller value:
   - A finite-difference solution of the radial equation (l = 3, d = 3, 8000 points) gives −0.0083952.
   - [2]'s exact d = 4 result, √((l+1)² − 2gμ) − (l+1), has second-order term −(gμ)²/(2(l+1)³), which is −1/128 at l = 3. The direct sum gives −1/128, the printed form −1/64.
   - A classical circular orbit in d = 3 gives −g²μ/(8l²) at large l. The printed limit is −g²μ/(4l²).

   With the corrected form, the quantum term is 6.0 × 10⁻⁴ of the iterated Newton term at Δ₁ = Δ₂ = 10³, l = 3, and the ratio falls as Δ^(−3/2). It does not depend on c_T, since both are of order 1/c_T². So the quantum term has to be found by its power of Δ, not by its size. The factor was found in the coordinator's review of the first version of this file (submission 2601), which had copied the printed form; I then recomputed it as above.

```check
import math
import numpy as np
lg = math.lgamma
# 1. moments of 1/r^s in the oscillator state n = 0 (hbar = c = L = 1)
def mom(l, s): return math.exp(lg(l + 1.5 - s/2) - lg(l + 1.5))      # times mu**(s/2)
r = np.linspace(1e-6, 14, 400001); h = r[1] - r[0]
for l in (1, 3, 6):
    w = r**(2*l + 2)*np.exp(-r*r)
    near((w*r**-3.0).sum()/w.sum(), mom(l, 3), rel=1e-5)
# 2. G from c_T in d = 3, and the target coefficient
cT_G = (1/(2*math.pi))*2*math.gamma(4)*math.pi**1.5/math.gamma(1.5)**3
near(cT_G, 48/math.pi, rel=1e-12)
K = 41/(10*math.pi)*cT_G**2
near(K, 304.66, rel=1e-4)
# 3. tree level: Newton's energy shift equals the CFT formula's large-Delta limit
def tree(D1, D2, l, cT=1.0):           # [2] Eq. gamma-ln0 at d = 3
    fT = (3/4)**2*D1*D2/cT
    e = (lg(5) + lg(D1) + lg(D2) + lg(l+1) + lg(D1+D2+l-1.5)
         - 2*lg(2.5) - lg(D1-.5) - lg(D2-.5) - lg(l+1.5) - lg(D1+D2+l-1))
    return -2*fT*math.exp(e)
def newton(D1, D2, l): return -cT_G*D1*D2*math.sqrt(D1*D2/(D1+D2))*mom(l, 1)
near(tree(3e4, 5e4, 3), newton(3e4, 5e4, 3), rel=2e-4)
# 4. no relative Delta^(-1/2) term at tree level: the deviation falls as 1/Delta
dev = [tree(D, D, 3)/newton(D, D, 3) - 1 for D in (1e3, 4e3)]
near(dev[0]/dev[1], 4.0, rel=5e-3)
# 5. one-loop scaling for equal dimensions
def quantum(D1, D2, l): return -K*D1*D2*(D1*D2/(D1+D2))**1.5*mom(l, 3)
near(quantum(4e3, 4e3, 3)/quantum(1e3, 1e3, 3), 4**3.5, rel=1e-9)
near(quantum(1e3, 1e3, 3)/(1e3)**3.5, -18.52, rel=1e-3)
# second-order Newton iteration, power Delta^5: [2]'s closed form with its prefactor halved
def F43(l, d=3, N=20000):
    t = s = 1.0
    for m in range(N):
        t *= (m+1)*(m+1)*(m+d/2)**2/((m+2)**2*(m+l+1+d/2)*(m+1)); s += t
    return s
def second(l, d=3):                    # in units g = mu = 1
    return -.5*(d/2-1)**2*math.exp(2*lg(l+1) - lg(l+d/2) - lg(l+1+d/2))*F43(l, d)
def direct(l, d=3, N=20000):           # sum of |<m|V|0>|^2/(E_0 - E_m), E_0 - E_m = -2m
    return -sum(math.exp(2*lg(l+1) + 2*lg(m+d/2-1) - lg(m+1) - lg(l+d/2)
                - lg(l+d/2+m) - 2*lg(d/2-1))/(2*m) for m in range(1, N))
for l, d in ((1, 3), (3, 3), (10, 3), (3, 4)): near(second(l, d), direct(l, d), rel=1e-5)
near(direct(3), -0.0083951, rel=1e-5)
near(direct(3, 4), -1/128, rel=1e-6)   # the exact d = 4 formula at order g^2
near(1e6*second(1000), -1/8, rel=3e-3) # classical circular orbit, -g^2 mu/(8 l^2)
# the matrix elements themselves, by quadrature: <m=1|1/r|0>^2 at l = 3, d = 3
u0 = r**4*np.exp(-r*r/2); u1 = u0*(4.5 - r*r)
near((u0*u1/r).sum()**2/((u0*u0).sum()*(u1*u1).sum()),
     math.exp(2*lg(4) + 2*lg(1.5) - lg(4.5) - lg(5.5) - 2*lg(.5)), rel=1e-5)
def iterate(D1, D2, l):
    g = cT_G*D1*D2; mu = D1*D2/(D1+D2)
    return g*g*mu*second(l)
q = quantum(1e3, 1e3, 3)/iterate(1e3, 1e3, 3)          # size against the iteration
near(iterate(4e3, 4e3, 3)/iterate(1e3, 1e3, 3), 4**5, rel=1e-9)
# 6. a massive minimally coupled scalar in the vacuum polarisation, relative to massless
def R(x, n=4000):
    y = (np.arange(n) + .5)*(7.0/n); t = 2*x + y*y; b = 1 - 4*x*x/t**2
    f = t*np.exp(-t)*(b**2.5 + 1.25*np.sqrt(b)*(1 + 2*x*x/t**2)**2)
    return float((f*2*y).sum()*7.0/n)/2.25
near(R(0.0), 1.0, rel=1e-5)
def solve(target, a=.1, b=10):
    for _ in range(60):
        c = (a+b)/2
        if R(c) > target: a = c
        else: b = c
    return a
x1 = solve(0.01)
# 7. S^7 tower: M^2 L^2 = n(n+6)/4 = Delta(Delta-3), Delta = 3 + n/2
def D7(n): return (2*n+6)*math.factorial(n+5)//(math.factorial(n)*math.factorial(6))
assert [D7(n) for n in (0, 1, 2)] == [1, 8, 35]
near(math.sqrt(7)/2, 1.32, rel=5e-3)
for n in range(1, 6): near((3+n/2)*(n/2), n*(n+6)/4, rel=1e-12)
def S(rr): return sum(D7(n)*R(math.sqrt(n*(n+6))/2*rr, 1500) for n in range(0, int(16/rr)))
s1, s2 = S(.1), S(.05)
slope = math.log(s2/s1)/math.log(2)
near(q, 5.976e-4, rel=1e-3)
near(dev[0], -1.062e-3, rel=1e-3)
near(dev[1], -2.656e-4, rel=1e-3)
near(x1, 2.9137, rel=1e-4)
near(x1/.1, 29.1, rel=2e-3)
for x, v in ((.1, .947), (.5, .5884), (1, .277), (2, .0513)): near(R(x), v, rel=2e-3)
near(S(1.0), 12.94, rel=1e-3)
near(S(.5), 1066, rel=2e-3)
near(s1, 7.37e7, rel=2e-3)
near(slope, 6.994, rel=1e-3)
```

## What it assumes
- The flat-space potential of [4] applies locally at r ≪ L, with curvature corrections in powers of r²/L², possibly with logarithms.
- The bulk has gravity as its only light field. Other massless fields change the number: see `target-with-massless-matter.md`, and `n8-bps-quantum-term.md` for N = 8 with charged holes.
- O₁ and O₂ are distinct, exchange no light scalar or vector, and [O₁O₂] does not mix with other operators at this order. Use l ≥ 3, above the spins that tree-level contact terms can reach.
- The expansion is in 1/c_T at fixed Δ. Convergence is not needed, but Gm₁m₂ must be small in trap units, Δ^(5/2) ≪ c_T, for the first terms to dominate.

## What it leaves open
- A proof that nothing else at order 1/c_T² gives λ^(7/2). My estimate is that radiation-reaction-like shifts start at λ^(5/2), as do one-loop corrections to the relation between G and c_T.
- The calculation itself: the double discontinuity of stress-tensor exchange squared, for heavy external operators at d = 3. It would need tree-level data for all n and the mixing with TT operators.
- Whether any CFT has the gap. [5] suggests a parametric one may not exist. Without one, a dual gives its own higher-dimensional number, not 41/(10π).
- The tower sum uses a scalar stand-in and vacuum polarisation only. The slope is robust; the prefactors are not, and supersymmetric cancellations are ignored.

## Sources
1. Maxfield & Zahraee 2022, "Holographic solar systems and hydrogen atoms: non-relativistic physics in AdS and its CFT dual", arXiv:2207.00606. **Opened** in part (TeX: state–operator map, Coulomb section).
2. Maxfield & Zahraee 2022, "Lorentzian inversion in non-relativistic and classical limits", arXiv:2210.12147. **Opened** in part (v1, the only arXiv version; TeX: perturbation theory, Eqs. gammad=4, fT, cT, gamma-ln0, l-an).
3. Loganayagam & Wadhwa 2026, "A bulk Hamiltonian approach to the analytic conformal bootstrap", arXiv:2612.17554. **Opened** in part (TeX: abstract, introduction, gap and stress-tensor matching passages). It states that OpenAI's GPT models did substantial parts of its calculations.
4. Bjerrum-Bohr, Donoghue & Holstein 2003, arXiv:hep-th/0211072. **Opened** in part (Eq. pot).
5. Lüst, Palti & Vafa 2019, "AdS and the Swampland", arXiv:1906.05225. **Opened** in part (introduction).
6. In this repository: `target-with-massless-matter.md`, `n8-bps-quantum-term.md`, `survey/string-theory/newton-quantum-correction.md`.
