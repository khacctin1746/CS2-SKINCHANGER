r"""GUI CS2 Skin Changer — ứng dụng desktop, loadout CT/T, theme tối."""

from __future__ import annotations

import json
import os
import sys
import threading
import time

# Cho phép chạy trực tiếp: python src/gui.py hoặc run.bat
_SRC = os.path.dirname(os.path.abspath(__file__))
if _SRC not in sys.path:
    sys.path.insert(0, _SRC)
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None  # type: ignore[misc, assignment]
    ImageTk = None  # type: ignore[misc, assignment]

import gui_theme as theme
import offsets as offsets_mod
from app_paths import app_root, config_path, setup_runtime
from config import resolve as resolve_config
from loadout_slots import (
    CT_SLOTS,
    SHARED_SLOTS,
    T_SLOTS,
    LoadoutSlot,
    absolute_asset_paths,
    default_asset_paths,
    is_glove_slot,
    is_knife_slot,
    loadout_to_skins,
    migrate_team_cosmetics,
    skins_to_loadout,
    slot_by_id,
)
from memory import Memory
from skin_changer import run as run_changer
from skins import SkinDatabase, SkinEntry
from textures import download_all, get_texture_path

_ROOT = str(app_root())
_DEFAULT_CONFIG = str(config_path())
_GAME_CSGO = r"D:\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo"

_WARNING = (
    "⚠ CHỈ dùng server riêng / offline. Không dùng matchmaking — nguy cơ VAC."
)


class SkinChangerGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.style = theme.apply(root)
        root.title("CS2 Skin Changer")
        root.geometry("1440x960")
        root.minsize(1180, 860)

        self.db: SkinDatabase | None = None
        self.search_results: list[SkinEntry] = []
        self.selected: list[dict] = []
        self.loadout: dict = {"ct": {}, "t": {}, "shared": {}}
        self._active_team = "ct"
        self._active_slot_id: str | None = None

        self.worker: threading.Thread | None = None
        self.stop_flag = threading.Event()
        self.mem: Memory | None = None
        self._preview_photo = None
        self._overlay_timer: str | None = None
        self._overlay_running = False
        self._overlay_last_ts = 0.0
        self._loadout_trees: dict[str, ttk.Treeview] = {}
        self._search_after: str | None = None
        self._pulse_on = False
        self._body_pane: ttk.Panedwindow | None = None
        self._left_split: ttk.Panedwindow | None = None
        self._log_frame: ttk.LabelFrame | None = None

        self._build_ui()
        self._load_db_async()

    def _build_ui(self) -> None:
        # ── Top bar ──────────────────────────────────────────────────────────
        topbar = theme.tk_card(self.root, bg=theme.BG_PANEL, padx=16, pady=12)
        topbar.pack(fill="x", padx=theme.PAD, pady=(theme.PAD, 6))

        brand = tk.Frame(topbar, bg=theme.BG_PANEL)
        brand.pack(side="left", fill="y")
        tk.Label(
            brand, text="◆", bg=theme.BG_PANEL, fg=theme.ACCENT,
            font=("Segoe UI", 18, "bold"),
        ).pack(side="left")
        brand_txt = tk.Frame(brand, bg=theme.BG_PANEL)
        brand_txt.pack(side="left", padx=(8, 0))
        tk.Label(
            brand_txt, text="CS2 Skin Changer", bg=theme.BG_PANEL, fg=theme.TEXT,
            font=theme.FONT_TITLE,
        ).pack(anchor="w")
        tk.Label(
            brand_txt, text="Client-side · server riêng / offline",
            bg=theme.BG_PANEL, fg=theme.TEXT_DIM, font=theme.FONT_UI_XS,
        ).pack(anchor="w")

        warn = tk.Frame(
            topbar, bg=theme.WARN_BG, highlightbackground=theme.WARN_BORDER,
            highlightthickness=1, padx=12, pady=8,
        )
        warn.pack(side="left", fill="x", expand=True, padx=(20, 16))
        tk.Label(
            warn, text=_WARNING, bg=theme.WARN_BG, fg="#ffb4b4",
            font=theme.FONT_UI_XS, wraplength=480, justify="left",
        ).pack(anchor="w")

        hdr_r = tk.Frame(topbar, bg=theme.BG_PANEL)
        hdr_r.pack(side="right")
        ttk.Label(hdr_r, text="SteamID64", style="PanelDim.TLabel").pack(anchor="e")
        steam_row = ttk.Frame(hdr_r, style="Panel.TFrame")
        steam_row.pack(anchor="e", pady=(4, 0))
        self.steamid_var = tk.StringVar(value="0")
        ttk.Entry(steam_row, textvariable=self.steamid_var, width=20).pack(side="left", padx=(0, 6))
        ttk.Button(steam_row, text="Tải", command=self._load_config, style="Ghost.TButton", width=6).pack(side="left", padx=2)
        ttk.Button(steam_row, text="Lưu", command=self._save_config, style="Ghost.TButton", width=6).pack(side="left", padx=2)

        # ── Command strip ──────────────────────────────────────────────────
        cmd_strip = theme.tk_card(self.root, bg=theme.BG_PANEL, padx=16, pady=14)
        cmd_strip.pack(fill="x", padx=theme.PAD, pady=(0, 6))

        cmd_left = tk.Frame(cmd_strip, bg=theme.BG_PANEL)
        cmd_left.pack(side="left", fill="y")

        self.start_btn = theme.primary_button(
            cmd_left, "▶  CHẠY OVERLAY + SKIN TRONG TRẬN", self._toggle_run, state="disabled",
        )
        self.start_btn.pack(side="left")

        self.overlay_btn = theme.secondary_button(
            cmd_left, "📁  OVERLAY NGAY", self._overlay_only_run,
        )
        self.overlay_btn.pack(side="left", padx=(8, 0))

        status_row = tk.Frame(cmd_strip, bg=theme.BG_PANEL)
        status_row.pack(side="left", fill="x", expand=True, padx=(16, 0))
        self._status_dot = tk.Label(
            status_row, text="●", bg=theme.BG_PANEL, fg=theme.TEXT_MUTED,
            font=("Segoe UI", 11),
        )
        self._status_dot.pack(side="left", padx=(0, 8))
        self.status_var = tk.StringVar(value="Đang tải thư viện skin...")
        tk.Label(
            status_row, textvariable=self.status_var, bg=theme.BG_PANEL, fg=theme.TEXT_DIM,
            font=theme.FONT_UI_SM, anchor="w",
        ).pack(side="left", fill="x", expand=True)

        self.advanced_var = tk.BooleanVar(value=False)
        self.dll_var = tk.BooleanVar(value=True)
        self.overlay_only_var = tk.BooleanVar(value=False)
        self.memory_light_var = tk.BooleanVar(value=True)
        self.remote_regen_var = tk.BooleanVar(value=True)
        self.auto_overlay_var = tk.BooleanVar(value=False)
        self.dll_full_var = tk.BooleanVar(value=False)
        self.enable_guns_var = tk.BooleanVar(value=True)
        self.enable_knife_var = tk.BooleanVar(value=True)
        self.enable_gloves_var = tk.BooleanVar(value=True)

        # ── Main workspace + log ───────────────────────────────────────────
        self.main_split = ttk.Panedwindow(self.root, orient="vertical")
        self.main_split.pack(fill="both", expand=True, padx=theme.PAD, pady=(0, theme.PAD))

        content_wrap = ttk.Frame(self.main_split)
        self.main_split.add(content_wrap, weight=5)

        body = ttk.Panedwindow(content_wrap, orient="horizontal")
        body.pack(fill="both", expand=True)
        self._body_pane = body

        # ── Left: thư viện skin ────────────────────────────────────────────
        left_shell, left = theme.card_frame(body, title="Thư viện skin", padding=theme.PAD)
        body.add(left_shell, weight=1)

        sbar = ttk.Frame(left)
        sbar.pack(fill="x", pady=(0, theme.PAD_SM))
        self.search_var = tk.StringVar()
        ent = ttk.Entry(sbar, textvariable=self.search_var)
        ent.pack(side="left", fill="x", expand=True)
        ent.bind("<Return>", lambda _e: self._do_search())
        self.search_var.trace_add("write", lambda *_a: self._schedule_search())
        ttk.Button(sbar, text="Tìm", command=self._do_search, style="Ghost.TButton").pack(side="left", padx=(6, 0))

        self._left_split = ttk.Panedwindow(left, orient="vertical")
        self._left_split.pack(fill="both", expand=True)

        lib_top = ttk.Frame(self._left_split, style="Card.TFrame")
        lib_bottom = ttk.Frame(self._left_split, style="Card.TFrame")
        self._left_split.add(lib_top, weight=3)
        self._left_split.add(lib_bottom, weight=2)

        tree_wrap = ttk.Frame(lib_top, style="Card.TFrame")
        tree_wrap.pack(fill="both", expand=True)
        cols = ("name", "type", "phase", "paint")
        self.results_tree = ttk.Treeview(tree_wrap, columns=cols, show="headings", height=8)
        for c, t, w in (
            ("name", "Skin", 180),
            ("type", "Loại", 44),
            ("phase", "Phase", 72),
            ("paint", "#", 40),
        ):
            self.results_tree.heading(c, text=t)
            self.results_tree.column(c, width=w, anchor="w")
        vsb_l = ttk.Scrollbar(tree_wrap, orient="vertical", command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=vsb_l.set)
        self.results_tree.pack(side="left", fill="both", expand=True)
        vsb_l.pack(side="right", fill="y")
        theme.style_tree(self.results_tree)
        theme.bind_tree_mousewheel(self.results_tree)
        self.results_tree.bind("<Double-1>", lambda _e: self._assign_search_to_slot())
        self.results_tree.bind("<<TreeviewSelect>>", lambda _e: self._show_preview())

        ttk.Button(
            lib_top, text="＋  Gán skin vào slot loadout",
            command=self._assign_search_to_slot, style="Accent.TButton",
        ).pack(fill="x", pady=(theme.PAD_SM, 0))

        preview = ttk.LabelFrame(lib_bottom, text="Preview", style="Card.TLabelframe", padding=8)
        preview.pack(fill="both", expand=True)

        self._preview_box = tk.Frame(
            preview, bg=theme.BG_INPUT, height=130,
            highlightbackground=theme.BORDER, highlightthickness=1,
        )
        self._preview_box.pack(fill="x", pady=(0, 6))
        self._preview_box.pack_propagate(False)
        self.preview_label = tk.Label(
            self._preview_box, text="Chọn skin", bg=theme.BG_INPUT, fg=theme.TEXT_DIM,
            font=theme.FONT_UI_SM, anchor="center",
        )
        self.preview_label.pack(fill="both", expand=True)
        self.preview_info = tk.StringVar(value="")
        ttk.Label(preview, textvariable=self.preview_info, wraplength=260, style="CardDim.TLabel").pack(
            fill="x",
        )

        tools = ttk.Frame(lib_bottom)
        tools.pack(fill="x", pady=(theme.PAD_SM, 0))
        ttk.Button(tools, text="Tải texture", command=self._download_textures, style="Ghost.TButton").pack(side="left", padx=(0, 4))
        ttk.Button(tools, text="Trích VPK", command=self._extract_game_assets, style="Ghost.TButton").pack(side="left")

        # ── Center: loadout ────────────────────────────────────────────────
        center_shell, center = theme.card_frame(body, title="Loadout", padding=theme.PAD)
        body.add(center_shell, weight=3)

        ttk.Label(
            center, text="Trang bị skin theo slot — CT / T (dao & găng riêng mỗi phe)",
            style="CardDim.TLabel",
        ).pack(anchor="w", pady=(0, theme.PAD_SM))

        self.loadout_notebook = ttk.Notebook(center)
        self.loadout_notebook.pack(fill="both", expand=True, pady=(0, theme.PAD_SM))
        self._build_team_tab("ct", "Counter-Terrorist (CT)", CT_SLOTS, theme.ACCENT_CT)
        self._build_team_tab("t", "Terrorist (T)", T_SLOTS, theme.ACCENT_T)
        self._build_team_tab("shared", "Dao & Găng (fallback)", SHARED_SLOTS, theme.ACCENT)

        slot_bar = ttk.Frame(center)
        slot_bar.pack(fill="x")
        ttk.Button(slot_bar, text="Sửa phase/wear", command=self._edit_slot_skin, style="Ghost.TButton").pack(side="left", padx=(0, 4))
        ttk.Button(slot_bar, text="Xóa slot", command=self._clear_slot, style="Ghost.TButton").pack(side="left", padx=(0, 4))
        ttk.Button(slot_bar, text="Xóa hết loadout", command=self._clear_all_loadout, style="Danger.TButton").pack(side="left")

        # ── Right: paths & game ────────────────────────────────────────────
        right_shell, right = theme.card_frame(body, title="Chi tiết slot", padding=theme.PAD)
        body.add(right_shell, weight=2)

        self.path_slot_var = tk.StringVar(value="Chọn một slot loadout")
        ttk.Label(right, textvariable=self.path_slot_var, wraplength=340, style="CardDim.TLabel").pack(anchor="w", pady=(0, theme.PAD_SM))

        path_frame = ttk.LabelFrame(right, text="Đường dẫn material / model", style="Card.TLabelframe", padding=8)
        path_frame.pack(fill="both", expand=True, pady=(0, theme.PAD_SM))
        self.paths_text = scrolledtext.ScrolledText(
            path_frame, height=18, font=theme.FONT_MONO_SM,
            bg=theme.LOG_BG, fg=theme.TEXT_DIM, insertbackground=theme.TEXT,
            wrap="word", state="disabled", relief="flat", borderwidth=0,
            highlightthickness=1, highlightbackground=theme.BORDER,
        )
        self.paths_text.pack(fill="both", expand=True)
        ttk.Button(right, text="Copy đường dẫn", command=self._copy_paths, style="Ghost.TButton").pack(anchor="e", pady=(0, theme.PAD_SM))

        game_row = ttk.Frame(right)
        game_row.pack(fill="x")
        ttk.Label(game_row, text="Thư mục game/csgo", style="CardDim.TLabel").pack(anchor="w")
        self.game_path_var = tk.StringVar(value=_GAME_CSGO)
        ttk.Entry(game_row, textvariable=self.game_path_var).pack(fill="x", pady=(4, 0))

        opts_wrap = ttk.LabelFrame(right, text="Tùy chọn", style="Card.TLabelframe", padding=8)
        opts_wrap.pack(fill="x", pady=(theme.PAD_SM, 0))
        opts_grid = ttk.Frame(opts_wrap, style="Card.TFrame")
        opts_grid.pack(fill="x")
        opt_items: list[tuple[str, tk.BooleanVar]] = [
            ("Áp súng", self.enable_guns_var),
            ("Áp dao", self.enable_knife_var),
            ("Áp găng", self.enable_gloves_var),
        ]
        for i, (txt, var) in enumerate(opt_items):
            ttk.Checkbutton(
                opts_grid, text=txt, variable=var, style="TCheckbutton",
            ).grid(row=0, column=i, sticky="w", padx=(0, 10), pady=1)

        # ── Log console ────────────────────────────────────────────────────
        log_frame = ttk.LabelFrame(self.main_split, text="Nhật ký chẩn đoán", style="Panel.TLabelframe", padding=10)
        self._log_frame = log_frame
        self.main_split.add(log_frame, weight=3)

        log_bar = ttk.Frame(log_frame, style="Panel.TFrame")
        log_bar.pack(fill="x", pady=(0, 6))
        self.log_enabled_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            log_bar, text="Bật nhật ký", variable=self.log_enabled_var,
            command=self._on_log_enabled, style="TCheckbutton",
        ).pack(side="left", padx=(0, 10))
        self._clear_log_btn = ttk.Button(
            log_bar, text="Xóa log", command=self._clear_log, style="Ghost.TButton")
        self._clear_log_btn.pack(side="left", padx=(0, 4))
        self._save_log_btn = ttk.Button(
            log_bar, text="Lưu log", command=self._save_log, style="Ghost.TButton")
        self._save_log_btn.pack(side="left")
        ttk.Label(log_bar, text="Tắt = UI + event_trace (giảm lag)", style="PanelDim.TLabel").pack(side="right")

        self.log_text = scrolledtext.ScrolledText(
            log_frame, height=6, state="disabled", font=theme.FONT_MONO,
            bg=theme.LOG_BG, fg=theme.TEXT_DIM, wrap="word", relief="flat",
            insertbackground=theme.TEXT, borderwidth=0,
            highlightthickness=1, highlightbackground=theme.BORDER,
        )
        self.log_text.pack(fill="both", expand=True)
        for tag, col in (
            ("WARN", theme.LOG_WARN),
            ("ERROR", theme.LOG_ERROR),
            ("INFO", theme.LOG_INFO),
            ("DEBUG", theme.LOG_DEBUG),
        ):
            self.log_text.tag_config(tag, foreground=col)

        import app_log
        app_log.set_handler(self._append_log)
        app_log.info("Gán skin loadout → bấm ▶ CHẠY hoặc 📁 OVERLAY NGAY (thanh cam phía trên)")
        self._on_mode_change()
        self.root.after(200, self._init_layout_sash)
        self.root.after(500, self._init_layout_sash)
        self._resize_after: str | None = None
        self.root.bind("<Configure>", self._on_window_resize, add="+")

    def _on_window_resize(self, event: tk.Event) -> None:
        if event.widget is not self.root:
            return
        if self._resize_after:
            self.root.after_cancel(self._resize_after)
        self._resize_after = self.root.after(150, self._init_layout_sash)

    def _schedule_search(self) -> None:
        if self._search_after:
            self.root.after_cancel(self._search_after)
        self._search_after = self.root.after(300, self._do_search)

    def _init_layout_sash(self) -> None:
        try:
            self.root.update_idletasks()
            mh = max(self.main_split.winfo_height(), 300)
            log_min = 170
            top_h = max(mh - log_min, int(mh * 0.68))
            self.main_split.sashpos(0, top_h)
            if self._log_frame is not None:
                self.main_split.pane(self._log_frame, minsize=log_min)
            if self._left_split is not None:
                lh = max(self._left_split.winfo_height(), 200)
                self._left_split.sashpos(0, int(lh * 0.52))
                panes = self._left_split.panes()
                if len(panes) > 1:
                    self._left_split.pane(panes[1], minsize=165)
            if self._body_pane:
                w = max(self._body_pane.winfo_width(), 1180)
                self._body_pane.sashpos(0, int(w * 0.22))
                self._body_pane.sashpos(1, int(w * 0.72))
        except tk.TclError:
            pass

    def _init_log_sash(self) -> None:
        self._init_layout_sash()

    def _build_team_tab(self, team_key: str, title: str, slots: list[LoadoutSlot], color: str) -> None:
        tab = ttk.Frame(self.loadout_notebook, style="Card.TFrame", padding=4)
        short = title.split("(")[0].strip() if "(" in title else title[:14]
        self.loadout_notebook.add(tab, text=short)

        cols = ("cat", "slot", "weapon", "skin", "wear")
        tree_wrap = ttk.Frame(tab, style="Card.TFrame")
        tree_wrap.pack(fill="both", expand=True)
        tree = ttk.Treeview(tree_wrap, columns=cols, show="headings", height=20, selectmode="browse")
        for c, t, w in (
            ("cat", "Nhóm", 80), ("slot", "Slot", 110), ("weapon", "Vũ khí", 100),
            ("skin", "Skin / Phase", 240), ("wear", "Wear", 50),
        ):
            tree.heading(c, text=t)
            tree.column(c, width=w, anchor="w")
        vsb = ttk.Scrollbar(tree_wrap, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        theme.style_tree(tree)
        theme.bind_tree_mousewheel(tree)
        tree.bind("<<TreeviewSelect>>", lambda _e, tk=team_key: self._on_slot_select(tk))
        tree.bind("<Double-1>", lambda _e: self._assign_search_to_slot())
        self._loadout_trees[team_key] = tree

    def _on_slot_select(self, team_key: str) -> None:
        self._active_team = team_key
        tree = self._loadout_trees.get(team_key)
        if not tree:
            return
        sel = tree.selection()
        if not sel:
            return
        vals = tree.item(sel[0], "values")
        if len(vals) < 2:
            return
        slot_id = self._slot_id_from_row(team_key, sel[0])
        self._active_slot_id = slot_id
        slot = slot_by_id(slot_id) if slot_id else None
        if slot:
            self.path_slot_var.set(f"{slot.label} — {slot.weapon_display} (def {slot.def_index})")
            self._show_paths_for_slot(slot, team_key)

    def _slot_id_from_row(self, team_key: str, iid: str) -> str | None:
        slots = {"ct": CT_SLOTS, "t": T_SLOTS, "shared": SHARED_SLOTS}[team_key]
        try:
            idx = self._loadout_trees[team_key].index(iid)
            return slots[idx].slot_id
        except (IndexError, KeyError):
            return None

    def _show_paths_for_slot(self, slot: LoadoutSlot, team_key: str) -> None:
        from pathlib import Path
        game = Path(self.game_path_var.get().strip() or _GAME_CSGO)
        hint = "ct" if team_key == "ct" else ("t" if team_key == "t" else "ct")
        rel = default_asset_paths(slot, game, team_hint=hint)
        abs_p = absolute_asset_paths(slot, game, team_hint=hint)
        assigned = (self.loadout.get(team_key) or {}).get(slot.slot_id, {})
        skin_name = assigned.get("skin", "")

        lines = [
            f"=== {slot.label} | {slot.weapon_display} ===",
            f"Team: {team_key.upper()}  |  def_index: {slot.def_index}",
            f"item_class: {slot.weapon_id or '—'}",
            "",
        ]
        if skin_name and self.db:
            phase = str(assigned.get("phase") or "").strip() or None
            paint = assigned.get("paint_kit")
            try:
                paint_i = int(paint) if paint not in (None, "") else None
            except (TypeError, ValueError):
                paint_i = None
            ent = self.db.find(skin_name, phase=phase, paint_kit=paint_i)
            if ent:
                lines += [
                    f"Skin đã gán: {ent.display_name}",
                    f"paint_kit: {ent.paint_index}"
                    + (f"  phase: {ent.phase}" if ent.phase else ""),
                    f"Preview: cache/textures/ (hoặc Steam CDN)",
                    "",
                ]
        lines.append("--- Material / model DEFAULT (relative → game/csgo/) ---")
        for p in rel:
            lines.append(f"  {p}")
        lines.append("")
        lines.append("--- Đường dẫn đầy đủ trên máy ---")
        for p in abs_p:
            exists = "✓" if os.path.exists(p) else "✗"
            lines.append(f"  [{exists}] {p}")

        self.paths_text.config(state="normal")
        self.paths_text.delete("1.0", "end")
        self.paths_text.insert("1.0", "\n".join(lines))
        self.paths_text.config(state="disabled")

    def _copy_paths(self) -> None:
        txt = self.paths_text.get("1.0", "end").strip()
        if txt:
            self.root.clipboard_clear()
            self.root.clipboard_append(txt)
            self._set_status("Đã copy đường dẫn.")

    def _refresh_loadout_trees(self) -> None:
        mapping = {"ct": CT_SLOTS, "t": T_SLOTS, "shared": SHARED_SLOTS}
        for team_key, slots in mapping.items():
            tree = self._loadout_trees[team_key]
            tree.delete(*tree.get_children())
            data = self.loadout.get(team_key) or {}
            for i, slot in enumerate(slots):
                item = data.get(slot.slot_id) or {}
                skin = item.get("skin", "— (default)")
                phase = str(item.get("phase") or "").strip()
                if skin != "— (default)" and phase:
                    skin = f"{skin} ({phase})"
                wear = item.get("wear", "")
                wear_s = f"{wear:.3f}" if isinstance(wear, (int, float)) else "—"
                row_tag = "even" if i % 2 else "odd"
                skin_tag = "empty" if skin == "— (default)" else "skin"
                tree.insert("", "end", values=(
                    slot.category, slot.label, slot.weapon_display, skin, wear_s,
                ), tags=(row_tag, skin_tag))
        self._sync_selected_from_loadout()
        self._schedule_auto_overlay()

    def _sync_selected_from_loadout(self) -> None:
        self.selected = loadout_to_skins(self.loadout)

    def _get_active_slot(self, *, quiet: bool = False) -> tuple[str, str, LoadoutSlot] | None:
        team = self._active_team
        sid = self._active_slot_id
        if not sid:
            if not quiet:
                messagebox.showinfo("Chọn slot", "Chọn một dòng trong loadout CT / T / Dao&Găng.")
            return None
        slot = slot_by_id(sid)
        if not slot:
            return None
        return team, sid, slot

    def _assign_search_to_slot(self) -> None:
        if not self.db:
            return
        sel = self.results_tree.selection()
        if not sel:
            messagebox.showinfo("Chọn skin", "Tìm và chọn skin trong thư viện trước.")
            return
        active = self._get_active_slot()
        if not active:
            return
        team_key, slot_id, slot = active
        idx = self.results_tree.index(sel[0])
        entry = self.search_results[idx]

        if is_glove_slot(slot.slot_id) and not entry.is_glove:
            messagebox.showwarning("Sai loại", "Slot găng — chọn skin găng tay.")
            return
        if is_knife_slot(slot.slot_id) and not entry.is_knife:
            messagebox.showwarning("Sai loại", "Slot dao — chọn skin dao.")
            return
        if not is_knife_slot(slot.slot_id) and not is_glove_slot(slot.slot_id) and entry.def_index != slot.def_index:
            if not messagebox.askyesno(
                "Khác vũ khí",
                f"Skin này là {entry.weapon_name} (def {entry.def_index}), "
                f"slot là {slot.weapon_display} (def {slot.def_index}). Vẫn gán?",
            ):
                return

        row = {
            "skin": entry.name,
            "wear": round(entry.min_float, 3),
            "seed": 0,
            "stattrak": False,
            "paint_kit": entry.paint_index,
        }
        if entry.phase:
            row["phase"] = entry.phase
        self.loadout.setdefault(team_key, {})[slot_id] = row
        self._refresh_loadout_trees()
        self._show_paths_for_slot(slot, team_key)
        self._set_status(
            f"Đã gán {entry.display_name} → {slot.label} ({team_key.upper()})"
        )

    def _edit_slot_skin(self) -> None:
        active = self._get_active_slot()
        if not active:
            return
        team_key, slot_id, _slot = active
        item = (self.loadout.get(team_key) or {}).get(slot_id)
        if not item:
            messagebox.showinfo("Trống", "Slot chưa có skin.")
            return
        EditDialog(
            self.root, item, on_ok=self._refresh_loadout_trees, db=self.db,
        )

    def _clear_slot(self) -> None:
        active = self._get_active_slot()
        if not active:
            return
        team_key, slot_id, slot = active
        self.loadout.get(team_key, {}).pop(slot_id, None)
        self._refresh_loadout_trees()
        self._show_paths_for_slot(slot, team_key)

    def _clear_all_loadout(self) -> None:
        if messagebox.askyesno("Xác nhận", "Xóa toàn bộ loadout?"):
            self.loadout = {"ct": {}, "t": {}, "shared": {}}
            self._refresh_loadout_trees()

    # --- log / mode (giữ nguyên logic cũ) ---
    def _on_log_enabled(self) -> None:
        import app_log
        on = bool(self.log_enabled_var.get())
        app_log.set_enabled(on)
        state = "normal" if on else "disabled"
        try:
            self._clear_log_btn.config(state=state)
            self._save_log_btn.config(state=state)
            if on:
                self.log_text.pack(fill="both", expand=True)
            else:
                self._clear_log()
                self.log_text.pack_forget()
        except tk.TclError:
            pass
        if on:
            app_log.info("Nhat ky bat — UI log + event_trace")

    def _append_log(self, line: str, *, replay: bool = False) -> None:
        if not getattr(self, "log_enabled_var", None) or not self.log_enabled_var.get():
            return

        def _write() -> None:
            self.log_text.config(state="normal")
            tag = "INFO"
            if "] [WARN]" in line:
                tag = "WARN"
            elif "] [ERROR]" in line:
                tag = "ERROR"
            elif "] [DEBUG]" in line:
                tag = "DEBUG"
            self.log_text.insert("end", line + "\n", tag)
            self.log_text.see("end")
            self.log_text.config(state="disabled")
            if not replay:
                short = line.split("] ", 2)[-1][:80]
                self.status_var.set(short)
        try:
            if replay:
                _write()
            else:
                self.root.after(0, _write)
        except tk.TclError:
            pass

    def _clear_log(self) -> None:
        import app_log
        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.config(state="disabled")
        app_log.clear_buffer()

    def _save_log(self) -> None:
        if not self.log_enabled_var.get():
            return
        path = filedialog.asksaveasfilename(defaultextension=".log", initialdir=_ROOT)
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.log_text.get("1.0", "end"))

    def _on_mode_change(self) -> None:
        if self.overlay_only_var.get():
            self.start_btn.config(text="▶  CHẠY — CHỈ OVERLAY FILE")
            self.memory_light_var.set(False)
        elif self.dll_var.get():
            self.start_btn.config(text="▶  CHẠY NERV (INJECT DLL)")
            self.overlay_only_var.set(False)
        elif self.memory_light_var.get():
            self.start_btn.config(text="▶  CHẠY OVERLAY + SKIN TRONG TRẬN")
            self.overlay_only_var.set(False)
        else:
            self.start_btn.config(text="▶  CHẠY MEMORY + DLL")

    def _overlay_only_run(self) -> None:
        """Overlay file vào game/csgo/ không cần CS2 đang chạy."""
        if not self.db or not self.selected:
            messagebox.showwarning("Trống", "Gán ít nhất một skin vào loadout trước.")
            return
        self._save_config_silent()
        self._run_overlay_async(force=True)

    def _resolved_cfg(self):
        if not self.db:
            return None
        return resolve_config(self._raw_config(), self.db)

    def _game_csgo_path(self):
        from pathlib import Path
        p = self.game_path_var.get().strip()
        return Path(p) if p else Path(_GAME_CSGO)

    def _cancel_overlay_timer(self) -> None:
        if self._overlay_timer:
            self.root.after_cancel(self._overlay_timer)
            self._overlay_timer = None

    def _schedule_auto_overlay(self) -> None:
        if not self.auto_overlay_var.get() or not self.selected or not self.db:
            return
        if self.worker and self.worker.is_alive():
            return
        if self._overlay_running:
            return
        self._cancel_overlay_timer()
        self._overlay_timer = self.root.after(800, self._run_overlay_async)

    def _run_overlay_async(self, *, force: bool = False) -> None:
        self._overlay_timer = None
        if self._overlay_running and not force:
            return
        if not self.db or not self.selected:
            if force:
                messagebox.showwarning("Trống", "Gán skin vào loadout trước.")
            return
        cfg = self._resolved_cfg()
        if not cfg or not cfg.has_loadout():
            if force:
                messagebox.showwarning("Trống", "Không có skin hợp lệ trong loadout.")
            return
        self._overlay_running = True
        if force:
            self.overlay_btn.config(state="disabled", text="Đang overlay...")
            import app_log
            app_log.info("Overlay ngay: trích + copy file vào game/csgo/ ...")

        def work():
            import app_log
            from skin_overlay import apply_overlay
            game = self._game_csgo_path()
            try:
                r = apply_overlay(cfg, game_csgo=game, quiet=not force)
                n = r.get("deployed_files", 0) if r.get("ok") else 0
                self._overlay_last_ts = time.time()
                msg = f"Overlay xong: {n} file" if r.get("ok") else "Overlay lỗi"
                if force:
                    app_log.info(msg)
            except Exception as exc:  # noqa: BLE001
                msg = str(exc)
                if force:
                    app_log.error(f"Overlay lỗi: {exc}")
            self._overlay_running = False

            def done() -> None:
                self.overlay_btn.config(state="normal", text="📁  OVERLAY NGAY")
                self._set_status(msg)

            self.root.after(0, done)

        threading.Thread(target=work, daemon=True).start()

    def _save_config_silent(self) -> None:
        """Lưu config.json cạnh app/exe không hỏi đường dẫn."""
        try:
            with open(_DEFAULT_CONFIG, "w", encoding="utf-8") as f:
                json.dump(self._raw_config(), f, ensure_ascii=False, indent=2)
        except OSError:
            pass

    def _load_db_async(self) -> None:
        def work():
            try:
                self.db = SkinDatabase()
            except Exception as exc:  # noqa: BLE001
                self.root.after(0, lambda: self._set_status(f"Lỗi DB: {exc}"))
                return
            self.root.after(0, self._on_db_ready)
        threading.Thread(target=work, daemon=True).start()

    def _on_db_ready(self) -> None:
        self._set_status("Sẵn sàng — chọn slot loadout và gán skin.")
        self._update_status_indicator("ready")
        self.start_btn.config(state="normal")
        self._do_search()
        if os.path.exists(_DEFAULT_CONFIG):
            self._load_config(_DEFAULT_CONFIG)
        else:
            self._refresh_loadout_trees()

    def _do_search(self) -> None:
        if not self.db:
            return
        q = self.search_var.get().strip()
        active = self._get_active_slot(quiet=True)
        if active and not q:
            _team, _sid, slot = active
            if is_glove_slot(slot.slot_id):
                self.search_results = [e for e in self.db.entries if e.is_glove][:80]
            elif is_knife_slot(slot.slot_id):
                self.search_results = [e for e in self.db.entries if e.is_knife][:80]
            else:
                self.search_results = [e for e in self.db.entries if e.def_index == slot.def_index][:80]
        else:
            self.search_results = self.db.search(q) if q else self.db.entries[:150]
        self.results_tree.delete(*self.results_tree.get_children())
        for i, e in enumerate(self.search_results):
            typ = "Găng" if e.is_glove else ("Dao" if e.is_knife else "Súng")
            row_tag = "even" if i % 2 else "odd"
            self.results_tree.insert(
                "", "end",
                values=(e.name, typ, e.phase or "—", e.paint_index),
                tags=(row_tag,),
            )

    def _show_preview(self) -> None:
        sel = self.results_tree.selection()
        if not sel or not self.db or Image is None or ImageTk is None:
            return
        entry = self.search_results[self.results_tree.index(sel[0])]
        self.preview_info.set(f"{entry.display_name}  paint={entry.paint_index}")

        def work():
            path = get_texture_path(entry.name)
            self.root.after(0, lambda: self._set_preview_image(path))

        threading.Thread(target=work, daemon=True).start()

    def _set_preview_image(self, path: str | None) -> None:
        if Image is None or ImageTk is None:
            return
        if not path or not os.path.exists(path):
            self.preview_label.config(image="", text="Chưa có texture")
            return
        try:
            img = Image.open(path)
            box = self._preview_box
            pw = max(box.winfo_width(), 240)
            ph = max(box.winfo_height(), 120)
            img.thumbnail((pw - 8, ph - 8), Image.Resampling.LANCZOS)
            self._preview_photo = ImageTk.PhotoImage(img)
            self.preview_label.config(image=self._preview_photo, text="")
        except Exception:  # noqa: BLE001
            self.preview_label.config(image="", text="Lỗi ảnh")

    def _download_textures(self) -> None:
        if not self.db:
            return
        self._set_status("Đang tải texture...")

        def work():
            try:
                download_all()
                self.root.after(0, lambda: self._set_status("Đã tải texture."))
            except Exception as exc:  # noqa: BLE001
                self.root.after(0, lambda: self._set_status(str(exc)))
        threading.Thread(target=work, daemon=True).start()

    def _extract_game_assets(self) -> None:
        if not self.selected:
            messagebox.showinfo("Trống", "Gán skin vào loadout trước.")
            return

        def work():
            try:
                from extract_game import extract
                for s in self.selected:
                    if not self.db:
                        continue
                    phase = str(s.get("phase") or "").strip() or None
                    paint = s.get("paint_kit")
                    try:
                        paint_i = int(paint) if paint not in (None, "") else None
                    except (TypeError, ValueError):
                        paint_i = None
                    e = self.db.find(s.get("skin", ""), phase=phase, paint_kit=paint_i)
                    if e:
                        extract(limit=1, query=str(e.paint_index))
                self.root.after(0, lambda: self._set_status("Đã trích VPK."))
            except Exception as exc:  # noqa: BLE001
                self.root.after(0, lambda: self._set_status(str(exc)))
        threading.Thread(target=work, daemon=True).start()

    def _raw_config(self) -> dict:
        try:
            steamid = int(self.steamid_var.get().strip() or "0")
        except ValueError:
            steamid = 0
        self._sync_selected_from_loadout()
        return {
            "steam_id64": steamid,
            "loadout": self.loadout,
            "skins": self.selected,
            "game_csgo": self.game_path_var.get().strip(),
            "attribute_injection": False,
            "use_dll": True,
            "file_overlay": True,
            "overlay_only": False,
            "memory_light": True,
            "remote_regen": True,
            "auto_overlay": False,
            "dll_full_rebuild": False,
            "enable_guns": bool(self.enable_guns_var.get()),
            "enable_knife": bool(self.enable_knife_var.get()),
            "enable_gloves": bool(self.enable_gloves_var.get()),
            "safe_mode": True,
        }

    def _save_config(self, path: str | None = None) -> None:
        path = path or filedialog.asksaveasfilename(
            defaultextension=".json", initialdir=_ROOT, initialfile="config.json",
            filetypes=[("JSON", "*.json")])
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self._raw_config(), f, ensure_ascii=False, indent=2)
        self._set_status(f"Đã lưu {os.path.basename(path)}")

    def _load_config(self, path: str | None = None) -> None:
        if path is None:
            path = filedialog.askopenfilename(initialdir=_ROOT, filetypes=[("JSON", "*.json")])
        if not path or not os.path.exists(path):
            return
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self.steamid_var.set(str(raw.get("steam_id64", 0)))
        if raw.get("loadout"):
            self.loadout = migrate_team_cosmetics(raw["loadout"])
        else:
            self.loadout = migrate_team_cosmetics(skins_to_loadout(list(raw.get("skins", []))))
        self.selected = loadout_to_skins(self.loadout)
        self.game_path_var.set(raw.get("game_csgo", _GAME_CSGO))
        self.advanced_var.set(False)
        self.dll_var.set(True)
        self.overlay_only_var.set(False)
        self.memory_light_var.set(True)
        self.remote_regen_var.set(True)
        self.auto_overlay_var.set(False)
        self.enable_guns_var.set(bool(raw.get("enable_guns", True)))
        # Thiếu key = bật (khớp config.resolve / web default) — mặc định False
        # làm dao/găng trong file bị tắt ngay khi nạp.
        self.enable_knife_var.set(bool(raw.get("enable_knife", True)))
        self.enable_gloves_var.set(bool(raw.get("enable_gloves", True)))
        self.start_btn.config(text="▶  CHẠY NERV (INJECT DLL)")
        self._refresh_loadout_trees()
        self._set_status(f"Đã nạp {os.path.basename(path)}")

    def _toggle_run(self) -> None:
        if self.worker and self.worker.is_alive():
            self.stop_flag.set()
            return
        self._start_run()

    def _start_run(self) -> None:
        self._cancel_overlay_timer()
        if not self.db or not self.selected:
            messagebox.showwarning("Trống", "Gán ít nhất một skin vào loadout.")
            return
        cfg = self._resolved_cfg()
        if not cfg or not cfg.has_loadout():
            messagebox.showwarning("Trống", "Không có skin hợp lệ.")
            return
        self._save_config_silent()
        if self.overlay_only_var.get():
            self._run_overlay_async(force=True)
            return
        try:
            off = offsets_mod.load()
        except RuntimeError as exc:
            messagebox.showerror("CS2", str(exc))
            return
        self.stop_flag.clear()
        knife_idx = self.db.knife_def_indexes()
        use_dll = bool(self.dll_var.get())

        if use_dll:
            self._run_overlay_then_nerv(cfg)
            return

        def work():
            import traceback
            import app_log
            mem = None
            try:
                if use_dll:
                    mem = Memory.wait_attach(should_stop=self.stop_flag.is_set)
                    app_log.info("CS2 sẵn sàng — inject DLL Nerv")
                else:
                    mem = Memory()
                self.mem = mem
                run_changer(mem, off, cfg, knife_idx, status_cb=self._status_cb,
                            should_stop=self.stop_flag.is_set, skip_overlay=True)
            except RuntimeError as exc:
                app_log.error(str(exc))
                self.root.after(0, lambda: messagebox.showwarning("CS2", str(exc)))
            except Exception as exc:  # noqa: BLE001
                app_log.error(f"Lỗi vòng lặp: {exc}")
                app_log.error(traceback.format_exc())
            finally:
                if mem:
                    mem.close()
                self.mem = None
                self.root.after(0, self._on_stopped)
        self.worker = threading.Thread(target=work, daemon=True)
        self.worker.start()
        self._set_run_button_running(True)

    def _set_run_button_running(self, running: bool) -> None:
        if running:
            self.start_btn.config(text="■  DỪNG")
            theme.danger_button_colors(self.start_btn)
            self._update_status_indicator("run")
        else:
            self._on_mode_change()
            theme.accent_button_colors(self.start_btn)

    def _update_status_indicator(self, state: str = "idle") -> None:
        colors = {
            "idle": theme.TEXT_MUTED,
            "ready": theme.SUCCESS,
            "run": theme.ACCENT,
            "warn": theme.WARN,
            "error": theme.DANGER,
        }
        if hasattr(self, "_status_dot"):
            self._status_dot.config(fg=colors.get(state, theme.TEXT_MUTED))
        if state == "run":
            self._start_status_pulse()
        else:
            self._stop_status_pulse()

    def _start_status_pulse(self) -> None:
        if self._pulse_on:
            return
        self._pulse_on = True
        self._pulse_tick(0)

    def _stop_status_pulse(self) -> None:
        self._pulse_on = False

    def _pulse_tick(self, step: int) -> None:
        if not self._pulse_on or not hasattr(self, "_status_dot"):
            return
        shades = (theme.ACCENT, theme.ACCENT_DIM, theme.ACCENT)
        self._status_dot.config(fg=shades[step % len(shades)])
        self.root.after(450, lambda: self._pulse_tick(step + 1))

    def _run_overlay_then_nerv(self, cfg) -> None:
        """Overlay file trước, rồi Nerv memory — skin hiện trên tay không cần DLL."""
        def work():
            import traceback
            import app_log
            from skin_overlay import apply_overlay
            try:
                r = apply_overlay(cfg, game_csgo=self._game_csgo_path(), quiet=True)
                n = r.get("deployed_files", 0) if r.get("ok") else 0
                app_log.info(f"Overlay (Nerv): {n} file → game/csgo/")
            except Exception as exc:  # noqa: BLE001
                app_log.error(f"Overlay lỗi: {exc}")
            self.stop_flag.clear()
            try:
                off = offsets_mod.load()
                mem = Memory.wait_attach(should_stop=self.stop_flag.is_set)
                self.mem = mem
                app_log.info("CS2 sẵn sàng — inject DLL Nerv")
            except RuntimeError as exc:
                app_log.error(str(exc))
                self.root.after(0, lambda: messagebox.showwarning("CS2", str(exc)))
                self.root.after(0, self._on_stopped)
                return
            knife_idx = self.db.knife_def_indexes()
            try:
                run_changer(self.mem, off, cfg, knife_idx, status_cb=self._status_cb,
                            should_stop=self.stop_flag.is_set, skip_overlay=True)
            except Exception as exc:  # noqa: BLE001
                app_log.error(f"Lỗi vòng lặp: {exc}")
                app_log.error(traceback.format_exc())
            finally:
                if self.mem:
                    self.mem.close()
                    self.mem = None
                self.root.after(0, self._on_stopped)

        self.worker = threading.Thread(target=work, daemon=True)
        self.worker.start()
        self._set_run_button_running(True)

    def _run_overlay_then_memory(self, cfg) -> None:
        import app_log

        def work():
            import traceback
            import app_log
            from skin_overlay import apply_overlay
            try:
                r = apply_overlay(cfg, game_csgo=self._game_csgo_path(), quiet=True)
                n = r.get("deployed_files", 0) if r.get("ok") else 0
                app_log.info(f"Overlay xong: {n} file")
            except Exception as exc:  # noqa: BLE001
                app_log.error(f"Overlay lỗi: {exc}")
            self.stop_flag.clear()
            try:
                off = offsets_mod.load()
                self.mem = Memory.wait_attach(should_stop=self.stop_flag.is_set)
                app_log.info("Đã kết nối cs2.exe — bắt đầu vòng lặp skin")
            except RuntimeError as exc:
                app_log.error(str(exc))
                self.root.after(0, lambda: messagebox.showwarning("CS2", str(exc)))
                self.root.after(0, self._on_stopped)
                return
            knife_idx = self.db.knife_def_indexes()
            try:
                run_changer(self.mem, off, cfg, knife_idx, status_cb=self._status_cb,
                            should_stop=self.stop_flag.is_set, skip_overlay=True)
            except Exception as exc:  # noqa: BLE001
                app_log.error(f"Lỗi vòng lặp: {exc}")
                app_log.error(traceback.format_exc())
            finally:
                if self.mem:
                    self.mem.close()
                    self.mem = None
                self.root.after(0, self._on_stopped)

        self.worker = threading.Thread(target=work, daemon=True)
        self.worker.start()
        self._set_run_button_running(True)

    def _status_cb(self, info: dict) -> None:
        st = info.get("state", "")
        vm = info.get("viewmodel", 0)
        ad = info.get("active_def", 0)
        ap = info.get("active_paint", 0)
        msg = (
            f"{'Trong trận' if st == 'in_game' else 'Menu/chờ'} | "
            f"vũ khí: {info.get('weapons', 0)} | áp: {info.get('applied', 0)} | "
            f"def={ad} paint={ap} vm=0x{vm:X}"
        )
        self.root.after(0, lambda: self.status_var.set(msg))

    def _on_stopped(self) -> None:
        self._set_run_button_running(False)
        self.start_btn.config(state="normal")
        self._set_status("Đã dừng.")

    def _set_status(self, text: str) -> None:
        self.status_var.set(text)
        low = text.lower()
        if "lỗi" in low or "error" in low:
            self._update_status_indicator("error")
        elif "đang" in low or "chờ" in low:
            self._update_status_indicator("warn")
        elif self.worker and self.worker.is_alive():
            self._update_status_indicator("run")
        elif self.db:
            self._update_status_indicator("ready")


