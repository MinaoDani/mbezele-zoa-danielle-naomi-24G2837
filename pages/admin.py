# pages/admin.py
import streamlit as st
import pandas as pd
from database import get_engine

def run():
    st.header("⚙️ Administration des interventions")
    engine = get_engine()
    df = pd.read_sql("SELECT * FROM panne", engine)
    st.subheader("Table des signalements")
    st.dataframe(df.tail(10), use_container_width=True)
    st.download_button("Exporter CSV", df.to_csv(index=False), "signalements.csv", "text/csv")
