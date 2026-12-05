"""Local heat-kernel (Seeley-DeWitt) coefficients of free fields in four dimensions, without boundary.

Source: Vassilevich, "Heat kernel expansion: user's manual", arXiv:hep-th/0306138. For an operator of
Laplace type D = -(g^{mu nu} nabla_mu nabla_nu + E) on a bundle V, with Omega the curvature of the
connection, the coefficients at a point (smearing function f = 1, n = 4) are

    a_2(x) = (4 pi)^-2 (1/6) tr_V{6 E + R}                                              (Eq. 4.27)
    a_4(x) = (4 pi)^-2 (1/360) tr_V{60 E_;kk + 60 R E + 180 E^2 + 12 R_;kk
                                    + 5 R^2 - 2 Ric^2 + 2 Riem^2 + 30 Omega_ij Omega_ij}    (Eq. 4.28)

Vassilevich numbers the coefficients by the power of the proper time: his a_2 is the R term (often called
a_1; it gives the induced 1/G) and his a_4 the curvature-squared terms (often called a_2). The functions
here are named a1 and a2 after the common usage, as in the task.

Fields and what goes into the trace:
    scalar  one real scalar, D = -nabla^2 + xi R (Sec. 3.1, after Eq. 3.3): tr 1 = 1, E = -xi R, Omega = 0
    dirac   the square of the Dirac operator on a 4-component spinor: tr 1 = 4, E = -R/4      (Eq. 3.27),
            Omega_ij = (1/4) R_ijab gamma^a gamma^b, so tr Omega_ij Omega_ij = -(1/2) Riem^2
    vector  one gauge vector: tr 1 = 4, E = -Ric (Eq. 3.46), Omega = Riemann (Eq. 3.47), so tr E = -R,
            tr E^2 = Ric^2, tr Omega_ij Omega_ij = -Riem^2; minus twice the minimal scalar for the ghosts
            (Eq. 3.53, with the scalar-Laplacian ghost operator)

Normalisation used by every function: the number returned multiplies the named invariant inside
1 / (16 pi^2), so a1 = alpha means a_2(x) = alpha R / (16 pi^2). No statistics factor is included: the
values are those of the operator. STATISTICS gives the weight of each operator in the one-loop effective
action relative to a real scalar (+1 for the scalar and for the vector with its ghosts, -1 for a Dirac
fermion, whose action is -(1/2) ln det of the squared operator).

Vassilevich's Table 1 gives the same a_4 as (Eq. 4.35)
    a_4(x) = (1 / 2880 pi^2) [a C^2 + b (Ric^2 - R^2/3) + c box R + d R^2],
with rows (a, b, c, d): spin 0 (1, 1, 30 xi - 6, 90 (xi - 1/6)^2), spin 1/2 (-7/2, -11, 6, 0),
spin 1 (-13, 62, 18, 0). table_row reproduces a, b and d from Eq. 4.28. For the box R column Eq. 4.28 with
the E above gives 6 - 30 xi, -6 and -18: Table 1 times minus one in all three rows. Duff, arXiv:hep-th/9308075,
Eq. 16, sides with Eq. 4.28: for the conformal Laplacian it gives +1/180 for box R, as Eq. 4.28 does at
xi = 1/6 (board post 1953). So Table 1's c column has the opposite sign or a misprint (it is copied from
Christensen and Duff, not opened). box R is a total derivative and nothing in the project uses it.
table_row returns the Eq. 4.28 value.
"""
from fractions import Fraction

FIELDS = ("scalar", "dirac", "vector")
STATISTICS = {"scalar": 1, "dirac": -1, "vector": 1}


