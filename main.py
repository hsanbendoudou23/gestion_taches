# Application Python de gestion des taches
# Projet - Outils collaboratifs avec Git / GitHub

taches = []
etats = []

def ajouter_tache():
    titre = input("Titre de la tache : ").strip()

    if titre == "":
        print("Erreur : le titre ne peut pas etre vide.")
    else:
        taches.append(titre)
        etats.append(False)
        print("Tache ajoutee avec succes.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tache dans la liste.")
    else:
        print("\n--- LISTE DES TACHES ---")
        for numero, titre in enumerate(taches, start=1):
            etat = "Terminee" if etats[numero - 1] else "A faire"
            print(f"{numero}. {titre} - {etat}")


def rechercher_tache():
    mot_cle = input("Mot-cle a rechercher : ").strip()

    if mot_cle == "":
        print("Veuillez saisir un mot-cle.")
        return

    resultats = []
    for numero, titre in enumerate(taches, start=1):
        if mot_cle.lower() in titre.lower():
            resultats.append((numero, titre))

    if len(resultats) == 0:
        print("Aucune tache correspondante.")
    else:
        print("\n--- RESULTATS DE LA RECHERCHE ---")
        for numero, titre in resultats:
            print(f"{numero}. {titre}")


def modifier_tache():
    if len(taches) == 0:
        print("Aucune tache a modifier.")
        return

    afficher_taches()
    saisie = input("Numero de la tache a modifier : ").strip()

    if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
        print("Numero invalide.")
        return

    numero = int(saisie)
    nouveau_titre = input("Nouveau titre : ").strip()

    if nouveau_titre == "":
        print("Le titre ne peut pas etre vide.")
    else:
        taches[numero - 1] = nouveau_titre
        print("Tache modifiee avec succes.")


def supprimer_tache():
    if len(taches) == 0:
        print("Aucune tache a supprimer.")
        return

    afficher_taches()
    saisie = input("Numero de la tache a supprimer : ").strip()

    if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
        print("Numero invalide.")
        return

    numero = int(saisie)

    confirmation = input("Confirmer la suppression ? (o/n) : ").lower()

    if confirmation == "o":
        taches.pop(numero - 1)
        etats.pop(numero - 1)
        print("Tache supprimee avec succes.")
    else:
        print("Suppression annulee.")


def terminer_tache():
    if len(taches) == 0:
        print("Aucune tache disponible.")
        return

    afficher_taches()
    saisie = input("Numero de la tache terminee : ").strip()

    if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
        print("Numero invalide.")
        return

    numero = int(saisie)

    etats[numero - 1] = True

    print("Tache marquee comme terminee.")


def afficher_menu():
    print("\n=== GESTION DES TACHES ===")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer comme terminee")
    print("0. Quitter")


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            modifier_tache()
        elif choix == "5":
            supprimer_tache()
        elif choix == "6":
            terminer_tache()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Option invalide.")


if __name__ == "__main__":
    main()
