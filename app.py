"""Ukázkový informační systém „Školní knihovna“ – Flask + SQLite.

Spuštění:
    python init_db.py     (jen poprvé nebo po změně schema.sql / data.sql)
    python app.py         → otevřít http://127.0.0.1:5000
"""
import sqlite3
from pathlib import Path

from flask import Flask, abort, render_template

app = Flask(__name__)
DATABAZE = Path(__file__).parent / "databaze.db"


def get_db():
    """Otevře spojení s databází."""
    db = sqlite3.connect(DATABAZE)
    db.row_factory = sqlite3.Row            # sloupce jménem: radek["nazev"]
    db.execute("PRAGMA foreign_keys = ON")  # bez toho SQLite cizí klíče nehlídá
    return db

def vynech_none(hodnota:str|None):
    if hodnota is None:
        return ""
    return hodnota

def formatuj_datum(datum:str):
    rok, mesic, den = datum.split("-")
    return ".".join([den, mesic, rok])


# ---------- Seznam: READ všech záznamů ----------
@app.route("/")
def index():
    db = get_db()
    mista = db.execute(
        "SELECT id, nazev FROM mista ORDER BY id"
    ).fetchall()
    db.close()
    return render_template("index.html", mista=mista)


# ---------- Detail: READ jednoho záznamu podle id v URL ----------
@app.route("/misto/<int:misto_id>")
def misto(misto_id):
    db = get_db()
    misto = db.execute(
        "SELECT * FROM mista WHERE id = ?", (misto_id,)
    ).fetchone()

    if misto is None:
        db.close()
        abort(404)  # kniha s tímto id neexistuje

    # JOIN: místo čísla ctenar_id chceme zobrazit jméno čtenáře
    nalezy = db.execute(
        """
        SELECT nalezy.id, nalezy.nazev, datum, poznamka
        FROM nalezy JOIN mista ON
        nalezy.id_mista = mista.id
        WHERE mista.id = ?
        ORDER BY datum
        """,
        (misto_id,),
    ).fetchall()
    db.close()
    return render_template("misto.html", misto=misto, nalezy=nalezy, vynech_none=vynech_none)


## ---------- Seznam s JOINem přes tři tabulky ----------
#@app.route("/vypujcky")
#def vypujcky():
#    db = get_db()
#    radky = db.execute(
#        """
#        SELECT v.datum_vypujcky, k.id AS kniha_id, k.nazev, c.jmeno, c.trida
#        FROM vypujcky AS v
#        JOIN knihy   AS k ON k.id = v.kniha_id
#        JOIN ctenari AS c ON c.id = v.ctenar_id
#        ORDER BY v.datum_vypujcky DESC
#        """
#    ).fetchall()
#    db.close()
#    return render_template("vypujcky.html", vypujcky=radky)
#
#@app.route("/ctenari")
#def ctenari():
#    db = get_db()
#    ctenari = db.execute(
#        """
#        SELECT jmeno, trida FROM ctenari
#        """
#    ).fetchall()
#    db.close()
#    return render_template("ctenar.html", ctenari=ctenari)


if __name__ == "__main__":
    app.run(debug=True)
