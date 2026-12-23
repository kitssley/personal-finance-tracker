import os
import math
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "dev-only-change-this-key"
)

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database" / "finance.db"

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
        "transaction_added": "Transaction added successfully!",
        "invalid_amount": "Please enter a valid amount.",
        "positive_amount": "Amount must be greater than zero.",
        "invalid_title": "Please enter a transaction title.",
        "invalid_category": "Please select a valid category.",
        "invalid_type": "Please select a valid transaction type.",
        "invalid_date": "Please select a date.",
        "transaction_updated": "Transaction updated successfully!",
        "transaction_not_found": "Transaction not found.",
        "transaction_deleted": "Transaction deleted successfully!",
        "settings_saved": "Settings saved successfully!",
        "settings_reset": "Settings have been reset to defaults!",
        "future_date": "Future dates are not allowed.",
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
        "transaction_added": "Transaktion erfolgreich hinzugefügt!",
        "invalid_amount": "Bitte gib einen gültigen Betrag ein.",
        "positive_amount": "Der Betrag muss größer als null sein.",
        "invalid_title": "Bitte gib einen Transaktionstitel ein.",
        "invalid_category": "Bitte wähle eine gültige Kategorie.",
        "invalid_type": "Bitte wähle einen gültigen Transaktionstyp.",
        "invalid_date": "Bitte wähle ein Datum aus.",
        "transaction_updated": "Transaktion erfolgreich aktualisiert!",
        "transaction_not_found": "Transaktion nicht gefunden.",
        "transaction_deleted": "Transaktion erfolgreich gelöscht!",
        "settings_saved": "Einstellungen erfolgreich gespeichert!",
        "settings_reset": "Einstellungen wurden zurückgesetzt!",
        "future_date": "Zukünftige Daten sind nicht erlaubt.",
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
        "transaction_added": "Транзакцію успішно додано!",
        "invalid_amount": "Введи правильну суму.",
        "positive_amount": "Сума має бути більшою за нуль.",
        "invalid_title": "Введи назву транзакції.",
        "invalid_category": "Обери правильну категорію.",
        "invalid_type": "Обери правильний тип транзакції.",
        "invalid_date": "Обери дату.",
        "transaction_updated": "Транзакцію успішно оновлено!",
        "transaction_not_found": "Транзакцію не знайдено.",
        "transaction_deleted": "Транзакцію успішно видалено!",
        "settings_saved": "Налаштування успішно збережено!",
        "settings_reset": "Налаштування скинуто до початкових!",
        "future_date": "Не можна вибирати майбутні дати.",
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
        ),
        "today": datetime.now().strftime("%Y-%m-%d")
    }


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

    settings_conn = get_db_connection()
    settings = settings_conn.execute(
        "SELECT language FROM settings WHERE id = 1"
    ).fetchone()
    settings_conn.close()

    language = settings["language"] if settings else "English"
    translations = TRANSLATIONS.get(
        language, TRANSLATIONS["English"]
    )

    title = request.form.get("title", "").strip()
    amount_input = request.form.get("amount", "").strip()
    category = request.form.get("category", "")
    transaction_type = request.form.get("transaction_type", "")
    date = request.form.get("date", "")

    # Validate transaction title
    if not title:
        flash(translations["invalid_title"], "error")
        return redirect(url_for("index"))

    # Validate amount
    try:
        amount = float(amount_input)
    except ValueError:
        flash(translations["invalid_amount"], "error")
        return redirect(url_for("index"))

    if not math.isfinite(amount) or amount <= 0:
        flash(translations["positive_amount"], "error")
        return redirect(url_for("index"))

    # Validate category and transaction type
    allowed_categories = [
        "Food", "Transport", "Shopping", "Salary", "Other"
    ]
    allowed_types = ["income", "expense"]

    if category not in allowed_categories:
        flash(translations["invalid_category"], "error")
        return redirect(url_for("index"))

    if transaction_type not in allowed_types:
        flash(translations["invalid_type"], "error")
        return redirect(url_for("index"))

    # Validate date
    try:
        transaction_date = datetime.strptime(
            date, "%Y-%m-%d"
        ).date()
    except ValueError:
        flash(translations["invalid_date"], "error")
        return redirect(url_for("index"))

    # Prevent future transactions
    if transaction_date > datetime.now().date():
        flash(translations["future_date"], "error")
        return redirect(url_for("index"))

    conn = get_db_connection()

    columns = [
        row["name"]
        for row in conn.execute(
            "PRAGMA table_info(transactions)"
        ).fetchall()
    ]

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

    flash(translations["transaction_added"], "success")

    return redirect(url_for("index"))

