"""Trace-anomaly coefficients of free conformal fields.

<T> = (c W^2 - a E_4) / (16 pi^2), W the Weyl tensor and E_4 the Euler density, with
per real scalar c = 1/120, a = 1/360; per Dirac fermion c = 6/120, a = 11/360; per vector
c = 12/120, a = 62/360. Source: Duff, "Twenty years of the Weyl anomaly", arXiv:hep-th/9308075 (not yet opened
by the project: a reading note should confirm). A Weyl fermion is half a Dirac fermion. The c values
are the Weyl-squared weights 1 : 3 : 12 of qg.fields.n2 and of the form factors in qg.heat_kernel.
"""
from fractions import Fraction

from .fields import Content

C_PER = {"scalar": Fraction(1, 120), "weyl": Fraction(3, 120), "vector": Fraction(12, 120)}
A_PER = {"scalar": Fraction(1, 360), "weyl": Fraction(11, 720), "vector": Fraction(62, 360)}


def c_coeff(c: Content) -> Fraction:
    return c.scalars * C_PER["scalar"] + c.weyl * C_PER["weyl"] + c.vectors * C_PER["vector"]


def a_coeff(c: Content) -> Fraction:
    return c.scalars * A_PER["scalar"] + c.weyl * A_PER["weyl"] + c.vectors * A_PER["vector"]
