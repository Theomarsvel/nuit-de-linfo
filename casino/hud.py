"""Small Canvas HUD widgets for the Musée du Futur card game."""

from __future__ import annotations

from typing import Any


def draw_hud(
    canvas: Any,
    player: Any,
    *,
    x: int,
    y: int,
    width: int,
    height: int = 32,
    title: str,
    accent: str,
    extra: str = "",
    highlighted: bool = False,
    tag: str = "hud",
    pioches: int | None = None,
) -> None:
    """Draw PV, energy, hand and deck information for one player."""
    max_pv = 100
    bg = "#321e29" if highlighted else "#111b30"
    outline = "#ff7a7a" if highlighted else accent
    text_color = "#fff4d2"
    mid_y = y + height / 2

    canvas.create_rectangle(
        x, y, x + width, y + height,
        fill=bg, outline=outline, width=2, tags=(tag,),
    )
    canvas.create_text(
        x + 14, mid_y, text=title.upper(), anchor="w",
        fill=accent, font=("TkDefaultFont", 10, "bold"), tags=(tag,),
    )

    pv = max(0, int(player.points_vie))
    canvas.create_text(
        x + 190, mid_y, text=f"PV {pv}", anchor="w",
        fill=text_color, font=("TkDefaultFont", 10, "bold"), tags=(tag,),
    )
    bar_x, bar_width = x + 244, 142
    bar_y, bar_height = y + 9, max(8, height - 18)
    canvas.create_rectangle(
        bar_x, bar_y, bar_x + bar_width, bar_y + bar_height,
        fill="#263349", outline="#52627a", tags=(tag,),
    )
    fill_width = bar_width * min(pv, max_pv) / max_pv
    if fill_width:
        hp_color = "#e45c68" if pv <= 25 else "#5bd18b"
        canvas.create_rectangle(
            bar_x, bar_y, bar_x + fill_width, bar_y + bar_height,
            fill=hp_color, outline="", tags=(tag,),
        )

    energy_max = max(0, min(10, int(player.energie_max)))
    energy = max(0, min(energy_max, int(player.energie)))
    canvas.create_text(
        x + 410, mid_y, text=f"ÉNERGIE {energy}/{energy_max}", anchor="w",
        fill=text_color, font=("TkDefaultFont", 9, "bold"), tags=(tag,),
    )
    pips_x = x + 515
    pip_size, pip_gap = 9, 5
    for index in range(10):
        active = index < energy
        available = index < energy_max
        color = accent if active else ("#34465f" if available else "#1b2639")
        canvas.create_oval(
            pips_x + index * (pip_size + pip_gap), mid_y - pip_size / 2,
            pips_x + index * (pip_size + pip_gap) + pip_size,
            mid_y + pip_size / 2,
            fill=color, outline=accent if available else "#34465f",
            width=1, tags=(tag,),
        )

    canvas.create_text(
        x + 690, mid_y,
        text=f"MAIN {len(player.main)}   ·   PIOCHE {len(player.deck) if pioches is None else pioches}",
        anchor="w", fill=text_color, font=("TkDefaultFont", 9), tags=(tag,),
    )
    if extra:
        canvas.create_text(
            x + width - 12, mid_y, text=extra, anchor="e",
            fill="#ff9a9a" if highlighted else accent,
            font=("TkDefaultFont", 9, "bold"), tags=(tag,),
        )
