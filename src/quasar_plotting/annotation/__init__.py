"""Textbox annotations of fitted models, one module per model component.

The classes are exposed lazily, so importing this package imports none of the
submodules until one of the annotaters is accessed.
"""

import sys
from typing import TYPE_CHECKING

from lazy_imports import LazyImporter

_import_structure: dict[str, list[str]] = {
    "_base": [
        "_FluxChecksAnnotater",
        "_SimpleAnnotater",
    ],
    "balmer": [
        "BalmerModelAnnotater",
    ],
    "continuum": [
        "PowerLawModelAnnotater",
    ],
    "host": [
        "HostGalaxyModelAnnotater",
    ],
    "iron": [
        "IronModelAnnotater",
    ],
    "linelist": [
        "LineListAnnotater",
        "OptionalLineListAnnotater",
    ],
}

if TYPE_CHECKING:
    from ._base import (  # noqa: F401
        _FluxChecksAnnotater,
        _SimpleAnnotater,
    )
    from .balmer import (  # noqa: F401
        BalmerModelAnnotater,
    )
    from .continuum import (  # noqa: F401
        PowerLawModelAnnotater,
    )
    from .host import (  # noqa: F401
        HostGalaxyModelAnnotater,
    )
    from .iron import (  # noqa: F401
        IronModelAnnotater,
    )
    from .linelist import (  # noqa: F401
        LineListAnnotater,
        OptionalLineListAnnotater,
    )
else:
    sys.modules[__name__] = LazyImporter(
        __name__,
        __file__,
        _import_structure,
    )
