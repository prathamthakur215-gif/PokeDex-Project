"""
Pokémon Stats GUI
Wraps your existing Charts.py and DataAnalysis.py into a full desktop GUI.
Place this file alongside Pokemon.csv, Charts.py, DataAnalysis.py.

Requirements:
    pip install pandas matplotlib numpy pillow
"""

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import threading
import urllib.request
from io import BytesIO
try:
    from PIL import Image, ImageTk
    PIL_OK = True
except ImportError:
    PIL_OK = False

# ── Load data ────────────────────────────────────────────────────────────────
df = pd.read_csv('Pokemon.csv')

# ── Colour maps ───────────────────────────────────────────────────────────────
TYPE_COLORS = {
    "Fire":"#FF6B35","Water":"#4FC3F7","Grass":"#66BB6A","Electric":"#FFD54F",
    "Psychic":"#F06292","Ice":"#80DEEA","Dragon":"#7E57C2","Dark":"#546E7A",
    "Fairy":"#F8BBD0","Normal":"#BDBDBD","Fighting":"#EF5350","Flying":"#90CAF9",
    "Poison":"#AB47BC","Ground":"#FFCA28","Rock":"#8D6E63","Bug":"#AED581",
    "Ghost":"#5C6BC0","Steel":"#78909C",
}

BG       = "#0d1117"
PANEL    = "#161b22"
ACCENT   = "#e94560"
ACCENT2  = "#0f3460"
TEXT     = "#e6edf3"
SUBTEXT  = "#8b949e"
BORDER   = "#30363d"
FONT_H   = ("Georgia", 13, "bold")
FONT_B   = ("Consolas", 10)
FONT_SM  = ("Consolas", 9)


# ── Helpers ───────────────────────────────────────────────────────────────────
def styled_frame(parent, **kw):
    return tk.Frame(parent, bg=PANEL, bd=0, **kw)

def label(parent, text, font=FONT_B, fg=TEXT, **kw):
    return tk.Label(parent, text=text, font=font, fg=fg, bg=PANEL, **kw)

def section_title(parent, text):
    f = tk.Frame(parent, bg=PANEL)
    tk.Label(f, text=text, font=("Georgia",14,"bold"),
             fg=ACCENT, bg=PANEL).pack(side="left")
    tk.Frame(f, bg=BORDER, height=1).pack(side="left", fill="x",
                                           expand=True, padx=(8,0), pady=6)
    return f

def type_badge(parent, tname):
    color = TYPE_COLORS.get(tname, "#607d8b")
    tk.Label(parent, text=tname.upper(), font=("Consolas",8,"bold"),
             bg=color, fg="white", padx=7, pady=2,
             relief="flat").pack(side="left", padx=2, pady=2)

def stat_bar(parent, label_text, value, max_val=255, row=0):
    color = "#4caf50" if value >= 90 else "#ff9800" if value >= 50 else "#f44336"
    tk.Label(parent, text=f"{label_text:<8}", font=FONT_SM,
             fg=SUBTEXT, bg=PANEL, width=8, anchor="w").grid(
             row=row, column=0, sticky="w", pady=1)
    tk.Label(parent, text=f"{value:>3}", font=FONT_SM,
             fg=TEXT, bg=PANEL, width=4).grid(row=row, column=1, padx=(2,6))
    bg = tk.Frame(parent, bg=ACCENT2, height=8, width=180)
    bg.grid(row=row, column=2, sticky="w")
    fill_w = max(2, int(180 * value / max_val))
    tk.Frame(bg, bg=color, height=8, width=fill_w).place(x=0, y=0)

def embed_figure(fig, parent):
    """Embed a matplotlib figure into a tk frame."""
    for w in parent.winfo_children():
        w.destroy()
    fig.patch.set_facecolor(PANEL)
    canvas = FigureCanvasTkAgg(fig, master=parent)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)



# ── PokeAPI helpers ───────────────────────────────────────────────────────────
def _api_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "PokedexGUI/1.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        import json
        return json.loads(r.read())

