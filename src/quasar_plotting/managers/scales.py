
from quasar_plotting._base import PlotModel
from .misc import Scale


class SingleScalesManager(PlotModel):
    """Model for managing axes scales for a single subplot."""
    xscale: Scale = "linear"
    yscale: Scale = "linear"

    def format_scales(self) -> None:
        self[0].set_xscale(self.xscale)
        self[0].set_yscale(self.yscale)


class DoubleScalesManager(PlotModel):
    """Model for managing axes scales for a double subplot."""
    xscale: Scale = "linear"
    y0scale: Scale = "linear"
    y1scale: Scale = "linear"

    def format_scales(self) -> None:
        self[0].set_xscale(self.xscale)
        self[0].set_yscale(self.y0scale)
        self[1].set_yscale(self.y1scale)

class TripleScalesManager(DoubleScalesManager):
    """Model for managing axes scales for a triple subplot."""
    y2scale: Scale = "linear"

    def format_scales(self) -> None:
        super().format_scales()
        self[2].set_yscale(self.y2scale)