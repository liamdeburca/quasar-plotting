from typing import Annotated

from pydantic import Field
from quasar_typing.matplotlib import FillBetweenPolyCollectionType, Line2DType

from quasar_plotting._base import PlotModel, internal_field
from quasar_plotting.utils import rebin


class DataLayer(PlotModel):
    """
    Model responsible for visualising the spectral data.
    """
    n_sigma: float = 1.0
    downsample: Annotated[int, Field(ge=1)] = 1

    data_line_: Line2DType | None = internal_field()
    fit_line_: Line2DType | None = internal_field()
    ab_line_: Line2DType | None = internal_field()
    error_fill_0_: FillBetweenPolyCollectionType | None = internal_field()

    def plot_data(self) -> None:
        from numpy import nan, where

        if self.color:
            self.data_line_ = self[0].step(
                *rebin(
                    self.downsample, 
                    self.x, 
                    self.y,
                ),
                color=self.color, 
                linestyle='solid',
                where='mid', 
                zorder=1,
                label="Data",
            )[0]

        if self.f_color:
            self.fit_line_ = self[0].step(
                *rebin(
                    self.downsample, 
                    self.x, 
                    self.f,
                ), 
                color=self.f_color, 
                linestyle='solid',
                where='mid', 
                zorder=2,
                label="Model",
            )[0]

        if self.ab_color and self.n_abs_ > 0:
            self.ab_line_ = self[0].step(
                *rebin(
                    self.downsample, 
                    self.x, 
                    where(self.absorbed_pixels, self.y, nan),
                ),
                color=self.ab_color,
                linestyle='solid',
                where='mid',
                zorder=1,
                label="Abs.",
            )[0]

        if self.e_color:
            self.error_fill_0_ = self[0].fill_between(
                *rebin(
                    self.downsample,
                    self.x,
                    self.n_sigma * self.dy,
                ),
                0.0,
                color=self.e_color, 
                step='mid', 
                zorder=0,
                label=rf"$\pm{self.n_sigma:.1f}\sigma$",
            )