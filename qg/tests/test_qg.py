"""Every function in qg against a published value or a closed form.

Run from the repository root: python -m unittest discover -s qg/tests -t .
"""
import math
import unittest
from fractions import Fraction

import mpmath as mp

from qg import anomaly, black_holes, constants, fields, heat_kernel, newton, seeley_dewitt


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

    def test_f_at_large_x(self):
        # f is an integral of a positive function below 1, and x f(x)/2 -> 1 + 2/x + 12/x^2 + 120/x^3
        # (challenge by codinhood, submission 841: the closed form gave 5e557 at x = 1e20).
        for k in (4, 8, 16, 18, 20):
            x = mp.mpf(10) ** k
            self.assertAlmostEqual(float(x * heat_kernel.f(x) / 2), float(1 + 2 / x + 12 / x ** 2 + 120 / x ** 3), places=11)
        # the series joins the closed form at the switch, and an independent quadrature
        with mp.workdps(30):
            lo, hi = heat_kernel.f(mp.mpf(1000)), heat_kernel.f(mp.mpf("1000.001"))
            quad = mp.quad(lambda t: mp.e ** (-1000 * t * (1 - t)), mp.linspace(0, 1, 41))
        self.assertAlmostEqual(float(lo / hi), 1 + 1.002e-6, places=9)
        self.assertAlmostEqual(float(lo / quad), 1, places=12)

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


    def test_a3_ricci_flat_on_schwarzschild(self):
        # Vassilevich hep-th/0306138, Eq. 4.29, evaluated on the Schwarzschild curvature in an orthonormal frame
        # (units M/r^3, sphere-positive sign). The identities the module uses are checked here: I2 = I1/2,
        # T3 = I1/2, and Riem box Riem = box(K)/2 - (grad Riem)^2 = -3 I1, with K = 48 M^2/r^6 and the Karlhede
        # invariant (grad Riem)^2 = 720 M^2 (r - 2M)/r^9. Then the Omega traces for the vector and the Dirac spinor.
        import numpy as np
        sd = seeley_dewitt
        C = np.zeros((4, 4, 4, 4))
        for (a, b), lam in {(0, 1): 2, (2, 3): 2, (0, 2): -1, (0, 3): -1, (1, 2): -1, (1, 3): -1}.items():
            C[a, b, a, b] = C[b, a, b, a] = lam
            C[a, b, b, a] = C[b, a, a, b] = -lam
        self.assertEqual(np.abs(np.einsum("abad->bd", C)).max(), 0)                   # Ricci-flat
        K = np.einsum("abcd,abcd", C, C)
        I1 = np.einsum("ijkn,ijlp,knlp", C, C, C)
        I2 = np.einsum("ijkn,ilkp,jlnp", C, C, C)
        T3 = np.einsum("abij,bcjk,caki", C, C, C)
        self.assertEqual((K, I1), (48, 96))
        self.assertEqual((Fraction(int(I2), int(I1)), Fraction(int(T3), int(I1))), (sd.RICCI_FLAT["I2"], sd.RICCI_FLAT["T3"]))
        # box(48/r^6) = 288 (5/r^8 - 12 M/r^9); the M^3/r^9 part of Riem box Riem over I1:
        rbr = Fraction(-288 * 12, 2) + 1440
        self.assertEqual(rbr / 96, sd.RICCI_FLAT["riem_box_riem"])
        self.assertEqual(Fraction(288 * 5, 2) - 720, 0)                                 # the M^2 terms cancel
        # vector: (Omega_ij)_ab = R_abij; R_ijkn tr Omega_ij Omega_kn = -I1
        self.assertEqual(np.einsum("ijkn,abij,bakn", C, C, C), -I1)
        # Dirac: Omega_ij = (1/4) R_ijab gamma^a gamma^b, Euclidean gammas; every trace is half the vector's
        s1, s2, s3, s0 = (np.array(m, dtype=complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], [[1, 0], [0, 1]]))
        g = [np.kron(s1, s1), np.kron(s1, s2), np.kron(s1, s3), np.kron(s2, s0)]
        for a in range(4):
            for b in range(4):
                self.assertTrue(np.allclose(g[a] @ g[b] + g[b] @ g[a], 2 * (a == b) * np.eye(4)))
        Om = np.einsum("ijab,axy,byz->ijxz", C, np.array(g), np.array(g)) / 4
        self.assertAlmostEqual(np.einsum("ijxy,ijyx", Om, Om).real, -K / 2)
        self.assertAlmostEqual(np.einsum("ijxy,jkyz,kizx", Om, Om, Om).real, T3 / 2)
        self.assertAlmostEqual(np.einsum("ijkn,ijxy,knyx", C, Om, Om).real, -I1 / 2)
        # the values of development/induced-r3.md
        self.assertEqual([15120 * sd.a3_ricci_flat(f) for f in sd.FIELDS], [1, 4, 2])
        with self.assertRaises(ValueError):
            sd.a3_ricci_flat("graviton")

    def test_a3_counts_bosons_minus_fermions(self):
        # Bern et al. arXiv:1507.06118, Eq. 10: the ln mu^2 coefficient of the two-loop identical-helicity
        # amplitude is proportional to N_b - N_f. With statistics, and a Weyl fermion half a Dirac one, the Ricci-flat
        # a3 is (N_b - N_f)/15120, so it cancels in the chiral multiplet (2 real scalars, 1 Weyl) and the vector
        # multiplet (1 vector, 1 Weyl), where the supersymmetric theories have no Riemann-cubed term at one loop.
        sd = seeley_dewitt
        w = {f: sd.STATISTICS[f] * sd.a3_ricci_flat(f) * 15120 for f in sd.FIELDS}
        weyl = w["dirac"] / 2
        self.assertEqual((w["scalar"], w["vector"], weyl), (1, 2, -2))
        self.assertEqual(2 * w["scalar"] + weyl, 0)
        self.assertEqual(w["vector"] + weyl, 0)
        # the contents of the zero-action-gravity proposal: N_b - N_f = +2 and -68
        self.assertEqual((4 + 70) * w["scalar"] + 48 * weyl + 12 * w["vector"], 2)
        self.assertEqual(4 * w["scalar"] + 48 * weyl + 12 * w["vector"], -68)

