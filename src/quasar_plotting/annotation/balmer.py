from collections.abc import Sequence
from typing import Union

from astropy.units import Unit
from quasar_typing.astropy import QuantityType

from ..managers.model_manager import BalmerModelManager
from ._base import _FluxChecksAnnotater


class BalmerModelAnnotater(_FluxChecksAnnotater, BalmerModelManager):
    """
    Model for creating a textbox annotation for a BalmerModel on a plot.
    """
    # Override the default annotation title one
    annotation_title: str = ""
    flux_checks: Union[QuantityType, Sequence[float], None] = [3000.0, 3500.0, 4000.0] * Unit('angstrom')
    verbose: int = 1

    def format_annotation(self) -> None:
        ba_model = self.ba_model
        if ba_model is None or self.verbose == 0:
            return

        flux = ba_model.flux
        fwhm = ba_model.fwhm
        ratio = ba_model.ratio

        name_line = f"{ba_model.continuum_template.name}/{ba_model.series_template.name}:"
        flux_line = self.new_bullet_ + "flux: " + self._format_flux(flux.value)
        fwhm_line = self.new_bullet_ + "fwhm: " + self._format_kms(fwhm.value)
        ratio_line = self.new_bullet_ + "ratio: " + self._format_unitless(ratio.value)

        if self.verbose >= 2:
            flux_line += " " + self._format_flux(flux.bounds)
            fwhm_line += " " + self._format_kms(fwhm.bounds)
            ratio_line += " " + self._format_unitless(ratio.bounds)

        self.annotation_lines_.append(name_line)
        self.annotation_lines_.append(flux_line)
        self.annotation_lines_.append(fwhm_line)
        self.annotation_lines_.append(ratio_line)

        if self.verbose >= 3:
            seri = ba_model.series_template
            cont = ba_model.continuum_template

            x_norm_cont_line = self.new_bullet_ + "x-norm (cont.): " + self._format_wavelength(cont.x_norm)
            fwhm_norm_cont_line = self.new_bullet_ + "fwhm-norm (cont.): " + self._format_kms(cont.fwhm_norm)
            x_norm_seri_line = self.new_bullet_ + "x-norm (seri.): " + self._format_wavelength(seri.x_norm)
            fwhm_norm_seri_line = self.new_bullet_ + "fwhm-norm (seri.): " + self._format_kms(seri.fwhm_norm)

            self.annotation_lines_.append(x_norm_cont_line)
            self.annotation_lines_.append(fwhm_norm_cont_line)
            self.annotation_lines_.append(x_norm_seri_line)
            self.annotation_lines_.append(fwhm_norm_seri_line)

        self._add_flux_checks_to_annotation('ba')
        self._add_annotation()
