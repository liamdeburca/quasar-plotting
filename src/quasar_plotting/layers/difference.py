from typing import Annotated

from pydantic import Field
from quasar_typing.matplotlib import FillBetweenPolyCollectionType, Line2DType

from quasar_plotting._base import PlotModel, internal_field
from quasar_plotting.utils import rebin


class DifferenceLayer(PlotModel):
    n_sigma: float = 1.0
    downsample: Annotated[int, Field(ge=1)] = 1

    difference_line_: Line2DType | None = internal_field()
    error_fill_1_: FillBetweenPolyCollectionType | None = internal_field()

    def plot_differences(self) -> None:
        from numpy import nan, where

        if self.color:
            x, d = rebin(
                self.downsample,
                self.x,
                where(self.valid_pixels, self.y - self.f, nan),
            )
            self.difference_line_ = self[1].step(
                x,
                d,
                color=self.color,
                linestyle='solid',
                where='mid',
                zorder=1,
                label="Difference",
            )[0]

        if self.e_color:
            _dy = where(self.valid_pixels, self.dy, nan)
            self.error_fill_1_ = self[1].fill_between(
                *rebin(
                    self.downsample,
                    self.x,
                    -self.n_sigma * _dy,
                    self.n_sigma * _dy,
                ),
                color=self.e_color,
                step='mid',
                zorder=0,
                label=rf"$\pm{self.n_sigma:.1f}\sigma$",
            )