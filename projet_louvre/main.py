import time
from jeu import debuter_enquete


def titre():
    print("=" * 60)
    print("            LE MYSTÈRE DU LOUVRE")
    print("=" * 60)
    time.sleep(1)
    print("Paris, une nuit de mars.")
    time.sleep(1)
    print("Quatre bijoux majeurs ont disparu de la Galerie d'Apollon :")
    print("  - le Collier de la Reine")
    print("  - le Diadème impérial")
    print("  - la Broche des Bourbon")
    print("  - le Bracelet de l'Impératrice")
    time.sleep(1)
    print("Le musée vous confie la mission de résoudre l'affaire.")
    print("=" * 60)
    time.sleep(1)


def main():
    nom = input("Entrez le nom du détective : ").strip()
    while nom == "" or not nom.isalpha():
        nom = input("Nom invalide (lettres uniquement, non vide). Entrez le nom du détective : ").strip()

    detective = {
        "nom": nom,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }

    titre()
    print("Bonne chance, Détective", detective["nom"], "! L'enquête commence...")
    time.sleep(1)
    debuter_enquete(detective)


if __name__ == "__main__":
    main()