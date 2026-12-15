import getpass
from inputs import prompt_input
from domain.person import Person, Client
from domain.user import User
from services.auth_service import register_client_account, authenticate

def show_login() -> dict:
    print("\n--- INICIO DE SESIÓN | VIAJES AVENTURA ---")
    username = input("Usuario: ").strip()
    password = getpass.getpass("Contraseña: ")
    try:
        session = authenticate(username, password)
        if not session:
            print("[Acceso Denegado] Usuario o contraseña incorrectos.")
            return None
        print(f"\n¡Bienvenido, {session['username'].upper()}! (Perfil: {session['role'].upper()})")
        return session
    except Exception as e:
        print(f"[Error] {e}")
        return None

def show_register():
    print("\n--- REGISTRO DE NUEVO CLIENTE ---")
    try:
        first_name = prompt_input("Nombre (máx 50): ", lambda v: Person.validate_name(v, "Nombre"))
        last_name = prompt_input("Apellido (máx 50): ", lambda v: Person.validate_name(v, "Apellido"))
        doc = prompt_input("Documento de identidad / RUT (máx 20): ", Person.validate_document)
        email = prompt_input("Correo electrónico (máx 100): ", Person.validate_email)
        phone = prompt_input("Teléfono (máx 20): ", Person.validate_phone)
        address = prompt_input("Dirección (máx 120): ", Client.validate_address)
        username = prompt_input("Nombre de usuario (3-40 caracteres): ", User.normalize_username)
        password = prompt_input("Contraseña (6-64 caracteres): ", User.validate_password, getpass.getpass)

        if password != getpass.getpass("Confirme su contraseña: "):
            print("[Validación] Las contraseñas no coinciden.")
            return

        uid = register_client_account(first_name, last_name, doc, email, phone, address, username, password)
        print(f"\n¡Registro exitoso! Cuenta creada con ID #{uid}. Ya puede iniciar sesión.")
    except Exception as e:
        print(f"\n[Error en registro] {e}")