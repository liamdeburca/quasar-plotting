"""
Test module: Importing the plotting modules must stay cheap.

Matplotlib, the model classes and the Spectrum classes are only needed once
a plot is actually drawn, so none of them may be imported with the module.
"""

import subprocess
import sys

import pytest

PLOTTING = "quasar_plotting"
MODULES = [
    "annotation",
    "rcparams_utils",
    "managers",
    "managers.model_manager",
    "managers.spectrum_manager",
    "layers",
    "layers.templates",
    "diagnostics",
    "diagnostics.utils",
    "plotters",
    "plotters.standard",
    "plotters.continuum",
    "plotters.balmer",
    "plotters.host",
    "plotters.iron",
    "plotters.emission_lines",
]
# Must not be loaded by importing any of the modules above.
FORBIDDEN = [
    "matplotlib.pyplot",
    "matplotlib.axes",
    "scipy",
    "pandas",
    "quasar_models.line",
    "quasar_models.iron",
    "quasar_models.modeling",
    "quasar_models._core",
    "quasar_decrypt.spectrum",
    "quasar_decrypt.utils._spec",
    "quasar_decrypt.lines.lwindow",
]


@pytest.mark.parametrize("module", MODULES)
def test_import_is_lazy(module):
    code = (
        "import sys\n"
        f"import {PLOTTING}.{module}\n"
        f"bad = [m for m in {FORBIDDEN!r} if m in sys.modules]\n"
        "assert not bad, bad\n"
    )
    subprocess.run([sys.executable, "-c", code], check=True)
