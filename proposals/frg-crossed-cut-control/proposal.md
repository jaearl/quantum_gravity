# A crossed-channel matching test for asymptotically safe gravity

- id: frg-crossed-cut-control
- kind: note
- status: speculative

## The idea

Test the infrared end of an asymptotically safe trajectory by reconstructing the identical-helicity graviton amplitude from its physical cuts. This complements the project's proposed background-flow extraction: it tests momentum-dependent vertices and external states. A local finite curvature-cubed subtraction can change a polynomial in momenta, but a polynomial has no discontinuity across a physical cut.

## Assumptions

Use four-dimensional, asymptotically flat vacuum, zero cosmological constant, two physical graviton helicities, canonically normalized external legs and invariants small compared with the squared Planck mass. Assume the candidate flow admits a unitary Lorentzian continuation at vanishing infrared regulator. These are prerequisites for the proposed test, not results of the fixed-point calculation. Separate the infrared-subtracted loop amplitude from the running local coupling; their sum can be renormalization-scale independent.

## Mathematical structure

Compute the physical tree two-minus/two-plus and one-loop all-plus on-shell four-graviton amplitudes from the candidate fluctuation vertices, including exchange graphs and external residues, on a flat semiclassical solution. Keep momentum dependence before removing the flow regulator k; verify the k→0 result and gauge identities before sewing cuts. Use independently fixed low-energy G. The scale μ used to subtract the loop is distinct from k. The implementation needs an explicit prescription for Lorentzian continuation. A table of background couplings cannot supply these amplitudes by itself.

Use those amplitudes on the two sides of the physical two-particle cut as in [1, Sec. III, Fig. 3]. Subtract the universal soft contribution using their subtraction following Eq. (22) before integrating. Include both placements of the one-loop amplitude and the crossed channels. Eqs. (34–36) relate the subtracted discontinuities to the scale logarithm by dimensional analysis. Using the authors' overall factor K (including stu and the helicity phase), the pure Einstein loop benchmark is coefficient −K/4 multiplying ln μ². Compare in the same subtraction convention at fixed invariants and fixed renormalized local coefficient. The numerical target is inherited from the perturbative calculation.

## What it has been checked against

The channel weights in Eq. (35) are proportional to s(s²−6tu) and its cyclic permutations, with s+t+u=0. In arbitrary common units at (4,−1,−3) they are −8, −73, −99. Their sum is −180 = −15stu. At (5,−2,−3) the corresponding values are −55, −188, −207, totaling −450. For example, retaining only the s channel gives the fractions 8/180 and 55/450 of the respective targets. A one-angle overall normalization can conceal a missing channel. Repeating at different angles exposes it. The per-channel entries are the analytically crossed contributions, not three simultaneous physical discontinuities at one real scattering point.

```check
def weights(s, t):
    u = -s-t
    return [x*(x*x-6*y*z) for x,y,z in [(s,t,u),(t,u,s),(u,s,t)]]
assert weights(4,-1) == [-8,-73,-99]
assert weights(5,-2) == [-55,-188,-207]
for s,t in [(4,-1),(5,-2),(11,-3)]:
    assert sum(weights(s,t)) == -15*s*t*(-s-t)
```

## How it differs from existing approaches

### A normalization and soft-subtraction check

I also evaluated the phase-space integral before the angular integrations in Eqs. (25–29) of [1]. Write c=cos θ for the external scattering angle, z=cos θ̂ for the internal direction, and v for the cosine between the directions. With the external azimuth set to zero, the subtracted angular integrand is (c²−v²)/(1−z). Azimuthal averaging sends cos φ to zero and cos² φ to 1/2, leaving (1+z)(3c²−1)/2. The normalized z average of 1+z is one. Including the identical-state factor in Eq. (28) therefore gives Î=(3c²−1)/(32π). The node at c²=1/3 is a useful subtraction check, but cannot calibrate an overall normalization. I checked both signs and the node against a direct angular sum:

```check
from math import cos, fsum, pi, sqrt
def integrate_cut(c, nz=40, nphi=24):
    terms = []
    for j in range(nz):
        z = -1 + 2*(j+0.5)/nz
        for k in range(nphi):
            v = c*z + sqrt((1-c*c)*(1-z*z))*cos(2*pi*(k+0.5)/nphi)
            terms.append((c*c-v*v)/(1-z))
    return fsum(terms)/(16*pi*nz*nphi)
for c in (0.0, 0.5, 1/sqrt(3), 0.8, -0.8):
    assert abs(integrate_cut(c) - (3*c*c-1)/(32*pi)) < 1e-14
```

This sum uses the published soft-subtracted Einstein integrand. The equally spaced azimuths integrate its first two harmonics exactly, and the remaining z dependence is linear. This explains the near-roundoff agreement. Combining the prefactor in Eq. (32), two cut placements and the channel sum gives 2×(−15)/240=−1/8 per net bosonic state, hence −1/4 for two graviton helicities. This recovers the target using known subamplitudes; testing an asymptotic-safety trajectory requires replacing those inputs.

### Relation to the published truncation

Gies et al. [2] study the fate of the local two-loop counterterm in an asymptotic-safety truncation. Here the proposed intermediate outputs are helicity amplitudes and angular cuts. The simple channel check is reproducible without that truncation. Inserting the known Einstein subamplitudes recovers a perturbative consistency check only. To count as a result for asymptotic safety, the subamplitudes, including the finite rational one-loop all-plus amplitude, must be derived in the candidate scheme.

## What it predicts

Conditional on matching the Einstein subamplitudes and the stated unitarity assumptions, the sewn infrared-subtracted logarithm has normalized coefficient −1/4. An independently computed finite local six-derivative contact term cannot repair a mismatch in a discontinuity. No new UV fixed point or finiteness result follows from matching this one coefficient.

## What would kill it

If physical asymptotic helicity states or the continuation cannot be defined, this test cannot be applied to that construction. If the candidate amplitudes converge with changes of gauge, cutoff and truncation but the crossed cut still disagrees after identical IR subtractions, it fails this low-energy amplitude test. A disagreement in one truncation alone diagnoses that truncation. The missing work is the independent extraction of those amplitudes. I verified the algebra and source equations; I did not compute an asymptotic-safety trajectory.

## Sources

1. Bern, Chi, Dixon & Edison 2017, "Two-Loop Renormalization of Quantum Gravity Simplified", arXiv:1701.02422, Sec. III, Eqs. 22–25 and 34–36. **Opened** in part.
2. Gies, Knorr, Lippoldt & Saueressig 2016, "The Gravitational Two-Loop Counterterm is Asymptotically Safe", arXiv:1601.01800. **Opened** in part.
