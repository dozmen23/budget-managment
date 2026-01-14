# ui/settings_window.py

import tkinter as tk
from tkinter import messagebox

from utils.colors import Colors
from services.settings_service import SettingsService
from utils.i18n import set_language, t

class SettingsView(tk.Frame):
    def __init__(self, parent, user: dict):
        super().__init__(parent, bg=Colors.BG_CARD)

        self.user = user
        self.user_id = user["id"]
        self.settings_service = SettingsService()
        self.settings = self.settings_service.get_or_create(self.user_id)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._build_ui()

    def _build_ui(self):
        self.wrapper = tk.Frame(self, bg=Colors.BG_CARD, padx=40, pady=30)
        self.wrapper.grid(row=0, column=0, sticky="nsew")
        self.wrapper.grid_columnconfigure(0, weight=1)

        # --- BAŞLIK ---
        title = tk.Label(
            self.wrapper, text=t("settings_2"),
            bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold"), anchor="w"
        )
        title.grid(row=0, column=0, sticky="w", pady=(0, 25))

        # --- FORM KONTEYNER ---
        form_container = tk.Frame(self.wrapper, bg=Colors.BG_CARD)
        form_container.grid(row=1, column=0, sticky="ew")
        form_container.grid_columnconfigure(0, weight=1)

        self._create_setting_item(
            form_container, t("language"), 1,
            options=["tr", "en"], 
            variable_name="language_var", 
            initial_val=self.settings.language
        )

        self._create_setting_item(
            form_container, t("currency"), 2,
            options=["TRY", "USD", "EUR"], 
            variable_name="currency_var", 
            initial_val=self.settings.currency
        )

        # --- KAYDET BUTONU (DÜZELTİLDİ) ---
        save_btn = tk.Button(
            self.wrapper, text=t("save"), command=self.save_settings,
            bg=Colors.BTN_PRIMARY, 
            fg=Colors.TEXT_PRIMARY, 
            activebackground=Colors.BTN_PRIMARY_ACTIVE, 
            activeforeground=Colors.TEXT_PRIMARY,
            relief="flat", font=("Segoe UI", 11, "bold"),
            pady=12, cursor="hand2", bd=0
        )
        save_btn.grid(row=2, column=0, sticky="ew", pady=(30, 0))

    def _create_setting_item(self, parent, label_text, row, options, variable_name, initial_val):
        frame = tk.Frame(parent, bg=Colors.BG_CARD)
        frame.grid(row=row, column=0, sticky="ew", pady=10)
        frame.grid_columnconfigure(0, weight=1)

        tk.Label(
            frame, text=label_text, bg=Colors.BG_CARD, fg=Colors.TEXT_LABEL,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 5))

        var = tk.StringVar(value=initial_val)
        setattr(self, variable_name, var)

        om = tk.OptionMenu(frame, var, *options)
        om.config(
            bg=Colors.BG_ENTRY, fg=Colors.TEXT_PRIMARY,
            activebackground=Colors.BORDER_LIGHT, activeforeground=Colors.TEXT_PRIMARY,
            highlightthickness=1, highlightbackground=Colors.BORDER_LIGHT,
            relief="flat", font=("Segoe UI", 10),
            padx=10, pady=8, bd=0, anchor="w"
        )
        om["menu"].config(
            bg=Colors.BG_ENTRY, fg=Colors.TEXT_PRIMARY,
            activebackground=Colors.BTN_PRIMARY, activeforeground=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 10), bd=0
        )
        om.pack(fill="x")

    def save_settings(self):
        new_language = self.language_var.get()
        new_currency = self.currency_var.get()

        self.settings_service.update(
            self.user_id,
            language=new_language,
            currency=new_currency,
        )
        set_language(new_language)

        # Update local user dict instant reflection
        if self.user and "settings" in self.user:
            self.user["settings"]["currency"] = new_currency
            self.user["settings"]["language"] = new_language

        from utils.config_manager import load_config, save_config
        try:
            cfg = load_config()
            cfg["language"] = new_language
            cfg["currency"] = new_currency
            save_config(cfg)
        except Exception as e:
            print(f"[ERROR] Could not save local config: {e}")

        messagebox.showinfo(t("success"), t("settings_saved"))
        self.winfo_toplevel().event_generate("<<LanguageChanged>>", when="tail")