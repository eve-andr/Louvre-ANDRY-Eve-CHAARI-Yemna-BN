from indices import choisir_indices
from utils import charger_fichier, noter_au_journal
from utils import noter_au_journal
from enigmes import enigme_logique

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

    def _chapitre2(detective, contexte, verite):
        print("=" * 62)
        print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
        print("=" * 62)
        print()
        print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
        print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
        print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
        _relever_indice(detective, "I01", verite)
        print("[+ Indice I01 ajouté à votre dossier]")
        print()
        print("Seule une personne connaissant le code de maintenance a pu agir ainsi.")
        print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour")
        print("consulter les enregistrements de la nuit. »")
        print()

        if enigme_logique(detective):
            print()
            print("La salle des caméras est ouverte. Les images sont copiées ; leur analyse")
            print("demandera quelques heures (elle sera disponible au chapitre 4).")
            noter_au_journal("Chapitre 2 : indice I01 relevé, salle des caméras ouverte avec le code")
        else:
            print()
            print("Vous forcez la porte au pied-de-biche. La salle des caméras est ouverte, mais")
            print("l'opération vous coûte des points. Les images sont copiées ; leur analyse")
            print("demandera quelques heures (elle sera disponible au chapitre 4).")
            noter_au_journal("Chapitre 2 : indice I01 relevé, salle des caméras forcée")

        print()
        entrer()
        detective["chapitre"] = 3