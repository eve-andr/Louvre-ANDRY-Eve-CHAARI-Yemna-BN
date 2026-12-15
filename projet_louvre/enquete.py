import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier

def trouver_personne(code):
    for visiteur in VISITEURS:
        if visiteur[0] == code:
            return "visiteur", visiteur[1], visiteur[2]

    for employe in EMPLOYES:
        if employe[0] == code:
            return "employe", employe[1], employe[2]

    return None, None, None

def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)

    if categorie == None:
        print("Personnage introuvable")
        return

    temoignages = charger_fichier("temoignages.json")

    for temoignage in temoignages:
        if temoignage["code"] == code:
            if code == verite["coupable_principal"] or code == verite["complice"]:
                texte = random.choice(temoignage["coupable"])
                attitude = "nerveux"
            else:
                texte = random.choice(temoignage["innocent"])
                attitude = "calme"

    if random.randint(1, 10) <= 3:
        if attitude == "nerveux":
            attitude = "calme"
        else:
            attitude = "nerveux"

    print(nom, ":", texte)
    print("Micro-attitude :", attitude)

    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] = detective["score"] + 5

    if categorie == "visiteur":
        if code not in detective["suspects_identifies"]:
            detective["suspects_identifies"].append(code)