# queries.py
# Projede sık kullanılan SQL sorgularını merkezi bir yerde toplar.
# Servisler bu sorguları import ederek kullanır. Kod tekrarını azaltır.

# USER QUERIES
INSERT_USER = """
    INSERT INTO users (username, password, session_token, session_expiry)
    VALUES (?, ?, ?, ?);
"""

GET_USER_BY_USERNAME = """
    SELECT * FROM users WHERE username = ?;
"""

# INCOME QUERIES
INSERT_INCOME = """
    INSERT INTO incomes
    (user_id, title, amount, is_recurring, date, start_date, frequency, description)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?);
"""

GET_INCOMES_BY_USER = """
    SELECT * FROM incomes WHERE user_id = ? ORDER BY id DESC;
"""

DELETE_INCOME = """
    DELETE FROM incomes WHERE id = ? AND user_id = ?;
"""

# EXPENSE QUERIES
INSERT_EXPENSE = """
    INSERT INTO expenses
    (user_id, title, amount, is_subscription, date, start_date, frequency, category, description)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
"""

GET_EXPENSES_BY_USER = """
    SELECT * FROM expenses WHERE user_id = ? ORDER BY id DESC;
"""

DELETE_EXPENSE = """
    DELETE FROM expenses WHERE id = ? AND user_id = ?;
"""
GET_TRANSACTIONS_BY_USER = """
SELECT
    id,
    'income' AS type,
    amount,
    date AS tx_date,
    description
FROM incomes
WHERE user_id = ?

UNION ALL

SELECT
    id,
    'expense' AS type,
    amount * -1 AS amount,
    date AS tx_date,
    description
FROM expenses
WHERE user_id = ?

ORDER BY tx_date DESC;
"""
