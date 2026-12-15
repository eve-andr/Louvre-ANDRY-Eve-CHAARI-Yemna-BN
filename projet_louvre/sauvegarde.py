import os
from utils import chemin, charger_fichier, ecrire_json

def verifier():
    if not os.path.exists(chemin("sauvegarde.json")):
        return False

    with open(chemin("sauvegarde.json"), "r", encoding="utf-8") as fichier:
        contenu = fichier.read()

    if contenu == "":
        return False

    donnees = charger_fichier("sauvegarde.json")

    for cle in ["detective", "contexte", "verite"]:
        if cle not in donnees:
            return False

        if donnees[cle] == None:
            return False

    return True

def charger():
    donnees = charger_fichier("sauvegarde.json")

    detective = donnees["detective"]
    contexte = donnees["contexte"]
    verite = donnees["verite"]

    return detective, contexte, verite

def sauvegarder(detective, contexte, verite):
    donnees = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite
    }

    ecrire_json(donnees, "sauvegarde.json")

def effacer():
    donnees = {
        "detective": None,
        "contexte": None,
        "verite": None
    }

    ecrire_json(donnees, "sauvegarde.json")