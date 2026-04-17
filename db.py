import sqlite3
import pandas as pd
from config import DB_PATH

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY,
        job_name TEXT,
        status TEXT,
        created_at TIMESTAMP
    )
    """)

    # sample data
    cursor.execute("DELETE FROM jobs")

    cursor.executemany("""
    INSERT INTO jobs (job_name, status, created_at)
    VALUES (?, ?, datetime('now', ?))
    """, [
        ("ETL Job", "FAILED", "-1 hour"),
        ("Backup Job", "SUCCESS", "-3 hour"),
        ("Data Sync", "FAILED", "-30 minutes"),
        ("Report Job", "SUCCESS", "-2 hour")
    ])

    conn.commit()
    conn.close()

def run_query(sql):
    conn = get_connection()
    try:
        df = pd.read_sql_query(sql, conn)
        return df, None
    except Exception as e:
        return None, str(e)
    finally:
        conn.close()