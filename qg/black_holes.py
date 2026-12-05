"""Black-hole thermodynamics: Hawking temperature, Bekenstein-Hawking entropy, logarithmic corrections.

Leading order (Wald 2001, "The Thermodynamics of Black Holes", arXiv:gr-qc/9912119, in G = c = hbar = k_B = 1):
T = kappa / (2 pi) (Eq. 10) and S = A / 4 (Eq. 9), kappa the surface gravity and A the horizon area. Units
are restored as in constraints/hawking-temperature.md and constraints/bh-entropy.md:
T = hbar kappa / (2 pi c k_B), S / k_B = c^3 A / (4 G hbar).

Kerr geometry (mass M, spin chi = c J / (G M^2), 0 <= chi <= 1, s = sqrt(1 - chi^2), r_g = G M / c^2), the
standard results of Bardeen, Carter & Hawking 1973, Commun. Math. Phys. 31, 161 (not opened by the project):
    horizon radius r_+ = r_g (1 + s),  area A = 8 pi r_g^2 (1 + s),
    surface gravity kappa = c^2 s / (2 r_g (1 + s)),  horizon angular velocity Omega = chi c / (2 r_g (1 + s)).
chi = 0 is Schwarzschild: A = 16 pi r_g^2, kappa = c^2 / (4 r_g), T = hbar c^3 / (8 pi G M k_B).

Functions without a suffix take the mass in kilograms and return SI values (entropy in units of k_B, so
dimensionless). Functions ending in _planck take the mass in Planck masses and return Planck units
(temperature in Planck temperatures, area in Planck lengths squared): T = s / (4 pi M (1 + s)),
S = 2 pi M^2 (1 + s).

Logarithmic corrections: Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black
Hole Entropy in Different Dimensions", arXiv:1205.0971. Sen's "a" is the size of the black hole, with
A ~ a^2 in four dimensions, so a coefficient of ln a is twice the coefficient of ln A.

Written by codinhood (task 3091, submission 711).
"""
import math
from fractions import Fraction

from . import constants as k
from .fields import Content

SOLAR_MASS = 1.3271244e20 / k.G      # kg; IAU 2015 Resolution B3 nominal solar GM, as in the library entries


def _s(spin: float) -> float:
    if not 0 <= spin <= 1:
        raise ValueError("spin chi = c J / (G M^2) must lie in [0, 1]")
    return math.sqrt(1 - spin * spin)


def horizon_area(mass: float, spin: float = 0.0) -> float:
    """Horizon area in m^2: A = 8 pi (G M / c^2)^2 (1 + sqrt(1 - chi^2)); Schwarzschild 16 pi G^2 M^2 / c^4
    (constraints/bh-entropy.md)."""
    rg = k.G * mass / k.C**2
    return 8 * math.pi * rg * rg * (1 + _s(spin))


def surface_gravity(mass: float, spin: float = 0.0) -> float:
    """Surface gravity as an acceleration, m s^-2: kappa = c^4 s / (2 G M (1 + s)); Schwarzschild c^4 / (4 G M)."""
    s = _s(spin)
    return k.C**4 * s / (2 * k.G * mass * (1 + s))


def horizon_angular_velocity(mass: float, spin: float = 0.0) -> float:
    """Angular velocity of the Kerr horizon, rad s^-1: Omega = chi c^3 / (2 G M (1 + s))."""
    return spin * k.C**3 / (2 * k.G * mass * (1 + _s(spin)))


def hawking_temperature(mass: float, spin: float = 0.0) -> float:
    """Hawking temperature in kelvin: T = hbar kappa / (2 pi c k_B) (Wald, Eq. 10, units restored).

    Schwarzschild: hbar c^3 / (8 pi G M k_B), the formula of constraints/hawking-temperature.md."""
    return k.HBAR * surface_gravity(mass, spin) / (2 * math.pi * k.C * k.K_B)


