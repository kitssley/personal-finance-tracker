from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from pathlib import Path

app = Flask(__name__)

DATABASE = Path("database/finance.db")

# Translations
TRANSLATIONS = {
    "English": {
        "dashboard": "Dashboard",
        "transactions": "Transactions",
        "statistics": "Statistics",
        "settings": "Settings",
        "welcome": "Welcome back! Here's your financial overview.",
        "total_balance": "Total Balance",
        "total_income": "Total Income",
        "total_expenses": "Total Expenses",
        "this_month": "This month",
        "add_new_transaction": "Add New Transaction",
        "transaction_title": "Transaction title",
        "amount": "Amount",
        "select_category": "Select category",
        "income": "Income",
        "expense": "Expense",
        "add_transaction": "Add Transaction",
        "recent_transactions": "Recent Transactions",
        "search_transactions": "Search transactions...",
        "search": "Search",
        "all_types": "All Types",
        "all_categories": "All Categories",
        "apply_filters": "Apply Filters",
        "reset": "Reset",
        "no_transactions_yet": "No transactions yet.",
        "no_transactions_found": "No transactions found.",
        "manage_transactions": "Manage and review all your financial transactions.",
        "all_transactions": "All Transactions",
        "edit": "Edit",
        "delete": "Delete",
        "confirm_delete": "Are you sure you want to delete this transaction?",
        "stats_overview": "Here is an overview of your financial activity.",
        "net_savings": "Net Savings",
        "expenses_by_category": "Expenses by Category",
        "no_expense_data": "No expense data available yet.",
        "monthly_overview": "Monthly Overview",
        "no_monthly_data": "No monthly data available yet.",
        "edit_transaction": "Edit Transaction",
        "update_details": "Update your transaction details.",
        "transaction_details": "Transaction Details",
        "save_changes": "Save Changes",
        "back_dashboard": "Back to Dashboard",
        "currency": "Currency",
        "choose_currency": "Choose your preferred currency.",
        "theme": "Theme",
        "choose_theme": "Choose the appearance of your application.",
        "light_mode": "Light Mode",
        "dark_mode": "Dark Mode",
        "language": "Language",
        "choose_language": "Choose your preferred language.",
        "save_settings": "Save Settings",
        "reset_settings": "Reset Settings",
        "confirm_reset": "Are you sure you want to reset all settings?",
        "preferences": "Preferences",
        "settings_description": "Customize your Finance Tracker experience.",
        "food": "Food",
        "transport": "Transport",
        "shopping": "Shopping",
        "salary": "Salary",
        "other": "Other",
    },

    "Deutsch": {
        "dashboard": "Übersicht",
        "transactions": "Transaktionen",
        "statistics": "Statistiken",
        "settings": "Einstellungen",
        "welcome": "Willkommen zurück! Hier ist deine Finanzübersicht.",
        "total_balance": "Kontostand",
        "total_income": "Gesamte Einnahmen",
        "total_expenses": "Gesamte Ausgaben",
        "this_month": "Diesen Monat",
        "add_new_transaction": "Neue Transaktion hinzufügen",
        "transaction_title": "Bezeichnung der Transaktion",
        "amount": "Betrag",
        "select_category": "Kategorie auswählen",
        "income": "Einnahme",
        "expense": "Ausgabe",
        "add_transaction": "Transaktion hinzufügen",
        "recent_transactions": "Letzte Transaktionen",
        "search_transactions": "Transaktionen suchen...",
        "search": "Suchen",
        "all_types": "Alle Typen",
        "all_categories": "Alle Kategorien",
        "apply_filters": "Filter anwenden",
        "reset": "Zurücksetzen",
        "no_transactions_yet": "Noch keine Transaktionen vorhanden.",
        "no_transactions_found": "Keine Transaktionen gefunden.",
        "manage_transactions": "Verwalte und überprüfe alle deine Finanztransaktionen.",
        "all_transactions": "Alle Transaktionen",
        "edit": "Bearbeiten",
        "delete": "Löschen",
        "confirm_delete": "Möchtest du diese Transaktion wirklich löschen?",
        "stats_overview": "Hier ist eine Übersicht deiner Finanzaktivitäten.",
        "net_savings": "Nettoersparnis",
        "expenses_by_category": "Ausgaben nach Kategorie",
        "no_expense_data": "Noch keine Ausgabendaten verfügbar.",
        "monthly_overview": "Monatsübersicht",
        "no_monthly_data": "Noch keine monatlichen Daten verfügbar.",
        "edit_transaction": "Transaktion bearbeiten",
        "update_details": "Aktualisiere deine Transaktionsdaten.",
        "transaction_details": "Transaktionsdetails",
        "save_changes": "Änderungen speichern",
        "back_dashboard": "Zurück zur Übersicht",
        "currency": "Währung",
        "choose_currency": "Wähle deine bevorzugte Währung.",
        "theme": "Design",
        "choose_theme": "Wähle das Erscheinungsbild deiner Anwendung.",
        "light_mode": "Helles Design",
        "dark_mode": "Dunkles Design",
        "language": "Sprache",
        "choose_language": "Wähle deine bevorzugte Sprache.",
        "save_settings": "Einstellungen speichern",
        "reset_settings": "Einstellungen zurücksetzen",
        "confirm_reset": "Möchtest du wirklich alle Einstellungen zurücksetzen?",
        "preferences": "Präferenzen",
        "settings_description": "Passe dein Finance-Tracker-Erlebnis an.",
        "food": "Essen",
        "transport": "Transport",
        "shopping": "Einkaufen",
        "salary": "Gehalt",
        "other": "Sonstiges",
    },

    "Українська": {
        "dashboard": "Головна",
        "transactions": "Транзакції",
        "statistics": "Статистика",
        "settings": "Налаштування",
        "welcome": "З поверненням! Ось огляд твоїх фінансів.",
        "total_balance": "Загальний баланс",
        "total_income": "Загальний дохід",
        "total_expenses": "Загальні витрати",
        "this_month": "Цього місяця",
        "add_new_transaction": "Додати нову транзакцію",
        "transaction_title": "Назва транзакції",
        "amount": "Сума",
        "select_category": "Обрати категорію",
        "income": "Дохід",
        "expense": "Витрата",
        "add_transaction": "Додати транзакцію",
        "recent_transactions": "Останні транзакції",
        "search_transactions": "Пошук транзакцій...",
        "search": "Пошук",
        "all_types": "Усі типи",
        "all_categories": "Усі категорії",
        "apply_filters": "Застосувати фільтри",
        "reset": "Скинути",
        "no_transactions_yet": "Транзакцій поки немає.",
        "no_transactions_found": "Транзакцій не знайдено.",
        "manage_transactions": "Керуй усіма своїми фінансовими транзакціями та переглядай їх.",
        "all_transactions": "Усі транзакції",
        "edit": "Редагувати",
        "delete": "Видалити",
        "confirm_delete": "Ти впевнена, що хочеш видалити цю транзакцію?",
        "stats_overview": "Огляд твоєї фінансової активності.",
        "net_savings": "Чисті заощадження",
        "expenses_by_category": "Витрати за категоріями",
        "no_expense_data": "Даних про витрати поки немає.",
        "monthly_overview": "Огляд за місяцями",
        "no_monthly_data": "Даних за місяцями поки немає.",
        "edit_transaction": "Редагувати транзакцію",
        "update_details": "Онови дані своєї транзакції.",
        "transaction_details": "Деталі транзакції",
        "save_changes": "Зберегти зміни",
        "back_dashboard": "Повернутися на головну",
        "currency": "Валюта",
        "choose_currency": "Обери бажану валюту.",
        "theme": "Тема",
        "choose_theme": "Обери вигляд свого застосунку.",
        "light_mode": "Світла тема",
        "dark_mode": "Темна тема",
        "language": "Мова",
        "choose_language": "Обери бажану мову.",
        "save_settings": "Зберегти налаштування",
        "reset_settings": "Скинути налаштування",
        "confirm_reset": "Ти впевнена, що хочеш скинути всі налаштування?",
        "preferences": "Налаштування",
        "settings_description": "Налаштуй свій Finance Tracker.",
        "food": "Їжа",
        "transport": "Транспорт",
        "shopping": "Покупки",
        "salary": "Зарплата",
        "other": "Інше",
    }
}

