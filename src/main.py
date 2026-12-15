import os
import sys
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))


SRC_DIR = os.path.dirname(os.path.abspath(__file__))
if SRC_DIR not in sys.path:
    sys.path.append(SRC_DIR)

from persistence.connection import get_connection, get_engine
from persistence.person_dao import PersonDAO
from persistence.user_dao import UserDAO
from domain.person import Admin
from domain.user import User
from services.auth_service import hash_password
from menus.auth_menu import show_login, show_register
from menus.admin_menu import show_admin_menu
from menus.client_menu import show_client_menu

def init_database():
    engine = get_engine()
    conn = get_connection()
    cursor = conn.cursor()

    if engine == "sqlite":
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS people (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NOT NULL,
                document_id VARCHAR(20) NOT NULL UNIQUE,
                email VARCHAR(100) NOT NULL UNIQUE,
                phone VARCHAR(20) NOT NULL,
                person_type VARCHAR(20) NOT NULL,
                address VARCHAR(120),
                position VARCHAR(60)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(40) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                role VARCHAR(20) NOT NULL DEFAULT 'client',
                person_id INTEGER NOT NULL UNIQUE,
                FOREIGN KEY (person_id) REFERENCES people(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS destinations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(80) NOT NULL UNIQUE,
                country VARCHAR(50) NOT NULL,
                description VARCHAR(250) NOT NULL,
                base_cost REAL NOT NULL,
                active INTEGER NOT NULL DEFAULT 1
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS travel_packages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(80) NOT NULL UNIQUE,
                difficulty_level VARCHAR(20) NOT NULL,
                total_price REAL NOT NULL,
                available_spots INTEGER NOT NULL,
                start_date VARCHAR(15) NOT NULL,
                end_date VARCHAR(15) NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS package_destinations (
                package_id INTEGER NOT NULL,
                destination_id INTEGER NOT NULL,
                visit_order INTEGER NOT NULL,
                PRIMARY KEY (package_id, destination_id),
                FOREIGN KEY (package_id) REFERENCES travel_packages(id) ON DELETE CASCADE,
                FOREIGN KEY (destination_id) REFERENCES destinations(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                booking_date VARCHAR(30) NOT NULL,
                passenger_count INTEGER NOT NULL,
                total_amount REAL NOT NULL,
                status VARCHAR(20) NOT NULL DEFAULT 'pendiente',
                client_id INTEGER NOT NULL,
                package_id INTEGER NOT NULL,
                FOREIGN KEY (client_id) REFERENCES people(id),
                FOREIGN KEY (package_id) REFERENCES travel_packages(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                payment_method VARCHAR(30) NOT NULL,
                payment_date VARCHAR(30) NOT NULL,
                status VARCHAR(20) NOT NULL DEFAULT 'aprobado',
                booking_id INTEGER NOT NULL,
                FOREIGN KEY (booking_id) REFERENCES bookings(id)
            )
        """)
    elif engine == "mysql":
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS people (
                id INT PRIMARY KEY AUTO_INCREMENT,
                first_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NOT NULL,
                document_id VARCHAR(20) NOT NULL UNIQUE,
                email VARCHAR(100) NOT NULL UNIQUE,
                phone VARCHAR(20) NOT NULL,
                person_type VARCHAR(20) NOT NULL,
                address VARCHAR(120),
                position VARCHAR(60)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT PRIMARY KEY AUTO_INCREMENT,
                username VARCHAR(40) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                role VARCHAR(20) NOT NULL DEFAULT 'client',
                person_id INT NOT NULL UNIQUE,
                FOREIGN KEY (person_id) REFERENCES people(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS destinations (
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(80) NOT NULL UNIQUE,
                country VARCHAR(50) NOT NULL,
                description VARCHAR(250) NOT NULL,
                base_cost REAL NOT NULL,
                active INT NOT NULL DEFAULT 1
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS travel_packages (
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(80) NOT NULL UNIQUE,
                difficulty_level VARCHAR(20) NOT NULL,
                total_price REAL NOT NULL,
                available_spots INT NOT NULL,
                start_date VARCHAR(15) NOT NULL,
                end_date VARCHAR(15) NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS package_destinations (
                package_id INT NOT NULL,
                destination_id INT NOT NULL,
                visit_order INT NOT NULL,
                PRIMARY KEY (package_id, destination_id),
                FOREIGN KEY (package_id) REFERENCES travel_packages(id) ON DELETE CASCADE,
                FOREIGN KEY (destination_id) REFERENCES destinations(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INT PRIMARY KEY AUTO_INCREMENT,
                booking_date VARCHAR(30) NOT NULL,
                passenger_count INT NOT NULL,
                total_amount REAL NOT NULL,
                status VARCHAR(20) NOT NULL DEFAULT 'pendiente',
                client_id INT NOT NULL,
                package_id INT NOT NULL,
                FOREIGN KEY (client_id) REFERENCES people(id),
                FOREIGN KEY (package_id) REFERENCES travel_packages(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INT PRIMARY KEY AUTO_INCREMENT,
                amount REAL NOT NULL,
                payment_method VARCHAR(30) NOT NULL,
                payment_date VARCHAR(30) NOT NULL,
                status VARCHAR(20) NOT NULL DEFAULT 'aprobado',
                booking_id INT NOT NULL,
                FOREIGN KEY (booking_id) REFERENCES bookings(id)
            )
        """)

    conn.commit()
    conn.close()

def run_seed():
    if UserDAO.find_by_username("admin") is None:
        admin_person = Admin("Admin", "Principal", "11111111-1", "admin@viajesaventura.cl", "+56911111111", "Gerente General")
        person_id = PersonDAO.insert(admin_person)
        admin_user = User("admin", hash_password("admin1234"), person_id, role="admin")
        UserDAO.insert(admin_user)

def main():
    init_database()
    run_seed()

    while True:
        print("\n==============================================")
        print("       AGENCIA DE VIAJES 'VIAJES AVENTURA'")
        print("==============================================")
        print("1. Iniciar Sesión")
        print("2. Registrarse como Nuevo Cliente")
        print("0. Salir")
        choice = input("Seleccione una opción: ").strip()

        if choice == "1":
            session = show_login()
            if session:
                if session["role"] == "admin":
                    keep_running = show_admin_menu(session)
                else:
                    keep_running = show_client_menu(session)
                if not keep_running:
                    print("\n¡Gracias por usar Viajes Aventura!")
                    break
        elif choice == "2":
            show_register()
        elif choice == "0":
            print("\n¡Hasta pronto!")
            break
        else:
            print("[Aviso] Opción inválida.")

if __name__ == "__main__":
    main()