"""The ``*plot`` methods hand the plotters a valid spectrum and class."""

import pytest
from stubs import make_stub_spectrum

from quasar_decrypt.balmer import BalmerWindows
from quasar_decrypt.continuum import ContinuumWindows
from quasar_decrypt.host import HostWindows
from quasar_decrypt.iron import IronWindows
from quasar_decrypt.lines import LWindow
from quasar_decrypt.utils._spec import _Spec

_MODEL = object()  # the model is passed through; never inspected here


def _fake(cls, spectrum):
    """An instance of ``cls`` holding only its spectrum (no fitting)."""
    ns = {
        "__abstractmethods__": frozenset(),
        "window_bounds": property(lambda self: [(1400.0, 1500.0)]),
    }
    sub = type(f"Fake{cls.__name__}", (cls,), ns)
    fake = sub.__new__(sub)
    object.__setattr__(fake, "spectrum", spectrum)
    return fake


def _call(obj, method, **kwargs):
    """Call a ``*plot`` method and return what it hands the plotter."""
    seen = {}

    def spy(*, plotter_cls, lazy, plotter_args, plotter_kwargs):
        seen.update(cls=plotter_cls, args=plotter_args)

    object.__setattr__(obj, "_plot_helper", spy)
    getattr(obj, method)(model=_MODEL, **kwargs)
    return seen


WINDOW_LISTS = [BalmerWindows, ContinuumWindows, HostWindows, IronWindows]
MODES = {"residual": "WithResiduals", "difference": "WithDifferences"}


def _check(seen, spectrum):
    assert seen["args"]["spectrum"] is spectrum
    assert isinstance(seen["args"]["spectrum"], _Spec)
    assert seen["args"]["model"] is _MODEL


@pytest.mark.parametrize("cls", WINDOW_LISTS)
@pytest.mark.parametrize("mode", MODES)
def test_windowsplot_passes_the_spectrum(cls, mode):
    spectrum = make_stub_spectrum()
    seen = _call(_fake(cls, spectrum), "windowsplot", mode=mode)

    _check(seen, spectrum)
    assert seen["cls"].__name__.endswith(MODES[mode])
    assert seen["cls"].__name__.startswith(cls.__name__.removesuffix("Windows"))


@pytest.mark.parametrize("cls", [BalmerWindows, HostWindows, IronWindows])
@pytest.mark.parametrize("mode", MODES)
@pytest.mark.parametrize("with_windows", [True, False])
def test_templatesplot_passes_the_spectrum(cls, mode, with_windows):
    spectrum = make_stub_spectrum()
    seen = _call(
        _fake(cls, spectrum),
        "templatesplot",
        mode=mode,
        with_windows=with_windows,
    )

    _check(seen, spectrum)
    name = seen["cls"].__name__
    assert ("Windows" in name) is with_windows
    assert ("Residuals" if mode == "residual" else "Differences") in name


@pytest.mark.parametrize(
    ("mode", "name"),
    [
        ("simple", "SimpleEmissionLineComponents"),
        ("difference", "EmissionLineComponentsWithDifferences"),
        ("residual", "EmissionLineComponentsWithResiduals"),
    ],
)
def test_componentsplot_passes_the_spectrum(mode, name):
    spectrum = make_stub_spectrum()
    seen = _call(
        _fake(LWindow, spectrum),
        "componentsplot",
        pattern="CIV",
        dv=5000.0,
        mode=mode,
    )

    _check(seen, spectrum)
    assert seen["cls"].__name__ == name


def test_componentsplot_rejects_an_invalid_mode():
    with pytest.raises(ValueError, match="Invalid mode"):
        _call(
            _fake(LWindow, make_stub_spectrum()),
            "componentsplot",
            pattern="CIV",
            dv=5000.0,
            mode="bogus",
        )


@pytest.mark.parametrize("cls", [*WINDOW_LISTS, LWindow])
def test_a_window_is_not_a_valid_plotter_spectrum(cls):
    """Why the methods must pass ``self.spectrum``, not ``self``."""
    from pydantic import ValidationError

    from quasar_plotting import QuickPlotter

    spectrum = make_stub_spectrum()
    window = _fake(cls, spectrum)

    with pytest.raises(ValidationError):
        QuickPlotter(spectrum=window)
    assert QuickPlotter(spectrum=window.spectrum).spectrum is spectrum
