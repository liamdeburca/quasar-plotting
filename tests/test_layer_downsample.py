"""Test module: the data/difference/residual layers rebin on 'downsample'."""

import numpy as np
import pytest
from stubs import make_stub_spectrum

from quasar_plotting import (
    DifferencePlotter,
    QuickPlotter,
    ResidualPlotter,
)

N = 400  # pixels in the stub spectrum
DOWNSAMPLE = 3  # does not divide N, so the trailing bin is partial
N_BINS = -(-N // DOWNSAMPLE)


def _bins(a: np.ndarray, n: int = DOWNSAMPLE) -> np.ndarray:
    return np.array([a[i : i + n].mean() for i in range(0, len(a), n)])


def _line(ax, label: str):
    return next(ln for ln in ax.get_lines() if ln.get_label() == label)


def _fill_vertices(ax) -> np.ndarray:
    return np.vstack(
        [p.vertices for c in ax.collections for p in c.get_paths()]
    )


@pytest.fixture
def spec():
    return make_stub_spectrum(N)


def test_data_layer_rebins_every_series(spec):
    plotter = QuickPlotter(spectrum=spec, dpi=60, downsample=DOWNSAMPLE)
    plotter.plot()
    ax = plotter.axes[0]

    data = _line(ax, "Data")
    model = _line(ax, "Model")
    assert len(data.get_xdata()) == N_BINS
    assert len(model.get_xdata()) == N_BINS
    np.testing.assert_allclose(data.get_xdata(), _bins(plotter.x))
    np.testing.assert_allclose(data.get_ydata(), _bins(plotter.y))
    np.testing.assert_allclose(model.get_ydata(), _bins(plotter.f))


def test_data_layer_error_fill_matches_rebinned_x(spec):
    plotter = QuickPlotter(spectrum=spec, dpi=60, downsample=DOWNSAMPLE)
    plotter.plot()

    verts = _fill_vertices(plotter.axes[0])
    # The fill spans the rebinned x range, not the full-resolution one.
    assert (
        verts[:, 0].min()
        >= _bins(plotter.x).min()
        - 1e-6
        - (plotter.x[1] - plotter.x[0]) * DOWNSAMPLE
    )


def test_difference_layer_rebins_masked_difference(spec):
    plotter = DifferencePlotter(
        spectrum=spec,
        dpi=60,
        downsample=DOWNSAMPLE,
    )
    plotter.plot()  # would raise ValueError on mismatched fill lengths
    ax = plotter.axes[1]

    diff = np.where(plotter.valid_pixels, plotter.y - plotter.f, np.nan)
    line = _line(ax, "Difference")
    assert len(line.get_xdata()) == N_BINS
    np.testing.assert_allclose(line.get_xdata(), _bins(plotter.x))
    np.testing.assert_allclose(line.get_ydata(), _bins(diff))


def test_difference_layer_nan_propagates_to_rejected_bin(spec):
    plotter = DifferencePlotter(
        spectrum=spec,
        dpi=60,
        downsample=DOWNSAMPLE,
    )
    plotter.plot()
    y = _line(plotter.axes[1], "Difference").get_ydata()

    # Rejected pixels 20:25 fall in bins 6 and 7 (pixels 18:21 .. 21:24)
    # and 8 (24:27).
    assert np.isnan(y[6:9]).all()
    assert np.isfinite(y[:6]).all()


def test_difference_layer_fill_is_symmetric(spec):
    plotter = DifferencePlotter(
        spectrum=spec,
        dpi=60,
        downsample=DOWNSAMPLE,
    )
    plotter.plot()

    verts = _fill_vertices(plotter.axes[1])
    ys = verts[np.isfinite(verts[:, 1]), 1]
    assert ys.min() == pytest.approx(-ys.max())


def test_residual_layer_averages_uncertainties(spec):
    plotter = ResidualPlotter(spectrum=spec, dpi=60, downsample=DOWNSAMPLE)
    plotter.plot()

    mask = plotter.valid_pixels & (plotter.dy > 0)
    d = np.where(mask, plotter.y - plotter.f, np.nan)
    dy = np.where(mask, plotter.dy, np.nan)

    line = _line(plotter.axes[1], "Residual")
    assert len(line.get_xdata()) == N_BINS
    np.testing.assert_allclose(line.get_xdata(), _bins(plotter.x))
    np.testing.assert_allclose(line.get_ydata(), _bins(d) / _bins(dy))


@pytest.mark.parametrize("cls", [DifferencePlotter, ResidualPlotter])
def test_downsample_one_is_full_resolution(spec, cls):
    plotter = cls(spectrum=spec, dpi=60, downsample=1)
    plotter.plot()
    label = "Difference" if cls is DifferencePlotter else "Residual"
    assert len(_line(plotter.axes[1], label).get_xdata()) == N
