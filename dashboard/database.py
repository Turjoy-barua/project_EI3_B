#import uvicorn
#import mysql.connector
from pathlib import Path
from datetime import datetime
import sqlite3

from tkinter.tix import INTEGER


DB_NAME = Path(__file__).resolve().parent.parent.joinpath("somnia.db")
#Pour la ligne du dessus en gros le fichier somnia db doit avoir un chemin fixe sinon ça fonctionne pas
#donc Path le crée et le 1er parent c'est le dossier dashboard et le 2e c'est le dossier projet
#resolve() c'est pour le chemin complet


# Pemret de récupérer la connexion à la base de données SQLite

def get_connection():
    # check_same_thread=False permet d'utiliser la connexion avec FastAPI et le thread des capteurs
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

# Permet de récupérer les dernières mesures de la base de données SQLite
def maintenant():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Permet d'ajouter une colonne à une table si elle n'existe pas déjà
def ajouter_colonne(table, colonne, definition):
    with get_connection() as conn:
        if colonne not in [c["name"] for c in conn.execute(f"PRAGMA table_info({table})").fetchall()]:
            # Pragma permet de récupérer les informations sur la table, 
            # et on vérifie si la colonne existe déjà
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {colonne} {definition}")

def init_db():
    with get_connection() as conn:

    #    # Création de la table mesures_capteurs si elle n'existe pas déjà
        conn.execute("""
            CREATE TABLE IF NOT EXISTS mesures_capteurs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date_heure TEXT NOT NULL,
                temperature REAL NOT NULL,
                humidite REAL NOT NULL,
                lumiere INTEGER NOT NULL,
                son INTEGER NOT NULL
            )
        """)

        # Index sur date_heure pour accélérer l'affichage des graphiques et moyennes
        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_date_heure
            ON mesures_capteurs (date_heure)
        """)

        # La table pour les salles
        conn.execute("""
        CREATE TABLE IF NOT EXISTS pieces (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL)
        """)

        # La table pour les nuits
        conn.execute("""
        CREATE TABLE IF NOT EXISTS classement_nuits ( 
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                piecess INTEGER NOT NULL,
                note FLOAT,
                debut_nuit TEXT NOT NULL,
                fin_nuit TEXT,
                commentaire TEXT,
                FOREIGN KEY (piecess) REFERENCES pieces(id)
                    )
        """)

        ajouter_colonne("mesures_capteurs", "piece_id", "INTEGER")
        ajouter_colonne("pieces", "active", "INTEGER DEFAULT 0")  
        # Colonne pour indiquer si la pièce est active ou non

# Nathan : Peut-être ajouter une colonne pour savoir si la pièce est active ou non, pour ne pas avoir à supprimer les pièces mais juste les désactiver.
# Nathan : Ajouter une condition sur créer_piece pour ne pas créer une pièce si elle existe déjà, mais juste la réactiver si elle est désactivée.



# Nawar : ajouter un moyen de savoir quels valeurs appartiennent a quels pieces !!


# Nathan : Créer une liste de pièces

def inserer_mesure(temperature: float, humidite: float, lumiere: int, son: int):
   
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO mesures_capteurs (date_heure, temperature, humidite, lumiere, son)
            VALUES (?, ?, ?, ?, ?)
            """,(maintenant(), temperature, humidite, lumiere, son))




def creer_piece(nom: str):
    """
    Permet de nommer la pièce dans laquelle on va poser le rasbery
    """
    with get_connection() as conn:
        verif_double = conn.execute(
                "SELECT ? FROM pieces",
                (nom,),
            )
        if verif_double.fetchone() is None:
            conn.execute("""
                INSERT INTO pieces (nom) VALUES (?)""", (nom,)) 
        else:
            return f"La pièce existe déjà"

print(creer_piece("chambre"))
# Nathan : Peut-être créer une fonction pour choisir sa pièce.




def noter_piece_stade_1(piece_selectionnee):
    """Fonction qui prend en charge le premier clique et insert dans la base de donnée
    une ligne avec l'heure de départ et la salle choisie sans plus
    piece_selectionnee doit être absolument une piece qui est dans le tableau
    le bouton doit proposer des choix uniquement dans le tableau et quand on clique
    ça appelle cette fonction"""
 
    #  Nawar : ajouter une vérification pour que ce soit obligatoirement une clé existante qui est séléctionnée
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO classement_nuits (piecess, debut_nuit) VALUES (?,?)""",
            (piece_selectionnee, maintenant())
        )

# Nawar :
###def noter_piece_stade_2(piece_selectionnee):
    #Objectif -> récuperer l'heure actuelle
    #         -> Récuperer les valeurs humidité etc
    #         -> Récuperer la note de l'utilisateur
    #         -> Récuperer le commentaire
    # Peut-être d'abord stopper puis demander a l'utilisateur d'écrire
    # puis tout enregistrer dans le tableau ?
    # si qlq lis ça ce sera dans la page ma_nuit
 



# Nathan : A modifier clairement pour que ça prenne en compte les pièces
def recuperer_dernieres_mesures(limite: int = 10):
    with get_connection() as conn:
        lignes = conn.execute(
            """
            SELECT date_heure, temperature, humidite, lumiere, son
            FROM mesures_capteurs
            ORDER BY id DESC
            LIMIT ?
            """,
            (limite,),
        ).fetchall()
    # Remettre dans l'ordre chronologique (du plus ancien au plus récent) pour les graphiques
    return [dict(ligne) for ligne in reversed(lignes)]
# Nathan : Peut-être modifier la ligne au-dessus.








def recuperer_moyennes(): # - Pas utilisée noralement mais je la garde au cas ou je me serais trompé
    with get_connection() as conn:
        res = conn.execute("""
            SELECT
                ROUND(AVG(temperature), 1) AS avg_temp,
                ROUND(AVG(humidite), 1) AS avg_humi,
                ROUND(AVG(son), 0) AS avg_sound,
                ROUND(AVG(lumiere), 0) AS avg_light,
                COUNT(*) AS total
            FROM mesures_capteurs
        """).fetchone()
    return dict(res)


init_db()