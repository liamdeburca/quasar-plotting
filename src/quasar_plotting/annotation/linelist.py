from itertools import product

from pydantic import Field
from quasar_typing.astropy import QuantityType
from quasar_typing.matplotlib import AnnotationType, Line2DType
from quasar_utils.typing import UnitsInfoType

from quasar_plotting._base import PlotModel, internal_field
from quasar_plotting.rcparams_utils import (
    get_xtick_minor_size,
    get_xtick_minor_width,
)

DEFAULT_LINES: dict[str, str] = {
    r"$\mathrm{Ly}\alpha$": "1215.56 angstrom",
    "NV":   "1240.15 angstrom",

    "SiIV": "1396.75 angstrom",

    "NIV":  "1486.50 angstrom",
    "CIV":  "1549.05 angstrom",
    "HeII": "1640.42 angstrom",

    "CIII": "1908.73 angstrom",

    "MgII": "2798.75 angstrom",

    r"$\mathrm{H}\varepsilon$": "3970.07 angstrom",
    r"$\mathrm{H}\delta$": "4101.73 angstrom",
    r"$\mathrm{H}\gamma$": "4340.46 angstrom",

    r"$\mathrm{H}\beta$": "4861.32 angstrom",
    "[OIII]": "5006.84 angstrom",

    r"$\mathrm{H}\alpha$": "6562.79 angstrom",
}



def _get_unitless_linelist(
    linelist: dict[str, float | QuantityType | str],
    uinfo: UnitsInfoType,
) -> dict[str, float]:
    """
    Convert a line list to plain wavelengths in the plotted unit.

    Parameters
    ----------
    linelist : dict[str, float | QuantityType | str]
        Mapping from label to rest-frame wavelength. Strings are parsed as
        quantities (e.g. ``"1549.05 angstrom"``); bare floats are assumed to
        already be in the wavelength unit of `uinfo`.
    uinfo : UnitsInfoType
        Units of the plotted spectrum.

    Returns
    -------
    dict[str, float]
        Mapping from label to wavelength (in ``uinfo.wavelength_unit``).
    """
    from astropy.units import Quantity

    result: dict[str, float] = {}
    for label, line in linelist.items():
        if isinstance(line, str):
            line = Quantity(line)

        if isinstance(line, Quantity):
            line = float(line.to(uinfo.wavelength_unit).value)

        result[label] = line
    return result


class LineListAnnotater(PlotModel):
    """
    Model for marking rest-frame line wavelengths on a plot.

    A dotted vertical line is drawn on every axis at each wavelength inside
    the x-limits, and the label is written along the line on the first axis.
    The wavelengths are plotted as given, so they are only rest-frame if the
    primary x-axis is (the observed-frame axis is the secondary one).

    Notes
    -----
    `format_linelist` reads the x-limits of the axes, so it must be called
    after `format_limits`. Calling it again replaces the previous lines.
    """
    linelist: dict[str, float | QuantityType | str] = Field(
        default_factory=DEFAULT_LINES.copy,
    )

    show_linelist: bool = True
    linelist_color: str = "black"
    linelist_linestyle: str = "dotted"
    linelist_linewidth: float = Field(default_factory=get_xtick_minor_width)
    linelist_fontsize: float | str = Field(default_factory=get_xtick_minor_size)
    linelist_rotation: float = 90

    # Artists, keyed by label and then by the index of their axis
    linelist_lines_: dict[str, dict[int, Line2DType]] = internal_field(
        default_factory=dict,
    )
    linelist_line_annotations_: dict[str, AnnotationType] = internal_field(
        default_factory=dict,
    )

    def _clear_linelist(self) -> None:
        for line2d_by_axis in self.linelist_lines_.values():
            for line2d in line2d_by_axis.values():
                line2d.remove()
        self.linelist_lines_.clear()

        for annotation in self.linelist_line_annotations_.values():
            annotation.remove()
        self.linelist_line_annotations_.clear()

    def format_linelist(self) -> None:
        self._clear_linelist()
        if not self.show_linelist or not self.linelist:
            return

        units_info: UnitsInfoType = self.info.units

        for (label, line), (idx, ax) in product(
            _get_unitless_linelist(self.linelist, units_info).items(),
            enumerate(self.axes),
        ):
            lb, ub = sorted(ax.get_xlim())
            if line < lb or ub < line:
                continue

            self.linelist_lines_.setdefault(label, {})[idx] = ax.axvline(
                line,
                color=self.linelist_color,
                linestyle=self.linelist_linestyle,
                linewidth=self.linelist_linewidth,
            )
            if idx == 0:
                self.linelist_line_annotations_[label] = ax.annotate(
                    label,
                    xy=(line, 1.0),
                    xycoords=ax.get_xaxis_transform(),
                    ha="left",
                    va="top",
                    color=self.linelist_color,
                    fontsize=self.linelist_fontsize,
                    rotation=self.linelist_rotation,
                )


class OptionalLineListAnnotater(LineListAnnotater):
    """
    Version of `LineListAnnotater` where the addition of a linelist is disabled
    by default; set ``show_linelist=True`` to enable it.
    """
    show_linelist: bool = False


if __name__ == "__main__":
    print("DEFAULT_LINELIST:")
    for label, line in DEFAULT_LINES.items():
        print(f"{label}: {line}")
