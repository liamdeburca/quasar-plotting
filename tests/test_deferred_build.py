"""
Test module: the plotting models build their schema on first use.

``PlotModel`` sets ``defer_build``, which every plotter and helper inherits,
so importing a plotter builds nothing and a class that cannot be built would
only fail when it is first instantiated. These tests build every class
explicitly, so such a failure shows up here instead.
"""

import importlib
import pathlib
import subprocess
import sys

import pytest
from pydantic import BaseModel, PydanticUndefinedAnnotation, ValidationError
from stubs import make_stub_spectrum

import quasar_plotting as plotting
from quasar_plotting._base import PlotModel

PLOTTING_DIR = pathlib.Path(plotting.__file__).parent


def _import_every_module() -> None:
    """Import every module under plotting/ so all subclasses exist."""
    for path in sorted(PLOTTING_DIR.rglob("*.py")):
        rel = path.relative_to(PLOTTING_DIR).with_suffix("")
        parts = [p for p in rel.parts if p != "__init__"]
        importlib.import_module(".".join(["quasar_plotting", *parts]))


def _subclasses(cls: type) -> set[type]:
    out: set[type] = set()
    for sub in cls.__subclasses__():
        out.add(sub)
        out |= _subclasses(sub)
    return out


_import_every_module()
MODELS = sorted(
    (
        cls
        for cls in _subclasses(PlotModel)
        if cls.__module__.startswith("quasar_plotting")
    ),
    key=lambda cls: f"{cls.__module__}.{cls.__qualname__}",
)
IDS = [f"{c.__module__.removeprefix('quasar_plotting.')}.{c.__name__}"
       for c in MODELS]
PLOTTERS = [
    getattr(plotting, name)
    for names in plotting._import_structure.values()
    for name in names
]


def _run(code: str) -> str:
    out = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        check=True,
    )
    return out.stdout.strip()


class TestEveryModelBuilds:
    """Every class, plotter or helper, can be built."""

    def test_models_were_discovered(self):
        assert len(MODELS) >= 60
        assert set(PLOTTERS) <= set(MODELS)
        assert PlotModel not in MODELS

    @pytest.mark.parametrize("cls", MODELS, ids=IDS)
    def test_defers_the_build(self, cls):
        assert cls.model_config["defer_build"] is True

    @pytest.mark.parametrize("cls", MODELS, ids=IDS)
    def test_can_be_built(self, cls):
        """``force`` rebuilds even classes another test already built."""
        assert cls.model_rebuild(force=True, raise_errors=True) is True
        assert cls.__pydantic_complete__ is True

    @pytest.mark.parametrize("cls", MODELS, ids=IDS)
    def test_built_validator_is_real(self, cls):
        cls.model_rebuild(force=True, raise_errors=True)
        assert "Mock" not in type(cls.__pydantic_validator__).__name__

    @pytest.mark.parametrize("cls", MODELS, ids=IDS)
    def test_fields_are_known_without_building(self, cls):
        assert cls.model_fields
        assert all(not name.startswith("_") for name in cls.model_fields)

    def test_the_models_include_every_family(self):
        modules = {c.__module__.split(".")[1] for c in MODELS}
        assert {"plotters", "managers", "layers", "diagnostics"} <= modules


class TestBuildIsDeferred:
    """Importing builds nothing; instantiating builds only that class."""

    def test_importing_a_plotter_builds_no_class(self):
        out = _run(
            "from quasar_plotting import ResidualAndTemplatePlotter\n"
            "from quasar_plotting._base import PlotModel\n"
            "def subs(c):\n"
            "    for s in c.__subclasses__():\n"
            "        yield s\n"
            "        yield from subs(s)\n"
            "all_ = list(subs(PlotModel))\n"
            "print(len(all_), sum(c.__pydantic_complete__ for c in all_))"
        )
        defined, built = map(int, out.split())
        assert defined > 10
        assert built == 0

    def test_importing_every_plotter_builds_no_class(self):
        out = _run(
            "import quasar_plotting as p\n"
            "from quasar_plotting._base import PlotModel\n"
            "for ns in p._import_structure.values():\n"
            "    for n in ns: getattr(p, n)\n"
            "def subs(c):\n"
            "    for s in c.__subclasses__():\n"
            "        yield s\n"
            "        yield from subs(s)\n"
            "all_ = list(subs(PlotModel))\n"
            "print(len(all_), sum(c.__pydantic_complete__ for c in all_))"
        )
        defined, built = map(int, out.split())
        assert defined >= 60
        assert built == 0

    def test_numpy_is_not_imported_by_importing_a_plotter(self):
        """The ``BoolVector`` schema is what imports it, once built."""
        out = _run(
            "import sys\n"
            "from quasar_plotting import QuickPlotter\n"
            "print('numpy' in sys.modules)"
        )
        assert out == "False"

    def test_instantiating_builds_only_that_class(self):
        from quasar_plotting import QuickPlotter

        class Fresh(QuickPlotter):
            """A new subclass, so nothing built it yet."""

        class Sibling(QuickPlotter):
            """Another one, which must stay unbuilt."""

        assert Fresh.__pydantic_complete__ is False
        Fresh(spectrum=make_stub_spectrum(), dpi=60)
        assert Fresh.__pydantic_complete__ is True
        assert Sibling.__pydantic_complete__ is False

    def test_validation_still_runs_on_first_use(self):
        from quasar_plotting import QuickPlotter

        class Fresh(QuickPlotter):
            """Unbuilt until the first instantiation."""

        with pytest.raises(ValidationError):
            Fresh(spectrum=make_stub_spectrum(), bogus=1)
        assert Fresh.__pydantic_complete__ is True


class TestABrokenClassIsCaught:
    """What the build tests protect against: failures move to first use."""

    def test_definition_does_not_raise(self):
        class Broken(PlotModel):
            field: "DoesNotExist"  # noqa: F821

        assert Broken.__pydantic_complete__ is False

    def test_the_build_test_would_fail(self):
        class Broken(PlotModel):
            field: "DoesNotExist"  # noqa: F821

        with pytest.raises(PydanticUndefinedAnnotation):
            Broken.model_rebuild(force=True, raise_errors=True)

    def test_instantiation_fails_too(self):
        class Broken(PlotModel):
            field: "DoesNotExist"  # noqa: F821

        with pytest.raises(Exception, match="DoesNotExist|not fully defined"):
            Broken(field=1)


def test_plot_model_is_a_pydantic_model():
    assert issubclass(PlotModel, BaseModel)
