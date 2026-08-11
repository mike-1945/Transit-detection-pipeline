"""
preprocessing.py

Downloads and preprocesses Kepler light curves
for transit detection.

Author: Michael Benedict
"""

from pathlib import Path

import lightkurve as lk


# Directory for downloaded Kepler data
DATA_DIR = Path("data")


def preprocess_lightcurve(target):

    print("Downloading light curve...")

    search = lk.search_lightcurve(
        target,
        mission="Kepler",
        cadence="long",
        quarter=1
    )

    lc_collection = search.download_all(
        download_dir=str(DATA_DIR)
    )

    if lc_collection is None:
        print("No light curve found.")
        return None

    # Normalize each light curve separately
    normalized_lcs = []

    for lc_single in lc_collection:

        lc_single = lc_single.remove_nans()
        lc_single = lc_single.select_flux("pdcsap_flux")
        lc_single = lc_single.normalize()

        normalized_lcs.append(lc_single)

    # Now stitch the normalized light curves
    lc = lk.LightCurveCollection(normalized_lcs).stitch()

# Flatten / detrend the light curve
    flat_lc = lc.flatten(
    window_length=401,
    polyorder=2
)

# Normalize after flattening
    flat_lc = flat_lc.normalize()

# Bin to reduce computation time
    flat_lc = flat_lc.bin(time_bin_size=0.03)

    print(
        "Number of data points after binning:",
        len(flat_lc.time)
    )

    return flat_lc