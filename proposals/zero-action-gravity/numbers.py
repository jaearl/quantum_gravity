"""Numbers for proposals/zero-action-gravity/proposal.md. Units: G = hbar = c = 1.

N1 = Ns(1 - 6 xi) + Nw - 4 Nv   sets the induced Newton constant: 1/G = N1/(12 pi l^2)
N2 = Ns + 3 Nw + 12 Nv          sets the induced Weyl-squared logarithm
Non-zero poles of the resummed graviton propagator: z ln z = -A, z = Q^2/mu^2
(Q Euclidean), A = 120 pi/(N2 G mu^2), mu = c/l  =>  A = 10 N1/(c^2 N2).
"""
import cmath
import math


def real_roots(A):
    """Both solutions of z ln z = -A on 0 < z < 1 (exist only for A < 1/e)."""
    if A >= 1 / math.e:
        return None
    out = []
    for lo, hi in ((1e-12, 1 / math.e), (1 / math.e, 1.0)):
        f = lambda z: z * math.log(z) + A
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if (f(lo) > 0) == (f(mid) > 0):
                lo = mid
            else:
                hi = mid
        out.append(0.5 * (lo + hi))
    return out


def complex_root(A):
    """Principal-sheet solution of z ln z = -A for A > 1/e (Newton's method)."""
    z = complex(0.3, 0.3)
    for _ in range(200):
        z -= (z * cmath.log(z) + A) / (cmath.log(z) + 1)
    return z


def report(name, Ns, Nw, Nv, xi=0.0, c=1.0):
    N1 = Ns * (1 - 6 * xi) + Nw - 4 * Nv
    N2 = Ns + 3 * Nw + 12 * Nv
    print(f"{name}: N1 = {N1:g}, N2 = {N2:g}")
    if N1 <= 0:
        print("  induced G is not positive")
        return
    l = math.sqrt(N1 / (12 * math.pi))            # in Planck lengths
    A = 10 * N1 / (c * c * N2)
    print(f"  l = {l:.3f} l_P, 1/l = {1/l:.2f} m_P, A = {A:.4f} (1/e = {1/math.e:.4f})")
    r = real_roots(A)
    if r:
        for z in r:
            print(f"  tachyon: z = {z:.5f}, Q = {math.sqrt(z)*c/l:.3f} m_P = {math.sqrt(z)*c:.3f}/l")
        print(f"  c would have to be below {math.sqrt(10*N1*math.e/N2):.2f} to remove it")
    else:
        z = complex_root(A)
        # Re p^2 = -mu^2 Re z: negative while Re z > 0, i.e. for A < pi/2
        print(f"  no real tachyon; complex pole z = {z:.3f}, |Q| = {math.sqrt(abs(z))*c:.2f}/l, "
              f"Re p^2 {'< 0' if z.real > 0 else '>= 0'} (A {'<' if A < math.pi/2 else '>='} pi/2)")


report("Standard Model", 4, 45, 12)
report("Standard Model + 3 right-handed neutrinos", 4, 48, 12)
report("SM + 3 nu_R, Higgs xi = 1/6", 4, 48, 12, xi=1 / 6)
for extra in range(0, 20):
    N1, N2 = 4 + 48 + extra - 48, 4 + 3 * (48 + extra) + 144
    if 10 * N1 / N2 > 1 / math.e:
        print(f"fewest extra Weyl fermions beyond SM + 3 nu_R with no real tachyon (c = 1): {extra}")
        report("  that content", 4, 48 + extra, 12)
        break
for extra in range(0, 20):
    N1, N2 = 4 + extra + 48 - 48, 4 + extra + 144 + 144
    if 10 * N1 / N2 > 1 / math.e:
        print(f"fewest extra real scalars instead (c = 1): {extra}")
        break
for kind, d1, d2 in (("Weyl fermions", 1, 3), ("real scalars", 1, 1)):
    for extra in range(0, 500):
        N1, N2 = 4 + extra * d1, 292 + extra * d2
        if 10 * N1 / N2 >= math.pi / 2:
            print(f"fewest extra {kind} beyond SM + 3 nu_R for A >= pi/2, so Re p^2 >= 0 (c = 1): {extra}")
            break
print(f"A >= pi/2 means N1/N2 >= pi c^2/20 = {math.pi/20:.4f} c^2")
