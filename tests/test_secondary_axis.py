"""Test module: observed-frame secondary x-axis from 'redshift'."""

import pytest
from stubs import make_stub_spectrum

from quasar_plotting import (
    DifferencePlotter,
    QuickPlotter,
    ResidualPlotter,
)

Z = 1.5


@pytest.fixture
def spec():
    return make_stub_spectrum(400)


def test_no_secondary_axis_without_redshift(spec):
    plotter = QuickPlotter(spectrum=spec, dpi=60).plot()
    assert plotter.secaxes == {}


def test_secondary_axis_converts_to_observed_frame(spec):
    plotter = QuickPlotter(spectrum=spec, dpi=60, redshift=Z).plot()
    plotter.fig.canvas.draw()  # secondary limits update on draw
    secax = plotter.secaxes[0]

    lo, hi = plotter.axes[0].get_xlim()
    sec_lo, sec_hi = secax.get_xlim()
    assert sec_lo == pytest.approx(lo * (1 + Z))
    assert sec_hi == pytest.approx(hi * (1 + Z))
    assert secax.get_xlabel().startswith("Observed wavelength")


def test_secondary_axis_follows_xlim(spec):
    plotter = QuickPlotter(
        spectrum=spec, dpi=60, redshift=Z, xlim=(1500.0, 2500.0)
    ).plot()
    plotter.fig.canvas.draw()
    assert plotter.secaxes[0].get_xlim() == pytest.approx(
        (1500.0 * (1 + Z), 2500.0 * (1 + Z))
    )


@pytest.mark.parametrize("cls", [DifferencePlotter, ResidualPlotter])
def test_shared_x_gets_a_single_secondary_axis(spec, cls):
    plotter = cls(spectrum=spec, dpi=60, redshift=Z).plot()
    assert list(plotter.secaxes) == [0]


def test_secondary_axis_does_not_change_data(spec):
    a = QuickPlotter(spectrum=spec, dpi=60).plot()
    b = QuickPlotter(spectrum=spec, dpi=60, redshift=Z).plot()
    la, lb = a.axes[0].get_lines()[0], b.axes[0].get_lines()[0]
    assert (la.get_xdata() == lb.get_xdata()).all()
