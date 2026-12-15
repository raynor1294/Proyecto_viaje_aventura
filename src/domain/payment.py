import datetime
from inputs import validate_text_length

class Payment:
    METHODS = ("tarjeta", "transferencia", "efectivo")

    def __init__(self, booking_id: int, amount: float, payment_method: str, status: str = "aprobado", payment_date: str = None, payment_id: int = None):
        self.id = payment_id
        self.booking_id = booking_id
        self.amount = self.validate_amount(amount)
        self.payment_method = self.validate_method(payment_method)
        self.status = status
        self.payment_date = payment_date if payment_date else datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @classmethod
    def validate_amount(cls, amount) -> float:
        try:
            val = float(amount)
        except (TypeError, ValueError):
            raise ValueError("El monto debe ser numérico.")
        if val <= 0:
            raise ValueError("El monto del pago debe ser mayor a cero.")
        return val

    @classmethod
    def validate_method(cls, method: str) -> str:
        cleaned = validate_text_length(method, "Método de pago", min_len=4, max_len=30).lower()
        if cleaned not in cls.METHODS:
            raise ValueError(f"Método inválido. Use: {', '.join(cls.METHODS)}.")
        return cleaned

    def get_receipt(self) -> str:
        return (
            f"Pago #{self.id} | Reserva #{self.booking_id} | Monto: ${self.amount:,.0f} | "
            f"Método: {self.payment_method.upper()} | Fecha: {self.payment_date}"
        )