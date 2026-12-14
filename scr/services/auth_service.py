import hashlib
from domain.person import Client, Admin
from domain.user import User
from persistence.person_dao import PersonDAO
from persistence.user_dao import UserDAO

try:
    import bcrypt
    HAS_BCRYPT = True
except ImportError:
    HAS_BCRYPT = False

def hash_password(password: str) -> str:
    password = User.validate_password(password)
    raw = password.encode("utf-8")
    if HAS_BCRYPT:
        return bcrypt.hashpw(raw, bcrypt.gensalt()).decode("utf-8")
    return hashlib.sha256(raw).hexdigest()

def register_client_account(first_name: str, last_name: str, document_id: str, email: str, phone: str, address: str, username: str, password: str) -> int:
    username = User.normalize_username(username)
    if UserDAO.find_by_username(username) is not None:
        raise ValueError("El nombre de usuario ya está en uso.")
    
    client = Client(first_name, last_name, document_id, email, phone, address)
    if PersonDAO.find_by_document_or_email(client.document_id, client.email):
        raise ValueError("Ya existe un cliente registrado con ese documento o correo.")

    person_id = PersonDAO.insert(client)
    pwd_hash = hash_password(password)
    user = User(username, pwd_hash, person_id, role="client")
    return UserDAO.insert(user)

def authenticate(username: str, password: str) -> dict:
    username = User.normalize_username(username)
    if not isinstance(password, str):
        return None
    account = UserDAO.find_by_username(username)
    if account is None:
        return None

    raw = password.encode("utf-8")
    valid = False
    if HAS_BCRYPT:
        try:
            valid = bcrypt.checkpw(raw, account.password_hash.encode("utf-8"))
        except Exception:
            valid = (account.password_hash == hashlib.sha256(raw).hexdigest())
    else:
        valid = (account.password_hash == hashlib.sha256(raw).hexdigest())

    if not valid:
        return None

    return {
        "user_id": account.id,
        "person_id": account.person_id,
        "username": account.username,
        "role": account.role
    }