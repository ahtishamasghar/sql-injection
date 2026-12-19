from db import get_connection


def secure_login(username, password):
    query = "SELECT id, username, role FROM users WHERE username = ? AND password = ?"
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, (username, password))
        row = cursor.fetchone()
        user = dict(row) if row else None
        return user, query, None
    except Exception as exc:
        return None, query, str(exc)
    finally:
        cursor.close()
        conn.close()
