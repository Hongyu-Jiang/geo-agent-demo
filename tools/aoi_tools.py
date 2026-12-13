import geopandas as gpd

def load_and_prep_buildings(shp_path, reference_tiff_path):
    """
    read building shapefole, reproject to match the reference tiff CRS
    """
    # read building shapefile
    gdf = gpd.read_file(shp_path)

    # read reference tiff to get CRS
    import rasterio
    with rasterio.open(reference_tiff_path) as src:
        target_crs = src.crs

    # if the CRS does not match, reproject
    if gdf.crs != target_crs:
        print(f"Reprojecting building shapefile from {gdf.crs} to {target_crs}")
        gdf = gdf.to_crs(target_crs)

    return gdf

def get_building_by_id(gdf, building_id=None, index=0):
    """
    select certain building
    Logic: Prioritize matching by Building_ID; if the ID is not provided or cannot be found, then use the row number (index).
    """
    # 1. try to match Building_ID
    if building_id is not None and 'Building_ID' in gdf.columns:
        results = gdf[gdf['Building_ID'] == building_id]
        if not results.empty:
            return results.iloc[0]
            
    # 2. try to match osm_id
    if building_id is not None and 'osm_id' in gdf.columns:
        results = gdf[gdf['osm_id'] == building_id]
        if not results.empty:
            return results.iloc[0]

    # 3. final：use index
    if isinstance(building_id, int) and 0 <= building_id < len(gdf):
        return gdf.iloc[building_id]
        
    if 0 <= index < len(gdf):
        return gdf.iloc[index]
    else:
        print(f"⚠️ can`t find the ID， return the first building as default.")
        return gdf.iloc[0]