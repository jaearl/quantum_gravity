"""Every function in qg against a published value or a closed form.

Run from the repository root: python -m unittest discover -s qg/tests -t .
"""
import math
import unittest
from fractions import Fraction

import mpmath as mp

from qg import anomaly, constants, fields, heat_kernel, newton, seeley_dewitt


class Constants(unittest.TestCase):
    def test_planck_units_match_codata_2018(self):
        self.assertAlmostEqual(constants.PLANCK_LENGTH / 1.616255e-35, 1, places=5)
        self.assertAlmostEqual(constants.PLANCK_MASS / 2.176434e-8, 1, places=5)
        self.assertAlmostEqual(constants.PLANCK_TIME / 5.391247e-44, 1, places=5)


class Fields(unittest.TestCase):
    def test_standard_model_counts(self):
        sm = fields.STANDARD_MODEL
        self.assertEqual((sm.scalars, sm.weyl, sm.vectors), (4, 45, 12))
        self.assertEqual(fields.STANDARD_MODEL_NU_R.weyl, 48)

    def test_weights_used_by_zero_action_gravity(self):
        # proposal revision 3 and kernel_poles.py: SM + 3 nu_R has N1 = 4 + 48 - 48 = 4, N2 = 4 + 144 + 144 = 292
        c = fields.STANDARD_MODEL_NU_R
        self.assertEqual(fields.n1(c), 4)
        self.assertEqual(fields.n2(c), 292)
        self.assertAlmostEqual(fields.n1(fields.Content(1, 0, 0, xi=1 / 6)), 0)

    def test_n2_is_120_times_anomaly_c(self):
        for c in (fields.STANDARD_MODEL, fields.STANDARD_MODEL_NU_R, fields.Content(7, 2, 3)):
            self.assertEqual(Fraction(fields.n2(c)), 120 * anomaly.c_coeff(c))


class Anomaly(unittest.TestCase):
    def test_per_field_values(self):
        one = lambda **k: fields.Content(k.get("s", 0), k.get("w", 0), k.get("v", 0))
        self.assertEqual(anomaly.c_coeff(one(s=1)), Fraction(1, 120))
        self.assertEqual(anomaly.a_coeff(one(v=1)), Fraction(31, 180))
        self.assertEqual(anomaly.a_coeff(one(w=2)), Fraction(11, 360))   # one Dirac


class Newton(unittest.TestCase):
    def test_coefficient_and_size(self):
        self.assertAlmostEqual(newton.QUANTUM_COEFF, 1.305071, places=5)
        # constraints/newton-quantum-correction.md: about 3.4e-40 at r = 1 fm
        self.assertAlmostEqual(newton.quantum_fraction(1e-15) / 3.4e-40, 1, delta=0.02)
        m = 1.0
        v0 = -constants.G * m * m / 1.0
        self.assertAlmostEqual(newton.potential(m, m, 1.0) / v0, 1, places=12)


class HeatKernel(unittest.TestCase):
    def test_form_factors_at_zero(self):
        for s in heat_kernel.SPECIES:
            self.assertAlmostEqual(float(heat_kernel.form_factor(s, mp.mpf("1e-7"))),
                                   float(heat_kernel.F0[s]), places=7)

    def test_small_x_branch_joins_the_closed_form(self):
        for x in (mp.mpf("0.9e-3"), mp.mpf("1.1e-3")):
            self.assertAlmostEqual(float(heat_kernel.f_ric(x)),
                                   float(1 / (6 * x) + (heat_kernel.f(x) - 1) / x ** 2), places=6)

    def test_log_kernel_constant(self):
        q = mp.mpf("1e-6")
        for s in heat_kernel.SPECIES:
            got = heat_kernel.log_kernel(s, q) - mp.log(1 / q)
            self.assertAlmostEqual(float(got), float(heat_kernel.KAPPA[s]), places=4)


