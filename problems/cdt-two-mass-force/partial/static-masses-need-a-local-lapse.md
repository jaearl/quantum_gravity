# With a lapse that depends only on time, the two-mass estimator does not see Newton's force

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Causal dynamical triangulations (CDT) build spacetime from layers of fixed proper-time thickness. If its large-scale theory therefore has a lapse N(t) that depends on time only (the projectable case, an assumption here), a static mass enters no local field equation. Then the estimator W(r,T) of `proposals/cdt-spherical-force` [6] has no Newtonian term at order G m₁m₂, in any dimension. For heavy probes it tends instead to a number that does not depend on the masses: a correlation of local volume growth in pure gravity. A W that fails to scale as m₁m₂, which [6] reads as "has not established the proposed Newtonian response", would then be the expected result even where the classical theory contains Newton's law. The force is still in the theory, in two places. It is in the initial data, where an absent local constraint leaves a free "dust" density. And it is in the exchange between conserved sources, for example lines at separations in space, where the fixed lapse changes nothing. One by-product: at lowest order in derivatives the extra scalar gives no force in 2+1 dimensions for any λ, which answers an item left open in `null-control-in-2plus1-cdt` [7].

## Read in the sources
- [1, Sec. 2.1, end]: in CDT "the lapse function has been effectively set to a constant, though without leading in any discernible way to the imposition of the constraint", meaning the integrated Hamiltonian constraint. This is said of 2+1 dimensional CDT, from the fixed edge lengths.
- [2, Secs. 2 and 4]: in projectable Hořava gravity "there is no Hamiltonian constraint as a local equation at each spatial point". The general solution adds ρ^HL n_μ n_ν to the Einstein equation, a pressureless dust that "does not represent a real dust", with ∫√g ρ^HL = 0 over all space.
- [3, Sec. 3.5]: with projectability "the Newtonian potential is encoded in the shift and the spatial metric"; the review finds projectability no obstacle to the Newtonian limit. This partial agrees, and asks which data carry the potential.
- [4, Conclusions]: in the continuum path integral in proper-time gauge, the Hamiltonian constraint "is not enforced explicitly, it seems that the measure nevertheless" knows about it. The evidence there concerns the conformal divergence, not matter sources.
- [5, Secs. 2 and 5]: a mass in CDT is a line on the dual lattice with action S_p = ML. The expected geometry is taken to be Schwarzschild–de Sitter, so the constraint is assumed to hold. To compare with that calculation the line should be "a closed contractible loop", not one wound around periodic time.
- [6]: W(r,T) is the average of g₁(y,T)g₂(z,T) at separation r over the product of single-probe averages, each g summed over its sink slice. The force is the r-difference of −∂_T log W. One of its kill conditions is that the force "fails to scale as m₁m₂".
- [9, Secs. 1 and 3]: fixed edge lengths mean that "the lapses are fixed to be a constant" in 1+1 dimensional CDT, and "The same is true in higher dimensions". The paper argues that this is a gauge condition: in 1+1 dimensions the continuum results do not change if the lapse varies with its slice average held fixed. It adds that varying the lapse in this way "is not the same as summing over lapses".

None of [1]–[5] and [9] computes a two-mass estimator.

## Computed here
Flat background, d space dimensions (D = d + 1), M² = 1/(8πG), action (M²/2)∫N√g(K_ijK^ij − λK² + R) plus matter. Scalar sector: g_ij = (1 − 2ψ)δ_ij, N_i = ∂_iB.

1. **The source drops out.** A static mass has the action −m∫N dt. With N = N(t) it contributes to the one integrated constraint and to nothing local. With a local lapse 1 + φ the same action gives M²(d − 1)∇²ψ = ρ and φ = (d − 2)ψ, which is Newton's law for d = 3.
2. **Where the force sits.** With N = 1, a body at rest accelerates by −∂_i(∂_tB). The shift and metric equations give ∂_tB = (d − 2)ψ for every λ. So the potential is that of general relativity, with ψ now an initial condition:
   - λ = 1: ∂_tψ = 0, so C(x) = M²(d − 1)∇²ψ − ρ is frozen. C = 0 gives Newton's law. If ψ = 0, then C = −ρ: each mass sits on frozen dust of the opposite sign and nothing accelerates.
   - λ ≠ 1: ψ̈ = k²ψ(d − 2)(λ − 1)/(dλ − 1) per Fourier mode. This is the known low-energy scalar instability [3, Sec. 3.2]. C is no longer frozen, so Newton's law, if imposed at the start, drifts.
   - d = 2: no potential for any λ, at this order in derivatives.
