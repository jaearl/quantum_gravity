# Causal sets' fluctuating Λ against a constant Λ, on DESI's distances

- kind: step
- status: speculative
- by: codinhood

## Claim
The history of the dark-energy density is a quantity on which two approaches differ. Asymptotic safety's Λ, once fixed by measurement, is constant over the redshifts surveyed, so ρ_Λ(z)/ρ_Λ(0) − 1 = 0. In causal sets' everpresent Λ (Model 1 of [1, 2]) it is random. In forward runs that end with today's Ω_Λ in 0.65–0.75, its rms at z = 0.51 is 1.3, 1.9 and 2.8 for fluctuation strength α = 0.008, 0.012 and 0.015. DESI DR2's 13 distances already disfavour Model 1. Averaged over histories, with the feedback of Λ on the expansion kept, Model 1's likelihood never exceeds about e^−12 of the best constant-Λ fit at any α tested (0.003–0.03). A constant Λ given the same Gaussian prior for its present value reaches e^−4, although it does worse than Model 1 at equal α when α ≤ 0.005. With a 1% calibration of the matter density and sound horizon the two become e^−15 and e^−4. The bar is not met: Model 1 is a phenomenological model, not a derivation from causal sets, and the constant side is a fitted input.

## Read in the sources
- **Model 1** [2, Eqs. vt, lambdat, friedmann]: V_t is the volume of the past light cone, Λ_t V_t is a random walk with step 8πα ξ √(dV), and Λ_t enters the first Friedmann equation. Runs in which H² turns negative are discarded.
- **Range of α:** Ahmed et al. [3] find viable final values "reasonably often" for α between 0.01 and 0.02. Zwane et al. [4, Sec. II A] quote the same range. [2]'s best supernova history has α = 0.0092.
- **What was already known:** [2] fits supernovae and the microwave background. Of the variation the microwave background allows, it says it is "significantly smaller than what is typical for Everpresent Λ". It also finds individual histories that fit supernovae better than ΛCDM. [4] compared Model 2 with pre-DESI acoustic distances and found good fits. None of [1–4] fits DESI DR2.
- **Constant side:** the survey's `survey/asymptotic-safety/cosmological-constant.md` records Λ as a free parameter, with an energy dependence starting near 10⁻² eV in one trajectory. I did not reopen its sources. That this means no change below z = 2.4 is my inference.
- **Data** [5, distance table]: D_V/r_d for BGS, and D_M/r_d, D_H/r_d with their correlation for six higher bins. [5, App. A] gives ω_bc = 0.14208 ± 0.0012 from the microwave background, marginalised over late-time effects.

## Derived here
Let S = ΛV and V₀ be today's volume. If the map V(z) is held fixed, S is Brownian motion in V, so fixing Λ₀ today makes it a bridge. Then, for V₁ < V₂,

- mean of Λ(z) = Λ₀,
- Cov(Λ₁, Λ₂) = (8πα)² (1/V₂ − 1/V₀).

If Λ₀ is an n-sigma value, n = Λ₀√V₀/(8πα), the fractional rms is (1/n)√(V₀/V(z) − 1), with no other parameter. On the ΛCDM background with Ω_m = 0.2975, H₀⁴V₀ = 0.1302, n = 0.0303/α, and the root is 1.41 at z = 0.295 and 2.28 at z = 0.51. So Model 1 can look constant only where today's value is itself improbable.

**Limit of this formula.** Λ feeds back on V(z). Forward runs give a larger rms than the bridge by a factor 2.2–2.4 at z = 0.51, and a positive mean (+1.0 to +1.6). The runs that reach today's Ω_Λ also have a smaller volume (H₀⁴V₀ = 0.08–0.09, not 0.13). The formula is therefore a guide; the numbers in the claim come from runs.

## Computed here
**Forward runs** (start at z = 100, 200,000–400,000 histories each, 3000 steps in ln a, kept if Ω_Λ today is 0.65–0.75). The share that reaches today depends on the step, because finer steps catch more H² < 0 crossings (45% instead of 40% at α = 0.012 with 1200 steps):