def _fetch_pil_image(url):
    req = urllib.request.Request(url, headers={"User-Agent": "PokedexGUI/1.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        data = r.read()
    img = Image.open(BytesIO(data)).convert("RGBA")
    img = img.resize((200, 200), Image.LANCZOS)
    return img

def _walk_chain(node):
    result = []
    while node:
        result.append(node["species"]["name"].capitalize())
        node = node["evolves_to"][0] if node["evolves_to"] else None
    return result


# ═══════════════════════════════════════════════════════════════════════════════
class PokemonDetailPopup(tk.Toplevel):
    """Popup shown when user clicks a Pokémon row in the search table."""
    def __init__(self, parent, row):
        super().__init__(parent)
        self.title(row["Name"])
        self.geometry("480x580")
        self.configure(bg=BG)
        self.resizable(False, False)
        self._photo = None
        self._row = row
        self._build_static(row)
        # Fetch image + evolution in background
        threading.Thread(target=self._fetch_online, daemon=True).start()

    # ── static content from CSV ───────────────────────────────────────────────
    def _build_static(self, row):
        # Header
        hdr = tk.Frame(self, bg=ACCENT2, pady=10)
        hdr.pack(fill="x")
        tk.Label(hdr, text=row["Name"], font=("Georgia", 18, "bold"),
                 fg=TEXT, bg=ACCENT2).pack()
        t1 = str(row.get("Type 1", ""))
        t2 = str(row.get("Type 2", ""))
        tf = tk.Frame(hdr, bg=ACCENT2)
        tf.pack()
        if t1 and t1 != "nan":
            type_badge(tf, t1)
        if t2 and t2 not in ("nan", "N.D", ""):
            type_badge(tf, t2)

        # Body: left = image placeholder, right = stats
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=16, pady=12)

        # Left column
        left = tk.Frame(body, bg=BG)
        left.pack(side="left", fill="y", padx=(0, 16))

        # Image area
        self.img_frame = tk.Frame(left, bg=PANEL, width=210, height=210)
        self.img_frame.pack()
        self.img_frame.pack_propagate(False)
        self.img_lbl = tk.Label(self.img_frame, bg=PANEL,
                                 text="Loading image…",
                                 font=FONT_SM, fg=SUBTEXT)
        self.img_lbl.place(relx=0.5, rely=0.5, anchor="center")

        # Evolution area
        tk.Label(left, text="Evolution Chain", font=("Georgia", 11, "bold"),
                 fg=ACCENT, bg=BG).pack(anchor="w", pady=(12, 2))
        self.evo_frame = tk.Frame(left, bg=BG)
        self.evo_frame.pack(anchor="w")
        self.evo_lbl = tk.Label(self.evo_frame, text="Fetching…",
                                 font=FONT_SM, fg=SUBTEXT, bg=BG)
        self.evo_lbl.pack()

        # Right column: stats
        right = tk.Frame(body, bg=BG)
        right.pack(side="left", fill="both", expand=True)
        tk.Label(right, text="Base Stats", font=("Georgia", 11, "bold"),
                 fg=ACCENT, bg=BG).pack(anchor="w", pady=(0, 6))

        sg = tk.Frame(right, bg=BG)
        sg.pack(anchor="w")
        STATS = [("HP","HP"),("Attack","ATK"),("Defense","DEF"),
                 ("Sp. Atk","SpATK"),("Sp. Def","SpDEF"),("Speed","SPD"),("Total","TOTAL")]
        for i, (col, lbl) in enumerate(STATS):
            val = int(row.get(col, 0))
            max_v = 780 if col == "Total" else 255
            stat_bar(sg, lbl, val, max_v, row=i)

        # Extra info row
        info = tk.Frame(right, bg=BG)
        info.pack(anchor="w", pady=(14, 0))
        gen = int(row.get("Generation", 0))
        leg = bool(row.get("Legendary", False))
        tk.Label(info, text=f"Generation {gen}", font=FONT_SM,
                 fg=SUBTEXT, bg=BG).pack(anchor="w")
        if leg:
            tk.Label(info, text="★ Legendary", font=("Consolas", 9, "bold"),
                     fg="#FFD54F", bg=BG).pack(anchor="w")

    # ── online fetch ──────────────────────────────────────────────────────────
    def _fetch_online(self):
        name = self._row["Name"].lower()
        # Strip mega/form suffixes to get base name for API
        import re
        # Handle fused names like "CharizardMega Charizard X" -> "charizard"
        m = re.match(r"^([A-Za-z]+?)(?:Mega|Alolan|Galarian|Hisuian)", self._row["Name"])
        if m:
            base = m.group(1).lower()
        else:
            # Handle "HoopaHoopa Confined" -> "hoopa" by detecting repeated word
            m2 = re.match(r"^([A-Z][a-z]+)\1", self._row["Name"])
            base = m2.group(1).lower() if m2 else self._row["Name"].split()[0].lower()
        try:
            pdata = _api_get(f"https://pokeapi.co/api/v2/pokemon/{base}")
            img_url = (pdata["sprites"]["other"]["official-artwork"]["front_default"]
                       or pdata["sprites"]["front_default"])
            if img_url and PIL_OK:
                pil = _fetch_pil_image(img_url)
                self.after(0, self._set_image, pil)
        except Exception as e:
            self.after(0, lambda: self.img_lbl.config(text="Image unavailable"))

        try:
            sdata = _api_get(f"https://pokeapi.co/api/v2/pokemon-species/{base}")
            edata = _api_get(sdata["evolution_chain"]["url"])
            chain = _walk_chain(edata["chain"])
            self.after(0, self._set_evolution, chain, self._row["Name"])
        except Exception:
            self.after(0, lambda: self.evo_lbl.config(text="Evolution data unavailable"))

    def _set_image(self, pil_img):
        self._photo = ImageTk.PhotoImage(pil_img)
        self.img_lbl.destroy()
        tk.Label(self.img_frame, image=self._photo, bg=PANEL).place(
            relx=0.5, rely=0.5, anchor="center")

    def _set_evolution(self, chain, current_name):
        self.evo_lbl.destroy()
        for w in self.evo_frame.winfo_children():
            w.destroy()
        row_f = tk.Frame(self.evo_frame, bg=BG)
        row_f.pack(anchor="w")
        for i, name in enumerate(chain):
            is_cur = name.lower() == current_name.lower()
            tk.Label(row_f, text=name,
                     font=("Consolas", 9, "bold") if is_cur else FONT_SM,
                     fg="#FFD54F" if is_cur else TEXT,
                     bg=BG).pack(side="left")
            if i < len(chain) - 1:
                tk.Label(row_f, text=" → ", font=FONT_SM,
                         fg=ACCENT, bg=BG).pack(side="left")


# ═══════════════════════════════════════════════════════════════════════════════
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pokémon Stats")
        self.geometry("1100x720")
        self.configure(bg=BG)
        self.minsize(900, 600)
        self._build()

    # ── Layout skeleton ───────────────────────────────────────────────────────
    def _build(self):
        # Sidebar
        sidebar = tk.Frame(self, bg=PANEL, width=180, bd=0)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="POKÉDEX", font=("Georgia",16,"bold"),
                 fg=ACCENT, bg=PANEL).pack(pady=(24,4))
        tk.Label(sidebar, text="STATS", font=("Georgia",10),
                 fg=SUBTEXT, bg=PANEL).pack(pady=(0,20))
        tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=12)

        self.pages = {}
        self.active_btn = None
        nav_items = [
            ("🔍  Search",    "search"),
            ("📊  Analysis",  "analysis"),
            ("📈  Charts",    "charts"),
            ("⚔️  Compare",   "compare"),
        ]
        for label_text, key in nav_items:
            b = tk.Button(sidebar, text=label_text,
                          font=("Consolas",10), fg=TEXT, bg=PANEL,
                          relief="flat", anchor="w", padx=20, pady=10,
                          cursor="hand2", activebackground=ACCENT2,
                          activeforeground=TEXT,
                          command=lambda k=key: self._switch(k))
            b.pack(fill="x")
            self.pages[key] = b

        # Main content area
        self.content = tk.Frame(self, bg=BG)
        self.content.pack(side="left", fill="both", expand=True)

        # Build all tab frames
        self.frames = {
            "search":   SearchPage(self.content, df),
            "analysis": AnalysisPage(self.content, df),
            "charts":   ChartsPage(self.content, df),
            "compare":  ComparePage(self.content, df),
        }
        for f in self.frames.values():
            f.place(relx=0, rely=0, relwidth=1, relheight=1)

        self._switch("search")

    def _switch(self, key):
        if self.active_btn:
            self.active_btn.config(bg=PANEL)
        btn = self.pages[key]
        btn.config(bg=ACCENT2)
        self.active_btn = btn
        self.frames[key].lift()


