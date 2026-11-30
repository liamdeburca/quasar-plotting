"""
Test module: the plotting package exposes its plotters and nothing else.

The plotting routines are grouped by model component into the modules of
``plotting/plotters/`` and are exported lazily from ``plotting``. Helpers
(layers, managers, annotations, ...) are reached through their own submodule,
never from the package namespace.
"""

import importlib
import pathlib
import subprocess
import sys

import pytest

import quasar_plotting as plotting
from quasar_plotting import plotters
from quasar_plotting._base import PlotModel

PLOTTERS_DIR = pathlib.Path(plotters.__file__).parent
PRIVATE_BASES = {"_bases", "_emission_line_base"}
PUBLIC_FILES = sorted(
    p.stem
    for p in PLOTTERS_DIR.glob("*.py")
    if p.stem != "__init__" and p.stem not in PRIVATE_BASES
)
EXPECTED_MODULES = [
    "balmer",
    "continuum",
    "emission_lines",
    "host",
    "iron",
    "standard",
]
EXPORTS = {
    name: key.removeprefix("plotters.")
    for key, names in plotting._import_structure.items()
    for name in names
}
HELPERS = [
    "PlotModel",
    "internal_field",
    "SinglePlotManager",
    "ModelManager",
    "DataWithComponentsLayer",
    "WindowsLayer",
    "TitleDisabler",
    "GaussianField",
    "LegendLoc",
    "get_linewidth",
]
OLD_MODULES = [
    "basics",
    "windows_plots",
    "windows_and_templates_plots",
    "diagnostics.emission_line_components",
    "plotters.quick_plotter",
    "plotters.difference_plotter",
    "plotters.residual_plotter",
    "plotters.windowed_quick_plotter",
    "plotters.balmer_windows_plot",
    "plotters.iron_templates_with_residuals_plot",
    "plotters.all_templates_with_residuals_plot",
    "plotters.simple_emission_line_components",
    "plotters._windows_base",
    "plotters._templates_base",
]


def _public_classes(module) -> list[type]:
    return [
        obj
        for name, obj in vars(module).items()
        if isinstance(obj, type)
        and obj.__module__ == module.__name__
        and not name.startswith("_")
    ]


def _run(code: str) -> str:
    out = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        check=True,
    )
    return out.stdout.strip()


class TestPlottersGroupedByComponent:
    def test_there_are_plotters(self):
        assert PUBLIC_FILES == EXPECTED_MODULES
        total = sum(
            len(_public_classes(
                importlib.import_module(f"{plotters.__name__}.{stem}")
            ))
            for stem in PUBLIC_FILES
        )
        assert total == 39

    @pytest.mark.parametrize("stem", PUBLIC_FILES)
    def test_module_defines_several_public_plotters(self, stem):
        module = importlib.import_module(f"{plotters.__name__}.{stem}")
        assert len(_public_classes(module)) >= 3

    @pytest.mark.parametrize("stem", PUBLIC_FILES)
    def test_plotters_are_plot_models_with_a_plot_method(self, stem):
        module = importlib.import_module(f"{plotters.__name__}.{stem}")
        for cls in _public_classes(module):
            assert issubclass(cls, PlotModel)
            assert callable(cls.plot)

    @pytest.mark.parametrize(
        ("stem", "prefix"),
        [
            ("balmer", "Balmer"),
            ("continuum", "Continuum"),
            ("host", "Host"),
            ("iron", "Iron"),
            ("emission_lines", "EmissionLine"),
        ],
    )
    def test_component_modules_hold_only_their_component(self, stem, prefix):
        module = importlib.import_module(f"{plotters.__name__}.{stem}")
        names = [c.__name__ for c in _public_classes(module)]
        assert all(n.startswith(prefix) or n.startswith("Simple" + prefix)
                   for n in names), names

    @pytest.mark.parametrize("stem", ["balmer", "host", "iron"])
    def test_residual_and_difference_variants_are_paired(self, stem):
        module = importlib.import_module(f"{plotters.__name__}.{stem}")
        names = {c.__name__ for c in _public_classes(module)}
        for name in names:
            if "Residuals" in name:
                assert name.replace("Residuals", "Differences") in names


