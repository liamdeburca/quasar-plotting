from quasar_plotting.annotation import IronModelAnnotater
from quasar_plotting.layers.templates import IronTemplatesLayer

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


class IronWindowsPlot(_BaseWindowsPlot, IronModelAnnotater):
    """Class for creating an annotated plot of a model fit to data."""


class IronWindowsPlotWithResiduals(_BaseWindowsPlotWithResiduals, IronModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    residuals plotted in a separate window.
    """


class IronWindowsPlotWithDifferences(_BaseWindowsPlotWithDifferences, IronModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    differences plotted in a separate window.
    """


# --- Templates ------------------------------------------------------------


class IronTemplatesWithResidualsPlot(
    _BaseTemplatesWithResidualsPlot, 
    IronModelAnnotater,
    IronTemplatesLayer,
):
    """
    Class for creating an annotated plot of an IronModel, with data-model 
    residuals in the second window, and templates in the third.
    """


class IronTemplatesWithDifferencesPlot(
    _BaseTemplatesWithDifferencesPlot, 
    IronModelAnnotater,
    IronTemplatesLayer,
):
    """
    Class for creating an annotated plot of an IronModel, with data-model 
    differences in the second window, and templates in the third.
    """


class IronWindowsAndTemplatesWithResidualsPlot(
    _BaseWindowsAndTemplatesWithResidualsPlot, 
    IronModelAnnotater,
    IronTemplatesLayer,
):
    """
    Class for creating an annotated plot of an IronModel, with data-model 
    residuals in the second window, and templates in the third, with windows 
    overlaid.
    """


class IronWindowsAndTemplatesWithDifferencesPlot(
    _BaseWindowsAndTemplatesWithDifferencesPlot, 
    IronModelAnnotater,
    IronTemplatesLayer,
):
    """
    Class for creating an annotated plot of an IronModel, with data-model 
    differences in the second window, and templates in the third, with windows 
    overlaid.
    """
