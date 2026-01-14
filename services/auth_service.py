import sqlite3
import re
import uuid
import logging
from datetime import datetime, timedelta
from typing import Tuple

from database.connection import get_connection
from database.queries import INSERT_USER, GET_USER_BY_USERNAME
from utils.config_manager import save_config, load_config
from services.settings_service import SettingsService
from utils.i18n import set_language, t

logger = logging.getLogger(__name__)

# ---------------- HELPERS ----------------

def validate_password_strength(password: str) -> Tuple[bool, str]:
    if len(password) < 8:
        return False, t("err_pass_len")
    if not re.search(r"[A-Za-z]", password):
        return False, t("err_pass_alpha")
    if not re.search(r"\d", password):
        return False, t("err_pass_num")
    return True, ""


# AUTH SERVICE

class AuthService:

    # ---------------- REGISTER ----------------

    def register(self, username: str, password: str, confirm: str) -> Tuple[bool, str]:
        username = (username or "").strip()
        password = (password or "").strip()
        confirm = (confirm or "").strip()

        if not username or not password:
            return False, t("err_auth_fields")

        if password != confirm:
            return False, t("err_pass_match")

        ok, msg = validate_password_strength(password)
        if not ok:
            return False, msg

        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                INSERT_USER,
                (username, password, None, None)  # TODO: hash
            )
            conn.commit()
            return True, t("msg_reg_success")

        except sqlite3.IntegrityError:
            conn.rollback()
            return False, t("err_user_exists")

        except Exception as e:
            conn.rollback()
            logger.exception("Register failed")
            return False, f"{t('err_unexpected')}{e}"

        finally:
            conn.close()

    # ---------------- LOGIN ----------------

    def login(self, username: str, password: str, remember_me: bool):
        username = (username or "").strip()
        password = (password or "").strip()

        if not username or not password:
            return False, None, t("err_auth_fields")

        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(GET_USER_BY_USERNAME, (username,))
            row = cur.fetchone()

            if not row:
                return False, None, t("err_user_not_found")
            if row["password"] != password:
                return False, None, t("err_wrong_pass")

            session_token = None
            session_expiry = None

            current_config = load_config()

            if remember_me:
                session_token = str(uuid.uuid4())
                session_expiry = (datetime.now() + timedelta(days=2)).isoformat()

                cur.execute(
                    "UPDATE users SET session_token=?, session_expiry=? WHERE id=?",
                    (session_token, session_expiry, row["id"])
                )
                conn.commit()

                current_config.update({
                    "user_id": row["id"],
                    "session_token": session_token,
                    "remember_me": True
                })
            else:
                current_config.update({
                    "user_id": None,
                    "session_token": None,
                    "remember_me": False
                })

            save_config(current_config)

        finally:
            conn.close()

        settings_service = SettingsService()
        settings = settings_service.get_or_create(row["id"])
        set_language(settings.language)

        return True, {
            "id": row["id"],
            "username": row["username"],
            "session_token": session_token,
            "session_expiry": session_expiry,
            "settings": settings.to_dict()
        }, t("msg_login_success")

    # ---------------- AUTO LOGIN ----------------

    def verify_session(self, user_id: int, token: str):
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM users WHERE id=? AND session_token=?",
                (user_id, token)
            )
            row = cur.fetchone()

            if not row:
                return None

            expiry = row["session_expiry"]
            if not expiry or datetime.fromisoformat(expiry) < datetime.now():
                return None

        finally:
            conn.close()

        settings_service = SettingsService()
        settings = settings_service.get_or_create(user_id)
        set_language(settings.language)

        return {
            "id": row["id"],
            "username": row["username"],
            "settings": settings.to_dict()
        }

    # ---------------- LOGOUT ----------------

    def logout(self, user_id: int):
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "UPDATE users SET session_token=NULL, session_expiry=NULL WHERE id=?",
                (user_id,)
            )
            conn.commit()
        finally:
            conn.close()

        current_config = load_config()
        current_config.update({
            "user_id": None,
            "session_token": None,
            "remember_me": False
        })
        save_config(current_config)

        return True, t("msg_logout_success")