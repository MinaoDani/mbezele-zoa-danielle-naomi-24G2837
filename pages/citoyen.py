# pages/citoyen.py
import streamlit as st
from database import get_session
from models import Panne
from validation import valider_donnees
from werkzeug.utils import secure_filename
import os, uuid, datetime, logging

def run():
    st.header("🏠 Formulaire de signalement citoyen")
    step = st.progress(0)

    form_data = {}
    step.progress(25)
    st.subheader("Étape 1 : Localisation")
    form_data["ville"] = st.text_input("Ville", placeholder="Ex: Yaoundé")
    form_data["quartier"] = st.text_input("Quartier")
    form_data["latitude"] = st.number_input("Latitude", value=0.0)
    form_data["longitude"] = st.number_input("Longitude", value=0.0)

    step.progress(50)
    st.subheader("Étape 2 : Détails panne")
    form_data["date_panne"] = st.date_input("Date de la panne")
    form_data["heure_panne"] = st.time_input("Heure de la panne")
    form_data["duree_heures"] = st.slider("Durée (heures)", 0.016, 168.0, 1.0, step=0.016)
    form_data["type_logement"] = st.radio("Type de logement", ["Résidentiel","Commercial","Industriel"])

    step.progress(75)
    st.subheader("Étape 3 : Impacts et confirmation")
    form_data["impacts"] = st.multiselect("Impacts", ["Études","Travail","Nourriture gâtée","Perte financière"])
    form_data["perte_fcfa"] = st.number_input("Perte estimée (FCFA)", 0, 10_000_000, 0)
    photo = st.file_uploader("Photo de l'incident", type=["jpg", "jpeg", "png"])

    if st.button("Soumettre le signalement"):
        result = valider_donnees(form_data)
        if not result["valide"]:
            for e in result["erreurs"]:
                st.error(e)
        else:
            try:
                session = get_session()
                filename = None
                if photo:
                    filename = f"static/uploads/{secure_filename(photo.name)}"
                    with open(filename, "wb") as f:
                        f.write(photo.read())
                panne = Panne(
                    ville=form_data["ville"], quartier=form_data["quartier"],
                    date_panne=form_data["date_panne"], heure_panne=form_data["heure_panne"],
                    duree_heures=form_data["duree_heures"], type_logement=form_data["type_logement"],
                    impacts=",".join(form_data["impacts"]), perte_fcfa=form_data["perte_fcfa"],
                    photo_path=filename, latitude=form_data["latitude"], longitude=form_data["longitude"]
                )
                session.add(panne)
                session.commit()
                ref = f"ENEO-{datetime.date.today():%Y%m%d}-{str(uuid.uuid4())[:4].upper()}"
                st.success(f"Signalement enregistré avec succès ✅\nRéférence : **{ref}**")
            except Exception as e:
                logging.error(f"Erreur enregistrement : {e}")
                st.error("Erreur lors de l'enregistrement des données.")
