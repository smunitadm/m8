import psycopg

DB_CONFIG = {
    "dbname": "taskmanager_db",
    "user": "postgres",
    "password": "postgres",
    "host": "localhost",
    "port": "5432",
}

def get_connection():
    return psycopg.connect(**DB_CONFIG)