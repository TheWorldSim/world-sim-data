
# UK Land Coverage

## Purpose

This code creates a coarser resolution DGG of the land coverage in the UK's
EEZ (Exclusive Economic Zone) from the UK Centre for Ecology & Hydrology (CEH)
Land Cover Map 2024.


## Data in ceh_1km_data

Downloaded from [CEH Land Cover Map 2024 (1km summary rasters, GB and N. Ireland)](https://catalogue.ceh.ac.uk/documents/0ac15fd6-6f3a-4f28-8ed7-34461ca62a6e) -> https://data-package.ceh.ac.uk/data/0ac15fd6-6f3a-4f28-8ed7-34461ca62a6e.zip (requires login).

## Dev

Install dependencies and activate the virtual environment given instructions in [README.md](../../../README.md#Dev).


## Known limitations

The [CEH data classifies solar panel farms as urban and suburban](https://ajamesphillips.com/blog/built-area-solar-power-density#possible-reasons-for-the-difference).  Using a
different classification, perhaps of TESSERA or COPERNICUS data would be
preferable.

## Processing data

Run `uv run aggregate_land_coverage_by_h3_cell.py` to generate the [gb_aggregated_land_coverage_h3_r5.json](gb_aggregated_land_coverage_h3_r5.json) and [ni_aggregated_land_coverage_h3_r5.json](ni_aggregated_land_coverage_h3_r5.json) files.

Run `uv run find_dominant_land_coverage_by_h3_cell.py` to generate the [gb_dominant_land_coverage_h3_r5.json](gb_dominant_land_coverage_h3_r5.json) and [ni_dominant_land_coverage_h3_r5.json](ni_dominant_land_coverage_h3_r5.json) files.

Run `uv run filter_and_plot_dominant_land_coverage_h3_cells.py` filters cells to those above a threshold and generates a plot of the dominant land coverage json files which currently looks like:

[![Dominant Land Coverage by H3 Cell](dominant_land_coverage_by_h3_cell.png)](dominant_land_coverage_by_h3_cell.png)
