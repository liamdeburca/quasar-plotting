from pydantic import Field
from quasar_typing.matplotlib import PatchType
from quasar_typing.numpy import BoolVector

from quasar_plotting._base import PlotModel, internal_field
from quasar_plotting.defaults import DEFAULT_COLORS


class WindowsLayer(PlotModel):
    """
    Model responsible for visualizing window intervals.
    """
    windows: list[tuple[float, float]]

    w_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['w'])
    window_patches: list[PatchType] = internal_field(default_factory=list)

    @property
    def windows_mask(self) -> BoolVector:
        from numpy import bool_, zeros_like

        mask = zeros_like(self.x_, dtype=bool_)
        for lb, ub in self.windows:
            mask |= (lb <= self.x_) & (self.x_ <= ub)
        return mask

    def plot_windows(self) -> None:
        xmin = self.x_[0]
        xmax = self.x_[-1]        
        for ax in self:
            for lb, ub in self.windows:
                if (ub <= xmin) or (xmax <= lb):
                    continue

                rec = ax.axvspan(
                    max(lb, xmin), 
                    min(ub, xmax),
                    color=self.w_color, 
                    zorder=-1,
                )
                self.window_patches.append(rec)