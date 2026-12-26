import pytest

from analysis import invariant_mass


def test_back_to_back_particles():
    # Opposite momenta cancel, so the mass equals the total energy
    mass = invariant_mass(45, 0, 0, 45, 45, 0, 0, -45)
    assert mass == pytest.approx(90)


def test_real_cms_event():
    # First event of the CERN file, reference M = 2.73205 GeV
    mass = invariant_mass(
        19.1712, 3.81713, 9.04323, -16.4673,
        5.43984, -0.362592, 2.62699, -4.74849,
    )
    assert mass == pytest.approx(2.73205, abs=0.001)
    