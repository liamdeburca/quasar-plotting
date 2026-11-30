from collections.abc import Sequence
from typing import Union

from astropy.units import Unit
from quasar_typing.astropy import QuantityType

from ..managers.model_manager import IronModelManager
from ._base import _FluxChecksAnnotater


class IronModelAnnotater(_FluxChecksAnnotater, IronModelManager):
    """
    Model for creating a textbox annotation for one or more IronModels on a plot.
    """
    # Override the default annotation title one
    annotation_title: str = ""
    flux_checks: Union[QuantityType, Sequence[float], None] = [1, 2, 3, 4, 5, 6, 7] * Unit('1000 angstrom')
    verbose: int = 1

    def format_annotation(self) -> None:
        fe_models = self.fe_model
        if fe_models is None or self.verbose == 0:
            return

        for fe_model in fe_models:
            flux = fe_model.flux
            fwhm = fe_model.fwhm

            name_line = fe_model.name + ":"
            flux_line = self.new_bullet_ + "flux: " + self._format_flux(flux.value)
            fwhm_line = self.new_bullet_ + "fwhm: " + self._format_kms(fwhm.value)

            if self.verbose >= 2:
                flux_line += " " + self._format_flux(flux.bounds)
                fwhm_line += " " + self._format_kms(fwhm.bounds)

            self.annotation_lines_.append(name_line)
            self.annotation_lines_.append(flux_line)
            self.annotation_lines_.append(fwhm_line)

            if self.verbose >= 3:
                temp = fe_model.template
                x_norm_line = self.new_bullet_ + "x-norm: " + self._format_wavelength(temp.x_norm)
                fwhm_norm_line = self.new_bullet_ + "fwhm-norm: " + self._format_kms(temp.fwhm_norm)

                self.annotation_lines_.append(x_norm_line)
                self.annotation_lines_.append(fwhm_norm_line)

        self._add_flux_checks_to_annotation('fe')
        self._add_annotation()
