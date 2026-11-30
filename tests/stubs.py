"""Synthetic spectrum and model builders for the plotting tests."""

from __future__ import annotations

import numpy as np
from quasar_decrypt.utils._spec import _Spec
from quasar_utils.setup import Info

_ARRAYS = (
    "_x", "_y", "_dy", "_dx", "_y_smooth", "_y_pl", "_y_fe", "_y_ba",
    "_y_hg", "_y_em", "_p_absorbed", "_x_log", "_y_log", "_dy_log",
)
_PIXELS = (
    "_rejected_pixels", "_absorbed_pixels", "_valid_pixels",
    "_log_valid_pixels",
)


def make_stub_spectrum(n: int = 400) -> _Spec:
    """Build a `_Spec` instance holding synthetic arrays (no fitting)."""
    rng = np.random.default_rng(0)
    x = np.linspace(1300.0, 3000.0, n)
    y_pl = 5.0 * (x / 2000.0) ** -1.5
    y_em = 3.0 * np.exp(-0.5 * ((x - 1549.0) / 15.0) ** 2)
    dy = np.full(n, 0.2)
    y = y_pl + y_em + rng.normal(0.0, 0.2, n)

    values = {
        "_x": x, "_y": y, "_dy": dy, "_dx": np.full(n, x[1] - x[0]),
        "_y_smooth": y_pl.copy(), "_y_pl": y_pl, "_y_fe": np.zeros(n),
        "_y_ba": np.zeros(n), "_y_hg": np.zeros(n), "_y_em": y_em,
        "_p_absorbed": np.zeros(n),
        "_x_log": np.log10(x), "_y_log": np.log10(y), "_dy_log": dy / y,
    }
    pixels = {name: np.zeros(n, dtype=bool) for name in _PIXELS}
    pixels["_valid_pixels"][:] = True
    pixels["_log_valid_pixels"][:] = True
    pixels["_absorbed_pixels"][5:15] = True
    pixels["_rejected_pixels"][20:25] = True
    pixels["_valid_pixels"][20:25] = False

    cls = type(
        "StubSpec",
        (_Spec,),
        {
            "__abstractmethods__": frozenset(),
            "mask": property(lambda self: np.ones(n, dtype=bool)),
            "title": "stub",
            "x_bounds": property(lambda self: (x[0], x[-1])),
        },
    )
    stub = object.__new__(cls)
    for name, arr in {**values, **pixels}.items():
        object.__setattr__(stub, name, arr)
    object.__setattr__(stub, "_no_original", True)
    object.__setattr__(stub, "x0", 1.0)
    object.__setattr__(stub, "y0", 1.0)
    object.__setattr__(stub, "info", Info())
    return stub


def make_scenarios(dpi: int = 60) -> dict:
    """Build one unplotted plotter per plot class that can be stubbed."""
    import astropy.units as u
    from quasar_models import GaussianModel, PowerLawModel

    from quasar_plotting import (
        AllTemplatesWithResidualsPlot,
        ContinuumWindowsPlotWithDifferences,
        ContinuumWindowsPlotWithResiduals,
        DifferencePlotter,
        EmissionLineComponentsWithDifferences,
        EmissionLineComponentsWithResiduals,
        QuickPlotter,
        ResidualPlotter,
        SimpleEmissionLineComponents,
    )

    windows = [(1400.0, 1500.0), (1600.0, 1700.0)]
    pl = PowerLawModel.create(2000.0, 1.0, 5.0, -1.5)
    line = GaussianModel.create(
        1549.0, 0.0, "n", name="CIV", strength=1.0, fwhm_v=3000.0,
    )
    dv = 5000.0 * u.km / u.s
    return {
        "quick": QuickPlotter(spectrum=make_stub_spectrum(), dpi=dpi),
        "difference": DifferencePlotter(
            spectrum=make_stub_spectrum(), dpi=dpi,
        ),
        "residual": ResidualPlotter(spectrum=make_stub_spectrum(), dpi=dpi),
        "quick_masked": QuickPlotter(
            spectrum=make_stub_spectrum(), dpi=dpi,
            xlim=(1500.0, 2500.0), title="Custom", subtitle_disable=True,
            yscale="log", legend_locs=("lower left",), n_sigma=2.0,
            downsample=2,
        ),
        "cont_residual": ContinuumWindowsPlotWithResiduals(
            model=pl, windows=windows, spectrum=make_stub_spectrum(),
            dpi=dpi,
        ),
        "cont_difference": ContinuumWindowsPlotWithDifferences(
            model=pl, windows=windows, spectrum=make_stub_spectrum(),
            dpi=dpi, verbose=2,
        ),
        "templates_residual": AllTemplatesWithResidualsPlot(
            model=pl, spectrum=make_stub_spectrum(), dpi=dpi,
        ),
        "emline_simple": SimpleEmissionLineComponents(
            spectrum=make_stub_spectrum(), model=line, pattern="CIV",
            dv=dv, verbose=2, dpi=dpi,
        ),
        "emline_residual": EmissionLineComponentsWithResiduals(
            spectrum=make_stub_spectrum(), model=line, pattern="CIV",
            dv=dv, verbose=1, dpi=dpi,
        ),
        "emline_difference": EmissionLineComponentsWithDifferences(
            spectrum=make_stub_spectrum(), model=line, pattern="CIV",
            dv=dv, verbose=3, dpi=dpi,
        ),
    }


def fingerprint(plotter) -> dict:
    """Summarise a plotted figure: artists, text, limits and pixels."""
    import hashlib

    def h(arr) -> str:
        arr = np.ascontiguousarray(np.asarray(arr, dtype=float))
        return hashlib.sha1(arr.tobytes()).hexdigest()[:8]

    out = {"n_axes": len(plotter.axes), "axes": []}
    for ax in plotter.axes:
        out["axes"].append({
            "title": (ax.get_title("left"), ax.get_title("right")),
            "xlabel": ax.get_xlabel(), "ylabel": ax.get_ylabel(),
            "xlim": tuple(round(v, 6) for v in ax.get_xlim()),
            "ylim": tuple(round(v, 6) for v in ax.get_ylim()),
            "scales": (ax.get_xscale(), ax.get_yscale()),
            "lines": [
                (
                    ln.get_label(), ln.get_color(), ln.get_linestyle(),
                    h(ln.get_xdata()), h(ln.get_ydata()),
                )
                for ln in ax.get_lines()
            ],
            "n_collections": len(ax.collections),
            "n_patches": len(ax.patches),
            "texts": [t.get_text() for t in ax.texts],
            "legend": None if ax.get_legend() is None else [
                t.get_text() for t in ax.get_legend().get_texts()
            ],
        })
    plotter.fig.canvas.draw()
    pixels = bytes(plotter.fig.canvas.buffer_rgba())
    out["pixels"] = hashlib.sha1(pixels).hexdigest()[:12]
    return out
