"""
Plotting functions for the DARE Deluxe Data Challenge.

This module contains helper functions for visualising model performance and
prediction results. Utilities are provided for generating diagnostic plots that
compare observed and modelled values and display summary performance metrics.
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

###############################################################################
###############################################################################


def plot_model_fit(x, y_obs, y_mod, mod_metrics=None, **kwargs):
    """
    Plot model-fit diagnostics.

    This function produces a two-panel figure comparing observed and modelled
    values. The first panel displays a scatter plot with a 1:1 reference line,
    while the second panel shows the observed and modelled time series.

    If model performance metrics are supplied, summary statistics are displayed
    on the scatter plot. Plot titles may be customised via the "title" keyword
    argument.
    """

    # Sort values for plotting by x axis.
    sns.set_theme(font_scale=1.2)
    sns.set_style("whitegrid")

    # Plot.
    _, axes = plt.subplots(
        nrows=1, ncols=2, figsize=(14, 5), gridspec_kw={"width_ratios": [2, 3]}
    )
    ax = axes[0]
    ax.scatter(y_obs, y_mod, s=10)

    # Get limits.
    lims = [np.minimum(y_obs.min(), y_mod.min()), np.maximum(y_obs.max(), y_mod.max())]

    # Plot a 1:1 line.
    ax.plot(lims, lims, "--", color="xkcd:bright red", lw=4)

    # Add text with model performance.
    if mod_metrics is not None:
        ax.text(
            0.95,
            0.05,
            (
                f"R2 = {mod_metrics['r2']:.2f}\n"
                f"RMSE = {mod_metrics['rmse']:.2f}\n"
                f"BSS = {mod_metrics['bss']:.2f}"
            ),
            horizontalalignment="right",
            verticalalignment="bottom",
            bbox={"edgecolor": "black", "facecolor": "white"},
            transform=ax.transAxes,
        )

    # Set axis limits to be the same.
    ax.set_xlim(lims)
    ax.set_ylim(lims)

    ax.set_xlabel("Observed", labelpad=10)
    ax.set_ylabel("Modelled", labelpad=10)
    ax.set_title(kwargs.get("title", "Model fit"), pad=15)

    # Plot the timeseries.
    ax = axes[1]
    ax.plot(x, y_obs, label="Observed", color="xkcd:blue")
    ax.plot(x, y_mod, label="Modelled", color="xkcd:orange")
    ax.set_xlabel("Date", labelpad=10)
    ax.set_ylabel("Value", labelpad=10)

    # Format the times on the x axis.
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))

    # Rotate the x axis labels.
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
    ax.set_title(f"Time series - {kwargs.get('title', 'Model fit').lower()}", pad=15)
    plt.legend()

    plt.show()


###############################################################################
###############################################################################
