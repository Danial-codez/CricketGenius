
# CricketGenius - Database Management

import sqlite3
import json
from pathlib import Path
from datetime import datetime


# Database file location
DATABASE_PATH = Path(__file__).resolve().parent / "cricket_genius.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


# Create database table
def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS match_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            match_type TEXT NOT NULL,

            match_data TEXT NOT NULL,

            recommendations TEXT NOT NULL,

            created_at TEXT NOT NULL

        )
    """)

    connection.commit()
    connection.close()


# Save match analysis
def save_match(match_type, match_data, recommendations):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO match_history
        (match_type, match_data, recommendations, created_at)

        VALUES (?, ?, ?, ?)
    """, (
        match_type,
        json.dumps(match_data),
        json.dumps(recommendations),
        datetime.now().isoformat(timespec="seconds")
    ))

    connection.commit()
    connection.close()


# Retrieve previous match analyses
def get_match_history():

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM match_history
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    connection.close()

    history = []

    for record in records:

        history.append({
            "id": record["id"],
            "match_type": record["match_type"],
            "match_data": json.loads(record["match_data"]),
            "recommendations": json.loads(record["recommendations"]),
            "created_at": record["created_at"]
        })

    return history

