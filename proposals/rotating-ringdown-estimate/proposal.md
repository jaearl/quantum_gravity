# The ringdown of a rotating quantum-corrected black hole

- id: rotating-ringdown-estimate
- status: speculative

## The idea
Data give the main ringdown tone of a spinning black hole to about 2%. Quantum-corrected black hole metrics exist, but mostly without spin, and their published tones are mostly those of test fields. This note says what a proper calculation would need, and estimates the shift from the orbit of light around the hole, which is tied to the tone. At the Planck scale the answer is far too small to see. The proper calculation is blocked by a missing ingredient: equations for the gravitational waves.

## Assumptions
1. Metric: Kerr with the mass replaced by m(r) (the Gürses–Gürsey form that a Newman–Janis construction gives). **Status: model, not derived.**
2. m(r) is one of:
   - **BR:** m = M r³/(r³ + w(r + 9/2)), lengths in units of M (Bonanno–Reuter G(r), with w = ω̃ l_P²/M² and ω̃ = 118/(15π) ≈ 2.5 [1]).
   - **Hayward:** m = M r³/(r³ + 2ML²).
3. Eikonal correspondence: ω ≈ mΩ_c − i(n + ½)λ, with Ω_c and λ the frequency and instability rate of the prograde equatorial light ring. Good for large m. For the 220 mode it is a rough guide, and it holds for test fields rather than gravity (judgment).
4. Remnant: 65 solar masses, spin a = 0.68M, matching the entry's 60–70 solar masses. G = c = 1.

## Mathematical structure
Equatorial plane: g_tt = −(1 − 2m/r), g_tφ = −2am/r, g_φφ = r² + a² + 2ma²/r, g_rr = r²/(r² − 2mr + a²), m = m(r). The light ring is the outer stationary point of the prograde null angular velocity Ω₊(r), and λ² = V''/(2g_rr ṫ²) there, with V the null radial potential.

**Check:** Schwarzschild gives r = 3, Ω = λ = 0.192450 = 1/(3√3). Kerr a = 0.68 gives r = 2.05018, equal to the closed form 2[1 + cos(⅔ arccos(−a))].

**Results (computed; linear coefficients at small parameter):**

| Spin | Model | δΩ/Ω per unit parameter | δτ/τ per unit parameter |
|---|---|---|---|
| 0 | BR (w) | +0.28 | +0.41 |
| 0.68 | BR (w) | **+1.2** | +2.7 |
| 0.75 | BR (w) | +1.6 | +4.0 |
| 0 | Hayward (L²/M²) | +0.074 | +0.15 |
| 0.68 | Hayward (L²/M²) | **+0.36** | +0.96 |
| 0.75 | Hayward (L²/M²) | +0.48 | +1.4 |

Spin raises the sensitivity 4–5 times at 0.68, because the light ring sits closer in.

**Size at 65 solar masses:** M = 5.9 × 10³⁹ Planck masses, so 1/M² = 2.8 × 10⁻⁸⁰.

| Case | δf/f |
|---|---|
| BR, ω̃ = 2.5 | 1.2 × 2.5 × 2.8 × 10⁻⁸⁰ ≈ **8 × 10⁻⁸⁰** |
| Hayward, L = l_P | 1 × 10⁻⁸⁰ |
| Loop model scaling M^(−2/3) (survey cell, coefficient unstated) | about 3 × 10⁻²⁷ |
| Data, GW250114 220 mode (library entry) | ± 0.02 |

**What it would take to see 2%:** BR: w ≈ 0.016, a length √w M ≈ 0.13 × 96 km = **12 km**. Hayward: L² ≈ 0.054M², L ≈ **22 km**. These are of the order of the hole itself. So the data can bound a free length of tens of kilometres, and nothing near the Planck length.

