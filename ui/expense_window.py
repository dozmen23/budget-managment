import tkinter as tk
from tkinter import messagebox
from datetime import datetime

from utils.colors import Colors
from utils.i18n import t
from services.expense_service import ExpenseService

class ExpenseView(tk.Frame):
    def __init__(self, parent, user: dict):
        super().__init__(parent, bg=Colors.BG_CARD)
        self.user = user
        self.user_id = user.get("id")
        self.service = ExpenseService()

        # i18n uyumlu periyot haritası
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
        #     # self.wrapper, text=t("add_expense"),
        #     # bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY,
        #     # font=("Segoe UI", 18, "bold"), anchor="w"
        # )
        # title.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 25))

    def _setup_form_fields(self):
        # 1. Başlık (Title) - Spotify, Netflix vb.
        self._create_label(t("title"), 1)
        self.title_entry = self._create_entry(1)
        self.title_entry.focus_set()
        
        # 2. Tutar (Amount)
        self._create_label(t("amount"), 2)
        self.amount_entry = self._create_entry(2)

        # 3. Kategori (Category)
        self._create_label(t("category"), 3)
        self.category_entry = self._create_entry(3)
        self.category_entry.insert(0, "Other")

        # 4. Gider Tipi (Radio)
        type_label_text = t("expense_type") if t("expense_type") != "expense_type" else "Gider Tipi"
        self._create_label(type_label_text, 4)
        
        self.type_var = tk.StringVar(value="one_time")
        type_frame = tk.Frame(self.wrapper, bg=Colors.BG_CARD)
        type_frame.grid(row=4, column=1, sticky="w", pady=10)

        modes = [("one_time", "one_time"), ("subscriptions", "subscription")]
        for lang_key, val in modes:
            tk.Radiobutton(
                type_frame, text=t(lang_key), variable=self.type_var, 
                value=val, command=self._toggle_dynamic_fields,
                bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY, font=("Segoe UI", 10),
                selectcolor=Colors.BG_CARD, activebackground=Colors.BG_CARD
            ).pack(side="left", padx=(0, 20))

        # 5. Dinamik Alanlar (Tarih/Periyot) - Satır 5
        self.dynamic_frame = tk.Frame(self.wrapper, bg=Colors.BG_CARD)
        self.dynamic_frame.grid(row=5, column=0, columnspan=2, sticky="ew")
        self.dynamic_frame.grid_columnconfigure(1, weight=1)

        # 6. Açıklama (Description) - Satır 6
        self._create_label(t("description"), 6, sticky="nw")
        self.desc_text = tk.Text(
            self.wrapper, bg=Colors.BG_ENTRY, fg=Colors.TEXT_PRIMARY,
            insertbackground=Colors.TEXT_PRIMARY, relief="flat",
            font=("Segoe UI", 10), height=3, bd=0,
            highlightthickness=1, highlightbackground=Colors.BORDER_LIGHT, 
            highlightcolor=Colors.BTN_PRIMARY
        )
        self.desc_text.grid(row=6, column=1, sticky="ew", pady=10)

    def _setup_footer(self):
        # Kaydet butonu artık satır 7'de
        save_btn = tk.Button(
            self.wrapper, text=t("save"), command=self.save_expense,
            bg=Colors.BTN_PRIMARY, fg="white",
            activebackground=Colors.BTN_PRIMARY_ACTIVE, activeforeground="white",
            relief="flat", font=("Segoe UI", 11, "bold"),
            padx=25, pady=12, cursor="hand2", bd=0
        )
        save_btn.grid(row=7, column=1, pady=(20, 0), sticky="e")

    # Yardımcı metodlar aynı kalıyor...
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

        mode = self.type_var.get()
        today = datetime.now().strftime("%Y-%m-%d")

        if mode == "one_time":
            tk.Label(self.dynamic_frame, text=t("date_format"), bg=Colors.BG_CARD, 
                     fg=Colors.TEXT_LABEL, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", pady=10, padx=(0, 15))
            self.date_entry = self._create_entry(0, parent=self.dynamic_frame)
            self.date_entry.insert(0, today)
        else:
            tk.Label(self.dynamic_frame, text=t("period"), bg=Colors.BG_CARD, 
                     fg=Colors.TEXT_LABEL, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", pady=10, padx=(0, 15))
            
            freq_options = list(self.freq_options_map.keys())
            self.freq_var = tk.StringVar(value=freq_options[1])
            
            freq_menu = tk.OptionMenu(self.dynamic_frame, self.freq_var, *freq_options)
            freq_menu.config(bg=Colors.BG_ENTRY, fg=Colors.TEXT_PRIMARY, relief="flat", highlightthickness=1, font=("Segoe UI", 10))
            freq_menu.grid(row=0, column=1, sticky="w", pady=10)

            tk.Label(self.dynamic_frame, text=t("start_date_info"), bg=Colors.BG_CARD, 
                     fg=Colors.TEXT_LABEL, font=("Segoe UI", 10, "bold")).grid(row=1, column=0, sticky="w", pady=10, padx=(0, 15))
            self.start_date_entry = self._create_entry(1, parent=self.dynamic_frame)
            self.start_date_entry.insert(0, today)

    def save_expense(self):
        success, msg = self.service.add_expense(
            user_id=self.user_id,
            title_str=self.title_entry.get(),
            amount_str=self.amount_entry.get(),
            expense_type=self.type_var.get(),
            date_str=self.date_entry.get() if self.type_var.get() == "one_time" else "",
            start_date_str=self.start_date_entry.get() if self.type_var.get() == "subscription" else "",
            frequency=self.freq_options_map.get(self.freq_var.get()) if self.type_var.get() == "subscription" else "once",
            category=self.category_entry.get(),
            description=self.desc_text.get("1.0", "end").strip()
        )

        if not success:
            messagebox.showerror(t("error"), msg)
            return

        messagebox.showinfo(t("success"), msg)
        self._reset_form()

    def _reset_form(self):
        self.title_entry.delete(0, "end")
        self.amount_entry.delete(0, "end")
        self.category_entry.delete(0, "end")
        self.category_entry.insert(0, "Other")
        self.desc_text.delete("1.0", "end")
        self.type_var.set("one_time")
        self._toggle_dynamic_fields()