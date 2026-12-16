
import json
from datetime import datetime


# =====================================
# Classe mère : Document
# =====================================

class Document:

    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")

    def est_recent(self):
        return self.annee >= datetime.now().year - 5

    def vers_dict(self):
        return {
            "type": "Document",
            "titre": self.titre,
            "annee": self.annee
        }


# =====================================
# Classe fille : Livre
# =====================================

class Livre(Document):

    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(
            f"Livre: {self.titre} "
            f"par {self.auteur} ({self.annee})"
        )

    def vers_dict(self):
        return {
            "type": "Livre",
            "titre": self.titre,
            "annee": self.annee,
            "auteur": self.auteur
        }


# =====================================
# Classe fille : Magazine
# =====================================

class Magazine(Document):

    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(
            f"Magazine: {self.titre} "
            f"No. {self.numero} ({self.annee})"
        )

    def vers_dict(self):
        return {
            "type": "Magazine",
            "titre": self.titre,
            "annee": self.annee,
            "numero": self.numero
        }


# =====================================
# Classe Bibliotheque
# =====================================

class Bibliotheque:

    def __init__(self):
        self.documents = []

    # Ajouter un document
    def ajouter(self, document):
        self.documents.append(document)

    # Afficher tous les documents
    def afficher_tout(self):
        for document in self.documents:
            document.afficher()

    # Rechercher un document par titre
    def rechercher(self, titre):

        for document in self.documents:

            if document.titre.lower() == titre.lower():
                return document

        return None

    # Sauvegarder en JSON
    def sauvegarder_json(self, fichier):

        donnees = [
            document.vers_dict()
            for document in self.documents
        ]

        with open(fichier, "w", encoding="utf-8") as f:
            json.dump(donnees, f, ensure_ascii=False, indent=4)

    # Charger depuis JSON
    def charger_json(self, fichier):

        with open(fichier, "r", encoding="utf-8") as f:
            donnees = json.load(f)

        self.documents = []

        for d in donnees:

            if d["type"] == "Livre":
                document = Livre(
                    d["titre"],
                    d["annee"],
                    d["auteur"]
                )

            elif d["type"] == "Magazine":
                document = Magazine(
                    d["titre"],
                    d["annee"],
                    d["numero"]
                )

            else:
                document = Document(
                    d["titre"],
                    d["annee"]
                )

            self.ajouter(document)


# =====================================
# Programme principal
# =====================================

if __name__ == "__main__":

    # Création de la bibliothèque
    biblio = Bibliotheque()

    # Création des documents
    livre1 = Livre("1984", 1949, "George Orwell")

    magazine1 = Magazine("Science & Vie", 2023, 456)

    livre2 = Livre(
        "Le Petit Prince",
        1943,
        "Antoine de Saint-Exupéry"
    )

    # Ajout dans la bibliothèque
    biblio.ajouter(livre1)
    biblio.ajouter(magazine1)
    biblio.ajouter(livre2)

    # Afficher tous les documents
    print("\n--- Liste des documents ---")
    biblio.afficher_tout()

    # Tester est_recent()
    print("\n--- Vérification des documents récents ---")

    for document in biblio.documents:

        if document.est_recent():
            print(document.titre, "est récent.")
        else:
            print(document.titre, "n'est pas récent.")

    # Rechercher un document
    print("\n--- Recherche ---")

    resultat = biblio.rechercher("1984")

    if resultat:
        resultat.afficher()
    else:
        print("Document introuvable.")

    # Sauvegarder les documents
    biblio.sauvegarder_json("bibliotheque.json")

    print("\nBibliothèque sauvegardée en JSON.")

    # Tester le chargement
    nouvelle_biblio = Bibliotheque()

    nouvelle_biblio.charger_json("bibliotheque.json")

    print("\n--- Documents après chargement JSON ---")
    nouvelle_biblio.afficher_tout()
