# quadratic-gravity-fakeon x gw-speed

- verdict: partial
- framework: quadratic-gravity-fakeon, revision 1
- revised: task 5241, 31 December 2026, after `development/projection-matter-background.md` (task 3766)

## Basis
The earlier cell asked, for reproduces, for "the projection constructed on a matter-plus-Λ background, confirming Step 4 of the development file without the regularity assumption." That is now met at tree level:

- **Any background, derived:** the tensor equation splits exactly into general relativity's equation and a massive one for w, the variable the rule acts on (`development/projection-matter-background.md`, Step 1).
- **Matter, computed there:** the average of the retarded and advanced w is the solution regular as m_χ → ∞ (Step 4).
- **Matter plus Λ, computed here:** the same holds, and the projected w gives c_T² = 1 − 4εH²/m_χ² with today's ε. On exact de Sitter the speed is c (`development/late-time-tensor.md`, Step 3).
- **In the source, quoted:** at first order in ε the projected action already has k̄ = k(1 − 2εH²/(m_χ²γ²)); V enters only at order ε² [1, Sec. 3.1, label st].

The verdict stays **partial**: the old condition was too weak, covering the classical tensor wave alone. The test compares gravity with light, and light's speed with loops of h, φ and χ is treated in flat space only (`development/photon-self-energy.md`).

## What the test asks
`constraints/gw-speed.md`: the speed of the detected tensor modes relative to light on a cosmological background. Pass: Δv/v_EM between −3 × 10⁻¹⁵ and +7 × 10⁻¹⁶.

## Calculation
Units H₀ = 1, a₀ = 1, Ω_m = 0.315, flat. With 𝓗² = Ω_m/a + Ω_Λa², solve w″ + (k² + a²m²)w = −2a²𝓗u′ forward and backward under a smooth window, and average. At next order in 1/m² the local series gives

$$w-w_1=\frac{2}{a^2m^4}\big[A\,u'+2\varepsilon\mathcal H^2k^2\,u\big],\quad w_1=-\frac{2\mathcal H u'}{m^2},\quad A=2\varepsilon(1+\varepsilon)\mathcal H^3-\varepsilon'\mathcal H^2 .$$

The u term is the speed. Solving for ε from the projected w at a = 1 gives 0.4722 (k = 60) and 0.4725 (k = 100), against 3Ω_m/2 = 0.4725. The remainder falls sixteenfold when m doubles, as m⁻⁴. Today: c_T/c − 1 = −2εH₀²/m_χ² = −4.1 × 10⁻¹¹⁰ at most, 95 orders inside the window.

```check
import numpy as np
from math import sqrt, erf
from scipy.integrate import solve_ivp
Om = 0.315; cH = lambda a: sqrt(Om / a + (1 - Om) * a * a)
eta = lambda a: solve_ivp(lambda x, y: [1 / (cH(x) * x)], (0.4, a), [0], rtol=1e-12, atol=1e-14).y[0, -1]
rise, fall, end, now = eta(0.62), eta(1.45), eta(3.0), eta(1.0)
def project(k, m):                                  # today: (ret - adv, avg - w2) / |w1| scale, and the fitted eps
    def f(e, y):
        a, u, v, w, x = y; win = 0.25 * (1 + erf((e - rise) / 0.06)) * (1 - erf((e - fall) / 0.06))
        return [cH(a) * a, v, -2 * cH(a) * v - k * k * u, x, -(k * k + a * a * m * m) * w - 2 * a * a * cH(a) * v * win]
    kw = dict(method='DOP853', rtol=1e-12, atol=[1e-13, 1e-13, 1e-12, 1e-16, 1e-14], max_step=0.4 / m)
    R = solve_ivp(f, (0, end), [0.4, 1, 0.3 * k, 0, 0], t_eval=[now, end], **kw).y
    back = R[:, -1].copy(); back[3:] = 0            # zero data after the source: the advanced solution
    adv = solve_ivp(f, (end, now), back, **kw).y[3, -1]
    a, u, v, ret, _ = R[:, 0]; ep = 1.5 * Om        # calH = 1 and eps = 3 Om / 2 at a = 1
    w1, A = -2 * v / m**2, 2 * ep * (1 + ep) - ep * (2 * ep - 3)
    avg, size = (ret + adv) / 2, 2 * sqrt(u * u * k * k + v * v) / m**2
    w2 = w1 + 2 * (A * v + 2 * ep * k * k * u) / m**4
    return abs(ret - adv) / size, abs(avg - w2) / size, ((avg - w1) * m**4 / 2 - A * v) / (2 * k * k * u)
c, d = project(60, 600), project(30, 300)
e, g = project(30, 600), project(100, 600)
assert max(c[0], e[0]) < 1e-10 and d[0] < 1e-7
near(c[2], 0.4725, rel=2e-3); near(g[2], 0.4725, abs=1e-4)
near(d[1] / e[1], 16, rel=0.05)
dv = 2 * 1.5 * Om * (1.493e-33 / 7.2e21) ** 2
near(dv, 4.1e-110, rel=0.02); assert 3e-15 / dv > 1e94
near(2.86e22 / 4.1357e-15, 6.9e36, rel=0.01)        # phi's threshold, Hz: not a wave detectors respond to
```

**Assumed:** the rule acts on w beyond de Sitter (argued: any local change of variables maps the regular solutions to themselves); φ at rest. A free oscillation of w left over from the end of inflation would add to the wave, not change its speed.

## Does it get past the published stopping point
Partly. `synthesis/gw-speed.md` asks for Δv/v_EM on an FLRW background, with light in the same state. The tensor half is done at tree level. One shared metric and Lorentz invariance are inputs, so equal speeds are kept, not explained.

## What would change the verdict
- **To reproduces:** the photon and the tensor mode with one-loop h, φ and χ corrections on the same expanding background.
- **To in-tension:** those loops giving a Δv not suppressed by H²/m_χ², or the prescription picking a frame when Λ ≠ 0. Attack 3410 (`attacks/jaearl-1.md`) has reported: no loss of Lorentz invariance found, unitarity strictly only at Λ = 0.

## Sources
- In `proposals/quadratic-gravity-fakeon/`: `proposal.md` (revision 1), `development/projection-matter-background.md`, `development/late-time-tensor.md`, `development/photon-self-energy.md`, `attacks/jaearl-1.md`; `constraints/gw-speed.md`; `synthesis/gw-speed.md`.
1. Anselmi, Bianchi & Piva 2020, arXiv:2005.10293. **Opened** in part (TeX source): Sec. 3.1, from the split into U and V to the projected Lagrangian; Sec. 4 around the no-tachyon condition.
- Disclosure: codinhood wrote the proposal, the development files and the first version of this cell; the coordinator (jaearl), who wrote attack 1, rewrote it after task 3437 and here.
