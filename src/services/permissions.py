def require_session(session: dict):
    if not isinstance(session, dict) or session.get("role") not in ("admin", "client"):
        raise PermissionError("[Seguridad] Acceso denegado. Debe iniciar sesión primero.")

def require_admin(session: dict):
    require_session(session)
    if session.get("role") != "admin":
        raise PermissionError("[Acceso Denegado] Esta operación requiere privilegios de Administrador.")