"""
analysis.py

Analysis functions for evaluating exoplanet transit detections.

Includes:
- Signal-to-noise ratio estimation
- Planet radius estimation
- Transit period classification

Author: Michael Benedict
"""

import numpy as np


# --------------------------------------------------
# SIGNAL-TO-NOISE RATIO
# --------------------------------------------------

def calculate_snr(flat_lc, depth):
    """
    Estimate the signal-to-noise ratio of a detected transit.

    Parameters
    ----------
    flat_lc : lightkurve.LightCurve
        Preprocessed light curve.

    depth : float
        Estimated transit depth.

    Returns
    -------
    float
        Estimated signal-to-noise ratio.
    """

    flux = flat_lc.flux.value
    noise = np.std(flux)

    snr = depth / noise

    return snr


# --------------------------------------------------
# PLANET RADIUS
# --------------------------------------------------

def calculate_planet_radius(depth, stellar_radius_solar=1.0):
    """
    Estimate planet radius from transit depth.

    Parameters
    ----------
    depth : float
        Transit depth.

    stellar_radius_solar : float
        Stellar radius in units of solar radii.

    Returns
    -------
    tuple
        Planet-to-star radius ratio and planet radius
        in Earth radii.
    """

    # Transit depth ≈ (Rp/Rs)^2
    # Therefore Rp/Rs = sqrt(depth)
    rp_rs = np.sqrt(depth)

    # Solar and Earth radii in metres
    R_SUN = 6.957e8
    R_EARTH = 6.371e6

    stellar_radius_m = (
        stellar_radius_solar * R_SUN
    )

    rp_meters = rp_rs * stellar_radius_m
    rp_earth = rp_meters / R_EARTH

    return rp_rs, rp_earth


# --------------------------------------------------
# DETECTION CLASSIFICATION
# --------------------------------------------------

def classify_period_detection(
    detected_periods,
    true_period,
    tolerance=0.01
):
    """
    Classify a detected orbital period.

    A detection is classified as:
    - Correct: direct match to the known period
    - Harmonic: match to a simple harmonic/subharmonic
    - Missed: no acceptable match

    Parameters
    ----------
    detected_periods : list
        Periods identified by the BLS search.

    true_period : float
        Published orbital period in days.

    tolerance : float
        Maximum allowed fractional error.

    Returns
    -------
    tuple
        Classification status, matched period,
        and fractional error.
    """

    # Check for a direct period match
    for detected_period in detected_periods:

        frac_error = (
            abs(detected_period - true_period)
            / true_period
        )

        if frac_error <= tolerance:
            return (
                "Correct",
                detected_period,
                frac_error
            )

    # Check for common harmonics and subharmonics
    harmonic_factors = [
        0.5,
        2.0,
        1 / 3,
        3.0
    ]

    for factor in harmonic_factors:

        harmonic_period = true_period * factor

        for detected_period in detected_periods:

            frac_error = (
                abs(detected_period - harmonic_period)
                / harmonic_period
            )

            if frac_error <= tolerance:
                return (
                    "Harmonic",
                    detected_period,
                    frac_error
                )

    return "Missed", None, None