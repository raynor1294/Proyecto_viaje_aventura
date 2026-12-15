from services.destination_service import list_destinations
from services.package_service import list_packages
from services.booking_service import create_booking, process_booking_payment, get_bookings, cancel_booking
from persistence.payment_dao import PaymentDAO

def show_client_menu(session: dict) -> bool:
    while True:
        print("\n==============================================")
        print(f"  PORTAL CLIENTE | Bienvenido {session['username'].upper()}")
        print("==============================================")
        print("1. Consultar Destinos Disponibles")
        print("2. Consultar Paquetes y Cupos")
        print("3. Realizar Nueva Reserva")
        print("4. Pagar Reserva (Simulación)")
        print("5. Ver Mis Reservas / Cancelar Reserva")
        print("9. Cerrar Sesión")
        print("0. Salir del Sistema")
        opt = input("Seleccione una opción: ").strip()

        try:
            if opt == "1":
                destinos = list_destinations(session, include_retired=False)
                if not destinos:
                    print("No hay destinos disponibles en este momento.")
                else:
                    print("\n--- DESTINOS DISPONIBLES ---")
                    for d in destinos:
                        print(f"- {d.name} ({d.country}): {d.description} | Valor ref: ${d.base_cost:,.0f}")
                input("\nPresione ENTER para volver al menú...")

            elif opt == "2":
                paquetes = list_packages(session)
                if not paquetes:
                    print("No hay paquetes registrados actualmente.")
                else:
                    print("\n--- PAQUETES TURÍSTICOS ---")
                    for p in paquetes:
                        rutas = " -> ".join([d.name for _, d in p.destinations])
                        print(f"[{p.id}] {p.name} | Dificultad: {p.difficulty_level} | Salida: {p.start_date} | Cupos: {p.available_spots} | Precio p/p: ${p.total_price:,.0f}\n    Itinerario: {rutas}")
                input("\nPresione ENTER para volver al menú...")

            elif opt == "3":
                paquetes = [p for p in list_packages(session) if p.available_spots > 0]
                if not paquetes:
                    print("\n[Aviso] Lo sentimos, no hay paquetes con cupos disponibles en este momento.")
                    continue

                print("\n--- PAQUETES DISPONIBLES PARA RESERVAR ---")
                for p in paquetes:
                    rutas = " -> ".join([d.name for _, d in p.destinations])
                    print(f"ID [{p.id}] | {p.name} ({p.difficulty_level}) | Salida: {p.start_date} a {p.end_date} | Cupos: {p.available_spots} | Precio p/p: ${p.total_price:,.0f}")
                    print(f"         Itinerario: {rutas}")
                print("------------------------------------------")

                pid_str = input("Ingrese el ID del paquete que desea reservar (o '0' para volver): ").strip()
                if pid_str == "0":
                    continue
                pid = int(pid_str)
                count = int(input("Cantidad de pasajeros: ").strip())
                bid = create_booking(session, pid, count)
                print(f"\n¡Reserva #{bid} registrada en estado PENDIENTE! Puede proceder al pago en la opción 4.")

            elif opt == "4":
                pendientes = [b for b in get_bookings(session) if b.status == "pendiente"]
                if not pendientes:
                    print("\n[Aviso] No tiene reservas pendientes de pago.")
                    continue

                print("\n--- RESERVAS PENDIENTES DE PAGO ---")
                for b in pendientes:
                    pagado = PaymentDAO.get_total_paid(b.id)
                    saldo = b.total_amount - pagado
                    print(f"ID [{b.id}] | {b.package_name} | Total: ${b.total_amount:,.0f} | Pagado: ${pagado:,.0f} | Saldo pendiente: ${saldo:,.0f}")
                print("-----------------------------------")

                bid_str = input("Ingrese el ID de la reserva a pagar (o '0' para volver): ").strip()
                if bid_str == "0":
                    continue
                bid = int(bid_str)
                amount = float(input("Monto a abonar ($): ").strip())
                method = input("Método de pago (tarjeta / transferencia / efectivo): ").strip()
                print(f"\n{process_booking_payment(session, bid, amount, method)}")

            elif opt == "5":
                my_bookings = get_bookings(session)
                if not my_bookings:
                    print("\nAún no tiene reservas registradas.")
                    continue

                print("\n--- MIS RESERVAS ---")
                for b in my_bookings:
                    print(b.get_summary())
                print("--------------------")

                cancelables = [b for b in my_bookings if b.status in ("pendiente", "confirmada")]
                if cancelables and input("\n¿Desea cancelar alguna reserva activa? (s/n): ").strip().lower() == "s":
                    bid = int(input("Ingrese el ID de la reserva a cancelar: ").strip())
                    print(cancel_booking(session, bid))

            elif opt == "9":
                return True
            elif opt == "0":
                return False
            else:
                print("[Aviso] Opción inválida.")
        except ValueError:
            print("\n[Validación] Ingrese un valor numérico válido para IDs, pasajeros o montos.")
        except Exception as e:
            print(f"\n[Error] {e}")