class TestExports:
    def test_every_plotter_module_is_exported(self):
        assert sorted(set(EXPORTS.values())) == PUBLIC_FILES

    def test_no_name_is_exported_twice(self):
        names = [n for ns in plotting._import_structure.values() for n in ns]
        assert len(names) == len(set(names)) == 39

    def test_plotters_package_mirrors_the_namespace(self):
        mirrored = {
            n: key
            for key, names in plotters._import_structure.items()
            for n in names
        }
        assert mirrored == EXPORTS

    @pytest.mark.parametrize(("name", "stem"), sorted(EXPORTS.items()))
    def test_export_resolves_to_its_file(self, name, stem):
        cls = getattr(plotting, name)
        assert cls.__name__ == name
        assert cls.__module__ == f"{plotters.__name__}.{stem}"
        assert getattr(plotters, name) is cls

    def test_unexported_windows_plots_are_included(self):
        for family in ("Balmer", "Continuum", "Host", "Iron"):
            assert hasattr(plotting, f"{family}WindowsPlot")

    @pytest.mark.parametrize("name", HELPERS)
    def test_helpers_are_not_in_the_plotting_namespace(self, name):
        assert not hasattr(plotting, name)
        assert not hasattr(plotters, name)

    @pytest.mark.parametrize("stem", sorted(PRIVATE_BASES))
    def test_shared_bases_are_private_modules(self, stem):
        module = importlib.import_module(f"{plotters.__name__}.{stem}")
        assert not [n for n in plotting._import_structure if stem in n]
        assert all(n.startswith("_") for n in vars(module)
                   if isinstance(getattr(module, n), type)
                   and getattr(module, n).__module__ == module.__name__)

    @pytest.mark.parametrize(
        "path",
        [
            "managers.misc",
            "managers.model_manager",
            "layers.templates",
            "annotation",
            "rcparams_utils",
            "diagnostics.utils",
        ],
    )
    def test_helpers_are_reached_through_their_submodule(self, path):
        assert importlib.import_module(f"quasar_plotting.{path}")

    @pytest.mark.parametrize("old", OLD_MODULES)
    def test_old_plotter_modules_are_gone(self, old):
        with pytest.raises(ModuleNotFoundError):
            importlib.import_module(f"quasar_plotting.{old}")


class TestLaziness:
    def test_importing_the_package_imports_no_plotter(self):
        out = _run(
            "import sys\n"
            "import quasar_plotting\n"
            "print([m for m in sys.modules"
            " if m.startswith('quasar_plotting.plotters.')])"
        )
        assert out == "[]"

    def test_accessing_one_plotter_imports_only_its_module(self):
        out = _run(
            "import sys\n"
            "from quasar_plotting import QuickPlotter\n"
            "loaded = sorted(m.rsplit('.', 1)[-1] for m in sys.modules"
            " if m.startswith('quasar_plotting.plotters.'))\n"
            "print(loaded)"
        )
        assert out == "['_bases', 'standard']"

    def test_dependent_plotter_imports_its_bases_only(self):
        out = _run(
            "import sys\n"
            "from quasar_plotting import WindowedDifferencePlotter\n"
            "loaded = sorted(m.rsplit('.', 1)[-1] for m in sys.modules"
            " if m.startswith('quasar_plotting.plotters.'))\n"
            "print(loaded)"
        )
        assert out == "['_bases', 'standard']"

    def test_unrelated_plotters_are_not_built(self):
        """One component's plotters do not build the other components'."""
        out = _run(
            "import sys\n"
            "from quasar_plotting import IronWindowsPlotWithResiduals\n"
            "print(sorted(m.rsplit('.', 1)[-1] for m in sys.modules"
            " if m.startswith('quasar_plotting.plotters.')))"
        )
        assert out == "['_bases', 'iron']"
