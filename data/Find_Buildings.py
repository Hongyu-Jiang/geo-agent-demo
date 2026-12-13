import geopandas as gpd
import os
import warnings
warnings.filterwarnings("ignore")

input_pbf = r"data/OSM/clipped.osm.pbf"

output_dir = r"data/Processed GIS Data"
output_shp = os.path.join(output_dir, "Munich_Building.shp")

os.makedirs(output_dir, exist_ok=True)

print("Loading OSM data...")

try:
    gdf = gpd.read_file(input_pbf, layer="multipolygons")

    print(f" succussfully loaded, including {len(gdf)} elements.")

    print("Filtering building data...")
    buildings = gdf[gdf["building"].notnull()]

    print(f" Found {len(buildings)} building elements.")

    print(f"Saving building data to {output_shp} ...")
    buildings.to_file(output_shp, driver="ESRI Shapefile", encoding="utf-8")

    print(" Data cleaning and extraction completed successfully.")

except Exception as e:
    print(f" An error occurred: {e}")