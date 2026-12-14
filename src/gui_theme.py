"""Theme desktop CS2 Skin Changer — ChiTieuPro-inspired glass / indigo (Tkinter)."""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import ttk

# ── Palette (khớp web ChiTieuPro dark) ─────────────────────────────────────
BG = "#040508"
BG_PANEL = "#0a0c12"
BG_CARD = "#111420"
BG_ELEVATED = "#151828"
BG_HOVER = "#1a1f30"
BG_INPUT = "#06080c"
BG_ROW_ALT = "#0c0f18"

ACCENT = "#6366f1"
ACCENT_HOVER = "#818cf8"
ACCENT_DIM = "#4f46e5"
ACCENT_CT = "#38bdf8"
ACCENT_T = "#fbbf24"

TEXT = "#f8fafc"
TEXT_DIM = "#e2e8f0"
TEXT_MUTED = "#94a3b8"

BORDER = "#1d2433"
BORDER_FOCUS = "#6366f1"

SUCCESS = "#34d399"
DANGER = "#f87171"
WARN = "#fbbf24"
WARN_BG = "#221018"
WARN_BORDER = "#4a2830"

LOG_BG = "#030406"
LOG_INFO = "#93c5fd"
LOG_WARN = "#fbbf24"
LOG_ERROR = "#fca5a5"
LOG_DEBUG = "#64748b"

FONT_UI = ("Segoe UI", 10)
FONT_UI_SM = ("Segoe UI", 9)
FONT_UI_XS = ("Segoe UI", 8)
FONT_TITLE = ("Segoe UI", 14, "bold")
FONT_HEADING = ("Segoe UI", 10, "bold")
FONT_MONO = ("Cascadia Mono", 9)
FONT_MONO_SM = ("Consolas", 8)

PAD = 10
PAD_SM = 6


def enable_dpi() -> None:
    if sys.platform != "win32":
        return
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:  # noqa: BLE001
        pass


