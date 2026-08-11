"""
plotting.py

Visualization functions for the Kepler transit detection pipeline.

Author: Michael Benedict
"""

import numpy as np
import matplotlib.pyplot as plt


def plot_folded(flat_lc, period, t0):
    """
    Plot a phase-folded light curve for a detected period.

    Parameters
    ----------
    flat_lc : lightkurve.LightCurve
        Preprocessed light curve.

    period : float
        Detected orbital period in days.

    t0 : float
        Reference transit time.
    """

    # Fold the light curve at the detected period
    folded = flat_lc.fold(
        period=period,
        epoch_time=t0
    )

    phase = folded.phase.value
    flux = folded.flux.value

    # Sort points by phase
    order = np.argsort(phase)

    phase = phase[order]
    flux = flux[order]

    # Bin folded data
    bins = np.linspace(-0.5, 0.5, 200)

    digitized = np.digitize(
        phase,
        bins
    )

    binned_phase = []
    binned_flux = []

    for i in range(1, len(bins)):

        mask = digitized == i

        if np.any(mask):

            binned_phase.append(
                np.mean(phase[mask])
            )

            binned_flux.append(
                np.mean(flux[mask])
            )

    # Create plot
    plt.figure(figsize=(8, 5))

    plt.scatter(
        phase,
        flux,
        s=2,
        alpha=0.2
    )

    plt.plot(
        binned_phase,
        binned_flux,
        linewidth=2
    )

    plt.xlabel("Phase")
    plt.ylabel("Normalized Flux")

    plt.title(
        f"Folded Light Curve "
        f"(Period = {period:.5f} days)"
    )

    plt.tight_layout()
    plt.show()