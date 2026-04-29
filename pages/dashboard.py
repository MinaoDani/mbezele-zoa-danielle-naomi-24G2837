# pages/dashboard.py
import streamlit as st
import pandas as pd
from analyse import charger_donnees, calculer_stats, graphique_pannes_par_ville, distribution_durees, repartition_logement

def run():
    st.header("📊 Tableau de bord analytique")
    df = charger_donnees()
    stats = calculer_stats(df)

    c1,c2,c3 = st.columns(3)
    c1.metric("Signalements", stats["total"])
    c2.metric("Durée moyenne", f"{stats['duree_moy']:.2f}h")
    c3.metric("Ville la plus touchée", stats["ville_max"])

    st.plotly_chart(graphique_pannes_par_ville(df))
    st.plotly_chart(distribution_durees(df))
    st.plotly_chart(repartition_logement(df))
    st.subheader("🔟 Derniers signalements")
    st.dataframe(df.sort_values("id", ascending=False).head(10))
