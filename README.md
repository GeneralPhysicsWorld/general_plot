# General Plot

Plotting library for scientific figures, built on Matplotlib. It standardizes styles, so every figure in a project shares fonts, ticks, line widths and colors.

- **Styles** - five presets (`publication`, `presentation`, `poster`, `minimal`, `default`) set in one call.
- **Panels** - multi-panel grids where each axis is found by index, by coordinates or by name.
- **Curves** - line, scatter, error bar, band and heatmap primitives, with optional thinning of long data.
- **Colors** - journal palettes, truncated colormaps, perceptual color adjustments, shared colorbars.
- **Fits** - linear, exponential, power, polynomial and arbitrary fits, plus scaling fits and statistics.
- **Labels** - physics symbols by name, with subscripts, superscripts, arguments and averages.
- **Run data** - HDF5 browsing, run catalogs and figure data files with the `data` extra.

## Installation

Python 3.9 or newer. Matplotlib, NumPy and SciPy install as dependencies.

### As a project dependency

Pin the release tag in the consuming project's `pyproject.toml`:

```toml
[project]
dependencies = [
    "general-plot[data] @ git+https://github.com/GeneralPhysicsWorld/general_plot@v0.5.0",
]
```

The same line works in `requirements.txt`:

```
general-plot[data] @ git+https://github.com/GeneralPhysicsWorld/general_plot@v0.5.0
```

Then install the project as usual. Imports need no path edits:

```python
from general_plot import Plotter, configure_style
```

The `@v0.5.0` suffix pins the tag, so a project changes the version only when it moves the pin. Drop `[data]` when the project does not read HDF5 runs.

### From a clone

For development of the library itself:

```bash
git clone https://github.com/GeneralPhysicsWorld/general_plot
cd general_plot
pip install -e ".[all]"
```

### As a git submodule

A submodule keeps the source inside the project. Install the checkout like any package. No import path edits are needed.

```bash
git submodule add https://github.com/GeneralPhysicsWorld/general_plot deps/general_plot
pip install -e "deps/general_plot[data]"
```

### Migrating from a submodule

Run in the project root to replace the checkout with the installed dependency:

```bash
git submodule deinit -f deps/general_plot
git rm -f deps/general_plot
rm -rf .git/modules/deps/general_plot
```

