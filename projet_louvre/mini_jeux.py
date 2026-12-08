from utils import charger_fichier

def _normaliser(texte)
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
