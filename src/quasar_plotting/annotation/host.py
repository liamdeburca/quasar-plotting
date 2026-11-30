from collections.abc import Sequence
from typing import Union

from astropy.units import Unit
from quasar_typing.astropy import QuantityType

from ..managers.model_manager import HostGalaxyModelManager
from ._base import _FluxChecksAnnotater


class HostGalaxyModelAnnotater(_FluxChecksAnnotater, HostGalaxyModelManager):
    """
    Model for creating a textbox annotation for a HostGalaxyModel on a plot.
    """
    # Override the default annotation title one
    annotation_title: str = ""
    flux_checks: Union[QuantityType, Sequence[float], None] = [4000.0, 5000.0, 6000.0, 7000.0] * Unit('angstrom')
    verbose: int = 1

    def format_annotation(self) -> None:
        hg_model = self.hg_model
        if hg_model is None or self.verbose == 0:
            return

        flux = hg_model.flux
        fwhm = hg_model.fwhm

        name_line = hg_model.name + ":"
        flux_line = self.new_bullet_ + "flux: " + self._format_flux(flux.value)
        fwhm_line = self.new_bullet_ + "fwhm: " + self._format_kms(fwhm.value)

        if self.verbose >= 2:
            flux_line += " " + self._format_flux(flux.bounds)
            fwhm_line += " " + self._format_kms(fwhm.bounds)

        self.annotation_lines_.append(name_line)
        self.annotation_lines_.append(flux_line)
        self.annotation_lines_.append(fwhm_line)

        if self.verbose >= 3:
            temp = hg_model.template
            x_norm_line = self.new_bullet_ + "x-norm: " + self._format_wavelength(temp.x_norm)
            fwhm_norm_line = self.new_bullet_ + "fwhm-norm: " + self._format_kms(temp.fwhm_norm)
            self.annotation_lines_.append(x_norm_line)
            self.annotation_lines_.append(fwhm_norm_line)

        self._add_flux_checks_to_annotation('hg')
        self._add_annotation()
