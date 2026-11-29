import json
import os
import sys
from dataclasses import asdict
from pathlib import Path

import h3
import matplotlib.pyplot as plt
from pyproj import Transformer

this_directory = Path(__file__).parent
data_directory = os.path.abspath(this_directory / "../../")
for path in [data_directory]:
    if path not in sys.path:
        sys.path.append(path)

from aggregate_land_coverage_by_h3_cell import h3_resolution, regions
from find_dominant_land_coverage_by_h3_cell import (
    H3CellDominantLandCoverage, load_dominant_land_coverage_data_for_region)
from map_class_number_and_name import SimplifiedAreaType

output_file_path = f"{this_directory}/{{region_name}}_filtered_dominant_land_coverage_h3_r{h3_resolution}.json"


# Value for threshold chosen to have resulting h3 cells match the actual land
# areas & islands the best.  Having a threshold of 0 would result in Scotland
# and Northern Ireland being joined together
THRESHOLD_DOMINANT_COVERAGE_TYPE_PERCENTAGE = 10705

def threshold_and_save_data():
    for region in regions:
        data = load_dominant_land_coverage_data_for_region(region.name)
        dominant_cells = [cell for cell in data.values() if cell.cumulative_percentage >= THRESHOLD_DOMINANT_COVERAGE_TYPE_PERCENTAGE]
        out = [asdict(h3_cell) for h3_cell in dominant_cells]
        with open(output_file_path.format(region_name=region.name), "w") as f:
            json.dump(out, f, indent=2)


def load_filtered_dominant_land_coverage_data_for_region(region_name: str):
    with open(output_file_path.format(region_name=region_name), "r") as f:
        data = json.load(f)
    return {
        cell_data["h3_cell_id"]: H3CellDominantLandCoverage(**cell_data)
        for cell_data in data
    }


def plot_data():
    # transformer = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)

    for region in regions:
        data = load_filtered_dominant_land_coverage_data_for_region(region.name)
        h3_cells = list(data.values())

        # Find median cumulative percentages
        cumulative_percentages = [h3_cell.cumulative_percentage for h3_cell in h3_cells]
        median_cumulative_percentage = sorted(cumulative_percentages)[len(cumulative_percentages) // 2]
        print(f"Region: {region.name}, Median cumulative percentage: {median_cumulative_percentage}")

        for h3_cell in h3_cells:
            boundary = h3.cell_to_boundary(h3_cell.h3_cell_id)

            # Convert boundary as [(lat, lon), ...] to x/y for plotting
            ys, xs = zip(*boundary)

            # This will transform the lat lon coordinates to the web mercator
            # projection.
            # xs, ys = transformer.transform(xs, ys)  # pass lon,lat sequences

            # Plot the boundary, coloring it based on h3_cell.dominant_land_coverage_type
            color = map_land_coverage_type_to_color[h3_cell.dominant_type]
            plt.fill(xs, ys, color=color)

    plt.title("Dominant Land Coverage by H3 Cell")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.axis("equal")
    plt.savefig(this_directory / "dominant_land_coverage_by_h3_cell.png", dpi=300, bbox_inches="tight")
    plt.show()


# Copied from energy-exlorer-v2/src/sim_3d/simple_sim/tile.ts
map_land_coverage_type_to_color: dict[SimplifiedAreaType, str] = {
    "woodland":     "#228B22",
    "arable":       "#DEB887",
    "grassland":    "#7CFC00",
    "wetland":      "#698b2e",
    "rock":         "#C9C9C9",
    "inland_water": "#399cff",
    "urban":        "#696969",
    "suburban":     "#D35555",
}


if __name__ == "__main__":
    threshold_and_save_data()
    plot_data()
