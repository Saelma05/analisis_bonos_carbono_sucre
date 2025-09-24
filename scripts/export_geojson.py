# scripts/export_geojson.py
import geopandas as gpd
from pathlib import Path

src = Path("data/boundaries/sucre_municipios.shp")
out = Path("data/boundaries/sucre_municipios.geojson")

gdf = gpd.read_file(src)
gdf.to_file(out, driver="GeoJSON")
print("✅ GeoJSON creado en:", out)
print("Número de municipios:", len(gdf))