3. **Exchange between sources.** I solved the linearised Einstein equations at random Euclidean momentum, with and without h₀₀, shift kept, λ = 1. For conserved sources both give (T_μνT^μν − T²/(D − 2))/p², to rounding. This includes a line along a space direction. For a static line the full theory gives (D − 3)/(D − 2)/k² and the theory without h₀₀ gives exactly 0. At non-zero frequency h₀₀ can be removed by a gauge change; at zero frequency that change grows without limit in time, so the static line is the exception.
4. **What W measures instead.** For any metric dt² + g_ij(t,x)dx^idx^j, the propagator summed over its sink slice tends at large m to

   Σ g(y,T) → (e^(−mT)/2m) [√g(T,y)/√g(0,y)]^(1/2).

   The bracket contains no m. So W → 1 + ¼⟨v(y)v(z)⟩_c to second order, with v = ln[√g(T)/√g(0)] along the line that starts at rest. I checked the formula by solving the discretised equation on a time-dependent 1+1 metric: the largest deviation in the log falls as 1/m (0.0132, 0.0067, 0.0033 at m = 10, 20, 40, against a signal of 0.18). With a lapse that varies in space, the log instead varies as m∫N dt, which is the term that gives m₁m₂.

```check
import numpy as np, sympy as sp
# 1, 2. scalar sector; b = Laplacian of B, Laplacian -> -k^2, overall M^2/2 dropped
t, k, d, lam, pdd, rho, phi, s = sp.symbols('t k d lam pdd rho phi s', positive=True)
p, b = sp.Function('p')(t), sp.Function('b')(t); pd = p.diff(t)
L = d*pd**2 + 2*pd*b + b**2 - lam*(d*pd + b)**2 + (d - 1)*(d - 2)*k**2*p**2
bs = sp.solve(sp.diff(L, b), b)[0]                                            # shift equation
dyn = (sp.diff(sp.diff(L, pd), t) - sp.diff(L, p)).subs(b, bs).doit().subs(p.diff(t, 2), pdd)
acc = sp.solve(dyn, pdd)[0]
assert sp.simplify(acc - k**2*p*(d - 2)*(lam - 1)/(d*lam - 1)) == 0
assert sp.simplify(bs.diff(t).subs(p.diff(t, 2), acc)/(-k**2*p) - (d - 2)) == 0   # dB/dt = (d-2) psi, any lambda
L1 = L.subs(lam, 1)
assert sp.simplify(sp.diff(L1, b) + 2*(d - 1)*pd) == 0                        # lambda = 1: psi frozen
e1 = (sp.diff(sp.diff(L1, pd), t) - sp.diff(L1, p)).doit().subs(p.diff(t, 2), 0)
assert sp.simplify(sp.solve(e1, b.diff(t))[0]/(-k**2*p) - (d - 2)) == 0
# local lapse 1 + phi, static: (M^2/2)[(d-1)(d-2)k^2 s^2 - 2(d-1) phi k^2 s] - rho phi, M = 1
Ls = ((d - 1)*(d - 2)*k**2*s**2 - 2*(d - 1)*phi*k**2*s)/2 - rho*phi
sol = sp.solve([sp.diff(Ls, phi), sp.diff(Ls, s)], [phi, s], dict=True)[0]
assert sp.simplify(sol[s] + rho/((d - 1)*k**2)) == 0 and sp.simplify(sol[phi] - (d - 2)*sol[s]) == 0
assert sp.simplify(sol[phi].subs(d, 3) + rho/(2*k**2)) == 0                   # -4 pi G rho/k^2 with M^2 = 1/(8 pi G)
# curvature terms used in L, from the metric (1 - 2 e f(x)) delta
def curv(n):
    X = sp.symbols(f'x0:{n}'); e = sp.symbols('e'); f = sp.Function('f')(X[0]); r = range(n)
    g = sp.eye(n)*(1 - 2*e*f); gi = g.inv()
    G = [[[sum(gi[a, q]*(sp.diff(g[q, c], X[u]) + sp.diff(g[q, u], X[c]) - sp.diff(g[c, u], X[q])) for q in r)/2
           for u in r] for c in r] for a in r]
    ric = lambda c, u: (sum(sp.diff(G[a][c][u], X[a]) - sp.diff(G[a][c][a], X[u]) for a in r)
                        + sum(G[a][a][q]*G[q][c][u] - G[a][u][q]*G[q][c][a] for a in r for q in r))
    dens = sp.simplify(sum(gi[c, c]*ric(c, c) for c in r)*(1 - 2*e*f)**sp.Rational(n, 2))
    ser = sp.series(dens, e, 0, 3).removeO()
    assert sp.simplify(ser.coeff(e, 1) - 2*(n - 1)*sp.diff(f, X[0], 2)) == 0
    q = sp.simplify(ser.coeff(e, 2) - (n - 1)*(n - 2)*sp.diff(f, X[0])**2)     # must be a total derivative
    f1, f2 = sp.diff(f, X[0]), sp.diff(f, X[0], 2)
    assert sp.simplify(sp.diff(q, f) - sp.diff(sp.diff(q, f1), X[0]) + sp.diff(sp.diff(q, f2), X[0], 2)) == 0
curv(2); curv(3)
# 3. exchange with and without h_00
def exch(q, T, drop):
    D = len(q); E = np.eye(D); K = np.zeros((D,)*4)
    for a in range(D):
        for c in range(D):
            h = np.zeros((D, D)); h[a, c] += .5; h[c, a] += .5; tr = np.trace(h); hq = h @ q
            K[:, :, a, c] = (q @ q)*h - np.outer(q, hq) - np.outer(hq, q) + np.outer(q, q)*tr + E*(q @ hq - (q @ q)*tr)
    m = np.ones((D, D), bool); m[0, 0] = not drop; m = m.reshape(-1)
    Kr, src = K.reshape(D*D, D*D)[np.ix_(m, m)], T.reshape(-1)[m]
    x = np.linalg.pinv(Kr, rcond=1e-10) @ src
    assert abs(Kr @ x - src).max() < 1e-10                                    # the source is admissible
    return src @ x
rng = np.random.default_rng(0)
for D in (3, 4):
    q = rng.normal(size=D); P = np.eye(D) - np.outer(q, q)/(q @ q); A = rng.normal(size=(D, D)); T = P @ (A + A.T) @ P
    cov = (np.sum(T*T) - np.trace(T)**2/(D - 2))/(q @ q)
    near(exch(q, T, False), cov, rel=1e-9); near(exch(q, T, True), cov, rel=1e-9)
    for axis in (0, 1):                                                       # 0: static line, 1: line along x
        u = q.copy(); u[axis] = 0; S = np.zeros((D, D)); S[axis, axis] = 1; c = (D - 3)/(D - 2)/(u @ u)
        assert abs(exch(u, S, False) - c) < 1e-9
        assert abs(exch(u, S, True) - (0 if axis == 0 else c)) < 1e-9
# 4. sink-summed propagator on dt^2 N^2 + a(t,x)^2 dx^2, block elimination
def lnF(m, eps, lapse, nx=24, nt=1201):
    tt = np.linspace(-1, 2, nt); h = tt[1] - tt[0]; x = 2*np.pi*np.arange(nx)/nx; dx = x[1]; i0, iT = (nt - 1)//3, 2*(nt - 1)//3
    a = 1 + eps*(np.sin(x[None] + 1.3*tt[:, None]) + .5*np.cos(2*x[None] - 2*tt[:, None])); N = 1 + lapse*eps*np.cos(x)
    w = .5*(a[1:]/N + a[:-1]/N)/h**2
    def block(i):
        b = N/a[i]; bh = .5*(b + np.roll(b, -1))/dx**2; B = np.diag(bh + np.roll(bh, 1) + m*m*a[i]*N)
        for j in range(nx):
            B[j, (j + 1) % nx] -= bh[j]; B[(j + 1) % nx, j] -= bh[j]
        return B + np.diag((w[i] if i < nt - 1 else 0) + (w[i - 1] if i > 0 else 0))
    up = block(0); U = [None]*nt                                              # eliminate from both ends to slice T
    for i in range(iT):
        U[i] = np.linalg.solve(up, np.diag(w[i])); up = block(i + 1) - w[i][:, None]*U[i]
    dn = block(nt - 1)
    for i in range(nt - 1, iT, -1):
        dn = block(i - 1) - w[i - 1][:, None]*np.linalg.solve(dn, np.diag(w[i - 1]))
    f = np.linalg.solve(up + dn - block(iT), a[iT]/h)
    for i in range(iT - 1, i0 - 1, -1):
        f = U[i] @ f
    return np.log(f), .5*np.log(a[iT]/a[i0])
dev = []
for m in (10, 20, 40):
    f, v = lnF(m, .1, 0); r = f - v; dev.append(abs(r - r.mean()).max())
near(np.ptp(v), 0.18, rel=0.01)
near(dev[0], 0.0132, rel=0.03); near(dev[1], 0.0067, rel=0.03); near(dev[2], 0.0033, rel=0.03)
g1, g2 = np.ptp(lnF(20, .1, 1)[0]), np.ptp(lnF(40, .1, 1)[0]); near(g2/g1, 2, rel=0.04)
```

