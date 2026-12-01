"""Logarithmic coefficient of Schwarzschild entropy for a given light particle content.

Formula: Sen 2012 (arXiv:1205.0971), Eqs. 1.2 and 1.5, in four dimensions:
    S = A/4 + (C_local - 3) ln a + ...
    C_local = (2 nS - 26 nV + 7 nF - (233/2) n32 + 424) / 90
with nS real scalars, nV vectors, nF Dirac fermions, n32 spin-3/2 fields.
Here fermions are counted as Weyl/Majorana fields, each half a Dirac field.

Run:  python proposals/log-neutral-spectrum/coefficient.py
"""
from fractions import Fraction as F


def c_local(n_scalar: int, n_vector: int, n_weyl: int, n_gravitino: int = 0) -> F:
    return (2 * n_scalar - 26 * n_vector + F(7, 2) * n_weyl - F(233, 2) * n_gravitino + 424) / F(90)


CASES = {
    "graviton only": (0, 0, 0),
    "graviton + photon": (0, 1, 0),
    "+ 3 Majorana neutrinos": (0, 1, 3),
    "+ 3 Dirac neutrinos": (0, 1, 6),
    "Standard Model (4 scalars, 12 vectors, 45 Weyl)": (4, 12, 45),
    "Standard Model + 3 right-handed neutrinos": (4, 12, 48),
    "+ one vector and a second Higgs doublet (8, 13, 48)": (8, 13, 48),
}

if __name__ == "__main__":
    for name, content in CASES.items():
        delta = c_local(*content) - 3
        print(f"{name}: C_local - 3 = {delta} = {float(delta):+.4f}")

    # Smallest additions to the Standard Model that make C_local = 3 exactly.
    target = F(-15, 2)   # -154 minus the Standard Model's -146.5
    found = [
        (s, v, w)
        for v in range(0, 4)
        for w in range(0, 25)
        for s in range(0, 25)
        if 2 * s - 26 * v + F(7, 2) * w == target
    ]
    found.sort(key=sum)
    print("smallest additions (scalars, vectors, Weyl):", found[:5])
