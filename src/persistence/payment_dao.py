from domain.payment import Payment
from persistence.connection import get_connection, get_placeholder

class PaymentDAO:
    @staticmethod
    def insert(payment: Payment) -> int:
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            p = get_placeholder()
            sql = f"INSERT INTO payments (amount, payment_method, payment_date, status, booking_id) VALUES ({p}, {p}, {p}, {p}, {p})"
            cursor.execute(sql, (payment.amount, payment.payment_method, payment.payment_date, payment.status, payment.booking_id))
            conn.commit()
            return cursor.lastrowid
        except Exception:
            if conn: conn.rollback()
            raise
        finally:
            if conn: conn.close()

    @staticmethod
    def get_total_paid(booking_id: int) -> float:
        conn = get_connection()
        cursor = conn.cursor()
        p = get_placeholder()
        sql = f"SELECT COALESCE(SUM(amount), 0) FROM payments WHERE booking_id = {p} AND status = 'aprobado'"
        cursor.execute(sql, (booking_id,))
        total = cursor.fetchone()[0]
        conn.close()
        return float(total)