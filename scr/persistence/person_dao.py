from domain.person import Person, Client, Admin
from persistence.connection import get_connection, get_placeholder

class PersonDAO:
    @staticmethod
    def insert(person: Person) -> int:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            if isinstance(person, Admin):
                p_type, address, position = "admin", None, person.position
            else:
                p_type, address, position = "client", person.address, None

            sql = f"""
                INSERT INTO people (first_name, last_name, document_id, email, phone, person_type, address, position)
                VALUES ({p}, {p}, {p}, {p}, {p}, {p}, {p}, {p})
            """
            cursor.execute(sql, (person.first_name, person.last_name, person.document_id, person.email, person.phone, p_type, address, position))
            conn.commit()
            return cursor.lastrowid
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def find_by_id(person_id: int) -> Person:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT id, first_name, last_name, document_id, email, phone, person_type, address, position FROM people WHERE id = {p}"
        cursor.execute(sql, (person_id,))
        row = cursor.fetchone()
        conn.close()
        if not row:
            return None
        if row[6] == "admin":
            return Admin(row[1], row[2], row[3], row[4], row[5], position=row[8] or "Admin", person_id=row[0])
        return Client(row[1], row[2], row[3], row[4], row[5], address=row[7] or "Sin dirección", person_id=row[0])

    @staticmethod
    def find_by_document_or_email(doc: str, email: str) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT id FROM people WHERE document_id = {p} OR email = {p}"
        cursor.execute(sql, (doc.upper(), email.lower()))
        exists = cursor.fetchone() is not None
        conn.close()
        return exists