"""
Test module: the plotters use the line-list annotater consistently.

Every plotter that mixes in the (optional) line list must draw nothing by
default, draw on every axis once enabled, and call ``format_linelist`` after
the limits are final and before the legends are built. The emission-line
plotters do not take part.
"""

import inspect

import pytest
from stubs import make_scenarios

import quasar_plotting as plotting
from quasar_plotting.annotation import (
    LineListAnnotater,
    OptionalLineListAnnotater,
)

PLOTTERS = {
    name: getattr(plotting, name)
    for names in plotting._import_structure.values()
    for name in names
}
WITH_LINELIST = sorted(
    n for n, c in PLOTTERS.items() if issubclass(c, LineListAnnotater)
)
WITHOUT_LINELIST = sorted(set(PLOTTERS) - set(WITH_LINELIST))
SCENARIOS = [
    "quick",
    "quick_masked",
    "difference",
    "residual",
    "cont_residual",
    "cont_difference",
    "templates_residual",
]


def _plot(name: str, **kwargs):
    plotter = make_scenarios()[name]
    for key, value in kwargs.items():
        setattr(plotter, key, value)
    return plotter.plot()


# --- Class structure --------------------------------------------------------


def test_the_split_between_plotters_with_and_without_a_linelist():
    assert len(WITH_LINELIST) == 36
    assert WITHOUT_LINELIST == [
        "EmissionLineComponentsWithDifferences",
        "EmissionLineComponentsWithResiduals",
        "SimpleEmissionLineComponents",
    ]


@pytest.mark.parametrize("name", WITH_LINELIST)
def test_no_plotter_enables_the_linelist_by_default(name):
    cls = PLOTTERS[name]
    assert issubclass(cls, OptionalLineListAnnotater)
    assert cls.model_fields["show_linelist"].default is False


@pytest.mark.parametrize("name", WITH_LINELIST)
def test_the_linelist_fields_are_inherited_unchanged(name):
    fields = PLOTTERS[name].model_fields
    assert {f for f in fields if f.startswith("linelist")} == {
        f for f in LineListAnnotater.model_fields if f.startswith("linelist")
    }


# --- Where format_linelist is called -----------------------------------------


@pytest.mark.parametrize("name", WITH_LINELIST)
def test_format_linelist_runs_between_limits_and_legends(name):
    """It reads the final x-limits, and must not add legend entries."""
    source = inspect.getsource(PLOTTERS[name].plot)
    assert source.count("self.format_linelist()") == 1
    assert (
        source.index("self.format_limits()")
        < source.index("self.format_linelist()")
        < source.index("self.format_legends()")
    )


@pytest.mark.parametrize("name", WITHOUT_LINELIST)
def test_plotters_without_the_mixin_do_not_call_it(name):
    assert "format_linelist" not in inspect.getsource(PLOTTERS[name].plot)


@pytest.mark.parametrize("name", WITH_LINELIST)
def test_the_annotation_still_comes_before_the_linelist(name):
    source = inspect.getsource(PLOTTERS[name].plot)
    if "self.format_annotation()" in source:
        assert (
            source.index("self.format_annotation()")
            < source.index("self.format_linelist()")
        )


# --- Behaviour on plotted figures --------------------------------------------


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_nothing_is_drawn_by_default(scenario):
    plotter = _plot(scenario)
    assert not plotter.linelist_lines_
    assert not plotter.linelist_line_annotations_


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_enabling_adds_one_line_per_label_and_axis(scenario):
    off = _plot(scenario)
    on = _plot(scenario, show_linelist=True)

    assert on.linelist_lines_
    for idx, (ax_off, ax_on) in enumerate(zip(off.axes, on.axes)):
        expected = sum(idx in by_axis for by_axis in on.linelist_lines_.values())
        assert len(ax_on.lines) - len(ax_off.lines) == expected
    assert set(on.linelist_line_annotations_) == set(on.linelist_lines_)


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_every_line_is_inside_the_final_limits(scenario):
    plotter = _plot(scenario, show_linelist=True)
    for by_axis in plotter.linelist_lines_.values():
        for idx, line in by_axis.items():
            lb, ub = sorted(plotter.axes[idx].get_xlim())
            assert lb <= line.get_xdata()[0] <= ub


def test_the_user_xlim_decides_which_lines_are_drawn():
    plotter = _plot("quick_masked", show_linelist=True)
    assert plotter.xlim == (1500.0, 2500.0)
    assert set(plotter.linelist_lines_) == {"CIV", "HeII", "CIII"}


def test_labels_are_only_written_on_the_first_axis():
    plotter = _plot("cont_residual", show_linelist=True)
    assert len(plotter.axes) == 2
    texts = {t.get_text() for t in plotter.axes[0].texts}
    assert set(plotter.linelist_line_annotations_) <= texts
    labels = set(plotter.linelist_line_annotations_)
    assert not labels & {t.get_text() for t in plotter.axes[1].texts}


def test_the_legend_is_unaffected():
    off = _plot("quick")
    on = _plot("quick", show_linelist=True)

    def entries(plotter):
        return [[t.get_text() for t in leg.get_texts()] for leg in plotter.legends_]

    assert entries(on) == entries(off)


def test_a_custom_linelist_reaches_the_figure():
    plotter = _plot(
        "quick",
        linelist={"mine": "1700 angstrom", "nm": "0.2 micron"},
        show_linelist=True,
    )
    assert set(plotter.linelist_lines_) == {"mine", "nm"}
    xs = {
        label: by_axis[0].get_xdata()[0]
        for label, by_axis in plotter.linelist_lines_.items()
    }
    assert xs == pytest.approx({"mine": 1700.0, "nm": 2000.0})


def test_reformatting_does_not_stack_lines():
    plotter = _plot("residual", show_linelist=True)
    first = [len(ax.lines) for ax in plotter.axes]
    plotter.format_linelist()
    assert [len(ax.lines) for ax in plotter.axes] == first


def test_the_linelist_coexists_with_the_model_annotation():
    plotter = _plot("cont_residual", show_linelist=True)
    assert plotter.annotation_ is not None
    assert plotter.linelist_line_annotations_
    assert plotter.annotation_ not in plotter.linelist_line_annotations_.values()


def test_the_linelist_is_drawn_next_to_the_secondary_axis():
    plotter = _plot("quick", redshift=2.0, show_linelist=True)
    assert list(plotter.secaxes) == [0]
    assert plotter.linelist_lines_


def test_styling_fields_reach_every_artist():
    plotter = _plot(
        "residual",
        show_linelist=True,
        linelist_color="tab:green",
        linelist_linestyle="dashed",
        linelist_linewidth=2.5,
        linelist_rotation=45,
    )
    for by_axis in plotter.linelist_lines_.values():
        for line in by_axis.values():
            assert line.get_color() == "tab:green"
            assert line.get_linestyle() == "--"
            assert line.get_linewidth() == 2.5
    for text in plotter.linelist_line_annotations_.values():
        assert text.get_rotation() == 45


def test_the_emission_line_plotters_reject_linelist_fields():
    from pydantic import ValidationError

    scenario = make_scenarios()["emline_simple"]
    with pytest.raises(ValidationError):
        type(scenario)(
            spectrum=scenario.spectrum,
            model=scenario.model,
            pattern="CIV",
            dv=scenario.dv,
            show_linelist=True,
        )
