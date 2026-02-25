from flask import Flask, json, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from datetime import date

app = Flask(__name__)
app.secret_key = "xerox_secret_key"

# -----------------------
# DATABASE INIT
# -----------------------
def init_db():
    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    # USERS TABLE
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    ''')

    # HASHED ADMIN PASSWORD
    from werkzeug.security import generate_password_hash
    hashed_password = generate_password_hash("amar@123")

    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
              ("amar", hashed_password))

    # INCOME TABLE
    c.execute('''
        CREATE TABLE IF NOT EXISTS income (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            description TEXT,
            date TEXT
        )
    ''')

    # EXPENSE TABLE
    c.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            description TEXT,
            date TEXT
        )
    ''')

    # ITEMS TABLE
    c.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            quantity INTEGER,
            price REAL
        )
    ''')

    conn.commit()
    conn.close()
# 🔥 VERY IMPORTANT
init_db()

# -----------------------
# LOGIN ROUTE
# -----------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('shop.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=?", (username,))
        user = c.fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session['user'] = username
            return redirect('/')
        else:
            return "Invalid Credentials!"

    return render_template('login.html')

# -----------------------
# DASHBOARD
# -----------------------
@app.route('/')
def dashboard():
    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    today = date.today().strftime("%Y-%m-%d")

    # Today's Income
    c.execute("SELECT COALESCE(SUM(amount), 0) FROM income WHERE date=?", (today,))
    today_income = float(c.fetchone()[0])

    # Today's Expense
    c.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE date=?", (today,))
    today_expense = float(c.fetchone()[0])

    # Today's Sales List
    c.execute("SELECT description, amount FROM income WHERE date=?", (today,))
    today_sales = c.fetchall()

    # Totals
    c.execute("SELECT COALESCE(SUM(amount), 0) FROM income")
    total_income = float(c.fetchone()[0])

    c.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses")
    total_expense = float(c.fetchone()[0])

    # Stock
    c.execute("SELECT name, quantity, price FROM items")
    items = c.fetchall()

    conn.close()

    today_profit = today_income - today_expense

    return render_template(
        'dashboard.html',
        today_income=today_income,
        today_expense=today_expense,
        today_profit=today_profit,
        total_income=total_income,
        total_expense=total_expense,
        today_sales=today_sales,
        items=items,
     
        )
    import json

    total_income = float(total_income)
    total_expense = float(total_expense)

    chart_data = json.dumps({
    "income": total_income,
    "expense": total_expense
})
    return render_template(
    'dashboard.html',
    today_income=today_income,
    today_expense=today_expense,
    today_profit=today_profit,
    total_income=total_income,
    total_expense=total_expense,
    today_sales=today_sales,
    items=items,
    chart_data=chart_data
)

# -----------------------
# ADD INCOME
# -----------------------
@app.route('/add_income', methods=['GET', 'POST'])
def add_income():
    if 'user' not in session:
        return redirect('/login')

    if request.method == 'POST':
        amount = request.form['amount']
        description = request.form['description']

        conn = sqlite3.connect('shop.db')
        c = conn.cursor()
        c.execute("INSERT INTO income (amount, description, date) VALUES (?, ?, ?)",
                  (amount, description, date.today()))
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_income.html')

# -----------------------
# ADD EXPENSE
# -----------------------
@app.route('/add_expense', methods=['GET', 'POST'])
def add_expense():
    if 'user' not in session:
        return redirect('/login')

    if request.method == 'POST':
        amount = request.form['amount']
        description = request.form['description']

        conn = sqlite3.connect('shop.db')
        c = conn.cursor()
        c.execute(
    "INSERT INTO expenses (amount, description, date) VALUES (?, ?, ?)",
    (amount,
     description,
     date.today().strftime("%Y-%m-%d"))
)
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_expense.html')

# -----------------------
# ADD ITEM
# -----------------------
@app.route('/add_item', methods=['GET', 'POST'])
def add_item():
    if 'user' not in session:
        return redirect('/login')

    if request.method == 'POST':
        name = request.form['name']
        quantity = request.form['quantity']
        price = request.form['price']

        conn = sqlite3.connect('shop.db')
        c = conn.cursor()
        c.execute("INSERT INTO items (name, quantity, price) VALUES (?, ?, ?)",
                  (name, quantity, price))
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add_item.html')
@app.route('/edit_item/<int:item_id>', methods=['GET', 'POST'])
def edit_item(item_id):
    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        quantity = int(request.form['quantity'])
        price = float(request.form['price'])

        c.execute("""
            UPDATE items
            SET name=?, quantity=?, price=?
            WHERE id=?
        """, (name, quantity, price, item_id))

        conn.commit()
        conn.close()
        return redirect('/')

    # GET request – load item details
    c.execute("SELECT * FROM items WHERE id=?", (item_id,))
    item = c.fetchone()
    conn.close()

    return render_template('edit_item.html', item=item)
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')
@app.route('/sell_item', methods=['GET', 'POST'])
@app.route('/sell_item', methods=['GET', 'POST'])
def sell_item():
    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    if request.method == 'POST':
        item_id = request.form['item_id']
        quantity_sold = int(request.form['quantity'])

        c.execute("SELECT name, quantity, price FROM items WHERE id=?", (item_id,))
        item = c.fetchone()

        if item:
            name, stock, price = item

            if quantity_sold <= stock:
                total_amount = float(price) * quantity_sold

                new_stock = stock - quantity_sold
                c.execute("UPDATE items SET quantity=? WHERE id=?",
                          (new_stock, item_id))

                c.execute(
    "INSERT INTO income (amount, description, date) VALUES (?, ?, ?)",
    (total_amount,
     f"Sold {name} ({quantity_sold})",
     date.today().strftime("%Y-%m-%d"))
)

                conn.commit()
                conn.close()
                return redirect('/')
            else:
                conn.close()
                return "Not enough stock!"
            
    c.execute(
    "INSERT INTO income (amount, description, date) VALUES (?, ?, ?)",
    (total_amount,
     f"Sold {name} ({quantity_sold})",
     date.today().strftime("%Y-%m-%d"))
)

    sale_id = c.lastrowid  # 🔥 Get inserted row ID

    conn.commit()
    conn.close()

    return redirect(f'/invoice/{sale_id}')
    c.execute("SELECT id, name FROM items")
    items = c.fetchall()
    conn.close()

    return render_template('sell_item.html', items=items)
    # For GET request — show items
    c.execute("SELECT id, name FROM items")
    items = c.fetchall()
    conn.close()

    return render_template('sell_item.html', items=items)
    sale_id = c.lastrowid

    conn.commit()
    conn.close()

    return redirect(f'/invoice/{sale_id}')





@app.route('/invoice/<int:sale_id>')
def invoice(sale_id):
    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    c.execute("SELECT id, description, amount, date FROM income WHERE id=?", (sale_id,))
    sale = c.fetchone()

    conn.close()

    if not sale:
        return "Invoice not found!"

    return render_template('invoice.html', sale=sale)
@app.route('/invoices')
def invoices():
    if 'user' not in session:
        return redirect('/login')

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    c.execute("SELECT id, description, amount, date FROM income ORDER BY id DESC")
    sales = c.fetchall()

    conn.close()

    return render_template('invoices.html', sales=sales)


from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
import io

@app.route('/export_report', methods=['POST'])
def export_report():
    if 'user' not in session:
        return redirect('/login')

    from_date = request.form['from_date']
    to_date = request.form['to_date']

    conn = sqlite3.connect('shop.db')
    c = conn.cursor()

    # Get totals between dates
    c.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM income
        WHERE date BETWEEN ? AND ?
    """, (from_date, to_date))
    total_income = float(c.fetchone()[0])

    c.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM expenses
        WHERE date BETWEEN ? AND ?
    """, (from_date, to_date))
    total_expense = float(c.fetchone()[0])

    conn.close()

    total_profit = total_income - total_expense

    # Create PDF in memory
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("<b>Xerox Shop Financial Report</b>", styles["Title"]))
    elements.append(Spacer(1, 20))

    elements.append(Paragraph(f"Report Period: {from_date} to {to_date}", styles["Normal"]))
    elements.append(Spacer(1, 20))

    data = [
        ["Total Income", f"₹ {total_income}"],
        ["Total Expense", f"₹ {total_expense}"],
        ["Total Profit", f"₹ {total_profit}"],
    ]

    table = Table(data, colWidths=[250, 150])
    table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('ALIGN', (1, 0), (-1, -1), 'RIGHT'),
    ]))

    elements.append(table)
    doc.build(elements)

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="Financial_Report.pdf",
        mimetype='application/pdf'
    )


# -----------------------
# RUN APP
# -----------------------
if __name__ == '__main__':
    app.run()