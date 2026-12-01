# Figures

This folder contains the **Python notebooks (`.ipynb`) used to create the figures**, and the resulting figures in **PNG** (`png/`) and **PDF** (`pdf/`) format.

Notebooks are named after the figure they produce (e.g. `Figure2.ipynb`, `FigureS3.ipynb`). Notebooks ending in `_left`, `_right`, `_upper`, `_top` or `_bottom` create individual panels, and `*_merge_panels.ipynb` notebooks assemble them into the final figure. They read the derived data described in the [main README](../README.md) and use the helpers in [`plot_utils.py`](plot_utils.py).

Click a title below to expand the figure.


## Main figures

<details>
<summary><b>Figure 1 – Global climatology and long-term changes in thirstwave characteristics during the growing season</b></summary>

<br>

**A.** Example of thirstwave event detection based on daily ETos and the local 15-day moving-window 90th-percentile threshold during the 2010 growing season at 20.09°N, 30.09°E. Thirstwaves are identified as periods of at least three consecutive days exceeding the threshold (see Methods). **B.** Schematic illustration of thirstwave metrics, including event intensity and duration. Intensity is defined as the mean deviation of ETos to 90th-percentile threshold during thirstwave event days [mm·day⁻¹] and duration represents the mean event length [days·event⁻¹]. **C,E,G.** Climatological mean frequency, intensity, and duration of thirstwave events during the growing season. **D,F,H.** Trends in thirstwave frequency, intensity, and duration over the analysis period. Stippling indicates regions where trends are statistically significant at *p* < 0.05. Insets show the area-weighted distributions together with the spatial mean (μ) and standard deviation (σ). All calculations are based on ERA5.

<img src="png/Figure1_combined.png" alt="Figure 1" width="100%">

</details>

<details>
<summary><b>Figure 2 – Radiative contribution to thirstwaves and its variation across the global aridity gradient</b></summary>

<br>

**A.** Fractional contribution of the anomalous radiative component (ΔETos<sub>Rad</sub>) to reference evapotranspiration anomalies during thirstwave events (see Methods). The inset shows the global distribution of fractional contributions, with the mean (μ) and standard deviation (σ) indicated. **B.** Historical trend in the fractional radiative contribution [decade⁻¹]. Stippling indicates regions where the trend is statistically significant at *p* < 0.05. The inset shows the global distribution of trends. **C.** Global distribution of aridity-index percentiles, ranging from humid to arid conditions. **D.** Fractional radiative contribution (orange; left axis) and its historical trend (red; right axis) across aridity-index percentiles. Lines indicate the mean within each percentile bin and shading represents the interquartile range (Q1–Q3). All calculations are based on ERA5.

<img src="png/Figure2_combined.png" alt="Figure 2" width="100%">

</details>

<details>
<summary><b>Figure 3 – Future projections of thirstwave characteristics during the growing season</b></summary>

<br>

**A,C,E,G.** Global mean frequency, intensity, duration, and fractional contribution of the radiative component of thirstwave events from 1981 to 2100. Historical simulations are shown in gray, ERA5 in blue, and future projections under SSP1-2.6, SSP2-4.5, SSP3-7.0, and SSP5-8.5 in red shades. Lines represent the eight-model ensemble mean, and shading represents half of the inter-model standard deviation. **B,D,F,H.** End-of-century (2071–2100) changes in thirstwave frequency, intensity, duration, and fractional radiative contribution under SSP5-8.5 relative to the historical baseline (1981–2000). Changes in frequency, intensity, and duration are expressed as percentage changes, whereas changes in fractional radiative contribution are expressed as absolute differences. Insets show the area-weighted distributions together with the spatial mean (μ) and standard deviation (σ).

<img src="png/Figure3_combined.png" alt="Figure 3" width="100%">

</details>

<details>
<summary><b>Figure 4 – Projected changes in agricultural exposure to thirstwaves</b></summary>

<br>

**A–D.** End-of-century (2071–2100) changes in cropland exposure to thirstwaves under **A.** SSP1-2.6, **B.** SSP2-4.5, **C.** SSP3-7.0, and **D.** SSP5-8.5, relative to the historical baseline (1981–2000). Maps show the multi-model mean. Insets show the area-weighted distributions together with the spatial mean (μ) and standard deviation (σ). **E.** Changes in cropland exposure across 30 socioeconomic regions under the four SSPs. Regions are ordered by their mean cropland fraction during 1981–2000, from lowest to highest, with values shown in parentheses. The inset map identifies the socioeconomic regions (see Methods). Cropland exposure is defined as the product of cropland fraction and annual thirstwave frequency.

<img src="png/Figure4_combined.png" alt="Figure 4" width="100%">

</details>



## Supplementary figures

<details>
<summary><b>Figure S3 – Growing-season 90th-percentile threshold of reference evapotranspiration (ETos) from the historical simulations of the eight CMIP6 models</b></summary>

<br>

Thresholds were calculated separately for each model over 1981–2000 using a centered 15-day moving window.

<img src="png/FigureS3.png" alt="Figure S3" width="100%">

</details>

<details>
<summary><b>Figure S4 – Growing-season climatology of reference evapotranspiration (ETos) from the historical simulations of the eight CMIP6 models</b></summary>

<br>

Climatological means were calculated over 1981–2000.

<img src="png/FigureS4.png" alt="Figure S4" width="100%">

</details>

<details>
<summary><b>Figure S5 – Projected changes in thirstwave frequency under four SSPs</b></summary>

<br>

End-of-century (2071–2100) percentage changes relative to the historical baseline (1981–2000) under SSP1-2.6, SSP2-4.5, SSP3-7.0, and SSP5-8.5. Maps show the multi-model mean.

<img src="png/FigureS5.png" alt="Figure S5" width="100%">

</details>

<details>
<summary><b>Figure S6 – Projected changes in thirstwave intensity under four SSPs</b></summary>

<br>

End-of-century (2071–2100) percentage changes relative to the historical baseline (1981–2000) under SSP1-2.6, SSP2-4.5, SSP3-7.0, and SSP5-8.5. Maps show the multi-model mean.

<img src="png/FigureS6.png" alt="Figure S6" width="100%">

</details>

<details>
<summary><b>Figure S7 – Projected changes in thirstwave duration under four SSPs</b></summary>

<br>

End-of-century (2071–2100) percentage changes relative to the historical baseline (1981–2000) under SSP1-2.6, SSP2-4.5, SSP3-7.0, and SSP5-8.5. Maps show the multi-model mean.

<img src="png/FigureS7.png" alt="Figure S7" width="100%">

</details>

<details>
<summary><b>Figure S8 – Cropland area</b></summary>

<br>

Cropland area in 2071–2100 (% of grid cell area) for each SSP.

<img src="png/FigureS8.png" alt="Figure S8" width="100%">

</details>

<details>
<summary><b>Figure S9 – Definition of the 30 regions</b></summary>

<br>

Socioeconomic regions used in Figure 4E.

<img src="png/FigureS9.png" alt="Figure S9" width="100%">

</details>
