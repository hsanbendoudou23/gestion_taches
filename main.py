
taches = []
etats = []


def ajouter_tache():
    titre = input("Entrez le titre de la tache : ").strip()

    if titre == "":
        print("Le titre ne peut pas etre vide.")
        return

    taches.append(titre)
    etats.append(False)
    print("Tache ajoutee avec succes.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tache disponible.")
        return

    print("\n--- Liste des taches ---")

    for i, tache in enumerate(taches):
        if etats[i]:
            statut = "Terminee"
        else:
            statut = "En cours"

        print(f"{i + 1}. {tache} - {statut}")


def rechercher_tache():
    recherche = input("Entrez le titre a rechercher : ").strip().lower()
    trouve = False

    for i, tache in enumerate(taches):
        if recherche in tache.lower():
            print(f"{i + 1}. {tache}")
            trouve = True

    if not trouve:
        print("Aucune tache trouvee.")


def modifier_tache():
    if len(taches) == 0:
        print("Aucune tache disponible.")
        return

    afficher_taches()
    saisie = input("Numero de la tache a modifier : ").strip()

    if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
        print("Numero invalide.")
        return

    numero = int(saisie)
    nouveau_titre = input("Entrez le nouveau titre : ").strip()

    if nouveau_titre == "":
        print("Le titre ne peut pas etre vide.")
        return

    taches[numero - 1] = nouveau_titre
    print("Tache modifiee avec succes.")



def supprimer_tache():
    if len(taches) == 0:
        print("Aucune tache disponible.")
        return

    afficher_taches()
    saisie = input("Numero de la tache a supprimer : ").strip()

    if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
        print("Numero invalide.")
        return

    numero = int(saisie)
    titre = taches[numero - 1]

    while True:
        confirmation = input(
            f"Voulez-vous supprimer la tache '{titre}' ? (o/n) : "
        ).strip().lower()

        if confirmation in ("o", "n"):
            break

        print("Reponse invalide. Entrez o ou n.")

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
    saisie = input("Numero de la tache a terminer : ").strip()

    if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
        print("Numero invalide.")
        return

    numero = int(saisie)

    if etats[numero - 1]:
        print("Cette tache est deja terminee.")
    else:
        etats[numero - 1] = True
        print("Tache marquee comme terminee avec succes.")


def afficher_menu():
    print("\n========== GESTION DES TACHES ==========")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer une tache comme terminee")
    print("7. Quitter")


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
        elif choix == "7":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Veuillez choisir entre 1 et 7.")


if __name__ == "__main__":
    main()