# Delete transaction
@app.route("/delete/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):

    conn = get_db_connection()

    user_settings = conn.execute("""
        SELECT language
        FROM settings
        WHERE id = 1
    """).fetchone()

    language = user_settings["language"] if user_settings else "English"
    translations = TRANSLATIONS.get(language, TRANSLATIONS["English"])

    transaction = conn.execute("""
        SELECT id
        FROM transactions
        WHERE id = ?
    """, (transaction_id,)).fetchone()

    if transaction is None:
        conn.close()
        flash(translations["transaction_not_found"], "error")
        return redirect(url_for("index"))

    conn.execute(
        "DELETE FROM transactions WHERE id = ?",
        (transaction_id,)
    )

    conn.commit()
    conn.close()

    flash(translations["transaction_deleted"], "success")

    return redirect(url_for("index"))
# Edit transaction

@app.route("/edit/<int:transaction_id>", methods=["GET", "POST"])
def edit_transaction(transaction_id):

    conn = get_db_connection()

    user_settings = conn.execute("""
        SELECT language
        FROM settings
        WHERE id = 1
    """).fetchone()

    language = user_settings["language"] if user_settings else "English"
    translations = TRANSLATIONS.get(language, TRANSLATIONS["English"])

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        amount_input = request.form.get("amount", "").strip()
        category = request.form.get("category", "")
        transaction_type = request.form.get("transaction_type", "")
        date = request.form.get("date", "")

        if not title:
            conn.close()
            flash(translations["invalid_title"], "error")
            return redirect(url_for("edit_transaction", transaction_id=transaction_id))

        try:
            amount = float(amount_input)
        except ValueError:
            conn.close()
            flash(translations["invalid_amount"], "error")
            return redirect(url_for("edit_transaction", transaction_id=transaction_id))

        if not math.isfinite(amount) or amount <= 0:
            conn.close()
            flash(translations["positive_amount"], "error")
            return redirect(url_for("edit_transaction", transaction_id=transaction_id))

        allowed_categories = ["Food", "Transport", "Shopping", "Salary", "Other"]
        allowed_types = ["income", "expense"]

        if category not in allowed_categories:
            conn.close()
            flash(translations["invalid_category"], "error")
            return redirect(url_for("edit_transaction", transaction_id=transaction_id))

        if transaction_type not in allowed_types:
            conn.close()
            flash(translations["invalid_type"], "error")
            return redirect(url_for("edit_transaction", transaction_id=transaction_id))

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            conn.close()
            flash(translations["invalid_date"], "error")
            return redirect(url_for("edit_transaction", transaction_id=transaction_id))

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

        values = [title, amount, category, transaction_type]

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

        flash(translations["transaction_updated"], "success")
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

        translations = TRANSLATIONS.get(
            language, TRANSLATIONS["English"]
        )

        flash(translations["settings_saved"], "success")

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

    current_settings = conn.execute("""
        SELECT language
        FROM settings
        WHERE id = 1
    """).fetchone()

    language = (
        current_settings["language"]
        if current_settings else "English"
    )

    translations = TRANSLATIONS.get(
        language, TRANSLATIONS["English"]
    )

    conn.execute("""
        UPDATE settings
        SET currency = 'EUR',
            theme = 'light',
            language = 'English'
        WHERE id = 1
    """)

    conn.commit()
    conn.close()

    flash(translations["settings_reset"], "success")

    return redirect(url_for("settings"))

# Run application
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
