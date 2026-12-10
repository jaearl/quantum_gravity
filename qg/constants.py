"""Physical constants, SI units, CODATA 2018 (https://physics.nist.gov/cuu/Constants/)."""
import math

G = 6.67430e-11            # m^3 kg^-1 s^-2
HBAR = 1.054571817e-34     # J s
C = 299_792_458.0          # m s^-1, exact
K_B = 1.380649e-23         # J K^-1, exact

PLANCK_LENGTH = math.sqrt(HBAR * G / C**3)     # 1.616255e-35 m (CODATA 2018)
PLANCK_MASS = math.sqrt(HBAR * C / G)          # 2.176434e-8 kg
PLANCK_TIME = PLANCK_LENGTH / C                # 5.391247e-44 s
