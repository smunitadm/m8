# Usuarios en memoria
users = []

# Registrar usuario
def register_user(name, email, role="collaborator"):
    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email,
        "role": role
    }
    users.append(user)
    return user

# Listar usuario
def list_users():
    return users