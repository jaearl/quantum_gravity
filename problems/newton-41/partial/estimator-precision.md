# The precision the four-momentum estimator needs: noise amplification, the best spacing and the q² bias

- kind: step
- status: speculative
- by: jaearl

**Claim.** The four-momentum estimator of [four-momentum-estimator](four-momentum-estimator.md) (status: reviewed) cancels the Newton term $A/q^2$ exactly, but not its errors. If each kernel value $F(2^k q)$ carries an independent error equal to a fraction $\varepsilon$ of the Newton term at that transfer, the estimate of the log coefficient $D$ has error $0.529\,\varepsilon\,|A|/q^2$. To see the Einstein value $D = 8.2\,G^2 m_1 m_2$ at three standard deviations, each kernel value must be known to

$$\varepsilon \le 6.4\times10^{-3}\,(Q_{\max}/M_P)^2,$$

where $Q_{\max} = 8q$ is the largest transfer used and $M_P = G^{-1/2}$. With $Q_{\max} = 0.1\,M_P$ that is $\varepsilon \le 6.4\times10^{-5}$. Changing the spacing ratio from 2 helps little: the best ratio at fixed $Q_{\max}$ is 2.27, which allows only 4% more error. The leftover $c_2 q^2$ term of the kernel shifts the estimate by $75.7\,c_2 q^2$ (ratio 2), the source of the small biases quoted in the earlier file. Every number is a calculation from the earlier file's kernel and Fourier convention; nothing is measured.

## Set-up (from the earlier file, not re-derived here)

Kernel $F(q) = A/q^2 + B/q + C + D\ln(q^2/\mu^2) + c_2 q^2 + \dots$, with $A = -4\pi G m_1 m_2$ (Newton) and $D = (41/5)\,G^2 m_1 m_2 = 8.2\,G^2 m_1 m_2$, the value whose Fourier transform gives the $41/(10\pi)$ term of the Bjerrum-Bohr, Donoghue and Holstein potential with the transform of $\ln q^2$ equal to $-1/(2\pi r^3)$, as the earlier file states. Units $\hbar = c = 1$.

For a ratio $\rho$ and $T f(q) = f(\rho q)$, the estimator is $\hat D = \sum_{k=0}^{3} w_k F(\rho^k q)/N$, with $w_k$ the coefficients of $(T - \rho^{-2})(T - \rho^{-1})(T - 1)$ and $N = \sum_k w_k\,2k\ln\rho$ its response to $\ln q^2$. For $\rho = 2$: $w = (-1/8, 7/8, -7/4, 1)$ and $N = (3/4)\ln 2 = 0.520$, as in the earlier file. The $\mu$ dependence drops out because $\sum_k w_k = 0$.

## Derived

1. **Independent errors.** With errors $\sigma_k = \varepsilon |A|/(\rho^k q)^2$ (a fixed fraction of the Newton term, which dominates $F$ when $G m q \ll 1$),
$$\sigma_{\hat D} = \frac{\varepsilon|A|}{q^2}\,\frac{\sqrt{\sum_k (w_k \rho^{-2k})^2}}{|N|} = 0.529\,\frac{\varepsilon|A|}{q^2}\quad(\rho = 2).$$
The weight on the smallest transfer dominates: its error is the largest and it enters with weight 1/8. With equal absolute errors instead, the factor is $\sqrt{\sum w_k^2}/|N| = 4.23$.
2. **Required precision.** Setting $\sigma_{\hat D} = D/3$ gives $\varepsilon = (D/|A|)\,q^2/(3 \times 0.529)$ with $D/|A| = 8.2\,G/(4\pi)$; in terms of $Q_{\max} = \rho^3 q$ this is $6.4\times10^{-3}\,(Q_{\max}/M_P)^2$.
3. **Spacing.** At fixed $Q_{\max}$ a larger ratio lowers the amplification but pushes the smallest transfer down as $\rho^{-3}$, where the log term is a smaller fraction of the Newton term. The allowed $\varepsilon$, in units of $(Q_{\max}/M_P)^2$: $3.5\times10^{-3}$ ($\rho = 1.5$), $6.4\times10^{-3}$ (2), $5.8\times10^{-3}$ (3), $3.9\times10^{-3}$ (4); maximum $6.7\times10^{-3}$ at $\rho = 2.27$. Ratio 2 is within 4% of the best.
4. **The $q^2$ residual.** The estimator does not null $c_2 q^2$: it returns $\hat D = D + b\,c_2 q^2$ with $b = \sum_k w_k \rho^{2k}/N = 75.7$ for $\rho = 2$. This reproduces the earlier file's synthetic test (kernel term $0.1\,q^2$): $75.7 \times 0.1 \times 10^{-4} = 7.6\times10^{-4}$ at $q = 0.01$, against its $8.20076 - 8.2$.
5. **Common normalisation.** An error that multiplies all four values by the same factor $(1+\delta)$ gives $\hat D = (1+\delta) D$: it is not amplified, because the $A$ term is nulled whatever its size. So the demanding requirement is on the point-to-point (uncorrelated) part of the errors, and on $G$: the ratio $D/(G^2 m_1 m_2)$ carries twice the relative error of $G$.

