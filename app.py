import sqlite3
from flask import Flask, request

app = Flask(__name__)

# FAILLE 1 : mot de passe dans le code
API_KEY = "a8f5f167f44f4964e6c998dee827110c"


def get_db():
    db = sqlite3.connect("livres.db")
    db.execute("CREATE TABLE IF NOT EXISTS livres (titre TEXT)")
    return db


@app.get("/")
def accueil():
    return {"message": "Bienvenue dans la librairie de Hamza"}


@app.get("/livres")
def livres():
    titre = request.args.get("titre", "")
    # FAILLE 2 : injection SQL
    requete = f"SELECT * FROM livres WHERE titre LIKE '%{titre}%'"
    return {"livres": get_db().execute(requete).fetchall()}


if __name__ == "__main__":
    # FAILLE 3 : mode debug
    app.run(host="0.0.0.0", port=5000, debug=True)
