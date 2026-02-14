from db import get_connection

import os 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "inventory.db")

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY,
            name TEXT,
            quantity INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def get_all_items():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM items')
    items = cursor.fetchall()

    conn.close()
    return items

def insert_item(name, quantity):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        'INSERT INTO items (name, quantity) VALUES (?, ?)',
        (name, quantity)
    )
    conn.commit()
    conn.close()

def update_quantity(item_id, new_quantity):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE items SET quantity = ? WHERE id = ?",
        (new_quantity, item_id)
    )

    conn.commit()
    conn.close()

def delete_item(item_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM items WHERE id = ?",
        (item_id,)
    )

    conn.commit()
    conn.close()
