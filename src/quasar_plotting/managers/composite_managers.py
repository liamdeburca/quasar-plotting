from typing import Literal

from .labels import (
    DoubleLabelsManager,
    DoubleLabelsManagerDifference,
    DoubleLabelsManagerResidual,
    SingleLabelsManager,
    TripleLabelsManager,
    TripleLabelsManagerDifferenceAndTemplate,
    TripleLabelsManagerResidualAndTemplate,
)
from .limits import (
    DoubleLimitsManager,
    SingleLimitsManager,
    TripleLimitsManager,
)
from .misc import (
    ColorsManager,
    FigureManager,
    LegendsManager,
    LinestylesManager,
    SubtitleManager,
    TitleManager,
)
from .scales import (
    DoubleScalesManager,
    SingleScalesManager,
    TripleScalesManager,
)
from .spectrum_manager import SpectrumManager


class GeneralManager(
    SpectrumManager,
    FigureManager,
    TitleManager,
    SubtitleManager,
    ColorsManager,
    LinestylesManager,
    LegendsManager,
):
    """General plotting manager that combines all individual managers."""


### Multiple subplots


class SinglePlotManager(
    GeneralManager,
    SingleLabelsManager,
    SingleScalesManager,
    SingleLimitsManager,
):
    """General plotting manager for a single plot."""

    # Override 'FigureManager' attributes
    nrows: Literal[1] = 1
    ncols: Literal[1] = 1
    sharex: Literal[False] = False
    sharey: Literal[False] = False
    height_ratios: None = None
    width_ratios: None = None
    hspace: None = None
    wspace: None = None


class DoublePlotManager(
    GeneralManager,
    DoubleLabelsManager,
    DoubleScalesManager,
    DoubleLimitsManager,
):
    """General plotting manager for a double plot."""

    # Override 'FigureManager' attributes
    nrows: Literal[1] = 1
    ncols: Literal[2] = 2
    sharex: Literal[False] = False
    sharey: Literal[False] = False
    height_ratios: None = None
    width_ratios: None = None
    hspace: None = None
    wspace: None = None

    # Override 'LabelsManager' attributes
    y1label: None = None
    y1loc: Literal["center"] = "center"

    # Override 'LimitsManager' attributes
    y1lim: None = None


class TriplePlotManager(
    GeneralManager,
    TripleLabelsManager,
    TripleScalesManager,
    TripleLimitsManager,
):
    """General plotting manager for a triple plot."""

    # Override 'FigureManager' attributes
    nrows: Literal[1] = 1
    ncols: Literal[3] = 3
    sharex: Literal[False] = False
    sharey: Literal[False] = False
    height_ratios: None = None
    width_ratios: None = None
    hspace: None = None
    wspace: None = None

    # Override 'LabelsManager' attributes
    y1label: None = None
    y1loc: Literal["center"] = "center"
    y2label: None = None
    y2loc: Literal["center"] = "center"

    # Override 'LimitsManager' attributes
    y1lim: None = None
    y2lim: None = None


### Plot types (2)


class StandardWithResidualsPlotManager(
    GeneralManager,
    DoubleLabelsManagerResidual,
    DoubleLimitsManager,
    DoubleScalesManager,
):
    """General plotting manager for a standard plot with a residuals window."""

    # Override 'FigureManager' attributes
    nrows: Literal[2] = 2
    ncols: Literal[1] = 1
    sharex: Literal[True] = True
    sharey: Literal[False] = False
    height_ratios: tuple[float, float] = (3, 1)
    width_ratios: None = None
    hspace: float = 0.05
    wspace: None = None


class StandardWithDifferencePlotManager(
    GeneralManager,
    DoubleLabelsManagerDifference,
    DoubleLimitsManager,
    DoubleScalesManager,
):
    """General plotting manager for a standard plot with a difference window."""

    # Override 'FigureManager' attributes
    nrows: Literal[2] = 2
    ncols: Literal[1] = 1
    sharex: Literal[True] = True
    sharey: Literal[False] = False
    height_ratios: tuple[float, float] = (3, 1)
    width_ratios: None = None
    hspace: float = 0.05
    wspace: None = None


### Plot types (3)


class StandardWithResidualsAndTemplateManager(
    GeneralManager,
    TripleLabelsManagerResidualAndTemplate,
    TripleLimitsManager,
    TripleScalesManager,
):
    """
    General plotting manager for a standard plot with residuals and a window
    showing the template(s).
    """

    # Override 'FigureManager' attributes
    nrows: Literal[3] = 3
    ncols: Literal[1] = 1
    sharex: Literal[True] = True
    sharey: Literal[False] = False
    height_ratios: tuple[float, float, float] = (3, 1, 1)
    width_ratios: None = None
    hspace: float = 0.05
    wspace: None = None


class StandardWithDifferenceAndTemplateManager(
    GeneralManager,
    TripleLabelsManagerDifferenceAndTemplate,
    TripleLimitsManager,
    TripleScalesManager,
):
    """
    General plotting manager for a standard plot with differences and a window
    showing the template(s).
    """

    # Override 'FigureManager' attributes
    nrows: Literal[3] = 3
    ncols: Literal[1] = 1
    sharex: Literal[True] = True
    sharey: Literal[False] = False
    height_ratios: tuple[float, float, float] = (3, 1, 1)
    width_ratios: None = None
    hspace: float = 0.05
    wspace: None = None
