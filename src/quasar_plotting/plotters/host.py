from quasar_plotting.annotation import HostGalaxyModelAnnotater
from quasar_plotting.layers.templates import HostTemplatesLayer

from ._bases import (
    _BaseTemplatesWithDifferencesPlot,
    _BaseTemplatesWithResidualsPlot,
    _BaseWindowsAndTemplatesWithDifferencesPlot,
    _BaseWindowsAndTemplatesWithResidualsPlot,
    _BaseWindowsPlot,
    _BaseWindowsPlotWithDifferences,
    _BaseWindowsPlotWithResiduals,
)

# --- Windows --------------------------------------------------------------


class HostWindowsPlot(_BaseWindowsPlot, HostGalaxyModelAnnotater):
    """Class for creating an annotated plot of a model fit to data."""


class HostWindowsPlotWithResiduals(_BaseWindowsPlotWithResiduals, HostGalaxyModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    residuals plotted in a separate window.
    """


class HostWindowsPlotWithDifferences(_BaseWindowsPlotWithDifferences, HostGalaxyModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    differences plotted in a separate window.
    """


# --- Templates ------------------------------------------------------------


class HostTemplatesWithResidualsPlot(
    _BaseTemplatesWithResidualsPlot, 
    HostGalaxyModelAnnotater,
    HostTemplatesLayer,
):
    """
    Class for creating an annotated plot of a HostModel, with data-model 
    residuals in the second window, and templates in the third.
    """


class HostTemplatesWithDifferencesPlot(
    _BaseTemplatesWithDifferencesPlot, 
    HostGalaxyModelAnnotater,
    HostTemplatesLayer,
):
    """
    Class for creating an annotated plot of a HostModel, with data-model 
    differences in the second window, and templates in the third.
    """


class HostWindowsAndTemplatesWithResidualsPlot(
    _BaseWindowsAndTemplatesWithResidualsPlot, 
    HostGalaxyModelAnnotater,
    HostTemplatesLayer,
):
    """
    Class for creating an annotated plot of a HostModel, with data-model 
    residuals in the second window, and templates in the third, with windows 
    overlaid.
    """


class HostWindowsAndTemplatesWithDifferencesPlot(
    _BaseWindowsAndTemplatesWithDifferencesPlot, 
    HostGalaxyModelAnnotater,
    HostTemplatesLayer,
):
    """
    Class for creating an annotated plot of a HostModel, with data-model 
    differences in the second window, and templates in the third, with windows 
    overlaid.
    """
