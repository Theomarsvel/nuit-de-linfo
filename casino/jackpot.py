"""Règles du jackpot du Musée du Futur."""

import random


def verifier_jackpot(joueur, adversaire):
    """Déclenche le jackpot au hasard (1/777) ou avec trois ATQ de 7 côte à côte.

    Un jackpot inflige 77 dégâts à l'adversaire. Renvoie son message, sinon None.
    """
    trois_sept = any(
        all(
            unite.visible and unite.carte.attaque == 7
            for unite in joueur.exposition[i:i + 3]
        )
        for i in range(len(joueur.exposition) - 2)
    )
    if not trois_sept and random.randrange(777) != 0:
        return None

    adversaire.points_vie -= 77
    motif = "Trois cartes avec une ATQ de 7 côte à côte !" if trois_sept else "Tirage 1 sur 777 !"
    return f"JACKPOT ! {motif} {joueur.nom} inflige 77 dégâts à {adversaire.nom} !"
