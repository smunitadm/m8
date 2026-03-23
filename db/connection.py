import psycopg

DB_CONFIG = {
    "dbname": "m8",
    "user": "postgres",
    "password": "310728",
    "host": "127.0.0.1",
    "port": "5432",
}

def get_connection():
    return psycopg.connect(**DB_CONFIG)