Then add the dependency line from [As a project dependency](#as-a-project-dependency) and install:

```bash
pip install -e .
```

`import general_plot` then works in every environment where the project is installed. The submodule checkout is gone, and no `sys.path` edit is needed.

### Extras

| Extra | Adds |
| --- | --- |
| `data` | h5py and pandas for HDF5, run catalogs and figure data |
| `extra` | scienceplots, sympy, pandas, seaborn, labellines |
| `dev` | pytest and ruff |
| `all` | all of the above |

## Quick start

```python
import numpy as np
from general_plot import Plotter, configure_style

D           = configure_style("publication")
fig, axes   = Plotter.get_subplots(1, 2, sizex=3.2, sizey=2.2, share_y=True)

t           = np.linspace(0, 10, 200)
Plotter.plot(axes[0], t, np.sin(t) * np.exp(-t / 6), label="damped")
Plotter.set(axes[0], xlabel=r"$t$", ylabel=r"$A$")
Plotter.set_legend(axes[0])

Plotter.plot(axes[1], t, np.cos(t) * np.exp(-t / 6))
Plotter.set(axes[1], xlabel=r"$t$")

Plotter.save_fig("figures", "quick-start", format=("png", "pdf"), fig=fig)
```

`configure_style` applies the rcParams and returns the figure sizes. Read them as attributes or as mapping entries (`D.width`, `D['font_size']`). `Plotter.set` is the short name of `Plotter.set_ax_params`. `save_fig` writes one file per entry in `format`. The task-by-task API index is in [AGENTS.md](AGENTS.md), and `Plotter.help()` prints it at runtime.

## Figure defaults

```python
D           = configure_style()
fig, axes   = Plotter.get_subplots()                     # D.width by D.height

D           = configure_style(font_size=10, column_pt=250, points_per_inch=72.27, width=5, height=2.5, legend_size=8)
```

The column is 246 points wide and the text 510 points, at 70 points per inch. A figure is one column wide and half as high. The font size is 9. Legend, panel-letter and inset sizes are smaller by 2.5, 1.5 and 2 points. The derived sizes (`one_column`, `two_column`) follow the current settings on every call. Explicit subplot sizes and rcParam overrides still apply. `default(...)` returns the same settings without touching the style.

Presets set the bundle of settings:

| Preset | Use for |
| --- | --- |
| `publication` | compact journal figures |
| `presentation` | larger text and strokes for talks |
| `poster` | scaled fonts and strokes for posters |
| `minimal` | stripped axes |
| `default` | reset to Matplotlib defaults |

## Colors and thinning

The curve primitives (`plot`, `scatter`, `semilogy`, `semilogx`, `loglog`, `errorbar`, `plot_fit`) use no fixed color by default, so Matplotlib advances its cycle (C0, C1, ...) across calls. Pass `color=` or `c=` to pin one.

Each of those primitives accepts `maxelems`. When it is an integer, the curve thins to at most that many evenly spaced samples, and array-valued error bars thin with it. Long trajectories stay readable and the vector output stays small.

`thin` subsamples several aligned arrays together, so they stay aligned:

```python
from general_plot import thin

xt, yt = thin(x, y, max_points=400)
ax.plot(xt, yt)
```

## Multi-panel figures

`Plotter.get_subplots` returns a figure and an `AxesList`. Address a panel by linear index, by `(row, col)`, or by the names in `named_panels`. `axes.disable(row, col)` turns a spare panel into a no-op.

```python
import numpy as np
import matplotlib.pyplot as plt
from general_plot import Plotter, configure_style

configure_style("publication")

fig, axes = Plotter.get_subplots(
    nrows=2,
    ncols=2,
    sizex=3.5,
    sizey=2.5,
    named_panels={"signal": (0, 0), "spectrum": (0, 1), "scaling": (1, 0)},
)

axes.disable(1, 1)

t = np.linspace(0, 10, 200)
Plotter.plot(axes["signal"], t, np.sin(2 * np.pi * 0.5 * t) * np.exp(-t / 4), color="C0")
Plotter.set(axes["signal"], xlabel="Time (s)", ylabel="Amplitude", title="Signal")

freqs = np.linspace(0.1, 5, 100)
Plotter.plot(axes["spectrum"], freqs, 1.0 / (1.0 + (freqs - 0.5) ** 2), color="C1")
Plotter.set(axes["spectrum"], xlabel="Frequency (Hz)", ylabel="Power", title="Spectrum")

x = np.logspace(1, 4, 30)
y = 50.0 * x ** -1.5
Plotter.set(axes["scaling"], xscale="log", yscale="log", xlabel=r"System size $N$", ylabel=r"Variance $\sigma^2$")
Plotter.scatter(axes["scaling"], x, y, color="C2", s=15)
Plotter.power_law_guide(axes["scaling"], x_range=(50, 2000), exponent=-1.5, anchor=(x[10], y[10]))

Plotter.save_fig("figures", "multi-panel", format=("png", "pdf"), fig=fig, log_ticks=True)
plt.close(fig)
```

With `log_ticks=True`, `save_fig` sets readable ticks on every log axis before it writes the file.

## Truncated colormaps

`cmap` returns a colormap restricted to the `[vmin, vmax]` segment of a base map. It is the continuous counterpart of `n_colors`. Two forms exist.

Without extra arguments the result is a plain Matplotlib `Colormap` that takes normalized `[0, 1]` values:

```python
from general_plot import cmap

trunc = cmap("inferno", vmin=0.35, vmax=0.85)
color = trunc(0.5)
```

With `data` or `norm` the result is a `ColormapResult` that takes data units and applies the normalization itself. `data` builds the norm from its range and carries the values for the colorbar:

```python
trunc = cmap("inferno", vmin=0.35, vmax=0.85, data=values)
color = trunc(0.5)                      # data units
Plotter.add_colorbar(fig, mappable=trunc.mappable)
```

Pass `norm=` for a chosen scale (`LogNorm`, `SymLogNorm`) or explicit limits. When both are given, `norm` wins and `data` fills the mappable. A degenerate range raises, since one color cannot encode a value range.

## Power-law guides

Scaling on log axes follows $y = A x^{\gamma}$. The guide line takes an optional anchor $(x_0, y_0)$, which fixes the prefactor $A = y_0 x_0^{-\gamma}$.

```python
Plotter.power_law_guide(ax, x_range=(10.0, 1000.0), exponent=-2.0, anchor=(10.0, 1.0))
```

## Curve fitting

`Fitter` fits standard models through `scipy.optimize.curve_fit`. Every fit returns a `FitterParams` with the optimal parameters (`popt`), the covariance matrix (`pcov`) and the fitted callable. The static methods return a `FitterParams` directly:

```python
import numpy as np
from general_plot import Fitter

x = np.linspace(0, 5, 50)
y = 2.5 * x + 1.0

fp_linear = Fitter.fitLinear(x, y)               # y = a*x + b
slope, intercept    = fp_linear.get_popt()
y_pred              = fp_linear(x)

fp_power            = Fitter.fitPower(x, 3.0 * x**2)        # y = a*x**b
a_pow, b_pow        = fp_power.get_popt()

fp_exp              = Fitter.fitExp(x, y, skipF=2, skipL=2) # y = a*exp(-b*x)
a_exp, b_exp        = fp_exp.get_popt()

def model(t, a, b):
    return a * np.exp(-b * t)

fp_any = Fitter.fitAny(x, y, model) # any curve_fit model
```

A `Fitter` object also holds one fit and evaluates it. The `fit_*` methods store the result, and `apply` evaluates it:

```python
fitter = Fitter(x, y)
fitter.fit_linear()
y_fit = fitter.apply(x)
```

Helpers for scaling fits and statistics sit next to `Fitter`:

- `fit_power_scaling` fits $y = A x^{\beta}$ in log-log, and `fit_inverse_power_scaling` the inverse power.
- `fit_ipr_scaling` fits inverse participation ratios against dimensions.
- `fit_histogram` fits a distribution to histogram bin contents.
- `aggregate` reduces samples to their arithmetic, geometric, median or harmonic mean.
- `next_power`, `prev_power`, `mod_euc`, `find_nearest_val` are numeric helpers.

## Tick formatters

Formatters keep decimal and exponent labels consistent and free of floating-point artifacts.

```python
from general_plot.formatters import CustomFormatter, MathTextSciFormatter, set_formatter

set_formatter(ax, formatter_type="sci", fmt="%1.2e", axis="y")
set_formatter(ax, formatter_type="custom", fmt="{x:.2f}", axis="x")
```

## Symbols

`tex` builds a physics label by name. `sub` and `sup` accept any value, so `tex("energy", sub=k)` works in a loop. `of` adds arguments, `avg` writes the expectation value $\langle x \rangle$, `mean` the sample mean $\overline{x}$, `per_site` divides by $N_s$, and `dollar` wraps the result in dollar signs. `ALIASES` maps short names such as `tex("D")`, and `SYMBOLS` and `MODELS` are plain dicts that a project extends.

```python
tex("energy_ritz", of=("n_unique", "angles"))
tex("energy", avg=True, per_site=True, dollar=True)
```

## Run data

Install `general-plot[data]` for HDF5 and run catalogs. `LazyHDF5` browses one file and loads datasets on demand:

```python
import numpy as np
from general_plot.data import LazyHDF5

arrays = LazyHDF5("run.h5", pattern="history/*")
print(arrays.describe())
energy = arrays["history/energy"]
part   = arrays.read("history/state", selection=np.s_[10:20, :], transform=np.abs)
```

`RunCatalog.scan(...)` discovers runs in several folders. Filter the metadata with `select(...)` or a pandas query, then call `entry.load()` only for the selected runs. Save extracted series with `write_figure_data(...)` and rendered figures with `Plotter.save_fig(...)`.

See [run data and HDF5](docs/run_data.md) for complete examples.

## Modules

| Module | Contents |
| --- | --- |
| `general_plot.defaults` | `default()`: figure defaults (width, height, cmap, floor, margin, dpi, formats) as `D['width']` or `D.width`, with per-call overrides |
| `general_plot.style` | `configure_style` presets, color and linestyle cycles, `get_rcparams_summary` |
| `general_plot.axes` | `AxesList` with 1D and 2D indexing, named panels, `IgnoredAxis` proxy |
| `general_plot.colors` | Journal palettes, colormap segment truncation via `cmap`, conversions, perceptual transforms |
| `general_plot.colorbars` | Colormap, norm and colorbar methods of `Plotter` |
| `general_plot.formatters` | Numeric tick formatters (`CustomFormatter`, `PercentFormatter`, `MathTextSciFormatter`) |
| `general_plot.fitting` | `Fitter`/`FitterParams` models and fits, scaling fits, `aggregate`, `thin` |
| `general_plot.plotter` | The `Plotter` interface and `GridBuilder` layouts |
| `general_plot.config` | Dataclasses for plot, figure and reciprocal space configuration |
| `general_plot.data_loader` | Result filtering with `filter_results` and `Between` |
| `general_plot.io` | Matrix printing and data serialization via `PlotterSave` |
| `general_plot.ticks` | Tick methods of `Plotter`, `log_ticks` for log axes |
| `general_plot.symbols` | `tex(...)` labels, `SYMBOLS`, `MODELS`, `ALIASES` |
| `general_plot.help` | Terminal reference through `Plotter.help()` |
| `general_plot.data` | `RunCatalog`, `LazyHDF5`, figure data and provenance (extra `data`) |

[AGENTS.md](AGENTS.md) lists the same API by task. Check it before writing a helper that already exists.

## Development

Tests use a headless Matplotlib backend. Run the suite and the style check:

```bash
pytest
ruff check .
```

## License

MIT, see [LICENSE](LICENSE).