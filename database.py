import sqlite3
from datetime import datetime

DB_NAME = "resource_simulator.db"


def create_database():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS activity_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process TEXT,
            resource TEXT,
            quantity INTEGER,
            status TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


def log_activity(process, resource, quantity, status):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO activity_logs
        (process, resource, quantity, status, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        process,
        resource,
        quantity,
        status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_logs():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM activity_logs ORDER BY id DESC"
    )

    logs = cursor.fetchall()

    conn.close()

    return logs
def create_security_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event TEXT,
            severity TEXT,
            details TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


def log_security_event(event, severity, details):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO security_events
        (event, severity, details, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        event,
        severity,
        details,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_security_events():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM security_events
        ORDER BY id DESC
    """)

    events = cursor.fetchall()
    conn.close()

    return events