class SeeleyDeWitt(unittest.TestCase):
    def test_table_1_of_vassilevich(self):
        # hep-th/0306138, Table 1 (a, b, c, d): spin 0 (1, 1, 30 xi - 6, 90 (xi - 1/6)^2),
        # spin 1/2 (-7/2, -11, 6, 0), spin 1 (-13, 62, 18, 0). The c column comes out with the opposite sign
        # from Eq. 4.28 (module docstring); a, b and d are reproduced as printed.
        sd = seeley_dewitt
        for xi in (Fraction(0), Fraction(1, 6), Fraction(1, 4)):
            a, b, c, d = sd.table_row("scalar", xi)
            self.assertEqual((a, b, d), (1, 1, 90 * (xi - Fraction(1, 6)) ** 2))
            self.assertEqual(c, -(30 * xi - 6))
        self.assertEqual(sd.table_row("dirac"), (Fraction(-7, 2), -11, -6, 0))
        self.assertEqual(sd.table_row("vector"), (-13, 62, -18, 0))

    def test_riemann_and_ricci_weights_printed_by_sen(self):
        # Sen arXiv:1205.0971, Eq. 2.27: K_0 = (1/(360 x 16 pi^2)) {(2 n_S - 26 n_V + 7 n_F) Riem^2
        # + (-2 n_S + 176 n_V + 8 n_F) Ric^2} for scalars, vectors and Dirac fermions (R = 0 there),
        # statistics included.
        sd = seeley_dewitt
        printed = {"scalar": (2, -2), "vector": (-26, 176), "dirac": (7, 8)}
        for field, (riem2, ric2) in printed.items():
            c = sd.a2(field)
            self.assertEqual(360 * sd.STATISTICS[field] * c["riem2"], riem2)
            self.assertEqual(360 * sd.STATISTICS[field] * c["ric2"], ric2)

    def test_weyl_squared_is_the_anomaly_c_and_euler_the_anomaly_a(self):
        sd = seeley_dewitt
        w = {f: sd.STATISTICS[f] * sd.weyl_euler(f)["weyl2"] for f in sd.FIELDS}
        e = {f: -sd.STATISTICS[f] * sd.weyl_euler(f)["euler"] for f in sd.FIELDS}
        self.assertEqual((w["scalar"] / w["scalar"], w["dirac"] / w["scalar"], w["vector"] / w["scalar"]), (1, 6, 12))
        for kind in ("scalar", "vector"):
            self.assertEqual(w[kind], anomaly.C_PER[kind])
            self.assertEqual(e[kind], anomaly.A_PER[kind])
        self.assertEqual(w["dirac"], 2 * anomaly.C_PER["weyl"])
        self.assertEqual(e["dirac"], 2 * anomaly.A_PER["weyl"])
        # the unsigned values are F(0) of qg.heat_kernel: 1/120, -1/20, 1/10
        self.assertEqual([sd.weyl_euler(f)["weyl2"] for f in sd.FIELDS], [Fraction(1, 120), Fraction(-1, 20), Fraction(1, 10)])
        # the Weyl-squared weight does not depend on xi; only the R^2 term does, and it vanishes at xi = 1/6
        self.assertEqual(sd.weyl_euler("scalar", Fraction(1, 3))["weyl2"], Fraction(1, 120))
        self.assertEqual(sd.weyl_euler("scalar", Fraction(1, 6))["r2"], 0)

    def test_a1_matches_n1(self):
        sd = seeley_dewitt
        self.assertEqual(sd.a1("scalar", Fraction(1, 6)), 0)
        self.assertEqual((sd.a1("scalar"), sd.a1("dirac"), sd.a1("vector")), (Fraction(1, 6), Fraction(-1, 3), Fraction(-2, 3)))
        for xi in (0.0, 1 / 6, 0.3):
            self.assertAlmostEqual(6 * sd.a1("scalar", xi), fields.n1(fields.Content(1, 0, 0, xi=xi)))
        self.assertEqual(6 * sd.STATISTICS["dirac"] * sd.a1("dirac"), fields.n1(fields.Content(0, 2, 0)))
        self.assertEqual(6 * sd.STATISTICS["vector"] * sd.a1("vector"), fields.n1(fields.Content(0, 0, 1)))
        with self.assertRaises(ValueError):
            sd.a1("graviton")


if __name__ == "__main__":
    unittest.main()
