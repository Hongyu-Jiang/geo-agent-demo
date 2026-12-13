import rasterio
from pyproj import Transformer

tiff_path = 'data/Processed GIS Data/COP.tif'

def get_osmium_cmd(tiff_path):
    with rasterio.open(tiff_path) as src:
        left, bottom, right, top = src.bounds
        src_crs = src.crs

    transformer = Transformer.from_crs(src_crs, 'EPSG:4326', always_xy=True)
    lon_min, lat_min = transformer.transform(left, bottom)
    lon_max, lat_max = transformer.transform(right, top)

    bbox = f"{lon_min:.5f},{lat_min:.5f},{lon_max:.5f},{lat_max:.5f}"

    print("\n"+"="*50)
    print("To extract OSM data for the area covered by COP.tiff, use the following osmium command:")
    print("="*50)
    print(f"osmium extract -b {bbox} oberbayern-251115.osm.pbf -o clipped.osm.pbf --strategy=complete_ways")
if __name__ == "__main__":
    get_osmium_cmd(tiff_path)