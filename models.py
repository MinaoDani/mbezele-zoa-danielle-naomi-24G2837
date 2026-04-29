# models.py
# Modèles SQLAlchemy : Panne et InterventionAdmin

from sqlalchemy import Column, Integer, String, Float, Date, Time, DateTime, ForeignKey, func
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Panne(Base):
    __tablename__ = "panne"

    id = Column(Integer, primary_key=True)
    ville = Column(String, nullable=False)
    quartier = Column(String, nullable=False)
    date_panne = Column(Date, nullable=False)
    heure_panne = Column(Time, nullable=False)
    duree_heures = Column(Float, nullable=False)
    type_logement = Column(String, nullable=False)
    impacts = Column(String, nullable=False)
    perte_fcfa = Column(Integer, default=0)
    numero_contrat = Column(String)
    photo_path = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    created_at = Column(DateTime, server_default=func.now())

    interventions = relationship("InterventionAdmin", back_populates="panne")

class InterventionAdmin(Base):
    __tablename__ = "intervention_admin"

    id = Column(Integer, primary_key=True)
    panne_id = Column(Integer, ForeignKey("panne.id"))
    statut = Column(String, default="Non pris en charge")
    heure_deploiement = Column(String)
    heure_resolution = Column(String)
    temps_reponse_minutes = Column(Float)
    temps_resolution_minutes = Column(Float)
    retour_client = Column(String)
    date_mise_a_jour = Column(String)

    panne = relationship("Panne", back_populates="interventions")
