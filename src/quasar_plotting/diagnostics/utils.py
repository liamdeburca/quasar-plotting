from collections.abc import Callable
from functools import cached_property

from quasar_models.typing import GaussianModelType
from quasar_typing.literals import FWHMStrategy
from quasar_typing.numpy import BoolVector, FloatMatrix, FloatVector
from quasar_utils.typing import InfoInstanceType

from quasar_plotting._base import PlotModel

C_KMS: float = 299_792.458 # Exact speed of light in km/s


class GaussianField(PlotModel):
    model: GaussianModelType
    x: FloatVector
    valid_pixels: BoolVector
    info: InfoInstanceType
    y_pl: FloatVector

    color_: str | Callable[[str], str]
    linestyle_: str | Callable[[str], str]

    bullet: str

    @property
    def mu(self) -> float:
        return self.model.mu

    @property
    def peak(self) -> float:
        return self.model.peak

    @property
    def y(self) -> FloatVector:
        return self.model(self.x)

    @property
    def y_base(self) -> float:
        from numpy import interp

        return interp(self.mu, self.x[self.valid_pixels], self.y_pl[self.valid_pixels])

    @property
    def strength(self) -> float:
        return self.model.strength.value

    @property
    def strength_str(self) -> str:
        return self.info.units.formatStrength(self.strength, with_unit=False)

    @property
    def fwhm(self) -> float:
        return self.model.fwhm

    @property
    def fwhm_str(self) -> str:
        return self.info.units.formatWavelength(self.fwhm, with_unit=False)

    @property
    def fwhm_v(self) -> float:
        return self.fwhm / self.mu * C_KMS

    @property
    def fwhm_v_str(self) -> str:
        return self.info.units.formatKMS(self.fwhm_v, with_unit=False)

    @property
    def offset(self) -> float:
        return self.model.v_off.value

    @property
    def offset_str(self) -> str:
        return self.info.units.formatKMS(self.offset, with_unit=False)

    @property
    def color(self) -> str:
        return self.color_ \
            if isinstance(self.color_, str) \
            else self.color_(self.model.name)

    @property
    def linestyle(self) -> str:
        return self.linestyle_ \
            if isinstance(self.linestyle_, str) \
            else self.linestyle_(self.model.name)

    @property
    def label(self) -> str:
        return self.model.name.replace('#', r"$\#$")

    @property
    def pretty_label(self) -> str:
        return '\n'.join([
            self.label,
            f"{self.bullet} Int.Flux: {self.strength_str}",
            f"{self.bullet} FWHM: {self.fwhm_str}",
            f"{self.bullet} Vel.FWHM: {self.fwhm_v_str}",
            f"{self.bullet} Vel.Off.: {self.offset_str}"
        ])

    ### Plotting

    @property
    def point(self) -> tuple[float, float]:
        return (self.mu, self.y_base + self.peak / 2)

    @property
    def xerr(self) -> float:
        return self.fwhm / 2

    @property
    def yerr(self) -> float:
        return self.peak / 2


class CombinedGaussianField(PlotModel):
    models: list[GaussianModelType]
    x: FloatVector
    valid_pixels: BoolVector
    info: InfoInstanceType
    y_pl: FloatVector
    wave: float
    fwhm_strategy: FWHMStrategy

    color: str
    linestyle: str

    bullet: str

    def __call__(self, x: FloatVector) -> FloatVector:
        return sum(m(x) for m in self.models)

    @cached_property
    def mu_and_peak(self) -> tuple[float, float]:
        from quasar_errors.measures.exact import get_peak
        return get_peak(self, self.x[self.valid_pixels])

    @property
    def mu(self) -> float:
        return self.mu_and_peak[0]

    @property
    def peak(self) -> float:
        return self.mu_and_peak[1]

    @property
    def y(self) -> FloatVector:
        return self(self.x)

    @property
    def y_base(self) -> float:
        from numpy import interp

        return interp(self.mu, self.x[self.valid_pixels], self.y_pl[self.valid_pixels])

    @property
    def strength(self) -> float:
        return sum(m.strength.value for m in self.models)

    @property
    def strength_str(self) -> str:
        return self.info.units.formatStrength(self.strength, with_unit=False)

    @cached_property
    def fwhm_left(self) -> float:
        from quasar_errors.measures.exact import get_left_edge_at_height
        return get_left_edge_at_height(
            self, 
            self.x[self.valid_pixels], 
            self.mu, 
            self.peak / 2,
            strategy=self.fwhm_strategy,
        )

    @cached_property
    def fwhm_right(self) -> float:
        from quasar_errors.measures.exact import get_right_edge_at_height
        return get_right_edge_at_height(
            self, 
            self.x[self.valid_pixels], 
            self.mu, 
            self.peak / 2,
            strategy=self.fwhm_strategy,
        )
    
    @property
    def fwhm(self) -> float:
        return self.fwhm_right - self.fwhm_left

    @property
    def fwhm_v(self) -> float:
        return self.fwhm / self.mu * C_KMS

    @property
    def fwhm_v_str(self) -> str:
        return self.info.units.formatKMS(self.fwhm_v, with_unit=False)
    
    @property
    def fwhm_str(self) -> str:
        return self.info.units.formatWavelength(self.fwhm, with_unit=False)

    @property
    def offset(self) -> float:
        return (self.mu / self.wave - 1) * C_KMS

    @property
    def offset_str(self) -> str:
        return self.info.units.formatKMS(self.offset, with_unit=False)

    @property
    def label(self) -> str:
        return "Total"

    @property
    def pretty_label(self) -> str:
        return '\n'.join([
            self.label,
            f"{self.bullet} Int.Flux: {self.strength_str}",
            f"{self.bullet} FWHM: {self.fwhm_str}",
            f"{self.bullet} Vel.FWHM: {self.fwhm_v_str}",
            f"{self.bullet} Vel.Off.: {self.offset_str}"
        ])

    ### Plotting

    @property
    def point(self) -> tuple[float, float]:
        return (self.mu, self.y_base + self.peak / 2)

    @property
    def xerr(self) -> FloatMatrix: # (2, 1)
        from numpy import array

        return array([
            self.mu - self.fwhm_left,
            self.fwhm_right - self.mu,
        ])[:,None]

    @property
    def yerr(self) -> float:
        return self.peak / 2