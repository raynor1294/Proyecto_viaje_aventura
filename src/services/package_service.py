from domain.travel_package import TravelPackage
from persistence.destination_dao import DestinationDAO
from persistence.package_dao import PackageDAO
from services.permissions import require_session, require_admin

def create_package(session: dict, name: str, difficulty: str, start_date: str, end_date: str, spots: int, destination_ids: list) -> int:
    require_admin(session)
    pkg = TravelPackage(name, difficulty, start_date, end_date, spots)
    for order, did in enumerate(destination_ids, start=1):
        dest = DestinationDAO.find_by_id(did)
        if not dest:
            raise ValueError(f"El destino con ID {did} no existe.")
        pkg.add_destination(dest, order)
    pkg.validate_itinerary()
    return PackageDAO.insert(pkg)

def list_packages(session: dict) -> list:
    require_session(session)
    return PackageDAO.list_all()

def modify_package(session: dict, pkg_id: int, name: str, difficulty: str, start_date: str, end_date: str, spots: int, destination_ids: list) -> bool:
    require_admin(session)
    existing = PackageDAO.find_by_id(pkg_id)
    if not existing:
        raise ValueError("El paquete especificado no existe.")
    updated = TravelPackage(name, difficulty, start_date, end_date, spots, pkg_id=pkg_id)
    for order, did in enumerate(destination_ids, start=1):
        dest = DestinationDAO.find_by_id(did)
        if not dest:
            raise ValueError(f"El destino con ID {did} no existe.")
        updated.add_destination(dest, order)
    updated.validate_itinerary()
    return PackageDAO.update(updated)