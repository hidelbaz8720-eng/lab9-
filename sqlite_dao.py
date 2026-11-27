import sqlite3
from models import Produit, Client

DB_PATH = "boutique.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS produit (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS client (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)


def ajouter_produit(nom: str, prix: float) -> int:
    with get_connection() as conn:
        cur = conn.execute("INSERT INTO produit(nom, prix) VALUES (?, ?)", (nom, prix))
        return cur.lastrowid


def lister_produits() -> list[Produit]:
    with get_connection() as conn:
        rows = conn.execute("SELECT id, nom, prix FROM produit").fetchall()
    return [Produit(*r) for r in rows]


def ajouter_client(nom: str, email: str) -> int:
    with get_connection() as conn:
        cur = conn.execute("INSERT INTO client(nom, email) VALUES (?, ?)", (nom, email))
        return cur.lastrowid


def lister_clients() -> list[Client]:
    with get_connection() as conn:
        rows = conn.execute("SELECT id, nom, email FROM client").fetchall()
    return [Client(*r) for r in rows]


def rechercher_client_par_email(email: str) -> Client | None:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, nom, email FROM client WHERE email = ?", (email,)
        ).fetchone()
    return Client(*row) if row else None


def modifier_prix_produit(produit_id: int, nouveau_prix: float) -> bool:
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE produit SET prix = ? WHERE id = ?", (nouveau_prix, produit_id)
        )
        return cur.rowcount > 0