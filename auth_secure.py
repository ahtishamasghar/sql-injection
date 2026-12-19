from db import get_connection


def secure_login(username, password):
    query = "SELECT id, username, role FROM users WHERE username = %s AND password = %s"
    conn = get_connection()
    cursor = conn.cursor(dictionary=True, buffered=True)
    try:
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
        return user, query, None
    except Exception as exc:
        return None, query, str(exc)
    finally:
        cursor.close()
        conn.close()
