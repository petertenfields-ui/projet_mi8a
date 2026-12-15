import sqlite3


def init_db() -> None:
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sounds (
            id INTEGER PRIMARY KEY,
            Nom_Fichier TEXT NOT NULL,
            Date TEXT DEFAULT CURRENT_TIMESTAMP,
            Duree REAL,
            Chemin_JSON TEXT NOT NULL
        )
    """)
    connexion.commit()
    connexion.close()


def add_sound(nom_fichier: str, duree: float, chemin_json: str):
    """
    ajoute un son dans la table
    """
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute(
        "INSERT INTO sounds (Nom_Fichier, Duree) VALUES (?, ?,?)",
        (nom_fichier, duree, chemin_json)
    )
    connexion.commit()
    connexion.close()


def del_sound(id_sound: int):
    """
    supprime un son de la table
    """
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute("DELETE FROM sounds WHERE id = ?", (id_sound,))

    connexion.commit()
    connexion.close()


def list_sound():
    """
    renvoie la liste des sons
    """
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM sounds")
    sons = cursor.fetchall()

    connexion.close()
    return sons


def count_sounds():
    """
    compte les sons dans la base de donnees
    """
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute("SELECT COUNT(*) FROM sounds")
    nombre = cursor.fetchone()[0]

    connexion.close()
    return nombre


def get_sound(id_son: int):
    """
    donne le son voulu avec son id
    """
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM sounds WHERE id = ?", (id_son,))
    son = cursor.fetchone()

    connexion.close()
    return son


def get_last_sound():
    """
    donne le dernier son enregistre
    """
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM sounds ORDER BY id DESC LIMIT 1")
    son = cursor.fetchone()

    connexion.close()
    return son


def get_last_sounds(n: int):
    """
    donne les n derniers sons enregistres
    """
    connexion = sqlite3.connect("sons.db")
    cursor = connexion.cursor()

    cursor.execute("SELECT * FROM sounds ORDER BY id DESC LIMIT ?", (n,))
    sons = cursor.fetchall()

    connexion.close()
    return sons


if __name__ == "__main__":
    init_db()
    print("base de donnee prete")