# ═══════════════════════════════════════════════════════════════════════════════
class SearchPage(tk.Frame):
    def __init__(self, parent, df):
        super().__init__(parent, bg=BG)
        self.df = df
        self._build()

    def _build(self):
        top = tk.Frame(self, bg=BG, pady=16)
        top.pack(fill="x", padx=24)
        tk.Label(top, text="Search Pokémon", font=("Georgia",18,"bold"),
                 fg=TEXT, bg=BG).pack(side="left")

        # Filters row
        filt = tk.Frame(self, bg=BG)
        filt.pack(fill="x", padx=24, pady=(0,10))

        tk.Label(filt, text="Name:", font=FONT_B, fg=SUBTEXT, bg=BG).pack(side="left")
        self.name_var = tk.StringVar()
        e = tk.Entry(filt, textvariable=self.name_var, font=FONT_B,
                     bg=PANEL, fg=TEXT, insertbackground=TEXT,
                     relief="flat", bd=6, width=14)
        e.pack(side="left", padx=(4,16), ipady=3)

        tk.Label(filt, text="Type 1:", font=FONT_B, fg=SUBTEXT, bg=BG).pack(side="left")
        types = ["All"] + sorted(df["Type 1"].dropna().unique().tolist())
        self.type1_var = tk.StringVar(value="All")
        cb = ttk.Combobox(filt, textvariable=self.type1_var,
                          values=types, state="readonly", width=12, font=FONT_B)
        cb.pack(side="left", padx=(4,16))

        tk.Label(filt, text="Gen:", font=FONT_B, fg=SUBTEXT, bg=BG).pack(side="left")
        gens = ["All"] + sorted(df["Generation"].unique().tolist())
        self.gen_var = tk.StringVar(value="All")
        cb2 = ttk.Combobox(filt, textvariable=self.gen_var,
                           values=gens, state="readonly", width=6, font=FONT_B)
        cb2.pack(side="left", padx=(4,16))

        tk.Label(filt, text="Legendary:", font=FONT_B, fg=SUBTEXT, bg=BG).pack(side="left")
        self.leg_var = tk.StringVar(value="All")
        cb3 = ttk.Combobox(filt, textvariable=self.leg_var,
                           values=["All","Yes","No"], state="readonly", width=6, font=FONT_B)
        cb3.pack(side="left", padx=(4,16))

        tk.Button(filt, text="Search", font=("Consolas",10,"bold"),
                  bg=ACCENT, fg="white", relief="flat",
                  padx=14, pady=4, cursor="hand2",
                  command=self._search).pack(side="left")

        self.count_lbl = tk.Label(filt, text="", font=FONT_SM,
                                  fg=SUBTEXT, bg=BG)
        self.count_lbl.pack(side="left", padx=12)

        # Table
        cols = ("#","Name","Type 1","Type 2","Total","HP",
                "Attack","Defense","Sp. Atk","Sp. Def","Speed","Gen","Legendary")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Poke.Treeview", background=PANEL, fieldbackground=PANEL,
                        foreground=TEXT, rowheight=24, font=FONT_SM,
                        borderwidth=0)
        style.configure("Poke.Treeview.Heading", background=ACCENT2,
                        foreground=TEXT, font=("Consolas",9,"bold"), relief="flat")
        style.map("Poke.Treeview", background=[("selected", ACCENT)])

        frame = tk.Frame(self, bg=BG)
        frame.pack(fill="both", expand=True, padx=24, pady=(0,16))

        self.tree = ttk.Treeview(frame, columns=cols, show="headings",
                                 style="Poke.Treeview")
        widths = [35,130,75,75,55,45,55,60,60,60,55,35,70]
        for col, w in zip(cols, widths):
            self.tree.heading(col, text=col,
                              command=lambda c=col: self._sort(c))
            self.tree.column(col, width=w, anchor="center", minwidth=30)

        vsb = ttk.Scrollbar(frame, orient="vertical",
                            command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        self.tree.bind("<Double-1>", self._on_row_click)
        tk.Label(self, text="Double-click any row to see image & evolution",
                 font=FONT_SM, fg=SUBTEXT, bg=BG).pack(pady=(0,4))

        self._populate(df)

    def _populate(self, data):
        self.tree.delete(*self.tree.get_children())
        col_map = {"#": "#", "Name": "Name", "Type 1": "Type 1",
                   "Type 2": "Type 2", "Total": "Total", "HP": "HP",
                   "Attack": "Attack", "Defense": "Defense",
                   "Sp. Atk": "Sp. Atk", "Sp. Def": "Sp. Def",
                   "Speed": "Speed", "Gen": "Generation",
                   "Legendary": "Legendary"}
        for _, row in data.iterrows():
            vals = (row.get("#",""), row["Name"], row["Type 1"],
                    row.get("Type 2",""), row["Total"], row["HP"],
                    row["Attack"], row["Defense"],
                    row["Sp. Atk"], row["Sp. Def"], row["Speed"],
                    row["Generation"], "★" if bool(row["Legendary"]) else "")
            self.tree.insert("", "end", values=vals)
        self.count_lbl.config(text=f"{len(data)} results")

    def _search(self):
        result = self.df.copy()
        name = self.name_var.get().strip().lower()
        if name:
            result = result[result["Name"].str.lower().str.contains(name)]
        if self.type1_var.get() != "All":
            result = result[result["Type 1"] == self.type1_var.get()]
        if self.gen_var.get() != "All":
            result = result[result["Generation"] == int(self.gen_var.get())]
        if self.leg_var.get() == "Yes":
            result = result[result["Legendary"].astype(bool) == True]
        elif self.leg_var.get() == "No":
            result = result[result["Legendary"].astype(bool) == False]
        self._populate(result)

    def _on_row_click(self, event):
        item = self.tree.focus()
        if not item:
            return
        vals = self.tree.item(item, "values")
        if not vals:
            return
        name = vals[1]  # Name column
        rows = self.df[self.df["Name"] == name]
        if rows.empty:
            return
        PokemonDetailPopup(self, rows.iloc[0])

    def _sort(self, col):
        col_map = {"Gen": "Generation", "#": "#"}
        real = col_map.get(col, col)
        try:
            data = self.df.sort_values(real, ascending=False)
        except Exception:
            data = self.df
        self._populate(data)


# ═══════════════════════════════════════════════════════════════════════════════
class AnalysisPage(tk.Frame):
    def __init__(self, parent, df):
        super().__init__(parent, bg=BG)
        self.df = df
        self._build()

    def _build(self):
        tk.Label(self, text="Data Analysis", font=("Georgia",18,"bold"),
                 fg=TEXT, bg=BG).pack(anchor="w", padx=24, pady=16)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=24)

        # Button grid on left
        btn_frame = tk.Frame(body, bg=BG, width=220)
        btn_frame.pack(side="left", fill="y")
        btn_frame.pack_propagate(False)

        self.out = tk.Text(body, font=FONT_SM, bg=PANEL, fg=TEXT,
                           relief="flat", bd=8, state="disabled",
                           wrap="none")
        self.out.pack(side="left", fill="both", expand=True)

        btns = [
            ("Type 1 Counts",       self._type1),
            ("Type 2 Counts",       self._type2),
            ("Top 20 by Total",     self._top_total),
            ("Top 20 by HP",        self._top_hp),
            ("Top 20 by Attack",    self._top_atk),
            ("Top 20 by Defense",   self._top_def),
            ("Top 20 by Speed",     self._top_spd),
            ("Generation Counts",   self._gen_count),
            ("Legendary Count",     self._leg_count),
            ("Average Stats Summary", self._avg_stats),
        ]
        tk.Label(btn_frame, text="Select Analysis",
                 font=("Georgia",11,"bold"), fg=ACCENT, bg=BG).pack(pady=(0,8))
        for txt, cmd in btns:
            tk.Button(btn_frame, text=txt, font=FONT_SM,
                      bg=PANEL, fg=TEXT, relief="flat",
                      padx=10, pady=7, anchor="w", cursor="hand2",
                      activebackground=ACCENT2, activeforeground=TEXT,
                      command=cmd).pack(fill="x", pady=2)

    def _write(self, text):
        self.out.config(state="normal")
        self.out.delete("1.0", "end")
        self.out.insert("end", text)
        self.out.config(state="disabled")

    def _type1(self):
        s = self.df["Type 1"].value_counts().sort_index()
        self._write(f"TYPE 1 COUNTS\n{'─'*30}\n{s.to_string()}\n\nTotal unique types: {len(s)}")

    def _type2(self):
        s = self.df["Type 2"].value_counts().sort_index()
        self._write(f"TYPE 2 COUNTS\n{'─'*30}\n{s.to_string()}\n\nTotal unique types: {len(s)}")

    def _top_total(self):
        t = self.df.sort_values("Total", ascending=False).head(20)[
            ["Name","Type 1","Type 2","Total","Generation"]]
        self._write(f"TOP 20 BY TOTAL STATS\n{'─'*60}\n{t.to_string(index=False)}")

    def _top_hp(self):
        t = self.df.sort_values("HP", ascending=False).head(20)[
            ["Name","Type 1","HP","Total","Generation"]]
        self._write(f"TOP 20 BY HP\n{'─'*60}\n{t.to_string(index=False)}")

    def _top_atk(self):
        t = self.df.sort_values("Attack", ascending=False).head(20)[
            ["Name","Type 1","Attack","Total","Generation"]]
        self._write(f"TOP 20 BY ATTACK\n{'─'*60}\n{t.to_string(index=False)}")

    def _top_def(self):
        col = "Defense" if "Defense" in self.df.columns else "Defence"
        t = self.df.sort_values(col, ascending=False).head(20)[
            ["Name","Type 1",col,"Total","Generation"]]
        self._write(f"TOP 20 BY DEFENSE\n{'─'*60}\n{t.to_string(index=False)}")

    def _top_spd(self):
        t = self.df.sort_values("Speed", ascending=False).head(20)[
            ["Name","Type 1","Speed","Total","Generation"]]
        self._write(f"TOP 20 BY SPEED\n{'─'*60}\n{t.to_string(index=False)}")

    def _gen_count(self):
        s = self.df["Generation"].value_counts().sort_index()
        self._write(f"POKEMON COUNT BY GENERATION\n{'─'*30}\n{s.to_string()}")

    def _leg_count(self):
        s = self.df["Legendary"].value_counts()
        self._write(f"LEGENDARY STATUS\n{'─'*30}\n{s.to_string()}")

    def _avg_stats(self):
        cols = ["HP","Attack","Defense","Sp. Atk","Sp. Def","Speed","Total"]
        t = self.df[cols].describe().round(1)
        self._write(f"AVERAGE STATS SUMMARY\n{'─'*60}\n{t.to_string()}")


