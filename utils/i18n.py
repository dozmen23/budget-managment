# utils/i18n.py
# --------------------------------------------------
# Uygulama içi çok dillilik (i18n) yönetimi
# --------------------------------------------------

LANG = "tr"

translations = {
    "tr": {
        # Genel
        "app_name": "BudgetMaster",
        "welcome": "Hoş geldin",
        "save": "Kaydet",
        "cancel": "İptal",
        "confirm": "Onayla",
        "title": "Başlık",

        # Auth
        "login": "Giriş Yap",
        "register": "Kayıt Ol",
        "username": "Kullanıcı Adı",
        "password": "Şifre",
        "logout": "Çıkış Yap",
        "logout_confirm": "Çıkış yapmak istediğinize emin misiniz?",

        # Navigation / Pages
        "dashboard": "Genel Bakış",
        "dashboard_2": "Finansal Özet",
        "add_income": "Gelir Ekle",
        "add_expense": "Gider Ekle",
        "subscriptions": "Abonelikler",
        "subscriptions_2": "Aboneliklerini Yönet",
        "transactions": "İşlemler",
        "transactions_2": "Son İşlemlerin",
        "statistics": "İstatistikler",
        "settings": "Ayarlar",
        "settings_2": "Ayarlarını Kişiselleştir",

        # Dashboard (Kartlar)
        "total_income": "Toplam Gelir",
        "total_expense": "Toplam Gider",
        "balance": "Bakiye",
        "recent_transactions": "Son İşlemler",
        "refresh": "Yenile",
        "no_transactions": "Henüz işlem yok.",
        "this_month": "Bu Ay",
        "this_month_income": "Bu Ay Gelir",
        "this_month_expense": "Bu Ay Gider",



        # Settings
        "language": "Dil",
        "currency": "Para Birimi",
        "theme": "Tema",

        # Feedback
        "settings_saved": "Ayarlar kaydedildi",
        "success": "Başarılı",
        "error": "Hata",

        # Income / Expense Ortak
        "amount": "Tutar",
        "one_time": "Tek Seferlik",
        "recurring": "Düzenli",
        "date_format": "Tarih (YYYY-AA-GG)",
        "start_date_info": "Başlangıç Tarihi",
        "period": "Periyot",
        "description": "Açıklama",
        "weekly": "Haftalık",
        "monthly": "Aylık",
        "yearly": "Yıllık",

        # Income
        "income_type": "Gelir Tipi",
        "income_add_error": "Gelir Ekleme Hatası",
        "msg_income_added": "Gelir başarıyla eklendi.",
        "msg_income_deleted": "Gelir kaydı silindi.",

        # Expense
        "expense_type": "Gider Tipi",
        "category": "Kategori",
        "expense_add_error": "Gider Ekleme Hatası",
        "msg_expense_added": "Gider başarıyla eklendi.",
        "err_subscription_period": "Abonelik için periyot seçilmelidir.",

        # Transaction list
        "date": "Tarih",
        "type": "Tür",
        "income": "Gelir",
        "expense": "Gider",

        # Validations / Errors
        "err_amount_numeric": "Tutar sayısal olmalı.",
        "err_amount_positive": "Tutar 0'dan büyük olmalı.",
        "err_invalid_type": "Geçersiz işlem tipi.",
        "err_invalid_period": "Geçersiz periyot seçimi.",
        "err_recurring_period": "Düzenli işlem için periyot seçilmelidir.",
        "err_date_format": "Tarih formatı YYYY-AA-GG olmalı.",
        "err_db_insert": "Kayıt sırasında hata oluştu: ",
        "err_no_record": "Silinecek kayıt bulunamadı.",

        # Auth Errors / Messages
        "err_auth_fields": "Kullanıcı adı ve şifre boş olamaz.",
        "err_pass_match": "Şifre ve şifre tekrar aynı olmalı.",
        "err_pass_len": "Şifre en az 8 karakter olmalı.",
        "err_pass_alpha": "Şifre en az bir harf içermeli.",
        "err_pass_num": "Şifre en az bir rakam içermeli.",
        "err_user_exists": "Bu kullanıcı adı zaten kullanılıyor.",
        "err_user_not_found": "Böyle bir kullanıcı bulunamadı.",
        "err_wrong_pass": "Şifre hatalı.",
        "err_unexpected": "Beklenmeyen hata: ",
        "msg_reg_success": "Kayıt başarılı. Artık giriş yapabilirsiniz.",
        "msg_login_success": "Giriş başarılı.",
        "msg_logout_success": "Çıkış yapıldı.",

        # Subscriptions page (mevcut metinler)
        "active_subs_count": "Aktif Abonelik Sayısı",
        "monthly_total": "Aylık Toplam Yük",
        "no_subs_found": "Henüz kayıtlı bir abonelik bulunmuyor.",
        "add_first_sub": "İlk Aboneliğini Ekle",
        # Statistics
        "statistics_title": "İstatistikler",
        "expense_by_category": "Kategori Bazlı Gider",
        "monthly_income_expense": "Aylık Gelir / Gider",
        "no_data": "Gösterilecek veri yok.",
        "net": "Net",
        
        # Login
        "app_title_login": "BudgetMaster - Giriş",
        "app_name": "BudgetMaster",
        "login_subtitle": "Bütçeni kolayca yönet, aboneliklerini takip et",
        "username": "Kullanıcı Adı",
        "password": "Şifre",
        "show_password": "Şifreyi göster",
        "remember_me": "Beni hatırla",
        "login": "Giriş Yap",
        "register": "Kayıt Ol",
        "login_error_title": "Giriş Hatası",
        
        #register
        "app_title_register": "BudgetMaster - Kayıt Ol",
        "register_title": "Yeni Hesap Oluştur",
        "register_subtitle": "Bütçeni takip etmek için hemen bir hesap yarat",
        "username": "Kullanıcı Adı",
        "password": "Şifre",
        "password_confirm": "Şifre (Tekrar)",
        "show_password": "Şifreyi göster",
        "show_confirm_password": "Tekrarı göster",
        "create_account": "Hesap Oluştur",
        "cancel": "İptal",
        "success": "Başarılı",
        "register_error_title": "Kayıt Hatası",

        "rule_len_fail": "✗ En az 8 karakter",
        "rule_len_ok": "✓ En az 8 karakter",
        "rule_letter_fail": "✗ En az 1 harf (A–Z)",
        "rule_letter_ok": "✓ En az 1 harf (A–Z)",
        "rule_digit_fail": "✗ En az 1 rakam (0–9)",
        "rule_digit_ok": "✓ En az 1 rakam (0–9)"
    },

    "en": {
        # General
        "app_name": "BudgetMaster",
        "welcome": "Welcome",
        "save": "Save",
        "cancel": "Cancel",
        "confirm": "Confirm",
        "title": "Title",

        # Auth
        "login": "Login",
        "register": "Register",
        "username": "Username",
        "password": "Password",
        "logout": "Logout",
        "logout_confirm": "Are you sure you want to logout?",

        # Navigation / Pages
        "dashboard": "Dashboard",
        "dashboard_2": "Financial Summary",
        "add_income": "Add Income",
        "add_expense": "Add Expense",
        "subscriptions": "Subscriptions",
        "subscriptions_2": "Manage your subscriptions",
        "transactions": "Transactions",
        "transactions_2": "Last Transactions",
        "statistics": "Statistics",
        "settings": "Settings",
        "settings_2": "Customize your Experience",

        # Dashboard (Cards)
        "total_income": "Total Income",
        "total_expense": "Total Expense",
        "balance": "Balance",
        "recent_transactions": "Recent Transactions",
        "refresh": "Refresh",
        "no_transactions": "No transactions yet.",
        "this_month": "This Month",
        "this_month_income": "This Month Income",
        "this_month_expense": "This Month Expense",

        


        # Settings
        "language": "Language",
        "currency": "Currency",
        "theme": "Theme",

        # Feedback
        "settings_saved": "Settings saved",
        "success": "Success",
        "error": "Error",

        # Income / Expense Common
        "amount": "Amount",
        "one_time": "One-time",
        "recurring": "Recurring",
        "date_format": "Date (YYYY-MM-DD)",
        "start_date_info": "Start Date",
        "period": "Period",
        "description": "Description",
        "weekly": "Weekly",
        "monthly": "Monthly",
        "yearly": "Yearly",

        # Income
        "income_type": "Income Type",
        "income_add_error": "Income Add Error",
        "msg_income_added": "Income added successfully.",
        "msg_income_deleted": "Income record deleted.",

        # Expense
        "expense_type": "Expense Type",
        "category": "Category",
        "expense_add_error": "Expense Add Error",
        "msg_expense_added": "Expense added successfully.",
        "err_subscription_period": "A period must be selected for subscriptions.",

        # Transaction list
        "date": "Date",
        "type": "Type",
        "income": "Income",
        "expense": "Expense",

        # Validations / Errors
        "err_amount_numeric": "Amount must be numeric.",
        "err_amount_positive": "Amount must be greater than 0.",
        "err_invalid_type": "Invalid transaction type.",
        "err_invalid_period": "Invalid period selection.",
        "err_recurring_period": "A period must be selected for recurring transactions.",
        "err_date_format": "Date format must be YYYY-MM-DD.",
        "err_db_insert": "Error during recording: ",
        "err_no_record": "Record to delete not found.",

        # Auth Errors / Messages
        "err_auth_fields": "Username and password cannot be empty.",
        "err_pass_match": "Password and confirmation must match.",
        "err_pass_len": "Password must be at least 8 characters long.",
        "err_pass_alpha": "Password must contain at least one letter.",
        "err_pass_num": "Password must contain at least one digit.",
        "err_user_exists": "This username is already taken.",
        "err_user_not_found": "User not found.",
        "err_wrong_pass": "Incorrect password.",
        "err_unexpected": "Unexpected error: ",
        "msg_reg_success": "Registration successful. You can now login.",
        "msg_login_success": "Login successful.",
        "msg_logout_success": "Logged out successfully.",

        # Subscriptions page (existing)
        "active_subs_count": "Active Subscriptions",
        "monthly_total": "Monthly Total Burden",
        "no_subs_found": "No registered subscriptions found.",
        "add_first_sub": "Add Your First Subscription",
        # Statistics
        "statistics_title": "Statistics",
        "expense_by_category": "Expense By Category",
        "monthly_income_expense": "Monthly Income / Expense",
        "no_data": "No data to display.",
        "net": "Net",
        
        #login
        "app_title_login": "BudgetMaster - Login",
        "app_name": "BudgetMaster",
        "login_subtitle": "Manage your budget easily, track your subscriptions",
        "username": "Username",
        "password": "Password",
        "show_password": "Show password",
        "remember_me": "Remember me",
        "login": "Login",
        "register": "Register",
        "login_error_title": "Login Error",

        #register
        "app_title_register": "BudgetMaster - Register",
        "register_title": "Create New Account",
        "register_subtitle": "Create an account to start tracking your budget",
        "username": "Username",
        "password": "Password",
        "password_confirm": "Password (Confirm)",
        "show_password": "Show password",
        "show_confirm_password": "Show confirmation",
        "create_account": "Create Account",
        "cancel": "Cancel",
        "success": "Success",
        "register_error_title": "Registration Error",

        "rule_len_fail": "✗ At least 8 characters",
        "rule_len_ok": "✓ At least 8 characters",
        "rule_letter_fail": "✗ At least 1 letter (A–Z)",
        "rule_letter_ok": "✓ At least 1 letter (A–Z)",
        "rule_digit_fail": "✗ At least 1 digit (0–9)",
        "rule_digit_ok": "✓ At least 1 digit (0–9)"
    }
}


def set_language(lang: str):
    global LANG
    if lang in translations:
        LANG = lang


def get_language() -> str:
    return LANG


def available_languages() -> list[str]:
    return list(translations.keys())


def t(key: str) -> str:
    return translations.get(LANG, {}).get(key, key)
