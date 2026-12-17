from indices import choisir_indices
from utils import charger_fichier, noter_au_journal

def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]):
        if code not in detective["indices_trouves"]:
            detective["indices_trouves"].append(code)



def _chapitre1(detective, contexte, verite):
    print("=" * 62)
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("=" * 62)
    print()
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print()
    print("« Détective " + detective["nom"] + ", il faut venir immédiatement ! Cette nuit, la Galerie")
    print("d'Apollon a été dérobée. Quatre pièces majeures ont disparu »")
    print()
    print("Liste des pièces disparues :")

    total = 0
    for objet in charger_fichier("objets_voles.json"):
        valeur = f"{objet['valeur_estimee']:,}".replace(",", " ")
        print("  •", objet["id"], "—", objet["nom"], "— vitrine", objet["vitrine"] + ",", objet["emplacement"], "—", valeur, "€")
        total = total + objet["valeur_estimee"]

    print("  Valeur totale estimée :", f"{total:,}".replace(",", " "), "€")
    print()
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme")
    print("neutralisé, et un personnel sous le choc. L'enquête commence.")
    print()
    input("Appuyez sur Entrée pour continuer…")

    noter_au_journal("Chapitre 1 : découverte du vol de la Galerie d'Apollon")
    detective["chapitre"] = 2