

import sqlite3
import os

DB_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "system_monitor.db"
)


def create_database():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS system_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu_usage REAL,
            ram_usage REAL,
            disk_usage REAL
        )
    """)

    connection.commit()
    connection.close()

    print("Database created successfully!")


def save_data(data):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO system_logs
        (timestamp, cpu_usage, ram_usage, disk_usage)
        VALUES (?, ?, ?, ?)
    """, (
        data["Timestamp"],
        data["CPU Usage (%)"],
        data["RAM Usage (%)"],
        data["Disk Usage (%)"]
    ))

    connection.commit()
    connection.close()

    print("System data saved successfully!")


def view_data():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM system_logs")
    rows = cursor.fetchall()

    if rows:
        for row in rows:
            print(row)
    else:
        print("No system data found!")

    connection.close()


if __name__ == "__main__":
    create_database()

