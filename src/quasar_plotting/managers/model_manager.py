from functools import cached_property
from typing import Optional, Union

from quasar_models.typing import (
    AnyEMModelType,
    AnyFEModelType,
    BAModelType,
    BaseModelType,
    EMModelType,
    FEModelType,
    HGModelType,
    PLModelType,
    SequentialModelType,
)
from quasar_typing.astropy import CompoundModelType

from quasar_plotting._base import PlotModel


class ModelManager(PlotModel):
    """Model for managing an Astropy model."""
    model: Union[
        BaseModelType,
        CompoundModelType[BaseModelType],
        SequentialModelType,
    ]

    @cached_property
    def submodels_(self) -> list[BaseModelType]:
        from quasar_models.modeling import SequentialModel

        if isinstance(self.model, SequentialModel):
            return list(self.model.submodels)
        return [self.model] if self.model.n_submodels == 1 else list(self.model)

    @cached_property
    def pl_model(self) -> Optional[PLModelType]:
        return next(
            filter(lambda m: m.model_type == 'pl', self.submodels_),
            None,
        )

    @cached_property
    def fe_model(self) -> Optional[list[FEModelType]]:
        return [m for m in self.submodels_ if m.model_type == 'fe'] or None

    @cached_property
    def ba_model(self) -> Optional[BAModelType]:
        return next(
            filter(lambda m: m.model_type == 'ba', self.submodels_),
            None,
        )

    @cached_property
    def hg_model(self) -> Optional[HGModelType]:
        return next(
            filter(lambda m: m.model_type == 'hg', self.submodels_),
            None,
        )

    @cached_property
    def em_models(self) -> Optional[list[EMModelType]]:
        return [m for m in self.submodels_ if m.model_type == 'em'] or None


class PowerLawModelManager(ModelManager):
    """Model for managing a PowerLawModel."""
    model: Union[PLModelType, SequentialModelType]


class IronModelManager(ModelManager):
    """Model for managing an IronModel."""
    model: Union[AnyFEModelType, SequentialModelType]


class BalmerModelManager(ModelManager):
    """Model for managing a BalmerModel."""
    model: Union[BAModelType, SequentialModelType]


class HostGalaxyModelManager(ModelManager):
    """Model for managing a HostGalaxyModel."""
    model: Union[HGModelType, SequentialModelType]


class EmissionLineModelManager(ModelManager):
    """Model for managing an EmissionLineModel."""
    model: Union[AnyEMModelType, SequentialModelType]