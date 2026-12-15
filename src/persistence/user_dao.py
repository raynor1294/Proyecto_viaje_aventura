from domain.user import User
from persistence.connection import get_connection, get_placeholder

class UserDAO:
    @staticmethod
    def insert(user: User) -> int:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"INSERT INTO users (username, password_hash, role, person_id) VALUES ({p}, {p}, {p}, {p})"
            cursor.execute(sql, (user.username, user.password_hash, user.role, user.person_id))
            conn.commit()
            return cursor.lastrowid
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def find_by_username(username: str) -> User:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT id, username, password_hash, role, person_id FROM users WHERE username = {p}"
        cursor.execute(sql, (username.strip().lower(),))
        row = cursor.fetchone()
        conn.close()
        if row:
            return User(row[1], row[2], row[4], role=row[3], user_id=row[0])
        return None