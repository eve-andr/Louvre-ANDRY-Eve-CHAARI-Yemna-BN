from indices import choisir_indices
from utils import charger_fichier, noter_au_journal, ecrire_json

from personnages import VISITEURS, EMPLOYES, CODES
from enquete import interroger, trouver_personne
from mini_jeux import mots_cles

from indices import afficher_cartes, analyser, afficher_scores
from mini_jeux import incoherence

import random





def entrer():
    input("Appuie sur Entrée pour continuer...")

def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]):
        if code not in detective["indices_trouves"]:
            detective["indices_trouves"].append(code)

def _generer_partie():
    type_affaire = random.choice(["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"])
    coupable = None
    complice = None
    innocente = None

    if type_affaire != "faux_vol":
        coupable = random.choice(VISITEURS)[0]
    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]
    if type_affaire == "mise_en_scene":
        innocente = random.choice(VISITEURS)[0]
        while innocente == coupable:
            innocente = random.choice(VISITEURS)[0]

    scores_de_base = {}
    for personne in VISITEURS + EMPLOYES:
        scores_de_base[personne[0]] = random.randint(10, 40)

    vol_au_depart = 0
    for objet in charger_fichier("objets_voles.json"):
        if objet["categorie"] == "bijou":
            vol_au_depart = vol_au_depart + objet["valeur_estimee"]

    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": vol_au_depart,
        "scores_de_base": scores_de_base
    }
    ecrire_json(verite, "verite_partie.json")
    return verite

def _afficher_etat(detective, verite):
    noms = []
    for code in detective["suspects_identifies"]:
        noms.append(CODES[code])
    print("--- État de l'enquête — Chapitre", detective["chapitre"], "---")
    print("Score du détective :", detective["score"])
    print("Suspects identifiés (" + str(len(noms)) + "/" + str(len(VISITEURS)) + ") :", ", ".join(noms))
    print("Indices trouvés (" + str(len(detective["indices_trouves"])) + "/7) :", ", ".join(detective["indices_trouves"]))

def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective["indices_trouves"]:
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

def _chapitre3(detective, contexte, verite):
    print("=" * 62)
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("=" * 62)
    print()
    print("Sept visiteurs étaient présents au musée durant la nuit :")
    for code, nom, role in VISITEURS:
        print(" ", code, "—", nom, "(" + role + ")")
    print()
    print("Cinq employés étaient de service :")
    for code, nom, role in EMPLOYES:
        print(" ", code, "—", nom, "(" + role + ")")
    print()
    print("Interrogez les personnes une à une. Tapez un code (V01 à V07, E01 à")
    print("E05), 'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre")
    print("suivant.")
    print()

    saisie = input("Code : ").strip().upper()
    while saisie != "SUITE":
        if saisie == "AIDE":
            print("  Visiteurs : V01 à V07. Employés : E01 à E05.")
        elif saisie in CODES:
            categorie, nom, role = trouver_personne(saisie)
            print()
            print("Vous interrogez", nom + ",", role, "(présent(e) hier soir).")
            interroger(detective, saisie, verite, contexte)
            print()
        else:
            print("  Code inconnu. Tapez 'aide' pour voir la liste.")
        saisie = input("Code : ").strip().upper()

    print()
    print("Avant de quitter le musée, un gardien vous remet le registre de nuit")
    print("retrouvé sur une clé USB dans le bureau de la sécurité.")
    _relever_indice(detective, "I03", verite)
    if "I03" in detective["indices_trouves"]:
        print("  [+ Indice I03 ajouté à votre dossier]")
    print()

    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
        if "I04" in detective["indices_trouves"]:
            print("  [+ Indice I04 ajouté à votre dossier]")
    else:
        print("Le registre reste inexploitable.")
    print()

    _relever_indice(detective, "I05", verite)
    if "I05" in detective["indices_trouves"]:
        print("En recoupant les déclarations, vous repérez une contradiction nette.")
        print("  [+ Indice I05 ajouté à votre dossier]")

    noter_au_journal("Chapitre 3 : interrogatoires terminés, " + str(len(contexte["interroges"])) + " personne(s) interrogée(s)")
    entrer()
    detective["chapitre"] = 4



def _chapitre4(detective, contexte, verite):
    print("=" * 62)
    print("CHAPITRE 4 — ANALYSE DES INDICES")
    print("=" * 62)
    print()
    print("Le laboratoire et le service vidéo rendent leurs conclusions :")
    for code in ["I02", "I06", "I08"]:
        avant = len(detective["indices_trouves"])
        _relever_indice(detective, code, verite)
        if len(detective["indices_trouves"]) > avant:
            print("  [+ Indice", code, "ajouté à votre dossier]")
    print()

    afficher_cartes(detective, verite)
    print()

    print("Un détail vous chiffonne dans le dossier. Examinez les incohérences.")
    print()
    if incoherence(detective, verite):
        print("Incohérence identifiée : vous savez désormais interpréter ces éléments.")
    print()

    print("Vous confrontez chaque indice aux emplois du temps : les scores de")
    print("suspicion évoluent.")
    print()
    scores = analyser(detective, verite)
    afficher_scores(scores)
    print()

    noter_au_journal("Chapitre 4 : analyse des indices et recalcul des scores de suspicion.")
    detective["chapitre"] = 5
    entrer()




def debuter_enquete(detective):
    contexte = {"interroges": []}
    verite = None

    if verifier():
        reponse = input("Une partie sauvegardée existe. Veux-tu la reprendre ? (o/n) ").strip().lower()
        while reponse != "o" and reponse != "n":
            reponse = input("Réponds par 'o' ou 'n' : ").strip().lower()
        if reponse == "o":
            detective, contexte, verite = charger()
            print("Partie reprise, bon retour Détective", detective["nom"], "!")
            _afficher_etat(detective, verite)
            entrer()

    if verite is None:
        verite = _generer_partie()

    while detective["chapitre"] < 6:
        if detective["chapitre"] == 1:
            _chapitre1(detective, contexte, verite)
        elif detective["chapitre"] == 2:
            _chapitre2(detective, contexte, verite)
        elif detective["chapitre"] == 3:
            _chapitre3(detective, contexte, verite)
        elif detective["chapitre"] == 4:
            _chapitre4(detective, contexte, verite)
        elif detective["chapitre"] == 5:
            _chapitre5(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    _chapitre6(detective, contexte, verite)
    effacer()