import tkinter as tk
from tkinter import messagebox

from services.auth_service import AuthService
from utils.colors import Colors
from utils.config_manager import load_config, save_config
from utils.i18n import t


class LoginWindow:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(t("app_title_login"))
        self.root.geometry("500x320")
        self.root.resizable(False, False)
        self.root.configure(bg=Colors.BG_MAIN)

        self.config = load_config()
        self.auth_service = AuthService()

        self.show_password_var = tk.BooleanVar(value=False)
        self.remember_var = tk.BooleanVar(
            value=self.config.get("remember_me")
        )

        self._center_window(370, 370)
        self._build_ui()

    def _center_window(self, w, h):
        ws = self.root.winfo_screenwidth()
        hs = self.root.winfo_screenheight()
        x = int((ws / 2) - (w / 2))
        y = int((hs / 2) - (h / 2))
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def _build_ui(self):
        container = tk.Frame(self.root, bg=Colors.BG_CARD)
        container.pack(fill="both", expand=False)

        card = tk.Frame(
            container,
            bg=Colors.BG_CARD,
            padx=30,
            pady=25,
        )
        card.pack()

        title_label = tk.Label(
            card,
            text=t("app_name"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 18, "bold"),
        )
        title_label.pack(pady=(0, 5))

        subtitle_label = tk.Label(
            card,
            text=t("login_subtitle"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_SECONDARY,
            font=("Segoe UI", 9),
        )
        subtitle_label.pack(pady=(0, 15))

        # Username
        username_label = tk.Label(
            card,
            text=t("username"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_LABEL,
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        )
        username_label.pack(fill="x")

        self.username_entry = tk.Entry(
            card,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            insertbackground=Colors.TEXT_PRIMARY,
            relief="flat",
            font=("Segoe UI", 10),
        )
        self.username_entry.pack(fill="x", pady=(2, 10), ipady=4)

        if self.config.get("remember_me"):
            self.username_entry.insert(0, self.config.get("username", ""))

        # Password
        password_label = tk.Label(
            card,
            text=t("password"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_LABEL,
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        )
        password_label.pack(fill="x")

        self.password_entry = tk.Entry(
            card,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            insertbackground=Colors.TEXT_PRIMARY,
            relief="flat",
            font=("Segoe UI", 10),
            show="*",
        )
        self.password_entry.pack(fill="x", pady=(2, 4), ipady=4)

        show_pw_check = tk.Checkbutton(
            card,
            text=t("show_password"),
            variable=self.show_password_var,
            command=self.toggle_password_visibility,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_LABEL,
            activebackground=Colors.BG_CARD,
            activeforeground=Colors.TEXT_PRIMARY,
            selectcolor=Colors.BG_CARD,
            font=("Segoe UI", 9),
        )
        show_pw_check.pack(anchor="w", pady=(0, 4))

        remember_check = tk.Checkbutton(
            card,
            text=t("remember_me"),
            variable=self.remember_var,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_LABEL,
            activebackground=Colors.BG_CARD,
            activeforeground=Colors.TEXT_PRIMARY,
            selectcolor=Colors.BG_CARD,
            font=("Segoe UI", 9),
        )
        remember_check.pack(anchor="w", pady=(0, 10))

        button_row = tk.Frame(card, bg=Colors.BG_CARD)
        button_row.pack(fill="x")

        login_button = tk.Button(
            button_row,
            text=t("login"),
            command=self.on_login_click,
            bg=Colors.BTN_SECONDARY,
            fg=Colors.TEXT_PRIMARY,
            activebackground=Colors.BTN_SECONDARY_ACTIVE,
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 10),
            padx=15,
            pady=12,
            cursor="gumby",
            # highlightthickness=0,
            bd=0,
        )
        login_button.pack(side="left", expand=True, fill="x", padx=(0, 5))

        register_button = tk.Button(
            button_row,
            text=t("register"),
            command=self.on_register_click,
            bg=Colors.BTN_SECONDARY,
            fg=Colors.TEXT_PRIMARY,
            activebackground=Colors.BTN_SECONDARY_ACTIVE,
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 10),
            padx=15,
            pady=12,
            cursor="gumby",
            # highlightthickness=0,
            bd=0,
        )
        register_button.pack(side="left", expand=True, fill="x", padx=(5, 0))

    def toggle_password_visibility(self):
        self.password_entry.config(show="" if self.show_password_var.get() else "*")

    def on_login_click(self):
        from ui.main_window import MainWindow

        username = self.username_entry.get()
        password = self.password_entry.get()
        remember_me = self.remember_var.get()

        success, user, msg = self.auth_service.login(username, password, remember_me)
        if not success:
            messagebox.showerror(t("login_error_title"), msg)
            return

        self.root.withdraw()
        MainWindow(self.root, user)

    def on_register_click(self):
        from ui.register_window import RegisterWindow
        RegisterWindow(self.root, self.auth_service)
