from utils import charger_fichier

def _normaliser(texte):
    texte = texte.strip().lower()
    texte = unicodedata.normalize("NFD", texte)
    return "".join(caractere for caractere in texte if unicodedata.category(caractere) != "Mn")

def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")
    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme
    return {}

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print(f"\n--- {enigme['titre'].upper()} ---")
    print(enigme["question"])
    tentatives = 3
    while tentatives > 0:
        saisie = input("Code (3 chiffres) : ").strip()
        if not (saisie.isdigit() and len(saisie) == 3):
            print("Saisie invalide : entrez exactement 3 chiffres.")
            continue
        if _normaliser(saisie) == _normaliser(enigme["reponse"]):
            print("Bien vu ! Le voyant passe au vert.")
            detective["score"] += 10
            return True
        tentatives -= 1
        if tentatives > 0:
            print(f"Code refusé ({tentatives} tentative(s) restante(s)). Indice : {enigme['indice']}")
    print("Trois échecs : vous forcez la porte avec un pied-de-biche.")
    detective["score"] -= 10
    return False

def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print(f"\n--- {enigme['titre'].upper()} ---")
    print(enigme["question"])
    tentatives = 3
    while tentatives > 0:
        saisie = input("Mot-clé : ").strip()
        if _normaliser(saisie) == _normaliser(enigme["reponse"]):
            print("Exact.")
            detective["score"] += 10
            return True
        tentatives -= 1
        detective["score"] -= 2
        if tentatives > 0:
            print(f"Faux. Il vous reste {tentatives} tentative(s).")
    print(f"La bonne réponse était : {enigme['reponse']}")
    return False