# ═══════════════════════════════════════════════════════════════════════════════
class ChartsPage(tk.Frame):
    def __init__(self, parent, df):
        super().__init__(parent, bg=BG)
        self.df = df
        self._build()

    def _build(self):
        tk.Label(self, text="Charts", font=("Georgia",18,"bold"),
                 fg=TEXT, bg=BG).pack(anchor="w", padx=24, pady=16)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=24, pady=(0,16))

        # Sidebar buttons
        btn_frame = tk.Frame(body, bg=BG, width=200)
        btn_frame.pack(side="left", fill="y")
        btn_frame.pack_propagate(False)

        tk.Label(btn_frame, text="Select Chart",
                 font=("Georgia",11,"bold"), fg=ACCENT, bg=BG).pack(pady=(0,8))

        # Chart canvas area
        self.chart_area = tk.Frame(body, bg=PANEL)
        self.chart_area.pack(side="left", fill="both", expand=True)

        charts = [
            ("Type 1 Distribution",          self._type1_chart),
            ("Type 2 Distribution",          self._type2_chart),
            ("Legendary %",                  self._legendary_pie),
            ("Total Stat Histogram",         self._total_hist),
            ("Legendary vs Normal Stats",    self._leg_comparison),
            ("Avg Stats by Generation",      self._gen_stats),
            ("Generation Strength Trend",    self._gen_trend),
            ("Type vs Avg Total Stats",      self._type_strength),
        ]
        for txt, cmd in charts:
            tk.Button(btn_frame, text=txt, font=FONT_SM,
                      bg=PANEL, fg=TEXT, relief="flat",
                      padx=10, pady=7, anchor="w", cursor="hand2",
                      activebackground=ACCENT2, activeforeground=TEXT,
                      command=cmd).pack(fill="x", pady=2)

        # Show first chart on load
        self.after(200, self._type1_chart)

    def _plot(self, func):
        plt.style.use("dark_background")
        fig, ax = plt.subplots(figsize=(7, 4.5))
        fig.patch.set_facecolor(PANEL)
        ax.set_facecolor("#0d1117")
        func(fig, ax)
        plt.tight_layout()
        embed_figure(fig, self.chart_area)

    def _type1_chart(self):
        def draw(fig, ax):
            counts = self.df["Type 1"].value_counts()
            colors = [TYPE_COLORS.get(t, "#90A4AE") for t in counts.index]
            counts.plot(kind="bar", ax=ax, color=colors, edgecolor="#30363d")
            ax.set_title("Pokémon by Primary Type", color=TEXT, fontsize=13)
            ax.set_xlabel("Type 1", color=SUBTEXT); ax.set_ylabel("Count", color=SUBTEXT)
            ax.tick_params(colors=TEXT, rotation=45); ax.grid(axis="y", alpha=0.3)
        self._plot(draw)

    def _type2_chart(self):
        def draw(fig, ax):
            counts = self.df["Type 2"].value_counts()
            colors = [TYPE_COLORS.get(t, "#90A4AE") for t in counts.index]
            counts.plot(kind="bar", ax=ax, color=colors, edgecolor="#30363d")
            ax.set_title("Pokémon by Secondary Type", color=TEXT, fontsize=13)
            ax.set_xlabel("Type 2", color=SUBTEXT); ax.set_ylabel("Count", color=SUBTEXT)
            ax.tick_params(colors=TEXT, rotation=45); ax.grid(axis="y", alpha=0.3)
        self._plot(draw)

    def _legendary_pie(self):
        def draw(fig, ax):
            counts = self.df["Legendary"].value_counts()
            ax.pie(counts, labels=["Non-Legendary","Legendary"],
                   autopct="%1.1f%%", startangle=90,
                   colors=["#0f3460","#e94560"],
                   textprops={"color": TEXT})
            ax.set_title("Legendary Distribution", color=TEXT, fontsize=13)
        self._plot(draw)

    def _total_hist(self):
        def draw(fig, ax):
            ax.hist(self.df["Total"], bins=[0,200,300,400,500,600,700,800],
                    color="#4FC3F7", edgecolor="#30363d", alpha=0.85)
            ax.set_title("Total Stat Distribution", color=TEXT, fontsize=13)
            ax.set_xlabel("Total Stats", color=SUBTEXT)
            ax.set_ylabel("Frequency", color=SUBTEXT)
            ax.tick_params(colors=TEXT); ax.grid(axis="y", alpha=0.3)
        self._plot(draw)

    def _leg_comparison(self):
        def draw(fig, ax):
            stats = ["HP","Attack","Defense","Sp. Atk","Sp. Def","Speed"]
            avg = self.df.groupby("Legendary")[stats].mean()
            x = np.arange(len(stats)); w = 0.35
            ax.bar(x - w/2, avg.loc[False] if False in avg.index else [0]*6,
                   w, label="Non-Legendary", color="#0f3460")
            ax.bar(x + w/2, avg.loc[True] if True in avg.index else [0]*6,
                   w, label="Legendary", color="#e94560")
            ax.set_xticks(x); ax.set_xticklabels(stats, color=TEXT)
            ax.tick_params(colors=TEXT); ax.legend(facecolor=PANEL, labelcolor=TEXT)
            ax.set_title("Legendary vs Non-Legendary Avg Stats", color=TEXT, fontsize=13)
            ax.grid(axis="y", alpha=0.3)
        self._plot(draw)

    def _gen_stats(self):
        def draw(fig, ax):
            stats = ["HP","Attack","Defense","Sp. Atk","Sp. Def","Speed"]
            avg = self.df.groupby("Generation")[stats].mean()
            avg.plot(kind="bar", ax=ax, edgecolor="#30363d")
            ax.set_title("Average Stats by Generation", color=TEXT, fontsize=13)
            ax.set_xlabel("Generation", color=SUBTEXT)
            ax.tick_params(colors=TEXT, rotation=0)
            ax.legend(facecolor=PANEL, labelcolor=TEXT, fontsize=8)
            ax.grid(axis="y", alpha=0.3)
        self._plot(draw)

    def _gen_trend(self):
        def draw(fig, ax):
            avg = self.df.groupby("Generation")["Total"].mean()
            ax.plot(avg.index, avg.values, marker="o", color=ACCENT,
                    linewidth=2, markersize=7)
            ax.fill_between(avg.index, avg.values, alpha=0.15, color=ACCENT)
            ax.set_title("Avg Pokémon Strength by Generation", color=TEXT, fontsize=13)
            ax.set_xlabel("Generation", color=SUBTEXT)
            ax.set_ylabel("Avg Total Stats", color=SUBTEXT)
            ax.tick_params(colors=TEXT); ax.grid(alpha=0.3)
        self._plot(draw)

    def _type_strength(self):
        def draw(fig, ax):
            avg = self.df.groupby("Type 1")["Total"].mean().sort_values(ascending=False)
            colors = [TYPE_COLORS.get(t, "#90A4AE") for t in avg.index]
            avg.plot(kind="bar", ax=ax, color=colors, edgecolor="#30363d")
            ax.set_title("Avg Total Stats by Primary Type", color=TEXT, fontsize=13)
            ax.set_xlabel("Type", color=SUBTEXT)
            ax.set_ylabel("Avg Total", color=SUBTEXT)
            ax.tick_params(colors=TEXT, rotation=45); ax.grid(axis="y", alpha=0.3)
        self._plot(draw)


