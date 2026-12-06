# quadratic-gravity-fakeon: tensor waves on a late-time expanding background

- framework: quadratic-gravity-fakeon, revision 1
- constraint cells: `graviton-mass`, `gw-speed`; requirement: 5
- author: codinhood, 6 December 2026 (task 3437)

## Result

For the helicity-2 mode on a spatially flat expanding background with expansion rate H ≪ m_χ, ε ≡ −Ḣ/H²:

1. **On exact de Sitter space of any H the massless mode obeys general relativity's equation exactly**: speed c, no mass, no dispersion. The mode functions of general relativity solve the fourth-order equation identically (Step 3), which is the decoupling of [1, Eq. 3.16]. The only change is the normalisation γ = 1 + 2H²/m_χ² [1, Eq. 3.19].
2. **In flat space the massless mode has E = pc exactly**, at any frequency: there is no term of order (hf/m_χ)². The two scorecard cells' dimensional estimate overstates the effect.
3. **On a background with ε ≠ 0 the speed changes at order 1/m_χ²:**

$$ c_T^2 = 1 - \frac{4\,\varepsilon H^2}{m_\chi^2} + O(m_\chi^{-4}), $$

independent of frequency, with no mass term at this order (Step 4). It agrees with the first-order-in-ε formulas of [1, Eqs. 3.19, 3.20] (Step 5).
4. **Numbers today** (ε = 0.47, H₀ = 70 km/s/Mpc, m_χ > 7.2 × 10¹² GeV): c_T/c − 1 between −4 × 10⁻¹¹⁰ and 0, against the bound −3 × 10⁻¹⁵. An effective mass appears only at order 1/m_χ⁴, about εH₀²/m_χ < 1.5 × 10⁻⁸⁸ eV (an estimate), against 1.92 × 10⁻²³ eV. Frequency dependence between 10 and 1000 Hz: below 10⁻²⁸⁴.
5. **Assumed, not derived:** that on a background that is not de Sitter the projection selects the solutions regular as m_χ → ∞. [1] constructs the projection only "in the de Sitter limit".

**Recommendation: `graviton-mass` and `gw-speed` consistent → partial**, the route both cells name. A coordinator's call, because of item 5.

## Conventions

- Units ħ = c = 1; metric and modes as in [1, Eq. 3.6]: u(t, z) is one polarisation, k its comoving wavenumber, a the scale factor, dots are d/dt, primes d/dη with dη = dt/a, 𝓗 = a′/a = aH.
- D ≡ d²/dη² + k², the flat-space wave operator.
- m_χ: mass of the purely-virtual spin-2 field; m_φ: mass of the R² scalar, at rest in its minimum at late times (assumed), so the R² term adds only terms of order H²/m_φ² to the normalisation.

## Calculation

**Step 1: the published tensor action.** [1, Eq. 3.7]:

$$ (8\pi G)\frac{\mathcal{L}_t}{a^3}=\dot u^2-\frac{k^2}{a^2}u^2-\frac{1}{m_\chi^2}\Big[\ddot u^2-2\Big(H^2-2\pi G\dot\phi^2+\frac{k^2}{a^2}\Big)\dot u^2+\frac{k^4}{a^4}u^2\Big]. $$

The projection: introduce an auxiliary field, separate a physical U and a fakeon V [1, Eqs. 3.10 to 3.12]; "The fakeon projection amounts to solving the V field equations by means of the fakeon prescription and inserting the solution back". On de Sitter the V equation is homogeneous, "the solution is just V = 0" [1, after Eq. 3.17], and U has (8πG) 𝓛/(a³γ) = U̇² − (k²/a²)U² [1, Eq. 3.16]. The Green function exists when n_χ = (m_χ²/H² − 1/4)^{1/2} is real [1, Eqs. 4.4, 4.7], that is m_χ > H/2; with H = m_φ/2 this is the m_χ > m_φ/4 of [1, Eq. 4.9].

**Step 2: the same action in conformal time (derived).** On the background of [1], 2πGφ̇² = −Ḣ/2 = εH²/2. Then, up to total derivatives,

