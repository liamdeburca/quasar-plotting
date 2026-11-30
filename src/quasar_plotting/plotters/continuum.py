from quasar_plotting.annotation import PowerLawModelAnnotater

from ._bases import (
    _BaseWindowsPlot,
    _BaseWindowsPlotWithDifferences,
    _BaseWindowsPlotWithResiduals,
)

# --- Windows --------------------------------------------------------------


class ContinuumWindowsPlot(_BaseWindowsPlot, PowerLawModelAnnotater):
    """Class for creating an annotated plot of a model fit to data."""


class ContinuumWindowsPlotWithResiduals(_BaseWindowsPlotWithResiduals, PowerLawModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    residuals plotted in a separate window.
    """


class ContinuumWindowsPlotWithDifferences(_BaseWindowsPlotWithDifferences, PowerLawModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    differences plotted in a separate window.
    """
