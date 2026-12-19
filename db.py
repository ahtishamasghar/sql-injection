import os
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "sqli_user"),
        password=os.getenv("DB_PASSWORD", "LabPassword123!"),
        database=os.getenv("DB_NAME", "sqli_lab"),
    )
