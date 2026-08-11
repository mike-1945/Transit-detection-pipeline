"""
detection.py

Detects periodic transit signals in Kepler light curves
using the Box Least Squares (BLS) algorithm.

Author: Michael Benedict
"""

import numpy as np
from astropy.timeseries import BoxLeastSquares


def detect_period(
    flat_lc,
    min_period=0.5,
    max_period=30,
    n_periods=4000,
    top_n=5
):
    """
    Search for periodic transit signals using BLS.
    """

    time = flat_lc.time.value
    flux = flat_lc.flux.value

    # Remove invalid data points
    mask = np.isfinite(time) & np.isfinite(flux)

    time = time[mask]
    flux = flux[mask]

    # Normalize flux for BLS
    flux = flux / np.median(flux)
    flux = flux - 1.0

    print("Running BLS search...")

    model = BoxLeastSquares(time, flux)

    # Generate trial periods
    periods = np.logspace(
        np.log10(min_period),
        np.log10(max_period),
        n_periods
    )

    # Transit duration grid
    durations = np.linspace(
        0.01,
        0.12,
        20
    )

    results = model.power(
        periods,
        durations,
        objective="snr"
    )

    # Sort candidates by BLS power
    sorted_indices = np.argsort(
        results.power
    )[::-1]

    candidates = []

    for i in sorted_indices[:top_n]:

        candidates.append({
            "period": results.period[i],
            "power": results.power[i],
            "depth": results.depth[i],
            "duration": results.duration[i],
            "t0": results.transit_time[i]
        })

    return results, candidates