def apply(root: tk.Tk) -> ttk.Style:
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    root.configure(bg=BG)

    # Base
    style.configure(
        ".",
        background=BG,
        foreground=TEXT,
        fieldbackground=BG_INPUT,
        bordercolor=BORDER,
        lightcolor=BORDER,
        darkcolor=BORDER,
        troughcolor=BG_PANEL,
        focuscolor=ACCENT,
    )
    style.configure("TFrame", background=BG)
    style.configure("Panel.TFrame", background=BG_PANEL)
    style.configure("Card.TFrame", background=BG_CARD)
    style.configure("Elevated.TFrame", background=BG_ELEVATED)

    # Labels
    style.configure("TLabel", background=BG, foreground=TEXT, font=FONT_UI)
    style.configure("Panel.TLabel", background=BG_PANEL, foreground=TEXT, font=FONT_UI)
    style.configure("Card.TLabel", background=BG_CARD, foreground=TEXT, font=FONT_UI)
    style.configure("Dim.TLabel", background=BG, foreground=TEXT_DIM, font=FONT_UI_SM)
    style.configure("PanelDim.TLabel", background=BG_PANEL, foreground=TEXT_DIM, font=FONT_UI_SM)
    style.configure("CardDim.TLabel", background=BG_CARD, foreground=TEXT_DIM, font=FONT_UI_SM)
    style.configure("Muted.TLabel", background=BG, foreground=TEXT_MUTED, font=FONT_UI_XS)
    style.configure("Title.TLabel", background=BG_PANEL, foreground=TEXT, font=FONT_TITLE)
    style.configure("Heading.TLabel", background=BG_CARD, foreground=TEXT, font=FONT_HEADING)
    style.configure("Accent.TLabel", background=BG_CARD, foreground=ACCENT, font=FONT_HEADING)
    style.configure("CT.TLabel", background=BG_CARD, foreground=ACCENT_CT, font=FONT_HEADING)
    style.configure("T.TLabel", background=BG_CARD, foreground=ACCENT_T, font=FONT_HEADING)
    style.configure("Success.TLabel", background=BG_PANEL, foreground=SUCCESS, font=FONT_UI_SM)
    style.configure("Warn.TLabel", background=WARN_BG, foreground="#ffb4b4", font=FONT_UI_XS)

    # Buttons
    style.configure(
        "TButton",
        background=BG_ELEVATED,
        foreground=TEXT,
        bordercolor=BORDER,
        focusthickness=0,
        padding=(12, 7),
        font=FONT_UI_SM,
    )
    style.map(
        "TButton",
        background=[("active", BG_HOVER), ("pressed", BG_CARD)],
        foreground=[("disabled", TEXT_MUTED)],
    )

    style.configure(
        "Ghost.TButton",
        background=BG_CARD,
        foreground=TEXT_DIM,
        padding=(10, 6),
        font=FONT_UI_SM,
    )
    style.map("Ghost.TButton", background=[("active", BG_HOVER)], foreground=[("active", TEXT)])

    style.configure(
        "Accent.TButton",
        background=ACCENT,
        foreground="#ffffff",
        bordercolor=ACCENT_DIM,
        padding=(12, 8),
        font=("Segoe UI", 10, "bold"),
    )
    style.map(
        "Accent.TButton",
        background=[("active", ACCENT_HOVER), ("pressed", ACCENT_DIM)],
        foreground=[("disabled", "#64748b")],
    )

    style.configure(
        "Danger.TButton",
        background="#3d1f24",
        foreground="#ffb4b4",
        bordercolor=DANGER,
        padding=(10, 6),
        font=FONT_UI_SM,
    )
    style.map("Danger.TButton", background=[("active", "#4d2830")])

    # Notebook / tabs
    style.configure("TNotebook", background=BG_CARD, borderwidth=0, tabmargins=(0, 0, 0, 0))
    style.configure(
        "TNotebook.Tab",
        background=BG_PANEL,
        foreground=TEXT_DIM,
        padding=(16, 9),
        font=("Segoe UI", 9, "bold"),
        borderwidth=0,
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", BG_ELEVATED)],
        foreground=[("selected", ACCENT)],
        expand=[("selected", [1, 1, 1, 0])],
    )

    # Treeview
    style.configure(
        "Treeview",
        background=BG_INPUT,
        foreground=TEXT,
        fieldbackground=BG_INPUT,
        rowheight=26,
        borderwidth=0,
        font=FONT_UI_SM,
    )
    style.configure(
        "Treeview.Heading",
        background=BG_ELEVATED,
        foreground=TEXT_DIM,
        font=("Segoe UI", 9, "bold"),
        relief="flat",
        borderwidth=0,
    )
    style.map(
        "Treeview",
        background=[("selected", "#2a3a52")],
        foreground=[("selected", ACCENT)],
    )

    # Inputs
    style.configure(
        "TEntry",
        fieldbackground=BG_INPUT,
        foreground=TEXT,
        insertcolor=TEXT,
        bordercolor=BORDER,
        padding=6,
        font=FONT_UI_SM,
    )
    style.configure("TCheckbutton", background=BG_CARD, foreground=TEXT_DIM, font=FONT_UI_SM)
    style.configure("Panel.TCheckbutton", background=BG_PANEL, foreground=TEXT_DIM, font=FONT_UI_SM)
    style.map(
        "TCheckbutton",
        background=[("active", BG_CARD)],
        foreground=[("active", TEXT)],
    )
    style.map(
        "Panel.TCheckbutton",
        background=[("active", BG_PANEL)],
        foreground=[("active", TEXT)],
    )

    # Label frames → card sections
    style.configure(
        "Card.TLabelframe",
        background=BG_CARD,
        foreground=TEXT_DIM,
        bordercolor=BORDER,
        relief="flat",
        borderwidth=1,
    )
    style.configure(
        "Card.TLabelframe.Label",
        background=BG_CARD,
        foreground=TEXT_DIM,
        font=("Segoe UI", 9, "bold"),
    )
    style.configure(
        "Panel.TLabelframe",
        background=BG_PANEL,
        foreground=TEXT_DIM,
        bordercolor=BORDER,
        relief="flat",
        borderwidth=1,
    )
    style.configure(
        "Panel.TLabelframe.Label",
        background=BG_PANEL,
        foreground=TEXT_DIM,
        font=("Segoe UI", 9, "bold"),
    )

    # Scrollbars
    style.configure("Vertical.TScrollbar", background=BG_ELEVATED, troughcolor=BG_CARD, borderwidth=0, arrowsize=12)
    style.configure("Horizontal.TScrollbar", background=BG_ELEVATED, troughcolor=BG_CARD, borderwidth=0, arrowsize=12)

    # Panedwindow
    style.configure("TPanedwindow", background=BG)
    return style


