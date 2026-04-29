# analyse.py
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st
from sqlalchemy import text
from database import get_engine

@st.cache_data(ttl=300)
def charger_donnees():
    engine = get_engine()
    chunks = pd.read_sql("SELECT * FROM panne", engine, chunksize=500)
    return pd.concat(chunks, ignore_index=True)

@st.cache_data(ttl=300)
def calculer_stats(df):
    stats = {}
    stats["total"] = len(df)
    stats["duree_moy"] = df["duree_heures"].mean()
    stats["duree_med"] = df["duree_heures"].median()
    stats["ville_max"] = df["ville"].mode()[0]
    stats["perte_moy"] = df["perte_fcfa"].mean()
    return stats

def graphique_pannes_par_ville(df):
    fig = px.bar(df.groupby("ville").size().reset_index(name="nb"),
                 x="ville", y="nb", color="ville",
                 color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_layout(title="Nombre de pannes par ville")
    return fig

def distribution_durees(df):
    fig = px.histogram(df, x="duree_heures", nbins=20, title="Distribution des durées")
    return fig

def repartition_logement(df):
    fig = px.pie(df, names="type_logement", title="Types de logements")
    return fig
