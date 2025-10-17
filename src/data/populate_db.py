# src/data/populate_db.py
import random
from faker import Faker
from src.db.database import get_db_connection

NUM_CLIENTS = 50
NUM_PRODUCTS = 20
NUM_SALES = 200

fake = Faker()

def populate_data(num_clients, num_products, num_sales):
    conn = get_db_connection()
    if conn is None:
        return
    else: 
        print("Conecction successful")

    cur = conn.cursor()

    # Populate clients
    for _ in range(num_clients):
        cur.execute(
            "INSERT INTO sales_db.clients (name, city, age, gender) VALUES (%s, %s, %s, %s)",
            (fake.name(), fake.city(), random.randint(18, 70), random.choice(['Masculine', 'Feminine']))
        )

    # Populate products
    categories = ['Electronics', 'Clothing', 'Home', 'Food']
    for _ in range(num_products):
        cur.execute(
            "INSERT INTO sales_db.products (name, category, price) VALUES (%s, %s, %s)",
            (fake.word().capitalize(), random.choice(categories), round(random.uniform(10.0, 500.0), 2))
        )

    # Populate sales
    cur.execute("SELECT id FROM sales_db.clients")
    client_ids = [row[0] for row in cur.fetchall()]
    cur.execute("SELECT id FROM sales_db.products")
    product_ids = [row[0] for row in cur.fetchall()]

    for _ in range(num_sales):
        cur.execute(
            "INSERT INTO sales_db.sales (id_client, id_product, quantity, date) VALUES (%s, %s, %s, %s)",
            (random.choice(client_ids), random.choice(product_ids), random.randint(1, 5), fake.date_between(start_date='-1y', end_date='today'))
        )

    conn.commit()
    cur.close()
    conn.close()
    print("Database populated successfully.")

if __name__ == '__main__':
    populate_data(NUM_CLIENTS, NUM_PRODUCTS, NUM_SALES)