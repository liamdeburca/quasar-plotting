from collections.abc import Sequence
from typing import Union

from astropy.units import Unit
from quasar_typing.astropy import QuantityType

from quasar_plotting.managers.model_manager import PowerLawModelManager

from ._base import _FluxChecksAnnotater


class PowerLawModelAnnotater(_FluxChecksAnnotater, PowerLawModelManager):
    """
    Model for creating a textbox annotation for a PowerLawModel on a plot.
    """
    # Override the default annotation title
    annotation_title: str = "Power Law Model"
    flux_checks: Union[QuantityType, Sequence[float], None] = [1450.0, 1700.0, 1900.0, 2800.0, 5050.0, 6000.0, 7000.0] * Unit('angstrom')
    verbose: int = 1

    def format_annotation(self) -> None:
        pl_model = self.pl_model
        if pl_model is None or self.verbose == 0:
            return

        flux = pl_model.flux
        alpha = pl_model.alpha

        flux_line = self.new_bullet_ + "flux: " + self._format_flux(flux.value)
        alpha_line = self.new_bullet_ + "alpha: " + self._format_unitless(alpha.value)

        if self.verbose >= 2:
            flux_line += " " + self._format_flux(flux.bounds)
            alpha_line += " " + self._format_unitless(alpha.bounds)

        self.annotation_lines_.append(flux_line)
        self.annotation_lines_.append(alpha_line)

        self._add_flux_checks_to_annotation('pl')
        self._add_annotation()
