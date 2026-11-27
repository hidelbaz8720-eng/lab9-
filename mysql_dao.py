import mysql.connector
from mysql.connector import Error
from models import Produit, Client

CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "boutique",
}


def get_connection():
    try:
        return mysql.connector.connect(**CONFIG)
    except Error as e:
        print(f"[MySQL] Erreur de connexion : {e}")
        raise


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS produit (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(255) NOT NULL,
            prix DOUBLE NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS client (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL UNIQUE
        )
    """)
    conn.commit()
    cur.close()
    conn.close()


def ajouter_produit(nom: str, prix: float) -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO produit(nom, prix) VALUES (%s, %s)", (nom, prix))
    conn.commit()
    new_id = cur.lastrowid
    cur.close()
    conn.close()
    return new_id


def lister_produits() -> list[Produit]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom, prix FROM produit")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [Produit(*r) for r in rows]


def ajouter_client(nom: str, email: str) -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO client(nom, email) VALUES (%s, %s)", (nom, email))
    conn.commit()
    new_id = cur.lastrowid
    cur.close()
    conn.close()
    return new_id


def lister_clients() -> list[Client]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom, email FROM client")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [Client(*r) for r in rows]


def rechercher_client_par_email(email: str) -> Client | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom, email FROM client WHERE email = %s", (email,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return Client(*row) if row else None


def modifier_prix_produit(produit_id: int, nouveau_prix: float) -> bool:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE produit SET prix = %s WHERE id = %s", (nouveau_prix, produit_id))
    conn.commit()
    affected = cur.rowcount
    cur.close()
    conn.close()
    return affected > 0