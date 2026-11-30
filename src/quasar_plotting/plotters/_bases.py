from typing import Self

from quasar_plotting.annotation import OptionalLineListAnnotater
from quasar_plotting.layers import (
    DataWithComponentsLayer,
    DifferenceLayer,
    ResidualLayer,
    WindowsLayer,
)
from quasar_plotting.managers import (
    SinglePlotManager,
    StandardWithDifferenceAndTemplateManager,
    StandardWithDifferencePlotManager,
    StandardWithResidualsAndTemplateManager,
    StandardWithResidualsPlotManager,
)
from quasar_plotting.managers.misc import LegendLoc


class _Base(
    DataWithComponentsLayer,
    OptionalLineListAnnotater,
):
    # Overwrite 'LegendManager' fields
    legend_locs: tuple[LegendLoc | None, ...] = ('upper left',)
    legend_ncols: tuple[int | None, ...] = (2,)


# --- Windows ---------------------------------------------------------------

class _BaseWindowsPlot(
    _Base,
    SinglePlotManager, 
    WindowsLayer,
):
    """Base class for creating an annotated plot of a model fit to data."""
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_windows()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_linelist()
        self.format_legends()

        return self

class _BaseWindowsPlotWithResiduals(
    _Base,
    StandardWithResidualsPlotManager,
    ResidualLayer,
    WindowsLayer,
):
    """
    Base class for creating an annotated plot of a model fit to data, with 
    residuals plotted in a separate window.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_residuals()
        self.plot_windows()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_linelist()
        self.format_legends()

        return self

class _BaseWindowsPlotWithDifferences(
    _Base,
    StandardWithDifferencePlotManager,
    DifferenceLayer,
    WindowsLayer,
):
    """
    Base class for creating an annotated plot of a model fit to data, with 
    differences plotted in a separate window.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_differences()
        self.plot_windows()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_linelist()
        self.format_legends()

        return self


# --- Templates -------------------------------------------------------------

class _BaseTemplatesWithResidualsPlot(
    _Base, 
    StandardWithResidualsAndTemplateManager, 
    ResidualLayer,
):
    """
    Class for creating an annotated plot of a model, with data-model residuals 
    in the second window, and templates in the third.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_templates()
        self.plot_residuals()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_linelist()
        self.format_legends()

        return self


class _BaseTemplatesWithDifferencesPlot(
    _Base,
    StandardWithDifferenceAndTemplateManager, 
    DifferenceLayer,
):
    """
    Class for creating an annotated plot of a model, with data-model differences 
    in the second window, and templates in the third.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_templates()
        self.plot_differences()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_linelist()
        self.format_legends()

        return self


class _BaseWindowsAndTemplatesWithResidualsPlot(
    _Base,
    StandardWithResidualsAndTemplateManager, 
    ResidualLayer,
    WindowsLayer,
):
    """
    Class for creating an annotated plot of a model, with data-model residuals 
    in the second window, and templates in the third, with windows overlaid.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_templates()
        self.plot_residuals()
        self.plot_windows()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_linelist()
        self.format_legends()

        return self

class _BaseWindowsAndTemplatesWithDifferencesPlot(
    _Base,
    StandardWithDifferenceAndTemplateManager, 
    DifferenceLayer,
    WindowsLayer,
):
    """
    Class for creating an annotated plot of a model, with data-model differences 
    in the second window, and templates in the third, with windows overlaid.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_templates()
        self.plot_differences()
        self.plot_windows()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_linelist()
        self.format_legends()

        return self