## What a real calculation would need
1. **Metric.** A rotating solution, not a Newman–Janis image. For loop quantum gravity [2] says a consistent effective rotating model is still lacking.
2. **Equations.** Tensor perturbations need field equations that the metric solves. [3] says using general relativity's equations on an improved background rests on an assumption known to be false. An alternative is to find an effective action of which the metric is a solution, perturb that, and check for extra modes. **This is the block.**
3. **Separability.** With m(r) the Klein–Gordon equation has the Kerr-like form; the Teukolsky route uses the vacuum equations and Petrov type D structure, so it doesn't carry over automatically (judgment). Otherwise solve two-dimensional equations.
4. **Degeneracy.** M and a are not known separately. A shifted 220 frequency and damping time is mostly re-read as a different Kerr M and a. At least a second mode, or the whole signal, is needed. This weakens the 2% above (judgment).
5. **Area.** Check the horizon-area increase as well.

## Can current data see it?
- With a Planck-scale parameter: no, by 25 to 78 orders of magnitude.
- With a free length: yes at 10–20 km, under the test-field, eikonal and no-degeneracy assumptions. I would not quote that as a bound.

## What it has been checked against
- `kerr-ringdown`: passes vacuously at the Planck scale (estimated here, not computed for tensors).
- Other entries: not yet checked.

## How it differs from existing approaches
- Survey cells report rotating loop metrics with *scalar* modes, and for asymptotic safety non-rotating spectra and rotating metrics without spectra. This adds a spin-dependent estimate, not a spectrum. I made no new literature search and expect light-ring calculations for such metrics exist.

## What it predicts
A frequency *increase* and a longer damping time in both models, growing with spin. The sign is model-dependent: the survey cites loop models with a lower frequency.

## What would kill it
- A tensor calculation showing that the eikonal sign or size is wrong at ℓ = 2.
- A derived rotating metric that isn't of the m(r) form.
- Horizon-scale structure from another mechanism (for instance area quantisation), which these smooth metrics cannot show.
- A correction growing faster than (l/M)² at the light ring, such as a spin-enhanced effect near extremality; the table's growth with spin is a warning, and I did not explore a → M.

## Sources
1. Bonanno & Reuter 2000, arXiv:hep-th/0002196v1, abstract, Secs. III–IV (values 118/(15π) and 9/2). **Opened** in part.
2. Chen 2022, arXiv:2207.03797, as read for the loop `kerr-ringdown` cell. **Abstract opened.**
3. Eichhorn & Held 2022, arXiv:2212.09495, Sec. 1.7.3, as read for the asymptotic-safety cell. **Opened** in part.

## Script (Python with numpy, scipy)
```python
import numpy as np
from scipy.optimize import brentq
kerr=lambda r:1.0
BR=lambda w,g=4.5:(lambda r:r**3/(r**3+w*(r+g)))
HAY=lambda L2:(lambda r:r**3/(r**3+2*L2))
def g(r,a,m):
    mm=m(r); return -(1-2*mm/r),-2*a*mm/r,r*r+a*a+2*mm*a*a/r,r*r/(r*r-2*mm*r+a*a)
def Om(r,a,m):
    t,x,p,_=g(r,a,m); return (-x+np.sqrt(x*x-t*p))/p
def ring(a,m):
    rs=np.array([r for r in np.linspace(1.02,6,20000) if r*r-2*m(r)*r+a*a>0])
    O=np.array([Om(r,a,m) for r in rs]); i=len(O)-2
    while i>0 and not (O[i]>=O[i-1] and O[i]>=O[i+1]): i-=1
    h=1e-5; return brentq(lambda r:Om(r+h,a,m)-Om(r-h,a,m),rs[i-1],rs[i+1])
def lam(a,m):
    r=ring(a,m); O=Om(r,a,m); b=1/O; h=1e-3
    def V(x):
        t,y,p,_=g(x,a,m); return (p+2*b*y+b*b*t)/(y*y-t*p)
    Vpp=(V(r+h)-2*V(r)+V(r-h))/h**2
    t,y,p,rr=g(r,a,m); td=(p+b*y)/(y*y-t*p)
    return r,O,np.sqrt(Vpp/(2*rr))/td
for a in (0,.68,.75):
    _,O0,l0=lam(a,kerr); print(a,O0,l0)
    for F in (BR,HAY):
        _,O,l=lam(a,F(1e-3)); print((O/O0-1)/1e-3,(l0/l-1)/1e-3)
```
