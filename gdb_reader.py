import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path

#relative paths
BASE_DIR = Path(__file__).resolve().parent
herd_area_data_path = (
    BASE_DIR
    / "Data"
    / "BLM Wild Horse and Burro Herd Area Polygons"
    / "data"
    / "v101"
    / "rangedata_blm_20170519.gdb"
)
output_geojson_path = BASE_DIR / "processed_herd_areas.geojson"

#Layer Name
layer_name = "BLM_National_HA_20170519"

#Load Data from Layer
df_herd_areas = gpd.read_file(herd_area_data_path, layer=layer_name)

#Check Available Columns
print("📊 Available Columns:", df_herd_areas.columns)

#Convert to Projected CRS for Accurate Centroids
df_herd_areas = df_herd_areas.to_crs(epsg=3857)

#Centroids for Clustering
df_herd_areas["Longitude"] = df_herd_areas.geometry.centroid.x
df_herd_areas["Latitude"] = df_herd_areas.geometry.centroid.y

#Convert Back to WGS84
df_herd_areas = df_herd_areas.to_crs(epsg=4326)

#Save Data
df_herd_areas.to_file(output_geojson_path, driver="GeoJSON")
print(f"✅ Preprocessed herd area data saved to {output_geojson_path}")

# Plot Herd Area Centroids
plt.figure(figsize=(10, 6))
plt.scatter(df_herd_areas["Longitude"], df_herd_areas["Latitude"], c="blue", marker="o", alpha=0.5)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Herd Area Centroids")
plt.show()