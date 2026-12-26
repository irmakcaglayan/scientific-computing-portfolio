import numpy as np


def invariant_mass(E1, px1, py1, pz1, E2, px2, py2, pz2):
    """Return the invariant mass of two particles in GeV."""
    E = E1 + E2
    px = px1 + px2
    py = py1 + py2
    pz = pz1 + pz2
    return np.sqrt(E**2 - (px**2 + py**2 + pz**2))
    