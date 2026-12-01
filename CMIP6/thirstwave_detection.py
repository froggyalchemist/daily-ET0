import numpy as np
import xarray as xr
import pandas as pd
import cmip6_archive as ca
from pathlib import Path

def preprocess_ET0(ds: xr.Dataset) -> xr.DataArray:
    """Loads daily ET0 for the specified model and experiment, converts to 365-day calendar and adds a 'dayofyear' coordinate."""   
    
    # Remove Feb. 29th
    ds = ds.convert_calendar('noleap', align_on='year')
    
    # Add 'dayofyear' coordinate (1 = Jan. 1st, ... , 365 = Dec. 31st)
    # Note that UKESM1-0-LL has a 360-day calendar, but 'dayofyear' still ranges between 1 and 365
    ds = ds.assign_coords(dayofyear=ds.time.dt.dayofyear)
    
    return ds.ET0
    

def calculate_valid_event_days(et0: xr.DataArray, p90: xr.Dataset) -> xr.Dataset:
    """Returns a Dataset where (time, lat, lon) = True if that day there was a thirstwave at that (lat, lon), False otherwise"""
    
    # Days where ETos is above the threshold
    above = et0.groupby(et0.dayofyear) > p90
    
    # Identify >=3 consecutive days
    consecutive_3 = above.rolling(time=3, center=False).sum() == 3
    valid_event_days = (
        consecutive_3
        | consecutive_3.shift(time=-1, fill_value=False)
        | consecutive_3.shift(time=-2, fill_value=False)
    )
    return valid_event_days

if __name__ == "__main__":

    # All 40 combinations of the 8 models and 5 experiments (historical is needed too,
    # because calculate_thirstwave_metrics.py also computes the historical metrics)
    models = ca.MODELS
    experiments = ca.EXPERIMENTS

    for model in models:
        for exp in experiments:
            try:
                print(f"[{model} / {exp}] Identifying thirstwaves...")
                
                # Load and preprocess ET0 data
                file = ca.ET0_ARCHIVE.path(model, exp)
                ds = xr.open_dataset(file)
                et0 = preprocess_ET0(ds)

                # Load ETos 90th percentile for this model
                file_p90 = ca.PERCENTILES_ARCHIVE.path(model, "historical") # One percentiles file per model based on historical data
                p90 = xr.open_dataset(file_p90)
                
                # Calculate valid event days and save to a file
                valid_event_days = calculate_valid_event_days(et0, p90)
                #outdir = Path("/work10/archive/CMIP6/CMIP-SSPs/thirstwave_detection/valid_event_days")
                outdir = Path("/work10/archive/CMIP6/CMIP-SSPs/tmp/valid_event_days2")
                years = valid_event_days.time.dt.year.values
                filename = outdir / f"{model}_{exp}_valid_event_days_{years[0]}-{years[-1]}.nc"
                print(f"[{model} / {exp}] Saving valid event days to {filename} ...")
                filename.parent.mkdir(parents=True, exist_ok=True)
                valid_event_days.to_netcdf(filename, engine='netcdf4')
                
            except Exception as e:
                print(f"[{model} / {exp}] ERROR {e}")

print("Done!")
