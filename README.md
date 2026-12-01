# daily-ET0: Thirstwaves

Code accompanying:

> Hsu, H., Velasco-Barriuso, M., Hsiao, Y.-C., Yeh, P.-H., Omar, S. M., Lin, Z.-R., Wu, H., Tsao, C.-H., Park, M., & Shih, C.-H. (2026). *Warming Amplifies Thirstwaves with Increasing Radiative Contributions.*
<!-- TODO: add journal, volume and DOI once published -->

*Thirstwaves* are periods of at least three consecutive days of extreme atmospheric water demand. We detect them globally in ERA5 (1981–2023) and in eight CMIP6 models (historical + four SSPs, to 2100). We split each event into radiative and aerodynamic contributions and estimate how much cropland is exposed to them.

## Method in brief

![Figure 1, upper panels](figures/png/Figure1_upper.png)

1. **Daily reference evapotranspiration (ETos):** FAO-56 Penman–Monteith, with soil heat flux G = 0:

   $$\mathrm{ETos} = \underbrace{\frac{0.408\,\Delta R_n}{\Delta + \gamma(1+0.34U_2)}}_{\mathrm{ETos_{Rad}}} + \underbrace{\frac{\gamma \frac{900}{T+273} U_2 (e_s-e_a)}{\Delta + \gamma(1+0.34U_2)}}_{\mathrm{ETos_{Aer}}}$$

2. **Threshold:** the 90th percentile of ETos for each calendar day, computed per grid cell over 1981–2000 using a centred 15-day window. February 29 is removed first.
3. **Detection:** a thirstwave is ≥ 3 consecutive days with ETos above that threshold. For CMIP6, each model uses the threshold from its own historical run, and that threshold stays fixed for the SSPs.
4. **Metrics:** computed per year, counting only growing-season days. The growing season is Apr–Oct in the Northern Hemisphere and Oct–Apr in the Southern Hemisphere.
   - **Frequency:** number of events.
   - **Intensity:** mean ETos minus threshold over event days.
   - **Duration:** mean event length.
   - **Radiative fraction:** event mean of ΔETos<sub>Rad</sub>/ΔETos, where Δ is the anomaly from the 1981–2000 daily climatology.
5. **Cropland exposure (CMIP6 only):** LUH2 cropland fraction × thirstwave frequency. The difference is taken as 2071–2100 minus 1981–2000.

The paper's Methods and Supplementary Text S1 give the full details.

## Contents

| Folder                 | Contents                                                                                             |
| ---------------------- | ---------------------------------------------------------------------------------------------------- |
| [`ERA5/`](ERA5/)       | Daily ETos from ERA5, thirstwave detection, metrics, trends, aridity index                           |
| [`CMIP6/`](CMIP6/)     | Daily ET0 from CMIP6, thresholds, metrics, plus shared helpers (`cmip6_archive.py`, `plot_utils.py`) |
| [`figures/`](figures/) | Notebooks that produce every figure, and the figures as PNG/PDF                                      |

Each folder has its own README that lists the scripts and the order they should be run in.

## Input data

Most input data is public, they are not included in this repository.

| Dataset                                                                                                                         | Used for                       | Source                                               |
| ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | ---------------------------------------------------- |
| ERA5 (daily, land points): `2t`, `2d`, `sp`, `10u`, `10v`, `msnswrf`, `msnlwrf`, `mtpr`                                         | Historical ETos, aridity index | [Copernicus CDS](https://cds.climate.copernicus.eu/) |
| CMIP6 daily `tas`, `ps`, `hurs`, `sfcWind`, `rsds`, `rsus`, `rlds`, `rlus` (historical, SSP1-2.6, SSP2-4.5, SSP3-7.0, SSP5-8.5) | Projections                    | [ESGF](https://esgf-node.llnl.gov/search/cmip6/)     |
| LUH2 v2h (historical) and v2f (SSP) land-use states                                                                             | Cropland fraction              | [LUH2 portal](https://luh.umd.edu/data.shtml)        |
| SSP 30-region socioeconomic mask                                                                                                | Regional aggregation (Fig. 4E) | [SSP database](https://tntcat.iiasa.ac.at/SspDb/dsd) |

CMIP6 models (one member each, `r1i1p1f1`, except UKESM1-0-LL which uses `r1i1p1f2`): IPSL-CM6A-LR, MIROC6, MRI-ESM2-0, NorESM2-LM, NorESM2-MM, MPI-ESM1-2-HR, MPI-ESM1-2-LR, UKESM1-0-LL.

>[!NOTE] We use the same 30-region socioeconomic mask as [Chen et al. 2023](https://doi.org/10.1038/s41467-025-58544-5). A special thanks to the authors for sharing the gridded regional mask and shapefiles with us.

## Reproducing the analysis

1. **Environment.** To recreate the Python environment:

```bash
conda env create -f environment.yaml
conda activate work
```

2. **Paths.** The scripts use absolute paths from our servers (e.g. `/work7/...` and `/work10/...`). Change them to your own locations before running:
   - ERA5 scripts: the paths at the top of each script or notebook.
   - CMIP6 scripts: the archive definitions in `CMIP6/cmip6_archive.py`, and the `__main__` block of each script.
3. **Run order.** Run `ERA5/` or `CMIP6/` (they are independent of each other), then `figures/`. Follow the order given in each folder's README.

The full pipeline is computationally expensive: ERA5 is processed at 0.25° over land for 43 years, and CMIP6 is 8 models × 5 experiments of daily data. Expect to need an HPC node or a large workstation.

## License

Code is licensed under Apache 2.0, and data and notebooks under CC BY 4.0. See [LICENSE.md](LICENSE.md).