# ═══════════════════════════════════════════════════════════════════════════════
class ComparePage(tk.Frame):
    def __init__(self, parent, df):
        super().__init__(parent, bg=BG)
        self.df = df
        self._build()

    def _build(self):
        tk.Label(self, text="Compare Two Pokémon", font=("Georgia",18,"bold"),
                 fg=TEXT, bg=BG).pack(anchor="w", padx=24, pady=16)

        top = tk.Frame(self, bg=BG)
        top.pack(fill="x", padx=24, pady=(0,12))

        names = sorted(self.df["Name"].unique().tolist())

        tk.Label(top, text="Pokémon 1:", font=FONT_B, fg=SUBTEXT, bg=BG).pack(side="left")
        self.p1_var = tk.StringVar(value="Pikachu")
        cb1 = ttk.Combobox(top, textvariable=self.p1_var, values=names,
                           width=18, font=FONT_B)
        cb1.pack(side="left", padx=(4,20))

        tk.Label(top, text="Pokémon 2:", font=FONT_B, fg=SUBTEXT, bg=BG).pack(side="left")
        self.p2_var = tk.StringVar(value="Mewtwo")
        cb2 = ttk.Combobox(top, textvariable=self.p2_var, values=names,
                           width=18, font=FONT_B)
        cb2.pack(side="left", padx=(4,20))

        tk.Button(top, text="Compare", font=("Consolas",10,"bold"),
                  bg=ACCENT, fg="white", relief="flat",
                  padx=14, pady=4, cursor="hand2",
                  command=self._compare).pack(side="left")

        # Cards row
        self.card_frame = tk.Frame(self, bg=BG)
        self.card_frame.pack(fill="x", padx=24, pady=(0,12))

        # Chart area
        self.chart_area = tk.Frame(self, bg=PANEL)
        self.chart_area.pack(fill="both", expand=True, padx=24, pady=(0,16))

    def _make_card(self, parent, row, col_idx, color):
        STATS = ["HP","Attack","Defense","Sp. Atk","Sp. Def","Speed","Total"]
        c = tk.Frame(parent, bg=PANEL, padx=16, pady=12)
        c.grid(row=0, column=col_idx, padx=10, sticky="nsew")
        parent.columnconfigure(col_idx, weight=1)

        tk.Label(c, text=row["Name"], font=("Georgia",14,"bold"),
                 fg=color, bg=PANEL).pack()
        t1 = row["Type 1"]
        t2 = row.get("Type 2", "")
        type_f = tk.Frame(c, bg=PANEL)
        type_f.pack(pady=4)
        type_badge(type_f, t1)
        if pd.notna(t2) and t2:
            type_badge(type_f, str(t2))

        tk.Label(c, text=f"Gen {int(row['Generation'])}  {'★ Legendary' if bool(row['Legendary']) else ''}",
                 font=FONT_SM, fg=SUBTEXT, bg=PANEL).pack(pady=(2,8))

        sg = tk.Frame(c, bg=PANEL)
        sg.pack()
        for i, s in enumerate(STATS):
            val = int(row.get(s, 0))
            max_v = 780 if s == "Total" else 255
            stat_bar(sg, s, val, max_v, row=i)

    def _compare(self):
        n1 = self.p1_var.get(); n2 = self.p2_var.get()
        r1 = self.df[self.df["Name"] == n1]
        r2 = self.df[self.df["Name"] == n2]
        if r1.empty or r2.empty:
            messagebox.showerror("Not Found", "One or both Pokémon not found.")
            return
        r1 = r1.iloc[0]; r2 = r2.iloc[0]

        for w in self.card_frame.winfo_children():
            w.destroy()
        self._make_card(self.card_frame, r1, 0, "#4FC3F7")
        tk.Label(self.card_frame, text="VS", font=("Georgia",22,"bold"),
                 fg=ACCENT, bg=BG).grid(row=0, column=1, padx=10)
        self._make_card(self.card_frame, r2, 2, "#FF6B35")

        # Radar / bar chart
        stats = ["HP","Attack","Defense","Sp. Atk","Sp. Def","Speed"]
        v1 = [int(r1[s]) for s in stats]
        v2 = [int(r2[s]) for s in stats]

        plt.style.use("dark_background")
        fig, ax = plt.subplots(figsize=(7, 3.5))
        fig.patch.set_facecolor(PANEL)
        ax.set_facecolor("#0d1117")
        x = np.arange(len(stats)); w = 0.35
        ax.bar(x - w/2, v1, w, label=n1, color="#4FC3F7", edgecolor="#30363d")
        ax.bar(x + w/2, v2, w, label=n2, color="#FF6B35", edgecolor="#30363d")
        ax.set_xticks(x); ax.set_xticklabels(stats, color=TEXT)
        ax.tick_params(colors=TEXT)
        ax.legend(facecolor=PANEL, labelcolor=TEXT)
        ax.set_title("Stats Comparison", color=TEXT, fontsize=13)
        ax.grid(axis="y", alpha=0.3)
        plt.tight_layout()
        embed_figure(fig, self.chart_area)


# ── Entry ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = App()
    app.mainloop()
