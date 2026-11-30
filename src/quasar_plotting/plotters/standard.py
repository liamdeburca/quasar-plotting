from typing import Self

from quasar_plotting.annotation import OptionalLineListAnnotater
from quasar_plotting.layers import (
    AllTemplatesLayer,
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
from quasar_plotting.managers.model_manager import ModelManager

from ._bases import (
    _BaseTemplatesWithDifferencesPlot,
    _BaseTemplatesWithResidualsPlot,
)

# --- Standard plots -------------------------------------------------------


class QuickPlotter(
    SinglePlotManager, 
    DataWithComponentsLayer,
    OptionalLineListAnnotater,
):
    """
    Model for quickly plotting a spectrum and any modelled components. Inherits from:
    
    - SpectrumManager
    - FigureManager
    - ColorsManager
    - LabelsManager
    - LimitsManager
    - ScaleManager
    - DataLayer
    - ComponentsLayer
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_linelist()
        self.format_legends()

        return self


class DifferencePlotter(
    StandardWithDifferencePlotManager, 
    DataWithComponentsLayer, 
    DifferenceLayer,
    OptionalLineListAnnotater,
):
    """
    Model for plotting the difference between the data and the modelled components.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_differences()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_linelist()
        self.format_legends()

        return self


class ResidualPlotter(
    StandardWithResidualsPlotManager, 
    DataWithComponentsLayer, 
    ResidualLayer,
    OptionalLineListAnnotater,
):
    """
    Model for plotting the residuals between the data and the modelled components.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_residuals()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_linelist()
        self.format_legends()

        return self


class DifferenceAndTemplatePlotter(
    StandardWithDifferenceAndTemplateManager, 
    DataWithComponentsLayer, 
    DifferenceLayer,
    OptionalLineListAnnotater,
):
    """
    Model for plotting the difference between the data and the modelled 
    components, along with the templates.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_differences()
        self.plot_templates()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_linelist()
        self.format_legends()

        return self


class ResidualAndTemplatePlotter(
    StandardWithResidualsAndTemplateManager, 
    DataWithComponentsLayer, 
    ResidualLayer,
    OptionalLineListAnnotater,
):
    """
    Model for plotting the residuals between the data and the modelled 
    components, along with the templates.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_residuals()
        self.plot_templates()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_linelist()
        self.format_legends()

        return self


# --- Windowed plots -------------------------------------------------------


class WindowedQuickPlotter(QuickPlotter, WindowsLayer):
    """
    Model for quickly plotting a spectrum, the specified windows, and any 
    modelled components.
    """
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
        self.format_linelist()
        self.format_legends()

        return self


class WindowedDifferencePlotter(DifferencePlotter, WindowsLayer):
    """
    Model for plotting the difference between the data and the modelled components,
    along with the specified windows.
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
        self.format_linelist()
        self.format_legends()

        return self


class WindowedResidualPlotter(ResidualPlotter, WindowsLayer):
    """
    Model for plotting the residuals between the data and the modelled components,
    along with the specified windows.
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
        self.format_linelist()
        self.format_legends()

        return self


class WindowedDifferenceAndTemplatePlotter(
    DifferenceAndTemplatePlotter, 
    WindowsLayer,
):
    """
    Model for plotting the difference between the data and the modelled 
    components, along with the specified windows and the templates.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_differences()
        self.plot_templates()
        self.plot_windows()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_linelist()
        self.format_legends()

        return self


class WindowedResidualAndTemplatePlotter(
    ResidualAndTemplatePlotter, 
    WindowsLayer,
):
    """
    Model for plotting the residuals between the data and the modelled 
    components, along with the specified windows and the templates.
    """
    def plot(self) -> Self:
        self.instantiate_figure()
        self.format_title()
        self.format_subtitle()

        self.plot_data()
        self.plot_components()
        self.plot_residuals()
        self.plot_templates()
        self.plot_windows()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_linelist()
        self.format_legends()

        return self


# --- All templates --------------------------------------------------------


class AllTemplatesWithResidualsPlot(
    _BaseTemplatesWithResidualsPlot,
    ModelManager,
    AllTemplatesLayer,
    OptionalLineListAnnotater,
):
    """
    Class for creating an annotated plot of a model, with data-model 
    residuals in the second window, and templates in the third.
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
        self.format_linelist()
        self.format_legends()

        return self


class AllTemplatesWithDifferencesPlot(
    _BaseTemplatesWithDifferencesPlot,
    ModelManager,
    AllTemplatesLayer,
    OptionalLineListAnnotater,
):
    """
    Class for creating an annotated plot of a model, with data-model 
    differences in the second window, and templates in the third.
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
        self.format_linelist()
        self.format_legends()

        return self
