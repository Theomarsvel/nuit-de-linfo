"""Battle AI for the Carte, Unite, and Joueur classes in tcg.py.

Use it from tcg.py by importing ``jouer_tour_ia`` and calling
``jouer_tour_ia(ia, joueur)`` at the end of the human player's turn.
The module uses duck typing, so it avoids a circular import with tcg.py.
"""

from dataclasses import dataclass
import random
from jackpot import verifier_jackpot


@dataclass
class _UniteIA:
    carte: object
    vie: int
    peut_attaquer: bool = True
    visible: bool = True


def _best_card(cards, energy):
    """Choose an affordable card, valuing stats and efficient cost."""
    playable = [card for card in cards if card.cout <= energy]
    if not playable:
        return None
    return max(
        playable,
        key=lambda card: (
            card.attaque + card.vie,
            card.attaque,
            -card.cout,
        ),
    )


def _invoke_special(ia, joueur):
    """Summon a special card by sacrificing exactly two or three cards."""
    candidates = sorted(
        ia.invocables,
        key=lambda card: (card.rarete == "Mythique", card.attaque + card.vie),
        reverse=True,
    )
    for target in candidates:
        count = 2 if target.rarete == "Légendaire" else 3
        materials = [("main", i, card.attaque + card.vie)
                     for i, card in enumerate(ia.main)]
        materials += [("expo", i, unit.carte.attaque + unit.vie)
                      for i, unit in enumerate(ia.exposition)]
        if len(materials) < count:
            continue
        materials.sort(key=lambda item: item[2])
        chosen = materials[:count]
        if len(ia.exposition) >= 4 and not any(zone == "expo" for zone, _, _ in chosen):
            weakest_board = min(
                (("expo", i, unit.carte.attaque + unit.vie)
                 for i, unit in enumerate(ia.exposition)),
                key=lambda item: item[2],
            )
            chosen[-1] = weakest_board
        expo_indices = [i for zone, i, _ in chosen if zone == "expo"]
        if len(ia.exposition) - len(expo_indices) >= 4:
            continue
        for i in sorted((i for zone, i, _ in chosen if zone == "main"), reverse=True):
            print(f"L'IA sacrifie {ia.main[i].nom}.")
            ia.main.pop(i)
        for i in sorted(expo_indices, reverse=True):
            sacrificed = ia.exposition.pop(i)
            print(f"L'IA sacrifie {sacrificed.carte.nom}.")
        ia.exposition.append(_UniteIA(target, target.vie, True))
        message = verifier_jackpot(ia, joueur)
        ia.invocables.remove(target)
        kind = "mythique" if target.rarete == "Mythique" else "légendaire"
        print(f"L'IA invoque {target.nom} ({kind}) !")
        if message:
            print(message)
        return True
    return False


def _best_target(attacker, targets):
    """Prefer a kill, then a favorable trade, then the weakest defender."""
    if any(not target.visible for target in targets):
        # Hidden cards can be attacked, but their stats are unknown to the AI.
        return random.choice(targets)

    def score(target):
        killed = attacker.carte.attaque >= target.vie
        survives = target.carte.attaque < attacker.vie
        return (
            int(killed),
            int(survives),
            -target.vie,
            target.carte.attaque,
        )

    return max(targets, key=score)


def jouer_tour_ia(ia, joueur):
    """Play one complete AI turn using the game's existing object classes.

    The AI draws, plays its strongest affordable cards with the energy already
    synchronized for the round, and has every ready unit attack. It removes
    units when their health reaches zero.
    """
    ia.cartes_jouees_ce_tour = 0

    for _ in range(2):
        if len(ia.main) >= 10:
            break
        carte_piochee = ia.piocher()
        if carte_piochee:
            ia.main.append(carte_piochee)

    for unite in ia.exposition:
        unite.peut_attaquer = True

    for _ in range(2):
        if ia.cartes_jouees_ce_tour >= 2:
            break
        if _invoke_special(ia, joueur):
            ia.cartes_jouees_ce_tour += 1
            continue
        if len(ia.exposition) >= 4:
            break
        carte = _best_card(ia.main, ia.energie)
        if carte is None:
            break
        ia.main.remove(carte)
        ia.energie -= carte.cout
        ia.exposition.append(_UniteIA(carte, carte.vie, True))
        message = verifier_jackpot(ia, joueur)
        ia.cartes_jouees_ce_tour += 1
        print(f"L'IA expose {carte.nom} ({carte.annee}).")
        if message:
            print(message)

    for unite in list(ia.exposition):
        if joueur.points_vie <= 0:
            break
        if not unite.peut_attaquer:
            continue
        unite.peut_attaquer = False

        if joueur.exposition:
            unite.visible = True
            cible = _best_target(unite, joueur.exposition)
            if not cible.visible:
                cible.visible = True
                print(f"La carte cachée était {cible.carte.nom} !")
            cible.vie -= unite.carte.attaque
            unite.vie -= cible.carte.attaque
            print(f"L'IA attaque {cible.carte.nom} avec {unite.carte.nom}.")
            if cible.vie <= 0:
                joueur.exposition.remove(cible)
                print(f"Votre {cible.carte.nom} rejoint les archives.")
            if unite.vie <= 0:
                ia.exposition.remove(unite)
                print(f"{unite.carte.nom} de l'IA est détruite.")
        else:
            unite.visible = True
            joueur.points_vie -= unite.carte.attaque
            print(f"L'IA inflige {unite.carte.attaque} dégâts directs.")    
