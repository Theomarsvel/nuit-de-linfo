"""Reusable Tkinter card layout for the Musée du Futur TCG.

Import ``draw_card`` from this file and pass it a ``Carte`` from ``tcg.py``:

    from tcg_card_layout import draw_card
    draw_card(canvas, carte, 30, 30)

This module does not start a window or change the console game when imported.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, Optional
import tkinter as tk


@dataclass(frozen=True)
class CardStyle:
    """Colors and sizing for the rendered card."""

    background: str = "#17243b"
    border: str = "#d8b76a"
    title: str = "#fff4d2"
    text: str = "#e5edf8"
    muted: str = "#a9bad1"
    accent: str = "#54e6d0"
    selected_border: str = "#54e6d0"
    radius: int = 14


@dataclass(frozen=True)
class CardRect:
    """A card's position and size on a Tkinter canvas."""

    x: int
    y: int
    width: int = 220
    height: int = 310


def _rounded_rectangle(canvas: tk.Canvas, x1: float, y1: float,
                       x2: float, y2: float, radius: float, **kwargs: Any) -> int:
    """Draw a rounded rectangle using only Tkinter canvas primitives."""
    radius = max(0, min(radius, (x2 - x1) / 2, (y2 - y1) / 2))
    points = [
        x1 + radius, y1, x2 - radius, y1, x2, y1,
        x2, y1 + radius, x2, y2 - radius, x2, y2,
        x2 - radius, y2, x1 + radius, y2, x1, y2,
        x1, y2 - radius, x1, y1 + radius, x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, splinesteps=12, **kwargs)


def draw_card(
    canvas: tk.Canvas,
    card: Any,
    x: int,
    y: int,
    width: int = 220,
    height: int = 310,
    *,
    selected: bool = False,
    style: Optional[CardStyle] = None,
    tag: str = "tcg-card",
) -> CardRect:
    """Draw one existing ``Carte`` object on ``canvas`` and return its bounds.

    Expects the fields already defined in tcg.py: nom, annee, cout, attaque,
    vie, categorie, and description. Coordinates are the card's top-left corner.
    """
    style = style or CardStyle()
    x2, y2 = x + width, y + height
    pad = max(10, int(width * 0.07))
    border = style.selected_border if selected else style.border
    line_width = 4 if selected else 2
    canvas_width = max(1, width - 2 * pad)
    title_font = max(11, int(width * 0.085))
    body_font = max(9, int(width * 0.055))
    small_font = max(8, int(width * 0.045))

    _rounded_rectangle(
        canvas, x, y, x2, y2, style.radius,
        fill=style.background, outline=border, width=line_width, tags=(tag,),
    )

    # Header: title, historical year, and energy cost.
    canvas.create_text(
        x + pad, y + pad, text=str(card.nom), anchor="nw", width=canvas_width - 38,
        fill=style.title, font=("TkDefaultFont", title_font, "bold"), tags=(tag,),
    )
    canvas.create_oval(
        x2 - pad - 30, y + pad - 2, x2 - pad, y + pad + 28,
        fill="#263a59", outline=style.accent, width=2, tags=(tag,),
    )
    canvas.create_text(
        x2 - pad - 15, y + pad + 13, text=str(card.cout), fill=style.accent,
        font=("TkDefaultFont", body_font, "bold"), tags=(tag,),
    )
    canvas.create_text(
        x + pad, y + pad + 34,
        text=f"{card.annee}  •  {card.categorie}  •  {getattr(card, 'rarete', 'Commune')}",
        anchor="nw", width=canvas_width, fill=style.muted,
        font=("TkDefaultFont", small_font), tags=(tag,),
    )

    # Illustration window placeholder, ready to replace with an image item.
    art_top = y + int(height * 0.25)
    art_bottom = y + int(height * 0.62)
    _rounded_rectangle(
        canvas, x + pad, art_top, x2 - pad, art_bottom, 8,
        fill="#223653", outline="#405675", width=1, tags=(tag,),
    )
    canvas.create_text(
        x + width / 2, (art_top + art_bottom) / 2,
        text="ILLUSTRATION", fill="#6f84a3",
        font=("TkDefaultFont", small_font, "bold"), tags=(tag,),
    )

    # Description and bottom combat stats.
    desc_top = art_bottom + max(8, int(height * 0.035))
    stats_top = y2 - pad - 31
    canvas.create_text(
        x + pad, desc_top, text=str(card.description), anchor="nw",
        width=canvas_width, fill=style.text,
        font=("TkDefaultFont", body_font), tags=(tag,),
    )
    canvas.create_line(
        x + pad, stats_top - 7, x2 - pad, stats_top - 7,
        fill="#405675", width=1, tags=(tag,),
    )
    canvas.create_text(
        x + pad, stats_top, text=f"ATQ  {card.attaque}", anchor="nw",
        fill="#ffc978", font=("TkDefaultFont", body_font, "bold"), tags=(tag,),
    )
    canvas.create_text(
        x2 - pad, stats_top, text=f"PV  {card.vie}", anchor="ne",
        fill="#82e0a1", font=("TkDefaultFont", body_font, "bold"), tags=(tag,),
    )
    return CardRect(x, y, width, height)


def draw_hand(
    canvas: tk.Canvas,
    cards: Iterable[Any],
    x: int = 20,
    y: int = 20,
    *,
    card_width: int = 190,
    card_height: int = 270,
    gap: int = 18,
    selected_index: Optional[int] = None,
    style: Optional[CardStyle] = None,
) -> list[CardRect]:
    """Draw a row of cards (for example ``joueur.main``) on a canvas."""
    bounds = []
    for index, card in enumerate(cards):
        bounds.append(draw_card(
            canvas, card, x + index * (card_width + gap), y,
            card_width, card_height, selected=index == selected_index,
            style=style, tag=f"tcg-card-{index}",
        ))
    return bounds
