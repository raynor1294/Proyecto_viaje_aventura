def prompt_input(message: str, validator, reader=input):
    while True:
        try:
            return validator(reader(message))
        except (TypeError, ValueError) as error:
            print(f"[Validación] {error} Intente nuevamente.")

def validate_text_length(value: str, field_name: str, min_len: int = 2, max_len: int = 50) -> str:
    if not isinstance(value, str):
        raise TypeError(f"El campo '{field_name}' debe ser texto.")
    cleaned = " ".join(value.strip().split())
    if len(cleaned) < min_len:
        raise ValueError(f"El campo '{field_name}' debe tener al menos {min_len} caracteres.")
    if len(cleaned) > max_len:
        raise ValueError(f"El campo '{field_name}' excede el máximo permitido de {max_len} caracteres (ingresó {len(cleaned)}).")
    return cleaned