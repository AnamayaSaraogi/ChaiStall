
import os
import time
import psycopg2
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATABASE_URL = {
    "host": os.getenv("DB_HOST", "localhost"),
    "database": os.getenv("DB_NAME", "chaistall"),
    "user": os.getenv("DB_USER", "chaiuser"),
    "password": os.getenv("DB_PASSWORD", "chaipass"),
    "port": os.getenv("DB_PORT", "5432")
}

MENU = [
    {"id": 1, "name": "Masala Chai", "price": 25},
    {"id": 2, "name": "Ginger Tea", "price": 20},
    {"id": 3, "name": "Filter Coffee", "price": 30},
    {"id": 4, "name": "Samosa", "price": 15},
    {"id": 5, "name": "Veg Sandwich", "price": 45},
    {"id": 6, "name": "Chocolate Chai", "price": 35}
]

def get_connection():
    for attempt in range(10):
        try:
            return psycopg2.connect(**DATABASE_URL)
        except psycopg2.OperationalError:
            if attempt == 9:
                raise
            time.sleep(2)

def initialize_database():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id SERIAL PRIMARY KEY,
                    customer_name VARCHAR(100) NOT NULL,
                    item_name VARCHAR(100) NOT NULL,
                    quantity INTEGER NOT NULL,
                    total_price DECIMAL(10,2) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

@app.route("/")
def home():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, customer_name, item_name, quantity,
                       total_price, created_at
                FROM orders ORDER BY id DESC
            """)
            orders = cur.fetchall()

    return render_template("index.html", menu=MENU, orders=orders)

@app.route("/order", methods=["POST"])
def place_order():
    customer = request.form.get("customer", "").strip()
    item_id = request.form.get("item", type=int)
    quantity = request.form.get("quantity", type=int)

    item = next((x for x in MENU if x["id"] == item_id), None)

    if not customer or len(customer) > 100 or not item or not quantity or not 1 <= quantity <= 20:
        return "Invalid order details", 400

    total = item["price"] * quantity

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO orders
                (customer_name, item_name, quantity, total_price)
                VALUES (%s, %s, %s, %s)
            """, (customer, item["name"], quantity, total))

    return redirect(url_for("home"))

@app.route("/health")
def health():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
        return {"status": "healthy", "database": "connected"}, 200
    except Exception:
        return {"status": "unhealthy", "database": "disconnected"}, 503

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=False)
