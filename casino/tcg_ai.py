"""Battle AI for the Carte, Unite, and Joueur classes in tcg.py.

Use it from tcg.py by importing ``jouer_tour_ia`` and calling
``jouer_tour_ia(ia, joueur)`` at the end of the human player's turn.
The module uses duck typing, so it avoids a circular import with tcg.py.
"""

from dataclasses import dataclass


@dataclass
class _UniteIA:
    carte: object
    vie: int
    peut_attaquer: bool = True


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


def _invoke_special(ia):
    """Use a fusion or tribute to summon a legendary/mythic unit."""
    if len(ia.exposition) >= 4:
        return False
    candidates = [
        (i, card) for i, card in enumerate(ia.main)
        if getattr(card, "rarete", "Commune") in ("Légendaire", "Mythique")
    ]
    candidates.sort(
        key=lambda pair: (pair[1].rarete == "Mythique", pair[1].attaque + pair[1].vie),
        reverse=True,
    )
    for target_index, target in candidates:
        mythique = target.rarete == "Mythique"
        fusion_count = 3 if mythique else 2
        sacrifice_count = 2 if mythique else 1
        materials = [
            i for i, card in sorted(
                enumerate(ia.main),
                key=lambda pair: (pair[1].attaque + pair[1].vie, pair[1].cout),
            ) if i != target_index and getattr(card, "rarete", "Commune") == "Commune"
        ]
        can_fuse = len(materials) >= fusion_count
        can_sacrifice = len(ia.exposition) >= sacrifice_count
        if not can_fuse and not can_sacrifice:
            continue

        # Prefer fusion when a board slot is available; otherwise sacrifice
        # enough of the weakest units to make room and meet the rarity cost.
        if can_fuse and len(ia.exposition) < 4:
            consumed = sorted([target_index] + materials[:fusion_count], reverse=True)
            for index in consumed:
                ia.main.pop(index)
        else:
            n_sacrifices = max(sacrifice_count, len(ia.exposition) - 3)
            if n_sacrifices > min(3, len(ia.exposition)):
                continue
            weakest = sorted(
                range(len(ia.exposition)),
                key=lambda i: (ia.exposition[i].vie,
                               ia.exposition[i].carte.attaque + ia.exposition[i].vie),
            )[:n_sacrifices]
            for index in sorted(weakest, reverse=True):
                sacrificed = ia.exposition.pop(index)
                print(f"L'IA sacrifie {sacrificed.carte.nom}.")
            ia.main.pop(target_index)

        ia.exposition.append(_UniteIA(target, target.vie, True))
        kind = "mythique" if mythique else "légendaire"
        print(f"L'IA invoque {target.nom} ({kind}) !")
        return True
    return False


def _best_target(attacker, targets):
    """Prefer a kill, then a favorable trade, then the weakest defender."""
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

    The AI gains energy, draws, plays its strongest affordable card, and has
    every ready unit attack. It removes units when their health reaches zero.
    """
    ia.energie_max = min(10, ia.energie_max + 1)
    ia.energie = ia.energie_max

    for _ in range(2):
        if len(ia.main) >= 10:
            break
        carte_piochee = ia.piocher()
        if carte_piochee:
            ia.main.append(carte_piochee)

    for unite in ia.exposition:
        unite.peut_attaquer = True

    for _ in range(2):
        if len(ia.exposition) >= 4:
            break
        if _invoke_special(ia):
            continue
        carte = _best_card(ia.main, ia.energie)
        if carte is None:
            break
        ia.main.remove(carte)
        ia.energie -= carte.cout
        ia.exposition.append(_UniteIA(carte, carte.vie, True))
        print(f"L'IA expose {carte.nom} ({carte.annee}).")

    for unite in list(ia.exposition):
        if not unite.peut_attaquer:
            continue
        unite.peut_attaquer = False

        if joueur.exposition:
            cible = _best_target(unite, joueur.exposition)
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
            joueur.points_vie -= unite.carte.attaque
            print(f"L'IA inflige {unite.carte.attaque} dégâts directs.")
