import sqlite3

DATABASE_PATH = "data/cashier.db"
SCHEMA_PATH = "data/schema.sql"


def get_connection(path=DATABASE_PATH):
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_schema(path=DATABASE_PATH, schema_path=SCHEMA_PATH):
    with open(schema_path) as file:
        schema = file.read()
    with get_connection(path) as connection:
        connection.executescript(schema)
