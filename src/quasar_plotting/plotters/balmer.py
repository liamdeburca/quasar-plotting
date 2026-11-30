from quasar_plotting.annotation import BalmerModelAnnotater
from quasar_plotting.layers.templates import BalmerTemplatesLayer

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


class BalmerWindowsPlot(_BaseWindowsPlot, BalmerModelAnnotater):
    """Class for creating an annotated plot of a model fit to data."""


class BalmerWindowsPlotWithResiduals(_BaseWindowsPlotWithResiduals, BalmerModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    residuals plotted in a separate window.
    """


class BalmerWindowsPlotWithDifferences(_BaseWindowsPlotWithDifferences, BalmerModelAnnotater):
    """
    Class for creating an annotated plot of a model fit to data, with 
    differences plotted in a separate window.
    """


# --- Templates ------------------------------------------------------------


class BalmerTemplatesWithResidualsPlot(
    _BaseTemplatesWithResidualsPlot, 
    BalmerModelAnnotater,
    BalmerTemplatesLayer,
):
    """
    Class for creating an annotated plot of a BalmerModel, with data-model 
    residuals in the second window, and templates in the third.
    """


class BalmerTemplatesWithDifferencesPlot(
    _BaseTemplatesWithDifferencesPlot, 
    BalmerModelAnnotater,
    BalmerTemplatesLayer,
):
    """
    Class for creating an annotated plot of a BalmerModel, with data-model 
    differences in the second window, and templates in the third.
    """


class BalmerWindowsAndTemplatesWithResidualsPlot(
    _BaseWindowsAndTemplatesWithResidualsPlot, 
    BalmerModelAnnotater,
    BalmerTemplatesLayer,
):
    """
    Class for creating an annotated plot of a BalmerModel, with data-model 
    residuals in the second window, and templates in the third, with windows 
    overlaid.
    """


class BalmerWindowsAndTemplatesWithDifferencesPlot(
    _BaseWindowsAndTemplatesWithDifferencesPlot, 
    BalmerModelAnnotater,
    BalmerTemplatesLayer,
):
    """
    Class for creating an annotated plot of a BalmerModel, with data-model 
    differences in the second window, and templates in the third, with windows 
    overlaid.
    """