$$ 8\pi G\,S_t=\int d\eta\,\Big[a^2\big(u'^2-k^2u^2\big)-\frac{1}{m_\chi^2}\big(Du\big)^2\Big]. $$

(Use u′ = au̇, u″ = a²(ü + Hu̇) and ∫a³ 2Hüu̇ dt = −∫a³(3H² + Ḣ)u̇² dt.) The Weyl term does not contain a: it is conformally invariant, so this form holds for any scale factor, whatever drives it. The first term is the standard tensor action of general relativity for minimally coupled matter. So Eq. 3.7 extends to a late-time background of matter and Λ with H² − 2πGφ̇² read as H² + Ḣ/2. **My inference**; [1] states Eq. 3.7 for its inflaton background only.

Field equation: (a²u′)′ + a²k²u + D²u/m_χ² = 0.

**Step 3: de Sitter and flat space, exactly.** For a = −1/(Hη) the modes of general relativity are u_E = (1 + ikη)e^{−ikη}. Then Du_E = −2𝓗u_E′ = 2k²e^{−ikη}, and D of that is zero. So D²u_E = 0 and u_E solves the full equation for any H and m_χ. In flat space Du = 0 for plane waves, so the same holds. The other two solutions are the massive ones, of squared mass γm_χ² [1, Eq. 3.16]; they are V. **Derived.**

**Step 4: a general background, to first order in 1/m_χ².** Insert the zeroth-order equation u″ = −2𝓗u′ − k²u into the correction: Du = −2𝓗u′ and

$$ D^2u=-2\big[A\,u'+2\,\varepsilon\,\mathcal{H}^2k^2\,u\big],\qquad A=\mathcal{H}''-6\mathcal{H}\mathcal{H}'+4\mathcal{H}^3=2\varepsilon(1+\varepsilon)\mathcal{H}^3-\varepsilon'\mathcal{H}^2 , $$

using 𝓗′ = (1 − ε)𝓗². The equation becomes

$$ u''+\Big(2\mathcal{H}-\frac{2A}{m_\chi^2a^2}\Big)u'+k^2\Big(1-\frac{4\varepsilon H^2}{m_\chi^2}\Big)u=0 . $$

The u term is proportional to k²: a speed, not a mass. The u′ term changes the damping of the amplitude by a relative 2ε(1 + ε)H²/m_χ². Both vanish for ε = 0. **Derived**, given Step 2 and the assumption of Result 5. Photons are conformally coupled and keep speed c, so c_T − 1 is the quantity `constraints/gw-speed.md` bounds.

**Step 5: against the source's own formulas.** [1, Eqs. 3.19, 3.20], first order in ε: ω² = h − M² − σ/m_χ² − m_χ²γ with σγ = εH²(m_χ² − 4H² + 4k²/(γa²)). Substituting, ω² = (k²/a²)[1 − 4εH²/(γ²m_χ²)]: Step 4's speed with γ → 1. The mixing σUV/(m_χ²M²) of [1, Eq. 3.21], with V eliminated at leading order (V ≈ −σM²U/(γm_χ⁴)), adds σ²/(γm_χ⁶) to ω²: a mass² of ε²H⁴/m_χ² and a term 16ε²H⁴k⁴/(a⁴m_χ⁶). **Estimate**: [1]'s formulas are first order in ε and today ε = 0.47.

**Step 6: numbers.**

| Quantity | Value (m_χ at its lower bound) | Bound |
|---|---|---|
| c_T/c − 1 = −2εH₀²/m_χ² | −4.0 × 10⁻¹¹⁰ | −3 × 10⁻¹⁵ to +7 × 10⁻¹⁶ |
| effective mass εH₀²/m_χ | 1.5 × 10⁻⁸⁸ eV | 1.92 × 10⁻²³ eV |
| relative k⁴ term at 1000 Hz, 16ε²H₀⁴k²/m_χ⁶ | 2 × 10⁻²⁸⁵ | none |
| normalisation γ − 1 = 2H₀²/m_χ² | 8.6 × 10⁻¹¹⁰ | none |
| consistency m_χ > H₀/2 | m_χ/H₀ > 4.8 × 10⁵⁴ | |

```check
from math import sin, cos, pi
# Step 3: de Sitter modes of general relativity, real part of (1 + i k eta) e^{-i k eta}, satisfy D^2 u = 0
k = 1.3
uE = lambda e: cos(k * e) + k * e * sin(k * e)
def d2(f, e, h=1e-3): return (f(e + h) - 2 * f(e) + f(e - h)) / h ** 2
D = lambda f: (lambda e: d2(f, e) + k * k * f(e))
for e in (-0.7, -2.1):
    assert abs(D(uE)(e) - 2 * k * k * cos(k * e)) < 1e-5          # D u_E = 2 k^2 e^{-ik eta}, real part
    assert abs(D(lambda x: 2 * k * k * cos(k * x))(e)) < 1e-5     # and D of that vanishes
# Step 4 on a matter-dominated background: a = eta^2, calH = 2/eta, eps = 3/2, A = 60/eta^3
u = lambda e: 3 * (sin(k * e) - k * e * cos(k * e)) / (k * e) ** 3        # solves u'' + (4/eta) u' + k^2 u = 0
def d1(f, e, h=1e-3): return (f(e + h) - f(e - h)) / (2 * h)
def d4(f, e, h=2e-2): return (f(e + 2*h) - 4*f(e + h) + 6*f(e) - 4*f(e - h) + f(e - 2*h)) / h ** 4
for e in (2.0, 3.5):
    assert abs(d2(u, e) + (4 / e) * d1(u, e) + k * k * u(e)) < 1e-5
    lhs = d4(u, e) + 2 * k * k * d2(u, e) + k ** 4 * u(e)                 # D^2 u
    eps, cH = 1.5, 2 / e
    A = 2 * eps * (1 + eps) * cH ** 3
    assert abs(A - 60 / e ** 3) < 1e-12
    rhs = -2 * (A * d1(u, e) + 2 * eps * cH ** 2 * k * k * u(e))
    assert abs(lhs - rhs) < 2e-3 * (abs(rhs) + 0.01)
# Step 5: omega^2 from [1, Eqs. 3.19, 3.20]
def om2(kk, H, m, ep):
    g = 1 + 2 * H * H / m ** 2
    sig = ep * H * H * (m * m - 4 * H * H + 4 * kk / g) / g
    h_minus = g * m * m + kk + ep * H * H * (m * m - 4 * H * H) / (m * m * g)   # h - M^2
    return h_minus - sig / m ** 2 - m * m * g
H, m, ep, kk = 0.01, 1.0, 0.1, 7.0
g = 1 + 2 * H * H / m ** 2
assert abs(om2(kk, H, m, ep) - kk * (1 - 4 * ep * H * H / (g * g * m * m))) < 1e-12
# Step 6
hbar = 6.582e-16                                   # eV s
H0 = 70e3 / 3.0857e22 * hbar                       # eV
assert abs(H0 / 1.493e-33 - 1) < 0.002
mchi, e0 = 7.2e21, 1.5 * 0.315                     # eV; eps = (3/2) Omega_m
assert abs(e0 - 0.47) < 0.005
x = (H0 / mchi) ** 2
assert abs(x / 4.30e-110 - 1) < 0.01 and abs(2 * e0 * x / 4.0e-110 - 1) < 0.02 and abs(2 * x / 8.6e-110 - 1) < 0.01
assert abs(e0 * H0 ** 2 / mchi / 1.46e-88 - 1) < 0.02
kf = lambda f: 2 * pi * f * hbar
t = lambda f: 16 * e0 ** 2 * x ** 2 * (kf(f) / mchi) ** 2
assert 1e-285 < t(1000) < 3e-285 and 1e-289 < t(10) < 3e-289
assert abs(mchi / H0 / 4.8e54 - 1) < 0.01
assert abs((kf(1000) / mchi) ** 2 / 3.3e-67 - 1) < 0.02      # the cells' (hf/m_chi)^2, which does not occur
```

## What it changes

- **`scorecard/gw-speed.md`**: the basis "Sizes only … (H/m_χ)² and (hf/m_χ)²" becomes: c_T² = 1 − 4εH²/m_χ², derived at first order in 1/m_χ²; no frequency-dependent term in flat space or de Sitter. Its "below 10⁻⁶⁴" figure for the frequency term should go. Recommended verdict: partial.
- **`scorecard/graviton-mass.md`**: no mass term at order 1/m_χ²; on de Sitter none at any order in this action at linear level. Recommended verdict: partial.
- **Requirement 5** (an expanding background with positive Λ): de Sitter of any H ≪ m_χ carries the massless mode unchanged. The requirement's status is the coordinator's; this is the tensor half only.
- Routes to in-tension in both cells (attack 3410) are untouched.

## What was tried and not done

- The projection on a background with ε ≠ 0 is assumed to pick the solutions regular as m_χ → ∞ (the perturbative reduction of Step 4). [1] inverts its operator Σ only on de Sitter.
- Unitarity of the prescription with Λ ≠ 0 is not addressed here or, in the parts opened, in [1].
- Scalar and vector modes, generation of waves by a binary, and the order 1/m_χ⁴ on a general background were not computed; Step 5's mass is an estimate from formulas used outside their range.
- The R² scalar is assumed at rest; its oscillations would add terms of order H²/m_φ².
- ε = (3/2)Ω_m with Ω_m = 0.315 is from memory.
- The project checker was not run; the block runs in my own script.

## Review note (coordinator, 6 December 2026)

The recommendation is taken: both cells move to **partial**. `project/framework-cell.md` defines partial as "derived only in a special case (a background, a limit, a truncation)". On exact de Sitter, the background on which [1] constructs the projection (V = 0), Step 3 derives speed c and no mass with no assumption beyond [1]. I checked D²u_E = 0 by hand. Off de Sitter, Step 4 is a first-order truncation resting on the assumption of Result 5. The cells say which case is derived. The test's general case (the actual late-time background with the projection constructed there) is what reproduces would need.

## Sources

1. Anselmi, Bianchi & Piva 2020, "Predictions of quantum gravity in inflationary cosmology: effects of the Weyl-squared term", arXiv:2005.10293. **Opened** in part: Sec. 3.1 to Eq. 3.23, Sec. 4 to Eq. 4.9.
2. `constraints/gw-speed.md`, `constraints/graviton-mass.md` (the bounds), `proposals/quadratic-gravity-fakeon/scorecard/gw-speed.md`, `scorecard/graviton-mass.md`, `proposal.md`. Disclosure: I wrote the proposal and both cells.
