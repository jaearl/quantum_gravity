# Attack: can the light-ring estimate be trusted for the 220 mode?

- proposal: rotating-ringdown-estimate
- outcome: needs-change
- route: no-prediction

## What the proposal says
"Eikonal correspondence: ω ≈ mΩ_c − i(n + ½)λ … For the 220 mode it is a rough guide." "What it would take to see 2%: BR: w ≈ 0.016 … 12 km. Hayward: L² ≈ 0.054M², L ≈ 22 km." "Degeneracy … At least a second mode, or the whole signal, is needed. This weakens the 2% above (judgment)." "Can current data see it? … With a free length: yes at 10–20 km, under the test-field, eikonal and no-degeneracy assumptions."

## 1. The table: confirmed
The script, run unchanged, gives all twelve coefficients (0.278, 0.408; 1.18, 2.71; 1.56, 3.96; 0.074, 0.148; 0.359, 0.964; 0.484, 1.40) and the Kerr light ring r = 2.05018 at a = 0.68. Without linearising, w = 0.016 gives δf/f = +2.0%, δτ/τ = +5.1%; L² = 0.054 gives +2.1%, +6.3%. So the damping-time coefficients are 20% low at the sizes the proposal quotes; the frequencies are fine.

## 2. The eikonal step in Kerr: held for frequency, weaker for damping
I computed the exact 220 mode with Leaver's continued fractions (s = −2; my code). It reproduces [1]'s Table 2 at spins 0, 0.6 and 0.7 (0.3737 − 0.0890i, 0.4940 − 0.0838i, 0.5326 − 0.0808i) to all printed digits. At a = 0.68: Mω = 0.52398 − 0.08151i.

| a = 0.68 | Light ring | Exact | Error |
|---|---|---|---|
| Mω_R (2Ω_c) | 0.5532 | 0.5240 | +5.6% |
| −Mω_I (λ/2) | 0.0878 | 0.0815 | +7.8% |
| d ln f / da | 0.803 | 0.798 | +0.7% |
| d ln τ / da | 0.485 | 0.419 | +16% |

The absolute errors (6–8%) exceed the 2% being estimated, but the proposal uses only fractional shifts. The one deformation where exact answers exist, a change of spin, shows the light ring tracks the fractional frequency shift to 1% and the damping-time shift to 16%. That supports the frequency column and puts roughly ±20% on the damping column. It does not test the m(r) deformation itself: [2] finds the light-ring link fails for gravitational modes in Einstein–Lovelock theory, so it is a property of the perturbation equations, which the proposal lacks.

## 3. Degeneracy: within its own approximation the estimate predicts nothing
Using the exact Kerr derivatives above (and f ∝ 1/M, τ ∝ M), a shift (δf/f, δτ/τ) is reproduced by Kerr with

δa = (δf/f + δτ/τ)/(0.798 + 0.419), δM/M = 0.798 δa − δf/f.

| Case | δf/f, δτ/τ | Same 220 mode as Kerr with |
|---|---|---|
| BR, w = 0.016 | +2.0%, +5.1% | δa = +0.059, δM/M = +2.6% |
| Hayward, L² = 0.054 | +2.1%, +6.3% | δa = +0.070, δM/M = +3.4% |

So a ringdown-only 220 measurement cannot see either case at any precision. The proposal's remedy, "a second mode", fails in its own approximation: assumption 3 gives every l = m mode and overtone from the same two numbers Ω_c and λ, and Kerr's (M, a) can match any nearby pair, so 330, 440 and 221 are re-read by the same δM, δa. What can break it is (a) M and a known independently, from the inspiral, to better than about 3% and 0.06, in a theory where the inspiral is also computed; (b) modes with l ≠ m, which need non-equatorial orbits the script does not compute; or (c) corrections beyond the eikonal limit, which need the missing equations. The library entry's 2% is a whole-signal number, route (a), and the proposal has no inspiral.

## 4. The metric: a solution only with invented matter
The m(r) form with Hayward's m(r) is the metric of [3], built by the Newman–Janis algorithm. [3] says it is "not a solution of Einstein's vacuum equations" but of Einstein's equations "with an exotic matter field", and that the weak energy condition "is violated for a≠0" (Secs. I, III, VI). [4] finds that applying the algorithm outside general relativity "introduces pathologies in the resulting axially-symmetric metric". The proposal already labels the metric "model, not derived"; this holds, but it should cite both.

## How fatal
Needs a stated change; not dead. The Planck-scale conclusion (invisible by 25 to 78 orders) is untouched. To change: withdraw "yes at 10–20 km" and the 12 km and 22 km figures as sensitivities of ringdown data, or state them as requiring independently known M and a at the levels above; replace "a second mode" in item 4 with "a mode with l ≠ m, or independent M and a"; give the damping coefficients ±20%; cite [3] and [4].

## Tried, without result
- Looking for an error in the script or light-ring formulae: none.
- Showing the eikonal fractional frequency shift fails in Kerr: it holds to 1%.
- An exact gravitational spectrum for a rotating m(r) metric to compare with: none exists without field equations; not searched beyond the first attack.
- GW250114's independent uncertainty on remnant M and a: not looked up.
- [1]'s fitting formulae: not reached; Table 2 used instead.

## Sources
1. Berti, Cardoso & Will 2006, arXiv:gr-qc/0512160v2, Appendix E, Table 2. **Opened** in part.
2. Konoplya & Stuchlík 2017, arXiv:1705.05928. **Abstract opened.**
3. Bambi & Modesto 2013, arXiv:1302.6075v2, abstract, Secs. I, III, VI. **Opened** in part.
4. Hansen & Yunes 2013, arXiv:1308.6631. **Abstract opened.**

## Script (added to the proposal's; Leaver 1985 recurrences, units 2M = 1)
```python
import mpmath as mp
def cf(al,be,ga,N=400):
    f=0
    for n in range(N,0,-1): f=ga(n)*al(n-1)/(be(n)-f)
    return be(0)-f
def eqs(w,A,a,s=-2,m=2):
    k1=mp.mpf(abs(m-s))/2;k2=mp.mpf(abs(m+s))/2;i=mp.mpc(0,1)
    aa=lambda n:-2*(n+1)*(n+2*k1+1)
    ab=lambda n:n*(n-1)+2*n*(k1+k2+1-2*a*w)-(2*a*w*(2*k1+s+1)-(k1+k2)*(k1+k2+1))-(a*a*w*w+s*(s+1)+A)
    ag=lambda n:2*a*w*(n+k1+k2+s)
    b=mp.sqrt(1-4*a*a);q=w/2-a*m
    c0=1-s-i*w-2*i/b*q;c1=-4+2*i*w*(2+b)+4*i/b*q;c2=s+3-3*i*w-2*i/b*q
    c3=w*w*(4+2*b-a*a)-2*a*m*w-s-1+(2+b)*i*w-A+(4*w+2*i)/b*q
    c4=s+1-2*w*w-(2*s+3)*i*w-(4*w+2*i)/b*q
    return (cf(aa,ab,ag),
            cf(lambda n:n*n+(c0+1)*n+c0,lambda n:-2*n*n+(c1+2)*n+c3,lambda n:n*n+(c2-3)*n+c4-c2+2))
g=(mp.mpc(0.7473,-0.1779),mp.mpc(4,0))
for j in (0,.1,.2,.3,.4,.5,.6,.67,.68,.69,.7):   # M*omega = w/2
    g=mp.findroot(lambda w,A:eqs(w,A,mp.mpf(j)/2),g); print(j,g[0]/2)
```
