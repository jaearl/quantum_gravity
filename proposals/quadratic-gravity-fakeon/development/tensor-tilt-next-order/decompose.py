"""Decompose the Einstein-frame tensor Lagrangian of R + C^2 (+ inflaton), Anselmi-Bianchi-Piva
arXiv:2005.10293 Eq. (lt), into U (physical) + V (fakeon) with only a non-derivative UV mixing,
to first order in the slow-roll family {eps, eps', eps''} (dots = d/dt), keeping H, gamma exact.

ell = L/(a^3) with 8 pi G = 1:
  ell = u1^2 - q u0^2 - (1/m^2)[u2^2 - 2(H^2 - eps H^2/2 + q) u1^2 + q^2 u0^2]
        + (1/m^2)(S - u2 - f u1 - h u0)^2                   (extended Lagrangian, Eq. dlt)
  u = U + alpha V,  S = V + beta U                          (Eq. uU)
"""
import sympy as sp

H, m, M, q, lam = sp.symbols('H m M q lam', positive=True)
e = sp.symbols('e0:5')                      # eps, eps', eps'', eps''', eps''''
gam = 1 + 2 * H**2 / m**2

# unknown first-order corrections, linear in e0..e2 with coefficients linear in q
cs = {}
def ansatz(name):
    terms = 0
    for j in range(3):
        for p in range(2):
            c = sp.Symbol(f'{name}_{j}{p}')
            cs[c] = None
            terms += c * q**p * e[j]
    return terms

dbeta, df, dh = ansatz('b'), ansatz('f'), ansatz('h')
alpha = 1 / M**2
beta0, f0, h0 = M**2 + m**2 * gam, 3 * H, M**2 + m**2 * gam + q
beta, f, h = beta0 + lam * dbeta, f0 + lam * df, h0 + lam * dh

def D(x):
    """total time derivative of a coefficient; e's carry lam, coefficients cs are constants
    (their H-dependence would only give eps^2)."""
    x = sp.sympify(x)
    out = sp.diff(x, H) * (-lam * e[0] * H**2) + sp.diff(x, q) * (-2 * H * q)
    for j in range(4):
        out += sp.diff(x, e[j]) * e[j + 1]
    return out

U = sp.symbols('U0:3'); V = sp.symbols('V0:3')
u0 = U[0] + alpha * V[0]; u1 = U[1] + alpha * V[1]; u2 = U[2] + alpha * V[2]
S = V[0] + beta * U[0]
E = lam * e[0]
ell = (u1**2 - q * u0**2 - (u2**2 - 2 * (H**2 - E * H**2 / 2 + q) * u1**2 + q**2 * u0**2) / m**2
       + (S - u2 - f * u1 - h * u0)**2 / m**2)
ell = sp.expand(ell)

def Dp(c):              # d/dt(a^3 c)/a^3
    return D(c) + 3 * H * c

basis = {}
def add(key, c):
    basis[key] = basis.get(key, 0) + c

def red(A, B, c):
    """reduce c * A * B, A/B = ('U'|'V', order) by parts, into the canonical basis"""
    if c == 0:
        return
    (fa, oa), (fb, ob) = A, B
    if fa == fb:
        lo, hi = sorted([oa, ob])
        if (lo, hi) in ((1, 1), (0, 0), (2, 2)):
            add((fa + str(lo), fa + str(hi)), c)
        elif (lo, hi) == (1, 2):
            red((fa, 1), (fa, 1), -Dp(c) / 2)
        elif (lo, hi) == (0, 1):
            red((fa, 0), (fa, 0), -Dp(c) / 2)
        elif (lo, hi) == (0, 2):
            red((fa, 1), (fa, 0), -Dp(c)); red((fa, 1), (fa, 1), -c)
        return
    if fa == 'V':
        A, B = B, A
    ou, ov = A[1], B[1]
    if (ou, ov) in ((1, 1), (1, 0), (0, 0), (2, 1), (2, 2)):
        add(('U' + str(ou), 'V' + str(ov)), c)
    elif (ou, ov) == (2, 0):
        red(('U', 1), ('V', 0), -Dp(c)); red(('U', 1), ('V', 1), -c)
    elif (ou, ov) == (0, 1):
        red(('U', 0), ('V', 0), -Dp(c)); red(('U', 1), ('V', 0), -c)
    elif (ou, ov) == (0, 2):
        red(('U', 0), ('V', 1), -Dp(c)); red(('U', 1), ('V', 1), -c)
    elif (ou, ov) == (1, 2):
        red(('U', 1), ('V', 1), -Dp(c)); red(('U', 2), ('V', 1), -c)

vars_ = [('U', i) for i in range(3)] + [('V', i) for i in range(3)]
sym = {('U', i): U[i] for i in range(3)} | {('V', i): V[i] for i in range(3)}
poly = sp.Poly(ell, *[sym[v] for v in vars_])
for mon, c in poly.terms():
    fac = [v for v, p in zip(vars_, mon) for _ in range(p)]
    red(fac[0], fac[1], c)

def first_order(x):
    x = sp.expand(x)
    x0 = x.subs(lam, 0)
    x1 = sp.diff(x, lam).subs(lam, 0)
    x1 = x1.subs({ej: 0 for ej in e[3:]})
    return sp.simplify(x0), sp.expand(x1)

