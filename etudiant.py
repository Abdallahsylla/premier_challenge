import json

# Matières prédéfinies
MATIERES = ("php", "oracle", "python")

class Etudiant:
    def __init__(self, matricule, nom, prenom, promotion, licence, notes=None):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom
        self.promotion = promotion
        self.licence = licence

        # Initialiser les notes avec toutes les matières prédéfinies
        base = {m: None for m in MATIERES}
        if notes:
            base.update({m: notes.get(m, None) for m in MATIERES})
        self.notes = base

    def converti(self):
        return {
            "matricule": self.matricule,
            "nom": self.nom,
            "prenom": self.prenom,
            "promotion": self.promotion,
            "licence": self.licence,
            "notes": self.notes
        }

    @staticmethod
    def form_converti(data):
        notes_source = data.get("notes", {})
        notes_merge = {m: notes_source.get(m, None) for m in MATIERES}
        return Etudiant(
            data["matricule"],
            data["nom"],
            data["prenom"],
            data["promotion"],
            data["licence"],
            notes_merge
        )

    def set_note(self, matiere, note):
        if matiere in MATIERES:
            self.notes[matiere] = note

    #def moyenne(self):
        #valeurs = [v for v in self.notes.values() if isinstance(v, (int, float))]
        #return round(sum(valeurs) / len(valeurs), 2) if valeurs else None


class GestionEtudiants:
    FICHIER = "etudiants.txt"

    @staticmethod
    def ajouter_etudiant(etudiant):
        with open(GestionEtudiants.FICHIER, "a", encoding="utf-8") as f:
            f.write(json.dumps(etudiant.converti(), ensure_ascii=False) + "\n")

    @staticmethod
    def charger_etudiants():
        etudiants = []
        try:
            with open(GestionEtudiants.FICHIER, "r", encoding="utf-8") as f:
                for ligne in f:
                    if ligne.strip():
                        data = json.loads(ligne.strip())
                        etudiants.append(Etudiant.form_converti(data))
        except FileNotFoundError:
            pass
        return etudiants

    @staticmethod
    def sauvegarder_etudiants(etudiants):
        with open(GestionEtudiants.FICHIER, "w", encoding="utf-8") as f:
            for etu in etudiants:
                f.write(json.dumps(etu.converti(), ensure_ascii=False) + "\n")

    @staticmethod
    def chercher_etudiant(matricule):
        for etu in GestionEtudiants.charger_etudiants():
            if etu.matricule == matricule:
                return etu
        return None

    @staticmethod
    def supprimer_etudiant(matricule):
        etudiants = GestionEtudiants.charger_etudiants()
        etudiants = [etu for etu in etudiants if etu.matricule != matricule]
        GestionEtudiants.sauvegarder_etudiants(etudiants)

    @staticmethod
    def modifier_etudiant(matricule, nouveaux_donnees):
        etudiants = GestionEtudiants.charger_etudiants()
        modifie = False
        for etu in etudiants:
            if etu.matricule == matricule:
                etu.nom = nouveaux_donnees.get("nom", etu.nom)
                etu.prenom = nouveaux_donnees.get("prenom", etu.prenom)
                etu.promotion = nouveaux_donnees.get("promotion", etu.promotion)
                etu.licence = nouveaux_donnees.get("licence", etu.licence)
                if "notes" in nouveaux_donnees:
                    for m, n in nouveaux_donnees["notes"].items():
                        etu.set_note(m, n)
                modifie = True
                break
        if modifie:
            GestionEtudiants.sauvegarder_etudiants(etudiants)
        return modifie
