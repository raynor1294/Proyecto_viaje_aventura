from domain.booking import Booking
from persistence.connection import get_connection, get_placeholder

class BookingDAO:
    @staticmethod
    def insert(booking: Booking) -> int:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"""
                INSERT INTO bookings (booking_date, passenger_count, total_amount, status, client_id, package_id)
                VALUES ({p}, {p}, {p}, {p}, {p}, {p})
            """
            cursor.execute(sql, (booking.booking_date, booking.passenger_count, booking.total_amount, booking.status, booking.client_id, booking.package_id))
            conn.commit()
            return cursor.lastrowid
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def find_by_id(booking_id: int) -> Booking:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"""
            SELECT b.id, b.booking_date, b.passenger_count, b.total_amount, b.status, b.client_id, b.package_id, tp.name
            FROM bookings b
            INNER JOIN travel_packages tp ON b.package_id = tp.id
            WHERE b.id = {p}
        """
        cursor.execute(sql, (booking_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Booking(row[5], row[6], row[2], row[3], status=row[4], booking_date=row[1], booking_id=row[0], package_name=row[7])
        return None

    @staticmethod
    def list_by_client(client_id: int) -> list:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"""
            SELECT b.id, b.booking_date, b.passenger_count, b.total_amount, b.status, b.client_id, b.package_id, tp.name
            FROM bookings b
            INNER JOIN travel_packages tp ON b.package_id = tp.id
            WHERE b.client_id = {p}
            ORDER BY b.id DESC
        """
        cursor.execute(sql, (client_id,))
        rows = cursor.fetchall()
        conn.close()
        return [Booking(r[5], r[6], r[2], r[3], status=r[4], booking_date=r[1], booking_id=r[0], package_name=r[7]) for r in rows]

    @staticmethod
    def list_all() -> list:
        conn = get_connection()
        cursor = conn.cursor()
        sql = """
            SELECT b.id, b.booking_date, b.passenger_count, b.total_amount, b.status, b.client_id, b.package_id, tp.name
            FROM bookings b
            INNER JOIN travel_packages tp ON b.package_id = tp.id
            ORDER BY b.id DESC
        """
        cursor.execute(sql)
        rows = cursor.fetchall()
        conn.close()
        return [Booking(r[5], r[6], r[2], r[3], status=r[4], booking_date=r[1], booking_id=r[0], package_name=r[7]) for r in rows]

    @staticmethod
    def update_status(booking_id: int, new_status: str) -> bool:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"UPDATE bookings SET status = {p} WHERE id = {p}"
            cursor.execute(sql, (new_status, booking_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()