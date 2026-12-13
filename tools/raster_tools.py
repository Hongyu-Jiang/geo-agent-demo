import rasterio
from rasterstats import zonal_stats
import geopandas as gpd
import pandas as pd
import numpy as np
from rasterio.mask import mask

def get_ndvi_stats(geometry, tiff_path):
    """
    calculate NDVI statistics within a given geometry from a TIFF file, add green-ratio.
    """
    try:
        with rasterio.open(tiff_path) as src:
            try:
                # clip the raster with the polygon
                out_image, out_transform = mask(src, [geometry], crop=True)
            except ValueError:
                return None

            data = out_image[0]

            # data cleaning
            if src.nodata is not None:
                data = data[data != src.nodata]
            
            data = data[~np.isnan(data)]
            data = data[~np.isinf(data)]
            # filter data
            data = data[(data >= -1) & (data <= 1)]

            if data.size == 0:
                return None

            # Calculate Green Coverage Ratio
            # if NDVI > 0.2, consider it as green coverage
            green_pixels = data[data > 0.2]
            green_ratio = (green_pixels.size / data.size) * 100 # convert to percentage

            return {
                'mean': float(np.mean(data)),
                'max':  float(np.max(data)),
                'min':  float(np.min(data)),
                'std':  float(np.std(data)),   
                'green_ratio': float(green_ratio),
                'count': int(data.size)
            }

    except Exception as e:
        print(f"❌ read TIFF failed: {e}")
        return None

def get_building_height(buiding_geometry, cop_tiff_path):
    """
    Docstring for get_building_height
    
    :param buiding_geometry: Description
    :param cop_tiff_path: Description
    """
    stats = zonal_stats(
        buiding_geometry,
        cop_tiff_path,
        stats=["mean"],
    )

    return stats[0] if stats else 0