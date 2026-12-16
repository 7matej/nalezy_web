"""Ukázkový informační systém „Evidence nálezů“ – Flask + SQLite.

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

def if_none(hodnota:str|None, default=""):
    if hodnota is None:
        return default
    return hodnota

def datum(datum:str|None):
    if datum is None:
        return ""
    rok, mesic, den = datum.split("-")
    return ".".join([den, mesic, rok])


# ---------- Seznam: READ všech záznamů ----------
@app.route("/")
def index():
    db = get_db()
    mista = db.execute(
        """
        SELECT mista.id, mista.nazev, COUNT(nalezy.id) AS pocet, MAX(nalezy.datum) AS posledni
        FROM mista
        LEFT JOIN nalezy
        ON id_mista = mista.id
        GROUP BY mista.id
        """
    ).fetchall()
    db.close()
    return render_template("index.html", mista=mista, datum=datum)


# ---------- Detail: READ jednoho záznamu podle id v URL ----------
@app.route("/misto/<int:misto_id>")
def misto(misto_id):
    db = get_db()
    misto = db.execute(
        "SELECT * FROM mista WHERE id = ?", (misto_id,)
    ).fetchone()

    if misto is None:
        db.close()
        abort(404)  # místo s tímto id neexistuje

    # JOIN: místo čísla id_mista chceme zobrazit jméno místa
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
    return render_template("misto.html", misto=misto, nalezy=nalezy, if_none=if_none, datum=datum)


# ---------- Seznam s JOINem přes dvě tabulky ----------
@app.route("/nalezy")
def nalezy():
    db = get_db()
    radky = db.execute(
        """
        SELECT datum, n.nazev AS nazev, m.nazev AS misto, id_mista, poznamka
        FROM nalezy AS n
        JOIN mista as m
        ON m.id = n.id_mista
        ORDER BY datum
        """
    ).fetchall()
    db.close()
    return render_template("nalezy.html", nalezy=radky, datum=datum, if_none=if_none)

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
