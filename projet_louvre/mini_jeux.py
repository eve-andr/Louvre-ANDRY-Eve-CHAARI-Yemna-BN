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