def bh_entropy(mass: float, spin: float = 0.0) -> float:
    """Bekenstein-Hawking entropy in units of k_B: S / k_B = c^3 A / (4 G hbar) (Wald, Eq. 9, units restored).

    Schwarzschild: 4 pi G M^2 / (hbar c), the formula of constraints/bh-entropy.md."""
    return k.C**3 * horizon_area(mass, spin) / (4 * k.G * k.HBAR)


def hawking_temperature_planck(mass: float, spin: float = 0.0) -> float:
    """Temperature in Planck temperatures for a mass in Planck masses: s / (4 pi M (1 + s)); 1 / (8 pi M) at chi = 0."""
    s = _s(spin)
    return s / (4 * math.pi * mass * (1 + s))


def bh_entropy_planck(mass: float, spin: float = 0.0) -> float:
    """Entropy (k_B = 1) for a mass in Planck masses: A / 4 = 2 pi M^2 (1 + s); 4 pi M^2 at chi = 0."""
    return 2 * math.pi * mass * mass * (1 + _s(spin))


# Sen, Eq. (1.2): for an uncharged black hole in four dimensions (Schwarzschild or Kerr, Eq. 2.35),
#   C_local = (2 n_S - 26 n_V + 7 n_F - (233/2) n_3/2 + 424) / 90,
# with n_S massless scalars, n_V vectors, n_F Dirac fermions and n_3/2 spin-3/2 fields, "all minimally coupled
# to gravity without any other interactions"; 424 is the graviton loop. A Weyl fermion is half a Dirac one.
C_LOCAL_PER = {
    "scalar": Fraction(2, 90),
    "weyl": Fraction(7, 180),
    "dirac": Fraction(7, 90),
    "vector": Fraction(-26, 90),
    "gravitino": Fraction(-233, 180),
    "graviton": Fraction(424, 90),
}

# Sen, Eqs. (1.1), (1.4), (1.5) at D = 4, where the (D - 4) terms vanish: what is added to C_local.
#   microcanonical (fixed M, J_3, charges): -(1/2)(D - 2) N_C = -1, N_C = 1 Cartan generator
#   mixed (fixed M, summed over angular momentum): 0
#   singlet (rotationally invariant states only): -(1/2)(D - 2) N_R = -3, N_R = 3 rotation generators
ENSEMBLE_SHIFT = {"microcanonical": -1, "mixed": 0, "singlet": -3}


def c_local(content: Content = Content(0, 0, 0), gravitinos: int = 0, graviton: bool = True) -> Fraction:
    """Sen's C_local, Eq. (1.2), for a field content plus (by default) the graviton.

    content counts real scalars, Weyl fermions and vectors (qg.fields.Content); gravitinos counts the fields
    Sen calls spin 3/2. content.xi is not used: the formula is for minimal coupling, and on a Ricci-flat
    background a xi R phi^2 term vanishes (a remark, not Sen's). Pure gravity gives 212/45 (Sen, Eq. 4.5)."""
    total = (content.scalars * C_LOCAL_PER["scalar"] + content.weyl * C_LOCAL_PER["weyl"]
             + content.vectors * C_LOCAL_PER["vector"] + gravitinos * C_LOCAL_PER["gravitino"])
    return total + (C_LOCAL_PER["graviton"] if graviton else 0)


def log_coefficient(content: Content = Content(0, 0, 0), ensemble: str = "microcanonical",
                    gravitinos: int = 0, graviton: bool = True, of: str = "a") -> Fraction:
    """Coefficient of the logarithmic correction to the entropy of an uncharged four-dimensional black hole.

    S = S_BH + (coefficient) ln a, Sen Eqs. (1.1) microcanonical, (1.4) mixed, (1.5) singlet, with C_local from
    Eq. (1.2). of="a" returns the coefficient of ln a (Sen's convention); of="A" the coefficient of ln A_H,
    half as large. Pure gravity, singlet: 212/45 - 3 (Sen, Sec. 1 and Eq. 4.5)."""
    coefficient = c_local(content, gravitinos, graviton) + ENSEMBLE_SHIFT[ensemble]
    if of == "a":
        return coefficient
    if of == "A":
        return coefficient / 2
    raise ValueError("of must be 'a' or 'A'")
