from domain.booking import Booking
from domain.payment import Payment
from persistence.package_dao import PackageDAO
from persistence.booking_dao import BookingDAO
from persistence.payment_dao import PaymentDAO
from services.permissions import require_session, require_admin

def create_booking(session: dict, package_id: int, passenger_count: int) -> int:
    require_session(session)
    pkg = PackageDAO.find_by_id(package_id)
    if not pkg:
        raise ValueError("El paquete turístico no existe.")
    pkg.reserve_spots(passenger_count)
    total = pkg.total_price * passenger_count
    booking = Booking(session["person_id"], pkg.id, passenger_count, total, status="pendiente")
    booking_id = BookingDAO.insert(booking)
    PackageDAO.update_spots(pkg.id, pkg.available_spots)
    return booking_id

def process_booking_payment(session: dict, booking_id: int, amount: float, method: str) -> str:
    require_session(session)
    booking = BookingDAO.find_by_id(booking_id)
    if not booking:
        raise ValueError("La reserva no existe.")
    if session["role"] == "client" and booking.client_id != session["person_id"]:
        raise PermissionError("No puede pagar reservas de otro cliente.")
    if booking.status == "cancelada":
        raise ValueError("No se puede pagar una reserva cancelada.")

    already_paid = PaymentDAO.get_total_paid(booking_id)
    pending = booking.total_amount - already_paid
    if amount > pending:
        raise ValueError(f"El monto excede el saldo pendiente (${pending:,.0f}).")

    payment = Payment(booking_id, amount, method)
    pay_id = PaymentDAO.insert(payment)
    payment.id = pay_id

    if (already_paid + amount) >= booking.total_amount:
        BookingDAO.update_status(booking_id, "confirmada")
        return f"{payment.get_receipt()} -> ¡RESERVA CONFIRMADA AL 100%!"
    return f"{payment.get_receipt()} -> Abono registrado. Saldo pendiente: ${pending - amount:,.0f}"

def get_bookings(session: dict) -> list:
    require_session(session)
    if session["role"] == "admin":
        return BookingDAO.list_all()
    return BookingDAO.list_by_client(session["person_id"])

def cancel_booking(session: dict, booking_id: int) -> str:
    require_session(session)
    booking = BookingDAO.find_by_id(booking_id)
    if not booking:
        raise ValueError("Reserva no encontrada.")
    if session["role"] == "client" and booking.client_id != session["person_id"]:
        raise PermissionError("Solo puede cancelar sus propias reservas.")
    if booking.status in ("cancelada", "completada"):
        raise ValueError(f"No se puede cancelar una reserva en estado '{booking.status}'.")

    BookingDAO.update_status(booking_id, "cancelada")
    pkg = PackageDAO.find_by_id(booking.package_id)
    if pkg:
        pkg.release_spots(booking.passenger_count)
        PackageDAO.update_spots(pkg.id, pkg.available_spots)
    return f"Reserva #{booking_id} cancelada y {booking.passenger_count} cupos devueltos al paquete."

def update_trip_progress(session: dict, booking_id: int, new_status: str) -> str:
    require_admin(session)
    if new_status not in Booking.STATUSES:
        raise ValueError(f"Estado inválido. Opciones: {', '.join(Booking.STATUSES)}")
    booking = BookingDAO.find_by_id(booking_id)
    if not booking:
        raise ValueError("Reserva no encontrada.")
    BookingDAO.update_status(booking_id, new_status)
    return f"Reserva #{booking_id} actualizada a estado: {new_status.upper()}"