| α | runs reaching today | kept | rms at z = 0.295 | rms at z = 0.51 | mean at z = 0.51 |
|---|---|---|---|---|---|
| 0.008 | 96% | 976 | 0.79 | 1.34 | +0.98 |
| 0.012 | 40% | 2763 | 1.05 | 1.92 | +1.16 |
| 0.015 | 8% | 1423 | 1.54 | 2.75 | +1.56 |

**Constant Λ.** The same code gives Ω_m = 0.2973, h r_d = 101.55 Mpc and χ² = 10.54 for 13 distances; [5] prints 0.2975 ± 0.0086 and 101.54 ± 0.73 Mpc.

**Averaged likelihood.** M(α) is the mean over Model 1 histories of exp(−(χ² − χ²_ΛCDM)/2), with H₀r_d free and discarded runs counted as zero. M_c(α) is the same for a Λ that is constant in time, with Λ₀√V₀/(8πα) drawn from a unit Gaussian. The path integral was done by tempered sequential Monte Carlo (1000 histories, 1200 steps, 12 moves per stage; two seeds where two values are shown). "Calibrated" adds c/(100 √ω_m r_d) = 53.9 ± 0.54, from ω_m = ω_bc + 0.00064 (neutrinos, my input) and [5]'s r_d formula, with the error widened by hand to 1%.

| α | ln M, distances only (two seeds) | ln M_c | ln M, calibrated | ln M_c, calibrated |
|---|---|---|---|---|
| 0.003 | −21.0, −21.0 | −48.9 | not run | not run |
| 0.005 | −13.0, −13.2 | −19.7 | −17.5 | −19.9 |
| 0.007 | −12.2, −11.8 | −11.4 | −15.4 | −11.6 |
| 0.010 | −12.7, −12.4 | −7.1 | −15.5, −15.3 | −7.3 |
| 0.013 | −14.0, −14.5 | −5.5 | −17.5, −17.0 | −5.7 |
| 0.016 | −16.7, −16.3 | −4.8 | −19.6 | −5.0 |
| 0.020 | −20.6, −18.9 | −4.4 | −23.9 | −4.6 |
| 0.030 | −22.4, −22.9 | −4.1 | not converged | −4.4 |

- **In the sources' range, 0.01–0.02,** the constant wins at equal α by 5–16 in ln M, and by 8–19 when calibrated.
- **Best against best** (each at its own α): about 8 in ln M, and about 11 when calibrated.
- **At α ≤ 0.005 the order reverses.** Today's value is then a 6-sigma draw or worse for both, and Model 1 can trade an odd history for it. Both are poor there.
- **Good individual histories exist.** Fitted histories reach χ² values up to about 9 below ΛCDM's. They are rare, which is what M measures, and is consistent with [2]'s supernova result.
- **A shortcut that fails.** Treating Λ's deviation to first order with one fitted Ω_m misses the histories with Ω_m near 0.5–0.6 that fit the distances alone. The calibration removes part of that freedom (Ω_m = 0.42–0.45 at α = 0.005–0.013).

**Checks on the sampler.** Direct averaging of 4,000,000 forward histories at α = 0.01 gives ln M = −13.0 ± 0.6 (only about 3 effective histories, so a weak check), against −12.4 and −12.7. Doubling the steps to 2400 at α = 0.01 gives −15.5 calibrated, unchanged. At larger α the crossings missed by 1200 steps favour Model 1. Seeds agree to 0.5 except at α = 0.02 (1.7).

