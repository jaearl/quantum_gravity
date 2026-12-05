"""Matter content, and the weights a field content gives the induced gravitational couplings.

Counts are of real scalars, Weyl (two-component) fermions and gauge vectors. A Dirac fermion is two
Weyl fermions.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Content:
    scalars: int       # real scalars
    weyl: int          # Weyl fermions
    vectors: int       # gauge vectors
    xi: float = 0.0    # curvature coupling xi R phi^2 of the scalars (0 minimal, 1/6 conformal)

    def plus(self, scalars=0, weyl=0, vectors=0):
        return Content(self.scalars + scalars, self.weyl + weyl, self.vectors + vectors, self.xi)


# Higgs doublet = 4 real scalars; 3 generations x 15 Weyl fermions; 8 + 3 + 1 gauge vectors.
STANDARD_MODEL = Content(scalars=4, weyl=45, vectors=12)
STANDARD_MODEL_NU_R = STANDARD_MODEL.plus(weyl=3)     # with three right-handed neutrinos


def n1(c: Content) -> float:
    """Matter's share of 1/G in zero-action-gravity: 1/G = (N1 - g)/(12 pi l^2).

    N1 = Ns (1 - 6 xi) + Nw - 4 Nv, the heat-kernel a1 coefficients with a proper-time cutoff
    (proposals/zero-action-gravity/proposal.md, revision 3; Weyl fermion and vector weights as in
    attack codinhood-2)."""
    return c.scalars * (1 - 6 * c.xi) + c.weyl - 4 * c.vectors


def n2(c: Content) -> int:
    """Weight of the induced Weyl-squared term: Ns + 3 Nw + 12 Nv = 120 x (trace-anomaly c)."""
    return c.scalars + 3 * c.weyl + 12 * c.vectors