## Assumed

- The kernel's error at each transfer scales with the Newton term there (true when $|A|/q^2$ dominates $|B|/q$, i.e. $G(m_1+m_2) q \ll 1$, which the earlier file's scale hierarchy already requires).
- Uncorrelated errors between the four transfers. Positive correlations between neighbouring transfers reduce $\sigma_{\hat D}$; the full covariance should be propagated, as the earlier file says. The figure here is the uncorrelated case.
- A three-standard-deviation target, chosen for definiteness; the requirement scales linearly with it.

## Argued, not shown

A point-to-point precision of $10^{-4}$ or better on a reconstructed scattering kernel is a demanding target for any lattice calculation; whether a CDT reconstruction could reach it is not addressed here, and no lattice precision is quoted.

## Left open

The size of $c_2$ in a lattice kernel (it sets the bias of item 4 and so how small $q$ must be, against item 2, which wants $q$ large); the full covariance; whether a fit with more transfers beats the four-point null.

```check
import math
import numpy as np

def setup(rho):
    p = np.poly1d([1, -rho**-2]) * np.poly1d([1, -1/rho]) * np.poly1d([1, -1])
    w = p.coeffs[::-1]
    k = np.arange(4)
    N = float(np.sum(w * 2 * k * math.log(rho)))
    return w, k, N

w, k, N = setup(2)
assert np.allclose(w, [-0.125, 0.875, -1.75, 1.0])
near(N, 0.75 * math.log(2), rel=1e-9)
near(N, 0.520, rel=0.01)

amp_rel = math.sqrt(float(np.sum((w / 2.0**(2 * k))**2))) / abs(N)
near(amp_rel, 0.529, rel=0.01)
amp_abs = math.sqrt(float(np.sum(w**2))) / abs(N)
near(amp_abs, 4.23, rel=0.01)

D_over_A = 8.2 / (4 * math.pi)   # in units of G = 1/M_P^2
def eps_req(rho):
    w, k, N = setup(rho)
    amp = math.sqrt(float(np.sum((w / rho**(2 * k))**2))) / abs(N)
    return D_over_A / (3 * amp) / rho**6   # units (Qmax/M_P)^2
near(eps_req(2), 6.4e-3, rel=0.01)
near(eps_req(2) * 0.1**2, 6.4e-5, rel=0.01)
near(eps_req(1.5), 3.5e-3, rel=0.02)
near(eps_req(3), 5.8e-3, rel=0.01)
near(eps_req(4), 3.9e-3, rel=0.02)

from scipy.optimize import minimize_scalar
best = minimize_scalar(lambda r: -eps_req(r), bounds=(1.2, 5), method='bounded')
near(best.x, 2.27, rel=0.01)
near(eps_req(best.x), 6.7e-3, rel=0.01)
near(eps_req(best.x) / eps_req(2), 1.04, rel=0.01)

b = float(np.sum(w * 4.0**k)) / N
near(b, 75.7, rel=0.01)
near(b * 0.1 * 0.01**2, 8.20076 - 8.2, rel=0.01)

# the estimator applied to a synthetic kernel with only the log and q^2 terms
q = 0.01
F = lambda x: -2 / x**2 + 3 / x + 4 + 8.2 * math.log(x**2) + 0.1 * x**2
est = sum(wi * F(2**i * q) for i, wi in enumerate(w)) / N
near(est, 8.20076, rel=1e-5)

# common normalisation factor scales D only
est2 = sum(wi * 1.01 * F(2**i * q) for i, wi in enumerate(w)) / N
near(est2 / est, 1.01, rel=1e-9)
near(41 / 5, 8.2, rel=1e-12)
```
