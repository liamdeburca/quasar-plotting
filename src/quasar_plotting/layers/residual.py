from typing import Annotated

from pydantic import Field
from quasar_typing.matplotlib import Line2DType, PatchType

from quasar_plotting._base import PlotModel, internal_field
from quasar_plotting.utils import rebin


class ResidualLayer(PlotModel):
    n_sigma: float = 2.0
    downsample: Annotated[int, Field(ge=1)] = 1
    
    residual_line_: Line2DType | None = internal_field()
    error_fill_2_: PatchType | None = internal_field()

    def plot_residuals(self) -> None:
        from numpy import nan, where
        
        if self.color:
            mask = self.valid_pixels & (self.dy > 0)
            # Uncertainties are averaged too, so the SNR stays ~constant.
            x, d, dy = rebin(
                self.downsample,
                self.x,
                where(mask, self.y - self.f, nan),
                where(mask, self.dy, nan),
            )

            self.residual_line_ = self[1].step(
                x,
                d / dy,
                color=self.color,
                linestyle='solid',
                where='mid',
                zorder=1,
                label="Residual",
            )[0]
        if self.e_color:
            self.error_fill_2_ = self[1].axhspan(
                -self.n_sigma, 
                self.n_sigma,
                color=self.e_color,
                zorder=0,
                label=rf"$\pm{self.n_sigma:.1f}\sigma$",
            )