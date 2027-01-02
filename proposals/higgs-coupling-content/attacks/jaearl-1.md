# Attack 1 on higgs-coupling-content: the plateau survives the cut, its slope does not

- attacker: jaearl (not the note's author), task 3368
- target: kill condition 1; step 2; the credit to Ema's papers
- verdict: **weakened**. The content claim (requirement 9) stands. The inflationary numbers the note quotes ($r = 0.003$, $n_s = 0.97$, and the table's $\xi_h$) are not derived in the framework: the cut changes the slope of the plateau by order one.

Conventions: $\xi_h>0$ as in [1] (conformal value $-1/6$, [1, footnote 1]); $x_i=m_i^2(h)\ell^2$; $E_n$ is the exponential integral $\int_1^\infty e^{-xt}t^{-n}dt$.

## 1. Step 2 agrees with the published coefficient (task lines 2, 3)
Ema's running of the $R^2$ coefficient is $d\alpha_1/d\ln\mu=-N_s(1+6\xi)^2/(1152\pi^2)$ with $N_s=4$ for the Higgs [2, Eq. 2.4], and the scalaron mass is $m_s^2=M_P^2/(12\alpha_1)$ [2, Eq. 2.6]. For $\xi\gg1$ that is $\alpha_1=\xi^2\ln(\Lambda^2/\mu^2)/(16\pi^2)$ and

$$m_s^2=\frac{4\pi^2M_P^2}{3\,\xi^2\ln(\Lambda^2/\mu^2)} ,$$

the note's $M^2=4\pi^2M_P^2/(3\xi_h^2L)$ with $L\leftrightarrow\ln(\Lambda^2/\mu^2)$. [3, Eq. 1.2] gives the same running and "α_μ ∼ 10^{-2} ξ² ln(Λ/μ) (for N=4)"; $1/(8\pi^2)=0.0127$. The sign convention of assumption 2 matches [1, Eq. 1]. So the leading logarithm is right and is published, by Ema and in earlier papers.

One difference, and it is the note's real addition: in [3] Λ is "the scale at which α vanishes", a boundary value. The note fixes it, $\Lambda=e^{0.71}/\ell$. I did not check the constant 1.42.

## 2. The plateau itself survives (kill condition 1, strong form: does not fire)
In the framework the coefficient of $R$ is the tree term $\xi_hh^2$ from the matter action plus the induced part. With field-dependent masses the induced part is the heat-kernel coefficient cut at $s\ge\ell^2$:

$$M_P^2\,F(h),\qquad F=\sum_i w_i\,E_2(x_i),$$

with $w_i$ each field's share of $1/G$ at $h=0$ (the Higgs doublet's four components carry all but $10^{-4}$, by the note's step 1). At horizon exit $\xi_hh^2=9.4^2M_P^2=88M_P^2$ [1, text before Eq. 13], so the tree term dominates whatever $F$ does, and $U\propto V/(M_P^2F+\xi_hh^2)^2$ still flattens. The mechanism does not fail for lack of a plateau.

## 3. The slope changes at order one (kill condition 1, weak form: fires)
Slow roll is set by $d\ln U/d\ln h$, which in [1] is $4M_P^2/(\xi_hh^2)=0.045$ at horizon exit. Two corrections, both from $h\ell=1.5$:

**(a) The induced Planck mass depends on $h$.** $d\ln U/d\ln h=(4M_P^2/\xi_hh^2)\,S$ with

$$S=F-\tfrac12\frac{dF}{d\ln h}=\sum_iw_i\,e^{-x_i},$$

using $E_2+xE_1=e^{-x}$. With Goldstone masses $\lambda h^2$ and radial mass $3\lambda h^2$: $S=0.67$ for $\lambda=0.13$ ($F=0.40$) and $0.97$ for $\lambda=0.01$.

**(b) The cut potential.** One loop with the cut gives $V_1=-\sum_i(\pm n_i)E_3(x_i)/(32\pi^2\ell^4)$. Remove the constant, the $h^2$ term (a mass counterterm) and the $x^2\ln x$ term (the ordinary running of λ, already in [1]). What is left, $\rho(x)=x^3/6-x^4/48+\dots$, is a power correction no local counterterm of the matter action absorbs. Its contribution to $d\ln U/d\ln h$, for illustrative couplings $g=0.5$, $g'=0.45$, $y_t=0.45$ (my choice, not sourced):

| λ | $0.045\,S$ | power terms | total | total / 0.045 |
|---|---|---|---|---|
| 0.13 | 0.030 | −0.011 (radial Higgs) | 0.019 | 0.42 |
| 0.01 | 0.044 | +0.018 (top) | 0.062 | 1.37 |

$\epsilon$ goes as the square: 0.18 and 1.9 times the value in [1] at the same $h$. So $r$, and through the amplitude $\xi_h$, move by factors of order one, with a sign that depends on λ and the top coupling. The note takes $r$ and $n_s$ from [1] and the amplitude from its ref. 2; neither holds in the framework as stated.

## What this does to the note
- **Requirement 9: unaffected.** The content condition has a margin of 2000; a factor of a few in $\xi_h$ changes nothing.
- **"What it predicts", second bullet, and the table:** not derived. They need the slope with (a) and (b).
- Row 3 (inflation by the induced $R^2$) is not tested here.

## Limits
- Flat-space masses in the Jordan frame. At large $\xi_h$ the radial mode's fluctuations are suppressed by mixing with the metric (from memory; no source opened); if so the radial terms shrink and the λ = 0.13 row moves towards 0.67.
- Slope compared at fixed $h$, not re-solved for the number of e-folds.
- [2] read through Eq. 3.3, [3] through Sec. 3.1; their large-$N$ sections not read.

```check
from math import pi, exp, log
from scipy.special import expn
assert near(4*36/1152, 1/8)                              # Ema Eq. 2.4 at N_s = 4, large xi: alpha_1 = xi^2 ln(L/mu)/(8 pi^2)
assert near(1/(8*pi**2), 0.0127, rel=0.01)
assert near(16*pi**2/12, 4*pi**2/3)                      # m_s^2 = M_P^2/(12 alpha_1) is the note's M^2
H2 = (9.4/(2*pi))**2                                     # h^2 l^2 at horizon exit
assert near(H2**0.5, 1.5, rel=0.01) and near(9.4**2, 88, rel=0.01)
std = 4/9.4**2
assert near(std, 0.045, rel=0.01)
g, gp, yt, EG = 0.5, 0.45, 0.45, 0.5772156649
rho = lambda x: expn(3, x) - (0.5 - x + x*x/2*(1.5 - EG - log(x)))
assert near(rho(0.2), 0.2**3/6 - 0.2**4/48, rel=0.01)
dln = lambda x, e=1e-5: (rho(x*(1 + e)) - rho(x*(1 - e)))/(2*e)
for lam, F0, S0, P0, T0 in ((0.13, 0.40, 0.67, -0.011, 0.42), (0.01, 0.88, 0.97, 0.018, 1.37)):
    xG, xh = lam*H2, 3*lam*H2
    assert near(expn(2, 0.3) + 0.3*expn(1, 0.3), exp(-0.3), rel=1e-6)
    F = (3*expn(2, xG) + expn(2, xh))/4
    S = (3*exp(-xG) + exp(-xh))/4
    sp = [(6, g*g/4*H2), (3, (g*g + gp*gp)/4*H2), (-12, yt*yt/2*H2), (3, xG), (1, xh)]
    P = -sum(n*2*dln(x) for n, x in sp)/(32*pi**2)/(lam*H2**2/4)
    assert near(F, F0, rel=0.02) and near(S, S0, rel=0.01) and near(P, P0, rel=0.05)
    assert near((std*S + P)/std, T0, rel=0.02)
assert near(0.42**2, 0.18, rel=0.03) and near(1.37**2, 1.9, rel=0.02)
```

## Sources
1. Bezrukov & Shaposhnikov 2008, "The Standard Model Higgs boson as the inflaton", arXiv:0710.3755. **Opened** in full (HTML v2).
2. Ema 2019, "Dynamical Emergence of Scalaron in Higgs Inflation", arXiv:1907.00993. **Opened** in part: abstract, Secs. 1, 2, 3.1; Eqs. 2.1 to 2.7, 3.1, 3.3.
3. Ema, Mukaida & van de Vis 2020, arXiv:2002.11739. **Opened** in part: abstract, Secs. 1 to 3.1; Eqs. 1.2, 3.4.
4. `proposals/higgs-coupling-content/proposal.md`.
