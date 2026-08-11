"""
main.py

Main entry point for the Kepler Transit Detection Pipeline.

Author: Michael Benedict
"""

from pathlib import Path
import pandas as pd

from src.preprocessing import preprocess_lightcurve
from src.detection import detect_period
from src.analysis import (
    calculate_planet_radius,
    classify_period_detection,
)
from src.plotting import plot_folded


# --------------------------------------------------
# RESULTS STORAGE
# --------------------------------------------------

RESULTS_PATH = Path("results") / "results_autosave.csv"

if RESULTS_PATH.exists():
    results_dataset = pd.read_csv(
        RESULTS_PATH
    ).to_dict("records")
else:
    results_dataset = []


# --------------------------------------------------
# MAIN PIPELINE
# --------------------------------------------------

def run_pipeline(
    target,
    true_period,
    stellar_radius_solar=1.0
):

    flat_lc = preprocess_lightcurve(target)

    if flat_lc is None:
        print("Pipeline stopped: no light curve available.")
        return None

    results, candidates = detect_period(flat_lc)

    if not candidates:
        print("No transit candidates were detected.")
        return None
    
    # --------------------------------------------------
    # TOP TRANSIT CANDIDATES
    # --------------------------------------------------

    print("\n=== Top Transit Candidates ===")

    for i, candidate in enumerate(candidates):

        print(f"Candidate {i + 1}")
        print(
            f"Period: "
            f"{candidate['period']:.6f} days"
        )
        print(
            f"Depth: "
            f"{candidate['depth']:.6e}"
        )
        print(
            f"Duration: "
            f"{candidate['duration']:.6f} days"
        )
        print(
            f"Power (SNR objective): "
            f"{candidate['power']:.6e}"
        )
        print("-----------------------------------")

    # --------------------------------------------------
    # STRONGEST CANDIDATE
    # --------------------------------------------------

    best_candidate = candidates[0]

    rp_rs, rp_earth = calculate_planet_radius(
        best_candidate["depth"],
        stellar_radius_solar
    )

    print("\n=== Strongest Candidate ===")
    print(
        f"Period: "
        f"{best_candidate['period']:.6f} days"
    )
    print(
        f"Estimated Planet Radius: "
        f"{rp_earth:.2f} Earth radii"
    )
    print("======================================\n")

    # --------------------------------------------------
    # DETECTION CLASSIFICATION
    # --------------------------------------------------

    detected_periods = [
        candidate["period"]
        for candidate in candidates
    ]

    classification, matched_p, error = (
        classify_period_detection(
            detected_periods,
            true_period
        )
    )

    print("\n=== Detection Classification ===")
    print(f"Status: {classification}")

    if error is not None:
        print(
            f"Matched Period: "
            f"{matched_p:.6f}"
        )
        print(
            f"Fractional Error: "
            f"{error:.6e}"
        )

    print("================================\n")

    # --------------------------------------------------
    # PLOT
    # --------------------------------------------------

    plot_folded(
        flat_lc,
        best_candidate["period"],
        best_candidate["t0"]
    )
    # --------------------------------------------------
    # STORE RESULTS
    # --------------------------------------------------

    results_dataset.append({
        "target": target,
        "true_period": true_period,
        "detected_period": best_candidate["period"],
        "status": classification,
        "depth": best_candidate["depth"],
        "power": best_candidate["power"],
        "duration": best_candidate["duration"],
    })

    pd.DataFrame(results_dataset).to_csv(
        RESULTS_PATH,
        index=False
    )

    return candidates


# --------------------------------------------------
# DISPLAY STORED RESULTS
# --------------------------------------------------

def show_results():

    return pd.DataFrame(results_dataset)


# --------------------------------------------------
# PROGRAM ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    run_pipeline(
        "KIC 11904151",
        true_period=0.8375
    )