res = {k: first_order(v) for k, v in basis.items()}
for k in sorted(res):
    print(k, 'order0:', sp.factor(res[k][0]))

# conditions: no U1V1, U1V0, U2V1 mixing, at first order, for every power of q and each e_j
eqs = []
for key in [('U1', 'V1'), ('U1', 'V0'), ('U2', 'V1')]:
    if key in res:
        p = sp.Poly(res[key][1], q, *e[:3])
        eqs += list(p.coeffs())
sol = sp.solve(eqs, list(cs), dict=True)
print('solutions:', len(sol))
sol = sol[0]
free = [c for c in cs if c not in sol]
print('free:', free)
solfree = dict(sol)
sol = {k: v.subs({c: 0 for c in free}) for k, v in sol.items()} | {c: 0 for c in free}
for c in sorted(sol, key=str):
    if sol[c] != 0:
        print(c, '=', sp.factor(sol[c]))

K0, K1 = res[('U1', 'U1')]; P0, P1 = res[('U0', 'U0')]
K1 = sp.factor(K1.subs(sol)); P1 = sp.expand(P1.subs(sol))
s0, s1 = res[('U0', 'V0')]
print('K =', sp.factor(K0), '+', K1)
print('-P =', sp.factor(P0), '+', sp.factor(P1))
print('sigma-term:', sp.factor(s0), '+', sp.factor(s1.subs(sol)))

# --- check against the source (Eq. fis, sigma, st) with its choice of h, eps' = eps'' = 0
hsrc = {sp.Symbol('h_00'): H**2 * (m**2 - 4 * H**2) / (m**2 * gam)}
sol2 = {k: sp.sympify(v).subs(hsrc).subs({c: 0 for c in free}) for k, v in solfree.items()} | hsrc | {c: 0 for c in free if c not in hsrc}
Ks = sp.simplify((res[('U1', 'U1')][1].subs(sol2)).subs({e[1]: 0, e[2]: 0}))
Ps = sp.simplify((res[('U0', 'U0')][1].subs(sol2)).subs({e[1]: 0, e[2]: 0}))
Ss = sp.simplify((res[('U0', 'V0')][1].subs(sol2)).subs({e[1]: 0, e[2]: 0}))
print('source check: K1 =', Ks, '; P1 - 4 e q H^2/(m^2 gam) =', sp.simplify(Ps - 4 * e[0] * q * H**2 / (m**2 * gam)))
# source: (8piG) L'/(a^3 gam) has 2 sigma/(m^2 M^2) UV with sigma gam = eps H^2 (m^2 - 4H^2 + 4k^2/(gam a^2))
print('sigma check:', sp.simplify(Ss - gam * 2 * (e[0] * H**2 * (m**2 - 4 * H**2 + 4 * q / gam) / gam) / (m**2 * M**2)))
full = {}
for nm, key in (('K', ('U1', 'U1')), ('P', ('U0', 'U0')), ('C', ('U0', 'V0'))):
    full[nm] = sp.factor(res[key][1].subs(sol2))
    print(nm, '1st order (source h) =', full[nm])
print('--- sol2')
for c in sorted(sol2, key=str):
    v = sp.factor(sp.sympify(sol2[c]))
    if v != 0:
        print(c, '=', v)

# --- the source's exact split, Eqs. 3.14 and 3.15: constant H0, no expansion in eps
H0 = sp.symbols('H0', positive=True)
basis.clear()
bx, fx, hx = M**2 + m**2 + 2 * H0**2, 3 * H, M**2 + m**2 + H0**2 + H**2 * (1 + e[0]) + q
Sx = V[0] + bx * U[0]
ellx = sp.expand(u1**2 - q * u0**2 - (u2**2 - 2 * (H**2 - e[0] * H**2 / 2 + q) * u1**2 + q**2 * u0**2) / m**2
                 + (Sx - u2 - fx * u1 - hx * u0)**2 / m**2)
for mon, c in sp.Poly(ellx, *[sym[v] for v in vars_]).terms():
    fac = [v for v, p in zip(vars_, mon) for _ in range(p)]
    red(fac[0], fac[1], c.subs(lam, 1))
bx_ = {k: sp.simplify(sp.expand(v).subs(lam, 1)) for k, v in basis.items()}
gx = 1 + 2 * H0**2 / m**2; E0, E1, E2 = e[:3]
sgx = ((1 + E0) * (1 - 2 * E0) * (1 - 3 * E0) * H**4 + E1 * (1 - 6 * E0) * H**3
       + (m**2 * (1 + E0) + E2 + 4 * E0 * q) * H**2 - H0**2 * (H0**2 + m**2)) / gx
om2 = hx - M**2 - sgx / m**2 - m**2 * gx; Om2 = hx - M**2 + sgx / m**2
target = {('U1', 'U1'): gx, ('U0', 'U0'): -gx * om2, ('V1', 'V1'): -gx / M**4, ('V0', 'V0'): gx * Om2 / M**4,
          ('U0', 'V0'): 2 * gx * sgx / (m**2 * M**2)}
print('exact split (zeros):', {k: sp.simplify(bx_.get(k, 0) - target.get(k, 0)) for k in set(bx_) | set(target)})
