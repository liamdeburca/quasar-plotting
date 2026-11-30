
from quasar_models.typing import (
    BalmerModelType,
    BaseTemplateType,
    HostGalaxyModelType,
    IronModelType,
)
from quasar_typing.matplotlib import Line2DType

from quasar_plotting._base import PlotModel, internal_field


def _evaluate_template(fwhm: float, template: BaseTemplateType):
    from quasar_models._core.convolution import convolve as template_convolve

    return template_convolve(
        template.data / template.normalisation,
        template.fwhm,
        fwhm,
        template.sigma_res, template.n_scales,
    )

class _TemplatesLayer(PlotModel):
    """Model for plotting the template in the 3rd subplot."""

    template_layer_base_linestyle: str = "dotted"

    template_layer_templates_: dict[str, BaseTemplateType] = internal_field(default_factory=dict)
    template_layer_model_fwhms_: dict[str, float] = internal_field(default_factory=dict)
    template_layer_colors_: dict[str, str] = internal_field(default_factory=dict)
    template_layer_linestyles_: dict[str, str] = internal_field(default_factory=dict)

    template_layer_lines_: dict[str, list[Line2DType]] = internal_field(default_factory=dict)

    def plot_templates(self) -> None:
        """
        Plots all templates in the 3rd subplot.
        """
        self[2].axhline(1.0, color='k')

        for name, template in self.template_layer_templates_.items():
            y = _evaluate_template(template.fwhm_norm, template)

            color = self.template_layer_colors_[name]
            linestyle = self.template_layer_linestyles_[name]

            self.template_layer_lines_[name] = self[2].plot(
                template.x, y,
                color=color,
                linestyle=self.template_layer_base_linestyle,
                label=name,
            )
            self[2].axvline(template.x_norm, color=color, linestyle='solid')

            fwhm = self.template_layer_model_fwhms_[name]
            if fwhm == template.fwhm_norm:
                continue

            f = _evaluate_template(fwhm, template)

            self.template_layer_lines_[name].append(self[2].plot(
                template.x, f,
                color=color,
                linestyle=linestyle,
                label=name,
            )[0])



class IronTemplatesLayer(_TemplatesLayer):
    def _prepare_iron_templates(self) -> None:
        fe_models: list[IronModelType] = self.fe_model        
        for fe_model in fe_models:
            name = fe_model.name
            self.template_layer_templates_[name] = fe_model.template
            self.template_layer_model_fwhms_[name] = fe_model.fwhm.value
            self.template_layer_colors_[name] = self.fe_color
            self.template_layer_linestyles_[name] = self.fe_linestyle

    def plot_templates(self) -> None:
        if self.fe_model is not None:
            self._prepare_iron_templates()
        super().plot_templates()

class BalmerTemplatesLayer(_TemplatesLayer):
    def _prepare_balmer_templates(self) -> None:
        ba_model: BalmerModelType = self.ba_model

        continuum_template = ba_model.continuum_template
        name = continuum_template.name
        self.template_layer_templates_[name] = continuum_template
        self.template_layer_model_fwhms_[name] = ba_model.fwhm.value
        self.template_layer_colors_[name] = self.ba_color
        self.template_layer_linestyles_[name] = self.ba_linestyle

        series_template = ba_model.series_template
        name = series_template.name
        self.template_layer_templates_[name] = series_template
        self.template_layer_model_fwhms_[name] = ba_model.fwhm.value
        self.template_layer_colors_[name] = self.ba_color
        self.template_layer_linestyles_[name] = self.ba_linestyle

    def plot_templates(self) -> None:
        if self.ba_model is not None:
            self._prepare_balmer_templates()
        super().plot_templates()

class HostTemplatesLayer(_TemplatesLayer):
    def _prepare_host_templates(self) -> None:
        hg_model: HostGalaxyModelType = self.hg_model

        template = hg_model.template
        name = template.name
        self.template_layer_templates_[name] = template
        self.template_layer_model_fwhms_[name] = hg_model.fwhm.value
        self.template_layer_colors_[name] = self.hg_color
        self.template_layer_linestyles_[name] = self.hg_linestyle

    def plot_templates(self) -> None:
        if self.hg_model is not None:
            self._prepare_host_templates()
        super().plot_templates()

class AllTemplatesLayer(IronTemplatesLayer, BalmerTemplatesLayer, HostTemplatesLayer):
    def plot_templates(self) -> None:
        if self.fe_model is not None:
            self._prepare_iron_templates()
        if self.ba_model is not None:
            self._prepare_balmer_templates()
        if self.hg_model is not None:
            self._prepare_host_templates()

        super().plot_templates()