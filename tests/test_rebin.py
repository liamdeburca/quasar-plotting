"""Test module: ``rebin`` averages bins of pixels instead of slicing."""

import numpy as np
import pytest

from quasar_plotting.utils import rebin


def test_known_answer():
    x, y = rebin(2, [1, 2, 3, 4], [2, 4, 6, 10])
    np.testing.assert_allclose(x, [1.5, 3.5])
    np.testing.assert_allclose(y, [3.0, 8.0])


def test_identity_for_one():
    a = np.arange(5.0)
    (out,) = rebin(1, a)
    np.testing.assert_array_equal(out, a)


def test_trailing_partial_bin_is_kept():
    (out,) = rebin(3, np.arange(7.0))
    np.testing.assert_allclose(out, [1.0, 4.0, 6.0])


def test_nan_propagates_to_its_bin_only():
    (out,) = rebin(2, [1.0, np.nan, 3.0, 5.0])
    assert np.isnan(out[0])
    assert out[1] == 4.0


def test_invalid_n():
    with pytest.raises(ValueError):
        rebin(0, [1.0])
