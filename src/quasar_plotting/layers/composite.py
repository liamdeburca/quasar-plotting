
from .components import ComponentsLayer
from .data import DataLayer


class DataWithComponentsLayer(DataLayer, ComponentsLayer):
    """Model responsible for plotting the data and the modelled components."""