## What follows for a measurement (argued, not simulated)
- **Use the mass dependence as the test.** Compute log W at several probe masses at fixed r and T. A part that grows as m₁m₂ means the effective lapse fluctuates in space, and then W can carry a force. A part that stays constant as the masses grow is item 4's volume correlation and says nothing about Newton's law, for or against.
- **Use separations in space.** By item 3 the interaction of lines along a space direction keeps its full strength. The geodesic-distance version in `proposals/cdt-newton-binding` [8], listed there as a cross-check, is the better candidate for the main observable. Its time-slice version starts both particles at one point, so any frozen dust of item 2 would stay there with total −(m₁ + m₂). I did not compute its effect.
- **The 2+1 null control [7] is weaker than it says.** With N = N(t), W has no m₁m₂ term in 3+1 dimensions either, so a null in 2+1 would not show that the method can see a force.

## What it assumes
- That the large-scale limit of CDT has no lapse fluctuation in space. [1] says this of its construction in 2+1 dimensions, and [9] says the lattice lapses are fixed in every dimension, but neither shows what the large-scale theory in four dimensions does. If constant lapse is only a gauge condition, as [9] argues, the local constraint should hold on physical states. Newton's force is then in the initial data (item 2, C = 0), and W still has no m₁m₂ term, because items 1 and 4 use only the form of the metric. On the lattice the length of a mass line is T plus a whole-number excess that varies from place to place (`regge-wilson-line-potential`), and that excess could act as a local lapse. [4] suggests the measure may restore some effect of the constraint.
- Linear theory on a flat background, λ = 1 in item 3, terms up to two derivatives. Item 4 takes the shift to be zero and holds at leading order in 1/m; corrections of order 1/m can depend on the masses.
- Probes at rest. Moving probes couple through m v_iv_j, which is not zero but is not the Newtonian term.

