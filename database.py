# database.py
# Gestion SQLite + SQLAlchemy

import os
import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Panne, InterventionAdmin
from datetime import date, time, datetime
import random

DB_PATH = "eneo_watch.db"

def get_engine():
    return create_engine(f"sqlite:///{DB_PATH}", echo=False)

def get_session():
    engine = get_engine()
    Session = sessionmaker(bind=engine)
    return Session()

def init_db():
    try:
        engine = get_engine()
        Base.metadata.create_all(engine)
        session = get_session()
        if session.query(Panne).count() == 0:
            populate_demo(session)
            logging.info("Base initialisée avec données de test.")
        session.close()
    except Exception as e:
        logging.error(f"Erreur init_db : {e}")

def populate_demo(session):
    villes = ["Yaoundé", "Douala", "Bafoussam", "Garoua", "Maroua"]
    types = ["Résidentiel", "Commercial", "Industriel"]
    for i in range(10):
        p = Panne(
            ville=random.choice(villes),
            quartier=f"Quartier {i+1}",
            date_panne=date(2026, 4, random.randint(1, 28)),
            heure_panne=time(random.randint(0,23), random.randint(0,59)),
            duree_heures=random.uniform(0.5,10),
            type_logement=random.choice(types),
            impacts="Travail,Nourriture gâtée",
            perte_fcfa=random.randint(5000,100000),
            latitude=3.8 + random.random(),
            longitude=11.4 + random.random()
        )
        session.add(p)
        session.commit()
