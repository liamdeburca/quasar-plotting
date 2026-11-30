
from quasar_typing.matplotlib import Line2DType

from quasar_plotting._base import PlotModel, internal_field


class ComponentsLayer(PlotModel):
    """
    Model responsible for visualizing the components of a spectrum.
    """
    sm_line_: Line2DType | None = internal_field()
    pl_line_: Line2DType | None = internal_field()
    fe_line_: Line2DType | None = internal_field()
    ba_line_: Line2DType | None = internal_field()
    hg_line_: Line2DType | None = internal_field()
    em_line_: Line2DType | None = internal_field()

    def plot_components(self) -> None:
        from numpy import isfinite

        if self.sm_color and isfinite(self.y_smooth).any():
            self.sm_line_ = self[0].step(
                self.x, 
                self.y_smooth, 
                color=self.sm_color, 
                linestyle=self.sm_linestyle,
                where='mid', 
                zorder=1,
                label="Sm.",
            )[0]

        if self.pl_color and (self.y_pl != 0).any():
            self.pl_line_ = self[0].step(
                self.x, 
                self.y_pl, 
                color=self.pl_color, 
                linestyle=self.pl_linestyle,
                where='mid', 
                zorder=6,
                label="P.L.",
            )[0]

        if self.fe_color and (self.y_fe != 0).any():
            self.fe_line_ = self[0].step(
                self.x, 
                self.y_pl + self.y_fe, 
                color=self.fe_color, 
                linestyle=self.fe_linestyle,
                where='mid', 
                zorder=5,
                label="Fe C.",
            )[0]

        if self.ba_color and (self.y_ba != 0).any():
            self.ba_line_ = self[0].step(
                self.x, 
                self.y_pl + self.y_ba, 
                color=self.ba_color, 
                linestyle=self.ba_linestyle,
                where='mid', 
                zorder=4,
                label="Ba.C.",
            )[0]

        if self.hg_color and (self.y_hg != 0).any():
            self.hg_line_ = self[0].step(
                self.x, 
                self.y_pl + self.y_hg, 
                color=self.hg_color, 
                linestyle=self.hg_linestyle,
                where='mid', 
                zorder=3,
                label="Gal.",
            )[0]

        if self.em_color and (self.y_em != 0).any():
            self.em_line_ = self[0].step(
                self.x, 
                self.y_pl + self.y_em, 
                color=self.em_color, 
                linestyle=self.em_linestyle,
                where='mid', 
                zorder=2,
                label="Lines",
            )[0]