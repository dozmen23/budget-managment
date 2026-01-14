# subscription_window.py
# --------------------------------------------------
# Abonelik giderlerini yönetir:
# - Listeleme
# - Ekleme/güncelleme
# - Silme
# --------------------------------------------------

import tkinter as tk
from tkinter import ttk
from utils.colors import Colors
from utils.i18n import t
from services.subscription_service import SubscriptionService

class SubscriptionView(tk.Frame):
    def __init__(self, parent, user: dict):
        super().__init__(parent, bg=Colors.BG_CARD)
        self.user = user
        self.user_id = user.get("id")
        self.service = SubscriptionService()

        self._build_ui()
        self._load_data()

    def _build_ui(self):
        self.wrapper = tk.Frame(self, bg=Colors.BG_CARD, padx=30, pady=25)
        self.wrapper.pack(fill="both", expand=True)

        # --- HEADER ---
        header_frame = tk.Frame(self.wrapper, bg=Colors.BG_CARD)
        header_frame.pack(fill="x", pady=(0, 25))

        title = tk.Label(
            header_frame, text=t("subscriptions_2"),
            bg=Colors.BG_CARD, fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold")
        )
        title.pack(side="left")

        # --- ÖZET KARTLARI ---
        stats_frame = tk.Frame(self.wrapper, bg=Colors.BG_CARD)
        stats_frame.pack(fill="x", pady=(0, 25))

        self.card_count = self._create_stat_card(stats_frame, t("active_subs_count"), "0", 0)
        self.card_total = self._create_stat_card(stats_frame, t("monthly_total"), "0.00 TL", 1)

        # --- TABLO ALANI ---
        tree_container = tk.Frame(self.wrapper, bg=Colors.BG_CARD, bd=0, highlightthickness=0)
        tree_container.pack(fill="both", expand=True)

        columns = ("title", "name", "category", "period", "amount")
        self.tree = ttk.Treeview(tree_container, columns=columns, show="headings", selectmode="browse")
        
        self.tree.heading("title", text=t("title"))
        self.tree.heading("name", text=t("description"))
        self.tree.heading("category", text=t("category"))
        self.tree.heading("period", text=t("period"))
        self.tree.heading("amount", text=t("amount"))

        # --- SÜTUN GENİŞLİK VE ESNEKLİK AYARLARI (SIĞMA ÇÖZÜMÜ) ---
        self.tree.column("title", width=120, minwidth=100, anchor="w", stretch=False)
        
        self.tree.column("name", width=180, minwidth=150, anchor="w", stretch=True)
        
        self.tree.column("category", width=100, minwidth=80, anchor="center", stretch=False)
        
        self.tree.column("period", width=90, minwidth=80, anchor="center", stretch=False)
        
        self.tree.column("amount", width=110, minwidth=100, anchor="e", stretch=False)

        scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _create_stat_card(self, parent, title, value, column):
        card = tk.Frame(parent, bg=Colors.BG_ENTRY, padx=20, pady=15, 
                        highlightthickness=1, highlightbackground=Colors.BORDER_LIGHT)
        card.grid(row=0, column=column, padx=(0, 20), sticky="nsew")
        
        tk.Label(card, text=title, bg=Colors.BG_ENTRY, fg=Colors.TEXT_LABEL, 
                 font=("Segoe UI", 10)).pack(anchor="w")
        
        lbl_value = tk.Label(card, text=value, bg=Colors.BG_ENTRY, fg=Colors.BTN_PRIMARY, 
                             font=("Segoe UI", 14, "bold"))
        lbl_value.pack(anchor="w", pady=(5, 0))
        
        return lbl_value

    def _load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        subs = self.service.get_subscriptions(self.user_id)
        stats = self.service.get_stats(self.user_id)

        curr = self.user.get('settings', {}).get('currency', 'TRY')
        monthly_total = float(stats.get("monthly_total", 0))
        
        self.card_count.config(text=str(stats.get("count", 0)))
        self.card_total.config(text=f"{monthly_total:,.2f} {curr}")

        for sub in subs:
            freq = sub.get("frequency", "once")
            period_display = t(freq) if t(freq) != freq else freq
            
            try:
                amt_val = float(sub.get("amount", 0))
            except (TypeError, ValueError):
                amt_val = 0.0

            self.tree.insert("", "end", values=(
                sub.get("title", ""),     
                sub.get("description", ""), 
                sub.get("category", ""),   
                period_display,            
                f"{amt_val:,.2f}"       
            ))

    def refresh(self):
        self._load_data()