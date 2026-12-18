import sqlite3
from pathlib import Path    
DB_PATH = Path(__file__).resolve().parent/"sons.db"

def init_db() -> None:
    print("path:",DB_PATH)
    print("Going here?")
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()
    print("table_initizalid")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sounds (
            id INTEGER PRIMARY KEY,
            Nom_Fichier TEXT NOT NULL,
            Date TEXT DEFAULT CURRENT_TIMESTAMP,
            Duree REAL,
            Chemin_JSON TEXT NOT NULL
        )
    """)
    print("and now?")
    connexion.commit()
    cursor.execute("""
    SELECT name FROM sqlite_master
    WHERE type = 'table'
""")
    print("tables after init:",cursor.fetchall())
    connexion.close()
    print("checking")


def add_sound(nom_fichier: str, duree: float, chemin_json: str):
    """
    ajoute un son dans la table
    """
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()

    cursor.execute(
        "INSERT INTO sounds (Nom_Fichier, Duree, Chemin_Json, Observations) VALUES (?, ?,?)",
        (nom_fichier, duree, chemin_json,)
    )
    connexion.commit()
    connexion.close()


def del_sound(id_sound: int):
    """
    supprime un son de la table
    """
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()

    cursor.execute("DELETE FROM sounds WHERE id = ?", (id_sound,))

    connexion.commit()
    connexion.close()


def list_sound():
    """
    renvoie la liste des sons
    """
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()
    print("path_list", DB_PATH)
    cursor.execute("SELECT * FROM sounds")
    sons = cursor.fetchall()

    connexion.close()
    return sons


def count_sounds():
    """
    compte les sons dans la base de donnees
    """
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()

    cursor.execute("SELECT COUNT(*) FROM sounds")
    nombre = cursor.fetchone()[0]

    connexion.close()
    return nombre


def get_sound(id_son: int):
    """
    donne le son voulu avec son id
    """
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM sounds WHERE id = ?", (id_son,))
    son = cursor.fetchone()
    print(f"son n°{id_son}:",son)
    connexion.close()
    return son


def get_last_sound():
    """
    donne le dernier son enregistre
    """
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM sounds ORDER BY id DESC LIMIT 1")
    son = cursor.fetchone()

    connexion.close()
    return son


def get_last_sounds(n: int):
    """
    donne les n derniers sons enregistres
    """
    connexion = sqlite3.connect(DB_PATH)
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM sounds ORDER BY id DESC LIMIT ?", (n,))
    sons = cursor.fetchall()

    connexion.close()
    return sons


if __name__ == "__main__":
    init_db()
    print("base de donnee prete")
