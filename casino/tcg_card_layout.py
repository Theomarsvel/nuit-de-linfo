"""Reusable Tkinter card layout for the Musée du Futur TCG.

Card fronts use matching artwork from ``images casino/`` when available;
card backs continue to use ``assets/backcard.png``.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import ceil
from pathlib import Path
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


_IMAGE_CACHE: dict[tuple[str, str, int, int], tk.PhotoImage] = {}
_ART_IMAGE_CACHE: dict[tuple[str, str, int, int], tk.PhotoImage] = {}

_CARD_ART = {
    "Smartphone": "smartphonejpeg.jpeg",
    "Lecteur MP3": "mp3.jpeg",
    "Wi-Fi public": "wifi.jpeg",
    "Écran tactile": "ecran tactile.jpeg",
    "Cloud": "cloud.jpeg",
    "Robot domestique": "Robot domestique.jpeg",
    "Impression 3D": "impression 3d.jpeg",
    "Deep learning": "deep learning .jpeg",
    "Réalité virtuelle": "réalité virtuelle.jpeg",
    "Véhicule autonome": "véhicule.jpeg",
    "IA générative": "ia generative.jpeg",
    "Calcul quantique": "calcul quantique.jpeg",
    "Jumeau numérique": "Jumeau Numérique.jpeg",
    "Interface cerveau-machine": "cerveau-machine.jpeg",
    "Réseau post-quantique": "reseau-post-quantique.jpeg",
    "Archiviste artificiel": "archive artificielle.jpeg",
    "Musée vivant": "musé vivant.jpeg",
}


def _card_image(filename: str, width: int, height: int,
                master: Optional[tk.Misc] = None) -> Optional[tk.PhotoImage]:
    """Load and fit a PNG to a canvas card, using Pillow when available."""
    path = Path(__file__).resolve().parent / "assets" / filename
    if not path.is_file() or width <= 0 or height <= 0:
        return None

    root_key = str(master.winfo_toplevel()) if master is not None else "default"
    key = (root_key, str(path), width, height)
    if key in _IMAGE_CACHE:
        return _IMAGE_CACHE[key]

    try:
        try:
            from PIL import Image, ImageOps, ImageTk

            with Image.open(path) as source:
                image = ImageOps.fit(
                    source.convert("RGBA"), (width, height),
                    method=Image.Resampling.LANCZOS,
                )
                photo = ImageTk.PhotoImage(image, master=master)
        except ImportError:
            original = tk.PhotoImage(file=str(path), master=master)
            factor = max(1, ceil(max(original.width() / width,
                                     original.height() / height)))
            photo = original.subsample(factor, factor)
    except (OSError, tk.TclError):
        return None

    _IMAGE_CACHE[key] = photo
    return photo


def _draw_asset(canvas: tk.Canvas, filename: str, x: int, y: int,
                width: int, height: int, tag: str) -> None:
    image = _card_image(filename, width, height, master=canvas)
    if image is not None:
        canvas.create_image(x + width / 2, y + height / 2, image=image,
                            tags=(tag,))


def _draw_card_art(canvas: tk.Canvas, card: Any, x: int, y: int,
                   width: int, height: int, tag: str) -> None:
    """Draw a card-specific image on the face, leaving its back untouched."""
    filename = _CARD_ART.get(str(getattr(card, "nom", "")))
    if not filename or width <= 0 or height <= 0:
        return
    path = Path(__file__).resolve().parent / "images casino" / filename
    if not path.is_file():
        return
    key = (str(canvas.winfo_toplevel()), str(path), width, height)
    image = _ART_IMAGE_CACHE.get(key)
    if image is None:
        try:
            from PIL import Image, ImageOps, ImageTk

            with Image.open(path) as source:
                fitted = ImageOps.fit(
                    source.convert("RGB"), (width, height),
                    method=Image.Resampling.LANCZOS,
                )
                image = ImageTk.PhotoImage(fitted, master=canvas)
        except (ImportError, OSError, tk.TclError):
            return
        _ART_IMAGE_CACHE[key] = image
    canvas.create_image(x + width / 2, y + height / 2, image=image, tags=(tag,))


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
    """Draw one existing ``Carte`` object on ``canvas`` and return its bounds."""
    style = style or CardStyle()
    x2, y2 = x + width, y + height
    pad = max(10, int(width * 0.07))
    border = style.selected_border if selected else style.border
    line_width = 4 if selected else 2
    canvas_width = max(1, width - 2 * pad)
    title_font = max(11, int(width * 0.085))
    body_font = max(9, int(width * 0.055))

    _rounded_rectangle(
        canvas, x, y, x2, y2, style.radius,
        fill=style.background, outline="", tags=(tag,),
    )
    _draw_asset(canvas, "frontcard.png", x + 2, y + 2,
                max(1, width - 4), max(1, height - 4), tag)
    art_x = x + pad
    art_y = y + pad + 25
    art_width = max(1, width - 2 * pad)
    art_height = max(1, min(int(height * 0.48), y2 - pad - 38 - art_y))
    _draw_card_art(canvas, card, art_x, art_y, art_width, art_height, tag)
    _rounded_rectangle(
        canvas, x, y, x2, y2, style.radius,
        fill="", outline=border, width=line_width, tags=(tag,),
    )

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
    stats_top = y2 - pad - 31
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


def draw_card_back(
    canvas: tk.Canvas,
    x: int,
    y: int,
    width: int = 48,
    height: int = 68,
    *,
    tag: str = "tcg-card-back",
) -> CardRect:
    """Draw a face-down card using ``backcard.png`` (or a simple fallback)."""
    _rounded_rectangle(canvas, x, y, x + width, y + height, 7,
                       fill="#17243b", outline="#54e6d0", width=2,
                       tags=(tag,))
    _draw_asset(canvas, "backcard.png", x + 2, y + 2,
                max(1, width - 4), max(1, height - 4), tag)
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
