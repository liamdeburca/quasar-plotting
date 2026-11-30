from pathlib import Path
from typing import Literal, Self

from pydantic import Field
from quasar_typing.matplotlib import (
    AxesType,
    FigureType,
    LegendType,
    SecondaryAxisType,
)

from quasar_plotting._base import PlotModel, internal_field
from quasar_plotting.defaults import DEFAULT_COLORS, DEFAULT_LINESTYLES

AxesLimits = tuple[float | None, float | None]
HoriLoc = Literal["left", "center", "right"]
VertLoc = Literal["bottom", "center", "top"]
Scale = Literal["linear", "log"]
LegendLoc = Literal[
    "best",
    "upper right", "upper left",
    "lower left", "lower right",
    "right",
    "center left", "center right",
    "lower center", "upper center",
    "center"
]


class FigureManager(PlotModel):
    """
    Model for managing the Figure and Axes objects of a plot.
    """
    fig: FigureType | None = None
    axes: list[AxesType] = Field(default_factory=list)
    secaxes: dict[int, SecondaryAxisType] = Field(default_factory=dict)

    nrows: int = 1
    ncols: int = 1
    figsize: tuple[float, float] = (8, 6)
    dpi: int = 300
    sharex: bool = False
    sharey: bool = False
    height_ratios: tuple[float, ...] | None = None
    width_ratios: tuple[float, ...] | None = None
    hspace: float | None = None
    wspace: float | None = None

    def __getitem__(self, index: int):
        return self.axes[index]

    def __iter__(self):
        return iter(self.axes)

    def __len__(self) -> int:
        return len(self.axes)

    def instantiate_figure(self) -> None:
        if self.fig is None:
            from matplotlib.axes import Axes
            from matplotlib.pyplot import subplots

            fig, axes = subplots(
                self.nrows, self.ncols, 
                figsize=self.figsize, 
                dpi=self.dpi,
                sharex=self.sharex, 
                sharey=self.sharey,
                height_ratios=self.height_ratios,
                width_ratios=self.width_ratios,
            )
            fig.subplots_adjust(wspace=self.wspace, hspace=self.hspace)

            self.fig = fig
            self.axes = [axes] if isinstance(axes, Axes) else list(axes.flatten())

            self.format_secaxes()

    def format_secaxes(self) -> None:
        redshift: float | None = getattr(self, "redshift", None)
        if redshift is None:
            return

        scale = 1.0 + redshift
        indices = [0] if self.sharex else range(len(self.axes))
        for i in indices:
            self.secaxes[i] = self.axes[i].secondary_xaxis(
                'top',
                functions=(lambda x: x * scale, lambda x: x / scale),
            )


    def show(self) -> Self:
        self.fig.show()
        return self

    def savefig(self, fname: str | Path, **kwargs) -> Self:
        self.fig.savefig(fname, **kwargs)
        return self
    
    def close(self) -> None:
        from matplotlib.pyplot import close

        self.fig.clear()
        close(self.fig)


class TitleManager(PlotModel):
    """
    Model for managing the title of a plot.
    """
    title: str | Literal[False] | None = None

    title_prefix: str = ""
    title_suffix: str = ""
    title_loc: HoriLoc = "left"

    title_: str | None = internal_field()

    def format_title(self) -> None:
        if self.title is not False:
            title = self.title
            if title is None:
                title = getattr(
                    self.spectrum, 
                    "title", 
                    f"<{self.spectrum.__class__.__name__} at {hex(id(self.spectrum))}>"
                )

            self.title_ = self.title_prefix + title + self.title_suffix
            self[0].set_title(self.title_, loc=self.title_loc)

class TitleDisabler(PlotModel):
    title: None = None

    title_prefix: None = None
    title_suffix: None = None
    title_loc: None = None

    title_: None = internal_field()

    def format_title(self) -> None:
        raise NotImplementedError("'format_title' is disabled.")

