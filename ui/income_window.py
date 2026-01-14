# ui/income_window.py

import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from utils.colors import Colors
from utils.i18n import t
from services.income_service import IncomeService

class IncomeView(tk.Frame):
    def __init__(self, parent, user: dict):
        super().__init__(parent, bg=Colors.BG_CARD)
        self.user = user
        self.user_id = user.get("id")
        self.income_service = IncomeService()

        self.freq_options_map = {
            t("weekly"): "weekly",
            t("monthly"): "monthly",
            t("yearly"): "yearly"
        }

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self._build_ui()

    def _build_ui(self):
        self.wrapper = tk.Frame(self, bg=Colors.BG_CARD, padx=30, pady=25)
        self.wrapper.grid(row=0, column=0, sticky="nsew")
        self.wrapper.grid_columnconfigure(1, weight=1)

        # self._setup_header()
        self._setup_form_fields()
        self._setup_footer()
        
        self._toggle_dynamic_fields()

    # def _setup_header(self):
        # title = tk.Label(
        #     # self.wrapper,
        #     # bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY,
        #     # font=("Segoe UI", 18, "bold"), anchor="w"
        # )
        # title.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 25))

    def _setup_form_fields(self):
        # 1. Başlık (Title) - Örn: Maaş, Kira Geliri
        self._create_label(t("title"), 1)
        self.income_title_entry = self._create_entry(1)
        self.income_title_entry.focus_set()
        
        # 2. Tutar (Amount)
        self._create_label(t("amount"), 2)
        self.income_amount_entry = self._create_entry(2)

        # 3. Gelir Tipi (Radio)
        self._create_label(t("income_type"), 3)
        self.income_type_var = tk.StringVar(value="one_time")
        
        type_frame = tk.Frame(self.wrapper, bg=Colors.BG_CARD)
        type_frame.grid(row=3, column=1, sticky="w", pady=10)

        for mode_key, mode_val in [("one_time", "one_time"), ("recurring", "recurring")]:
            tk.Radiobutton(
                type_frame, text=t(mode_key), variable=self.income_type_var, 
                value=mode_val, command=self._toggle_dynamic_fields,
                bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY, font=("Segoe UI", 10),
                selectcolor=Colors.BG_CARD, activebackground=Colors.BG_CARD
            ).pack(side="left", padx=(0, 20))

        # 4. Dinamik Alan Konteyneri (Tarih / Periyot Seçimi)
        self.dynamic_frame = tk.Frame(self.wrapper, bg=Colors.BG_CARD)
        self.dynamic_frame.grid(row=4, column=0, columnspan=2, sticky="ew")
        self.dynamic_frame.grid_columnconfigure(1, weight=1)

        # 5. Açıklama (Description)
        self._create_label(t("description"), 5, sticky="nw")
        self.income_desc_text = tk.Text(
            self.wrapper, bg=Colors.BG_ENTRY, fg=Colors.TEXT_PRIMARY,
            insertbackground=Colors.TEXT_PRIMARY, relief="flat",
            font=("Segoe UI", 10), height=3, bd=0,
            highlightthickness=1, highlightbackground=Colors.BORDER_LIGHT, 
            highlightcolor=Colors.BTN_PRIMARY
        )
        self.income_desc_text.grid(row=5, column=1, sticky="ew", pady=10)

    def _setup_footer(self):
        save_btn = tk.Button(
            self.wrapper, text=t("save"), command=self.save_income,
            bg=Colors.BTN_PRIMARY, fg="white",
            activebackground=Colors.BTN_PRIMARY_ACTIVE, activeforeground="white",
            relief="flat", font=("Segoe UI", 11, "bold"),
            padx=25, pady=12, cursor="hand2", bd=0
        )
        save_btn.grid(row=6, column=1, pady=(20, 0), sticky="e")

    def _create_label(self, text, row, sticky="w"):
        lbl = tk.Label(self.wrapper, text=text, bg=Colors.BG_CARD, 
                       fg=Colors.TEXT_LABEL, font=("Segoe UI", 10, "bold"))
        lbl.grid(row=row, column=0, sticky=sticky, pady=10, padx=(0, 15))

    def _create_entry(self, row, parent=None):
        target = parent if parent else self.wrapper
        entry = tk.Entry(
            target, bg=Colors.BG_ENTRY, fg=Colors.TEXT_PRIMARY,
            insertbackground=Colors.TEXT_PRIMARY, relief="flat",
            font=("Segoe UI", 10), bd=0, highlightthickness=1, 
            highlightbackground=Colors.BORDER_LIGHT, highlightcolor=Colors.BTN_PRIMARY
        )
        entry.grid(row=row, column=1, sticky="ew", pady=10, ipady=8)
        return entry

    def _toggle_dynamic_fields(self):
        for widget in self.dynamic_frame.winfo_children():
            widget.destroy()

        mode = self.income_type_var.get()
        today = datetime.now().strftime("%Y-%m-%d")

        if mode == "one_time":
            tk.Label(self.dynamic_frame, text=t("date_format"), bg=Colors.BG_CARD, 
                     fg=Colors.TEXT_LABEL, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", pady=10, padx=(0, 15))
            self.income_date_entry = self._create_entry(0, parent=self.dynamic_frame)
            self.income_date_entry.insert(0, today)
        else:
            tk.Label(self.dynamic_frame, text=t("period"), bg=Colors.BG_CARD, 
                     fg=Colors.TEXT_LABEL, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", pady=10, padx=(0, 15))
            
            freq_options = list(self.freq_options_map.keys())
            default_val = freq_options[1] if len(freq_options) > 1 else freq_options[0]
            self.income_freq_var = tk.StringVar(value=default_val)
            
            freq_menu = tk.OptionMenu(self.dynamic_frame, self.income_freq_var, *freq_options)
            freq_menu.config(bg=Colors.BG_ENTRY, fg=Colors.TEXT_PRIMARY, relief="flat", highlightthickness=1, font=("Segoe UI", 10))
            freq_menu.grid(row=0, column=1, sticky="w", pady=10)

            tk.Label(self.dynamic_frame, text=t("start_date_info"), bg=Colors.BG_CARD, 
                     fg=Colors.TEXT_LABEL, font=("Segoe UI", 10, "bold")).grid(row=1, column=0, sticky="w", pady=10, padx=(0, 15))
            self.income_start_date_entry = self._create_entry(1, parent=self.dynamic_frame)
            self.income_start_date_entry.insert(0, today)

    def save_income(self):
        title = self.income_title_entry.get()
        amount = self.income_amount_entry.get()
        income_type = self.income_type_var.get()
        desc = self.income_desc_text.get("1.0", "end").strip()

        if income_type == "one_time":
            date_str = self.income_date_entry.get()
            start_date_str = ""
            freq = "once"
        else:
            date_str = ""
            start_date_str = self.income_start_date_entry.get()
            freq = self.freq_options_map.get(self.income_freq_var.get())

        success, msg = self.income_service.add_income(
            user_id=self.user_id,
            title_str=title,
            amount_str=amount,
            income_type=income_type,
            date_str=date_str,
            start_date_str=start_date_str,
            frequency=freq,
            description=desc
        )

        if not success:
            messagebox.showerror(t("error"), msg)
            return

        messagebox.showinfo(t("success"), msg)
        self._reset_form()

    def _reset_form(self):
        self.income_title_entry.delete(0, "end")
        self.income_amount_entry.delete(0, "end")
        self.income_desc_text.delete("1.0", "end")
        self.income_type_var.set("one_time")
        self._toggle_dynamic_fields()