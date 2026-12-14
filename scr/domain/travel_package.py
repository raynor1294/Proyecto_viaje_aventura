import datetime
from inputs import validate_text_length
from domain.destination import Destination

class TravelPackage:
    MAX_NAME = 80
    DIFFICULTIES = ("baja", "media", "alta")

    def __init__(self, name: str, difficulty_level: str, start_date: str, end_date: str, available_spots: int, total_price: float = 0.0, pkg_id: int = None):
        self.id = pkg_id
        self.name = self.validate_name(name)
        self.difficulty_level = self.validate_difficulty(difficulty_level)
        self.start_date, self.end_date = self.validate_dates(start_date, end_date)
        self.available_spots = self.validate_spots(available_spots)
        self._destinations = []  # Lista de tuplas (visit_order, Destination)
        self.total_price = float(total_price)

    @classmethod
    def validate_name(cls, name: str) -> str:
        return validate_text_length(name, "Nombre del paquete", min_len=4, max_len=cls.MAX_NAME)

    @classmethod
    def validate_difficulty(cls, diff: str) -> str:
        cleaned = validate_text_length(diff, "Nivel de dificultad", min_len=4, max_len=20).lower()
        if cleaned not in cls.DIFFICULTIES:
            raise ValueError(f"Dificultad inválida. Use: {', '.join(cls.DIFFICULTIES)}.")
        return cleaned

    @classmethod
    def validate_dates(cls, start_str: str, end_str: str) -> tuple:
        try:
            d1 = datetime.datetime.strptime(start_str.strip(), "%Y-%m-%d").date()
            d2 = datetime.datetime.strptime(end_str.strip(), "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Formato de fecha inválido. Use AAAA-MM-DD (ej. 2026-12-20).")
        if d2 < d1:
            raise ValueError("La fecha de regreso no puede ser anterior a la fecha de salida.")
        return d1.isoformat(), d2.isoformat()

    @classmethod
    def validate_spots(cls, spots) -> int:
        try:
            val = int(spots)
        except (TypeError, ValueError):
            raise ValueError("Los cupos deben ser un número entero.")
        if val < 0:
            raise ValueError("Los cupos no pueden ser negativos.")
        return val

    @property
    def destinations(self) -> tuple:
        return tuple(sorted(self._destinations, key=lambda x: x[0]))

    def add_destination(self, destination: Destination, visit_order: int):
        if not destination.active:
            raise ValueError(f"El destino '{destination.name}' está retirado y no puede agregarse.")
        if any(d.id == destination.id for _, d in self._destinations):
            raise ValueError(f"El destino '{destination.name}' ya está incluido en este paquete.")
        self._destinations.append((visit_order, destination))
        self.calculate_total_price()

    def calculate_total_price(self) -> float:
        self.total_price = sum(d.base_cost for _, d in self._destinations)
        return self.total_price

    def validate_itinerary(self):
        if len(self._destinations) < 2:
            raise ValueError("Un paquete turístico debe combinar al menos 2 destinos.")

    def has_availability(self, count: int) -> bool:
        return count > 0 and self.available_spots >= count

    def reserve_spots(self, count: int):
        if not self.has_availability(count):
            raise ValueError(f"Cupos insuficientes. Disponibles: {self.available_spots}.")
        self.available_spots -= count

    def release_spots(self, count: int):
        self.available_spots += count