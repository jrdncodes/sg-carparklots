import streamlit as st
from streamlit_folium import st_folium
import folium

st.set_page_config(page_title="SG Carpark Agent", layout="wide")
st.title("🚗 Smart Carpark Finder")

# 1. Location Data for "Flying"
locations = {
    "Singapore (Center)": [1.3521, 103.8198],
    "Orchard Road": [1.3048, 103.8318],
    "Marina Bay Sands": [1.2847, 103.8610],
    "Harbourfront": [1.2653, 103.8210]
}

# 2. Sidebar Search
st.sidebar.header("Navigation")
selected_loc = st.sidebar.selectbox("Jump to Area:", list(locations.keys()))
center_coords = locations[selected_loc]

# 3. Create the Map with the selected center
m = folium.Map(location=center_coords, zoom_start=15 if selected_loc != "Singapore (Center)" else 12)

# 4. Mock Data (Use this until your LTA key arrives)
carparks = [
    {"name": "Wisma Atria", "lat": 1.3037, "lon": 103.8347, "lots": 120},
    {"name": "ION Orchard", "lat": 1.3040, "lon": 103.8320, "lots": 15},
    {"name": "MBS North", "lat": 1.2840, "lon": 103.8590, "lots": 200},
    {"name": "VivoCity B1", "lat": 1.2642, "lon": 103.8223, "lots": 5}
]

# 5. Add Markers
for cp in carparks:
    color = "green" if cp['lots'] > 50 else "orange" if cp['lots'] > 10 else "red"
    folium.Marker(
        [cp['lat'], cp['lon']],
        popup=f"{cp['name']}: {cp['lots']} lots",
        icon=folium.Icon(color=color, icon='info-sign')
    ).add_to(m)

# 6. Render Map
st_folium(m, width="100%", height=500, key=selected_loc) # Key helps map refresh on fly