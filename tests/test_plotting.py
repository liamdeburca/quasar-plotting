"""Tests for the Pydantic-based plotting models."""

import astropy.units as u
import pytest
from pydantic import BaseModel, ValidationError
from stubs import fingerprint, make_scenarios, make_stub_spectrum

from quasar_plotting import (
    ContinuumWindowsPlotWithResiduals,
    QuickPlotter,
)
from quasar_plotting._base import PlotModel
from quasar_plotting.managers import SinglePlotManager

SCENARIOS = tuple(make_scenarios())
EXPECTED_AXES = {
    "quick": 1,
    "quick_masked": 1,
    "difference": 2,
    "residual": 2,
    "cont_residual": 2,
    "cont_difference": 2,
    "templates_residual": 3,
    "emline_simple": 1,
    "emline_residual": 2,
    "emline_difference": 2,
}


@pytest.mark.parametrize("name", SCENARIOS)
def test_plot_runs_and_populates_figure(name):
    plotter = make_scenarios()[name]
    assert plotter.plot() is plotter

    fp = fingerprint(plotter)
    assert fp["n_axes"] == EXPECTED_AXES[name]
    assert fp["axes"][0]["lines"], "no lines drawn on the main axes"
    assert fp["axes"][0]["xlabel"] or fp["n_axes"] > 1


def test_quick_plot_draws_expected_artists():
    plotter = QuickPlotter(spectrum=make_stub_spectrum(), dpi=60).plot()

    labels = [line.get_label() for line in plotter[0].get_lines()]
    assert {"Data", "Model", "P.L.", "Lines"} <= set(labels)
    assert plotter.data_line_ is not None
    assert plotter.fit_line_ is not None
    assert plotter.error_fill_0_ is not None
    assert len(plotter.legends_) == 1


def test_windows_are_drawn_on_every_axis():
    plotter = make_scenarios()["cont_residual"].plot()

    assert len(plotter.window_patches) == 2 * len(plotter)


def test_internal_fields_have_trailing_underscore_and_are_hidden():
    plotter = QuickPlotter(spectrum=make_stub_spectrum(), dpi=60).plot()

    assert "data_line_" in type(plotter).model_fields
    assert "data_line_" not in repr(plotter)
    assert "data_line_" not in plotter.model_dump(exclude={"spectrum"})


def test_no_field_has_a_leading_underscore():
    def subclasses(cls):
        for sub in cls.__subclasses__():
            yield sub
            yield from subclasses(sub)

    import quasar_plotting as plotting

    for names in plotting._import_structure.values():
        for name in names:
            getattr(plotting, name)  # load every plotter

    for cls in set(subclasses(PlotModel)):
        bad = [name for name in cls.model_fields if name.startswith("_")]
        assert not bad, f"{cls.__name__}: {bad}"


def test_models_are_pydantic():
    assert issubclass(QuickPlotter, BaseModel)


def test_positional_arguments_are_rejected():
    with pytest.raises(TypeError):
        QuickPlotter(make_stub_spectrum())


def test_unknown_keyword_is_rejected():
    with pytest.raises(ValidationError):
        QuickPlotter(spectrum=make_stub_spectrum(), bogus=1)


def test_fixed_layout_fields_reject_other_values():
    with pytest.raises(ValidationError):
        SinglePlotManager(spectrum=make_stub_spectrum(), nrows=2)


def test_invalid_scale_is_rejected():
    with pytest.raises(ValidationError):
        QuickPlotter(spectrum=make_stub_spectrum(), yscale="symlog")


def test_flux_checks_quantity_is_preserved():
    checks = [1500.0, 2000.0] * u.AA
    plotter = ContinuumWindowsPlotWithResiduals(
        model=make_scenarios()["cont_residual"].model,
        windows=[(1400.0, 1500.0)],
        spectrum=make_stub_spectrum(),
        flux_checks=checks,
        dpi=60,
    )
    assert isinstance(plotter.flux_checks, u.Quantity)
    plotter.plot()
    assert plotter.flux_checks_ == [1500.0, 2000.0]