**Checked on filing (coordinator, 19 December 2026).** A separately written stepper and sampler gave ln M = −13.2, −11.9, −12.9, −15.7 and −20.2, −19.3 (two seeds) at α = 0.005, 0.007, 0.010, 0.016 and 0.020, and −15.2, −15.5 and −17.1 calibrated at 0.007, 0.010 and 0.013. All M_c entries reproduce to 0.02. The forward runs gave rms 1.42, 1.92 and 2.95 at z = 0.51. The start at z = 100 favours Model 1: [1] (Sec. 5, by the repository's reading note) starts near z = 10⁴ and completes only 535 of 10,000 runs at α = 0.012, against 40% here. If the early losses were counted, ln M there would fall by roughly 2.

The block recomputes the volume, the bridge numbers, the constant-Λ fit, M_c at α = 0.01 and a small forward run. It does not repeat the Monte Carlo table.

```check
import numpy as np
def back(Om, n=6001, amin=1e-4):
    x = np.linspace(np.log(amin), 0, n); a = np.exp(x); E = np.sqrt(Om*a**-3 + 1 - Om)
    cum = lambda y: np.concatenate([[0.0], np.cumsum((y[1:] + y[:-1])/2*np.diff(x))])
    eta = cum(1/(a*E)) + 2/(a[0]*E[0]); f = a**3/E
    I = [cum(f*eta**k) for k in range(4)]
    return x, 4*np.pi/3*(eta**3*I[0] - 3*eta**2*I[1] + 3*eta*I[2] - I[3])
x, V = back(0.2975); V0 = V[-1]
near(V0, 0.1302, rel=0.005)
near(3*0.7025*np.sqrt(V0)/(8*np.pi), 0.0303, rel=0.005)      # n * alpha
root = lambda z: np.sqrt(V0/np.interp(-np.log(1 + z), x, V) - 1)
near(root(0.295), 1.41, rel=0.01)
near(root(0.51), 2.28, rel=0.01)
# DESI DR2 distances: z, DM/rd, error, DH/rd, error, correlation; BGS DV/rd
T = [(0.510,13.588,.167,21.863,.425,-.459),(0.706,17.351,.177,19.455,.330,-.404),(0.934,21.576,.152,17.641,.193,-.416),
     (1.321,27.601,.318,14.176,.221,-.434),(1.484,30.512,.760,12.817,.516,-.500),(2.330,38.988,.531,8.632,.101,-.431)]
d = [7.942]; C = np.zeros((13, 13)); C[0, 0] = 0.075**2
for i, (z, m, em, h, eh, r) in enumerate(T):
    k = 1 + 2*i; d += [m, h]; C[k, k] = em**2; C[k+1, k+1] = eh**2; C[k, k+1] = C[k+1, k] = r*em*eh
d = np.array(d); Ci = np.linalg.inv(C); zt = np.array([0.295] + [t[0] for t in T])
zg = np.linspace(0, 2.4, 2401); idx = np.rint(zt/0.001).astype(int)
def fit(Om):
    e = 1/np.sqrt(Om*(1 + zg)**3 + 1 - Om); J = np.concatenate([[0.0], np.cumsum((e[1:] + e[:-1])/2*0.001)])
    u = np.empty(13); DM = J[idx]; DH = e[idx]
    u[0] = (zt[0]*DM[0]**2*DH[0])**(1/3); u[1::2] = DM[1:]; u[2::2] = DH[1:]
    A = (u @ Ci @ d)/(u @ Ci @ u); r = d - A*u
    return r @ Ci @ r, 2997.92458/A
Oms = np.linspace(0.2, 0.42, 221); c2 = np.array([fit(o)[0] for o in Oms]); b = int(c2.argmin())
near(Oms[b], 0.2975, rel=0.005)
near(c2[b], 10.54, rel=0.005)
near(fit(Oms[b])[1], 101.54, rel=0.002)
nu = np.array([3*(1 - o)*np.sqrt(back(o)[1][-1])/(8*np.pi*0.01) for o in Oms])
y = np.exp(-nu**2/2 - (c2 - c2[b])/2)/np.sqrt(2*np.pi)
near(np.log(abs(np.sum((y[1:] + y[:-1])/2*np.diff(nu)))), -7.09, rel=0.01)
# calibration
wm = 0.14208 + 0.00064; rd = 147.05*(0.02223/0.02236)**-0.13*(0.14208/0.1432)**-0.23
near(2997.92458/(np.sqrt(wm)*rd), 53.9, rel=0.003)
# forward Model 1, alpha = 0.012, matter + Lambda, units 8 pi G rho_m0/3 = 1
rng = np.random.default_rng(3); al, N, n = 0.012, 40000, 1200
xs = np.linspace(-np.log(101.0), 0, n); dx = xs[1] - xs[0]; eta = 2*np.exp(xs[0]/2)
W = [np.full(N, eta**9/256/9), np.full(N, eta**10/256/90), np.full(N, eta**11/256/495), np.full(N, eta**12/256/1980)]
Vn = 4*np.pi/3*W[3]; S = 8*np.pi*al*np.sqrt(Vn)*rng.standard_normal(N); H2 = np.exp(-3*xs[0]) + S/Vn/3; ok = H2 > 0
for i in range(1, n):
    a1, a2 = np.exp(xs[i-1]), np.exp(xs[i]); am = (a1 + a2)/2
    de = dx/(am*np.sqrt(np.where(H2 > 0, H2, 1.0)))
    w0 = W[0] + am**4*de; w1 = W[1] + (W[0] + w0)/2*de; w2 = W[2] + (W[1] + w1)*de; w3 = W[3] + 1.5*(W[2] + w2)*de
    W = [w0, w1, w2, w3]; Vm = 4*np.pi/3*w3
    S = S + 8*np.pi*al*np.sqrt(Vm - Vn)*rng.standard_normal(N); Vn = Vm; L = S/Vn; H2 = a2**-3 + L/3; ok = ok & (H2 > 0)
    if xs[i-1] < -np.log(1.51) <= xs[i]: L51 = L.copy()
OL = L/3/(1 + L/3); s = ok & (OL > 0.65) & (OL < 0.75)
near(ok.mean(), 0.45, rel=0.05)   # 1200 steps; 0.40 with 3000
near(np.sqrt(np.mean((L51[s]/L[s] - 1)**2)), 1.92, rel=0.12)
```

## What it assumes
- Model 1 as [2] writes it, including the zero mean, the past-light-cone volume, the use of the first Friedmann equation alone and the discarding of runs with H² < 0.
- Spatial flatness; one Λ for all directions (no spatial variation); radiation neglected after z = 100. Histories lost before z = 100 are not counted against Model 1.
- Distances only: no effect of Λ's fluctuations on the sound horizon in the calibrated column. In the uncalibrated column H₀r_d is free, which absorbs any such effect.
- Gaussian DESI errors as tabulated, uncorrelated between bins.

## What it leaves open
- A derivation of α, or of Model 1, from causal set dynamics. Without it a failure of Model 1 is not a failure of causal sets.
- Model 2, whose correlations are smooth, on the same data.
- Supernovae and local H₀ with DESI. Distances barely constrain Λ below z = 0.3, where many fitted histories change fast.
- α below 0.003 and above 0.03, and a converged calibrated value at 0.03.

## Sources
1. Das, Nasiri & Yazdi 2023, "Aspects of Everpresent Λ (I)", arXiv:2304.03819. **Opened** in part (searched; the repository's reading note was read).
2. Das, Nasiri & Yazdi 2023, "Aspects of Everpresent Λ (II)", arXiv:2307.13743. **Opened**: model section, supernova section in part, conclusion.
3. Ahmed, Dodelson, Greene & Sorkin 2002, "Everpresent Λ", arXiv:astro-ph/0209274. **Opened** in part: the passage on the choice of α.
4. Zwane, Afshordi & Sorkin 2017, "Cosmological Tests of Everpresent Λ", arXiv:1703.06265. **Opened** in part: the model section and the conclusion.
5. DESI Collaboration 2025, "DESI DR2 Results II", arXiv:2503.14738. **Opened** in part: the distance table, the ΛCDM fit, the sound-horizon formula and App. A.
