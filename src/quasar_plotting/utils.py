"""Helpers shared by the plotting layers."""

from itertools import batched

from numpy import array, mean
from quasar_typing.numpy import FloatVector


def rebin(n: int, *arrays: FloatVector) -> tuple[FloatVector, ...]:
    """Rebin arrays by averaging consecutive bins of `n` pixels."""
    if n == 1:
        return arrays
    return tuple(
        array([mean(batch) for batch in batched(arr, n)])
        for arr in arrays
    )