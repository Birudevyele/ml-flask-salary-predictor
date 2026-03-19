"""
database.py
-----------
Handles MySQL connection and table creation for storing
prediction history.

Requirements:
    pip install mysql-connector-python

Update DB_CONFIG below with your MySQL credentials.
"""

import mysql.connector
from mysql.connector import Error

# ── MySQL Configuration ───────────────────────────────────────────────────────
DB_CONFIG = {
    "host":     "localhost",
    "user":     "root",          # Change to your MySQL username
    "password": "root", # Change to your MySQL password
    "database": "salary_predictor_db"
}

# ── Create Database if not exists ─────────────────────────────────────────────
def init_db():
    """Creates the database and predictions table if they don't exist."""
    try:
        # Connect without specifying database first
        conn = mysql.connector.connect(
            host=DB_CONFIG["host"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"]
        )
        cursor = conn.cursor()

        # Create database
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}"
        )
        cursor.execute(f"USE {DB_CONFIG['database']}")

        # Create predictions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                id                INT AUTO_INCREMENT PRIMARY KEY,
                name              VARCHAR(100)   NOT NULL,
                years_experience  INT            NOT NULL,
                education         VARCHAR(50)    NOT NULL,
                job_role          VARCHAR(100)   NOT NULL,
                num_skills        INT            NOT NULL,
                num_projects      INT            NOT NULL,
                predicted_salary  FLOAT          NOT NULL,
                predicted_at      TIMESTAMP      DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
        print("✅ Database & table initialized successfully.")
    except Error as e:
        print(f"❌ Database Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# ── Get Connection ─────────────────────────────────────────────────────────────
def get_connection():
    """Returns a MySQL connection object."""
    return mysql.connector.connect(**DB_CONFIG)


# ── Save Prediction ────────────────────────────────────────────────────────────
def save_prediction(name, years_exp, education, job_role,
                    num_skills, num_projects, salary):
    """Inserts a prediction record into the database."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO predictions
                (name, years_experience, education, job_role,
                 num_skills, num_projects, predicted_salary)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (name, years_exp, education, job_role,
              num_skills, num_projects, salary))
        conn.commit()
    except Error as e:
        print(f"❌ Save Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# ── Fetch All Predictions ──────────────────────────────────────────────────────
def get_all_predictions():
    """Returns all past predictions ordered by latest first."""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM predictions ORDER BY predicted_at DESC"
        )
        return cursor.fetchall()
    except Error as e:
        print(f"❌ Fetch Error: {e}")
        return []
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# ── Delete a Prediction ────────────────────────────────────────────────────────
def delete_prediction(pred_id):
    """Deletes a prediction record by ID."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM predictions WHERE id = %s", (pred_id,))
        conn.commit()
    except Error as e:
        print(f"❌ Delete Error: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()