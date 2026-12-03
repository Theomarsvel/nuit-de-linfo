"""Interface graphique Tkinter du TCG « Musée du Futur ».

Lancer avec :  python tcg_gui.py
(tcg.py, tcg_ai.py et tcg_card_layout.py doivent être dans le même dossier.)

Commandes (tout se fait à la souris) :
- Clic sur une carte COMMUNE de la main : l'exposer (coûte de l'énergie).
- Bouton « Invoquer » : choisir une carte spéciale, puis sacrifier exactement
  2 cartes pour une légendaire ou 3 pour une mythique (main ou exposition).
- Clic sur une de vos œuvres « PRÊTE » : la sélectionner pour attaquer, puis clic
  sur une œuvre adverse (surlignée en rouge) ou sur la barre de l'IA si elle n'a
  aucune œuvre (attaque directe).
- Clic droit ou bouton « Annuler » : annule la sélection.
"""
import contextlib
import io
import os
import sys
import tkinter as tk
from tkinter import messagebox, simpledialog
from dataclasses import replace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tcg import Joueur, Unite  # noqa: E402
from tcg_ai import jouer_tour_ia  # noqa: E402
from tcg_card_layout import CardStyle, draw_card, draw_card_back  # noqa: E402

BORDURES = {"Commune": "#d8b76a", "Rare": "#54a9ff", "Épique": "#d96bff",
            "Légendaire": "#ff9d3c", "Mythique": "#f04c9b"}
FOND = "#0b1020"
LARGEUR, HAUTEUR = 1280, 635

# Géométrie
BOARD_W, BOARD_H, BOARD_GAP = 134, 186, 14
HAND_W, HAND_H, HAND_GAP = 118, 172, 6
Y_IA_BAR, Y_IA_BOARD = 4, 42
Y_INFO, Y_MON_BOARD, Y_HAND = 234, 262, 458


def style(rarete, couleur_selection="#54e6d0"):
    return CardStyle(border=BORDURES.get(rarete, BORDURES["Commune"]),
                     selected_border=couleur_selection)