# Currency symbols
CURRENCY_SYMBOLS = {
    "EUR": "€",
    "USD": "$",
    "UAH": "₴"
}


# Connect to database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Make settings available on every page
@app.context_processor
def inject_user_settings():
    conn = get_db_connection()

    user_settings = conn.execute("""
        SELECT currency, theme, language
        FROM settings
        WHERE id = 1
    """).fetchone()

    conn.close()

    language = user_settings["language"]

    return {
        "user_settings": user_settings,
        "currency_symbol": CURRENCY_SYMBOLS.get(
            user_settings["currency"], "€"
        ),
        "t": TRANSLATIONS.get(
            language, TRANSLATIONS["English"]
        )
    }

    return dict(user_settings=user_settings)


# Create database and table
def init_db():
    DATABASE.parent.mkdir(exist_ok=True)

    conn = get_db_connection()

    conn.execute("""
          CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            transaction_type TEXT NOT NULL DEFAULT 'expense',
            transaction_date TEXT NOT NULL
        )
    """)

    # Create settings table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY,
            currency TEXT NOT NULL DEFAULT 'EUR',
            theme TEXT NOT NULL DEFAULT 'light',
            language TEXT NOT NULL DEFAULT 'English'
        )
    """)

    # Create default settings
    conn.execute ("""
        INSERT OR IGNORE INTO settings (id)
        VALUES (1)
    """)

    columns = [
        row["name"]
        for row in conn.execute(
            "PRAGMA table_info(transactions)"
        ).fetchall()
    ]

    if "transaction_type" not in columns:
        conn.execute("""
            ALTER TABLE transactions
            ADD COLUMN transaction_type TEXT NOT NULL DEFAULT 'expense'
        """)

    conn.commit()
    conn.close()


# Dashboard
@app.route("/")
def index():
    search_term = request.args.get("search", "").strip()
    selected_type = request.args.get("type", "")
    selected_category = request.args.get("category", "")

    conn = get_db_connection()

    all_transactions = conn.execute("""
        SELECT
            id,
            title,
            amount,
            category,
            transaction_type,
            transaction_date AS display_date
        FROM transactions
        ORDER BY id DESC
    """).fetchall()

    query = """
        SELECT
            id,
            title,
            amount,
            category,
            transaction_type,
            transaction_date AS display_date
        FROM transactions
        WHERE title LIKE ?
    """

    parameters = [f"%{search_term}%"]

    if selected_type:
        query += " AND transaction_type = ?"
        parameters.append(selected_type)

    if selected_category:
        query += " AND category = ?"
        parameters.append(selected_category)

    query += " ORDER BY id DESC"

    transactions = conn.execute(query, parameters).fetchall()

    total_income = sum(
        row["amount"]
        for row in all_transactions
        if row["transaction_type"] == "income"
    )

    total_expenses = sum(
        row["amount"]
        for row in all_transactions
        if row["transaction_type"] == "expense"
    )

    total_balance = total_income - total_expenses

    conn.close()

    return render_template(
        "index.html",
        transactions=transactions,
        total_income=total_income,
        total_expenses=total_expenses,
        total_balance=total_balance,
        search_term=search_term,
        selected_type=selected_type,
        selected_category=selected_category
    )


# Transactions
@app.route("/transactions")
def transactions_page():
    search_term = request.args.get("search", "").strip()
    selected_type = request.args.get("type", "")
    selected_category = request.args.get("category", "")

    conn = get_db_connection()

    query = """
        SELECT
            id,
            title,
            amount,
            category,
            transaction_type,
            transaction_date AS display_date
        FROM transactions
        WHERE title LIKE ?
    """

    parameters = [f"%{search_term}%"]

    if selected_type:
        query += " AND transaction_type = ?"
        parameters.append(selected_type)

    if selected_category:
        query += " AND category = ?"
        parameters.append(selected_category)

    query += " ORDER BY transaction_date DESC, id DESC"

    transactions = conn.execute(query, parameters).fetchall()

    conn.close()

    return render_template(
        "transactions.html",
        transactions=transactions,
        search_term=search_term,
        selected_type=selected_type,
        selected_category=selected_category
    )

# Add transaction
@app.route("/add", methods=["POST"])
def add_transaction():

    title = request.form["title"]
    amount = float(request.form["amount"])
    category = request.form["category"]
    transaction_type = request.form["transaction_type"]
    date = request.form["date"]

    conn = get_db_connection()

    columns = [
        row["name"]
        for row in conn.execute(
            "PRAGMA table_info(transactions)"
        ).fetchall()
    ]

    # Prepare the database query
    insert_columns = [
        "title",
        "amount",
        "category",
        "transaction_type"
    ]

    values = [
        title,
        amount,
        category,
        transaction_type
    ]

    # Support the existing date columns
    if "transaction_date" in columns:
        insert_columns.append("transaction_date")
        values.append(date)

    if "date" in columns:
        insert_columns.append("date")
        values.append(date)

    placeholders = ", ".join(["?"] * len(values))
    column_names = ", ".join(insert_columns)

    query = f"""
        INSERT INTO transactions ({column_names})
        VALUES ({placeholders})
    """

    conn.execute(query, values)

    conn.commit()
    conn.close()

    return redirect(url_for("index"))

# Delete transaction
@app.route("/delete/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):

    conn = get_db_connection()
    conn.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))

    conn.commit()
    conn.close()

    return redirect(url_for("index"))
# Edit transaction
@app.route("/edit/<int:transaction_id>", methods=["GET", "POST"])
def edit_transaction(transaction_id):
    conn = get_db_connection()

    if request.method == "POST":
        title = request.form["title"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        transaction_type = request.form["transaction_type"]
        date = request.form["date"]

        columns = [
            row["name"]
            for row in conn.execute(
                "PRAGMA table_info(transactions)"
            ).fetchall()
        ]

        update_columns = [
            "title = ?",
            "amount = ?",
            "category = ?",
            "transaction_type = ?"
        ]

        values = [
            title,
            amount,
            category,
            transaction_type
        ]

        if "transaction_date" in columns:
            update_columns.append("transaction_date = ?")
            values.append(date)

        if "date" in columns:
            update_columns.append("date = ?")
            values.append(date)

        values.append(transaction_id)
        query = f"""
            UPDATE transactions
            SET {", ".join(update_columns)}
            WHERE id = ?
        """
        conn.execute(query, values)

        conn.commit()
        conn.close()

        return redirect(url_for("index"))

    transaction = conn.execute("""
    SELECT
        id,
        title,
        amount,
        category,
        transaction_type,
        transaction_date AS display_date
    FROM transactions
    WHERE id = ?
