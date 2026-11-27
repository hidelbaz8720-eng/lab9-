import sys
from models import Produit, Client

def get_dao(choice: str):
    if choice == "1":
        import sqlite_dao as dao
    elif choice == "2":
        import mysql_dao as dao
    else:
        raise ValueError("Choix invalide")
    dao.init_db()
    return dao


def menu(dao):
    while True:
        print("\n=== MENU CRUD ===")
        print("1. Ajouter un produit")
        print("2. Lister les produits")
        print("3. Ajouter un client")
        print("4. Lister les clients")
        print("5. Rechercher un client par email")
        print("6. Modifier le prix d'un produit")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()

        try:
            if choix == "1":
                nom = input("Nom du produit : ")
                prix = float(input("Prix : "))
                pid = dao.ajouter_produit(nom, prix)
                print(f" Produit ajouté (id={pid})")

            elif choix == "2":
                for p in dao.lister_produits():
                    print(p)

            elif choix == "3":
                nom = input("Nom du client : ")
                email = input("Email : ")
                cid = dao.ajouter_client(nom, email)
                print(f" Client ajouté (id={cid})")

            elif choix == "4":
                for c in dao.lister_clients():
                    print(c)

            elif choix == "5":
                email = input("Email à rechercher : ")
                c = dao.rechercher_client_par_email(email)
                print(c if c else " Aucun client trouvé")

            elif choix == "6":
                pid = int(input("ID du produit : "))
                prix = float(input("Nouveau prix : "))
                ok = dao.modifier_prix_produit(pid, prix)
                print(" Prix mis à jour" if ok else " Produit introuvable")

            elif choix == "0":
                print("Au revoir ")
                break
            else:
                print("Choix invalide")
        except Exception as e:
            print(f" Erreur : {e}")


if __name__ == "__main__":
    print("Choisir la base de données :")
    print("1. SQLite (embarquée)")
    print("2. MySQL (distante)")
    base = input("Votre choix : ").strip()

    try:
        dao = get_dao(base)
        menu(dao)
    except Exception as e:
        print(f" Impossible d'initialiser la base : {e}")
        sys.exit(1)