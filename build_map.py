import geopandas as gpd
import folium
from folium.features import GeoJsonTooltip

# --------------------------------------------------
# Load GeoData (from GitHub RAW or local)
# --------------------------------------------------
url = "https://raw.githubusercontent.com/USERNAME/REPO/main/data/ids_2023.geojson"
gdf = gpd.read_file(url)

# Optimize CRS & size
gdf = gdf.to_crs(epsg=4326)
gdf = gdf[["IDS 2023", "Posic_Nac", "geometry"]]  # drop unused fields

# --------------------------------------------------
# Base Map
# --------------------------------------------------
m = folium.Map(
    location=[gdf.geometry.centroid.y.mean(),
              gdf.geometry.centroid.x.mean()],
    zoom_start=6,
    tiles="CartoDB positron"
)

# --------------------------------------------------
# Choropleth Layer
# --------------------------------------------------
choropleth = folium.Choropleth(
    geo_data=gdf,
    data=gdf,
    columns=["Posic_Nac", "IDS 2023"],
    key_on="feature.properties.Posic_Nac",
    fill_color="YlOrRd",
    fill_opacity=0.8,
    line_opacity=0.3,
    legend_name="IDS 2023 Index",
    name="IDS 2023"
).add_to(m)

# --------------------------------------------------
# Tooltip Layer
# --------------------------------------------------
tooltip_layer = folium.GeoJson(
    gdf,
    name="Regions",
    tooltip=GeoJsonTooltip(
        fields=["Posic_Nac", "IDS 2023"],
        aliases=["Region:", "IDS 2023:"],
        localize=True
    ),
    style_function=lambda x: {
        "fillColor": "transparent",
        "color": "black",
        "weight": 0.2
    }
).add_to(m)

# --------------------------------------------------
# Layer Switcher
# --------------------------------------------------
folium.LayerControl(collapsed=False).add_to(m)

# --------------------------------------------------
# Save as HTML
# --------------------------------------------------
m.save("index.html")