""", (transaction_id,)).fetchone()

    conn.close()

    if transaction is None:
        return "Transaction not found", 404

    return render_template("edit.html", transaction=transaction)

    # Statistics
@app.route("/statistics")
def statistics():

    conn = get_db_connection()

    # Get total income
    total_income = conn.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE transaction_type = 'income'
    """).fetchone()[0]

    # Get total expenses
    total_expenses = conn.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE transaction_type = 'expense'
    """).fetchone()[0]

    # Get expenses by category
    category_data = [
        dict(row) for row in conn.execute( """
        SELECT category, SUM(amount) AS total
        FROM transactions
        WHERE transaction_type = 'expense'
        GROUP BY category
    """).fetchall()
    ]

    # Get monthly income and expenses
    monthly_data = [
        dict(row) for row in conn.execute("""
        SELECT
            strftime('%Y-%m', transaction_date) AS month,
            SUM(CASE WHEN transaction_type = 'income'
                THEN amount ELSE 0 END) AS income,
            SUM(CASE WHEN transaction_type = 'expense'
                THEN amount ELSE 0 END) AS expenses
        FROM transactions
        GROUP BY month
        ORDER BY month
    """).fetchall()
    ]

    conn.close()

    return render_template(
        "statistics.html",
        total_income=total_income,
        total_expenses=total_expenses,
        category_data=category_data,
        monthly_data=monthly_data
    )
# Settings
@app.route("/settings", methods=["GET", "POST"])
def settings():

    conn = get_db_connection()

    if request.method == "POST":

        currency = request.form.get("currency", "EUR")
        theme = request.form.get("theme", "light")
        language = request.form.get("language", "English")

        allowed_currencies = ["EUR", "USD", "UAH"]
        allowed_themes = ["light", "dark"]
        allowed_languages = ["English", "Deutsch", "Українська"]

        if currency not in allowed_currencies:
            currency = "EUR"

        if theme not in allowed_themes:
            theme = "light"

        if language not in allowed_languages:
            language = "English"

        conn.execute("""
            UPDATE settings
            SET currency = ?, theme = ?, language = ?
            WHERE id = 1
        """, (currency, theme, language))

        conn.commit()

    user_settings = conn.execute("""
        SELECT currency, theme, language
        FROM settings
        WHERE id = 1
    """).fetchone()

    conn.close()

    return render_template(
        "settings.html",
        user_settings=user_settings
    )

# Reset Settings
@app.route("/reset-settings", methods=["POST"])
def reset_settings():

    conn = get_db_connection()

    conn.execute("""
        UPDATE settings
        SET currency = 'EUR',
            theme = 'light',
            language = 'English'
        WHERE id = 1
    """)

    conn.commit()
    conn.close()

    return redirect(url_for("settings"))

# Run application
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