class BlackHoles(unittest.TestCase):
    def test_hawking_temperature_matches_library_entry(self):
        # constraints/hawking-temperature.md: 6.2e-8 K for one solar mass; 2.7255 K at about 4.5e22 kg; 1/kappa ~ 1e-5 s
        bh = black_holes
        self.assertAlmostEqual(bh.hawking_temperature(bh.SOLAR_MASS) / 6.2e-8, 1, delta=0.008)
        m_cmb = bh.hawking_temperature(1.0) / 2.7255          # T M is constant, so this is the mass with T = 2.7255 K
        self.assertAlmostEqual(m_cmb / 4.5e22, 1, delta=0.008)
        self.assertAlmostEqual(bh.hawking_temperature(m_cmb), 2.7255, places=10)
        inverse_kappa_seconds = constants.C / bh.surface_gravity(bh.SOLAR_MASS)
        self.assertEqual(round(math.log10(inverse_kappa_seconds)), -5)

    def test_entropy_matches_library_entry(self):
        # constraints/bh-entropy.md: S = 1.05e77 k_B for one solar mass; S = 4 pi G M^2 / (hbar c)
        bh, k = black_holes, constants
        s = bh.bh_entropy(bh.SOLAR_MASS)
        self.assertAlmostEqual(s / 1.05e77, 1, delta=0.01)
        self.assertAlmostEqual(s / (4 * math.pi * k.G * bh.SOLAR_MASS**2 / (k.HBAR * k.C)), 1, places=12)

    def test_planck_units_agree_with_si(self):
        bh, k = black_holes, constants
        planck_temperature = k.PLANCK_MASS * k.C**2 / k.K_B
        for spin in (0.0, 0.68, 0.998):
            m = 3.7e31
            self.assertAlmostEqual(bh.hawking_temperature_planck(m / k.PLANCK_MASS, spin) * planck_temperature
                                   / bh.hawking_temperature(m, spin), 1, places=12)
            self.assertAlmostEqual(bh.bh_entropy_planck(m / k.PLANCK_MASS, spin) / bh.bh_entropy(m, spin), 1, places=12)
        self.assertAlmostEqual(bh.hawking_temperature_planck(1.0), 1 / (8 * math.pi))
        self.assertAlmostEqual(bh.bh_entropy_planck(1.0), 4 * math.pi)

    def test_kerr_limits_and_smarr_relation(self):
        bh, k = black_holes, constants
        m = bh.SOLAR_MASS * 65
        # constraints/bh-entropy.md: extremal black holes have T = 0 and non-zero area; A = 8 pi (G M / c^2)^2 at chi = 1
        self.assertEqual(bh.hawking_temperature(m, 1.0), 0.0)
        self.assertAlmostEqual(bh.horizon_area(m, 1.0) / bh.horizon_area(m, 0.0), 0.5)
        # Smarr relation M c^2 = 2 T S + 2 Omega J (closed form; ties kappa, A and Omega together)
        for spin in (0.0, 0.3, 0.68, 0.95):
            j = spin * k.G * m * m / k.C
            ts = k.K_B * bh.hawking_temperature(m, spin) * bh.bh_entropy(m, spin)
            self.assertAlmostEqual((2 * ts + 2 * bh.horizon_angular_velocity(m, spin) * j) / (m * k.C**2), 1, places=12)
        with self.assertRaises(ValueError):
            bh.horizon_area(m, 1.1)

    def test_log_coefficients_printed_by_sen(self):
        bh = black_holes
        none = fields.Content(0, 0, 0)
        # Sen arXiv:1205.0971: pure gravity C_local = 212/45 (Sec. 1, Eq. 4.5); singlet correction (212/45 - 3) ln a
        self.assertEqual(bh.c_local(), Fraction(212, 45))
        self.assertEqual(bh.log_coefficient(none, "singlet"), Fraction(212, 45) - 3)
        self.assertEqual(bh.log_coefficient(none, "mixed"), Fraction(212, 45))
        self.assertEqual(bh.log_coefficient(none, "microcanonical"), Fraction(212, 45) - 1)
        self.assertEqual(bh.log_coefficient(none, "singlet", of="A"), (Fraction(212, 45) - 3) / 2)
        # Eq. 2.35 writes the same C_local with (n_V - 1) and 398: one vector and gravity gives 398/90
        self.assertEqual(bh.c_local(fields.Content(0, 0, 1)), Fraction(398, 90))
        # Eq. 1.2 per field: 2, -26, 7 (Dirac), -233/2, all over 90
        self.assertEqual(bh.c_local(fields.Content(1, 0, 0), graviton=False), Fraction(2, 90))
        self.assertEqual(bh.c_local(fields.Content(0, 2, 0), graviton=False), Fraction(7, 90))
        self.assertEqual(bh.c_local(none, gravitinos=1, graviton=False), Fraction(-233, 180))

    def test_log_coefficients_agree_with_trace_anomaly(self):
        # On a Ricci-flat background W^2 = E_4, so C_local per matter field = 4 (c - a): Duff hep-th/9308075
        # Eqs. 30-31 through qg.anomaly, and Table 1 (360 A = 4, -52, 7 for scalar, vector, Majorana fermion)
        for kind in ("scalar", "weyl", "vector"):
            self.assertEqual(black_holes.C_LOCAL_PER[kind], 4 * (anomaly.C_PER[kind] - anomaly.A_PER[kind]))
        self.assertEqual(180 * black_holes.C_LOCAL_PER["graviton"], 848)      # Duff, Table 1, graviton
        self.assertEqual(180 * black_holes.C_LOCAL_PER["gravitino"], -233)    # Duff, Table 1, gravitino


if __name__ == "__main__":
    unittest.main()
