# app.py
# Point d'entrée principal de l'application ENEOWatch
# -----------------------------------------------
# Auteurs : Équipe IA
# Date : 2026-04-29

import streamlit as st
import os
import logging
from database import init_db

# Configuration du logging
logging.basicConfig(
    filename="eneo_watch.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Initialisation de la base de données
init_db()

# Création du dossier d'uploads
os.makedirs("static/uploads", exist_ok=True)

# Configuration de la page principale Streamlit
st.set_page_config(
    page_title="ENEOWatch ⚡",
    page_icon="⚡",
    layout="wide"
)

# Bande tricolore Cameroun
st.markdown("""
    <div style='display:flex;height:8px;width:100%;'>
        <div style='flex:1;background-color:#007A3D;'></div>
        <div style='flex:1;background-color:#CE1126;'></div>
        <div style='flex:1;background-color:#FCD116;'></div>
    </div>
""", unsafe_allow_html=True)

# Logo et introduction
st.markdown("<h1 style='color:#007A3D;'>⚡ ENEOWatch — Suivi des coupures d’électricité au Cameroun</h1>", unsafe_allow_html=True)
st.markdown("**ENEOWatch** est une application citoyenne et analytique de suivi des pannes électriques développée avec 💚 **Streamlit** et **Python**.")

st.sidebar.title("🔍 Navigation")
page = st.sidebar.radio(
    "Aller à :",
    ("🏠 Signaler une panne", "📊 Tableau de bord", "🗺️ Carte & Équipe terrain", "⚙️ Administration")
)

if page == "🏠 Signaler une panne":
    from pages import citoyen
    citoyen.run()

elif page == "📊 Tableau de bord":
    from pages import dashboard
    dashboard.run()

elif page == "🗺️ Carte & Équipe terrain":
    from pages import terrain
    terrain.run()

elif page == "⚙️ Administration":
    from pages import admin
    admin.run()
