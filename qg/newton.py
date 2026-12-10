"""Long-distance quantum correction to Newton's potential, general relativity as an effective theory.

V(r) = -G m1 m2 / r [1 + 3 G (m1 + m2) / (r c^2) + (41 / (10 pi)) G hbar / (r^2 c^3)]
Source: Bjerrum-Bohr, Donoghue, Holstein, arXiv:hep-th/0211072, Eq. 44 (constraints/newton-quantum-correction.md).
"""
import math

from .constants import C, G, HBAR

QUANTUM_COEFF = 41 / (10 * math.pi)


def potential(m1: float, m2: float, r: float) -> float:
    """V(r) in joules, for masses in kg and r in metres."""
    classical = 3 * G * (m1 + m2) / (r * C**2)
    quantum = QUANTUM_COEFF * G * HBAR / (r**2 * C**3)
    return -G * m1 * m2 / r * (1 + classical + quantum)


def quantum_fraction(r: float) -> float:
    """Size of the quantum term relative to Newton's, at separation r (m)."""
    return QUANTUM_COEFF * G * HBAR / (r**2 * C**3)
