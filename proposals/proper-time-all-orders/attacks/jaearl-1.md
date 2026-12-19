# Attack 1 on proper-time-all-orders: the fluctuation's self-energy is not transverse once charged lines are cut

- attacker: jaearl (not the note's author; my other attack on this note, `jaearl-2.md`, is on requirement 11 and unitarity)
- target: kill condition 1, and kill condition 3
- verdict: **weakened** (outcome needs-change, route inconsistency)

## What was tested
The note's rule: "Every internal line is G_ℓ = ∫_{ℓ²}^∞ ds e^{−sΔ}", "Vertices are those of the matter action and of the induced action", and "Nothing new is added at any order". Its kill condition 1: "If the two-loop self-energy of the induced graviton is not transverse, the rule is inconsistent."

I did not compute the graviton. I took the simplest model the task allows: scalar electrodynamics, a massless complex scalar φ and a photon in Feynman gauge, Euclidean, every line $G_\ell(k)=e^{-\ell^2k^2}/k^2$, vertices $e(2p+k)_\mu$ and $2e^2\delta_{\mu\nu}$ unchanged. Transversality, $q_\mu\Pi_{\mu\nu}(q)=0$, with regularity at $q=0$ requires $\Pi_{\mu\nu}(0)=0$. So one number decides it.

## Result 1: the tree identity fails for a cut line (derived)
Transversality at any order rests on $q_\mu(2p+q)_\mu = G^{-1}(p+q)-G^{-1}(p)$. The left side is $(p+q)^2-p^2$. With a cut line the right side is $(p+q)^2e^{\ell^2(p+q)^2}-p^2e^{\ell^2p^2}$. They differ at order $\ell^2$. A cut photon line alone does no harm: the photon is neutral.

## Result 2: one loop, to show the mechanism (computed)
The scalar loop cut as a whole, which is the note's leading order, gives $\Pi_{\mu\nu}(0)=0$: the seagull $2/(16\pi^2\ell^2)$ cancels the bubble. With each of the bubble's two lines cut separately the bubble is $1/(32\pi^2\ell^2)$ and

$$\Pi_{\mu\nu}(0)=\frac{3e^2}{32\pi^2\ell^2}\,\delta_{\mu\nu}.$$

The difference is the region $s_1+s_2\ge\ell^2$ against $s_1,s_2\ge\ell^2$. The second is what the rule does to every charged line inside a higher diagram.

## Result 3: two loops under the rule (computed)
The order-$e^4$ self-energy at $q=0$ is the second derivative, with respect to a constant field $A$ attached by the rule's vertices, of the two-loop vacuum energy

$$W_2=\tfrac12\int_k D_{\mu\nu}(k)\int_p\big[2\delta_{\mu\nu}S(p)-(2p+k)_\mu(2p+k)_\nu S(p)S(p+k)\big].$$

If $A$ enters covariantly, $S=G_\ell((p+A)^2)$, a shift of $p$ removes it and the result is zero. Under the rule it enters as $G_\ell\to G_\ell-(2p\cdot A+A^2)G_\ell^2+(2p\cdot A)^2G_\ell^3$. The difference is governed by $h=G_\ell^2+G_\ell'$ and $j=G_\ell^3-\tfrac12G_\ell''$, both zero for $1/k^2$ and non-zero for a cut line. Integrating:

$$\Pi^{(2)}_{\mu\nu}(0)=-2.55\times10^{-4}\,\frac{e^4}{\ell^2}\,\delta_{\mu\nu}\approx-\frac{6.4\,e^4}{(16\pi^2)^2\ell^2}\,\delta_{\mu\nu}.$$

It is not zero, it is of the size of the cutoff, and it is not a higher-order artefact that some other diagram at the same order cancels: every diagram of that order is in $W_2$. With the scalar lines uncut and only the photon cut, the same code gives zero.

## Result 4: kill condition 3 is the same failure (derived)
The response to one constant field is 0 if the field is put in the background (covariant heat kernel) and $\tfrac12\Pi^{(2)}A^2$ if it is put in the fluctuation. The rule's answers depend on the split.

## What the literature says
- Kleppe & Woodard's regulated propagator is the note's line: $E=\exp[F/2\Lambda^2]$ (Eq. 2.2), smeared propagator $\propto\int_1^\infty d\tau\,\exp(\tau F/\Lambda^2)/\Lambda^2$ (Eq. 2.14a), with $\ell^2=1/\Lambda^2$. They do not keep the old vertices. The action gains "an infinite series of interaction terms" (after Eq. 2.7), and the symmetry becomes "neither linear nor local" (after Eq. 3.7). The quantum theory has it "if and only if a suitable measure factor can be found" (Sec. 2). The abstract gives that factor for pure Yang-Mills "at order g^2" only.
- Litim & Pawlowski: proper-time flows "deviate from standard perturbation theory at the first non-trivial order, i.e. two loop" (Sec. I). That is a flow, not this rule; it shows only that proper-time cutting beyond one loop is known not to be automatic.

## Verdict
Weakened. The rule as written is inconsistent in the simplest gauge theory, by the note's own criterion. A known repair exists, but it adds vertices at every order and a measure factor not known beyond lowest order, so "nothing new is added" and the count of inputs do not survive it. My judgment: gravity is worse than this model, since every line, the metric's included, is charged under the symmetry.

## Not done, and limits
- No graviton diagram. Scalar electrodynamics stands in for it.
- Only $q=0$, Feynman gauge, massless scalar. The number will depend on these; a non-zero value in one gauge is enough for the inconsistency.
- A photon with a Maxwell kinetic term was used, not one induced by $N$ scalars.
- I did not find a paper that states the per-line result above; the two papers were read in part.

```check
import numpy as np
from math import pi
assert near(2/(16*pi**2) - 1/(32*pi**2), 3/(32*pi**2))          # one loop, each line cut (l = 1)
n, P = 60, 14.0
xg, wg = np.polynomial.legendre.leggauss(n)
r, wr = 0.5*P*(xg + 1), 0.5*P*wg
th, wt = 0.5*pi*(xg + 1), 0.5*pi*wg
p, k, t = np.meshgrid(r, r, th, indexing='ij')
meas = (2*pi**2*p**3)*(4*pi*k**3*np.sin(t)**2)/(2*pi)**8 * wr[:, None, None]*wr[None, :, None]*wt[None, None, :]
x = p*p; y = p*p + k*k + 2*p*k*np.cos(t); pq = x + p*k*np.cos(t)   # p^2, (p+k)^2, p.(p+k)
VV = 4*pq + k*k                                                   # (2p+k)^2
def pi2(cut):
    if cut:
        G = lambda u: np.exp(-u)/u
        G1 = lambda u: -(1 + 1/u)*np.exp(-u)/u
        G2 = lambda u: (1 + 2/u + 2/u**2)*np.exp(-u)/u
    else:                                                         # uncut massive scalar, m = 1
        G = lambda u: 1/(u + 1); G1 = lambda u: -1/(u + 1)**2; G2 = lambda u: 2/(u + 1)**3
    h = lambda u: G(u)**2 + G1(u)
    j = lambda u: G(u)**3 - 0.5*G2(u)
    D2 = lambda u: -4*h(u) + 4*u*j(u)                             # second-order line difference, A_mu A_nu -> delta
    T = 8*D2(x) - VV*(D2(x)*G(y) + G(x)*D2(y)) - 4*VV*pq*h(x)*h(y) \
        + 4*VV*pq*(h(x)*G1(y) + G1(x)*h(y)) + 8*((x + pq)*h(x)*G(y) + (y + pq)*G(x)*h(y))
    return 0.25*float((np.exp(-k*k)/(k*k)*T*meas).sum())          # Pi(0) = (1/4) d^2 W_2 / dA_mu dA_mu
val = pi2(True)
assert near(val, -2.55e-4, rel=0.01)
assert near(val*(16*pi**2)**2, -6.4, rel=0.02)
assert abs(pi2(False)) < 1e-12                                    # only the photon cut: transverse at q = 0
```

## Sources
1. Kleppe & Woodard 1992, "Nonlocal Yang-Mills", arXiv:hep-th/9203016. **Opened**: abstract and the text through Sec. 3 (to about Eq. 3.15), arXiv HTML v1; the rest not read.
2. Litim & Pawlowski 2002, "Completeness and consistency of renormalisation group flows", arXiv:hep-th/0202188. **Opened**: abstract and Secs. I to III.3 in part, arXiv HTML v2; the rest not read.
3. `proposals/proper-time-all-orders/proposal.md` (the note attacked).
