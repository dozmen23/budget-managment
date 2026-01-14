import os
import tkinter as tk

from database.migrations import init_db
from services.auth_service import AuthService
from ui.login_window import LoginWindow
from ui.main_window import MainWindow
from utils.config_manager import load_config
from utils.logging_config import setup_logging
from utils.theme_manager import apply_global_style


def set_app_icon(win: tk.Misc) -> None:
    """
    Hem Tk() hem Toplevel() için ikon ayarlar.
    Windows'ta .ico en iyi sonuç verir.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))

    ico_path = os.path.join(base_dir, "assets", "icons", "app.ico")

    if os.path.exists(ico_path):
        try:
            win.iconbitmap(ico_path)
            return
        except Exception as e:
            print(f"[DEBUG] iconbitmap failed: {e}")
    else:
        print(f"[DEBUG] icon not found: {ico_path}")


def try_auto_login(root: tk.Tk) -> bool:
    print("[DEBUG] try_auto_login called")

    cfg = load_config()
    if not cfg or not cfg.get("remember_me"):
        return False

    user_id = cfg.get("user_id")
    token = cfg.get("session_token")
    if not user_id or not token:
        return False

    auth = AuthService()
    try:
        user = auth.verify_session(user_id, token)
    except Exception as e:
        print("[DEBUG] ERROR in verify_session:", e)
        return False

    if not user:
        return False

    root.withdraw()
    MainWindow(root, user)
    return True


def main() -> None:
    setup_logging()
    init_db()

    cfg = load_config()
    lang = cfg.get("language", "tr")
    from utils.i18n import set_language
    set_language(lang)

    root = tk.Tk()

    set_app_icon(root)
    
    apply_global_style()

    if not try_auto_login(root):
        print("[DEBUG] Auto login failed or not attempted.")
        LoginWindow(root)
    else:
        print("[DEBUG] Auto login successful.")

    root.mainloop()


if __name__ == "__main__":
    main()