def _trace(dim, e_r, e2_ric2, e2_r2, omega2_riem2):
    """Coefficients of (Riem^2, Ric^2, R^2, box R, R) in tr{...} of Eqs. 4.28 and 4.27 for a bundle of
    dimension dim with tr E = e_r R, tr E^2 = e2_ric2 Ric^2 + e2_r2 R^2, tr Omega^2 = omega2_riem2 Riem^2.
    The R entry is tr{6 E + R}."""
    return (2 * dim + 30 * omega2_riem2,
            -2 * dim + 180 * e2_ric2,
            5 * dim + 60 * e_r + 180 * e2_r2,
            12 * dim + 60 * e_r,
            6 * e_r + dim)


def _field_trace(field: str, xi=0):
    if field == "scalar":
        return _trace(1, -xi, 0, xi * xi, 0)
    if field == "dirac":
        return _trace(4, -1, 0, Fraction(1, 4), Fraction(-1, 2))
    if field == "vector":
        vector, ghost = _trace(4, -1, 1, 0, -1), _trace(1, 0, 0, 0, 0)
        return tuple(v - 2 * g for v, g in zip(vector, ghost))
    raise ValueError(f"field must be one of {FIELDS}")


def a1(field: str, xi=0):
    """Coefficient alpha of the R term: a_2(x) = alpha R / (16 pi^2), alpha = tr{6 E + R} / 6 (Eq. 4.27).

    scalar (1 - 6 xi)/6, dirac -1/3, vector with ghosts -2/3. Times 6 and STATISTICS these are the weights
    1 - 6 xi, 2 (two Weyl fermions) and -4 of qg.fields.n1."""
    return _field_trace(field, xi)[4] / Fraction(6)


def a2(field: str, xi=0) -> dict:
    """Curvature-squared coefficients: a_4(x) = (riem2 Riem^2 + ric2 Ric^2 + r2 R^2 + box_r box R) / (16 pi^2),
    each entry the tr{...} coefficient of Eq. 4.28 over 360.

    scalar (xi = 0): 2, -2, 5, 12 over 360; dirac: -7, -8, 5, -12 over 360; vector with ghosts: -26, 176, -50,
    -36 over 360."""
    riem2, ric2, r2, box_r, _ = _field_trace(field, xi)
    return {"riem2": riem2 / Fraction(360), "ric2": ric2 / Fraction(360), "r2": r2 / Fraction(360),
            "box_r": box_r / Fraction(360)}


def table_row(field: str, xi=0) -> tuple:
    """(a, b, c, d) of Eq. 4.35: a_4(x) = [a C^2 + b (Ric^2 - R^2/3) + c box R + d R^2] / (2880 pi^2).

    Uses Riem^2 = C^2 + 2 Ric^2 - R^2/3 (Eq. 4.36). a, b, d equal Table 1; c is the Eq. 4.28 value, which is
    minus Table 1's (see the module docstring)."""
    riem2, ric2, r2, box_r, _ = _field_trace(field, xi)
    a, b = riem2, ric2 + 2 * riem2
    d = r2 - Fraction(1, 3) * riem2 + Fraction(1, 3) * b
    return a / Fraction(2), b / Fraction(2), box_r / Fraction(2), d / Fraction(2)


def weyl_euler(field: str, xi=0) -> dict:
    """The same a_4 in the basis of the trace anomaly: a_4(x) = (weyl2 C^2 + euler E_4 + r2 R^2 + ...) / (16 pi^2),
    E_4 = Riem^2 - 4 Ric^2 + R^2 = C^2 - 2 (Ric^2 - R^2/3).

    weyl2 = (a + b/2)/180 and euler = -b/360 in terms of table_row. Per operator: scalar 1/120 and -1/360,
    dirac -1/20 and 11/360, vector 1/10 and -31/180. Times STATISTICS, weyl2 is the anomaly c and -euler the
    anomaly a of qg.anomaly (a Dirac fermion is two Weyl fermions); the weyl2 values are F(0) of
    qg.heat_kernel."""
    a, b, _, d = table_row(field, xi)
    return {"weyl2": (a + b / Fraction(2)) / Fraction(180), "euler": -b / Fraction(360), "r2": d / Fraction(180)}
