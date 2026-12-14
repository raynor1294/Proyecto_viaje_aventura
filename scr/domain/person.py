from inputs import validate_text_length

class Person:
    MAX_NAME = 50
    MAX_DOC = 20
    MAX_EMAIL = 100
    MAX_PHONE = 20

    def __init__(self, first_name: str, last_name: str, document_id: str, email: str, phone: str, person_id: int = None):
        self.id = person_id
        self.first_name = self.validate_name(first_name, "Nombre")
        self.last_name = self.validate_name(last_name, "Apellido")
        self.document_id = self.validate_document(document_id)
        self.email = self.validate_email(email)
        self.phone = self.validate_phone(phone)

    @classmethod
    def validate_name(cls, text: str, label: str = "Nombre") -> str:
        cleaned = validate_text_length(text, label, min_len=2, max_len=cls.MAX_NAME)
        if not all(c.isalpha() or c.isspace() for c in cleaned):
            raise ValueError(f"El {label.lower()} solo puede contener letras y espacios.")
        return cleaned.title()

    @classmethod
    def validate_document(cls, doc: str) -> str:
        cleaned = validate_text_length(doc, "Documento de identidad", min_len=6, max_len=cls.MAX_DOC)
        return cleaned.upper()

    @classmethod
    def validate_email(cls, email: str) -> str:
        cleaned = validate_text_length(email, "Correo electrónico", min_len=6, max_len=cls.MAX_EMAIL).lower()
        if "@" not in cleaned or "." not in cleaned.split("@")[-1]:
            raise ValueError("Formato de correo electrónico inválido.")
        return cleaned

    @classmethod
    def validate_phone(cls, phone: str) -> str:
        cleaned = validate_text_length(phone, "Teléfono", min_len=7, max_len=cls.MAX_PHONE)
        return cleaned

    def get_profile(self) -> str:
        raise NotImplementedError("Método abstracto que debe ser implementado por las subclases.")

class Client(Person):
    MAX_ADDRESS = 120

    def __init__(self, first_name: str, last_name: str, document_id: str, email: str, phone: str, address: str, person_id: int = None):
        super().__init__(first_name, last_name, document_id, email, phone, person_id)
        self.address = self.validate_address(address)

    @classmethod
    def validate_address(cls, address: str) -> str:
        return validate_text_length(address, "Dirección", min_len=5, max_len=cls.MAX_ADDRESS)

    def get_profile(self) -> str:
        return f"[CLIENTE] {self.first_name} {self.last_name} | Doc: {self.document_id} | Tel: {self.phone} | Dir: {self.address}"

class Admin(Person):
    MAX_POSITION = 60

    def __init__(self, first_name: str, last_name: str, document_id: str, email: str, phone: str, position: str = "Gestor de Agencia", person_id: int = None):
        super().__init__(first_name, last_name, document_id, email, phone, person_id)
        self.position = validate_text_length(position, "Cargo", min_len=3, max_len=self.MAX_POSITION)

    def get_profile(self) -> str:
        return f"[ADMIN] {self.first_name} {self.last_name} | Cargo: {self.position} | Correo: {self.email}"