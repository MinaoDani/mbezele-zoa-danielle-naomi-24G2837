# validation.py
from datetime import date
import streamlit as st

def valider_donnees(form):
    erreurs, avertissements = [], []

    champs_oblig = ["ville","quartier","date_panne","heure_panne","duree_heures","type_logement"]
    for champ in champs_oblig:
        if not form.get(champ):
            erreurs.append(f"Le champ '{champ}' est obligatoire.")

    if form.get("duree_heures") and not (0.016 <= form["duree_heures"] <= 168):
        erreurs.append("La durée doit être comprise entre 1 minute et 168 heures.")
    if form.get("perte_fcfa") and not (0 <= form["perte_fcfa"] <= 10_000_000):
        erreurs.append("La perte (FCFA) doit être entre 0 et 10 000 000.")
    if form.get("latitude") and not (-90 <= form["latitude"] <= 90):
        erreurs.append("Latitude invalide.")
    if form.get("longitude") and not (-180 <= form["longitude"] <= 180):
        erreurs.append("Longitude invalide.")
    if form.get("date_panne") and form["date_panne"] > date.today():
        erreurs.append("La date de panne ne peut pas être future.")

    return {"valide": len(erreurs)==0, "erreurs":erreurs, "avertissements":avertissements}
