# ui/transaction_list_window.py

import tkinter as tk
from tkinter import ttk

from utils.colors import Colors
from utils.i18n import t
from services.transaction_service import TransactionService


class TransactionListView(tk.Frame):
    def __init__(self, parent, user: dict):
        super().__init__(parent, bg=Colors.BG_CARD)
        self.user = user
        self.user_id = user.get("id")
        self.service = TransactionService()

        self._setup_style()
        self._build_ui()
        self._load_data()

    # stil

    def _setup_style(self):
        style = ttk.Style()

        style.layout(
            "Treeview",
            [("Treeview.treearea", {"sticky": "nswe"})]
        )

        style.configure(
            "Treeview",
            background=Colors.BG_CARD,
            foreground=Colors.TEXT_PRIMARY,
            fieldbackground=Colors.BG_CARD,
            rowheight=34,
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

    def _build_ui(self):
        wrapper = tk.Frame(self, bg=Colors.BG_CARD, padx=30, pady=25)
        wrapper.pack(fill="both", expand=True)

        tk.Label(
            wrapper,
            text=t("transactions_2"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold")
        ).pack(anchor="w", pady=(0, 20))

        table_wrap = tk.Frame(wrapper, bg=Colors.BG_CARD)
        table_wrap.pack(fill="both", expand=True)

        columns = ("date", "type", "title", "description", "amount")
        self.tree = ttk.Treeview(
            table_wrap,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        self.tree.heading("date", text=t("date"))
        self.tree.heading("type", text=t("type"))
        self.tree.heading("title", text=t("title"))
        self.tree.heading("description", text=t("description"))
        self.tree.heading("amount", text=t("amount"))

        self.tree.column("date", width=100, anchor="center", stretch=False)
        self.tree.column("type", width=95, anchor="center", stretch=False)
        self.tree.column("title", width=140, anchor="w", stretch=False)
        self.tree.column("description", width=200, anchor="w", stretch=True)
        self.tree.column("amount", width=120, anchor="e", stretch=False)

        scrollbar = ttk.Scrollbar(
            table_wrap,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    # DATA

    def _load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        transactions = self.service.get_transactions_for_user(self.user_id)
        currency = self.user.get("settings", {}).get("currency", "TRY")

        for tx in transactions:
            tx_type = tx.get("type", "expense")
            is_income = tx_type == "income"

            dot = "🟢" if is_income else "🔴"
            type_text = f"{dot} {t('income') if is_income else t('expense')}"

            try:
                amount = float(tx.get("amount", 0))
            except (TypeError, ValueError):
                amount = 0.0

            sign = "+" if is_income else ""
            amount_str = f"{sign}{amount:,.2f} {currency}"

            self.tree.insert(
                "",
                "end",
                values=(
                    tx.get("tx_date") or "",
                    type_text,
                    tx.get("title") or "",
                    tx.get("description") or "",
                    amount_str,
                )
            )

    def refresh(self):
        self._load_data()
