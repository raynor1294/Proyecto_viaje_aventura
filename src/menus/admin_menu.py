from inputs import prompt_input
from domain.destination import Destination
from domain.travel_package import TravelPackage
from services.destination_service import create_destination, list_destinations, update_destination, remove_or_retire_destination
from services.package_service import create_package, list_packages, modify_package
from services.booking_service import get_bookings, update_trip_progress

def show_admin_menu(session: dict) -> bool:
    while True:
        print("\n==============================================")
        print(f"  PANEL ADMINISTRADOR | Sesión: {session['username'].upper()}")
        print("==============================================")
        print("1. Gestionar Destinos (Crear / Modificar / Retirar / Listar)")
        print("2. Gestionar Paquetes Turísticos (Crear / Modificar / Listar)")
        print("3. Ver Todas las Reservas y Actualizar Seguimiento")
        print("9. Cerrar Sesión")
        print("0. Salir del Sistema")
        opt = input("Seleccione una opción: ").strip()

        try:
            if opt == "1":
                _manage_destinations(session)
            elif opt == "2":
                _manage_packages(session)
            elif opt == "3":
                _manage_bookings_admin(session)
            elif opt == "9":
                return True
            elif opt == "0":
                return False
            else:
                print("[Aviso] Opción inválida.")
        except Exception as e:
            print(f"\n[Error] {e}")

def _manage_destinations(session: dict):
    while True:
        print("\n--- GESTIÓN DE DESTINOS ---")
        print("1. Registrar nuevo destino")
        print("2. Listar todos los destinos")
        print("3. Modificar destino existente")
        print("4. Retirar o eliminar destino")
        print("0. Volver")
        op = input("Opción: ").strip()

        if op == "1":
            name = prompt_input("Nombre del destino (máx 80): ", Destination.validate_name)
            country = prompt_input("País (máx 50): ", Destination.validate_country)
            desc = prompt_input("Descripción (máx 250): ", Destination.validate_description)
            cost = prompt_input("Costo base ($): ", Destination.validate_cost)
            did = create_destination(session, name, country, desc, cost)
            print(f"Destino registrado correctamente con ID #{did}.")
        elif op == "2":
            print("\n--- LISTADO DE DESTINOS ---")
            for d in list_destinations(session, include_retired=True):
                print(d.get_info())
            input("\nPresione ENTER para volver al menú...")
        elif op == "3":
            did = int(input("ID del destino a modificar: "))
            name = prompt_input("Nuevo nombre (máx 80): ", Destination.validate_name)
            country = prompt_input("Nuevo país (máx 50): ", Destination.validate_country)
            desc = prompt_input("Nueva descripción (máx 250): ", Destination.validate_description)
            cost = prompt_input("Nuevo costo base ($): ", Destination.validate_cost)
            update_destination(session, did, name, country, desc, cost)
            print("Destino actualizado correctamente.")
        elif op == "4":
            did = int(input("ID del destino a retirar/eliminar: "))
            msg = remove_or_retire_destination(session, did)
            print(msg)
        elif op == "0":
            break

def _manage_packages(session: dict):
    while True:
        print("\n--- GESTIÓN DE PAQUETES TURÍSTICOS ---")
        print("1. Crear nuevo paquete (combinando destinos)")
        print("2. Listar paquetes disponibles")
        print("3. Modificar paquete existente")
        print("0. Volver")
        op = input("Opción: ").strip()

        if op == "1":
            print("Destinos activos disponibles:")
            for d in list_destinations(session, include_retired=False):
                print(d.get_info())
            name = prompt_input("Nombre del paquete (máx 80): ", TravelPackage.validate_name)
            diff = prompt_input("Dificultad (baja/media/alta): ", TravelPackage.validate_difficulty)
            start = input("Fecha salida (AAAA-MM-DD): ").strip()
            end = input("Fecha regreso (AAAA-MM-DD): ").strip()
            spots = prompt_input("Cupos disponibles: ", TravelPackage.validate_spots)
            ids_str = input("IDs de destinos en orden de visita separados por coma (ej. 1,3,2): ")
            dest_ids = [int(x.strip()) for x in ids_str.split(",") if x.strip()]
            pid = create_package(session, name, diff, start, end, spots, dest_ids)
            print(f"Paquete creado con ID #{pid} y precio calculado automáticamente.")
        elif op == "2":
            print("\n--- LISTADO DE PAQUETES ---")
            for p in list_packages(session):
                rutas = " -> ".join([d.name for _, d in p.destinations])
                print(f"[{p.id}] {p.name} ({p.difficulty_level}) | Fechas: {p.start_date} a {p.end_date} | Cupos: {p.available_spots} | Precio: ${p.total_price:,.0f} | Ruta: {rutas}")
            input("\nPresione ENTER para volver al menú...")
        elif op == "3":
            pid = int(input("ID del paquete a modificar: "))
            name = prompt_input("Nuevo nombre (máx 80): ", TravelPackage.validate_name)
            diff = prompt_input("Nueva dificultad (baja/media/alta): ", TravelPackage.validate_difficulty)
            start = input("Nueva fecha salida (AAAA-MM-DD): ").strip()
            end = input("Nueva fecha regreso (AAAA-MM-DD): ").strip()
            spots = prompt_input("Nuevos cupos: ", TravelPackage.validate_spots)
            ids_str = input("Nuevos IDs de destinos en orden separados por coma: ")
            dest_ids = [int(x.strip()) for x in ids_str.split(",") if x.strip()]
            modify_package(session, pid, name, diff, start, end, spots, dest_ids)
            print("Paquete actualizado y precio recalculado correctamente.")
        elif op == "0":
            break

def _manage_bookings_admin(session: dict):
    bookings = get_bookings(session)
    if not bookings:
        print("No hay reservas registradas.")
        return
    for b in bookings:
        print(f"Cliente ID {b.client_id} | {b.get_summary()}")
    if input("\n¿Desea actualizar el estado de alguna reserva? (s/n): ").strip().lower() == "s":
        bid = int(input("ID de la reserva: "))
        st = input("Nuevo estado (pendiente / confirmada / en curso / completada / cancelada): ").strip().lower()
        print(update_trip_progress(session, bid, st))