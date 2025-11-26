import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium

# Load dataset
df = pd.read_csv("traffic_accidents_100.csv")

# Display first rows
print("Dataset Sample:")
print(df.head())

# Dataset info
print("\nDataset Information:")
print(df.info())

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())
plt.figure(figsize=(8,5))
sns.countplot(x='Weather_Condition', data=df)
plt.title("Accidents by Weather Condition")
plt.xticks(rotation=45)
plt.show()
plt.figure(figsize=(8,5))
sns.countplot(x='Time_of_Day', data=df, order=['Morning','Afternoon','Evening','Night'])
plt.title("Accidents by Time of Day")
plt.show()
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, linewidths=.5)
plt.title("Correlation Heatmap")
plt.show()
# Creating map centered around the mean accident location
map_accident = folium.Map(location=[df['Latitude'].mean(), df['Longitude'].mean()], zoom_start=12)

for _, row in df.iterrows():
    folium.CircleMarker(
        location=[row['Latitude'], row['Longitude']],
        radius=5,
        popup=row['Severity'],
        fill=True,
        color='red',
        fill_opacity=0.7
    ).add_to(map_accident)

map_accident.save("accident_hotspots.html")
print("Hotspot map saved as accident_hotspots.html")
