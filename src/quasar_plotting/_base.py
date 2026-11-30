"""Shared Pydantic base class and helpers for the plotting models."""

__all__ = ["PlotModel", "internal_field"]

from collections.abc import Callable
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class PlotModel(BaseModel):
    """
    Base class for all plotting models.

    Notes
    -----
    Fields holding internal state (artists, resolved values, caches) carry a
    trailing underscore (e.g. ``data_line_``) and are declared with
    `internal_field`. Pydantic only treats a *leading* underscore as private,
    so these remain ordinary fields that are excluded from ``repr`` and
    ``model_dump``.

    Schemas are built on first use (``defer_build``), which every subclass
    inherits. Importing a plotter therefore builds none of its bases, and a
    plotter is built only when it is first instantiated. A class that cannot
    be built fails at that point, not at import time.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        validate_assignment=True,
        extra="forbid",
        defer_build=True,
    )


def internal_field(
    default: Any = None,
    *,
    default_factory: Callable[[], Any] | None = None,
) -> Any:
    """
    Declare a field holding internal state.

    Parameters
    ----------
    default : Any, optional
        Default value. Ignored if `default_factory` is given.
    default_factory : Callable[[], Any], optional
        Zero-argument callable producing the default value.

    Returns
    -------
    FieldInfo
        Field excluded from ``repr`` and serialization.
    """
    if default_factory is not None:
        return Field(
            default_factory=default_factory, exclude=True, repr=False,
        )
    return Field(default=default, exclude=True, repr=False)
