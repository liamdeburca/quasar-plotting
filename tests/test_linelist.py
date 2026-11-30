"""Test module: the line-list annotater draws, replaces and filters lines."""

from types import SimpleNamespace
from typing import Any

import matplotlib.pyplot as plt
import pytest
from astropy.units import angstrom, nm
from pydantic import ValidationError

from quasar_plotting.annotation import (
    LineListAnnotater,
    OptionalLineListAnnotater,
)
from quasar_plotting.annotation.linelist import (
    DEFAULT_LINES,
    _get_unitless_linelist,
)

INFO = SimpleNamespace(units=SimpleNamespace(wavelength_unit=angstrom))


class _Annotater(LineListAnnotater):
    axes: list[Any]
    info: Any


def _make(xlims, **kwargs) -> _Annotater:
    _, axes = plt.subplots(len(xlims), 1, squeeze=False)
    axes = axes[:, 0]
    for ax, xlim in zip(axes, xlims):
        ax.set_xlim(*xlim)
    return _Annotater(axes=list(axes), info=INFO, **kwargs)


def test_it_is_exported_from_the_package():
    from quasar_plotting import annotation

    assert annotation.LineListAnnotater is LineListAnnotater


def test_wavelengths_are_converted_to_the_plotted_unit():
    result = _get_unitless_linelist(
        {"a": "1 nm", "b": 5.0, "c": 2 * nm}, INFO.units,
    )
    assert result == pytest.approx({"a": 10.0, "b": 5.0, "c": 20.0})


def test_default_lines_are_not_shared_between_instances():
    first = _make([(1000, 7000)])
    first.linelist["extra"] = 1.0
    assert "extra" not in _make([(1000, 7000)]).linelist
    assert "extra" not in DEFAULT_LINES


def test_a_line_is_drawn_on_every_axis_and_labelled_once():
    ann = _make([(1500, 1600)] * 2)
    ann.format_linelist()
    assert set(ann.linelist_lines_) == {"CIV"}
    assert set(ann.linelist_lines_["CIV"]) == {0, 1}
    assert set(ann.linelist_line_annotations_) == {"CIV"}
    assert [len(ax.lines) for ax in ann.axes] == [1, 1]


def test_lines_outside_the_limits_are_skipped():
    ann = _make([(1500, 1600)], linelist={"in": 1550.0, "out": 3000.0})
    ann.format_linelist()
    assert set(ann.linelist_lines_) == {"in"}


def test_calling_twice_replaces_lines_on_every_axis():
    ann = _make([(1500, 1600)] * 3)
    ann.format_linelist()
    ann.format_linelist()
    assert [len(ax.lines) for ax in ann.axes] == [1, 1, 1]
    assert len(ann.linelist_line_annotations_) == 1


def test_an_inverted_axis_still_gets_its_lines():
    ann = _make([(1600, 1500)])
    ann.format_linelist()
    assert set(ann.linelist_lines_) == {"CIV"}


def test_an_empty_list_clears_previous_lines():
    ann = _make([(1500, 1600)])
    ann.format_linelist()
    ann.linelist = {}
    ann.format_linelist()
    assert not ann.axes[0].lines
    assert not ann.linelist_lines_


@pytest.mark.parametrize("name", ["linelist_color", "linelist_fontsize"])
def test_style_fields_reach_the_annotation(name):
    value = {"linelist_color": "red", "linelist_fontsize": 12}[name]
    ann = _make([(1500, 1600)], **{name: value})
    ann.format_linelist()
    text = ann.linelist_line_annotations_["CIV"]
    got = {
        "linelist_color": text.get_color(),
        "linelist_fontsize": text.get_fontsize(),
    }
    assert got[name] == value


# --- OptionalLineListAnnotater ----------------------------------------------


class _OptionalAnnotater(OptionalLineListAnnotater):
    axes: list[Any]
    info: Any


def _make_optional(xlims, **kwargs) -> _OptionalAnnotater:
    _, axes = plt.subplots(len(xlims), 1, squeeze=False)
    for ax, xlim in zip(axes[:, 0], xlims):
        ax.set_xlim(*xlim)
    return _OptionalAnnotater(axes=list(axes[:, 0]), info=INFO, **kwargs)


def test_the_optional_class_is_exported_from_the_package():
    from quasar_plotting import annotation

    assert annotation.OptionalLineListAnnotater is OptionalLineListAnnotater
    assert issubclass(OptionalLineListAnnotater, LineListAnnotater)


def test_the_plain_class_is_enabled_and_the_optional_class_is_not():
    assert LineListAnnotater.model_fields["show_linelist"].default is True
    assert (
        OptionalLineListAnnotater.model_fields["show_linelist"].default
        is False
    )


def test_the_classes_differ_only_in_the_show_flag():
    plain = LineListAnnotater.model_fields
    optional = OptionalLineListAnnotater.model_fields
    assert plain.keys() == optional.keys()
    differing = {
        name for name in plain
        if plain[name].default != optional[name].default
        and plain[name].default_factory is None
    }
    assert differing == {"show_linelist"}


def test_the_optional_class_draws_nothing_by_default():
    ann = _make_optional([(1500, 1600)] * 2)
    ann.format_linelist()
    assert [len(ax.lines) for ax in ann.axes] == [0, 0]
    assert not ann.linelist_lines_
    assert not ann.linelist_line_annotations_


def test_show_linelist_enables_the_optional_class():
    ann = _make_optional(
        [(1500, 1600)] * 2, show_linelist=True, linelist_color="red",
    )
    ann.format_linelist()
    assert [len(ax.lines) for ax in ann.axes] == [1, 1]
    assert ann.linelist_line_annotations_["CIV"].get_color() == "red"


def test_a_color_alone_does_not_enable_the_optional_class():
    ann = _make_optional([(1500, 1600)], linelist_color="red")
    ann.format_linelist()
    assert not ann.axes[0].lines


def test_enabling_after_construction_takes_effect_on_the_next_call():
    ann = _make_optional([(1500, 1600)])
    ann.format_linelist()
    assert not ann.axes[0].lines

    ann.show_linelist = True
    ann.format_linelist()
    assert len(ann.axes[0].lines) == 1


def test_disabling_removes_lines_drawn_earlier():
    ann = _make_optional([(1500, 1600)] * 2, show_linelist=True)
    ann.format_linelist()
    ann.show_linelist = False
    ann.format_linelist()
    assert [len(ax.lines) for ax in ann.axes] == [0, 0]
    assert not ann.linelist_lines_
    assert not ann.linelist_line_annotations_


def test_the_plain_class_can_be_switched_off():
    ann = _make(
        [(1500, 1600)], show_linelist=False,
    )
    ann.format_linelist()
    assert not ann.axes[0].lines


def test_a_linelist_alone_does_not_enable_the_optional_class():
    ann = _make_optional([(1500, 1600)], linelist={"x": 1550.0})
    ann.format_linelist()
    assert not ann.axes[0].lines


def test_an_enabled_empty_linelist_draws_nothing():
    ann = _make_optional([(1500, 1600)], show_linelist=True, linelist={})
    ann.format_linelist()
    assert not ann.axes[0].lines


def test_the_flag_and_color_must_have_valid_types():
    with pytest.raises(ValidationError):
        _make_optional([(1500, 1600)], show_linelist="maybe")
    with pytest.raises(ValidationError):
        _make_optional([(1500, 1600)], linelist_color=None)
    with pytest.raises(ValidationError):
        _make_optional([(1500, 1600)], linelist_color=3)
