

from quasar_plotting._base import PlotModel

from .misc import AxesLimits


class SingleLimitsManager(PlotModel):
    """
    Model managing the axes limits.
    """
    xlim: AxesLimits = (None, None)
    ylim: AxesLimits = (None, None)

    def _format_xlim(self) -> None:
        from numpy import nanmax, nanmin

        if self.xlim == (None, None):
            self.xlim = self[0].get_xlim()
        else:
            lb, ub = self.xlim
            if lb is None and (self.mask is None or self.mask.any()):
                lb = nanmin(self.x_)
            if ub is None and (self.mask is None or self.mask.any()):
                ub = nanmax(self.x_)

            self.xlim = (lb, ub)
            self[0].set_xlim(lb, ub)

    def _format_ylim(self) -> None:
        if self.ylim == (None, None):
            self.ylim = self[0].get_ylim()
        else:
            self[0].set_ylim(*self.ylim)

    def format_limits(self) -> None:
        self._format_xlim()
        self._format_ylim()

class DoubleLimitsManager(PlotModel):
    xlim: AxesLimits = (None, None)
    y0lim: AxesLimits = (None, None)
    y1lim: AxesLimits = (None, None)

    def _format_xlim(self) -> None:
        SingleLimitsManager._format_xlim(self)

    def _format_y0lim(self) -> None:
        if self.y0lim == (None, None):
            self.y0lim = self[0].get_ylim()
        else:
            self[0].set_ylim(*self.y0lim)

    def _format_y1lim(self) -> None:
        if self.y1lim == (None, None):
            self.y1lim = self[1].get_ylim()
        else:
            self[1].set_ylim(*self.y1lim)

    def format_limits(self) -> None:
        self._format_xlim()
        self._format_y0lim()
        self._format_y1lim()

class TripleLimitsManager(DoubleLimitsManager):
    y2lim: AxesLimits = (None, None)

    def _format_y2lim(self) -> None:
        if self.y2lim == (None, None):
            self.y2lim = self[2].get_ylim()
        else:
            self[2].set_ylim(*self.y2lim)

    def format_limits(self) -> None:
        super().format_limits()
        self._format_y2lim()