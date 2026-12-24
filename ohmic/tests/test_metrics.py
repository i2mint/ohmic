"""Tests of the power quality metrics."""

import cmath
import subprocess
import sys

import numpy as np
import pytest

from ohmic.metrics import apparent_power, power_factor, reactive_power, true_power


def test_importing_prints_nothing():
    code = "import ohmic.metrics as m; assert not hasattr(m, 'voltage')"
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, check=True)
    assert done.stdout == b""


@pytest.mark.parametrize("angle", [0, 0.5, -0.5, cmath.pi / 2, 2])
@pytest.mark.parametrize("voltage_phase", [0, 1])
def test_true_power_includes_the_phase_angle(angle, voltage_phase):
    voltage = cmath.rect(230, voltage_phase)
    current = cmath.rect(10, voltage_phase - angle)
    true, apparent = true_power(voltage, current), apparent_power(voltage, current)
    assert isinstance(true, float)
    assert true == pytest.approx(2300 * cmath.cos(angle).real, abs=1e-9)
    assert power_factor(true, apparent) == pytest.approx(cmath.cos(angle).real, abs=1e-9)
    # the power triangle
    reactive = reactive_power(230, 10, angle)
    assert true**2 + reactive**2 == pytest.approx(apparent**2)


def test_true_power_of_real_numbers_is_their_product():
    assert true_power(230, 10) == 2300
    np.testing.assert_array_equal(
        true_power(np.array([1.0, 2.0]), [3.0, -4.0]), [3, -8]
    )


def test_true_power_of_arrays_of_phasors():
    voltage, current = np.array([230, 230j]), np.array([10j, 10j])
    np.testing.assert_allclose(true_power(voltage, current), [0, 2300])


# (the last one is a power factor of 1, with a rounding error)
@pytest.mark.parametrize(
    "angle", [0.5, cmath.acos(0.8), cmath.acos(1.0000000000000002)]
)
def test_reactive_power_is_real(angle):
    reactive = reactive_power(230, 10, angle)
    assert isinstance(reactive, float)
    assert reactive == pytest.approx(2300 * cmath.sin(angle).real, abs=1e-9)


def test_a_power_factor_above_one_has_no_angle():
    with pytest.raises(ValueError, match="Not an angle"):
        reactive_power(230, 10, cmath.acos(1.2))
