import datetime

class Booking:
    STATUSES = ("pendiente", "confirmada", "en curso", "completada", "cancelada")

    def __init__(self, client_id: int, package_id: int, passenger_count: int, total_amount: float, status: str = "pendiente", booking_date: str = None, booking_id: int = None, package_name: str = ""):
        if passenger_count <= 0:
            raise ValueError("La cantidad de pasajeros debe ser al menos 1.")
        if status not in self.STATUSES:
            raise ValueError("Estado de reserva inválido.")
        self.id = booking_id
        self.client_id = client_id
        self.package_id = package_id
        self.package_name = package_name
        self.passenger_count = int(passenger_count)
        self.total_amount = float(total_amount)
        self.status = status
        self.booking_date = booking_date if booking_date else datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_summary(self) -> str:
        pkg_label = f" ({self.package_name})" if self.package_name else f" (Paquete ID {self.package_id})"
        return (
            f"Reserva #{self.id}{pkg_label} | Pasajeros: {self.passenger_count} | "
            f"Total: ${self.total_amount:,.0f} | Estado: {self.status.upper()} | Fecha: {self.booking_date}"
        )