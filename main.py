import pandas as pd
import numpy as np
import geopandas
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN
from shapely.geometry import Point

# Synthetic data generation (replace with actual geospatial data loading)
np.random.seed(42)
num_points = 100
x = np.random.rand(num_points) * 10
y = np.random.rand(num_points) * 10
population_density = np.random.randint(100, 1000, num_points)
land_use_mix = np.random.rand(num_points)  # Higher values indicate more mixed use
growth_rate = np.random.rand(num_points) * 0.2 # Annual growth rate

# Create a GeoDataFrame
geometry = [Point(xy) for xy in zip(x, y)]
gdf = geopandas.GeoDataFrame(
    {"population_density": population_density,
     "land_use_mix": land_use_mix,
     "growth_rate": growth_rate,
     "geometry": geometry},
    geometry=geometry,
    crs="EPSG:4326" # Assign a coordinate reference system (WGS 84)
)

# Feature scaling (important for DBSCAN)
from sklearn.preprocessing import StandardScaler
features = ['population_density', 'land_use_mix', 'growth_rate']
scaler = StandardScaler()
gdf[features] = scaler.fit_transform(gdf[features])

# Anomaly detection using DBSCAN
dbscan = DBSCAN(eps=0.5, min_samples=5) # Adjust eps and min_samples as needed
clusters = dbscan.fit_predict(gdf[features])
gdf['cluster'] = clusters

# Identify outliers (anomalies)
outliers = gdf[gdf['cluster'] == -1]

# Visualization
fig, ax = plt.subplots(figsize=(10, 8))
gdf[gdf['cluster'] != -1].plot(ax=ax, color='blue', markersize=50, label='Normal')
outliers.plot(ax=ax, color='red', markersize=50, label='Outlier')
ax.set_title('Urban Sprawl Anomaly Detection')
ax.legend()
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

# Print some outlier information
print("Number of outliers:", len(outliers))
if not outliers.empty:
    print("Example outlier data:")
    print(outliers.head())
else:
    print("No outliers found with current parameters.")