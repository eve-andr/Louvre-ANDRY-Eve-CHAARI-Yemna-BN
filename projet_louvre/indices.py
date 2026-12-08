from utils import charger_fichier
from utils import trier
from personnages import CODES
def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        L = ["I01", "I07", "I09", "I10"]
    elif type_affaire == "mise_en_scene":
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08"]
    else:
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]

    return L

from personnages import VISITEURS


def _cibles(role, verite):
    implique = []
    innocente = []

    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piegee = verite["innocente"]

    codes_visiteurs = []
    for visiteur in VISITEURS:
        codes_visiteurs.append(visiteur[0])

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None:
            cible = complice
        else:
            cible = coupable

        if cible != None:
            implique.append(cible)

    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable != None:
            implique.append(coupable)

    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            if piegee != None:
                implique.append(piegee)
        else:
            if coupable != None:
                implique.append(coupable)
    elif role == "mise_en_scene":
        if piegee != None:
            implique.append(piegee)

    elif role == "alibi_solide":
        for code in codes_visiteurs:
            if code != coupable and code != piegee:
                innocente.append(code)

    elif role == "faux_vol":
        for code in codes_visiteurs:
            innocente.append(code)

    return implique, innocente
def cartes_trouvees(detective, verite):
    indices = charger_fichier("indices.json")
    cartes = []

    for indice in indices:
        if indice["id"] in detective["indices_trouves"]:
            implique, innocente = _cibles(indice["role"], verite)

            indice["implique"] = implique
            indice["innocente"] = innocente

            cartes.append(indice)

    return cartes

def analyser(detective, verite):
    scores = {}

    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]

    cartes = cartes_trouvees(detective, verite)

    for carte in cartes:
        for code in carte["implique"]:
            scores[code] = scores[code] + 15

        for code in carte["innocente"]:
            scores[code] = scores[code] - 20

    for code in scores:
        if scores[code] > 100:
            scores[code] = 100
        elif scores[code] < 0:
            scores[code] = 0

    hypotheses = []

    for code in scores:
        if scores[code] >= 70:
            hypotheses.append(code + " est très suspect")
        elif scores[code] >= 45:
            hypotheses.append(code + " est à interroger en priorité")
        elif scores[code] <= 10:
            hypotheses.append(code + " est quasiment innocenté")

    detective["hypotheses"] = hypotheses

    return scores

def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)

    if len(cartes) == 0:
        print("Aucun indice découvert.")
    else:
        for carte in cartes:
            print(carte["id"], "-", carte["titre"])
            print(carte["texte"])
            print()

def afficher_scores(scores):
    classement = trier(scores)

    print("Scores de suspicion :")

    for code, score in classement:
        print(CODES[code], ":", score, "/100")