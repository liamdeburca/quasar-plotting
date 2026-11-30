"""Plotting routines, grouped into one module per model component.

``standard`` holds the component-agnostic plotters, and ``balmer``, ``host``,
``iron`` and ``continuum`` hold the annotated windows and templates plots of
the respective component. ``emission_lines`` holds the emission-line component
plots. Each module is split into windows and templates sections, with the
residual and difference variants side by side. Everything is also importable
from ``quasar_plotting``.

The shared bases of the plotters are the private modules ``_bases`` and
``_emission_line_base``.
"""

import sys
from typing import TYPE_CHECKING

from lazy_imports import LazyImporter

_import_structure: dict[str, list[str]] = {
    "standard": [
        "QuickPlotter",
        "DifferencePlotter",
        "ResidualPlotter",
        "DifferenceAndTemplatePlotter",
        "ResidualAndTemplatePlotter",
        "WindowedQuickPlotter",
        "WindowedDifferencePlotter",
        "WindowedResidualPlotter",
        "WindowedDifferenceAndTemplatePlotter",
        "WindowedResidualAndTemplatePlotter",
        "AllTemplatesWithResidualsPlot",
        "AllTemplatesWithDifferencesPlot",
    ],
    "continuum": [
        "ContinuumWindowsPlot",
        "ContinuumWindowsPlotWithResiduals",
        "ContinuumWindowsPlotWithDifferences",
    ],
    "balmer": [
        "BalmerWindowsPlot",
        "BalmerWindowsPlotWithResiduals",
        "BalmerWindowsPlotWithDifferences",
        "BalmerTemplatesWithResidualsPlot",
        "BalmerTemplatesWithDifferencesPlot",
        "BalmerWindowsAndTemplatesWithResidualsPlot",
        "BalmerWindowsAndTemplatesWithDifferencesPlot",
    ],
    "host": [
        "HostWindowsPlot",
        "HostWindowsPlotWithResiduals",
        "HostWindowsPlotWithDifferences",
        "HostTemplatesWithResidualsPlot",
        "HostTemplatesWithDifferencesPlot",
        "HostWindowsAndTemplatesWithResidualsPlot",
        "HostWindowsAndTemplatesWithDifferencesPlot",
    ],
    "iron": [
        "IronWindowsPlot",
        "IronWindowsPlotWithResiduals",
        "IronWindowsPlotWithDifferences",
        "IronTemplatesWithResidualsPlot",
        "IronTemplatesWithDifferencesPlot",
        "IronWindowsAndTemplatesWithResidualsPlot",
        "IronWindowsAndTemplatesWithDifferencesPlot",
    ],
    "emission_lines": [
        "SimpleEmissionLineComponents",
        "EmissionLineComponentsWithResiduals",
        "EmissionLineComponentsWithDifferences",
    ],
}

if TYPE_CHECKING:
    from .balmer import (
        BalmerTemplatesWithDifferencesPlot,  # noqa: F401
        BalmerTemplatesWithResidualsPlot,  # noqa: F401
        BalmerWindowsAndTemplatesWithDifferencesPlot,  # noqa: F401
        BalmerWindowsAndTemplatesWithResidualsPlot,  # noqa: F401
        BalmerWindowsPlot,  # noqa: F401
        BalmerWindowsPlotWithDifferences,  # noqa: F401
        BalmerWindowsPlotWithResiduals,  # noqa: F401
    )
    from .continuum import (
        ContinuumWindowsPlot,  # noqa: F401
        ContinuumWindowsPlotWithDifferences,  # noqa: F401
        ContinuumWindowsPlotWithResiduals,  # noqa: F401
    )
    from .emission_lines import (
        EmissionLineComponentsWithDifferences,  # noqa: F401
        EmissionLineComponentsWithResiduals,  # noqa: F401
        SimpleEmissionLineComponents,  # noqa: F401
    )
    from .host import (
        HostTemplatesWithDifferencesPlot,  # noqa: F401
        HostTemplatesWithResidualsPlot,  # noqa: F401
        HostWindowsAndTemplatesWithDifferencesPlot,  # noqa: F401
        HostWindowsAndTemplatesWithResidualsPlot,  # noqa: F401
        HostWindowsPlot,  # noqa: F401
        HostWindowsPlotWithDifferences,  # noqa: F401
        HostWindowsPlotWithResiduals,  # noqa: F401
    )
    from .iron import (
        IronTemplatesWithDifferencesPlot,  # noqa: F401
        IronTemplatesWithResidualsPlot,  # noqa: F401
        IronWindowsAndTemplatesWithDifferencesPlot,  # noqa: F401
        IronWindowsAndTemplatesWithResidualsPlot,  # noqa: F401
        IronWindowsPlot,  # noqa: F401
        IronWindowsPlotWithDifferences,  # noqa: F401
        IronWindowsPlotWithResiduals,  # noqa: F401
    )
    from .standard import (
        AllTemplatesWithDifferencesPlot,  # noqa: F401
        AllTemplatesWithResidualsPlot,  # noqa: F401
        DifferenceAndTemplatePlotter,  # noqa: F401
        DifferencePlotter,  # noqa: F401
        QuickPlotter,  # noqa: F401
        ResidualAndTemplatePlotter,  # noqa: F401
        ResidualPlotter,  # noqa: F401
        WindowedDifferenceAndTemplatePlotter,  # noqa: F401
        WindowedDifferencePlotter,  # noqa: F401
        WindowedQuickPlotter,  # noqa: F401
        WindowedResidualAndTemplatePlotter,  # noqa: F401
        WindowedResidualPlotter,  # noqa: F401
    )
else:
    sys.modules[__name__] = LazyImporter(
        __name__,
        __file__,
        _import_structure,
    )
