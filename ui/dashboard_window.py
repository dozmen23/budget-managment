import tkinter as tk
from tkinter import ttk

from utils.colors import Colors
from utils.i18n import t
from database.connection import get_connection


INCOME_COLOR = "#2E7D32"     
EXPENSE_COLOR = "#C62828"   


class DashboardView(tk.Frame):
    def __init__(self, parent, user: dict):
        super().__init__(parent, bg=Colors.BG_CARD)
        self.user = user
        self.user_id = user.get("id")

        # UI state
        self.total_income_var = tk.StringVar(value="—")
        self.total_expense_var = tk.StringVar(value="—")
        self.balance_var = tk.StringVar(value="—")

        self.month_income_var = tk.StringVar(value="—")
        self.month_expense_var = tk.StringVar(value="—")

        self._build_ui()
        self.refresh()

    # UI

    def _build_ui(self):
        root = tk.Frame(self, bg=Colors.BG_CARD, padx=20, pady=20)
        root.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # FINANCIAL SUMMARY 

        summary = self._section(root, f"📊 {t('dashboard_2')}")
        summary.pack(fill="x")

        cards = tk.Frame(summary, bg=Colors.BG_CARD)
        cards.pack(fill="x")

        self._card(cards, "💰", t("total_income"),
                   self.total_income_var, INCOME_COLOR)\
            .grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        self._card(cards, "💸", t("total_expense"),
                   self.total_expense_var, EXPENSE_COLOR)\
            .grid(row=0, column=1, sticky="nsew", padx=(0, 12))

        self.balance_value_label = self._card(
            cards, "⚖️", t("balance"), self.balance_var
        )
        self.balance_value_label.grid(row=0, column=2, sticky="nsew")

        for i in range(3):
            cards.grid_columnconfigure(i, weight=1)

        month_row = tk.Frame(summary, bg=Colors.BG_CARD)
        month_row.pack(fill="x", pady=(14, 0))

        self._mini_card(month_row, "📅", t("this_month_income"),
                        self.month_income_var, INCOME_COLOR)\
            .grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        self._mini_card(month_row, "📅", t("this_month_expense"),
                        self.month_expense_var, EXPENSE_COLOR)\
            .grid(row=0, column=1, sticky="nsew")

        month_row.grid_columnconfigure(0, weight=1)
        month_row.grid_columnconfigure(1, weight=1)

        # RECENT TRANSACTIONS

        section = self._section(root, f"🧾 {t('recent_transactions')}")
        section.pack(fill="both", expand=True, pady=(18, 0))

        header = tk.Frame(section, bg=Colors.BG_CARD)
        header.pack(fill="x")

        tk.Label(
            header,
            text=t("recent_transactions"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left")

        tk.Button(
            header,
            text=t("refresh"),
            command=self.refresh,
            bg=Colors.BG_ENTRY,
            fg=Colors.TEXT_PRIMARY,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2",
        ).pack(side="right")

        table_wrap = tk.Frame(section, bg=Colors.BG_CARD)
        table_wrap.pack(fill="both", expand=True, pady=(12, 0))

        self.empty_label = tk.Label(
            table_wrap,
            text=f"— {t('no_transactions')} —",
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_SECONDARY,
            font=("Segoe UI", 10),
        )
        self.empty_label.pack(fill="both", expand=True)

        columns = ("date", "type", "title", "amount")
        self.tree = ttk.Treeview(table_wrap, columns=columns, show="headings", height=8)

        self.tree.heading("date", text=t("date"))
        self.tree.heading("type", text=t("type"))
        self.tree.heading("title", text=t("title"))
        self.tree.heading("amount", text=t("amount"))

        self.tree.column("date", width=120, anchor="w", stretch=False)
        self.tree.column("type", width=110, anchor="w", stretch=False)
        self.tree.column("title", width=220, anchor="w", stretch=True)
        self.tree.column("amount", width=160, anchor="e", stretch=False)

        self._yscroll = ttk.Scrollbar(table_wrap, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=self._yscroll.set)
        self._tree_packed = False

    # COMPONENTS

    def _section(self, parent, title):
        box = tk.Frame(
            parent,
            bg=Colors.BG_CARD,
            highlightbackground=Colors.BORDER_LIGHT,
            highlightthickness=1,
            padx=16,
            pady=14,
        )
        tk.Label(
            box,
            text=title,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 13, "bold"),
            anchor="w",
        ).pack(fill="x", pady=(0, 12))
        return box

    def _card(self, parent, icon, title, value_var, value_color=None):
        f = tk.Frame(parent, bg=Colors.BG_MAIN, padx=14, pady=12)

        header = tk.Frame(f, bg=Colors.BG_MAIN)
        header.pack(fill="x")

        tk.Label(header, text=icon, bg=Colors.BG_MAIN,
                 fg=Colors.TEXT_SECONDARY,
                 font=("Segoe UI Emoji", 12)).pack(side="left", padx=(0, 6))

        tk.Label(header, text=title, bg=Colors.BG_MAIN,
                 fg=Colors.TEXT_SECONDARY,
                 font=("Segoe UI", 10, "bold")).pack(side="left")

        value_label = tk.Label(
            f,
            textvariable=value_var,
            bg=Colors.BG_MAIN,
            fg=value_color or Colors.TEXT_PRIMARY,
            font=("Segoe UI", 18, "bold"),
            anchor="w",
        )
        value_label.pack(fill="x", pady=(6, 0))

        f.value_label = value_label
        return f

    def _mini_card(self, parent, icon, title, value_var, value_color=None):
        f = tk.Frame(parent, bg=Colors.BG_MAIN, padx=14, pady=10)

        tk.Label(
            f,
            text=f"{icon} {title}",
            bg=Colors.BG_MAIN,
            fg=Colors.TEXT_SECONDARY,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            f,
            textvariable=value_var,
            bg=Colors.BG_MAIN,
            fg=value_color or Colors.TEXT_PRIMARY,
            font=("Segoe UI", 14, "bold"),
            anchor="w",
        ).pack(fill="x", pady=(4, 0))

        return f

    # DATA

    def refresh(self):
        if not self.user_id:
            return

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT COALESCE(SUM(amount), 0) FROM incomes WHERE user_id = ?", (self.user_id,))
        total_income = float(cur.fetchone()[0])

        cur.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE user_id = ?", (self.user_id,))
        total_expense = float(cur.fetchone()[0])

        balance = total_income - total_expense

        self.total_income_var.set(self._fmt_money(total_income))
        self.total_expense_var.set(self._fmt_money(total_expense))
        self.balance_var.set(self._fmt_money(balance))

        if balance > 0:
            self.balance_value_label.value_label.config(fg=INCOME_COLOR)
        elif balance < 0:
            self.balance_value_label.value_label.config(fg=EXPENSE_COLOR)
        else:
            self.balance_value_label.value_label.config(fg=Colors.TEXT_PRIMARY)

        # month
        cur.execute("SELECT strftime('%Y-%m', 'now')")
        month_prefix = f"{cur.fetchone()[0]}%"

        cur.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM incomes "
            "WHERE user_id = ? AND COALESCE(date, start_date, '') LIKE ?",
            (self.user_id, month_prefix),
        )
        self.month_income_var.set(self._fmt_money(float(cur.fetchone()[0])))

        cur.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM expenses "
            "WHERE user_id = ? AND COALESCE(date, start_date, '') LIKE ?",
            (self.user_id, month_prefix),
        )
        self.month_expense_var.set(self._fmt_money(float(cur.fetchone()[0])))

        # recent transactions
        cur.execute(
            """
            SELECT COALESCE(date, start_date, '') AS tx_date,
                   'income' AS tx_type, COALESCE(title, ''), amount
            FROM incomes WHERE user_id = ?
            UNION ALL
            SELECT COALESCE(date, start_date, ''),
                   'expense', COALESCE(title, ''), amount
            FROM expenses WHERE user_id = ?
            ORDER BY tx_date DESC
            LIMIT 8
            """,
            (self.user_id, self.user_id),
        )

        rows = cur.fetchall()
        conn.close()
        self._render_recent(rows)

    def _render_recent(self, rows):
        for i in self.tree.get_children():
            self.tree.delete(i)

        if not rows:
            self.empty_label.pack(fill="both", expand=True)
            return

        self.empty_label.pack_forget()

        if not self._tree_packed:
            self.tree.pack(side="left", fill="both", expand=True)
            self._yscroll.pack(side="right", fill="y")
            self._tree_packed = True

        for r in rows:
            tx_type = r[1]

            dot = "🟢" if tx_type == "income" else "🔴"

            self.tree.insert(
                "",
                "end",
                values=(
                    r[0],
                    f"{dot} {t(tx_type)}",
                    r[2],
                    self._fmt_money(float(r[3])),
                ),
            )

    def _fmt_money(self, val: float) -> str:
        from utils.currency import get_currency_symbol
        code = "TRY"
        if self.user and "settings" in self.user:
            code = self.user["settings"].get("currency", "TRY")
        
        symbol = get_currency_symbol(code)
        return f"{symbol} {val:,.2f}"
