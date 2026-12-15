import os
import sqlite3

def get_engine() -> str:
    return os.getenv("DB_ENGINE", "sqlite").strip().lower()

def get_connection():
    engine = get_engine()
    if engine == "sqlite":
        path = os.getenv("DB_PATH", "viajes_aventura.db")
        conn = sqlite3.connect(path)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn
    elif engine == "mysql":
        import pymysql
        return pymysql.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "viajes_aventura"),
            autocommit=False
        )
    raise ValueError(f"Motor de base de datos '{engine}' no soportado.")

def get_placeholder() -> str:
    return "?" if get_engine() == "sqlite" else "%s"