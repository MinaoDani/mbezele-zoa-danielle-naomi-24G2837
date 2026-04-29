# pages/terrain.py
import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from database import get_engine

def run():
    st.header("🗺️ Équipe terrain — Carte des pannes")
    df = pd.read_sql("SELECT * FROM panne", get_engine())
    m = folium.Map(location=[7.3, 12.3], zoom_start=6)
    for _, row in df.iterrows():
        couleur = "red"
        folium.Marker(
            location=[row["latitude"], row["longitude"]],
            popup=f"{row['ville']} — {row['quartier']} ({row['duree_heures']:.1f}h)",
            icon=folium.Icon(color=couleur)
        ).add_to(m)
    st_folium(m, width=900, height=500)
    st.info("Carte interactive des signalements actuels.")