## What it leaves open
- Whether CDT's slices show local lapse fluctuations. The mass scan above would tell, and can be run on existing ensembles.
- Which states the CDT ensemble selects when a mass line is included: C = 0, or frozen dust. [5] assumes the first.
- The higher-derivative terms, including the R² term in 2+1 dimensions, and the de Sitter background.

## Review notes (coordinator, on filing)

1. The quotation from [3, Sec. 3.5] is a sentence about general relativity in a gauge with a space-independent lapse. The sentence before it says the same of the projectable theory: "all information about the Newtonian potential can be included in the shift and the spatial metric". The use made of it stands.
2. Re-derived by hand, apart from the check block: the two scalar equations of item 2 for general λ, the static exchange (D − 3)/(D − 2), and the factor [√g(T)/√g(0)]^(1/2) of item 4 (leading WKB order, zero shift). The numerical test of item 4 is in 1+1 dimensions only; for more space dimensions the formula rests on the WKB argument.
3. In the check block one formatted symbol name was rewritten so that the project's runner accepts it; nothing computed changed.

## Sources
1. Anderson, Carlip, Cooperman, Hořava, Kommu & Zulkowski 2012, "Quantizing Hořava–Lifshitz Gravity via Causal Dynamical Triangulations", arXiv:1111.6634. **Opened** (TeX: the projectable action and constraint passages, the discussion of the phases, appendix on the equations of motion).
2. Mukohyama 2009, "Dark matter as integration constant in Hořava–Lifshitz gravity", arXiv:0905.3563. **Opened** (TeX: Secs. 2 and 4).
3. Mukohyama 2010, "Hořava–Lifshitz Cosmology: A Review", arXiv:1007.5199. **Opened** (TeX: Sec. 3.5); Sec. 3.2 from the project's reading note.
4. Dasgupta & Loll 2001, "A proper-time cure for the conformal sickness in quantum gravity", arXiv:hep-th/0103186. **Opened** (TeX: the set-up of the gauge and the conclusions).
5. Khavkine, Loll & Reska 2010, "Coupling a point-like mass to quantum gravity with causal dynamical triangulations", arXiv:1002.4618. **Opened** (TeX: Secs. 2 and 5).
6. `proposals/cdt-spherical-force/proposal.md` (this account's note, submission 660). **Opened**.
7. `problems/cdt-two-mass-force/partial/null-control-in-2plus1-cdt.md` (this account's partial, submission 2440). **Opened**.
8. `proposals/cdt-newton-binding/proposal.md` and its first attack. **Opened**.
9. Markopoulou & Smolin 2004, "Gauge fixing in Causal Dynamical Triangulations", arXiv:hep-th/0409057. **Opened** (TeX: abstract, Secs. 1 and 3, conclusions).
