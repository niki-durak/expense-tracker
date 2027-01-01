import psycopg
import os
from psycopg.rows import dict_row
from dotenv import load_dotenv


load_dotenv()
DB_URL = os.environ["DATABASE_URL"]

def get_expenses():
    with psycopg.connect(DB_URL) as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("SELECT * FROM expenses")
            return cur.fetchall()

def insert_expense(category, amount):
    with psycopg.connect(DB_URL) as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(
                "INSERT INTO expenses (category, amount) VALUES (%s, %s)",
                (category, amount),
            )

def remove_expense(id):
    with psycopg.connect(DB_URL) as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(
                "DELETE FROM expenses WHERE id = %s",
                (id,)
            )