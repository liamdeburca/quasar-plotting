from collections.abc import Callable
from re import Pattern, fullmatch

from pydantic import Field
from quasar_models.typing import GaussianModelType
from quasar_typing.astropy import QuantityType
from quasar_typing.literals import FWHMStrategy
from quasar_typing.matplotlib import ErrorbarContainerType, Line2DType

from quasar_plotting._base import internal_field
from quasar_plotting.annotation import _SimpleAnnotater
from quasar_plotting.diagnostics.utils import (
    CombinedGaussianField,
    GaussianField,
)
from quasar_plotting.layers import DataWithComponentsLayer
from quasar_plotting.managers.misc import SubtitleDisabler, TitleDisabler
from quasar_plotting.managers.model_manager import ModelManager
from quasar_plotting.rcparams_utils import (
    get_linewidth,
    get_xtick_minor_width,
    get_ymargin,
)


class _Base(
    ModelManager,
    _SimpleAnnotater,
    DataWithComponentsLayer,
    TitleDisabler,
    SubtitleDisabler,
):
    pattern: str | Pattern[str]
    dv: float | QuantityType
    
    color_selected: str | Callable[[str], str] = "k"
    color_other: str = "grey"
    color_combined: str = 'k'

    linestyle_selected: str | Callable[[str], str] = 'solid'
    linestyle_other: str = 'dotted'
    linestyle_combined: str = 'solid'

    linewidth_selected: float = Field(default_factory=get_linewidth)
    linewidth_combined: float = Field(default_factory=get_linewidth)
    linewidth_otherwise: float = Field(default_factory=get_xtick_minor_width)

    fwhm_strategy: FWHMStrategy = "average"
    verbose: int = 0

    # Override 'LimitsManager' fields
    xlim: tuple[float | None, float | None] = (None, None)
    # Override '_SimpleAnnotater' fields
    annotation_xy: tuple[float, float] = (0.05, 0.95)
    annotation_ha: str = "left"

    # Shared private attributes
    dv_: float | None = internal_field()
    selected_gaussians_: list[GaussianModelType] = internal_field(default_factory=list)
    other_gaussians_: list[GaussianModelType] = internal_field(default_factory=list)
    irrelevant_gaussians_: list[GaussianModelType] = internal_field(default_factory=list)

    selected_waves_: set[float] | None = internal_field()
    selected_mean_wave_: float | None = internal_field()

    selected_data_: dict[str, GaussianField] = internal_field(default_factory=dict)
    other_data_: dict[str, GaussianField] = internal_field(default_factory=dict)

    # Matplotlib object
    other_lines_: dict[str, Line2DType] = internal_field(default_factory=dict)

    selected_lines_: dict[str, Line2DType] = internal_field(default_factory=dict)
    selected_crosses_: dict[str, ErrorbarContainerType] = internal_field(default_factory=dict)

    combined_line_: Line2DType | None = internal_field()
    combined_cross_: ErrorbarContainerType | None = internal_field()

    centre_lines_: dict[str, Line2DType] = internal_field(default_factory=dict)
    edges_lines_: dict[str, tuple[Line2DType, Line2DType]] = internal_field(default_factory=dict)
    peak_lines_: dict[str, Line2DType] = internal_field(default_factory=dict)

    def _filter_gaussian(self, model: GaussianModelType) -> bool:
        if fullmatch(self.pattern, model.name):
            ls = self.selected_gaussians_
        else:
            ls = self.other_gaussians_
        ls.append(model)

    def _x_to_v(self, x: float) -> float:
        from astropy.constants import c
        _c = c.to(self.info.units.velocity_unit).value
        return _c * (x / self.selected_mean_wave_ - 1)

    def _v_to_x(self, v: float) -> float:
        from astropy.constants import c
        _c = c.to(self.info.units.velocity_unit).value
        return self.selected_mean_wave_ * (1 + v / _c)

    def _format_secondary_xaxis(self) -> None:
        self[0].xaxis.set_tick_params(top=False, which='both')
        secax = self[0].secondary_xaxis(
            'top', 
            functions=(self._x_to_v, self._v_to_x),
        )
        v_unit_str = self.info.units.velocity_unit.to_string('latex_inline')
        wave_str = self.info.units.formatWavelength(self.selected_mean_wave_, with_unit=False)
        secax.set_xlabel(rf"Velocity offset ({v_unit_str}) from $\lambda${wave_str}")

    def _select_submodels(self) -> None:
        from quasar_models.line import GaussianModel, _VProfileCopy

        em_models = self.em_models
        if em_models is None:
            return

        self.selected_gaussians_.clear()
        self.other_gaussians_.clear()
        self.irrelevant_gaussians_.clear()

        for em_model in em_models:
            if isinstance(em_model, _VProfileCopy):
                strength_scale: float = em_model.strength_scale
                n = em_model.n_profiles

                if n == 1:
                    strength = em_model.strength_1.value
                    fwhm_v = em_model.fwhm_v_1.value
                    v_off = em_model.v_off_1.value
                    name = em_model.name

                    m = GaussianModel.create(
                        em_model.wave, 
                        em_model.sigma_res, 
                        em_model.linetype,
                        strength=strength_scale * strength,
                        fwhm_v=fwhm_v,
                        v_off=v_off,
                        n_sigmas=em_model.n_sigmas,
                        name=name,
                    )
                    self._filter_gaussian(m)
                else:
                    for i in range(n):
                        strength = getattr(em_model, f"strength_{i+1}").value
                        fwhm_v = getattr(em_model, f"fwhm_v_{i+1}").value
                        v_off = getattr(em_model, f"v_off_{i+1}").value
                        name = f"{em_model.pure_name}#{i+1}"

                        m = GaussianModel.create(
                            em_model.wave, 
                            em_model.sigma_res, 
                            em_model.linetype,
                            strength=strength_scale * strength,
                            fwhm_v=fwhm_v, 
                            v_off=v_off,
                            n_sigmas=em_model.n_sigmas,
                            name=name,
                        )
                        self._filter_gaussian(m)
            else:
                self._filter_gaussian(em_model)

        if not self.selected_gaussians_:
            raise ValueError(f"No Gaussian models matched the pattern '{self.pattern}'")

        self.selected_waves_ = {m.wave for m in self.selected_gaussians_}
        self.selected_mean_wave_ = sum(self.selected_waves_) / len(self.selected_waves_)

        self.dv_ = self.info.units.getUnitlessVelocity(self.dv)
        lb = self._v_to_x(-self.dv_)
        ub = self._v_to_x(self.dv_)
        self.xlim = (lb, ub)
        self.mask = (lb <= self.x_) & (self.x_ <= ub)

        self.irrelevant_gaussians_.extend(filter(
            lambda m: m.wave < lb or ub < m.wave,
            self.other_gaussians_,
        ))
        for m in self.irrelevant_gaussians_:
            self.other_gaussians_.remove(m)

    def _prepare_data(self) -> None:
        self._select_submodels()

        if isinstance(self.color_selected, str):
            color_selected = lambda _: self.color_selected
        else:
            color_selected = self.color_selected

        if isinstance(self.linestyle_selected, str):
            linestyle_selected = lambda _: self.linestyle_selected
        else:
            linestyle_selected = self.linestyle_selected

        self.selected_data_.clear()
        for m in self.selected_gaussians_:
            field = GaussianField(
                model=m,
                x=self.x,
                valid_pixels=self.valid_pixels,
                info=self.info,
                y_pl=self.y_pl,
                color_=color_selected,
                linestyle_=linestyle_selected,
                bullet=self.annotation_bullet,
            )
            self.selected_data_[m.name] = field

        self.other_data_.clear()
        for m in self.other_gaussians_:
            m = GaussianField(
                model=m,
                x=self.x,
                valid_pixels=self.valid_pixels,
                info=self.info,
                y_pl=self.y_pl,
                color_=self.color_other,
                linestyle_=self.linestyle_other,
                bullet=self.annotation_bullet,
            )
            self.other_data_[m.model.name] = m

    def _prepare_combined_data(self) -> None:

        field = None
        if len(self.selected_gaussians_) == 1:
            field = next(iter(self.selected_data_.values()))
        elif len(self.selected_gaussians_) > 1:
            self.selected_data_['total'] = field = CombinedGaussianField(
                models=self.selected_gaussians_,
                x=self.x,
                valid_pixels=self.valid_pixels,
                info=self.info,
                y_pl=self.y_pl,
                wave=self.selected_mean_wave_,
                fwhm_strategy=self.fwhm_strategy,
                color=self.color_selected,
                linestyle=self.linestyle_selected,
                bullet=self.annotation_bullet,
            )

        attr_name = "ylim" if len(self) == 1 else "y0lim"
        if (field is not None) and getattr(self, attr_name) == (None, None):
            ymin = field.y_base
            ymax = ymin + field.peak
            dy = field.peak * get_ymargin()
            setattr(self, attr_name, (ymin - dy, ymax + dy))


    def _plot_other(self) -> None:
        self.other_lines_.clear()

        for name, data in filter(
            lambda item: item[1].color,
            self.other_data_.items(),
        ):
            self.other_lines_[name] = self[0].plot(
                data.x, self.y_pl + data.y,
                color=data.color,
                linestyle=data.linestyle,
                linewidth=self.linewidth_otherwise
            )[0]

    def _plot_selected(self) -> None:
        self.selected_lines_.clear()

        for name, data in filter(
            lambda item: item[1].color,
            self.selected_data_.items(),
        ):
            self.selected_lines_[name] = self[0].plot(
                data.x, self.y_pl + data.y,
                color=data.color,
                linestyle=data.linestyle,
                linewidth=self.linewidth_selected
            )[0]

    def _plot_selected_crosses(self) -> None:
        self.selected_crosses_.clear()
        if self.verbose <= 0:
            return

        for name, data in filter(
            lambda item: item[1].color,
            self.selected_data_.items(),
        ):
            self.selected_crosses_[name] = self[0].errorbar(
                *data.point, 
                xerr=data.xerr, 
                yerr=data.yerr,
                color=data.color,
                fmt='',
                elinewidth=self.linewidth_selected,
            )

    def _plot_combined(self) -> None:
        self.combined_line_ = None

        if 'total' not in self.selected_data_:
            return
        
        data = self.selected_data_['total']
        if not data.color:
            return

        self.combined_line_ = self[0].plot(
            self.x, self.y_pl + data.y,
            color=data.color,
            linestyle=data.linestyle,
            linewidth=self.linewidth_combined,
        )[0]

    def _plot_combined_cross(self) -> None:
        self.combined_cross_ = None
        if self.verbose <= 1 or 'total' not in self.selected_data_:
            return

        data = self.selected_data_['total']
        if not data.color:
            return

        self.combined_cross_ = self[0].errorbar(
            *data.point, 
            xerr=data.xerr, 
            yerr=data.yerr,
            color=data.color,
            fmt='',
            elinewidth=self.linewidth_otherwise,
        )

    def _plot_centres(self) -> None:
        self.centre_lines_.clear()

        if self.verbose <= 0:
            return
        
        for name, data in filter(
            lambda item: item[1].color,
            self.selected_data_.items(),
        ):
            self.centre_lines_[name] = self[0].axvline(
                data.mu, 
                color=data.color,
                linestyle='solid',
                linewidth=self.linewidth_otherwise,
            )

    def _plot_edges(self) -> None:
        self.edges_lines_.clear()

        if self.verbose <= 1:
            return
        
        for name, data in filter(
            lambda item: item[1].color,
            self.selected_data_.items(),
        ):
            linestyle = 'solid' \
                if (name == 'total') or ('total' not in self.selected_data_) \
                else 'dotted'

            self.edges_lines_[name] = (
                self[0].axvline(
                    data.mu - data.fwhm / 2, 
                    color=data.color,
                    linestyle=linestyle,
                    linewidth=self.linewidth_otherwise,
                ),
                self[0].axvline(
                    data.mu + data.fwhm / 2, 
                    color=data.color,
                    linestyle=linestyle,
                    linewidth=self.linewidth_otherwise,
                )
            )

    def _plot_peak_lines(self) -> None:
        self.peak_lines_.clear()

        if self.verbose <= 0:
            return
        
        y_lb, y_ub = self.ylim if len(self) == 1 else self.y0lim

        _y_lb, _y_ub = self[0].get_ylim()
        if y_lb is None:
            y_lb = _y_lb
        if y_ub is None:
            y_ub = _y_ub

        if len(self) == 1:
            self.ylim = (y_lb, y_ub)
        else:
            self.y0lim = (y_lb, y_ub)

        for name, data in filter(
            lambda item: item[1].color,
            self.other_data_.items(),
        ):
            self.peak_lines_[name] = self[0].plot(
                2 * [data.mu], 
                [y_lb, data.y_base + data.peak],
                color=data.color,
                linestyle='dashed',
                linewidth=self.linewidth_otherwise,
            )[0]

    def plot_emission_line_components(self) -> None:
        # Preparation
        self._prepare_data()
        self._prepare_combined_data()
        self._format_secondary_xaxis()
        
        self._plot_other()
        self._plot_selected()
        self._plot_selected_crosses()
        self._plot_combined()
        self._plot_combined_cross()

    def plot_emission_line_verticals(self) -> None:
        self._plot_centres()
        self._plot_edges()
        self._plot_peak_lines()

    def format_annotation(self) -> None:
        self.annotation_lines_.clear()
        self.annotation_ = None

        if self.verbose <= 0:
            return

        if self.annotation_title is not None:
            self.annotation_lines_.append(self.annotation_title)

        self.annotation_lines_.extend(
            item[1].pretty_label
            for item in sorted(
                self.selected_data_.items(),
                key=lambda item: -int(item[0] == 'total')
            )
        )
        if self.verbose >= 3:
            self.annotation_lines_.extend(
                data.label for data in self.other_data_.values()
            )

        self.annotation_ = self[0].annotate(
            '\n'.join(self.annotation_lines_),
            xy=self.annotation_xy,
            xycoords=self.annotation_xycoords,
            ha=self.annotation_ha,
            va=self.annotation_va,
            fontsize=self.annotation_fontsize,
        )
