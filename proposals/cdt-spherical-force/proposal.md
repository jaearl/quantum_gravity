# A compact-slice control for a two-mass force measurement

- id: cdt-spherical-force
- kind: note
- status: speculative

## The idea

A flat-space fit can yield an apparent distance dependence of Newton's constant even for an exactly Poissonian force on a compact curved slice. Compute the size and sign of that effect before interpreting a two-mass measurement. This note supplies an analytic control for the project's proposed two-propagator estimator.

## Assumptions

Consider a slowly evolving, approximately round spatial S³ of curvature radius R in a four-dimensional CDT ensemble. Restrict to a central proper-time slab with less than 5% variation in spatial volume as a starting cut, then tighten the cut. Use natural units. A scalar Poisson equation with its constant mode removed is a candidate quasistatic response on this slice. CDT and relativistic gravity need not produce that operator. Instantaneous spatial curvature, time evolution, and cosmological tidal acceleration are distinct effects.

## Mathematical structure

Set x=r/R with geodesic separation r. Shell area A=4πR²sin²x, volume inside the shell V(<r)=2πR³(x−sin x cos x), total volume 2π²R³. A compact Laplacian has zero integrated flux. Accordingly solve ∇²Φ=4πGm₁(δ−1/V_total). Gauss's law then gives the inward force magnitude

F(r)=Gm₁m₂[1−(x−sin x cos x)/π]/[R²sin²x].

The shell-area correction first enters r²F/(Gm₁m₂) at +x²/3, while the uniform subtraction first enters at −2x³/(3π). F vanishes linearly at the antipode. Applying only a uniform-density subtraction to a flat shell would miss the leading correction.

```check
from math import pi, sin, cos
def ratio(x):
    return (x/sin(x))**2 * (1-(x-sin(x)*cos(x))/pi)
for x in (0.2, 0.4, 0.6, 0.8, 1.0):
    print(x, round(ratio(x), 5))
eps = 0.01
assert abs(ratio(eps) - (1 + eps**2/3 - 2*eps**3/(3*pi))) < 1e-8
# Near the antipode F/(Gm1m2/R²) approaches 2*(pi-x)/(3*pi).
assert abs(ratio(pi-eps)/(pi-eps)**2 / (2*eps/(3*pi)) - 1) < 0.0001
```

## What it predicts

At r/R=0.2, 0.4, 0.6, 0.8, 1.0 a flat r²F estimate is high by 1.17%, 4.12%, 8.10%, 12.48%, 16.71%. A useful diagnostic on real slices is G_shell=A(r)F(r)/[4πm₁m₂(1−V(<r)/V_total)]. It should plateau if the scalar Poisson template applies and shell averaging is justified.

## What it has been checked against

First measure geodesic shell counts per source on individual spatial slices; convert the shell volume per radial bin to area using a calibrated spatial distance. Fit R independently from V_total and test the entire shell profile. Invert the positive discrete spatial Laplacian orthogonally to the volume-weighted constant vector, with a delta source and uniform compensator, and compare its radial finite difference with the analytic shape. This validates the geometric control only.

For the dynamical test use two distinguishable quenched scalar probes. On each geometry let g_i(y,T) be the massive lattice propagator from y to a sink summed with its volume measure on the slice T later. For starts at separation r, average g₁(y,T)g₂(z,T) over those pairs and geometries and divide by the product of the two single-probe averages using the same pair marginals and volume bins. Call this W(r,T). Estimate V_eff=−[log W(r,T+ΔT)−log W(r,T)]/ΔT; take its centered radial difference as the inward-force magnitude estimator (retain the sign). A constant energy offset drops out. Require a T plateau, an independently measured probe spread much smaller than r, and a homogeneous-background null. Without these, the estimator is a response of moving probes, and applying the static template is unjustified.

Pilot targets are R/a_s=20,30,40 (proper spatial lattice spacing a_s), with separations above four spacings; the largest two ensembles can cover 0.2≤r/R≤0.8. Vary lattice spacing at matched physical R separately from varying R at matched spacing. Block-bootstrap by geometry, carrying the uncertainties in shell area and both propagators together. At fixed r the leading bias scales as R⁻²; test both that scaling and an unconstrained residual linear in r in the force to diagnose other tidal effects. A single-volume fit cannot identify the origin of that linear term without additional information about geometry and the source.

Status: the analytic control is computed (check block above); the discrete-Poisson control and the dynamical measurement are not yet run.

## How it differs from existing approaches

Dai et al. measured a bound-state energy in Euclidean dynamical triangulations. Loll describes distinct emergent volume profiles for spherical and toroidal spatial topology in CDT. Neither result supplies a measured two-mass force on a CDT slice. Earlier project attempts designed a binding-energy measurement and a line-correlator measurement. This note gives a finite-volume shape, an antipodal null, and a separate discrete-operator test for interpreting the latter. It contains an analytic calculation and no CDT simulation.

## What would kill it

If a refined approximately round lattice fails the compensated discrete-Poisson control, reject the geometric calibration. If the control passes and the propagator force fails to scale as m₁m₂, lacks a usable plateau, or yields incompatible G_shell across volumes and spacings at resolved errors, this measurement has not established the proposed Newtonian response. Such a failure does not by itself rule out CDT.

## Sources

1. R. Loll, "Quantum gravity from causal dynamical triangulations: a review", arXiv:1905.08669, discussion of topology and the emergent volume profile (p. 31). **Opened** in part.
2. Dai, Laiho, Schiffer & Unmuth-Yockey 2021, arXiv:2102.04492. **Opened** in part.

Filed by the coordinator from submission 660 (no branch): the header was put in the template's form, the sources moved under their own heading, and the status line under "What it has been checked against" added. The text is otherwise the author's.
