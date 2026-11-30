"""Plotting routines for spectra and fitted models.

Only the plotters are exposed here, and each is imported on first access.
Everything else is a helper and is reached through its own submodule, for
example ``quasar_plotting.managers.misc`` or
``quasar_plotting.layers.templates``. The plotters themselves live,
grouped by model component, in ``quasar_plotting.plotters``.
"""

import sys
from typing import TYPE_CHECKING

from lazy_imports import LazyImporter

_import_structure: dict[str, list[str]] = {
    "plotters.standard": [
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
    "plotters.continuum": [
        "ContinuumWindowsPlot",
        "ContinuumWindowsPlotWithResiduals",
        "ContinuumWindowsPlotWithDifferences",
    ],
    "plotters.balmer": [
        "BalmerWindowsPlot",
        "BalmerWindowsPlotWithResiduals",
        "BalmerWindowsPlotWithDifferences",
        "BalmerTemplatesWithResidualsPlot",
        "BalmerTemplatesWithDifferencesPlot",
        "BalmerWindowsAndTemplatesWithResidualsPlot",
        "BalmerWindowsAndTemplatesWithDifferencesPlot",
    ],
    "plotters.host": [
        "HostWindowsPlot",
        "HostWindowsPlotWithResiduals",
        "HostWindowsPlotWithDifferences",
        "HostTemplatesWithResidualsPlot",
        "HostTemplatesWithDifferencesPlot",
        "HostWindowsAndTemplatesWithResidualsPlot",
        "HostWindowsAndTemplatesWithDifferencesPlot",
    ],
    "plotters.iron": [
        "IronWindowsPlot",
        "IronWindowsPlotWithResiduals",
        "IronWindowsPlotWithDifferences",
        "IronTemplatesWithResidualsPlot",
        "IronTemplatesWithDifferencesPlot",
        "IronWindowsAndTemplatesWithResidualsPlot",
        "IronWindowsAndTemplatesWithDifferencesPlot",
    ],
    "plotters.emission_lines": [
        "SimpleEmissionLineComponents",
        "EmissionLineComponentsWithResiduals",
        "EmissionLineComponentsWithDifferences",
    ],
}

if TYPE_CHECKING:
    from .plotters.balmer import (
        BalmerTemplatesWithDifferencesPlot,  # noqa: F401
        BalmerTemplatesWithResidualsPlot,  # noqa: F401
        BalmerWindowsAndTemplatesWithDifferencesPlot,  # noqa: F401
        BalmerWindowsAndTemplatesWithResidualsPlot,  # noqa: F401
        BalmerWindowsPlot,  # noqa: F401
        BalmerWindowsPlotWithDifferences,  # noqa: F401
        BalmerWindowsPlotWithResiduals,  # noqa: F401
    )
    from .plotters.continuum import (
        ContinuumWindowsPlot,  # noqa: F401
        ContinuumWindowsPlotWithDifferences,  # noqa: F401
        ContinuumWindowsPlotWithResiduals,  # noqa: F401
    )
    from .plotters.emission_lines import (
        EmissionLineComponentsWithDifferences,  # noqa: F401
        EmissionLineComponentsWithResiduals,  # noqa: F401
        SimpleEmissionLineComponents,  # noqa: F401
    )
    from .plotters.host import (
        HostTemplatesWithDifferencesPlot,  # noqa: F401
        HostTemplatesWithResidualsPlot,  # noqa: F401
        HostWindowsAndTemplatesWithDifferencesPlot,  # noqa: F401
        HostWindowsAndTemplatesWithResidualsPlot,  # noqa: F401
        HostWindowsPlot,  # noqa: F401
        HostWindowsPlotWithDifferences,  # noqa: F401
        HostWindowsPlotWithResiduals,  # noqa: F401
    )
    from .plotters.iron import (
        IronTemplatesWithDifferencesPlot,  # noqa: F401
        IronTemplatesWithResidualsPlot,  # noqa: F401
        IronWindowsAndTemplatesWithDifferencesPlot,  # noqa: F401
        IronWindowsAndTemplatesWithResidualsPlot,  # noqa: F401
        IronWindowsPlot,  # noqa: F401
        IronWindowsPlotWithDifferences,  # noqa: F401
        IronWindowsPlotWithResiduals,  # noqa: F401
    )
    from .plotters.standard import (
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