class JeuGUI:
    def __init__(self, root):
        self.root = root
        root.title("Musée du Futur — Archives en duel")
        root.configure(bg=FOND)
        self.canvas = tk.Canvas(root, width=LARGEUR, height=HAUTEUR, bg=FOND,
                                highlightthickness=0)
        self.canvas.pack(padx=8, pady=(8, 0))
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Button-3>", lambda e: self.annuler())
        self.statut = tk.Label(root, text="", bg=FOND, fg="#fff4d2", anchor="w",
                               font=("TkDefaultFont", 11, "bold"))
        self.statut.pack(fill="x", padx=12, pady=(4, 0))
        barre = tk.Frame(root, bg=FOND)
        barre.pack(fill="x", padx=12, pady=4)
        self.btn_fin = tk.Button(barre, text="Fin du tour", width=14,
                                 command=self.fin_du_tour)
        self.btn_fin.pack(side="left")
        self.btn_confirmer = tk.Button(barre, text="Confirmer l'invocation",
                                       command=self.confirmer_invocation)
        self.btn_invoquer = tk.Button(barre, text="Invoquer",
                                      command=self.choisir_invocation)
        self.btn_invoquer.pack(side="left", padx=(8, 0))
        self.btn_annuler = tk.Button(barre, text="Annuler", command=self.annuler)
        self.btn_nouvelle = tk.Button(barre, text="Nouvelle partie",
                                      command=self.nouvelle_partie)
        self.btn_nouvelle.pack(side="right")
        self.journal = tk.Text(root, height=7, bg="#111a30", fg="#e5edf8",
                               wrap="word", state="disabled")
        self.journal.pack(fill="x", padx=12, pady=(0, 10))
        self.nouvelle_partie()

    # ------------------------------------------------------------ état
    def nouvelle_partie(self):
        self.joueur, self.ia = Joueur("Vous"), Joueur("IA du musée")
        self.tour = 0
        self.fin = False
        self.reinitialiser_selection()
        self.journal.configure(state="normal")
        self.journal.delete("1.0", "end")
        self.journal.configure(state="disabled")
        self.log("MUSÉE DU FUTUR — Déployez les innovations jusqu'en 2046.")
        self.debut_tour()
        self.dessiner()

    def reinitialiser_selection(self):
        self.mode = "normal"          # ou "invocation"
        self.attaquant = None
        self.invoc_cible = None
        self.sacrifices = set()       # {("main", i) / ("expo", i)}

    def annee(self):
        return min(2006 + (self.tour - 1) * 2, 2046)

    def debut_tour(self):
        j = self.joueur
        self.tour += 1
        j.energie_max = min(10, j.energie_max + 1)
        j.energie = j.energie_max
        for unite in j.exposition:
            unite.peut_attaquer = True
        j.cartes_jouees_ce_tour = 0
        for _ in range(2):
            if len(j.main) >= 10:
                break
            carte = j.piocher()
            if carte:
                j.main.append(carte)
        self.log(f"— Tour {self.tour} (année {self.annee()}) —")
        self.msg("À vous de jouer : cliquez une carte de votre main.")

    def log(self, texte):
        self.journal.configure(state="normal")
        self.journal.insert("end", texte + "\n")
        self.journal.see("end")
        self.journal.configure(state="disabled")

    def msg(self, texte):
        self.statut.configure(text=texte)

    # --------------------------------------------------------- dessin
    def zone(self, x1, y1, x2, y2, kind, i):
        self.zones.append((x1, y1, x2, y2, kind, i))

    def dessiner(self):
        c = self.canvas
        c.delete("all")
        self.zones = []
        j, ia = self.joueur, self.ia
        face_ciblable = self.attaquant is not None and not ia.exposition

        # Barre de l'IA (cliquable pour l'attaque directe)
        c.create_rectangle(10, Y_IA_BAR, LARGEUR - 10, Y_IA_BAR + 32,
                           fill="#3a1a24" if face_ciblable else "#17243b",
                           outline="#ff7a7a" if face_ciblable else "#405675", width=2)
        texte = (f"IA du musée — {ia.points_vie} PV   |   main : {len(ia.main)}   |   "
                 f"pioche : {len(ia.deck)}")
        if face_ciblable:
            texte += "   >>> CLIQUEZ ICI POUR ATTAQUER DIRECTEMENT <<<"
        c.create_text(LARGEUR / 2, Y_IA_BAR + 16, text=texte, fill="#fff4d2",
                      font=("TkDefaultFont", 12, "bold"))
        self.zone(10, Y_IA_BAR, LARGEUR - 10, Y_IA_BAR + 32, "face", 0)

        self.dessiner_exposition(ia, Y_IA_BOARD, "enemy")

        # Barre d'infos du joueur
        c.create_text(
            LARGEUR / 2, Y_INFO + 14,
            text=(f"Vous — {j.points_vie} PV   |   énergie {j.energie}/{j.energie_max}   |   "
                  f"cartes jouées {j.cartes_jouees_ce_tour}/2   |   "
                  f"tour {self.tour} — année {self.annee()}"),
            fill="#54e6d0", font=("TkDefaultFont", 12, "bold"))
        self.dessiner_exposition(j, Y_MON_BOARD, "mine")

        # Main
        for i, carte in enumerate(j.main):
            x = 12 + i * (HAND_W + HAND_GAP)
            sel_couleur = "#54e6d0"
            selected = False
            if self.mode == "invocation":
                if ("main", i) in self.sacrifices:
                    selected, sel_couleur = True, "#ff5c5c"
            draw_card(c, carte, x, Y_HAND, HAND_W, HAND_H, selected=selected,
                      style=style(carte.rarete, sel_couleur), tag=f"main-{i}")
            if self.mode == "normal" and carte.cout > j.energie:
                c.create_rectangle(x, Y_HAND, x + HAND_W, Y_HAND + HAND_H,
                                   fill="black", stipple="gray50", outline="")
            if self.mode == "invocation" and ("main", i) in self.sacrifices:
                self.etiquette(x, Y_HAND, HAND_W, HAND_H, "SACRIFICE", "#ff5c5c")
            self.zone(x, Y_HAND, x + HAND_W, Y_HAND + HAND_H, "hand", i)
        if not j.main:
            c.create_text(LARGEUR / 2, Y_HAND + 80, text="Votre main est vide.",
                          fill="white", font=("TkDefaultFont", 14))

        if self.fin:
            c.create_rectangle(0, 200, LARGEUR, 400, fill="black", stipple="gray50", outline="")
            gagne = ia.points_vie <= 0
            c.create_text(LARGEUR / 2, 280,
                          text="VICTOIRE ! Archives préservées." if gagne
                          else "DÉFAITE... L'IA a pris le contrôle.",
                          fill="#82e0a1" if gagne else "#ff7a7a",
                          font=("TkDefaultFont", 30, "bold"))
            c.create_text(LARGEUR / 2, 330, text="Cliquez sur « Nouvelle partie » pour rejouer.",
                          fill="white", font=("TkDefaultFont", 14))
        self.maj_boutons()

    def etiquette(self, x, y, w, h, texte, couleur):
        cy = y + int(h * 0.25) + int(h * 0.37) // 2
        c = self.canvas
        c.create_rectangle(x + 8, cy - 12, x + w - 8, cy + 12, fill="#17243b",
                           outline=couleur, width=1)
        c.create_text(x + w / 2, cy, text=texte, fill=couleur,
                      font=("TkDefaultFont", 10, "bold"))

    def dessiner_exposition(self, joueur, y, camp):
        c = self.canvas
        x0 = (LARGEUR - 4 * BOARD_W - 3 * BOARD_GAP) // 2
        for slot in range(4):
            x = x0 + slot * (BOARD_W + BOARD_GAP)
            if slot >= len(joueur.exposition):
                c.create_rectangle(x, y, x + BOARD_W, y + BOARD_H, outline="#405675",
                                   dash=(4, 4))
                c.create_text(x + BOARD_W / 2, y + BOARD_H / 2, text="emplacement libre",
                              fill="#405675")
                continue
            unite = joueur.exposition[slot]
            carte = replace(unite.carte, vie=unite.vie)
            selected, couleur = False, "#54e6d0"
            if camp == "mine":
                if unite is self.attaquant:
                    selected = True
                elif self.mode == "invocation" and ("expo", slot) in self.sacrifices:
                    selected, couleur = True, "#ff5c5c"
            elif self.attaquant is not None:
                selected, couleur = True, "#ff5c5c"   # cible possible
            if not unite.visible:
                draw_card_back(c, x, y, BOARD_W, BOARD_H, tag=f"{camp}-{slot}")
                if selected:
                    c.create_rectangle(x, y, x + BOARD_W, y + BOARD_H,
                                       outline=couleur, width=4, tags=(f"{camp}-{slot}",))
            else:
                draw_card(c, carte, x, y, BOARD_W, BOARD_H, selected=selected,
                          style=style(unite.carte.rarete, couleur), tag=f"{camp}-{slot}")
            if camp == "mine":
                if self.mode == "invocation" and ("expo", slot) in self.sacrifices:
                    self.etiquette(x, y, BOARD_W, BOARD_H, "SACRIFICE", "#ff5c5c")
                elif unite.peut_attaquer:
                    self.etiquette(x, y, BOARD_W, BOARD_H, "PRÊTE", "#82e0a1")
                else:
                    self.etiquette(x, y, BOARD_W, BOARD_H, "ÉPUISÉE", "#a9bad1")
            self.zone(x, y, x + BOARD_W, y + BOARD_H, camp, slot)

    def maj_boutons(self):
        self.btn_confirmer.pack_forget()
        self.btn_annuler.pack_forget()
        self.btn_invoquer.configure(state="disabled" if self.fin else "normal")
        if self.mode == "invocation":
            self.btn_confirmer.pack(side="left", padx=8)
        if self.mode == "invocation" or self.attaquant is not None:
            self.btn_annuler.pack(side="left")
        self.btn_fin.configure(state="disabled" if self.fin else "normal")

    # ------------------------------------------------------- entrées
    def on_click(self, event):
        if self.fin:
            return
        for x1, y1, x2, y2, kind, i in reversed(self.zones):
            if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                self.clic(kind, i)
                break
        self.dessiner()

    def annuler(self):
        self.reinitialiser_selection()
        self.msg("Sélection annulée.")
        self.dessiner()

    def clic(self, kind, i):
        j, ia = self.joueur, self.ia
        if self.mode == "invocation":
            if kind == "hand":
                self.basculer_sacrifice(("main", i))
            elif kind == "mine":
                self.basculer_sacrifice(("expo", i))
            return
        if kind == "hand":
            carte = j.main[i]
            self.exposer(i)
        elif kind == "mine":
            unite = j.exposition[i]
            if not unite.visible:
                unite.visible = True
                self.log(f"Vous révélez {unite.carte.nom}.")
                self.msg(f"{unite.carte.nom} est révélée.")
            elif not unite.peut_attaquer:
                self.msg("Cette œuvre a déjà attaqué ce tour (épuisée).")
            elif self.attaquant is unite:
                self.attaquant = None
                self.msg("Attaque annulée.")
            else:
                self.attaquant = unite
                self.msg("Cliquez sur une œuvre adverse (rouge)"
                         + (" ou sur la barre de l'IA." if not ia.exposition else "."))
        elif kind == "enemy":
            if self.attaquant is None:
                self.msg("Sélectionnez d'abord une de vos œuvres PRÊTES.")
            else:
                self.attaquer(ia.exposition[i])
        elif kind == "face":
            if self.attaquant is None:
                self.msg("Sélectionnez d'abord une de vos œuvres PRÊTES.")
            elif ia.exposition:
                self.msg("Détruisez d'abord les œuvres adverses.")
            else:
                self.attaquer(None)

    # ------------------------------------------------------- actions
    def exposer(self, i):
        j = self.joueur
        carte = j.main[i]
        if j.cartes_jouees_ce_tour >= 2:
            self.msg("Vous avez déjà exposé/invoqué 2 cartes ce tour.")
        elif len(j.exposition) >= 4:
            self.msg("Votre exposition est complète (4 cartes maximum).")
        elif carte.cout > j.energie:
            self.msg(f"Pas assez d'énergie ({carte.cout} requis, {j.energie} disponible).")
        else:
            face_visible = messagebox.askyesnocancel(
                "Position de la carte",
                f"Poser {carte.nom} face visible ?\nOui : face visible · Non : face cachée",
                parent=self.root,
            )
            if face_visible is None:
                return
            j.energie -= carte.cout
            j.main.pop(i)
            j.exposition.append(Unite(carte, carte.vie, True, face_visible))
            j.cartes_jouees_ce_tour += 1
            self.log(f"Vous posez {carte.nom} face {'visible' if face_visible else 'cachée'}.")
            self.msg(f"{carte.nom} posée face {'visible' if face_visible else 'cachée'}.")

    def bornes_sacrifice(self):
        nombre = 2 if self.invoc_cible.rarete == "Légendaire" else 3
        return nombre, nombre

    def choisir_invocation(self):
        if self.fin or self.mode == "invocation":
            return
        options = self.joueur.invocables
        if not options:
            self.msg("Toutes les cartes spéciales ont déjà été invoquées.")
            return
        menu = "\n".join(
            f"{i + 1}. {carte.nom} ({carte.rarete}) — ATQ {carte.attaque}, PV {carte.vie}"
            for i, carte in enumerate(options)
        )
        choix = simpledialog.askinteger(
            "Invocation", f"Choisissez une carte à invoquer :\n{menu}",
            parent=self.root, minvalue=1, maxvalue=len(options),
        )
        if choix is not None:
            self.demarrer_invocation(options[choix - 1])

    def demarrer_invocation(self, carte):
        j = self.joueur
        if j.cartes_jouees_ce_tour >= 2:
            self.msg("Vous avez déjà exposé/invoqué 2 cartes ce tour.")
            return
        nombre = 2 if carte.rarete == "Légendaire" else 3
        if len(j.main) + len(j.exposition) < nombre:
            self.msg(f"Il faut sacrifier {nombre} cartes : vous n'en avez pas assez.")
            return
        self.mode, self.invoc_cible, self.sacrifices = "invocation", carte, set()
        self.msg_invocation()

    def msg_invocation(self):
        mn, mx = self.bornes_sacrifice()
        carte = self.invoc_cible
        self.msg(f"Invocation de {carte.nom} : cliquez exactement {mn} cartes à sacrifier "
                 f"(main ou exposition) — sélection : {len(self.sacrifices)}.")

    def basculer_sacrifice(self, cle):
        _, mx = self.bornes_sacrifice()
        if cle in self.sacrifices:
            self.sacrifices.discard(cle)
        elif len(self.sacrifices) >= mx:
            self.msg(f"Maximum {mx} sacrifices pour cette carte.")
            return
        else:
            self.sacrifices.add(cle)
        self.msg_invocation()

    def confirmer_invocation(self):
        if self.mode != "invocation":
            return
        j = self.joueur
        mn, mx = self.bornes_sacrifice()
        if not mn <= len(self.sacrifices) <= mx:
            self.msg(f"Sélectionnez exactement {mn} cartes à sacrifier "
                     f"(actuellement {len(self.sacrifices)}).")
            return
        idx_main = [i for t, i in self.sacrifices if t == "main"]
        idx_expo = [i for t, i in self.sacrifices if t == "expo"]
        if len(j.exposition) - len(idx_expo) >= 4:
            self.msg("Exposition pleine : sacrifiez au moins une œuvre exposée.")
            return
        face_visible = messagebox.askyesnocancel(
            "Position de la carte",
            f"Invoquer {self.invoc_cible.nom} face visible ?\nOui : visible · Non : cachée",
            parent=self.root,
        )
        if face_visible is None:
            return
        cible = self.invoc_cible
        for i in sorted(idx_main, reverse=True):
            carte = j.main.pop(i)
            self.log(f"{carte.nom} est sacrifiée (main).")
        for i in sorted(idx_expo, reverse=True):
            self.log(f"{j.exposition.pop(i).carte.nom} est sacrifiée (exposition).")
        j.exposition.append(Unite(cible, cible.vie, True, face_visible))
        j.invocables.remove(cible)
        j.cartes_jouees_ce_tour += 1
        self.log(f"Invocation réussie : {cible.nom} ({cible.rarete.lower()}) !")
        self.reinitialiser_selection()
        self.msg(f"{cible.nom} invoquée face {'visible' if face_visible else 'cachée'}.")
        self.dessiner()

    def attaquer(self, defense):
        j, ia = self.joueur, self.ia
        att = self.attaquant
        att.peut_attaquer = False
        att.visible = True
        self.attaquant = None
        if defense is None:
            ia.points_vie -= att.carte.attaque
            self.log(f"{att.carte.nom} attaque directement : l'IA perd {att.carte.attaque} PV.")
            self.msg(f"Attaque directe : -{att.carte.attaque} PV pour l'IA.")
        else:
            defense.vie -= att.carte.attaque
            if not defense.visible:
                defense.visible = True
                self.log(f"La carte cachée était {defense.carte.nom} !")
            att.vie -= defense.carte.attaque
            self.log(f"{att.carte.nom} attaque {defense.carte.nom} : "
                     f"-{att.carte.attaque} PV pour l'adversaire, "
                     f"-{defense.carte.attaque} PV pour elle.")
            if defense.vie <= 0:
                ia.exposition.remove(defense)
                self.log(f"{defense.carte.nom} (IA) rejoint les archives !")
            if att.vie <= 0:
                j.exposition.remove(att)
                self.log(f"{att.carte.nom} est détruite !")
            self.msg("Combat résolu.")
        if ia.points_vie <= 0:
            self.terminer(True)

    def terminer(self, victoire):
        self.fin = True
        self.reinitialiser_selection()
        self.log("VICTOIRE ! Vous avez préservé les archives du musée." if victoire
                 else "DÉFAITE… L'IA a pris le contrôle des expositions.")
        self.msg("Partie terminée.")

    def fin_du_tour(self):
        if self.fin:
            return
        self.reinitialiser_selection()
        self.log("— Tour de l'IA —")
        tampon = io.StringIO()
        with contextlib.redirect_stdout(tampon):
            jouer_tour_ia(self.ia, self.joueur)
        for ligne in tampon.getvalue().splitlines():
            self.log(ligne)
        if self.joueur.points_vie <= 0:
            self.terminer(False)
        else:
            self.debut_tour()
        self.dessiner()


def main():
    root = tk.Tk()
    JeuGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
