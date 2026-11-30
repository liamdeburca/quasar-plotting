from typing import Self

from quasar_plotting.layers import DifferenceLayer, ResidualLayer
from quasar_plotting.managers import (
    SinglePlotManager,
    StandardWithDifferencePlotManager,
    StandardWithResidualsPlotManager,
)

from ._emission_line_base import _Base


class SimpleEmissionLineComponents(
    _Base,
    SinglePlotManager,
):
    def plot(self) -> Self:
        self.instantiate_figure()

        self.plot_data()
        self.plot_emission_line_components()
        self.plot_components()
        self.plot_emission_line_verticals()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_legends()

        return self


class EmissionLineComponentsWithResiduals(
    _Base,
    StandardWithResidualsPlotManager,
    ResidualLayer,
):
    def plot(self) -> Self:
        self.instantiate_figure()

        self.plot_data()
        self.plot_emission_line_components()
        self.plot_components()
        self.plot_emission_line_verticals()
        self.plot_residuals()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_legends()

        return self


class EmissionLineComponentsWithDifferences(
    _Base,
    StandardWithDifferencePlotManager,
    DifferenceLayer,
):
    def plot(self) -> Self:
        self.instantiate_figure()

        self.plot_data()
        self.plot_emission_line_components()
        self.plot_components()
        self.plot_emission_line_verticals()
        self.plot_differences()

        self.format_labels()
        self.format_scales()
        self.format_limits()
        self.format_annotation()
        self.format_legends()

        return self
