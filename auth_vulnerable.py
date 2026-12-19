from db import get_connection


def vulnerable_login(username, password):
    query = (
        f"SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    conn = get_connection()
    cursor = conn.cursor(dictionary=True, buffered=True)
    try:
        cursor.execute(query)
        user = cursor.fetchone()
        return user, query, None
    except Exception as exc:
        return None, query, str(exc)
    finally:
        cursor.close()
        conn.close()
