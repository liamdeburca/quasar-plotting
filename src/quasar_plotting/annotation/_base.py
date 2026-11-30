from collections.abc import Sequence
from typing import Union

from quasar_typing.astropy import QuantityType
from quasar_typing.matplotlib import AnnotationType

from quasar_plotting._base import PlotModel, internal_field


class _SimpleAnnotater(PlotModel):
    """
    Model for managing a simple, textbox annotation on a plot.
    """
    annotation_title: str = ""
    annotation_bullet: str = r"$\circ$"

    annotation_xy: tuple[float, float] = (0.95, 0.95)
    annotation_xycoords: str = "axes fraction"
    annotation_ha: str = "right"
    annotation_va: str = "top"
    annotation_fontsize: float | str = "small"

    verbose: int = 0

    annotation_lines_: list[str] = internal_field(default_factory=list)
    annotation_: AnnotationType | None = internal_field()

    @property
    def new_bullet_(self) -> str:
        return self.annotation_bullet + " "

    def _format_flux(self, flux: QuantityType) -> str:
        return self.info.units.formatFlux(flux, with_unit=False)

    def _format_wavelength(self, wavelength: QuantityType) -> str:
        return self.info.units.formatWavelength(wavelength, with_unit=False)

    def _format_fwhm(self, fwhm: QuantityType) -> str:
        return self.info.units.formatC(fwhm, with_unit=False)

    def _format_kms(self, value: QuantityType) -> str:
        return self.info.units.formatKMS(value, with_unit=False)

    def _format_unitless(self, value: float) -> str:
        return self.info.units.formatUnitless(value, with_unit=False)

    def _add_annotation(self) -> None:
        label = "\n".join(self.annotation_lines_)
        if self.annotation_title:
            label = self.annotation_title + "\n" + label

        self.annotation_ = self[0].annotate(
            label,
            xy=self.annotation_xy,
            xycoords=self.annotation_xycoords,
            ha=self.annotation_ha,
            va=self.annotation_va,
            fontsize=self.annotation_fontsize,
        )


class _FluxChecksAnnotater(_SimpleAnnotater):
    flux_checks: Union[QuantityType, Sequence[float], None] = None

    flux_checks_: list[float] = internal_field(default_factory=list)

    def _add_flux_checks_to_annotation(self, suffix: str) -> None:
        from numpy import interp, nanmax, nanmin

        self.flux_checks_.clear()
        if self.flux_checks is None:
            return

        lb, ub = getattr(self, 'xlim', (None, None))
        if lb is None:
            lb = nanmin(self.x_)
        if ub is None:
            ub = nanmax(self.x_)

        self.flux_checks_.extend(
            wave
            for wave in self.info.units.getUnitlessWavelength(self.flux_checks)
            if (lb <= wave) & (wave <= ub)
        )
        xp = self.x_[self.valid_pixels_]
        yp = getattr(self, f"y_{suffix}_")[self.valid_pixels_]
        if self.flux_checks_:
            self.annotation_lines_.append('\nFlux density @:')
            fluxs = interp(self.flux_checks_, xp, yp)
            for wave, flux in zip(self.flux_checks_, fluxs):
                _wave = self.info.units.formatWavelength(wave, with_unit=False)
                _flux = self.info.units.formatFlux(flux, with_unit=False)
                self.annotation_lines_.append(
                    self.new_bullet_ + f"{_wave}: {_flux}"
                )
