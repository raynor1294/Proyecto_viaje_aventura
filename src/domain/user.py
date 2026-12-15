class User:
    MIN_USER = 3
    MAX_USER = 40
    MIN_PASS = 6
    MAX_PASS = 64
    ROLES = ("admin", "client")

    def __init__(self, username: str, password_hash: str, person_id: int, role: str = "client", user_id: int = None):
        if not isinstance(person_id, int) or person_id <= 0:
            raise ValueError("El ID de la persona asociada es inválido.")
        self.id = user_id
        self.person_id = person_id
        self.username = self.normalize_username(username)
        self.password_hash = password_hash
        self.role = self.validate_role(role)

    @classmethod
    def normalize_username(cls, username: str) -> str:
        if not isinstance(username, str):
            raise TypeError("El nombre de usuario debe ser texto.")
        cleaned = username.strip().lower()
        if not cls.MIN_USER <= len(cleaned) <= cls.MAX_USER:
            raise ValueError(f"El usuario debe tener entre {cls.MIN_USER} y {cls.MAX_USER} caracteres.")
        if not all(c.isascii() and (c.isalnum() or c == "_") for c in cleaned):
            raise ValueError("Use solo letras sin tilde, números o guion bajo.")
        return cleaned

    @classmethod
    def validate_password(cls, password: str) -> str:
        if not isinstance(password, str):
            raise TypeError("La contraseña debe ser texto.")
        if not cls.MIN_PASS <= len(password) <= cls.MAX_PASS:
            raise ValueError(f"La contraseña debe tener entre {cls.MIN_PASS} y {cls.MAX_PASS} caracteres.")
        return password

    @classmethod
    def validate_role(cls, role: str) -> str:
        if not isinstance(role, str) or role not in cls.ROLES:
            raise ValueError("Rol no permitido en el sistema.")
        return role