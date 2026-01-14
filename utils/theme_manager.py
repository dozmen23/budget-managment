import tkinter as tk
from tkinter import ttk
from utils.colors import Colors

def apply_global_style():
    style = ttk.Style()
    
    # --- Tema Uygulama ve Loglama ---
    target_theme = "clam"
    try:
        style.theme_use(target_theme)
        current_theme = style.theme_use()
        print(f"[INFO] UI Theme successfully set to: {current_theme}")
    except tk.TclError:
        current_theme = style.theme_use()
        print(f"[WARNING] '{target_theme}' theme not found. Using default: {current_theme}")

    # --- Treeview (Tablo) Stili ---
    style.configure(
        "Treeview",
        background=Colors.BG_CARD,
        foreground=Colors.TEXT_PRIMARY,
        rowheight=35,
        fieldbackground=Colors.BG_CARD,
        font=("Segoe UI", 10),
        borderwidth=0
    )
    
    style.configure(
        "Treeview.Heading",
        background=Colors.BG_ENTRY,
        foreground=Colors.TEXT_LABEL,
        font=("Segoe UI", 10, "bold"),
        relief="flat"
    )
    
    style.map("Treeview.Heading", background=[('active', Colors.BORDER_LIGHT)])

    # --- Scrollbar Stili ---
    style.configure(
        "Vertical.TScrollbar",
        gripcount=0,
        background=Colors.BORDER_LIGHT,
        darkcolor=Colors.BG_CARD,
        lightcolor=Colors.BG_CARD,
        troughcolor=Colors.BG_CARD,
        borderwidth=0,
        arrowsize=1
    )
    
    print("[DEBUG] Global TTK styles have been initialized.")