class SubtitleManager(PlotModel):
    """
    Model for managing the subtitle of a plot.
    
    The following information is shown:
    - no. of pixels
    - no. of (log-)valid pixels
    - no. of rejected pixels
    - no. of absorbed pixels
    - chi-square value
    """
    subtitle_disable: bool = False

    subtitle_prefix: str = ""
    subtitle_suffix: str = ""
    subtitle_loc: HoriLoc = "right"

    subtitle_: str | None = internal_field()

    def format_subtitle(self) -> None:
        from numpy import isfinite

        if self.subtitle_disable:
            return

        subtitle = f"n={isfinite(self.x).sum()}, "

        if getattr(self, "yscale", "linear") == "linear":
            subtitle += f"val.={self.n_val}, "
            mask = self.valid_pixels
        else:
            subtitle += f"logval.={self.n_logval}, "
            mask = self.log_valid_pixels

        subtitle += f"rej.={self.n_rej}, abs.={self.n_abs}, "

        chi2 = (((self.y[mask] - self.f[mask]) / self.dy[mask]) ** 2).sum()
        subtitle += rf"$\chi^2$={chi2:.1f}"

        self.subtitle_ = self.subtitle_prefix + subtitle + self.subtitle_suffix
        self[0].set_title(self.subtitle_, loc=self.subtitle_loc, fontsize="small")

class SubtitleDisabler(PlotModel):
    subtitle_disable: bool = True

    subtitle_prefix: None = None
    subtitle_suffix: None = None
    subtitle_loc: None = None

    subtitle_: None = internal_field()

    def format_subtitle(self) -> None:
        raise NotImplementedError("'format_subtitle' is disabled.")

class ColorsManager(PlotModel):
    """
    Model managing the colors of different spectral components.
    """
    color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['data'])
    f_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['fit'])
    pl_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['pl'])
    fe_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['fe'])
    ba_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['ba'])
    hg_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['hg'])
    em_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['em'])

    sm_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['sm'])
    ab_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['ab'])

    e_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['e'])
    w_color: str | None = Field(default_factory=lambda: DEFAULT_COLORS['w'])


class LinestylesManager(PlotModel):
    """
    Model managing the linestyles of different spectral components.
    """
    pl_linestyle: str = Field(default_factory=lambda: DEFAULT_LINESTYLES.get('pl', 'solid'))
    fe_linestyle: str = Field(default_factory=lambda: DEFAULT_LINESTYLES.get('fe', 'dotted'))
    ba_linestyle: str = Field(default_factory=lambda: DEFAULT_LINESTYLES.get('ba', 'dashed'))
    hg_linestyle: str = Field(default_factory=lambda: DEFAULT_LINESTYLES.get('hg', 'dashed'))
    em_linestyle: str = Field(default_factory=lambda: DEFAULT_LINESTYLES.get('em', 'solid'))

    sm_linestyle: str = Field(default_factory=lambda: DEFAULT_LINESTYLES.get('sm', 'solid'))

    
class LegendsManager(PlotModel):
    """
    Model managing the legends of the plot.
    """
    legend_locs: tuple[LegendLoc | int | None, ...] = ('best',)
    legend_ncols: tuple[int | None, ...] = (1,)
    legend_fontsize: str | float = "small"

    legends_: list[LegendType] = internal_field(default_factory=list)

    def format_legends(self) -> None:
        self.legends_.clear()

        m = len(self.legend_ncols)
        for i, (ax, loc) in enumerate(zip(self, self.legend_locs)):
            if loc is None:
                continue
            ncols = self.legend_ncols[i] if i < m else 1
            self.legends_.append(ax.legend(loc=loc, ncol=ncols, fontsize=self.legend_fontsize))

class LegendsDisabler(PlotModel):
    legend_locs: None = None
    legend_ncols: None = None
    legend_fontsize: None = None

    legends_: None = internal_field()

    def format_legends(self) -> None:
        raise NotImplementedError("'format_legends' is disabled.")
