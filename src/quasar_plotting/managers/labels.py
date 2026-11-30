from quasar_plotting._base import PlotModel

from .misc import HoriLoc, VertLoc


class SingleLabelsManager(PlotModel):
    """Basic labels manager for a single subplot."""

    xlabel: str | None = "Rest wavelength"
    secaxlabel: str | None = "Observed wavelength"
    ylabel: str | None = "Flux density"

    with_units: bool = True
    xloc: HoriLoc = "right"
    secaxloc: HoriLoc = "right"
    yloc: VertLoc = "top"

    def _format_xlabel(self) -> None:
        if self.with_units:
            unit_str = self.info.units.wavelength_unit.to_string(
                "latex_inline"
            )
            xlabel = self.xlabel + f" ({unit_str})"
        else:
            xlabel = self.xlabel

        if self.sharex:
            self[0].set_xlabel(xlabel, loc=self.xloc)
        else:
            for ax in self:
                ax.set_xlabel(xlabel, loc=self.xloc)

    def _format_secaxlabel(self) -> None:
        if self.with_units:
            unit_str = self.info.units.wavelength_unit.to_string(
                "latex_inline"
            )
            secaxlabel = self.secaxlabel + f" ({unit_str})"
        else:
            secaxlabel = self.secaxlabel

        if self.sharex and 0 in self.secaxes:
            self.secaxes[0].set_xlabel(secaxlabel, loc=self.secaxloc)
        else:
            for secax in self.secaxes.values():
                secax.set_xlabel(secaxlabel, loc=self.secaxloc)

    def _format_ylabel(self) -> None:
        ylabel = self.ylabel
        if self.with_units:
            ylabel += (
                f" ({self.info.units.flux_unit.to_string('latex_inline')})"
            )

        self[0].set_ylabel(ylabel, loc=self.yloc)

    def format_labels(self) -> None:
        if self.xlabel:
            self._format_xlabel()
        if self.secaxlabel and self.secaxes:
            self._format_secaxlabel()
        if self.ylabel:
            self._format_ylabel()


# Two subplots


class DoubleLabelsManager(PlotModel):
    """Labels manager for a double subplot."""

    xlabel: str | None = "Rest wavelength"
    secaxlabel: str | None = "Observed wavelength"
    y0label: str | None = "Flux density"
    y1label: str | None = None

    with_units: bool = True
    xloc: HoriLoc = "right"
    secaxloc: HoriLoc = "right"
    y0loc: VertLoc = "top"
    y1loc: VertLoc = "center"

    def _format_xlabel(self) -> None:
        xlabel = self.xlabel
        if self.with_units:
            xlabel += f" ({self.info.units.wavelength_unit.to_string('latex_inline')})"

        if self.sharex:
            self[-1].set_xlabel(xlabel, loc=self.xloc)
        else:
            for ax in self:
                ax.set_xlabel(xlabel, loc=self.xloc)

    def _format_secaxlabel(self) -> None:
        if self.with_units:
            unit_str = self.info.units.wavelength_unit.to_string(
                "latex_inline"
            )
            secaxlabel = self.secaxlabel + f" ({unit_str})"
        else:
            secaxlabel = self.secaxlabel

        if self.sharex and 0 in self.secaxes:
            self.secaxes[0].set_xlabel(secaxlabel, loc=self.secaxloc)
        else:
            for secax in self.secaxes.values():
                secax.set_xlabel(secaxlabel, loc=self.secaxloc)

    def _format_y0label(self) -> None:
        ylabel = self.y0label
        if self.with_units:
            ylabel += (
                f" ({self.info.units.flux_unit.to_string('latex_inline')})"
            )

        self[0].set_ylabel(ylabel, loc=self.y0loc)

    def _format_y1label(self) -> None:
        self[1].set_ylabel(self.y1label, loc=self.y1loc)

    def format_labels(self) -> None:
        if self.xlabel:
            self._format_xlabel()
        if self.secaxlabel and self.secaxes:
            self._format_secaxlabel()
        if self.y0label:
            self._format_y0label()
        if self.y1label:
            self._format_y1label()


class DoubleLabelsManagerDifference(DoubleLabelsManager):
    """Labels manager for a double subplot with a data-model difference window."""

    y1label: str | None = r"$\Delta$"
    y1loc: VertLoc = "center"


class DoubleLabelsManagerResidual(DoubleLabelsManager):
    """Labels manager for a double subplot with a data-model residuals window."""

    y1label: str | None = r"$\chi$"
    y1loc: VertLoc = "center"


# Three subplots


class TripleLabelsManager(DoubleLabelsManager):
    """Labels manager for a triple subplot."""

    y2label: str | None = None
    y2loc: VertLoc = "center"

    def _format_y2label(self) -> None:
        self[2].set_ylabel(self.y2label, loc=self.y2loc)

    def format_labels(self) -> None:
        super().format_labels()
        if self.y2label:
            self._format_y2label()


class TripleLabelsManagerDifferenceAndTemplate(TripleLabelsManager):
    """Labels manager for a triple subplot with a data-model difference window
    and a template window."""

    y1label: str | None = r"$\Delta$"
    y1loc: VertLoc = "center"

    y2label: str | None = "Template"
    y2loc: VertLoc = "center"


class TripleLabelsManagerResidualAndTemplate(TripleLabelsManager):
    """Labels manager for a triple subplot with a data-model residuals window
    and a template window."""

    y1label: str | None = r"$\chi$"
    y1loc: VertLoc = "center"

    y2label: str | None = "Template"
    y2loc: VertLoc = "center"
