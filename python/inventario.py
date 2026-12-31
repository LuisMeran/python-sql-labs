import csv
import sqlite3
from contextlib import closing
from pathlib import Path

BASE = Path(__file__).resolve().parent
SQL = BASE.parent / "sql"


def crear():
    db = sqlite3.connect(":memory:")
    db.executescript((SQL / "modelo.sql").read_text(encoding="utf-8"))
    return db


def importar(db, filas):
    with db:
        for f in filas:
            if not f["equipo"].strip() or not f["parche"].strip():
                raise ValueError("Equipo y parche son obligatorios")
            db.execute("INSERT INTO equipos VALUES (:equipo) ON CONFLICT DO NOTHING", f)
            db.execute("""
                INSERT INTO parches VALUES (:parche, :prioridad)
                ON CONFLICT(parche) DO UPDATE SET prioridad = excluded.prioridad
            """, f)
            db.execute("""
                INSERT INTO estados VALUES (:equipo, :parche, :estado)
                ON CONFLICT(equipo, parche) DO UPDATE SET estado = excluded.estado
            """, f)


def cargar(db):
    with (BASE / "datos.csv").open(encoding="utf-8", newline="") as archivo:
        importar(db, csv.DictReader(archivo))


def informe(db):
    return db.execute((SQL / "informe.sql").read_text(encoding="utf-8")).fetchall()


if __name__ == "__main__":
    with closing(crear()) as db:
        cargar(db)
        print("Equipo | Pendientes | Críticos")
        for fila in informe(db):
            print(*fila, sep=" | ")
