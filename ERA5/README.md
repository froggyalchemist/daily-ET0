# ERA5

This folder contains scripts used to perform the analysis of historical thirstwaves, 1981–2023 (paper Figs. 1–2). Before running, set the input and output paths at the top of each file.

## Step 1: Daily ETos (`daily_ETos_calculation/`)

FAO-56 Penman–Monteith is split into three terms, so that the radiative and aerodynamic parts can be reused later:

$$\mathrm{ETos} = \frac{A + B}{C}, \quad \mathrm{ETos_{Rad}} = \frac{A}{C}, \quad \mathrm{ETos_{Aer}} = \frac{B}{C}$$

| Script                    | Computes                                                                                                            | Output (one `.npy` per month, shape `time × lgrid`) |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| `calculate_et_A_term.py`  | A = 0.408 Δ R<sub>n</sub>, with R<sub>n</sub> = `msnswrf` + `msnlwrf`                                               | `A_term/A_YYYYMM.npy`                               |
| `calculate_et_B_term.py`  | B = γ · 900/(T+273) · U<sub>2</sub> · (e<sub>s</sub> − e<sub>a</sub>), with e<sub>a</sub> taken from dew point `2d` | `B_term/B_YYYYMM.npy`                               |
| `calculate_et_C_term.py`  | C = Δ + γ(1 + 0.34 U<sub>2</sub>)                                                                                   | `C_term/C_YYYYMM.npy`                               |
| `calculate_final_ETos.py` | ETos = (A + B)/C [mm day⁻¹]                                                                                         | `ETos/ETos_YYYYMM.npy`                              |

Run A, B and C first, in any order. Then run `calculate_final_ETos.py` from the directory that contains `A_term/`, `B_term/` and `C_term/`.

## Step 2: Detection and metrics

Run these in order. Each step reads the output of the one before it.

| #   | File                                     | Output                                       | What it does                                                                                                                                                           |
| --- | ---------------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | `tx01_90.py`                             | `tx01_90_c.nc`                               | 90th-percentile ETos threshold for each of 365 calendar days. Uses 1981–2000, with Feb 29 removed and a centred 15-day window.                                         |
| 2   | `thirstwave_detection.py`                | `valid_event_days_1981_2023_new.nc`          | Boolean mask (`time × lgrid`) that is True on days belonging to a run of ≥ 3 consecutive days above the threshold.                                                     |
| 3   | `Analysis_TW_growing_season.ipynb`       | `thirstwave_metrics_growing_season.nc`       | Yearly growing-season metrics for each grid cell: `event_count`, `intensity`, `mean_duration` and `rad_frac_tw`, plus some other helper counts. See the details below. |
| 4   | `Analysis_TW_trend_growing_season.ipynb` | `thirstwave_trend_growing_season.nc`         | Linear trend and p-value of each metric for 1981–2023.                                                                                                                 |
| –   | `Aridityindex.ipynb`                     | `ERA5_aridity_index_percentile_1981_2000.nc` | Aridity index R<sub>n</sub>/(L<sub>v</sub>·P) from the 1981–2000 means of net radiation and `mtpr`. Independent of steps 1–4.                                          |

**Thirstwave metrics details**
- **Growing season:** The growing season is Apr–Oct in the Northern Hemisphere and Oct–Apr in the Southern Hemisphere. Only thirstwave days inside the growing season count.
- **Events:** an event is a run of consecutive thirstwave days. Events are counted separately in each calendar year.
- **Intensity:** for each event, the mean of (ETos − threshold) over its days. These event means are then averaged over the year.
- **Radiative fraction:** the daily fraction is ΔETos<sub>Rad</sub>/ΔETos. Anomalies are taken from the 1981–2000 mean for each calendar day. Days with ΔETos ≤ 0 are set to NaN. The fraction is averaged over each event's days, then over the year's events.

The figure notebooks in [`../figures`](../figures) read these outputs.
