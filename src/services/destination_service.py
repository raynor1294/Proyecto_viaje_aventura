from domain.destination import Destination
from persistence.destination_dao import DestinationDAO
from services.permissions import require_session, require_admin

def create_destination(session: dict, name: str, country: str, description: str, base_cost: float) -> int:
    require_admin(session)
    dest = Destination(name, country, description, base_cost, active=True)
    if DestinationDAO.find_by_name(dest.name):
        raise ValueError(f"Ya existe un destino llamado '{dest.name}'.")
    return DestinationDAO.insert(dest)

def list_destinations(session: dict, include_retired: bool = False) -> list:
    require_session(session)
    if include_retired:
        require_admin(session)
        return DestinationDAO.list_all(only_active=False)
    return DestinationDAO.list_all(only_active=True)

def update_destination(session: dict, dest_id: int, name: str, country: str, description: str, base_cost: float) -> bool:
    require_admin(session)
    existing = DestinationDAO.find_by_id(dest_id)
    if not existing:
        raise ValueError("El destino especificado no existe.")
    updated = Destination(name, country, description, base_cost, active=existing.active, dest_id=dest_id)
    return DestinationDAO.update(updated)

def remove_or_retire_destination(session: dict, dest_id: int) -> str:
    require_admin(session)
    dest = DestinationDAO.find_by_id(dest_id)
    if not dest:
        raise ValueError("El destino especificado no existe.")
    if DestinationDAO.is_used_in_packages(dest_id):
        dest.retire()
        DestinationDAO.update(dest)
        return f"El destino '{dest.name}' tenía paquetes asociados; fue RETIRADO lógicamente para conservar historial."
    DestinationDAO.delete_physical(dest_id)
    return f"El destino '{dest.name}' fue ELIMINADO definitivamente (no tenía paquetes asociados)."