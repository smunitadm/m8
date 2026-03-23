from storage import read_users, save_user
from validation import (
    validate_required,
    validate_email,
    validate_role,
    validate_unique_email,
)

# Leer usuarios desde el archivo
users = read_users()


# Registrar usuario con validaciones
def register_user(name, email, role="collaborator"):
    validate_required(name, "El nombre")
    validate_email(email)
    validate_role(role)
    validate_unique_email(users, email)

    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "role": role,
    }
    users.append(user)
    save_user(user)
    return user


# Listar usuarios
def list_users():
    return users