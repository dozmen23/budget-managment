import tkinter as tk
from tkinter import messagebox

from utils.colors import Colors
from utils.i18n import t
from services.auth_service import AuthService

from ui.dashboard_window import DashboardView
from ui.income_window import IncomeView
from ui.expense_window import ExpenseView
from ui.subscription_window import SubscriptionView
from ui.transaction_list_window import TransactionListView
from ui.statistics_window import StatisticsView
from ui.settings_window import SettingsView


class MainWindow:
    def __init__(self, parent: tk.Tk, user: dict):
        self.parent = parent
        self.user = user
        self.user_id = user.get("id")

        self.window = tk.Toplevel(parent)
        self.window.title(f"BudgetMaster")
        self.window.geometry("900x600")
        self.window.configure(bg=Colors.BG_MAIN)
        self.window.resizable(False, False)

        self._active_nav_key = None
        self._nav_items = {}
        self._current_view = None

        self.window.bind("<<LanguageChanged>>", self._on_language_changed)

        self._center_window(900, 600)
        self._build_ui()

        self.window.protocol("WM_DELETE_WINDOW", self.on_close)

    # LANGUAGE CHANGE HANDLER

    def _on_language_changed(self, event=None):
        """
        Dil değiştiğinde MainWindow'u tamamen yeniden kurar.
        En temiz ve hatasız yöntem.
        """
        self.window.destroy()
        MainWindow(self.parent, self.user)

    # WINDOW POSITION

    def _center_window(self, w, h):
        ws = self.window.winfo_screenwidth()
        hs = self.window.winfo_screenheight()
        x = int((ws / 2) - (w / 2))
        y = int((hs / 2) - (h / 2))
        self.window.geometry(f"{w}x{h}+{x}+{y}")

    # UI BUILD

    def _build_ui(self):
        self.window.grid_rowconfigure(0, weight=1)
        self.window.grid_columnconfigure(1, weight=1)

        # ---------------- SIDEBAR ----------------

        sidebar = tk.Frame(
            self.window,
            bg=Colors.BG_CARD,
            width=240,
            highlightbackground=Colors.BORDER_LIGHT,
            highlightthickness=1,
        )
        sidebar.grid(row=0, column=0, sticky="nsw")
        sidebar.grid_propagate(False)

        # ---------------- CONTENT ROOT ----------------

        content_root = tk.Frame(self.window, bg=Colors.BG_MAIN)
        content_root.grid(row=0, column=1, sticky="nsew")
        content_root.grid_rowconfigure(1, weight=1)
        content_root.grid_columnconfigure(0, weight=1)

        # ---------------- TOP BAR ----------------

        topbar = tk.Frame(
            content_root,
            bg=Colors.BG_CARD,
            height=64,
            highlightbackground=Colors.BORDER_LIGHT,
            highlightthickness=1,
        )
        topbar.grid(row=0, column=0, sticky="ew")
        topbar.grid_propagate(False)

        self.page_title_var = tk.StringVar(value=t("dashboard"))
        tk.Label(
            topbar,
            textvariable=self.page_title_var,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 14, "bold"),
        ).pack(side="left", padx=18)

        user_area = tk.Frame(
            topbar,
            bg=Colors.BG_CARD,
        )
        user_area.pack(side="right", padx=18, pady=12)

        tk.Label(
            user_area,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_SECONDARY,
            font=("Segoe UI", 10),
        ).pack(side="left", padx=(6, 0))

        # ---------------- BODY ----------------

        body = tk.Frame(content_root, bg=Colors.BG_MAIN, padx=0, pady=0)
        body.grid(row=1, column=0, sticky="nsew")
        body.grid_rowconfigure(0, weight=1)
        body.grid_columnconfigure(0, weight=1)

        self.content = tk.Frame(
            body,
            bg=Colors.BG_CARD,
            highlightbackground=Colors.BORDER_LIGHT,
            highlightthickness=1,
        )
        self.content.grid(row=0, column=0, sticky="nsew")
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        # ---------------- SIDEBAR HEADER ----------------

        header = tk.Frame(sidebar, bg=Colors.BG_CARD)
        header.pack(fill="x", padx=18, pady=(18, 12))

        tk.Label(
            header,
            text="BudgetMaster",
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold"),
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            header,
            text=f"{t('welcome')}, {self.user.get('username', '')}",
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_SECONDARY,
            font=("Segoe UI", 10),
            anchor="w",
        ).pack(fill="x", pady=(6, 0))

        tk.Frame(
            sidebar,
            bg=Colors.BORDER_LIGHT,
            height=1
        ).pack(fill="x", padx=18, pady=(12, 10))

        # ---------------- NAV ----------------

        nav = tk.Frame(sidebar, bg=Colors.BG_CARD)
        nav.pack(fill="both", expand=True, padx=10)

        footer = tk.Frame(sidebar, bg=Colors.BG_CARD)
        footer.pack(fill="x", padx=10, pady=10)

        def go(key, view_cls):
            self._set_active_nav(key)
            self.page_title_var.set(t(key))
            self.show_view(view_cls)

        self._create_nav_item(nav, "dashboard", lambda: go("dashboard", DashboardView))
        self._create_nav_item(nav, "add_income", lambda: go("add_income", IncomeView))
        self._create_nav_item(nav, "add_expense", lambda: go("add_expense", ExpenseView))
        self._create_nav_item(nav, "subscriptions", lambda: go("subscriptions", SubscriptionView))
        self._create_nav_item(nav, "transactions", lambda: go("transactions", TransactionListView))
        self._create_nav_item(nav, "statistics", lambda: go("statistics", StatisticsView))
        self._create_nav_item(nav, "settings", lambda: go("settings", SettingsView))

        tk.Frame(footer, bg=Colors.BORDER_LIGHT, height=1).pack(fill="x", pady=(0, 10))
        self._create_nav_item(footer, "logout", self.confirm_logout)

        self._set_active_nav("dashboard")
        self.show_view(DashboardView)

    # VIEW HANDLING

    def show_view(self, view_cls):
        if self._current_view:
            self._current_view.destroy()

        self._current_view = view_cls(self.content, user=self.user)
        self._current_view.grid(row=0, column=0, sticky="nsew")

    # NAV ITEM

    def _create_nav_item(self, parent, key: str, command):
        row = tk.Frame(parent, bg=Colors.BG_CARD)
        row.pack(fill="x", pady=3)

        indicator = tk.Frame(row, width=4, bg=Colors.BG_CARD)
        indicator.pack(side="left", fill="y")

        label = tk.Label(
            row,
            text=t(key),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 10),
            anchor="w",
            padx=12,
            pady=10,
            cursor="hand2",
        )
        label.pack(side="left", fill="x", expand=True)

        def on_enter(_):
            if self._active_nav_key != key:
                row.configure(bg=Colors.BG_ENTRY)
                label.configure(bg=Colors.BG_ENTRY)

        def on_leave(_):
            if self._active_nav_key != key:
                row.configure(bg=Colors.BG_CARD)
                label.configure(bg=Colors.BG_CARD)

        def on_click(_):
            command()

        for w in (row, label):
            w.bind("<Enter>", on_enter)
            w.bind("<Leave>", on_leave)
            w.bind("<Button-1>", on_click)

        self._nav_items[key] = {
            "row": row,
            "indicator": indicator,
            "label": label,
        }

    # STATE

    def _set_active_nav(self, key: str):
        self._active_nav_key = key
        for k, parts in self._nav_items.items():
            row = parts["row"]
            indicator = parts["indicator"]
            label = parts["label"]

            if k == key:
                row.configure(bg=Colors.BG_ENTRY)
                label.configure(bg=Colors.BG_ENTRY, font=("Segoe UI", 10, "bold"))
                indicator.configure(bg=Colors.BTN_PRIMARY)
            else:
                row.configure(bg=Colors.BG_CARD)
                label.configure(bg=Colors.BG_CARD, font=("Segoe UI", 10))
                indicator.configure(bg=Colors.BG_CARD)

    # LOGOUT / CLOSE

    def confirm_logout(self):
        if messagebox.askyesno(t("logout"), t("logout_confirm")):
            self.logout()

    def logout(self):
        AuthService().logout(self.user_id)
        self.window.destroy()
        self.parent.deiconify()

        for widget in self.parent.winfo_children():
            widget.destroy()

        from ui.login_window import LoginWindow
        LoginWindow(self.parent)

    def on_close(self):
        self.parent.destroy()
