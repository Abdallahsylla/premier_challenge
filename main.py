from etudiant import Etudiant, GestionEtudiants, MATIERES

def saisir_note(invite):
    """Demander une note à l'utilisateur (ou vide = None)."""
    while True:
        txt = input(invite).strip()

        if txt == "":
            return None

        try:
            return float(txt)
        except ValueError:
            print("Entrer un nombre")


def menu():
    while True:
        print("\n=== MENU GESTION DES ETUDIANTS ===")
        print("1. Ajouter un étudiant")
        print("2. Afficher tous les étudiants")
        print("3. Rechercher un étudiant par matricule")
        print("4. Supprimer un étudiant")
        print("5. Modifier un étudiant")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()

        match choix:
            case "1":
                matricule = input("Matricule : ").strip()
                nom = input("Nom : ").strip()
                prenom = input("Prénom : ").strip()
                promotion = input("Promotion : ").strip()
                licence = input("Licence : ").strip()

                notes = {}
                #print("\n--- Saisie des notes ---")
                for m in MATIERES:
                    notes[m] = saisir_note(f"Note en {m} : ")

                etu = Etudiant(matricule, nom, prenom, promotion, licence, notes)
                GestionEtudiants.ajouter_etudiant(etu)
                print("Enregistrement effectuer avec succès !")

            case "2":
                etudiants = GestionEtudiants.charger_etudiants()
                if not etudiants:
                    print("Aucun étudiant trouvé.")
                else:
                    for etu in etudiants:
                       # print("-" * 50)
                        print(f"Matricule : {etu.matricule}")
                        print(f"Nom Prénom: {etu.nom} {etu.prenom}")
                        print(f"Promotion : {etu.promotion}")
                        print(f"Licence   : {etu.licence}")
                        print("Notes     :")
                        for m in MATIERES:
                            print(f"   - {m}: {etu.notes.get(m)}")
                       # moy = etu.moyenne()
                       # print(f"Moyenne   : {moy if moy is not None else 'N/A'}")

            case "3":
                matricule = input("Entrer le matricule : ").strip()
                etu = GestionEtudiants.chercher_etudiant(matricule)
                if etu:
                    print("Étudiant trouvé :")
                    print(etu.converti())
                else:
                    print("Ce matricule n'existe pas")

            case "4":
                matricule = input("Entrer le matricule à supprimer : ").strip()
                GestionEtudiants.supprimer_etudiant(matricule)
                print("Étudiant supprimé (si existait).")

            case "5":
                matricule = input("Matricule de l'étudiant à modifier : ").strip()
                etu = GestionEtudiants.chercher_etudiant(matricule)
                if not etu:
                    print("Ce matricule n'existe pas")
                    continue
                print("Tape entrer pour garder la valeur actuelle.")
                nom = input(f"Nouveau nom ({etu.nom}) : ").strip()
                prenom = input(f"Nouveau prénom ({etu.prenom}) : ").strip()
                promotion = input(f"Nouvelle promotion ({etu.promotion}) : ").strip()
                licence = input(f"Nouvelle licence ({etu.licence}) : ").strip()

                nouveaux = {}
                if nom: nouveaux["nom"] = nom
                if prenom: nouveaux["prenom"] = prenom
                if promotion: nouveaux["promotion"] = promotion
                if licence: nouveaux["licence"] = licence

                #print("\n === Modifier les notes (laisser vide si inchangé) === ")
                notes = {}
                for m in MATIERES:
                    val = saisir_note(f"Donner la nouvelle note tapez sur entrer pour maintenir la même note  {m} (actuelle: {etu.notes[m]}) : ")
                    if val is not None:
                        notes[m] = val
                if notes:
                    nouveaux["notes"] = notes

                if GestionEtudiants.modifier_etudiant(matricule, nouveaux):
                    print("Modification effectuer avec succès.")
                else:
                    print("Modification échouée.")

            case "0":
                print("Fin du programme.")
                break

            case _:
                print("Choix invalide, réessayez.")


if __name__ == "__main__":
    menu()
