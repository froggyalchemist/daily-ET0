# CMIP6

This folder contains scripts used to perform the analysis of projected thirstwaves (historical + SSP1-2.6, SSP2-4.5, SSP3-7.0 and SSP5-8.5) for 8 models (paper Figs. 3–4, S3–S9). Everything is computed on each model's native grid. Regridding only happens later, in the figure notebooks.

## Setup

[`cmip6_archive.py`](cmip6_archive.py) is a helper module that defines: 
- **Models** (`GCM_REGISTRY`): name, ensemble member and grid label. Experiments and required variables are also defined here.
- **Input layout:** raw CMIP6 files are found with the pattern `<root>/**/<model>/<exp>/**/<var>/**/<var>_*_<model>_<exp>_<member>*.nc`.
- **Output locations:** the `*_ARCHIVE` objects say where each derived product is written and read.

Run `python cmip6_archive.py` to check that every model × experiment × variable is present and covers 1850–2014 (historical) or 2015–2100 (SSPs).

## Pipeline

Run these in order:

| #   | Script                            | Output (per model and experiment)                                                         | What it does                                                                                                                                                                                                                                                      |
| --- | --------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | `calculate_ET0.py`                | `<model>_<exp>_daily_{ET0,ET0rad,ET0adv,VPD}_*.nc`                                        | Calculates daily FAO-56 ET0 and its radiative (`ET0rad`) and aerodynamic (`ET0adv`) terms. Runs in parallel with a Dask `LocalCluster`. Set the model/experiment list in `__main__`.                                                                              |
| 2   | `calculate_90th_percentiles.py`   | `<model>_historical_90th_percentiles.nc`                                                  | 90th-percentile ET0 threshold for each of 365 calendar days. Uses the historical run for 1981–2000, a centred 15-day window, and a `noleap` calendar .                                                                                                            |
| 3   | `thirstwave_detection.py`         | `<model>_<exp>_valid_event_days_*.nc`                                                     | Boolean mask of thirstwave days (≥ 3 consecutive days above the model's historical threshold). The rule is the same as in `ERA5/thirstwave_detection.py`.                                                                                                         |
| 4   | `calculate_thirstwave_metrics.py` | `<model>_<exp>_daily_rad_frac_*.nc`, `<model>_<exp>_thirstwave_metrics_growing_season.nc` | Daily radiative fraction ΔET0rad/ΔET0 (anomalies from the historical 1981–2000 mean for each calendar day; NaN where ΔET0 ≤ 0). Then yearly growing-season `event_count`, `intensity`, `mean_duration` and `rad_frac_tw`, using the same definitions as for ERA5. |

The steps after the metrics are done in [the figure notebooks](../figures).
