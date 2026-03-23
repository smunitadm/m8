# Excepción personalizada para errores de validación
class ValidationError(Exception):
    pass


# Validar que un campo no venga vacío
def validate_required(value, field_name):
    if not str(value).strip():
        raise ValidationError(f"{field_name} es obligatorio.")


# Validar formato básico de correo
def validate_email(email):
    validate_required(email, "El correo")
    if "@" not in email or "." not in email:
        raise ValidationError("El correo no es válido.")


# Validar rol permitido
def validate_role(role):
    valid_roles = {"administrator", "collaborator", "administrador", "colaborador"}
    if role not in valid_roles:
        raise ValidationError("El rol no es válido.")


# Validar que no exista otro usuario con el mismo correo
def validate_unique_email(users, email):
    for user in users:
        if user["email"].strip().lower() == email.strip().lower():
            raise ValidationError("Ya existe un usuario con ese correo.")


# Validar datos básicos de una tarea
def validate_task_data(title, description):
    validate_required(title, "El título")
    validate_required(description, "La descripción")


# Validar estado permitido de una tarea
def validate_state(state):
    valid_states = {"pending", "in_progress", "completed", "pendiente", "en_progreso", "completada"}
    if state not in valid_states:
        raise ValidationError("El estado no es válido.")