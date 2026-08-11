# Kepler Transit Detection Pipeline

A Python-based pipeline for detecting exoplanet transit signals in Kepler photometric data using the Box Least Squares (BLS) algorithm.

## Overview

This project implements a simplified end-to-end pipeline for processing Kepler light curves and identifying periodic transit signals.

The pipeline was developed as an undergraduate research project in astrophysics and is being expanded into a statistical study of transit-detection performance using Kepler Q1 observations.

## Pipeline

The analysis consists of the following stages:

1. Download Kepler Q1 light-curve data
2. Remove NaN values and invalid observations
3. Select PDCSAP flux
4. Normalize individual light curves
5. Stitch observations
6. Bin the light curve to reduce computational cost
7. Search for periodic transit signals using Box Least Squares
8. Rank the strongest transit candidates
9. Estimate planetary radius from transit depth
10. Fold the light curve at the detected period
11. Compare detected periods with known catalog values

## Methods

### Light-Curve Processing

Kepler photometric observations are retrieved using the `Lightkurve` package.

The preprocessing stage includes:

- NaN removal
- PDCSAP flux selection
- Normalization
- Stitching of observations
- Time binning

### Transit Detection

Periodic transit signals are identified using the **Box Least Squares (BLS)** algorithm implemented in `Astropy`.

The current search covers orbital periods between approximately 0.5 and 30 days and evaluates multiple transit durations.

### Planetary Radius Estimation

For an approximate stellar radius, the transit depth is used to estimate the planet-to-star radius ratio:

\[
\frac{R_p}{R_s} \approx \sqrt{\delta}
\]

where:

- \(R_p\) is the planetary radius
- \(R_s\) is the stellar radius
- \(\delta\) is the measured transit depth

The resulting planetary radius is expressed in Earth radii.

## Example Result

For the test target **KIC 11904151**, the pipeline recovered a transit period of approximately:

**0.83767 days**

compared with the known orbital period:

**0.8375 days**

The fractional period error was approximately:

**2.03 × 10⁻⁴**

The detection was classified as:

**Correct**

The pipeline also produced a folded light curve showing the detected periodic transit signal.

## Project Structure

```text
Kepler-Transit-Detection-Pipeline/
│
├── src/
│   ├── preprocessing.py
│   ├── detection.py
│   ├── analysis.py
│   └── plotting.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore