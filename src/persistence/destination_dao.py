from domain.destination import Destination
from persistence.connection import get_connection, get_placeholder

class DestinationDAO:
    @staticmethod
    def insert(dest: Destination) -> int:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"INSERT INTO destinations (name, country, description, base_cost, active) VALUES ({p}, {p}, {p}, {p}, {p})"
            cursor.execute(sql, (dest.name, dest.country, dest.description, dest.base_cost, 1 if dest.active else 0))
            conn.commit()
            return cursor.lastrowid
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def find_by_id(dest_id: int) -> Destination:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT id, name, country, description, base_cost, active FROM destinations WHERE id = {p}"
        cursor.execute(sql, (dest_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Destination(row[1], row[2], row[3], row[4], active=bool(row[5]), dest_id=row[0])
        return None

    @staticmethod
    def find_by_name(name: str) -> Destination:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT id, name, country, description, base_cost, active FROM destinations WHERE LOWER(name) = {p}"
        cursor.execute(sql, (name.strip().lower(),))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Destination(row[1], row[2], row[3], row[4], active=bool(row[5]), dest_id=row[0])
        return None

    @staticmethod
    def list_all(only_active: bool = True) -> list:
        conn = get_connection()
        cursor = conn.cursor()
        sql = "SELECT id, name, country, description, base_cost, active FROM destinations"
        if only_active:
            sql += " WHERE active = 1"
        sql += " ORDER BY id ASC"
        cursor.execute(sql)
        rows = cursor.fetchall()
        conn.close()
        return [Destination(r[1], r[2], r[3], r[4], active=bool(r[5]), dest_id=r[0]) for r in rows]

    @staticmethod
    def update(dest: Destination) -> bool:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"""
                UPDATE destinations 
                SET name = {p}, country = {p}, description = {p}, base_cost = {p}, active = {p}
                WHERE id = {p}
            """
            cursor.execute(sql, (dest.name, dest.country, dest.description, dest.base_cost, 1 if dest.active else 0, dest.id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def is_used_in_packages(dest_id: int) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT 1 FROM package_destinations WHERE destination_id = {p} LIMIT 1"
        cursor.execute(sql, (dest_id,))
        used = cursor.fetchone() is not None
        conn.close()
        return used

    @staticmethod
    def delete_physical(dest_id: int) -> bool:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"DELETE FROM destinations WHERE id = {p}"
            cursor.execute(sql, (dest_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()