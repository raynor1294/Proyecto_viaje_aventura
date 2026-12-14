from inputs import validate_text_length

class Destination:
    MAX_NAME = 80
    MAX_COUNTRY = 50
    MAX_DESC = 250

    def __init__(self, name: str, country: str, description: str, base_cost: float, active: bool = True, dest_id: int = None):
        self.id = dest_id
        self.name = self.validate_name(name)
        self.country = self.validate_country(country)
        self.description = self.validate_description(description)
        self.base_cost = self.validate_cost(base_cost)
        self.active = bool(active)

    @classmethod
    def validate_name(cls, name: str) -> str:
        return validate_text_length(name, "Nombre del destino", min_len=3, max_len=cls.MAX_NAME)

    @classmethod
    def validate_country(cls, country: str) -> str:
        return validate_text_length(country, "País", min_len=3, max_len=cls.MAX_COUNTRY)

    @classmethod
    def validate_description(cls, desc: str) -> str:
        return validate_text_length(desc, "Descripción", min_len=5, max_len=cls.MAX_DESC)

    @classmethod
    def validate_cost(cls, cost) -> float:
        try:
            val = float(cost)
        except (TypeError, ValueError):
            raise ValueError("El costo base debe ser un valor numérico.")
        if val <= 0:
            raise ValueError("El costo base debe ser mayor a cero.")
        return val

    def retire(self):
        self.active = False

    def get_info(self) -> str:
        estado = "DISPONIBLE" if self.active else "RETIRADO"
        return f"[{self.id}] {self.name} ({self.country}) | Costo base: ${self.base_cost:,.0f} | Estado: {estado}"