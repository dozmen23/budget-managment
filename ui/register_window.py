# ui/register_window.py

import tkinter as tk
from tkinter import messagebox
from services.auth_service import AuthService
from utils.colors import Colors
from utils.i18n import t


class RegisterWindow:
    def __init__(self, parent: tk.Tk, auth_service: AuthService):
        self.parent = parent
        self.auth_service = auth_service

        self.window = tk.Toplevel(parent)
        self.window.title(t("app_title_register"))
        self.window.geometry("520x420")
        self.window.configure(bg=Colors.BG_CARD)
        self.window.grab_set()
        self.window.resizable(False, False)

        self.show_password_var = tk.BooleanVar(value=False)
        self.show_confirm_var = tk.BooleanVar(value=False)

        self._center_window(380, 500)
        self._build_ui()

    def _center_window(self, w, h):
        ws = self.window.winfo_screenwidth()
        hs = self.window.winfo_screenheight()
        x = int((ws / 2) - (w / 2))
        y = int((hs / 2) - (h / 2))
        self.window.geometry(f"{w}x{h}+{x}+{y}")

    def _build_ui(self):
        container = tk.Frame(self.window, bg=Colors.BG_CARD)
        container.pack(expand=True)

        card = tk.Frame(
            container,
            bg=Colors.BG_CARD,
            padx=30,
            pady=25,
            # highlightthickness=0,
        )
        card.pack()

        title_label = tk.Label(
            card,
            text=t("register_title"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            font=("Segoe UI", 16, "bold"),
        )
        title_label.pack(pady=(0, 5))

        subtitle_label = tk.Label(
            card,
            text=t("register_subtitle"),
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
        show_pw_check.pack(anchor="w", pady=(0, 6))

        # Password rules
        self.rules_frame = tk.Frame(card, bg=Colors.BG_CARD)
        self.rules_frame.pack(fill="x", pady=(0, 10))

        self.rule_len_label = tk.Label(
            self.rules_frame,
            text=t("rule_len_fail"),
            bg=Colors.BG_CARD,
            fg="#f87171",
            font=("Segoe UI", 9),
            anchor="w",
        )
        self.rule_len_label.pack(fill="x")

        self.rule_letter_label = tk.Label(
            self.rules_frame,
            text=t("rule_letter_fail"),
            bg=Colors.BG_CARD,
            fg="#f87171",
            font=("Segoe UI", 9),
            anchor="w",
        )
        self.rule_letter_label.pack(fill="x")

        self.rule_digit_label = tk.Label(
            self.rules_frame,
            text=t("rule_digit_fail"),
            bg=Colors.BG_CARD,
            fg="#f87171",
            font=("Segoe UI", 9),
            anchor="w",
        )
        self.rule_digit_label.pack(fill="x")

        self.password_entry.bind("<KeyRelease>", self.on_password_change)

        # Confirm password
        confirm_label = tk.Label(
            card,
            text=t("password_confirm"),
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_LABEL,
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        )
        confirm_label.pack(fill="x")

        self.confirm_entry = tk.Entry(
            card,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_PRIMARY,
            insertbackground=Colors.TEXT_PRIMARY,
            relief="flat",
            font=("Segoe UI", 10),
            show="*",
        )
        self.confirm_entry.pack(fill="x", pady=(2, 4), ipady=4)

        show_confirm_check = tk.Checkbutton(
            card,
            text=t("show_confirm_password"),
            variable=self.show_confirm_var,
            command=self.toggle_confirm_visibility,
            bg=Colors.BG_CARD,
            fg=Colors.TEXT_LABEL,
            activebackground=Colors.BG_CARD,
            activeforeground=Colors.TEXT_PRIMARY,
            selectcolor=Colors.BG_CARD,
            font=("Segoe UI", 9),
        )
        show_confirm_check.pack(anchor="w", pady=(0, 12))

        button_row = tk.Frame(card, bg=Colors.BG_CARD)
        button_row.pack(fill="x")

        register_button = tk.Button(
            button_row,
            text=t("create_account"),
            command=self.on_register_click,
            bg=Colors.BTN_SECONDARY,
            fg=Colors.TEXT_PRIMARY,
            activebackground=Colors.BTN_SECONDARY_ACTIVE,
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 10),
            padx=15,
            pady=5,
            cursor="hand2",
            # highlightthickness=0,
            bd=0,
        )
        register_button.pack(side="left", expand=True, fill="x", padx=(0, 5))

        cancel_button = tk.Button(
            button_row,
            text=t("cancel"),
            command=self.window.destroy,
            bg=Colors.BTN_SECONDARY,
            fg=Colors.TEXT_PRIMARY,
            activebackground=Colors.BTN_SECONDARY_ACTIVE,
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 10),
            padx=15,
            pady=5,
            cursor="hand2",
            # highlightthickness=0,
            bd=0,
        )
        cancel_button.pack(side="left", expand=True, fill="x", padx=(5, 0))

    def toggle_password_visibility(self):
        self.password_entry.config(show="" if self.show_password_var.get() else "*")

    def toggle_confirm_visibility(self):
        self.confirm_entry.config(show="" if self.show_confirm_var.get() else "*")

    def on_password_change(self, event=None):
        pw = self.password_entry.get()

        if len(pw) >= 8:
            self.rule_len_label.config(text=t("rule_len_ok"), fg="#4ade80")
        else:
            self.rule_len_label.config(text=t("rule_len_fail"), fg="#f87171")

        if any(ch.isalpha() for ch in pw):
            self.rule_letter_label.config(text=t("rule_letter_ok"), fg="#4ade80")
        else:
            self.rule_letter_label.config(text=t("rule_letter_fail"), fg="#f87171")

        if any(ch.isdigit() for ch in pw):
            self.rule_digit_label.config(text=t("rule_digit_ok"), fg="#4ade80")
        else:
            self.rule_digit_label.config(text=t("rule_digit_fail"), fg="#f87171")

    def on_register_click(self):
        from ui.main_window import MainWindow

        username = self.username_entry.get()
        password = self.password_entry.get()
        confirm = self.confirm_entry.get()

        success, msg = self.auth_service.register(username, password, confirm)
        if not success:
            messagebox.showerror(t("register_error_title"), msg)
            return

        messagebox.showinfo(t("success"), msg)

        success_login, user, _ = self.auth_service.login(username, password, remember_me=False)
        if not success_login:
            self.window.destroy()
            return

        self.parent.withdraw()
        self.window.destroy()
        MainWindow(self.parent, user)
