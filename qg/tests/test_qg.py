"""Every function in qg against a published value or a closed form.

Run from the repository root: python -m unittest discover -s qg/tests -t .
"""
import math
import unittest
from fractions import Fraction

import mpmath as mp

from qg import anomaly, constants, fields, heat_kernel, newton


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


if __name__ == "__main__":
    unittest.main()
