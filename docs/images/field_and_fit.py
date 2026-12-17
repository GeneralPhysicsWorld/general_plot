"""Draw docs/images/field-and-fit.png of the README: a field with a truncated colormap, and a fit with its data."""

from pathlib import Path

import numpy as np

from general_plot import Fitter, Plotter, cmap, configure_style

configure_style("publication")
fig, axes = Plotter.get_subplots(1, 2, sizex=6.0, sizey=2.6, wspace=0.12)

# a field on a grid
x      = np.linspace(-3, 3, 200)
X, Y   = np.meshgrid(x, x)
field  = np.sin(2 * X) * np.cos(2 * Y) * np.exp(-(X**2 + Y**2) / 5)
colors = cmap("inferno", vmin=0.15, vmax=0.9, data=field)
axes[0].pcolormesh(X, Y, field, cmap=colors.mappable.cmap, norm=colors.mappable.norm, rasterized=True)
Plotter.set(axes[0], xlabel=r"$x$", ylabel=r"$y$", title="Field")
Plotter.add_colorbar(fig, ax=axes[0], mappable=colors.mappable)

# noisy data and the exponential fitted to it
rng    = np.random.default_rng(1)
t      = np.linspace(0, 5, 24)
data   = 2.0 * np.exp(-0.8 * t) + rng.normal(0, 0.05, t.size)
fit    = Fitter.fitExp(t, data)
fine   = np.linspace(0, 5, 200)
a, b   = fit.get_popt()
Plotter.errorbar(axes[1], t, data, yerr=0.05, fmt="o", color="C0", label="data")
Plotter.plot(axes[1], fine, fit(fine), color="C1", label=rf"${a:.2f}\,e^{{-{b:.2f}t}}$")
Plotter.set(axes[1], xlabel=r"$t$", ylabel=r"$A$", title="Fit")
Plotter.set_legend(axes[1])

Plotter.save_fig(str(Path(__file__).parent), "field-and-fit", format="png", fig=fig)