class EditDialog(tk.Toplevel):
    def __init__(self, parent, item: dict, on_ok, db: SkinDatabase | None = None) -> None:
        super().__init__(parent)
        self.title("Sửa skin slot")
        self.configure(bg=theme.BG_CARD)
        self.resizable(False, False)
        self.item = item
        self.on_ok = on_ok
        self.db = db
        self._phase_variants: list[SkinEntry] = []
        self.grab_set()

        shell = tk.Frame(
            self, bg=theme.BG_CARD, padx=20, pady=16,
            highlightbackground=theme.BORDER, highlightthickness=1,
        )
        shell.pack(fill="both", expand=True)

        tk.Label(
            shell, text=item.get("skin", ""), bg=theme.BG_CARD, fg=theme.TEXT,
            font=theme.FONT_HEADING, wraplength=360, justify="left",
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))

        row = 1
        # Doppler / Gamma Doppler: chọn phase = paint_kit (Emerald/Ruby/Sapphire…)
        if db:
            self._phase_variants = db.phases_for(str(item.get("skin") or ""))
        self.phase_var = tk.StringVar()
        if len(self._phase_variants) > 1:
            labels = [f"{v.phase or '?'}  (paint {v.paint_index})" for v in self._phase_variants]
            cur_paint = item.get("paint_kit")
            cur_phase = str(item.get("phase") or "").strip().lower()
            pick = 0
            for i, v in enumerate(self._phase_variants):
                if cur_paint not in (None, "") and int(cur_paint) == v.paint_index:
                    pick = i
                    break
                if cur_phase and v.phase.lower() == cur_phase:
                    pick = i
                    break
            self.phase_var.set(labels[pick])
            ttk.Label(shell, text="Phase / Gem", style="CardDim.TLabel").grid(
                row=row, column=0, sticky="w", pady=4,
            )
            ttk.Combobox(
                shell, textvariable=self.phase_var, values=labels,
                state="readonly", width=28,
            ).grid(row=row, column=1, sticky="e", pady=4)
            row += 1
            tk.Label(
                shell,
                text="Gamma: Emerald · Doppler: Ruby / Sapphire / Black Pearl",
                bg=theme.BG_CARD, fg=theme.TEXT_DIM, font=theme.FONT_UI_XS,
                wraplength=340, justify="left",
            ).grid(row=row, column=0, columnspan=2, sticky="w", pady=(0, 8))
            row += 1

        self.wear_var = tk.StringVar(value=str(item.get("wear", 0.01)))
        self.seed_var = tk.StringVar(value=str(item.get("seed", 0)))
        ttk.Label(shell, text="Wear", style="CardDim.TLabel").grid(row=row, column=0, sticky="w", pady=4)
        ttk.Entry(shell, textvariable=self.wear_var, width=14).grid(row=row, column=1, sticky="e", pady=4)
        row += 1
        ttk.Label(shell, text="Seed (pattern)", style="CardDim.TLabel").grid(
            row=row, column=0, sticky="w", pady=4,
        )
        ttk.Entry(shell, textvariable=self.seed_var, width=14).grid(row=row, column=1, sticky="e", pady=4)
        row += 1
        self.st_var = tk.BooleanVar(value=bool(item.get("stattrak")))
        ttk.Checkbutton(shell, text="StatTrak", variable=self.st_var, style="TCheckbutton").grid(
            row=row, column=0, columnspan=2, sticky="w", pady=(8, 0),
        )
        row += 1

        btns = ttk.Frame(shell, style="Card.TFrame")
        btns.grid(row=row, column=0, columnspan=2, sticky="e", pady=(14, 0))
        ttk.Button(btns, text="Huỷ", command=self.destroy, style="Ghost.TButton").pack(side="right", padx=(6, 0))
        ttk.Button(btns, text="Lưu", command=self._ok, style="Accent.TButton").pack(side="right")

    def _ok(self) -> None:
        try:
            self.item["wear"] = float(self.wear_var.get())
            self.item["seed"] = int(self.seed_var.get())
        except ValueError:
            messagebox.showerror("Lỗi", "Wear/Seed phải là số.")
            return
        self.item["stattrak"] = self.st_var.get()
        if len(self._phase_variants) > 1:
            label = self.phase_var.get()
            for v in self._phase_variants:
                want = f"{v.phase or '?'}  (paint {v.paint_index})"
                if want == label:
                    self.item["phase"] = v.phase
                    self.item["paint_kit"] = v.paint_index
                    break
        self.on_ok()
        self.destroy()


def main() -> None:
    setup_runtime()
    theme.enable_dpi()
    root = tk.Tk()
    root.configure(bg=theme.BG)
    try:
        root.iconbitmap(default="")
    except tk.TclError:
        pass
    root.update_idletasks()
    SkinChangerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