def card_frame(
    parent: tk.Misc,
    *,
    title: str | None = None,
    padding: int = PAD,
    style_name: str = "Card.TFrame",
) -> tuple[ttk.Frame, ttk.Frame | None]:
    """Outer card shell + inner content area."""
    outer = ttk.Frame(parent, style=style_name, padding=padding)
    header = None
    if title:
        header = ttk.Label(outer, text=title, style="Heading.TLabel")
        header.pack(anchor="w", pady=(0, PAD_SM))
    body = ttk.Frame(outer, style=style_name)
    body.pack(fill="both", expand=True)
    return outer, body


def tk_card(parent: tk.Misc, *, bg: str = BG_CARD, padx: int = 0, pady: int = 0) -> tk.Frame:
    """Tk Frame with subtle border (for areas ttk can't style well)."""
    f = tk.Frame(
        parent,
        bg=bg,
        highlightbackground=BORDER,
        highlightthickness=1,
        padx=padx,
        pady=pady,
    )
    return f


def primary_button(parent: tk.Misc, text: str, command, *, state: str = "normal") -> tk.Button:
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        state=state,
        bg=ACCENT,
        fg="#1a1208",
        activebackground=ACCENT_HOVER,
        activeforeground="#1a1208",
        disabledforeground="#6a5a40",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=16,
        pady=9,
        cursor="hand2",
        borderwidth=0,
        highlightthickness=0,
    )
    bind_smooth_hover(btn, ACCENT, ACCENT_HOVER)
    return btn


def secondary_button(parent: tk.Misc, text: str, command) -> tk.Button:
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        bg=BG_ELEVATED,
        fg=TEXT,
        activebackground=BG_HOVER,
        activeforeground=TEXT,
        font=FONT_UI_SM,
        relief="flat",
        padx=12,
        pady=9,
        cursor="hand2",
        borderwidth=0,
        highlightthickness=1,
        highlightbackground=BORDER,
        highlightcolor=BORDER,
    )
    bind_smooth_hover(btn, BG_ELEVATED, BG_HOVER)
    return btn


def danger_button_colors(btn: tk.Button) -> None:
    btn.configure(bg=DANGER, fg="#ffffff", activebackground="#e05555", activeforeground="#ffffff")


def accent_button_colors(btn: tk.Button) -> None:
    btn.configure(bg=ACCENT, fg="#1a1208", activebackground=ACCENT_HOVER, activeforeground="#1a1208")


def bind_smooth_hover(btn: tk.Button, normal: str, hover: str) -> None:
    def _enabled() -> bool:
        return str(btn.cget("state")) != "disabled"

    def on_enter(_e: tk.Event) -> None:
        if _enabled():
            btn.configure(bg=hover)

    def on_leave(_e: tk.Event) -> None:
        if _enabled():
            btn.configure(bg=normal)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)


def style_tree(tree: ttk.Treeview) -> None:
    tree.tag_configure("odd", background=BG_INPUT)
    tree.tag_configure("even", background=BG_ROW_ALT)
    tree.tag_configure("skin", foreground=ACCENT)
    tree.tag_configure("empty", foreground=TEXT_MUTED)


def bind_tree_mousewheel(tree: ttk.Treeview) -> None:
    def _scroll(event: tk.Event) -> None:
        tree.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _bind(_event: tk.Event) -> None:
        tree.bind_all("<MouseWheel>", _scroll)

    def _unbind(_event: tk.Event) -> None:
        tree.unbind_all("<MouseWheel>")

    tree.bind("<Enter>", _bind)
    tree.bind("<Leave>", _unbind)
