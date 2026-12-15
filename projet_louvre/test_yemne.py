from utils import chemin
from utils import charger_fichier
from utils import ecrire_json
from utils import noter_au_journal
from utils import remplacer_rapport
from utils import trier
from indices import choisir_indices

print(chemin("visiteurs.json"))
print(charger_fichier("visiteurs.json"))
ecrire_json(["Louvre", "Enquete"], "test.json")
noter_au_journal("Debut de l'enquete")
noter_au_journal("Un indice a ete trouve")
remplacer_rapport("Le coupable a ete identifie.")
scores = {"V01": 5, "V02": 12, "V03": 3, "V04": 8}
print(trier(scores))
print(choisir_indices("faux_vol"))

from enquete import trouver_personne

print(trouver_personne("V03"))
print(trouver_personne("E02"))
print(trouver_personne("X99"))

from sauvegarde import verifier

print(verifier())